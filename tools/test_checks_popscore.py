"""Tests for the hip hop, pop rock, Latin pop, cinematic hybrid and chamber score checks
(engine/checks/genre_popscore.py, base.d/popscore.json), one synthetic fixture per check
(docs/genres/<genre>/<step>.md "Checks needed").

    python3 -m pytest tools/test_checks_popscore.py -q

Nothing renders: every fixture is a small project split into layers in memory; checks that read a render get a fake
one (a meta with stems_rms, a synthetic master) through FakeCtx and monkeypatch.
"""
import json
import os
import sys

import numpy as np
import pytest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "engine"))
sys.path.append(os.path.join(ROOT, "tools"))

import checks as CK  # noqa: E402,F401  (registers every check)
from checks import audio as A  # noqa: E402
from checks import config as CF  # noqa: E402
from checks import registry as RG  # noqa: E402
from checks.ctx import Ctx  # noqa: E402
from v2 import layers as LY  # noqa: E402
from v2 import workflow as W  # noqa: E402

GENRES = ("hiphop", "pop_rock", "latin_pop", "cinematic_hybrid", "chamber_score")
BASE = CF.base()["checks"]
IDS = tuple(json.load(open(os.path.join(ROOT, "engine", "checks", "base.d", "popscore.json")))["checks"])
LISTED = (
    "form.section_types", "form.timing_marks", "form.leadin_drop", "form.tempo_map", "harmony.loop_form",
    "harmony.forms_differ", "song.forms_and_sketch", "song.first_chorus_time", "melody.motif_length",
    "melody.small_changes", "melody.diatonic_share", "groove.backbeat_share",
    "groove.roll_target", "groove.section_patterns", "groove.playable_kit", "groove.fill_density",
    "groove.cell_match", "groove.stack_scatter", "bass.in_key", "bass.glides", "bass.range", "bass.sub_fundamental",
    "palette.bass_harmonics", "palette.kick_tail", "palette.kick_sub_tuning", "palette.low_reach", "palette.texture_lpf",
    "palette.guitar_pair", "parts.pair_differs", "parts.bass_kick_lock", "parts.register_overlap",
    "parts.kit_absent", "performance.repeat_variation", "performance.glide_range", "detail.section_setup",
    "detail.dropout_depth", "detail.sweetening_level", "detail.device_kinds", "detail.device_rate",
    "mix.drums_on_top", "mix.stage", "mix.lead_slot", "mix.wet_dry", "mix.bus_compression", "mix.fx_allowed",
    "master.loud_section_lufs", "master.climax_short_term", "master.no_inversion", "master.dynamic_complexity")

KICK = "x...x...x...x..."
SNARE = "....x.......x..."
HAT = "x.x.x.x.x.x.x.x."


def project():
    """A minimal 140 bpm beat: intro (1 bar), verse (2), hook (2); kick, snare, hats, an 808, a lead, a pad."""
    return {
        "title": "popscore fixture", "bpm": 140, "key": "C minor",
        "tracks": {
            "kick": {"inst": {"type": "kitkick", "tune": 55.0}, "role": "kick"},
            "snare": {"inst": {"type": "kitsnare"}, "role": "snare"},
            "hat": {"inst": {"type": "kithat"}, "role": "hats"},
            "sub": {"inst": {"type": "808", "glide_ms": 120}, "role": "808"},
            "lead": {"inst": {"type": "pluck"}, "role": "lead"},
            "pad": {"inst": {"type": "pad"}, "role": "pad"},
        },
        "patterns": {
            "beat": {"bars": 1, "kick": KICK, "snare": SNARE, "hat": HAT},
            "low": {"bars": 1, "sub": "0:C2:4 4:C2:4 8:Eb2:4 12:G1:4"},
            "tune": {"bars": 2, "lead": "0:C5:2 2:Eb5:2 4:G5:4 8:F5:2 10:Eb5:2 12:C5:4 "
                                        "16:C5:2 18:Eb5:2 20:G5:4 24:Bb5:2 26:G5:2 28:C5:4"},
            "chords": {"bars": 2, "pad": {"chords": "Cm:16 Ab:16", "style": "sustain"}},
        },
        "arrangement": [
            {"name": "intro", "bars": 1, "play": ["chords"]},
            {"name": "verse", "bars": 2, "play": ["beat", "low", "chords"]},
            {"name": "hook", "bars": 2, "play": ["beat", "low", "tune", "chords"]},
        ],
    }


class FakeCtx(Ctx):
    """A Ctx with a fake render: meta (stems_rms per track, rms_hop) and a master report."""
    fake_meta = None
    fake_report = None

    @property
    def render(self):
        return {"ver": "v1", "wav": "/nonexistent.wav", "premaster": "/nonexistent.pre.wav",
                "meta": "/nonexistent.json", "project": "/nonexistent.project.json"} if self.fake_meta else None

    def meta(self):
        return self.fake_meta

    def master_report(self):
        return self.fake_report


def ctx_of(P, marks=None, step="groove", genre="hiphop", meta=None, brief=None):
    wf = W.load(genre)
    L = LY.split(P, bass=wf["bass"], tempo_layer=W.tempo_layer(wf))[0]
    for ly, m in (marks or {}).items():
        L.setdefault(ly, {}).setdefault("marks", {}).update(m)
    L["brief"].update(brief or {})
    c = FakeCtx(None, unit=W.unit_of(wf, step), steps=[step], layers=L, genre=genre, wf=wf)
    if meta is not None:
        c.fake_meta = meta
        c.fake_report = {"out": {}}
    return c


def run(cid, P, marks=None, step="groove", genre="hiphop", meta=None, brief=None, **over):
    p = dict(BASE[cid]["params"])
    p.update(over)
    return RG.get(cid).fn(ctx_of(P, marks, step, genre, meta, brief), step, p)


def secs_meta(P, hop=0.05, rms=None):
    """A meta whose sections follow the arrangement at the project's tempo; rms: {track: level or fn(t) -> level}."""
    bar = 4 * 60.0 / P["bpm"]
    out, t = [], 0.0
    for a in P["arrangement"]:
        out.append({"name": a["name"], "start": t, "end": t + a["bars"] * bar, "bars": a["bars"]})
        t += a["bars"] * bar
    n = int(t / hop) + 1
    st = {}
    for k, v in (rms or {}).items():
        st[k] = [float(v(i * hop) if callable(v) else v) for i in range(n)]
    return {"sections": out, "stems_rms": st, "rms_hop": hop}


def tone(seconds, db=-20.0, hz=100.0):
    t = np.arange(int(seconds * 44100)) / 44100.0
    y = (10 ** (db / 20) * np.sqrt(2) * np.sin(2 * np.pi * hz * t)).astype(np.float32)
    return np.stack([y, y])


# ---------------------------------------------------------------- registry and config

def test_registered_and_off_in_base():
    for cid in IDS:
        assert RG.get(cid), cid
        b = BASE[cid]
        assert b["severity"] == "off" and b["steps"] == [] and b["source"] and b["rules"], cid
    assert sorted(IDS) == sorted(LISTED)


def test_genre_configs_resolve():
    used = set()
    for g in GENRES:
        G = CF.genre_config(g)
        wf = W.load(g)
        assert G["engine_genre"]
        for step, ss in G["steps"].items():
            assert W.units_of(wf, step), (g, step)
            for cid in ss:
                assert RG.get(cid) or cid == "scope.layer_ownership", (g, cid)
                assert CF.effective(cid, step, g) is not None
                used.add(cid)
        used |= set(G["checks"])
    assert not set(IDS) - used, sorted(set(IDS) - used)


# ---------------------------------------------------------------- form and song

def test_section_types():
    P = project()
    m = {"form": {"sections": {"intro": {"type": "intro"}, "verse": {"type": "verse"}, "hook": {"type": "chorus"}}}}
    r = run("form.section_types", P, m, step="form", types=["intro", "verse", "chorus"], required=["verse", "chorus"])
    assert not r["fail"] and r["value"] == ["intro", "verse", "chorus"], r
    r = run("form.section_types", P, m, step="form", types=["verse", "chorus"], required=["verse", "chorus"])
    assert r["fail"], r   # the intro is not an allowed type
    acts = {"form": {"sections": {"intro": {"act": "setup"}, "verse": {"act": "climax"}, "hook": {"act": "build"}}}}
    r = run("form.section_types", P, acts, step="form", key="act", types=["setup", "build", "climax", "coda"],
            required=["setup", "build", "climax"], ordered=True)
    assert r["fail"] and any("order" in i for i in r["items"]), r
    r = run("form.section_types", P, {"form": {"acts": "sections"}}, step="form", key="act", alt_ok=True)
    assert not r["fail"], r


