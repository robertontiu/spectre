"""Checks on a render of the current layers: the existing listen modes wrapped (events, seams, coherence, loops, ring,
tension, clarity, phone, the spectrum against the genre target) and the mix-level measures of docs/steps/*.md.

A render matches the layers when its renders/vNNN.project.json equals the merged project (engine/checks/ctx.py).
Without one an audio check fails at `error` and warns at `warn`, with the note "no render of the current layers":
the step renders before it closes. Listen runs are cached per render in <session>/.v2/checks/<ver>/, stamped with
the render's identity (ctx.render_identity) and run again when the render under that number is another one.
"""
import math
import os
import re

import numpy as np

from .registry import check
from .music import R, skip, na, rnd

NO_RENDER = "no render of the current layers (render, then run the checks again)"
LISTEN_RIDE = "tension+events+loops"
LISTEN_SEAMS = "seams+coherence"
# ring.tone reads its own listen on the premaster (G6, 030 pass 2): the quick master's contour corrects only what is
# within 20 LU of the loudest 3 s, so a louder peak anywhere moved the intro's lift and with it the ring reading
# (E5 -3.46 on the premaster, -2.9 on the quick master after a 1.1 dB louder hook note in bar 86). The steps that run
# ring.tone (palette, groove, mix) own the mix, not the master: they read what they own. Groove owns only the rhythm
# voices (groove.general.R7), so at groove it hears their stems alone (ring_tracks; 031: the chord instruments' G4 and
# B4 failed Groove once Form had put them in every section).
LISTEN_RING = "ring"


def need(ctx):
    if ctx.render is None:
        return {"fail": True, "note": NO_RENDER, "value": None, "threshold": None}
    return None


def ride(ctx):
    r = ctx.listen(LISTEN_RIDE)
    return (r or {}).get("ride"), r


def ring_wav(ctx):
    """The file ring.tone listens to: the render's premaster (the mix bus), the quick master only when a render has
    no premaster."""
    r = ctx.render
    pm = (r or {}).get("premaster")
    return pm if pm and os.path.exists(pm) else None


def rhythm_tracks(ctx):
    """The rhythm voices: the kit (a drum instrument, engine studio.DRUM_TYPES, or a drum role: kick, snare, hats,
    cymbals, perc, clap) and the bass (ctx.bass_tracks: a bass role, or an unroled bass instrument), in track order."""
    from v2 import layers as LY
    bass = set(ctx.bass_tracks())
    return [t for t in ctx.tracks if ctx.is_drum(t) or ctx.canon_role(t) in LY.DRUM_ROLES or t in bass]


def ring_tracks(ctx, step):
    """The tracks ring.tone hears at `step`: None (the whole premaster) at palette and mix; at groove the rhythm
    voices, the only voices the step owns (groove.general.R7: "no rhythm voice produces a persistent ringing tone")."""
    return rhythm_tracks(ctx) if step == "groove" else None


def ring_extra(tracks):
    return ("--tracks", ",".join(tracks)) if tracks else ()


def ring(ctx, tracks=None):
    """listen --ring on ring_wav, or on the sum of `tracks`' stems (listen --ring --tracks: one full render of the
    render's project through the render cache), cached per render like every listen."""
    r = ctx.listen(LISTEN_RING, wav=ring_wav(ctx), extra=ring_extra(tracks))
    return (r or {}).get("ride"), r


def ring_prefetch(ctx, step=None):
    tracks = ring_tracks(ctx, step)
    if step == "groove" and not tracks:
        return None
    return listen_prefetch(ctx, LISTEN_RING, ring_extra(tracks), wav=ring_wav(ctx))


def seams_out(ctx):
    r = ctx.listen(LISTEN_SEAMS)
    return (r or {}).get("seams"), (r or {}).get("coherence"), r


def declared_peaks(ctx):
    """The sections at the form's highest declared energy (form.marks.sections.<s>.energy, or the arrangement entry's),
    when at least three sections declare one (as form.energy_curve); else None, and the peaks are chosen by level
    (within 3 dB of the loudest section), which in a flat mix counts nearly every section (028)."""
    names = [a.get("name") for a in ctx.layer("form").get("arrangement") or [] if a.get("name")]
    names += [s for s in (ctx.marks("form").get("sections") or {}) if s not in names]
    decl = {s: marks_sec(ctx, s, "energy") for s in names}
    decl = {s: float(e) for s, e in decl.items() if isinstance(e, (int, float)) and not isinstance(e, bool)}
    if len(decl) < 3:
        return None
    top = max(decl.values())
    return [s for s in names if decl.get(s) == top]


def clarity_extra(ctx):
    pk = declared_peaks(ctx)
    return ("--section", "all") + (("--peaks", ",".join(pk)) if pk else ())


def clarity(ctx):
    r = ctx.listen("clarity", extra=clarity_extra(ctx))
    return (r or {}).get("clarity"), r


def listen_prefetch(ctx, mode, extra=(), wav=None):
    """(output, runner) of a listen the checks will read (a unit run starts it ahead), or None."""
    from .ctx import run_listen
    if need(ctx):
        return None
    job = ctx.listen_job(mode, wav=wav, extra=extra)
    if job is None:
        return None
    _, out, args, ident = job
    return os.path.join(out, "done.json"), lambda started: run_listen(out, args, started, ident=ident)


def clarity_prefetch(ctx):
    return listen_prefetch(ctx, "clarity", clarity_extra(ctx))


def listen_failed(r, what):
    return {"fail": True, "note": f"listen --{what} failed (rc {r.get('_rc')}): {(r.get('_stderr') or '')[-300:]}"}


def audio(ctx, which="premaster"):
    """(2, n) float32 of the render's wav (`mix`), premaster or master, cached."""
    import seams as SM
    rr = ctx.render
    path = {"mix": rr["wav"], "premaster": rr["premaster"],
            "master": rr["wav"].replace(".wav", ".master.wav")}[which]
    if which == "premaster" and not os.path.exists(path):
        path = rr["wav"]
    if not os.path.exists(path):
        return None
    return ctx._once(("audio", path), lambda: SM.load_audio(path))


def meter():
    import pyloudnorm as pyln
    return pyln.Meter(44100)


def lufs(x, m=None):
    m = m or meter()
    if x.shape[-1] < 44100 * 0.5:
        return None
    try:
        v = m.integrated_loudness(x.T.astype(np.float64))
    except Exception:
        return None
    return float(v) if np.isfinite(v) else None


def section_spans(ctx):
    return [(s["name"], s["start"], s["end"]) for s in (ctx.meta() or {}).get("sections", [])]


def section_lufs(ctx, which="premaster"):
    x = audio(ctx, which)
    if x is None:
        return None
    m = meter()
    out = {}
    for n, a, b in section_spans(ctx):
        out[n] = lufs(x[:, int(a * 44100):int(b * 44100)], m)
    return out


def marks_sec(ctx, sec, key):
    fm = ctx.marks("form").get("sections") or {}
    d = fm.get(sec) or {}
    arr = next((a for a in ctx.layer("form").get("arrangement") or [] if a.get("name") == sec), {})
    return d.get(key, arr.get(key))


def peak_rows(cl):
    secs = (cl or {}).get("sections") or []
    pk = [s for s in secs if s.get("peak")]
    return pk or secs


def is_lead(row, ctx):
    return row.get("role") in ("lead", "vocal", "vox", "voice") or row.get("name") in ctx.lead_tracks()


def _engine_bars_note(ctx):
    """These spans were calibrated by ear on 4/4 tracks, as time: a bar here is the engine's bar (16 sixteenths, four
    quarter notes), whatever the metre. In another metre the note says what the limit is in that metre's bars."""
    from .music import metre_of
    m = metre_of(ctx)
    if m["plain"]:
        return None
    return (f"counted in engine bars of 16 sixteenths (the calibrated span is a duration); one engine bar is "
            f"{16.0 / m['bar16']:g} bars of {m['sig']}")


# ====================================================================== listen --events / --loops / --tension / --ring
@check("events.drought_bars", needs=("render", "listen"), prefetch=("ride",))
def drought_bars(ctx, step, p):
    """listen --ride's event map: the longest run of bars without any event (fill, entry, drop, freeze, ...); fails
    over max_bars, and per act over by_act's tighter limits."""
    n = need(ctx)
    if n:
        return n
    rd, r = ride(ctx)
    if not rd or "events" not in rd:
        return listen_failed(r, "events")
    lw = rd["events"].get("longest_without_event") or {}
    items, fail = [f"bars {lw.get('bars')}"], (lw.get("n") or 0) > p["max_bars"]
    val = lw.get("n")
    if p.get("by_act"):   # e.g. {"build": 8}: a tighter limit inside the sections of an act
        acts = _act_droughts(ctx, rd["events"].get("events") or [], p["by_act"])
        if acts:
            val = {"longest": lw.get("n"), "by_act": {k: v[0] for k, v in acts.items()}}
            for sec, (n, mx) in acts.items():
                if n > mx:
                    fail = True
                    items.append(f"{sec}: {n} bars without an event (at most {mx} in its act)")
    return R(val, {"max_bars": p["max_bars"], "by_act": p.get("by_act")} if p.get("by_act") else p["max_bars"],
             fail=fail, items=items, note=_engine_bars_note(ctx))


def _act_of(ctx, name, arr_entry=None):
    """A section's act: form.marks.sections[sec].act, the arrangement entry's "act", or form.marks.acts
    [{"type", "sections"}]."""
    a = ((ctx.marks("form").get("sections") or {}).get(name) or {}).get("act") or (arr_entry or {}).get("act")
    if not a and isinstance(ctx.marks("form").get("acts"), list):
        a = next((x.get("type") for x in ctx.marks("form")["acts"] if name in (x.get("sections") or [])), None)
    return str(a).lower() if a else None


