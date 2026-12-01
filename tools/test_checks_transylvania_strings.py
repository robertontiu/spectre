"""Tests for the checks of the genre `transylvania_strings` (engine/checks/genre_transylvania_strings.py), each on a
synthetic layer set: a violin, a kontra and a bass playing one dance. Nothing renders.

    python3 -m pytest tools/test_checks_transylvania_strings.py -q
"""
import copy
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "engine"))

import checks as CK  # noqa: E402,F401  (registers the checks)
from checks import config as CF  # noqa: E402
from checks import registry as RG  # noqa: E402
from checks import genre_transylvania_strings as TS  # noqa: E402
from checks.ctx import Ctx  # noqa: E402
from v2 import layers as LY  # noqa: E402
from v2 import workflow as WF  # noqa: E402

G = "transylvania_strings"
SLOW = "x...x...x...x..."
FAST = "x.x.x.x.x.x.x.x."
OFF = "..x...x...x...x."
BASS_BEATS = "0:D2:2 4:D2:2 8:D2:2 12:D2:2 16:G2:2 20:G2:2 24:G2:2 28:G2:2"
BASS_EIGHTHS = " ".join(f"{i}:{'D2' if i < 16 else 'G2'}:2" for i in range(0, 32, 2))


def project(rhythm=SLOW, chords="D:16 G:16", bass=BASS_BEATS, bpm=120, register="D4", sections=None):
    return {"title": "t", "bpm": bpm, "swing": 0.5, "seed": 1,
            "tracks": {"violin": {"inst": {"type": "violin"}, "role": "lead"},
                       "kontra": {"inst": {"type": "strings"}, "role": "comp"},
                       "bass": {"inst": {"type": "cello"}, "role": "bass"}},
            "patterns": {
                "tune": {"bars": 2, "violin": "0:D5:4 4:E5:2 6:F#5:2 8:A5:4 12:F#5:4 16:G5:8 24:B5:4 28:G5:4"},
                "kon": {"bars": 2, "kontra": {"chords": chords, "style": "stabs", "rhythm": rhythm, "stab_len": 1,
                                              "voicing": "close", "register": register}},
                "bas": {"bars": 2, "bass": bass}},
            "arrangement": sections or [{"name": "dance", "bars": 4, "play": ["tune", "kon", "bas"]}],
            "mix": {}, "master": {}}


def layers(P, marks=None, **kw):
    L = LY.split(P, bass="parts", skip=["detail"], tempo_layer="melody")[0]
    for ly, m in (marks or {}).items():
        L.setdefault(ly, {}).setdefault("marks", {}).update(m)
    return L


def run(cid, L, step, **over):
    p = dict(CF.effective(cid, step, G)["params"], **over)
    return RG.get(cid).fn(Ctx(None, layers=L, genre=G), step, p)


def dance(name, rhythm=None, **more):
    d = {"dance": name}
    if rhythm:
        d["rhythm"] = rhythm
    d.update(more)
    return {"form": {"sections": {"dance": d}}}


def test_registered_and_configured():
    WF.load(G)
    reg = set(RG.ids())
    for cid in ("palette.string_band", "form.dance_cycle", "groove.kontra_rhythm", "parts.kontra_voicing",
                "harmony.major_mixture", "harmony.pillar_roots"):
        assert cid in reg and CF.base()["checks"][cid]["severity"] == "off", cid
    on = {c for st in CF.genre_config(G)["steps"].values() for c in st}
    assert {"palette.string_band", "form.dance_cycle", "groove.kontra_rhythm", "parts.kontra_voicing",
            "harmony.major_mixture", "harmony.pillar_roots"} <= on


def test_dance_names_fold():
    assert TS.fold("Învârtită") == "invartita" and TS.fold("sűrű  csárdás") == "suru csardas"
    assert TS.DANCES[TS.fold("Lassú csárdás")] == "slow_duvo" and TS.DANCES[TS.fold("Haţegana")] == "esztam"
    assert set(TS.DANCES.values()) <= set(TS.RHYTHMS)


def test_string_band():
    L = layers(project())
    assert not run("palette.string_band", L, "palette")["fail"]
    P = project()
    P["tracks"]["toba"] = {"inst": {"type": "kick"}}
    r = run("palette.string_band", layers(P), "palette")
    assert r["fail"] and any("drum" in i for i in r["items"])
    P = project()
    P["tracks"]["calls"] = {"inst": {"type": "strings"}, "role": "choir", "vox": "instrument"}
    assert not run("palette.string_band", layers(P), "palette")["fail"]  # a wordless voice is not a player
    P = project()
    del P["tracks"]["bass"], P["patterns"]["bas"]
    P["arrangement"][0]["play"].remove("bas")
    assert run("palette.string_band", layers(P), "palette")["fail"]


