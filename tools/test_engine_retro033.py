"""Engine gaps from the 033-snow-globe retro (chamber_score):

G1  melody.phrase_rests runs at Performance's gate too (performance articulation can lengthen a phrase-final note
    over the rest that ended the phrase) and lists every line over the limit, not only the longest.
G3  the ears (listen --clarity, --phone) compare with the brief strand's target curve, as the master does: master
    listen_target, the --strand argument Ctx.listen_job passes, and the phone listen's target.
G4  chamber_score's spectrum.target_dev configuration: master top_db 4; mix +-4 dB up to 4 kHz, +-6 dB above, no
    top-end deficit clause (mix.chamber_score.R2, master.general.R4 configured).
G6  events.highlight_drought skips while form's play lists name patterns no layer defines yet (Form before Parts).

G2 and G5 (the queue) are in tools/test_v2_flow.py.
Run: python3 -m pytest -q tools/test_engine_retro033.py"""
import argparse
import json
import os
import sys

import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "engine"))
from checks import config as CF  # noqa: E402
from checks import registry as RG  # noqa: E402
from checks import music  # noqa: E402,F401  (registers the music checks)
from checks import audio as AU  # noqa: E402
from checks.ctx import Ctx  # noqa: E402
import master as MA  # noqa: E402


def _fn(cid):
    return RG.get(cid).fn


def _layers(genre="x", strand=None, **over):
    b = {"genre": genre, "proposed": {"bpm": 120, "key": "C major"}}
    if strand:
        b["strand"] = strand
    L = {"brief": b, "palette": {"tracks": {"lead": {"inst": {"type": "sax"}, "role": "lead"}}},
         "harmony": {}, "melody": {}, "groove": {}, "form": {}, "parts": {}, "performance": {}, "detail": {},
         "mix": {}, "master": {}}
    for k, v in over.items():
        L[k] = dict(L.get(k, {}), **v)
    return L


def _ctx(L, genre=None, sdir=None):
    c = Ctx(sdir, layers=L, genre=genre)
    c.c["wf"] = None
    return c


# ---------------------------------------------------------------------------------------------------------- G1
# four 4-bar phrases per section, each ending on a note at step 58 of its bar group and a one-beat rest
PHRASES = " ".join(f"{b * 64 + i * 2}:{n}:2" for b in range(4) for i, n in enumerate(["C5", "D5", "E5", "D5"] * 7 + ["C5", "D5"]))
MEL = {"patterns": {"mA": {"bars": 16, "lead": PHRASES}, "mB": {"bars": 16, "lead": PHRASES}}}
FORM = {"arrangement": [{"name": "A", "bars": 16, "play": ["mA"]}, {"name": "B", "bars": 16, "play": ["mB"]}]}


def _art(len16):
    """performance articulate: every phrase-final note held len16 sixteenths."""
    return {p: {"lead": {str(b * 64 + 58): {"len": len16} for b in range(4)}} for p in ("mA", "mB")}


def test_g1_phrase_rests_runs_at_performance():
    assert "melody.phrase_rests" in CF.ids_for(["performance"], "chamber_score", None)
    assert "melody.phrase_rests" in CF.ids_for(["melody"], "chamber_score", None)
    # techno's hook is a continuous loop: off at Melody, and so at Performance too
    assert CF.effective("melody.phrase_rests", "performance", "techno")["severity"] == "off"
    assert CF.effective("melody.phrase_rests", "performance", "chamber_score")["severity"] == "error"


def test_g1_held_phrase_ends_fail_and_every_line_is_listed():
    pr, P = _fn("melody.phrase_rests"), CF.effective("melody.phrase_rests", "performance", "chamber_score")["params"]
    r = pr(_ctx(_layers(melody=MEL, form=FORM)), "performance", P)
    assert not r["fail"] and r["value"] == 3.75
    # the performer holds each phrase's last note over its rest: the phrases run together in both sections
    r = pr(_ctx(_layers(melody=MEL, form=FORM, performance={"articulate": _art(6)})), "performance", P)
    assert r["fail"] and r["value"] == 16.0
    assert len(r["items"]) == 2 and {i.split(" ")[0] for i in r["items"]} == {"A", "B"}
    assert all(i.endswith("16.00 bars") for i in r["items"])
    # shortened instead, the rests survive
    r = pr(_ctx(_layers(melody=MEL, form=FORM, performance={"articulate": _art(1)})), "performance", P)
    assert not r["fail"]


# ---------------------------------------------------------------------------------------------------------- G3
def test_g3_listen_target_follows_the_strand():
    assert MA.listen_target("chamberscore", "piano") == ("chamberscore_piano", "piano", None)
    assert MA.listen_target("chamberscore") == ("chamberscore_ref", None, None)
    t, st, why = MA.listen_target("chamberscore", "nope")
    assert t == "chamberscore_ref" and st is None and "nope" in why


def _render(tmp_path):
    d = tmp_path / "renders"
    d.mkdir()
    for ext in (".wav", ".premaster.wav", ".meta.json", ".project.json"):
        (d / ("v001" + ext)).write_text("x")
    return {"ver": "v001", "wav": str(d / "v001.wav"), "premaster": str(d / "v001.premaster.wav"),
            "meta": str(d / "v001.meta.json"), "project": str(d / "v001.project.json"), "master_report": None}


