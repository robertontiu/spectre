"""Engine gaps from the 032-two-hearts retro (the checks, the nai and ney, the ears, the frame drum):

G3  melody.form_sparseness: game_loop melody R1 (a sparse theme) counted per form, the last phrase's rest only up to
    the form's end; the reviewer counted it by hand twice.
G4  the low-level ear (engine/lowlevel.py, listen --low-level): the mix and each loop layer against the threshold
    of hearing at a quiet playback level; a sub-only layer drops out at 55 dB SPL and is heard at 80.
G12 performance.long_note_motion reads a stack's layer instruments (a lead on `layers: [...]` has no track inst) and
    counts a model that moves held notes by itself (the nai's delayed vibrato and breath).
G13 the nai and ney play grace (`g-1`), cut (`cut+2`) and a tongued accent (`acc`); a note without them renders
    bit-identically to the model before the change (loaded from git history), and ornament_density counts them.
G14 the game_loop pool's frame drum is perc.framedrum.vcsl.damped (vcsl's samples with the head modes the muted stroke
    rings on notched, as the definition's fixed_fx, which no track fx replaces): 032's eighths pass ring.tone, where
    the undamped stroke flags G4 392 Hz.

The melodies are 032's own round-1 and round-2 lines (tries/song/7 and 9).
Run: python3 -m pytest -q tools/test_engine_retro032.py"""
import copy
import os
import sys

import numpy as np
import pytest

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


# ------------------------------------------------------------------ G13: the nai and ney read grace, cut and accent

PRE_G13 = "de38c17"   # the last commit before the flute marks (engine/instruments.py as it rendered before)