def test_dance_cycle():
    assert run("form.dance_cycle", layers(project()), "form")["fail"]  # no dance declared
    assert not run("form.dance_cycle", layers(project(), dance("lassú csárdás")), "form")["fail"]
    r = run("form.dance_cycle", layers(project(bpm=220), dance("lassú csárdás")), "form")
    assert r["fail"] and "outside" in r["items"][0]
    P = project(sections=[{"name": "dance", "bars": 4, "play": ["tune", "kon", "bas"], "bpm": [150, 120]}])
    assert run("form.dance_cycle", layers(P, dance("lassú csárdás")), "form")["fail"]  # a dance never slows
    assert not run("form.dance_cycle", layers(P, dance("lassú csárdás", ending=True)), "form")["fail"]
    two = [{"name": "fast", "bars": 2, "play": ["tune", "kon", "bas"], "bpm": 130},
           {"name": "slow", "bars": 2, "play": ["tune", "kon", "bas"], "bpm": 100}]
    m = {"form": {"sections": {"fast": {"dance": "sűrű csárdás"}, "slow": {"dance": "lassú csárdás"}}}}
    r = run("form.dance_cycle", layers(project(sections=two), m), "form")
    assert not r["fail"] and r["soft"]  # fast before slow: a warning
    m["form"]["cycle_order"] = "the brief asks for a slow ending"
    assert not run("form.dance_cycle", layers(project(sections=two), m), "form")["soft"]
    r = run("form.dance_cycle", layers(project(), dance("polka")), "form")
    assert r["fail"] and "no known kontra rhythm" in r["items"][0]


def test_kontra_rhythm():
    ok = lambda r: not r["fail"] and not r["soft"]  # noqa: E731
    assert ok(run("groove.kontra_rhythm", layers(project(SLOW), dance("lassú csárdás")), "groove"))
    assert run("groove.kontra_rhythm", layers(project(OFF), dance("lassú csárdás")), "groove")["fail"]
    assert ok(run("groove.kontra_rhythm", layers(project(FAST, bass=BASS_EIGHTHS), dance("legényes")), "groove"))
    assert run("groove.kontra_rhythm", layers(project(SLOW), dance("legényes")), "groove")["fail"]
    assert ok(run("groove.kontra_rhythm", layers(project(OFF), dance("sűrű csárdás")), "groove"))
    # one kontra in fast dűvő over a bass on the beats is esztam too (Inner Mezőség); with a bass in eighths it is not
    assert ok(run("groove.kontra_rhythm", layers(project(FAST), dance("szökős")), "groove"))
    assert run("groove.kontra_rhythm", layers(project(FAST, bass=BASS_EIGHTHS), dance("szökős")), "groove")["fail"]
    # the limping pulse on a ten-step grid (2-3-2-3); written even it is a warning
    assert ok(run("groove.kontra_rhythm", layers(project("x.x..x.x.."), dance("akasztós")), "groove"))
    r = run("groove.kontra_rhythm", layers(project(SLOW), dance("akasztós")), "groove")
    assert not r["fail"] and r["soft"]
    assert run("groove.kontra_rhythm", layers(project(SLOW)), "groove")["fail"]  # nothing declared
    assert "skip" not in run("groove.kontra_rhythm", layers(project(SLOW), dance("hallgató")), "groove")


def test_kontra_voicing():
    r = run("parts.kontra_voicing", layers(project(register="D4")), "parts")
    assert not r["fail"], r
    assert 55 <= r["value"]["lowest"] and r["value"]["highest"] <= 69
    r = run("parts.kontra_voicing", layers(project(register="A2")), "parts")
    assert r["fail"] and "outside" in r["items"][0]
    assert not run("parts.kontra_voicing", layers(project(register="A3"), {"palette": {"kontra": "four_string"}}),
                   "parts")["fail"]
    r = run("parts.kontra_voicing", layers(project(chords="Dmaj9:16 G13:16", register="D4")), "parts", lo=0, hi=127)
    assert r["fail"] and "notes" in r["items"][-1]  # four- and five-note chords on three strings


def test_major_mixture():
    assert not run("harmony.major_mixture", layers(project(chords="D:16 A7:8 G:8")), "harmony")["fail"]
    r = run("harmony.major_mixture", layers(project(chords="D:16 Bm:16")), "harmony")
    assert r["fail"] and r["items"] == ["Bm"]
    r = run("harmony.major_mixture", layers(project(chords="D:16 Bm:16"), {"harmony": {"harmonisation": "functional"}}),
            "harmony")
    assert r.get("na")


def test_pillar_roots():
    # the tune's long notes: D (bar 1) and G (bar 2); roots on them pass, roots a third away fail
    r = run("harmony.pillar_roots", layers(project(chords="D:16 G:16")), "harmony")
    assert not r["fail"] and r["value"]["root_share"] == 1.0, r
    r = run("harmony.pillar_roots", layers(project(chords="Bb:16 Eb:16")), "harmony")
    assert r["fail"] and r["value"]["root_share"] == 0.0
    L = layers(project(chords="Bb:16 Eb:16"), {"harmony": {"harmonisation": "functional"}})
    assert run("harmony.pillar_roots", L, "harmony").get("na")


def test_genre_checks_resolve():
    L = layers(project(), dance("lassú csárdás"))
    for unit, steps in (("palette", ["palette"]), ("form", ["form"]), ("harmony", ["harmony"]),
                        ("ga", ["groove", "parts"])):
        res = CK.run_unit(None, unit, steps=steps, layers=copy.deepcopy(L), genre=G, audio=False)
        assert not [r for r in res if r.get("raised")], [(r["id"], r.get("message")) for r in res if r.get("raised")]


if __name__ == "__main__":
    for k, v in sorted(globals().items()):
        if k.startswith("test_") and callable(v):
            v()
            print("ok", k)
