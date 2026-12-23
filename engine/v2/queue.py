"""The queue, the reopen graph and its caps, and the review rounds (docs/V2.md 3.3, 7.1, 7.2; section 12 numbers).

State: sessions/NNN/queue.json (next to v2.json; v2.json stays the session module's).

  {"version": 1,
   "synced": 5,                      steps_run entries already processed
   "items":    [ITEM, ...],          the queue: what runs again, and why
   "requests": [REQUEST, ...],       every request an agent filed (the reopen graph's edges)
   "review":   {unit: {"round": 1, "pending": true, "episode": 2}},
   "resolver": null | {"id": "R1", "trigger": "cycle"|"per_edge"|"budget", "detail": "...", "involved": [units],
                       "requests": [ids], "status": "pending"},
   "barred":   [units],              units without enqueue rights for the rest of the track's run (V2 7.3)
   "open_items": [{"unit", "text", "source": "review"|"review_note"|"ruling"|"refused"|"hard_cap", "ref"}],
   "rulings":  [RULING, ...],        (engine/v2/resolver.py)
   "invalidation": [{"after": unit | "complete", "run": n, "checked": {unit: [failed ids]}, "queued": [units],
                     "earlier": true (Form's re-check of earlier units) | "gate": true (the completion gate) |
                     "band": true (the held checks, once the band is written), "held": {unit: [check ids]}}],
   "held":     {unit: [check ids]}   failures of Form's re-check that wait until Groove and Parts have written the band
   "gate":     {"run": n, "seen": [[unit, check id], ...]}   the completion gate: last run, failures it queued}

A REQUEST (V2 7.1) holds the target, a short spec, the reason and the lock it breaks:
  {"id": "Q3", "from": "melody", "to": "harmony", "spec": "...", "reason": "...", "lock": "L4" | null,
   "rules": ["harmony.jazz_swing_combo.R4"], "requeue_self": true, "status": "queued" | "held" | "done" |
   "declined" | "ruled" | "refused" | "withdrawn", "at": "...", "trigger": null | "R1"}
An ITEM is one step run the queue owes: {"id": "I7", "unit", "kind": "request" | "self" | "invalidation" |
"review_fix" | "ruling" | "owner", "ref": "Q3" | "R1" | "O1" | ..., "spec", "reason", "allow": [lock ids the run may break],
"after": [item ids that must run first], "status": "pending" | "held" | "running" | "done" | "dropped",
"run": index in steps_run once served}.

Filing a request (`request`):
  - the target is a unit that has passed and is not the requester; a merged step maps to its unit;
  - the requester must hold enqueue rights: holistic never does (steps.json `no_enqueue`; docs/steps/holistic.md),
    and the units a ruling involved lose them for the rest of the run. A refused request becomes an OPEN ITEM, so
    the disagreement stays visible without reopening the loop (V2 7.3);
  - the hard cap (2 x units, V2 12) is enforced ahead of time: the runs still owed to first-run units (down to
    master) are reserved, and a request that does not fit becomes an open item ("hard_cap");
  - the request is an EDGE from -> to in the track's reopen graph. Before it is queued, the caps (V2 7.2) are
    checked with the new edge in place. The resolver is triggered by:
      * any cycle, the first time it closes (a path to -> ... -> from already exists; A->B then B->A is a cycle
        of two);
      * the per-edge cap: the same directed pair a second time (per_edge_cap 2);
      * the reopen budget: a request when `reopen_budget` (4) requests have already been accepted.
    A triggered request is HELD (with its self re-enqueue) and the resolver is pending; the genre's tie-breaker
    is applied first (engine/v2/resolver.py `tie_break`), and only an undecided conflict goes to the resolver agent;
  - otherwise two items are queued: the target (allow = the lock it breaks) and, unless requeue_self is false
    (default true), the requester again, after the target.

Serving the queue (`next_action`), in this order:
  1. an open step: finish it (step-end);
  2. sync: new steps_run entries close their items, open a review, and, after a re-run that a request, a ruling or
     an invalidation caused, run smart invalidation: every LATER unit that has passed runs its mechanical checks
     against the new layers (engine/v2/checkrun.py) and only the units that now fail are queued; after a passing
     run of the unit that holds Form, the EARLIER passed units run theirs too (checks that read an arrangement
     skipped at their own step-end: 029's Parts masking); a Palette failure on what the whole band sounds like
     (BAND_CHECKS) is held until Groove and Parts have passed, then measured again (040 G3);
  3. a pending resolver;
  4. a pending review (every pass of a step is reviewed: "the re-run step is reviewed again");
  5. queue items: a review fix first, then the item earliest in the workflow order whose `after` items are done;
  6. the next unit that has never passed (first runs, in order);
  7. done (master passed) once the completion gate (`complete_gate`) finds no error check of any passed unit failing
     unqueued, or the hard cap (anything still owed becomes an open item).

Passes (V2 7.4; engine/v2/remix.py): a remaster, remix or new version reopens a unit of a finished track. The
reopening archives this queue's requests, items, reviews and invalidation records under `passes` and starts them
afresh (open items and rulings carry over); `passed`, the hard cap and the room count the current pass only, and a
request to a unit the pass did not reopen is refused and becomes an open item (the composition is frozen in it).

Review rounds (V2 3.3): a fail with round < review_rounds (2) queues a review_fix of the unit; a fail at the last
round moves on, its items becoming open items in every later pack. Each verdict is a scorecard `review` entry.
"""
import copy
import datetime
import json
import os
import re

from . import ledger as LG
from . import library as LIB
from . import port as PT
from . import scorecard as SC
from . import workflow as W

# a ported unit (engine/v2/port.py, composition mode) that has not run since the port is never queued by smart
# invalidation or the completion gate: its layers are the kept v1 composition, changed only through a request that
# names the port lock (--lock) or a ruling (V2 7.6)
PORT_NOTE = "a ported unit: it changes only through a request naming its port lock (--lock)"


class QueueError(ValueError):
    pass


def _now():
    return datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def path(sdir):
    return os.path.join(sdir, "queue.json")


def empty():
    return {"version": 1, "synced": 0, "items": [], "requests": [], "review": {}, "resolver": None, "barred": [],
            "open_items": [], "rulings": [], "invalidation": [], "owner_requests": [], "held": {}}


def load(sdir):
    p = path(sdir)
    if not os.path.exists(p):
        return empty()
    with open(p) as f:
        Q = json.load(f)
    for k, v in empty().items():
        Q.setdefault(k, copy.deepcopy(v))
    return Q


def save(sdir, Q):
    _SS().write_json_atomic(path(sdir), Q, indent=1, ensure_ascii=False)


def _SS():
    from . import session as SS
    return SS


def _ctx(sdir):
    SS = _SS()
    st = SS.load_state(sdir)
    return st, SS.workflow_of(st)


