"""Engine gaps from the retros of 039 and 041 (two jazz_swing_combo covers), the ones in engine/checks/genre.py and
engine/checks/music.py; the numbers are the retros' own. Each test fails without its fix.

039: 2 form.chorus_change, 3 harmony.given_roots, 4 melody.chord_fit, 5 melody.sounding_share, 6 groove.feathered_kick,
     7 groove.backbeat, 8 parts.comp_below_lead and parts.comp_density, 11 mix.eq_extreme
041: 6 clarity.noise_bed, 7 groove.feathered_kick, 8 groove.swing_spread, 9 melody.range, 10 melody.given_intact,
     12 brief.given without a pattern
Run: python3 -m pytest -q tools/test_engine_xmas_covers_a.py"""
import os
import sys

import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "engine"))
sys.path.insert(0, os.path.join(ROOT, "tools"))
from test_engine_dinner_jazz import G, _ctx  # noqa: E402
from checks import config as CF, genre as GN  # noqa: E402
from checks import registry as RG  # noqa: E402

SAX = {"inst": {"type": "sax"}, "role": "lead"}
PIANO = {"inst": {"type": "piano"}, "role": "keys"}
KICK = {"inst": {"type": "jazzkick"}, "role": "kick"}
SNARE = {"inst": {"type": "jazzsnare"}, "role": "snare"}
RIDE = {"inst": {"type": "jazzride"}, "role": "cymbals"}


def _run(cid, step, c, **p):
    return RG.get(cid).fn(c, step, dict(CF.effective(cid, step, G)["params"], **p))


def _form(*secs, marks=None):
    """secs: (name, bars, [patterns], marks)."""
    return {"arrangement": [{"name": n, "bars": b, "play": pl} for n, b, pl, _ in secs],
            "marks": dict({"sections": {n: m for n, _, _, m in secs}}, **(marks or {}))}


# ---------------------------------------------------------------- 039

def _choruses(a, b):
    ch = [{"lead": "lead", "chorus": {"n": i, "covers": "A"}} for i in (1, 2)]
    return _run("form.chorus_change", "form", _ctx(
        {"palette": {"tracks": {"sax": SAX}}, "melody": {"patterns": {"h": {"bars": 4, "sax": "0:C4:4"}}},
         "form": _form(("c1", 4, ["h"] + a, ch[0]), ("c2", 4, ["h"] + b, ch[1]))}))


def test_039_g2_choruses_that_differ_in_patterns_not_written_yet_differ():
    r = _choruses(["low_kit"], ["high_kit"])
    assert not r["fail"] and r["value"] == [1], r
    assert _choruses(["kit"], ["kit"])["fail"]


def _roots(want, chart="C7:16 F7:16 G7:16 C7:16", arranged=True):
    L = {"palette": {"tracks": {"sax": SAX}},
         "harmony": {"charts": {"in": "Ab7:16 Db7:16", "head": chart},
                     "marks": {"given_chart": want, "chorus_form": {"form": "A", "bars": 4, "charts": ["head"]}}},
         "melody": {"patterns": {"h": {"bars": 4, "sax": "0:C4:4"}}}}
    if arranged:
        L["form"] = _form(("intro", 2, ["h"], {"chart": "in"}), ("first", 4, ["h"], {"chart": "head", "statement": "plain"}))
    return _run("harmony.given_roots", "harmony", _ctx(L))


def test_039_g3_a_given_chart_is_compared_from_the_first_plain_statement():
    r = _roots("C F G7 C")
    assert not r.get("fail") and r.get("value") == 1.0, r
    r = _roots("C F D C")
    assert r["fail"] and r["value"] == 0.75 and "bar 3: G7 for D" in r["items"][0], r
    assert _roots("C F Db7 C")["value"] == 1.0                     # a tritone away on a dominant


def test_039_g3_before_form_the_chorus_charts_are_read():
    assert _roots("C F G7 C", arranged=False).get("value") == 1.0


def _fit(chord, note):
    r = _run("melody.chord_fit", "harmony", _ctx(
        {"palette": {"tracks": {"sax": SAX}}, "harmony": {"charts": {"a": f"{chord}:16"}},
         "melody": {"patterns": {"m": {"bars": 1, "sax": f"0:{note}:8"}}, "marks": {"on": {"m": "a"}}}}))
    return r["value"]


