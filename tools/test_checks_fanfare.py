"""Tests for the fanfare genre's checks (engine/checks/genre_fanfare.py, base.d/fanfare.json), one synthetic fixture
per check (docs/genres/fanfare/<step>.md "Checks needed").

    python3 -m pytest tools/test_checks_fanfare.py -q

Nothing renders: every fixture is a small project split into layers in memory.
"""
import copy
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "engine"))
sys.path.append(os.path.join(ROOT, "tools"))

import checks as CK  # noqa: E402,F401  (registers every check)
from checks import config as CF  # noqa: E402
from checks import registry as RG  # noqa: E402
from checks.ctx import Ctx  # noqa: E402
from v2 import layers as LY  # noqa: E402
from v2 import workflow as W  # noqa: E402

IDS = ("palette.brass_band_cast", "groove.duple_pulse", "harmony.solo_vamp", "melody.wide_leaps",
       "melody.period_close", "performance.ornament_on_long", "performance.detached_runs")

# G minor strain, two pattern bars (four bars of 2/4): antecedent closes on the third (Bb), consequent on G
STRAIN = ("0:G4:2/g+2 2:A4:1 3:Bb4:1 4:A4:2 6:G4:2 8:Bb4:1 9:A4:1 10:G4:1 11:A4:1 12:Bb4:4 "
          "16:G4:2 18:A4:1 19:Bb4:1 20:A4:2 22:G4:2 24:Bb4:1 25:A4:1 26:G4:1 27:F#4:1 28:G4:4")


def project():
    return {
        "title": "fanfare fixture", "bpm": 140,
        "tracks": {
            "sax": {"inst": {"type": "sax", "voice": "alto"}, "role": "lead"},
            "clarinet": {"inst": {"type": "woodwind", "instrument": "clarinet"}, "role": "brass"},
            "trumpet": {"inst": {"type": "brass", "section": "trumpets", "players": 1}, "role": "brass"},
            "bari": {"inst": {"type": "brass", "section": "trombones", "players": 1}, "role": "brass"},
            "horns": {"inst": {"type": "brass", "section": "horns", "players": 2}, "role": "brass"},
            "tuba": {"inst": {"type": "brass", "section": "tuba"}, "role": "bass"},
            "boom": {"inst": {"type": "toba", "stroke": "boom"}, "role": "kick"},
            "cinel": {"inst": {"type": "toba", "stroke": "cinel"}, "role": "cymbals"},
        },
        "patterns": {
            "strainA": {"bars": 2, "sax": STRAIN},
            "band": {"bars": 2,
                     "tuba": "0:G2:2 4:D2:2 8:G2:2 12:D2:2 16:G2:2 20:D2:2 24:D2:2 28:G2:2",
                     "horns": "2:Bb3:1 6:Bb3:1 10:Bb3:1 14:Bb3:1 18:Bb3:1 22:Bb3:1 26:A3:1 30:Bb3:1",
                     "boom": "x...x...x...x...|x...x...x...x...",
                     "cinel": "..x...x...x...x.|..x...x...x...x."},
            "vamp": {"bars": 2, "bari": {"chords": "Gm:16 Cm:16", "style": "stabs", "rhythm": "..x...x.", "stab_len": 1}},
        },
        "arrangement": [
            {"name": "strain1", "bars": 2, "play": ["strainA", "band"]},
            {"name": "solo", "bars": 2, "play": ["strainA", "band", "vamp"]},
        ],
    }


def ctx_of(P, marks=None, step="parts"):
    L = LY.split(P, bass="parts", skip=["detail"], tempo_layer="melody")[0]
    for ly, m in (marks or {}).items():
        L[ly].setdefault("marks", {}).update(m)
    wf = W.load("fanfare")
    return Ctx(None, unit=W.unit_of(wf, step), steps=[step], layers=L, genre="fanfare", wf=wf)


def run(cid, P, marks=None, step="parts", **over):
    p = dict(CF.base()["checks"][cid]["params"])
    p.update(over)
    return RG.get(cid).fn(ctx_of(P, marks, step), step, p)


def test_registered_and_off_in_base():
    b = CF.base()["checks"]
    for cid in IDS:
        assert RG.get(cid), cid
        assert b[cid]["severity"] == "off" and b[cid]["steps"] == [] and b[cid]["source"] and b[cid]["rules"], cid


def test_genre_config_turns_them_on():
    for cid in IDS:
        step = CF.genre_config("fanfare")["steps"]
        assert any(cid in v for v in step.values()), cid
    for step, ss in CF.genre_config("fanfare")["steps"].items():
        for cid in ss:
            assert CF.effective(cid, step, "fanfare") is not None


def test_brass_band_cast():
    r = run("palette.brass_band_cast", project(), step="palette")
    assert not r["fail"], r
    P = project()
    P["tracks"]["piano"] = {"inst": {"type": "piano"}, "role": "keys"}
    P["tracks"]["hat"] = {"inst": {"type": "kithat"}, "role": "hats"}
    del P["tracks"]["boom"]
    del P["patterns"]["band"]["boom"]
    r = run("palette.brass_band_cast", P, step="palette")
    assert r["fail"] and any("piano" in i for i in r["items"]) and any("big drum" in i for i in r["items"]), r
    assert any("kithat" in i for i in r["items"]), r
    P = project()
    for t in ("trumpet", "horns", "cinel", "clarinet", "bari"):
        del P["tracks"][t]
    P["patterns"]["band"].pop("horns"), P["patterns"]["band"].pop("cinel"), P["patterns"].pop("vamp")
    P["arrangement"][1]["play"].remove("vamp")
    r = run("palette.brass_band_cast", P, step="palette")
    assert r["fail"] and any("instruments" in i for i in r["items"]), r   # sax, tuba and the drum: under six