def _sc(sdir, **e):
    p = os.path.join(sdir, "scorecard.json")
    S = SC.load(p)
    SC.add(S, **e)
    SC.save(p, S)


def _next_id(seq, prefix):
    n = 0
    for x in seq:
        i = str(x.get("id", ""))
        if i.startswith(prefix) and i[len(prefix):].isdigit():
            n = max(n, int(i[len(prefix):]))
    return f"{prefix}{n + 1}"


def _unit(wf, x):
    if x in W.unit_ids(wf):
        return x
    u = W.unit_of(wf, x)
    if u is None:
        raise QueueError(f"'{x}' is not a step or unit of the {wf['genre']} workflow ({', '.join(W.unit_ids(wf))})")
    return u


def passed(st):
    return _SS().passed_units(st)


# the open items the check runs write (invalidation, the completion gate, a capped step-end, a port): one per unit, the
# newest result; clear_check_items drops a unit's older ones whenever its checks run again
CHECK_ITEM_PREFIXES = ("failing checks, no room to re-run", "checks fail on the finished layers",
                       "failing checks on the last run", "failing checks on the ported composition")


def clear_check_items(Q, unit):
    """Drop `unit`'s failing-check open items (CHECK_ITEM_PREFIXES): its checks just ran again, so the caller writes
    one for what still fails (029: four stale 'no master report for v031/v050/v053' items outlived the runs that
    answered them). Returns how many were dropped."""
    keep = [i for i in Q["open_items"] if not (i.get("unit") == unit
                                               and str(i.get("text", "")).startswith(CHECK_ITEM_PREFIXES))]
    n = len(Q["open_items"]) - len(keep)
    Q["open_items"] = keep
    return n


DEFERRED_PREFIX = "deferred by "


def deferred_checks(item):
    """The check ids a deferred open item names (session.py step-end --defer): its `checks`, or, for an item written
    before they were stored, the ids in the text's first parentheses."""
    if item.get("checks"):
        return list(item["checks"])
    t = str(item.get("text", ""))
    if not t.startswith(DEFERRED_PREFIX) or "(" not in t or ")" not in t:
        return []
    return [x.strip() for x in t[t.index("(") + 1:t.index(")")].split(",") if x.strip()]


def waiting_checks(Q, unit, done):
    """The checks `unit` deferred to a unit that has not passed yet (`done`: the passed units): they are that unit's
    to settle, so invalidation does not queue `unit` for them again (040: Palette's ring.tone and Form's
    seams.unprepared_swap, both deferred to Mix, reopened each other in turn before Groove had run)."""
    return {c for i in Q["open_items"] if i.get("source") == unit and i.get("unit") not in done
            and str(i.get("text", "")).startswith(DEFERRED_PREFIX) for c in deferred_checks(i)}


def clear_deferred_items(Q, unit, results):
    """Drop the open items deferred to `unit` whose named checks all passed in its step-end just now (`results`:
    {check id: result}); a named check that fails, warns, skips or did not run keeps the item (retro 033 G5).
    Returns how many were dropped."""
    results = results or {}
    keep = []
    for i in Q["open_items"]:
        ids = deferred_checks(i) if i.get("unit") == unit and str(i.get("text", "")).startswith(DEFERRED_PREFIX) \
            else []
        if not (ids and all(results.get(c) == "pass" for c in ids)):
            keep.append(i)
    n = len(Q["open_items"]) - len(keep)
    Q["open_items"] = keep
    return n


def add_open_item(Q, unit, text, source, ref=None, supersede=None):
    """`supersede`: a text prefix; an earlier item of this unit and source that starts with it is the same finding on an
    older render, so the new one replaces it (the failing-check items would otherwise pile up, one per render)."""
    if supersede:
        Q["open_items"] = [i for i in Q["open_items"] if not (i.get("unit") == unit and i.get("source") == source
                                                             and str(i.get("text", "")).startswith(supersede))]
    it = {"unit": unit, "text": text, "source": source}
    if ref:
        it["ref"] = ref
    Q["open_items"].append(it)
    return it


# ---------------------------------------------------------------- the reopen graph

def accepted(Q):
    """Requests that count as reopenings: queued (or served) by the queue, not held, refused or declined."""
    return [r for r in Q["requests"] if r["status"] in ("queued", "done")]


def edges(Q):
    """Directed edges {(from, to): count} of every request that reached the graph (all but refused ones)."""
    out = {}
    for r in Q["requests"]:
        if r["status"] != "refused":
            k = (r["from"], r["to"])
            out[k] = out.get(k, 0) + 1
    return out


def find_path(E, a, b):
    """A path a -> ... -> b in the edge set E (dict or iterable of pairs), as a list of nodes, or None."""
    adj = {}
    for (x, y) in E:
        adj.setdefault(x, []).append(y)
    prev, todo, seen = {a: None}, [a], {a}
    while todo:
        x = todo.pop(0)
        if x == b:
            p = [b]
            while prev[p[-1]] is not None:
                p.append(prev[p[-1]])
            return p[::-1]
        for y in adj.get(x, []):
            if y not in seen:
                seen.add(y)
                prev[y] = x
                todo.append(y)
    return None


def caps_trigger(Q, frm, to):
    """Whether a new edge frm -> to triggers the resolver (V2 7.2): (trigger, detail, involved units) or None.
    Checked in the order cycle, per-edge, budget."""
    lb = LIB.lib()
    E = edges(Q)
    cyc = find_path(E, to, frm)
    if cyc:
        nodes = cyc  # to ... frm; the new edge frm -> to closes it
        key = sorted(set(nodes))
        done = [r for r in Q["rulings"] if r.get("trigger") == "cycle" and sorted(r.get("involved", [])) == key]
        if not done:
            return "cycle", " -> ".join([frm] + nodes), key
    n = E.get((frm, to), 0) + 1
    if n >= lb["per_edge_cap"]:
        return "per_edge", f"{frm} -> {to} requested {n} times (per-edge cap {lb['per_edge_cap']})", sorted({frm, to})
    used = len(accepted(Q))
    if used >= lb["reopen_budget"]:
        inv = sorted({x for r in Q["requests"] if r["status"] != "refused" for x in (r["from"], r["to"])} | {frm, to})
        return "budget", f"{used} reopenings used (budget {lb['reopen_budget']})", inv
    return None


# ---------------------------------------------------------------- the hard cap

def runs_owed(Q, st, wf):
    """Step runs still owed: pending queue items plus the units that have never passed (down to master)."""
    p = set(passed(st))
    cur = (st.get("current") or {}).get("unit")
    first = [u for u in W.unit_ids(wf) if u not in p and u != cur]
    items = [i for i in Q["items"] if i["status"] in ("pending", "held") and i["unit"] not in first]
    return len(first) + len(items) + (1 if cur else 0)


