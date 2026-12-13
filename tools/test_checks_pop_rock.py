"""Tests for pop_rock's check settings, the docs lint of configured shared rules, the master's contour-preserving
dynamics and the low-end bound of the master EQ and target checks (retro of 029-clockwork: gaps G7, G13, G14), on
synthetic fixtures.

    python3 -m pytest tools/test_checks_pop_rock.py -q        (or: python3 tools/test_checks_pop_rock.py)
"""
import json
import os
import shutil
import sys
import tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "engine"))
sys.path.append(os.path.join(ROOT, "tools"))  # after engine/: tools/v2.py must not shadow engine/v2

import checks as CK  # noqa: E402,F401  (registers the checks)
from checks import audio as A  # noqa: E402
from checks import config as CF  # noqa: E402
from checks import master_checks as MC  # noqa: E402
from checks import registry as RG  # noqa: E402
from checks.ctx import Ctx  # noqa: E402


def _ctx():
    return Ctx(None, layers={"brief": {"genre": "pop_rock"}}, genre="pop_rock")


# ---------------------------------------------------------------- G7: thresholds the docs state
def test_pop_rock_crest_and_width_are_configured(monkeypatch):
    """mix.md and master.md 'Shared rules, configured' state a mid crest of at least 6 dB in the chorus and a width of
    -11 to -7 LU: the checks read them (029 v030: chorus 3b mid crest 4.5-4.6 dB warns; width -9.8 LU passes)."""
    cp = CF.effective("clarity.crest", "mix", "pop_rock")
    wp = CF.effective("master.width", "master", "pop_rock")
    assert cp["params"]["min_db"] == {"mid": 6} and cp["severity"] == "warn", cp
    assert wp["params"]["range_lu"] == [-11, -7] and wp["severity"] == "warn", wp
    cl = {"sections": [{"section": "verse1", "crest_db": {"mid": 9.0, "high": 3.0}},
                       {"section": "chorus3b", "peak": True, "crest_db": {"mid": 4.6, "low": 3.1, "high": 5.0}}]}
    monkeypatch.setattr(A, "_clar", lambda ctx: (cl, None))
    r = RG.get("clarity.crest").fn(_ctx(), "mix", cp["params"])
    assert r["fail"] and r["items"] == ["chorus3b mid: 4.6 dB"], r      # only the mid region is bounded
    monkeypatch.setattr(MC, "report", lambda ctx: ({"out": {"width_side_minus_mid_lu": -9.8}}, None))
    r = RG.get("master.width").fn(_ctx(), "master", wp["params"])
    assert not r["fail"] and r["value"] == -9.8, r
    monkeypatch.setattr(MC, "report", lambda ctx: ({"out": {"width_side_minus_mid_lu": -5.0}}, None))
    assert RG.get("master.width").fn(_ctx(), "master", wp["params"])["fail"]


def test_docs_lint_flags_a_configured_row_without_params():
    """A 'Shared rules, configured' row that states a value for a rule whose check needs a genre threshold, with none
    in the genre's checks.json, is a lint error (a row stating no number is a warning); with the param set it is
    clean."""
    import docs_lint as DL
    tmp = tempfile.mkdtemp(prefix="docs-lint-configured-")
    saved = (DL.STEPS_DIR, DL.GENRES_DIR, DL.ENGINE_GENRES, DL.LOCK, CF.GENRES)
    try:
        st, gd, eg = os.path.join(tmp, "steps"), os.path.join(tmp, "genres"), os.path.join(tmp, "eg")
        for d in (os.path.join(st, "review"), os.path.join(gd, "gx"), os.path.join(eg, "gx")):
            os.makedirs(d)
        open(os.path.join(st, "mix.md"), "w").write(
            "# Mix\n\n## Rule room\n\n## Rules\n\n"
            "- **mix.general.R12** [tool] Transients survive. *Check:* `clarity.crest`. *Source:* x.\n"
            "- **mix.general.R11** [tool] Width. *Check:* `mix.width`. *Source:* x.\n")
        open(os.path.join(gd, "gx", "mix.md"), "w").write(
            "# gx Mix\n\n## Rule room\n\n## Shared rules, configured\n\n| Rule | Value here | Source |\n|---|---|---|\n"
            "| mix.general.R12 | mid crest at least 6 dB in the chorus | hand-tuned |\n"
            "| mix.general.R11 | no genre range set | none |\n")
        cfg = os.path.join(eg, "gx", "checks.json")
        json.dump({"extends": "base", "checks": {}}, open(cfg, "w"))
        DL.STEPS_DIR, DL.GENRES_DIR, DL.ENGINE_GENRES, DL.LOCK = st, gd, eg, os.path.join(tmp, "lock.json")
        CF.GENRES = eg
        L, _ = DL.run()
        errs = [e for e in L.errors if e["kind"] == "configured"]
        warns = [w for w in L.warnings if w["kind"] == "configured"]
        assert len(errs) == 1 and "clarity.crest" in errs[0]["msg"] and "min_db" in errs[0]["msg"], L.errors
        assert len(warns) == 1 and "mix.width" in warns[0]["msg"], L.warnings
        json.dump({"extends": "base", "checks": {"clarity.crest": ["warn", {"min_db": {"mid": 6}}, "x"]}},
                  open(cfg, "w"))
        CF._cache.clear()
        L2, _ = DL.run()
        assert not [e for e in L2.errors if e["kind"] == "configured"], L2.errors
    finally:
        DL.STEPS_DIR, DL.GENRES_DIR, DL.ENGINE_GENRES, DL.LOCK, CF.GENRES = saved
        CF._cache.clear()
        shutil.rmtree(tmp, ignore_errors=True)


