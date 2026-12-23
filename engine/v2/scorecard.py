"""The scorecard, scorecard.json (docs/V2.md section 10): every check result, reviewer verdict, round, reopening and
ruling of a track, per step and per model, with the creative model used and tokens and cost when supplied.

  {"version": 1, "session": "028-name", "genre": "jazz_swing_combo", "creative_model": "opus",
   "entries": [ENTRY, ...]}

An entry (only `kind` and `at` are always present):

  kind      step     a step began or ended (result: begun | pass | fail | aborted)
            check    a mechanical check (id, result pass | fail | warn | off, value, threshold)
            review   a reviewer verdict (result pass | fail, items: the rule ids it flagged; open: the open items for
                     later steps it filed with either verdict)
            reopen   a step reopened (from: the requesting unit, reason, lock: the lock it breaks)
            ruling   a resolver ruling (id, note; its locks are in the ledger)
            ownership, ledger   the two checks common to every step (scope.layer_ownership, ledger.block_shape)
            retro    the post-delivery retro (step: retro | retro_check | apply; note: what it found or kept)
  step, unit, model, role (creative | reviewer | resolver | tool), round
  id, result, value, threshold, items, note, from, reason, lock
  tokens_in, tokens_out, cost_usd   when the orchestrator supplies them
  version, method   a check entry: the check's code.settings version and, for a check that read clarity.json, the
                    clarity method (full | window) (engine/checks/version.py)

  load(path) / save(path, S); add(S, **entry); summary(S) per step and per model; show(S)
"""
import datetime
import json
import os

KINDS = ("step", "check", "review", "reopen", "ruling", "ownership", "ledger", "retro", "port")
FIELDS = ("kind", "at", "step", "unit", "model", "role", "round", "id", "result", "value", "threshold", "items",
          "open", "note", "from", "reason", "lock", "tokens_in", "tokens_out", "cost_usd", "version", "method", "secs", "cached")
ROLES = ("creative", "reviewer", "resolver", "tool")


class ScorecardError(ValueError):
    pass


def empty(session=None, genre=None, creative_model=None):
    return {"version": 1, "session": session, "genre": genre, "creative_model": creative_model, "entries": []}


def load(path):
    if not os.path.exists(path):
        return empty()
    with open(path) as f:
        return json.load(f)


def save(path, S):
    from .atomic import write_json
    write_json(path, S, indent=1, ensure_ascii=False)


def add(S, **e):
    e = {k: v for k, v in e.items() if v is not None}
    if e.get("kind") not in KINDS:
        raise ScorecardError(f"kind must be one of {KINDS}")
    for k in e:
        if k not in FIELDS:
            raise ScorecardError(f"unknown scorecard field '{k}' (fields: {', '.join(FIELDS)})")
    if "role" in e and e["role"] not in ROLES:
        raise ScorecardError(f"role must be one of {ROLES}")
    for k in ("tokens_in", "tokens_out"):
        if k in e and (not isinstance(e[k], int) or e[k] < 0):
            raise ScorecardError(f"{k} is a non-negative integer")
    if "cost_usd" in e and not isinstance(e["cost_usd"], (int, float)):
        raise ScorecardError("cost_usd is a number")
    e.setdefault("at", datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"))
    S["entries"].append({k: e[k] for k in FIELDS if k in e})
    return e


def _blank():
    return {"runs": 0, "rounds": 0, "pass": 0, "fail": 0, "checks_pass": 0, "checks_fail": 0, "checks_warn": 0,
            "reviews_pass": 0, "reviews_fail": 0, "reopens": 0, "rulings": 0, "tokens_in": 0, "tokens_out": 0,
            "cost_usd": 0.0}


def summary(S):
    """{"by_step": {step: totals}, "by_model": {model: totals}, "total": totals}."""
    by_step, by_model, total = {}, {}, _blank()
    for e in S["entries"]:
        keys = [total]
        if e.get("unit") or e.get("step"):
            keys.append(by_step.setdefault(e.get("unit") or e.get("step"), _blank()))
        if e.get("model"):
            keys.append(by_model.setdefault(e["model"], _blank()))
        k, r = e["kind"], e.get("result")
        for t in keys:
            if k == "step" and r == "begun":
                t["runs"] += 1
                t["rounds"] = max(t["rounds"], e.get("round") or 0)
            elif k == "step" and r in ("pass", "fail"):
                t[r] += 1
            elif k in ("check", "ownership", "ledger"):
                if r in ("pass", "fail", "warn"):
                    t["checks_" + r] += 1
            elif k == "review" and r in ("pass", "fail"):
                t["reviews_" + r] += 1
            elif k == "reopen":
                t["reopens"] += 1
            elif k == "ruling":
                t["rulings"] += 1
            for f in ("tokens_in", "tokens_out", "cost_usd"):
                if isinstance(e.get(f), (int, float)):
                    t[f] += e[f]
    return {"by_step": by_step, "by_model": by_model, "total": total}


def show(S):
    sm = summary(S)
    cols = ("runs", "rounds", "pass", "fail", "checks_pass", "checks_fail", "reviews_pass", "reviews_fail",
            "reopens", "rulings", "tokens_in", "tokens_out", "cost_usd")
    head = f"{'':16s}" + "".join(f"{c.replace('checks_', 'chk_').replace('reviews_', 'rev_'):>11s}" for c in cols)
    out = [f"scorecard {S.get('session')} ({S.get('genre')}), creative model {S.get('creative_model')}", head]
    for title, group in (("step", sm["by_step"]), ("model", sm["by_model"])):
        out.append(f"by {title}:")
        for name, t in group.items():
            out.append(f"  {name:14s}" + "".join(f"{(round(t[c], 4) if c == 'cost_usd' else t[c]):>11}" for c in cols))
    t = sm["total"]
    out.append(f"  {'total':14s}" + "".join(f"{(round(t[c], 4) if c == 'cost_usd' else t[c]):>11}" for c in cols))
    return "\n".join(out)