def test_timing_marks():
    P = project()
    r = run("form.timing_marks", P, step="form", intro_max_s=16, chorus_by_s=60)
    assert r["fail"] and "no chorus" in r["items"], r   # the hook is not named chorus
    m = {"form": {"sections": {"hook": {"type": "chorus"}}}}
    r = run("form.timing_marks", P, m, step="form")
    assert not r["fail"] and r["value"]["intro_s"] == pytest.approx(1.7, abs=0.1), r
    r = run("form.timing_marks", P, m, step="form", intro_max_s=1)
    assert r["fail"], r
    r = run("form.timing_marks", P, m, step="form", intro_max_s=1, by_strand={"ballad": {"intro_max_s": 30}},
            brief={"strand": "ballad"})
    assert not r["fail"], r


def test_leadin_drop(monkeypatch):
    P = project()
    m = {"form": {"sections": {"verse": {"act": "build"}, "hook": {"act": "climax"}}}}
    meta = secs_meta(P)
    assert run("form.leadin_drop", P, m, step="form").get("fail")   # no render
    hook0 = meta["sections"][2]["start"]
    n = int(meta["sections"][2]["end"] * 44100) + 44100
    t = np.arange(n) / 44100.0
    y = np.sin(2 * np.pi * 50 * t) * 0.3
    quiet = y * np.where((t > hook0 - 4 * 60.0 / P["bpm"]) & (t < hook0), 0.01, 1.0)   # the low end drops out
    monkeypatch.setattr(A, "audio", lambda ctx, which="premaster": np.stack([quiet, quiet]).astype(np.float32))
    r = run("form.leadin_drop", P, m, step="form", meta=meta, min_db=10)
    assert not r["fail"] and r["value"] > 10, r
    monkeypatch.setattr(A, "audio", lambda ctx, which="premaster": np.stack([y, y]).astype(np.float32))
    r = run("form.leadin_drop", P, m, step="form", meta=meta, min_db=10)
    assert r["fail"], r


def test_tempo_map():
    P = project()
    P["bpm"] = 160
    r = run("form.tempo_map", P, step="form", genre="chamber_score", brief={"metre": "3/4"})
    assert r["fail"] and "verse: no tempo" in r["items"], r   # every section needs its own tempo
    c = ctx_of(P, step="form", genre="chamber_score", brief={"metre": "3/4"})
    c.layers["form"]["arrangement"] = [{"name": "a", "bars": 4, "bpm": 160}, {"name": "b", "bars": 4, "bpm": 120}]
    p = dict(BASE["form.tempo_map"]["params"])
    r = RG.get("form.tempo_map").fn(c, "form", p)
    assert r["fail"] and any("b: 120" in i for i in r["items"]), r
    c.layers["form"].setdefault("marks", {})["sections"] = {"b": {"tempo_reason": "a slow coda"}}
    c.layers["form"]["arrangement"][1]["bpm"] = [120, 100]
    r = RG.get("form.tempo_map").fn(c, "form", p)
    assert not r["fail"], r
    c.layers["groove"]["arrangement"] = [{"name": "a", "bpm": 150}]
    assert RG.get("form.tempo_map").fn(c, "form", p)["fail"]


def test_loop_form():
    P = project()
    r = run("harmony.loop_form", P, step="harmony")
    assert not r["fail"] and r["value"]["forms"] == 1, r
    P["patterns"]["chords"]["pad"]["chords"] = "Cm:16 Ab:16 Fm:16"
    P["patterns"]["chords"]["bars"] = 3
    r = run("harmony.loop_form", P, step="harmony")
    assert r["fail"], r   # a three-bar form


def test_forms_differ():
    P = project()
    c = ctx_of(P, step="harmony", genre="pop_rock")
    c.layers["harmony"]["charts"] = {"verse": "Cm:16 Ab:16", "chorus": "Cm:16 Ab:16"}
    p = dict(BASE["harmony.forms_differ"]["params"])
    r = RG.get("harmony.forms_differ").fn(c, "harmony", p)
    assert r["fail"] and r["value"] == 1, r
    c.layers["harmony"]["marks"] = {"one_progression": "a one-chord-loop song"}
    assert not RG.get("harmony.forms_differ").fn(c, "harmony", p)["fail"]
    c = ctx_of(P, step="harmony", genre="pop_rock")
    c.layers["harmony"]["charts"] = {"verse": "Fm:16 Bb:16", "chorus": "Cm:16 Ab:16"}
    assert not RG.get("harmony.forms_differ").fn(c, "harmony", p)["fail"]
    c.layers["harmony"]["charts"] = {"a": "Fm:16 Bb:16", "b": "Fm:16 Bb:16"}
    c.layers["harmony"]["marks"] = {"sections": {"a": {"form": "verse"}, "b": {"form": "chorus"}}}
    assert RG.get("harmony.forms_differ").fn(c, "harmony", p)["fail"]


def test_forms_and_sketch():
    P = project()
    P["patterns"]["vchords"] = {"bars": 4, "pad": {"chords": "Cm:16 Ab:16 Fm:16 G:16", "style": "sustain"}}
    P["patterns"]["chords"]["pad"]["chords"] = "Cm:16 Ab:16 Eb:16 Bb:16"
    P["patterns"]["chords"]["bars"] = 4
    P["arrangement"][1]["play"] = ["beat", "low", "vchords"]
    m = {"harmony": {"sections": {"vchords": {"form": "verse"}, "chords": {"form": "chorus"}},
                     "form_sketch": [{"form": "verse", "bars": 16}, {"form": "chorus", "bars": 8},
                                     {"form": "verse", "bars": 16}, {"form": "chorus", "bars": 16}]}}
    r = run("song.forms_and_sketch", P, m, step="harmony", genre="pop_rock", brief={"length": "1:30-2:00"})
    assert not r["fail"], r   # 56 bars at 140 = 96 s
    r = run("song.forms_and_sketch", P, m, step="harmony", genre="pop_rock", brief={"length": "3:00-4:00"})
    assert r["fail"] and any("sketch length" in i for i in r["items"]), r
    m["harmony"].pop("form_sketch")
    r = run("song.forms_and_sketch", P, m, step="harmony", genre="pop_rock")
    assert r["fail"] and any("no form sketch" in i for i in r["items"]), r


def test_first_chorus_time():
    P = project()
    sk = {"harmony": {"form_sketch": [["intro", 4], ["verse", 16], ["chorus", 8]]}}
    r = run("song.first_chorus_time", P, sk, step="harmony", genre="pop_rock")
    assert not r["fail"] and r["value"] == pytest.approx(34.3, abs=0.1), r
    sk["harmony"]["form_sketch"] = [["intro", 8], ["verse", 16], ["pre", 8], ["verse", 8], ["chorus", 8]]
    assert run("song.first_chorus_time", P, sk, step="harmony", genre="pop_rock")["fail"]
    assert run("song.first_chorus_time", P, sk, step="harmony", genre="pop_rock", skip_strands=["ballad"],
               brief={"strand": "ballad"}).get("na")


# ---------------------------------------------------------------- melody

def test_motif_length():
    P = project()
    assert run("melody.motif_length", P, step="melody")["fail"]   # no motif declared
    assert not run("melody.motif_length", P, {"melody": {"motif": {"bars": 2}}}, step="melody")["fail"]
    assert run("melody.motif_length", P, {"melody": {"motif": {"bars": 8}}}, step="melody")["fail"]


def test_small_changes():
    P = project()
    m = {"melody": {"motif": {"bars": 1}}}
    r = run("melody.small_changes", P, m, step="melody")
    assert not r["fail"], r   # the second statement changes one note of the first
    P["patterns"]["tune"]["lead"] = "0:C5:4 4:Eb5:4 8:G5:4 12:C6:4 16:C5:4 20:Eb5:4 24:G5:4 28:C6:4"
    r = run("melody.small_changes", P, m, step="melody")
    assert r["fail"] and r["value"]["varied"] == 0, r   # every statement identical
    P["patterns"]["tune"]["lead"] = "0:C5:4 4:Eb5:4 8:G5:4 12:C6:4 16:D5:2 18:F5:2 20:Ab5:2 22:B5:2 24:D6:8"
    r = run("melody.small_changes", P, m, step="melody")
    assert r["fail"] and r["value"]["max_diff"] > 0.5, r   # a new tune, not a small change


def test_diatonic_share():
    P = project()
    r = run("melody.diatonic_share", P, step="melody", genre="chamber_score")
    assert not r["fail"] and r["value"] == 1.0, r
    P["patterns"]["tune"]["lead"] = "0:C5:2 2:Db5:2 4:E5:4 8:F#5:2 10:A5:2 12:C5:4 16:C5:4 20:B5:4 24:Db5:4 28:C5:4"
    r = run("melody.diatonic_share", P, step="melody", genre="chamber_score")
    assert r["fail"], r
    col = [[4, 2], [4, 4], [4, 8], [4, 10], [5, 0], [5, 4], [5, 8]]   # bars 4-5 of the track: hook bars 1-2
    r = run("melody.diatonic_share", P, {"melody": {"colour": col}}, step="melody", genre="chamber_score")
    assert not r["fail"], r


# ---------------------------------------------------------------- groove and bass

