"""Checks on the master report (renders/vNNN.master.report.json of the render that matches the layers) and on the
master WAV (docs/steps/master.md "Checks needed")."""
import os

import numpy as np

from .registry import check
from .music import R, skip, rnd
from . import audio as A


def report(ctx):
    if ctx.render is None:
        return None, {"fail": True, "note": A.NO_RENDER}
    rep = ctx.master_report()
    if not rep:
        return None, {"fail": True, "note": f"no master report for {ctx.render['ver']} (run the master)"}
    return rep, None


def out(rep, k):
    return (rep.get("out") or {}).get(k)


@check("master.lufs", needs=("master",))
def lufs(ctx, step, p):
    rep, e = report(ctx)
    if e:
        return e
    want = (rep.get("settings") or {}).get("lufs")
    v = out(rep, "lufs")
    if want is None or v is None:
        return skip("no target or no measured loudness in the report")
    return R(v, f"{want} ± {p['tol']}", fail=abs(v - want) > p["tol"] + 1e-9)


@check("master.true_peak", needs=("master",))
def true_peak(ctx, step, p):
    rep, e = report(ctx)
    if e:
        return e
    ceil = p.get("ceiling")
    if ceil is None:
        ceil = (rep.get("settings") or {}).get("tp", -1.0)
    v = {"wav": out(rep, "true_peak"), "mp3": out(rep, "mp3_true_peak")}
    bad = [f"{k} {x} dBTP" for k, x in v.items() if x is not None and x > ceil + 1e-9]
    return R(v, ceil, fail=bool(bad), items=bad)


@check("master.eq_at_limit", needs=("master",))
def eq_at_limit(ctx, step, p):
    rep, e = report(ctx)
    if e:
        return e
    lim = [b for b in rep.get("eq_at_limit") or [] if float(b) >= (p.get("min_hz") or 0)]
    return R(len(lim), 0, fail=bool(lim), items=[f"{b} Hz" for b in lim])


def by_brief(ctx, p):
    """The params with `by_brief` applied: {"<brief key>": {"<value>": {param: value}}}, for a genre brief key that
    is not the strand (pop_rock's `period`: workflow.json brief_keys)."""
    q = dict(p)
    for k, m in (p.get("by_brief") or {}).items():
        q.update((m or {}).get(str(ctx.layer("brief").get(k))) or {})
    return q


@check("master.plr", needs=("master",))
def plr(ctx, step, p):
    p = by_brief(ctx, p)
    if p.get("min") is None:
        return skip("needs a genre threshold (checks.json master.plr min)")
    rep, e = report(ctx)
    if e:
        return e
    v = out(rep, "plr")
    return R(v, p["min"], fail=v is None or v < p["min"])


@check("master.lra", needs=("master",))
def lra(ctx, step, p):
    p = by_brief(ctx, p)
    if p.get("range") is None:
        return skip("needs a genre threshold (checks.json master.lra range)")
    rep, e = report(ctx)
    if e:
        return e
    v = out(rep, "loudness_range")
    lo, hi = p["range"]
    return R(v, p["range"], fail=v is None or not lo <= v <= hi)


@check("master.low_end_mono", needs=("master",))
def low_end_mono(ctx, step, p):
    rep, e = report(ctx)
    if e:
        return e
    v = out(rep, "low_end_corr")
    return R(v, p["min_corr"], fail=v is None or v < p["min_corr"])


@check("master.laptop_loss", needs=("master",))
def laptop_loss(ctx, step, p):
    rep, e = report(ctx)
    if e:
        return e
    v = out(rep, "laptop_loss_db")
    if v is None:
        return skip("no laptop loss in the report")
    return R(v, p["max_lu"], fail=abs(v) > p["max_lu"])


@check("master.width", needs=("master",))
def width(ctx, step, p):
    if p.get("range_lu") is None:
        return skip("needs a genre threshold (checks.json master.width range_lu)")
    rep, e = report(ctx)
    if e:
        return e
    v = out(rep, "width_side_minus_mid_lu")
    lo, hi = p["range_lu"]
    return R(v, p["range_lu"], fail=v is None or not lo <= v <= hi)


@check("master.limiter_gr", needs=("master",))
def limiter_gr(ctx, step, p):
    rep, e = report(ctx)
    if e:
        return e
    tr = (rep.get("limiter_gr_trace") or {}).get("gr_db")
    v = max(tr) if tr else rep.get("limiter_max_gr_db")
    if v is None:
        return skip("no limiter gain reduction in the report")
    path = rep.get("dynamics") or (rep.get("settings") or {}).get("dynamics") or "normal"
    lim = p["keep_db"] if path == "keep" else p["normal_db"]
    note = None if tr else "the report has no limiter_gr_trace (an older master): limiter_max_gr_db used"
    return R(rnd(v, 2), {"path": path, "max_db": lim}, fail=v > lim, note=note)


@check("master.contour_delta", needs=("master",))
def contour_delta(ctx, step, p):
    rep, e = report(ctx)
    if e:
        return e
    m = A.audio(ctx, "master")
    if m is None:
        return skip("no master WAV")
    spans = A.section_spans(ctx)
    a = A._contour(m, spans)
    b = A._contour(A.audio(ctx, "premaster"), spans)
    d = {k: rnd(a[k] - b[k], 2) for k in a if k in b}
    bad = [f"{k}: {v:+.2f} LU" for k, v in d.items() if abs(v) > p["max_lu"]]
    return R(d, p["max_lu"], fail=bool(bad), items=bad)


@check("master.head_tail", needs=("master",))
def head_tail(ctx, step, p):
    if ctx.render is None:
        return {"fail": True, "note": A.NO_RENDER}
    x = A.audio(ctx, "master")
    if x is None:
        return skip("no master WAV")
    mono = np.abs(x).max(0)
    thr = 10 ** (-60 / 20)
    idx = np.flatnonzero(mono > thr)
    head = float(idx[0] / 44100) if len(idx) else float(len(mono) / 44100)
    tail = x[:, -4410:]
    tail_db = float(20 * np.log10(np.sqrt((tail ** 2).mean()) + 1e-12))
    bad = []
    if head > p["head_s"]:
        bad.append(f"{head:.2f} s of silence before the first sound")
    if tail_db > p["tail_dbfs"]:
        bad.append(f"last 100 ms at {tail_db:.1f} dBFS")
    return R({"head_s": rnd(head, 2), "tail_dbfs": rnd(tail_db, 1)}, {"head_s": p["head_s"], "tail_dbfs": p["tail_dbfs"]},
             fail=bool(bad), items=bad, note="silence = under -60 dBFS")


_ = os
