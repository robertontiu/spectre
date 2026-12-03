"""A render's derived outputs are never reused for another render under the same number (2026-12-02). A mix agent
rendered vNNN, deleted it, rendered again under the same vNNN with other mix settings, and `ring.tone` and
`clarity.masked_share` returned the deleted render's values: the listen runs behind them are kept per version in
<session>/.v2/checks/<ver>/<mode>/ and a good done.json there was reused whatever render it had measured (and the
check result cache then stored the stale value under the new render's identity). Now a listen run's done.json carries
the render's identity (engine/checks/ctx.py render_identity: its files' sizes and modification times) and is a miss
for any other; the trial master's key carries it too. The unchanged render stays a hit (no listen runs again). And
the number came back because studio.next_version counted the files left in renders/: a high-water mark now keeps
numbers from ever being reused.
The session is a temporary pop_rock one with engine-test's synthesized instruments, four bars, two real renders.
Run: python3 tools/test_derived_identity.py (or pytest)"""
import glob
import json
import os
import shutil
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(REPO, "engine"))
import checks as CK  # noqa: E402
from checks import audio as AU  # noqa: E402
from checks import ctx as CX  # noqa: E402
from checks import master_checks as MC  # noqa: E402
from v2 import session as SS  # noqa: E402

os.environ["SPECTRE_CHECKS_NO_WAIT"] = "1"
IDS = ("ring.tone", "clarity.masked_share")
LAYERS = {
    "palette": {"tracks": {"keys": {"inst": {"type": "ep", "bright": 0.8}, "role": "lead"},
                           "808": {"inst": {"type": "808", "decay": 0.9}, "role": "bass"},
                           "kick": {"inst": {"type": "kick", "tune": 50, "decay": 0.3}, "role": "kick"}}},
    "harmony": {"bpm": 120, "key": "C"},
    "melody": {"patterns": {"head": {"keys": "0:C5:2 4:E5:2 8:G5:2 12:C6:2"}}},
    "groove": {"patterns": {"beat": {"kick": "x...x...x...x..."}}},
    "parts": {"patterns": {"low": {"808": "0:C2:8 8:G1:8"}}},
    "form": {"arrangement": [{"name": "A", "bars": 4, "play": ["head", "beat", "low"]}]},
}
# the second render's mix: the 808 up and the keys down far enough that the kick is masked (0.06 -> 0.28 measured)
LOUD_808 = {"tracks": {"808": {"gain_db": 14}, "keys": {"gain_db": -14}}}


class _Session:
    def __init__(self):
        self.root = tempfile.mkdtemp(prefix="spectre-derived-identity-")
        self.sdir = SS.init("001-test", "pop_rock", root=self.root)
        self.wf = SS.workflow_of(SS.load_state(self.sdir))

    def write(self, layers):
        for ly, d in layers.items():
            with open(os.path.join(self.sdir, "project", f"{ly}.json"), "w") as f:
                json.dump(d, f)

    def render(self):
        r = subprocess.run([sys.executable, os.path.join(REPO, "tools", "v2.py"), "render", self.sdir, "--no-wait"],
                           capture_output=True, text=True, timeout=600)
        assert r.returncode == 0, r.stdout[-2000:] + r.stderr[-2000:]

    def ctx(self):
        return CX.Ctx(self.sdir, unit="mix", steps=["mix"], genre="pop_rock", wf=self.wf)

    def measure(self):
        """{check id: (result, value, cached)}, the clarity run's JSON and the render's number."""
        c = self.ctx()
        res = {cid: CK.run_cached(c, cid, "mix") for cid in IDS}
        cl = c.listen("clarity", extra=AU.clarity_extra(c))
        assert cl and cl.get("clarity"), cl and cl.get("_stderr")
        return ({cid: (r.get("result"), r.get("value"), bool(r.get("cached"))) for cid, r in res.items()},
                cl["clarity"], c.render["ver"])

    def listen_dir(self, ver="v001"):
        return os.path.join(self.sdir, ".v2", "checks", ver)

    def close(self):
        shutil.rmtree(self.root, ignore_errors=True)


def _measured(cl):
    """The clarity run's JSON without its wall times (sections[].seconds differs run to run)."""
    if isinstance(cl, dict):
        return {k: _measured(v) for k, v in cl.items() if k != "seconds"}
    if isinstance(cl, list):
        return [_measured(v) for v in cl]
    return cl


def _done_mtimes(d):
    return {p: os.stat(p).st_mtime_ns for p in glob.glob(os.path.join(d, "*", "done.json"))}


