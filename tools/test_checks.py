"""Tests for the check registry (engine/checks), its config, the per-step views, the step-end wiring and
tools/docs_lint.py, on synthetic fixtures (docs/MANUAL.md "Checks").

    python3 -m pytest tools/test_checks.py -q        (or: python3 tools/test_checks.py)

Nothing renders: the audio checks are exercised only for their "no render" path; every session lives in a temporary
folder.
"""
import copy
import json
import os
import shutil
import sys
import tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "engine"))
sys.path.append(os.path.join(ROOT, "tools"))  # after engine/: tools/v2.py must not shadow engine/v2

import checks as CK  # noqa: E402
from checks import config as CF  # noqa: E402
from checks import registry as RG  # noqa: E402
from checks import views as VW  # noqa: E402
from checks.ctx import Ctx  # noqa: E402
from v2 import layers as LY  # noqa: E402
from v2 import session as SS  # noqa: E402
from v2 import scorecard as SC  # noqa: E402

JAZZ_TEST = os.path.join(ROOT, "examples", "jazz-test.json")


def jazz_layers():
    return LY.split(json.load(open(JAZZ_TEST)), bass="parts", skip=["detail"], tempo_layer="harmony")[0]


class Synthetic:
    """A synthetic base.json and genre folder, with synthetic checks registered for the duration."""

    def __init__(self, base, genre_cfg=None, fns=None):
        self.base, self.genre_cfg, self.fns = base, genre_cfg, fns or {}

    def __enter__(self):
        self.tmp = tempfile.mkdtemp(prefix="checks-test-")
        self.saved = (copy.deepcopy(CF._cache), CF.GENRES, dict(RG.REGISTRY))
        CF._cache.clear()
        CF._cache["base"] = self.base
        CF.GENRES = self.tmp
        if self.genre_cfg is not None:
            os.makedirs(os.path.join(self.tmp, "g"))
            json.dump(self.genre_cfg, open(os.path.join(self.tmp, "g", "checks.json"), "w"))
        for cid, (fn, needs) in self.fns.items():
            RG.REGISTRY[cid] = RG.Check(cid, fn, needs, "")
        return self

    def __exit__(self, *a):
        cache, CF.GENRES, reg = self.saved
        CF._cache.clear()
        CF._cache.update(cache)
        RG.REGISTRY.clear()
        RG.REGISTRY.update(reg)
        shutil.rmtree(self.tmp, ignore_errors=True)


def _base(**checks):
    return {"checks": {k: dict({"steps": ["s"], "severity": "error", "params": {}}, **v) for k, v in checks.items()},
            "steps": {}}


# ---------------------------------------------------------------- config
def test_settings_forms():
    assert CF.norm_setting("off") == {"severity": "off"}
    assert CF.norm_setting(["warn", 3], "max") == {"severity": "warn", "params": {"max": 3}}
    assert CF.norm_setting(["error", {"a": 1}, "why"]) == {"severity": "error", "params": {"a": 1}, "reason": "why"}
    assert CF.norm_setting({"severity": "warn", "source": "x"}) == {"severity": "warn", "source": "x"}
    for bad in ("loud", ["fatal"], 3):
        try:
            CF.norm_setting(bad)
        except ValueError:
            continue
        raise AssertionError(f"{bad!r} accepted")


def test_resolution_order():
    base = _base(**{"t.a": {"params": {"max": 1, "min": 0}, "primary": "max", "source": "hand-tuned"}})
    base["steps"] = {"s2": {"t.a": ["warn", 2]}}
    g = {"extends": "base", "checks": {"t.a": ["error", {"min": 5}, "genre reason"]},
         "steps": {"s2": {"t.a": ["warn", 9, "step reason"]}, "s3": {"t.a": "error"}}}
    with Synthetic(base, g):
        e = CF.effective("t.a", "s", "g")
        assert (e["severity"], e["params"], e["reason"]) == ("error", {"max": 1, "min": 5}, "genre reason")
        e = CF.effective("t.a", "s2", "g")
        assert (e["severity"], e["params"]["max"], e["reason"]) == ("warn", 9, "step reason")
        assert e["origin"] == ["base", "base.steps", "genre", "genre.steps"]
        assert e["source"] == "hand-tuned"
        assert CF.ids_for(["s"], "g") == ["t.a"]
        assert CF.ids_for(["s3"], "g") == ["t.a"]  # a genre adds a check at a step
        assert CF.ids_for(["s3"]) == []


def test_strand_block():
    base = _base(**{"t.a": {"params": {"max": 1}, "primary": "max", "source": "hand-tuned"}})
    g = {"extends": "base", "checks": {"t.a": ["warn", 4, "genre reason"]},
         "strands": {"groove": {"checks": {"t.a": ["error", 7, "groove strand reason"]},
                                "steps": {"s3": {"t.a": ["off", None, "strand adds and silences"]}}}}}
    with Synthetic(base, g):
        assert CF.effective("t.a", "s", "g")["params"]["max"] == 4
        e = CF.effective("t.a", "s", "g", "groove")
        assert (e["severity"], e["params"]["max"], e["reason"]) == ("error", 7, "groove strand reason")
        assert e["origin"][-1] == "strand"
        assert CF.effective("t.a", "s", "g", "acoustic")["params"]["max"] == 4  # a strand without a block
        assert CF.ids_for(["s3"], "g") == [] and CF.ids_for(["s3"], "g", "groove") == ["t.a"]
        assert CF.effective("t.a", "s3", "g", "groove")["severity"] == "off"
        assert CF.step_of("t.a", ["s2", "s3"], "g", "groove") == "s3"


def test_genre_never_extends_a_genre():
    with Synthetic(_base(), {"extends": "jazz"}):
        try:
            CF.genre_config("g")
        except ValueError:
            return
    raise AssertionError("a genre extending another genre was accepted")


# ---------------------------------------------------------------- runner
def _fns():
    def mk(r):
        return (lambda ctx, step, p: dict(r, value=p.get("v"))), ("layers",)

    def boom(ctx, step, p):
        raise RuntimeError("broken")
    return {"t.pass": mk({}), "t.fail": mk({"fail": True, "items": ["bar 3"]}), "t.soft": mk({"soft": True}),
            "t.skip": mk({"skip": "nothing to measure"}), "t.na": mk({"na": "by construction"}),
            "t.raise": (boom, ("layers",)), "t.audio": (lambda c, s, p: {"fail": True}, ("render",))}


def test_statuses():
    base = _base(**{k: {} for k in _fns()})
    base["checks"]["t.warnfail"] = {"steps": ["s"], "severity": "warn", "params": {}}
    fns = dict(_fns(), **{"t.warnfail": _fns()["t.fail"]})
    g = {"extends": "base", "checks": {"t.pass": "off"}}
    with Synthetic(base, g, fns):
        ctx = Ctx(None, unit="s", steps=["s"], layers={}, genre="g")
        res = {r["id"]: r for r in [CK.run_one(ctx, cid, "s") for cid in base["checks"]]}
        got = {k: v["result"] for k, v in res.items()}
        assert got == {"t.pass": "off", "t.fail": "fail", "t.soft": "warn", "t.skip": "skip", "t.na": "pass",
                       "t.raise": "fail", "t.audio": "fail", "t.warnfail": "warn"}, got
        assert res["t.raise"].get("raised") and "broken" in res["t.raise"]["note"]
        assert "bar 3" in res["t.fail"]["message"]
        r = CK.run_one(ctx, "t.audio", "s", audio=False)
        assert r["result"] == "skip"
        sm = CK.summary(list(res.values()))
        assert sm["failed"] == ["t.fail", "t.raise", "t.audio"]


def test_base_and_registry_agree():
    B = CF.base()
    reg = set(CK.ids())
    assert set(B["checks"]) - {k for k, v in B["checks"].items() if v.get("builtin")} <= reg, \
        sorted(set(B["checks"]) - reg)
    assert reg <= set(B["checks"]), sorted(reg - set(B["checks"]))
    for cid, c in B["checks"].items():
        assert c.get("severity", "error") in CF.SEVERITIES, cid
        assert c.get("source"), f"{cid}: no source (hand-tuned values say so)"


def test_genre_configs_resolve():
    reg = set(CK.ids())
    for g in sorted(os.listdir(CF.GENRES)):
        G = CF.genre_config(g)
        if not G:
            continue
        blocks = [(None, G)] + [(n, b) for n, b in (G.get("strands") or {}).items() if not n.startswith("_")]
        for strand, B in blocks:
            ids = set(B.get("checks") or {}) | {c for s in (B.get("steps") or {}).values() for c in s}
            ids = {c for c in ids if not c.startswith("_")}
            assert ids <= reg, (g, strand, sorted(ids - reg))
            for st, d in (B.get("steps") or {}).items():
                for cid in d:
                    if not cid.startswith("_"):
                        CF.effective(cid, st, g, strand)  # raises on a bad setting
            for cid in (B.get("checks") or {}):
                if not cid.startswith("_"):
                    CF.effective(cid, None, g, strand)


# ---------------------------------------------------------------- real checks on a synthetic layer set
def test_note_checks_on_layers():
    L = jazz_layers()
    ctx = Ctx(None, unit="harmony", steps=["harmony"], layers=L, genre="jazz_swing_combo")
    cc = RG.get("harmony.chord_count").fn
    assert cc(ctx, "harmony", {"max": 1})["fail"]
    assert not cc(ctx, "harmony", {"max": 100})["fail"]
    r = RG.get("melody.eighth_run").fn(ctx, "melody", {"max": 8, "bebop": 16})
    assert "value" in r or r.get("skip"), r  # the test project may carry no lead line
    # a mark changes the verdict: the declared chorus form
    r = RG.get("harmony.chorus_form").fn(ctx, "harmony", {"lengths": [12, 16, 32]})
    assert r.get("fail")  # nothing declared
    L2 = copy.deepcopy(L)
    L2["harmony"].setdefault("marks", {})["chorus_form"] = {"form": "AABA", "bars": 32}
    r2 = RG.get("harmony.chorus_form").fn(Ctx(None, layers=L2, genre="jazz_swing_combo"), "harmony",
                                          {"lengths": [12, 16, 32]})
    assert not r2["fail"] and r2["value"]["form"] == "AABA"


def test_audio_checks_without_render():
    ctx = Ctx(None, unit="mix", steps=["mix"], layers=jazz_layers(), genre="jazz_swing_combo")
    for cid in ("mix.width", "mix.low_end_mono", "mix.peak_outlier"):
        r = CK.run_one(ctx, cid, "mix")
        assert r["result"] in ("fail", "warn", "skip"), (cid, r)


def test_run_unit_jazz_no_audio():
    res = CK.run_unit(None, "groove", steps=["groove"], layers=jazz_layers(), genre="jazz_swing_combo",
                      audio=False)
    by = {r["id"]: r for r in res}
    assert by["groove.syncopation_index"]["result"] == "off"  # groove.general.R5 off in the genre
    assert by["groove.swing_spread"]["severity"] == "error"
    assert not [r for r in res if r.get("raised")], [r["message"] for r in res if r.get("raised")]


# ---------------------------------------------------------------- the shared-doc pass: metre, locks, givens, families
from checks import music as MU  # noqa: E402


def _fn(cid):
    return RG.get(cid).fn


def _params(cid, **over):
    return dict(copy.deepcopy(CF.base()["checks"][cid]["params"]), **over)


def _layers(**over):
    """A small layered project: a sax lead, a kokle, an upright bass, a clap and a snare."""
    L = {"brief": {"genre": "x", "proposed": {"bpm": 120, "key": "C major"}},
         "palette": {"tracks": {"lead": {"inst": {"type": "sax"}, "role": "lead"},
                                "kokle": {"inst": {"type": "kokle"}, "role": "pluck"},
                                "bass": {"inst": {"type": "upright"}, "role": "bass"},
                                "clap": {"inst": {"type": "clap"}, "role": "clap"},
                                "snare": {"inst": {"type": "snare"}, "role": "snare"}}},
         "harmony": {}, "melody": {}, "groove": {}, "form": {}, "parts": {}, "performance": {}, "detail": {},
         "mix": {}, "master": {}}
    for k, v in over.items():
        L[k] = dict(L.get(k, {}), **v)
    return L


def _ctx(L, wf=None, ledger=None):
    c = Ctx(None, layers=L, genre=None, wf=wf)
    if wf is None:
        c.c["wf"] = None
    if ledger is not None:
        c.c["ledger"] = {"blocks": ledger}
    return c


def _wf(steps, bass="groove"):
    return {"genre": "x", "steps": steps, "merge": [], "light": [], "skip": [], "loops_back": [], "priority": [],
            "bass": bass}


def test_metre_parse():
    m = MU.parse_metre("7/8 (2+2+3)")
    assert (m["bar16"], m["strong"], m["plain"]) == (14.0, [0.0, 4.0, 8.0], False)
    assert MU.parse_metre("6/8")["strong"] == [0.0, 6.0] and MU.parse_metre("3/4")["bar16"] == 12.0
    assert MU.parse_metre("2+2+3/16")["bar16"] == 7.0
    assert MU.parse_metre({"sig": "7/16", "grouping": [2, 2, 3], "bar16": 16})["bar16"] == 16.0
    assert MU.parse_metre("4/4")["plain"] and MU.parse_metre("waltz") is None
    assert MU.parse_metre("7/8 (2+2+2)") is None  # the grouping must sum to the bar
    assert MU.metre_pos(30.0, MU.parse_metre("3/4"), 0.0) == (2, 6.0)


