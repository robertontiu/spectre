"""The conflict resolver (docs/V2.md 7.3): the genre tie-breaker first, then a ruling by a strong model.

A case opens when a request trips a cap (engine/v2/queue.py `caps_trigger`: a cycle, the per-edge cap, the budget).
The triggering request and its self re-enqueue are HELD. Then:

1. The genre's default tie-breaker (workflow.json `priority`, V2 7.3: "most conflicts are settled by that order and
   never need a full ruling") is applied first (`try_tie_break`). It decides when every involved unit is ranked and
   exactly one is ranked highest. The winner's concern stands: held requests aimed at the winner are declined (an
   open item for the requester), requests from the winner are queued, requests between the others are declined.
   The other involved units lose their enqueue rights for the rest of the run. Logged as a ruling `by: tie-break`.
2. Otherwise the resolver agent runs (prompts/v2/resolver.md, Opus or Fable: `models.resolver`, validated by
   workflow.py) on its input pack (engine/v2/packs.py `resolver_pack`: the full step docs and genre configs of ONLY
   the involved units, the rule ids as pointers, each request and reason, the ledger, the locks, the original prompt,
   the failing check results). It writes a ruling (JSON):

     {"model": "opus",
      "winner": "melody" | null,                    which concern wins (a unit, or null when it is split)
      "decisions": ["one line each", ...],          the fixed path forward, as the ledger shows it
      "rules": ["harmony.jazz_swing_combo.R4", "melody.jazz_swing_combo.R2"],   the rules the dispute is about
      "path": [{"unit": "harmony", "do": "...", "allow": ["L4"]}, ...],         what each involved unit must do;
                                                    each entry re-runs that unit (allow: earlier locks it may break)
      "locks": [{"text": "...", "layer": "harmony", "path": "/charts/A", "value": "..."}, ...],
                                                    locks marked with the ruling's priority; a machine lock without
                                                    a value captures the current one, with a value it is the target
                                                    the owning unit's re-run must reach
      "open": ["what they still disagree with", ...]}

   `apply` writes the ruling into the ledger (one block, step "resolver", unit "ruling:R1", locks with priority =
   the number of rulings so far + 1 and ruling = its id), queues the path, records the open items, bars every
   involved unit from enqueueing for the rest of the run, adds a scorecard `ruling` entry, and appends the ruling
   to the rulings log.

The rulings log (steps.json `rulings_log`, docs/v2/rulings.jsonl; SPECTRE_RULINGS_LOG overrides it, for tests) is
one JSON line per ruling across all tracks. `log_summary` lists rule pairs that conflicted in more than one track:
the docs contradict each other there, a research fix rather than a per-track one (V2 7.3).

A held request that is not on the path is closed `ruled`; the involved units re-run only through the path.
"""
import datetime
import json
import os

from . import REPO
from . import layers as LY
from . import ledger as LG
from . import library as LIB
from . import queue as QU
from . import scorecard as SC
from . import workflow as W

RULING_KEYS = ("model", "winner", "decisions", "rules", "path", "locks", "open", "render", "note")


class ResolverError(ValueError):
    pass


def _now():
    return datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def log_path():
    return os.environ.get("SPECTRE_RULINGS_LOG") or os.path.join(REPO, LIB.lib()["rulings_log"])


def open_case(Q, wf, trig, req):
    kind, detail, involved = trig
    rid = QU._next_id(Q["rulings"] + ([Q["resolver"]] if Q.get("resolver") else []), "R")
    held = [req["id"]]
    if kind in ("cycle", "budget"):
        held += [r["id"] for r in Q["requests"] if r["status"] == "queued" and r["id"] != req["id"]
                 and r["from"] in involved and r["to"] in involved
                 and any(i["ref"] == r["id"] and i["status"] == "pending" for i in Q["items"])]
        for r in Q["requests"]:
            if r["id"] in held:
                r["status"] = "held"
        for i in Q["items"]:
            if i["ref"] in held and i["status"] == "pending":
                i["status"] = "held"
    Q["resolver"] = {"id": rid, "trigger": kind, "detail": detail, "involved": list(involved), "requests": held,
                     "status": "pending", "at": _now()}
    req["trigger"] = rid
    return Q["resolver"]


