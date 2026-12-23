"""The render's stem cache (engine/stemcache.py) never changes a render: a render that reads tracks back from the
cache is sample-identical to a fresh one, after a mix-only change, after a one-track change and after reverting,
in shared-seed and per-track mode, and with a damaged cache. The project is a short synthetic one (engine-test's
instruments, plus two ride cymbals sharing one wash so the state the instruments carry from track to track is
exercised: the shared random stream and instruments._wash). Every render starts from the process state of a fresh
`studio.py render` (the random stream seeded, the washes empty).
Run: python3 tools/test_stem_cache.py (or pytest)"""
import copy
import json
import os
import shutil
import sys
import tempfile

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(REPO, "engine"))
import instruments as I  # noqa: E402
import stemcache as SC  # noqa: E402
import studio as ST  # noqa: E402


def project(seeds="shared"):
    P = json.load(open(os.path.join(REPO, "examples", "engine-test.json")))
    P["arrangement"] = [dict(s, bars=2) for s in P["arrangement"][:2]]
    P["patterns"]["beatB"]["ride"] = "x.x.x.x.x.x.x.x.x.x.x.x.x.x.x.x."
    P["patterns"]["beatB"]["ride2"] = "..x...x...x...x...x...x...x...x."
    P["tracks"]["ride"] = {"inst": {"type": "kitride", "decay": 2.5}, "gain_db": -6}
    P["tracks"]["ride2"] = {"inst": {"type": "kitride", "decay": 2.5}, "gain_db": -9, "pan": 0.3}
    P["seeds"] = seeds
    return P


def fresh_process():
    I.RNG = np.random.default_rng(1234)  # as instruments.py seeds it on import
    I._WASH.clear()
    I._AG_RNG.clear()


def render(P, cache=None):
    fresh_process()
    mix, meta = ST.render(copy.deepcopy(P), cache=cache)
    meta.pop("render_sec")
    pre = meta.pop("_premaster")
    return mix, pre, json.loads(json.dumps(meta))


def same(a, b):
    assert np.array_equal(a[0], b[0]), f"mix differs: max {np.abs(a[0] - b[0]).max()}"
    assert np.array_equal(a[1], b[1]), "premaster differs"
    assert a[2] == b[2], [k for k in a[2] if a[2].get(k) != b[2].get(k)]


def variants(seeds):
    P = project(seeds)
    mixed = copy.deepcopy(P)                                   # mix only: returns, levels, sends, an insert
    mixed["mix"]["reverb"]["size"] = 0.5
    mixed["tracks"]["snare"]["gain_db"] = -4
    mixed["tracks"]["bells"]["send_delay"] = 0.1
    mixed["tracks"]["keys"]["fx"].append({"type": "eq", "hz": 2000, "gain_db": 2, "q": 1})
    one = copy.deepcopy(P)                                     # one track's sound; its wash is shared with "ride"
    one["tracks"]["ride2"]["inst"]["bell"] = 0.4
    return P, mixed, one


def check_mode(seeds):
    d = tempfile.mkdtemp(prefix="stemcache-test-")
    try:
        P, mixed, one = variants(seeds)
        C = lambda: SC.StemCache(path=d, min_sec=0.0)  # noqa: E731  (every stage stored)
        ref = {k: render(v) for k, v in (("P", P), ("mixed", mixed), ("one", one))}
        c = C()
        same(render(P, c), ref["P"])                          # cold cache
        assert not c.hits and c.misses
        c = C()
        same(render(mixed, c), ref["mixed"])                   # mix-only change: no instrument plays again
        assert not [h for h in c.misses if h[0] == "inst"], c.misses
        assert {h[1] for h in c.misses} == {"snare", "keys"}, c.misses  # only their gain and inserts re-run
        c = C()
        same(render(one, c), ref["one"])                       # one track changed: only it (its stages) renders
        assert {h[1] for h in c.misses} == {"ride2"}, c.misses
        c = C()
        same(render(P, c), ref["P"])                           # reverted: all from the cache, as fresh
        assert not c.misses, c.misses
        return d
    except Exception:
        shutil.rmtree(d, ignore_errors=True)
        raise