def test_backbeat_share():
    P = project()
    r = run("groove.backbeat_share", P)
    assert not r["fail"] and r["value"] == 1.0, r
    P["patterns"]["beat"]["snare"] = "........x......."   # beat 3: a halftime backbeat
    assert run("groove.backbeat_share", P)["fail"]
    assert not run("groove.backbeat_share", P, {"groove": {"pocket": "halftime"}})["fail"]
    assert not run("groove.backbeat_share", P, {"form": {"sections": {"verse": {"pocket": "halftime"},
                                                                      "hook": {"pocket": "halftime"}}}})["fail"]
    r = run("groove.backbeat_share", P, {"groove": {"halftime_bars": [2, 3, 4, 5]}})
    assert not r["fail"], r
    # 031 retro G14: by section and bar in it, the same bars (a renamed section marks nothing)
    by_sec = [{"sec": "verse", "bar": 1, "bars": 2}, "hook:1", "hook:2"]
    assert run("groove.backbeat_share", P, {"groove": {"halftime_bars": by_sec}}) == r
    assert run("groove.backbeat_share", P, {"groove": {"halftime_bars": ["chorus:1", "chorus:2"]}})["fail"]


def test_passing_marks_by_section_and_bar():
    """031 retro G14: parts.marks.passing by section, bar and 16th reads as the song position it names."""
    from checks import music as MU

    class C:
        def sections(self):
            return [{"name": "intro", "bar0": 1, "bars": 1}, {"name": "verse", "bar0": 2, "bars": 2}]

        def marks(self, ly):
            return {"passing": ["piano:3", {"track": "piano", "sec": "verse", "bar": 2, "step": 6},
                                {"track": "piano", "sec": "bridge", "bar": 1}]} if ly == "parts" else {}
    assert MU.passing_keys(C()) == {"piano:3", "piano:38"}


def test_roll_target():
    P = project()
    assert run("groove.roll_target", P).get("na")   # straight 8ths: no roll
    P["patterns"]["beat"]["hat"] = "x...x...x...x...x...x...xxxxxxxx"   # a 32nd roll onto the next downbeat
    r = run("groove.roll_target", P)
    assert not r["fail"] and r["value"] >= 1, r
    P["patterns"]["beat"]["hat"] = "x...x...x...x...x...x.xxxxx...x."   # a roll landing on the last 16th
    r = run("groove.roll_target", P)
    assert r["fail"] and any("lands" in i for i in r["items"]), r


def test_section_patterns():
    P = project()
    P["arrangement"] = [{"name": "verse", "bars": 2, "play": ["beat"]}, {"name": "chorus", "bars": 2, "play": ["beat"]}]
    r = run("groove.section_patterns", P, genre="pop_rock")
    assert r["fail"], r   # the same beat in both
    P["tracks"]["ride"] = {"inst": {"type": "kitride"}, "role": "ride"}
    P["patterns"]["big"] = {"bars": 1, "kick": "x.....x.x.......", "snare": SNARE, "ride": HAT}
    P["arrangement"][1]["play"] = ["big"]
    assert not run("groove.section_patterns", P, genre="pop_rock")["fail"]


def test_playable_kit():
    P = project()
    r = run("groove.playable_kit", P, genre="pop_rock")
    assert not r["fail"] and r["value"] == 3, r
    for k in ("ride", "crash", "tom"):
        P["tracks"][k] = {"inst": {"type": "kit" + k}, "role": k if k != "crash" else "cymbals"}
    P["patterns"]["beat"].update({"ride": "x.x.x.x.x.x.x.x.", "crash": "x...............", "tom": "x..............."})
    r = run("groove.playable_kit", P, genre="pop_rock")
    assert r["fail"] and r["value"] >= 5 and any("hat and ride" in i for i in r["items"]), r


def test_fill_density():
    P = project()
    assert run("groove.fill_density", P, genre="pop_rock").get("na")
    P["patterns"]["fill"] = {"bars": 1, "snare": "....x.x.xxxxxxxx", "kick": "x..............."}
    P["arrangement"] = [{"name": "verse", "bars": 4, "play": ["beat"], "fill": {"pattern": "fill"}},
                        {"name": "chorus", "bars": 4, "play": ["beat"]}]
    r = run("groove.fill_density", P, genre="pop_rock")
    assert not r["fail"], r
    m = {"groove": {"fills": [{"sec": "verse", "bar": 4, "bars": 2}]}}
    r = run("groove.fill_density", P, m, genre="pop_rock")
    assert r["fail"] and any("2 bars" in i for i in r["items"]), r


CELLS = {"derecho": {"bongo": {"steps": [0, 2, 4, 6, 8, 10, 12, 14], "grid": 16}},
         "majao": {"bongo": {"steps": [1, 3, 6, 9, 11, 13, 15], "grid": 16}}}


def test_cell_match():
    P = project()
    P["tracks"]["bongo"] = {"inst": {"type": "bongo"}, "role": "perc"}
    P["patterns"]["bong"] = {"bars": 1, "bongo": "x.x.x.x.x.x.x.x."}
    P["arrangement"] = [{"name": "verse", "bars": 2, "play": ["bong"]}, {"name": "chorus", "bars": 2, "play": ["bong"]}]
    sets = {"verse": "derecho", "chorus": "majao"}
    assert run("groove.cell_match", P, genre="latin_pop")["fail"]   # no templates
    r = run("groove.cell_match", P, {"groove": {"cells": CELLS}}, genre="latin_pop", sets_by_kind=sets)
    assert r["fail"] and any("chorus" in i for i in r["items"]), r   # the chorus plays derecho, not majao
    r = run("groove.cell_match", P, {"groove": {"cells": CELLS}}, genre="latin_pop", sets_by_kind={"verse": "derecho"})
    assert not r["fail"], r
    assert run("groove.cell_match", P, {"groove": {"cells": CELLS}}, genre="latin_pop", strands=["bachata"],
               brief={"strand": "urbano"}).get("na")
    strum = {"groove": {"strum": {"track": "bongo", "steps": [0, 2, 4, 6, 8, 10, 12, 14], "grid": 16}}}
    assert not run("groove.cell_match", P, strum, step="parts", genre="latin_pop", part="strum")["fail"]


def test_stack_scatter():
    P = project()
    P["tracks"]["taiko"] = {"inst": {"type": "taiko"}, "role": "perc"}
    P["tracks"]["timp"] = {"inst": {"type": "bassdrum"}, "role": "perc"}
    P["patterns"]["beat"].update({"taiko": KICK, "timp": KICK})
    r = run("groove.stack_scatter", P, step="parts", genre="cinematic_hybrid")
    assert r["fail"], r   # kick, snare, hat and timpani all at 0 ms
    for t, ms in (("kick", 0), ("snare", 12), ("hat", 5), ("timp", 20)):
        P["tracks"][t]["push_ms"] = ms
    r = run("groove.stack_scatter", P, step="parts", genre="cinematic_hybrid")
    assert not r["fail"], r


def test_bass_in_key():
    P = project()
    r = run("bass.in_key", P)
    assert not r["fail"] and r["value"] == 1.0, r
    P["patterns"]["low"]["sub"] = "0:C2:4 4:Db2:4 8:Eb2:4 12:G1:4"
    assert run("bass.in_key", P)["fail"]
    P["patterns"]["low"]["sub"] = "0:C2:4 4:Db2:4~ 8:Eb2:4 12:G1:4"   # a glide's passing note is free
    assert not run("bass.in_key", P)["fail"]


def test_bass_glides():
    P = project()
    assert run("bass.glides", P).get("na")   # no strand rule
    P["patterns"]["low"]["sub"] = "0:C2:4 4:C3:4~ 8:Eb2:4 12:G1:4"
    b = {"strand": "drill_chicago"}
    r = run("bass.glides", P, brief=b, by_strand={"drill_chicago": {"max": 0}, "drill_uk": {"min_per8": 1}})
    assert r["fail"], r
    r = run("bass.glides", P, brief={"strand": "drill_uk"},
            by_strand={"drill_chicago": {"max": 0}, "drill_uk": {"min_per8": 1}})
    assert not r["fail"], r


def test_bass_range():
    P = project()
    assert not run("bass.range", P, genre="latin_pop", floor_midi=31)["fail"]   # G1 is 31
    r = run("bass.range", P, genre="latin_pop", floor_midi=33)
    assert r["fail"] and r["value"] == 31, r
    assert run("bass.range", P, genre="latin_pop", floor_midi=33, skip_strands=["urbano"],
               brief={"strand": "urbano"}).get("na")


def test_sub_fundamental():
    P = project()
    r = run("bass.sub_fundamental", P, step="palette")
    assert r["fail"] and r["value"] == 0.25, r   # C2 (65.4 Hz) and Eb2 sit over 60 Hz; only G1 (49 Hz) is sub
    P["patterns"]["low"]["sub"] = "0:C1:4 4:C1:4 8:Eb1:4 12:G1:4"
    assert not run("bass.sub_fundamental", P, step="palette")["fail"]
    P["patterns"]["low"]["sub"] = "0:C3:4 4:C3:4 8:Eb3:4 12:G1:4"
    r = run("bass.sub_fundamental", P, step="palette")
    assert r["fail"] and r["value"] == 0.25, r
    assert run("bass.sub_fundamental", P, step="palette", skip_strands=["golden"], brief={"strand": "golden"}).get("na")
    r = run("bass.sub_fundamental", P, step="palette", range_hz=[40, 200], share=1.0)   # the dubstep form
    assert not r["fail"], r