def room(Q, st, wf):
    SS = _SS()
    return SS.run_cap(st, wf) - SS.runs_used(st) - runs_owed(Q, st, wf)


# ---------------------------------------------------------------- requests

def can_enqueue(Q, unit):
    if unit in LIB.lib().get("no_enqueue", []):
        return False, f"{unit} has no enqueue privilege (it fixes small things in place or writes an open item)"
    if unit in Q["barred"]:
        r = next((x["id"] for x in Q["rulings"] if unit in x.get("involved", [])), "a ruling")
        return False, f"{unit} lost its enqueue rights for this run ({r}): write the disagreement as an open item"
    return True, None


def _item(Q, unit, kind, ref=None, spec=None, reason=None, allow=(), after=(), status="pending"):
    it = {"id": _next_id(Q["items"], "I"), "unit": unit, "kind": kind, "ref": ref, "spec": spec, "reason": reason,
          "allow": list(allow), "after": list(after), "status": status, "at": _now()}
    Q["items"].append(it)
    return it


def owner_request(sdir, units, spec, reason):
    """The owner asks for units to run again (e.g. a reviewer's item no step could make): the units in the order
    given, each after the one before, then the holistic pass again if it has already passed and is not named (it
    must see the change). Not an edge of the reopen graph (no caps, no resolver): the owner's call. The hard cap still
    holds. Returns the request with its items."""
    st, wf = _ctx(sdir)
    Q = load(sdir)
    if (st.get("current") or {}).get("unit"):
        raise QueueError(f"step '{st['current']['unit']}' is open: finish it first")
    if not spec or not reason:
        raise QueueError("an owner request needs the spec (what to do) and the owner's reason")
    units = [_unit(wf, u) for u in units]
    if not units:
        raise QueueError("name the unit(s) to run again")
    for u in units:
        if u not in passed(st):
            raise QueueError(f"'{u}' has not run yet: it will run in its turn; put the point in its brief instead")
    hol = [u for u in W.unit_ids(wf) if u == "holistic"]
    if hol and hol[0] in passed(st) and hol[0] not in units:
        units.append(hol[0])
    if room(Q, st, wf) < len(units):
        raise QueueError(f"the hard cap leaves room for {room(Q, st, wf)} run(s), the request needs {len(units)}")
    r = {"id": _next_id(Q["owner_requests"], "O"), "units": units, "spec": spec, "reason": reason, "at": _now(),
         "items": []}
    prev = None
    for u in units:
        it = _item(Q, u, "owner", r["id"], spec, reason, after=[prev] if prev else [])
        r["items"].append(it["id"])
        prev = it["id"]
    Q["owner_requests"].append(r)
    save(sdir, Q)
    for u in units:
        _sc(sdir, kind="reopen", unit=u, step=u, role="tool", result="queued", reason=reason, note=spec,
            **{"from": "owner"})
    return r


def withdraw(sdir, frm, rid, why):
    """The open step takes back a request it filed in this run (the need went away: an engine fix, a ruling read
    again) before the target runs: the request is `withdrawn`, its items are dropped; the edge stays in the graph (cycles, per-edge cap), the reopen budget gets it back."""
    st = _SS().load_state(sdir)
    cur = (st.get("current") or {}).get("unit")
    if cur != frm:
        raise QueueError(f"only the open step withdraws its own request ('{cur}' is open, not '{frm}')")
    Q = load(sdir)
    r = next((q for q in Q["requests"] if q["id"] == rid), None)
    if r is None or r["from"] != frm:
        raise QueueError(f"{rid} is not a request '{frm}' filed")
    if r["status"] != "queued":
        raise QueueError(f"{rid} is {r['status']}: only a queued request is withdrawn")
    if any(i["ref"] == rid and i["status"] not in ("pending", "held") for i in Q["items"]):
        raise QueueError(f"{rid}'s re-run has started: it cannot be withdrawn")
    if not why:
        raise QueueError("say why the request is withdrawn")
    r["status"] = "withdrawn"
    r["withdrawn"] = why
    gone = {i["id"] for i in Q["items"] if i["ref"] == rid}
    for i in Q["items"]:   # the target's re-run and the requester's own continuation after it
        if i["id"] in gone or (i["unit"] == frm and set(i["after"]) & gone):
            i["status"] = "dropped"
    save(sdir, Q)
    _sc(sdir, kind="reopen", unit=r["to"], step=r["to"], role="tool", result="withdrawn", note=why, **{"from": frm})
    return r