def _act_droughts(ctx, events, limits):
    """{section: (longest run of engine bars without an event, the act's limit)} for sections whose act has a limit.
    An event covers its start bar and the bars its length spans."""
    covered = set()
    for e in events:
        b0 = int(e.get("bar", 1)) - 1
        covered |= set(range(b0, b0 + max(1, int(math.ceil(e.get("beats", 1) / 4.0)))))
    out, at = {}, 0
    for a in ctx.layer("form").get("arrangement") or []:
        n = int(a.get("bars", 0))
        act = _act_of(ctx, a["name"], a)
        if act in limits:
            run = best = 0
            for b in range(at, at + n):
                run = 0 if b in covered else run + 1
                best = max(best, run)
            out[a["name"]] = (best, limits[act])
        at += n
    return out


@check("events.highlight_drought", needs=("render", "listen"), prefetch=("ride",))
def highlight_drought(ctx, step, p):
    """listen --ride's event map: the longest run of bars without a highlight event; fails over max_bars. Skips while
    form's play lists name patterns no layer defines yet (a later Parts step owes them: the drought is theirs)."""
    pend = sorted({p_ for a in ctx.layer("form").get("arrangement") or [] for p_ in ctx.pending_plays(a.get("name"))})
    if pend:   # 033 G6: Form ran before Parts and failed by construction on the theme alone
        return skip(f"pending: {', '.join(pend)} (no layer defines them yet; the unit that does runs this)")
    n = need(ctx)
    if n:
        return n
    rd, r = ride(ctx)
    if not rd or "events" not in rd:
        return listen_failed(r, "events")
    lw = rd["events"].get("longest_without_highlight") or {}
    return R(lw.get("n"), p["max_bars"], fail=(lw.get("n") or 0) > p["max_bars"], items=[f"bars {lw.get('bars')}"],
             note=_engine_bars_note(ctx))


@check("events.bare_freeze", needs=("render", "listen"))
def bare_freeze(ctx, step, p):
    """listen --ride's event map: freezes or kick stops with no approach (no build, fill or riser into them); fails
    on any."""
    n = need(ctx)
    if n:
        return n
    rd, r = ride(ctx)
    if not rd or "events" not in rd:
        return listen_failed(r, "events")
    bare = rd["events"].get("bare") or []
    return R(len(bare), 0, fail=bool(bare), items=[str(b) for b in bare])


def _family(ctx):
    try:
        import tension as T
        return T.family(ctx.engine_genre)
    except Exception:
        return "default"


@check("loops.run_bars", needs=("render", "listen"), prefetch=("ride",))
def run_bars(ctx, step, p):
    """listen --ride's loop map: runs of near-identical bars not declared long (form marks loop: long, or intended);
    fails over max_bars (default 8, 12 for the dj family)."""
    n = need(ctx)
    if n:
        return n
    rd, r = ride(ctx)
    if not rd or "loops" not in rd:
        return listen_failed(r, "loops")
    mx = p.get("max_bars") or (12 if _family(ctx) == "dj" else 8)
    bad = []
    worst = 0
    for run in rd["loops"].get("runs") or []:
        sec = run.get("section") or run.get("name")
        if run.get("intended") or (sec and marks_sec(ctx, sec, "loop") == "long"):
            continue
        worst = max(worst, run.get("n", 0))
        if run.get("n", 0) > mx:
            bad.append(f"bars {run.get('bars', run.get('start'))}: {run.get('n')} bars")
    return R(worst, mx, fail=bool(bad), items=bad, note=_engine_bars_note(ctx))


@check("tension.respiro_rise", needs=("render", "listen"))
def respiro_rise(ctx, step, p):
    """In the genres listed: listen --ride's tension map, each respiro's rise into the drop; fails on a flagged one
    not marked flat (form.marks.sections.<s>.tension)."""
    if ctx.engine_genre not in (p.get("genres") or []):
        return na(f"off outside {p.get('genres')} (genre {ctx.engine_genre})")
    n = need(ctx)
    if n:
        return n
    rd, r = ride(ctx)
    if not rd or "tension" not in rd:
        return listen_failed(r, "tension")
    bad = [f"{x.get('section', x.get('bars'))}: rise {x.get('rise')}" for x in rd["tension"].get("respiros") or []
           if x.get("flag") and marks_sec(ctx, x.get("section"), "tension") != "flat"]
    return R(len(bad), 0, fail=bool(bad), items=bad)


@check("ring.tone", needs=("render", "listen"), prefetch=("ring",))
def ring_tone(ctx, step, p):
    """listen --ring: narrowband tones 8 dB over their 1/6 octave in half the frames and a third of the 8-bar blocks;
    fails on any flagged. What it hears depends on the step: at palette and mix the whole premaster (else the quick
    master); at groove only the rhythm voices (the kit and the bass: rhythm_tracks), the sum of their stems as they go
    into the mix (before buses and returns) from one full render of the render's project through the render cache,
    so a chord instrument's or the lead's held note does not fail the step that owns the drums (031). The listen is
    cached per render and track list."""
    n = need(ctx)
    if n:
        return n
    tracks = ring_tracks(ctx, step)
    if step == "groove" and not tracks:
        return na("no rhythm voice (no kit or bass track) to hear")
    rd, r = ring(ctx, tracks)
    if not rd or "ring" not in rd:
        return listen_failed(r, "ring")
    bad = [f"{x['hz']} Hz {x.get('note')}: excess {x.get('excess_db')} dB, {x.get('span')}" +
           (f" ({'; '.join(x['stems'][:-1])})" if tracks and isinstance(x.get("stems"), list) and x["stems"][:-1]
            else "") for x in rd["ring"] if x.get("flag")]
    heard = (f"the rhythm voices' stems ({', '.join(tracks)})" if tracks else
             "the premaster" if ring_wav(ctx) else "the quick master (no premaster)")
    return R(len(bad), 0, fail=bool(bad), items=bad, note="listen --ring on " + heard + "; thresholds (8 dB "
             "over 1/6 octave, half the frames, a third of the 8-bar blocks)")


# ====================================================================== listen --seams / --coherence
@check("seams.unprepared_swap", needs=("render", "listen"), prefetch=("seams",))
def unprepared_swap(ctx, step, p):
    """listen --seams: section boundaries where a broad swap of sound happens with no preparation; fails on any not
    intended and not marked a cut (form.marks.sections.<s>.seam). At Form, while Groove or Parts has not written the
    band yet, such a boundary is only listed (a warn): the render lacks the voices that prepare it, and Mix runs this
    check on all of them (040 G4)."""
    n = need(ctx)
    if n:
        return n
    sm, _, r = seams_out(ctx)
    if not sm:
        return listen_failed(r, "seams")
    bad = []
    for row in sm.get("seams") or []:
        nxt = str(row.get("seam", "")).split(" > ")[-1]
        if row.get("flag") and not row.get("intended") and marks_sec(ctx, nxt, "seam") != "cut":
            bad.append(f"{row.get('seam')} (bar {row.get('bar')}): prep {row.get('prep')}, jumps {row.get('jumps')}")
    owed = ctx.unwritten_band() if bad and step == "form" else []
    if owed:
        return R(len(bad), 0, soft=True, items=bad, note=f"not measurable yet: {', '.join(owed)} still to write the "
                 "band; the verdict is Mix's")
    return R(len(bad), 0, fail=bool(bad), items=bad)


def ear_rows(ctx):
    """The ear's per-section rows (ear.section_stats: band levels, LUFS, onsets a second) of the render's quick
    master, the file plain `listen` reads; None when its WAV is gone."""
    import ear
    x = audio(ctx, "mix")
    if x is None:
        return None
    secs = (ctx.meta() or {}).get("sections") or []
    return ctx._once(("ear_rows", ctx.render["wav"]), lambda: ear.section_stats(x, secs, meter()))


def repeat_origins(ctx, names):
    """{section: the section it is a declared repeat of, itself when it declares none}, in form order.
    form.marks.sections.<s>.repeat: true (the section before it) or a section's name."""
    out, prev = {}, None
    for n in names:
        r = marks_sec(ctx, n, "repeat")
        src = prev if r is True else r if isinstance(r, str) else None
        out[n] = out.get(src, n)
        prev = n
    return out


@check("form.near_twins", needs=("render",))
def near_twins(ctx, step, p):
    """The ear's 'sounds almost identical' line as a check: two sections in a row whose mean band difference, loudness
    and onset rate all differ by less than the limits (band_db, lufs, onsets_per_s; the quick master, as `listen`
    reads it). Not counted: a pair the form declares a repeat (form.marks.sections.<s>.repeat: true, or the name of
    the section it repeats) and a section that plays a pattern no layer defines yet. Skips while Groove or Parts has
    not written the band."""
    n = need(ctx)
    if n:
        return n
    owed = ctx.unwritten_band()
    if owed:
        return skip(f"{', '.join(owed)} still to write the band (Mix runs this)")
    rows = ear_rows(ctx)
    if rows is None:
        return skip(f"the WAV of {ctx.render['ver']} is gone (render again)")
    import ear
    org = repeat_origins(ctx, [s for s, _, _ in section_spans(ctx)])
    bad, declared, pending = [], [], []
    for a, b in zip(rows, rows[1:]):
        d = ear.twins(a, b, p["band_db"], p["lufs"], p["onsets_per_s"])
        if not d:
            continue
        pair = f"{b['name']} like {a['name']}"
        if ctx.pending_plays(a["name"]) or ctx.pending_plays(b["name"]):
            pending.append(pair)
        elif org[a["name"]] == org[b["name"]]:
            declared.append(pair)
        else:
            bad.append(f"{pair}: bands {d[0]:.2f} dB, {d[1]:.1f} LU, {d[2]:.1f} onsets/s apart")
    note = [f"{w}: {', '.join(x)}" for w, x in (("declared repeats", declared), ("parts still unwritten", pending)) if x]
    return R(len(bad), 0, fail=bool(bad), items=bad, note="; ".join(note) or None)


