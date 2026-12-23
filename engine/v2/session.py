"""A v2 session on disk, and the step lifecycle with its ownership diff (docs/V2.md sections 4, 5, 7.2, 10, 12).

  sessions/NNN-name/
    v2.json          session state: genre, lead mode, creative model, the steps run, the open step
    project/<layer>.json   the layered project (engine/v2/layers.py)
    ledger.json      the track ledger (engine/v2/ledger.py)
    scorecard.json   the scorecard (engine/v2/scorecard.py)
    .v2/snap/        the snapshot taken at step-begin; on a pass it moves to .v2/last (kept for the review's re-run
                     of the checks) until the next step-begin
    queue.json       the queue (engine/v2/queue.py)

Passes (V2 7.4; engine/v2/remix.py): the first make of the track is pass 1. A remaster, remix or new version reopens a
unit with `reopen` and appends a pass to v2.json `passes`: {"n", "kind", "unit", "units" (the unit and every unit
after it), "reason", "base" (the index in steps_run where the pass starts), "cap" (its own hard cap), ...}. Within a
pass, its units count as passed only for runs since `base`; the hard cap and the reopen edges count only the pass's
own runs. `passed_units`, `run_cap` and `runs_used` are the helpers the queue uses.
    renders/         as in v1 (studio.py render with BEAT_DIR = the session)

The lifecycle of one step (one unit of the genre's workflow: a library step or a sanctioned merge):

  step_begin(s, unit)   refuses when another step is open, when the unit is skipped or not in the workflow, when
                        the run would pass the hard cap (2 x the workflow's units), or (first runs) when an earlier
                        unit has not passed yet (`out_of_order=True` overrides, and is recorded). A unit that already
                        passed is a reopening (V2 section 7): recorded with who asked, why and which lock it breaks.
                        The per-edge cap, the reopen budget and cycles are enforced before the run, by the queue
                        (engine/v2/queue.py) and the resolver (engine/v2/resolver.py); runs the system asks for
                        (review fixes, invalidation, rulings) are not reopen-graph edges. Snapshots project/ and
                        ledger.json.
  own_check(s)          the ownership diff against the snapshot, without closing the step (revert=True reverts)
  step_end(s)           1. scope.layer_ownership: any change (edit, new file, deletion) in project/ outside the
                           layers the unit owns is reverted from the snapshot and the step FAILS; the holistic pass
                           owns every layer
                        2. the layers validate (engine/v2/layers.py; from mix on, pending patterns are errors)
                        3. the locks hold (ledger.check_locks); `allow` = lock ids a queued request sanctioned
                        4. ledger.block_shape: earlier blocks unchanged (restored if not), exactly one new block,
                           for this unit, of the fixed shape, under the cap
                        5. the unit's registry checks (engine/checks; docs/MANUAL.md "Checks"), with the genre's
                           checks.json: a failing `error` check fails the step, a `warn` is a warning for the
                           reviewer; checks=False skips them (tests), audio=False skips the ones that read a render
                        A failed step-end leaves the step open (fix and call again), unless only its checks failed
                        and it filed a request this run that re-enqueues it: then it closes as handed_off.
                        defer=<unit> closes a step that fails only its own checks, all of which a later unit that has
                        not run also runs, as deferred to it (an open item there). abort=True restores the
                        snapshot and closes the step as aborted. Every check result goes to the scorecard.
"""
import datetime
import hashlib
import contextlib
import json
import os
import re
import shutil
import sys

from . import REPO
from . import layers as LY
from . import ledger as LG
from . import library as LIB
from . import port as PT
from . import scorecard as SC
from . import workflow as W

NAME_RE = re.compile(r"^\d{3}-[a-z0-9][a-z0-9-]*$")
SESSIONS = os.path.join(REPO, "sessions")
COMPLETE_FROM = ("mix", "holistic", "master")  # units from which a pending pattern is an error


class SessionError(ValueError):
    pass


def _now():
    return datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def resolve(sess, root=None):
    """A session directory from a name (028-name) or a path."""
    if os.path.isdir(sess):
        return os.path.abspath(sess)
    p = os.path.join(root or SESSIONS, sess)
    if os.path.isdir(p):
        return p
    raise SessionError(f"no session '{sess}' (looked in {root or SESSIONS})")


def paths(sdir):
    return {"state": os.path.join(sdir, "v2.json"), "project": os.path.join(sdir, "project"),
            "ledger": os.path.join(sdir, "ledger.json"), "scorecard": os.path.join(sdir, "scorecard.json"),
            "snap": os.path.join(sdir, ".v2", "snap")}


def load_state(sdir):
    p = paths(sdir)["state"]
    if not os.path.exists(p):
        raise SessionError(f"{sdir} is not a v2 session (no v2.json; a v1 session renders its project.json)")
    with open(p) as f:
        return json.load(f)


def save_state(sdir, st):
    write_json_atomic(paths(sdir)["state"], st, indent=1)


