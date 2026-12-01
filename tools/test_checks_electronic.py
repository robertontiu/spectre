"""Tests for the checks of engine/checks/genre_electronic.py (techno, trance, psytrance, dubstep), each on a synthetic
layer set or a synthetic signal (no session render).

    python3 -m pytest tools/test_checks_electronic.py -q
"""
import copy
import os
import sys

import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "engine"))
sys.path.append(os.path.join(ROOT, "tools"))

import checks as CK  # noqa: E402,F401  (imports the genre modules)
from checks import config as CF  # noqa: E402
from checks import registry as RG  # noqa: E402
from checks import genre_electronic as EL  # noqa: E402
from checks.ctx import Ctx  # noqa: E402
from v2 import layers as LY  # noqa: E402
from v2 import workflow as W  # noqa: E402

GENRES = ["techno", "trance", "psytrance", "dubstep"]
SR = EL.SR
FOUR = "x...x...x...x..."


def module_ids():
    src = open(os.path.join(ROOT, "engine", "checks", "genre_electronic.py")).read()
    import re
    return re.findall(r'^@check\("([^"]+)"', src, re.M)


# ---------------------------------------------------------------------------------------------- fixtures
def club(bars_by_section=None, bpm=140, bass_on_kick=False, kick_gap_bars=()):
    """A four-on-the-floor track: kick, an offbeat bass, hats, a lead hook. Sections are named by type."""
    secs = bars_by_section or [("intro", 16), ("breakdown", 16), ("build", 8), ("drop", 32), ("outro", 16)]
    bass = " ".join(f"{q}:A1:2" for q in ((0, 4, 8, 12) if bass_on_kick else (2, 6, 10, 14)))
    pats = {
        "beat": {"bars": 1, "kick": FOUR, "hats": "..x...x...x...x."},
        "low": {"bars": 1, "bass": bass},
        "hook": {"bars": 2, "lead": "0:A4:2 4:C5:2 8:E5:2 16:A4:4"},
        "hat_only": {"bars": 1, "hats": "..x...x...x...x."},
        "pad": {"bars": 1, "pad": "0:A3:16"},
        # 7 bars of kick, then one kick on the last bar's downbeat: a 3-beat gap before the drop
        "build_beat": {"bars": 8, "kick": FOUR * 7 + "x" + "." * 15},
    }
    arr = []
    for name, bars in secs:
        play = {"intro": ["beat"], "outro": ["beat"], "breakdown": ["pad"], "build": ["build_beat", "hat_only", "pad"],
                "drop": ["beat", "low", "hook"], "main": ["beat", "low", "hook"]}[name.rstrip("0123456789")]
        arr.append({"name": name, "bars": bars, "play": play})
    return {
        "title": "club test", "bpm": bpm, "seed": 1, "key": "A minor",
        "tracks": {"kick": {"inst": {"type": "kick909"}, "role": "kick"},
                   "hats": {"inst": {"type": "hat909"}, "role": "hats"},
                   "bass": {"inst": {"type": "trancebass"}, "role": "bass"},
                   "lead": {"inst": {"type": "polysynth"}, "role": "lead"},
                   "pad": {"inst": {"type": "pad"}, "role": "pad"}},
        "patterns": pats, "arrangement": arr,
    }


def layers(P, genre="techno"):
    wf = W.load(genre)
    return LY.split(copy.deepcopy(P), bass=wf.get("bass", "parts"), skip=["detail"],
                    tempo_layer=W.tempo_layer(wf))[0]


def ctx_of(P, genre="techno", brief=None, edit=None):
    L = layers(P, genre)
    if brief:
        L["brief"].update(brief)
    if edit:
        edit(L)
    return Ctx(None, layers=L, genre=genre)


def run(cid, c, **over):
    p = dict(CF.base()["checks"][cid]["params"], **over)
    return RG.get(cid).fn(c, "x", p)


def failed(r):
    return bool(r.get("fail"))


# ---------------------------------------------------------------------------------------------- registry and config
def test_registered_and_configured():
    ids = module_ids()
    assert len(ids) == len(set(ids)) and set(ids) <= set(RG.ids())
    for cid in ids:
        c = CF.base()["checks"][cid]
        assert c["severity"] == "off" and c["source"] and c["rules"] and c["what"], cid
    on = set()
    for g in GENRES:
        wf = W.load(g)
        for u in W.units(wf):
            for cid in CF.ids_for(u["steps"], g):
                assert RG.get(cid) is not None, (g, cid)
                on.add(cid)
        assert CF.genre_config(g)["engine_genre"] == g
    missing = set(ids) - on
    assert not missing, f"checks no genre runs: {sorted(missing)}"


