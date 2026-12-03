"""The checks compute less often, never differently (docs/v2/speed-plan.md, 2026-12-02).

mix.aliasing keys its result on what its window capture reads (mix_space.nl_inputs), not on the whole project: a
change that does not reach a nonlinear stage's input (another track's notes, sound, level or sends, the returns,
the master, a section before the window that the feeding tracks do not play in) leaves the key and the captured
signals bit-identical, so the stored result is the result a fresh run gives; a change that does reach one changes
the key. The instruments that carry state from track to track are the ones the key lists (STATEFUL_TYPES).
Run: python3 tools/test_check_speed.py (or pytest)"""
import copy
import dis
import json
import os
import sys
import tempfile

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(REPO, "engine"))
os.environ["SPECTRE_CHECKS_NO_WAIT"] = "1"
import instruments as I  # noqa: E402
import studio as ST  # noqa: E402
from checks import mix_space as M  # noqa: E402
from checks import cache as CC  # noqa: E402
from checks import genre_popscore as GP  # noqa: E402

NL, POSTS = {"drive", "sat"}, ["eguitar", "cleanguitar", "ebass"]


def project():
    """engine-test cut to four short sections, per-track seeds: a drum bus with a saturator (kick, snare), a keys
    track with a drive, an 808 with a sat ducked by the kick, an electric guitar (an amp), and tracks that reach no
    nonlinear stage (bells, hat, vinyl, a ride whose wash carries state)."""
    P = json.load(open(os.path.join(REPO, "examples", "engine-test.json")))
    P["arrangement"] = [dict(s, bars=2) for s in P["arrangement"][:4]]
    P["seeds"] = "per-track"
    T = P["tracks"]
    T["keys"]["fx"] = [{"type": "drive", "db": 14}] + T["keys"]["fx"]
    T["808"]["fx"] = [{"type": "sat", "drive": 0.6}, {"type": "lpf", "hz": 3000}]
    T["kick"]["bus"] = T["snare"]["bus"] = "drums"
    T["gtr"] = {"inst": {"type": "eguitar"}, "gain_db": -8, "fx": [{"type": "hpf", "hz": 90}]}
    T["ride"] = {"inst": {"type": "kitride", "decay": 2.5}, "gain_db": -12}
    for pat in P["patterns"].values():
        if "bells" in pat:
            pat["gtr"] = copy.deepcopy(pat["bells"])
        if "kick" in pat:
            pat["ride"] = "x.x.x.x.x.x.x.x.x.x.x.x.x.x.x.x."
    P["buses"] = {"drums": {"fx": [{"type": "comp", "threshold_db": -20}, {"type": "sat", "drive": 0.4}]}}
    return P


class FakeCtx:
    """What capture_nl and nl_inputs read of a check context: the render's project file and its meta (the section
    levels pick the window: `loud` is made the loudest)."""

    def __init__(self, P, loud, tmp, tag):
        self.sdir = None
        path = os.path.join(tmp, f"{tag}.project.json")
        with open(path, "w") as f:
            json.dump(P, f)
        self.render = {"project": path}
        secs = ST.performed(copy.deepcopy(P))[2][2]
        hop = 0.05
        env = np.full(int(secs[-1]["end"] / hop) + 2, 0.01)
        S = next(s for s in secs if s["name"] == loud)
        env[int(S["start"] / hop):int(S["end"] / hop)] = 1.0
        self._meta = {"sections": secs, "rms_hop": hop, "stems_rms": {"all": env.tolist()}}

    def meta(self):
        return self._meta


def key(ctx):
    return CC._digest(M.nl_inputs(ctx, NL, POSTS))


def capture(ctx):
    _P, sec, a0, a1, chains, amps = M.capture_nl(ctx, NL, POSTS)
    return sec, a0, a1, chains, amps