def test_repo_docs_have_no_unconfigured_rows():
    import docs_lint as DL
    L, _ = DL.run()
    assert not [e for e in L.errors if e["kind"] == "configured"], [e for e in L.errors if e["kind"] == "configured"]


# ---------------------------------------------------------------- G13: the low-end floor
V029_EQ = {"31.5": 4.0, "40.0": 4.0, "50.0": -8.0, "63.0": -0.6, "80.0": 1.1, "100": 4.0, "125": 3.9, "160": 2.1}


def test_pop_rock_counts_the_master_eq_from_50_hz(monkeypatch):
    """029 v029's trial master had 31.5, 40, 50 (cut) and 100 Hz at their limits: under pop_rock the 31.5 and 40 Hz
    bands are reported as not counted (the rock_2015 target is not reliable there), 50 and 100 Hz still fail."""
    for cid, st in (("master.eq_at_limit", "master"), ("spectrum.target_dev", "mix"), ("spectrum.target_dev", "master")):
        assert CF.effective(cid, st, "pop_rock")["params"]["min_hz"] == 50, (cid, st)
    trial = {"eq_at_limit": ["31.5", "40.0", "50.0", "100"], "eq_db": V029_EQ, "limiter_max_gr_db": 0.9,
             "dynamics": "normal", "settings": {"lufs": -8.5, "tp": -1.0}, "out": {"lufs": -8.5}}
    tmp = tempfile.mkdtemp(prefix="trial-floor-")
    try:
        pm = os.path.join(tmp, "v029.premaster.wav")
        open(pm, "wb").close()
        monkeypatch.setattr(MC, "trial_args", lambda ctx: ("rock", "current", {}))
        monkeypatch.setattr(MC, "trial_master", lambda ctx, g, st, ov: (trial, None))
        c = _ctx()
        c.c["render"] = {"premaster": pm}
        r = RG.get("mix.trial_master").fn(c, "mix", CF.effective("mix.trial_master", "mix", "pop_rock")["params"])
        assert r["fail"] and r["value"]["eq_at_limit"] == ["50.0", "100"], r
        assert r["value"]["eq_not_counted"] == ["31.5", "40.0"] and "31.5 Hz, 40.0 Hz" in r["note"], r
        assert "not counted" in r["note"], r
        monkeypatch.setattr(MC, "report", lambda ctx: (trial, None))
        ep = CF.effective("master.eq_at_limit", "master", "pop_rock")["params"]
        r = RG.get("master.eq_at_limit").fn(_ctx(), "master", ep)
        assert r["fail"] and r["items"] == ["50.0 Hz", "100 Hz"] and "31.5 Hz" in r["note"], r
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def _noise(hp_hz=None, s=2.0, seed=1):
    import numpy as np
    from scipy import signal
    x = np.random.default_rng(seed).standard_normal(int(44100 * s)) * 0.1
    if hp_hz:
        x = signal.sosfilt(signal.butter(8, hp_hz, "high", fs=44100, output="sos"), x)
    return x


def test_palette_low_reach_warns_on_a_cast_without_low_end(monkeypatch):
    """A kick and bass with nothing under 90 Hz miss rock_2015 at 50 and 63 Hz by more than the master's +4 dB boost:
    the Palette check warns there and reports 31.5 and 40 Hz as not counted; a cast with full-range low end passes."""
    import numpy as np
    from checks import genre_electronic as GE
    from checks import genre_popscore as GP
    from checks import music as MU
    p = CF.effective("palette.low_reach", "palette", "pop_rock")
    assert p["severity"] == "warn", p
    monkeypatch.setattr(GP, "kicks", lambda ctx: ["kick"])
    monkeypatch.setattr(GP, "lows", lambda ctx: ["bass"])
    monkeypatch.setattr(GP, "_low_notes", lambda ctx, t, lo: ([28, 31, 33], "the key's scale"))
    monkeypatch.setattr(MU, "release_settings", lambda ctx, strict=False: ("rock", {"target": "rock_2015"}, None))
    fn = RG.get("palette.low_reach").fn
    for hp, fails in ((90, True), (None, False)):
        monkeypatch.setattr(GE, "drum_hit", lambda ctx, t, hp=hp: _noise(hp, seed=2))
        monkeypatch.setattr(GE, "solo", lambda ctx, t, part, hp=hp: np.stack([_noise(hp, seed=3)] * 2))
        r = fn(_ctx(), "palette", p["params"])
        assert r["fail"] == fails, (hp, r)
        assert "not counted: 31.5 Hz" in r["note"] and "40 Hz" in r["note"], r
        if fails:
            assert [i.split(":")[0] for i in r["items"]] == ["50 Hz", "63 Hz"], r