def test_metre_harmony_checks():
    hs = {"marks": {"sections": {"A": {"key": "C", "mode": "major"}}}, "charts": {"A": "C:12 F:12 G:12 C:12"}}
    waltz = _ctx(_layers(brief={"metre": "3/4"}, harmony=hs))
    four = _ctx(_layers(harmony=hs))
    assert not _fn("harmony.chart_complete")(waltz, "harmony", {})["fail"]
    assert not _fn("harmony.rhythm")(waltz, "harmony", _params("harmony.rhythm"))["fail"]
    assert _fn("harmony.rhythm")(four, "harmony", _params("harmony.rhythm"))["fail"]  # 12 and 4 are weak in 4/4
    assert not _fn("harmony.phrase_grid")(waltz, "harmony", {"unit": 4})["fail"]      # four bars of 3/4
    assert _fn("harmony.phrase_grid")(four, "harmony", {"unit": 4})["fail"]           # three bars of 4/4
    # a chart-level declaration beats the brief; an aksak bar takes its group starts as the strong positions
    hs2 = {"marks": {"sections": {"A": {"key": "D", "mode": "dorian", "metre": "7/8 (2+2+3)"}}},
           "charts": {"A": "Dm:8 C:6 Dm:14"}}
    ak = _ctx(_layers(harmony=hs2))
    assert not _fn("harmony.chart_complete")(ak, "harmony", {})["fail"]
    assert not _fn("harmony.rhythm")(ak, "harmony", _params("harmony.rhythm"))["fail"]
    hs2["charts"]["A"] = "Dm:6 C:8 Dm:14"   # a change on step 6: inside the second group
    assert _fn("harmony.rhythm")(_ctx(_layers(harmony=hs2)), "harmony", _params("harmony.rhythm"))["fail"]
    hs2["charts"]["A"] = "Dm:8 C:6 Dm:12"   # 26 sixteenths: not whole bars of 7/8
    assert _fn("harmony.chart_complete")(_ctx(_layers(harmony=hs2)), "harmony", {})["fail"]


def _form(bars, **marks):
    return {"arrangement": [{"name": f"s{i}", "bars": b, "play": []} for i, b in enumerate(bars)],
            "marks": marks}


def test_bar_counts_metre_and_groups():
    bc, P = _fn("form.bar_counts"), _params("form.bar_counts")
    assert not bc(_ctx(_layers(form=_form([8, 6, 2, 8, 7, 1, 30, 2, 5]))), "form", P)["fail"]  # 6+2, 7+1, 30+2, a free end
    r = bc(_ctx(_layers(form=_form([8, 6, 4, 4, 4, 8]))), "form", P)
    assert r["fail"] and "s1" in r["items"][0]                                    # never back on the unit
    assert bc(_ctx(_layers(form=_form([8, 5]))), "form", dict(P, free_ending=False))["fail"]
    assert not bc(_ctx(_layers(form=_form([8, 5], sections={"s1": {"irregular": "a cut"}}))), "form",
                  dict(P, free_ending=False))["fail"]
    # 3/4: three engine bars are four bars; two engine bars are not whole bars
    assert not bc(_ctx(_layers(brief={"metre": "3/4"}, form=_form([3, 6, 12]))), "form", P)["fail"]
    r = bc(_ctx(_layers(brief={"metre": "3/4"}, form=_form([3, 2, 3]))), "form", P)
    assert r["fail"] and "not whole" in r["items"][0]
    # a section's own metre, with an upbeat bar written before its first barline
    f = _form([13, 4], sections={"s0": {"metre": {"sig": "6/8", "offset16": 16}}})
    assert not bc(_ctx(_layers(form=f)), "form", P)["fail"]                       # 16 bars of 6/8 after the upbeat


def test_syncopation_only_in_four_four():
    L = _layers(brief={"metre": "7/8 (2+2+3)"}, groove={"patterns": {"g": {"bars": 1, "clap": "x..x..x...x..x.."}}},
                form={"arrangement": [{"name": "a", "bars": 4, "play": ["g"]}]})
    r = _fn("groove.syncopation_index")(_ctx(L), "groove", _params("groove.syncopation_index"))
    assert "na" in r and "7/8" in r["na"]
    L["brief"].pop("metre")
    assert "value" in _fn("groove.syncopation_index")(_ctx(L), "groove", _params("groove.syncopation_index"))


def test_tempo_key_lock_melody_first():
    wf = _wf(["brief", "melody", "palette", "harmony", "groove", "form", "parts", "performance", "detail", "mix",
              "holistic", "master"])
    assert "ledger.tempo_key_lock" in CF.ids_for(["melody"])
    lock = {"unit": "melody", "locked": [{"text": "tempo 96 and key D dorian"}]}
    tk = _fn("ledger.tempo_key_lock")
    assert not tk(_ctx(_layers(), wf, [{"unit": "brief", "locked": []}, lock]), "melody", {})["fail"]
    r = tk(_ctx(_layers(), wf, [{"unit": "brief", "locked": []}, {"unit": "melody", "locked": []}]), "melody", {})
    assert r["fail"] and "melody" in r["items"][0]
    r = tk(_ctx(_layers(), wf, [{"unit": "brief", "locked": [{"text": "key D"}]}, lock]), "melody", {})
    assert r["fail"]                                                    # the brief may not lock
    assert "skip" in tk(_ctx(_layers(), wf, [{"unit": "brief", "locked": []}]), "melody", {})
    # a proposed metre other than 4/4 is locked with tempo and key (a warn when it is not)
    L = _layers(brief={"metre": "6/8"})
    assert tk(_ctx(L, wf, [lock]), "melody", {}).get("soft")
    lock2 = {"unit": "melody", "locked": [{"text": "tempo 56 to the dotted quarter, key Bb major, metre 6/8"}]}
    r = tk(_ctx(L, wf, [lock2]), "melody", {})
    assert not r["fail"] and not r["soft"]


def test_no_voicings_one_bass_voice():
    nv = _fn("harmony.no_voicings")
    H = {"charts": {"A": "C F G C"}, "patterns": {"h": {"bars": 4, "bass": "0:C2:16 16:F2:16 32:G2:16 48:C2:16"}}}
    assert nv(_ctx(_layers(harmony=H)), "harmony", {"bass_voice": None})["fail"]          # the bass home is not Harmony
    assert not nv(_ctx(_layers(harmony=H)), "harmony", {"bass_voice": True})["fail"]
    assert not nv(_ctx(_layers(harmony=H), _wf(["brief"], bass="harmony")), "harmony", {"bass_voice": None})["fail"]
    H2 = copy.deepcopy(H)
    H2["patterns"]["h"]["bass"] = "0:C2:16 0:G2:16 16:F2:16"                              # two notes at once
    assert nv(_ctx(_layers(harmony=H2)), "harmony", {"bass_voice": True})["fail"]
    H3 = copy.deepcopy(H)
    H3["patterns"]["h"]["lead"] = "0:E4:16"                                               # a second voice, not a bass
    assert nv(_ctx(_layers(harmony=H3)), "harmony", {"bass_voice": True})["fail"]
    H4 = copy.deepcopy(H)
    H4["charts"]["A"] = "C3 F G C"                                                        # an octave-specific chord
    assert nv(_ctx(_layers(harmony=H4)), "harmony", {"bass_voice": True})["fail"]


RUN = " ".join(f"{i * 2}:{n}:2" for i, n in enumerate(["C5", "D5", "E5", "D5"] * 40))   # 20 bars, no rest


def test_given_tune_exemption():
    pr, cl = _fn("melody.phrase_rests"), _fn("melody.climax")
    mel = {"patterns": {"tune": {"bars": 20, "lead": RUN}}, "marks": {"theme": ["tune"]}}
    P, Q = _params("melody.phrase_rests"), _params("melody.climax")
    assert pr(_ctx(_layers(melody=mel)), "melody", P)["fail"]
    assert cl(_ctx(_layers(melody=mel)), "melody", Q)["fail"]
    g = copy.deepcopy(mel)
    g["marks"]["given"] = {"source": "a traditional tune", "pattern": "tune", "track": "lead"}
    assert "na" in pr(_ctx(_layers(melody=g)), "melody", P) and "na" in cl(_ctx(_layers(melody=g)), "melody", Q)
    assert "na" in pr(_ctx(_layers(brief={"given": "the tune the user handed over"}, melody=mel)), "melody", P)
    q = copy.deepcopy(g)
    q["marks"]["given"]["quote"] = True                  # a quoted phrase inside an original tune exempts nothing
    assert pr(_ctx(_layers(melody=q)), "melody", P)["fail"]
    assert pr(_ctx(_layers(melody=g)), "melody", dict(P, given_exempt=False))["fail"]
    # an original line beside the given one is still measured
    g["patterns"]["own"] = {"bars": 20, "lead": RUN}
    r = pr(_ctx(_layers(melody=g)), "melody", P)
    assert r["fail"] and "own" in r["items"][0] and "left out" in r["note"]
    # counted in the metre's bars: 20 engine bars of 3/4 are 26.7 bars
    r = pr(_ctx(_layers(brief={"metre": "3/4"}, melody=mel)), "melody", P)
    assert abs(r["value"] - 320 / 12) < 0.01



def test_notes_only_leaves_a_given_lines_glides():
    """030 retro pass 2 (G2 follow-up): a composition port keeps v1's lead lines as given, and v1 wrote glides into
    them (`32:E4:8~`); melody.notes_only failed on them, though the melody step may not change a given line. A glide
    in a declared given line is the source's; anywhere else it is an ornament for the performance step. Other marks,
    and a `~` inside an articulation (a bank pitch move's length, `/scoop~0.04`), still count."""
    no = _fn("melody.notes_only")
    line = "0:C5:4 4:E4:8~ 12:D5:4"
    mel = {"patterns": {"verse": {"bars": 1, "vox": line}, "own": {"bars": 1, "vox": line}}}
    r = no(_ctx(_layers(melody=mel)), "melody", {})
    assert r["fail"] and len(r["items"]) == 2                                # undeclared: a glide is a mark
    for given in ([{"source": "port/v1-project.json", "pattern": "verse", "track": "vox", "notes": [72, 64, 74],
                    "port": True}], {"source": "a tune", "pattern": "verse"}):
        r = no(_ctx(_layers(brief={"given": given}, melody=mel)), "melody", {})
        assert r["fail"] and [i.split(":")[0] for i in r["items"]] == ["own.vox"], r     # the composed line still fails
    assert not no(_ctx(_layers(brief={"given": "the tune the user handed over"}, melody=mel)), "melody", {})["fail"]
    q = {"source": "a tune", "pattern": "verse", "quote": True}            # a quote exempts nothing
    assert len(no(_ctx(_layers(brief={"given": q}, melody=mel)), "melody", {})["items"]) == 2
    g = {"source": "a tune", "pattern": "verse", "track": "vox"}
    for tok in ("4:E4:8!", "4:E4:8~.", "4:E4:8/scoop~0.04", "4:E4:8~/stac"):   # accents, soft, articulations count
        m2 = {"patterns": {"verse": {"bars": 1, "vox": f"0:C5:4 {tok}"}}}
        assert no(_ctx(_layers(brief={"given": g}, melody=m2)), "melody", {})["fail"], tok


def _perf(lead_inst, role="lead", notes=None, **marks):
    notes = notes or " ".join(f"{i * 16}:C5:16" for i in range(8))     # eight whole notes, no gap
    L = _layers(melody={"patterns": {"m": {"bars": 8, "lead": notes}}},
                form={"arrangement": [{"name": "a", "bars": 8, "play": ["m"]}]})
    L["palette"]["tracks"]["lead"] = {"inst": {"type": lead_inst}, "role": role}
    if marks:
        L["palette"]["marks"] = marks
    return L


def test_performance_families():
    c = _ctx(_perf("sax"))
    assert [MU.family_of(c, t) for t in ("lead", "kokle", "bass", "clap")] == ["wind", "plucked", "plucked", "drums"]
    br, ln = _fn("performance.breath"), _fn("performance.long_note_motion")
    B, N = _params("performance.breath"), _params("performance.long_note_motion")
    assert br(_ctx(_perf("sax")), "performance", B)["fail"]              # 16 s of sax without a breath
    assert "skip" in br(_ctx(_perf("violin")), "performance", B)         # a bow does not breathe: not measured,
    assert "skip" in br(_ctx(_perf("kokle")), "performance", B)          # a skip, never a pass (030 retro G8)
    assert br(_ctx(_perf("polysynth", family={"lead": "wind"})), "performance", B)["fail"]   # declared in the palette
    assert "skip" in br(_ctx(_perf("sax")), "performance", dict(B, exempt_insts=["sax"]))
    assert br(_ctx(_perf("violin")), "performance", dict(B, families=["wind", "voice", "bowed"]))["fail"]
    assert ln(_ctx(_perf("violin")), "performance", N)["fail"]           # a bowed long note must move
    for struck in ("kokle", "piano", "organ"):                           # plucked, struck, organ: nothing to move
        assert "skip" in ln(_ctx(_perf(struck)), "performance", N), struck
    vs = _fn("performance.velocity_shape")
    assert "skip" in vs(_ctx(_perf("organ")), "performance", _params("performance.velocity_shape"))
    assert "skip" not in vs(_ctx(_perf("piano")), "performance", _params("performance.velocity_shape"))
    # a role alias counts: a track declared `voice` is a vocal lead
    assert MU.family_of(_ctx(_perf("polysynth", role="voice")), "lead") == "synth"
    assert _ctx(_perf("vox2", role="voice")).lead_tracks() == ["lead"]