# ---------------------------------------------------------------- palette

def test_bass_harmonics(monkeypatch):
    P = project()
    assert run("palette.bass_harmonics", P, step="palette")["fail"]   # no render
    TH = [25, 31.5, 40, 50, 63, 80, 100, 125, 160, 200, 250, 315, 400, 500, 630, 800, 1000, 1250, 1600, 2000,
          2500, 3150, 4000, 5000, 6300, 8000, 10000, 12500]
    monkeypatch.setattr(A, "third", lambda: TH)
    pw = [1e-3 if 30 <= c <= 60 else (1e-4 if 100 <= c <= 300 else 1e-9) for c in TH]   # 10 dB under: fine
    monkeypatch.setattr(A, "stem_bands", lambda ctx, section=None: {"sub": pw})
    r = run("palette.bass_harmonics", P, step="palette", meta=secs_meta(P))
    assert not r["fail"], r
    pw2 = [1e-3 if 30 <= c <= 60 else 1e-9 for c in TH]   # a pure sine: nothing on a phone
    monkeypatch.setattr(A, "stem_bands", lambda ctx, section=None: {"sub": pw2})
    assert run("palette.bass_harmonics", P, step="palette", meta=secs_meta(P))["fail"]
    assert run("palette.bass_harmonics", P, step="palette", skip_strands=["boombap"],
               brief={"strand": "boombap"}).get("na")


def _kick_env(decay_db_per_s, P):
    """An RMS envelope: a hit at each kick onset decaying at decay_db_per_s."""
    beat = 60.0 / P["bpm"]

    def f(t):
        since = t % beat if t >= 1 * 4 * beat else 99   # kicks from the verse on
        return 10 ** (-(decay_db_per_s * since) / 20)
    return f


def test_kick_tail():
    P = project()
    assert run("palette.kick_tail", P, step="palette")["fail"]   # no render
    meta = secs_meta(P, hop=0.01, rms={"kick": _kick_env(200, P)})   # 30 dB down after 150 ms
    c = ctx_of(P, step="palette", meta=meta)
    for n in c.notes("perf", ["kick"]):   # the perf schedule falls back to the written one: t in seconds
        n["t"] = n["pos16"] * 15.0 / P["bpm"]
    p = dict(BASE["palette.kick_tail"]["params"])
    r = RG.get("palette.kick_tail").fn(c, "palette", p)
    assert not r["fail"] and r["value"] >= 20, r
    meta = secs_meta(P, hop=0.01, rms={"kick": _kick_env(40, P)})   # a boomy kick: 6 dB down
    c = ctx_of(P, step="palette", meta=meta)
    for n in c.notes("perf", ["kick"]):
        n["t"] = n["pos16"] * 15.0 / P["bpm"]
    r = RG.get("palette.kick_tail").fn(c, "palette", p)
    assert r["fail"], r


def test_kick_sub_tuning():
    P = project()   # kick tuned to 55 Hz (A1); the 808 plays C2, Eb2, G1
    r = run("palette.kick_sub_tuning", P, step="palette", min_semitones=1)
    assert not r["fail"], r
    P["tracks"]["kick"]["inst"]["tune"] = 65.4   # C2: on the 808's root
    r = run("palette.kick_sub_tuning", P, step="palette", min_semitones=1)
    assert r["fail"] and r["items"], r
    assert run("palette.kick_sub_tuning", P, {"palette": {"duck": "808 ducked by the kick"}}, step="palette").get("na")
    apart = {"palette": {"kick_sub_apart": "never together"}}
    assert run("palette.kick_sub_tuning", P, apart, step="palette").get("na")
    r = run("palette.kick_sub_tuning", P, step="palette", min_semitones=1, sections=["hook"], min_dur16=8)
    assert r.get("na"), r   # no 808 note that long
    del P["tracks"]["kick"]["inst"]["tune"]
    assert run("palette.kick_sub_tuning", P, step="palette").get("skip")


def test_texture_lpf():
    P = project()
    assert run("palette.texture_lpf", P, step="palette").get("na")
    P["tracks"]["crackle"] = {"inst": {"type": "vinyl"}, "role": "texture", "fx": [{"type": "lpf", "hz": 5000}]}
    assert not run("palette.texture_lpf", P, step="palette")["fail"]
    P["tracks"]["crackle"]["fx"] = []
    assert run("palette.texture_lpf", P, step="palette")["fail"]
    assert not run("palette.texture_lpf", P, {"palette": {"air": "crackle"}}, step="palette")["fail"]


def guitar_project():
    P = project()
    P["tracks"]["gtrL"] = {"inst": {"type": "guitar", "drive": 0.6}, "role": "guitar", "pan": -0.8}
    P["tracks"]["gtrR"] = {"inst": {"type": "guitar", "drive": 0.4, "pickup": "neck"}, "role": "guitar", "pan": 0.8}
    P["patterns"]["gtr"] = {"bars": 2, "gtrL": "0:C3:4 4:G3:4 8:C4:4 12:G3:4 16:Ab2:4 20:Eb3:4 24:Ab3:4 28:Eb3:4",
                            "gtrR": "0:G3:2 2:C4:2 4:G3:2 6:C4:2 8:G3:8 16:C4:16"}
    P["arrangement"] = [{"name": "verse", "bars": 2, "play": ["beat", "low", "gtr"]},
                        {"name": "chorus", "bars": 2, "play": ["beat", "low", "gtr", "tune"]}]
    return P


def test_guitar_pair():
    P = guitar_project()
    assert not run("palette.guitar_pair", P, step="palette", genre="pop_rock")["fail"]
    P["tracks"]["gtrR"]["inst"] = dict(P["tracks"]["gtrL"]["inst"])
    r = run("palette.guitar_pair", P, step="palette", genre="pop_rock")
    assert r["fail"] and r["items"], r   # identical amp settings
    P["tracks"]["gtrR"]["pan"] = 0.3
    assert run("palette.guitar_pair", P, step="palette", genre="pop_rock")["fail"]
    assert run("palette.guitar_pair", P, step="palette", genre="pop_rock", skip_strands=["ballad"],
               brief={"strand": "ballad"}).get("na")


# ---------------------------------------------------------------- parts

def test_pair_differs():
    P = guitar_project()
    r = run("parts.pair_differs", P, step="parts", genre="pop_rock")
    assert not r["fail"] and r["value"] == 1.0, r
    P["patterns"]["gtr"]["gtrR"] = P["patterns"]["gtr"]["gtrL"]
    assert run("parts.pair_differs", P, step="parts", genre="pop_rock")["fail"]


def test_bass_kick_lock():
    P = guitar_project()
    P["tracks"]["sub"] = {"inst": {"type": "bass"}, "role": "bass"}
    r = run("parts.bass_kick_lock", P, step="parts", genre="pop_rock")
    assert not r["fail"] and r["value"] == 1.0, r   # the bass plays on every kick
    P["patterns"]["low"]["sub"] = "2:C2:2 6:C2:2 10:Eb2:2 14:G1:2"
    assert run("parts.bass_kick_lock", P, step="parts", genre="pop_rock")["fail"]


def test_register_overlap():
    P = project()
    P["tracks"]["ost"] = {"inst": {"type": "strings"}, "role": "strings"}
    P["patterns"]["tune"]["ost"] = " ".join(f"{i * 2}:C4:2" for i in range(16))
    m = {"parts": {"functions": {"ost": "ostinato", "lead": "theme"}}}
    r = run("parts.register_overlap", P, m, step="parts", genre="cinematic_hybrid")
    assert not r["fail"], r   # C4 under a C5-Bb5 theme
    P["patterns"]["tune"]["ost"] = " ".join(f"{i * 2}:{'G5' if i % 2 else 'C5'}:2" for i in range(16))
    assert run("parts.register_overlap", P, m, step="parts", genre="cinematic_hybrid")["fail"]
    assert run("parts.register_overlap", P, step="parts", genre="cinematic_hybrid").get("na")


def test_kit_absent():
    P = project()
    r = run("parts.kit_absent", P, step="parts", genre="chamber_score")
    assert r["fail"] and r["value"] >= 3, r   # kick, snare and hats
    for t in ("kick", "snare", "hat"):
        del P["tracks"][t]
        del P["patterns"]["beat"][t]
    P["tracks"]["shk"] = {"inst": {"type": "shaker"}, "role": "perc"}
    P["patterns"]["beat"]["shk"] = "x.x.x.x.x.x.x.x."
    assert not run("parts.kit_absent", P, step="parts", genre="chamber_score")["fail"]
    P["patterns"]["beat"]["shk"] = "o...X...o...X..."
    r = run("parts.kit_absent", P, step="parts", genre="chamber_score")
    assert r["fail"] and any("accents 2 and 4" in i for i in r["items"]), r


