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


NO_MASTER = ("no master report", "no master render")   # how the notes of the checks that wait for a master begin
RUN_MASTER = "not run yet: tools/v2.py master"


def not_mastered_yet(results):
    """A master step's `try` runs before the master: a check that failed or warned only because this render has no
    master report has measured nothing, so it is listed as skipped, not run yet (040 G12). step-end keeps the fail."""
    return [dict(r, result="skip", note=RUN_MASTER, message=f"{r['id']}: {RUN_MASTER}")
            if r.get("result") in ("fail", "warn") and r.get("value") is None and
            str(r.get("note") or "").startswith(NO_MASTER) else r for r in results]


def out(rep, k):
    return (rep.get("out") or {}).get(k)


@check("master.lufs", needs=("master",))
def lufs(ctx, step, p):
    """The master report's integrated loudness against its own target (settings.lufs); fails beyond tol."""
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
    """The master report's true peak of the WAV and of the MP3; fails over the ceiling (the parameter, else the
    report's tp setting)."""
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
    """The master report's EQ bands at their gain limit (bands in the uncounted range are listed in the note); fails
    on any."""
    rep, e = report(ctx)
    if e:
        return e
    lim, low = split_counted(rep.get("eq_at_limit") or [], p)
    return R(len(lim), 0, fail=bool(lim), items=[f"{b} Hz" for b in lim], note=not_counted_note(low, p))


def split_counted(bands, p):
    """(counted, not counted): EQ bands at their limit at or above the genre's `min_hz`, and those under it (where
    the genre's target curve is not reliable: pop_rock's master.md, mix.md)."""
    lo = p.get("min_hz") or 0
    return [b for b in bands if float(b) >= lo], [b for b in bands if float(b) < lo]


def not_counted_note(low, p):
    if not low:
        return None
    return (", ".join(f"{b} Hz" for b in low) + f" at the limit, not counted (under the genre's min_hz "
            f"{p.get('min_hz'):g} Hz: the target is not reliable there)")


def by_brief(ctx, p):
    """The params with `by_brief` applied: {"<brief key>": {"<value>": {param: value}}}, for a genre brief key that
    is not the strand (pop_rock's `period`: workflow.json brief_keys)."""
    q = dict(p)
    for k, m in (p.get("by_brief") or {}).items():
        q.update((m or {}).get(str(ctx.layer("brief").get(k))) or {})
    return q


@check("master.plr", needs=("master",))
def plr(ctx, step, p):
    """The master report's peak-to-loudness ratio (true peak minus integrated loudness); fails under min."""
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
    """The master report's loudness range (EBU R128 LRA); fails outside `range` (the brief may pick a range per
    strand)."""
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
    """The master report's L/R correlation of the low end; fails under min_corr."""
    rep, e = report(ctx)
    if e:
        return e
    v = out(rep, "low_end_corr")
    return R(v, p["min_corr"], fail=v is None or v < p["min_corr"])


@check("master.laptop_loss", needs=("master",))
def laptop_loss(ctx, step, p):
    """The master report's laptop loss: loudness lost through a 180 Hz high-pass (a laptop speaker); fails over
    max_lu."""
    rep, e = report(ctx)
    if e:
        return e
    v = out(rep, "laptop_loss_db")
    if v is None:
        return skip("no laptop loss in the report")
    return R(v, p["max_lu"], fail=abs(v) > p["max_lu"])


@check("master.width", needs=("master",))
def width(ctx, step, p):
    """The master report's side minus mid integrated loudness (LU); fails outside range_lu."""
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
    """The largest limiter gain reduction in the master report's GR trace (limiter_max_gr_db on an older report);
    fails over normal_db, or keep_db on the keep-dynamics path."""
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
    """Each section's loudness relative to the whole track, on the master minus on the premaster (the master changed
    the song's shape); fails over max_lu."""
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
    """On the master WAV: seconds before the first sample over -60 dBFS (at most head_s) and the RMS of the last 100
    ms (at most tail_dbfs)."""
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