def test_role_vocabulary():
    import clarity as CL
    roles, aliases = CL.role_vocabulary()
    assert {"lead", "keys", "perc", "bells"} <= roles and aliases["comp"] == "keys" and aliases["ride"] == "cymbals"
    assert set(aliases.values()) <= roles
    em, _ = CL.load_eqmap("jazz")
    assert em["roles"]["comp"] == em["roles"]["keys"] and "guitar|keys|piano|ep|comp|chords" in em["core"]
    import mixbus
    assert mixbus.role_eq("jazz", "comp") == mixbus.role_eq("jazz", "keys") != []
    rd = _fn("palette.roles_declared")

    def run(roles_, **p):
        L = _layers(mix={"genre": "jazz"})
        L["palette"]["tracks"] = {f"t{i}": {"inst": {"type": "piano"}, "role": r} for i, r in enumerate(roles_)}
        return rd(_ctx(L), "palette", dict(_params("palette.roles_declared"), **p))
    assert not run(["lead", "comp", "bass", "ride"])["fail"] and not run(["lead", "comp"]).get("soft")
    r = run(["lead", "perc"])                                 # in the vocabulary, no row in the jazz map: a warn
    assert not r["fail"] and r["soft"]
    assert run(["lead", "tenor_sax"])["fail"]                 # a pool slot is not a role
    assert not run(["lead", "horn"], extra=["horn"])["fail"]
    assert run(["lead", None])["fail"]
    assert run(["lead", "sub"], forbidden=["sub", "808"])["fail"]
    assert run(["bass", "bass"], counts={"bass": 1})["fail"] and not run(["bass"], counts={"bass": 1})["fail"]
    assert run(["lead", "piano"], forbidden=["keys"])["fail"]  # an alias is its role


def test_brief_metre_and_tempo_plan():
    bf = _fn("brief.fields")
    base = dict(jazz_layers()["brief"])

    def items(**kw):
        r = bf(_ctx({"brief": dict(base, **kw)}), "brief", _params("brief.fields"))
        return [i for i in r.get("items") or [] if "metre" in i or "tempo_plan" in i]
    assert items() == []
    assert items(metre="6/8", tempo_plan={"opening": "none", "dance_start": 120, "dance_end": 132}) == []
    assert items(metre={"sig": "7/16", "grouping": [2, 2, 3]}) == []
    assert items(tempo_plan=[{"part": "doina", "free": True}, {"part": "dance", "bpm": 126, "metre": "2/4"}]) == []
    assert len(items(metre="waltz")) == 1 and len(items(metre="7/8 (3+3)")) == 1
    assert len(items(tempo_plan={"dance": "fast"})) == 1 and len(items(tempo_plan={})) == 1
    assert len(items(tempo_plan={"dance": {"bpm": 120, "metre": "x"}})) == 1
    r = bf(_ctx({"brief": dict(base, metre="5/4")}), "brief", dict(_params("brief.fields"), metres=["3/4", "6/8"]))
    assert any("5/4" in i for i in r["items"])
    assert LY.validate_layer("brief", dict(base, metre="3/4", tempo_plan={"a": 90})) == []


def test_brief_port_keeps():
    # brief.general.R17: an essence port names at least one element it keeps; a composition port need not
    bf = _fn("brief.fields")
    base = dict(jazz_layers()["brief"])

    def items(port):
        r = bf(_ctx({"brief": dict(base, port=port)}), "brief", _params("brief.fields"))
        return [i for i in r.get("items") or [] if "port" in i]
    assert len(items({"mode": "essence", "keeps": []})) == 1
    assert len(items({"mode": "essence", "keeps": ["  "]})) == 1
    assert items({"mode": "essence", "keeps": ["the falling hook"]}) == []
    assert items({"mode": "composition", "locked": ["song"]}) == []


def test_genre_brief_keys():
    import v2.workflow as W
    wf = W.load("jazz_swing_combo")
    assert W.brief_keys(wf) == W.brief_keys(None) == {} or isinstance(W.brief_keys(wf), dict)
    orig = W.load
    W.load = lambda g: dict(orig("jazz_swing_combo"), brief_keys={"pocket": "brief.hiphop.R1"})
    try:
        b = {"genre": "x", "lead_mode": "instrument", "pocket": "laid back"}
        assert LY.validate_layer("brief", b) == []
        assert LY.validate_layer("brief", dict(b, genre=None)) != []  # without the genre it is not allowed
        bad = dict(orig("jazz_swing_combo"), brief_keys={"tracks": "x", "pocket": ""})
        errs = W.validate(bad)
        assert any("tracks" in e for e in errs) and any("pocket" in e for e in errs), errs
    finally:
        W.load = orig


def test_calibrated_checks():
    # groove.roll_rate: a clap faster than sixteenths is an error, a snare roll a warn (sessions 019, 020, 022)
    def roll(track):
        L = _layers(groove={"patterns": {"g": {"bars": 1, track: "x" * 32}}},
                    form={"arrangement": [{"name": "a", "bars": 4, "play": ["g"]}]})
        return _fn("groove.roll_rate")(_ctx(L), "groove", _params("groove.roll_rate"))
    assert roll("clap")["fail"]
    r = roll("snare")
    assert not r["fail"] and r["soft"]
    # performance.timing_feel: an SD under the floor passes with a declared placement (docs: "or a declared
    # constant placement"); thresholds from base.json
    P = _params("performance.timing_feel")
    assert P["placement_min_ms"] == 1.0 and _params("performance.velocity_shape")["range"] == 0.05
    L = _perf("sax", notes=" ".join(f"{i * 4}:C5:3" for i in range(32)))
    assert _fn("performance.timing_feel")(_ctx(L), "performance", P)["fail"]              # dead on the grid
    L["performance"] = {"tracks": {"lead": {"push_ms": 20}}}
    r = _fn("performance.timing_feel")(_ctx(L), "performance", dict(P, autocorr=-1))
    assert not r["fail"], r


def test_timing_feel_counts_articulate_shifts():
    """031 G6: a lead written behind note by note (articulate shifts, push_ms 0) reads that placement."""
    P = _params("performance.timing_feel")
    L = _perf("sax", notes=" ".join(f"{i * 4}:C5:3" for i in range(32)))
    # 120 bpm: a 16th is 125 ms; shifts of 0.08 and 0.16 steps are +10 and +20 ms, mean +15 ms
    L["performance"] = {"articulate": {"m": {"lead": {str(i * 4): {"shift": 0.08 if i % 2 else 0.16}
                                                      for i in range(32)}}}}
    r = _fn("performance.timing_feel")(_ctx(L), "performance", dict(P, autocorr=-1, placement_ms=[10, 20]))
    assert abs(r["value"]["placement_ms"] - 15) < 1.5 and not r["fail"], r


def test_timing_feel_allows_paraphrase_moves():
    """037: in a section marked paraphrase a note moved by up to a beat is a new place, not loose timing; the same
    move in a plain section, or one past a beat, still fails."""
    P = dict(_params("performance.timing_feel"), autocorr=-1, placement_ms=[10, 30])

    def run(steps, **perf_marks):
        L = _perf("sax", notes=" ".join(f"{i * 4}:C5:3" for i in range(32)))
        L["performance"] = {"tracks": {"lead": {"push_ms": 20}},
                            "articulate": {"m": {"lead": {"16": {"shift": steps}, "48": {"shift": steps}}}}}
        if perf_marks:
            L["performance"]["marks"] = perf_marks
        return L, _fn("performance.timing_feel")(_ctx(L), "performance", P)
    L, r = run(2)
    assert r["fail"], r
    secs = [e["name"] for e in L["form"]["arrangement"]]
    _, r = run(2, paraphrase=secs)
    assert not r["fail"] and r["value"]["paraphrase_moves"] == 2 and abs(r["value"]["placement_ms"] - 20) < 1.5, r
    L["form"].setdefault("marks", {})["sections"] = {k: {"statement": "paraphrase"} for k in secs}
    r = _fn("performance.timing_feel")(_ctx(L), "performance", P)
    assert not r["fail"], r
    _, r = run(6, paraphrase=secs)      # 750 ms at 120 bpm: past a beat
    assert r["fail"], r


# ---------------------------------------------------------------- holistic, on a synthetic snapshot
def test_holistic_budget_and_cause():
    tmp = tempfile.mkdtemp(prefix="checks-hol-")
    try:
        L = jazz_layers()
        snap = os.path.join(tmp, ".v2", "snap", "project")
        os.makedirs(snap)
        LY.write_layers(snap, L)
        json.dump({"blocks": []}, open(os.path.join(tmp, ".v2", "snap", "ledger.json"), "w"))
        json.dump({"files": {}, "blocks": [], "at": "2026-11-30T00:00:00Z"},
                  open(os.path.join(tmp, ".v2", "snap", "manifest.json"), "w"))
        L2 = copy.deepcopy(L)
        L2["mix"]["tracks"][next(iter(L2["mix"]["tracks"]))]["gain_db"] = -7.5
        ctx = Ctx(tmp, unit="holistic", steps=["holistic"], layers=L2, genre="jazz_swing_combo")
        b = RG.get("holistic.change_budget").fn(ctx, "holistic", {"layers": 3, "events": 0.05, "params": 0.1})
        assert not b["fail"] and b["value"]["layers"] == 1
        c = RG.get("holistic.change_has_cause").fn(ctx, "holistic", {})
        assert c["fail"]  # no change record
        L2["mix"].setdefault("marks", {})["changes"] = [{"item": "mix.level_budget", "what": "gain", "before": 0,
                                                         "after": -7.5}]
        ctx = Ctx(tmp, unit="holistic", steps=["holistic"], layers=L2, genre="jazz_swing_combo")
        ctx._once("scorecard", lambda: None)
        c = RG.get("holistic.change_has_cause").fn(ctx, "holistic", {})
        assert c["fail"]  # the item was not open before the pass

        def cause(rec):
            L2["mix"]["marks"]["changes"] = [rec]
            ctx = Ctx(tmp, unit="holistic", steps=["holistic"], layers=L2, genre="jazz_swing_combo")
            ctx._once("sc", lambda: {"entries": [{"kind": "check", "id": "mix.level_budget", "result": "fail",
                                                         "at": "2026-11-29T00:00:00Z"}]})
            return RG.get("holistic.change_has_cause").fn(ctx, "holistic", {})
        rec = {"layer": "mix", "item": "mix.level_budget", "what": "gain", "before": 0, "after": -7.5}
        assert not cause(rec)["fail"], cause(rec)
        r = cause({k: v for k, v in rec.items() if k != "layer"})   # 028 review: the record must name its layer
        assert r["fail"] and "names no layer" in r["items"][0], r
        r = cause(dict(rec, layer="melody"))
        assert r["fail"] and "names layer 'melody'" in r["items"][0], r
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def test_holistic_budget_counts_a_device_once():
    """031 G8: removing one 65-point ride from a detail layer of ten devices is 10% of its parameters, not the
    share of the curve's points."""
    from checks import holistic as HO
    ride = [0] * 63 + [6.0, 12.0]
    secs = {f"s{i}": {"auto": {"organ": {"gain_db": [0, -3, 0]}}} for i in range(8)}
    secs["s8"] = {"auto": {"return:throw": {"gain_db": ride}}, "exit": {"cut": {"tracks": ["kick", "bass"],
                                                                                "beats": 1}}}
    before = {"sections": secs}
    after = copy.deepcopy(before)
    del after["sections"]["s8"]["auto"]
    share, n = HO._share_params(before, after)
    assert n == 10 and abs(share - 0.1) < 1e-9, (share, n)


# ---------------------------------------------------------------- views
def test_views_without_render():
    tmp = tempfile.mkdtemp(prefix="checks-views-")
    try:
        L = jazz_layers()
        for step in ("harmony", "melody", "groove", "form", "mix"):
            res = VW.run(tmp, step, layers=L, genre="jazz_swing_combo", out=os.path.join(tmp, step), png=True)
            assert set(res) == set(VW.views_for(step, "jazz_swing_combo"))
            for n, v in res.items():
                data = json.load(open(v["json"]))
                assert "error" not in data, (step, n, data)
                if VW.VIEWS[n][1] == ("layers",):
                    assert v["png"] and os.path.exists(v["png"]), (step, n)
                else:
                    assert data.get("needs") == "render", (step, n)
        assert json.load(open(os.path.join(tmp, "harmony", "chord_chart.json")))["distinct"] > 3
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


# ---------------------------------------------------------------- step-end wiring
def test_step_end_runs_checks():
    tmp = tempfile.mkdtemp(prefix="checks-sess-")
    try:
        sdir = SS.init("990-chk", "jazz_swing_combo", root=tmp)
        L = jazz_layers()
        SS.step_begin(sdir, "brief")
        LY.write_layers(os.path.join(sdir, "project"), {"brief": L["brief"]})
        from v2 import ledger as LG
        P = SS.paths(sdir)
        Lg = LG.load(P["ledger"])
        Lg["blocks"].append({"unit": "brief", "decisions": ["swing"], "locked": [], "open": [],
                             "render": {"version": None, "readout": "-"}})
        LG.save(P["ledger"], Lg)
        calls = []
        real = CK.run_unit

        def spy(*a, **k):
            calls.append(k)
            return [{"id": "t.x", "result": "fail", "severity": "error", "message": "t.x: fail, 2 against 1",
                     "value": 2, "threshold": 1}]
        CK.run_unit = spy
        try:
            rep = SS.step_end(sdir)
        finally:
            CK.run_unit = real
        assert calls and calls[0]["genre"] == "jazz_swing_combo"
        assert not rep["ok"] and "t.x: fail, 2 against 1" in rep["failures"]
        assert SS.load_state(sdir)["current"], "an error check keeps the step open"
        S = SC.load(P["scorecard"])
        assert any(e.get("id") == "t.x" and e["kind"] == "check" for e in S["entries"])
        rep = SS.step_end(sdir, checks=False)
        assert rep["ok"], rep["failures"]
        # the closed step's snapshot stays (as .v2/last) for its review's re-run, until the next step-begin
        from checks import holistic as HO
        v2, ctx = os.path.join(sdir, ".v2"), type("C", (), {"sdir": sdir})()
        assert not os.path.isdir(os.path.join(v2, "snap")) and os.path.isdir(os.path.join(v2, "last", "project"))
        assert HO.snap_dir(ctx) == os.path.join(v2, "last")
        SS.step_begin(sdir, "palette")
        assert not os.path.isdir(os.path.join(v2, "last")) and HO.snap_dir(ctx) == os.path.join(v2, "snap")
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def test_step_with_own_request_is_handed_off_on_check_fails():
    from v2 import queue as QU
    tmp = tempfile.mkdtemp(prefix="checks-sess-")
    try:
        sdir = SS.init("991-hand", "jazz_swing_combo", root=tmp)
        L = jazz_layers()
        st = SS.load_state(sdir)
        st["steps_run"] = [{"unit": "brief", "result": "pass"}]
        SS.save_state(sdir, st)
        SS.step_begin(sdir, "palette")
        LY.write_layers(os.path.join(sdir, "project"), {"brief": L["brief"], "palette": L["palette"]})
        from v2 import ledger as LG
        P = SS.paths(sdir)
        Lg = LG.load(P["ledger"])
        Lg["blocks"].append({"unit": "palette", "decisions": ["x"], "locked": [], "open": [],
                             "render": {"version": None, "readout": "-"}})
        LG.save(P["ledger"], Lg)
        real = CK.run_unit
        CK.run_unit = lambda *a, **k: [{"id": "t.x", "result": "fail", "severity": "error", "message": "t.x: fail"}]
        try:
            assert not SS.step_end(sdir).get("handed_off"), "no request: the step stays open"
            r = QU.request(sdir, "palette", "brief", "spec", "why")
            assert r["status"] == "queued"
            rep = SS.step_end(sdir)
        finally:
            CK.run_unit = real
        assert rep["handed_off"] == r["request"]["id"] and not rep["ok"]
        st = SS.load_state(sdir)
        assert st["current"] is None and st["steps_run"][-1]["result"] == "handed_off"
        assert "palette" not in SS.passed_units(st)
        assert QU.next_action(sdir)["unit"] == "brief"
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


