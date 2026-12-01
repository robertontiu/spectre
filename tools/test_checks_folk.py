"""Tests for the checks of engine/checks/genre_folk.py (caroling and joc_tiganesc), each on a synthetic layer set
(no render).

    python3 -m pytest tools/test_checks_folk.py -q
"""
import copy
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "engine"))
sys.path.append(os.path.join(ROOT, "tools"))

import checks as CK  # noqa: E402,F401  (imports the genre modules)
from checks import config as CF  # noqa: E402
from checks import registry as RG  # noqa: E402
from checks.ctx import Ctx  # noqa: E402
from v2 import layers as LY  # noqa: E402
from v2 import workflow as W  # noqa: E402

CAROL = ["palette.no_voice", "palette.voice_for_words", "melody.given_source_verified", "melody.syncopation",
         "harmony.vocabulary", "form.strophic", "form.final_rit", "parts.satb_texture", "parts.melody_on_top",
         "performance.phrase_lift", "performance.ensemble_spread", "performance.voice_word_alignment",
         "mix.dynamics_light", "mix.one_space", "voice.words_heard", "parts.voice_parallels", "mix.low_boost",
         "mix.bus_gr"]
JOC = ["melody.strain_bars", "melody.scale_membership", "harmony.vocabulary", "groove.afterbeat",
       "groove.low_drum_density", "parts.bass_on_beats", "parts.tiitura_constant", "performance.vibrato_placement",
       "performance.grace_placement", "performance.double_stop_playable", "performance.violin_syntax",
       "mix.dynamics_light", "mix.one_space", "form.tempo_climb", "mix.bus_gr"]
IDS = sorted(set(CAROL) | set(JOC))


def run(cid, L, genre, **over):
    p = dict(CF.base()["checks"][cid]["params"], **over)
    return RG.get(cid).fn(Ctx(None, layers=L, genre=genre), "x", p)


def bad(r):
    return r.get("fail") and not r.get("skip")


# ---------------------------------------------------------------- caroling fixture: 4 bars of 4/4, tune + SATB

def carol(**kw):
    tune = "0:E5:4 4:D5:4 8:C5:8 16:D5:4 20:E5:4 24:C5:6 32:E5:4 36:D5:4 40:C5:8 48:D5:4 52:B4:4 56:C5:6"
    P = {
        "title": "carol test", "bpm": 90, "seed": 1,
        "tracks": {
            "tune": {"inst": {"type": "organ"}, "role": "lead"},
            "sop": {"inst": {"type": "brass"}, "role": "keys"},
            "alto": {"inst": {"type": "brass"}, "role": "alto"},
            "ten": {"inst": {"type": "brass"}, "role": "tenor"},
            "bas": {"inst": {"type": "brass"}, "role": "bass"},
        },
        "patterns": {
            "v": {"bars": 4, "tune": tune,
                  "sop": " ".join(f"{b * 16}:C5:14" for b in range(4)),
                  "alto": " ".join(f"{b * 16}:G4:14" for b in range(4)),
                  "ten": " ".join(f"{b * 16}:E4:14" for b in range(4)),
                  "bas": " ".join(f"{b * 16}:C3:14" for b in range(4)),
                  "_chords": None},
        },
        "arrangement": [{"name": "verse1", "bars": 4, "play": ["v"]},
                        {"name": "verse2", "bars": 4, "play": ["v"]},
                        {"name": "end", "bars": 4, "play": ["v"], "bpm": [90, 70]}],
    }
    del P["patterns"]["v"]["_chords"]
    P.update(kw)
    L = LY.split(P, bass="harmony", skip=[], tempo_layer="melody")[0]
    for ly in LY.LAYERS:
        L.setdefault(ly, {})
    L["harmony"]["charts"] = {"c": "C:16 F:16 G7:16 C:16"}
    L["form"].setdefault("marks", {})["sections"] = {
        "verse1": {"verse": True, "chart": "c", "texture": "four parts"},
        "verse2": {"verse": True, "chart": "c"}, "end": {"chart": "c", "fermata": True}}
    L["palette"].setdefault("marks", {})["satb"] = {"soprano": "sop", "alto": "alto", "tenor": "ten", "bass": "bas"}
    return L