@check("coherence.two_songs", needs=("render", "listen"))
def two_songs(ctx, step, p):
    """listen --seams' coherence split (shared motif cells and best-match link between the track's halves); fails
    when it flags a split the form did not declare (form.marks.acts intended)."""
    n = need(ctx)
    if n:
        return n
    _, co, r = seams_out(ctx)
    if not co:
        return listen_failed(r, "coherence")
    sp = co.get("split") or {}
    acts = ctx.marks("form").get("acts") or ctx.layer("form").get("acts")
    flag = sp.get("flag") and not sp.get("intended") and acts != "intended"
    return R({"shared_cells": rnd(sp.get("motif_share"), 2), "link": rnd(sp.get("cross"), 2)},
             {"shared_cells": 0.58, "link": 0.45}, fail=bool(flag), items=[f"split before {sp.get('before')}"] if flag
             else None)


def _hz_param(k):
    return any(x in k for x in ("lpf", "hpf", "cutoff", "lp", "hp", "freq", "hz"))


def _db_param(k):
    return k in ("gain_db", "level_db", "send_db", "return_db", "gain", "vol_db") or k.endswith("_db")


RIDE_ON_TOP = ("gain_db",)   # section auto keys studio._section_moves applies over the track's own setting


@check("seams.carried_jump")
def carried_jump(ctx, step, p):
    """A carried sound's automated filter and gain at a boundary: the value at the end of one section (its `auto`
    end point) against the start of the next. Where one side has no ride: a section `gain_db` ride is multiplied on
    top of the track's own gain (studio._section_moves), so no ride is 0 dB, not the track's static gain_db; other
    keys fall back to the track's static value."""
    arr = (ctx.P or {}).get("arrangement") or []
    if len(arr) < 2:
        return na("one section")
    import math
    bad, worst_oct, worst_db = [], 0.0, 0.0

    def plays(a):
        out = set()
        pats = (ctx.P or {}).get("patterns") or {}
        for pn in a.get("play", []):
            out |= set(k for k in pats.get(pn, {}) if k not in ("bars", "free"))
        return out
    for a, b in zip(arr, arr[1:]):
        carried = plays(a) & plays(b)
        aa, ba = a.get("auto") or {}, b.get("auto") or {}
        for t in carried:
            tr = ctx.tracks.get(t) or {}
            for k in set((aa.get(t) or {})) | set((ba.get(t) or {})):
                va, vb = (aa.get(t) or {}).get(k), (ba.get(t) or {}).get(k)
                rest = 0.0 if k in RIDE_ON_TOP else tr.get(k)
                if isinstance(va, list) and va and va[-1] == "log":
                    va = va[:-1]
                end = va[-1] if isinstance(va, list) and va else va if va is not None else rest
                start = vb[0] if isinstance(vb, list) and vb else vb if vb is not None else rest
                if not isinstance(end, (int, float)) or not isinstance(start, (int, float)):
                    continue
                if _hz_param(k) and end > 0 and start > 0:
                    o = abs(math.log2(start / end))
                    worst_oct = max(worst_oct, o)
                    if o > p["octaves"]:
                        bad.append(f"{a['name']} > {b['name']}: {t}.{k} {end:g} -> {start:g} ({o:.1f} oct)")
                elif _db_param(k):
                    d = abs(start - end)
                    worst_db = max(worst_db, d)
                    if d > p["db"]:
                        bad.append(f"{a['name']} > {b['name']}: {t}.{k} {end:g} -> {start:g} dB")
    return R({"octaves": rnd(worst_oct, 2), "db": rnd(worst_db, 1)}, {"octaves": p["octaves"], "db": p["db"]},
             fail=bool(bad), items=bad)


# ====================================================================== listen --clarity
def _clar(ctx):
    n = need(ctx)
    if n:
        return None, n
    cl, r = clarity(ctx)
    if not cl:
        return None, listen_failed(r, "clarity")
    return cl, None


@check("clarity.masked_share", needs=("render", "listen", "stems"), prefetch=("clarity",))
def masked_share(ctx, step, p):
    """Per stem in each peak section of the clarity analysis of the render (listen --clarity, cached per render):
    the share of its band energy masked by the other stems (per-band masking, the masking computed once per render).
    Error over any_max or bass_max (bass roles), warn over lead_max (the lead); with own_only a stem written by
    another step is a note for its owner. Value: the worst share and the lead/bass shares per section."""
    cl, e = _clar(ctx)
    if e:
        return e
    ex = set(p.get("exempt") or [])
    hard, soft, val = [], [], {}
    for sec in peak_rows(cl):
        own = ctx.track_layers(sec["section"]) if p.get("own_only") else {}
        for st in sec.get("stems") or []:
            if st["name"] in ex or st["name"].startswith("("):
                continue
            m = st.get("masked") or 0
            if p.get("any_max") is not None and m > p["any_max"]:
                ly = own.get(st["name"]) or set()
                if p.get("own_only") and not ly & set(ctx.steps):   # another step's stem: a note for its owner
                    soft.append(f"{sec['section']}: {st['name']} {m:.0%} masked (written by {', '.join(sorted(map(str, ly))) or '?'})")
                else:
                    hard.append(f"{sec['section']}: {st['name']} {m:.0%} masked")
            if p.get("lead_max") is not None and is_lead(st, ctx):
                val[f"lead {sec['section']}"] = m
                if m > p["lead_max"]:
                    soft.append(f"{sec['section']}: lead {st['name']} {m:.0%} masked (> {p['lead_max']:.0%})")
            if p.get("bass_max") is not None and st.get("role") in ("bass", "808", "sub", "upper-bass"):
                val[f"bass {sec['section']}"] = m
                if m > p["bass_max"]:
                    hard.append(f"{sec['section']}: {st['name']} {m:.0%} masked" +
                                (f" by {st['masker']}" if st.get("masker") else ""))
    worst = max([st.get("masked") or 0 for s in peak_rows(cl) for st in s.get("stems") or []
                 if not st["name"].startswith("(") and st["name"] not in ex] or [0])
    return R({"worst": worst, **{k: rnd(v, 2) for k, v in list(val.items())[:6]}},
             {k: p[k] for k in ("lead_max", "any_max", "bass_max") if p.get(k) is not None},
             fail=bool(hard), soft=bool(soft), items=hard + soft)


LEAD_ALT = __import__("re").compile(r": [^:]*\b(lead|vocal|voice|vox)\b[^:]*$")


def soloist_names(ctx, s):
    """The tracks a `soloist` mark names: a track, a list, or a sentence ("piano, then the tenor alone" -> piano,
    tenor). A mark that names no track is returned as written, so the checks can say it was not found."""
    if not isinstance(s, str):
        return list(s or [])
    if s in ctx.tracks:
        return [s]
    import re
    words = re.findall(r"[A-Za-z0-9_]+", s)
    return [w for w in dict.fromkeys(words) if w in ctx.tracks] or [s]


def section_soloists(ctx, sec):
    """The tracks the form gives a section's lead voice to when it is not the head's lead: `soloist` (a track, a
    list or a sentence naming them), else `lead` naming `comp`, `bass` or a track. None when the section keeps the head's lead (`lead` absent,
    "lead", "solo" or "none")."""
    s = marks_sec(ctx, sec, "soloist")
    if s:
        return soloist_names(ctx, s)
    ld = marks_sec(ctx, sec, "lead")
    if ld == "comp":
        return [t for t in ctx.chord_tracks() if t not in ctx.lead_tracks()]
    if ld == "bass":
        return ctx.bass_tracks()
    if isinstance(ld, str) and ld in ctx.tracks:
        return [ld]
    return None


@check("clarity.role_empty", needs=("render", "listen", "stems"), prefetch=("clarity",))
def role_empty(ctx, step, p):
    """Per peak section of the clarity analysis of the render (listen --clarity, cached per render): every core role
    (alternatives a|b) has a sounding stem or stack layer (role aliases count); without `core`, the analysis's own
    `role empty` flags. A section the form declares without a lead, or gives to a soloist, is judged on that; a role
    a later step still owes is a warn."""
    cl, e = _clar(ctx)
    if e:
        return e
    bad, wait = [], []
    core = p.get("core")
    import clarity as CL
    al = CL.role_vocabulary()[1]
    for sec in peak_rows(cl):
        pend = ctx.pending_plays(sec["section"])
        n0 = len(bad)
        if core:
            have = {st.get("role") for st in sec.get("stems") or []}
            have |= {ly["role"] for stck in sec.get("stacks") or [] for ly in stck["layers"]}
            have |= {al[r] for r in have if r in al}  # `comp` fills `keys`, `ride` fills `cymbals` (eqmaps _role_aliases)
            have |= {a for a, r in al.items() if r in have}
            bad += [f"{sec['section']}: {alt}" for alt in core if not any(a in have for a in alt.split("|"))]
        else:
            bad += [f"{sec['section']}: {f}" for f in sec.get("flags") or [] if f.startswith("role empty")]
        if str(marks_sec(ctx, sec["section"], "lead")) == "none":
            new = [b for b in bad[n0:] if not LEAD_ALT.search(b)]   # form declared the section without a lead
            bad[n0:] = new
        else:
            solo = section_soloists(ctx, sec["section"])
            if solo is not None:   # the form gave the lead to a soloist: it fills the lead role, and only it does
                new = [b for b in bad[n0:] if not LEAD_ALT.search(b)]
                sounding = {st["name"] for st in sec.get("stems") or []}
                if not sounding & set(solo):
                    new.append(f"{sec['section']}: soloist {', '.join(solo) or '(none found)'} does not sound "
                               "(form.marks.sections lead/soloist)")
                bad[n0:] = new
        if pend and len(bad) > n0:   # a later step still owes patterns here: the empty role may be theirs
            wait += [f"{b} (pending: {', '.join(pend)})" for b in bad[n0:]]
            del bad[n0:]
    note = None if core or cl.get("eqmap") else "no EQ map for the genre: no core roles to check"
    return R(len(bad), 0, fail=bool(bad), soft=bool(wait), items=bad + wait, note=note)


