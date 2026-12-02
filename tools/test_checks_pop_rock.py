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


if __name__ == "__main__":
    import pytest
    sys.exit(pytest.main([__file__, "-q"]))