# ---------------------------------------------------------------- G14: the master keeps the section contour
def _song(levels=(-30, -24, -18, -24, -17, -28), durs=(6, 8, 8, 8, 8, 6), seed=7):
    """A band-like signal (pink noise, a bass tone, a kick on every beat, a snare on two and four), the same in every
    section, each section at its own level: a quiet intro and verses, loud choruses."""
    import numpy as np
    from scipy import signal as sg
    sr = 44100
    rng = np.random.default_rng(seed)
    b, a = sg.butter(1, 200, "low", fs=sr)
    out, spans, t = [], [], 0.0
    for name, dur, lvl in zip(("intro", "verse", "chorus", "verse2", "chorus2", "outro"), durs, levels):
        n = int(dur * sr)
        tt = np.arange(n) / sr
        w = rng.standard_normal((2, n))
        pink = sg.lfilter(b, a, w) * 3 + w * 0.15
        beat = (tt * 2.0) % 1.0
        kick = np.exp(-beat * 18) * np.sin(2 * np.pi * 60 * beat * 0.5)
        snare = np.exp(-((tt * 2.0 + 0.5) % 1.0) * 30) * rng.standard_normal(n) * ((np.floor(tt * 2) % 2) == 1)
        x = pink * 0.5 + (kick * 2.5 + snare * 1.2 + 0.4 * np.sin(2 * np.pi * 55 * tt))[None, :]
        x *= 10 ** (lvl / 20) / np.sqrt(np.mean(x ** 2))
        out.append(x)
        spans.append((name, t, t + dur))
        t += dur
    return np.concatenate(out, 1), spans


def _contour(y, spans):
    import pyloudnorm as pyln
    m = pyln.Meter(44100)
    tot = m.integrated_loudness(y.T)
    return {n: m.integrated_loudness(y[:, int(a * 44100):int(b * 44100)].T) - tot for n, a, b in spans}


def test_contour_dynamics_keep_the_sections():
    """pop_rock masters on dynamics "contour": on a quiet-verse, loud-chorus signal at the genre's -8.5 LUFS every
    section stays within 1.5 LU (master.contour_delta) of the input's loudness relative to the track, with PLR at
    least 7 (master.plr) and the true peak at the -1 dBTP ceiling; the normal chain lifts the verses by more (029:
    +1.7 LU on verse 1a, +2.6 on the intro). Other genres keep their own path."""
    import numpy as np
    import master as MA
    g, s = MA.resolve_settings("rock", strand="current")
    assert s["dynamics"] == "contour", s
    assert MA.resolve_settings("rock", published=True)[1].get("dynamics", "normal") == "normal"
    for other in ("trap", "trance", "hiphop", "techno"):
        assert MA.resolve_settings(other)[1].get("dynamics", "normal") == "normal", other
    x, spans = _song()
    c0 = _contour(x, spans)
    res = {}
    for mode in ("normal", "contour"):
        y, rep = MA.master(x.copy(), s["lufs"], s["tp"], s["mono_below"], s["eq"], s["translate"], {}, s["target"],
                           g, phone=False, dynamics=mode, closed_runs=1)
        c = _contour(np.asarray(y, float), spans)
        res[mode] = ({k: c[k] - c0[k] for k in c}, rep)
    d, rep = res["contour"]
    assert max(abs(v) for v in d.values()) <= 1.5, d
    assert rep["out"]["plr"] >= 7.0 and rep["out"]["true_peak"] <= s["tp"] + 0.005, rep["out"]
    assert abs(rep["out"]["lufs"] - s["lufs"]) <= 0.2, rep["out"]
    assert rep["contour"]["runs"] >= 1, rep.get("contour")
    dn = res["normal"][0]
    assert max(abs(v) for v in dn.values()) > 1.5, dn       # the gap the setting closes


# ---------------------------------------------------------------- 030 G4: power chords are chords
def test_no_voicings_passes_power_chords():
    """harmony.no_voicings reads a symbol the hand parses as a chord as a chord: 'A5' is a power chord, not the note
    A in octave 5 (030: E5/A5/B5 charts failed as octave-specific); a note token still fails."""
    nv = RG.get("harmony.no_voicings").fn

    def run(chart):
        L = {"brief": {"genre": "pop_rock"}, "harmony": {"charts": {"A": chart}}}
        return nv(Ctx(None, layers=L, genre="pop_rock"), "harmony", {"bass_voice": True})
    r = run("E5:16 A5:16 B5:16 C6:16 G7:16 D9:16")
    assert not r["fail"], r
    for tok in ("A4:16", "C#3:8", "Bb-1:16"):
        r = run(f"E5:16 {tok}")
        assert r["fail"] and r["items"] == [f"A: {tok} (octave-specific)"], r


# ---------------------------------------------------------------- 030 retro G8: the breath check on any pop rock lead
def _lead_layers(notes, inst=None, bars=8):
    """A pop_rock project at 120 bpm (a sixteenth is 0.125 s): one lead track, a kick and a snare, one section."""
    inst = inst or {"type": "bank", "role": "guitar_clean", "genre": "pop_rock"}
    return {"brief": {"genre": "pop_rock", "proposed": {"bpm": 120, "key": "E major"}},
            "palette": {"tracks": {"lead": {"inst": inst, "role": "lead"},
                                   "kick": {"inst": {"type": "kick"}, "role": "kick"},
                                   "snare": {"inst": {"type": "snare"}, "role": "snare"}}},
            "melody": {"patterns": {"m": {"bars": bars, "lead": notes}}},
            "form": {"arrangement": [{"name": "a", "bars": bars, "play": ["m"]}]},
            "harmony": {}, "groove": {}, "parts": {}, "performance": {}, "detail": {}, "mix": {}, "master": {}}