def same_capture(a, b, what):
    assert a[:3] == b[:3], f"{what}: window {a[:3]} != {b[:3]}"
    for i, kind in ((3, "chain"), (4, "amp")):
        assert sorted(a[i]) == sorted(b[i]), f"{what}: {kind} owners {sorted(a[i])} != {sorted(b[i])}"
        for o in a[i]:
            x, y = a[i][o], b[i][o]
            xs = [v for v in x if isinstance(v, np.ndarray)]
            ys = [v for v in y if isinstance(v, np.ndarray)]
            assert all(np.array_equal(p, q) for p, q in zip(xs, ys)), f"{what}: {kind} {o}: input differs"
            assert [v for v in x if not isinstance(v, np.ndarray)] == [v for v in y if not isinstance(v, np.ndarray)], \
                f"{what}: {kind} {o}: chain differs"


def unreached(P):
    """Changes that reach no nonlinear stage's input."""
    Q = copy.deepcopy(P)
    T = Q["tracks"]
    T["bells"]["gain_db"] = -9
    T["bells"]["fx"] = [{"type": "lpf", "hz": 2000}]
    T["bells"]["inst"]["decay"] = 0.9
    T["hat"]["pan"] = -0.4
    T["keys"]["send_reverb"] = 0.5            # a send of a feeding track
    T["keys"]["level_db"] = -3                # its fader after the chain
    T["808"]["level_db"] = 2
    T["vinyl"]["mute"] = True
    T["clap"]["gain_db"] = -12
    Q["mix"]["reverb"]["size"] = 0.4
    Q["master"]["lufs"] = -9
    Q["arrangement"][2].setdefault("auto", {})["keys"] = {"gain_db": [0, -6]}   # a ride after the keys' chain
    Q["arrangement"][0].setdefault("auto", {})["snare"] = {"gain_db": [0, -6]}  # a bus member, before the window
    Q["patterns"]["melA"]["bells"] = "0:C6:2 6:G5:3 16:Bb5:4"   # the bells play other notes
    return Q


def moved(P):
    """The same window later in the song: a section before it that the feeding tracks do not play in (a Form
    change)."""
    Q = copy.deepcopy(P)
    Q["arrangement"].insert(1, {"name": "breath", "bars": 2, "play": ["vinyl"]})
    return Q


def test_unreached_changes_keep_key_and_capture():
    with tempfile.TemporaryDirectory() as tmp:
        P = project()
        base = FakeCtx(P, "verse1", tmp, "base")
        k0, c0 = key(base), capture(base)
        assert c0[3] and c0[4], "the test project captures no stage"
        assert {"keys", "808", "drums"} <= set(c0[3]) and "gtr" in c0[4], (sorted(c0[3]), sorted(c0[4]))
        for name, Q in (("unreached", unreached(P)), ("moved", moved(P))):
            ctx = FakeCtx(Q, "verse1", tmp, name)
            assert key(ctx) == k0, f"{name}: the aliasing key changed"
            same_capture(c0, capture(ctx), name)


def test_reached_changes_change_key():
    with tempfile.TemporaryDirectory() as tmp:
        P = project()
        k0 = key(FakeCtx(P, "verse1", tmp, "base"))

        def change(fn, loud="verse1"):
            Q = copy.deepcopy(P)
            fn(Q)
            return key(FakeCtx(Q, loud, tmp, "q"))
        T = "tracks"
        cases = {
            "drive setting": lambda Q: Q[T]["keys"]["fx"][0].update(db=12),
            "fx after the drive": lambda Q: Q[T]["keys"]["fx"][-1].update(hz=200),
            "gain into the drive": lambda Q: Q[T]["keys"].update(gain_db=-4),
            "bus member level": lambda Q: Q[T]["snare"].update(level_db=-2),
            "bus member send stays out but its gain counts": lambda Q: Q[T]["kick"].update(gain_db=-3),
            "bus settings": lambda Q: Q["buses"]["drums"].update(gain_db=-2),
            "sidechain source notes": lambda Q: Q["patterns"]["beatA"].update(kick="x...x...x...x..."),
            "amp settings": lambda Q: Q[T]["gtr"]["inst"].update(drive=0.9),
            "stateful instrument": lambda Q: Q[T]["ride"]["inst"].update(decay=3.5),
            "tempo": lambda Q: Q.update(bpm=90),
            "seed": lambda Q: Q.update(seed=4),
            "a bus member's section automation in the window": lambda Q: Q["arrangement"][2].setdefault(
                "auto", {}).update(snare={"gain_db": [0, -6]}),
            "an instrument automation in the window": lambda Q: Q["arrangement"][2].setdefault(
                "auto", {}).update(gtr={"inst": {"drive": 0.8}}),
        }
        for what, fn in cases.items():
            assert change(fn) != k0, f"{what}: the aliasing key did not change"
        assert change(lambda Q: None, loud="hook2") != k0, "another window: the key did not change"