@check("clarity.stack_overlap", needs=("render", "listen", "stems"), prefetch=("clarity",))
def stack_overlap(ctx, step, p):
    """Per layered stack in each peak section of the clarity analysis of the render (listen --clarity, cached per
    render): how many layers carry more than `share` of their energy in one region; fails over max_layers."""
    cl, e = _clar(ctx)
    if e:
        return e
    bad, worst = [], 0
    any_stack = False
    for sec in peak_rows(cl):
        for st in sec.get("stacks") or []:
            any_stack = True
            for reg in ("sub", "bass", "lowmid", "mid", "presence", "air"):
                k = sum(1 for ly in st["layers"] if (ly.get("regions") or {}).get(reg, 0) > p["share"])
                worst = max(worst, k)
                if k > p["max_layers"]:
                    bad.append(f"{sec['section']} {st['stack']}: {k} layers over {p['share']:.0%} in {reg}")
    if not any_stack:
        return na("no layered stacks")
    return R(worst, p["max_layers"], fail=bool(bad), items=bad,
             note="the transient count of the doc's row is not measured (no onset view per layer yet)")


@check("clarity.lowmid_crowd", needs=("render", "listen", "stems"), prefetch=("clarity",))
def lowmid_crowd(ctx, step, p):
    """Per section of the clarity analysis of the render (listen --clarity, cached per render): how many stems sit
    within 10 dB of the loudest in the low-mid region (150-400 Hz census); fails over max_sources. Value: the
    largest count."""
    cl, e = _clar(ctx)
    if e:
        return e
    worst, bad = 0, []
    for sec in cl.get("sections") or []:
        lm = next((c for c in sec.get("census") or [] if c["region"] == "lowmid"), None)
        if not lm:
            continue
        k = len(lm["within_10db"])
        worst = max(worst, k)
        if k > p["max_sources"]:
            bad.append(f"{sec['section']}: {k} sources ({', '.join(s for s, _ in lm['within_10db'])})")
    return R(worst, p["max_sources"], fail=bool(bad), items=bad)


@check("clarity.crest", needs=("render", "listen", "stems"), prefetch=("clarity",))
def crest(ctx, step, p):
    """Per region, the crest factor (peak over RMS, dB) in each peak section of the clarity analysis of the render
    (listen --clarity, cached per render); fails where a region's crest is under min_db (one value, or one per
    region). Value: the lowest crest per region."""
    if p.get("min_db") is None:
        return skip("needs a genre threshold (checks.json clarity.crest min_db)")
    cl, e = _clar(ctx)
    if e:
        return e
    bad, val = [], {}
    mins = p["min_db"] if isinstance(p["min_db"], dict) else None
    for sec in peak_rows(cl):
        for reg, v in (sec.get("crest_db") or {}).items():
            lim = mins.get(reg) if mins else p["min_db"]
            if lim is None:
                continue
            val[reg] = min(v, val.get(reg, 99))
            if v < lim:
                bad.append(f"{sec['section']} {reg}: {v} dB")
    return R(val, p["min_db"], fail=bool(bad), items=bad)


@check("form.simultaneous_roles", needs=("render", "listen", "stems"), prefetch=("clarity",))
def simultaneous_roles(ctx, step, p):
    """Per section of the clarity analysis of the render (listen --clarity, cached per render): how many distinct
    roles have a stem within 10 dB of the loudest stem; fails over max_roles."""
    cl, e = _clar(ctx)
    if e:
        return e
    worst, bad = 0, []
    for sec in cl.get("sections") or []:
        st = [s for s in sec.get("stems") or [] if not s["name"].startswith("(")]
        if not st:
            continue
        top = max(s["level_db"] for s in st)
        roles = {s["role"] for s in st if s["level_db"] >= top - 10}
        worst = max(worst, len(roles))
        if len(roles) > p["max_roles"]:
            bad.append(f"{sec['section']}: {len(roles)} roles ({', '.join(sorted(roles))})")
    return R(worst, p["max_roles"], fail=bool(bad), items=bad)


@check("parts.vocal_window", needs=("render", "listen", "stems"), prefetch=("clarity",))
def vocal_window(ctx, step, p):
    """vocal_ready briefs only: in sections the guide melody plays, the occupancy of the mid and presence regions in
    the clarity analysis of the render (listen --clarity, cached per render); fails over max_occupancy."""
    from v2 import library as LIB
    try:
        lm = LIB.lead_mode(ctx.layer("brief").get("lead_mode") or "instrument")
    except KeyError:
        lm = None
    if lm != "vocal_ready":
        return na("not vocal_ready")
    cl, e = _clar(ctx)
    if e:
        return e
    guide = {n["sec"] for n in ctx.notes("written", ctx.lead_tracks())}
    worst, bad = 0.0, []
    for sec in cl.get("sections") or []:
        if sec["section"] not in guide:
            continue
        occ = max([c["occupancy"] for c in sec.get("census") or [] if c["region"] in ("mid", "presence")] or [0])
        worst = max(worst, occ)
        if occ > p["max_occupancy"]:
            bad.append(f"{sec['section']}: occupancy {occ}")
    return R(worst, p["max_occupancy"], fail=bool(bad), items=bad,
             note="occupancy of the mid (400 Hz-2 kHz) and presence (2-6 kHz) regions, the census closest to 300 Hz-3 kHz")


# ====================================================================== stems by band (an in-process window render)
def stem_bands(ctx, section=None):
    """{stem: 28 third-octave powers} of the peak (or named) section, from a window render of the render's project
    (the same hook as listen --clarity). Kept between runs per project file and window (cache.render_memo)."""
    def f():
        import json
        import clarity as CL
        import studio as ST
        from . import cache as CC
        rr = ctx.render
        s = window_section(ctx, section)
        t0, t1 = s["start"], s["end"]

        def run():
            P = json.load(open(rr["project"]))
            pre = 2 * 4 * 60.0 / P["bpm"]
            off = max(0.0, t0 - pre)
            a0, a1 = int(round((t0 - off) * 44100)), int(round((t1 - off) * 44100))
            out = {}

            def hook(name, st):
                out[name] = CL.band_power(((st[0, a0:a1] + st[1, a0:a1]) * 0.5).astype(np.float32)).sum(1)
            ctx_quiet(lambda: ST.render(P, window=(t0, t1), stem_hook=hook, pre_roll=pre))
            return out
        out = CC.render_memo(ctx, "stem_bands", [CC.file_digest(rr["project"]), t0, t1], run)
        return {"section": s["name"], "bands": {k: np.asarray(v, dtype=np.float32) for k, v in out.items()}}  # band_power's
    return ctx._once(("stem_bands", section), f)


def window_section(ctx, section=None):
    """The render's section named `section`, else its loudest (clarity.section_levels of the render's meta): the
    window the in-process window renders measure."""
    import clarity as CL
    meta = ctx.meta()
    lv = CL.section_levels(meta)
    secs = meta["sections"]
    return next((x for x in secs if x["name"] == section), None) or max(secs, key=lambda x: lv[x["name"]])


def ctx_quiet(fn):
    import contextlib
    import io
    with contextlib.redirect_stdout(io.StringIO()):
        return fn()


def third():
    import clarity as CL
    return CL.THIRD


@check("palette.lead_bite", needs=("render", "stems"))
def lead_bite(ctx, step, p):
    """From the loudest section's per-stem third-octave bands (stem_bands): each lead stem's strongest band between
    lo_hz and hi_hz against its strongest band overall; fails where that is more than max_under_db down (leads of
    skip_roles exempt)."""
    n = need(ctx)
    if n:
        return n
    lt = ctx.lead_tracks()
    if not lt:
        return skip("no lead track")
    skipped = [t for t in lt if ctx.role(t) in (p.get("skip_roles") or [])]   # e.g. ["bells"]: high by register
    lt = [t for t in lt if t not in skipped]
    if not lt:
        return na(f"every lead has a role exempt here ({p.get('skip_roles')}): {skipped}")
    sb = stem_bands(ctx)
    TH = third()
    worst, bad = None, []
    for t in lt:
        b = sb["bands"].get(t)
        if b is None or b.sum() <= 0:
            continue
        db = 10 * np.log10(b + 1e-20)
        band = db[(TH >= p["lo_hz"]) & (TH <= p["hi_hz"])].max()
        under = float(db.max() - band)
        worst = under if worst is None else max(worst, under)
        if under > p["max_under_db"]:
            bad.append(f"{t}: {under:.1f} dB under its strongest band")
    if worst is None:
        return skip(f"the lead is silent in {sb['section']}")
    return R(rnd(worst, 1), p["max_under_db"], fail=bool(bad), items=bad, note=f"section {sb['section']}")


@check("clarity.low_end_owner", needs=("render", "stems"))
def low_end_owner(ctx, step, p):
    """From the per-stem third-octave bands of the loudest section (stem_bands, cached per render): for every stem
    whose role is not in low_roles, how far its mean level under sub_hz sits below its strongest band; fails where
    that is less than min_down_db. Value: the smallest distance."""
    n = need(ctx)
    if n:
        return n
    sb = stem_bands(ctx)
    TH = third()
    low_roles = set(p.get("low_roles") or [])
    bad, worst = [], None
    for t, b in sb["bands"].items():
        if t not in ctx.tracks or ctx.role(t) in low_roles or b.sum() <= 0:
            continue
        db = 10 * np.log10(b + 1e-20)
        below = 10 * np.log10(b[TH < p["sub_hz"]].sum() / max(len(b[TH < p["sub_hz"]]), 1) + 1e-20)
        down = float(db.max() - below)
        worst = down if worst is None else min(worst, down)
        if down < p["min_down_db"]:
            bad.append(f"{t} ({ctx.role(t)}): {down:.1f} dB down below {p['sub_hz']} Hz")
    if worst is None:
        return na("no non-low-end stem sounding")
    return R(rnd(worst, 1), p["min_down_db"], fail=bool(bad), items=bad, note=f"section {sb['section']}")