def write_json_atomic(path, obj, **kw):
    from .atomic import write_json
    write_json(path, obj, **kw)


LOCK_FILE = ".v2.lock"


@contextlib.contextmanager
def state_lock(sdir):
    """Hold the session's state lock (an exclusive flock on <session>/.v2.lock) for a whole read-modify-write of
    v2.json and queue.json. tools/v2.py takes it around every state-changing command, so two commands on one
    session (an agent's `review` while the orchestrator runs `queue`) run one after the other instead of one
    overwriting the other's save (030: a review's pass was lost that way). One process takes it once: flock is
    per open file, so taking it again in the same process waits on itself."""
    import fcntl
    fd = os.open(os.path.join(sdir, LOCK_FILE), os.O_RDWR | os.O_CREAT, 0o644)
    try:
        fcntl.flock(fd, fcntl.LOCK_EX)
        yield
    finally:
        fcntl.flock(fd, fcntl.LOCK_UN)
        os.close(fd)


def workflow_of(st):
    return W.load(st["genre"])


# The engine version a new session starts on (brief "engine"; absent = 1, every project made before 2026-12-02).
# Version 2 turns on the engine fixes that change how an existing project sounds (docs/MANUAL.md "engine"): the bank's
# measured velocity levels and tuning corrections, the quick master's contour. Version 3: the brushes' level by
# stroke, soft synthesized drum hits at their own velocity, `dyn` on every grid (036, 038). Earlier sessions keep their sound.
ENGINE_VERSION = 3


def init(name, genre, lead_mode="instrument", creative_model=None, root=None, title=None):
    """Create sessions/<name>/ as a v2 session. Refuses an existing folder (never touches another session)."""
    if not NAME_RE.match(name):
        raise SessionError(f"session name '{name}' must look like NNN-name (lower case, digits, hyphens)")
    try:
        lead_mode = LIB.lead_mode(lead_mode)
    except KeyError as e:
        raise SessionError(str(e))
    wf = W.load(genre)
    sdir = os.path.join(root or SESSIONS, name)
    if os.path.exists(sdir):
        raise SessionError(f"{sdir} already exists")
    P = paths(sdir)
    os.makedirs(P["project"])
    brief = {"genre": genre, "lead_mode": lead_mode, "seeds": "per-track",  # each track its own random streams (MANUAL "Render cache")
             "engine": ENGINE_VERSION}  # the engine fixes that change a sound apply to new sessions only (MANUAL "engine")
    if title:
        brief["title"] = title
    LY.write_layers(P["project"], {"brief": brief})
    LG.save(P["ledger"], LG.empty())
    cm = creative_model or W.model_for(wf, "brief")
    SC.save(P["scorecard"], SC.empty(session=name, genre=genre, creative_model=cm))
    save_state(sdir, {"version": 1, "name": name, "genre": genre, "lead_mode": lead_mode,
                      "creative_model": creative_model, "created": _now(), "steps_run": [], "current": None})
    return sdir


# ---------------------------------------------------------------- snapshot and ownership diff