def request(sdir, frm, to, spec, reason, lock=None, rules=(), requeue_self=True):
    """File a request (V2 7.1). Returns {"status": "queued" | "held" | "open_item" | "declined" | "queued_by_tiebreak",
    "request", "items", "resolver", "message"}."""
    from . import resolver as RS
    st, wf = _ctx(sdir)
    Q = load(sdir)
    frm, to = _unit(wf, frm), _unit(wf, to)
    cur = (st.get("current") or {}).get("unit")
    if cur and cur != frm:
        raise QueueError(f"step '{cur}' is open: only the open step files a request (not '{frm}')")
    if not spec or not reason:
        raise QueueError("a request needs a short spec (what is needed) and the reason")
    if frm == to:
        raise QueueError("a step does not enqueue itself: fix it in this run")
    if to not in passed(st):
        raise QueueError(f"'{to}' has not run yet: it will read your ledger block; pass the point on as an open item")
    # lock: one id or several (request --lock repeats, 031 retro G16: Form's change broke L17 and L18 at once)
    locks = list(dict.fromkeys(x for x in ([lock] if isinstance(lock, str) else list(lock or ())) if x))
    if locks:
        known = {lk["id"] for lk in LG.all_locks(LG.load(os.path.join(sdir, "ledger.json")))}
        miss = [x for x in locks if x not in known]
        if miss:
            raise QueueError(f"lock {', '.join(repr(x) for x in miss)} is not in the ledger (tools/v2.py ledger show)")
    lock = ", ".join(locks) or None   # the text every record shows; `locks` is the list
    r = {"id": _next_id(Q["requests"], "Q"), "from": frm, "to": to, "spec": spec, "reason": reason, "lock": lock,
         "locks": locks, "rules": list(rules), "requeue_self": bool(requeue_self), "status": "queued", "at": _now(), "trigger": None}
    loop = {(e["from"], e["to"]) for e in wf["loops_back"]} | \
           {(e["to"], e["from"]) for e in wf["loops_back"] if e.get("mutual")}
    loop = {(_unit(wf, a), _unit(wf, b)) for a, b in loop}
    note = None if (frm, to) in loop else f"{frm} -> {to} is not one of the genre's loop-backs"
    ok, why = can_enqueue(Q, frm)
    if not ok:
        r["status"] = "refused"
        Q["requests"].append(r)
        add_open_item(Q, frm, f"(to {to}) {spec}: {reason}", "refused", r["id"])
        save(sdir, Q)
        _sc(sdir, kind="reopen", unit=to, step=to, role="tool", result="refused", note=why, reason=reason, lock=lock,
            **{"from": frm})
        return {"status": "open_item", "request": r, "items": [], "resolver": None, "message": why}
    pss = _SS().current_pass(st)
    if pss and to not in pss["units"]:
        r["status"] = "refused"
        Q["requests"].append(r)
        msg = (f"pass {pss['n']} ({pss['kind']}) reopened {', '.join(pss['units'])} only; '{to}' is frozen in it "
               "(a change there is a new version, the owner's call): written as an open item")
        add_open_item(Q, frm, f"(to {to}) {spec}: {reason}", "frozen", r["id"])
        save(sdir, Q)
        _sc(sdir, kind="reopen", unit=to, step=to, role="tool", result="refused", note=msg, reason=reason,
            lock=lock, **{"from": frm})
        return {"status": "open_item", "request": r, "items": [], "resolver": None, "message": msg}
    need = 2 if requeue_self else 1
    if room(Q, st, wf) < need:
        r["status"] = "refused"
        Q["requests"].append(r)
        msg = (f"the hard cap ({_SS().run_cap(st, wf)} steps run) leaves no room for this re-run once the units still "
               "owed are reserved: written as an open item")
        add_open_item(Q, frm, f"(to {to}) {spec}: {reason}", "hard_cap", r["id"])
        save(sdir, Q)
        _sc(sdir, kind="reopen", unit=to, step=to, role="tool", result="refused", note=msg, reason=reason,
            lock=lock, **{"from": frm})
        return {"status": "open_item", "request": r, "items": [], "resolver": None, "message": msg}
    trig = None if Q.get("resolver") else caps_trigger(Q, frm, to)
    Q["requests"].append(r)
    status = "held" if (trig or Q.get("resolver")) else "queued"
    r["status"] = status
    ist = "held" if status == "held" else "pending"
    a = _item(Q, to, "request", r["id"], spec, reason, allow=list(locks), status=ist)
    items = [a]
    if requeue_self:
        items.append(_item(Q, frm, "self", r["id"], f"continue after {to} re-runs ({r['id']})", reason,
                           after=[a["id"]], status=ist))
    res = None
    if trig:
        res = RS.open_case(Q, wf, trig, r)
    elif Q.get("resolver"):
        Q["resolver"]["requests"].append(r["id"])
        for x in (frm, to):
            if x not in Q["resolver"]["involved"]:
                Q["resolver"]["involved"].append(x)
        res = Q["resolver"]
    save(sdir, Q)
    _sc(sdir, kind="reopen", unit=to, step=to, role="creative", result=status, reason=reason, lock=lock,
        note="; ".join(x for x in (spec, note, (f"resolver {res['id']}: {res['trigger']}" if res else None)) if x),
        **{"from": frm})
    out = {"status": status, "request": r, "items": items, "resolver": res, "message": note}
    if res and res.get("status") == "pending":
        tb = RS.try_tie_break(sdir, wf)
        if tb:
            out["tie_break"] = tb
            out["status"] = load(sdir)["requests"][-1]["status"]
    return out


# ---------------------------------------------------------------- sync: steps run -> items, reviews, invalidation

def _serving(Q, unit):
    """The item a run of `unit` serves: a running one, else the first pending one whose `after` items are done."""
    done = {i["id"] for i in Q["items"] if i["status"] in ("done", "dropped")}
    for it in Q["items"]:
        if it["unit"] == unit and it["status"] == "running":
            return it
    for it in Q["items"]:
        if it["unit"] == unit and it["status"] == "pending" and all(a in done for a in it["after"]):
            return it
    return None


def next_review_round(Q, unit):
    """The review round a run of `unit` leads to, as `sync` will count it when the run passes: a run that serves a
    review_fix item is the next round of the unit's review (capped at review_rounds); any other run starts round 1.
    The step's begin record, its pack and the review pack all use this number (028: a Mix run requested by Master
    was "round 2" in its pack and "round 1 of 2" in its review)."""
    it = _serving(Q, unit)
    if it and it["kind"] == "review_fix":
        rv = Q["review"].get(unit) or {"round": 0}
        return min(rv.get("round", 0) + 1, LIB.lib()["review_rounds"])
    return 1


BAND_CHECKS = {"ring.tone": "palette"}   # {check: the step whose verdict it is on the whole premaster}


def band_owed(sdir, st, wf):
    """The units that still have to write the band (workflow.unwritten_band) of the session as it is now."""
    from . import layers as LY
    return W.unwritten_band(wf, LY.read_layers(os.path.join(sdir, "project")), passed(st))