# ====================================================================== stem envelopes (the render's meta)
def stem_env(ctx, names):
    meta = ctx.meta()
    st = meta.get("stems_rms") or {}
    es = [np.asarray(st[n], float) ** 2 for n in names if n in st and len(st[n])]
    if not es:
        return None, meta.get("rms_hop", 0.05)
    m = min(len(e) for e in es)
    return np.sum([e[:m] for e in es], 0), meta.get("rms_hop", 0.05)


def env_db(e, hop, a, b):
    i, j = int(a / hop), max(int(b / hop), int(a / hop) + 1)
    seg = e[i:j]
    return float(10 * np.log10(seg.mean() + 1e-20)) if len(seg) else None


def _is_voice(ctx, t):
    return ctx.role(t) in ("vocal", "vox", "voice")


def gated_lufs(z, hop, a, b):
    """BS.1770 gated loudness (LUFS) of a span from a K-weighted power envelope (the meta's `k_rms` squared: the
    channels' summed mean square per hop): 400 ms blocks overlapping 75%, the -70 LUFS absolute and -10 LU relative
    gates. None when nothing in the span passes the absolute gate."""
    i, j = int(round(a / hop)), max(int(round(b / hop)), int(round(a / hop)) + 1)
    seg = np.asarray(z[i:j], float)
    if not len(seg):
        return None
    w, st = max(int(round(0.4 / hop)), 1), max(int(round(0.1 / hop)), 1)
    zb = np.array([seg[k:k + w].mean() for k in range(0, max(len(seg) - w, 0) + 1, st)])
    lb = -0.691 + 10 * np.log10(zb + 1e-30)
    zb = zb[lb > -70]
    if not len(zb):
        return None
    rel = -0.691 + 10 * np.log10(zb.mean()) - 10
    zb = zb[-0.691 + 10 * np.log10(zb) > rel]
    return float(-0.691 + 10 * np.log10(zb.mean()))


def k_power(ctx, lead):
    """(lead, rest, hop) K-weighted power envelopes from the render's `k_rms`: the lead tracks, and everything else
    that reaches the mix (the tracks on no bus, the top-level buses, every return); a bus that carries the lead has
    the lead's power taken out. Returns are in the rest, the lead's own reverb included (it cannot be told apart in
    a shared return). None when the meta has no `k_rms` (a render made before 2026-12-01)."""
    meta = ctx.meta() or {}
    kr = meta.get("k_rms")
    if not kr:
        return None
    P = ctx.P or {}
    tracks, buses = P.get("tracks") or {}, P.get("buses") or {}
    sq = {k: {n: np.asarray(v, float) ** 2 for n, v in (kr.get(k) or {}).items()} for k in ("tracks", "buses", "returns")}
    allv = [v for d in sq.values() for v in d.values() if len(v)]
    if not allv:
        return None
    m = min(len(v) for v in allv)
    le = np.zeros(m)
    for t in lead:
        if t in sq["tracks"]:
            le += sq["tracks"][t][:m]
    rest = np.zeros(m)
    for t, v in sq["tracks"].items():
        if t not in lead and not (tracks.get(t) or {}).get("bus"):
            rest += v[:m]
    for b, v in sq["buses"].items():
        if (buses.get(b) or {}).get("bus"):
            continue
        lin = np.zeros(m)
        for t in lead:
            if t in sq["tracks"] and _reaches(P, t, b):
                lin += sq["tracks"][t][:m]
        rest += np.maximum(v[:m] - lin, 0.0)
    for v in sq["returns"].values():
        rest += v[:m]
    return (le if lead and any(t in sq["tracks"] for t in lead) else None), rest, meta.get("rms_hop", 0.05)


def _reaches(P, t, bus):
    b, seen = ((P.get("tracks") or {}).get(t) or {}).get("bus"), set()
    while b and b not in seen:
        if b == bus:
            return True
        seen.add(b)
        b = ((P.get("buses") or {}).get(b) or {}).get("bus")
    return False


def lead_range(p, kind):
    """The rest range for a section kind: `range_by_kind` (the first key the kind equals or starts with), else
    `range_db`."""
    for k, v in (p.get("range_by_kind") or {}).items():
        if kind == k or kind.startswith(k):
            return v
    return p.get("range_db")


@check("mix.lead_level", needs=("render",))
def lead_level(ctx, step, p):
    """range_db / range_by_kind: the lead against the rest of the mix, per section, as BS.1770 gated loudness of the
    render's K-weighted envelopes (`range_by_kind` {kind: [lo, hi]} by the section's form kind, `range_db` for the
    kinds it does not name; `range_for: "voice"`: only when the lead is a voice). comp_range_db: the lead against
    the comper (the chord tracks that are not the lead), RMS of the stems, in the sections where both sound and the
    form does not give the section to a soloist. Each level is compared as it is shown, to 0.1 dB."""
    rng, crng, byk = p.get("range_db"), p.get("comp_range_db"), p.get("range_by_kind")
    if rng is None and crng is None and not byk:
        return skip("needs a genre threshold (checks.json mix.lead_level range_db, range_by_kind or comp_range_db)")
    n = need(ctx)
    if n:
        return n
    lt = [t for t in ctx.lead_tracks()]
    rest_on = rng is not None or bool(byk)
    if rest_on and p.get("range_for") == "voice" and not any(_is_voice(ctx, t) for t in lt):
        rest_on = False
        if crng is None:
            return na("the lead is not a voice (range_for: voice)")
    stems = ctx.meta().get("stems_rms") or {}
    others = [t for t in stems if t not in lt]
    comp = [t for t in ctx.chord_tracks() if t not in lt and t in stems]
    le, hop = stem_env(ctx, lt)
    oe, _ = stem_env(ctx, others)
    ce, _ = stem_env(ctx, comp)
    kp = k_power(ctx, lt) if rest_on else None
    if le is None or (rest_on and oe is None and kp is None) or (crng is not None and not rest_on and ce is None):
        return skip("no lead or no other stem in the render's envelopes")
    if kp is not None and kp[0] is None:
        kp = None
    from .genre_popscore import sec_kind
    bad, val, thr, judged = [], {}, {}, set()
    for name, a, b in section_spans(ctx):
        x = env_db(le, hop, a, b)
        if x is None or x < -90:
            continue
        r = lead_range(p, sec_kind(ctx, name)) if rest_on else None
        if r is not None and kp is not None:
            xl, yl = gated_lufs(kp[0], kp[2], a, b), gated_lufs(kp[1], kp[2], a, b)
            if xl is not None and yl is not None:
                d = rnd(xl - yl, 1)   # judged as shown: +10.0 is not over 10 (041 G4)
                val[name] = d
                judged.add(tuple(r))
                if not r[0] <= d <= r[1]:
                    bad.append(f"{name} ({sec_kind(ctx, name)}): {d:+.1f} LU over the rest (range {r[0]:+g} to "
                               f"{r[1]:+g})")
        elif r is not None:
            y = env_db(oe, hop, a, b)
            if y is not None:
                d = rnd(x - y, 1)
                val[name] = d
                judged.add(tuple(r))
                if not r[0] <= d <= r[1]:
                    bad.append(f"{name}: {d:+.1f} dB over the rest")
        if crng is not None and ce is not None and section_soloists(ctx, name) is None:
            y = env_db(ce, hop, a, b)
            if y is not None and y > -90:
                d = rnd(x - y, 1)
                val[f"{name} vs comp"] = d
                if not crng[0] <= d <= crng[1]:
                    bad.append(f"{name}: {d:+.1f} dB over the comp ({', '.join(comp)})")
    if rest_on:
        if byk:
            thr["range_by_kind"] = byk
        if rng is not None:
            thr["range_db"] = rng
    if crng is not None:
        thr["comp_range_db"] = crng
    if not thr:
        thr = {"range_db": rng}
    if rest_on and kp is not None:
        note = "lead against the rest: BS.1770 gated loudness of the render's K-weighted envelopes (rest = tracks on " \
               "no bus, top-level buses less the lead, every return)"
    elif rest_on:
        note = "lead against the rest: RMS of the stems' envelopes, not K-weighted (this render's meta has no k_rms: " \
               "render again)"
    else:
        note = "RMS of the stems' envelopes"
    return R(val, thr if len(thr) > 1 else next(iter(thr.values())), fail=bool(bad), items=bad, note=note)


def _phrase_spans(ctx):
    ns = [n for n in ctx.notes("perf", ctx.lead_tracks()) if n["midi"] is not None]
    if not ns:
        return []
    out, st, last = [], ns[0]["t"], ns[0]["t"] + ns[0]["dur16"] * ctx.six
    for a in ns[1:]:
        if a["t"] - last >= 4 * ctx.six:
            out.append((st, last))
            st = a["t"]
        last = max(last, a["t"] + a["dur16"] * ctx.six)
    out.append((st, last))
    return out