def test_g8_breath_measures_any_pop_rock_lead(monkeypatch):
    """030 retro G8: pop_rock R1 holds the lead to a singer's breath on any instrument. A sampled clean guitar (the
    pool's guitar_clean, family plucked) sounding 15 s without a 250 ms gap fails at about 15 s; with a 0.5 s gap
    every 7.5 s it passes; a lead the check leaves out is a skip, never a pass (`na`)."""
    from checks import music as MU
    p = CF.effective("performance.breath", "performance", "pop_rock")["params"]
    br = RG.get("performance.breath").fn
    # 7 whole notes and a half note, tied end to end: 120 sixteenths = 15 s
    long_ = " ".join(f"{i * 16}:E4:16" for i in range(7)) + " 112:E4:8"
    c = Ctx(None, layers=_lead_layers(long_), genre="pop_rock")
    assert MU.family_of(c, "lead") == "plucked"
    r = br(c, "performance", p)
    assert "na" not in r and "skip" not in r, r
    assert r["fail"] and abs(r["value"] - 15) < 0.6, r
    # 7.5 s phrases (60 sixteenths), each followed by a 4-sixteenth (0.5 s) rest
    half = [f"{i * 12}:E4:12" for i in range(5)]
    breathe = " ".join(half + [f"{64 + i * 12}:E4:12" for i in range(5)])
    r = br(Ctx(None, layers=_lead_layers(breathe), genre="pop_rock"), "performance", p)
    assert not r["fail"] and r["value"] <= 8, r
    for inst in ({"type": "violin"}, {"type": "piano"}, {"type": "organ"}, {"type": "polysynth"}):
        r = br(Ctx(None, layers=_lead_layers(long_, inst), genre="pop_rock"), "performance", p)
        assert "na" not in r and "skip" not in r and r["fail"], (inst, r)
    with monkeypatch.context() as mp:                   # a lead the family table cannot place is measured too
        mp.setattr(MU, "family_of", lambda ctx, t: None)
        r = br(Ctx(None, layers=_lead_layers(long_), genre="pop_rock"), "performance", p)
        assert r["fail"], r
    # a family's own maximum (max_s_by_family) and the shared default (wind and voice only): a guitar is a skip,
    # recorded as skip by the registry, not as pass
    r = br(c, "performance", dict(p, max_s_by_family={"plucked": 16}))
    assert not r["fail"] and r["threshold"] == {"plucked": 16, "default": 8}, r
    base = CF.effective("performance.breath", "performance", None)["params"]
    r = br(c, "performance", base)
    assert "skip" in r and "plucked" in r["skip"], r
    assert CK._status({"severity": "error"}, r) == "skip"


# ---------------------------------------------------------------- 030 retro G12: front_back where the lead plays
def test_g12_front_back_skips_a_section_without_a_lead_onset(monkeypatch):
    """030 retro G12: a lead whose last note starts in section A and rings into section B, which has drums and no
    lead onset: B is not judged (its tail read -30.6 LU on 030), A is, and the check passes."""
    import checks.audio as AU
    monkeypatch.setattr(AU, "need", lambda ctx: None)
    L = _lead_layers("0:E4:16 16:E4:16", bars=4)
    L["form"]["arrangement"].append({"name": "b", "bars": 4, "play": []})
    c = Ctx(None, layers=L, genre="pop_rock")
    on = [n["t"] for n in c.notes("perf", ["lead"]) if n["midi"] is not None]
    assert on and max(on) < 8.0, on                         # both notes start in a (0-8 s at 120 bpm)
    n = 320                                                 # 16 s at a 0.05 s hop
    lead = [0.2] * 160 + [0.2 * 10 ** (-40 / 20)] * 160     # the tail: 40 dB down over b
    m = {"sections": [{"name": "a", "start": 0.0, "end": 8.0}, {"name": "b", "start": 8.0, "end": 16.0}],
         "rms_hop": 0.05,
         "k_rms": {"tracks": {"lead": lead, "kick": [0.05] * n, "snare": [0.05] * n}, "buses": {}, "returns": {}}}
    monkeypatch.setattr(c, "meta", lambda: m)
    p = CF.effective("mix.front_back", "mix", "pop_rock")["params"]
    r = RG.get("mix.front_back").fn(c, "mix", p)
    assert list(r["value"]) == ["a"] and not r["fail"], r
    assert "b" in r["note"], r
    # with the lead playing in b too, b is judged and fails
    L2 = _lead_layers("0:E4:16 16:E4:16", bars=4)
    L2["melody"]["patterns"]["m2"] = {"bars": 4, "lead": "0:E4:4"}
    L2["form"]["arrangement"].append({"name": "b", "bars": 4, "play": ["m2"]})
    c2 = Ctx(None, layers=L2, genre="pop_rock")
    monkeypatch.setattr(c2, "meta", lambda: m)
    r = RG.get("mix.front_back").fn(c2, "mix", p)
    assert set(r["value"]) == {"a", "b"} and r["fail"], r


def _span_ctx(monkeypatch, levels):
    """Two lead tracks over verse1, chorus1, verse2, chorus2 (8 s each at 120 bpm), one 5 s phrase in each section;
    `levels` {track: [stem RMS per section]}."""
    import numpy as np
    hop, secs = 0.05, [("verse1", 0, 8), ("chorus1", 8, 16), ("verse2", 16, 24), ("chorus2", 24, 32)]
    c = _ctx()
    monkeypatch.setattr(A, "need", lambda ctx: None)
    monkeypatch.setattr(c, "lead_tracks", lambda: list(levels))
    monkeypatch.setattr(c, "notes", lambda kind="written", tracks=None: [
        {"t": a + 1.0, "dur16": 40, "midi": 64} for _, a, _b in secs])     # 40 sixteenths at 120 bpm: 5 s
    env = {t: np.repeat(np.asarray(v, float), int(8 / hop)).tolist() for t, v in levels.items()}
    meta = {"rms_hop": hop, "stems_rms": env, "sections": [{"name": n, "start": a, "end": b} for n, a, b in secs]}
    monkeypatch.setattr(c, "meta", lambda: meta)
    return c