def test_per_track_mode():
    shutil.rmtree(check_mode("per-track"))


def test_shared_seed_mode_damaged_cache_and_eviction():
    d = check_mode("shared")
    try:
        files = sorted(os.path.join(dp, f) for dp, _, fs in os.walk(d) for f in fs if f.endswith(".npz"))
        for f in files[::2]:                                   # half the entries cut short: read as misses
            with open(f, "r+b") as fh:
                fh.truncate(100)
        P = project("shared")
        same(render(P, SC.StemCache(path=d, min_sec=0.0)), render(P))
        c = SC.StemCache(path=d, cap_gb=0.0)                   # a cap of 0 deletes every entry
        assert c.evict() > 0
        assert not [f for _, _, fs in os.walk(d) for f in fs if f.endswith(".npz")]
    finally:
        shutil.rmtree(d, ignore_errors=True)


def test_carried_state_matters():
    """Without restoring the state a hit skips, the second ride would draw a different wash: the test above would
    catch a cache that forgot it (this one checks the premise: the two rides really share the wash)."""
    fresh_process()
    P = project("shared")
    ST.render(copy.deepcopy(P))
    assert any(k[0] == "_i" and k[1] == "ride" for k in I._WASH), "the rides no longer share a wash"


def test_master_cache():
    """engine/master.py restores a master of the same premaster with the same settings, byte for byte."""
    import subprocess
    import soundfile as sf
    d = tempfile.mkdtemp(prefix="stemcache-master-")
    try:
        rng = np.random.default_rng(5)
        t = np.arange(6 * ST.SR) / ST.SR
        x = 0.2 * np.sin(2 * np.pi * 110 * t) * (1 + np.sin(2 * np.pi * 2 * t)) + 0.05 * rng.standard_normal(len(t))
        pre = os.path.join(d, "v001.premaster.wav")
        sf.write(pre, np.stack([x, x]).T, ST.SR, subtype="FLOAT")
        env = dict(os.environ, SPECTRE_STEM_CACHE=os.path.join(d, "cache"))
        outs = {}
        for run, extra in (("fresh", ["--no-cache"]), ("store", []), ("hit", [])):
            out = os.path.join(d, f"{run}.master.wav")
            p = subprocess.run([sys.executable, os.path.join(REPO, "engine", "master.py"), pre, "--genre", "rock",
                                "--out", out] + extra, env=env, capture_output=True, text=True)
            assert p.returncode == 0, p.stderr[-500:]
            outs[run] = (p.stdout, [open(out.replace(".wav", s), "rb").read() for s in (".wav", ".report.json", ".png")])
        assert "restored from the cache" in outs["hit"][0] and "restored" not in outs["store"][0]
        assert outs["fresh"][1] == outs["store"][1] == outs["hit"][1]
    finally:
        shutil.rmtree(d, ignore_errors=True)


def stack_project(seeds):
    """project() plus a two-layer stack (with its own insert) and a reverb send, for the hooks."""
    P = project(seeds)
    P["patterns"]["beatA"]["stk"] = P["patterns"]["beatA"]["kick"]
    P["patterns"]["beatB"]["stk"] = P["patterns"]["beatB"]["kick"]
    P["tracks"]["stk"] = {"role": "kick", "send_reverb": 0.1, "fx": [{"type": "eq", "hz": 900, "gain_db": -2, "q": 1}],
                          "layers": [{"name": "body", "inst": {"type": "kick"}, "role": "kick"},
                                     {"name": "top", "inst": {"type": "clap"}, "role": "clap", "gain_db": -6,
                                      "fx": [{"type": "eq", "hz": 3000, "gain_db": 3, "q": 1}]}]}
    return P


