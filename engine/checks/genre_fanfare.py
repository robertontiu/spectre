"""Checks of the `fanfare` genre (the Moldavian brass band; docs/genres/fanfare/<step>.md "Checks needed"). All are
off in the base (engine/checks/base.d/fanfare.json) and switched on by engine/genres/fanfare/checks.json.

Declarations they read (optional unless the doc makes the declaration the rule):
  melody.marks.strains   {pattern: {"centre": "G"}}: the tone each strain (a period: antecedent + consequent) closes
                         on, the tonic of the harmony it sits in (melody.fanfare.R2)
  melody.marks.mode      the declared mode (centre and scale): the tonic and fifth for the leap exemption
  form.marks.sections[sec]  `free`, `rubato`, `break`, `stop` (no dance pulse there), `lead` "solo" or a section
                         named *solo* (an improvisation section)
The beat: one pattern bar is two bars of 2/4, so a beat is 4 steps of 16 and the afterbeat sits 2 steps after it.
"""
import re
from collections import Counter

from .registry import check
from .music import R, skip, na, rnd
from .genre import fsec, secs, solo_sections

LOW_STROKES = ("boom", "both")
NO_PULSE = ("free", "rubato", "break", "stop")
DETACHED = ("t", "stac", "stab", "st", ".")
# grace notes, trills and mordents (docs/genres/fanfare/performance.md); accents, scoops and falls are not ornaments here
ORN = re.compile(r"^(g|grace|tr|trill|ftr|mord|turn|shake|flip)([-+=].*)?$", re.I)


def _dance_secs(ctx):
    return [s for s in secs(ctx) if not any(fsec(ctx, s["name"], k) for k in NO_PULSE)]


def _low_drums(ctx):
    out = []
    for t in ctx.tracks:
        if not ctx.is_drum(t):
            continue
        it = ctx.inst_type(t)
        inst = (ctx.tracks[t].get("inst") or {})
        if it == "toba":
            if inst.get("stroke", "boom") in LOW_STROKES:
                out.append(t)
        elif "kick" in it or it == "bassdrum" or ctx.role(t) == "kick":
            out.append(t)
    return out


def _pc(name):
    from .ctx import pc_of
    return pc_of(name or "")


# ---------------------------------------------------------------- palette

@check("palette.brass_band_cast")
def brass_band_cast(ctx, step, p):
    """The cast is a village brass band: melody horns, accompaniment horns, tuba, the big drum; nothing else."""
    T = ctx.tracks
    if not T:
        return skip("no tracks")
    drums = [t for t in T if ctx.is_drum(t)]
    inst = [t for t in T if not ctx.is_drum(t) and ctx.role(t) not in ("return", "fx")]
    roles = Counter(ctx.canon_role(t) for t in inst)
    n = len(inst) + (1 if drums else 0)
    lo, hi = p["players"]
    bad = []
    if not lo <= n <= hi:
        bad.append(f"{n} instruments (the drum counts as one)")
    leads = roles["lead"] + roles["vocal"]
    if leads < 1 and (ctx.layer("brief").get("lead_mode") or "instrument") == "instrument":
        bad.append("no lead horn")
    bass = len(ctx.bass_tracks())
    if not p["bass"][0] <= bass <= p["bass"][1]:
        bad.append(f"{bass} bass instruments")
    if not _low_drums(ctx):
        bad.append("no big drum (toba boom or both)")
    forb = sorted({f"{t} ({ctx.canon_role(t)})" for t in inst if ctx.canon_role(t) in set(p["forbidden_roles"])})
    forb += sorted({f"{t} ({ctx.inst_type(t)})" for t in T if ctx.inst_type(t) in set(p["forbidden_types"])})
    bad += [f"not a band instrument: {x}" for x in forb]
    return R({"instruments": n, "leads": leads, "bass": bass, "drums": len(drums)},
             {"players": p["players"], "bass": p["bass"]}, fail=bool(bad), items=bad)


# ---------------------------------------------------------------- groove and parts