def test_loudness_span_reads_each_lead(monkeypatch):
    """030 (G6): a piano and a guitar 9 dB apart, each flat within 1 dB, read 9.4 LU on the pooled span and passed;
    each lead's own span is the value now, and pop_rock's chorus-over-verse floor (performance.md R3: the chorus at
    least 2 LU over the verse) fails a lead that does not rise. A lead that rises 6 dB in its choruses passes both."""
    p = CF.effective("performance.loudness_span", "performance", "pop_rock")["params"]
    assert p["min_lu"] == 5 and p["chorus_over_verse_lu"] == 2, p
    q = 10 ** (-0.9 / 20)                                            # 0.9 dB
    flat = {"piano": [0.1, 0.1 * q, 0.1, 0.1 * q], "gtr": [0.035, 0.035 / q, 0.035, 0.035 / q]}
    r = RG.get("performance.loudness_span").fn(_span_ctx(monkeypatch, flat), "performance", p)
    assert r["fail"] and r["value"] == 0.9, r
    assert any(i.startswith("piano: 0.9 LU") for i in r["items"]), r["items"]
    assert any(i.startswith("gtr: 0.9 LU") for i in r["items"]), r["items"]
    assert any(i.startswith("piano: choruses") for i in r["items"]), r["items"]
    up = 10 ** (6 / 20)
    rise = {"piano": [0.05, 0.05 * up, 0.05, 0.05 * up], "gtr": [0.02, 0.02 * up, 0.02, 0.02 * up]}
    r = RG.get("performance.loudness_span").fn(_span_ctx(monkeypatch, rise), "performance", p)
    assert not r["fail"] and r["value"] == 6.0 and not r.get("items"), r
    base = CF.effective("performance.loudness_span", "performance", "jazz_swing_combo")["params"]
    assert base.get("chorus_over_verse_lu") is None                  # other genres: the span alone


if __name__ == "__main__":
    import pytest
    sys.exit(pytest.main([__file__, "-q"]))


# ---------------------------------------------------------------- retro 030 G7: late vibrato
def test_vibrato_onset_token_and_track_default():
    """`vib+35@0.4` holds the pitch for 0.4 s and then reaches its depth; `vib@40%` scales with the note; a track's
    vib_onset / vib_bloom set a plain `vib`; a plain `vib` with none plays as before (0.12 s, 0.1 s bloom)."""
    import numpy as np
    import bank as B
    t, y = B.pitch_curve(B.pitch_arts(["vib+35@0.4"]), 83, 1.2)
    assert np.abs(y[t < 0.4]).max() * 100 < 1.0, np.abs(y[t < 0.4]).max()
    assert np.abs(y[t > 0.6]).max() * 100 >= 30, np.abs(y[t > 0.6]).max()
    t, y = B.pitch_curve(B.pitch_arts(["vib@40%"]), 83, 2.0)
    assert np.abs(y[t < 0.8]).max() < 1e-9 and np.abs(y).max() * 100 > 15
    t, y = B.pitch_curve(B.pitch_arts(["vib"]), 83, 1.2, {"onset": "33%", "bloom": 0.3})
    assert np.abs(y[t < 0.396]).max() < 1e-9
    assert B.vib_spec(True, 1.2) == (20.0, 0.12, 0.1) and B.vib_spec("+30", 1.2) == (30.0, 0.12, 0.1)
    assert B.vib_spec("+30@0.5~0.2", 1.2, 0.3, 0.4) == (30.0, 0.5, 0.2)
    assert B.pitch_arts(["vib+35@0.4", "g-2", "stac"]) == {"vib": "+35@0.4", "g": "-2"}


def test_long_note_motion_reads_the_vibrato_onset(monkeypatch):
    """pop_rock R2 (onset after a third): on a bank guitar lead (plucked: the share is not measured) a `vib` on a
    1.2 s note starting at the bank's 0.12 s warns and names the note; `vib@0.4` or the track's vib_onset passes."""
    fn = RG.get("performance.long_note_motion").fn
    p = CF.effective("performance.long_note_motion", "performance", "pop_rock")["params"]
    assert abs(p["onset_share"] - 1 / 3) < 0.01, p
    tracks = {"gtr": {"inst": {"type": "bank", "def": "guitar.electric.emily"}, "role": "lead"}}
    L = {"brief": {"genre": "pop_rock", "proposed": {"bpm": 100}}, "palette": {"tracks": tracks}}

    def run(art, **tr):
        tracks["gtr"].update(tr)
        c = Ctx(None, layers=L, genre="pop_rock")
        six = c.six
        note = {"t": 0.0, "pos16": 32.0, "dur16": 1.2 / six, "midi": 76, "vel": 0.8, "track": "gtr", "art": art,
                "glide": None, "i": 0, "bar": 2, "sec": "chorus1"}
        monkeypatch.setattr(c, "notes", lambda kind="written", tracks=None: [note])
        return fn(c, "performance", p)
    r = run(["vib+35"])
    assert r["fail"] and len(r["items"]) == 1 and r["items"][0].startswith("gtr bar 3 (chorus1): vibrato at 0.12"), r
    assert not run(["vib+35@0.4"])["fail"]
    assert not run(["vib+35"], vib_onset="35%")["fail"]
    assert run(["vib+35@0.2"], vib_onset=None)["fail"]
    p0 = dict(p, onset_share=None)                                   # without the onset condition: as before
    c = Ctx(None, layers=L, genre="pop_rock")
    monkeypatch.setattr(c, "notes", lambda kind="written", tracks=None: [])
    r = fn(c, "performance", p0)                                   # a plucked lead outside the families: a skip (G8)
    assert "skip" in r and "plucked" in r["skip"], r


