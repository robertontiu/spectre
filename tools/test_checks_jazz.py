"""Tests for the checks of engine/checks/genre_jazz.py, each on a synthetic layer set (no render).

    python3 -m pytest tools/test_checks_jazz.py -q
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

GENRES = ["jazz_cool", "jazz_bigband", "jazz_contemporary"]
IDS = [l.split('"')[1] for l in open(os.path.join(ROOT, "engine", "checks", "genre_jazz.py"))
       if l.startswith('@check("')]


def bars(fn, n):
    return " ".join(fn(b) for b in range(n))


def combo():
    """A cool quartet: tenor lead, piano, bass, kit. head1 (4) solo (8) head2 (4) at 120 bpm."""
    head = bars(lambda b: f"{b * 16}:A3:4 {b * 16 + 4}:C4:4 {b * 16 + 8}:D4:4 {b * 16 + 12}:E4:4", 4)
    solo = bars(lambda b: " ".join(f"{b * 16 + i * 2}:{n}:2" for i, n in
                                   enumerate(["G3", "A3", "Bb3", "C4", "D4", "C4", "A3", "G3"])), 8)
    walk = bars(lambda b: f"{b * 16}:C2:4 {b * 16 + 4}:D2:4 {b * 16 + 8}:E2:4 {b * 16 + 12}:G2:4", 8)
    return {
        "title": "jazz test", "bpm": 120, "swing": 0.5, "seed": 3,
        "tracks": {
            "lead": {"inst": {"type": "sax"}, "role": "lead", "swing8": 0.6, "push_ms": 25},
            "piano": {"inst": {"type": "jazzpiano"}, "role": "keys"},
            "bass": {"inst": {"type": "upright"}, "role": "bass"},
            "ride": {"inst": {"type": "jazzride"}, "swing8": 0.65},
            "hat": {"inst": {"type": "jazzhat"}},
            "kick": {"inst": {"type": "jazzkick"}},
            "snare": {"inst": {"type": "jazzsnare"}},
        },
        "patterns": {
            "head": {"bars": 4, "lead": head},
            "solo": {"bars": 8, "lead": solo},
            "time": {"bars": 8, "ride": "|".join(["x...x.xxx...x.xx"] * 8),
                     "hat": "|".join(["....x.......x..."] * 8), "kick": "|".join(["g...g...g...g..."] * 8),
                     "snare": "|".join(["......g.......g."] * 8), "bass": walk,
                     "piano": {"chords": "Cmaj7:32 Dm7:16 G7:16 " * 2, "style": "stabs", "rhythm": "x..x...."}},
        },
        "arrangement": [{"name": "head1", "bars": 4, "play": ["head", "time"]},
                        {"name": "solo", "bars": 8, "play": ["solo", "time"]},
                        {"name": "head2", "bars": 4, "play": ["head", "time"]}],
    }


def layers(P=None, form=None, **marks):
    L = LY.split(P or combo(), bass="parts", skip=["detail"], tempo_layer="harmony")[0]
    L["harmony"].setdefault("marks", {})["chorus_form"] = {"form": "AA", "bars": 4}
    fs = {"head1": {"chorus": {"n": 1, "covers": "AA"}, "bass_feel": "walk"},
          "solo": {"chorus": {"n": 2, "covers": "AA"}, "bass_feel": "walk"},
          "head2": {"chorus": {"n": 1, "covers": "AA"}, "bass_feel": "walk"}}
    for k, v in (form or {}).items():
        fs.setdefault(k, {}).update(v)
    L["form"].setdefault("marks", {})["sections"] = fs
    L.setdefault("palette", {}).setdefault("marks", {}).setdefault("function", {"piano": "comp"})
    for ly, m in marks.items():
        L.setdefault(ly, {}).setdefault("marks", {}).update(m)
    return L


def run(cid, L, genre="jazz_cool", **over):
    p = dict(CF.base()["checks"][cid]["params"], **over)
    return RG.get(cid).fn(Ctx(None, layers=L, genre=genre), "x", p)


def ok(r):
    assert "skip" not in r and "na" not in r, r
    assert not r["fail"], r
    return r


def bad(r):
    assert "skip" not in r and "na" not in r, r
    assert r["fail"], r
    return r


def test_registered_and_configured():
    assert len(IDS) == 46 and set(IDS) <= set(RG.ids())
    for cid in IDS:
        c = CF.base()["checks"][cid]
        assert c["severity"] == "off" and c["source"] and c["rules"] and c["what"], cid
    on = set()
    for g in GENRES:
        wf = W.load(g)
        on |= {cid for u in W.units(wf) for cid in CF.ids_for(u["steps"], g)}
    assert set(IDS) <= on, sorted(set(IDS) - on)  # some genre's checks.json switches every one on


# ---------------------------------------------------------------- form

def test_section_share():
    ok(run("form.section_share", layers()))                       # 8 of 16 bars, 2 choruses
    bad(run("form.section_share", layers(), max=0.4))
    bad(run("form.section_share", layers(form={"solo": {"chorus": {"n": 3, "covers": "AA"}}})))
    r = ok(run("form.section_share", layers(form={"solo": {"tempo": "dance"}}),
               select={"field": "tempo", "values": ["dance"]}, measure="duration", max=None, min=0.4,
               max_choruses=None))
    assert abs(r["value"]["share"] - 0.5) < 0.01


def bigband():
    """Two saxes (lead alto1 on top), two trumpets, a kit; intro (4) shout (4) solo (8) recap (4)."""
    P = combo()
    T = P["tracks"]
    del T["piano"]
    P["patterns"]["time"].pop("piano")
    T.update({"alto1": {"inst": {"type": "sax", "voice": "alto"}, "role": "woodwind", "push_ms": 4},
              "alto2": {"inst": {"type": "sax", "voice": "alto", "detune": 3}, "role": "woodwind", "push_ms": 14},
              "tpt1": {"inst": {"type": "brass"}, "role": "brass", "push_ms": 5},
              "tpt2": {"inst": {"type": "brass", "detune": -4}, "role": "brass", "push_ms": 15},
              "crash": {"inst": {"type": "crash"}}})
    hits = bars(lambda b: f"{b * 16}:G4:8 {b * 16 + 8}:A4:8", 4)
    low = bars(lambda b: f"{b * 16}:E4:8 {b * 16 + 8}:F4:8", 4)
    th = bars(lambda b: f"{b * 16}:C5:8 {b * 16 + 8}:D5:8", 4)
    tl = bars(lambda b: f"{b * 16}:A4:8 {b * 16 + 8}:B4:8", 4)
    bg = bars(lambda b: "" if b < 4 else f"{b * 16}:E4:16", 8).strip()
    P["patterns"].update({
        "ens": {"bars": 4, "alto1": hits, "alto2": low, "tpt1": th, "tpt2": tl, "crash": "X..............." + "." * 48,
                "kick": "x..............." * 4},
        "bgs": {"bars": 8, "alto1": bg, "alto2": bg.replace("E4", "C4")},
        "intro": {"bars": 4, "alto1": hits.replace("G4", "E4"), "alto2": low.replace("E4", "C4")}})
    P["patterns"]["head"] = {"bars": 4, "lead": bars(lambda b: f"{b * 16}:C4:4", 4)}
    P["arrangement"] = [{"name": "intro", "bars": 4, "play": ["intro", "time"]},
                        {"name": "shout", "bars": 4, "play": ["ens", "time"]},
                        {"name": "solo", "bars": 8, "play": ["solo", "time", "bgs"]},
                        {"name": "recap", "bars": 4, "play": ["head", "time"]}]
    return P


def bb_layers(P=None, form=None, **marks):
    fs = {"intro": {"texture": "section", "energy": 1}, "shout": {"texture": "shout", "energy": 3, "high_point": True},
          "solo": {"texture": "solo", "energy": 2, "backgrounds": "pads", "chorus": {"n": 2, "covers": "AA"}},
          "recap": {"texture": "section", "energy": 2, "chorus": {"n": 1, "covers": "A"}}}
    for k, v in (form or {}).items():
        fs.setdefault(k, {}).update(v)
    L = layers(P or bigband(), **marks)
    L["form"]["marks"]["sections"] = fs
    L.setdefault("palette", {}).setdefault("marks", {}).setdefault(
        "sections", {"sax": ["alto1", "alto2"], "trumpet": ["tpt1", "tpt2"]})
    return L


def test_high_point():
    r = run("form.high_point", bb_layers(), "jazz_bigband", start_min=0.2)
    ok(r)
    bad(run("form.high_point", bb_layers(), "jazz_bigband"))  # starts at 20% of the track
    bad(run("form.high_point", bb_layers(form={"shout": {"texture": "section"}}), "jazz_bigband", start_min=0.2))
    bad(run("form.high_point", bb_layers(form={"shout": {"high_point": False}}), "jazz_bigband"))


def test_recap_partial():
    ok(run("form.recap_partial", bb_layers(), "jazz_bigband"))
    bad(run("form.recap_partial", bb_layers(form={"recap": {"chorus": {"n": 1, "covers": "AABA"}}}), "jazz_bigband"))
    ok(run("form.recap_partial", bb_layers(form={"recap": {"chorus": {"n": 1, "covers": "AABA"},
                                                           "reharmonised": True}}), "jazz_bigband"))


# ---------------------------------------------------------------- groove

def test_swing_kit_roles():
    ok(run("groove.swing_kit_roles", layers()))
    P = combo()
    P["patterns"]["time"]["kick"] = "|".join(["x...x...x...x..."] * 8)      # a pounded bass drum
    bad(run("groove.swing_kit_roles", layers(P)))
    P = combo()
    P["patterns"]["time"]["snare"] = "|".join(["..g.X..g.g..X..."] * 8)     # a rock backbeat
    bad(run("groove.swing_kit_roles", layers(P)))
    P = combo()
    P["patterns"]["time"]["hat"] = "|".join(["................"] * 8)
    bad(run("groove.swing_kit_roles", layers(P)))


def test_accent_density():
    ok(run("groove.accent_density", layers()))
    P = combo()
    P["patterns"]["time"]["snare"] = "|".join(["..X...X...X...g."] * 8)
    bad(run("groove.accent_density", layers(P)))


def test_figures_caught():
    figs = [{"sec": "shout", "bar": 1, "beat": 1}, {"sec": "shout", "bar": 3, "beat": 1}]
    ok(run("groove.figures_caught", bb_layers(parts={"figures": figs}), "jazz_bigband"))
    figs.append({"sec": "shout", "bar": 2, "beat": 2.75})
    bad(run("groove.figures_caught", bb_layers(parts={"figures": figs}), "jazz_bigband"))


def test_time_continues():
    ok(run("groove.time_continues", bb_layers(), "jazz_bigband"))
    P = bigband()
    P["patterns"]["time"]["ride"] = "|".join(["x...x.xxx...x.xx"] * 4 + ["................"] * 4)
    bad(run("groove.time_continues", bb_layers(P), "jazz_bigband"))


def odd():
    """7/8 (2+2+3) in four engine bars: 28 pulses of 2 16ths = 56 16ths = 3.5 engine bars, so 8 metric bars = 7."""
    P = combo()
    cell = "x.x.x..." * 0
    kick = ("x...x...x....." * 8)          # one 7/8 bar = 14 16ths: groups at 0, 4, 8
    bass = " ".join(f"{b * 14}:D2:4 {b * 14 + 4}:D2:4 {b * 14 + 8}:A1:6" for b in range(8))
    P["patterns"] = {"theme": {"bars": 7, "lead": " ".join(f"{b * 14}:D4:14" for b in range(8))},
                     "ost": {"bars": 7, "kick": kick, "bass": bass,
                             "ride": "x." * 56,
                             "piano": " ".join(f"{b * 14 + 4}:F4:2 {b * 14 + 4}:C5:2" for b in range(8))}}
    del P["tracks"]["hat"], P["tracks"]["snare"]
    P["arrangement"] = [{"name": "a", "bars": 7, "play": ["theme", "ost"]}]
    assert cell == ""
    return P


def odd_layers(P=None, meter=None, **marks):
    L = LY.split(P or odd(), bass="groove", skip=["detail"], tempo_layer="harmony")[0]
    L["form"].setdefault("marks", {})["sections"] = {"a": {"chart": "A"}}
    L["groove"].setdefault("marks", {})["meter"] = meter if meter is not None else {"*": "7/8 2+2+3"}
    L["harmony"].setdefault("charts", {})["A"] = "Dm7:56 Dm7:56"
    L["harmony"].setdefault("marks", {})["sections"] = {"A": {"key": "D", "mode": "dorian"}}
    for ly, m in marks.items():
        L.setdefault(ly, {}).setdefault("marks", {}).update(m)
    return L


def test_meter_grouping():
    ok(run("groove.meter_grouping", odd_layers(), "jazz_contemporary"))
    bad(run("groove.meter_grouping", odd_layers(meter={"*": "7/8 2+2+2"}), "jazz_contemporary"))
    bad(run("groove.meter_grouping", odd_layers(meter={"x": "7/8 2+2+3"}), "jazz_contemporary"))
    ok(run("groove.meter_grouping", odd_layers(meter={"*": {"meter": "7/8", "grouping": [3, 4, 3, 4],
                                                             "cycle": 14}}), "jazz_contemporary"))


def test_grouping_cued():
    ok(run("groove.grouping_cued", odd_layers(), "jazz_contemporary"))
    bad(run("groove.grouping_cued", odd_layers(meter={"*": "7/8 3+2+2"}), "jazz_contemporary"))


def test_cycle_alignment():
    ok(run("groove.cycle_alignment", odd_layers(meter={"*": {"meter": "7/8", "grouping": [2, 2, 3],
                                                             "layers": [7, 4], "realign": 28}}), "jazz_contemporary"))
    bad(run("groove.cycle_alignment", odd_layers(meter={"*": {"meter": "7/8", "grouping": [2, 2, 3],
                                                              "layers": [7, 4], "realign": 21}}), "jazz_contemporary"))
    bad(run("groove.cycle_alignment", odd_layers(meter={"*": {"meter": "7/8", "layers": [7, 5]}}),
            "jazz_contemporary"))
    ok(run("groove.cycle_alignment", odd_layers(meter={"*": {"meter": "7/8", "layers": [7, 5], "incomplete": 28}}),
           "jazz_contemporary"))


# ---------------------------------------------------------------- harmony

def test_cycle_fit():
    ok(run("harmony.cycle_fit", odd_layers(), "jazz_contemporary"))       # 112 16ths = 56 pulses = 8 cycles
    L = odd_layers()
    L["harmony"]["charts"]["A"] = "Dm7:56 Dm7:48"
    bad(run("harmony.cycle_fit", L, "jazz_contemporary"))


def test_modal_clean():
    L = odd_layers()
    L["harmony"]["marks"]["sections"]["A"]["modal"] = True
    ok(run("harmony.modal_clean", L, "jazz_contemporary"))
    L["harmony"]["charts"]["A"] = "Dm7:56 A7:56"
    bad(run("harmony.modal_clean", L, "jazz_contemporary"))


# ---------------------------------------------------------------- melody

def test_matches_form():
    ok(run("melody.matches_form", layers(melody={"head": ["head"]})))
    L = layers(melody={"head": ["head"]})
    L["harmony"]["marks"]["chorus_form"]["bars"] = 8
    bad(run("melody.matches_form", L))
    ok(run("melody.matches_form", odd_layers(melody={"head": ["theme"]}), "jazz_contemporary", mode="cycle"))
    bad(run("melody.matches_form", odd_layers(melody={"head": ["theme"], "pickup": {"theme": 2}}),
            "jazz_contemporary", mode="cycle"))


def test_tessitura():
    ok(run("melody.tessitura", layers()))                         # A3-E4 inside the tenor's F3-C5
    P = combo()
    P["patterns"]["head"]["lead"] = bars(lambda b: f"{b * 16}:E5:16", 4)
    bad(run("melody.tessitura", layers(P)))
    ok(run("melody.tessitura", layers(), scope="solos", share=0.75))
    ok(run("melody.tessitura", bb_layers(), "jazz_bigband", scope="winds"))
    P = bigband()
    P["patterns"]["ens"]["tpt1"] = bars(lambda b: f"{b * 16}:G5:8 {b * 16 + 8}:A5:8", 4)
    bad(run("melody.tessitura", bb_layers(P), "jazz_bigband", scope="winds"))


# ---------------------------------------------------------------- palette

def test_cast():
    ok(run("palette.cast", layers(palette={"chordal": "piano"}), chordal=["piano", "guitar", "vibraphone", "none"]))
    bad(run("palette.cast", layers(), chordal=["piano", "guitar", "vibraphone", "none"]))   # chordal undeclared
    P = combo()
    P["tracks"]["vibes"] = {"inst": {"type": "vibraphone"}, "role": "keys"}
    bad(run("palette.cast", layers(P, palette={"function": {"piano": "comp", "vibes": "comp"}})))  # two compers
    bad(run("palette.cast", layers(P, palette={"chordal": "piano"}), chordal=["piano"]))  # the second is not a line
    ok(run("palette.cast", layers(P, palette={"function": {"piano": "comp", "vibes": "line"}})))
    P = combo()
    del P["tracks"]["bass"]
    for p in P["patterns"].values():
        p.pop("bass", None)
    bad(run("palette.cast", layers(P)))
    L = layers(P)
    L["brief"]["deviation"] = "a bassless trio"
    ok(run("palette.cast", L))
    P = combo()
    P["tracks"]["keys2"] = {"inst": {"type": "ep"}, "role": "keys"}
    L = layers(P, palette={"function": {"piano": "comp", "keys2": "line"}})
    L["brief"]["strand"] = "acoustic"
    bad(run("palette.cast", L, forbid=["ep", "pad", "sub", "ebass"]))


def test_section_spread():
    ok(run("palette.section_spread", bb_layers(), "jazz_bigband"))
    P = bigband()
    P["tracks"]["alto2"]["inst"] = {"type": "sax", "voice": "alto"}
    bad(run("palette.section_spread", bb_layers(P), "jazz_bigband"))
    P = bigband()
    P["tracks"]["alto2"]["push_ms"] = 4
    bad(run("palette.section_spread", bb_layers(P), "jazz_bigband"))


# ---------------------------------------------------------------- parts

def test_bass_style():
    ok(run("parts.bass_style", layers()))
    P = combo()
    P["patterns"]["time"]["bass"] = bars(lambda b: f"{b * 16}:C2:8", 8)
    bad(run("parts.bass_style", layers(P)))


def test_bass_style_two_feel():
    P = combo()
    P["patterns"]["time"]["bass"] = bars(lambda b: f"{b * 16}:C2:8 {b * 16 + 8}:G2:8", 8)
    two = {s: {"bass_feel": "two"} for s in ("head1", "solo", "head2")}
    ok(run("parts.bass_style", layers(P, form=two)))


def test_bass_walking_float_positions(monkeypatch):
    """Carried from the 028 ledger: pos16 is a float (575.9999 is on the beat), and beats with no chord timeline
    are not scored as 0 % chord tones."""
    P = combo()
    P["patterns"]["time"]["bass"] = bars(lambda b: " ".join(f"{b * 16 + q - 1e-5}:{n}:4" if b else f"{q}:{n}:4"
                                                            for q, n in zip((0, 4, 8, 12), ("C2", "D2", "E2", "G2"))), 8)
    r = ok(run("bass.walking", layers(P)))
    assert all(v["quarters"] == 1.0 for v in r["value"].values()), r
    monkeypatch.setattr(Ctx, "chord_timeline", lambda self: [])
    r = ok(run("bass.walking", layers(P)))
    assert all(v["chord_tones_1_3"] is None for v in r["value"].values()), r
    P["patterns"]["time"]["bass"] = bars(lambda b: ("0:C2:8 " if not b else "") + f"{b * 16 + 8 - 1e-5}:G2:8 "
                                                             f"{b * 16 + 16 - 1e-5}:C2:8", 8)
    two = {s: {"bass_feel": "two"} for s in ("head1", "solo", "head2")}
    ok(run("bass.walking", layers(P, form=two)))                 # 7.99999 is beat 3 of a two-feel bar, not a skip


def with_counter(line):
    P = combo()
    P["tracks"]["tbn"] = {"inst": {"type": "brass"}, "role": "brass"}
    P["patterns"]["head"]["tbn"] = line
    return layers(P, parts={"counter": ["tbn"]})


def test_counter_independence():
    ok(run("parts.counter_independence",
           with_counter(bars(lambda b: f"{b * 16 + 2}:G3:8 {b * 16 + 10}:F3:6", 4))))
    bad(run("parts.counter_independence",       # the lead's rhythm, in parallel motion
            with_counter(bars(lambda b: f"{b * 16}:F3:4 {b * 16 + 4}:A3:4 {b * 16 + 8}:Bb3:4 {b * 16 + 12}:C4:4", 4))))


def test_block_voicing():
    P = combo()
    P["tracks"]["alto"] = {"inst": {"type": "sax", "voice": "alto"}, "role": "woodwind"}
    P["patterns"]["head"]["alto"] = bars(lambda b: f"{b * 16}:F3:4 {b * 16 + 4}:A3:4 {b * 16 + 8}:Bb3:4 "
                                                   f"{b * 16 + 12}:C4:4", 4)
    H = {"harmonised": [{"sec": "head1", "tracks": ["lead", "alto"]}]}
    ok(run("parts.block_voicing", layers(P, parts=H)))
    P["patterns"]["head"]["alto"] = bars(lambda b: f"{b * 16}:F4:4 {b * 16 + 4}:A4:4 {b * 16 + 8}:Bb4:4 "
                                                   f"{b * 16 + 12}:C5:4", 4)
    bad(run("parts.block_voicing", layers(P, parts=H)))         # above the melody


def test_concerted_and_lead_on_top():
    ok(run("parts.concerted", bb_layers(), "jazz_bigband"))
    ok(run("parts.lead_on_top", bb_layers(), "jazz_bigband"))
    P = bigband()
    P["patterns"]["ens"]["alto2"] = bars(lambda b: f"{b * 16 + 2}:E4:6 {b * 16 + 10}:F4:6", 4)
    bad(run("parts.concerted", bb_layers(P), "jazz_bigband"))
    P = bigband()
    P["patterns"]["ens"]["alto2"] = bars(lambda b: f"{b * 16}:B4:8 {b * 16 + 8}:C5:8", 4)
    bad(run("parts.lead_on_top", bb_layers(P), "jazz_bigband"))
    P = bigband()
    P["patterns"]["ens"]["alto1"] = bars(lambda b: f"{b * 16}:E5:8 {b * 16 + 8}:F5:8", 4)
    P["patterns"]["ens"]["alto2"] = bars(lambda b: f"{b * 16}:C5:8 {b * 16 + 8}:D5:8", 4)
    bad(run("parts.lead_on_top", bb_layers(P), "jazz_bigband"))  # a sax above the lead trumpet in the shout


def test_horn_rest():
    ok(run("parts.horn_rest", bb_layers(), "jazz_bigband", min_tacet=4))
    bad(run("parts.horn_rest", bb_layers(), "jazz_bigband", min_tacet=10))   # the altos are tacet 8 bars
    bad(run("parts.horn_rest", bb_layers(), "jazz_bigband", max_bars=3, min_tacet=0))


def test_background_density():
    ok(run("parts.background_density", bb_layers(), "jazz_bigband"))
    P = bigband()
    P["patterns"]["bgs"]["alto1"] = bars(lambda b: f"{b * 16}:E4:2 {b * 16 + 4}:E4:2", 8)
    bad(run("parts.background_density", bb_layers(P), "jazz_bigband"))


def doubled(line):
    P = odd()
    P["tracks"]["gtr"] = {"inst": {"type": "archtop"}, "role": "guitar"}
    P["patterns"]["ost"]["gtr"] = line
    return odd_layers(P, parts={"doubles": {"gtr": "bass"}})


def test_doubling_exact():
    ok(run("parts.doubling_exact", doubled(" ".join(f"{b * 14}:D3:4 {b * 14 + 4}:D3:4 {b * 14 + 8}:A3:6"
                                                    for b in range(8))), "jazz_contemporary"))
    bad(run("parts.doubling_exact", doubled(" ".join(f"{b * 14}:D3:4 {b * 14 + 6}:E3:4" for b in range(8))),
            "jazz_contemporary"))


def test_low_register_clear():
    ok(run("parts.low_register_clear", odd_layers(), "jazz_contemporary"))
    P = odd()
    P["tracks"]["lh"] = {"inst": {"type": "jazzpiano"}, "role": "keys"}
    P["patterns"]["ost"]["lh"] = " ".join(f"{b * 14}:F2:4" for b in range(8))
    bad(run("parts.low_register_clear", odd_layers(P), "jazz_contemporary"))
    ok(run("parts.low_register_clear", doubled(" ".join(f"{b * 14}:D2:4" for b in range(8))), "jazz_contemporary"))


# ---------------------------------------------------------------- performance

def test_swing_recipe():
    ok(run("performance.swing_recipe", layers()))                 # 0.65 - 25/500 = 0.60
    P = combo()
    P["tracks"]["lead"]["swing8"] = 0.66
    bad(run("performance.swing_recipe", layers(P)))
    straight = {s: {"feel": "straight"} for s in ("head1", "solo", "head2")}
    P = combo()
    P["tracks"]["lead"]["swing8"] = 0.53
    ok(run("performance.swing_recipe", layers(P, form=straight), straight_max=0.54))
    P["tracks"]["lead"]["swing8"] = 0.58
    bad(run("performance.swing_recipe", layers(P, form=straight), straight_max=0.54))


def test_solo_density():
    ok(run("performance.solo_density", layers()))                 # eighths at 120 bpm: 4 notes/s
    P = combo()
    P["patterns"]["solo"]["lead"] = bars(lambda b: " ".join(f"{b * 16 + i}:C4:1" for i in range(16)), 8)
    bad(run("performance.solo_density", layers(P)))               # 8 notes/s


def test_section_together_and_figure_lock():
    ok(run("performance.section_together", bb_layers(), "jazz_bigband"))     # 4/14 and 5/15 ms: 10 ms spread
    P = bigband()
    P["tracks"]["alto2"]["push_ms"] = 40
    bad(run("performance.section_together", bb_layers(P), "jazz_bigband"))
    P = bigband()
    for t in ("alto1", "alto2"):
        P["tracks"][t].update(push_ms=4, humanize_ms=0)
    bad(run("performance.section_together", bb_layers(P), "jazz_bigband"))   # sample-identical timing
    ok(run("performance.figure_lock", bb_layers(), "jazz_bigband", placement_ms=[0, 12]))
    P = bigband()
    P["tracks"]["tpt2"]["push_ms"] = 35
    bad(run("performance.figure_lock", bb_layers(P), "jazz_bigband"))       # the trumpets lay back 20 ms


def test_section_dynamics():
    P = bigband()
    P["patterns"]["intro"]["alto1"] = bars(lambda b: f"{b * 16}:E4:8:0.4 {b * 16 + 8}:A4:8:0.4", 4)
    P["patterns"]["intro"]["alto2"] = bars(lambda b: f"{b * 16}:C4:8:0.4 {b * 16 + 8}:F4:8:0.4", 4)
    ok(run("performance.section_dynamics", bb_layers(P), "jazz_bigband"))
    bad(run("performance.section_dynamics", bb_layers(), "jazz_bigband"))   # all at 0.85


# ---------------------------------------------------------------- mix

def test_bus_dynamics():
    ok(run("mix.bus_dynamics", layers()))
    P = combo()
    P["tracks"]["bass"]["fx"] = [{"type": "duck", "source": "kick"}]
    bad(run("mix.bus_dynamics", layers(P)))
    P = combo()
    P["buses"] = {"drums": {"fx": [{"type": "comp", "ratio": 4}]}}
    for t in ("ride", "hat", "kick", "snare"):
        P["tracks"][t]["bus"] = "drums"
    bad(run("mix.bus_dynamics", layers(P)))
    L = layers(P)
    L["brief"]["strand"] = "groove"
    ok(run("mix.bus_dynamics", L, strands={"groove": {"max_ratio": 4, "drum_bus_ok": True}}))


def test_timing_untouched():
    ok(run("mix.timing_untouched", layers()))
    L = layers()
    L.setdefault("mix", {}).setdefault("tracks", {}).setdefault("lead", {})["push_ms"] = 10
    bad(run("mix.timing_untouched", L))


def test_section_balance_needs_render():
    assert "skip" in run("mix.section_balance", bb_layers(), "jazz_bigband")


def test_genre_configs_resolve():
    for g in GENRES + ["jazz_swing_combo"]:
        wf = W.load(g)
        for u in W.units(wf):
            for cid in CF.ids_for(u["steps"], g):
                eff = CF.effective(cid, u["steps"][-1], g) if hasattr(CF, "effective") else None
                assert eff is None or isinstance(eff, dict), (g, cid)


# ---------------------------------------------------------------- integration: doc rules the engine now enforces

def with_brief(L, **kw):
    L.setdefault("brief", {}).update(kw)
    return L


def test_brief_ensemble():
    cons = {"tempo_class": ["ballad", "medium", "up"], "tune": ["original", "given"]}
    L = with_brief(layers(), ensemble=["tenor sax (line)", "piano", "bass", "drums"],
                   constraints=["tempo_class: medium", "tune: original"])
    r = ok(run("brief.ensemble", L, players=[3, 5], one_bass=True, one_drummer=True, lines_marked=True,
               constraints=cons))
    assert r["value"]["players"] == 4
    bad(run("brief.ensemble", L, players=[5, 9]))
    bad(run("brief.ensemble", with_brief(layers(), ensemble=["tenor sax", "2 basses", "drums"]), one_bass=True))
    bad(run("brief.ensemble", with_brief(layers(), ensemble=["tenor sax", "piano", "bass", "drums"]),
            lines_marked=True))
    bad(run("brief.ensemble", with_brief(copy.deepcopy(L), constraints=["tempo_class: frantic"]), constraints=cons))
    bb = with_brief(layers(), ensemble={"sax": 5, "trumpet": 4, "trombone": 4, "rhythm": ["piano", "bass", "drums"]})
    r = ok(run("brief.ensemble", bb, "jazz_bigband", players=[10, 18], sections=["sax", "trumpet", "trombone", "rhythm"]))
    assert r["value"]["players"] == 16
    bb["brief"]["ensemble"].pop("trombone")
    bad(run("brief.ensemble", bb, "jazz_bigband", players=[10, 18], sections=["sax", "trumpet", "trombone", "rhythm"]))
    L = with_brief(layers(), ensemble=["trumpet (line)", "baritone sax (line)", "bass", "drums"])
    L["palette"]["marks"]["chordal"] = "none"
    ok(run("brief.ensemble", L, chordal=["piano", "guitar", "vibraphone", "none"]))
    L["palette"]["marks"]["chordal"] = "organ"
    bad(run("brief.ensemble", L, chordal=["piano", "guitar", "vibraphone", "none"]))
    assert "skip" in run("brief.ensemble", layers())


def pianoless(chart="Cmaj7:32 Dm7:16 G7:16", tones=None):
    """The combo with no piano: the chords come from a chart the form names. tones: four notes every pitched line
    plays per bar instead of its own."""
    P = combo()
    if tones:
        def line(octave, n):
            return bars(lambda b: " ".join(f"{b * 16 + 4 * i}:{t}{octave}:4" for i, t in enumerate(tones)), n)
        P["patterns"]["head"]["lead"] = line(4, 4)
        P["patterns"]["solo"]["lead"] = line(4, 8)
        P["patterns"]["time"]["bass"] = line(2, 8)
    del P["tracks"]["piano"]
    P["patterns"]["time"].pop("piano")
    L = layers(P, form={s: {"chart": "A"} for s in ("head1", "solo", "head2")})
    L["harmony"]["charts"] = {"A": chart}
    L["palette"]["marks"]["chordal"] = "none"
    L["palette"]["marks"]["function"] = {}
    return L


def test_tension_limit():
    ok(run("harmony.tension_limit", pianoless()))
    bad(run("harmony.tension_limit", pianoless("C13:32 Dm7:16 G7:16")))
    L = layers()
    assert "skip" in run("harmony.tension_limit", L)          # chordal not declared yet
    L["palette"]["marks"]["chordal"] = "piano"
    assert "na" in run("harmony.tension_limit", L)


def test_head_statements():
    ok(run("form.head_statements", layers()))                  # head1 at the top, head2 at the end
    L = layers()
    L["harmony"]["marks"]["chorus_form"]["bars"] = 8          # head1 no longer a complete head
    bad(run("form.head_statements", L))
    P = combo()
    P["arrangement"] = [{"name": "head1", "bars": 4, "play": ["head", "time"]},
                        {"name": "solo", "bars": 8, "play": ["solo", "time"]},
                        {"name": "solo2", "bars": 8, "play": ["solo", "time"]}]
    bad(run("form.head_statements", layers(P)))                # no head at the end


def test_section_chairs():
    L = bb_layers()
    bad(run("palette.section_chairs", L, "jazz_bigband", sections=["sax", "trumpet"]))    # 2 chairs each
    ok(run("palette.section_chairs", L, "jazz_bigband", sections=["sax", "trumpet"], min_chairs=2))
    P = bigband()
    P["patterns"]["ens"]["alto1"] += " 0:C4:8 0:E4:8 16:C4:8 16:E4:8"
    bad(run("palette.section_chairs", bb_layers(P), "jazz_bigband", sections=["sax"], min_chairs=2))


def test_chart_fidelity_by_chordal():
    L = layers()
    L["palette"]["marks"]["chordal"] = "piano"
    a = run("parts.chart_fidelity_by_chordal", L)
    b = run("parts.chart_fidelity", L)
    assert a.get("value") == b.get("value") and a.get("fail") == b.get("fail")
    r = bad(run("parts.chart_fidelity_by_chordal", pianoless()))   # the combo's lines play A and Bb over Cmaj7
    assert r["note"].startswith("chordal none")
    ok(run("parts.chart_fidelity_by_chordal", pianoless("Cmaj7:64", ["C", "E", "G", "B"])))
    bad(run("parts.chart_fidelity_by_chordal", pianoless("Cmaj7:64", ["C", "G", "B", "C"])))   # no third


def test_bass_chart_by_chordal():
    L = layers()
    L["palette"]["marks"]["chordal"] = "piano"
    r = run("bass.chart_by_chordal", L)
    assert "skip" not in r and r["value"]["beats_1_3"] is not None, r
    ok(run("bass.chart_by_chordal", L, share=0.0, beat13_share=0.5))
    P = combo()
    P["patterns"]["time"]["bass"] = bars(lambda b: f"{b * 16}:F#2:4 {b * 16 + 4}:D2:4 {b * 16 + 8}:F#2:4 "
                                                   f"{b * 16 + 12}:G2:4", 8)
    L = layers(P)
    L["palette"]["marks"]["chordal"] = "piano"
    r = bad(run("bass.chart_by_chordal", L, share=0.0))
    assert r["value"]["beats_1_3"] < 0.85


def arts(marks):
    """The combo with articulations on the head's last note of each bar ({bar: art})."""
    P = combo()
    P["patterns"]["head"]["lead"] = bars(
        lambda b: f"{b * 16}:A3:4 {b * 16 + 4}:C4:4 {b * 16 + 8}:D4:4 {b * 16 + 12}:E4:2"
                  + (f"/{marks[b]}" if b in marks else ""), 4)
    return P


