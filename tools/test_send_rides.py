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


def _layers(returns=None):
    """A layered project (engine/v2/layers.py): Detail writes a throw into 'echo' before Mix built it (029, I6)."""
    mix = {"reverb": {"amount": 0}}
    if returns:
        mix["returns"] = returns
    return {"palette": {"tracks": {"k": {"inst": {"type": "kitsnare"}}}},
            "harmony": {"bpm": 120, "key": "C"},
            "groove": {"patterns": {"p": {"bars": 1, "k": "x...x...x...x..."}}},
            "performance": {"tracks": {"k": {"humanize_ms": 0}}},
            "form": {"arrangement": [{"name": "a", "bars": 1, "play": ["p"]}, {"name": "b", "bars": 1, "play": ["p"]}]},
            "detail": {"sections": {"b": {"auto": {"k": {"sends": {"echo": [[2, 3, 1.0]]}}}}}},
            "mix": {"mix": mix},
            "master": {"master": {"glue": False, "sat": 0}}}


def test_a_ride_into_a_return_mix_has_not_built_is_pending():
    """G2 (029): a send ride into a return no layer defines yet merges and renders with a notice (the ride left out),
    is an error only at validate(complete=True), and sounds once Mix adds the return."""
    from v2 import layers as LY
    lay = _layers()
    errs, warns = LY.validate(lay, tempo_layer="harmony")
    assert not errs and any("auto.k.sends.echo" in w and "pending" in w for w in warns), (errs, warns)
    P, notices = LY.merge(lay, tempo_layer="harmony")
    assert any("auto.k.sends.echo" in n for n in notices)
    assert "auto" not in P["arrangement"][1], P["arrangement"][1]
    w = wet(P)                                    # renders: no return, nothing sent
    assert rms(w, 0.0, 4.0) < 1e-6
    errs, _ = LY.validate(lay, tempo_layer="harmony", complete=True)
    assert any(e.startswith("detail:") and "auto.k.sends.echo" in e and "(mix)" in e for e in errs), errs
    lay = _layers(returns=project()["mix"]["returns"])
    assert LY.validate(lay, tempo_layer="harmony", complete=True)[0] == []
    P, notices = LY.merge(lay, tempo_layer="harmony")
    assert P["arrangement"][1]["auto"] == {"k": {"sends": {"echo": [[2, 3, 1.0]]}}}
    w = wet(P)
    assert rms(w, 0.0, 3.2) < 1e-5 and rms(w, 3.25, 3.75) > 1e-3, "the ride does not sound once the return exists"


if __name__ == "__main__":
    for n, f in list(globals().items()):
        if n.startswith("test_"):
            f()
            print("ok", n)