@check("performance.loudness_span", needs=("render", "scorecard"))
def loudness_span(ctx, step, p):
    """Per lead track (the 030 retro, G6: pooled, a loud piano and two flat guitars read as one 9.4 LU span): each
    lead's own span between its quietest and loudest phrase; the value is the flattest lead's. With
    `chorus_over_verse_lu`, each lead's loudness over its chorus sections less its loudness over its verses, at least
    that much (a section kind by its name or the form's marks, as in the popscore checks)."""
    n = need(ctx)
    if n:
        return n

    def phrases(t):
        ns = [x for x in ctx.notes("perf", [t]) if x["midi"] is not None]
        if not ns:
            return []
        out, st, last = [], ns[0]["t"], ns[0]["t"] + ns[0]["dur16"] * ctx.six
        for a in ns[1:]:
            if a["t"] - last >= 4 * ctx.six:
                out.append((st, last))
                st = a["t"]
            last = max(last, a["t"] + a["dur16"] * ctx.six)
        out.append((st, last))
        return out

    def power_db(e, hop, spans):
        ws = [(b - a, env_db(e, hop, a, b)) for a, b in spans if b > a]
        ws = [(w, x) for w, x in ws if x is not None and x > -80]
        if not ws:
            return None
        return float(10 * np.log10(sum(w * 10 ** (x / 10) for w, x in ws) / sum(w for w, _ in ws)))

    cov = p.get("chorus_over_verse_lu")
    spans, pairs, bad, stemless = {}, {}, [], True
    for t in ctx.lead_tracks():
        e, hop = stem_env(ctx, [t])
        if e is None:
            continue
        stemless = False
        lv = [env_db(e, hop, a, b) for a, b in phrases(t) if b - a >= 1.0]
        lv = [x for x in lv if x is not None and x > -80]
        if len(lv) >= 2:
            spans[t] = max(lv) - min(lv)
            if spans[t] < p["min_lu"]:
                bad.append(f"{t}: {spans[t]:.1f} LU between its quietest and loudest phrase (at least {p['min_lu']})")
        if cov is not None:
            from .genre_popscore import sec_kind
            secs = section_spans(ctx)
            ch = power_db(e, hop, [(a, b) for nm, a, b in secs if sec_kind(ctx, nm).startswith("chorus")])
            ve = power_db(e, hop, [(a, b) for nm, a, b in secs if sec_kind(ctx, nm).startswith("verse")])
            if ch is not None and ve is not None:
                pairs[t] = ch - ve
                if pairs[t] < cov:
                    bad.append(f"{t}: choruses {pairs[t]:+.1f} LU over the verses (at least {cov:+g})")
    if stemless:
        return skip("no lead stem in the render")
    if not spans:
        return skip("fewer than two phrases on every lead track")
    span = min(spans.values())
    fail = bool(bad)
    note = "per lead track: RMS per phrase of its stem's envelope (not K-weighted); the value is the flattest lead's"
    if len(spans) > 1:
        note += " (" + ", ".join(f"{t} {v:.1f}" for t, v in spans.items()) + ")"
    if pairs:
        note += "; chorus minus verse " + ", ".join(f"{t} {v:+.1f}" for t, v in pairs.items())
    prev = None
    if step != "performance":
        for e in reversed((ctx.scorecard or {}).get("entries", [])):
            if e.get("id") == "performance.loudness_span" and e.get("step") == "performance" and \
                    isinstance(e.get("value"), (int, float)):
                prev = e["value"]
                break
        if prev:
            if span < p["keep_share"] * prev:
                fail = True
                bad.append(f"{span:.1f} LU kept of the {prev} the performance recorded (at least "
                           f"{p['keep_share']:g} of it)")
            note += f"; Performance recorded {prev}"
    thr = {"min_lu": p["min_lu"], "keep_share": p["keep_share"] if step != "performance" else None}
    if cov is not None:
        thr["chorus_over_verse_lu"] = cov
    return R(rnd(span, 1), thr, fail=fail, note=note, items=bad or None)


# ====================================================================== the premaster
@check("spectrum.target_dev", needs=("render",))
def target_dev(ctx, step, p):
    """The premaster's third-octave spectrum against the genre's (or strand's) target curve, laid where the master lays
    it (engine/master.py ref_offset: the mean deviation over the 500 Hz-2 kHz third octaves; until 2026-12-11 the
    single 1 kHz band, which read 032's 2-5 kHz window 2 dB high beside a 630-800 Hz bump): the mean deviation per
    clarity region (within region_db), the top end above top_from_hz (no deficit beyond top_deficit_db), and an
    optional genre window window_hz held to window_db (and window_abs_db against the 1 kHz third octave itself). At
    master with master_top: the master report's top-end deviation against top_db."""
    import master as MA
    from .music import release_settings
    gm = (ctx.genre_cfg or {}).get("master") or {}
    target = release_settings(ctx)[1].get("target") or gm.get("target")   # the strand's target where one is named
    if not target:
        return skip("no genre target curve")
    if step == "master" and p.get("master_top"):
        rep = ctx.master_report()
        if not rep:
            return {"fail": True, "note": "no master report of the current render"}
        v = rep.get("top_end_max_abs_dev_db")
        nb = ((rep.get("settings") or {}).get("no_boost_hz")) or None
        if nb and rep.get("top_end"):   # a deficit inside the genre's no-boost window is the room it leaves (G7)
            kept = {k: d for k, d in rep["top_end"].items() if not (nb[0] <= float(k) <= nb[1] and d < 0)}
            v = round(max((abs(d) for d in kept.values()), default=0.0), 1)
            return R(v, p["top_db"], fail=v > p["top_db"], items=[f"{k} Hz {d:+}" for k, d in kept.items()
                     if abs(d) > p["top_db"]], note=f"deficits at {nb[0]:g}-{nb[1]:g} Hz not counted: the master "
                     "does not boost there (genres.json no_boost_hz)")
        return R(v, p["top_db"], fail=v is None or v > p["top_db"], items=[f"{k} Hz {d:+}" for k, d in
                 (rep.get("top_end") or {}).items() if abs(d) > p["top_db"]])
    n = need(ctx)
    if n:
        return n
    x = audio(ctx, "premaster")
    tb = MA.third_octave(x.mean(0).astype(np.float64))
    TH = MA.THIRD
    dev = tb - MA.target_curve(TH, target)
    dev = dev - MA.ref_offset(dev, 2)   # the master's reference, so the mix reads what the master will correct
    import clarity as CL
    want = set(p.get("regions") or [r[0] for r in CL.REGIONS])
    # a genre's wider limit above a frequency (chamber_score mix R2: +-4 dB up to 4 kHz, +-6 dB above, retro 033
    # G4): `high_db` from `high_from_hz` up; a region across that frequency is measured as its two parts
    hf, hdb = p.get("high_from_hz"), p.get("high_db")
    regs = []
    for rn, lo, hi in CL.REGIONS:
        if hf and hdb is not None and lo < hf < hi:
            regs += [(rn, lo, hf, p["region_db"]), (f"{rn}>{hf / 1000:g}k", hf, hi, hdb)]
        else:
            regs.append((rn, lo, hi, hdb if hf and hdb is not None and lo >= hf else p["region_db"]))
    val, bad = {}, []
    for rn, lo, hi, lim in regs:
        if rn.split(">")[0] not in want:
            continue
        sel = (TH >= max(lo, p.get("min_hz", 20))) & (TH < hi)
        if not sel.any():
            continue
        d = float(np.mean(dev[sel]))
        val[rn] = rnd(d, 1)
        if abs(d) > lim:
            bad.append(f"{rn}: {d:+.1f} dB" + (f" (limit {lim:g})" if lim != p["region_db"] else ""))
    top = dev[TH >= p.get("top_from_hz", 5000)]
    # top_deficit_db null: the genre turns the shared top-end deficit clause off (chamber_score mix R2)
    if "regions" not in p and p.get("top_deficit_db") is not None and len(top) and top.min() < -p["top_deficit_db"]:
        bad.append(f"top end: {top.min():+.1f} dB at worst above {p.get('top_from_hz', 5000)} Hz")
    thr = {"region_db": p["region_db"], "top_deficit_db": p.get("top_deficit_db")}
    if hf and hdb is not None:
        thr.update(high_from_hz=hf, high_db=hdb)
    if p.get("window_hz"):
        # a genre's own window with uneven bounds (techno 50-80 Hz at -2..+4 dB against the target; trance also
        # +5..+9 dB against the 1 kHz third octave itself): the mean over the window's third octaves
        wlo, whi = p["window_hz"]
        sel = (TH >= wlo) & (TH <= whi)
        if sel.any():
            d = float(np.mean(dev[sel]))
            val["window"] = rnd(d, 1)
            lo, hi = p.get("window_db") or [-p["region_db"], p["region_db"]]
            thr["window"] = {"hz": [wlo, whi], "db": [lo, hi]}
            if not lo <= d <= hi:
                bad.append(f"{wlo:g}-{whi:g} Hz: {d:+.1f} dB against the target (allowed {lo:+g} to {hi:+g})")
            if p.get("window_abs_db"):
                a = float(np.mean(tb[sel]) - tb[np.argmin(np.abs(TH - 1000))])
                val["window_abs"] = rnd(a, 1)
                alo, ahi = p["window_abs_db"]
                thr["window"]["abs_db"] = [alo, ahi]
                if not alo <= a <= ahi:
                    bad.append(f"{wlo:g}-{whi:g} Hz: {a:+.1f} dB against 1 kHz (allowed {alo:+g} to {ahi:+g})")
    mh = p.get("min_hz", 20)
    return R(val, thr, fail=bool(bad), items=bad, note=f"premaster against {target}, laid at the master's reference "
             "(mean of 500 Hz-2 kHz)"
             + (f"; third octaves under {mh:g} Hz not counted (the genre's min_hz: the target is not reliable there)"
                if mh > 20 else ""))