def test_039_g4_chord_fit_reads_the_genres_tension_table_by_quality():
    assert _fit("Bb9", "E5") == 1.0 and _fit("Bb9", "Eb5") == 0.0         # #11 fits, 11 does not
    assert _fit("Bb7b9", "B4") == 1.0 and _fit("Bb7b9", "C5") == 0.0   # b9, not 9
    assert _fit("Cmaj7/G", "F#5") == 1.0 and _fit("Cm7b5", "Ab4") == 1.0
    assert _fit("C", "D5") == 1.0                                         # no row for a triad: the default 9


def _heads(marks, brief=None, **pats):
    return _ctx({"brief": dict({"genre": G, "proposed": {"bpm": 120, "key": "C major"}}, **(brief or {})),
                 "palette": {"tracks": {"sax": SAX}},
                 "melody": {"patterns": {k: {"bars": 2, "sax": v} for k, v in pats.items()}, "marks": marks},
                 "form": _form(*[(k + "_head", 2, [k], {"statement": "plain"}) for k in pats])})


def test_039_g5_a_given_head_is_not_scored_for_space():
    full, giv = "0:C4:16 16:D4:16", {"given": {"source": "x", "pattern": "a", "track": "sax"}}
    assert "na" in _run("melody.sounding_share", "melody", _heads(giv, a=full))
    r = _run("melody.sounding_share", "melody", _heads(giv, a=full, b=full))
    assert r["fail"] and list(r["value"]) == ["b_head"] and "1 given" in r["note"], r
    assert _run("melody.sounding_share", "performance", _heads(giv, a=full))["fail"]    # R3 of Performance has no exemption


def _kicks(groove=None, crash=False, **marks):
    """Two 2-bar sections; loud kicks on b's bar 1 beat 1, its and of 2, and bar 2 beat 1."""
    pats = {"q": {"bars": 2, "kick": "3...3...3...3...|3...3...3...3..."},
            "l": {"bars": 2, "kick": "9...3.9.3...3...|9...3...3...3..."}}
    if crash:
        pats["l"]["crash"] = "9...............|................"
    return _run("groove.feathered_kick", "groove", _ctx(
        {"palette": {"tracks": {"kick": KICK, "crash": {"inst": {"type": "bankkit", "def": "kit.jazz.virtuosity", "piece": "crash"}, "role": "cymbals"}}},
         "groove": {"patterns": pats, "marks": groove or {}},
         "form": _form(("a", 2, ["q"], {}), ("b", 2, ["l"], marks))}))


def test_039_g6_a_declared_bomb_passes_an_undeclared_one_warns():
    r = _kicks()
    assert r["fail"] and len(r["items"]) == 3, r
    assert not _kicks({"bombs": {"bars": {"b": [1, 2]}}})["fail"]
    r = _kicks({"bombs": {"bars": {"b": [2]}}})
    assert r["fail"] and len(r["items"]) == 2, r
    assert _kicks({"bombs": {"bars": {"a": [1, 2]}}})["fail"]            # the other section's
    assert _kicks({"bombs": "loud only on purpose"})["fail"]              # a sentence names no bar


def _back(kit, sections, groove=None, stems=None):
    """Sections of 2 bars whose kit pattern is their own; stems: {track: [level per section]} of a made-up render."""
    tracks = {"snare": SNARE, "ride": RIDE, "hatstick": {"inst": {"type": "jazzhat", "stroke": "stick"}, "role": "hats"}}
    c = _ctx({"palette": {"tracks": tracks},
              "groove": {"patterns": {n: dict(bars=2, **kit[n]) for n in sections}, "marks": groove or {}},
              "form": _form(*[(n, 2, [n], {}) for n in sections])})
    if stems:
        n, hop = int(round(4 / 0.05)), 0.05                                # 2 bars at 120
        c.c["render"] = {"ver": "v001"}
        c.c["meta"] = {"rms_hop": hop, "stems_rms": {t: [x for lv in v for x in [lv] * n] for t, v in stems.items()}}
    return _run("groove.backbeat", "groove", c)


LOUD, SOFT = {"snare": "....8.......8...|" * 2}, {"snare": "....3.......3...|" * 2}