def invalidate(sdir, Q, st, wf, unit, run_idx, earlier=False, only=None):
    """Smart invalidation (V2 7.1) after `unit` re-ran: later passed units run their checks; failures are queued.
    earlier=True (after a passing run of the unit that holds Form) checks the EARLIER passed units instead: their
    checks that read an arrangement (masking, a chorus section, a chord timeline) skipped at their own step-end and
    run now for the first time (029: Parts' clarity.masked_share failed from v027 on and nothing queued Parts). A
    failing BAND_CHECKS check is held there (Q["held"]) while the band is unwritten: the premaster is then a nearly
    bare lead (040: ring.tone reopened Palette on one, and passed once Groove had run). only ({unit: [check ids]}):
    just these checks, the held ones, once the band is written."""
    from . import checkrun as CR
    order = W.unit_ids(wf)
    p = set(passed(st))
    i = order.index(unit)
    targets = [u for u in (order if only else order[:i] if earlier else order[i + 1:]) if u in p
               and (only is None or u in only)]
    owed_band = band_owed(sdir, st, wf) if earlier else []
    owed = {i["unit"] for i in Q["items"] if i["status"] in ("pending", "held", "running")}
    pfrozen = set(PT.port_frozen(st))
    rec = {"after": unit, "run": run_idx, "checked": {}, "queued": [], "registry": None, "at": _now()}
    if earlier:
        rec["earlier"] = True
    if only is not None:
        rec["band"] = True
    verb = "passed" if earlier or only is not None else "re-ran"
    why = (f"{unit} gave the track its arrangement: checks that skipped at this unit's step-end now run" if earlier
           else "the band is written: a check held since Form runs on all of it" if only is not None
           else f"{unit} changed under this unit's work")
    for u in targets:
        res = CR.unit_checks(sdir, u, wf, invalidation=True, **({"ids": only[u]} if only else {}))
        if only:   # the built-in checks ran too: they are not what was held
            res = dict(res, results=[r for r in res["results"] if r["id"] in only[u]],
                       failed=[c for c in res["failed"] if c in only[u]])
        rec["registry"] = res["registry"]
        held = [c for c in res["failed"] if owed_band and BAND_CHECKS.get(c) in W.unit(wf, u)["steps"]
                and c not in waiting_checks(Q, u, p)]
        if earlier:
            Q.setdefault("held", {}).pop(u, None)
        if held:
            Q["held"][u] = held
            rec.setdefault("held", {})[u] = held
            res = dict(res, results=[r for r in res["results"] if r["id"] not in held],
                       failed=[c for c in res["failed"] if c not in held])
        rec["checked"][u] = res["failed"]
        if only is None:
            clear_check_items(Q, u)
        for r in res["results"]:
            if r["result"] in ("fail", "error"):
                _sc(sdir, kind="check", id=r["id"], unit=u, step=u, role="tool", result="fail",
                    note=f"invalidation after {unit} {verb}: {r.get('message', '')}"[:300],
                    value=r.get("value"), threshold=r.get("threshold"))
        waiting = waiting_checks(Q, u, p) & set(res["failed"])
        if waiting:
            rec.setdefault("deferred", {})[u] = sorted(waiting)
        blame, failed = port_regressions(sdir, st, wf, u, [c for c in res["failed"] if c not in waiting], unit)
        for c, ids in blame.items():   # a kept unit's check that passed at the port: the unit that changed broke it
            spec = _regression_spec(u, c, ids, res)
            rec.setdefault("blamed", {})[u] = {c: ids}
            if c in owed:
                continue
            if room(Q, st, wf) >= 1:
                _item(Q, c, "invalidation", f"run{run_idx}", spec[:400],
                      f"{c} changed a layer since the port and the kept {u} no longer passes")
                rec["queued"].append(c)
                owed.add(c)
            else:
                add_open_item(Q, c, f"failing checks, no room to re-run (hard cap): {spec}"[:400], "hard_cap",
                              f"run{run_idx}", supersede="failing checks, no room to re-run")
        if not failed or u in owed:
            continue
        msg = "; ".join(f"{r['id']}: {r.get('message', '')}".strip(": ") for r in res["results"]
                        if r["id"] in failed)
        if u in pfrozen:
            add_open_item(Q, u, f"failing checks on the ported composition ({PORT_NOTE}): {msg}"[:400], "port",
                          f"run{run_idx}")
            continue
        if room(Q, st, wf) >= 1:
            _item(Q, u, "invalidation", f"run{run_idx}", f"re-check after {unit} {verb}: {msg}"[:400], why)
            rec["queued"].append(u)
            owed.add(u)
        else:
            add_open_item(Q, u, f"failing checks, no room to re-run (hard cap): {msg}"[:400], "hard_cap",
                          f"run{run_idx}", supersede="failing checks, no room to re-run")
    Q["invalidation"].append(rec)
    return rec


NOTE_LAYERS = ("harmony", "melody", "groove", "form", "parts", "performance", "detail")


def port_regressions(sdir, st, wf, u, failed, trigger=None):
    """({culprit unit: [check ids]}, the rest of `failed`). The checks of a unit the port kept that passed on the
    ported layers and fail now are a regression caused by the unit that changed a layer since, not by the kept unit
    (030: melody.phrase_rests passed on the v1 lines and failed only after Parts filled the rests; it was filed as an
    open item on the frozen ported composition and nobody was queued). The culprit is the unit that ran since the port
    and changed a layer that differs from what the port wrote: `trigger` (the unit whose run led to the check) first,
    then a unit that changed a note-bearing layer, then the most recent. None found: nothing is blamed."""
    base = PT.port_checks(st, u)
    reg = [c for c in failed if c in base]
    if not reg:
        return {}, list(failed)
    c = culprit(sdir, st, wf, u, trigger)
    if not c:
        return {}, list(failed)
    return {c: reg}, [x for x in failed if x not in reg]


def culprit(sdir, st, wf, u, trigger=None):
    """The unit to blame for a kept unit's regression (port_regressions), or None."""
    changed = set(PT.changed_layers(sdir, st))
    if not changed:
        return None
    last = {}
    for i, r in enumerate(st.get("steps_run", [])):
        if not r.get("port") and r.get("result") == "pass":
            last[r["unit"]] = i
    ids = W.unit_ids(wf)
    cands = []
    for x, i in last.items():
        if x == u or x not in ids:
            continue
        ly = W.unit(wf, x)["layers"]
        hit = (set(LIB.layers()) if ly == "all" else set(ly)) & changed
        if hit:
            cands.append((x == trigger, bool(hit & set(NOTE_LAYERS)), i, x))
    return max(cands)[3] if cands else None


def _regression_spec(u, c, ids, res):
    msg = "; ".join(f"{r['id']}: {r.get('message', '')}".strip(": ") for r in res["results"] if r["id"] in ids)
    return (f"checks of {u} (kept by the port) passed on the ported layers and fail since {c} changed them: {msg}; "
            f"restore what they need in {c}'s layers")