# ---------------------------------------------------------------- docs lint, on a synthetic docs tree
def test_docs_lint_synthetic():
    import docs_lint as DL
    tmp = tempfile.mkdtemp(prefix="docs-lint-")
    saved = (DL.STEPS_DIR, DL.GENRES_DIR, DL.ENGINE_GENRES, DL.LOCK)
    try:
        st, gd, eg = os.path.join(tmp, "steps"), os.path.join(tmp, "genres"), os.path.join(tmp, "eg")
        for d in (os.path.join(st, "review"), os.path.join(gd, "gx", "review"), os.path.join(eg, "gx")):
            os.makedirs(d)
        open(os.path.join(st, "harmony.md"), "w").write(
            "# Harmony\n\n## Rules\n\n"
            "- **harmony.general.R1** [judge] A home. *Source:* x.\n"
            "- **harmony.general.R2** [judge] Ends arrive. *Source:* x.\n"
            "- **harmony.general.R3** [tool] Rhythm. *Check:* `harmony.rhythm`. *Source:* x.\n"
            "- **harmony.general.R4** [tool] Missing. *Check:* `harmony.nope`. *Source:* x.\n"
            "- **harmony.general.R5** [guide] Taste.\n"
            "- **harmony.general.R6** [guide] [judge] Two tags.\n"
            "- **melody.general.R1** [guide] Wrong file.\n")
        open(os.path.join(st, "review", "harmony.md"), "w").write(
            "## Goals\n\n- `harmony.general.R1` **A home.**\n- `harmony.general.R5` **Taste.**\n")
        open(os.path.join(gd, "gx", "harmony.md"), "w").write(
            "# gx Harmony\n\n## Shared rules, overridden\n\n- harmony.general.R3: off. Reason: none needed.\n"
            "- harmony.general.R2: narrower here.\n")
        open(os.path.join(gd, "gx", "reference.md"), "w").write("- **anything.goes.R1** [tool] not a rule file\n")
        open(os.path.join(gd, "gx", "anthem.md"), "w").write("notes\n")
        json.dump({"extends": "base", "checks": {}}, open(os.path.join(eg, "gx", "checks.json"), "w"))
        DL.STEPS_DIR, DL.GENRES_DIR, DL.ENGINE_GENRES, DL.LOCK = st, gd, eg, os.path.join(tmp, "lock.json")
        saved_cf = CF.GENRES
        CF.GENRES = eg
        try:
            L, rules = DL.run()
            kinds = sorted({(e["kind"], e["msg"].split(" ")[0].strip(":")) for e in L.errors})
            DL.run(update_lock=True)
            L2, _ = DL.run()
            open(os.path.join(st, "harmony.md"), "a").write("")
            txt = open(os.path.join(st, "harmony.md")).read().replace("A home.", "A home, stated.")
            open(os.path.join(st, "harmony.md"), "w").write(txt)
            L3, _ = DL.run()
        finally:
            CF.GENRES = saved_cf
        want = {("goal.missing", "harmony.general.R2"), ("goal.cites", "goal"), ("tool.check", "harmony.general.R4"),
                ("rule.tag", "harmony.general.R6"), ("rule.id", "melody.general.R1"), ("override", "harmony.general.R2"),
                ("override.off", "harmony.general.R3"), ("goal.drift", "no")}
        assert want <= set(kinds), kinds
        assert "anything.goes.R1" not in rules
        assert not [e for e in L2.errors if e["kind"] == "goal.drift"]
        assert [e for e in L3.errors if e["kind"] == "goal.drift" and "harmony.general.R1" in e["msg"]]
    finally:
        DL.STEPS_DIR, DL.GENRES_DIR, DL.ENGINE_GENRES, DL.LOCK = saved
        shutil.rmtree(tmp, ignore_errors=True)


if __name__ == "__main__":
    fails = 0
    for name, fn in sorted(globals().items()):
        if name.startswith("test_") and callable(fn):
            try:
                fn()
                print(f"PASS {name}")
            except Exception as e:  # noqa: BLE001
                fails += 1
                print(f"FAIL {name}: {type(e).__name__}: {e}")
    sys.exit(1 if fails else 0)


def test_tempo_by_class():
    """brief.in_genre_range picks the band of the brief's tempo class (constraints line), not any class's band."""
    from checks import music as MU

    class C:
        genre_cfg = {}

        def __init__(self, b):
            self.b = b

        def layer(self, name):
            return self.b

    p = CF.effective("brief.in_genre_range", "brief", "jazz_swing_combo")["params"]
    fails = lambda b: MU.brief_in_genre_range(C(b), "brief", p)["fail"]  # noqa: E731
    assert not fails({"proposed": {"bpm": 116}, "constraints": ["tempo_class: medium"]})
    assert fails({"proposed": {"bpm": 75}, "constraints": ["tempo_class: medium"]})
    assert not fails({"proposed": {"bpm": 75}, "constraints": ["tempo_class: ballad"]})
    assert fails({"proposed": {"bpm": 116}, "constraints": ["tempo_class: up"]})
    assert not fails({"proposed": {"bpm": 116}})  # no class: the default (medium)


def test_raise_never_passes_and_empty_project_skips_audio():
    base = _base(**{k: {} for k in _fns()})
    base["checks"]["t.warnraise"] = {"steps": ["s"], "severity": "warn", "params": {}}
    fns = dict(_fns(), **{"t.warnraise": _fns()["t.raise"]})
    with Synthetic(base, {"extends": "base"}, fns):
        ctx = Ctx(None, unit="s", steps=["s"], layers={}, genre="g")
        assert CK.run_one(ctx, "t.warnraise", "s")["result"] == "warn"   # a raise under warn severity is a warn
        cast = {"palette": {"tracks": {"bass": {"inst": "upright", "role": "bass"}}}}   # Palette: a cast, no notes
        ctx = Ctx(None, unit="s", steps=["s"], layers=cast, genre="g")
        r = CK.run_one(ctx, "t.audio", "s")
        assert r["result"] == "skip" and "no notes" in r["note"], r


def test_colour_share_before_form():
    """Harmony runs before Form: with no arrangement the check reads the charts themselves."""
    L = {"harmony": {"bpm": 116, "key": "F major", "charts": {"A": "Fmaj7 Gm7 C7 F", "B": "Bb6 C9"}}}
    ctx = Ctx(None, unit="harmony", steps=["harmony"], layers=L, genre="jazz_swing_combo")
    r = RG.get("harmony.colour_share").fn(ctx, "harmony", {"share": 0.8})
    assert abs(r["value"] - 5 / 6) < 0.01, r
    assert r["items"] == ["F"] and r["fail"] is False, r


def test_chord_fit_implied_fifth_and_bank_range():
    """A chord spelled without its fifth (7b9, 9) still has it; an altered fifth does not. A bank inst's role finds
    its pool entry, so melody.range has a range to check against."""
    from checks import music as MU
    import hand
    pc = lambda sym: MU._allowed_pcs(dict(zip(("root", "ivs", "bass"), hand.parse_chord(sym)), sym=sym))  # noqa: E731
    assert 9 in pc("D7b9") and 9 in pc("D9")          # A over D7b9 / D9: the fifth
    assert 9 not in pc("D7b13") and 9 not in pc("Daug") and 8 in pc("Ddim")

    class C:
        genre = "jazz_swing_combo"
        tracks = {"g": {"role": "lead", "inst": {"type": "bank", "role": "archtop_guitar"}}}
    assert MU._pool_range(C(), "g") is not None


def test_chorus_grid_split_chorus():
    """A chorus split into named parts passes when its parts cover the form in order; a lone middle part fails."""
    def run(rows):
        arr = [{"name": n, "bars": b, "play": []} for n, b, _ in rows]
        sec = {n: {"chorus": c} for n, _, c in rows if c}
        L = {"harmony": {"bpm": 116, "key": "F major", "charts": {"A": "F:128"},
                         "marks": {"chorus_form": {"form": "AABA", "bars": 32}}},
             "form": {"arrangement": arr, "marks": {"sections": sec}}}
        ctx = Ctx(None, unit="form", steps=["form"], layers=L, genre="jazz_swing_combo")
        return RG.get("form.chorus_grid").fn(ctx, "form", {"share": 1.0})
    head = [("head_A1", 8, {"n": 1, "covers": "A"}), ("head_A2", 8, {"n": 1, "covers": "A"}),
            ("head_B", 8, {"n": 1, "covers": "B"}), ("head_A3", 8, {"n": 1, "covers": "A"})]
    out = [("valley", 16, {"n": 2, "covers": "AA"}), ("out_B", 8, {"n": 2, "covers": "B"}),
           ("out_A3", 8, {"n": 2, "covers": "A"})]
    r = run(head + out)
    assert r["fail"] is False and not r.get("items"), r
    r = run([("solo", 32, {"n": 1, "covers": "AABA"}), ("lone_B", 8, {"n": 2, "covers": "B"})])
    assert r["fail"] is True and r["items"] == ["lone_B: chorus 2 covers B, not whole sections of AABA in order"], r


def test_clarity_silent_span():
    """A span where nothing sounds reports so instead of crashing (Form runs before most parts exist)."""
    import clarity as CL
    import numpy as np
    z = np.zeros((28, 40), dtype=np.float32)
    for stems in ({}, {"guitar": z, "bass": z}):
        r = CL.analyse(stems, {}, np.zeros(1000, dtype=np.float32), None, None, False)
        assert r["sounding"] == [] and r["stems"] == [] and r["flags"], r
        CL.report(dict(r, section="x", start_s=0, end_s=1, peak=False, seconds=0))


def test_failed_listen_is_not_trusted_from_cache():
    import tempfile
    import checks.ctx as CX
    d = tempfile.mkdtemp()
    f = os.path.join(d, "done.json")
    json.dump({"rc": 1, "stdout": "", "stderr": "boom"}, open(f, "w"))
    assert CX._cached_rc(f) == 1
    json.dump({"rc": 0, "stdout": "", "stderr": ""}, open(f, "w"))
    assert CX._cached_rc(f) == 0
    assert CX._cached_rc(os.path.join(d, "missing.json")) is None


def test_parts_clarity_judges_own_stems_and_waits_for_pending(monkeypatch):
    """At Parts, a stem another step wrote is a note for its owner, and an empty role where a later step still owes
    a pattern waits for it (pilot 028: the hat under the brush tap, the lead of the solo)."""
    import checks.audio as AU
    L = _layers(form={"arrangement": [{"name": "solo", "bars": 4, "play": ["solo_lead", "solo_bass", "solo_kit"]}]},
                groove={"patterns": {"solo_kit": {"bars": 4, "snare": []}}},
                parts={"patterns": {"solo_bass": {"bars": 4, "bass": []}}})
    c = _ctx(L)
    c.steps = ["parts"]
    assert c.pending_plays("solo") == ["solo_lead"]
    assert c.track_layers("solo") == {"snare": {"groove"}, "bass": {"parts"}}
    cl = {"sections": [{"section": "solo", "peak": True, "flags": ["role empty in a peak section: lead"],
                        "stems": [{"name": "snare", "masked": 0.97, "role": "snare"},
                                  {"name": "bass", "masked": 0.2, "role": "bass"}]}]}
    monkeypatch.setattr(AU, "clarity", lambda ctx: (cl, {}))
    monkeypatch.setattr(AU, "need", lambda ctx: None)
    p = _params("clarity.masked_share", own_only=True)
    r = _fn("clarity.masked_share")(c, "parts", p)
    assert not r["fail"] and any("written by groove" in i for i in r["items"]), r
    cl["sections"][0]["stems"][1]["masked"] = 0.95
    assert _fn("clarity.masked_share")(c, "parts", p)["fail"]
    r = _fn("clarity.role_empty")(c, "parts", {"core": None})
    assert not r["fail"] and "pending: solo_lead" in r["items"][0], r
    L["form"]["arrangement"][0]["play"] = ["solo_bass", "solo_kit"]
    assert _fn("clarity.role_empty")(_ctx(L), "mix", {"core": None})["fail"]
    L["form"]["marks"] = {"sections": {"solo": {"lead": "none"}}}   # declared without a lead: not empty
    cl["sections"][0]["flags"] = ["role empty in a peak section: vocal|lead|voice"]
    assert not _fn("clarity.role_empty")(_ctx(L), "mix", {"core": None})["fail"]
    cl["sections"][0]["flags"] = ["role empty in a peak section: bass|808"]
    assert _fn("clarity.role_empty")(_ctx(L), "mix", {"core": None})["fail"]