G = "caroling"


def test_registered_and_configured():
    assert set(IDS) <= set(RG.ids())
    for cid in IDS:
        c = CF.base()["checks"][cid]
        assert c["severity"] == "off" and c["source"] and c["rules"] and c["what"], cid
    for genre, ids in (("caroling", CAROL), ("joc_tiganesc", JOC)):
        wf = W.load(genre)
        on = {cid for u in W.units(wf) for cid in CF.ids_for(u["steps"], genre)}
        assert set(ids) <= on, (genre, sorted(set(ids) - on))


def test_no_voice():
    L = carol()
    assert not bad(run("palette.no_voice", L, G))
    L["palette"]["tracks"]["choir"] = {"inst": {"type": "choir"}, "vox": "instrument"}
    r = run("palette.no_voice", L, G)
    assert not bad(r) and "wordless" in (r.get("note") or ""), r
    L["palette"]["tracks"]["sing"] = {"inst": {"type": "singer"}}          # vox defaults to vocal
    assert bad(run("palette.no_voice", L, G))
    L["brief"]["lead_mode"] = "voice"
    assert not bad(run("palette.no_voice", L, G))


def test_voice_for_words():
    L = carol()
    L["brief"]["lead_mode"] = "voice"
    L["palette"]["tracks"]["sing"] = {"inst": {"type": "singer", "voice": "hanami"}, "role": "vocal"}
    assert not bad(run("palette.voice_for_words", L, G))
    L["palette"]["tracks"]["sing"]["inst"]["voice"] = "hanami-dark"
    assert bad(run("palette.voice_for_words", L, G))


def test_given_source_verified():
    L = carol()
    assert run("palette.no_voice", L, G)  # smoke
    L["melody"].setdefault("marks", {})["given"] = {"source": "The First Nowell"}
    assert not bad(run("melody.given_source_verified", L, G))
    L["melody"]["marks"]["given"] = {"source": "Silent Night"}
    assert bad(run("melody.given_source_verified", L, G))


def test_syncopation():
    L = carol()
    assert not bad(run("melody.syncopation", L, G))
    L2 = copy.deepcopy(L)
    pat = next(p for p in L2["melody"]["patterns"].values() if "tune" in p)
    pat["tune"] = "0:E5:2 2:D5:4 8:C5:8"                                      # step 2 held across beat 4
    assert bad(run("melody.syncopation", L2, G))
    # metre-aware (music.metre_of): in 6/8 the beat is the dotted quarter (6 steps), so 2:D5:4 sits inside it
    L2["brief"]["metre"] = "6/8"
    pat["tune"] = "0:E5:2 2:D5:4 6:C5:6 12:D5:6 18:C5:6"
    assert not bad(run("melody.syncopation", L2, G))
    pat["tune"] = "0:E5:4 4:D5:4 12:C5:6"                                     # step 4 held across beat 6
    assert bad(run("melody.syncopation", L2, G))
    for sec in ("verse1", "verse2", "end"):                                     # a section's own metre decides
        L2["form"]["marks"]["sections"][sec]["metre"] = "4/4"
    assert not bad(run("melody.syncopation", L2, G))


def test_vocabulary_caroling():
    L = carol()
    assert not bad(run("harmony.vocabulary", L, G))
    L["harmony"]["charts"]["c"] = "C:16 Fmaj7:16 G7:16 C:16"
    assert bad(run("harmony.vocabulary", L, G))
    assert not bad(run("harmony.vocabulary", L, G, allowed=["maj", "dom7", "maj7"]))
    L.setdefault("harmony", {}).setdefault("marks", {})["sections"] = {"c": {"reharmonised": True}}
    assert not bad(run("harmony.vocabulary", L, G, reharmonised=["maj7"]))


def test_strophic():
    L = carol()
    r = run("form.strophic", L, G)
    assert not bad(r) and r["value"] == 2, r
    assert bad(run("form.strophic", L, G, count=[3, 4]))