def test_ornament_kinds():
    p = {"rest16": 2}
    ok(run("performance.ornament_kinds", layers(arts({0: "fall"})), **p, fall_phrase_max=0.25))
    r = bad(run("performance.ornament_kinds", layers(arts({0: "fall", 1: "fall", 2: "fall"})), **p,
                fall_phrase_max=0.25))
    assert r["value"]["fall_end_share"] > 0.25
    bad(run("performance.ornament_kinds", layers(arts({0: "growl"})), **p, forbidden=["growl"]))
    bad(run("performance.ornament_kinds", layers(arts({0: "doit"})), **p, allowed=["scoop", "fall"]))
    ok(run("performance.ornament_kinds", layers(arts({0: "scoop"})), **p, allowed=["scoop", "fall"]))
    rough = arts({0: "growl", 1: "growl", 2: "honk"})
    bad(run("performance.ornament_kinds", layers(rough), **p, rough_phrases_max=2))
    ok(run("performance.ornament_kinds", layers(rough, form={"head1": {"crowd": True}, "head2": {"crowd": True}}),
           **p, rough_phrases_max=2))


def test_return_count():
    P = combo()
    P["mix"] = {"returns": {"room": {"hpf": 200}, "plate": {"hpf": 200}, "slap": {"hpf": 200}, "hall": {"hpf": 200}}}
    bad(run("mix.return_count", layers(P), max_returns=3))
    P["mix"]["returns"].pop("hall")
    ok(run("mix.return_count", layers(P), max_returns=3))