@check("groove.duple_pulse")
def duple_pulse(ctx, step, p):
    """Per dance section: the share of beats with a low onset (tuba or big drum), and the share of afterbeats with an
    accompaniment onset above it. The beat share is the error bound; the afterbeat share is the warn part."""
    ss = _dance_secs(ctx)
    if not ss:
        return skip("no dance sections")
    low = set(ctx.bass_tracks()) | set(_low_drums(ctx))
    lead = set(ctx.lead_tracks())
    if not low:
        return R(0, p["min_beats"], fail=True, items=["no tuba and no big drum"])
    ns = ctx.notes("written")
    out, bad, soft = {}, [], []
    tol = p.get("tol16", 0.5)
    for s in ss:
        b0, nb = (s["bar0"] - 1) * 16, s["bars"] * 4
        inside = [n for n in ns if n["sec"] == s["name"]]
        lows = [n["pos16"] - b0 for n in inside if n["track"] in low]
        ups = [n["pos16"] - b0 for n in inside if n["track"] not in low and n["track"] not in lead]
        if not inside:
            continue
        beats = sum(1 for k in range(nb) if any(abs(x - 4 * k) <= tol for x in lows)) / nb
        after = sum(1 for k in range(nb) if any(abs(x - (4 * k + 2)) <= tol for x in ups)) / nb
        out[s["name"]] = {"beats": rnd(beats, 2), "afterbeats": rnd(after, 2)}
        if beats < p["min_beats"]:
            bad.append(f"{s['name']}: a low onset on {beats:.0%} of the beats")
        elif after < p["min_afterbeats"]:
            soft.append(f"{s['name']}: an accompaniment onset on {after:.0%} of the afterbeats")
    if not out:
        return skip("no notes in the dance sections")
    return R(out, {"min_beats": p["min_beats"], "min_afterbeats": p["min_afterbeats"]}, fail=bool(bad),
             soft=bool(soft) and not bad, items=bad + soft,
             note="a beat is 4 steps (one pattern bar = two bars of 2/4); sections marked free, rubato, break or stop "
                  "are left out")


@check("harmony.solo_vamp")
def solo_vamp(ctx, step, p):
    """Distinct chords under each improvisation section: the band holds a short groove there."""
    ss = solo_sections(ctx)
    if not ss:
        return na("no improvisation section")
    tl = ctx.chord_timeline() or []
    out, bad = {}, []
    for s in ss:
        syms = {c["sym"] for c in tl if c.get("sec") == s["name"] and c.get("root") is not None}
        if not syms:
            continue
        out[s["name"]] = len(syms)
        if len(syms) > p["max"]:
            bad.append(f"{s['name']}: {len(syms)} chords ({' '.join(sorted(syms))})")
    if not out:
        return skip("no chords under the improvisation sections")
    return R(out, p["max"], fail=bool(bad), items=bad)


# ---------------------------------------------------------------- melody

def _strain_lines(ctx):
    """{pattern: [notes]} of the melody layer's patterns on the lead tracks."""
    lead = ctx.lead_tracks()
    out = {}
    for pn in (ctx.layer("melody").get("patterns") or {}):
        ns = [n for n in ctx.pattern_notes(pn, lead) if n["midi"] is not None]
        if ns:
            out[pn] = ns
    return out


@check("melody.wide_leaps")
def wide_leaps(ctx, step, p):
    """Share of successive melodic intervals larger than a third, leaving out leaps between tonic and fifth."""
    lines = _strain_lines(ctx)
    if not lines:
        return skip("no melody patterns")
    dm = ctx.declared_mode()
    td = {dm[0] % 12, (dm[0] + 7) % 12} if dm and dm[0] is not None else set()
    tot = wide = 0
    items = []
    for pn, ns in lines.items():
        for a, b in zip(ns, ns[1:]):
            iv = abs(b["midi"] - a["midi"])
            tot += 1
            if iv > p["max_semitones"] and not (td and a["midi"] % 12 in td and b["midi"] % 12 in td):
                wide += 1
                if len(items) < 12:
                    items.append(f"{pn} step {a['pos16']:.0f}: {iv} semitones")
    if not tot:
        return skip("fewer than two notes")
    sh = wide / tot
    return R(rnd(sh), p["max_share"], fail=sh > p["max_share"], items=items if sh > p["max_share"] else None,
             note="leaps between the declared tonic and fifth are not counted" if td else
                  "no declared mode: tonic-fifth leaps are counted too")


