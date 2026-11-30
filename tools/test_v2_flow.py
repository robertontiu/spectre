"""Tests for the v2 flow: merges, the queue, caps, the resolver, input packs and lead modes (docs/V2.md 2.1, 7, 9, 12).

    python3 -m pytest tools/test_v2_flow.py -q        (or: python3 tools/test_v2_flow.py)

Every test works in a temporary sessions root; nothing renders. The vocal_ready export test writes a MIDI file only.
"""
import copy
import json
import os
import sys
import tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "engine"))

from v2 import library as L  # noqa: E402
from v2 import workflow as W  # noqa: E402

JAZZ = W.load("jazz_swing_combo")


def _wf(steps, merge=(), skip=(), bass="groove", loops=(), priority=(), light=(), either=()):
    """A synthetic workflow from a V2 2.2 row."""
    return {"genre": "t", "steps": ["brief"] + list(steps) + ["mix", "holistic", "master"],
            "merge": [{"id": k, "steps": v} for k, v in merge], "skip": list(skip), "light": list(light),
            "either_order": [list(p) for p in either], "loops_back": list(loops), "priority": [list(t) for t in priority],
            "bass": bass, "models": {"creative": "opus", "reviewer": "sonnet", "resolver": "opus"}}


# ---------------------------------------------------------------- merges (V2 2.1, 2.2)

ROWS = {
    "techno": _wf(["loop", "form", "dx"], [("loop", ["palette", "groove", "harmony"]), ("dx", ["detail", "performance"])],
                  skip=["melody", "parts"], light=["harmony"]),
    "trance": _wf(["song", "palette", "groove", "parts", "form", "detail", "performance"], [("song", ["harmony", "melody"])],
                  light=["performance"]),
    "psytrance": _wf(["loop", "pm", "form", "detail"], [("loop", ["palette", "groove"]), ("pm", ["palette", "melody"])],
                     skip=["harmony", "parts", "performance"],
                     loops=[{"from": "groove", "to": "loop", "mutual": True}]),
    "dubstep": _wf(["palette", "loop", "harmony", "form", "detail"], [("loop", ["groove", "melody"])],
                   skip=["parts", "performance"], light=["harmony"]),
    "hiphop": _wf(["loop", "groove", "form", "performance", "detail"], [("loop", ["palette", "harmony", "melody"])],
                  skip=["parts"], either=[("loop", "groove")]),
    "latin_pop": _wf(["gh", "melody", "form", "pa", "performance", "detail"],
                     [("gh", ["groove", "harmony"]), ("pa", ["palette", "parts"])], either=[("gh", "melody")]),
    "cinematic": _wf(["palette", "song", "form", "ag", "performance", "detail"],
                     [("song", ["harmony", "melody"]), ("ag", ["parts", "groove"])], bass="parts"),
    "joc": _wf(["melody", "harmony", "ga", "form", "performance"], [("ga", ["groove", "parts"])],
               skip=["detail", "palette"], bass="parts"),
}


def test_every_v2_row_validates():
    for name, wf in ROWS.items():
        assert W.validate(wf) == [], (name, W.validate(wf))


def test_jazz_workflow_still_valid():
    assert W.validate(JAZZ, folder="jazz_swing_combo") == []
    assert W.unit_ids(JAZZ)[0] == "brief" and W.steps_run_cap(JAZZ) == 22


def test_merged_unit_owns_every_member_layer():
    u = W.unit(ROWS["techno"], "dx")
    assert u["layers"] == ["performance", "detail"] or sorted(u["layers"]) == ["detail", "performance"]
    u = W.unit(ROWS["latin_pop"], "pa")
    assert sorted(u["layers"]) == ["palette", "parts"]


def test_step_in_two_merges_only():
    wf = ROWS["psytrance"]
    assert W.units_of(wf, "palette") == ["loop", "pm"] and W.unit_of(wf, "palette") == "loop"
    bad = _wf(["loop", "palette", "form", "detail"], [("loop", ["palette", "groove"])], skip=["harmony", "parts",
              "performance", "melody"])
    assert any("runs twice" in e for e in W.validate(bad))


def test_merge_rejections():
    assert L.check_merge("song", ["harmony", "groove"])               # Song is exact
    assert L.check_merge("loop", ["palette", "parts"])                # Loop: parts not allowed
    assert L.check_merge("loop", ["groove"])                          # one step is not a merge
    assert L.check_merge("big", ["palette", "groove", "melody", "harmony"])  # four steps
    assert L.check_merge("mx", ["mix", "detail"])                     # the fixed tail never merges
    assert L.check_merge("harmony", ["harmony", "melody"])            # a step id is not a merge id
    assert L.check_merge("Bad-Id", ["groove", "harmony"])
    assert L.check_merge("gg", ["groove", "groove"])
    assert L.check_merge("gh", ["groove", "harmony"]) == []
    assert L.check_merge("loop", ["groove", "melody"]) == []


def test_resolver_model_is_opus_or_fable():
    wf = copy.deepcopy(JAZZ)
    wf["models"]["resolver"] = "sonnet"
    assert any("resolver" in e for e in W.validate(wf))
    wf["models"]["resolver"] = "fable"
    assert W.validate(wf) == []
