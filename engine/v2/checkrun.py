"""Mechanical checks of one unit against the current layers, for smart invalidation (docs/V2.md 7.1) and the
reviewer's and resolver's input packs (3.3, 7.3).

A thin interface over the check registry (engine/checks/, V2 section 6). When a unit re-runs, the queue
(engine/v2/queue.py) calls `unit_checks` for every LATER unit that has already passed: only the units whose checks now
fail are queued, the rest keep their work. After Form passes it does the same for the EARLIER passed units, and before
the track is complete for every passed unit (queue.complete_gate).

The registry is looked up at call time, so this module works before and after it exists. The registry entry points
tried, in order (the first that exists is used):

  checks.run_unit(sdir, unit, steps=..., layers=...)      -> results
  checks.run_step(sdir, unit, ...)                         -> results
  checks.run(sdir, unit, ...)                              -> results

`results` is a list of dicts (or an object with .results / ["results"]) carrying at least an id and a result
("pass" | "fail" | "warn" | "error" | "skip"); a severity "warn" never invalidates (V2 12: warn goes to the reviewer
as context). Any exception from the registry is reported, never swallowed silently, and the built-in checks still run.

Built-in checks (always run; they need no registry):
  v2.layers_complete   layers.validate(complete=True): errors that name one of the unit's layers (a pending
                       pattern the unit should define, a stale articulation after the line was rewritten, a track
                       palette no longer defines, a chart gone from harmony)
  v2.lock_released     a lock this unit set was released by a queued request (step-end --allow) and the value
                       changed: the unit's decision no longer holds as written

  unit_checks(sdir, unit, wf=None, invalidation=False, audio=True, ids=None)
                                    {"unit", "registry": "used" | "absent" | "error: ...", "results", "failed"};
                                    audio=False skips the checks that need a render (the port has none); ids: only
                                    these registry checks
"""
import importlib
import json
import os
import sys

from . import ENGINE
from . import layers as LY
from . import ledger as LG
from . import library as LIB
from . import workflow as W

REGISTRY_ENTRY = ("run_unit", "run_step", "run")


def _registry():
    if ENGINE not in sys.path:
        sys.path.insert(0, ENGINE)
    try:
        return importlib.import_module("checks")
    except ImportError:
        return None


def _norm(r):
    if isinstance(r, dict):
        return {"id": r.get("id") or r.get("check") or "?", "result": str(r.get("result") or r.get("status") or
                ("pass" if r.get("ok") else "fail")).lower(), "severity": r.get("severity", "error"),
                "message": r.get("message") or r.get("msg") or r.get("note") or "",
                "value": r.get("value"), "threshold": r.get("threshold")}
    return {"id": getattr(r, "id", "?"), "result": str(getattr(r, "result", "fail")).lower(),
            "severity": getattr(r, "severity", "error"), "message": getattr(r, "message", ""),
            "value": getattr(r, "value", None), "threshold": getattr(r, "threshold", None)}


def _registry_results(sdir, unit, steps, layers, audio=True, errors_only=False, ids=None):
    mod = _registry()
    if mod is None:
        return "absent", []
    for name in REGISTRY_ENTRY:
        fn = getattr(mod, name, None)
        if callable(fn):
            try:
                try:
                    out = fn(sdir, unit, steps=steps, layers=layers, **({} if audio else {"audio": False}),
                             **({"errors_only": True} if errors_only else {}), **({"ids": list(ids)} if ids else {}))
                except TypeError:
                    out = fn(sdir, unit)
            except Exception as e:  # reported in the pack and the queue record, built-ins still run
                return f"error: {type(e).__name__}: {e}", []
            if isinstance(out, dict) and "results" in out:
                out = out["results"]
            elif hasattr(out, "results"):
                out = out.results
            return "used", [_norm(r) for r in (out or [])]
    return "absent", []


def _mentions(msg, ly):
    return msg.startswith(f"{ly}:") or f" {ly}:" in msg or f"({ly})" in msg


def builtin(sdir, unit, wf, layers):
    u = W.unit(wf, unit)
    own = LIB.layers() if u["layers"] == "all" else u["layers"]
    out = []
    try:
        errs, _ = LY.validate(layers, tempo_layer=W.tempo_layer(wf), bass=wf["bass"], complete=True)
    except Exception as e:
        errs = [f"layers: {e}"]
    for e in errs:
        if any(_mentions(e, ly) for ly in own):
            out.append({"id": "v2.layers_complete", "result": "fail", "severity": "error", "message": e})
    if not out:
        out.append({"id": "v2.layers_complete", "result": "pass", "severity": "error", "message": ""})
    L = LG.load(os.path.join(sdir, "ledger.json"))
    mine = [b for b in L["blocks"] if b.get("unit") == unit]
    released = []
    if mine:
        ids = {lk["id"] for b in mine for lk in b.get("locked") or [] if "layer" in lk}
        machine, _ = LG.effective_locks(L)  # a lock a later block re-took on the same path is superseded
        for lk in machine.values():
            if lk["id"] in ids:
                try:
                    now = LG.pointer_get(layers.get(lk["layer"], {}), lk["path"])
                except KeyError:
                    now = "(gone)"
                if now != lk.get("value"):
                    released.append(f"lock {lk['id']} ('{lk['text']}') is now {json.dumps(now)[:60]}")
    out.append({"id": "v2.lock_released", "result": "fail" if released else "pass", "severity": "error",
                "message": "; ".join(released)})
    return out


# Checks that measure a step's own change against its snapshot: meaningless after another unit re-ran (they would
# count that unit's change as this one's), so smart invalidation skips them.
OWN_DIFF = ("holistic.change_budget", "holistic.change_has_cause", "holistic.no_regression",
            "holistic.contour_delta", "holistic.open_items")


def unit_checks(sdir, unit, wf=None, invalidation=False, audio=True, ids=None):
    from . import session as SS  # late: session imports nothing from here
    wf = wf or SS.workflow_of(SS.load_state(sdir))
    u = W.unit(wf, unit)
    layers = LY.read_layers(os.path.join(sdir, "project"))
    reg, res = _registry_results(sdir, unit, u["steps"], layers, **({} if audio else {"audio": False}),
                                 errors_only=invalidation, **({"ids": ids} if ids else {}))  # invalidation acts on fails only: warns are not measured
    res = res + builtin(sdir, unit, wf, layers)
    if invalidation:
        res = [r for r in res if r["id"] not in OWN_DIFF]
    failed = sorted({r["id"] for r in res if r["result"] in ("fail", "error") and r.get("severity") != "warn"})
    return {"unit": unit, "registry": reg, "results": res, "failed": failed}
