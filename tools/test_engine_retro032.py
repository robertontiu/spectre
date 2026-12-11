"""Engine gaps from the 032-two-hearts retro (the checks, the nai and ney, the ears, the frame drum):

G3  melody.form_sparseness: game_loop melody R1 (a sparse theme) counted per form, the last phrase's rest only up to
    the form's end; the reviewer counted it by hand twice.
G12 performance.long_note_motion reads a stack's layer instruments (a lead on `layers: [...]` has no track inst) and
    counts a model that moves held notes by itself (the nai's delayed vibrato and breath).

The melodies are 032's own round-1 and round-2 lines (tries/song/7 and 9).
Run: python3 -m pytest -q tools/test_engine_retro032.py"""
import copy
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "engine"))
from checks import config as CF  # noqa: E402
from checks import registry as RG  # noqa: E402
from checks import music  # noqa: E402,F401  (registers the music checks)
from checks.ctx import Ctx  # noqa: E402


def _fn(cid):
    return RG.get(cid).fn


def _params(cid, genre=None, **over):
    p = CF.base()["checks"][cid]["params"] if genre is None else CF.effective(cid, "melody", genre)["params"]
    return dict(copy.deepcopy(p), **over)


FLUTE = {"flute": {"layers": [{"name": "pipe", "inst": {"type": "nai", "breath": 0.08, "vibrato": 0.1},
                               "role": "lead"}], "role": "lead"}}


def _ctx(melody, tracks=FLUTE, form=None):
    L = {"brief": {"genre": "game_loop", "proposed": {"bpm": 92, "key": "D dorian"}},
         "palette": {"tracks": copy.deepcopy(tracks)},
         "harmony": {}, "melody": melody, "groove": {}, "form": form or {}, "parts": {}, "performance": {}, "detail": {},
         "mix": {}, "master": {}}
    c = Ctx(None, layers=L, genre=None)
    c.c["wf"] = None
    return c


def _mel(theme, contrast):
    return {"patterns": {"mTheme": {"bars": 8, "flute": theme}, "mContrast": {"bars": 8, "flute": contrast}},
            "marks": {"on": {"mTheme": "theme", "mContrast": "contrast"}, "mode": "D dorian"}}


# 032 round 1 (tries/song/7): the contrast theme sounds in 6 of 8 bars
R1_THEME = "4:A4:3 7:C5:1 8:D5:6 14:C5:1 15:B4:1 16:A4:8 68:A4:3 71:C5:1 72:D5:6 78:C5:1 79:D5:1 80:E5:6 86:D5:2 88:C5:8"
R1_CONTRAST = "4:E4:6 10:G4:2 12:A4:4 16:G4:12 28:F4:4 32:E4:8 66:A4:8 74:C5:2 76:D5:12 88:C5:2 90:B4:6 96:A4:10"
# 032 round 2 (tries/song/9): the last phrase of each form runs to 2 sixteenths before the form's end
R2_THEME = ("36:A4:3 39:C5:1 40:D5:6 46:C5:1 47:B4:1 48:A4:8 100:A4:3 103:C5:1 104:D5:6 110:C5:1 111:D5:1 112:E5:6 "
            "118:D5:2 120:C5:6")
R2_CONTRAST = "36:E4:6 42:G4:2 44:A4:4 48:G4:10 58:F4:2 60:E4:4 100:A4:6 106:C5:2 108:D5:12 120:C5:2 122:B4:4"


# ------------------------------------------------------------------ G3: melody.form_sparseness

def test_g3_round1_contrast_sounds_in_too_many_bars():
    fs = _fn("melody.form_sparseness")
    r = fs(_ctx(_mel(R1_THEME, R1_CONTRAST)), "melody", _params("melody.form_sparseness", "game_loop"))
    assert r["fail"] and r["value"] == 0.75
    assert any("mContrast sounds in 6 of 8 bars (~4.75 bars by duration)" in i for i in r["items"]), r["items"]
    assert not any(i.startswith("mTheme") for i in r["items"]), r["items"]


def test_g3_round2_last_rest_counted_to_the_forms_end():
    fs = _fn("melody.form_sparseness")
    r = fs(_ctx(_mel(R2_THEME, R2_CONTRAST)), "melody", _params("melody.form_sparseness", "game_loop"))
    assert r["fail"], r
    it = [i for i in r["items"] if i.startswith("mContrast")]
    assert it == ["mContrast bars 7-8: the last phrase (26 sixteenths) is followed by only 2 sixteenths of rest up to "
                  "the form's end; at least 13 wanted"], r["items"]
    assert any(i.startswith("mTheme bars 7-8: the last phrase (26 sixteenths)") for i in r["items"]), r["items"]


def test_g3_a_sparse_theme_passes_and_the_check_is_a_game_loop_warn():
    fs = _fn("melody.form_sparseness")
    ok = _mel("4:A4:4 8:D5:8 16:A4:8", "4:E4:6 10:G4:2 12:A4:4 16:G4:12 66:A4:8 74:C5:2 76:D5:12")
    r = fs(_ctx(ok), "melody", _params("melody.form_sparseness", "game_loop"))
    assert not r.get("fail"), r
    assert CF.base()["checks"]["melody.form_sparseness"]["severity"] == "off"
    assert CF.effective("melody.form_sparseness", "melody", "game_loop")["severity"] == "warn"
    # a phrase over 4 bars is named
    long = _mel(" ".join(f"{i * 4}:A4:4" for i in range(20)), "0:E4:4")
    r = fs(_ctx(long), "melody", _params("melody.form_sparseness", "game_loop"))
    assert any("a phrase of 5.00 bars against a limit of 4" in i for i in r["items"]), r["items"]


# ------------------------------------------------------------------ G12: long_note_motion reads a stack's instruments

def test_g12_a_nai_in_layers_moves_its_long_notes():
    lnm = _fn("performance.long_note_motion")
    mel = {"patterns": {"mTheme": {"bars": 8, "flute": "4:A4:12 32:D5:16 68:C5:12 96:A4:16"}}}   # 4 long notes
    p = _params("performance.long_note_motion")
    form = {"arrangement": [{"name": "a", "bars": 8, "play": ["mTheme"]}]}
    r = lnm(_ctx(mel, form=form), "performance", p)
    assert not r.get("fail") and r["value"] == 1.0, r                     # 032 read 0.133 here: the layer unseen
    # the same nai with its vibrato and breath zeroed does not move them; an explicit swell on a layer does
    still = copy.deepcopy(FLUTE)
    still["flute"]["layers"][0]["inst"].update(vibrato=0, breath=0)
    assert lnm(_ctx(mel, still, form), "performance", p)["fail"]
    still["flute"]["layers"].append({"name": "air", "inst": {"type": "noise", "swell": 0.3}})
    assert not lnm(_ctx(mel, still, form), "performance", p).get("fail")
    # a plain track inst of a model with its own vibrato counts too (it played before only when vibrato was spelled)
    assert not lnm(_ctx(mel, {"flute": {"inst": {"type": "nai"}, "role": "lead"}}, form), "performance",
                      p).get("fail")
