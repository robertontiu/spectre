"""The check registry (docs/V2.md 6 and 12; docs/steps/README.md "Checks"; docs/MANUAL.md "Checks").

    run_unit(sdir, unit, steps=None, layers=None, genre=None, ids=None, audio=True) -> [result, ...]
    run_step(sdir, step, ...)                                                        -> same, for one library step

A result: {id, step, result: pass|fail|warn|off|skip|error, severity, value, threshold, items, note, message, source,
rules, needs}. An `error` check that fails keeps the step open; a `warn` (or a failing `warn` part of an error
check) goes to the reviewer as context; `off` is listed but not measured; `skip` says why nothing was measured;
`error` is a tool error: the check raised, so nothing was measured and it is no verdict on the music (039 G10). It
keeps the step open only at severity `error` (`blocks`), so a broken check never lets a step through unmeasured.

Built-in checks (scope.layer_ownership, ledger.block_shape) run in engine/v2/session.py, not here.
"""
import os
import sys
import time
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
from . import ctx as CX, cache as CC, version as VE  # noqa: E402

AUDIO_NEEDS = {"render", "premaster", "master", "listen", "stems"}


def _status(eff, r):
    sev = eff["severity"]
    if sev == "off":
        return "off"
    if r.get("error"):
        return "error"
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
    if status == "error":
        return f"{cid}: TOOL ERROR, nothing measured (not a verdict): {r.get('note')}"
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
    try:
        base["version"] = VE.check_version(cid, eff)
    except Exception:
        pass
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
    prev, deps = ctx.deps, {}
    ctx.deps = deps
    CX.ACTIVE.append(deps)
    t0 = time.monotonic()
    try:
        r = chk.fn(ctx, step, eff["params"]) or {}
    except Exception as e:  # a broken check reports, never blocks silently
        tb = traceback.format_exc(limit=3).strip().splitlines()[-1]
        r = {"note": f"check raised {type(e).__name__}: {e} [{tb}]",
             "error": True}
    finally:
        CX.ACTIVE.pop()
        ctx.deps = False
        try:
            m = VE.method_of(ctx, sorted(deps.get("listen") or []))
            if m:
                base["method"] = m
        except Exception:
            pass
        ctx.deps = prev
    ctx.last_deps = deps
    base["secs"] = round(time.monotonic() - t0, 2)
    _log_time(ctx, cid, base["secs"], False)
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


def run_unit(sdir, unit, steps=None, layers=None, genre=None, ids=None, audio=True, wf=None, errors_only=False):
    """Run every configured check of a unit (or `ids`). `steps` defaults to the unit's steps in the session's
    workflow; a merge unit's own id (song, loop) is added so its merge checks run. errors_only: only the checks
    whose effective severity is `error` (the queue's invalidation: a warn never fails a unit, so measuring one there
    changes nothing)."""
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
    if errors_only:
        want = [c for c in want if config.effective(c, config.step_of(c, steps, ctx.genre, ctx.strand), ctx.genre,
                                                    ctx.strand)["severity"] == "error"]
    res = run_many(ctx, [(cid, config.step_of(cid, steps, ctx.genre, ctx.strand)) for cid in want], audio=audio)
    return mark_changed(sdir, unit, res)


# The subprocess runs a check reads (a listen, the trial master), started ahead by run_many: (output, runner) or None.
# Each takes the context and the step the check runs at (ring.tone hears other tracks at groove).
def _clarity_prefetch(ctx, step=None):
    return audio.clarity_prefetch(ctx)


def _trial_prefetch(ctx, step=None):
    return master_checks.trial_prefetch(ctx)


# In this order: the listens first, the trial master last (a waitfree render waits while a master runs).
PREFETCH = {"clarity": _clarity_prefetch,
            "ride": lambda ctx, step=None: audio.listen_prefetch(ctx, audio.LISTEN_RIDE),
            "seams": lambda ctx, step=None: audio.listen_prefetch(ctx, audio.LISTEN_SEAMS),
            "ring": lambda ctx, step=None: audio.ring_prefetch(ctx, step),
            "trial_master": _trial_prefetch}


def _prefetch_plan(ctx, pairs, audio):
    """(runs, ids): the prefetch runs the measured checks of `pairs` will read, in PREFETCH order, and the ids of
    those checks. A check the result cache answers, one that is off, and one that would skip asks for nothing."""
    kinds, later = [], set()
    if not audio or os.environ.get("SPECTRE_CHECKS_PREFETCH") == "0":
        return [], later
    for cid, step in pairs:
        chk = get(cid)
        if chk is None or not chk.prefetch:
            continue
        eff = config.effective(cid, step, ctx.genre, ctx.strand)
        if eff["severity"] == "off" or (AUDIO_NEEDS & set(chk.needs) and not _has_notes(ctx)):
            continue
        if ctx.sdir and CC.cacheable(cid, step) and CC.lookup(ctx, cid, step, eff) is not None:
            continue
        later.add(cid)
        kinds += [(k, step) for k in chk.prefetch if (k, step) not in kinds]
    runs, seen = [], set()
    for k, step in sorted(kinds, key=lambda ks: list(PREFETCH).index(ks[0])):
        job = PREFETCH[k](ctx, step)
        if job is not None and job[0] not in seen:     # one run per output (ring at palette and at mix is one)
            seen.add(job[0])
            runs.append(job)
    return runs, later