def hooked(P, cache=None):
    """A full render with both hooks: -> (premaster, {stem: array}, {(stack, layer, role): array})."""
    stems, layers = {}, {}
    fresh_process()
    _, m = ST.render(copy.deepcopy(P), cache=cache, quiet=True,
                     stem_hook=lambda n, st: stems.__setitem__(n, st.copy()),
                     layer_hook=lambda s, ly, r, st: layers.__setitem__((s, ly, r), st.copy()))
    return m["_premaster"], stems, layers


def test_hooks_see_the_fresh_render_on_cache_hits():
    """A render with a stem hook and a layer hook (clarity's full render) reads the stem cache, and the hooks get the
    arrays a fresh, uncached render gives them, sample for sample, on a cold and on a warm cache, in both seed
    modes; on the warm cache a stacked track comes whole from its track stage, its layers' hook arrays stored
    with it (nothing plays again)."""
    for seeds in ("per-track", "shared"):
        d = tempfile.mkdtemp(prefix="stemcache-hooks-")
        try:
            P = stack_project(seeds)
            ref = hooked(P)
            assert {k[:2] for k in ref[2]} == {("stk", "body"), ("stk", "top")} and "stk" in ref[1]
            for run in ("cold", "warm"):
                c = SC.StemCache(path=d, min_sec=0.0)
                got = hooked(P, c)
                assert np.array_equal(got[0], ref[0]), (seeds, run, "premaster")
                for i in (1, 2):
                    assert got[i].keys() == ref[i].keys(), (seeds, run)
                    for k in ref[i]:
                        assert np.array_equal(got[i][k], ref[i][k]), (seeds, run, k)
                if run == "warm":
                    assert not c.misses, c.misses
                    assert ("track", "stk") in c.hits, c.hits   # the whole track, its hooks replayed (no stage plays)
            same(render(P, SC.StemCache(path=d, min_sec=0.0)), render(P))   # and a plain render still hits right
        finally:
            shutil.rmtree(d, ignore_errors=True)


def test_eviction_keeps_the_disk_floor():
    """Under its size cap the cache still gives way when the disk has less than min_free left: oldest first."""
    d = tempfile.mkdtemp(prefix="stemcache-floor-")
    try:
        c = SC.StemCache(path=d, min_sec=0.0)
        for i in range(3):
            c.put(f"{i:02d}" + "0" * 62, {"x": np.zeros(1000, np.float32)}, {})
            os.utime(c._f(f"{i:02d}" + "0" * 62), (1e9 + i, 1e9 + i))   # oldest first: 00, 01, 02
        size = os.path.getsize(c._f("00" + "0" * 62))
        c = SC.StemCache(path=d, cap_gb=100.0, min_free_gb=10.0)
        c._free = lambda: int(10e9) - size                         # one entry short of the floor
        assert c.evict() == size
        left = sorted(f for _, _, fs in os.walk(d) for f in fs if f.endswith(".npz"))
        assert [f[:2] for f in left] == ["01", "02"], left
        c._free = lambda: int(10e9)                                # floor met, cap met: nothing goes
        assert c.evict() == 0
        assert SC.StemCache(path=d, cap_gb=100.0, min_free_gb=1e9).evict() > 0   # an impossible floor: all go
        assert not [f for _, _, fs in os.walk(d) for f in fs if f.endswith(".npz")]
    finally:
        shutil.rmtree(d, ignore_errors=True)