def test_final_rit():
    L = carol()
    assert not bad(run("form.final_rit", L, G)), run("form.final_rit", L, G)
    L2 = carol(arrangement=[{"name": "verse1", "bars": 4, "play": ["v"]}, {"name": "verse2", "bars": 4, "play": ["v"]}])
    assert bad(run("form.final_rit", L2, G))


def test_satb_texture():
    L = carol()
    assert not bad(run("parts.satb_texture", L, G)), run("parts.satb_texture", L, G)
    pat = next(p for p in L["parts"]["patterns"].values() if "alto" in p)
    pat["alto"] = " ".join(f"{b * 16}:D5:14" for b in range(4))           # alto above soprano
    assert bad(run("parts.satb_texture", L, G))


def test_melody_on_top():
    L = carol()
    assert bad(run("parts.melody_on_top", L, G))                          # sop C5 sits over the B4
    assert not bad(run("parts.melody_on_top", L, G, share=0.8))
    pat = next(p for p in L["parts"]["patterns"].values() if "sop" in p)
    pat["sop"] = " ".join(f"{b * 16}:A4:14" for b in range(4))
    assert not bad(run("parts.melody_on_top", L, G))


def test_phrase_lift():
    L = carol()
    pn = next(k for k, p in L["melody"]["patterns"].items() if "tune" in p)
    L["melody"].setdefault("marks", {})["phrase_ends"] = {pn: [24]}         # C5 at 24 lasts 6, next at 32: a gap
    r = run("performance.phrase_lift", L, G)
    assert not any("ms before" in i for i in r.get("items") or []), r
    L["melody"]["marks"]["phrase_ends"] = {pn: [8]}                         # C5 at 8 lasts 8: no gap before 16
    r = run("performance.phrase_lift", L, G)
    assert bad(r) and any("ms before" in i for i in r["items"]), r


def test_ensemble_spread():
    L = carol()
    r = run("performance.ensemble_spread", L, G)
    assert r.get("skip") or "median_ms" in r["value"], r
    if not r.get("skip"):
        assert not bad(run("performance.ensemble_spread", L, G, median_ms=[0, 1000], max_ms=1000))
        assert bad(run("performance.ensemble_spread", L, G, median_ms=[500, 1000]))


def test_voice_word_alignment():
    L = carol()
    assert run("performance.voice_word_alignment", L, G).get("na") or \
        not bad(run("performance.voice_word_alignment", L, G))
    L["brief"]["lead_mode"] = "voice"
    L["palette"]["tracks"]["sing"] = {"inst": {"type": "singer", "voice": "hanami"}, "role": "vocal"}
    L["palette"]["tracks"]["tune"]["role"] = "keys"                         # the sung tune replaces the lead
    L.setdefault("performance", {}).setdefault("tracks", {})["sing"] = {"push_ms": 0, "humanize_ms": 0}
    L["melody"]["patterns"]["w"] = {"bars": 4, "sing": {"notes": "2:C5:4 8:D5:4", "lyrics": "hark the"}}
    L["melody"]["patterns"]["w2"] = {"bars": 4, "sing": {"notes": "0:C5:4", "lyrics": "glad"}}
    arr = L["form"]["arrangement"]
    arr[0]["play"].append("w")
    arr[1]["play"].append("w2")
    r = run("performance.voice_word_alignment", L, G)
    assert not any("push_ms" in i for i in r.get("items") or []), r
    L["performance"]["tracks"]["sing"]["push_ms"] = 10
    r = run("performance.voice_word_alignment", L, G)
    assert bad(r) and any("push_ms" in i for i in r["items"]), r


def test_dynamics_light():
    L = carol()
    assert not bad(run("mix.dynamics_light", L, G))
    L["mix"].setdefault("tracks", {}).setdefault("tune", {})["fx"] = [{"type": "comp", "ratio": 4}]
    L2 = copy.deepcopy(L)
    L2["palette"]["tracks"]["tune"]["fx"] = [{"type": "comp", "ratio": 4}]
    r1, r2 = run("mix.dynamics_light", L, G), run("mix.dynamics_light", L2, G)
    assert bad(r1) or bad(r2), (r1, r2)
    L3 = carol()
    L3["palette"]["tracks"]["tune"]["fx"] = [{"type": "ott"}]
    L3["mix"].setdefault("tracks", {}).setdefault("tune", {})["fx"] = [{"type": "ott"}]
    assert bad(run("mix.dynamics_light", L3, G))