@check("phone.top_end", needs=("render",))
def phone_top_end(ctx, step, p):
    """The premaster through a phone-speaker model against the genre's target curve (master: the master report's
    phone notes): air excess and 4-16 kHz flatness; fails on any note."""
    import master as MA
    gm = (ctx.genre_cfg or {}).get("master") or {}
    if step == "master":
        rep = ctx.master_report()
        if not rep:
            return {"fail": True, "note": "no master report of the current render"}
        notes = []
        for k in ("in", "out"):
            notes += [f"{k}: {x}" for x in ((rep.get("phone") or {}).get(k) or {}).get("notes") or []]
        out = (rep.get("phone") or {}).get("out") or {}
        return R({"air_excess_db": out.get("air_excess_db"), "flatness": out.get("flatness_4_16k")},
                 "listen --phone notes", fail=bool(notes), items=notes)
    n = need(ctx)
    if n:
        return n
    x = audio(ctx, "premaster")
    from .music import release_settings
    target = release_settings(ctx)[1].get("target") or gm.get("target")   # the strand's target (033 G3)
    r = ctx._once("phone", lambda: MA.phone_check(x.astype(np.float64), target, None))
    return R({"air_excess_db": r.get("air_excess_db"), "flatness": r.get("flatness_4_16k")}, "listen --phone notes",
             fail=bool(r.get("notes")), items=r.get("notes"))


def _corr_low(x, hz):
    from scipy import signal
    sos = signal.butter(4, hz, "low", fs=44100, output="sos")
    lo = signal.sosfilt(sos, x.astype(np.float64), axis=1)
    if np.std(lo[0]) < 1e-9 or np.std(lo[1]) < 1e-9:
        return 1.0
    return float(np.corrcoef(lo[0], lo[1])[0, 1])


@check("mix.low_end_mono", needs=("render",))
def low_end_mono(ctx, step, p):
    """L/R correlation of the premaster low-passed at below_hz; fails under min_corr."""
    n = need(ctx)
    if n:
        return n
    c = _corr_low(audio(ctx, "premaster"), p["below_hz"])
    return R(rnd(c, 3), p["min_corr"], fail=c < p["min_corr"])


@check("mix.mono_fold", needs=("render",))
def mono_fold(ctx, step, p):
    """Integrated loudness of the premaster in stereo minus folded to mono; fails over max_lu."""
    n = need(ctx)
    if n:
        return n
    x = audio(ctx, "premaster")
    m = meter()
    st = lufs(x, m)
    mono = x.mean(0)
    mo = lufs(np.stack([mono, mono]), m)
    if st is None or mo is None:
        return skip("too short")
    d = st - mo
    return R(rnd(d, 2), p["max_lu"], fail=d > p["max_lu"],
             note="the lead-against-rest part needs per-stem stereo audio: not measured")


@check("mix.headroom", needs=("render",))
def headroom(ctx, step, p):
    """The premaster's sample peak (under peak_dbfs) and true peak (at most tp_dbtp), and the unclipped peak of
    every track, bus and return from the render's meta (each under peak_dbfs)."""
    import master as MA
    n = need(ctx)
    if n:
        return n
    x = audio(ctx, "premaster")
    pk = float(20 * np.log10(np.abs(x).max() + 1e-12))
    tp = float(MA.true_peak_db(x.astype(np.float64)))
    bad = []
    if pk >= p["peak_dbfs"]:
        bad.append(f"premaster sample peak {pk:.2f} dBFS")
    if tp > p["tp_dbtp"]:
        bad.append(f"premaster true peak {tp:.2f} dBTP")
    peaks = (ctx.meta() or {}).get("peaks_db")
    val = {"peak_dbfs": rnd(pk, 2), "tp_dbtp": rnd(tp, 2)}
    if peaks:  # the render's unclipped peak of every track, bus and return (studio.StemMeter)
        top = None
        for kind, lab in (("tracks", "track"), ("buses", "bus"), ("returns", "return")):
            for name, v in (peaks.get(kind) or {}).items():
                if v is None:
                    continue
                if top is None or v > top[0]:
                    top = (v, f"{lab} {name}")
                if v >= p["peak_dbfs"]:
                    bad.append(f"{lab} {name}: unclipped peak {v:+.2f} dBFS")
        if top:
            val["loudest"] = f"{top[1]} {top[0]:+.2f} dBFS"
        note = "unclipped peaks of every track, bus and return from the render's meta; the premaster's true peak"
    else:
        note = "this render's meta has no per-signal peaks (rendered before they were kept): the premaster only; " \
               "render again"
    return R(val, {"peak_dbfs": p["peak_dbfs"], "tp_dbtp": p["tp_dbtp"]}, fail=bool(bad), items=bad, note=note)


def width_lu(x):
    m = meter()
    mid, side = (x[0] + x[1]) / 2, (x[0] - x[1]) / 2
    a, b = lufs(np.stack([mid, mid]), m), lufs(np.stack([side, side]), m)
    return None if a is None or b is None else b - a


@check("mix.width", needs=("render",))
def mix_width(ctx, step, p):
    """Side minus mid integrated loudness of the premaster (LU); fails outside range_lu."""
    if p.get("range_lu") is None:
        return skip("needs a genre threshold (checks.json mix.width range_lu)")
    n = need(ctx)
    if n:
        return n
    w = width_lu(audio(ctx, "premaster"))
    lo, hi = p["range_lu"]
    return R(rnd(w, 1), p["range_lu"], fail=w is None or not lo <= w <= hi)


FORM_KEYS = ("name", "bars", "play")


def form_shape(P):
    """The arrangement as Form wrote it: each section's name, bars and play list (Detail's auto, enter and exit
    overlays left out)."""
    return [{k: a.get(k) for k in FORM_KEYS} for a in (P or {}).get("arrangement") or []]


def has_mix(P):
    """True when the project carries anything the mix layer owns: a track's gain, pan, fx, sends, bus and the other
    mix keys (v2/layers.py TRACK), or a `mix` or `buses` block. `genre` names the engine genre and does not count."""
    from v2 import layers as LY
    mk = {k for k, ly in LY.TRACK.items() if ly == "mix"}
    if (P or {}).get("mix") or (P or {}).get("buses"):
        return True
    return any(k in mk for tr in ((P or {}).get("tracks") or {}).values() if isinstance(tr, dict) for k in tr)


def _vnum(v):
    try:
        return int(str(v).lstrip("v"))
    except ValueError:
        return None


def pass_floor(ctx):
    """(pass number, the newest render version of the passes before it) for a reopened track (v2.json `passes`,
    engine/v2/remix.py), or None in the first pass. The floor is the pass's start render and every render the ledger
    named up to the reopen block: a render numbered above it was made in the current pass (G7, 030 pass 2)."""
    ps = (getattr(ctx, "state", None) or {}).get("passes") or []
    if not ps:
        return None
    last = ps[-1]
    vs = [_vnum(last.get("render"))]
    upto = last.get("ledger_block")
    for b in (getattr(ctx, "ledger", None) or {}).get("blocks") or []:
        if upto is None or b.get("n", 0) <= upto:
            r = b.get("render")
            vs.append(_vnum(r.get("version") if isinstance(r, dict) else r))
    vs = [v for v in vs if v is not None]
    return last.get("n"), (max(vs) if vs else 0)


def stale_levels(ctx, ver):
    """The tracks whose sampled instrument was levelled anew (engine/bank_measured) after render `ver` was made: the
    render's meta records the digest of the measured levels it played (bank.levels_digest), and the same instrument has
    another now, so its levels can't be compared. A render made before metas had digests is taken as current."""
    import json
    import bank as BK
    try:
        rows = json.load(open(os.path.join(ctx.renders_dir(), f"{ver}.meta.json"))).get("bank") or []
    except (OSError, ValueError):
        return []
    eng = int((ctx.P or {}).get("engine", 1) or 1)
    return sorted({r["track"] for r in rows if r.get("levels") and r["track"] in ctx.tracks
                   and r["levels"] != BK.levels_digest(r["def"], eng)})


def _reference_render(ctx):
    """The pre-mix render: the latest render of this session made before the mix layer had content (no mix key in
    its project) whose arrangement has the current form (name, bars and play of every section; Detail's overlays
    may differ: a detail re-run that only changes `auto` keeps the reference). Never a render with the mix set, and
    in a reopened track never a render of an earlier pass (pass_floor): the reference is the current pass's own
    layers before its mix, or there is none (G7: 030 pass 2 was compared with pass 1's v018, another cast on another
    engine). Nor one made before a sampled instrument was levelled anew (stale_levels)."""
    import glob
    import json
    cur = ctx.render
    want = form_shape(ctx.P)
    fl = pass_floor(ctx)
    for pj in sorted(glob.glob(os.path.join(ctx.renders_dir(), "v[0-9][0-9][0-9].project.json")), reverse=True):
        try:
            Rj = json.load(open(pj))
        except Exception:
            continue
        ver = os.path.basename(pj).split(".")[0]
        if fl and (_vnum(ver) or 0) <= fl[1]:
            break                       # sorted newest first: every render from here on is an earlier pass's
        if ver == cur["ver"] or has_mix(Rj) or form_shape(Rj) != want or stale_levels(ctx, ver):
            continue
        pm = pj.replace(".project.json", ".premaster.wav")
        wav = pm if os.path.exists(pm) else pj.replace(".project.json", ".wav")
        if os.path.exists(wav):
            return wav
    return None


def mixless_project(ctx):
    """The current layers merged with the mix layer emptied (only its `genre`, which has_mix does not count, and its
    marks stay): what the arrangement sounds like before the mix. None when there are no layers or they do not merge."""
    import copy
    from v2 import layers as LY
    from v2 import workflow as W
    L = ctx.layers
    if not L:
        return None
    L = copy.copy(L)
    L["mix"] = {k: copy.deepcopy(v) for k, v in (L.get("mix") or {}).items() if k in ("genre", "marks")}
    wf = ctx.wf
    try:
        P, _ = LY.merge(L, tempo_layer=W.tempo_layer(wf) if wf else None, bass=wf["bass"] if wf else None)
    except Exception:
        return None
    return P