def test_duple_pulse():
    r = run("groove.duple_pulse", project())
    assert not r["fail"] and not r["soft"] and r["value"]["strain1"] == {"beats": 1.0, "afterbeats": 1.0}, r
    P = project()   # the afterbeat horns and the cymbal fall on the beat: warn part
    P["patterns"]["band"]["horns"] = "0:Bb3:1 4:Bb3:1 8:Bb3:1 12:Bb3:1 16:Bb3:1 20:Bb3:1 24:A3:1 28:Bb3:1"
    P["patterns"]["band"]["cinel"] = "x...x...x...x...|x...x...x...x..."
    P["patterns"].pop("vamp")
    P["arrangement"][1]["play"].remove("vamp")
    r = run("groove.duple_pulse", P)
    assert not r["fail"] and r["soft"], r
    P = project()   # the tuba and the drum play only the first beat of each pattern bar: error
    P["patterns"]["band"]["tuba"] = "0:G2:2 16:G2:2"
    P["patterns"]["band"]["boom"] = "x...............|x..............."
    r = run("groove.duple_pulse", P)
    assert r["fail"], r
    r = run("groove.duple_pulse", P, marks={"form": {"sections": {"strain1": {"free": True}, "solo": {"break": True}}}})
    assert r.get("skip"), r


def test_solo_vamp():
    r = run("harmony.solo_vamp", project(), step="harmony")
    assert not r.get("fail") and r["value"] == {"solo": 2}, r
    P = project()
    P["patterns"]["vamp"]["bari"]["chords"] = "Gm:8 Cm:8 F:4 Bb:4 Eb:4 D7:4"
    r = run("harmony.solo_vamp", P, step="harmony")
    assert r["fail"] and r["value"]["solo"] == 6, r
    P = project()
    P["arrangement"][1]["name"] = "strain2"
    assert run("harmony.solo_vamp", P, step="harmony").get("na")


def test_wide_leaps():
    r = run("melody.wide_leaps", project(), step="melody", marks={"melody": {"mode": "G minor"}})
    assert not r["fail"] and r["value"] == 0, r
    P = project()   # sixths and sevenths through the line
    P["patterns"]["strainA"]["sax"] = "0:G4:2 2:Eb5:2 4:A4:2 6:F5:2 8:Bb4:2 10:G5:2 12:A4:4"
    r = run("melody.wide_leaps", P, step="melody", marks={"melody": {"mode": "G minor"}})
    assert r["fail"] and r["value"] > 0.5, r
    P["patterns"]["strainA"]["sax"] = "0:G4:2 2:D5:2 4:G4:2 6:D4:2 8:G4:2 10:A4:2 12:G4:4"   # tonic and fifth only
    r = run("melody.wide_leaps", P, step="melody", marks={"melody": {"mode": "G minor"}})
    assert not r["fail"] and r["value"] == 0, r


def test_period_close():
    assert run("melody.period_close", project(), step="melody").get("skip")
    m = {"melody": {"strains": {"strainA": {"centre": "G"}}}}
    r = run("melody.period_close", project(), step="melody", marks=m)
    assert not r["fail"] and r["value"] == {"strains": 1, "open": 0}, r
    P = project()
    P["patterns"]["strainA"]["sax"] = STRAIN.replace("28:G4:4", "28:A4:4")
    r = run("melody.period_close", P, step="melody", marks=m)
    assert r["fail"], r
    m2 = {"melody": {"strains": {"strainA": {"centre": "G"}, "strainZ": {"centre": "D"}}}}
    assert run("melody.period_close", project(), step="melody", marks=m2)["fail"]


def test_ornament_on_long():
    r = run("performance.ornament_on_long", project(), step="performance")
    assert not r.get("fail") and r["value"] == 1, r   # the one grace sits on an eighth
    P = project()
    P["patterns"]["strainA"]["sax"] = STRAIN.replace("2:A4:1", "2:A4:1/g+2").replace("9:A4:1", "9:A4:1/tr+1")
    r = run("performance.ornament_on_long", P, step="performance")
    assert r["fail"] and r["value"] < 0.5, r
    P = project()
    P["patterns"]["strainA"]["sax"] = STRAIN.replace("/g+2", "")
    assert run("performance.ornament_on_long", P, step="performance").get("na")


def test_detached_runs():
    run4 = "0:G4:1 1:A4:1 2:Bb4:1 3:A4:1 4:G4:1 5:A4:1 6:Bb4:1 7:C5:1 8:D5:8"
    P = project()
    P["patterns"]["strainA"]["sax"] = " ".join(t + "/t" if t.endswith(":1") else t for t in run4.split())
    r = run("performance.detached_runs", P, step="performance")
    assert not r.get("fail") and r["value"] == 1, r
    P["patterns"]["strainA"]["sax"] = " ".join(t + "/s" if t.endswith(":1") else t for t in run4.split())
    r = run("performance.detached_runs", P, step="performance")
    assert r["fail"] and r["value"] == 0, r
    P["patterns"]["strainA"]["sax"] = "0:G4:4 4:A4:4 8:Bb4:8"
    assert run("performance.detached_runs", P, step="performance").get("na")


if __name__ == "__main__":
    for k, v in sorted(globals().items()):
        if k.startswith("test_") and callable(v):
            v()
            print("ok", k)
