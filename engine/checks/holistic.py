"""The holistic pass's checks (docs/steps/holistic.md "Checks needed"). They compare the layers after the pass with
the snapshot step-begin took (sdir/.v2/snap/project, with the ledger beside it).

Change records (holistic.general.R2, R9): each changed layer file carries them under `marks.changes`, a list of
    {"layer": "<the layer the record sits in>", "item": "<check id | ruling id | ledger open item text | the text of
     an open item a review filed>", "what": "...", "before": <number>, "after": <number>, "lock": "<lock id the change is allowed to move>"
     (optional)}
The `layer` key is explicit so a record read on its own (the review pack lists them all) says what it changed;
`holistic.change_has_cause` fails a record without it or naming another layer than its file.
The item must exist in the state before the pass: an open item of a ledger block in the snapshot, a check or review
scorecard entry that failed or warned before the snapshot, or a ruling. The `marks` key itself is not counted as a
change by the budget.
"""
import copy
import json
import os

from .registry import check
from .music import R, skip, rnd


def snap_dir(ctx):
    """The open step's snapshot, or after step-end the closed step's (.v2/last), which its review re-runs against."""
    d = os.path.join(ctx.sdir or "", ".v2", "snap")
    last = os.path.join(ctx.sdir or "", ".v2", "last")
    return d if os.path.isdir(d) or not os.path.isdir(last) else last


def snap_layers(ctx):
    def f():
        d = os.path.join(snap_dir(ctx), "project")
        if not os.path.isdir(d):
            return None
        out = {}
        for fn in sorted(os.listdir(d)):
            if fn.endswith(".json"):
                with open(os.path.join(d, fn)) as fh:
                    out[fn[:-5]] = json.load(fh)
        return out
    return ctx._once("snap_layers", f)


def snap_manifest(ctx):
    p = os.path.join(snap_dir(ctx), "manifest.json")
    if not os.path.exists(p):
        return {}
    with open(p) as fh:
        return json.load(fh)


def no_snap():
    return {"fail": True, "note": "no snapshot of the layers before the pass (begin the step with step-begin)"}


def _strip(ly):
    d = copy.deepcopy(ly or {})
    if isinstance(d, dict):
        d.pop("marks", None)
    return d


def _events(ly):
    """Note events of a layer: one string per token per pattern lane ("pattern/lane/token")."""
    out = []
    for pn, pat in ((ly or {}).get("patterns") or {}).items():
        if not isinstance(pat, dict):
            continue
        for lane, v in pat.items():
            if isinstance(v, str) and lane not in ("chart", "name"):
                toks = v.split()
                if toks and all(":" in t or t in ("|", ".", "-") for t in toks[:3]):
                    out.extend(f"{pn}/{lane}/{t}" for t in toks)
    return out


def _leaves(x, path=""):
    """Parameters: every scalar leaf outside `patterns` and `marks`, keyed by JSON pointer. A device is one parameter
    (031 G8: removing one 65-point ride read as 130 of 178): each `auto` key of one track (or bus, or return) in one
    section, and each `exit` kind of a section, count once whatever their curve or track list holds."""
    out = {}
    seg = path.rsplit("/", 2)
    if isinstance(x, dict) and len(seg) == 3 and seg[1] == "auto":   # .../auto/<track>: {key: device}
        for k, v in x.items():
            out[f"{path}/{k}"] = json.dumps(v, sort_keys=True)
        return out
    if isinstance(x, dict) and path.endswith("/exit"):
        for k, v in x.items():
            out[f"{path}/{k}"] = json.dumps(v, sort_keys=True)
        return out
    if isinstance(x, dict):
        for k, v in x.items():
            if path == "" and k in ("patterns", "marks"):
                continue
            out.update(_leaves(v, f"{path}/{k}"))
    elif isinstance(x, list):
        for i, v in enumerate(x):
            out.update(_leaves(v, f"{path}/{i}"))
    else:
        out[path or "/"] = x
    return out