def mixless_contour(ctx, spans):
    """({section: loudness relative to the track} of a render of mixless_project, render seconds or None on a
    cache hit, the project's digest) or None. The render runs in-process (premaster only, the stem cache read for the
    instrument stages the mixed render already made) and only its contour is kept, per project digest and spans
    (cache.render_memo): renders are deterministic (studio.reset_render_state), so a repeat run reads it back."""
    import copy
    import time
    import studio as ST
    import stemcache as SCH
    from . import cache as CC
    P = mixless_project(ctx)
    if P is None:
        return None
    dg = CC._digest(P)
    took = []

    def run():
        t0 = time.time()
        sc = SCH.StemCache() if SCH.enabled_by_env() else None
        pre, _ = ctx_quiet(lambda: ST.render(copy.deepcopy(P), quiet=True, quick_master=False, cache=sc))
        if sc is not None:
            sc.evict()
        out = _contour(pre, spans)
        took.append(round(time.time() - t0, 1))
        return {"contour": out, "render_sec": took[0]}
    v = CC.render_memo(ctx, "premix_contour", [dg, [list(s) for s in spans]], run)
    return v["contour"], (took[0] if took else None), dg


def _contour(x, spans):
    m = meter()
    tot = lufs(x, m)
    out = {}
    for n, a, b in spans:
        v = lufs(x[:, int(a * 44100):int(b * 44100)], m)
        if v is not None and tot is not None:
            out[n] = v - tot
    return out


@check("mix.section_contour", needs=("render",))
def section_contour(ctx, step, p):
    """Each section's loudness relative to the whole track, on the premaster minus on the pass's pre-mix render
    (else a render of the current layers with the mix layer emptied, cached by its project); fails where the mix
    moved a section more than max_lu."""
    n = need(ctx)
    if n:
        return n
    spans = section_spans(ctx)
    a = _contour(audio(ctx, "premaster"), spans)
    ref = _reference_render(ctx)
    if ref:
        import seams as SM
        b = _contour(SM.load_audio(ref), spans)
        note = f"against {os.path.basename(ref)}"
    else:
        # no pre-mix render in this pass (a reopened pass's renders carry the earlier mix layer; a mix step that
        # never rendered before setting the mix): a render of the current layers with the mix layer emptied
        fl = pass_floor(ctx)
        try:
            got = mixless_contour(ctx, spans)
        except Exception as e:
            return {"fail": True, "value": None, "threshold": p["max_lu"],
                    "note": f"the mix-less reference render failed: {type(e).__name__}: {e}"}
        if got is None:
            return skip("no pre-mix render of the current form, and the current layers with the mix layer "
                        "emptied do not merge")
        b, sec, dg = got
        note = ("against a render of the current layers with the mix layer emptied (project " + dg +
                (f", rendered in {sec} s" if sec is not None else ", read from the check cache") + ")" +
                (f": no pre-mix render in pass {fl[0]} (renders after v{fl[1]:03d})" if fl else
                 ": no pre-mix render of the current form"))
    d = {k: rnd(a[k] - b[k], 2) for k in a if k in b}
    bad = [f"{k}: {v:+.2f} LU" for k, v in d.items() if abs(v) > p["max_lu"]]
    return R(d, p["max_lu"], fail=bool(bad), items=bad, note=note)


@check("form.energy_curve", needs=("render",))
def energy_curve(ctx, step, p):
    """The integrated loudness per section (of the premaster; at the master step of the release master, once it
    exists: the note names the file read) against the energy each section declares
    (form.marks.sections.<s>.energy): Spearman rho at least `rho`, loudest minus quietest at least span_lu (and at
    most span_max_lu where set). With `lift_lu` (pop_rock R2, 031 G11): each chorus over the verse before it by at
    least lift_lu, every short pair named (a chorus or verse by form.marks.sections.<s>.type/kind, else the name's
    leading letters: verse1b is a verse; a prechorus is neither)."""
    fm = ctx.marks("form").get("sections") or {}
    decl = {s: d.get("energy") for s, d in fm.items() if isinstance(d, dict) and isinstance(d.get("energy"),
                                                                                         (int, float))}
    lift = p.get("lift_lu")
    if len(decl) < 3 and lift is None:
        return skip("fewer than three sections declare an energy level (form.marks.sections.<name>.energy)")
    n = need(ctx)
    if n:
        return n
    lv, src = None, None
    if step == "master":
        lv = section_lufs(ctx, "master")
        src = (f"measured on the master ({os.path.basename(ctx.render['wav']).replace('.wav', '.master.wav')})" if lv else
               "measured on the premaster: this render has no master yet")
    lv = lv or section_lufs(ctx, "premaster") or {}
    lifts, short = _chorus_lifts(ctx, fm, lv, lift) if lift is not None else ({}, [])
    if len(decl) < 3:
        if not lifts:
            return skip("fewer than three sections declare an energy level, and no chorus follows a verse")
        return R({"chorus_over_verse": lifts}, {"lift_lu": lift}, fail=bool(short), items=short or None,
                 note="; ".join(filter(None, [
                     "fewer than three sections declare an energy level: the chorus-over-verse pairs only", src])))
    pairs = [(decl[s], lv[s]) for s in decl if lv.get(s) is not None]
    if len(pairs) < 3:
        return skip("too few measured sections")
    from scipy.stats import spearmanr
    rho = float(spearmanr([a for a, _ in pairs], [b for _, b in pairs]).correlation)
    vals = [b for _, b in pairs]
    span = max(vals) - min(vals)
    fail = (not np.isfinite(rho)) or rho < p["rho"] or span < p["span_lu"]
    if p.get("span_max_lu") is not None:
        fail = fail or span > p["span_max_lu"]
    val = {"rho": rnd(rho, 2), "span_lu": rnd(span, 1)}
    thr = {"rho": p["rho"], "span_lu": p["span_lu"], "span_max_lu": p.get("span_max_lu")}
    if lift is not None:
        val["chorus_over_verse"], thr["lift_lu"] = lifts, lift
    return R(val, thr, fail=fail or bool(short), items=short or None, note=src)


def _chorus_lifts(ctx, fm, lv, lift):
    """({"<chorus> over <verse>": LU}, [the pairs under lift]): each chorus against the nearest verse before it."""
    def kind(nm):
        d = fm.get(nm) if isinstance(fm.get(nm), dict) else {}
        k = d.get("type") or d.get("kind")
        if k:
            return str(k).lower()
        m = re.match(r"[a-z]+", str(nm).lower())
        return m.group(0) if m else ""
    out, short, verse = {}, [], None
    for s in ctx.sections():
        nm = s["name"]
        k = kind(nm)
        if k.startswith("verse"):
            verse = nm
        elif k.startswith("chorus") and verse and lv.get(nm) is not None and lv.get(verse) is not None:
            d = lv[nm] - lv[verse]
            out[f"{nm} over {verse}"] = rnd(d, 1)
            if d < lift - 1e-9:
                short.append(f"{nm} is {d:+.1f} LU over {verse} (at least {lift})")
    return out, short


# ====================================================================== before against after (detail)
@check("detail.lead_mask_delta", needs=("render", "listen", "stems", "scorecard"), prefetch=("clarity",))
def lead_mask_delta(ctx, step, p):
    """The lead's masked share per section in the clarity analysis of the render (listen --clarity, cached per
    render), against the last scorecard entry of this check from an earlier step (or its baseline); fails where it
    rose more than max_points percentage points. The first measure becomes the baseline."""
    cl, e = _clar(ctx)
    if e:
        return e
    now = {}
    for sec in cl.get("sections") or []:
        for st in sec.get("stems") or []:
            if is_lead(st, ctx):
                now[sec["section"]] = st["masked"]
    if not now:
        return skip("no lead stem")
    prev = None
    for en in reversed((ctx.scorecard or {}).get("entries", [])):
        if en.get("id") == "detail.lead_mask_delta" and isinstance((en.get("value") or {}).get("masked"), dict) \
                and en.get("step") != "detail":
            prev = en["value"]["masked"]
            break
        if en.get("id") == "detail.lead_mask_delta" and en.get("baseline"):
            prev = en["baseline"]
            break
    if prev is None:
        return R({"masked": now}, p["max_points"], note="no earlier measure to compare with: this one is the baseline")
    d = {k: round((now[k] - prev[k]) * 100, 1) for k in now if k in prev}
    bad = [f"{k}: {v:+.1f} points" for k, v in d.items() if v > p["max_points"]]
    return R({"masked": now, "delta_points": d}, p["max_points"], fail=bool(bad), items=bad)


# ====================================================================== the loop merge (producer workflow)
@check("loop.render_and_balance", needs=("render", "ledger"))
def render_and_balance(ctx, step, p):
    """The loop render's length in bars is one of `bars`, and the unit's last ledger block holds a rough-balance
    entry (mentions balance, level or dB)."""
    bad = []
    rr = ctx.render
    if not rr:
        bad.append(NO_RENDER)
    else:
        from .music import metre_of
        m = metre_of(ctx)
        bars = sum(a.get("bars", 0) for a in (ctx.P or {}).get("arrangement") or []) * 16.0 / m["bar16"]
        if not any(abs(bars - b) < 1e-6 for b in p["bars"]):
            bad.append(f"the loop render is {bars:g} bars{'' if m['plain'] else ' of ' + m['sig']} (want {p['bars']})")
    blk = [b for b in ctx.ledger.get("blocks", []) if b.get("unit") == (ctx.unit or "loop")]
    text = " ".join(str(b) for b in blk[-1:])
    if not blk:
        bad.append("no ledger block for the loop yet")
    elif not any(k in text.lower() for k in ("balance", "level", " db")):
        bad.append("the ledger block has no rough-balance entry (a level per main element)")
    return R(len(bad), 0, fail=bool(bad), items=bad)