def _set_track(L, t, k, v):
    for ly in ("mix", "palette"):
        L[ly].setdefault("tracks", {}).setdefault(t, {})[k] = v


def test_one_space():
    L = carol()
    for t in ("sop", "alto", "ten", "bas", "tune"):
        _set_track(L, t, "send_reverb", 0.2)
    r = run("mix.one_space", L, G, every_track=True, max_spread=0.1)
    assert not bad(r), r
    _set_track(L, "alto", "send_reverb", 0.5)
    assert bad(run("mix.one_space", L, G, max_spread=0.1))
    L2 = carol()
    _set_track(L2, "tune", "send_delay", 0.2)
    _set_track(L2, "sop", "send_reverb", 0.2)
    assert bad(run("mix.one_space", L2, G))                               # two returns


def test_words_heard():
    L = carol()
    assert run("voice.words_heard", L, G).get("na")
    L["brief"]["lead_mode"] = "voice"
    assert run("voice.words_heard", L, G).get("skip")
    L["mix"].setdefault("marks", {})["words_heard"] = {"heard": 7, "total": 8}
    assert not bad(run("voice.words_heard", L, G))
    L["mix"]["marks"]["words_heard"] = {"heard": 2, "total": 8}
    assert bad(run("voice.words_heard", L, G))


# ---------------------------------------------------------------- joc fixture: 4 bars of the dance at 120

J = "joc_tiganesc"


def joc(lead=None, bass=None, guitar=None, boom=None, arrangement=None):
    lead = lead or " ".join(f"{b * 16}:A5:4 {b * 16 + 4}:G#5:2 {b * 16 + 6}:A5:2 {b * 16 + 8}:B5:4 "
                            f"{b * 16 + 12}:C6:4" for b in range(4))
    P = {
        "title": "joc test", "bpm": 130, "seed": 2,
        "tracks": {
            "vln": {"inst": {"type": "violin", "vib_delay": 0.1}, "role": "lead"},
            "gtr": {"inst": {"type": "acguitar"}, "role": "afterbeat"},
            "bass": {"inst": {"type": "bass"}, "role": "bass"},
            "boom": {"inst": {"type": "toba", "stroke": "boom"}},
            "cinel": {"inst": {"type": "toba", "stroke": "cinel"}},
        },
        "patterns": {
            "strain": {"bars": 4, "vln": lead},
            "band": {"bars": 1,
                     "gtr": guitar or "2:A3:1 6:A3:1 10:A3:1 14:A3:1",
                     "bass": bass or "0:A2:2 4:E2:2 8:A2:2 12:E2:2",
                     "boom": boom or "x...x...x...x...",
                     "cinel": "..x...x...x...x."},
        },
        "arrangement": arrangement or [{"name": "dance", "bars": 4, "play": ["strain", "band"]}],
    }
    L = LY.split(P, bass="parts", skip=[], tempo_layer="melody")[0]
    for ly in LY.LAYERS:
        L.setdefault(ly, {})
    L["harmony"]["charts"] = {"a": "Am:16 E:16 Am:16 E:16"}
    L["melody"].setdefault("marks", {})["mode"] = {"tonic": "A", "scale": [0, 2, 3, 6, 7, 8, 10, 11]}
    return L


def test_strain_bars():
    L = joc()
    r = run("melody.strain_bars", L, J)
    assert not bad(r), r                                                   # 4 engine bars = 8 of 2/4
    L["melody"]["patterns"]["strain"]["bars"] = 3
    assert bad(run("melody.strain_bars", L, J))
    L["melody"]["marks"]["irregular"] = {"strain": "a 12-bar strain"}
    assert not bad(run("melody.strain_bars", L, J))


def test_scale_membership():
    L = joc()
    r = run("melody.scale_membership", L, J)
    assert not bad(r) and r["value"] == 1.0, r
    L["melody"]["patterns"]["strain"]["vln"] = "0:A5:4 4:A#5:4 8:A5:8"
    assert bad(run("melody.scale_membership", L, J))
    L["melody"]["marks"]["chromatic"] = {"strain": [4]}
    assert not bad(run("melody.scale_membership", L, J, share=0.6))