def test_clarity_of_several_sections_reads_the_cache_and_matches_the_window_renders(monkeypatch):
    """listen --clarity of several sections (clarity.full_capture: one full render, cut into the sections) gives the
    same band powers with the cache off, cold and warm, and its mix is the render's premaster sample for sample.
    Against the old way (one window render per section, two bars of pre-roll) its analysis stays within what the
    window renders themselves get wrong on this project: they draw their own performance and miss what lies
    outside their two bars (measured here: masked share 0.05, stem level 0.3 dB, census share 0.05, crest 2.2 dB
    in the first section, the second identical; the same stems sounding and the same flags)."""
    import clarity as CL
    import soundfile as sf
    monkeypatch.setenv("SPECTRE_STEM_CACHE_MIN_FREE_GB", "0")    # a fuller disk evicts every entry before the warm run
    d = tempfile.mkdtemp(prefix="stemcache-clarity-")
    try:
        for seeds in ("per-track", "shared"):
            P = stack_project(seeds)
            fresh_process()
            _, m = ST.render(copy.deepcopy(P), quiet=True)
            pre = os.path.join(d, "v001.premaster.wav")
            sf.write(pre, m["_premaster"].T, ST.SR, subtype="FLOAT")
            secs = [(s["start"], s["end"]) for s in m["sections"]]
            runs = []
            for env in ("0", d, d):                                  # cache off, cold, warm
                monkeypatch.setenv("SPECTRE_STEM_CACHE", env)
                fresh_process()
                caught, cache, same = CL.full_capture(ST, copy.deepcopy(P), secs, pre)
                assert same, (seeds, env)
                runs.append(caught)
            assert cache.hits, "the warm run read nothing"         # (stages under 0.2 s are not stored)
            for other in runs[1:]:
                for (s0, l0, m0), (s1, l1, m1) in zip(runs[0], other):
                    assert np.array_equal(m0, m1) and s0.keys() == s1.keys() and l0.keys() == l1.keys()
                    assert all(np.array_equal(s0[k], s1[k]) for k in s0)
                    assert all(np.array_equal(l0[s][ly][1], l1[s][ly][1]) for s in l0 for ly in l0[s])
            roles = {n: CL.role_of(n, tr, set(ST.DRUM_TYPES)) for n, tr in ST._presets(P)["tracks"].items()}
            roles.update({"(reverb)": ("return", False), "(delay)": ("return", False), "(fx)": ("fx", False)})
            for (t0, t1), (st, ly, mix) in zip(secs, runs[0]):
                fresh_process()
                w = CL.window_capture(ST, copy.deepcopy(P), t0, t1)
                a = CL.analyse(w[0], roles, w[2], None, None, True, w[1])
                b = CL.analyse(st, roles, mix, None, None, True, ly)
                assert [x["name"] for x in a["stems"]] == [x["name"] for x in b["stems"]] and a["flags"] == b["flags"]
                for x, y in zip(a["stems"], b["stems"]):
                    assert abs(x["masked"] - y["masked"]) <= 0.1 and abs(x["level_db"] - y["level_db"]) <= 1.0, (x, y)
                for x, y in zip(a["census"], b["census"]):
                    assert abs(x["share"] - y["share"]) <= 0.1, (x, y)
                assert all(abs(a["crest_db"][k] - b["crest_db"][k]) <= 3.0 for k in a["crest_db"])
    finally:
        shutil.rmtree(d, ignore_errors=True)


if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_"):
            fn()
            print("ok", name)


def test_code_version_ignores_files_no_render_reads():
    """Workflow, check registry and genre check/workflow edits keep the cache; sound code and pools do not."""
    j = os.path.join
    assert not SC._sound_file(j("v2", "session.py")) and not SC._sound_file(j("checks", "master_checks.py"))
    assert not SC._sound_file(j("genres", "pop_rock", "checks.json"))
    assert not SC._sound_file(j("genres", "pop_rock", "workflow.json"))
    for rel in ("studio.py", "master.py", "bank.json", j("genres", "pop_rock", "pool.json"), "genres.json"):
        assert SC._sound_file(rel), rel


def test_render_and_master_import_nothing_the_key_ignores():
    """The exclusion holds only while the render and master code import nothing from NOT_SOUND_DIRS."""
    import subprocess
    eng = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "engine")
    code = ("import sys, os; sys.path.insert(0, %r); import studio, master, mixbus, bank, instruments, hand; "
            "bad = [m.__file__ for m in list(sys.modules.values()) if getattr(m, '__file__', None) and "
            "os.path.relpath(m.__file__, %r).split(os.sep)[0] in %r]; print(bad)") % (eng, eng, SC.NOT_SOUND_DIRS)
    out = subprocess.run([sys.executable, "-c", code], capture_output=True, text=True, check=True).stdout.strip()
    assert out == "[]", out