def complete_gate(sdir, Q, st, wf):
    """Before the track is complete: every passed unit's enabled checks run against the final layers (the
    snapshot-diff checks excepted, checkrun.OWN_DIFF). A unit whose error check fails is queued (an `invalidation`
    item, ref `complete`); a failure the gate already queued once and that still fails, a unit a reopening pass froze,
    or no room under the hard cap becomes an open item (source `check`), so no error check fails unqueued and
    unreported (029 reached 'complete' with Parts' clarity.masked_share failing). Runs once per steps_run length.
    Returns the units queued."""
    from . import checkrun as CR
    n = len(st["steps_run"])
    G = Q.setdefault("gate", {"run": None, "seen": []})
    if G.get("run") == n:
        return []
    G["run"] = n
    seen = {tuple(x) for x in G.get("seen") or []}
    pss = _SS().current_pass(st)
    owed = {i["unit"] for i in Q["items"] if i["status"] in ("pending", "held", "running")}
    have = {(o["unit"], o["text"]) for o in Q["open_items"]}
    p = set(passed(st))
    pfrozen = set(PT.port_frozen(st))
    queued = []
    rec = {"after": "complete", "run": n, "checked": {}, "queued": [], "registry": None, "at": _now(), "gate": True}
    for u in [x for x in W.unit_ids(wf) if x in p]:
        res = CR.unit_checks(sdir, u, wf, invalidation=True)
        rec["registry"] = res["registry"]
        rec["checked"][u] = res["failed"]
        if clear_check_items(Q, u):
            have = {(o["unit"], o["text"]) for o in Q["open_items"]}
        if not res["failed"]:
            continue
        for r in res["results"]:
            if r["id"] in res["failed"]:
                _sc(sdir, kind="check", id=r["id"], unit=u, step=u, role="tool", result="fail",
                    note=f"completion gate: {r.get('message', '')}"[:300], value=r.get("value"),
                    threshold=r.get("threshold"))
        blame, failed = port_regressions(sdir, st, wf, u, res["failed"])
        for c, ids in blame.items():   # a kept unit's check that passed at the port: the unit that changed broke it
            spec = _regression_spec(u, c, ids, res)
            rec.setdefault("blamed", {})[u] = {c: ids}
            fresh = [x for x in ids if (u, x) not in seen]
            if c in owed:
                continue
            if fresh and not (pss and c not in pss["units"]) and room(Q, st, wf) >= 1:
                _item(Q, c, "invalidation", "complete", spec[:400],
                      "the track is not complete while an error check of the kept composition fails")
                seen |= {(u, x) for x in ids}
                queued.append(c)
                rec["queued"].append(c)
                owed.add(c)
                continue
            why = "still failing after the gate re-ran it" if not fresh else "frozen or no room under the hard cap"
            text = f"checks fail on the finished layers ({why}): {spec}"[:400]
            if (c, text) not in have:
                add_open_item(Q, c, text, "check", "complete", supersede="checks fail on the finished layers")
                have.add((c, text))
        if not failed:
            continue
        msg = "; ".join(f"{r['id']}: {r.get('message', '')}".strip(": ") for r in res["results"]
                        if r["id"] in failed)
        new = [c for c in failed if (u, c) not in seen]
        frozen = bool(pss) and u not in pss["units"]
        ported = u in pfrozen
        if u in owed:
            continue
        if new and not frozen and not ported and room(Q, st, wf) >= 1:
            _item(Q, u, "invalidation", "complete", f"checks fail on the finished layers: {msg}"[:400],
                  "the track is not complete while an error check of this unit fails")
            seen |= {(u, c) for c in failed}
            queued.append(u)
            rec["queued"].append(u)
            continue
        why = ("the pass froze this unit" if frozen else PORT_NOTE if ported else "still failing after the gate re-ran it" if not new
               else "no room under the hard cap")
        text = f"checks fail on the finished layers ({why}): {msg}"[:400]
        if (u, text) not in have:
            add_open_item(Q, u, text, "check", "complete", supersede="checks fail on the finished layers")
            have.add((u, text))
    G["seen"] = sorted([list(x) for x in seen])
    Q["invalidation"].append(rec)
    save(sdir, Q)
    return queued


def sync(sdir):
    st, wf = _ctx(sdir)
    Q = load(sdir)
    runs = st["steps_run"]
    rounds = LIB.lib()["review_rounds"]
    changed = False
    for idx in range(Q["synced"], len(runs)):
        r = runs[idx]
        changed = True
        if r.get("result") not in ("pass", "deferred"):   # a deferred step closes as done (session.CLOSED_DONE)
            continue
        u = r["unit"]
        it = _serving(Q, u)
        kind = it["kind"] if it else ("first" if not r.get("reopen") else "manual")
        if it:
            it["status"], it["run"] = "done", idx
            if it["kind"] == "request":
                for q in Q["requests"]:
                    if q["id"] == it["ref"] and q["status"] == "queued":
                        q["status"] = "done"
        # a `self` item ("continue after the target re-runs") is answered by any passing run of its unit once its
        # target has run: a run that served another item closes it too (retro 033 G2: Song served its invalidation
        # item I6 after handing off with Q2; the continuation I8 stayed pending, `next` asked for one more song run
        # and the review was deferred to it)
        closed = {i["id"] for i in Q["items"] if i["status"] in ("done", "dropped")}
        for x in Q["items"]:
            if x["unit"] == u and x["kind"] == "self" and x["status"] == "pending" and all(a in closed for a in x["after"]):
                x["status"], x["run"] = "done", idx
        rv = Q["review"].get(u) or {"round": 0, "episode": 0}
        if kind == "review_fix":
            rv = dict(rv, round=rv["round"] + 1, pending=True)
        else:
            rv = {"round": 1, "pending": True, "episode": rv.get("episode", 0) + 1}
        rv["round"] = min(rv["round"], rounds)
        rv["run"] = idx
        Q["review"][u] = rv
        if any(i["unit"] == u and i["kind"] == "self" and i["status"] in ("pending", "held") for i in Q["items"]):
            # it re-enqueued itself: its work is still pending, so the review waits for that run (reviewed then)
            rv["pending"], rv["deferred"] = False, True
            Q["review"][u] = rv
        if r.get("reopen") and kind in ("request", "ruling", "invalidation", "self", "manual", "owner"):
            invalidate(sdir, Q, st, wf, u, idx)
        if u in W.unit_ids(wf) and "form" in W.unit(wf, u)["steps"]:
            invalidate(sdir, Q, st, wf, u, idx, earlier=True)
        if Q.get("held") and not band_owed(sdir, st, wf):
            held, Q["held"] = Q["held"], {}
            invalidate(sdir, Q, st, wf, u, idx, only=held)
    Q["synced"] = len(runs)
    if changed:
        save(sdir, Q)
    return Q


# ---------------------------------------------------------------- review rounds

_CLOSE = r"(?:closed|answered|resolved)"
_RULE = re.compile(r"([a-z_]+)\.([a-z0-9_]+)\.(R\d+)(?!\d)")


def _rule_of(text):
    """(step, R number) of the rule id a review item starts with ('performance.general.R15: ...'), or None."""
    m = _RULE.match(str(text).strip())
    return (m.group(1), m.group(3)) if m else None


def _rule_rx(step, r):
    """The rule in a line: its full id, or short as 'performance R15'."""
    return rf"\b{step}(?:\.[a-z0-9_]+\.|\s+){r}(?!\d)"


def closed_items(items, records, lines):
    """The items a holistic pass closed: named by a change record's `item` (the item's text, a quoted part of at least
    four words, or its rule id), or by a ledger line that says so ('performance R15 closed', 'closed
    performance.general.R15'): a rule id cited as a reason, or with 'not' or 'still' before the word, closes nothing.
    A rule id counts only when one open item carries it."""
    rules = [_rule_of(i["text"]) for i in items]
    out = []
    for i, rl in zip(items, rules):
        t = str(i["text"]).strip()
        rx = _rule_rx(*rl) if rl and rules.count(rl) == 1 else None
        hit = any(x and (x == t or (len(x.split()) >= 4 and x in t) or (rx and re.fullmatch(rx, x))) for x in records)
        if not hit and rx:
            after = (rx + r"(?:(?!\bR\d|\bnot\b|n't\b|\bcannot\b|\bnever\b|\bstill\b)[^;]){0,40}?\b" + _CLOSE + r"\b")
            before = rf"(?<!not )\b{_CLOSE}:?\s+" + rx
            hit = any(re.search(after, x) or re.search(before, x) for x in lines)
        if hit:
            out.append(i)
    return out