@check("melody.period_close")
def period_close(ctx, step, p):
    """Each declared strain ends on its declared centre (the consequent closes on the tonic of its harmony)."""
    st = ctx.marks("melody").get("strains")
    if not st:
        return skip("no strains declared (melody.marks.strains)")
    lines = _strain_lines(ctx)
    bad, n = [], 0
    for pn, d in st.items():
        c = _pc(d.get("centre") if isinstance(d, dict) else d)
        if pn not in lines:
            bad.append(f"{pn}: declared, but the melody layer has no such pattern on the lead")
            continue
        if c is None:
            bad.append(f"{pn}: no centre")
            continue
        n += 1
        last = lines[pn][-1]["midi"] % 12
        if last != c:
            bad.append(f"{pn}: ends on pitch class {last}, centre {c}")
    return R({"strains": n, "open": len(bad)}, 0, fail=bool(bad), items=bad)


# ---------------------------------------------------------------- performance

def _lead_perf(ctx):
    out = {}
    for n in ctx.notes("perf", ctx.lead_tracks()):
        if n["midi"] is not None:
            out.setdefault(n["track"], []).append(n)
    for t in out:
        ns = out[t]
        for a, b in zip(ns, ns[1:]):
            a["ioi16"] = b["pos16"] - a["pos16"]
        ns[-1]["ioi16"] = ns[-1]["dur16"]
    return out


def _is_orn(n):
    return bool(n.get("art") and any(ORN.match(a) for a in n["art"]))


@check("performance.ornament_on_long")
def ornament_on_long(ctx, step, p):
    """Ornaments sit where the line has room: on notes whose slot (onset to next onset) is an eighth or longer."""
    by = _lead_perf(ctx)
    if not by:
        return skip("no lead")
    orn = [n for ns in by.values() for n in ns if _is_orn(n)]
    if not orn:
        return na("no ornament marks on the lead")
    short = [n for n in orn if n["ioi16"] < p["min16"] - p.get("tol16", 0.25)]  # tol: humanized onsets
    sh = 1 - len(short) / len(orn)
    return R(rnd(sh), {"share": p["share"], "min16": p["min16"]}, fail=sh < p["share"],
             items=[f"{n['sec']} bar {n['bar'] + 1}: {'/'.join(n['art'])} on a {n['ioi16']:.1f}-step note"
                    for n in short][:12] if sh < p["share"] else None)


@check("performance.detached_runs")
def detached_runs(ctx, step, p):
    """In fast runs (successive lead notes a sixteenth apart or closer) the notes are tongued: detached or marked."""
    by = _lead_perf(ctx)
    if not by:
        return skip("no lead")
    run_notes = det = 0
    for ns in by.values():
        run = []
        for n in ns + [None]:
            if n is not None and n["ioi16"] <= p["fast16"] + p.get("tol16", 0.25):  # tol: humanized onsets
                run.append(n)
                continue
            if len(run) >= p["min_run"]:
                for m in run:
                    run_notes += 1
                    arts = [a.lower() for a in (m.get("art") or [])]
                    marked = any(a in DETACHED or a.startswith("stac") for a in arts)
                    slurred = any(a in ("s", "slur", "leg") for a in arts)
                    if marked or (not slurred and m["dur16"] <= p["max_ratio"] * max(m["ioi16"], 1e-6)):
                        det += 1
            run = []
    if not run_notes:
        return na(f"no run of {p['min_run']} or more fast notes")
    sh = det / run_notes
    return R(rnd(sh), {"share": p["share"], "max_ratio": p["max_ratio"]}, fail=sh < p["share"],
             note=f"{run_notes} notes in fast runs")