def test_strand_overrides():
    P = club()
    c = ctx_of(P, brief={"strand": "hard", "strand_detail": "hard_groove"})
    q = EL.ov(c, {"a": 1, "by_strand": {"hard": {"a": 2}}, "by_detail": {"hard_groove": {"b": 3}}})
    assert q == {"a": 2, "b": 3}


# ---------------------------------------------------------------------------------------------- groove
def test_tempo_constant():
    P = club()
    assert not failed(run("groove.tempo_constant", ctx_of(P)))
    P["arrangement"][3]["bpm"] = 150
    assert failed(run("groove.tempo_constant", ctx_of(P)))


def test_four_on_floor():
    P = club()
    assert not failed(run("groove.four_on_floor", ctx_of(P)))
    P["patterns"]["beat"]["kick"] = "x.......x......."
    assert failed(run("groove.four_on_floor", ctx_of(P)))


def test_kick_slot_clear():
    assert not failed(run("groove.kick_slot_clear", ctx_of(club())))
    assert failed(run("groove.kick_slot_clear", ctx_of(club(bass_on_kick=True))))


def test_bass_roll_accent():
    P = club()
    P["patterns"]["low"]["bass"] = " ".join(f"{b + i}:A1:1{':0.64' if i == 1 else ':0.8'}" for b in (0, 4, 8, 12)
                                            for i in (1, 2, 3))
    r = run("groove.bass_roll_accent", ctx_of(P, "psytrance"))
    assert "skip" not in r and not failed(r), r
    P["patterns"]["low"]["bass"] = " ".join(f"{b + i}:A1:1" for b in (0, 4, 8, 12) for i in (1, 2, 3))
    assert failed(run("groove.bass_roll_accent", ctx_of(P, "psytrance")))


def dubstep(snare="........x.......", riff="0:F1:3 4:F1:2 8:G#1:3 12:F1:2", sub="0:F1:3 4:F1:2 8:G#1:3 12:F1:2"):
    return {
        "title": "dub test", "bpm": 140, "seed": 1, "key": "F minor",
        "tracks": {"kick": {"inst": {"type": "kick909"}, "role": "kick"},
                   "snare": {"inst": {"type": "snare909"}, "role": "snare"},
                   "sub": {"inst": {"type": "sub"}, "role": "sub"},
                   "growl": {"inst": {"type": "fmgrowl", "lfo": [{"rate": "1/8", "target": "cutoff"}]},
                             "role": "upper-bass"}},
        "patterns": {"drums": {"bars": 1, "kick": "x.........x.....", "snare": snare},
                     "riff": {"bars": 1, "growl": riff, "sub": sub},
                     "air": {"bars": 1, "kick": "x..............."}},
        "arrangement": [{"name": "intro", "bars": 16, "play": ["air"]}, {"name": "drop1", "bars": 16,
                                                                          "play": ["drums", "riff"]},
                        {"name": "breakdown", "bars": 16, "play": ["air"]},
                        {"name": "drop2", "bars": 16, "play": ["drums", "riff"]}],
    }


def test_halftime_backbeat():
    assert not failed(run("groove.halftime_backbeat", ctx_of(dubstep(), "dubstep")))
    assert failed(run("groove.halftime_backbeat", ctx_of(dubstep(snare="....x.......x..."), "dubstep")))


def test_sub_follows_riff():
    assert not failed(run("bass.sub_follows_riff", ctx_of(dubstep(), "dubstep")))
    assert failed(run("bass.sub_follows_riff", ctx_of(dubstep(sub="2:C1:2 6:C1:2 10:C1:2 14:C1:2"), "dubstep")))


def test_rate_in_palette():
    assert run("bass.rate_in_palette", ctx_of(dubstep(riff="0:F1:3/r=1/8 8:G#1:3"), "dubstep")).get("na") is None
    assert not failed(run("bass.rate_in_palette", ctx_of(dubstep(riff="0:F1:3/r=1/8 8:G#1:3"), "dubstep")))
    assert failed(run("bass.rate_in_palette", ctx_of(dubstep(riff="0:F1:3/r=1/16t 8:G#1:3"), "dubstep")))


def test_riff_gaps():
    assert not failed(run("bass.riff_gaps", ctx_of(dubstep(riff="0:F1:3 8:G#1:3"), "dubstep")))
    assert failed(run("bass.riff_gaps", ctx_of(dubstep(riff="0:F1:16"), "dubstep")))


# ---------------------------------------------------------------------------------------------- brief, palette
def test_sub_root_range():
    def with_key(k):
        return ctx_of(club(), "dubstep", brief={"proposed": {"key": k}})
    assert not failed(run("brief.sub_root_range", with_key("F minor")))   # F1 43.7 Hz
    assert failed(run("brief.sub_root_range", with_key("C minor")))       # C1 32.7, C2 65.4 Hz


