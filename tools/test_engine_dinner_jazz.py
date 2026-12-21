"""Engine gaps from sessions 036-038 (three jazz_swing_combo dinner songs).

G1  groove.tools_match_form: a brushed own ride (jazzride with its stick ping turned down) may sound in a `brushes`
    section; a stick ride still may not.
Run: python3 -m pytest -q tools/test_engine_dinner_jazz.py"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "engine"))
import checks as CK  # noqa: E402,F401  (imports the genre modules)
from checks import config as CF  # noqa: E402
from checks import registry as RG  # noqa: E402
from checks.ctx import Ctx  # noqa: E402

G = "jazz_swing_combo"


def _ctx(L):
    base = {"brief": {"genre": G, "proposed": {"bpm": 120, "key": "C major"}}}
    base.update({k: {} for k in ("harmony", "melody", "parts", "performance", "detail", "mix", "master")})
    base.update(L)
    c = Ctx(None, layers=base, genre=G)
    c.c["wf"] = None
    return c


def _ride(tools, **inst):
    r = RG.get("groove.tools_match_form").fn(
        _ctx({"palette": {"tracks": {"ride": {"inst": dict(type="jazzride", **inst), "role": "cymbals"}}},
              "groove": {"patterns": {"r": {"bars": 1, "ride": "3...3...3...3..."}}},
              "form": {"arrangement": [{"name": "A", "bars": 4, "play": ["r"]}],
                       "marks": {"sections": {"A": {"drum_tools": tools}}}}}),
        "groove", CF.effective("groove.tools_match_form", "groove", G)["params"])
    return r


def test_g1_stick_ride_fails_and_brushed_ride_passes_in_a_brushes_section():
    assert _ride("brushes")["fail"]
    assert _ride("brushes", ping=0.5)["fail"]
    assert not _ride("brushes", ping=0.2)["fail"]
    assert not _ride("sticks")["fail"]