def test_rerendered_version_is_measured_again():
    s = _Session()
    try:
        s.write(LAYERS)
        s.render()
        a, cl_a, ver_a = s.measure()
        assert ver_a == "v001"
        # the unchanged render: every check a cache hit, no listen run again
        before = _done_mtimes(s.listen_dir())
        assert before
        again, cl_again, _ = s.measure()
        assert all(v[2] for v in again.values()), again
        assert {k: v[:2] for k, v in again.items()} == {k: v[:2] for k, v in a.items()} and cl_again == cl_a
        assert _done_mtimes(s.listen_dir()) == before, "an unchanged render's listen ran again"
        # delete v001, change the mix, render again: the same number, another render. Numbers are no longer reused
        # (test_render_numbers_never_reused), so the high-water marks go too, as in a session from before them or
        # one whose files were cleared by hand: the derived outputs must not depend on the numbering
        for f in glob.glob(os.path.join(s.sdir, "renders", "v001*")) + _marks(s.sdir):
            os.remove(f)
        s.write(dict(LAYERS, mix=LOUD_808))
        s.render()
        b, cl_b, ver_b = s.measure()
        assert ver_b == "v001", ver_b
        assert not any(v[2] for v in b.values()), f"a cached result reused for another render: {b}"
        assert _measured(cl_b) != _measured(cl_a), "the clarity run of the deleted render was reused"
        assert b["clarity.masked_share"][1] != a["clarity.masked_share"][1], (a, b)
        # and what it measured is what a fresh measurement (no listen outputs, no result cache) gives
        shutil.rmtree(s.listen_dir())
        os.environ["SPECTRE_CHECK_CACHE"] = "0"
        try:
            fresh, cl_fresh, _ = s.measure()
        finally:
            os.environ.pop("SPECTRE_CHECK_CACHE")
        assert _measured(cl_fresh) == _measured(cl_b)
        assert {k: v[:2] for k, v in fresh.items()} == {k: v[:2] for k, v in b.items()}, (fresh, b)
    finally:
        s.close()


def _marks(sdir):
    return [p for p in (os.path.join(sdir, "renders", ".versions.json"), os.path.join(sdir, ".v2", ".versions.json"))
            if os.path.exists(p)]


def test_render_numbers_never_reused():
    """studio.next_version: a render deleted whole does not give its number to the next one (the high-water mark in
    renders/.versions.json and, in a v2 session, .v2/.versions.json), not even when renders/ is deleted whole; a
    folder from before the marks continues from its files."""
    import studio as ST
    d = tempfile.mkdtemp(prefix="spectre-derived-identity-")
    saved = ST.WORK, ST.RENDERS
    try:
        ST.WORK, ST.RENDERS = d, os.path.join(d, "renders")
        os.makedirs(ST.RENDERS)
        for fn in ("v007.wav", "v007.meta.json"):               # a folder from before the marks
            open(os.path.join(ST.RENDERS, fn), "w").write("x")
        assert ST.next_version() == 8
        assert ST.next_version() == 9                             # reserved at once: no two renders share a number
        for fn in glob.glob(os.path.join(ST.RENDERS, "*")):    # `rm renders/*`: the hidden mark stays
            os.remove(fn)
        assert ST.next_version() == 10                            # the files deleted: the mark remembers
        os.makedirs(os.path.join(d, ".v2"))                       # a v2 session: the mark is kept there too
        assert ST.next_version() == 11
        shutil.rmtree(ST.RENDERS)                                 # renders/ deleted whole
        assert ST.next_version() == 12
        assert json.load(open(os.path.join(d, ".v2", ".versions.json"))) == {"last": 12}
    finally:
        ST.WORK, ST.RENDERS = saved
        shutil.rmtree(d, ignore_errors=True)


def test_rerender_through_the_tool_gets_a_new_number():
    """The mix agent's path end to end, without measuring: render, delete the render whole, render again: v002."""
    s = _Session()
    try:
        s.write(LAYERS)
        s.render()
        for f in glob.glob(os.path.join(s.sdir, "renders", "v001*")):
            os.remove(f)
        s.render()
        assert sorted(os.path.basename(x) for x in glob.glob(os.path.join(s.sdir, "renders", "v*.wav"))) == \
            ["v002.premaster.wav", "v002.wav"]
    finally:
        s.close()


def test_listen_stamp_and_trial_key_follow_the_render():
    """Without rendering: a done.json stamped with another identity is a miss (its folder emptied, the listen run
    again); one with the current identity is a hit; the trial master's key changes with the render's files."""
    d = tempfile.mkdtemp(prefix="spectre-derived-identity-")
    try:
        rd = os.path.join(d, "renders")
        os.makedirs(rd)
        r = {"ver": "v001"}
        for k, ext in (("wav", "wav"), ("premaster", "premaster.wav"), ("meta", "meta.json"),
                       ("project", "project.json")):
            r[k] = os.path.join(rd, f"v001.{ext}")
            open(r[k], "w").write("x")
        out, log = os.path.join(d, "listen"), os.path.join(d, "log")
        args = [sys.executable, "-c", f"open({log!r}, 'a').write('x')"]
        ident = CX.render_identity(r)
        CX.run_listen(out, args, ident=ident)
        open(os.path.join(out, "clarity.json"), "w").write("{}")
        assert CX.listen_current(out, ident) and open(log).read() == "x"
        CX.run_listen(out, args, ident=ident)                         # the same render: nothing runs
        assert open(log).read() == "x"

        class C:
            sdir = d
            render = r
        k1 = MC.trial_job(C, "pop", None, {})[0]
        open(r["premaster"], "w").write("another render")             # deleted and rendered again
        assert CX.render_identity(r) != ident and not CX.listen_current(out, CX.render_identity(r))
        CX.run_listen(out, args, ident=CX.render_identity(r))
        assert open(log).read() == "xx" and not os.path.exists(os.path.join(out, "clarity.json"))
        assert MC.trial_job(C, "pop", None, {})[0] != k1
    finally:
        shutil.rmtree(d, ignore_errors=True)


if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_"):
            fn()
            print("ok", name)