def test_039_g7_a_declared_backbeat_is_exempt():
    kit = {"a": LOUD, "b": LOUD}
    assert len(_back(kit, ["a", "b"])["items"]) == 2
    r = _back(kit, ["a", "b"], {"backbeat": {"sections": ["a"]}})
    assert r["fail"] and len(r["items"]) == 1 and r["items"][0].startswith("b"), r
    assert "na" in _back(kit, ["a", "b"], {"backbeat": {"sections": ["a", "b"]}})
    r = _back(kit, ["a"], {"backbeat": "on purpose"})
    assert r["fail"] and "names no `sections`" in r["note"], r


def test_039_g7_levels_are_compared_only_where_the_ride_plays():
    kit = {"a": dict(SOFT, ride="6...6...6...6...|" * 2), "b": SOFT, "stick": dict(SOFT, hatstick="6...6...6...6...|" * 2)}
    # the snare 20 dB over a silent ride, in a break and where only the stick hat keeps time: nothing to compare with
    lv = {"snare": [0.1, 0.1, 0.1], "ride": [0.2, 0.001, 0.001], "hatstick": [0, 0, 0.1]}
    r = _back(kit, ["a", "b", "stick"], stems=lv)
    assert not r["fail"] and "not compared (no ride or sweep there): b, stick" in r["note"], r
    r = _back(kit, ["a", "b", "stick"], stems=dict(lv, ride=[0.02, 0, 0]))
    assert r["fail"] and len(r["items"]) == 1 and r["items"][0].startswith("a: snare/tap +14"), r
    # a ride that enters in bar 2 is compared there, not diluted by the bar without it
    half = {"a": dict(snare="....3.......3...|................", ride="................|6...6...6...6...")}
    r = _back(half, ["a"], stems={"snare": [0.02], "ride": [0.03]})
    assert not r["fail"], r


def _comp(vibes):
    c = _ctx({"palette": {"tracks": {"sax": SAX, "piano": PIANO, "vibes": {"inst": {"type": "vibraphone"}, "role": "support"}}},
              "parts": {"patterns": {"a": {"bars": 2, "sax": "0:E5:32", "piano": "4:E4:2 4:Bb4:2 16:E4:2 16:Bb4:2",
                                           **({"vibes": vibes} if vibes else {})}}},
              "form": _form(("a", 2, ["a"], {}))})
    return [_run(x, "parts", c) for x in ("parts.comp_below_lead", "parts.comp_density")]


def test_039_g8_single_note_riffs_are_not_comping():
    alone, both = _comp(None), _comp("0:C6:2 4:D6:2 8:E6:2 12:G6:2 16:C6:2")
    assert [r["value"] for r in both] == [r["value"] for r in alone] and not both[0]["fail"] and not both[1]["fail"], both
    chords = _comp("0:C6:2 0:E6:2 4:D6:2 8:E6:2 12:G6:2")                   # two notes at once: a comper there
    assert chords[0]["fail"] and chords[1]["fail"], chords


def _eq(*fx):
    return _run("mix.eq_extreme", "mix", _ctx({"palette": {"tracks": {"bass": {"inst": {"type": "upright"}, "role": "bass"}}},
                                               "mix": {"tracks": {"bass": {"fx": list(fx)}}}}))


def test_039_g11_stacked_bands_and_shelves_count_together():
    b = {"type": "eq", "hz": 200, "gain_db": 4, "q": 1.0}
    r = _eq(b, dict(b))
    assert r["fail"] and abs(r["value"] - 8) < 0.1 and "all bands together: +8.0 dB at 200 Hz" in r["items"][0], r
    assert not _eq(b, dict(b, hz=5000))["fail"] and not _eq(b, dict(b, gain_db=-4))["fail"]
    r = _eq({"type": "eq", "hz": 43, "gain_db": 5.5, "q": 1.2}, {"type": "eq", "hz": 40, "gain_db": 4.3, "q": 1.0},
            {"type": "lowshelf", "hz": 120, "gain_db": 3})
    assert r["fail"] and r["value"] > 11, r


def test_039_g11_the_curve_is_the_renders_own_filters():
    import pedalboard as pb
    from checks import music as MU
    x = np.zeros((1, 65536), np.float32)
    x[0, 0] = 1
    y = pb.Pedalboard([pb.PeakFilter(43, 5.5, 1.2), pb.LowShelfFilter(120, 3), pb.HighShelfFilter(6000, -4)])(x, 44100)[0]
    f = np.fft.rfftfreq(65536, 1 / 44100)
    k = (f > 30) & (f < 16000)
    want = 20 * np.log10(np.abs(np.fft.rfft(y))[k])
    got = MU.eq_curve([("eq", 43, 5.5, 1.2), ("lowshelf", 120, 3, 0.7071), ("highshelf", 6000, -4, 0.7071)], f[k])
    assert np.abs(want - got).max() < 0.1