def tie_break(wf, involved):
    """The genre priority decides when every involved unit is ranked and exactly one ranks highest: that unit, or
    None (V2 7.3)."""
    ranks = {u: W.priority_rank(wf, u) for u in involved}
    if any(r is None for r in ranks.values()):
        return None
    top = min(ranks.values())
    win = [u for u, r in ranks.items() if r == top]
    return win[0] if len(win) == 1 else None


def _log(entry):
    p = log_path()
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, "a") as f:
        f.write(json.dumps(entry, ensure_ascii=False) + "\n")


def _ruling_priority(sdir, Q):
    L = LG.load(os.path.join(sdir, "ledger.json"))
    top = max([lk.get("priority", 0) for lk in LG.all_locks(L)] + [0])
    return max(top, len(Q["rulings"])) + 1


def _close_held(Q, case, keep=()):
    for r in Q["requests"]:
        if r["id"] in case["requests"] and r["id"] not in keep and r["status"] == "held":
            r["status"] = "ruled"
    for i in Q["items"]:
        if i["ref"] in case["requests"] and i["ref"] not in keep and i["status"] == "held":
            i["status"] = "dropped"


def _sc(sdir, **e):
    p = os.path.join(sdir, "scorecard.json")
    S = SC.load(p)
    SC.add(S, **e)
    SC.save(p, S)


def try_tie_break(sdir, wf):
    """Apply the genre tie-breaker to the pending case. Returns the ruling record, or None (the resolver rules)."""
    from . import session as SS
    st = SS.load_state(sdir)
    Q = QU.load(sdir)
    case = Q.get("resolver")
    if not case or case["status"] != "pending":
        return None
    win = tie_break(wf, case["involved"])
    if win is None:
        return None
    reqs = [r for r in Q["requests"] if r["id"] in case["requests"]]
    granted = [r["id"] for r in reqs if r["from"] == win]
    declined = [r for r in reqs if r["from"] != win]
    for r in Q["requests"]:
        if r["id"] in granted:
            r["status"] = "queued"
    for i in Q["items"]:
        if i["ref"] in granted and i["status"] == "held":
            i["status"] = "pending"
    opens = []
    for r in declined:
        r["status"] = "declined"
        opens.append(QU.add_open_item(Q, r["from"], f"(to {r['to']}) {r['spec']}: {r['reason']} - declined, "
                                      f"{win} ranks higher in the genre priority", "ruling", case["id"]))
    for i in Q["items"]:
        if i["ref"] in [r["id"] for r in declined] and i["status"] == "held":
            i["status"] = "dropped"
    losers = [u for u in case["involved"] if u != win]
    for u in losers:
        if u not in Q["barred"]:
            Q["barred"].append(u)
    dec = [f"{case['trigger']} ({case['detail']}): settled by the genre priority, {win} wins"[:200]]
    if granted:
        dec.append(f"granted: {', '.join(granted)}")
    if declined:
        dec.append(f"declined: {', '.join(r['id'] for r in declined)}")
    rec = {"id": case["id"], "by": "tie-break", "trigger": case["trigger"], "detail": case["detail"],
           "involved": case["involved"], "winner": win, "requests": case["requests"], "decisions": dec,
           "rules": sorted({x for r in reqs for x in r.get("rules", [])}), "path": [], "locks": [],
           "open": [o["text"] for o in opens], "barred": losers, "model": "genre-priority", "at": _now()}
    P = os.path.join(sdir, "ledger.json")
    L = LG.load(P)
    b = LG.new_block(L, "resolver", f"ruling:{case['id']}", "genre-priority", None, dec, [],
                     [o["text"][:150] for o in opens][:3], {"version": None, "readout": "tie-break, no render"},
                     priority=0, ruling=None)
    LG.append(L, b)
    LG.save(P, L)
    rec["ledger_block"] = b["n"]
    Q["rulings"].append(rec)
    case["status"] = "decided"
    Q["resolver"] = None
    QU.save(sdir, Q)
    _sc(sdir, kind="ruling", id=case["id"], unit=win, step=win, model="genre-priority", role="tool",
        result="tie-break", note="; ".join(dec)[:300], items=case["involved"])
    _log(dict(rec, session=st["name"], genre=st["genre"]))
    return rec