# ---------------------------------------------------------------- performance

def test_repeat_variation():
    P = project()
    P["patterns"]["tune"]["lead"] = "0:C5:4 4:Eb5:4 8:G5:4 12:C6:4 16:C5:4 20:Eb5:4 24:G5:4 28:C6:4"
    P["arrangement"].append({"name": "hook2", "bars": 4, "play": ["tune"]})
    m = {"melody": {"motif": {"bars": 1}}}
    r = run("performance.repeat_variation", P, m, step="performance")
    assert r["fail"], r   # eight identical statements
    P["patterns"]["tune"]["lead"] = "0:C5:4 4:Eb5:4 8:G5:4 12:C6:4 16:C5:4/s 20:Eb5:4 24:G5:4/t 28:C6:4"
    r = run("performance.repeat_variation", P, m, step="performance")
    assert not r["fail"], r
    assert run("performance.repeat_variation", P, step="performance").get("skip")


def test_glide_range():
    P = project()
    assert run("performance.glide_range", P, step="performance").get("na")
    P["patterns"]["low"]["sub"] = "0:C2:4 4:C3:4~ 8:Eb2:4 12:G1:4"
    r = run("performance.glide_range", P, step="performance")
    assert not r["fail"] and r["value"] == {"sub": 120}, r
    P["tracks"]["sub"]["inst"]["glide_ms"] = 600
    assert run("performance.glide_range", P, step="performance")["fail"]


# ---------------------------------------------------------------- detail

def test_section_setup():
    P = project()
    r = run("detail.section_setup", P, step="detail")
    assert r["fail"], r   # the hook arrives with nothing before it
    P["arrangement"][1]["exit"] = {"cut": {"beats": 1, "tracks": "all"}}
    assert not run("detail.section_setup", P, step="detail")["fail"]
    P["arrangement"][1].pop("exit")
    m = {"detail": {"devices": [{"sec": "verse", "kind": "riser"}]}}
    assert not run("detail.section_setup", P, m, step="detail")["fail"]


def test_dropout_depth():
    P = project()
    assert run("detail.dropout_depth", P, step="detail").get("na")
    P["arrangement"][1]["exit"] = {"cut": {"beats": 1, "tracks": "all"}}
    assert run("detail.dropout_depth", P, step="detail")["fail"]   # no render
    meta = secs_meta(P)
    v_end = meta["sections"][1]["end"]
    beat = 60.0 / P["bpm"]
    deep = secs_meta(P, rms={"kick": lambda t: 1e-3 if v_end - beat <= t < v_end else 0.3})
    r = run("detail.dropout_depth", P, step="detail", meta=deep)
    assert not r["fail"] and r["value"]["verse"] > 30, r
    shallow = secs_meta(P, rms={"kick": lambda t: 0.1 if v_end - beat <= t < v_end else 0.3})
    assert run("detail.dropout_depth", P, step="detail", meta=shallow)["fail"]


def test_dropout_depth_skips_the_frame_that_straddles_the_cut():
    """031 G7: a one-beat exit.cut on a pushed track (push_ms 14) at 100 bpm puts the cut at a / hop = 131.99999;
    the meta's frames are centred, so frame 132 still holds the bar before's level. It must not count: the track,
    silent from the next frame on, reads the full depth."""
    P = project()
    P["bpm"] = 100
    P["tracks"]["kick"]["push_ms"] = 14
    P["arrangement"][1]["exit"] = {"cut": {"beats": 1, "tracks": ["kick"]}}
    v_end = secs_meta(P)["sections"][1]["end"]
    a = v_end - 60.0 / P["bpm"]
    assert a / 0.05 < 132   # the float edge of 031
    meta = secs_meta(P, rms={"kick": lambda t: 0.3 if t < a - 1e-6 else (0.1 if t < a + 0.025 else 0.0)})
    r = run("detail.dropout_depth", P, step="detail", meta=meta)
    assert not r["fail"] and r["value"]["verse"] > 100, r


def test_dropout_depth_hears_returns_and_silence_exits():
    # a full drop-out at the end of the verse: the kick drops 50 dB, but a return's tail plays through it
    P = project()
    P["arrangement"][1]["exit"] = {"cut": {"beats": 1, "tracks": "all"}}
    v_end = secs_meta(P)["sections"][1]["end"]
    beat = 60.0 / P["bpm"]
    meta = secs_meta(P, rms={"kick": lambda t: 1e-3 if v_end - beat <= t < v_end else 0.3})
    n = len(meta["stems_rms"]["kick"])
    meta["k_rms"] = {"tracks": {"kick": meta["stems_rms"]["kick"]}, "buses": {},
                     "returns": {"(plate)": [0.05] * n}}
    r = run("detail.dropout_depth", P, step="detail", meta=meta)
    assert r["fail"] and any("return (plate)" in i for i in r["items"]), r
    meta["k_rms"]["returns"]["(plate)"] = [0.0 if v_end - beat <= i * 0.05 < v_end else 0.05 for i in range(n)]
    assert not run("detail.dropout_depth", P, step="detail", meta=meta)["fail"]
    # a silence exit gates the mix, not the track: the track's stem still sounds, k_rms (after the gate) does not
    P["arrangement"][1]["exit"] = {"silence": 1}
    meta["stems_rms"]["kick"] = [0.3] * n
    assert not run("detail.dropout_depth", P, step="detail", meta=meta)["fail"]


def test_sweetening_level():
    P = project()
    P["tracks"]["tamb"] = {"inst": {"type": "shaker"}, "role": "perc"}
    P["patterns"]["beat"]["tamb"] = "..x...x...x...x."
    assert run("detail.sweetening_level", P, step="detail", genre="pop_rock")["fail"]   # no render
    ok = secs_meta(P, rms={"snare": 0.3, "tamb": 0.1})   # 9.5 dB under
    r = run("detail.sweetening_level", P, step="detail", genre="pop_rock", meta=ok)
    assert not r["fail"], r
    loud = secs_meta(P, rms={"snare": 0.3, "tamb": 0.25})
    assert run("detail.sweetening_level", P, step="detail", genre="pop_rock", meta=loud)["fail"]


def test_sweetening_level_leaves_out_kit_toms():
    """The kit's fill toms (role perc, as pop_rock's palette gives them) are kit pieces, not overdubs (029: 'tom1 in
    pre1: 5.6 dB under the snare'): a kit with toms and no overdub reads n/a; a tambourine 3 dB under still warns."""
    P = project()
    P["tracks"]["tom1"] = {"inst": {"type": "kittom", "tune": 160}, "role": "perc"}
    P["tracks"]["tom2"] = {"inst": {"type": "bankkit", "def": "synth.kit", "piece": "tom"}, "role": "perc"}
    P["patterns"]["beat"]["tom1"] = "............x.x."
    P["patterns"]["beat"]["tom2"] = "..............xx"
    toms = secs_meta(P, rms={"snare": 0.3, "tom1": 0.16, "tom2": 0.2})   # 5.5 and 3.5 dB under
    r = run("detail.sweetening_level", P, step="detail", genre="pop_rock", meta=toms)
    assert r.get("na"), r
    P["tracks"]["tamb"] = {"inst": {"type": "bankkit", "def": "synth.shakerkit", "piece": "down"}, "role": "perc"}
    P["patterns"]["beat"]["tamb"] = "..x...x...x...x."
    loud = secs_meta(P, rms={"snare": 0.3, "tom1": 0.16, "tom2": 0.2, "tamb": 0.212})   # tamb 3 dB under
    r = run("detail.sweetening_level", P, step="detail", genre="pop_rock", meta=loud)
    assert r["fail"] and r["items"] and all(i.startswith("tamb ") for i in r["items"]), r


def test_device_kinds():
    P = project()
    assert not run("detail.device_kinds", P, step="detail", genre="latin_pop")["fail"]
    P["arrangement"][1]["exit"] = {"riser": {"beats": 4}}
    r = run("detail.device_kinds", P, step="detail", genre="latin_pop")
    assert r["fail"] and r["items"] == ["riser in verse"], r
    assert run("detail.device_kinds", P, step="detail", genre="latin_pop", strands=["bachata"],
               brief={"strand": "urbano"}).get("na")


def test_device_rate():
    P = project()
    assert run("detail.device_rate", P, step="detail", genre="cinematic_hybrid").get("na")
    P["tracks"]["braam"] = {"inst": {"type": "braam"}, "role": "fx"}
    P["patterns"]["hit"] = {"bars": 1, "braam": "0:C2:16"}
    P["arrangement"] = [{"name": "a", "bars": 4, "play": ["hit"]}, {"name": "b", "bars": 4, "play": ["chords"]},
                        {"name": "c", "bars": 8, "play": ["hit"]}]
    m = {"form": {"sections": {"a": {"act": "setup"}, "b": {"act": "build"}, "c": {"act": "build"}}}}
    r = run("detail.device_rate", P, m, step="detail", genre="cinematic_hybrid")
    assert r["fail"], r   # one every bar
    P["arrangement"][0]["play"] = ["chords"]   # the braam only in the climax: spacing free there
    m["form"]["sections"]["c"]["act"] = "climax"
    assert not run("detail.device_rate", P, m, step="detail", genre="cinematic_hybrid")["fail"]


