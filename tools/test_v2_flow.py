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


# ---------------------------------------------------------------- bass split by kind (folk-for-trap)

from v2 import layers as LY  # noqa: E402

SPLIT = {"default": "parts", "by_role": {"808": "groove", "sub": "groove"}}


def test_bass_split_validates_and_single_home_still_does():
    wf = copy.deepcopy(ROWS["joc"])
    wf["bass"] = SPLIT
    assert W.validate(wf) == []
    assert W.validate(ROWS["joc"]) == []
    for bad in ({"by_role": {"808": "groove"}}, {"default": "parts"}, {"default": "parts", "by_role": {"kick": "groove"}},
                {"default": "parts", "by_role": {"808": "detail"}}, {"default": "parts", "by_type": {"808": "groove"},
                                                                     "x": 1}):
        w2 = copy.deepcopy(wf)
        w2["bass"] = bad
        assert W.validate(w2), bad
    w2 = copy.deepcopy(ROWS["joc"])
    w2["skip"] = ["detail", "palette"]
    w2["bass"] = {"default": "parts", "by_role": {"808": "harmony"}}
    assert W.validate(w2) == []
    assert "groove" in W.describe(wf)


def _bass_layers(groove_parts, parts_parts):
    pal = {"tracks": {"k": {"inst": {"type": "kick"}, "role": "kick"},
                      "b808": {"inst": {"type": "808"}, "role": "808"},
                      "db": {"inst": {"type": "upright"}, "role": "bass"}}}
    return {"brief": {"genre": "t"}, "palette": pal, "harmony": {"bpm": 90, "key": "Am"},
            "groove": {"patterns": {"g": groove_parts}}, "parts": {"patterns": {"a": parts_parts}},
            "form": {"arrangement": [{"name": "A", "bars": 1, "play": ["g", "a"]}]}}


def test_bass_split_ownership():
    ok = _bass_layers({"k": "x...", "b808": "A1:4"}, {"db": "A2:4"})
    errs, _ = LY.validate(ok, tempo_layer="harmony", bass=SPLIT)
    assert errs == [], errs
    bad = _bass_layers({"k": "x...", "db": "A1:4"}, {"b808": "A2:4"})
    errs, _ = LY.validate(bad, tempo_layer="harmony", bass=SPLIT)
    assert len([e for e in errs if "plays the bass" in e]) == 2, errs
    errs, _ = LY.validate(ok, tempo_layer="harmony", bass="parts")   # single home: the 808 in groove is an error
    assert any("b808" in e for e in errs)
    assert LY.bass_home(SPLIT, {"role": "808", "inst": {"type": "808"}}) == "groove"
    assert LY.bass_home(SPLIT, {"role": "bass", "inst": {"type": "upright"}}) == "parts"
    assert LY.bass_home("groove", {"role": "bass"}) == "groove"