def _start(runs):
    """One thread per run; each starts once the one before it has its process running (or is done), so every run
    passes tools/remix/waitfree.sh on its own (a master beside one render where the machine allows it, AGENTS.md
    rule 7), never two through the same free slot at once."""
    import threading
    threads, prev = [], None
    for _, runner in runs:
        ev = threading.Event()

        def go(runner=runner, ev=ev, prev=prev):
            try:
                if prev is not None:
                    prev.wait()
                runner(ev.set)
            except Exception:
                pass   # the check runs it again itself and reports what went wrong
            finally:
                ev.set()
        t = threading.Thread(target=go, daemon=True)
        t.start()
        threads.append(t)
        prev = ev
    return threads


def run_many(ctx, pairs, audio=True):
    """run_cached over [(cid, step), ...], results in that order. The listens and the trial master the measured
    checks will read run ahead in subprocesses (`prefetch` on @check; SPECTRE_CHECKS_PREFETCH=0 turns it off), while
    the other checks measure in this process; the checks that read them come last (they render nothing in process,
    so the in-process window renders see the same process state as in the given order and every value is the same:
    tools/test_check_prefetch.py). A check asking for a run in flight waits for it (engine/checks/ctx.py disk_once)."""
    try:
        runs, later = _prefetch_plan(ctx, pairs, audio)
    except Exception:
        runs, later = [], set()
    threads = _start(runs) if runs else []
    out = {}
    for i, (cid, step) in enumerate(pairs):
        if cid not in later:
            out[i] = run_cached(ctx, cid, step, audio=audio)
    for i, (cid, step) in enumerate(pairs):
        if cid in later:
            out[i] = run_cached(ctx, cid, step, audio=audio)
    for t in threads:      # a run no check ended up reading (it skipped after all) still finishes before we return
        t.join()
    return [out[i] for i in range(len(pairs))]


def run_cached(ctx, cid, step, audio=True):
    """run_one through the result cache (engine/checks/cache.py): a stored result whose inputs all match is returned
    as it was measured; otherwise run_one measures and the result is stored with what it read. Both paths return
    the result as JSON gives it back."""
    chk = get(cid)
    eff = None
    if chk is not None and ctx.sdir and CC.cacheable(cid, step) and (audio or not AUDIO_NEEDS & set(chk.needs)):
        eff = config.effective(cid, step, ctx.genre, ctx.strand)
        if eff["severity"] != "off":
            hit = CC.lookup(ctx, cid, step, eff)
            if hit is not None:
                _log_time(ctx, cid, 0.0, True)
                return dict(hit[0], secs=0.0, step=step, source=eff["source"], rules=eff["rules"], reason=eff.get("reason"),
                            cached=True)
    ctx.last_deps = None
    res = run_one(ctx, cid, step, audio=audio)
    try:
        res = CC.normal(res)
    except (TypeError, ValueError):
        return res
    if eff is not None and ctx.last_deps is not None and not res.get("raised") and res.get("result") != "off":
        CC.store(ctx, cid, step, eff, res, ctx.last_deps)
    return res


def _log_time(ctx, cid, secs, cached):
    """One line per check in the session's timing log (engine/v2/times.py)."""
    if ctx.sdir:
        try:
            from v2 import times as TM
            TM.log(ctx.sdir, "check", secs, id=cid, cached=cached or None)
        except Exception:
            pass


def mark_changed(sdir, unit, res):
    """While `unit` is the open step, mark the results whose check changed (code or settings) since its step-begin:
    `changed_since_begin` (030 retro G11)."""
    try:
        from v2 import session as SS
        cur = (SS.load_state(sdir).get("current") or {}) if sdir else {}
    except Exception:
        cur = {}
    if not unit or cur.get("unit") != unit:
        return res
    try:
        ch = dict(VE.changed(sdir, results=res))
    except Exception:
        ch = {}
    for r in res:
        if r["id"] in ch:
            r["changed_since_begin"] = ch[r["id"]]
    return res


def changed_line(results):
    """One line naming the results' checks that changed since step-begin, or None."""
    return VE.changed_line([(r["id"], r["changed_since_begin"]) for r in results if r.get("changed_since_begin")])


def run_step(sdir, step, **kw):
    return run_unit(sdir, step, steps=[step], **kw)


run = run_unit


def blocks(r):
    """True for a result that keeps its step open: a fail, or a tool error of a check at severity `error`."""
    return r["result"] == "fail" or (r["result"] == "error" and r.get("severity") == "error")


def summary(results):
    out = {"pass": 0, "fail": 0, "warn": 0, "off": 0, "skip": 0}
    for r in results:
        out[r["result"]] = out.get(r["result"], 0) + 1
    out["failed"] = [r["id"] for r in results if blocks(r)]
    return out