def test_vocabulary_joc():
    L = joc()
    p = dict(allowed=["maj", "min", "dom7", "dim7", "fifth"], minor_dominant=True)
    assert not bad(run("harmony.vocabulary", L, J, **p))
    L["harmony"]["charts"]["a"] = "Am:16 Em:16 Am:16 E:16"
    r = run("harmony.vocabulary", L, J, **p)
    assert bad(r) and any("minor v" in i for i in r["items"]), r


def test_afterbeat():
    L = joc()
    r = run("groove.afterbeat", L, J)
    assert not bad(r) and r["value"] == 1.0, r
    L2 = joc(guitar="0:A3:1 4:A3:1", boom="x...............")
    for t in ("cinel",):
        for ly in LY.PATTERN_LAYERS:
            for pat in (L2[ly].get("patterns") or {}).values():
                pat.pop(t, None)
    assert bad(run("groove.afterbeat", L2, J))


def test_low_drum_density():
    L = joc()
    assert not bad(run("groove.low_drum_density", L, J))
    L2 = joc(boom="xxx.xxx.xxx.xxx.")
    assert bad(run("groove.low_drum_density", L2, J))
    L2["groove"].setdefault("marks", {})["fills"] = [{"sec": "dance", "bar": b} for b in range(1, 5)]
    assert not bad(run("groove.low_drum_density", L2, J))


def test_bass_on_beats():
    L = joc()
    assert not bad(run("parts.bass_on_beats", L, J))
    L2 = joc(bass="0:A2:2 5:E2:2 8:A2:2 13:E2:2")
    assert bad(run("parts.bass_on_beats", L2, J))


def test_tiitura_constant():
    L = joc()
    r = run("parts.tiitura_constant", L, J)
    assert not bad(r), r
    L2 = joc(guitar="2:A3:4 6:A3:1 10:A3:1 14:A3:1")                         # a long strum, not a cadence
    assert bad(run("parts.tiitura_constant", L2, J))


def test_vibrato_placement():
    L = joc()
    r = run("performance.vibrato_placement", L, J)
    assert r.get("skip") or not any("vib_delay" in i for i in r.get("items") or []), r
    L["palette"]["tracks"]["vln"]["inst"]["vib_delay"] = 0.0
    r = run("performance.vibrato_placement", L, J)
    assert r.get("skip") or (bad(r) and any("vib_delay" in i for i in r["items"])), r


def test_grace_placement():
    L = joc(lead="0:A5:4/g 4:G#5:4/g 8:A5:8")
    assert not bad(run("performance.grace_placement", L, J))
    L2 = joc(lead="1:A5:3/g 5:G#5:3/g 9:A5:3/g")
    assert bad(run("performance.grace_placement", L2, J))
    assert run("performance.grace_placement", joc(), J).get("na")


def test_double_stop_playable():
    L = joc(lead="0:A4:4/d=E5 4:B4:4/d-3 8:E5:4/d")
    assert not bad(run("performance.double_stop_playable", L, J))
    L2 = joc(lead="0:B4:4/d=C7")
    assert bad(run("performance.double_stop_playable", L2, J))
    assert run("performance.double_stop_playable", joc(), J).get("na")


def test_violin_syntax():
    L = joc(lead="0:A5:4/g:90 4:B5:4")
    assert not bad(run("performance.violin_syntax", L, J))
    L2 = joc(lead="0:A5:4:90/g 4:B5")
    assert bad(run("performance.violin_syntax", L2, J))


def test_joc_mix():
    L = joc()
    _set_track(L, "vln", "fx", [{"type": "comp", "ratio": 3}])
    assert bad(run("mix.dynamics_light", L, J))
    L2 = joc()
    for t in ("vln", "gtr", "bass", "boom", "cinel"):
        _set_track(L2, t, "send_reverb", 0.2)
    assert not bad(run("mix.one_space", L2, J, every_track=True))
    L2["brief"]["strand"] = "taraf"
    _set_track(L2, "vln", "send_delay", 0.1)
    assert bad(run("mix.one_space", L2, J, no_delay_strands=["taraf"], max_returns=2))


