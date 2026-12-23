"""Remixing, remastering and new versions of a v2 track: reopening a finished layered project (docs/V2.md 7.4).

A v2 track is remixed by reopening ONE unit of its workflow in the same session folder (restored from the bucket with
`tools/upload_track.py --fetch <id>` when it is not in the workspace). The reopening starts a new PASS of the track
(the first make is pass 1); the unit and every unit after it in the workflow run again, in order, each checked,
reviewed and logged in the ledger as in the first make. A v1 track is ported instead
(tools/v2.py port, docs/V2.md "Porting a v1 track").

  kind         reopened unit                            what may change
  remaster     master                                   the master layer only
  remix        mix or holistic (then holistic, master)  the mix (and, in the holistic pass, small cross-layer fixes
                                                        under the locks); the composition is frozen
  new_version  any earlier unit (--new-version)         that unit and everything after it; the owner asked for a
                                                        compositional change

  reopen(sdir, unit, reason, new_version=False, render=None, brief=None, by="owner", engine=None)
      engine: the owner moves the track to that engine version (brief.engine, MANUAL "engine"; not on a remaster),
      recorded in the reopen block's decisions and the pass record. Refuses unless the track is finished (`tools/v2.py next` says done or hard_cap: no open step, no pending review,
      resolver or queue item). Then:
      1. releases the locks the pass's units took (their ledger blocks; ruling locks are never released) with one
         ledger block (step "reopen", unit "pass:<n>", `released`: the lock ids), so the re-run units can change
         their own layers and take their locks again in their own blocks; every earlier unit's lock holds (a new
         version of a ported track also releases the port's locks on the re-run units' layers, engine/v2/port.py);
      2. archives the queue's requests, items, reviews and invalidation under queue.json `passes` and starts them
         afresh (open items and rulings carry over; enqueue rights come back);
      3. appends the pass to v2.json `passes`: {n, kind, unit, units, reason, base, cap, render, released, brief,
         frozen, by, at}; its hard cap is 2 x its units (the section 12 factor applied to the pass);
      4. records a scorecard `reopen` entry (from: who asked, the reason, the pass in the note).
      A ported track (composition mode) ported before the port declared the kept v1 lead lines given: they are
      declared first (port.declare_given: brief.given, locked in a port ledger block). Then the units the port passed that have not run since run their error checks
      again (port.recheck_kept); a failing one becomes a fill-in unit, as at a new port, and runs first in the pass
      (pass `fill`; the pass's cap counts it). 030 was ported before the port checked its kept units: Brief and Song
      stayed 'ported, runs 0' with brief.fields, harmony.chart_complete and song.forms_and_sketch failing.
      Every write of the reopening (brief, ledger, queue, v2.json, scorecard) lands together or not at all: a failure
      after the given was declared puts the files back as they were (atomic.kept_on_error), and a retry starts clean.
      `tools/v2.py next` then runs the pass's units as first runs of the pass; each is reviewed again, and a request to
      a unit outside the pass becomes an open item (the composition stays frozen).
  kind_of(wf, unit)     remaster | remix | new_version
  units_from(wf, unit)  the unit and every unit after it
  passes(sdir)          the passes recorded in v2.json
"""
import datetime
import os

from . import ledger as LG
from .atomic import kept_on_error
from . import library as LIB
from . import port as PT
from . import queue as QU
from . import scorecard as SC
from . import workflow as W

TAIL = ("mix", "holistic", "master")
FROZEN = {
    "remaster": "Only the master layer changes; every other layer is frozen and its locks hold.",
    "remix": "The composition is frozen: only the reopened units' layers change (the holistic pass's small fixes stay "
             "under the locks); every earlier step's lock holds.",
    "new_version": "Units before the reopened one are frozen and their locks hold; the reopened unit and every unit "
                   "after it run again.",
}


class RemixError(ValueError):
    pass


def _now():
    return datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def kind_of(wf, unit):
    steps = set(W.unit(wf, unit)["steps"])
    if steps <= {"master"}:
        return "remaster"
    if steps <= set(TAIL):
        return "remix"
    return "new_version"


def units_from(wf, unit):
    order = W.unit_ids(wf)
    return order[order.index(unit):]


def passes(sdir):
    from . import session as SS
    return list(SS.load_state(sdir).get("passes") or [])


def reopen(sdir, unit, reason, new_version=False, render=None, brief=None, by="owner", engine=None):
    from . import session as SS
    st = SS.load_state(sdir)
    wf = SS.workflow_of(st)
    if not reason or not reason.strip():
        raise RemixError("a reopening needs the reason (what the owner asked for, or what the measurements show)")
    if st.get("current"):
        raise RemixError(f"step '{st['current']['unit']}' is open: finish it first")
    try:
        unit = QU._unit(wf, unit)
    except QU.QueueError as e:
        raise RemixError(str(e))
    nx = QU.next_action(sdir)
    if nx["action"] not in ("done", "hard_cap"):
        raise RemixError(f"the track is not finished ({nx['action']}: {nx['say']}): finish it with tools/v2.py next "
                         "before reopening it")
    kind = kind_of(wf, unit)
    if kind == "new_version" and not new_version:
        raise RemixError(f"'{unit}' is part of the composition: reopening it makes a new version of the track, not a "
                         "remix. Only when the owner asked for that: --new-version. A remix reopens mix or holistic, "
                         "a remaster master")
    units = units_from(wf, unit)
    if engine is not None:  # the owner moves the track to a later engine (MANUAL "engine"): it changes how it sounds
        if not isinstance(engine, int) or not 1 <= engine <= SS.ENGINE_VERSION:
            raise RemixError(f"engine {engine!r}: the versions are 1 to {SS.ENGINE_VERSION}")
        if kind == "remaster":
            raise RemixError("a remaster changes the master layer only: a new engine changes the instruments' sound, "
                             "so it needs a pass that renders again from mix (a remix) or earlier")
    # everything below writes (brief, ledger, queue, v2.json, scorecard) and can still fail after an earlier write
    # (a check raising in recheck_kept after declare_given wrote brief.given): all of it lands or none of it does
    P = SS.paths(sdir)
    with kept_on_error([os.path.join(P["project"], "brief.json"), P["ledger"], QU.path(sdir), P["state"],
                        P["scorecard"]]):
        return _reopen_writes(sdir, st, wf, unit, kind, units, reason, render, brief, by, engine)