# ---------------------------------------------------------------- 041

def _bed(brushes, monkeypatch=None, share=None, step="mix", lv=0.01):
    tr = {"sax": SAX, "ride": RIDE, "hat": {"inst": {"type": "jazzhat"}, "role": "hats"}}
    if brushes:
        tr["sweep"] = {"inst": {"type": "brushes", "stroke": "sweep"}, "role": "snare"}
    c = _ctx({"palette": {"tracks": tr}, "melody": {"patterns": {"a": {"bars": 2, "sax": "0:C4:16"}}},
              "form": _form(("a", 2, ["a"], {}), ("b", 2, ["a"], {}))})
    c.c["render"] = {"ver": "v001", "project": "x"}
    c.c["meta"] = {"rms_hop": 0.05, "stems_rms": {"sax": [0.1] * 80 + [0.05] * 80, "ride": [0.01] * 160,
                                                  "sweep": [lv] * 160}}
    seen = []
    if share is not None:
        monkeypatch.setattr(GN, "top_share", lambda ctx, noise, sec, *a: seen.append(sec["name"]) or
                            {t: share if t == "sweep" else 0.0 for t in noise})
    return _run("clarity.noise_bed", step, c), seen


def test_041_g6_a_kit_without_brushes_is_not_applicable():
    assert "na" in _bed(False)[0]


def test_041_g6_a_sweep_on_top_above_3_khz_warns(monkeypatch):
    r, seen = _bed(True, monkeypatch, 0.5)
    assert "sweep is the loudest stem above 3 kHz in 50%" in r["items"][0], r
    import checks
    assert checks._status({"severity": "error"}, r) == "warn", r      # a hand-tuned line; 036-038 were approved by ear above it
    assert seen == ["b"] and r["note"].count("measured in b"), r         # where the brushes are nearest the lead
    r, _ = _bed(True, monkeypatch, 0.2)
    assert checks._status({"severity": "error"}, r) == "pass" and r["value"]["top_share"]["sweep"] == 0.2, r


def test_041_g6_brushes_that_never_sound_are_a_skip_not_a_pass(monkeypatch):
    assert "skip" in _bed(True, monkeypatch, 0.0, "groove", lv=0.0)[0]


def test_041_g6_the_share_is_per_frame():
    sh = GN.loudest_share({"sweep": np.array([2, 2, 0, 0.1]), "sax": np.array([1, 1, 0, 1.0])})
    assert sh == {"sweep": 0.5, "sax": 0.25}                              # the silent frame is nobody's


def test_041_g7_stop_time_and_a_downbeat_crash_are_declared():
    r = _kicks(stop_time=[1, 1])
    assert r["fail"] and len(r["items"]) == 1 and "bar 4" in r["items"][0], r
    assert not _kicks(stop_time=[1, 2])["fail"] and not _kicks(stop_time=True)["fail"]
    r = _kicks(crash=True)
    assert r["fail"] and len(r["items"]) == 2, r                          # the downbeat only; loud kicks elsewhere warn


def test_041_g8_the_foot_is_compared_with_the_ride_not_the_stick_hat():
    kit = {"type": "bankkit", "def": "kit.jazz.virtuosity"}
    tr = {"ride": dict(RIDE, push_ms=2), "hatstick": {"inst": dict(kit, piece="hatstick"), "role": "hats"},
          "chick": {"inst": dict(kit, piece="hat"), "role": "hats"}}

    def run(stick, foot):
        push = {"ride": 2, "hatstick": stick, "chick": foot}
        t = {k: dict(v) for k, v in tr.items()}
        t["ride"].pop("push_ms")
        return _run("groove.swing_spread", "groove", _ctx(
            {"palette": {"tracks": t}, "groove": {"tracks": {k: {"push_ms": v} for k, v in push.items()}}}))
    r = run(0, -10)
    assert not r["fail"] and r["value"] == {"hat_minus_ride_ms": -12, "hat": "chick"}, r
    assert not run(5, -10)["fail"] and run(0, 4)["fail"]                  # a late stick hat, a late foot