# ---------------------------------------------------------------- mix

def test_drums_on_top():
    P = project()
    assert run("mix.drums_on_top", P, step="mix")["fail"]   # no render
    ok = secs_meta(P, rms={"kick": 0.3, "snare": 0.3, "lead": 0.1, "pad": 0.05})
    assert not run("mix.drums_on_top", P, step="mix", meta=ok)["fail"]
    loud = secs_meta(P, rms={"kick": 0.3, "snare": 0.3, "lead": 0.5, "pad": 0.05})
    r = run("mix.drums_on_top", P, step="mix", meta=loud)
    assert r["fail"] and all("lead" in i for i in r["items"]), r


def test_mix_stage():
    P = guitar_project()
    assert not run("mix.stage", P, step="mix", genre="pop_rock")["fail"]
    P["tracks"]["snare"]["pan"] = 0.3
    P["tracks"]["gtrR"]["pan"] = 0.4
    r = run("mix.stage", P, step="mix", genre="pop_rock")
    assert r["fail"] and len(r["items"]) == 2, r


def test_lead_slot():
    P = guitar_project()
    r = run("mix.lead_slot", P, step="mix", genre="pop_rock")
    assert r["fail"], r   # no cut at all
    for t in ("gtrL", "gtrR"):
        P["tracks"][t]["fx"] = [{"type": "eq", "hz": 2000, "gain_db": -2.5, "q": 1}]
    assert not run("mix.lead_slot", P, step="mix", genre="pop_rock")["fail"]
    P["tracks"]["gtrR"]["fx"] = [{"type": "eq", "hz": 2000, "gain_db": -8, "q": 1}]
    assert run("mix.lead_slot", P, step="mix", genre="pop_rock")["fail"]


def test_wet_dry_measures_and_compares_with_the_band(monkeypatch, tmp_path):
    """`mix.wet_dry` (029, G10): measured by window renders of the peak section with only the lead's, then only the
    band's sends (K-weighted gated loudness of dry against returns), the lead compared with the band first: the
    12-15 dB range applies only where the lead is wetter than the band or the brief asks for distance. The old
    estimate (send level and the shared reverb's return_db) read a dry lead out of range and failed it."""
    P = project()
    P["arrangement"][0]["play"] = ["tune", "chords"]
    P["arrangement"][1]["play"] = ["tune", "low", "chords"]
    P["mix"] = {"returns": {"plate": {"type": "reverb", "size": 0.6, "return_db": -6}}}
    meta = secs_meta(P, rms={"lead": 0.1, "pad": 0.1})
    meta["stems_rms"]["pad"] = [0.1] * len(meta["stems_rms"]["pad"])
    pj = tmp_path / "v001.project.json"
    p = CF.effective("mix.wet_dry", "mix", "pop_rock")["params"]

    def check(lead_send, pad_send, marks=None):
        P["tracks"]["lead"]["sends"] = {"plate": lead_send}
        P["tracks"]["pad"]["sends"] = {"plate": pad_send}
        pj.write_text(json.dumps(P))
        c = ctx_of(P, marks=marks, step="mix", genre="pop_rock", meta=meta)
        monkeypatch.setattr(type(c), "render", property(lambda self: {"project": str(pj), "ver": "v001"}))
        return RG.get("mix.wet_dry").fn(c, "mix", p)
    r = check(0.05, 0.3)                       # a dry lead in a wet band: no wetter, the range does not apply
    v = r["value"]
    assert not r["fail"] and v["lead_under_db"] > v["band_under_db"] + 6, r
    assert "does not apply" in r["note"], r
    r = check(0.05, 0.3, marks={"mix": {"lead_distance": "a voice heard from across the room"}})
    assert r["fail"] and "range applied: the brief asks for distance" in r["note"], r
    r = check(0.6, 0.05)                       # a lead far wetter than its band: judged, and too wet
    v = r["value"]
    assert r["fail"] and v["lead_under_db"] < v["band_under_db"] and "wetter than its band" in r["note"], r
    assert any("wetter than the band" in i or "under its dry signal" in i for i in r["items"]), r


def test_bus_compression():
    P = project()
    assert run("mix.bus_compression", P, step="mix", genre="chamber_score").get("na")
    P["mix"] = {"fx": [{"type": "glue", "ratio": 1.5}]}
    assert not run("mix.bus_compression", P, step="mix", genre="chamber_score")["fail"]
    P["mix"]["fx"][0]["ratio"] = 4
    assert run("mix.bus_compression", P, step="mix", genre="chamber_score")["fail"]


def test_bus_compression_pop_rock():
    # pop_rock runs it (mix.md R10): 2:1 and 3 dB on a band bus, a drum-only bus up to 4:1 and 5 dB
    eff = CF.effective("mix.bus_compression", "mix", "pop_rock")
    assert eff["severity"] == "warn", eff
    assert "mix.bus_compression" in CF.ids_for(["mix"], "pop_rock")
    P = project()
    P["tracks"]["kick"]["bus"] = P["tracks"]["snare"]["bus"] = "kit"
    P["tracks"]["pad"]["bus"] = "band"
    P["buses"] = {"kit": {"fx": [{"type": "comp", "ratio": 4}]}, "band": {"fx": [{"type": "comp", "ratio": 2}]}}
    p = eff["params"]
    r = RG.get("mix.bus_compression").fn(ctx_of(P, step="mix", genre="pop_rock"), "mix", p)
    assert not r["fail"], r
    P["buses"]["band"]["fx"][0]["ratio"] = 4
    r = RG.get("mix.bus_compression").fn(ctx_of(P, step="mix", genre="pop_rock"), "mix", p)
    assert r["fail"] and r["items"] == ["bus band: ratio 4:1 (at most 2:1)"], r
    P["buses"]["band"]["fx"][0]["ratio"] = 2
    P["tracks"]["pad"]["bus"] = "kit"   # a pad on the kit bus: no longer a drum bus
    assert RG.get("mix.bus_compression").fn(ctx_of(P, step="mix", genre="pop_rock"), "mix", p)["fail"]


def test_fx_allowed():
    P = project()
    del P["tracks"]["hat"]
    del P["patterns"]["beat"]["hat"]
    assert not run("mix.fx_allowed", P, step="mix", genre="chamber_score")["fail"]
    P["tracks"]["pad"]["fx"] = [{"type": "ott", "amount": 0.3}]
    P["tracks"]["air"] = {"inst": {"type": "noise"}, "role": "air"}
    r = run("mix.fx_allowed", P, step="mix", genre="chamber_score")
    assert r["fail"] and len(r["items"]) == 2, r


# ---------------------------------------------------------------- master

def _master(monkeypatch, x):
    monkeypatch.setattr(A, "audio", lambda ctx, which="premaster": x)


def test_loud_section_lufs(monkeypatch):
    P = project()
    assert run("master.loud_section_lufs", P, step="master")["fail"]   # no render
    P["arrangement"][1]["bars"] = 16
    P["arrangement"][2]["bars"] = 8   # 13.7 s: room for 3 s windows
    meta = secs_meta(P)
    n = int(meta["sections"][-1]["end"] * 44100)
    hook0 = meta["sections"][2]["start"]
    quiet, loud = tone(n / 44100, -20), tone(n / 44100, -14)
    x = np.where(np.arange(n) / 44100 >= hook0, loud, quiet).astype(np.float32)
    _master(monkeypatch, x)
    r = run("master.loud_section_lufs", P, step="master", meta=meta)
    assert r["value"] > 0, r   # the hook is the loud part
    lo = run("master.loud_section_lufs", P, step="master", meta=meta, max_over_lu=50)
    hi = run("master.loud_section_lufs", P, step="master", meta=meta, max_over_lu=1)
    assert not lo["fail"] and hi["fail"], (lo, hi)
    r = run("master.loud_section_lufs", P, step="master", meta=meta, band=[-20, -10])   # the band form
    assert not r["fail"] and not r.get("soft"), r
    assert run("master.loud_section_lufs", P, step="master", meta=meta, band=[-30, -20])["fail"]


def test_climax_short_term(monkeypatch):
    P = project()
    meta = secs_meta(P)
    _master(monkeypatch, tone(meta["sections"][-1]["end"], -8))
    r = run("master.climax_short_term", P, step="master", genre="cinematic_hybrid", meta=meta)
    assert not r["fail"], r
    _master(monkeypatch, tone(meta["sections"][-1]["end"], -16))
    assert run("master.climax_short_term", P, step="master", genre="cinematic_hybrid", meta=meta)["fail"]
    assert run("master.climax_short_term", P, step="master", genre="cinematic_hybrid", meta=meta,
               strands=["default"], null_strand="default", brief={"strand": "score"}).get("na")
    assert not run("master.climax_short_term", P, step="master", genre="cinematic_hybrid", meta=meta,
                   strands=["default"], null_strand="default", range=[-20, -10]).get("na")