# ====================================================================== mix: a trial master
TRIAL_FLAGS = {"target": "--target", "lufs": "--lufs", "tp": "--tp", "eq": "--eq", "translate": "--translate",
               "mono_below": "--mono-below", "dynamics": "--dynamics"}


def trial_args(ctx):
    """(genre, strand, overrides) of the master this track will take (music.release_choice): master.release, or
    mix.marks.release before the master step (genre, strand and its overrides: lufs, tp, ...), else the engine genre
    and brief.strand where that names one of its strands."""
    import master as MA
    from .music import release_choice
    g, st, rel = release_choice(ctx)
    if not g:
        return None, None, {}
    if st is not None and st not in MA.strands(g):
        st = None
    return g, st, {k: rel[k] for k in TRIAL_FLAGS if rel.get(k) is not None}


# The trial's cached JSON (.v2/checks/<ver>/trial_master/) is keyed by this version as well as the settings and the
# render's identity (ctx.render_identity: a deleted and re-rendered version is another render): version
# 2 (2026-12-02) added the phone check of the trial's output, so a version-1 trial on disk (no `phone`) is run again
# instead of being read back and judged without it; version 3 (2026-12-11, retro 032 G6) runs the closed EQ loop to
# the end, as the master does.
TRIAL_VERSION = 3


def trial_job(ctx, g, st, ov):
    """(cache key, output JSON, command) of the trial master of the current render with these settings."""
    import hashlib
    import json
    import sys
    from .ctx import ENGINE, render_identity
    r = ctx.render
    # the render's identity is in the key: a render deleted and rendered again under the same number gets its own trial
    key = hashlib.sha1(json.dumps([TRIAL_VERSION, g, st, ov, render_identity(r)], sort_keys=True).encode()
                       ).hexdigest()[:10]
    out = os.path.join(ctx.sdir or "", ".v2", "checks", r["ver"], "trial_master", key + ".json")
    args = [sys.executable, os.path.join(ENGINE, "master.py"), r["premaster"], "--genre", g, "--trial", out]
    if st:
        args += ["--strand", st]
    for k, v in ov.items():
        args += [TRIAL_FLAGS[k], str(v)]
    return key, out, args