def test_shared_stream_not_narrowed():
    with tempfile.TemporaryDirectory() as tmp:
        P = project()
        P["seeds"] = "shared"
        assert M.nl_inputs(FakeCtx(P, "verse1", tmp, "s"), NL, POSTS) is None


def _users(mod, names):
    """The functions of `mod` that read one of `names`, directly or through each other."""
    def codes(co):
        yield co
        for c in co.co_consts:
            if hasattr(c, "co_code"):
                yield from codes(c)

    fns = {n: f for n, f in vars(mod).items() if callable(f) and getattr(f, "__module__", None) == mod.__name__
           and hasattr(f, "__code__")}
    reads = {n: {i.argval for co in codes(f.__code__) for i in dis.get_instructions(co)
                 if i.opname in ("LOAD_GLOBAL", "LOAD_NAME", "STORE_GLOBAL")} for n, f in fns.items()}
    out = set(names)
    while True:
        more = {n for n, r in reads.items() if r & out} - out
        if not more:
            return out - set(names), fns
        out |= more


def test_stateful_types_complete():
    """Every instrument type whose function reads the state studio._state_key carries is in STATEFUL_TYPES."""
    src = "".join(open(os.path.join(REPO, "engine", "studio.py")).read().split("def _state_key")[1:2])[:1500]
    carried = {"_WASH", "_AG_RNG", "_HC_CALLS"}
    assert all(f"I.{n}" in src or f'"{n}"' in src for n in carried), "studio._state_key carries other state"
    users, fns = _users(I, carried)
    reg = {}
    for table in ("TONAL", "DRUMS", "POST"):
        for typ, f in (getattr(I, table, None) or {}).items():
            reg.setdefault(getattr(f, "__name__", None), set()).add(typ)
    hit = set().union(*[reg.get(u, set()) for u in users])
    assert {"kitride", "kitcrash", "handclap", "acguitar"} <= hit, f"the scan found {sorted(hit)}"
    assert hit <= M.STATEFUL_TYPES, f"types carrying state missing from STATEFUL_TYPES: {sorted(hit - M.STATEFUL_TYPES)}"


class OnceCtx(FakeCtx):
    """A FakeCtx with the check context's per-run store (Ctx.c, Ctx._once) and, given `sdir`, a session folder for
    the render memos."""

    def __init__(self, P, loud, tmp, tag, sdir=None):
        super().__init__(P, loud, tmp, tag)
        self.sdir, self.c = sdir, {}

    def _once(self, key, fn):
        if key not in self.c:
            self.c[key] = fn()
        return self.c[key]


class Renders:
    """Counts studio.render calls (the window renders the checks run)."""

    def __enter__(self):
        self.n, self.orig = 0, ST.render

        def r(*a, **kw):
            self.n += 1
            return self.orig(*a, **kw)
        ST.render = r
        return self

    def __exit__(self, *exc):
        ST.render = self.orig