def test_g3_listen_job_passes_the_strand(tmp_path):
    rr = _render(tmp_path)

    def job(strand, mode):
        c = _ctx(_layers("chamber_score", strand), genre="chamber_score", sdir=str(tmp_path))
        c.c["render"] = rr
        return c.listen_job(mode)
    for mode in ("clarity", "phone"):
        tag, _, args, _ = job("piano", mode)
        i = args.index("--strand")
        assert args[i + 1] == "piano" and args[args.index("--genre") + 1] == "chamberscore"
        tag0, _, args0, _ = job(None, mode)
        assert "--strand" not in args0 and tag0 != tag   # a run on the genre's own target is not reused
    tag, _, args, _ = job("piano", "ride")
    assert "--strand" not in args


def test_g3_phone_listen_prints_the_strand_target(capsys):
    import ear
    sr = ear.SR
    rng = np.random.default_rng(3)
    y = (rng.standard_normal((sr * 4, 2)) * 0.05).astype(np.float32)
    meta = {"bpm": 120, "sections": [{"name": "A", "start": 0.0, "end": 4.0}]}
    ns = argparse.Namespace(genre="chamberscore", strand="piano", section=None, bars=None)
    ear.phone_listen(ns, "v001.wav", meta, y)
    out = capsys.readouterr().out
    assert "target: chamberscore_piano (genre chamberscore, strand piano)" in out
    ear.phone_listen(argparse.Namespace(genre="chamberscore", strand=None, section=None, bars=None), "v001.wav", meta, y)
    assert "target: chamberscore_ref (genre chamberscore)" in capsys.readouterr().out


# ---------------------------------------------------------------------------------------------------------- G4
# 033 v029's master report, top end (the 12.5 kHz third octave at +3.0 dB, the worst)
V029_TOP = {"1000": 0.3, "2000": -0.8, "4000": 1.1, "8000": 2.2, "12500": 3.0, "16000": -2.4}


def _base_params(step):
    """The shared defaults (no genre configuration)."""
    return CF.effective("spectrum.target_dev", step, None)["params"]


def test_g4_master_top_db_is_four_in_chamber_score(tmp_path):
    rep = tmp_path / "v001.master.report.json"
    rep.write_text(json.dumps({"top_end": V029_TOP, "top_end_max_abs_dev_db": 3.0}))
    c = _ctx(_layers("chamber_score"), genre="chamber_score")
    c.c["render"] = {"ver": "v001", "master_report": str(rep)}
    td = _fn("spectrum.target_dev")
    P = CF.effective("spectrum.target_dev", "master", "chamber_score")["params"]
    assert P["top_db"] == 4 and P.get("master_top")
    r = td(c, "master", P)
    assert not r["fail"] and r["value"] == 3.0
    D = _base_params("master")
    assert D["top_db"] < 3.0 and td(c, "master", D)["fail"]   # on the shared default the same master fails


def test_g4_mix_allows_six_db_above_four_khz(monkeypatch):
    target = "chamberscore_ref"
    TH = MA.THIRD
    off = np.where(TH > 5000, -5.0, 0.0)   # the premaster 5 dB under the target above 5 kHz
    monkeypatch.setattr(AU, "need", lambda ctx: None)
    monkeypatch.setattr(AU, "audio", lambda ctx, which="premaster": np.zeros((2, 16), np.float32))
    monkeypatch.setattr(MA, "third_octave", lambda x: MA.target_curve(TH, target) + off)
    c = _ctx(_layers("chamber_score"), genre="chamber_score")
    td = _fn("spectrum.target_dev")
    P = CF.effective("spectrum.target_dev", "mix", "chamber_score")["params"]
    assert (P["region_db"], P["high_from_hz"], P["high_db"], P["top_deficit_db"]) == (4, 4000, 6, None)
    r = td(c, "mix", P)
    assert not r["fail"], r
    assert r["threshold"]["high_db"] == 6 and any(">4k" in k for k in r["value"])
    r = td(c, "mix", _base_params("mix"))   # a genre on the shared defaults still warns
    assert r["fail"] and r["items"]
    # over 6 dB above 4 kHz fails in chamber_score too, and the item names its limit
    monkeypatch.setattr(MA, "third_octave", lambda x: MA.target_curve(TH, target) + np.where(TH > 4000, -8.0, 0.0))
    r = td(_ctx(_layers("chamber_score"), genre="chamber_score"), "mix", P)
    assert r["fail"] and any("(limit 6)" in i for i in r["items"])


# ---------------------------------------------------------------------------------------------------------- G6
def test_g6_highlight_drought_skips_while_plays_are_pending(monkeypatch):
    hd = _fn("events.highlight_drought")
    P = CF.effective("events.highlight_drought", "form", "chamber_score")["params"]
    calls = []

    def ride(ctx):
        calls.append(1)
        return {"events": {"longest_without_highlight": {"n": 57, "bars": "1-57"}}}, {}
    monkeypatch.setattr(AU, "need", lambda ctx: None)
    monkeypatch.setattr(AU, "ride", ride)
    form = {"arrangement": [{"name": "A", "bars": 16, "play": ["mA", "A_waltz"]},
                            {"name": "B", "bars": 16, "play": ["mB", "close_cel"]}]}
    r = hd(_ctx(_layers(melody=MEL, form=form)), "form", P)
    assert "skip" in r and "A_waltz" in r["skip"] and "close_cel" in r["skip"] and r["skip"].startswith("pending:")
    assert not calls   # no listen while it waits
    # once Parts defines them, the check runs (and can fail)
    parts = {"patterns": {"A_waltz": {"bars": 16, "lead": "0:C4:4"}, "close_cel": {"bars": 16, "lead": "0:C4:4"}}}
    r = hd(_ctx(_layers(melody=MEL, form=form, parts=parts)), "form", P)
    assert "skip" not in r and r["fail"] and r["value"] == 57 and calls
