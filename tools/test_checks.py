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
        ids = set(G.get("checks") or {}) | {c for s in (G.get("steps") or {}).values() for c in s}
        assert ids <= reg, (g, sorted(ids - reg))
        for st, d in (G.get("steps") or {}).items():
            for cid in d:
                CF.effective(cid, st, g)  # raises on a bad setting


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
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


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