# ---------------------------------------------------------------- retro 030 G14: the quick master's contour
def test_quick_master_keeps_the_contour_on_the_contour_path():
    """The render's quick master follows the genre's release dynamics path (retro 030 G14): on a premaster whose
    choruses sit 7 LU over its verses, the plain quick chain at -8.5 LUFS lifts the verses by about 4 LU and the intro
    by about 7; on dynamics "contour" every section's loudness relative to the track is within 1.5 LU of the
    premaster's, under the -1 dB ceiling. The path is chosen by `master.dynamics`, or on engine 2 by the mix genre's
    release master (rock: contour); a project on engine 1 without the key keeps the plain chain."""
    import numpy as np
    import pyloudnorm as pyln
    import studio as S
    x, spans = _song(levels=(-30, -24, -17, -24, -17, -28))
    x = (x * 10 ** ((-16 - pyln.Meter(44100).integrated_loudness(x.T)) / 20)).astype(np.float32)
    c0 = _contour(x, spans)
    assert abs((c0["chorus"] - c0["verse"]) - 7.0) < 0.1, c0
    d = {}
    for mode in ("normal", "contour"):
        y = S.master_quick(x.copy(), {"lufs": -8.5}, 2.5, False, mode, x)
        c = _contour(np.asarray(y, np.float64), spans)
        d[mode] = {k: c[k] - c0[k] for k in c}
        assert np.abs(y).max() <= 10 ** (-1 / 20) + 1e-4
    assert d["normal"]["verse"] > 3.0 and d["normal"]["intro"] > 6.0, d["normal"]    # what 030 heard
    assert max(abs(v) for v in d["contour"].values()) <= 1.5, d["contour"]
    assert S.quick_dynamics({"genre": "rock"}) == "normal"                            # engine 1: as before
    assert S.quick_dynamics({"genre": "rock", "engine": 2}) == "contour"
    assert S.quick_dynamics({"genre": "trap", "engine": 2}) == "normal"
    assert S.quick_dynamics({"genre": "trap", "master": {"dynamics": "contour"}}) == "contour"
    assert S.quick_dynamics({"genre": "rock", "engine": 2, "master": {"dynamics": "normal"}}) == "normal"


# ---------------------------------------------------------------- retro 030 gaps: engine 1 keeps its sound
def test_engine_1_projects_keep_their_sound():
    """The 030 fixes that change a sound are opt-in (brief "engine": 2, written by init; or a key no earlier project
    sets), so the example projects and every published track render as before. Held here part by part against the
    code as it was (f69ed77), on the paths an engine-1 project takes: the quick master's plain chain sample for sample,
    the plain `vib` curve, a bank instrument's preset with no measured fix, no `level_db`. (Whole renders of
    examples/poprock-test.json and examples/engine-test.json and a bank-guitar fixture hashed identical before and
    after, 2026-12-02; too slow for CI.)"""
    import json
    import numpy as np
    import pyloudnorm as pyln
    import pedalboard as pb
    import studio as S
    import bank as B
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    for ex in ("poprock-test.json", "engine-test.json"):
        P = json.load(open(os.path.join(root, "examples", ex)))
        assert "engine" not in P and S.quick_dynamics(P) == "normal", ex
        assert not any("level_db" in tr or "vib_onset" in tr for tr in P["tracks"].values()), ex
        assert not (P.get("mix") or {}).get("premaster_db"), ex

    def old_quick(mix, ms, tail, solo=False):                        # studio.render's quick master at f69ed77
        chain = [pb.HighpassFilter(25)]
        if ms.get("glue", True):
            chain.append(pb.Compressor(ms.get("glue_threshold_db", -14), 2.0, 25, 200))
        mix = pb.Pedalboard(chain)(mix, S.SR)
        mix = S.quick_sat(mix, ms)
        fo = int(min(tail, 2.5) * S.SR)
        mix[:, -fo:] *= np.linspace(1, 0, fo) ** 2
        meter = pyln.Meter(S.SR)
        target = ms.get("lufs", -10.5)
        src = mix.copy()
        L0 = meter.integrated_loudness(src.T)
        if np.isfinite(L0) and not solo:
            g = target - L0
            for _ in range(4):
                mix = S.limit(src * S.db(g), -1.0)
                L = meter.integrated_loudness(mix.T)
                if abs(L - target) < 0.3:
                    break
                g += target - L
        return mix
    x, _ = _song(durs=(2, 3, 3, 3, 3, 2))
    x = x.astype(np.float32)
    for ms in ({}, {"lufs": -8.5, "sat": 0.3, "tape": 0.2, "glue": False}):
        assert np.array_equal(old_quick(x.copy(), ms, 2.0), S.master_quick(x.copy(), ms, 2.0, False, "normal", x))
    assert np.array_equal(old_quick(x.copy(), {}, 2.0, True), S.master_quick(x.copy(), {}, 2.0, True, "contour", x))

    PI = B.PITCH                                                      # bank.pitch_curve's vibrato at f69ed77
    rc = lambda v: 0.5 - 0.5 * np.cos(np.pi * np.clip(v, 0.0, 1.0))
    for tok, cents in (("vib", 20.0), ("vib+30", 30.0)):
        t, y = B.pitch_curve(B.pitch_arts([tok]), 70, 1.3)
        old = cents / 100 * rc((t - PI["vib_delay_s"]) / PI["vib_fade_s"]) * np.sin(
            2 * np.pi * PI["vib_hz"] * np.maximum(t - PI["vib_delay_s"], 0))
        assert np.array_equal(y, old), tok
    st = np.ones((2, 8), np.float32)
    assert S.post_level(st, {"gain_db": -3}) is st

    did = next(k for k, d in B.definitions().items() if B.measured(k) and d.get("kind") == "tonal")
    P1 = {"genre": "rock", "tracks": {"g": {"inst": {"type": "bank", "def": did}}}}
    pre1 = B.prepare_project(json.loads(json.dumps(P1)))["tracks"]["g"]["inst"]["_preset"]
    assert "_fix" not in pre1 and pre1 == B.effective_preset(B.definitions()[did], None, {"type": "bank", "def": did})
    pre2 = B.prepare_project(dict(json.loads(json.dumps(P1)), engine=2))["tracks"]["g"]["inst"]["_preset"]
    assert pre2.get("_fix"), did