def test_render_checks_need_a_render():
    for cid in ("mix.solo_backgrounds", "clarity.kick_under_bass", "spectrum.strand_target_dev"):
        r = run(cid, bb_layers(), "jazz_bigband")
        assert "skip" in r or "no render" in (r.get("note") or ""), (cid, r)


def test_release_strand_map():
    from checks import genre_jazz as GJ
    m = {"release_strand": {"_": "cool", "classic": "cool_classic"}}
    assert GJ.release_strand(Ctx(None, layers=layers(), genre="jazz_cool"), m) == "cool"
    L = with_brief(layers(), strand="classic")
    assert GJ.release_strand(Ctx(None, layers=L, genre="jazz_cool"), m) == "cool_classic"
    rc = GJ._ReleaseCtx(Ctx(None, layers=L, genre="jazz_cool"), "cool_classic")
    assert rc.layer("master")["release"]["strand"] == "cool_classic"
    L["master"] = {"release": {"strand": "cool"}}
    assert GJ._ReleaseCtx(Ctx(None, layers=L, genre="jazz_cool"), "cool_classic").layer("master")["release"][
        "strand"] == "cool"                                     # the layer's own choice is kept


def test_locked_settings():
    cool = {"release_strand": {"_": "cool", "classic": "cool_classic"}, "locked": {"dynamics": "keep"},
            "no_boost_above_hz": 6300}
    L = layers()
    L["master"] = {"release": {"genre": "jazz", "strand": "cool"}}
    r = ok(run("master.locked_settings", L, **cool))
    assert r["value"]["dynamics"] == "keep" and "no master report" in (r.get("note") or "")
    L["master"]["release"]["dynamics"] = "glue"
    L["master"].setdefault("marks", {})["overrides"] = {"dynamics": "the brief asks for more weight"}
    bad(run("master.locked_settings", L, **cool))              # an override does not open a locked setting
    L = layers()
    bad(run("master.locked_settings", L, **cool))              # no release strand: the jazz default would master it
    L = with_brief(layers(), strand="classic")
    L["master"] = {"release": {"strand": "cool"}}
    bad(run("master.locked_settings", L, **cool))              # classic takes cool_classic
    combo_p = {"release_strand": {"_": None, "xmas": "xmas", "classic": "classic"}, "locked": {"dynamics": "keep"},
               "lufs_range": [-18, -12]}
    ok(run("master.locked_settings", layers(), "jazz_swing_combo", **combo_p))
    ok(run("master.locked_settings", with_brief(layers(), strand="xmas"), "jazz_swing_combo", **combo_p))
    L = layers()
    L["master"] = {"release": {"lufs": -9}}
    bad(run("master.locked_settings", L, "jazz_swing_combo", **combo_p))