# ---------------------------------------------------------------- folk strands -> master settings

def _doc_strands(genre):
    """The strand names of docs/genres/<genre>/master.md 'Strands and settings' (rows in parentheses have moved)."""
    import re
    rows = open(os.path.join(ROOT, "docs", "genres", genre, "master.md"), encoding="utf-8").read().split("\n")
    return [m.group(1) for r in rows for m in [re.match(r"\| `([a-z_]+)`", r)] if m]


def test_folk_strands_resolve():
    import master as MA
    want = {("romanian", "fusion"): ("ro_fusion", -11.0, 0.6), ("romanian", "taraf"): ("joc_taraf", -13.0, 0.4),
            ("romanian", "folk_trap"): ("hiphop_2015", -10.5, 0.7),
            ("latvian", "folkpop_band"): ("lv_folk_nometal", -12.0, 0.4),
            ("ukrainian", "ethno_acoustic"): ("ua_dakhabrakha", -12.0, 0.4)}
    for g in ("romanian", "latvian", "ukrainian"):
        assert CF.engine_genre(g) == g
        names = _doc_strands(g)
        assert "folk_trap" in names and len(names) >= 2, names
        assert set(names) == set(MA.strands(g)), (g, names, list(MA.strands(g)))
        for s in names:
            _, st = MA.resolve_settings(g, strand=s)
            assert st["target"] in MA.TARGETS
            if (g, s) in want:
                assert (st["target"], st["lufs"], st["eq"]) == want[(g, s)], (g, s, st)
        # the brief's strand list is the doc's table
        assert set(CF.genre_config(g)["checks"]["brief.fields"][1]["strands"]) == set(names)
    # the v1 joc strands of the split genres master as those genres
    assert MA.resolve_settings("joc", strand="fanfare")[1]["target"] == "fanfare_band"
    assert MA.resolve_settings("joc", strand="transylvania_strings")[1]["lufs"] == -16.5  # owner, 2026-12-01
    # caroling's default follows the measured instrumental carol records (2026-12-01; -14 until then)
    assert MA.resolve_settings("caroling")[1]["lufs"] == -18.0
    assert MA.resolve_settings("caroling", strand="crooner")[1]["lufs"] == -14.0


def test_settings_from_genre_strand():
    L = copy.deepcopy(joc())
    L["master"] = {"release": {"genre": "romanian", "strand": "fusion", "target": "ro_fusion", "lufs": -11.0,
                               "eq": 0.6}}
    assert not bad(run("master.settings_from_genre", L, "romanian"))
    L["master"]["release"]["lufs"] = -10.5
    assert bad(run("master.settings_from_genre", L, "romanian"))
    L["master"]["release"].update(lufs=-11.0, strand="fanfare")
    assert bad(run("master.settings_from_genre", L, "romanian"))


def test_folk_metre_helpers():
    from checks import genre_folk as F
    L = carol()
    c = lambda: Ctx(None, layers=L, genre=G)
    assert (F.beat16(c()), F.carol_bar16(c())) == (4.0, 16.0)
    L["brief"]["metre"] = "3/4"
    assert (F.beat16(c()), F.carol_bar16(c())) == (4.0, 12.0)
    L["brief"]["metre"] = "6/8"
    assert (F.beat16(c()), F.carol_bar16(c())) == (6.0, 12.0)
    L["form"]["marks"]["sections"]["end"]["metre"] = "4/4"
    assert F.carol_bar16(c(), "end") == 16.0 and F.carol_bar16(c(), "verse1") == 12.0
    del L["brief"]["metre"]
    L["brief"]["proposed"] = {"metre": "3/4"}
    assert F.carol_bar16(c()) == 12.0


# ---------------------------------------------------------------- item 3 of the v2 integration: rules made measurable

def _pat(L, ly, track):
    return next(p for p in L[ly]["patterns"].values() if track in p)


