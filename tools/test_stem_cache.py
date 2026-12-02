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