def _share_events(a, b):
    from collections import Counter
    ca, cb = Counter(_events(a)), Counter(_events(b))
    n = max(sum(ca.values()), 1)
    gone = sum((ca - cb).values())
    new = sum((cb - ca).values())
    return max(gone, new) / n, sum(ca.values())


def _share_params(a, b):
    la, lb = _leaves(a), _leaves(b)
    keys = set(la) | set(lb)
    n = max(len(la), 1)
    ch = sum(1 for k in keys if la.get(k, object()) != lb.get(k, object()))
    return ch / n, len(la)


def changed_layers(ctx):
    before = snap_layers(ctx)
    now = ctx.layers or {}
    names = sorted(set(before) | set(now))
    return [n for n in names if _strip(before.get(n)) != _strip(now.get(n))]


@check("holistic.change_budget")
def change_budget(ctx, step, p):
    before = snap_layers(ctx)
    if before is None:
        return no_snap()
    ch = changed_layers(ctx)
    bad, val = [], {"layers": len(ch)}
    if len(ch) > p["layers"]:
        bad.append(f"{len(ch)} layers changed ({', '.join(ch)}), limit {p['layers']}")
    for n in ch:
        a, b = before.get(n) or {}, (ctx.layers or {}).get(n) or {}
        es, en = _share_events(a, b)
        ps, pn = _share_params(a, b)
        val[n] = {"events": rnd(es, 3), "params": rnd(ps, 3)}
        if en and es > p["events"]:
            bad.append(f"{n}: {es:.0%} of {en} note events changed, limit {p['events']:.0%}")
        if pn and ps > p["params"]:
            bad.append(f"{n}: {ps:.0%} of {pn} parameters changed, limit {p['params']:.0%}")
    return R(val, {"layers": p["layers"], "events": p["events"], "params": p["params"]}, fail=bool(bad), items=bad)


def pre_items(ctx):
    """Item ids and texts that existed before the pass (the open items of the ledger and those reviews filed)."""
    from v2 import ledger as LG
    ids, texts = set(), []
    lp = os.path.join(snap_dir(ctx), "ledger.json")
    if os.path.exists(lp):
        for b in LG.load(lp).get("blocks", []):
            for o in b.get("open", []):
                texts.append(str(o))
    at = snap_manifest(ctx).get("at")
    for e in (ctx.scorecard or {}).get("entries", []):
        if at and e.get("at") and e["at"] > at:
            continue
        k = e.get("kind")
        if k == "review":
            texts += [str(o) for o in e.get("open") or []]      # filed with its verdict (review --open, 041 G1)
        if k == "ruling" or (k in ("check", "review") and e.get("result") in ("fail", "warn")):
            if e.get("id"):
                ids.add(str(e["id"]))
    return ids, texts


def records(ctx, ly):
    return ((ctx.layers or {}).get(ly) or {}).get("marks", {}).get("changes") or []


@check("holistic.change_has_cause")
def change_has_cause(ctx, step, p):
    if snap_layers(ctx) is None:
        return no_snap()
    ch = changed_layers(ctx)
    if not ch:
        return R(0, "every changed layer has a record", na="no layer changed")
    ids, texts = pre_items(ctx)
    bad, n = [], 0
    for ly in ch:
        recs = records(ctx, ly)
        if not recs:
            bad.append(f"{ly}: changed with no change record (marks.changes)")
            continue
        for r in recs:
            n += 1
            it = str((r or {}).get("item") or "").strip()
            rl = (r or {}).get("layer")
            if not rl:
                bad.append(f"{ly}: a record names no layer (\"layer\": \"{ly}\")")
            elif rl != ly:
                bad.append(f"{ly}: a record names layer '{rl}' but sits in {ly}.json (one record per changed layer, "
                           "in that layer's marks.changes)")
            if not it:
                bad.append(f"{ly}: a record names no item")
            elif it not in ids and not any(it == t or it in t for t in texts):
                bad.append(f"{ly}: item '{it}' is not an open item, failed check, failed review item or ruling "
                           f"from before the pass")
    return R({"layers": len(ch), "records": n}, "every record resolves to a pre-pass item", fail=bool(bad),
             items=bad)