def test_voice_parallels():
    L = carol()
    r = run("parts.voice_parallels", L, G)
    assert not bad(r), r                                                  # held parts: no motion, no parallels
    tune = "0:E5:4 4:D5:4 8:C5:8 16:D5:4 20:E5:4 24:C5:6 32:E5:4 36:D5:4 40:C5:8 48:D5:4 52:B4:4 56:C5:6"
    _pat(L, "harmony", "bas")["bas"] = ("0:A3:4 4:G3:4 8:F3:8 16:G3:4 20:A3:4 24:F3:6 32:A3:4 36:G3:4 40:F3:8 "
                                        "48:G3:4 52:E3:4 56:F3:6")    # an octave and a fifth under the tune
    r = run("parts.voice_parallels", L, G)
    assert bad(r) and not r.get("soft") and "fifths" in r["items"][0], r
    L = carol()
    _pat(L, "parts", "alto")["alto"] = " ".join(f"{b * 16}:G4:8 {b * 16 + 8}:A4:8" for b in range(4))
    _pat(L, "parts", "ten")["ten"] = " ".join(f"{b * 16}:C4:8 {b * 16 + 8}:D4:8" for b in range(4))
    r = run("parts.voice_parallels", L, G)
    assert bad(r) and r.get("soft"), r                                    # an inner pair: warn
    assert not bad(run("parts.voice_parallels", L, G, outer_only=True))
    L = carol()
    _pat(L, "parts", "sop")["sop"] = tune                                 # the soprano doubles the tune: skipped
    r = run("parts.voice_parallels", L, G)
    assert not bad(r) and "doublings" in (r.get("note") or ""), r


def test_tempo_climb():
    def arr(*bpms):
        out = [{"name": "door", "bars": 2, "play": ["strain"], "bpm": 50}]
        return out + [{"name": f"r{i}", "bars": 4, "play": ["strain", "band"], "bpm": b} for i, b in enumerate(bpms)]
    ok = run("form.tempo_climb", joc(arrangement=arr(120, 130, [130, 140])), J, dance_min_bpm=110)
    assert not bad(ok) and "door" not in ok["value"], ok
    r = run("form.tempo_climb", joc(arrangement=arr(120, 135, 128)), J, dance_min_bpm=110)
    assert bad(r) and len(r["items"]) == 2, r                             # r2 slower, and not the fastest
    r = run("form.tempo_climb", joc(arrangement=arr([120, 130], 125, 140)), J, dance_min_bpm=110)
    assert bad(r) and len(r["items"]) == 1, r
    assert run("form.tempo_climb", joc(), J, dance_min_bpm=110).get("skip")


def test_low_boost():
    L = carol()
    assert not bad(run("mix.low_boost", L, G))
    _set_track(L, "bas", "fx", [{"type": "eq", "hz": 120, "gain_db": 2}, {"type": "eq", "hz": 3000, "gain_db": 2}])
    r = run("mix.low_boost", L, G)
    assert bad(r) and len(r["items"]) == 1, r
    L["brief"]["strand"] = "acappella"
    assert run("mix.low_boost", L, G, exempt_strands=["acappella"]).get("na")
    L = carol()
    L["mix"]["buses"] = {"choir": {"fx": [{"type": "lowshelf", "hz": 150, "gain_db": 1.5}]}}
    assert bad(run("mix.low_boost", L, G))
    L = carol()
    _set_track(L, "bas", "fx", [{"type": "lowshelf", "hz": 150, "gain_db": -2}])
    assert not bad(run("mix.low_boost", L, G))                            # a cut is fine


def test_phrase_dip():
    import checks.genre_folk as GF
    env = [0.5] * 20 + [0.2] * 4 + [0.5] * 20                            # 0.5 -> 0.2: about 8 dB at t = 1.0 s
    assert GF._dip_db(env, 0.05, 1.0, 0.15) > 6
    assert GF._dip_db([0.5] * 44, 0.05, 1.0, 0.15) < 1
    assert GF._dip_db([], 0.05, 1.0, 0.15) is None