def _range(note, **inst):
    return _run("melody.range", "melody", _ctx(
        {"palette": {"tracks": {"sax": {"inst": dict(type="sax", **inst), "role": "lead"}}},
         "melody": {"patterns": {"m": {"bars": 1, "sax": f"0:C5:4 4:{note}:4"}}}}))


def test_041_g9_a_saxophone_has_its_own_range():
    r = _range("E5", voice="tenor")
    assert not r["fail"] and r["threshold"]["range"] == [44, 76] and not r.get("note"), r
    assert _range("F5", voice="tenor")["fail"] and _range("F5")["fail"]
    assert not _range("F5", voice="alto")["fail"] and _range("Bb5", voice="alto")["fail"]


def test_041_g9_each_lead_track_has_its_own_range():
    r = _run("melody.range", "melody", _ctx(
        {"palette": {"tracks": {"sax": SAX, "piano": {"inst": {"type": "piano"}, "role": "lead"}}},
         "melody": {"patterns": {"m": {"bars": 1, "sax": "0:C5:4", "piano": "4:G5:4"}}}}))
    assert not r["fail"] and "piano" in r["note"] and "sax" not in r["note"], r


SRC = "0:B4:4 4:B4:4 8:B4:8 16:D5:6 22:G4:2 24:A4:8"
WRIT = "2:B4:4 6:B4:4 10:B4:8 18:D5:6 24:G4:2 26:A4:6"


def _intact(written, notes=SRC, as_list=False, **kw):
    g = dict({"source": "x", "pattern": "a", "track": "sax", "notes": notes}, **kw)
    return _run("melody.given_intact", "melody", _ctx(
        {"palette": {"tracks": {"sax": SAX}}, "melody": {"patterns": {"a": {"bars": 2, "sax": written}},
                                                        "marks": {"given": [g] if as_list else g}}}))


def test_041_g10_note_values_are_compared():
    same = WRIT.replace("26:A4:6", "26:A4:8")
    for ls in (False, True):
        r = _intact(same, as_list=ls)
        assert not r["fail"] and r["value"] == 1.0, r
        r = _intact(WRIT, as_list=ls)                                     # the last note cut short
        assert r["fail"] and abs(r["value"] - 5 / 6) < 0.01 and "note 6" in r["items"][0], r
        r = _intact(WRIT, as_list=ls, retiming={"notes": {"6": [24, 6]}})
        assert not r["fail"] and r["value"] == 1.0, r
    half = "0:B4:2 2:B4:2 4:B4:4 8:D5:3 11:G4:1 12:A4:4"
    assert _intact(half)["fail"] and not _intact(half, retiming={"scale": 0.5})["fail"]


def test_041_g10_without_note_values_the_result_says_so():
    names = ["B4", "B4", "B4", "D5", "G4", "A4"]
    for ls in (False, True):
        r = _intact(WRIT, names, ls)
        assert not r["fail"] and "rhythm not compared" in r["note"], r
    r = _intact(WRIT, retiming="the last note lands early")
    assert not r["fail"] and "in words" in r["note"], r


def test_041_g12_a_brief_given_without_a_pattern_exempts_nothing():
    long = "0:C4:16 16:D4:16"
    brief = {"given": {"name": "Deck the Halls", "source": "given_tune.md", "scope": "one chorus of six"}}

    def run(marks, cid="melody.phrase_rests", **p):
        return _run(cid, "melody", _heads(marks, brief, a=long, b=long), **p)
    r = run({}, max_bars=1)
    assert r.get("fail") and len(r["items"]) == 2 and "melody.marks.given" in r["note"], r
    r = run({"given": {"source": "x", "pattern": "a"}}, max_bars=1)
    assert r["fail"] and len(r["items"]) == 1 and r["items"][0].startswith("b_head"), r
    assert "na" in run({"given": "the whole tune"}, max_bars=1)             # the melody layer's own word stands
    r = run({}, "melody.sounding_share")
    assert r["fail"] and "melody.marks.given" in r["note"], r
    glide = _ctx({"brief": dict({"genre": G}, **brief), "palette": {"tracks": {"sax": SAX}},
                  "melody": {"patterns": {"a": {"bars": 1, "sax": "0:C4:4 4:D4:4~"}}}})
    r = _run("melody.notes_only", "melody", glide)
    assert r["fail"] and "melody.marks.given" in r["note"], r
