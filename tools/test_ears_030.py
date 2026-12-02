"""Ears and checks fixed after track 030's pass 2 retro (gaps G3, G5, G6, G7, G10).

Each test fails on the code before its fix and passes with it."""
import json
import os
import sys

import numpy as np
import pytest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "engine"))
sys.path.append(os.path.join(ROOT, "tools"))

import checks as CK  # noqa: E402,F401  (registers every check)
from checks import config as CF  # noqa: E402
from checks import registry as RG  # noqa: E402
from checks.ctx import Ctx  # noqa: E402
from v2 import layers as LY  # noqa: E402
from v2 import workflow as W  # noqa: E402


def _ctx(P, genre="hiphop", step="melody"):
    wf = W.load(genre)
    L = LY.split(P, bass=wf["bass"], tempo_layer=W.tempo_layer(wf))[0]
    return Ctx(None, unit=W.unit_of(wf, step), steps=[step], layers=L, genre=genre, wf=wf)


# ------------------------------------------------------------------ G3: melody.phrase_rests per lead track
def _eighths(bar_from, bars, note="C5"):
    s0 = (bar_from - 1) * 16
    return " ".join(f"{s0 + i * 2}:{note}:2" for i in range(bars * 8))


def _two_leads(a, b):
    P = {"title": "g3", "bpm": 120, "key": "C major",
         "tracks": {"leadA": {"inst": {"type": "pluck"}, "role": "lead"},
                    "leadB": {"inst": {"type": "pluck"}, "role": "lead"}},
         "patterns": {"tune": {"bars": 8}},
         "arrangement": [{"name": "outro", "bars": 8, "play": ["tune"]}]}
    if a:
        P["patterns"]["tune"]["leadA"] = a
    if b:
        P["patterns"]["tune"]["leadB"] = b
    return P


def _phrase(P):
    p = CF.effective("melody.phrase_rests", "melody", "hiphop")["params"]
    return RG.get("melody.phrase_rests").fn(_ctx(P), "melody", dict(p, given_exempt=False))


def test_phrase_rests_hand_over_is_two_phrases():
    r = _phrase(_two_leads(_eighths(1, 4), _eighths(5, 4, "E5")))
    assert abs(r["value"] - 4.0) < 1e-6, r
    assert "leadA" in r["items"][0] or "leadB" in r["items"][0], r


def test_phrase_rests_one_track_long_line_still_reads():
    r = _phrase(_two_leads(_eighths(1, 8), None))
    assert abs(r["value"] - 8.0) < 1e-6, r


# ------------------------------------------------------------------ G5: the seam ear's onset density in a dense section
def _wall_fixture(sr=44100, bpm=120.0):
    """8 bars of a sparse verse (kick and snare in quarters, a soft tone), then 8 bars of a full chorus: sustained
    distorted chords loud over kick, snare and hat in eighths, with one very loud hit at the chorus's start."""
    import seams as SE
    bar = 4 * 60 / bpm
    n = int(16 * bar * sr)
    t = np.arange(n) / sr
    rng = np.random.default_rng(7)
    y = np.zeros(n)

    def hit(t0, kind, amp):
        i0 = int(t0 * sr)
        k = np.arange(int(0.25 * sr))
        if kind == "kick":
            x = np.sin(2 * np.pi * (50 + 80 * np.exp(-k / sr * 30)) * k / sr) * np.exp(-k / sr * 12)
        elif kind == "snare":
            x = rng.standard_normal(len(k)) * np.exp(-k / sr * 25)
        else:
            x = np.diff(rng.standard_normal(len(k)) * np.exp(-k / sr * 60), prepend=0)
        m = min(len(x), n - i0)
        y[i0:i0 + m] += amp * x[:m]
    eighth = bar / 8
    for i in range(0, 64, 2):      # verse: quarters
        hit(i * eighth, "kick" if i % 4 == 0 else "snare", 0.3)
    v = t < 8 * bar
    y += v * 0.02 * np.sin(2 * np.pi * 220 * t)
    for i in range(64, 128):       # chorus: eighths
        hit(i * eighth, "kick" if i % 4 == 0 else "snare" if i % 4 == 2 else "hat", 1.0)
    saw = sum(((f * t) % 1.0) * 2 - 1 for f in (110.0, 164.8, 220.0, 277.2, 329.6))
    y += (~v) * 0.6 * np.tanh(4 * saw)
    hit(8 * bar, "snare", 6.0)     # one loud hit sets the track's maximum
    y = 0.5 * y / np.abs(y).max()
    return np.stack([y, y]).astype(np.float32), np.arange(17) * bar, SE