@check("holistic.locks_intact")
def locks_intact(ctx, step, p):
    from v2 import ledger as LG
    L = ctx.ledger
    if not L:
        return skip("no ledger")
    allow = {str(r.get("lock")) for ly in (ctx.layers or {}) for r in records(ctx, ly) if r.get("lock")}
    res = LG.check_locks(L, ctx.layers or {}, allow=tuple(allow))
    bad, ok = (res if isinstance(res, tuple) else (res, []))
    items = [f"{v['lock'].get('id')} {v['lock'].get('layer')}{v['lock'].get('path')}: now {v['now']!r}" for v in bad]
    return R(len(bad), 0, fail=bool(bad), items=items,
             note=f"{len(ok)} lock(s) moved under a change record" if ok else None)


def _run_set(ctx, layers, ids, steps, audio):
    """{(cid, step): result} of the checks on one set of layers, through the result cache (engine/checks/cache.py,
    030 retro G10): the before set is what Mix's step-end (or an earlier check run) measured on the same layers and
    render, and of the after set only the checks whose inputs the pass changed are measured again."""
    from . import run_many, config
    from .ctx import Ctx
    c = Ctx(ctx.sdir, unit=ctx.unit, steps=steps, layers=layers, genre=ctx.genre, wf=ctx.wf)
    pairs = [(cid, config.step_of(cid, steps, ctx.genre)) for cid in ids]
    return {k: r["result"] for k, r in zip(pairs, run_many(c, pairs, audio=audio))}


def _earlier(ctx):
    """(the workflow's steps before the pass, the ids of their checks)."""
    from . import config
    try:
        from v2 import workflow as W
        steps = [s for u in W.units(ctx.wf or {}) for s in u["steps"] if s not in ("holistic", "master")]
    except Exception:
        steps = []
    return steps, [c for c in config.ids_for(steps, ctx.genre) if not c.startswith("holistic.")] if steps else []


def _after(ctx, steps, ids, audio):
    """_run_set on the layers after the pass, once per Ctx (no_regression and open_items read the same results)."""
    k = ("holistic_after", tuple(ids), bool(audio))
    if k not in ctx.c:
        ctx.c[k] = _run_set(ctx, ctx.layers, ids, steps, audio)
    return ctx.c[k]


def short_id(cid):
    """A check's name as an open item may shorten it: the id without its family."""
    return cid.split(".", 1)[-1]


def open_item_gaps(items, cids):
    """[(check id, what is wrong)] of the checks `cids` that have no Open items line of their own with a number. A line
    belongs to the first of these checks it names (by id, or by the id without its family)."""
    import re

    def norm(s):
        return re.sub(r"[\s_-]+", "_", s.lower())
    own, grouped = {}, set()
    for line in items or []:
        s, at = norm(line), []
        for c in cids:
            m = re.search(r"(?<![a-z0-9])" + re.escape(norm(short_id(c))) + r"(?![a-z0-9])", s)
            if m:
                at.append((m.start(), -(m.end() - m.start()), c, s[:m.start()] + s[m.end():]))
        if at:
            _a, _b, c, rest = min(at)
            own[c] = own.get(c, False) or bool(re.search(r"\d", rest))
            grouped |= {x[2] for x in at} - {c}
    return [(c, "its line gives no number" if c in own else "named only in another check's line" if c in grouped else
             "no line") for c in cids if not own.get(c)]