def test_words_heard_lines():
    import checks.genre_folk as GF
    assert GF._norm_words("Ș-a dus, Domnu'! Glo-ri-a") == ["sa", "dus", "domnu", "gloria"]
    L = carol()
    L["brief"]["lead_mode"] = "voice"
    L["palette"]["tracks"]["sing"] = {"inst": {"type": "singer", "voice": "hanami"}, "role": "vocal"}
    L["palette"]["tracks"]["tune"]["role"] = "keys"
    L["melody"]["patterns"]["w"] = {"bars": 4, "sing": {"notes": "2:C5:4 8:D5:4 12:E5:2", "lyrics": "Glo-ri-a"}}
    for a in L["form"]["arrangement"]:
        a["play"].append("w")
    c = Ctx(None, layers=L, genre=G)
    assert c.P, "the fixture merges"
    lines = GF._worded_lines(c)
    assert len(lines) == 3 and lines[0][2] == "Glo-ri-a" and lines[0][3] == "sing", lines
    assert lines[0][0] < lines[1][0] and lines[0][1] > lines[0][0]


def test_bus_gr(tmp_path):
    import json as _json
    P = {"title": "bus test", "bpm": 120, "seed": 3,
         "tracks": {"a": {"inst": {"type": "organ"}, "role": "keys", "bus": "band", "gain_db": 0},
                    "b": {"inst": {"type": "organ"}, "role": "bass", "bus": "band"}},
         "buses": {"band": {"fx": [{"type": "comp", "threshold_db": -40, "ratio": 8, "attack_ms": 5}]}},
         "patterns": {"p": {"bars": 2, "a": "0:C5:16 16:E5:16", "b": "0:C3:16 16:G2:16"}},
         "arrangement": [{"name": "s", "bars": 2, "play": ["p"]}]}
    pj = tmp_path / "v001.project.json"
    pj.write_text(_json.dumps(P))
    meta = {"sections": [{"name": "s", "start": 0.0, "end": 4.0}], "stems_rms": {"a": [0.3] * 80},
            "rms_hop": 0.05}
    L = LY.split(P, bass="parts", skip=[], tempo_layer="melody")[0]
    for ly in LY.LAYERS:
        L.setdefault(ly, {})

    def go(project, **over):
        pj.write_text(_json.dumps(project))
        c = Ctx(None, layers=L, genre=J)
        c.c["render"] = {"ver": "v001", "project": str(pj), "wav": "", "premaster": "", "meta": ""}
        c.c["meta"] = meta
        p = dict(CF.base()["checks"]["mix.bus_gr"]["params"], **over)
        return RG.get("mix.bus_gr").fn(c, "mix", p)
    os.environ.setdefault("SPECTRE_CHECKS_NO_WAIT", "1")
    r = go(P, max_db=2)
    assert bad(r) and r["value"]["band"] > 2, r                           # -40 dB threshold at 8:1: heavy
    P2 = copy.deepcopy(P)
    P2["buses"]["band"]["fx"] = [{"type": "comp", "threshold_db": 0, "ratio": 2}]
    r = go(P2, max_db=2)
    assert not bad(r) and r["value"]["band"] < 0.5, r
    P3 = copy.deepcopy(P)
    P3["buses"]["band"]["fx"] = [{"type": "eq", "hz": 1000, "gain_db": 1}]
    assert go(P3).get("na")



def test_folk_strand_blocks():
    eff = CF.effective
    assert eff("master.plr", "master", "caroling")["params"]["min"] == 12
    assert eff("master.plr", "master", "caroling", strand="choir")["params"]["min"] == 14
    assert eff("mix.low_boost", "mix", "caroling")["severity"] == "error"
    assert eff("mix.low_boost", "mix", "caroling", strand="acappella")["severity"] == "off"
    for g, s in (("romanian", "taraf"), ("romanian", "acoustic_unmeasured"), ("ukrainian", "ethno_acoustic")):
        assert "kick" in eff("clarity.role_empty", "palette", g)["params"]["core"]
        assert "kick" not in eff("clarity.role_empty", "palette", g, strand=s)["params"]["core"]
    for g in ("caroling", "romanian", "ukrainian"):
        known = set(CF.genre_config(g).get("strands") or {})
        listed = set(CF.effective("brief.fields", "brief", g)["params"].get("strands") or [])
        assert known <= listed, (g, known - listed)