def _reopen_writes(sdir, st, wf, unit, kind, units, reason, render, brief, by, engine):
    from . import session as SS
    given = None
    if (st.get("port") or {}).get("mode") == "composition" and "given" not in st["port"]:
        # ported before the port declared the kept v1 lead lines given (030): declare them now, before the checks
        given = PT.declare_given(sdir, st, wf)
    L = LG.load(SS.paths(sdir)["ledger"])
    gone = LG.released(L)
    rel = [lk["id"] for b in L["blocks"] if b.get("unit") in units and b.get("step") not in ("resolver", "reopen")
           for lk in b.get("locked") or [] if not lk.get("ruling") and lk["id"] not in gone]
    if kind == "new_version":  # a ported track (engine/v2/port.py): the port's locks on the re-run units' layers go too
        own = {ly for u in units for ly in (W.unit(wf, u)["layers"] if W.unit(wf, u)["layers"] != "all" else [])}
        rel += [lk["id"] for b in L["blocks"] if b.get("step") == "port" for lk in b.get("locked") or []
                if lk.get("layer") in own and lk.get("layer") != "brief" and lk["id"] not in gone]
    n = len(st.get("passes") or []) + 2
    reason = " ".join(reason.split())
    dec = [f"pass {n}: {kind} from {unit}, by {by}: {reason[:400]}", f"runs again, in order: {', '.join(units)}"]
    old_engine = None
    if engine is not None:
        import json
        bp = os.path.join(SS.paths(sdir)["project"], "brief.json")
        bj = json.load(open(bp))
        old_engine = bj.get("engine", 1)
        bj["engine"] = engine
        with open(bp, "w") as f:
            json.dump(bj, f, indent=1)
        dec.append(f"brief.engine {old_engine} -> {engine}, by {by}: the pass renders on engine {engine}")
    # a ported track: the units the port kept and passed run their error checks again; a failing one becomes a
    # fill-in unit that runs first, as at a new port (030 was ported before the port checked them, f3537e3)
    fill = PT.recheck_kept(sdir, st, wf, skip=units)
    if given:
        dec.append(f"the kept v1 lead lines declared given (ledger block {given.get('ledger_block', '-')}): "
                   f"{', '.join(given['lines']) or 'none still as v1 wrote them'}"[:400])
    if fill:
        dec.append("kept by the port but failing their checks, run first to fill in: "
                   + "; ".join(f"{u} ({', '.join(c)})" for u, c in fill.items()))
    b = LG.new_block(L, "reopen", f"pass:{n}", by, None, dec, [], [],
                     {"version": render, "readout": f"the version this {kind} starts from"}, released=rel)
    LG.append(L, b)
    LG.save(SS.paths(sdir)["ledger"], L)
    Q = QU.load(sdir)
    Q.setdefault("passes", []).append({"pass": n - 1, "requests": Q["requests"], "items": Q["items"],
                                       "review": Q["review"], "invalidation": Q["invalidation"],
                                       "barred": Q["barred"], "at": _now()})
    Q.update(requests=[], items=[], review={}, invalidation=[], barred=[], held={}, resolver=None,
             gate={"run": None, "seen": []}, synced=len(st["steps_run"]))
    for u in fill:   # its 'failing checks on the ported composition' items: the unit now runs to answer them
        QU.clear_check_items(Q, u)
    QU.save(sdir, Q)
    rec = {"n": n, "kind": kind, "unit": unit, "units": units, "reason": reason, "base": len(st["steps_run"]),
           "cap": LIB.lib()["steps_run_cap_factor"] * (len(units) + len(fill)), "render": render, "released": rel,
           "brief": brief, "frozen": FROZEN[kind], "by": by, "at": _now(), "ledger_block": b["n"]}
    if engine is not None:
        rec["engine"] = {"from": old_engine, "to": engine}
    if fill:
        rec["fill"] = fill
    st.setdefault("passes", []).append(rec)
    SS.save_state(sdir, st)
    P = SS.paths(sdir)["scorecard"]
    S = SC.load(P)
    SC.add(S, kind="reopen", unit=unit, step=unit, role="tool", result=kind, reason=reason, **{"from": by},
           note=f"pass {n}: {kind}; runs {', '.join(units)}; released {', '.join(rel) or 'no locks'}")
    SC.save(P, S)
    return rec