# ---------------------------------------------------------------- retro 030 G11: scoop and bend lengths per note
def test_scoop_and_bend_length_token():
    """`scoop-1~0.04` reaches the note's pitch (within 5 cents) by 0.05 s, the default scoop only by 0.09 s;
    `bend-2@0.05~0.08` holds the picked pitch for 0.05 s and is on pitch at 0.13 s; `fall-3~0.1` leaves over the last
    0.1 s. Without a suffix every curve is the one the constants drew before; the wheel messages follow the token; an
    unknown suffix on a bank track fails validate (it was ignored with a render warning)."""
    import numpy as np
    import bank as B
    from v2 import layers as LY
    PI = B.PITCH
    rc = lambda x: 0.5 - 0.5 * np.cos(np.pi * np.clip(x, 0.0, 1.0))

    def cents_at(tok, s, dur=1.2):
        t, y = B.pitch_curve(B.pitch_arts([tok]), 64, dur)
        return abs(y[np.argmin(abs(t - s))]) * 100
    assert cents_at("scoop-1~0.04", 0.05) < 5 and cents_at("scoop-1", 0.05) > 5
    assert cents_at("scoop-1", 0.09) < 5
    assert cents_at("scoop-0.5~0.04", 0.02) > 10
    assert cents_at("bend-2@0.05~0.08", 0.04) > 199 and cents_at("bend-2@0.05~0.08", 0.13) < 1
    assert cents_at("bend-2", 0.13) > 5 and cents_at("bend-2~0.08", 0.115) < 1      # the 0.03 s wait is kept
    t, y = B.pitch_curve(B.pitch_arts(["fall-3~0.1"]), 64, 1.2)
    assert np.abs(y[t < 1.095]).max() < 1e-9 and abs(y[-1] + 3) < 1e-6
    # without a suffix: exactly the curves the constants drew before (no existing render moves)
    t = np.arange(0.0, 1.2 + 1e-9, PI["step_s"])
    old = {"scoop-2": -2 * (1 - rc(t / PI["scoop_s"])),
           "bend": -1 * (1 - rc((t - PI["bend_wait_s"]) / PI["bend_s"])),
           "doit+2": 2 * rc((t - (1.2 - PI["fall_s"])) / PI["fall_s"])}
    for tok, want in old.items():
        assert np.array_equal(B.pitch_curve(B.pitch_arts([tok]), 64, 1.2)[1], want), tok
    # the pitch-wheel messages carry the shorter scoop: back at the note's wheel value by 0.05 s
    inst, d = {"type": "bank", "def": "t", "_preset": {}}, {"kind": "tonal", "range": ["A0", "C8"]}

    def wheel(tok):
        ms = B.messages("x", inst, d, [dict(t=0.0, midi=64, dur=1.0, vel=0.8, art=[tok])], 120, 44100 * 2)
        pw = [(m[0], m[2]) for m in ms if m[1] == "pw"]
        return [v for n, v in pw if n <= int(0.05 * 44100)][-1], pw[-1][1]
    (short, end_s), (dflt, end_d) = wheel("scoop-1~0.04"), wheel("scoop-1")
    assert short == end_s and dflt != end_d, (short, end_s, dflt, end_d)
    # validate: an unknown suffix on a bank track is an error; on another instrument it is not the bank's to read
    L = {"palette": {"tracks": {"gtr": {"inst": {"type": "bank", "def": "x"}, "role": "lead"},
                                "sx": {"inst": {"type": "sax"}}}},
         "melody": {"patterns": {"a": {"bars": 1, "gtr": "0:E4:4/scoop-1~0.04 4:G4:4/bend-2@0.05~0.08"}}},
         "performance": {"articulate": {"a": {"gtr": {"0": {"art": ["scoop-1~0.04", "vib+30@0.4~0.3"]}}}}}}
    assert LY.pitch_art_errors(L) == []
    L["melody"]["patterns"]["a"]["gtr"] = "0:E4:4/scoop-1@0.1 4:G4:4"
    L["performance"]["articulate"]["a"]["gtr"]["0"]["art"] = ["scoop~fast"]
    errs = LY.pitch_art_errors(L)
    assert len(errs) == 2 and "scoop-1@0.1" in errs[0] and "scoop~fast" in errs[1], errs
    errs, _ = LY.validate(dict(L, form={"arrangement": [{"name": "s", "bars": 1, "play": ["a"]}]}))
    assert any("scoop~fast" in e for e in errs), errs
    L["melody"]["patterns"]["a"] = {"bars": 1, "sx": "0:E4:4/scoop-1@0.1"}
    L["performance"]["articulate"] = {}
    assert LY.pitch_art_errors(L) == []


