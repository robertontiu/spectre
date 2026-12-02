"""The check registry (docs/V2.md 6 and 12; docs/steps/README.md "Checks"; docs/MANUAL.md "Checks").

    run_unit(sdir, unit, steps=None, layers=None, genre=None, ids=None, audio=True) -> [result, ...]
    run_step(sdir, step, ...)                                                        -> same, for one library step

A result: {id, step, result: pass|fail|warn|off|skip, severity, value, threshold, items, note, message, source,
rules, needs}. An `error` check that fails keeps the step open; a `warn` (or a failing `warn` part of an error
check) goes to the reviewer as context; `off` is listed but not measured; `skip` says why nothing was measured.

Built-in checks (scope.layer_ownership, ledger.block_shape) run in engine/v2/session.py, not here.
"""
import os
import sys
import traceback

HERE = os.path.dirname(os.path.abspath(__file__))
ENGINE = os.path.dirname(HERE)
if ENGINE not in sys.path:
    sys.path.insert(0, ENGINE)

from . import config  # noqa: E402
from .registry import REGISTRY, get, ids  # noqa: E402,F401
from . import music, audio, mix_space, master_checks, holistic, genre, palette_fx  # noqa: E402,F401  (registration)
import importlib as _il  # noqa: E402
# genre_<group>.py: the checks a genre group adds (their base entries are in base.d/<group>.json); imported in name order
for _fn in sorted(os.listdir(HERE)):
    if _fn.startswith("genre_") and _fn.endswith(".py"):
        _il.import_module(f".{_fn[:-3]}", __name__)
from .ctx import Ctx  # noqa: E402

AUDIO_NEEDS = {"render", "premaster", "master", "listen", "stems"}


def _status(eff, r):
    sev = eff["severity"]
    if sev == "off":
        return "off"
    if "skip" in r:
        return "skip"
    if "na" in r:
        return "pass"
    if r.get("fail"):
        return "fail" if sev == "error" else "warn"
    if r.get("soft"):
        return "warn"
    return "pass"


def _message(cid, status, r):
    if status == "off":
        return f"{cid}: off"
    if status == "skip":
        return f"{cid}: skipped, {r['skip']}"
    if "na" in r:
        return f"{cid}: passes, {r['na']}"
    v, t = r.get("value"), r.get("threshold")
    s = f"{cid}: {status}, {v} against {t}"
    if r.get("items"):
        s += "; " + "; ".join(r["items"][:4]) + (" ..." if len(r["items"]) > 4 else "")
    if r.get("note"):
        s += f" ({r['note']})"
    return s


def _has_notes(ctx):
    """False when the merged project has nothing to play (Palette runs before any notes exist): an audio check
    then skips instead of measuring an empty render."""
    try:
        if not ctx.tracks:
            return True   # no cast at all: the check runs and says what is missing
        P = ctx.P or {}
    except Exception:
        return True
    pats = P.get("patterns") or {}
    return bool(P.get("arrangement")) and any(any(v for v in (pt or {}).values() if isinstance(v, (list, str)))
                                                for pt in pats.values() if isinstance(pt, dict))


def run_one(ctx, cid, step, audio=True):
    eff = config.effective(cid, step, ctx.genre, ctx.strand)
    chk = get(cid)
    base = {"id": cid, "step": step, "severity": eff["severity"], "source": eff["source"], "rules": eff["rules"],
            "reason": eff.get("reason"), "value": None, "threshold": None}
    if chk is None:
        base.update(result="skip", note="not registered", message=f"{cid}: skipped, not registered")
        return base
    base["needs"] = list(chk.needs)
    if eff["severity"] == "off":
        base.update(result="off", message=f"{cid}: off")
        return base
    if not audio and AUDIO_NEEDS & set(chk.needs):
        base.update(result="skip", note="audio checks not run (--no-audio)",
                    message=f"{cid}: skipped, audio checks not run")
        return base
    if AUDIO_NEEDS & set(chk.needs) and not _has_notes(ctx):
        base.update(result="skip", note="no notes yet: the merged layers render nothing",
                    message=f"{cid}: skipped, no notes yet (the merged layers render nothing)")
        return base
    try:
        r = chk.fn(ctx, step, eff["params"]) or {}
    except Exception as e:  # a broken check reports, never blocks silently
        tb = traceback.format_exc(limit=3).strip().splitlines()[-1]
        r = {"fail": True, "note": f"check raised {type(e).__name__}: {e} [{tb}]",
             "error": True}
    st = _status(eff, r)
    base.update({k: r[k] for k in ("value", "threshold", "items", "note") if k in r})
    if "skip" in r:
        base["note"] = r["skip"]
    if "na" in r:
        base["note"] = r["na"]
    if r.get("error"):
        base["raised"] = True
    base["result"] = st
    base["message"] = _message(cid, st, r)
    return base


def run_unit(sdir, unit, steps=None, layers=None, genre=None, ids=None, audio=True, wf=None):
    """Run every configured check of a unit (or `ids`). `steps` defaults to the unit's steps in the session's
    workflow; a merge unit's own id (song, loop) is added so its merge checks run."""
    ctx = Ctx(sdir, unit=unit, steps=steps, layers=layers, genre=genre, wf=wf)
    if steps is None:
        steps = [unit]
        try:
            from v2 import workflow as W
            for u in W.units(ctx.wf or {}):
                if u["id"] == unit:
                    steps = list(u["steps"])
        except Exception:
            pass
    steps = list(steps)
    if unit and unit not in steps:
        steps.append(unit)
    ctx.steps = steps
    want = list(ids) if ids else config.ids_for(steps, ctx.genre, ctx.strand)
    return [run_one(ctx, cid, config.step_of(cid, steps, ctx.genre, ctx.strand), audio=audio) for cid in want]


def run_step(sdir, step, **kw):
    return run_unit(sdir, step, steps=[step], **kw)


run = run_unit


def summary(results):
    out = {"pass": 0, "fail": 0, "warn": 0, "off": 0, "skip": 0}
    for r in results:
        out[r["result"]] = out.get(r["result"], 0) + 1
    out["failed"] = [r["id"] for r in results if r["result"] == "fail"]
    return out