def validate_ruling(R, case, wf, layers):
    errs = []
    if not isinstance(R, dict):
        return ["a ruling is a JSON object"]
    for k in R:
        if k not in RULING_KEYS:
            errs.append(f"unknown key '{k}' (keys: {', '.join(RULING_KEYS)})")
    if not R.get("decisions"):
        errs.append("decisions: the fixed path forward, one line each")
    inv = set(case["involved"])
    if R.get("winner") not in (None, *inv):
        errs.append(f"winner '{R['winner']}' is not an involved unit ({', '.join(sorted(inv))})")
    for p in R.get("path") or []:
        if not isinstance(p, dict) or "unit" not in p or not p.get("do"):
            errs.append(f"path entry {p!r} needs a unit and what it must do")
        elif p["unit"] not in inv:
            errs.append(f"path: '{p['unit']}' was not involved; the ruling binds only the involved units")
    owners = {}
    for p in R.get("path") or []:
        if isinstance(p, dict) and p.get("unit") in W.unit_ids(wf):
            ly = W.unit(wf, p["unit"])["layers"]
            for x in (LIB.layers() if ly == "all" else ly):
                owners.setdefault(x, p["unit"])
    for lk in R.get("locks") or []:
        if not isinstance(lk, dict) or not lk.get("text"):
            errs.append(f"lock {lk!r} needs a text")
            continue
        if "layer" in lk:
            if lk["layer"] not in LIB.layers() or not isinstance(lk.get("path"), str):
                errs.append(f"lock '{lk['text']}': layer must be a layer and path a JSON Pointer")
                continue
            if "value" in lk:
                try:
                    cur = LG.pointer_get(layers.get(lk["layer"], {}), lk["path"])
                except KeyError:
                    cur = object()
                if cur != lk["value"] and lk["layer"] not in owners:
                    errs.append(f"lock '{lk['text']}' sets a new value in {lk['layer']}, but no path entry re-runs "
                                "the unit that owns that layer")
    return errs