def test_mod_synced():
    assert not failed(run("palette.mod_synced", ctx_of(dubstep(), "dubstep")))
    P = dubstep()
    P["tracks"]["growl"]["inst"]["lfo"] = [{"rate": 3.2, "target": "cutoff"}]
    assert failed(run("palette.mod_synced", ctx_of(P, "dubstep")))


def test_motion_declared():
    P = club()
    assert failed(run("palette.motion_declared", ctx_of(P, "trance")))
    P["tracks"]["lead"]["inst"]["drift"] = 0.2
    P["tracks"]["pad"]["inst"]["lfo"] = [{"rate": "1/4", "target": "cutoff"}]
    assert not failed(run("palette.motion_declared", ctx_of(P, "trance")))


def test_sub_sources():
    P = club()
    P["tracks"]["sub"] = {"inst": {"type": "sub"}, "role": "sub"}
    P["tracks"]["sub2"] = {"inst": {"type": "sine"}, "role": "sub"}
    P["patterns"]["low"].update(sub="2:A1:2", sub2="10:A1:2")
    assert failed(run("palette.sub_sources", ctx_of(P), max_sources=1))
    del P["tracks"]["sub2"], P["patterns"]["low"]["sub2"]
    assert not failed(run("palette.sub_sources", ctx_of(P), max_sources=1))
    assert failed(run("palette.sub_sources", ctx_of(P, "psytrance"), max_tracks=0, max_sources=None))


def test_rumble_shape_config():
    P = club()
    P["tracks"]["kick"]["rumble"] = {"lpf": 200, "hpf": 25, "duck_db": 18}
    r = run("palette.rumble_shape", ctx_of(P), measure=False)
    assert not failed(r) and not r.get("soft"), r
    P["tracks"]["kick"]["rumble"] = {"lpf": 2000, "hpf": 25, "duck_db": 18}
    r = run("palette.rumble_shape", ctx_of(P), measure=False)
    assert not failed(r) and r.get("soft")
    P["tracks"]["kick"]["rumble"] = {"lpf": 200, "hpf": 25, "duck_db": 3}
    assert failed(run("palette.rumble_shape", ctx_of(P), measure=False))
    assert run("palette.rumble_shape", ctx_of(club()), measure=False).get("na")


# ---------------------------------------------------------------------------------------------- melody
def test_hook_length():
    P = club()
    assert not failed(run("melody.hook_length", ctx_of(P), motif_bars=[1, 8]))
    P["patterns"]["hook"]["bars"] = 12
    assert failed(run("melody.hook_length", ctx_of(P), motif_bars=[1, 8]))


def test_theme_length():
    P = club()
    P["patterns"]["hook"]["bars"] = 8
    assert not failed(run("melody.theme_length", ctx_of(P, "trance"), bars=[8, 16]))
    P["patterns"]["hook"]["bars"] = 6
    assert failed(run("melody.theme_length", ctx_of(P, "trance"), bars=[8, 16]))


def test_hook_ref():
    def mark(ref):
        def e(L):
            L["melody"]["hook_ref"] = ref
        return e
    assert not failed(run("melody.hook_ref", ctx_of(dubstep(), "dubstep", edit=mark("growl"))))
    assert failed(run("melody.hook_ref", ctx_of(dubstep(), "dubstep", edit=mark("nothing"))))


# ---------------------------------------------------------------------------------------------- form
def test_dj_ends():
    P = club()
    assert not failed(run("form.dj_ends", ctx_of(P), roles=["kick", "hats"]))
    P["arrangement"][0]["play"] = ["beat", "hook"]
    assert failed(run("form.dj_ends", ctx_of(P), roles=["kick", "hats"]))


def test_kick_presence():
    assert not failed(run("form.kick_presence", ctx_of(club())))
    assert failed(run("form.kick_presence", ctx_of(club()), breakdown_max_bars=8))


def test_break_routine():
    c = ctx_of(club(), "trance")
    assert not failed(run("form.break_routine", c, breakdown_bars=[16, 64], build_bars=[8, 16], drop_min_bars=32))
    assert failed(run("form.break_routine", c, breakdown_bars=[32, 64]))
    assert run("form.break_routine", ctx_of(club(), "trance", brief={"constraints": {"strand_detail": "hypnotic"}}),
               exempt_detail=["hypnotic"]).get("na")


def test_radio_shape():
    c = ctx_of(club(), "trance")
    assert run("form.radio_shape", c).get("na")
    c = ctx_of(club([("intro", 24), ("drop", 16), ("breakdown", 16), ("build", 8), ("drop2", 16), ("outro", 8)],
                    bpm=138), "trance", brief={"constraints": {"cut": "radio"}})
    assert not failed(run("form.radio_shape", c)), run("form.radio_shape", c)
    c = ctx_of(club([("intro", 32), ("drop", 16), ("outro", 8)], bpm=138), "trance", brief={"constraints": {"cut": "radio"}})
    assert failed(run("form.radio_shape", c))


