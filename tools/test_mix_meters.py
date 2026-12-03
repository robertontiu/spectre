"""The render's meters in the meta (studio.StemMeter: envelopes, K-weighted envelopes and unclipped peaks of every
track, bus and return) and the mix checks that read them. Small real renders, a few seconds each.
Run: python3 -m pytest -q tools/test_mix_meters.py"""
import json
import os
import sys

import numpy as np
import pytest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(HERE), "engine"))
import studio  # noqa: E402
import checks as CK  # noqa: E402,F401  (registers every check)
from checks import audio as A  # noqa: E402
from checks import config as CF  # noqa: E402
from checks import registry as RG  # noqa: E402


def project(sends=None, auto=None, buses=None, bus=None):
    P = {"title": "t", "bpm": 120, "seed": 1,
         "tracks": {"k": {"inst": {"type": "kitsnare"}, "humanize_ms": 0, "sends": sends or {}}},
         "patterns": {"p": {"bars": 1, "k": "x...x...x...x..."}},
         "arrangement": [{"name": "a", "bars": 1, "play": ["p"]},
                         {"name": "b", "bars": 1, "play": ["p"], **({"auto": auto} if auto else {})}],
         "mix": {"reverb": {"amount": 0}, "returns": {"echo": {"type": "delay", "beats": 0.5, "feedback": 0,
                                                              "return_db": 0, "hpf": 0, "lpf": 0}}},
         "master": {"glue": False, "sat": 0}}
    if buses:
        P["buses"] = buses
        P["tracks"]["k"]["bus"] = bus
    return P


def render(P):
    mix, meta = studio.render(json.loads(json.dumps(P)), quiet=True)
    return meta


def seg(env, hop, a, b):
    e = np.asarray(env, float)[int(a / hop):int(b / hop)]
    return float(np.sqrt(np.mean(e ** 2))) if len(e) else 0.0


class C:
    """Just enough of a check context for the checks that read a render's meta and premaster."""
    def __init__(self, meta, premaster):
        self._meta, self.premaster = meta, premaster
        self.render = {"ver": "v001", "wav": "/nonexistent.wav", "premaster": "/nonexistent.pre.wav"}

    def meta(self):
        return self._meta

    def _once(self, key, fn):
        return fn()


# ---------------------------------------------------------------- the meta (G9)

def test_a_ride_shows_in_the_return_envelope_only_in_its_window():
    # 120 bpm: section b starts at 2.0 s; the throw opens beats 2-3 of b (3.0-3.5 s), the echo a half beat later
    meta = render(project(auto={"k": {"sends": {"echo": [[2, 3, 1.0]]}}}))
    hop = meta["rms_hop"]
    for key in ("returns_rms", "buses_rms", "k_rms", "peaks_db"):
        assert key in meta, f"the meta has no {key}"
    env = meta["returns_rms"].get("(echo)")
    assert env is not None, "the named return has no envelope"
    assert seg(env, hop, 0.0, 3.1) < 1e-5, "the return sounds outside the throw"
    assert seg(env, hop, 3.3, 3.7) > 1e-3, "the throw does not show in the return's envelope"
    ke = meta["k_rms"]["returns"]["(echo)"]
    assert seg(ke, hop, 3.3, 3.7) > 1e-3 and seg(ke, hop, 0.0, 3.1) < 1e-5
    assert meta["peaks_db"]["returns"]["(echo)"] is not None and meta["peaks_db"]["tracks"]["k"] is not None


def test_a_bus_over_0_dbfs_fails_headroom():
    # the bus "hot" peaks some 30 dB over full scale (floats do not clip), "trim" brings it back under the premaster
    buses = {"hot": {"gain_db": 40, "bus": "trim"}, "trim": {"gain_db": -40}}
    P = project(buses=buses, bus="hot")
    mix, meta = studio.render(json.loads(json.dumps(P)), quiet=True)
    pre = meta.pop("_premaster", None)
    pre = mix if pre is None else pre
    assert float(np.abs(pre).max()) < 1.0, "the fixture's premaster clips: the test would not isolate the bus"
    assert meta["peaks_db"]["buses"]["hot"] > 20 and meta["peaks_db"]["buses"]["trim"] < 0
    p = CF.effective("mix.headroom", "mix", None)["params"]
    orig = A.audio
    A.audio = lambda ctx, which="premaster": ctx.premaster
    try:
        r = RG.get("mix.headroom").fn(C(meta, pre), "mix", p)
    finally:
        A.audio = orig
    assert r["fail"], r
    assert any("bus hot" in i for i in r["items"]), r
    assert not any("trim" in i for i in r["items"]), r


def test_silence_exits_reach_the_returns_envelope():
    # an exit silence of 2 beats at the end of section a: the return's tail (fed in a) is gated like the mix
    P = project(sends={"echo": 1.0})
    P["arrangement"][0]["exit"] = {"silence": 2}
    meta = render(P)
    hop = meta["rms_hop"]
    env = meta["returns_rms"]["(echo)"]
    assert seg(env, hop, 1.05, 1.95) < 1e-5, "the return's envelope ignores the silence exit"
    assert seg(env, hop, 0.3, 0.9) > 1e-3


if __name__ == "__main__":
    sys.exit(pytest.main([__file__, "-q"]))