def test_genre_locks():
    import json
    import shutil
    import tempfile
    tmp = tempfile.mkdtemp(prefix="checks-jazz-locks-")
    try:
        L = layers()
        snap = os.path.join(tmp, ".v2", "snap", "project")
        os.makedirs(snap)
        LY.write_layers(snap, L)
        json.dump({"blocks": []}, open(os.path.join(tmp, ".v2", "snap", "ledger.json"), "w"))

        def go(L2, locks=("head",)):
            return RG.get("holistic.genre_locks").fn(Ctx(tmp, layers=L2, genre="jazz_cool"), "holistic",
                                                     {"locks": list(locks)})
        ok(go(copy.deepcopy(L)))
        L2 = copy.deepcopy(L)
        pat = L2["melody"]["patterns"]["head"]
        pat["lead"] = pat["lead"].replace("0:A3:4", "0:G3:4", 1)
        bad(go(L2))
        L2["melody"].setdefault("marks", {})["changes"] = [{"item": "x", "what": "head pickup", "lock": "head"}]
        ok(go(L2))
        assert go(copy.deepcopy(L), ("ostinato", "meter", "head_parts"))["fail"] is False
        r = RG.get("holistic.genre_locks").fn(Ctx(None, layers=L, genre="jazz_cool"), "holistic", {"locks": ["head"]})
        assert r["fail"] and "snapshot" in r["note"]
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def test_contemporary_strands_and_brief_keys():
    eff = CF.effective("mix.low_end_mono", "mix", "jazz_contemporary", "groove")
    assert eff["params"]["below_hz"] == 100
    assert CF.effective("mix.low_end_mono", "mix", "jazz_contemporary", None)["params"]["below_hz"] == 80
    assert CF.effective("clarity.low_end_owner", "palette", "jazz_contemporary", "groove")["params"]["sub_hz"] == 150
    assert CF.effective("clarity.low_end_owner", "palette", "jazz_contemporary", "acoustic")["params"]["sub_hz"] == 100
    assert CF.effective("master.locked_settings", "master", "jazz_contemporary", "groove")["params"]["locked"] == {}
    assert set(W.brief_keys(W.load("jazz_contemporary"))) == {"feel", "meter_idea"}
    req = CF.effective("brief.fields", "brief", "jazz_contemporary")["params"]["required"]
    assert "feel" in req and "meter_idea" in req


