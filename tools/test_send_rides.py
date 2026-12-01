"""Section automation of sends (`auto.<track>.sends`): a throw opens a track's send to a return for a window.
Run: python3 tools/test_send_rides.py"""
import json
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(HERE), "engine"))
import studio  # noqa: E402
from studio import SR  # noqa: E402


def project(sends=None, auto=None):
    P = {"title": "t", "bpm": 120, "seed": 1,
         "tracks": {"k": {"inst": {"type": "kitsnare"}, "humanize_ms": 0, "sends": sends or {}}},
         "patterns": {"p": {"bars": 1, "k": "x...x...x...x..."}},
         "arrangement": [{"name": "a", "bars": 1, "play": ["p"]},
                         {"name": "b", "bars": 1, "play": ["p"], **({"auto": auto} if auto else {})}],
         "mix": {"reverb": {"amount": 0}, "returns": {"echo": {"type": "delay", "beats": 0.5, "feedback": 0,
                                                              "return_db": 0, "hpf": 0, "lpf": 0}}},
         "master": {"glue": False, "sat": 0}}
    return P


def wet(P):
    stems = {}
    studio.render(json.loads(json.dumps(P)), quiet=True, stem_hook=lambda n, st: stems.__setitem__(n, np.array(st)))
    w = stems.get("(echo)")
    return np.zeros((2, 1)) if w is None else np.abs(w).max(0)


def rms(x, a, b):
    seg = x[int(a * SR):int(b * SR)]
    return float(np.sqrt(np.mean(seg ** 2))) if len(seg) else 0.0


def test_a_throw_opens_the_send_only_in_its_window():
    # 120 bpm: a beat is 0.5 s; section b starts at 2.0 s. The throw: beats 2-3 of b (3.0-3.5 s), the echo half a beat (0.25 s) later.
    w = wet(project(auto={"k": {"sends": {"echo": [[2, 3, 1.0]]}}}))
    assert rms(w, 0.0, 3.2) < 1e-5, "the send was open outside the throw"
    assert rms(w, 3.25, 3.75) > 1e-3, "the throw sent nothing"
    full = wet(project(sends={"echo": 1.0}))
    r = rms(w, 3.3, 3.7) / rms(full, 3.3, 3.7)   # the full send also carries the 2.5 s hit's tail: within 5%
    assert 0.95 < r < 1.05, f"the throw's echo is not the full send's ({r:.3f})"


def test_a_number_holds_for_the_section_and_static_returns_after():
    w = wet(project(sends={"echo": 0.25}, auto={"k": {"sends": {"echo": 0}}}))
    assert rms(w, 0.2, 2.2) > 1e-4, "the static send was lost in section a"
    assert rms(w, 2.3, 4.0) < 1e-5, "the section's 0 did not close the send"


def test_bad_rides_are_refused():
    for bad in ({"k": {"sends": {"nowhere": 1.0}}}, {"k": {"sends": {"echo": [[0, 1]]}}}):
        try:
            wet(project(auto=bad))
            raise AssertionError(f"accepted {bad}")
        except ValueError:
            pass


if __name__ == "__main__":
    for n, f in list(globals().items()):
        if n.startswith("test_"):
            f()
            print("ok", n)