def test_no_inversion(monkeypatch):
    P = guitar_project()
    meta = secs_meta(P)
    _master(monkeypatch, tone(meta["sections"][-1]["end"], -14))
    monkeypatch.setattr(A, "section_lufs", lambda ctx, which="premaster": {"verse": -12.0, "chorus": -10.0})
    assert not run("master.no_inversion", P, step="master", genre="pop_rock", meta=meta)["fail"]
    monkeypatch.setattr(A, "section_lufs", lambda ctx, which="premaster": {"verse": -10.0, "chorus": -11.0})
    assert run("master.no_inversion", P, step="master", genre="pop_rock", meta=meta)["fail"]


def test_dynamic_complexity(monkeypatch):
    P = project()
    meta = secs_meta(P)
    T = meta["sections"][-1]["end"]
    _master(monkeypatch, tone(T, -14))
    r = run("master.dynamic_complexity", P, step="master", genre="chamber_score", meta=meta)
    assert r["fail"] and r["value"] < 1, r   # a steady tone
    n = int(T * 44100)
    env = np.where((np.arange(n) // 44100) % 2 == 0, 1.0, 0.05)   # 26 dB swings every second
    _master(monkeypatch, (tone(T, -14) * env).astype(np.float32))
    r = run("master.dynamic_complexity", P, step="master", genre="chamber_score", meta=meta)
    assert not r["fail"] and r["value"] >= 5, r


# ---------------------------------------------------------------- integration (2026-12-01): strands, brief keys, metre

def test_strand_blocks_resolve():
    E = CF.effective
    assert E("parts.voice_motion", "parts", "hiphop", "trap")["severity"] == "off"
    assert E("parts.voice_motion", "parts", "hiphop", "golden")["severity"] == "warn"
    assert E("master.plr", "master", "hiphop", "golden")["params"]["min"] == 11
    assert E("brief.in_genre_range", "brief", "hiphop", "drill_uk")["params"]["tempo_classes"] == [[138, 151]]
    assert E("groove.feel_declared", "groove", "hiphop", "trap")["params"]["swing"] == [0.5, 0.52]
    assert E("groove.feel_declared", "groove", "hiphop", "trap")["params"]["ranges"]["snare"]   # merged, not replaced
    assert E("master.lra", "master", "pop_rock", "ballad")["params"]["range"] == [6, 17]
    assert E("mix.lead_level", "mix", "pop_rock", "altpop")["params"]["range_db"] == [-1, 2]
    assert E("master.plr", "master", "latin_pop", "urbano")["params"]["min"] == 8
    assert E("form.energy_curve", "form", "latin_pop", "bolero")["params"]["span_lu"] == 5
    assert E("melody.interval_profile", "melody", "cinematic_hybrid", "sounddesign")["severity"] == "off"
    assert E("song.section_contrast", "song", "cinematic_hybrid", "pop")["severity"] == "warn"
    assert E("song.section_contrast", "song", "cinematic_hybrid", "score")["severity"] == "off"
    assert E("mix.low_end_mono", "mix", "cinematic_hybrid", "score")["params"]["below_hz"] == 80
    assert E("mix.low_end_mono", "mix", "chamber_score", "piano")["severity"] == "off"
    for g in GENRES:   # every strand block names a strand the genre's brief accepts
        G = CF.genre_config(g)
        ok = (G["checks"].get("brief.fields") or [None, {}])[1].get("strands")
        for st in G.get("strands") or {}:
            assert ok is None or st in ok or st in (G["checks"]["brief.fields"][1].get("strands_with_deviation") or []) \
                or g == "hiphop", (g, st)


def test_brief_keys_accepted():
    b = {"genre": "hiphop", "strand": "trap", "pocket": "halftime"}
    assert not LY.validate_layer("brief", b)
    assert LY.validate_layer("brief", dict(b, genre="latin_pop"))   # pocket is hiphop's key only
    assert not LY.validate_layer("brief", {"genre": "pop_rock", "period": "1990s"})


def test_brief_fields_genre_keys():
    P = project()
    p = CF.effective("brief.fields", "brief", "hiphop")["params"]
    full = {"feeling": "x.", "wrong_feelings": ["a", "b"], "genre": "hiphop", "strand": "trap", "lead_mode": "instrument",
            "ensemble": "x", "length": "2:30-3:00", "tempo_proposed": 140, "key_proposed": "C minor", "references": [],
            "constraints": []}
    r = RG.get("brief.fields").fn(ctx_of(P, brief=full, step="brief"), "brief", p)
    assert r["fail"] and "pocket" in r["items"], r
    r = RG.get("brief.fields").fn(ctx_of(P, brief=dict(full, pocket="double"), step="brief"), "brief", p)
    assert r["fail"] and any("pocket 'double'" in i for i in r["items"]), r
    r = RG.get("brief.fields").fn(ctx_of(P, brief=dict(full, pocket="halftime"), step="brief"), "brief", p)
    assert not r["fail"], r
    lp = CF.effective("brief.fields", "brief", "latin_pop")["params"]
    b = dict(full, genre="latin_pop", strand="mexicano")
    r = RG.get("brief.fields").fn(ctx_of(P, brief=b, genre="latin_pop", step="brief"), "brief", lp)
    assert r["fail"] and any("deviation" in i for i in r["items"]), r
    b["deviation"] = [{"field": "strand", "reason": "no patterns researched; borrows ballad's configs"}]
    assert not RG.get("brief.fields").fn(ctx_of(P, brief=b, genre="latin_pop", step="brief"), "brief", lp)["fail"]
    r = RG.get("brief.fields").fn(ctx_of(P, brief=dict(full, genre="latin_pop", strand=None), genre="latin_pop",
                                         step="brief"), "brief", lp)
    assert r["fail"] and any("null" in i for i in r["items"]), r


def test_tempo_by_metre():
    P = project()
    p = CF.effective("brief.in_genre_range", "brief", "chamber_score")["params"]
    c = lambda b: RG.get("brief.in_genre_range").fn(ctx_of(P, brief=b, genre="chamber_score", step="brief"), "brief", p)
    assert not c({"metre": "3/4", "tempo_proposed": 168})["fail"]
    assert c({"metre": "4/4", "tempo_proposed": 168})["fail"]   # a waltz tempo in 4/4
    assert c({"metre": "3/4", "tempo_proposed": 90})["fail"]
    assert not c({"metre": "2/4", "tempo_proposed": 90})["fail"]


def _form(arr, bpm=140):
    P = project()
    P["bpm"] = bpm
    P["arrangement"] = [{"name": n, "bars": b, "play": ["beat"]} for n, b in arr]
    return P


def test_bar_counts_felt_and_lengths():
    hp = CF.effective("form.bar_counts", "form", "hiphop")["params"]
    P = _form([("intro", 8), ("verse", 32), ("hook", 16), ("verse2", 32), ("hook2", 16), ("outro", 8)])
    c = lambda P, b: RG.get("form.bar_counts").fn(ctx_of(P, brief=b, step="form"), "form", hp)
    r = c(P, {"pocket": "halftime"})
    assert not r["fail"] and r["value"]["bars"] == 56, r   # 112 written bars are 56 felt bars
    r = c(P, {"pocket": "boombap"})
    assert r["fail"], r   # counted as written: verses of 32, 112 bars in all
    r = c(_form([("intro", 8), ("verse", 20), ("hook", 16), ("outro", 8)]), {"pocket": "halftime"})
    assert r["fail"] and any("verse" in i for i in r["items"]), r   # a 10-bar verse
    pp = CF.effective("form.bar_counts", "form", "pop_rock")["params"]
    c2 = lambda P, m=None: RG.get("form.bar_counts").fn(ctx_of(P, m, step="form", genre="pop_rock"), "form", pp)
    P = _form([("intro", 4), ("verse", 8), ("chorus", 8), ("verse2", 8), ("chorus2", 8), ("tag", 2)], bpm=120)
    assert c2(P)["fail"]   # the 2-bar tag is not marked
    assert not c2(P, {"form": {"sections": {"tag": {"tag": True}}}})["fail"]
    P = _form([("intro", 4), ("verse", 8), ("chorus", 8), ("verse2", 12)], bpm=120)
    r = c2(P)
    assert r["fail"] and any("chorus" in i for i in r["items"]) and any("verse2" in i for i in r["items"]), r


def test_bar_counts_triple_metre_and_tempo_map():
    from checks import music as MU
    assert MU.section_seconds({"bars": 4}, 120) == pytest.approx(8.0)
    ramp = MU.section_seconds({"bars": 4, "bpm": [120, 60]}, 120)
    assert 8.0 < ramp < 16.0 and ramp == pytest.approx(16 * 60 * np.log(0.5) / -60)
    cp = CF.effective("form.bar_counts", "form", "chamber_score")["params"]
    P = _form([("a", 6), ("b", 6)], bpm=168)   # 8 waltz bars each (6 engine bars of 16 = 8 bars of 12)
    P["arrangement"][1]["bpm"] = 75
    b = {"metre": "3/4", "length": "0:10-0:40"}
    r = RG.get("form.bar_counts").fn(ctx_of(P, brief=b, step="form", genre="chamber_score"), "form", cp)
    assert not r["fail"] and r["value"]["bars"] == 16, r
    assert r["value"]["total_s"] == pytest.approx(24 * 60 / 168 + 24 * 60 / 75, abs=0.2), r
    P["arrangement"][0]["bars"] = 3   # 4 waltz bars: still a multiple of 4 musical bars
    assert not RG.get("form.bar_counts").fn(ctx_of(P, brief=b, step="form", genre="chamber_score"), "form", cp)["fail"]


def test_phrase_grid_lengths():
    P = project()
    p = CF.effective("harmony.phrase_grid", "harmony", "chamber_score")["params"]

    def c(marks, chart):
        x = ctx_of(P, marks, step="harmony", genre="chamber_score")
        x.layers["harmony"]["charts"] = {"A": chart}
        return RG.get("harmony.phrase_grid").fn(x, "harmony", p)
    r = c({"harmony": {"metre": "3/4"}}, "C:12 G:12 C:12 F:12")
    assert r["fail"] and any("4 bars of 3/4" in i for i in r["items"]), r   # 4 waltz bars: not 8 or 16
    assert not c({"harmony": {"metre": "3/4"}}, "C:24 G:24 C:24 F:24")["fail"]   # 8 waltz bars
    assert c({"harmony": {"metre": "4/4"}}, "C:24 G:24 C:24 F:24")["fail"]   # the same chart is 6 bars of 4/4
    m = {"harmony": {"metre": "3/4", "sections": {"A": {"irregular": "a 4-bar intro"}}}}
    assert not c(m, "C:12 G:12 C:12 F:12")["fail"]


def test_feel_declared_swing():
    P = project()
    P["swing"] = 0.58
    tp = CF.effective("groove.feel_declared", "groove", "hiphop", "trap")["params"]
    gp = CF.effective("groove.feel_declared", "groove", "hiphop", "golden")["params"]
    r = RG.get("groove.feel_declared").fn(ctx_of(P), "groove", tp)
    assert r["fail"] and any("swing 0.58" in i for i in r["items"]), r
    r = RG.get("groove.feel_declared").fn(ctx_of(P), "groove", gp)   # the fixture lacks other keys: swing only here
    assert not any("swing 0.58" in i for i in r.get("items") or []), r


def test_feel_declared_behind():
    P = project()
    P["tracks"]["snare"]["push_ms"] = 25
    p = CF.effective("groove.feel_declared", "groove", "pop_rock")["params"]
    push = lambda r: [i for i in r.get("items") or [] if i.startswith("snare: push_ms")]
    assert push(RG.get("groove.feel_declared").fn(ctx_of(P, genre="pop_rock"), "groove", p))
    m = {"form": {"sections": {"verse": {"behind": True}}}}
    assert not push(RG.get("groove.feel_declared").fn(ctx_of(P, m, genre="pop_rock"), "groove", p))


def test_phrase_rests_by_lead_mode():
    P = project()
    P["patterns"]["tune"]["lead"] = " ".join(f"{i * 2}:C5:2" for i in range(16))   # 2 bars without a rest
    P["patterns"]["tune"]["bars"] = 2
    P["arrangement"][2]["bars"] = 4
    P["patterns"]["tune2"] = {"bars": 1, "lead": " ".join(f"{i * 2}:C5:2" for i in range(4))}
    P["arrangement"][2]["play"] = ["beat", "tune"]
    p = CF.effective("melody.phrase_rests", "melody", "hiphop")["params"]
    r = RG.get("melody.phrase_rests").fn(ctx_of(P, step="melody"), "melody", p)
    assert not r["fail"], r
    r = RG.get("melody.phrase_rests").fn(ctx_of(P, step="melody", brief={"lead_mode": "vocal_ready"}), "melody",
                                          dict(p, by_lead_mode={"vocal_ready": {"max_bars": 1.5, "rest16": 4}}))
    assert r["fail"], r


def test_melody_range_by_kind():
    P = project()
    P["arrangement"].append({"name": "verse2", "bars": 2, "play": ["tune"]})
    p = CF.effective("melody.range", "melody", "pop_rock")["params"]
    r = RG.get("melody.range").fn(ctx_of(P, step="melody", genre="pop_rock"), "melody", p)
    assert r["soft"] and any("verse2: span 10" in i for i in r["items"]), r   # C5 to Bb5 in a verse


def test_harmony_rhythm_cadence():
    P = project()
    p = CF.effective("harmony.rhythm", "harmony", "cinematic_hybrid")["params"]

    def c(m):
        x = ctx_of(P, m, step="harmony", genre="cinematic_hybrid")
        x.layers["harmony"]["charts"] = {"chords": "Cm:4 G:4 Fm:4 Ab:4 Cm:16"}   # 4 changes in bar 1
        return RG.get("harmony.rhythm").fn(x, "harmony", dict(p, max_changes_per_bar=2, cadence_max=4))
    r = c(None)
    assert r["soft"], r
    r = c({"harmony": {"sections": {"chords": {"cadence_bars": [1]}}}})
    assert not r["soft"], r


def test_drought_by_act():
    P = project()
    P["arrangement"] = [{"name": "a", "bars": 12, "play": ["beat"]}, {"name": "b", "bars": 12, "play": ["beat"]}]
    m = {"form": {"sections": {"b": {"act": "build"}}}}
    ev = [{"bar": 1, "beats": 4}, {"bar": 13, "beats": 4}, {"bar": 24, "beats": 4}]
    d = A._act_droughts(ctx_of(P, m, step="form", genre="cinematic_hybrid"), ev, {"build": 8})
    assert d == {"b": (10, 8)}, d


def test_lead_bite_skip_roles():
    P = project()
    meta = secs_meta(P, rms={"lead": 0.1})
    r = run("palette.lead_bite", P, step="palette", meta=meta, skip_roles=[P["tracks"]["lead"].get("role", "lead")])
    assert r.get("na"), r
    assert CF.effective("palette.lead_bite", "palette", "chamber_score")["params"]["skip_roles"] == ["bells"]


def test_plr_by_brief(monkeypatch):
    from checks import master_checks as MC
    P = project()
    monkeypatch.setattr(MC, "report", lambda ctx: ({"out": {"plr": 8.0}}, None))
    p = CF.effective("master.plr", "master", "pop_rock")["params"]
    c = lambda b: RG.get("master.plr").fn(ctx_of(P, step="master", genre="pop_rock", brief=b), "master", p)
    assert not c({})["fail"]
    assert c({"period": "1990s"})["fail"]


def test_gr_db():
    from checks import genre_popscore as GP
    x = tone(2.0, -10)
    g = GP.gr_db(x, x * 10 ** (-4 / 20))
    assert g[0] == pytest.approx(4.0, abs=0.05) and g[1] == pytest.approx(4.0, abs=0.05)
    assert GP.gr_db(x * 0, x * 0) is None


def test_bus_compression_gr(monkeypatch, tmp_path):
    import studio as ST
    from checks import genre_popscore as GP
    P = project()
    P["buses"] = {"strings": {"tracks": ["pad"], "fx": [{"type": "hpf", "hz": 30}, {"type": "comp",
                                                         "threshold_db": -30, "ratio": 2}]}}
    pj = tmp_path / "v001.project.json"
    pj.write_text(json.dumps(P))
    meta = secs_meta(P, rms={"pad": 0.1})

    def fake_render(PP, window=None, stem_hook=None, pre_roll=0.0):
        n = int((window[1] - window[0] + pre_roll) * 44100)
        ST.apply_fx(tone(n / 44100.0, -10, 220), PP["buses"]["strings"]["fx"], PP["bpm"], owner="strings")
        ST.apply_fx(tone(n / 44100.0, -10, 220), [{"type": "comp", "ratio": 2}], PP["bpm"], owner="pad")
    monkeypatch.setattr(ST, "render", fake_render)
    c = ctx_of(P, step="mix", genre="chamber_score", meta=meta)
    monkeypatch.setattr(type(c), "render", property(lambda self: {"project": str(pj), "ver": "v001"}))
    p = CF.effective("mix.bus_compression", "mix", "chamber_score")["params"]
    r = RG.get("mix.bus_compression").fn(c, "mix", p)
    v = r["value"]["bus strings"]
    assert r["fail"] and v["ratio"] == 2 and v["gr_max_db"] > 2, r   # -10 dB into a -30 dB threshold at 2:1
    assert ST.apply_fx is not None and "pad" not in str(r["value"]), r


if __name__ == "__main__":
    sys.exit(pytest.main([__file__, "-q"]))