def test_eqmaps_cool_and_contemporary():
    """The jazz_cool and jazz_contemporary EQ maps inherit jazz and add their own rows (reached through `eq: auto`
    with mix.genre; the clarity checks read the jazz map, docs/agents/known-limits.md)."""
    import clarity as CL
    import mixbus
    cool, _ = CL.load_eqmap("jazz_cool")
    assert {"lead", "horn", "bass", "kick", "cymbals"} <= set(cool["roles"])
    assert not any("keys" in alt for alt in cool["core"])              # a pianoless group fills the core
    con, _ = CL.load_eqmap("jazz_contemporary")
    assert {"ep", "pad", "perc", "lead"} <= set(con["roles"]) and con["roles"]["kick"]["own"][0] == [50, 80]
    assert con["roles"]["ep"] != con["roles"]["keys"]                  # ep has its own row, not the keys alias
    assert mixbus.role_eq("jazz_cool", "horn") and mixbus.role_eq("jazz_contemporary", "ep")


def test_chart_fidelity_push_and_strolling_bass():
    """A note on the last eighth tied into the next chord is a push, judged against that chord (pilot 028: the
    piano's E into C9); bars where only the bass plays are judged for strays, not for missing thirds."""
    L = pianoless("Cmaj7:16 C#dim7:16 Dm7:16 G7:16")
    roots = " ".join(f"{b * 64}:C2:16 {b * 64 + 16}:C#2:16 {b * 64 + 32}:D2:16 {b * 64 + 48}:G2:16" for b in range(2))
    line = "0:E4:4 4:G4:4 8:B4:4 12:C5:2 14:G4:4 20:Bb4:4 24:C#4:4 28:E4:4 32:F4:4 36:A4:4 40:C5:4 44:D5:4 " \
           "48:F4:4 52:B4:4 56:D5:4 60:G4:4"

    def with_guitar(g):
        P = copy.deepcopy(L)
        P["palette"]["tracks"]["gtr"] = {"inst": {"type": "jazzguitar"}, "role": "guitar"}
        for pt in P["parts"]["patterns"].values():
            if "bass" in pt:
                pt["bass"] = roots
                if g:
                    pt["gtr"] = g + " " + " ".join(f"{int(x.split(':')[0]) + 64}:{x.split(':', 1)[1]}" for x in g.split())
        return P
    ok(run("parts.chart_fidelity", with_guitar(line)))          # the G tied from Cmaj7 into C#dim7 is not a stray
    r = run("parts.chart_fidelity", with_guitar(line.replace("14:G4:4", "14:Ab4:2")), share=1.0)
    assert any("Cmaj7" in i and "undeclared" in i for i in r.get("items") or []), r   # no tie: a stray
    ok(run("parts.chart_fidelity", with_guitar(None), share=1.0))                     # the bass alone


def test_ornament_density_counts_written_graces():
    """A grace written as a 32nd into a note a step away counts as an ornament (pilot 028: the sampled guitar has no
    `g` articulation, so its slides are written out)."""
    P = combo()
    plain = bars(lambda b: f"{b * 16}:C4:4 {b * 16 + 4}:E4:4 {b * 16 + 8}:G4:4 {b * 16 + 12}:E4:4", 4)
    P["patterns"]["head"]["lead"] = plain
    a = run("performance.ornament_density", layers(P))
    P["patterns"]["head"]["lead"] = plain.replace("0:C4:4", "0:B3:0.5 0.5:C4:3.5", 1)
    b = run("performance.ornament_density", layers(P))
    assert b["value"]["density"] > a["value"]["density"], (a, b)
