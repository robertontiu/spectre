"""A render's audio never depends on what the same process rendered before it (2026-12-02). studio.render() starts
from a fresh process's state (studio.reset_render_state: the shared random stream reseeded, the cymbal washes, clap
counts and named streams emptied, the memo caches keyed by rounded values cleared), so a window render run twice
with other renders in between, or after a check that rendered something else, is bit-identical; a full render
likewise. And the stem cache carries the hand claps' call counts with the rest of the state, so a render that reads
one clap track from the cache and plays another with the same sound is sample-identical to a fresh one.
Run: python3 tools/test_render_determinism.py (or pytest)"""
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
    """engine-test cut to three short sections, plus two rides sharing one wash, a hand clap and a nylon guitar
    (the state the instruments carry from track to track: the shared stream, the washes, the clap counts, the
    guitar's named stream)."""
    P = json.load(open(os.path.join(REPO, "examples", "engine-test.json")))
    P["arrangement"] = [dict(s, bars=2) for s in P["arrangement"][:3]]
    for pat in P["patterns"].values():
        if "kick" in pat:
            pat["ride"] = "x.x.x.x.x.x.x.x.x.x.x.x.x.x.x.x."
            pat["hc"] = "....x.......x.......x.......x..."
    P["tracks"]["ride"] = {"inst": {"type": "kitride", "decay": 2.5}, "gain_db": -6}
    P["tracks"]["ride2"] = {"inst": {"type": "kitride", "decay": 2.5}, "gain_db": -9, "pan": 0.3}
    P["tracks"]["hc"] = {"inst": {"type": "handclap"}, "gain_db": -8}
    P["seeds"] = seeds
    return P


def render(P, window=None, pre_roll=None, cache=None):
    mix, meta = ST.render(copy.deepcopy(P), quiet=True, window=window, pre_roll=pre_roll, cache=cache)
    return np.array(meta["_premaster"]), np.array(mix)


def same(a, b, what):
    for x, y, part in zip(a, b, ("premaster", "mix")):
        assert x.shape == y.shape and np.array_equal(x, y), \
            f"{what}: {part} differs (max {np.abs(x - y).max() if x.shape == y.shape else x.shape}"


def disturb():
    """What another render or check leaves behind in the process."""
    I.RNG.standard_normal(12345)
    I._wash(("ride", 2.5, 1.0), 4410, 350, 15000, 2.5, 0.35, 12)
    I._HC_CALLS[("x", 1, 0)] = 7


def check_mode(seeds):
    P = project(seeds)
    other = project(seeds)
    other["bpm"] = 97
    other["tracks"]["ride"]["inst"]["decay"] = 3.5
    sec = ST.performed(copy.deepcopy(P))[2][2]
    w = (sec[1]["start"], sec[2]["end"])
    a = render(P, window=w)
    render(other)                                     # a full render of another project in between
    b = render(P, window=w)
    same(a, b, f"{seeds}: window after another render")
    render(other, window=(0.5, 3.0))                  # another window
    disturb()
    same(a, render(P, window=w), f"{seeds}: window after another window and a disturbed process")
    full = render(P)
    render(P, window=w)
    disturb()
    same(full, render(P), f"{seeds}: full render after a window render")


def test_shared_seeds_order_independent():
    check_mode("shared")


def test_per_track_seeds_order_independent():
    check_mode("per-track")


def test_reset_is_a_fresh_process():
    """reset_render_state leaves the process as instruments.py's import leaves it."""
    disturb()
    ST.reset_render_state()
    fresh = np.random.default_rng(1234)
    assert I.RNG.bit_generator.state == fresh.bit_generator.state
    assert not I._WASH and not I._HC_CALLS and not I._AG_RNG


def test_stem_cache_carries_clap_counts():
    """Two clap tracks with one sound: the second continues the first's call count. When the first comes from the
    cache and the second plays (its pattern changed), the count the first left must be restored."""
    P = project("shared")
    for pat in P["patterns"].values():
        if "hc" in pat:
            pat["hc2"] = "..x.......x.......x.......x....."
    P["tracks"]["hc2"] = {"inst": {"type": "handclap"}, "gain_db": -10, "pan": -0.3}
    Q = copy.deepcopy(P)
    for pat in Q["patterns"].values():
        if "hc2" in pat:
            pat["hc2"] = "......x.......x.......x.......x."
    d = tempfile.mkdtemp(prefix="render-determinism-")
    try:
        render(P, cache=SC.StemCache(path=d, min_sec=0.0))
        c = SC.StemCache(path=d, min_sec=0.0)
        got = render(Q, cache=c)
        assert ("track", "hc") in c.hits and ("track", "hc2") in c.misses, (c.hits, c.misses)
        same(got, render(Q), "clap count through the stem cache")
    finally:
        shutil.rmtree(d, ignore_errors=True)


def test_render_memo():
    """checks.cache.render_memo: computed once per key, read back through JSON (hit == miss), bounded per name."""
    from checks import cache as CC

    class Ctx:
        sdir = tempfile.mkdtemp(prefix="render-memo-")
    calls = []

    def fn(v):
        def run():
            calls.append(v)
            return {"x": np.float32(0.1) * v, "t": (1, 2)}
        return run
    try:
        a = CC.render_memo(Ctx, "t", ["p", 0.0, 1.0], fn(1))
        b = CC.render_memo(Ctx, "t", ["p", 0.0, 1.0], fn(1))
        assert a == b and calls == [1] and a["t"] == [1, 2]
        for i in range(CC.MEMO_KEEP + 3):
            CC.render_memo(Ctx, "t", ["q", i], fn(i))
        d = os.path.join(Ctx.sdir, ".v2", "checks", "memo", "t")
        assert len(os.listdir(d)) == CC.MEMO_KEEP
    finally:
        shutil.rmtree(Ctx.sdir, ignore_errors=True)


if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_"):
            fn()
            print("ok", name)