@check("holistic.open_items", needs=("layers", "ledger"))
def open_items(ctx, step, p):
    """holistic.general.R10: every check of the earlier steps that still warns or fails on the layers after the pass
    has its own line under Open items in the pass's ledger block, with a number."""
    path = os.path.join(snap_dir(ctx), "ledger.json")
    if not os.path.exists(path):
        return no_snap()
    with open(path) as fh:
        n = len(json.load(fh).get("blocks") or [])
    new = [b for b in ((ctx.ledger or {}).get("blocks") or [])[n:] if b.get("unit") == ctx.unit]
    if not new:
        return skip("the pass has not added its ledger block yet")
    steps, ids = _earlier(ctx)
    if not ids:
        return skip("no workflow steps to re-check")
    still = sorted({cid for (cid, _), r in _after(ctx, steps, ids, _both_rendered(ctx)).items()
                    if r in ("warn", "fail")})
    gaps = open_item_gaps(new[-1].get("open"), still)
    return R(len(still) - len(gaps), len(still), fail=bool(gaps), items=[f"{c}: {why}" for c, why in gaps],
             note="one Open items line per check that still warns, with its number" if gaps else None)


def _both_rendered(ctx):
    from .ctx import Ctx
    return Ctx(ctx.sdir, layers=snap_layers(ctx), genre=ctx.genre).render is not None and ctx.render is not None


@check("holistic.no_regression")
def no_regression(ctx, step, p):
    """The earlier steps' checks on the layers before and after the pass: fails on a check that passed and now fails;
    one that passed and now warns is listed and makes this a warn, never a fail (040)."""
    before = snap_layers(ctx)
    if before is None:
        return no_snap()
    steps, ids = _earlier(ctx)
    if not steps:
        return skip("no workflow steps to re-check")
    audio = _both_rendered(ctx)
    a = _run_set(ctx, before, ids, steps, audio)
    b = _after(ctx, steps, ids, audio)
    def moved(to):
        return [f"{cid} ({st}): {a[(cid, st)]} before, {b[(cid, st)]} after" for cid, st in a
                if a[(cid, st)] == "pass" and b.get((cid, st)) == to]
    bad, warned, broke = moved("fail"), moved("warn"), moved("error")
    note = [] if audio else ["audio checks not compared (no render of the layers before or after)"]
    if warned:
        note.append(f"{len(warned)} pass-to-warn: not counted, but the pass caused them (undo, or say why in Open items)")
    if broke:
        note.append("tool errors after, not compared: " + ", ".join(broke))
    return R(len(bad), 0, fail=bool(bad), soft=bool(warned), items=bad + warned, note="; ".join(note) or None)


@check("holistic.contour_delta", needs=("render",))
def contour_delta(ctx, step, p):
    """Each section's loudness relative to the whole track, on this premaster minus on the render of the layers
    before the pass; fails where a section moved more than max_lu, except sections a record of the pass names. The
    render before is the newest one of those layers; when its WAV is gone the check skips and names it (036: an older
    render, from before the mix, matched in its place)."""
    from . import audio as A
    from .ctx import Ctx
    import seams as SM
    before = snap_layers(ctx)
    if before is None:
        return no_snap()
    if ctx.render is None:
        return {"fail": True, "note": A.NO_RENDER}
    rb = next(Ctx(ctx.sdir, layers=before, genre=ctx.genre).matching_renders(), None)
    if rb is None:
        return skip("no render of the layers before the pass")
    if not (os.path.exists(rb["premaster"]) or os.path.exists(rb["wav"])):
        return skip(f"the render of the layers before the pass, {rb['ver']}, has no WAV any more (render it again)")
    spans = A.section_spans(ctx)
    pm = rb["premaster"] if os.path.exists(rb["premaster"]) else rb["wav"]
    a = A._contour(A.audio(ctx, "premaster"), spans)
    b = A._contour(SM.load_audio(pm), spans)
    exempt = set()
    for ly in ctx.layers or {}:
        for r in records(ctx, ly):
            if r.get("section"):
                exempt.add(r["section"])
    d = {k: rnd(a[k] - b[k], 2) for k in a if k in b}
    bad = [f"{k}: {v:+.2f} LU" for k, v in d.items() if abs(v) > p["max_lu"] and k not in exempt]
    return R(d, p["max_lu"], fail=bool(bad), items=bad,
             note=f"exempt (a record about the section's level): {sorted(exempt)}" if exempt else None)