def test_role_empty_reads_the_form_soloist(monkeypatch):
    """A section the form gives to a soloist (028's valley: `lead: comp`, `soloist: piano`, the guitar lead resting)
    has its lead role filled by the soloist; with the soloist silent it fails even if the head's lead sounds."""
    import checks.audio as AU
    L = _layers(form={"arrangement": [{"name": "valley", "bars": 4, "play": []}],
                      "marks": {"sections": {"valley": {"lead": "comp", "soloist": "kokle"}}}})
    L["palette"]["tracks"]["kokle"]["role"] = "keys"   # the comper
    stems = [{"name": "kokle", "role": "keys"}, {"name": "bass", "role": "bass"}]
    cl = {"sections": [{"section": "valley", "peak": True, "stems": stems,
                        "flags": ["role empty in a peak section: lead"]}]}
    monkeypatch.setattr(AU, "clarity", lambda ctx: (cl, {}))
    monkeypatch.setattr(AU, "need", lambda ctx: None)
    for core in (None, ["lead", "bass"]):
        r = _fn("clarity.role_empty")(_ctx(L), "mix", {"core": core})
        assert not r["fail"], (core, r)
    cl["sections"][0]["stems"] = [{"name": "lead", "role": "lead"}, {"name": "bass", "role": "bass"}]
    cl["sections"][0]["flags"] = []
    r = _fn("clarity.role_empty")(_ctx(L), "mix", {"core": ["lead", "bass"]})
    assert r["fail"] and "soloist kokle does not sound" in r["items"][0], r
    del L["form"]["marks"]["sections"]["valley"]["soloist"]   # `lead: comp` alone names the comper
    cl["sections"][0]["stems"] = stems
    assert AU.section_soloists(_ctx(L), "valley") == ["kokle"]
    assert not _fn("clarity.role_empty")(_ctx(L), "mix", {"core": ["lead", "bass"]})["fail"]


def test_chord_timeline_from_chorus_letters():
    """A section mapped only by chorus letters plays harmony's chorus_form charts; a split chorus picks its place."""
    ch = {"A1": "C:64", "A2": "F:64", "B": "G:64", "A3": "Am:64", "intro": "Dm:32 G:32"}
    L = _layers(harmony={"charts": ch, "marks": {"chorus_form": {"form": "AABA", "bars": 16, "charts": ["A1", "A2", "B", "A3"]}}},
                form={"arrangement": [{"name": n, "bars": b, "play": []} for n, b in
                                      (("intro", 4), ("solo", 16), ("valley", 8), ("out_B", 4), ("out_A3", 4), ("end", 2))],
                      "marks": {"sections": {"solo": {"chorus": {"n": 2, "covers": "AABA"}},
                                             "valley": {"chorus": {"n": 3, "covers": "AA"}},
                                             "out_B": {"chorus": {"n": 3, "covers": "B"}},
                                             "out_A3": {"chorus": {"n": 3, "covers": "A"}}}}})
    tl = _ctx(L).chord_timeline()
    by = {}
    for x in tl:
        by.setdefault(x["sec"], []).append(x["sym"])
    assert by["intro"] == ["Dm", "G"] and by["solo"] == ["C", "F", "G", "Am"]
    assert by["valley"] == ["C", "F"] and by["out_B"] == ["G"] and by["out_A3"] == ["Am"]
    assert "end" not in by