def test_drops_and_second_drop():
    c = ctx_of(dubstep(), "dubstep")
    r = run("form.drops", c)
    assert not failed(r) and r.get("soft") is False
    assert failed(run("form.second_drop_differs", c))           # drop 2 repeats drop 1 bar for bar
    P = dubstep()
    P["patterns"]["riff2"] = {"bars": 1, "growl": "0:C2:3 8:D#2:3", "sub": "0:C1:3 8:D#1:3"}
    P["arrangement"][3]["play"] = ["drums", "riff2"]
    assert not failed(run("form.second_drop_differs", ctx_of(P, "dubstep")))
    P["arrangement"][1]["bars"] = 12
    assert failed(run("form.drops", ctx_of(P, "dubstep")))


def test_build_gap():
    r = run("detail.build_gap", ctx_of(club()), beats=[2, 8])
    assert "skip" not in r and not failed(r), r               # the build's last bar keeps only its downbeat kick
    assert failed(run("detail.build_gap", ctx_of(club()), beats=[4, 8]))


def test_full_stops():
    P = club([("intro", 16), ("drop", 16), ("outro", 16)])
    P["patterns"]["gap"] = {"bars": 1}
    P["arrangement"].insert(1, {"name": "stop", "bars": 1, "play": []})
    assert run("events.full_stops", ctx_of(P), max=3)["value"] >= 1
    assert failed(run("events.full_stops", ctx_of(P), max=0))
    assert not failed(run("events.full_stops", ctx_of(club([("intro", 16), ("drop", 16)])), max=0))


def test_long_loop_motion_na():
    assert run("detail.long_loop_motion", ctx_of(dubstep(), "dubstep")).get("na")


def test_sidechain_present():
    P = club()
    assert failed(run("mix.sidechain_present", ctx_of(P, "trance"), roles=["bass", "pad"]))
    for t in ("bass", "pad"):
        P["tracks"][t]["sidechain"] = {"source": "kick", "depth": 0.6}
    assert not failed(run("mix.sidechain_present", ctx_of(P, "trance"), roles=["bass", "pad"]))


def test_sub_duck():
    P = dubstep()
    assert failed(run("mix.sub_duck", ctx_of(P, "dubstep")))      # the sub sounds through kick hits
    P["tracks"]["sub"]["sidechain"] = {"source": "kick", "depth": 0.6, "release_ms": 140}
    P["patterns"]["riff"]["sub"] = "1:F1:2 5:F1:2 11:G#1:1 13:F1:2"  # off the snare
    r = run("mix.sub_duck", ctx_of(P, "dubstep"))
    assert not any("kick" in i for i in r.get("items") or []), r


# ---------------------------------------------------------------------------------------------- signal analysis
def sine(f, dur=0.5, amp=0.5):
    t = np.arange(int(dur * SR)) / SR
    return amp * np.sin(2 * np.pi * f * t)


def test_fundamental_and_fall_time():
    t = np.arange(int(0.4 * SR)) / SR
    kick = np.sin(2 * np.pi * 52 * t) * np.exp(-t / 0.03)
    assert abs(EL.fundamental(kick) - 52) < 1.5
    ft = EL.fall_time(kick)
    assert ft is not None and 0.05 < ft < 0.12                 # 20 dB at tau 30 ms: about 69 ms
    assert EL.fall_time(sine(52, 0.4)) is None


def test_band_peak_and_harmonics():
    t = np.arange(int(0.3 * SR)) / SR
    snare = np.sin(2 * np.pi * 200 * t) * np.exp(-t / 0.08)
    assert 180 <= EL.band_peak_hz(snare, 180, 250) <= 250
    pure = sine(45, 1.0)
    hp = EL.harmonic_profile(pure, 45)
    assert max(hp.values()) < -40
    dirty = pure + 0.1 * sine(45 * 5, 1.0)
    assert EL.harmonic_profile(dirty, 45)[5] > -25


def test_centroid_travel():
    t = np.arange(int(0.43 * SR)) / SR
    static = np.sign(np.sin(2 * np.pi * 55 * t)) * 0.3
    assert EL.centroid_travel(static) < 0.1
    from scipy import signal
    sweep = np.concatenate([signal.sosfilt(signal.butter(2, fc, fs=SR, output="sos"), static[i:i + 882])
                            for i, fc in zip(range(0, len(static), 882), np.geomspace(150, 4000, len(static) // 882 + 1))])
    assert EL.centroid_travel(sweep) > 0.4


def test_side_under_mid():
    m = sine(50, 0.5)
    assert EL.side_under_mid(np.vstack([m, m])) > 60
    assert EL.side_under_mid(np.vstack([m, -m * 0.5])) < 10