def _holistic_closes(sdir, Q, unit):
    """closed_items over the open items reviews filed, from the pass's ledger block and the layers' change records."""
    from . import layers as LY
    b = LG.latest_block(LG.load(os.path.join(sdir, "ledger.json")), unit) or {}
    recs = [str((r or {}).get("item") or "").strip() for ly in LY.read_layers(os.path.join(sdir, "project")).values()
            for r in ((ly or {}).get("marks") or {}).get("changes") or [] if isinstance(r, dict)]
    return closed_items([i for i in Q["open_items"] if i.get("source") in ("review", "review_note")], recs,
                        [str(x) for k in ("decisions", "open") for x in b.get(k) or []])


def record_review(sdir, unit, verdict, items=(), model=None, note=None, tokens_in=None, tokens_out=None,
                  cost_usd=None, opens=()):
    """A reviewer verdict (V2 3.3). verdict: pass | fail (with items). `opens`: open items for later steps, with
    either verdict (a cross-layer problem the reviewer saw that is not this unit's fail): they go into the queue's
    open items (source `review_note`), which every later pack and the holistic worklist carry, and into the scorecard
    entry (`open`), which makes them a valid cause of a holistic change record (041 G1). A pass of the holistic unit
    confirms what that pass closed: the open items of any unit's reviews its change records or its ledger block name
    as closed are dropped (`closed`; 040 G7). Returns {"action": "pass" | "retry" | "move_on", "round",
    "open_items", "closed"}."""
    st, wf = _ctx(sdir)
    Q = sync(sdir)
    unit = _unit(wf, unit)
    rv = Q["review"].get(unit)
    if not rv or not rv.get("pending"):
        raise QueueError(f"no review is pending for '{unit}' (tools/v2.py next says what runs now)")
    if verdict not in ("pass", "fail"):
        raise QueueError("verdict is pass or fail")
    items, opens = [x for x in items if x], [x.strip() for x in opens or () if x and x.strip()]
    if verdict == "fail" and not items:
        raise QueueError("a fail names its items (--item, one per failed goal, citing the rule id)")
    rounds = LIB.lib()["review_rounds"]
    mdl = model or W.model_for(wf, unit, role="reviewer")
    _sc(sdir, kind="review", unit=unit, step=unit, model=mdl, role="reviewer", round=rv["round"], result=verdict,
        items=items or None, open=opens or None, note=note, tokens_in=tokens_in, tokens_out=tokens_out,
        cost_usd=cost_usd)
    rv["pending"] = False
    rv["last"] = {"verdict": verdict, "items": items, "model": mdl, "at": _now()}
    out = {"unit": unit, "round": rv["round"], "verdict": verdict, "open_items": []}
    if verdict == "pass":
        out["action"] = "pass"
        # a pass answers the unit's earlier review items: they stay with the reviewer's failed rounds in the
        # scorecard, not in open_items (retro 032 G5: a fixed mix item went on to the owner after the pass)
        keep = [i for i in Q["open_items"] if not (i.get("unit") == unit and i.get("source") == "review")]
        out["dropped"] = len(Q["open_items"]) - len(keep)
        Q["open_items"] = keep
        if "holistic" in W.unit(wf, unit)["steps"]:
            gone = _holistic_closes(sdir, Q, unit)
            Q["open_items"] = [i for i in keep if not any(i is g for g in gone)]
            out["closed"] = [i["text"] for i in gone]
    elif rv["round"] < rounds and room(Q, st, wf) >= 1:
        _item(Q, unit, "review_fix", f"review{rv['round']}", "fix the review's items: " + "; ".join(items),
              f"review round {rv['round']} failed")
        out["action"] = "retry"
    else:
        why = f"round{rv['round']}" if rv["round"] >= rounds else "hard_cap"
        for x in items:
            out["open_items"].append(add_open_item(Q, unit, x, "review", why))
        out["action"] = "move_on"
    have = {o["text"] for o in Q["open_items"]}
    for x in [x for x in dict.fromkeys(opens) if x not in have]:
        out["open_items"].append(add_open_item(Q, unit, x, "review_note", f"round{rv['round']}"))
    save(sdir, Q)
    return out


# ---------------------------------------------------------------- what runs next

def _begin_cmd(sess, unit, it=None, model=None):
    c = f"python3 tools/v2.py step-begin {sess} {unit}"
    if it:
        frm = {"request": None, "self": "queue", "invalidation": "invalidation", "review_fix": "review",
               "ruling": "resolver", "owner": "owner"}.get(it["kind"])
        if it["kind"] == "request":
            frm = it.get("from") or "queue"
        c += f" --requested-by {frm} --reason {json.dumps(it.get('reason') or it['kind'])}"
        if it.get("allow"):
            c += f" --lock {','.join(it['allow'])}"
    if model:
        c += f" --model {model}"
    return c


