"""Tests for pop_rock's check settings, the docs lint of configured shared rules, the master's contour-preserving
dynamics and the low-end bound of the master EQ and target checks (retro of 029-clockwork: gaps G7, G13, G14), on
synthetic fixtures.

    python3 -m pytest tools/test_checks_pop_rock.py -q        (or: python3 tools/test_checks_pop_rock.py)
"""
import json
import os
import shutil
import sys
import tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "engine"))
sys.path.append(os.path.join(ROOT, "tools"))  # after engine/: tools/v2.py must not shadow engine/v2

import checks as CK  # noqa: E402,F401  (registers the checks)
from checks import audio as A  # noqa: E402
from checks import config as CF  # noqa: E402
from checks import master_checks as MC  # noqa: E402
from checks import registry as RG  # noqa: E402
from checks.ctx import Ctx  # noqa: E402


def _ctx():
    return Ctx(None, layers={"brief": {"genre": "pop_rock"}}, genre="pop_rock")


# ---------------------------------------------------------------- G7: thresholds the docs state
def test_pop_rock_crest_and_width_are_configured(monkeypatch):
    """mix.md and master.md 'Shared rules, configured' state a mid crest of at least 6 dB in the chorus and a width of
    -11 to -7 LU: the checks read them (029 v030: chorus 3b mid crest 4.5-4.6 dB warns; width -9.8 LU passes)."""
    cp = CF.effective("clarity.crest", "mix", "pop_rock")
    wp = CF.effective("master.width", "master", "pop_rock")
    assert cp["params"]["min_db"] == {"mid": 6} and cp["severity"] == "warn", cp
    assert wp["params"]["range_lu"] == [-11, -7] and wp["severity"] == "warn", wp
    cl = {"sections": [{"section": "verse1", "crest_db": {"mid": 9.0, "high": 3.0}},
                       {"section": "chorus3b", "peak": True, "crest_db": {"mid": 4.6, "low": 3.1, "high": 5.0}}]}
    monkeypatch.setattr(A, "_clar", lambda ctx: (cl, None))
    r = RG.get("clarity.crest").fn(_ctx(), "mix", cp["params"])
    assert r["fail"] and r["items"] == ["chorus3b mid: 4.6 dB"], r      # only the mid region is bounded
    monkeypatch.setattr(MC, "report", lambda ctx: ({"out": {"width_side_minus_mid_lu": -9.8}}, None))
    r = RG.get("master.width").fn(_ctx(), "master", wp["params"])
    assert not r["fail"] and r["value"] == -9.8, r
    monkeypatch.setattr(MC, "report", lambda ctx: ({"out": {"width_side_minus_mid_lu": -5.0}}, None))
    assert RG.get("master.width").fn(_ctx(), "master", wp["params"])["fail"]


def test_docs_lint_flags_a_configured_row_without_params():
    """A 'Shared rules, configured' row that states a value for a rule whose check needs a genre threshold, with none
    in the genre's checks.json, is a lint error (a row stating no number is a warning); with the param set it is
    clean."""
    import docs_lint as DL
    tmp = tempfile.mkdtemp(prefix="docs-lint-configured-")
    saved = (DL.STEPS_DIR, DL.GENRES_DIR, DL.ENGINE_GENRES, DL.LOCK, CF.GENRES)
    try:
        st, gd, eg = os.path.join(tmp, "steps"), os.path.join(tmp, "genres"), os.path.join(tmp, "eg")
        for d in (os.path.join(st, "review"), os.path.join(gd, "gx"), os.path.join(eg, "gx")):
            os.makedirs(d)
        open(os.path.join(st, "mix.md"), "w").write(
            "# Mix\n\n## Rule room\n\n## Rules\n\n"
            "- **mix.general.R12** [tool] Transients survive. *Check:* `clarity.crest`. *Source:* x.\n"
            "- **mix.general.R11** [tool] Width. *Check:* `mix.width`. *Source:* x.\n")
        open(os.path.join(gd, "gx", "mix.md"), "w").write(
            "# gx Mix\n\n## Rule room\n\n## Shared rules, configured\n\n| Rule | Value here | Source |\n|---|---|---|\n"
            "| mix.general.R12 | mid crest at least 6 dB in the chorus | hand-tuned |\n"
            "| mix.general.R11 | no genre range set | none |\n")
        cfg = os.path.join(eg, "gx", "checks.json")
        json.dump({"extends": "base", "checks": {}}, open(cfg, "w"))
        DL.STEPS_DIR, DL.GENRES_DIR, DL.ENGINE_GENRES, DL.LOCK = st, gd, eg, os.path.join(tmp, "lock.json")
        CF.GENRES = eg
        L, _ = DL.run()
        errs = [e for e in L.errors if e["kind"] == "configured"]
        warns = [w for w in L.warnings if w["kind"] == "configured"]
        assert len(errs) == 1 and "clarity.crest" in errs[0]["msg"] and "min_db" in errs[0]["msg"], L.errors
        assert len(warns) == 1 and "mix.width" in warns[0]["msg"], L.warnings
        json.dump({"extends": "base", "checks": {"clarity.crest": ["warn", {"min_db": {"mid": 6}}, "x"]}},
                  open(cfg, "w"))
        CF._cache.clear()
        L2, _ = DL.run()
        assert not [e for e in L2.errors if e["kind"] == "configured"], L2.errors
    finally:
        DL.STEPS_DIR, DL.GENRES_DIR, DL.ENGINE_GENRES, DL.LOCK, CF.GENRES = saved
        CF._cache.clear()
        shutil.rmtree(tmp, ignore_errors=True)


def test_repo_docs_have_no_unconfigured_rows():
    import docs_lint as DL
    L, _ = DL.run()
    assert not [e for e in L.errors if e["kind"] == "configured"], [e for e in L.errors if e["kind"] == "configured"]


if __name__ == "__main__":
    import pytest
    sys.exit(pytest.main([__file__, "-q"]))