def test_seams_onsets_in_a_dense_chorus():
    y, edges, SE = _wall_fixture()
    F = SE.features(y, edges)
    assert F["rate_from"] == "audio"
    assert F["rate"][9:16].mean() >= 3.0, F["rate"]     # bars 10-16 (the loud hit's bar left out)


def test_seams_density_from_the_notes():
    y, edges, SE = _wall_fixture()
    ev = {"kit": [{"t": float(i * edges[1] / 8), "v": 0.8, "m": None} for i in range(128) if i >= 64 or i % 2 == 0]}
    F = SE.features(y, edges, {"events": ev})
    assert F["rate_from"] == "notes"
    assert abs(F["rate"][12] - 4.0) < 1e-6 and abs(F["rate"][2] - 2.0) < 1e-6, F["rate"]


# ------------------------------------------------------------------ G6: ring.tone reads the premaster
class _ListenCtx:
    """A context with one render on disk whose listen runs are recorded, not run."""
    def __init__(self, d, premaster=True):
        self.render = {"ver": "v001", "wav": str(d / "v001.wav"), "premaster": str(d / "v001.premaster.wav"),
                       "meta": str(d / "v001.meta.json"), "project": str(d / "v001.project.json")}
        for k in ("wav", "meta", "project") + (("premaster",) if premaster else ()):
            open(self.render[k], "w").close()
        self.calls = []

    def listen(self, mode, wav=None, extra=()):
        self.calls.append((mode, wav))
        return {"ride": {"ring": [{"hz": 659.5, "note": "E5", "excess_db": -2.9, "span": "x", "flag": True}]}}


def test_ring_tone_listens_to_the_premaster(tmp_path):
    c = _ListenCtx(tmp_path)
    r = RG.get("ring.tone").fn(c, "mix", {})
    assert c.calls == [("ring", c.render["premaster"])], c.calls
    assert r["fail"] and "premaster" in r["note"], r
    assert "ring" in RG.get("ring.tone").prefetch and "ring" in CK.PREFETCH


def test_ring_tone_without_a_premaster_reads_the_quick_master(tmp_path):
    c = _ListenCtx(tmp_path, premaster=False)
    r = RG.get("ring.tone").fn(c, "mix", {})
    assert c.calls == [("ring", None)], c.calls
    assert "quick master" in r["note"], r


# ------------------------------------------------------------------ G7: mix.section_contour's reference is this pass's
def _contour_session(rd, pass2_premix):
    from checks import audio as AU
    arr = [{"name": "verse", "bars": 4, "play": ["beat"]}, {"name": "chorus", "bars": 4, "play": ["beat", "tune"]}]

    def proj(mix):
        P = {"bpm": 120, "tracks": {"snare": {"inst": {"type": "snare"}}}, "patterns": {},
             "arrangement": [dict(a) for a in arr]}
        if mix:
            P["tracks"]["snare"]["gain_db"] = -8.5
        return P
    rd.mkdir()
    # pass 1: v001-v002 before the mix, v003 mixed (the published render); the reopen at v003; pass 2: v004-v006
    for ver, mix in (("v001", False), ("v002", False), ("v003", True), ("v004", True), ("v005", not pass2_premix),
                     ("v006", True)):
        (rd / f"{ver}.project.json").write_text(json.dumps(proj(mix)))
        (rd / f"{ver}.premaster.wav").write_bytes(b"")

    class C:
        P = proj(True)
        render = {"ver": "v006"}
        state = {"passes": [{"n": 2, "kind": "new_version", "unit": "palette", "render": "v003", "ledger_block": 3}]}
        ledger = {"blocks": [{"n": 1, "render": {"version": "v002"}}, {"n": 2, "render": {"version": "v003"}},
                             {"n": 3, "render": {"version": "v003"}}, {"n": 4, "render": {"version": "v005"}}]}

        @staticmethod
        def renders_dir():
            return str(rd)
    return AU, C


def test_section_contour_never_reads_an_earlier_pass(tmp_path):
    AU, C = _contour_session(tmp_path / "renders", pass2_premix=False)
    assert AU._reference_render(C) is None          # v002 is pass 1's pre-mix render: another cast
    r = RG.get("mix.section_contour").fn(C, "mix", {"max_lu": 1.5})
    assert "pass 2" in r["skip"] and "v003" in r["skip"], r


def test_section_contour_reads_this_pass_premix_render(tmp_path):
    AU, C = _contour_session(tmp_path / "renders", pass2_premix=True)
    assert os.path.basename(AU._reference_render(C)) == "v005.premaster.wav"
    assert AU.pass_floor(C) == (2, 3)