# ---------------------------------------------------------------- 031 G11: chorus over the verse before it
def test_energy_curve_names_a_chorus_short_over_its_verse(monkeypatch):
    """form.pop_rock.R2: each chorus at least 2 LU over the verse before it. 031 v007: chorus 1 was 1.1 LU over
    verse 1b and the check passed on rank and span alone; now the pair is named (a warn in pop_rock)."""
    eff = CF.effective("form.energy_curve", "form", "pop_rock")
    assert eff["params"]["lift_lu"] == 2 and eff["severity"] == "warn", eff
    names = ["intro", "verse1a", "verse1b", "chorus1", "verse2", "chorus2"]
    energy = {"intro": 1, "verse1a": 2, "verse1b": 3, "chorus1": 4, "verse2": 3, "chorus2": 5}
    lufs = {"intro": -24.0, "verse1a": -18.0, "verse1b": -16.0, "chorus1": -15.0, "verse2": -16.5, "chorus2": -12.0}
    c = Ctx(None, layers={"brief": {"genre": "pop_rock"},
                          "form": {"marks": {"sections": {k: {"energy": v} for k, v in energy.items()}}}},
            genre="pop_rock")
    c.sections = lambda: [{"name": n} for n in names]
    monkeypatch.setattr(A, "need", lambda ctx: None)
    monkeypatch.setattr(A, "section_lufs", lambda ctx, which="premaster": lufs)
    r = RG.get("form.energy_curve").fn(c, "form", eff["params"])
    assert r["fail"] and r["items"] == ["chorus1 is +1.0 LU over verse1b (at least 2)"], r
    assert r["value"]["chorus_over_verse"] == {"chorus1 over verse1b": 1.0, "chorus2 over verse2": 4.5}, r
    lufs["chorus1"] = -13.5
    assert not RG.get("form.energy_curve").fn(c, "form", eff["params"])["fail"]


# ---------------------------------------------------------------- 031 G17: the events Form built are re-read at Mix
def test_mix_rereads_a_kit_stop_form_counted(monkeypatch):
    """031: chorus 3a's kit-only stop was the one highlight in bars 39-84 (a dip of 8.5 dB at Groove, the pitched
    parts playing through it); its depth hangs on Mix's levels and no check tied Mix to it. Now the event checks run
    at Mix (and pop_rock's detail.dropout_depth with them): a mix that raises the piano across the stop, so the dip
    no longer reads as a highlight, fails at Mix."""
    mix = CF.ids_for(["mix"], "pop_rock")
    for cid in ("events.highlight_drought", "events.drought_bars", "detail.dropout_depth"):
        assert cid in mix, cid
    eff = CF.effective("events.highlight_drought", "mix", "pop_rock")
    assert eff["severity"] == "error" and eff["params"]["max_bars"] == 32, eff
    assert CF.effective("detail.dropout_depth", "mix", "pop_rock")["severity"] == "warn"
    held = {"events": {"longest_without_highlight": {"bars": "39-67", "n": 29},
                       "events": [{"bar": 68, "beats": 1, "cls": "highlight", "kinds": ["dip"]}]}}
    filled = {"events": {"longest_without_highlight": {"bars": "39-84", "n": 46}, "events": []}}
    monkeypatch.setattr(A, "need", lambda ctx: None)
    monkeypatch.setattr(A, "_engine_bars_note", lambda ctx: None)
    monkeypatch.setattr(A, "ride", lambda ctx: (held, {}))
    c = _ctx()
    assert CK.run_one(c, "events.highlight_drought", "mix")["result"] == "pass"
    monkeypatch.setattr(A, "ride", lambda ctx: (filled, {}))
    r = CK.run_one(_ctx(), "events.highlight_drought", "mix")
    assert r["result"] == "fail" and "39-84" in r["message"], r


def test_chamber_score_accepts_the_sub_bands_at_the_limit():
    """033 (chamber_score): the trial master of v020 put 31.5-63 Hz at the +4 dB limit (no bass instrument) and
    mix.trial_master failed on it, though master.chamber_score.R5 says to accept exactly that. The genre counts
    master.eq_at_limit (and so mix.trial_master) from 80 Hz: those bands are not counted, 2-4 kHz still fails."""
    ep = CF.effective("master.eq_at_limit", "master", "chamber_score")["params"]
    assert ep["min_hz"] == 80, ep
    v020 = ["31.5", "40.0", "50.0", "63.0", "2000", "2500", "3150", "4000"]
    counted, low = MC.split_counted(v020, ep)
    assert counted == ["2000", "2500", "3150", "4000"] and low == ["31.5", "40.0", "50.0", "63.0"], (counted, low)