def run_trial(out, args):
    """The trial master run behind trial_master (after waitfree.sh master), unless its JSON is there. -> error text
    or None. A run already in flight for the same output (a unit's prefetch) is waited for, not repeated."""
    import subprocess
    from .ctx import REPO, disk_once
    err = []

    def go():
        if os.path.exists(out):
            return
        os.makedirs(os.path.dirname(out), exist_ok=True)
        if os.environ.get("SPECTRE_CHECKS_NO_WAIT") != "1":
            subprocess.run(["bash", os.path.join(REPO, "tools", "remix", "waitfree.sh"), "master"], check=False,
                           stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        p = subprocess.run(args, capture_output=True, text=True)
        if p.returncode != 0 or not os.path.exists(out):
            err.append(f"the trial master failed: {(p.stderr or p.stdout).strip()[-300:]}")
    disk_once(out, go)
    return err[0] if err else (None if os.path.exists(out) else "the trial master failed: no output")


def trial_master(ctx, g, st, ov):
    """Run engine/master.py --trial on the render's premaster (after waitfree.sh master), cached per render and
    settings in .v2/checks/<ver>/trial_master/. Returns (result dict or None, error text or None)."""
    import json
    key, out, args = trial_job(ctx, g, st, ov)
    if ("trial_master", key) in ctx.c:
        return ctx.c[("trial_master", key)]
    err = run_trial(out, args)
    res = (None, err) if err else (json.load(open(out)), None)
    ctx.c[("trial_master", key)] = res
    return res


def trial_prefetch(ctx):
    """(output, runner) of the trial master mix.trial_master will read (a unit run starts it ahead), or None."""
    if ctx.render is None or not os.path.exists(ctx.render["premaster"]):
        return None
    g, st, ov = trial_args(ctx)
    if not g:
        return None
    _, out, args = trial_job(ctx, g, st, ov)

    def run(started):
        started()
        run_trial(out, args)
    return out, run


@check("mix.trial_master", needs=("render",), prefetch=("trial_master",))
def trial_master_check(ctx, step, p):
    """The genre's master chain run on the premaster (engine/master.py `trial`): the limiter's gain reduction, the
    EQ bands at their limit and the phone check of the trial's output, judged with the master step's own thresholds
    and severities (`master.limiter_gr`, `master.eq_at_limit`, `phone.top_end`, as the genre and strand set them), so
    the mix hears what the master will do before it hands over. The phone reading is the master's `phone.out` notes
    (the same measure and limits as `phone.top_end` at the master): 029's premaster passed phone.top_end at +5.0 dB
    and its master failed it at +7.1 after the EQ's capped +2 dB boost at 5-8 kHz."""
    from . import config
    if ctx.render is None:
        return {"fail": True, "note": A.NO_RENDER}
    if not os.path.exists(ctx.render["premaster"]):
        return skip("the render has no premaster")
    g, st, ov = trial_args(ctx)
    if not g:
        return skip("no engine genre (the genre's checks.json engine_genre)")
    t, err = trial_master(ctx, g, st, ov)
    if err:
        return {"fail": True, "note": err}
    eg = config.effective("master.eq_at_limit", "master", ctx.genre, ctx.strand)
    el = config.effective("master.limiter_gr", "master", ctx.genre, ctx.strand)
    hard, soft = [], []
    lim, low = split_counted(t.get("eq_at_limit") or [], eg["params"])
    if lim and eg["severity"] != "off":
        (hard if eg["severity"] == "error" else soft).append(
            "master EQ at its limit at " + ", ".join(f"{b} Hz ({t['eq_db'][b]:+} dB)" for b in lim)
            + " (master.eq_at_limit): the mix and the genre target disagree there")
    gr = t.get("limiter_gr_db")
    path = t.get("dynamics") or "normal"
    gl = el["params"]["keep_db"] if path == "keep" else el["params"]["normal_db"]
    if gr is not None and gr > gl and el["severity"] != "off":
        (hard if el["severity"] == "error" else soft).append(
            f"limiter {gr} dB over the {gl} dB of the {path} path (master.limiter_gr): tame the peaks in the mix")
    ep = config.effective("phone.top_end", "master", ctx.genre, ctx.strand)
    ph = t.get("phone")
    if ep["severity"] != "off":
        if not isinstance(ph, dict):   # a trial from before the phone reading: never a silent pass
            (hard if ep["severity"] == "error" else soft).append(
                "the trial master has no phone reading (an older trial): run the check again")
        else:
            for n in ph.get("notes") or []:
                (hard if ep["severity"] == "error" else soft).append(
                    f"trial master on a phone: {n} (phone.top_end at the master): tame the top end in the mix")
    ph = ph if isinstance(ph, dict) else {}
    ww = ph.get("worst_window") or {}
    s = t.get("settings") or {}
    return R({"limiter_gr_db": gr, "eq_at_limit": lim, "eq_not_counted": low,
              "lufs": (t.get("out") or {}).get("lufs"), "phone_air_excess_db": ph.get("air_excess_db"),
              "phone_worst_s": ww.get("start_s"), "phone_worst_excess_db": ww.get("air_excess_db"),
              "phone_flatness": ph.get("flatness_4_16k")},
             {"limiter_max_db": gl, "eq_min_hz": eg["params"].get("min_hz") or 0, "phone": "listen --phone notes"},
             fail=bool(hard),
             soft=bool(soft), items=hard + soft,
             note=f"trial master: {g}" + (f", strand {st}" if st else "") + f", {s.get('lufs')} LUFS, "
                  f"{s.get('tp')} dBTP, dynamics {path}" + (f"; release overrides {ov}" if ov else "")
                  + (f"; {not_counted_note(low, eg['params'])}" if low else ""))