def reverb_only(P):
    """A Mix try that changes only the returns and a send (031 retro G25)."""
    Q = copy.deepcopy(P)
    Q["mix"]["reverb"]["size"] = 0.4
    Q["mix"]["reverb"]["return_db"] = Q["mix"]["reverb"].get("return_db", 0) - 1.5
    Q["tracks"]["keys"]["send_reverb"] = 0.5
    return Q


def test_bus_gr_shares_the_aliasing_render():
    """mix.aliasing's capture measures the compressor buses' gain reduction on the side: bus_gr then renders
    nothing and returns what its own window render gives, and the captured stage inputs stay those of a capture
    that measures no bus (031 retro G25)."""
    with tempfile.TemporaryDirectory() as tmp:
        P = project()
        own = OnceCtx(P, "verse1", tmp, "own")
        with Renders() as r:
            g0 = GP.bus_gr(own, ["drums"])
        assert r.n == 1 and g0["gr"].get("drums"), (r.n, g0)
        ctx = OnceCtx(P, "verse1", tmp, "shared")
        c1 = capture(ctx)
        with Renders() as r:
            g1 = GP.bus_gr(ctx, ["drums", "drums"])   # mix.bus_compression lists a bus once per compressor
        assert r.n == 0, "bus_gr rendered again after the aliasing capture"
        assert g1 == g0, (g1, g0)
        gb = M.gr_buses
        M.gr_buses = lambda P: []
        try:
            c0 = capture(OnceCtx(P, "verse1", tmp, "plain"))
        finally:
            M.gr_buses = gb
        same_capture(c0, c1, "capture with the bus measured on the side")


def test_reverb_only_try_renders_nothing_again():
    """A second try with only a reverb change: mix.aliasing's key and bus_gr's key stay the same, so neither renders
    nor measures again, and the results are a fresh run's (031 retro G25)."""
    with tempfile.TemporaryDirectory() as tmp:
        sdir = os.path.join(tmp, "s")
        P, Q = project(), reverb_only(project())
        a, b = OnceCtx(P, "verse1", tmp, "a", sdir), OnceCtx(Q, "verse1", tmp, "b", sdir)
        assert CC._digest(M.nl_inputs(a, NL, POSTS)) == CC._digest(M.nl_inputs(b, NL, POSTS)), "aliasing key"
        g0 = GP.bus_gr(a, ["drums"])
        with Renders() as r:
            g1 = GP.bus_gr(b, ["drums"])
        assert r.n == 0, "bus_gr rendered again for a reverb change"
        fresh = GP.bus_gr(OnceCtx(Q, "verse1", tmp, "fresh"), ["drums"])
        assert g1 == g0 == fresh, (g0, g1, fresh)
        R = copy.deepcopy(P)
        R["buses"]["drums"]["fx"][0]["threshold_db"] = -30
        with Renders() as r:
            g2 = GP.bus_gr(OnceCtx(R, "verse1", tmp, "c", sdir), ["drums"])
        assert r.n == 1 and g2 != g0, "a compressor change kept the stored gain reduction"


def test_wet_measure_kept_per_project():
    """wet_measure renders once per project file and window: a second run on the same render (step-end, an
    invalidation run, holistic) reads the stored figures, which are a fresh run's."""
    with tempfile.TemporaryDirectory() as tmp:
        sdir = os.path.join(tmp, "s")
        P = project()
        w0 = GP.wet_measure(OnceCtx(P, "verse1", tmp, "a", sdir), ["keys"])
        with Renders() as r:
            w1 = GP.wet_measure(OnceCtx(P, "verse1", tmp, "a", sdir), ["keys"])
        assert r.n == 0, "wet_measure rendered again for the same project"
        assert w1 == w0 == GP.wet_measure(OnceCtx(P, "verse1", tmp, "fresh"), ["keys"]), w0


if __name__ == "__main__":
    for n, f in list(globals().items()):
        if n.startswith("test_"):
            f()
            print("ok", n)