def _old_instruments(tmp_path):
    """engine/instruments.py as it was before G13, loaded as its own module (its own shared random stream)."""
    import importlib.util
    import subprocess
    try:
        src = subprocess.run(["git", "-C", ROOT, "show", f"{PRE_G13}:engine/instruments.py"], capture_output=True,
                             check=True, text=True).stdout
    except Exception:
        pytest.skip("git history not available")
    path = tmp_path / "instruments_pre_g13.py"
    path.write_text(src)
    spec = importlib.util.spec_from_file_location("instruments_pre_g13", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def _line(art=None, glide_second=False):
    """Four notes at 92 bpm (a sixteenth is 0.163 s), the second slurred if asked; `art` maps note index -> marks."""
    import instruments as I
    six = 60 / 92 / 4
    out = []
    for k, (pos, dur, midi) in enumerate([(0, 3, 69), (3, 1, 72), (4, 6, 74), (12, 4, 72)]):
        nt = dict(t0=int(pos * six * I.SR), n=int(dur * six * I.SR), f=440 * 2 ** ((midi - 69) / 12), vel=0.8,
                  glide=bool(glide_second and k == 1))
        if art and k in art:
            nt["art"] = art[k]
        out.append(nt)
    return out


def _voice(mod, kind, notes, p=None):
    mod.RNG = np.random.default_rng(mod.RNG_SEED)
    return mod.mono_voice(kind, dict(p or {}), copy.deepcopy(notes), int(3.2 * mod.SR))


@pytest.mark.parametrize("kind", ["nai", "ney"])
def test_g13_unmarked_notes_render_bit_identically_to_before(tmp_path, kind):
    import instruments as I
    old = _old_instruments(tmp_path)
    for notes in (_line(), _line(glide_second=True),
                  _line(art={0: ["swell"], 2: ["vib", "tr"]})):   # marks the flute does not read: ignored, as before
        for p in ({}, {"breath": 0.08, "vibrato": 0.1}):
            a, b = _voice(I, kind, notes, p), _voice(old, kind, notes, p)
            assert a.dtype == b.dtype and np.array_equal(a, b), (kind, p)
    # a marked note leaves the notes before it as they were (the marks draw no extra noise either)
    a = _voice(I, kind, _line(art={2: ["g-1", "acc"]}))
    b = _voice(old, kind, _line())
    six = int(60 / 92 / 4 * I.SR)
    assert np.array_equal(a[:4 * six], b[:4 * six])


def _pitch_track(x, t0, t1, sr):
    """The zero-crossing rate period of x[t0:t1] read as a frequency (a pure enough flute tone)."""
    seg = x[t0:t1].astype(np.float64)
    from scipy import signal as S
    seg = S.sosfilt(S.butter(4, [200, 1200], btype="band", fs=sr, output="sos"), seg)
    z = np.where((seg[:-1] < 0) & (seg[1:] >= 0))[0]
    return sr / np.median(np.diff(z))


def test_g13_grace_cut_and_accent_change_the_note():
    import instruments as I
    six = int(60 / 92 / 4 * I.SR)
    plain = _voice(I, "nai", _line())
    grace = _voice(I, "nai", _line(art={2: ["g-1"]}))
    cut = _voice(I, "nai", _line(art={2: ["cut"]}))
    acc = _voice(I, "nai", _line(art={2: ["acc"]}))
    head = slice(4 * six, 4 * six + int(0.06 * I.SR))
    for x in (grace, cut, acc):
        assert not np.array_equal(x[head], plain[head])
    # the grace starts a semitone under D5 (C#5, 554 Hz), the cut a whole tone over (E5, 659 Hz); both land on D5
    s0, sr = 4 * six, I.SR
    g_f = _pitch_track(grace, s0 + int(0.008 * sr), s0 + int(0.040 * sr), sr)
    c_f = _pitch_track(cut, s0 + int(0.006 * sr), s0 + int(0.026 * sr), sr)
    land = _pitch_track(grace, s0 + int(0.3 * sr), s0 + int(0.5 * sr), sr)
    assert abs(12 * np.log2(g_f / 587.33) + 1) < 0.35, g_f
    assert abs(12 * np.log2(c_f / 587.33) - 2) < 0.5, c_f
    assert abs(12 * np.log2(land / 587.33)) < 0.25, land
    # the grace is fingers, not the tongue: the onset's noise is the plain note's (no new chiff)
    hp = lambda x: I.hp(x, 6000)
    on = slice(4 * six, 4 * six + int(0.03 * sr))
    assert abs(10 * np.log10(np.mean(hp(grace)[on] ** 2) / np.mean(hp(plain)[on] ** 2))) < 1.5
    # the accent pushes the onset: louder over its first 120 ms, the same later on
    lv = lambda x, a, b: 10 * np.log10(np.mean(x[s0 + int(a * sr):s0 + int(b * sr)] ** 2))
    assert lv(acc, 0, 0.12) - lv(plain, 0, 0.12) > 1.0
    assert abs(lv(acc, 0.5, 0.9) - lv(plain, 0.5, 0.9)) < 0.3


def test_g13_ornament_density_counts_the_flute_marks():
    od = _fn("performance.ornament_density")
    form = {"arrangement": [{"name": "a", "bars": 8, "play": ["mTheme"]}]}
    p = _params("performance.ornament_density")
    plain = {"patterns": {"mTheme": {"bars": 8, "flute": "4:A4:4 8:D5:8 16:A4:8 36:C5:4 40:D5:8"}}}
    marked = {"patterns": {"mTheme": {"bars": 8, "flute": "4:A4:4 8:D5:8/g-1 16:A4:8/cut 36:C5:4 40:D5:8/acc"}}}
    assert od(_ctx(plain, form=form), "performance", p)["value"]["density"] == 0
    assert od(_ctx(marked, form=form), "performance", p)["value"]["density"] == 0.6
    # on a sax, `cut` ends the note with the tongue: not an ornament
    sax = {"flute": {"inst": {"type": "sax"}, "role": "lead"}}
    assert od(_ctx(marked, sax, form), "performance", p)["value"]["density"] == 0.4


# ------------------------------------------------------------------ G4: the low-level ear

def _tone(hz, db, secs=6.0, sr=44100):
    t = np.arange(int(secs * sr)) / sr
    x = 10 ** (db / 20) * np.sqrt(2) * np.sin(2 * np.pi * hz * t)
    return np.vstack([x, x]) / np.sqrt(2)          # stereo, the channels' summed mean square at `db`


def test_g4_a_sub_only_layer_drops_out_at_the_low_level():
    import lowlevel as LL
    lead, sub = _tone(1000, -20), _tone(40, -30)  # the sub 10 dB under the lead
    res = LL.measure(lead + sub, {"lead": lead, "sub": sub}, 44100, spl_low=55, spl_ref=80)
    s, ld = res["layers"]["sub"], res["layers"]["lead"]
    assert s["verdict"] == "gone" and s["audible_low"] == [] and 40 in s["audible_ref"] and 40 in s["drop_out"], s
    assert ld["verdict"] == "audible" and 1000 in ld["audible_low"], ld
    assert 40 in res["mix"]["drop_out"] and res["mix"]["verdict"] == "thin"
    # the mix plays at its stated level: the 1 kHz band reads 55 dB SPL (0.7 dB of K-weighting at 1 kHz) ...
    assert abs(ld["best_margin_db"] - (55 - 2.4)) < 1.0, ld
    # ... and at a loud enough low level the sub comes back
    assert LL.measure(lead + sub, {"sub": sub}, 44100, spl_low=75, spl_ref=90)["layers"]["sub"]["verdict"] == "audible"
    assert "GONE" in LL.report(res) and "drops out below 80" in LL.report(res)


def test_g4_layers_render_from_the_loop_map(monkeypatch):
    """Through a render: a sub line and a lead, each its own loop layer; the sub line drops out at 50 dB SPL."""
    import lowlevel as LL
    monkeypatch.setenv("SPECTRE_STEM_CACHE", "0")   # no cache written by a test
    P = {"title": "low", "bpm": 92, "seed": 3,
         "tracks": {"sub": {"inst": {"type": "sub"}, "role": "sub", "gain_db": -6},
                    "lead": {"inst": {"type": "nai"}, "role": "lead"}},
         "patterns": {"a": {"bars": 4, "sub": " ".join(f"{i * 16}:A1:16" for i in range(4)),
                            "lead": " ".join(f"{i * 8}:A4:6" for i in range(8))}},
         "arrangement": [{"name": "s", "bars": 4, "play": ["a"]}]}
    stems, pre = LL.layer_stems(P, {"low": ["sub"], "tune": ["lead"]})
    assert set(stems) == {"low", "tune"} and stems["low"].shape == pre.shape
    res = LL.measure(pre, stems, 44100, spl_low=50, spl_ref=80)
    assert res["layers"]["low"]["verdict"] in ("gone", "thin") and res["layers"]["low"]["drop_out"], res["layers"]
    assert res["layers"]["tune"]["verdict"] in ("audible", "thin") and 400 in res["layers"]["tune"]["audible_low"]


# ------------------------------------------------------------------ G14: the pool's frame drum, damped

def _frame_drum_eighths(inst, bars=32):
    """032's frame drum track (its inst fx, track fx, swing, push and humanize; the hall send left out) playing
    eighths for 32 bars at 92 bpm (four 8-bar blocks: the ring ear needs three)."""
    bar = "5.2.3.2.3.4.3.2.|5.2.3.2.4.3.3.2."
    return {"title": "fd", "bpm": 92, "seed": 3, "seeds": "per-track", "genre": "game_loop",
            "tracks": {"framedrum": {"inst": dict(inst, fx=[{"type": "hpf", "hz": 60, "slope": 12}]), "role": "perc",
                                     "swing8": 0.5, "push_ms": 8, "humanize": {"ms": 5, "beta": 1.0, "vel": 0.04},
                                     "pan": 0.2, "fx": [{"type": "hpf", "hz": 90},
                                                        {"type": "eq", "hz": 300, "gain_db": -2, "q": 0.9}]}},
            "patterns": {"k": {"bars": bars, "framedrum": "|".join([bar] * (bars // 2))}},
            "arrangement": [{"name": "a", "bars": bars, "play": ["k"]}]}


def _ring_rows(tmp_path, P):
    import json
    import types
    import soundfile as sf
    import seams as SM
    import studio as ST
    import tension as TN
    mix, meta = ST.render(json.loads(json.dumps(P)), quiet=True)
    pre = meta.pop("_premaster")
    meta.pop("bank", None)
    wav, mp = str(tmp_path / "fd.premaster.wav"), str(tmp_path / "fd.meta.json")
    sf.write(wav, pre.T, 44100, subtype="FLOAT")
    (tmp_path / "fd.meta.json").write_text(json.dumps(meta, default=float))
    (tmp_path / "fd.project.json").write_text(json.dumps(P))
    T = TN.Track(types.SimpleNamespace(genre="game_loop", map=mp, wav=wav), wav, SM.load_map(mp), mp)
    return TN.run_ring(T, stems_render=False)["rows"]


def _need_vcsl_frame_drum():
    import bank as B
    pytest.importorskip("librosa")
    d = B.definitions()["perc.framedrum.vcsl"]
    if not B.installed(d, B.libraries()[d["library"]]):
        pytest.skip("vcsl's frame drum is not installed (engine_assets.py bank install vcsl-percussion)")


def test_g14_fixed_fx_runs_whatever_fx_the_track_gives():
    """The damping is the definition's `fixed_fx`: an inst's own `fx`, which replaces the preset's, does not remove it."""
    import bank as B
    d = B.definitions()["perc.framedrum.vcsl.damped"]
    notch = [f for f in d["fixed_fx"] if f["type"] == "eq" and f["hz"] == 392]
    assert notch and notch[0]["gain_db"] <= -12
    assert B.fixed_fx(B.definitions()["perc.framedrum.vcsl"]) == []        # every other definition: nothing added
    inst = {"type": "bankkit", "role": "frame_drum", "genre": "game_loop", "piece": "large", "art": "mute",
            "fx": [{"type": "hpf", "hz": 60, "slope": 12}]}
    did, d2, entry = B.resolve_inst(inst)
    assert did == "perc.framedrum.vcsl.damped"
    assert B.effective_preset(d2, entry, inst)["fx"] == inst["fx"]          # the preset's fx is replaced ...
    seen = {}

    def player(job):
        seen["job"] = job
        return np.zeros((2, job["total_n"]), dtype=np.float32)
    old = (B.run_player, B.ensure)
    B.run_player, B.ensure = player, (lambda *a, **k: None)
    try:
        _, fx = B.render_track("fd", {"type": "bankkit", "def": did, "piece": "large", "art": "mute",
                                      "_preset": B.effective_preset(d2, entry, inst)},
                               [{"t": 0.0, "midi": 62, "vel": 0.8, "dur": 0.3}], 44100, 92)
    finally:
        B.run_player, B.ensure = old
    assert fx == d2["fixed_fx"] + inst["fx"]                                 # ... the damping runs all the same


def test_g14_eighths_on_the_pools_frame_drum_pass_ring_tone(tmp_path, monkeypatch):
    """032's eighths on the pool's frame drum: the undamped muted stroke flags G4 392 Hz, the damped one passes."""
    _need_vcsl_frame_drum()
    monkeypatch.setenv("SPECTRE_STEM_CACHE", "0")
    pool = {"type": "bankkit", "role": "frame_drum", "genre": "game_loop", "piece": "large", "art": "mute"}
    rows = _ring_rows(tmp_path, _frame_drum_eighths(pool))
    assert not [r for r in rows if r["flag"]], [r for r in rows if r["flag"]]
    g4 = [r for r in rows if abs(r["hz"] - 392) < 6]
    assert all(r["excess_db"] <= -4.0 for r in g4), g4                       # a margin under the flag's -3 dB
    raw = {"type": "bankkit", "def": "perc.framedrum.vcsl", "piece": "large", "art": "mute"}
    flagged = [r for r in _ring_rows(tmp_path, _frame_drum_eighths(raw)) if r["flag"]]
    assert any(abs(r["hz"] - 392) < 6 for r in flagged), flagged             # what 032 heard, before the fix