def next_action(sdir):
    """What the orchestrator runs now: {"action": ..., ...}. Actions: finish_step, resolve, review, run_step, retro,
    retro_check, retro_apply, retro_fix (the post-delivery retro and its engine fixes, before done or hard_cap: engine/v2/retro.py), done, hard_cap."""
    st, wf = _ctx(sdir)
    sess = st["name"]
    if st.get("current"):
        cur = st["current"]
        Q = load(sdir)
        it = next((i for i in Q["items"] if i["status"] == "running" and i["unit"] == cur["unit"]), None)
        allow = " ".join(f"--allow {a}" for a in (it or {}).get("allow", []))
        return {"action": "finish_step", "unit": cur["unit"],
                "say": f"step '{cur['unit']}' is open: its agent finishes, then step-end",
                "command": f"python3 tools/v2.py step-end {sess} {allow}".strip()}
    Q = sync(sdir)
    if Q.get("resolver") and Q["resolver"].get("status") == "pending":
        R = Q["resolver"]
        return {"action": "resolve", "case": R["id"], "trigger": R["trigger"], "involved": R["involved"],
                "model": resolver_model(wf),
                "say": f"resolver {R['id']} ({R['trigger']}: {R['detail']}): run the resolver agent "
                       f"(prompts/v2/resolver.md) on its pack, then apply its ruling",
                "command": f"python3 tools/v2.py resolve pack {sess}",
                "then": f"python3 tools/v2.py resolve apply {sess} --ruling <ruling.json>"}
    for u, rv in Q["review"].items():
        if rv.get("pending"):
            return {"action": "review", "unit": u, "round": rv["round"], "model": W.model_for(wf, u, role="reviewer"),
                    "say": f"review '{u}' round {rv['round']} of {LIB.lib()['review_rounds']} "
                           "(prompts/v2/reviewer.md, Sonnet)",
                    "command": f"python3 tools/v2.py review-pack {sess} {u}",
                    "then": f"python3 tools/v2.py review {sess} {u} --verdict pass|fail [--item ...]"}
    cap = _SS().run_cap(st, wf)
    pss = _SS().current_pass(st)
    done_ids = {i["id"] for i in Q["items"] if i["status"] in ("done", "dropped")}
    pend = [i for i in Q["items"] if i["status"] == "pending" and all(a in done_ids for a in i["after"])]
    order = W.unit_ids(wf)
    pick = None
    fixes = [i for i in pend if i["kind"] == "review_fix"]
    if fixes:
        pick = fixes[0]
    elif pend:
        pick = sorted(pend, key=lambda i: (order.index(i["unit"]), int(i["id"][1:])))[0]
    p = passed(st)
    first = next((u for u in order if u not in p), None)
    if pick is None and first is None and complete_gate(sdir, Q, st, wf):
        return next_action(sdir)
    if pick is None and first is None:
        say = "every unit has passed and the queue is empty: the track is complete"
        if pss:
            say = (f"pass {pss['n']} ({pss['kind']} from {pss['unit']}) is complete: deliver the candidate with the "
                   "A/B to the owner; nothing is published before their approval by ear (AGENTS.md rule 11)")
        term = {"action": "done", "say": say, "open_items": Q["open_items"], "pass": pss["n"] if pss else 1}
        return _retro_first(sdir, st, wf, term)
    if _SS().runs_used(st) >= cap:
        left = [i for i in Q["items"] if i["status"] in ("pending", "held")]
        for i in left:
            i["status"] = "dropped"
            add_open_item(Q, i["unit"], f"not run (hard cap): {i.get('spec')}", "hard_cap", i["id"])
        save(sdir, Q)
        term = {"action": "hard_cap", "say": f"hard cap reached ({cap} steps run"
                + (f" in pass {pss['n']}" if pss else "") + "): the track ends here",
                "open_items": Q["open_items"], "not_run": [first] if first else []}
        return _retro_first(sdir, st, wf, term)
    if pick:
        u = pick["unit"]
        frm = None
        if pick["kind"] == "request":
            frm = next((q["from"] for q in Q["requests"] if q["id"] == pick["ref"]), None)
        it = dict(pick, **({"from": frm} if frm else {}))
        return {"action": "run_step", "unit": u, "item": pick["id"], "kind": pick["kind"], "spec": pick.get("spec"),
                "reason": pick.get("reason"), "allow": pick.get("allow", []), "rerun": True,
                "model": W.model_for(wf, u, override=st.get("creative_model")),
                "say": f"re-run '{u}' ({pick['kind']} {pick.get('ref') or ''}): {pick.get('spec') or ''}".strip(),
                "command": f"python3 tools/v2.py step-pack {sess} {u}",
                "begin": _begin_cmd(sess, u, it),
                "end": f"python3 tools/v2.py step-end {sess}" + "".join(f" --allow {a}" for a in pick.get("allow", []))}
    allow = PT.fill_allow(sdir, st, first)
    say = _first_say(st, first, pss, allow)
    return {"action": "run_step", "unit": first, "rerun": False, "allow": allow,
            "model": W.model_for(wf, first, override=st.get("creative_model")),
            "say": say,
            "command": f"python3 tools/v2.py step-pack {sess} {first}",
            "begin": _begin_cmd(sess, first),
            "end": f"python3 tools/v2.py step-end {sess}" + "".join(f" --allow {a}" for a in allow)}


def _first_say(st, first, pss, allow):
    """The line `next` prints for a unit's first run (in the track or in a pass). A unit the port kept and passed
    that runs again in a later pass is a pass unit, not a fill-in (030 pass 2 crashed here on groove)."""
    say = f"run '{first}' (first run)"
    if pss and first in pss["units"]:
        say = f"run '{first}' (pass {pss['n']}, {pss['kind']} from {pss['unit']}: {pss['reason']})"
    fill = PT.fill_units(st)
    if first in fill and first in PT.port_frozen(st, fill=True):
        say = (f"run '{first}' (kept by the port, failing {', '.join(fill[first])}: it fills in what "
               "they ask" + ("; its port locks are allowed and retaken at step-end)" if allow else ")"))
    return say


def mark_running(sdir, unit):
    """Called at step-begin: the item this run serves turns `running` (so step-end can pass its allowed locks)."""
    Q = load(sdir)
    it = _serving(Q, unit)
    if it and it["status"] == "pending":
        it["status"] = "running"
        save(sdir, Q)
    return it


def running_allow(sdir, unit):
    """The locks the open run of `unit` may change: its running item's, and on a fill-in unit's first run after a
    port the port locks on its own layers (port.fill_allow)."""
    Q = load(sdir)
    it = next((i for i in Q["items"] if i["status"] == "running" and i["unit"] == unit), None)
    out = list((it or {}).get("allow", []))
    return out + [a for a in PT.fill_allow(sdir, _SS().load_state(sdir), unit) if a not in out]


def _retro_first(sdir, st, wf, term):
    """Before done or hard_cap: this pass's retro (engine/v2/retro.py), unless it has run."""
    from . import retro as RT
    return RT.pending_action(sdir, st, wf, term) or term


def resolver_model(wf):
    m = W.model_for(wf, "resolver", role="resolver")
    return m


def show(sdir):
    Q = load(sdir)
    lines = []
    for r in Q["requests"]:
        lines.append(f"  {r['id']} {r['from']} -> {r['to']} [{r['status']}] {r['spec']} (why: {r['reason']}"
                     f"{'; breaks ' + r['lock'] if r.get('lock') else ''})")
    for i in Q["items"]:
        if i["status"] in ("pending", "held", "running"):
            lines.append(f"  {i['id']} {i['unit']} {i['kind']} [{i['status']}] {i.get('spec') or ''}"
                         + (f" after {','.join(i['after'])}" if i["after"] else ""))
    E = edges(Q)
    if E:
        lines.append("  graph: " + ", ".join(f"{a}->{b} x{n}" for (a, b), n in E.items())
                     + f"; reopenings {len(accepted(Q))}/{LIB.lib()['reopen_budget']}")
    if Q.get("resolver"):
        R = Q["resolver"]
        lines.append(f"  resolver {R['id']} [{R['status']}] {R['trigger']}: {R['detail']} (involved "
                     f"{', '.join(R['involved'])})")
    if Q["barred"]:
        lines.append(f"  no enqueue rights: {', '.join(Q['barred'])}")
    for o in Q["open_items"]:
        lines.append(f"  open ({o['source']}, {o['unit']}): {o['text']}")
    return "\n".join(lines) or "  (empty)"
