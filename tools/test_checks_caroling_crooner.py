"""Tests for the checks of engine/checks/genre_caroling_crooner.py, each on a synthetic layer set (no render).

    python3 -m pytest tools/test_checks_caroling_crooner.py -q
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

G = "caroling_crooner"
IDS = ["palette.crooner_cast", "palette.seasonal_colour", "form.chorus_total", "form.key_lift",
       "form.lead_handover", "parts.fills_in_gaps"]


def project():
    """Sixteen bars: an 8-bar A stated twice. The lead rests in the second half of every second bar."""
    lead = " ".join(f"{b * 16}:C5:8 {b * 16 + 8}:E5:4" for b in range(8))          # sounds 0-12 of each bar
    fills = " ".join(f"{b * 16 + 12}:G5:2 {b * 16 + 14}:A5:2" for b in range(8))     # in the gaps
    pad = " ".join(f"{b * 16}:E4:16" for b in range(8))
    bass = " ".join(f"{b * 16}:C2:8 {b * 16 + 8}:G2:8" for b in range(8))
    return {
        "title": "crooner test", "bpm": 96, "swing": 0.5, "seed": 3,
        "tracks": {
            "lead": {"inst": {"type": "piano"}, "role": "lead"},
            "piano": {"inst": {"type": "piano"}, "role": "keys"},
            "bass": {"inst": {"type": "upright"}},
            "sweep": {"inst": {"type": "brushes", "stroke": "sweep", "beats": 2}},
            "strings": {"inst": {"type": "piano"}, "role": "strings"},
            "celesta": {"inst": {"type": "piano"}, "role": "bells"},
        },
        "patterns": {
            "tune": {"bars": 8, "lead": lead},
            "time": {"bars": 8, "sweep": "|".join(["x...x..."] * 8), "bass": bass,
                     "piano": {"chords": "C6:32 Dm7:16 G7:16 C6:32 Dm7:16 G7:16", "style": "stabs",
                               "rhythm": "x..x...."}},
            "orch": {"bars": 8, "strings": pad, "celesta": fills},
        },
        "arrangement": [{"name": "chorus1", "bars": 8, "play": ["tune", "time", "orch"]},
                        {"name": "chorus2", "bars": 8, "play": ["tune", "time", "orch"]}],
    }


def layers(P=None):
    L = LY.split(P or project(), bass="parts", skip=["detail"], tempo_layer="harmony")[0]
    L["harmony"].setdefault("marks", {})["chorus_form"] = {"form": "AA", "bars": 16}
    L["form"].setdefault("marks", {})["sections"] = {
        "chorus1": {"chorus": {"n": 1, "covers": "A"}, "lead": "lead", "chart": "c"},
        "chorus2": {"chorus": {"n": 1, "covers": "A"}, "lead": "lead", "chart": "c"}}
    L["harmony"]["marks"]["sections"] = {"c": {"key": "C", "mode": "major"}, "d": {"key": "Db", "mode": "major"},
                                         "a": {"key": "A", "mode": "major"}}
    return L


def run(cid, L, **over):
    p = dict(CF.base()["checks"][cid]["params"], **over)
    return RG.get(cid).fn(Ctx(None, layers=L, genre=G), "x", p)


def test_registered_and_configured():
    assert set(IDS) <= set(RG.ids())
    for cid in IDS:
        c = CF.base()["checks"][cid]
        assert c["severity"] == "off" and c["source"] and c["rules"] and c["what"], cid
    wf = W.load(G)
    on = {cid for u in W.units(wf) for cid in CF.ids_for(u["steps"], G)}
    assert set(IDS) <= on, sorted(set(IDS) - on)  # the genre's checks.json switches every one on


def test_crooner_cast():
    L = layers()
    r = run("palette.crooner_cast", L)
    assert not r["fail"], r
    assert r["value"]["orchestra"] == ["strings"] and r["value"]["bass"] == 1
    P = project()
    del P["tracks"]["strings"], P["patterns"]["orch"]["strings"]
    r = run("palette.crooner_cast", layers(P))
    assert r["fail"] and any("orchestral" in i for i in r["items"]), r
    P = project()
    del P["tracks"]["sweep"], P["patterns"]["time"]["sweep"]
    r = run("palette.crooner_cast", layers(P))
    assert r["fail"] and any("drums" in i for i in r["items"]), r
    P = project()
    P["tracks"]["lead2"] = {"inst": {"type": "piano"}, "role": "lead"}
    assert run("palette.crooner_cast", layers(P))["fail"]


def test_seasonal_colour():
    L = layers()
    r = run("palette.seasonal_colour", L)
    assert not r["fail"] and r["value"] == 1, r
    P = project()
    P["tracks"]["celesta"]["role"] = "keys"
    P["tracks"]["celeste2"] = P["tracks"].pop("celesta")      # no colour by role or by name
    P["patterns"]["orch"]["celeste2"] = P["patterns"]["orch"].pop("celesta")
    L2 = layers(P)
    L2["palette"].setdefault("marks", {})["not_colour"] = ["celeste2"]
    r = run("palette.seasonal_colour", L2)
    assert r["fail"] and r["value"] == 0, r
    L2["palette"]["marks"] = {"colour": ["celeste2"]}         # declared
    assert not run("palette.seasonal_colour", L2)["fail"]
    assert run("palette.seasonal_colour", L2, count=[2, 3])["fail"]


def test_chorus_total():
    L = layers()
    r = run("form.chorus_total", L)
    assert not r["fail"] and r["value"] == 1.0, r
    assert run("form.chorus_total", L, range=[1.5, 3.0])["fail"]
    L2 = copy.deepcopy(L)
    del L2["harmony"]["marks"]["chorus_form"]
    assert run("form.chorus_total", L2).get("skip")


def test_key_lift():
    L = layers()
    r = run("form.key_lift", L)
    assert not r["fail"] and r["value"]["lifts"] == [], r
    L2 = copy.deepcopy(L)
    L2["form"]["marks"]["sections"]["chorus2"]["chart"] = "d"   # up a semitone at 50%
    r = run("form.key_lift", L2)
    assert not r["fail"] and r["value"]["lifts"][0]["semitones"] == 1, r
    assert run("form.key_lift", L2, after=0.6)["fail"]           # too early
    L3 = copy.deepcopy(L)
    L3["form"]["marks"]["sections"]["chorus2"]["chart"] = "a"   # down a minor third
    r = run("form.key_lift", L3)
    assert r["fail"] and "-3" in r["items"][0], r


def test_lead_handover():
    L = layers()
    r = run("form.lead_handover", L)
    assert r.get("na"), r                                        # one chorus: no room
    r = run("form.lead_handover", L, from_choruses=1.0)
    assert r["fail"] and "no passage" in r["items"][0], r
    P = project()
    P["arrangement"].insert(1, {"name": "interlude", "bars": 8, "play": ["time", "orch"]})
    L2 = layers(P)
    L2["form"]["marks"]["sections"]["interlude"] = {"chorus": {"n": 2, "covers": "A"}, "lead": "strings",
                                                    "chart": "c"}
    r = run("form.lead_handover", L2, from_choruses=1.0)
    assert not r["fail"] and r["value"]["handovers"] == ["interlude"], r
    assert run("form.lead_handover", L2, from_choruses=1.0, bars=[12, 16])["fail"]
    L3 = copy.deepcopy(L2)
    L3["form"]["marks"]["sections"]["chorus2"]["lead"] = "strings"   # the lead never returns
    assert run("form.lead_handover", L3, from_choruses=1.0)["fail"]
    L4 = copy.deepcopy(L)
    for s in L4["form"]["marks"]["sections"].values():
        del s["lead"]
    assert run("form.lead_handover", L4, from_choruses=1.0)["fail"]  # the declaration is the rule


def test_fills_in_gaps():
    L = layers()
    r = run("parts.fills_in_gaps", L)
    assert not r["fail"] and r["value"] == 0.0, r                 # every fill sits in a rest of the lead
    P = project()
    P["patterns"]["orch"]["celesta"] = " ".join(f"{b * 16 + 2}:G5:2 {b * 16 + 5}:A5:2" for b in range(8))
    r = run("parts.fills_in_gaps", layers(P))
    assert r["fail"] and r["value"] == 1.0 and "celesta" in r["items"][0], r
    P["patterns"]["orch"]["celesta"] = " ".join(f"{b * 16}:C6:2 {b * 16 + 8}:E6:2" for b in range(8))
    r = run("parts.fills_in_gaps", layers(P))
    assert not r["fail"], r                                       # doubling the tune at the octave is allowed
    assert run("parts.fills_in_gaps", layers(P), doubling_ok=False)["fail"]
    P = project()
    del P["tracks"]["celesta"], P["patterns"]["orch"]["celesta"]
    assert run("parts.fills_in_gaps", layers(P)).get("na")        # pads only


if __name__ == "__main__":
    for k, v in list(globals().items()):
        if k.startswith("test_"):
            v()
            print("ok", k)