def apply(sdir, R, model=None):
    """Apply the resolver agent's ruling to the pending case. Returns the ruling record."""
    from . import session as SS
    st = SS.load_state(sdir)
    wf = SS.workflow_of(st)
    if st.get("current"):
        raise ResolverError("a step is open: a ruling is applied between steps")
    Q = QU.load(sdir)
    case = Q.get("resolver")
    if not case or case["status"] != "pending":
        raise ResolverError("no resolver case is pending")
    layers = LY.read_layers(os.path.join(sdir, "project"))
    errs = validate_ruling(R, case, wf, layers)
    if errs:
        raise ResolverError("the ruling does not apply:\n  " + "\n  ".join(errs))
    mdl = model or R.get("model") or W.model_for(wf, None, role="resolver")
    if not any(x in str(mdl).lower() for x in LIB.lib()["resolver_models"]):
        raise ResolverError(f"the resolver runs on {' or '.join(LIB.lib()['resolver_models'])}, not '{mdl}' (V2 7.3)")
    prio = _ruling_priority(sdir, Q)
    P = os.path.join(sdir, "ledger.json")
    L = LG.load(P)
    locks = []
    for lk in R.get("locks") or []:
        x = {k: lk[k] for k in ("text", "layer", "path", "value") if k in lk}
        locks.append(x)
    render = R.get("render") or {"version": None, "readout": f"ruling {case['id']} ({case['trigger']})"}
    b = LG.new_block(L, "resolver", f"ruling:{case['id']}", mdl, None, R["decisions"], locks, R.get("open") or [],
                     render, layers=layers, priority=prio, ruling=case["id"])
    LG.append(L, b)
    LG.save(P, L)
    _close_held(Q, case)
    queued = []
    order = W.unit_ids(wf)
    for p in sorted(R.get("path") or [], key=lambda p: order.index(p["unit"])):
        it = QU._item(Q, p["unit"], "ruling", case["id"], p["do"], f"ruling {case['id']}", allow=p.get("allow") or [])
        queued.append(it["id"])
    opens = [QU.add_open_item(Q, case["involved"][0] if not R.get("winner") else R["winner"], o, "ruling", case["id"])
             for o in R.get("open") or []]
    for u in case["involved"]:
        if u not in Q["barred"]:
            Q["barred"].append(u)
    rec = {"id": case["id"], "by": "resolver", "trigger": case["trigger"], "detail": case["detail"],
           "involved": case["involved"], "winner": R.get("winner"), "requests": case["requests"],
           "decisions": R["decisions"], "rules": R.get("rules") or [], "path": R.get("path") or [],
           "locks": [lk["id"] for lk in b["locked"]], "priority": prio, "open": [o["text"] for o in opens],
           "barred": list(case["involved"]), "items": queued, "model": mdl, "ledger_block": b["n"], "at": _now()}
    Q["rulings"].append(rec)
    case["status"] = "ruled"
    Q["resolver"] = None
    QU.save(sdir, Q)
    _sc(sdir, kind="ruling", id=case["id"], unit=f"ruling:{case['id']}", model=mdl, role="resolver",
        result="ruled", note="; ".join(R["decisions"])[:300], items=case["involved"],
        **({"value": prio} if prio else {}))
    _log(dict(rec, session=st["name"], genre=st["genre"]))
    return rec


def ruling_allow(sdir, unit, wf):
    """Ruling locks not reached yet on layers `unit` does not own: allowed at its step-end (the owner's re-run must
    reach them; every other unit runs meanwhile without being failed for a layer it cannot touch)."""
    L = LG.load(os.path.join(sdir, "ledger.json"))
    layers = LY.read_layers(os.path.join(sdir, "project"))
    u = W.unit(wf, unit)
    own = LIB.layers() if u["layers"] == "all" else u["layers"]
    machine, _ = LG.effective_locks(L)
    out = []
    for (ly, pth), lk in machine.items():
        if not lk.get("ruling") or ly in own:
            continue
        try:
            now = LG.pointer_get(layers.get(ly, {}), pth)
        except KeyError:
            now = object()
        if now != lk.get("value"):
            out.append(lk["id"])
    return out


def read_log(p=None):
    p = p or log_path()
    if not os.path.exists(p):
        return []
    with open(p) as f:
        return [json.loads(x) for x in f if x.strip()]


def log_summary(p=None):
    """Rule pairs that conflicted in more than one track (a docs fix), and the count of rulings per genre."""
    rows = read_log(p)
    pairs = {}
    for r in rows:
        rules = sorted(set(r.get("rules") or []))
        for i in range(len(rules)):
            for j in range(i + 1, len(rules)):
                pairs.setdefault((rules[i], rules[j]), set()).add(r.get("session"))
    rep = [{"rules": list(k), "tracks": sorted(v)} for k, v in pairs.items() if len(v) > 1]
    per = {}
    for r in rows:
        per[r.get("genre")] = per.get(r.get("genre"), 0) + 1
    return {"rulings": len(rows), "per_genre": per, "docs_fix": sorted(rep, key=lambda x: -len(x["tracks"]))}