def _sha(path):
    with open(path, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def _files(d):
    if not os.path.isdir(d):
        return {}
    return {f: _sha(os.path.join(d, f)) for f in sorted(os.listdir(d)) if os.path.isfile(os.path.join(d, f))}


def snapshot(sdir):
    P = paths(sdir)
    for d in (P["snap"], os.path.join(sdir, ".v2", "last")):
        if os.path.exists(d):
            shutil.rmtree(d)
    os.makedirs(os.path.join(P["snap"], "project"))
    for f in _files(P["project"]):
        shutil.copy2(os.path.join(P["project"], f), os.path.join(P["snap"], "project", f))
    L = LG.load(P["ledger"])
    LG.save(os.path.join(P["snap"], "ledger.json"), L)
    man = {"files": _files(P["project"]), "blocks": [LG.block_hash(b) for b in L["blocks"]], "at": _now()}
    with open(os.path.join(P["snap"], "manifest.json"), "w") as f:
        json.dump(man, f, indent=1)
    return man


def _manifest(sdir):
    p = os.path.join(paths(sdir)["snap"], "manifest.json")
    if not os.path.exists(p):
        raise SessionError("no snapshot: the step was not begun with step-begin")
    with open(p) as f:
        return json.load(f)


def ownership_diff(sdir, owned):
    """Changes in project/ since the snapshot: {"changed", "added", "removed", "violations"}. owned: a list of
    layers or "all". A file that is not a layer file is a violation for every step."""
    before = _manifest(sdir)["files"]
    now = _files(paths(sdir)["project"])
    changed = sorted(f for f in now if f in before and now[f] != before[f])
    added = sorted(f for f in now if f not in before)
    removed = sorted(f for f in before if f not in now)
    viol = []
    for f in changed + added + removed:
        ly = f[:-5] if f.endswith(".json") else None
        if ly not in LY.LAYERS:
            viol.append((f, "not a layer file"))
        elif owned != "all" and ly not in owned:
            viol.append((f, f"layer '{ly}' is not owned by this step"))
    return {"changed": changed, "added": added, "removed": removed, "violations": viol}


def revert(sdir, files):
    """Restore `files` of project/ from the snapshot (delete those the snapshot lacks)."""
    P = paths(sdir)
    for f in files:
        src = os.path.join(P["snap"], "project", f)
        dst = os.path.join(P["project"], f)
        if os.path.exists(src):
            shutil.copy2(src, dst)
        elif os.path.exists(dst):
            os.remove(dst)


# ---------------------------------------------------------------- lifecycle

def _sc(sdir):
    return SC.load(paths(sdir)["scorecard"])


def current_pass(st):
    """The latest reopening pass (v2.json `passes`), or None while the track is in its first make (pass 1)."""
    ps = st.get("passes") or []
    return ps[-1] if ps else None


def pass_base(st):
    p = current_pass(st)
    return p["base"] if p else 0


# results that close a step as done: "deferred" (step-end --defer) hands its failing checks to a later unit as an
# open item, and the unit goes on to its review like a pass (retro 033)
CLOSED_DONE = ("pass", "deferred")


def passed_units(st):
    """Units that have passed. In a reopening pass, the pass's units count only for runs since the pass began."""
    p = current_pass(st)
    units, base = (set(p["units"]), p["base"]) if p else (set(), 0)
    out = []
    for i, r in enumerate(st["steps_run"]):
        if r.get("result") in CLOSED_DONE and (r["unit"] not in units or i >= base) and r["unit"] not in out:
            out.append(r["unit"])
    return out


def run_cap(st, wf):
    """The hard cap on steps run in the current pass: 2 x the workflow's units for the first make (V2 12), the pass's
    own cap for a reopening (V2 7.4)."""
    p = current_pass(st)
    return p["cap"] if p else W.steps_run_cap(wf)


def runs_used(st):
    """Steps run in the current pass; a port's entries (engine/v2/port.py) are passes, not runs."""
    return sum(1 for r in st["steps_run"][pass_base(st):] if not r.get("port"))


def _passed(st):
    return passed_units(st)


SYSTEM_REQUESTERS = ("queue", "review", "invalidation", "resolver", "holistic")


def reopen_stats(st):
    """Edges (from -> to) and their counts, and the total reopenings an agent asked for, from the steps run. Runs
    the system asked for (SYSTEM_REQUESTERS, or a requester like 'resolver:R1') are not edges."""
    edges, total = {}, 0
    for r in st["steps_run"][pass_base(st):] + ([st["current"]] if st.get("current") else []):
        rb = (r.get("requested_by") or "").split(":")[0]
        if r.get("reopen") and rb not in SYSTEM_REQUESTERS:
            total += 1
            k = f"{r.get('requested_by') or '?'}->{r['unit']}"
            edges[k] = edges.get(k, 0) + 1
    return edges, total


def step_begin(sdir, unit, model=None, requested_by=None, reason=None, lock=None, out_of_order=False):
    st = load_state(sdir)
    wf = workflow_of(st)
    if st.get("current"):
        raise SessionError(f"step '{st['current']['unit']}' is still open: step-end (or step-end --abort) first")
    if unit not in W.unit_ids(wf):
        if unit in wf["skip"]:
            raise SessionError(f"'{unit}' is skipped in the {wf['genre']} workflow")
        inside = W.unit_of(wf, unit)
        if inside:
            raise SessionError(f"'{unit}' runs inside the merged unit '{inside}': begin '{inside}'")
        raise SessionError(f"'{unit}' is not a unit of the {wf['genre']} workflow ({', '.join(W.unit_ids(wf))})")
    cap = run_cap(st, wf)
    pss = current_pass(st)
    if runs_used(st) + 1 > cap:
        raise SessionError(f"hard cap reached: {runs_used(st)} steps run, the cap is {cap} "
                           + (f"(pass {pss['n']}, {pss['kind']}: 2 x its units, V2 7.4)" if pss else
                              "(2 x the workflow's units, V2 section 12)") + ": the track ends here")
    if pss and unit not in pss["units"]:
        raise SessionError(f"pass {pss['n']} ({pss['kind']}) reopened {', '.join(pss['units'])} only: '{unit}' is "
                           "frozen in it (a change there is a new version: tools/v2.py reopen --new-version, the "
                           "owner's call)")
    passed = _passed(st)
    reopen = unit in passed
    notes = []
    if not reopen:
        order = W.unit_ids(wf)
        either = {u for pair in wf.get("either_order", []) if unit in pair for u in pair}
        missing = [u for u in order[:order.index(unit)] if u not in passed and u not in either]
        if missing and not out_of_order:
            raise SessionError(f"'{unit}' comes after {missing}, which have not passed yet "
                               "(--out-of-order to run it anyway; it is recorded)")
        if missing:
            notes.append(f"out of order: before {missing}")
    from . import queue as QU
    # round: the review round this run leads to (numbered as the review pack numbers it); attempt: the unit's
    # finished runs in this pass + 1
    rnd = QU.next_review_round(QU.load(sdir), unit)
    attempt = sum(1 for r in st["steps_run"][pass_base(st):]
                  if r["unit"] == unit and r.get("result") in ("pass", "fail") and not r.get("port")) + 1
    u = W.unit(wf, unit)
    mdl = model or W.model_for(wf, unit, override=st.get("creative_model"))
    snapshot(sdir)
    _store_check_versions(sdir, unit, u["steps"], wf)
    cur = {"unit": unit, "steps": u["steps"], "layers": u["layers"], "model": mdl, "round": rnd, "attempt": attempt,
           "began": _now(),
           "reopen": reopen, "requested_by": requested_by, "reason": reason, "lock": lock,
           "out_of_order": bool(notes)}
    if pss:
        cur["pass"] = pss["n"]
    st["current"] = cur
    save_state(sdir, st)
    S = _sc(sdir)
    SC.add(S, kind="step", unit=unit, step=unit, model=mdl, role="creative", round=rnd, result="begun",
           note="; ".join(notes) or None)
    if reopen:
        SC.add(S, kind="reopen", unit=unit, step=unit, model=mdl, round=rnd, **{"from": requested_by},
               reason=reason, lock=lock)
        allowed = {(e["from"], e["to"]) for e in wf["loops_back"]} | \
                  {(e["to"], e["from"]) for e in wf["loops_back"] if e.get("mutual")}
        if requested_by and requested_by.split(":")[0] not in SYSTEM_REQUESTERS and (W.unit_of(wf, requested_by) or requested_by, unit) not in \
                {(W.unit_of(wf, a) or a, W.unit_of(wf, b) or b) for a, b in allowed}:
            notes.append(f"{requested_by} -> {unit} is not one of the genre's loop-backs")
    SC.save(paths(sdir)["scorecard"], S)
    return {"unit": unit, "layers": u["layers"], "model": mdl, "round": rnd, "attempt": attempt, "reopen": reopen,
            "notes": notes,
            "cap": cap, "run": runs_used(st) + 1, "pass": pss["n"] if pss else 1}


def own_check(sdir, revert_violations=False):
    st = load_state(sdir)
    cur = st.get("current")
    if not cur:
        raise SessionError("no step is open")
    d = ownership_diff(sdir, cur["layers"])
    if revert_violations and d["violations"]:
        revert(sdir, [f for f, _ in d["violations"]])
    return d


def _usage_delta(S, unit, tokens_in, tokens_out, cost_usd):
    """The usage the orchestrator passes is the agent's running total. A step-end that failed and is tried again in
    the same run passes the total again; only what is new since this run's earlier step-ends is recorded, so the
    scorecard counts each agent once."""
    prior = {"tokens_in": 0, "tokens_out": 0, "cost_usd": 0.0}
    for e in reversed(S["entries"]):
        if e.get("kind") != "step" or e.get("unit") != unit:
            continue
        if e.get("result") == "begun":
            break
        for k in prior:
            if isinstance(e.get(k), (int, float)):
                prior[k] += e[k]
    out = []
    for k, v in (("tokens_in", tokens_in), ("tokens_out", tokens_out), ("cost_usd", cost_usd)):
        if isinstance(v, (int, float)):
            v = max(0, v - prior[k])
            v = round(v, 4) if k == "cost_usd" else int(v)
        out.append(v)
    return out


def _own_locks_retaken(L, n_old, unit, bad):
    """A unit re-running (its review failed, or a request reopened it) may change the machine locks it took itself,
    when its new block takes the same layer and path again at the value the layers hold now. Other units' locks
    still bind. Returns (still bad, retaken)."""
    own = {lk["id"] for b in L["blocks"][:n_old] if b.get("unit") == unit for lk in b.get("locked", [])}
    new = {}
    for b in L["blocks"][n_old:]:
        for lk in b.get("locked", []):
            if "layer" in lk:
                new[(lk["layer"], lk["path"])] = lk
    still, retaken = [], []
    for v in bad:
        lk, again = v["lock"], new.get((v["lock"].get("layer"), v["lock"].get("path")))
        ok = lk["id"] in own and again is not None and v["now"] != "(gone)" and again.get("value") == v["now"]
        (retaken if ok else still).append(v)
    return still, retaken


def _retake_moved_locks(path, L, n_old, cur, allowed, rep):
    """A port lock (engine/v2/port.py) the queue allowed this run to change, or any lock the holistic pass moved under
    a change record, is taken again in the run's new block at the layers' new value, so the changed value binds the
    later units as the old one did (041: a stale lock failed the master's step-end and reopened Mix). Only on the
    unit's own layers, only when its block does not lock that place itself, and only with exactly one new block
    (block_shape reports anything else)."""
    new = L["blocks"][n_old:]
    if len(new) != 1 or new[0].get("unit") != cur["unit"]:
        return
    b = new[0]
    have = {(lk.get("layer"), lk.get("path")) for lk in b.get("locked") or []}
    nid, n0 = LG.next_lock_id(L), len(b.get("locked") or [])
    for v in allowed:
        lk = v["lock"]
        port = PT.is_port_lock(L, lk["id"])
        if not (port or cur["unit"] == "holistic") or v["now"] == "(gone)" \
                or lk.get("layer") not in (cur["layers"] or []) or (lk["layer"], lk["path"]) in have:
            continue
        b.setdefault("locked", []).append({"id": f"L{nid}", "text": f"{lk['text']} (changed by this run)",
                                           "layer": lk["layer"], "path": lk["path"], "value": v["now"]})
        rep["warnings"].append(f"{'port ' if port else ''}lock {lk['id']} retaken as L{nid} at the changed {lk['layer']}")
        nid += 1
        have.add((lk["layer"], lk["path"]))
    if len(b.get("locked") or []) > n0:
        LG.save(path, L)


def _holistic_record_locks(layers):
    """Locks the holistic pass moved under a change record (docs/steps/holistic.md R4: a lock named in the item being
    closed may move, recorded). holistic.change_has_cause and holistic.locks_intact check the records themselves."""
    return tuple(sorted({str(r["lock"]) for d in (layers or {}).values() if isinstance(d, dict)
                         for r in ((d.get("marks") or {}).get("changes") or []) if isinstance(r, dict) and r.get("lock")}))


def step_end(sdir, allow=(),tokens_in=None, tokens_out=None, cost_usd=None, note=None, abort=False, checks=True,
             audio=True, defer=None, arrangement=None):
    st = load_state(sdir)
    wf = workflow_of(st)
    cur = st.get("current")
    if not cur:
        raise SessionError("no step is open")
    cur["end_began"] = _now()  # the step-end share of the step's wall time (engine/v2/times.py)
    P = paths(sdir)
    S = _sc(sdir)
    base = dict(unit=cur["unit"], step=cur["unit"], model=cur["model"], round=cur["round"])
    rep = {"unit": cur["unit"], "ok": True, "failures": [], "reverted": [], "warnings": []}
    tokens_in, tokens_out, cost_usd = _usage_delta(S, cur["unit"], tokens_in, tokens_out, cost_usd)
    if abort:
        d = ownership_diff(sdir, cur["layers"])
        revert(sdir, d["changed"] + d["added"] + d["removed"])
        shutil.copy2(os.path.join(P["snap"], "ledger.json"), P["ledger"])
        SC.add(S, kind="step", role="creative", result="aborted", note=note, tokens_in=tokens_in,
               tokens_out=tokens_out, cost_usd=cost_usd, **base)
        SC.save(P["scorecard"], S)
        st["steps_run"].append(dict(cur, ended=_now(), result="aborted"))
        st["current"] = None
        save_state(sdir, st)
        shutil.rmtree(P["snap"])
        rep.update(ok=False, aborted=True, reverted=d["changed"] + d["added"] + d["removed"])
        return rep
    # 1. ownership
    d = ownership_diff(sdir, cur["layers"])
    if d["violations"]:
        revert(sdir, [f for f, _ in d["violations"]])
        rep["reverted"] = [f for f, _ in d["violations"]]
        rep["failures"] += [f"scope.layer_ownership: {f}: {why} (reverted)" for f, why in d["violations"]]
    SC.add(S, kind="ownership", id="scope.layer_ownership", role="tool", result="fail" if d["violations"] else "pass",
           items=[f for f, _ in d["violations"]] or None, **base)
    # 2. layers validate
    try:
        layers = LY.read_layers(P["project"])
        errs, warns = LY.validate(layers, tempo_layer=W.tempo_layer(wf), bass=wf["bass"],
                                  complete=cur["unit"] in COMPLETE_FROM)
    except LY.LayerError as e:
        layers, errs, warns = {}, [str(e)], []
    rep["warnings"] += warns
    rep["failures"] += [f"layers: {e}" for e in errs]
    SC.add(S, kind="check", id="scope.layers_valid", role="tool", result="fail" if errs else "pass",
           value=len(errs), **base)
    # 3. locks
    L = LG.load(P["ledger"])
    man = _manifest(sdir)
    old = man["blocks"]
    allow = tuple(allow) + (_holistic_record_locks(layers) if cur["unit"] == "holistic" else ())
    bad, allowed = LG.check_locks({"blocks": L["blocks"][:len(old)]}, layers, allow=allow) if layers else ([], [])
    bad, retaken = _own_locks_retaken(L, len(old), cur["unit"], bad)
    for v in retaken:
        rep["warnings"].append(f"lock {v['lock']['id']} (this unit's own) changed and retaken in its new block")
    for v in bad:
        lk = v["lock"]
        rep["failures"].append(f"lock {lk['id']} broken: '{lk['text']}' ({lk['layer']}{lk['path']} was "
                               f"{json.dumps(lk.get('value'))[:60]}, now {json.dumps(v['now'])[:60]}); a lock changes "
                               "only through a queued request (step-end --allow " + lk["id"] + ")")
    for v in allowed:
        rep["warnings"].append(f"lock {v['lock']['id']} changed, allowed by a queued request or a holistic change "
                               "record")
    _retake_moved_locks(P["ledger"], L, len(old), cur, allowed, rep)
    SC.add(S, kind="check", id="ledger.locks", role="tool", result="fail" if bad else "pass",
           items=[v["lock"]["id"] for v in bad] or None,
           note=("allowed: " + ",".join(v["lock"]["id"] for v in allowed)) if allowed else None, **base)
    # 4. ledger: append-only, one new block of the fixed shape under the cap
    lerr = []
    now_old = [LG.block_hash(b) for b in L["blocks"][:len(old)]]
    if len(L["blocks"]) < len(old) or now_old != old:
        with open(os.path.join(P["snap"], "ledger.json")) as f:
            snapL = json.load(f)
        L["blocks"] = snapL["blocks"] + L["blocks"][len(old):] if len(L["blocks"]) >= len(old) else snapL["blocks"]
        LG.save(P["ledger"], L)
        lerr.append("earlier ledger blocks were changed or removed (restored: the ledger is append-only)")
    new = L["blocks"][len(old):]
    if len(new) != 1:
        lerr.append(f"the step must append exactly one ledger block (found {len(new)}): tools/v2.py ledger add")
    else:
        b = new[0]
        if b.get("unit") != cur["unit"]:
            lerr.append(f"the new block is for unit '{b.get('unit')}', not '{cur['unit']}'")
        lerr += LG.check_block(b)
    rep["failures"] += [f"ledger.block_shape: {e}" for e in lerr]
    SC.add(S, kind="ledger", id="ledger.block_shape", role="tool", result="fail" if lerr else "pass",
           value=LG.tokens(new[0]) if len(new) == 1 else None, threshold=LG.CAP, **base)
    # 5. the step's registry checks (engine/checks, docs/MANUAL.md "Checks"): an error that fails keeps the step
    # open; every result goes to the scorecard; warns are the reviewer's context
    ck_layers = layers
    if checks and layers and not errs:   # before Form: the provisional arrangement, if any (engine/v2/provisional.py)
        from . import provisional as PV
        try:
            pv = PV.resolve(sdir, cur, layers, path=arrangement)
        except PV.ProvisionalError as e:
            pv = None
            rep["failures"].append(f"provisional: {e}")
        if pv:
            ck_layers = PV.apply(layers, pv["form"])
            rep["notes"] = [PV.line(pv)]
    n_before_checks = len(rep["failures"])
    if checks and layers and not errs:
        rep["checks"] = run_checks(sdir, cur["unit"], wf, ck_layers, S, base, rep, audio=audio)
    rep["ok"] = not rep["failures"]
    # a step that filed a request this run (and re-enqueued itself) and fails only its own checks is handed off:
    # it closes without passing, its continuation runs after the target (V2 7.1); scope, lock and ledger failures
    # still keep it open
    handed = None
    if not rep["ok"] and n_before_checks == 0:
        handed = _own_request(sdir, cur["unit"], man.get("at"))
        if handed:
            rep["handed_off"] = handed["id"]
            rep["warnings"].append(f"handed off: {handed['id']} to {handed['to']} is queued and {cur['unit']} runs "
                                   "again after it; these check failures stay for that run")
    # a step that fails only its own checks on the last run the hard cap leaves cannot be fixed by another run of
    # itself: it closes as "capped" and its failures become an open item (as the hard cap does for invalidation),
    # so the pass can end and a later pass can fix them where they can be fixed (029: a remaster's last master run
    # failed phone.top_end, which only the frozen holistic pass could fix, and the step stayed open with no exit)
    if checks and audio and layers and not errs:
        # the unit's checks ran whole: its older failing-check open items are answered (queue.clear_check_items)
        from . import queue as QU
        Q = QU.load(sdir)
        # and an item deferred to it is settled once every check it names passes here (retro 033 G5: Form's
        # events.highlight_drought, deferred to Mix, passed at Mix and was still an open item at delivery)
        if QU.clear_check_items(Q, cur["unit"]) + QU.clear_deferred_items(Q, cur["unit"], rep.get("check_results")):
            QU.save(sdir, Q)
    capped = False
    if not rep["ok"] and not handed and n_before_checks == 0 and runs_used(st) + 1 >= run_cap(st, wf):
        capped = True
        from . import queue as QU
        Q = QU.load(sdir)
        QU.add_open_item(Q, cur["unit"], ("failing checks on the last run the hard cap leaves: "
                                          + "; ".join(rep["failures"]))[:400], "hard_cap",
                         f"run{len(st['steps_run'])}", supersede="failing checks on the last run")
        for it in Q["items"]:
            if it["unit"] == cur["unit"] and it["status"] in ("running", "pending", "held"):
                it["status"] = "dropped"
        QU.save(sdir, Q)
        rep["capped"] = True
        rep["warnings"].append(f"capped: run {runs_used(st) + 1} of {run_cap(st, wf)} fails its checks; it closes "
                               "without passing and the failures are an open item (hard_cap)")
    # a step whose only failures are its own checks, each of which a later unit that has not run yet also runs, and
    # whose fix is that unit's (031: palette's ring.tone on the lead's held notes, which Performance or Mix fixes and
    # Mix measures again), closes as "deferred" to it: the failures become an open item for that unit, which must
    # pass the same checks at its own step-end. A request cannot reach a unit that has not run (queue.request).
    deferred = None
    if defer and not rep["ok"] and not handed and not capped:
        why = _defer_refused(sdir, st, wf, cur["unit"], defer, rep, n_before_checks)
        if why:
            rep["warnings"].append(f"not deferred: {why}")
        else:
            deferred = defer
            from . import queue as QU
            Q = QU.load(sdir)
            it = QU.add_open_item(Q, defer, (f"deferred by {cur['unit']}: its failing checks "
                                             f"({', '.join(rep['failed_checks'])}) are this unit's to fix and run "
                                             "here too: " + "; ".join(rep["failures"]))[:400], cur["unit"],
                                  f"run{len(st['steps_run'])}")
            it["checks"] = list(rep["failed_checks"])   # what settles it (queue.clear_deferred_items)
            QU.save(sdir, Q)
            rep["deferred"] = defer
            rep["warnings"].append(f"deferred to {defer}: it has not run yet, runs these checks too and must pass "
                                   "them; the failures are its open item")
    if not rep["ok"] and not handed and not capped and not deferred and n_before_checks == 0:
        # a failure --defer would close: name the unit and the flag in the message (031 retro G3)
        rep["defer_to"] = deferrable_to(sdir, st, wf, cur["unit"], rep, n_before_checks)
    result = ("pass" if rep["ok"] else "handed_off" if handed else "capped" if capped else "deferred" if deferred
              else "fail")
    SC.add(S, kind="step", role="creative", result=result, note=note, tokens_in=tokens_in,
           tokens_out=tokens_out, cost_usd=cost_usd, **base)
    SC.save(P["scorecard"], S)
    if rep["ok"] or handed or capped or deferred:
        st["steps_run"].append(dict(cur, ended=_now(), result=result, allowed=list(allow) or None))
        st["current"] = None
        save_state(sdir, st)
        # keep the closed step's snapshot as .v2/last until the next step-begin: the review pack re-runs the
        # unit's checks, and the holistic checks diff against it
        last = os.path.join(sdir, ".v2", "last")
        if os.path.exists(last):
            shutil.rmtree(last)
        shutil.move(P["snap"], last)
    return rep


def deferrable_to(sdir, st, wf, unit, rep, n_before_checks=0):
    """The nearest later unit, not yet run in this pass, that runs every failing check of `unit` (what
    `step-end --defer` would accept), or None."""
    ids = W.unit_ids(wf)
    if unit not in ids:
        return None
    for target in ids[ids.index(unit) + 1:]:
        try:
            if _defer_refused(sdir, st, wf, unit, target, rep, n_before_checks) is None:
                return target
        except Exception:   # a broken config never blocks the message
            return None
    return None


def _defer_refused(sdir, st, wf, unit, target, rep, n_before_checks):
    """Why `unit` cannot defer its failures to `target` (None when it can): only check failures, a target later in
    the workflow that has not run in this pass, and every failing check also configured at the target."""
    from . import queue as QU
    if n_before_checks:
        return "only check failures can be deferred (scope, layers, locks or the ledger failed)"
    ids = W.unit_ids(wf)
    if target not in ids:
        return f"'{target}' is not a unit of this workflow"
    if ids.index(target) <= ids.index(unit):
        return f"'{target}' does not come after '{unit}'"
    if target in QU.passed(st):
        return f"'{target}' has already run: file a request to it instead"
    failed = rep.get("failed_checks") or []
    if not failed or len(failed) != len(rep["failures"]):
        return "a failure is not a check result"
    from . import ENGINE
    if ENGINE not in sys.path:
        sys.path.insert(0, ENGINE)
    import importlib
    cfg = importlib.import_module("checks.config")
    steps = next((list(u["steps"]) for u in W.units(wf) if u["id"] == target), [target])
    br = {}
    try:
        with open(os.path.join(paths(sdir)["project"], "brief.json")) as f:
            br = json.load(f)
    except (OSError, ValueError):
        pass
    strand = br.get("strand") or (br.get("proposed") or {}).get("strand")
    there = set(cfg.ids_for(steps + [target], wf.get("genre"), strand))
    miss = [c for c in failed if c not in there]
    if miss:
        return f"{', '.join(miss)} does not run at '{target}', so nothing would measure it again"
    return None


def _own_request(sdir, unit, since):
    """The request `unit` filed since `since` (ISO time) that is still queued and re-enqueues the requester."""
    from . import queue as QU
    Q = QU.load(sdir)
    for r in reversed(Q["requests"]):
        if r.get("from") == unit and r.get("status") == "queued" and r.get("requeue_self", True) \
                and (since is None or (r.get("at") or "") >= since):
            return r
    return None


def _store_check_versions(sdir, unit, steps, wf):
    """The versions of the unit's checks at step-begin, beside the snapshot (030 retro G11): check and step-end
    name the checks whose code or settings changed while the step was open."""
    import importlib
    from . import ENGINE
    if ENGINE not in sys.path:
        sys.path.insert(0, ENGINE)
    try:
        VE = importlib.import_module("checks.version")
        steps = list(steps) + ([unit] if unit not in steps else [])
        VE.begin(sdir, steps, wf.get("genre"))
    except Exception as e:  # never blocks a step: the step runs without the comparison
        print(f"check versions not stored: {type(e).__name__}: {e}", file=sys.stderr)


def run_checks(sdir, unit, wf, layers, S, base, rep, audio=True):
    """Run the unit's configured checks; add each result to the scorecard S and failures and warnings to rep."""
    import importlib
    from . import ENGINE
    if ENGINE not in sys.path:
        sys.path.insert(0, ENGINE)
    try:
        CK = importlib.import_module("checks")
        steps = next((list(u["steps"]) for u in W.units(wf) if u["id"] == unit), [unit])
        res = CK.run_unit(sdir, unit, steps=steps, layers=layers, genre=wf.get("genre"), wf=wf, audio=audio)
    except Exception as e:  # a broken registry is reported, never a silent pass
        rep["failures"].append(f"checks: the registry raised {type(e).__name__}: {e}")
        return {"error": str(e)}
    for r in res:
        if r["result"] == "off":
            continue
        rep.setdefault("check_results", {})[r["id"]] = r["result"]
        SC.add(S, kind="check", id=r["id"], role="tool", result=r["result"], value=_jsonable(r.get("value")),
               threshold=_jsonable(r.get("threshold")), items=r.get("items") or None,
               note=r.get("note"), version=r.get("version"), method=r.get("method"), secs=r.get("secs"),
               cached=r.get("cached") or None, **base)
        if CK.blocks(r):
            rep["failures"].append(r["message"])
            rep.setdefault("failed_checks", []).append(r["id"])
        elif r["result"] in ("warn", "error"):
            rep["warnings"].append(r["message"])
    line = CK.changed_line(res)
    if line:
        rep["warnings"].append(line)
    return CK.summary(res)


def _jsonable(v):
    try:
        json.dumps(v)
        return v
    except TypeError:
        return json.loads(json.dumps(v, default=str))


def status(sdir):
    st = load_state(sdir)
    wf = workflow_of(st)
    passed = _passed(st)
    pss = current_pass(st)
    lines = [f"{st['name']}: {st['genre']}, lead {st['lead_mode']}, creative model "
             f"{st.get('creative_model') or W.model_for(wf, 'brief')} "
             f"({runs_used(st)}/{run_cap(st, wf)} steps run"
             + (f" in pass {pss['n']}, {pss['kind']} from {pss['unit']}: {pss['reason']}" if pss else "") + ")"]
    po = st.get("port")
    frozen = PT.port_frozen(st)
    if po:
        lines.append(f"  ported from v1 {PT._name(po['source'])} "
                     f"({po['mode']}): {po['reason']}")
    for u in W.units(wf):
        runs = [r for r in st["steps_run"][pass_base(st):] if r["unit"] == u["id"] and not r.get("port")]
        mark = "open" if (st.get("current") or {}).get("unit") == u["id"] else (
            "ported" if u["id"] in frozen else "fill-in" if u["id"] in PT.port_frozen(st, fill=True) else "passed" if u["id"] in passed else ("ran" if runs else "-"))
        lines.append(f"  {u['id']:12s} {mark:7s} runs {len(runs)}  owns "
                     f"{'all' if u['layers'] == 'all' else ','.join(u['layers'])}")
    edges, total = reopen_stats(st)
    if total:
        lines.append(f"  reopenings: {total} ({', '.join(f'{k} x{v}' for k, v in edges.items())})")
    nxt = next((u for u in W.unit_ids(wf) if u not in passed), None)
    lines.append(f"  next: {nxt or 'done'}")
    return "\n".join(lines)