def test_mix_trial_master_reads_the_master_limits(monkeypatch, tmp_path):
    """mix.trial_master runs the genre's master chain on the premaster (engine/master.py --trial) and judges it with
    the master step's thresholds: a premaster with no low end and sparse loud spikes puts the master EQ at its limit
    below 100 Hz (master.eq_at_limit is an error: fail) and makes the limiter work far past jazz's 6 dB."""
    import numpy as np
    import soundfile as sf
    from scipy import signal
    monkeypatch.setenv("SPECTRE_CHECKS_NO_WAIT", "1")   # a 12 s trial: a light job
    sr, n = 44100, 12 * 44100
    rng = np.random.default_rng(3)
    x = signal.sosfilt(signal.butter(4, 400, "high", fs=sr, output="sos"), rng.standard_normal(n)) * 0.01
    x[::sr // 2] += 0.9                                  # a spike every half second
    pm = tmp_path / "v001.premaster.wav"
    sf.write(str(pm), np.stack([x, x]).T.astype(np.float32), sr)
    L = jazz_layers()
    c = Ctx(str(tmp_path), layers=L, genre="jazz_swing_combo")
    c.c["render"] = {"ver": "v001", "wav": str(pm), "premaster": str(pm), "meta": "", "project": ""}
    assert "mix.trial_master" in CF.ids_for(["mix"], "jazz_swing_combo")
    p = CF.effective("mix.trial_master", "mix", "jazz_swing_combo")["params"]
    r = RG.get("mix.trial_master").fn(c, "mix", p)
    assert r["fail"], r
    assert any(float(b) < 100 for b in r["value"]["eq_at_limit"]), r
    assert r["value"]["limiter_gr_db"] > 6 and r["threshold"]["limiter_max_db"] == 6, r
    assert "jazz" in r["note"] and os.path.isdir(tmp_path / ".v2" / "checks" / "v001" / "trial_master")
    # the release's overrides reach the trial: the master layer's -20 LUFS is quieter, so the limiter works less
    L2 = copy.deepcopy(L)
    L2["master"] = {"release": {"genre": "jazz", "lufs": -20.0}}
    c2 = Ctx(str(tmp_path), layers=L2, genre="jazz_swing_combo")
    c2.c["render"] = c.c["render"]
    r2 = RG.get("mix.trial_master").fn(c2, "mix", p)
    assert "lufs" in r2["note"] and abs(r2["value"]["lufs"] + 20) < 0.5, r2
    assert r2["value"]["limiter_gr_db"] < r["value"]["limiter_gr_db"] - 3, (r, r2)


def _top_burst_premaster(cut_db, burst_db, dur=24, seed=5):
    """A tone complex on the jazz_combo target (12 partials per third octave, so the 4-16 kHz content is tonal, not
    hiss), its 5-11 kHz `cut_db` under the target for the whole track (the master's EQ boosts it, capped at +2 dB),
    and a 3 s burst at 6-9 s that lifts the 6-10.5 kHz bands by `burst_db`: a loudest-hiss moment on a phone."""
    import numpy as np
    from scipy.ndimage import uniform_filter1d
    import master as MA
    sr, n = 44100, dur * 44100
    rng = np.random.default_rng(seed)
    t = np.arange(n) / sr
    body, burst = np.zeros(n), np.zeros(n)
    for f, g in zip(MA.THIRD, MA.target_curve(MA.THIRD, "jazz_combo")):
        if f < 30 or f > 14000:
            continue
        a = 10 ** ((g - (cut_db if 5000 <= f <= 11000 else 0)) / 20) / np.sqrt(12)
        for fr in f * 2 ** rng.uniform(-1 / 6, 1 / 6, 12):
            body += a * np.sin(2 * np.pi * fr * t + rng.uniform(0, 6.3))
        if 6000 <= f <= 10500:
            for fr in f * 2 ** rng.uniform(-1 / 6, 1 / 6, 12):
                burst += a * np.sin(2 * np.pi * fr * t + rng.uniform(0, 6.3))
    env = uniform_filter1d(((t >= 6) & (t < 9)).astype(float), 2205)
    x = body + burst * env * np.sqrt(10 ** (burst_db / 10) - 1)
    x = x / np.abs(x).max() * 0.5
    return np.stack([x, x])


def _window_premaster(cut_db, bump_db, dur=16, seed=5, target="gameloop_ref"):
    """A tone complex on `target` (12 partials per third octave), its 2-5 kHz third octaves `cut_db` under the curve and
    its 630-800 Hz ones `bump_db` over it, with a slow swell: 032's v020 in miniature (630/800 Hz high, 4 kHz low)."""
    import numpy as np
    import master as MA
    sr, n = 44100, dur * 44100
    rng = np.random.default_rng(seed)
    t = np.arange(n) / sr
    body = np.zeros(n)
    for f, g in zip(MA.THIRD, MA.target_curve(MA.THIRD, target)):
        if f < 30 or f > 14000:
            continue
        d = (-cut_db if 2000 <= f <= 5000 else 0) + (bump_db if 600 <= f <= 850 else 0)
        a = 10 ** ((g + d) / 20) / np.sqrt(12)
        for fr in f * 2 ** rng.uniform(-1 / 6, 1 / 6, 12):
            body += a * np.sin(2 * np.pi * fr * t + rng.uniform(0, 6.3))
    x = body * (1 + 0.5 * np.sin(2 * np.pi * 0.25 * t))
    x = x / np.abs(x).max() * 0.3
    return np.stack([x, x * 0.9])


def test_trial_master_runs_the_closed_loop_to_the_end():
    """032 retro G6 (a): the trial capped the closed EQ loop at one run while the master runs it up to four times; on a
    premaster 4 dB under the target at 2-5 kHz with 630-800 Hz 6 dB over it, one run left 2-4 kHz at +3.5 dB (no band
    at the limit) and the master took them to +4.0 (master.eq_at_limit fails). The trial now equals the master."""
    import master as MA
    x = _window_premaster(4, 6)
    t = MA.trial(x, "game_loop", "folk_orchestral", no_boost_hz=[])   # without G7's window rule, to see the loop
    rep = {}
    MA.master(x, -16.0, -1.0, 100.0, 0.4, 0.2, rep, "gameloop_ref", "game_loop", phone=False, max_low_boost=0.0,
              dynamics="keep")
    assert t["eq_db"] == rep["eq_db"], (t["eq_db"], rep["eq_db"])
    assert "4000" in t["eq_at_limit"], t["eq_at_limit"]


def test_target_dev_lays_the_target_where_the_master_does(monkeypatch):
    """032 retro G6 (b): the mix laid the target at the 1 kHz third octave, the master at the mean of 500 Hz-2 kHz;
    with 630/800 Hz at +7.0/+4.5 dB the mix read the 2-5 kHz window at 0.0 dB while the master saw it 1.6 dB lower.
    The check now uses the master's reference (engine/master.py ref_offset)."""
    import numpy as np
    import master as MA
    from checks import audio as AU
    TH = MA.THIRD
    tb = np.zeros(len(TH))
    tb[TH == 630], tb[TH == 800] = 7.0, 4.5
    monkeypatch.setattr(AU, "need", lambda ctx: None)
    monkeypatch.setattr(AU, "audio", lambda ctx, which: np.zeros((2, 100)))
    monkeypatch.setattr(MA, "third_octave", lambda x: tb.copy())
    monkeypatch.setattr(MA, "target_curve", lambda th, t: np.zeros(len(TH)))
    L = jazz_layers()
    L["master"] = {"release": {"genre": "game_loop", "strand": "folk_orchestral"}}
    c = Ctx(None, layers=L, genre="game_loop")
    p = CF.effective("spectrum.target_dev", "mix", "game_loop")["params"]
    r = RG.get("spectrum.target_dev").fn(c, "mix", dict(p, window_db=[-1, 1]))
    assert r["value"]["window"] == -1.6, r
    assert r["fail"] and any("2000-5000 Hz" in i for i in r["items"]), r
    assert "500 Hz-2 kHz" in r["note"], r


def test_trial_master_of_032_v020_reads_4k_at_the_limit():
    """032 retro G6: v020's premaster passed mix.trial_master with 4 kHz at +3.4 dB; the real master put 4 kHz at
    the +4.0 limit on v021. With the closed loop run to the end the trial, with the settings 032 was mastered with
    (before the genre's no-boost window of G7: no_boost_hz=[]), reads 4000 Hz at the limit, which fails
    mix.trial_master (master.eq_at_limit, an error from 50 Hz in game_loop). Reads the session's render (renders/
    stays out of git); skipped where it is not on disk. A 5-minute master: about 75 s; run it after waitfree.sh master."""
    import pytest
    import numpy as np
    import soundfile as sf
    import master as MA
    pm = os.path.join(ROOT, "sessions", "032-two-hearts", "renders", "v020.premaster.wav")
    if not os.path.exists(pm):
        pytest.skip("032's v020 premaster is not on disk")
    x, _ = sf.read(pm, always_2d=True)
    t = MA.trial(x.T.astype(np.float64), "game_loop", "folk_orchestral", no_boost_hz=[])
    assert "4000" in t["eq_at_limit"] and t["eq_db"]["4000"] == 4.0, t["eq_db"]
    rp = os.path.join(ROOT, "sessions", "032-two-hearts", "renders", "v021.master.report.json")
    if os.path.exists(rp):   # v021 is v020's mix with one change: the master's moves above 1 kHz are the trial's
        m = json.load(open(rp))["eq_db"]
        assert all(t["eq_db"].get(k) == v for k, v in m.items() if float(k) >= 1000), (t["eq_db"], m)


def test_mix_trial_master_hears_the_phone_after_the_top_boost(monkeypatch, tmp_path):
    """029 (retro gap G1): premaster v053 passed phone.top_end at +5.0 dB (limit 6), the master's EQ boosted 5-8 kHz
    by its +2 dB cap and the master failed phone.top_end at +7.1 dB. The trial master now reports the phone check of
    its output and mix.trial_master fails on it, with the moment and the band; a premaster with room passes."""
    import numpy as np
    import soundfile as sf
    import master as MA
    from checks import master_checks as MC
    monkeypatch.setenv("SPECTRE_CHECKS_NO_WAIT", "1")   # a 24 s trial of a tone complex: a light job
    p = CF.effective("mix.trial_master", "mix", "jazz_swing_combo")["params"]
    res = {}
    for name, burst in (("hot", 13.5), ("room", 10.0)):
        x = _top_burst_premaster(8.0, burst)
        pre = MA.phone_check(x, "jazz_combo")
        assert not pre["notes"], (name, pre)        # the premaster passes phone.top_end at the mix
        d = tmp_path / name
        d.mkdir()
        pm = d / "v001.premaster.wav"
        sf.write(str(pm), x.T.astype(np.float32), 44100)
        c = Ctx(str(d), layers=jazz_layers(), genre="jazz_swing_combo")
        c.c["render"] = {"ver": "v001", "wav": str(pm), "premaster": str(pm), "meta": "", "project": ""}
        res[name] = (pre, RG.get("mix.trial_master").fn(c, "mix", p))
    pre, r = res["hot"]
    assert r["fail"], r
    assert r["value"]["phone_worst_excess_db"] > MA.PHONE_WORST_NOTE_DB >= pre["worst_window"]["air_excess_db"], r
    assert not r["value"]["eq_at_limit"] and r["value"]["limiter_gr_db"] <= 6, r   # the phone alone fails it
    it = [i for i in r["items"] if "phone" in i]
    assert it and "6-12 kHz" in it[0] and f"at {r['value']['phone_worst_s']} s" in it[0] and 5 <= r["value"]["phone_worst_s"] <= 7, r
    _, r = res["room"]
    assert not r["fail"] and not r.get("items"), r
    assert r["value"]["phone_worst_excess_db"] <= MA.PHONE_WORST_NOTE_DB, r
    # a cached trial without a phone reading (one from before it) never passes silently
    monkeypatch.setattr(MC, "trial_master", lambda ctx, g, st, ov: ({k: v for k, v in json.load(open(
        tmp_path / "room" / ".v2" / "checks" / "v001" / "trial_master" / os.listdir(
            tmp_path / "room" / ".v2" / "checks" / "v001" / "trial_master")[0])).items() if k != "phone"}, None))
    c = Ctx(str(tmp_path / "room"), layers=jazz_layers(), genre="jazz_swing_combo")
    c.c["render"] = {"ver": "v001", "premaster": str(tmp_path / "room" / "v001.premaster.wav")}
    r = RG.get("mix.trial_master").fn(c, "mix", p)
    assert r["fail"] and any("no phone reading" in i for i in r["items"]), r


def test_mp3_lands_a_margin_under_the_ceiling(tmp_path):
    """The shipped MP3 is re-measured after encoding and trimmed again until it sits MP3_MARGIN_DB under the master's
    ceiling, compared unrounded (028 shipped at -1.005 dBTP against -1.0: rounded to -1.0, it passed untrimmed)."""
    import numpy as np
    import soundfile as sf
    import master as MA
    assert MA.mp3_next_trim(-1.005, 0.0, -1.0) is not None           # the 028 case: inside the margin, trimmed
    assert MA.mp3_next_trim(-1.06, 0.0, -1.0) is None
    assert MA.mp3_next_trim(-0.5, 1.0, -1.0) is None                 # the trim is at its maximum
    sr = 44100
    t = np.arange(4 * sr) / sr
    x = np.clip(np.sin(2 * np.pi * 1000 * t), -0.5, 0.5)   # a clipped sine: its MP3 lands about 0.003 dB under -1.0
    x *= 10 ** ((-1.0 - MA.true_peak_db(np.stack([x, x]))) / 20)                         # the WAV at -1.0 dBTP
    w = tmp_path / "m.wav"
    sf.write(str(w), np.stack([x, x]).T.astype(np.float32), sr, subtype="FLOAT")
    tp, trim = MA.encode_mp3(str(w), str(tmp_path / "m.mp3"), -1.0)
    assert trim > 0 and tp <= -1.0 - MA.MP3_MARGIN_DB + 1e-3, (tp, trim)


def test_seams_rechecked_at_mix():
    """`seams.unprepared_swap` runs at Mix as well as Form and Detail: a seam a later step breaks (028: solo into
    valley, bar 69, in a genre that skips Detail) is heard before the holistic pass, at the check's own severity."""
    from v2 import library as LB
    for g in ("jazz_swing_combo", "pop_rock", None):
        assert "seams.unprepared_swap" in CF.ids_for(["mix"], g), g
        assert CF.effective("seams.unprepared_swap", "mix", g)["severity"] == "error", g
    assert "seams.unprepared_swap" in LB.step("mix")["checks"]
    assert "mix.general.R26" in CF.effective("seams.unprepared_swap", "mix")["rules"]


def test_level_budget_counts_from_the_starting_balance(tmp_path):
    """Every track reaches Mix at 0 dB (028), so `mix.level_budget` counts from the mix's starting balance: the first
    render since Mix began whose gains differ from the layers before mix, or `mix.marks.start_balance`."""
    import datetime
    import time
    from v2 import layers as LY
    began = datetime.datetime.fromtimestamp(time.time() - 60, datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    json.dump({"steps_run": [], "current": {"unit": "mix", "steps": ["mix"], "began": began}},
              open(tmp_path / "v2.json", "w"))
    L = _layers(form={"arrangement": [{"name": "a", "bars": 2, "play": []}, {"name": "b", "bars": 2, "play": []}]})

    def ctx(mix):
        L["mix"] = mix
        c = Ctx(str(tmp_path), layers=L, genre=None, wf=None)
        c.c["wf"] = None
        return c

    def run(mix):
        return _fn("mix.level_budget")(ctx(mix), "mix", {"max_db": 3})
    now = {"tracks": {"lead": {"gain_db": -5}, "bass": {"gain_db": 2}}}
    r = run(now)                                   # no render of a balance yet: the current one is the start
    assert not r.get("fail") and "starting balance" in r["note"], r
    os.makedirs(tmp_path / "renders")
    pre = LY.merge({k: v for k, v in L.items() if k != "mix"})[0]
    json.dump(pre, open(tmp_path / "renders" / "v001.project.json", "w"))          # the arrangement render
    L["mix"] = {"tracks": {"lead": {"gain_db": -4}, "bass": {"gain_db": 2}}}
    json.dump(LY.merge(L)[0], open(tmp_path / "renders" / "v002.project.json", "w"))  # the first balance
    r = run(now)
    assert not r.get("fail") and r["value"]["lead"] == 1.0 and "v002" in r["note"], r   # 5 dB from 0, 1 from the start
    L["detail"] = {"sections": {"b": {"auto": {"lead": {"gain_db": [0, -4]}}}}}      # a 4 dB ride down in b
    r = run(dict(now, marks={"start_balance": "v002"}))
    assert r.get("fail") and r["items"] == ["lead: 5.0 dB"], r                     # -9 against -4
    L["detail"] = {}
    r = run({"tracks": {"lead": {"gain_db": -9}}, "marks": {"start_balance": {"lead": -8, "bass": 0}}})
    assert not r.get("fail") and r["value"] == {"lead": 1.0, "kokle": 0, "bass": 0, "clap": 0, "snare": 0}, r


def test_peak_sections_from_declared_energy(monkeypatch):
    """Where the form declares energy for three or more sections, the clarity run's peak sections are the ones at
    the highest declared energy (`listen --clarity --peaks`), not every section within 3 dB of the loudest (028's
    flat combo counted nearly every section)."""
    import checks.audio as AU
    arr = [{"name": n, "bars": 4, "play": []} for n in ("head", "solo", "valley", "shout", "out")]
    en = {"head": 3, "solo": 4, "valley": 2, "shout": 5, "out": 3}
    L = _layers(form={"arrangement": arr, "marks": {"sections": {k: {"energy": v} for k, v in en.items()}}})
    assert AU.declared_peaks(_ctx(L)) == ["shout"]
    L["form"]["marks"]["sections"]["solo"]["energy"] = 5
    assert AU.declared_peaks(_ctx(L)) == ["solo", "shout"]
    seen = []
    c = _ctx(L)
    monkeypatch.setattr(c, "listen", lambda mode, wav=None, extra=(): seen.append(extra) or {"clarity": {}})
    AU.clarity(c)
    assert seen == [("--section", "all", "--peaks", "solo,shout")], seen
    L["form"]["marks"] = {"sections": {"head": {"energy": 3}, "solo": {"energy": 4}}}   # two: chosen by level
    assert AU.declared_peaks(_ctx(L)) is None


def test_lead_level_reads_the_comper(monkeypatch):
    """`mix.lead_level` takes the jazz combo's range (028: `range_db` null, measured by hand): the lead against the
    comper (`comp_range_db`) where both sound and no soloist is declared, and the rest range only for a voice lead
    (`range_for: "voice"`)."""
    import checks.audio as AU
    lv = {("lead",): {0: -10, 1: -10}, ("kokle",): {0: -14, 1: -30},
          ("kokle", "bass", "clap", "snare"): {0: -20, 1: -20}}
    monkeypatch.setattr(AU, "need", lambda ctx: None)
    monkeypatch.setattr(AU, "stem_env", lambda ctx, names: (tuple(names), 1) if names else (None, 1))
    monkeypatch.setattr(AU, "env_db", lambda e, hop, a, b: lv.get(e, {}).get(a))
    monkeypatch.setattr(AU, "section_spans", lambda ctx: [("head", 0, 1), ("solo", 1, 2)])
    monkeypatch.setattr(AU, "section_soloists", lambda ctx, s: ["lead"] if s == "solo" else None)
    c = _ctx(_layers())
    monkeypatch.setattr(c, "meta", lambda: {"stems_rms": {t: 0.1 for t in ("lead", "kokle", "bass", "clap", "snare")}})
    monkeypatch.setattr(c, "chord_tracks", lambda: ["kokle"])
    p = {"range_db": [1, 3], "range_for": "voice", "comp_range_db": [6, 10]}
    r = _fn("mix.lead_level")(c, "mix", p)
    assert r.get("fail") and r["items"] == ["head: +4.0 dB over the comp (kokle)"], r   # solo: given to the soloist
    assert r["value"] == {"head vs comp": 4.0}, r                                     # a sax: no rest range
    lv[("kokle",)][0] = -18
    assert not _fn("mix.lead_level")(c, "mix", p).get("fail")
    monkeypatch.setattr(c, "role", lambda t: "vocal" if t == "lead" else "x")
    r = _fn("mix.lead_level")(c, "mix", p)
    assert r.get("fail") and r["items"] == ["head: +10.0 dB over the rest", "solo: +10.0 dB over the rest"], r
    monkeypatch.setattr(c, "role", lambda t: "lead")
    assert _fn("mix.lead_level")(c, "mix", {"range_db": [1, 3], "range_for": "voice"}).get("na")


def test_lead_level_is_k_weighted_per_section_kind(monkeypatch):
    """`mix.lead_level` (029, G5): the lead against the rest as BS.1770 gated loudness of the render's K-weighted
    envelopes (`k_rms`: tracks on no bus, top-level buses, returns), with pop_rock's ranges per section kind (chorus
    -1 to +0.5 LU, verse up to +2). 029 read -3.6 to -2.9 dB of unweighted RMS with the chorus range everywhere."""
    import checks.audio as AU
    pats = {"beat": {"bars": 1, "snare": "....x.......x..."}}
    arr = [{"name": "verse1", "bars": 2, "play": ["beat"]}, {"name": "chorus1", "bars": 2, "play": ["beat"]}]
    L = _layers(groove={"patterns": pats}, form={"arrangement": arr},
                mix={"tracks": {"snare": {"bus": "kit"}, "clap": {"bus": "kit"}}, "buses": {"kit": {}}})
    c = _ctx(L)
    hop, n = 0.05, 160                           # 120 bpm: 4 s a section, 80 hops each
    lead = [0.1] * n                             # z = 0.01 (-20.7 LUFS)
    third = (0.01 / 10 ** 0.15 / 3) ** 0.5       # the rest in three equal parts, together 1.5 LU under the lead

    def meta(chorus_lead_lu):   # the lead this many LU over the rest in the chorus
        ch = (0.01 / 10 ** (chorus_lead_lu / 10) / 3) ** 0.5
        part = [third] * 80 + [ch] * 80
        return {"sections": [{"name": "verse1", "start": 0.0, "end": 4.0}, {"name": "chorus1", "start": 4.0, "end": 8.0}],
                "rms_hop": hop,
                "stems_rms": {t: [0.1] * n for t in ("lead", "bass", "snare", "clap")},   # unweighted: -4.8 dB
                "k_rms": {"tracks": {"lead": lead, "bass": part, "snare": [0.5] * n, "clap": [0.5] * n},
                          "buses": {"kit": part}, "returns": {"(plate)": part}}}
    monkeypatch.setattr(AU, "need", lambda ctx: None)
    p = CF.effective("mix.lead_level", "mix", "pop_rock")["params"]
    m = meta(1.5)
    monkeypatch.setattr(c, "meta", lambda: m)
    r = _fn("mix.lead_level")(c, "mix", p)
    assert r["value"] == {"verse1": 1.5, "chorus1": 1.5}, r      # the snare and clap count once, in the kit bus
    assert r.get("fail") and r["items"] == ["chorus1 (chorus): +1.5 LU over the rest (range -3 to +1)"], r
    m = meta(0.0)
    r = _fn("mix.lead_level")(c, "mix", p)
    assert not r.get("fail") and r["value"] == {"verse1": 1.5, "chorus1": 0.0}, r
    assert "K-weighted" in r["note"], r


def test_carried_jump_reads_no_ride_as_0_db():
    """`seams.carried_jump` (029, G3): a section gain_db ride multiplies on top of the track's gain, so the side of a
    boundary with no ride is 0 dB, not the track's static gain_db (-8.5 read a 0 dB ride end as an 8.5 dB step)."""
    pats = {"beat": {"bars": 1, "snare": "....x.......x..."}}
    arr = [{"name": "pre1", "bars": 1, "play": ["beat"]}, {"name": "chorus1", "bars": 1, "play": ["beat"]}]
    sec = {"pre1": {"auto": {"snare": {"gain_db": [-3, 0]}}}}
    L = _layers(groove={"patterns": pats}, form={"arrangement": arr}, detail={"sections": sec},
                mix={"tracks": {"snare": {"gain_db": -8.5}}})
    p = _params("seams.carried_jump")
    r = _fn("seams.carried_jump")(_ctx(L), "detail", p)
    assert not r.get("fail") and r["value"]["db"] == 0, r
    sec["chorus1"] = {"auto": {"snare": {"gain_db": -7}}}       # a real step: 0 -> -7 dB
    r = _fn("seams.carried_jump")(_ctx(L), "detail", p)
    assert r.get("fail") and r["value"]["db"] == 7, r
    del sec["chorus1"]
    sec["pre1"] = {"auto": {"snare": {"gain_db": [0, -9]}}}     # ends 9 dB down, the next section has no ride
    r = _fn("seams.carried_jump")(_ctx(L), "detail", p)
    assert r.get("fail") and r["value"]["db"] == 9, r


def test_section_contour_reference_is_the_pre_mix_render(tmp_path):
    """`mix.section_contour` (029, G4): the reference is the latest render made before the mix layer had content,
    matched on the form's keys (name, bars, play), never a render with the mix set; a detail re-run that only changes
    `auto` keeps it (029: the check skipped, then passed against the mix one round earlier)."""
    import checks.audio as AU
    rd = tmp_path / "renders"
    rd.mkdir()
    arr = [{"name": "verse", "bars": 4, "play": ["beat"]}, {"name": "chorus", "bars": 4, "play": ["beat", "tune"]}]

    def proj(auto, mix=False, bars=4):
        a = [dict(x, bars=bars if x["name"] == "verse" else x["bars"]) for x in arr]
        a[1]["auto"] = {"snare": {"gain_db": auto}}
        P = {"bpm": 120, "tracks": {"snare": {"inst": {"type": "snare"}}}, "patterns": {}, "arrangement": a}
        if mix:
            P["tracks"]["snare"]["gain_db"] = -8.5
            P["mix"] = {"returns": {"hall": {"type": "reverb"}}}
        return P

    def write(ver, P):
        (rd / f"{ver}.project.json").write_text(json.dumps(P))
        (rd / f"{ver}.premaster.wav").write_bytes(b"")

    write("v001", proj(-1, bars=8))        # an older form: verse 8 bars
    write("v002", proj(-2))                # Detail's first render, before the mix
    write("v003", proj(-3))                # Detail's second render, before the mix: the reference
    write("v004", proj(-3, mix=True))      # the first mix
    write("v005", proj(-4, mix=True))      # the mix after detail round 2 changed only auto, exactly as now
    write("v006", proj(-4, mix=True))      # the current render

    class C:
        P = proj(-4, mix=True)
        render = {"ver": "v006"}

        @staticmethod
        def renders_dir():
            return str(rd)
    ref = AU._reference_render(C)
    assert ref and os.path.basename(ref) == "v003.premaster.wav", ref
    (rd / "v003.project.json").unlink()
    assert os.path.basename(AU._reference_render(C)) == "v002.premaster.wav"
    for v in ("v002",):
        (rd / f"{v}.project.json").unlink()
    assert AU._reference_render(C) is None   # v001 has another form; v004 and v005 are mixed
    assert AU.has_mix({"tracks": {"a": {"pan": 0.2}}}) and not AU.has_mix({"tracks": {"a": {"inst": {}}},
                                                                            "genre": "rock"})


def test_articulate_per_section():
    """A head pattern reused in the out-head can be played differently there (028: the out-head came out softer
    than the brief asked, articulation being per pattern): performance's articulate key "<pattern>@<section>",
    and the step key "*" for every note."""
    from v2 import layers as LY
    L = _layers(melody={"patterns": {"head": {"bars": 1, "lead": "0:C5:4:0.5 4:D5:4:0.5 8:E5:8:0.5"}}},
                form={"arrangement": [{"name": "in", "bars": 1, "play": ["head"]},
                                      {"name": "out", "bars": 1, "play": ["head"]}]},
                performance={"articulate": {"head@out": {"lead": {"*": {"vel": 0.9}, "8": {"accent": True}}}}})
    P, _ = LY.merge(L)
    assert P["patterns"]["head"]["lead"] == "0:C5:4:0.5 4:D5:4:0.5 8:E5:8:0.5"
    assert P["patterns"]["head@out"]["lead"] == "0:C5:4:0.9 4:D5:4:0.9 8:E5:8!:0.9"
    assert [s["play"] for s in P["arrangement"]] == [["head"], ["head"]]          # play lists keep the name
    assert "play_as" not in P["arrangement"][0] and P["arrangement"][1]["play_as"] == {"head": "head@out"}
    vel = {}
    for n in _ctx(L).notes("written", ["lead"]):
        vel.setdefault(n["sec"], []).append(n["vel"])
    assert max(vel["in"]) < min(vel["out"]), vel                                   # the renderer plays the copy
    L["performance"]["articulate"] = {"head@valley": {"lead": {"0": {"vel": 1}}}}
    errs, _ = LY.validate(L)
    assert any("'valley' is not a form section" in e for e in errs), errs
    L["form"]["arrangement"].append({"name": "valley", "bars": 1, "play": []})
    errs, warns = LY.validate(L)
    assert not errs and any("section 'valley' does not play pattern 'head'" in w for w in warns), (errs, warns)



def test_articulate_scoped_on_a_shifted_note():
    """G4 (030 pass 2): a "<pattern>@<section>" cue on a note a whole-pattern cue shifted was dropped silently (the
    scoped copy was articulated after the shift, its key no longer matched, the merge discarded the problem, and
    validate checked the unshifted pattern). Keys name the written note; the scoped change composes on the shift,
    and a scoped key that names no note is an error the performance unit's check sees."""
    from v2 import layers as LY
    hook = "0:C5:4 16:D5:4 80:E5:8"
    L = _layers(melody={"patterns": {"hook": {"bars": 6, "lead": hook, "bass": "0:C2:8 64:G2:8"}}},
                form={"arrangement": [{"name": n, "bars": 6, "play": ["hook"]}
                                      for n in ("chorus1", "chorus2", "chorus3")]},
                performance={"articulate": {"hook": {"lead": {"80": {"shift": 0.033}}, "bass": {"64": {"vel": 0.7}}},
                                            "hook@chorus3": {"lead": {"80": {"art": ["scoop"]}}}}})
    P, notices = LY.merge(L)
    assert P["patterns"]["hook"]["lead"] == "0:C5:4 16:D5:4 80.033:E5:8", P["patterns"]["hook"]
    assert P["patterns"]["hook@chorus3"]["bass"] == "0:C2:8 64:G2:8:0.7"   # the other track's cues stay in the copy
    assert P["patterns"]["hook@chorus3"]["lead"] == "0:C5:4 16:D5:4 80.033:E5:8/scoop", P["patterns"]["hook@chorus3"]
    assert [s.get("play_as") for s in P["arrangement"]] == [None, None, {"hook": "hook@chorus3"}]
    assert not any("articulate" in n for n in notices), notices
    errs, warns = LY.validate(L, complete=True)
    assert not errs and not warns, (errs, warns)
    # the scoped cue composes with a "*" and with its own shift on the same written note (shifts add)
    L["performance"]["articulate"]["hook@chorus3"]["lead"]["*"] = {"vel": 0.8}
    L["performance"]["articulate"]["hook@chorus3"]["lead"]["80"]["shift"] = 0.05
    P, _ = LY.merge(L)
    assert P["patterns"]["hook@chorus3"]["lead"] == "0:C5:4:0.8 16:D5:4:0.8 80.083:E5:8/scoop:0.8"
    # a scoped key naming no written note (here the shifted step) is reported, never dropped
    L["performance"]["articulate"]["hook@chorus3"] = {"lead": {"80.033": {"art": ["scoop"]}}}
    errs, warns = LY.validate(L, complete=True)
    assert any("articulate: 'hook@chorus3'.'lead' has no note at 80.033" in e for e in errs), errs
    _, warns = LY.validate(L)
    assert any("has no note at 80.033" in w for w in warns), warns
    _, notices = LY.merge(L)
    assert any("has no note at 80.033" in n for n in notices), notices

TUNE = "0:C5:2 2:D5:2 4:E5:2 6:F5:2 8:G5:4 12:A5:2 14:B5:2 16:A5:2 18:G5:2 20:F5:4 24:C5:2 26:D5:2 28:C5:4"


def _octave_down(line):
    import re
    return re.sub(r"([A-G][#b]?)(\d)", lambda m: m.group(1) + str(int(m.group(2)) - 1), line)


def _parts_dbl(double=None, extra=None):
    """A sax melody with passing notes over C and F; a kokle comping in parts; optionally a parts pattern `dbl` on
    the lead's own track (029: Parts' octave double of the lead)."""
    parts = {"patterns": {"comp": {"bars": 2, "kokle": {"chords": "C:16 F:16", "style": "sustain"}}}}
    play = ["tune", "comp"]
    if double:
        parts["patterns"]["dbl"] = {"bars": 2, "lead": double + (" " + extra if extra else "")}
        play.append("dbl")
    return _layers(melody={"patterns": {"tune": {"bars": 2, "lead": TUNE}}}, parts=parts,
                   form={"arrangement": [{"name": "a", "bars": 2, "play": play}]})


def test_parts_checks_read_only_parts_patterns():
    """G11: parts.chart_fidelity (and low_interval_limit, parallels) read the notes of the patterns the parts layer
    defines; an octave double of the lead on the lead's track does not pull in the melody's passing notes, and the
    double itself (a declared doubling: written on the lead's track, on the melody's onsets) is exempt."""
    cf, P = _fn("parts.chart_fidelity"), _params("parts.chart_fidelity")
    base = cf(_ctx(_parts_dbl()), "parts", P)
    assert not base["fail"] and base["value"] == 1.0, base
    dbl = _octave_down(TUNE)
    r = cf(_ctx(_parts_dbl(dbl)), "parts", P)
    assert r["value"] == base["value"] and not r["fail"], r
    # a parts note on the lead's track that doubles nothing is still judged
    r = cf(_ctx(_parts_dbl(dbl, extra="10:Eb4:2 26:Ab4:2")), "parts", P)
    assert r["value"] < base["value"] and r["fail"], r
    # the other parts checks do not see the melody either
    li, pa = _fn("parts.low_interval_limit"), _fn("parts.parallels")
    Q = _params("parts.low_interval_limit")
    assert li(_ctx(_parts_dbl(dbl)), "parts", Q)["value"] == li(_ctx(_parts_dbl()), "parts", Q)["value"]
    assert pa(_ctx(_parts_dbl(dbl)), "parts", _params("parts.parallels"))["value"] == 0


def test_melody_intact_per_section_subsequence():
    """G12: performance.melody_intact tests per section that the melody's pitches are a subsequence of the performed
    line. A repeat of the A tune performed with an octave double and a grace before its first note read 0.78 with
    the old whole-track greedy match (029: a scoop beside an octave double read 0.946); now 1.0. One changed pitch
    lowers it."""
    ta = "1:C5:2 3:E5:2 5:G5:2 7:E5:2 9:D5:2 11:C5:2"
    tb = "1:C5:2 3:D5:2 5:E5:2 7:C5:2 9:G5:2 11:F5:2"
    up =" ".join(f"{s}:{n[:-1]}{int(n[-1]) + 1}:{d}" for s, n, d in (x.split(":") for x in ta.split()))
    over = "0.5:D5:0.5 " + up
    L = _layers(melody={"patterns": {"ta": {"bars": 1, "lead": ta}, "tb": {"bars": 1, "lead": tb}}},
                performance={"patterns": {"orn": {"bars": 1, "lead": over}}},
                form={"arrangement": [{"name": "a1", "bars": 1, "play": ["ta"]},
                                      {"name": "b", "bars": 1, "play": ["tb"]},
                                      {"name": "a2", "bars": 1, "play": ["ta", "orn"]}]})
    mi, P = _fn("performance.melody_intact"), _params("performance.melody_intact")
    c = _ctx(L)
    assert len([n for n in c.notes("written", ["lead"]) if n["sec"] == "a2"]) == 13   # 6 + 6 octaves + the grace
    r = mi(c, "performance", P)
    assert r["value"] == 1.0 and not r["fail"], r
    # an anticipated downbeat (shifted a little before its section starts) stays in its section
    L["performance"]["articulate"] = {"tb": {"lead": {"1": {"shift": -1.2}}}}
    c = _ctx(L)
    assert min(n["pos16"] for n in c.notes("written", ["lead"]) if n["midi"] == 72 and 15 < n["pos16"] < 17) < 16
    assert mi(c, "performance", P)["value"] == 1.0
    del L["performance"]["articulate"]
    c = _ctx(L)
    real = c.notes

    def changed(kind="written", tracks=None):
        ns = [dict(n) for n in real(kind, tracks)]
        for n in ns:
            if n["sec"] == "a2" and n["midi"] == 76:   # the second note of the repeat, E5 -> F5
                n["midi"] = 77
                break
        return ns
    c.notes = changed
    r = mi(c, "performance", P)
    assert r["value"] < 1.0 and r["items"] == ["a2: 83% of the melody's notes kept in order"], r



def test_chord_fit_solo_only():
    """030 G13: with solo_only (base.json at Performance) melody.chord_fit scores only the sections named in
    performance.marks.solo and is na where none is declared; the composed melody was scored at Melody (030 warned
    at 0.688 on a track with no solo)."""
    cf = _fn("melody.chord_fit")
    P = CF.effective("melody.chord_fit", "performance", None)["params"]
    assert P.get("solo_only") is True, P
    L = _layers(harmony={"charts": {"C": "C:32"}},
                melody={"patterns": {"mv": {"bars": 2, "lead": "0:F5:4 8:F5:4 16:F5:4 24:F5:4"},       # none fit
                                     "ms": {"bars": 2, "lead": "0:C5:4 8:E5:4 16:G5:4 24:F#5:4"}}},   # 3 of 4
                form={"arrangement": [{"name": "verse", "bars": 2, "play": ["mv"]},
                                      {"name": "solo", "bars": 2, "play": ["ms"]}],
                      "marks": {"sections": {"verse": {"chart": "C"}, "solo": {"chart": "C"}}}})
    r = cf(_ctx(L), "performance", P)
    assert "na" in r, r
    L["performance"]["marks"] = {"solo": ["solo"]}
    r = cf(_ctx(L), "performance", P)
    assert r["value"] == 0.75 and not r["fail"] and r["items"] == ["solo bar 4: 78 over C"], r
    r = cf(_ctx(L), "melody", {k: v for k, v in P.items() if k != "solo_only"})   # Melody: every section
    assert r["value"] == 0.375 and r["fail"], r


# ---------------------------------------------------------------- depth, shared space, aliasing (029 feedback)

def _space_layers(lead_sends=None, kokle_sends=None, kit_sends=None):
    """_layers with snare and clap on a `kit` bus and three returns: a room, a plate, a slap delay."""
    rets = {"room": {"type": "ir"}, "plate": {"type": "reverb"}, "slap": {"type": "slap"}}
    return _layers(mix={"mix": {"returns": rets},
                        "buses": {"kit": {"sends": kit_sends or {}}},
                        "tracks": {"snare": {"bus": "kit"}, "clap": {"bus": "kit"},
                                   "lead": {"sends": lead_sends or {}}, "kokle": {"sends": kokle_sends or {}}}})


def _space_meta(n=160, lead=0.1, kit=0.1, kit_chorus=None, room=0.0, plate=0.0):
    """Two 4 s sections at a 0.05 s hop; k_rms amplitudes (power = amplitude squared)."""
    kc = kit if kit_chorus is None else kit_chorus
    return {"sections": [{"name": "verse1", "start": 0.0, "end": 4.0}, {"name": "chorus1", "start": 4.0, "end": 8.0}],
            "rms_hop": 0.05,
            "k_rms": {"tracks": {"lead": [lead] * n, "kokle": [0.05] * n, "bass": [0.1] * n,
                                 "snare": [kit / 2 ** 0.5] * n, "clap": [kit / 2 ** 0.5] * n},
                      "buses": {"kit": [kit] * (n // 2) + [kc] * (n // 2)},
                      "returns": {"room": [room] * n, "plate": [plate] * n, "slap": [0.05] * n}}}


def test_front_back_lead_over_the_drums(monkeypatch):
    """`mix.front_back` (a listener's feedback on 029: the drums compete with the lead guitar): the lead's K-weighted
    gated loudness over the drums' bus per section, pop_rock at least 3 LU (De Man et al. 2014). The base sets no
    margin and skips."""
    import checks.audio as AU
    monkeypatch.setattr(AU, "need", lambda ctx: None)
    c = _ctx(_space_layers())
    # verse: the kit 6 dB (amplitude 0.5) under the lead; chorus: 1 dB under
    m = _space_meta(kit=0.05, kit_chorus=0.1 * 10 ** (-1 / 20))
    monkeypatch.setattr(c, "meta", lambda: m)
    assert "skip" in _fn("mix.front_back")(c, "mix", _params("mix.front_back")), "the base has no margin: skip"
    p = CF.effective("mix.front_back", "mix", "pop_rock")["params"]
    assert p["min_lu"] == 3, p
    r = _fn("mix.front_back")(c, "mix", p)
    assert r["value"] == {"verse1": 6.0, "chorus1": 1.0}, r
    assert r.get("fail") and r["items"] == ["chorus1: the lead +1.0 LU over the drums (at least +3)"], r
    assert "bus kit" in r["note"], r          # the drums are read as their bus, the snare and clap not again
    m2 = _space_meta(kit=0.05)
    monkeypatch.setattr(c, "meta", lambda: m2)
    assert not _fn("mix.front_back")(c, "mix", p).get("fail")


def test_shared_space_reverb_loudness_and_common_room(monkeypatch):
    """`mix.shared_space` (a listener's feedback on 029: instruments from different spaces): the reverb returns'
    loudness against the dry mix (RRL, De Man et al. 2017: -20 to -9 LU), the band's share in one reverb (delays are
    not spaces) and, in pop_rock, the lead in it too. 029 read -28.5 LU with its lead outside the room."""
    import checks.audio as AU
    monkeypatch.setattr(AU, "need", lambda ctx: None)
    fn = _fn("mix.shared_space")
    # dry power: lead 0.01 + kokle 0.0025 + bass 0.01 + kit 0.01 = 0.0325; a room 14 dB under it
    room = (0.0325 * 10 ** -1.4) ** 0.5
    L = _space_layers(lead_sends={"plate": 0.1, "slap": 0.1}, kokle_sends={"room": 0.1}, kit_sends={"room": 0.1})
    c = _ctx(L)
    m = _space_meta(room=room)
    monkeypatch.setattr(c, "meta", lambda: m)
    r = fn(c, "mix", _params("mix.shared_space"))
    assert r["value"] == {"rrl_lu": -14.0, "common": "room", "band_share": 1.0} and not r.get("fail"), r
    p = CF.effective("mix.shared_space", "mix", "pop_rock")["params"]
    r = fn(c, "mix", p)
    assert r.get("fail") and r["items"] == ["the lead does not feed the band's shared space (room); its returns: "
                                            "plate, slap"], r
    c = _ctx(_space_layers(lead_sends={"room": 0.05, "plate": 0.1}, kokle_sends={"room": 0.1},
                           kit_sends={"room": 0.1}))
    monkeypatch.setattr(c, "meta", lambda: m)
    assert not fn(c, "mix", p).get("fail")
    # 029: far too dry
    m2 = _space_meta(room=(0.0325 * 10 ** -2.85) ** 0.5)
    monkeypatch.setattr(c, "meta", lambda: m2)
    r = fn(c, "mix", p)
    assert r.get("fail") and r["value"]["rrl_lu"] == -28.5 and "too little shared ambience" in r["items"][0], r
    # a room for the kokle only, the kit in a plate of its own: no reverb carries 60% of the band
    c = _ctx(_space_layers(lead_sends={"room": 0.05}, kokle_sends={"room": 0.1}, kit_sends={"plate": 0.1}))
    monkeypatch.setattr(c, "meta", lambda: m)
    r = fn(c, "mix", p)
    assert r["value"]["common"] == "plate" and r["value"]["band_share"] == 0.8, r     # the kit is 80% of the band
    assert r.get("fail") and r["items"] == ["the lead does not feed the band's shared space (plate); its returns: "
                                            "room"], r
    c = _ctx(_space_layers(lead_sends={"room": 0.05}, kokle_sends={"room": 0.1}, kit_sends={"slap": 0.1}))
    monkeypatch.setattr(c, "meta", lambda: m)
    r = fn(c, "mix", p)
    assert r["value"]["common"] == "room" and r["value"]["band_share"] == 0.2, r
    assert "no reverb carries 60% of the band (best: room 20%); dry: clap, snare" in r["items"], r


def test_aliasing_anmr_hears_a_naive_clip():
    """`mix.aliasing`'s measure (Kahles, Esqueda & Välimäki 2019): the A-weighted noise-to-mask ratio of a stage at
    the engine rate against the same stage oversampled. A naive hard clip of a full-scale sine is audible (over
    -10 dB) at 880 Hz and not at 220 Hz (their threshold lies near 554 Hz); the resampling round trip alone reads far
    under the line."""
    import numpy as np
    from checks import mix_space as MS
    sr = 44100
    t = np.arange(int(1.5 * sr)) / sr

    def clip(x):
        return np.clip(4 * x, -1, 1) * 0.25

    def pair(f0):
        x = np.sin(2 * np.pi * f0 * t) * 0.9
        naive = clip(x)
        over = MS._down(clip(MS._up(x, 8)), 8, len(x))
        return MS.nmr(over, naive)[0]
    assert pair(880) > -10, pair(880)
    assert pair(220) < -10, pair(220)
    x = np.sin(2 * np.pi * 880 * t) * 0.9
    assert MS.nmr(x, MS._down(MS._up(x, 8), 8, len(x)))[0] < -30


def test_aliasing_post_pair_changes_only_the_waveshaper():
    """`mix.aliasing` on an amp (029: gtrL's `cleanguitar` amp, -6.8 dB): the reference run must differ from the
    engine's run only by the folded energy. A first version ran the whole amp at 8x the sample rate, which moved
    its filters (bilinear warping) and read a near-linear amp at about +0.5 dB; running only the shapers faster
    (engine/oversample.py) reads a quiet input far under the line. A hard-driven bright input reads over the line with
    the engine as it was before 2026-12 (no oversampling, engine_k=1) and under it as the engine runs it now."""
    import numpy as np
    import instruments as I
    from checks import mix_space as MS
    sr = 44100
    t = np.arange(int(1.5 * sr)) / sr
    x = ((np.sin(2 * np.pi * 1500 * t) + np.sin(2 * np.pi * 2200 * t)) * 0.25).astype(np.float32)   # a bright input
    p = {"drive": 3.0}
    a, b = MS.post_pair(I.clean_amp, p, x * 0.01, 32, engine_k=1)
    quiet = MS.nmr(b, a)[0]
    assert quiet < -20, quiet
    a, b = MS.post_pair(I.clean_amp, p, x, 32, engine_k=1)
    loud_old = MS.nmr(b, a)[0]
    assert loud_old > -10, (loud_old, quiet)
    a, b = MS.post_pair(I.clean_amp, p, x, 32)
    loud_now = MS.nmr(b, a)[0]
    assert loud_now < -10, (loud_now, loud_old)


def test_chorus_swing_reads_the_engines_chorus():
    """`palette.chorus_swing` (retro 030 G9): a chorus bends its wet copy by 1200 log2(1 + 2 pi rate x sweep) cents,
    and the engine's `chorus` fx sweeps depth x 10 ms. The formula is held against the fx itself (a 440 Hz sine, the
    wet copy's instantaneous pitch), and 030's clean guitars (depth 0.45 at 0.8 Hz, 0.5 at 0.6 Hz) fail while a
    shallow chorus and a chorus on a pad are left alone."""
    import numpy as np
    import pedalboard as pb
    from scipy.signal import hilbert
    from checks import palette_fx as PF
    sr = 44100
    x = np.sin(2 * np.pi * 440 * np.arange(5 * sr) / sr).astype(np.float32)[None, :]
    for rate, depth in ((0.8, 0.45), (0.6, 0.5), (0.8, 0.1)):
        y = pb.Pedalboard([pb.Chorus(rate, depth, 7.0, 0.0, 1.0)])(x, sr)[0]
        f = np.diff(np.unwrap(np.angle(hilbert(y[sr:])))) * sr / (2 * np.pi)
        f = np.convolve(f, np.ones(441) / 441, mode="valid")[sr // 4:-sr // 4]     # the analytic signal's ends off
        meas = 1200 * np.log2(f.max() / 440)
        want = PF.swing_cents(rate, PF.PB_DEPTH_MS * depth)
        assert abs(meas - want) < 1.5, (rate, depth, meas, want)
    ch = {"type": "chorus", "rate": 0.8, "depth": 0.45, "mix": 0.5}
    L = _layers()
    tr = L["palette"]["tracks"]
    tr["kokle"]["inst"]["fx"] = [{"type": "lpf", "hz": 5600}, ch]                                   # 030's clean
    tr["lead"]["layers"] = [{"inst": {"type": "sax"}, "fx": [dict(ch, depth=0.15)]}]                 # +-13: kept
    tr["pad"] = {"inst": {"type": "pad"}, "role": "pad", "fx": [ch]}                                 # not checked
    p = _params("palette.chorus_swing")
    r = _fn("palette.chorus_swing")(_ctx(L), "palette", p)
    assert r.get("fail") and len(r["items"]) == 1 and r["items"][0].startswith("kokle: inst.fx[1]"), r
    assert 38 < r["value"] < 40, r
    tr["kokle"]["inst"]["fx"][1]["depth"] = 0.15
    assert not _fn("palette.chorus_swing")(_ctx(L), "palette", p).get("fail")
    tr["kokle"]["inst"] = {"type": "cleanguitar", "chorus": 1.0}                    # the amp's own chorus: 3 ms
    r = _fn("palette.chorus_swing")(_ctx(L), "palette", p)
    assert r.get("fail") and "inst.chorus" in r["items"][0], r
    assert "skip" in _fn("palette.chorus_swing")(_ctx(_layers()), "palette", p)
    assert CF.effective("palette.chorus_swing", "palette")["severity"] == "warn"


def test_level_budget_counts_level_db_and_the_trailing_gain():
    """G5: `mix.level_budget` counts every level the mix sets: gain_db, level_db (after the chain) and the gain fx
    that end the chain (030 kept its balance in trailing gain fx), not a gain in the middle of the chain."""
    from checks import genre as GE
    P = {"arrangement": [{"name": "a"}, {"name": "b", "auto": {"lead": {"gain_db": [0, -2]}}}],
         "tracks": {"lead": {"gain_db": -1, "level_db": -2,
                             "fx": [{"type": "gain", "db": 5}, {"type": "comp"}, {"type": "gain", "db": -3},
                                    {"type": "gain", "db": 1}]}}}
    assert GE._gain_levels(P, "lead") == [[-5], [-5, -7]]
    assert GE._gain_levels({"tracks": {}}, "x") == [[0]]
