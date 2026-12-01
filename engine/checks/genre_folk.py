"""Checks of the folk genres (docs/genres/{caroling,joc_tiganesc}/*.md "Checks needed"; the folk-trap genres romanian,
ukrainian and latvian use library checks only). Off in base.d/folk.json, switched on by engine/genres/<genre>/checks.json.

Declarations they read (all optional; a check whose declaration is missing says so and skips, or fails where the doc
makes the declaration the rule):
  brief: lead_mode (V2 9), strand (or brief.proposed.strand), metre ("3/4" | "6/8" | "4/4"; caroling)
  palette.marks.satb: {"soprano": track, "alto": track, "tenor": track, "bass": track} (caroling four-part writing)
  palette.marks.held: [track, ...] (a held pedal or a ringing bell: exempt from the phrase lift)
  melody.marks.given: {"source": "<carol id>", ...} (melody.given_intact's declaration; `source` names the carol)
  melody.marks.phrase_ends: {pattern: [step, ...]} the steps where a phrase's final note starts
  melody.marks.irregular: {pattern: reason} (a strain of another length); melody.marks.scale: {pattern: [semitones
      above the tonic]} (else the joc default); melody.marks.chromatic: {pattern: [step, ...]} (marked outsiders)
  harmony.marks.sections[chart].reharmonised: true (caroling: other sevenths allowed)
  form.marks.sections[sec]: verse (true: a statement of the verse form; also any section named verse*), chart,
      fermata (true: the last chord is held), texture ("four parts"), descant (a track: the tune may lie under it),
      dance (false: not a dance section), opening (true), stop (true: a declared stop)
  groove.marks.fills: [{"sec", "bar"}] (bar 1-based inside the section); parts.marks.walks: [{"sec", "bar"}]
  parts.marks.cadence: [pattern, ...] (afterbeat strums allowed long on a downbeat)
  mix.marks.words_heard: {"heard", "total", "render", "model"} (a declared Whisper word count, read only when there
      is no render of the layers: voice.words_heard runs faster-whisper on the render itself)

Metres: one engine bar is 16 sixteenth steps. Joc counts 2/4: one engine bar holds two bars of 2/4 (beats at steps 0
and 4 of each, afterbeats at 2 and 6). A caroling bar of three beats is 12 steps; a 6/8 beat (dotted quarter) is 6.
"""
import json
import math
import os
import re
import statistics
import subprocess
import unicodedata

from .registry import check
from .music import R, skip, na, rnd, metre_of, parse_metre
from .genre import fsec, secs, sec_bars, kind_of

TOL = 0.26  # sixteenths
# chord qualities by interval set (mod 12)
QUAL = {
    "maj": (0, 4, 7), "min": (0, 3, 7), "dim": (0, 3, 6), "aug": (0, 4, 8), "fifth": (0, 7),
    "dom7": (0, 4, 7, 10), "dim7": (0, 3, 6, 9), "sus4": (0, 5, 7), "sus2": (0, 2, 7), "7sus4": (0, 5, 7, 10),
    "maj7": (0, 4, 7, 11), "min7": (0, 3, 7, 10), "m7b5": (0, 3, 6, 10), "6": (0, 4, 7, 9), "m6": (0, 3, 7, 9),
}
QUAL_BY_SET = {v: k for k, v in QUAL.items()}
VIOLIN_OPEN = (55, 62, 69, 76)


# ---------------------------------------------------------------- helpers

def fold(s):
    s = unicodedata.normalize("NFKD", str(s or ""))
    s = "".join(c for c in s if not unicodedata.combining(c)).lower()
    return " ".join(re.sub(r"[^a-z0-9]+", " ", s).split())


def lead_mode(ctx):
    try:
        from v2 import leadmode as LM
        return LM.mode_of(ctx.layers)
    except Exception:
        return ctx.layer("brief").get("lead_mode") or "instrument"


def strand(ctx):
    b = ctx.layer("brief")
    return b.get("strand") or (b.get("proposed") or {}).get("strand")


def metre(ctx, sec=None):
    """The parsed metre of a section or the track (music.metre_of: form, harmony, the locked metre, brief.metre),
    then brief.proposed.metre; 4/4 when none is declared."""
    m = metre_of(ctx, sec=sec)
    if m["plain"] and m["sig"] == "4/4":
        pm = (ctx.layer("brief").get("proposed") or {}).get("metre")
        m = parse_metre(pm) or m if pm else m
    return m


def beat16(ctx, sec=None):
    """The felt beat in sixteenths: the dotted beat of a compound metre (6/8, 9/8, 12/8: 6), else the written unit."""
    m = metre(ctx, sec)
    compound = m["den"] >= 8 and m["n"] % 3 == 0 and m["n"] > 3
    return 3.0 * m["unit16"] if compound else float(m["unit16"])


def carol_bar16(ctx, sec=None):
    return float(metre(ctx, sec)["bar16"])


def vox(tr):
    return tr.get("vox") if tr.get("vox") in ("instrument", "vocal") else "vocal"


def is_singer(tr):
    inst = tr.get("inst") or {}
    return inst.get("type") in ("singer", "choir", "vox2") or tr.get("preset") == "singer"


def voice_id(tr):
    inst = tr.get("inst") or {}
    return tr.get("svs_voice") or tr.get("voice") or inst.get("svs_voice") or inst.get("voice")


def quality(sym):
    """(name or None, root, ivs) of a chord symbol; name None for a quality outside QUAL; raises on a bad symbol."""
    from hand import parse_chord
    r, ivs, _ = parse_chord(sym)
    key = tuple(sorted({int(i) % 12 for i in ivs}))
    return QUAL_BY_SET.get(key), r, ivs


def pitched(ctx, tracks, kind="written"):
    return [n for n in ctx.notes(kind, tracks) if n["midi"] is not None]


def arr_bpm(ctx, a):
    b = a.get("bpm", (ctx.P or {}).get("bpm") or ctx.bpm)
    if isinstance(b, list):
        b = [x for x in b if isinstance(x, (int, float))]
        return (sum(b) / len(b), b[-1]) if b else (ctx.bpm, ctx.bpm)
    return float(b), float(b)


def dance_secs(ctx, p):
    """Sections that are dance rounds: not marked dance false / opening, and at or above the dance tempo floor."""
    lo = p.get("dance_min_bpm", 0)
    arr = {a.get("name"): a for a in (ctx.P or {}).get("arrangement") or []}
    out = []
    for s in secs(ctx):
        if fsec(ctx, s["name"], "dance") is False or fsec(ctx, s["name"], "opening") or \
                fsec(ctx, s["name"], "stop") is True:
            continue
        if arr_bpm(ctx, arr.get(s["name"]) or {})[0] < lo:
            continue
        out.append(s)
    return out


def marked_bars(marks, key="sec"):
    """[{"sec", "bar"}] (bar 1-based inside the section) -> {(sec, bar0-based-in-section)}."""
    out = set()
    for f in marks or []:
        if isinstance(f, dict) and f.get("sec") is not None and f.get("bar") is not None:
            out.add((f[key], int(f["bar"]) - 1))
    return out


def halves(s):
    """(engine bar, half 0|1) of the 2/4 bars of a section."""
    return [(b, h) for b in sec_bars(s) for h in (0, 1)]


def has_on(onsets, pos):
    return any(abs(o - pos) <= TOL for o in onsets)


def onsets_by_bar(ns):
    out = {}
    for n in ns:
        out.setdefault(n["bar"], []).append(n["pos16"] - n["bar"] * 16)
    return out


def occurrences(ctx, pname):
    """Absolute start steps (16ths from the top) of each play of a pattern in the arrangement."""
    P = ctx.P or {}
    pat = (P.get("patterns") or {}).get(pname)
    names = [pname] + [k for k in (P.get("patterns") or {}) if k.startswith(pname + ".")]
    if not pat and len(names) > 1:
        pat = P["patterns"][names[1]]
    if not pat:
        return []
    plen = max(float(pat.get("bars", 1)), 1e-6) * 16
    arr = {a.get("name"): a for a in P.get("arrangement") or []}
    out = []
    for s in secs(ctx):
        if not set(names) & set((arr.get(s["name"]) or {}).get("play") or []):
            continue
        a0, end = (s["bar0"] - 1) * 16.0, (s["bar0"] - 1 + s["bars"]) * 16.0
        x = a0
        while x < end - 1e-6:
            out.append(x)
            x += plen
    return out


def raw_patterns(ctx):
    """[(layer, pattern name, track, part)] of every pattern part in the layers (unmerged)."""
    from v2 import layers as LY
    out = []
    for ly in LY.PATTERN_LAYERS:
        for pn, pat in (ctx.layer(ly).get("patterns") or {}).items():
            for t, part in pat.items():
                if t in LY.PATTERN_META or t.startswith("_"):
                    continue
                out.append((ly, pn, t, part))
    return out


def part_tracks(ctx):
    """Pitched, non-drum tracks other than the lead."""
    lead = set(ctx.lead_tracks())
    return [t for t in ctx.tracks if t not in lead and not ctx.is_drum(t)]


def satb(ctx):
    m = ctx.marks("palette").get("satb") or {}
    return {k: m[k] for k in ("soprano", "alto", "tenor", "bass") if m.get(k) in ctx.tracks}


# ================================================================ palette

@check("palette.no_voice")
def no_voice(ctx, step, p):
    mode = lead_mode(ctx)
    if mode == "voice":
        return na("voice mode: a sung-words voice is allowed")
    bad = [f"{t}: a {((tr.get('inst') or {}).get('type'))} singing words (vox vocal) in {mode} mode"
           for t, tr in ctx.tracks.items() if is_singer(tr) and vox(tr) == "vocal"]
    n = sum(1 for tr in ctx.tracks.values() if is_singer(tr) and vox(tr) == "instrument")
    return R(len(bad), 0, fail=bool(bad), items=bad,
             note=f"{n} wordless voice(s) (vox instrument): allowed, an instrument (owner decision 2026-12-01)" if n
             else None)


@check("palette.voice_for_words")
def voice_for_words(ctx, step, p):
    if lead_mode(ctx) != "voice":
        return na("not voice mode")
    allowed = set(p.get("voices") or [])
    sing = [(t, tr) for t, tr in ctx.tracks.items() if is_singer(tr) and vox(tr) == "vocal"]
    if not sing:
        return skip("no voice sings words yet")
    bad = [f"{t}: {voice_id(tr) or 'the default voice'}" for t, tr in sing if voice_id(tr) not in allowed]
    return R(len(bad), sorted(allowed), fail=bool(bad), items=bad)


# ================================================================ melody

@check("melody.given_source_verified")
def given_source_verified(ctx, step, p):
    g = ctx.marks("melody").get("given") or ctx.layer("brief").get("given")
    if not g:
        return na("no given tune or quoted phrase")
    gs = g if isinstance(g, list) else [g]
    ok = {fold(x) for x in p.get("verified") or []}
    bad = []
    for x in gs:
        src = x.get("source") if isinstance(x, dict) else x
        name = x.get("carol") or x.get("name") if isinstance(x, dict) else None
        cands = [fold(v) for v in (name, src) if v]
        if not any(c in ok or any(o in c for o in ok) for c in cands):
            bad.append(f"{name or src}: not on the verified list")
    return R(len(bad), sorted(p.get("verified") or []), fail=bool(bad), items=bad)


@check("melody.syncopation")
def syncopation(ctx, step, p):
    g = ctx.marks("melody").get("given")
    if g and not (isinstance(g, dict) and g.get("quoted")):
        return na("a given tune: its rhythm is the source's")
    lines = ctx.lead_lines()
    if not lines:
        return skip("no lead line")
    bad, n = [], 0
    for ln in lines:
        b = beat16(ctx, ln.get("name"))
        s0 = 16.0 * (ln.get("bar0", 1) - 1)   # beats count from the section's start (engine bars are 16 steps)
        for x in ln["notes"]:
            n += 1
            pos = x["pos16"] - s0
            off = pos / b - int(pos / b + 1e-6)
            if off * b <= TOL or b - off * b <= TOL:
                continue
            nxt = (int(pos / b + 1e-6) + 1) * b
            if pos + x["dur16"] > nxt + TOL and "s" not in (x.get("art") or []):
                bad.append(f"{ln['name']} step {rnd(x['pos16'], 2)}: held across the beat at {rnd(nxt + s0, 2)}")
    return R(len(bad), p.get("max", 0), fail=len(bad) > p.get("max", 0), items=bad[:20])


@check("melody.strain_bars")
def strain_bars(ctx, step, p):
    irr = ctx.marks("melody").get("irregular") or {}
    lead = set(ctx.lead_tracks())
    pats = {pn: pat for pn, pat in (ctx.layer("melody").get("patterns") or {}).items() if lead & set(pat)}
    if not pats:
        return skip("no strain patterns with a lead track in the melody layer")
    per = p.get("per_engine_bar", 2)
    bad = []
    for pn, pat in pats.items():
        n = float(pat.get("bars", 1)) * per
        if n not in [float(x) for x in p["bars"]] and pn not in irr:
            bad.append(f"{pn}: {rnd(n, 2)} bars of 2/4 (not marked irregular)")
    return R(len(bad), p["bars"], fail=bool(bad), items=bad)


@check("melody.scale_membership")
def scale_membership(ctx, step, p):
    dm = ctx.declared_mode()
    if not dm:
        return skip("no key or melody.marks.mode")
    tonic = dm[0]
    sc = ctx.marks("melody").get("scale") or {}
    chrom = ctx.marks("melody").get("chromatic") or {}
    lead = ctx.lead_tracks()
    tot, ins, bad = 0, 0, []
    for pn, pat in (ctx.layer("melody").get("patterns") or {}).items():
        if not set(lead) & set(pat):
            continue
        rel = sc.get(pn) if isinstance(sc, dict) else None
        pcs = {(tonic + int(x)) % 12 for x in (rel or p["default"])}
        marked = {float(x) for x in chrom.get(pn) or []}
        for n in ctx.pattern_notes(pn, lead):
            if n["midi"] is None:
                continue
            tot += 1
            if n["midi"] % 12 in pcs:
                ins += 1
            elif not any(abs(n["pos16"] - m) <= TOL for m in marked):
                bad.append(f"{pn} step {rnd(n['pos16'], 2)}: {n['midi']} outside the set, not marked chromatic")
    if not tot:
        return skip("no lead notes in the melody layer")
    share = ins / tot
    return R(rnd(share), p["share"], fail=share < p["share"] or bool(bad), items=bad[:20])


# ================================================================ harmony

@check("harmony.vocabulary")
def vocabulary(ctx, step, p):
    charts = ctx.charts()
    if not charts:
        return skip("no charts")
    allowed = set(p["allowed"])
    rehar = set(p.get("reharmonised") or [])
    hs = ctx.marks("harmony").get("sections") or {}
    dm = ctx.declared_mode()
    bad = []
    for name in charts:
        extra = rehar if (hs.get(name) or {}).get("reharmonised") else set()
        prev = None
        for s, ln, sym, i in ctx.chart_tokens(name):
            try:
                q, root, _ = quality(sym)
            except Exception:
                bad.append(f"{name} #{i}: {sym} (unknown symbol)")
                prev = None
                continue
            if q not in allowed | extra:
                bad.append(f"{name} #{i}: {sym} ({q or 'quality outside the list'})")
            if p.get("minor_dominant") and dm and dm[1] in ("minor", "aeolian", "harmonic minor", "declared") \
                    and prev and root == dm[0] and q in ("min", "minor") and prev[1] == (dm[0] + 7) % 12 \
                    and prev[0] == "min":
                bad.append(f"{name} #{i - 1}: {prev[2]} (a minor v before the tonic; the dominant is major)")
            prev = (q, root, sym)
    return R(len(bad), sorted(allowed), fail=bool(bad), items=bad[:20])


# ================================================================ form

@check("form.strophic")
def strophic(ctx, step, p):
    ss = secs(ctx)
    if not ss:
        return skip("no arrangement yet")
    vs = [s for s in ss if fsec(ctx, s["name"], "verse") or fold(s["name"]).startswith("verse")]
    lo, hi = (p.get("count_by_strand") or {}).get(strand(ctx) or "", p["count"])
    charts = ctx.charts()
    tl = ctx.chord_timeline()
    bad = []
    for s in vs:
        ch = fsec(ctx, s["name"], "chart")
        if not (ch in charts or any(c["sec"] == s["name"] and c["chart"] for c in tl)):
            bad.append(f"{s['name']}: references no harmony section form")
    if not lo <= len(vs) <= hi:
        bad.insert(0, f"{len(vs)} verse statements (want {lo}-{hi})")
    return R(len(vs), [lo, hi], fail=bool(bad), items=bad)


@check("form.final_rit")
def final_rit(ctx, step, p):
    arr = (ctx.P or {}).get("arrangement") or []
    if not arr:
        return skip("no arrangement yet")
    vs = [a for a in arr if fsec(ctx, a.get("name"), "verse") or fold(a.get("name")).startswith("verse")] or arr
    verse_bpm = statistics.median(arr_bpm(ctx, a)[0] for a in vs)
    last_bpm = arr_bpm(ctx, arr[-1])[1]
    bad = []
    if not last_bpm < verse_bpm:
        bad.append(f"the last bar at {rnd(last_bpm, 1)} bpm, the verse at {rnd(verse_bpm, 1)}: no ritardando")
    tl = ctx.chord_timeline()
    need = p.get("min_bars", 2) * carol_bar16(ctx, arr[-1].get("name"))
    last = tl[-1] if tl else None
    ferm = fsec(ctx, arr[-1].get("name"), "fermata")
    if last is None:
        bad.append("no last chord found")
    elif last["e"] - last["s"] < need - TOL and not ferm:
        bad.append(f"the last chord {last['sym']} lasts {rnd(last['e'] - last['s'], 1)} steps (want {need} or a fermata)")
    return R({"last_bpm": rnd(last_bpm, 1), "verse_bpm": rnd(verse_bpm, 1)}, {"min_bars": p.get("min_bars", 2)},
             fail=bool(bad), items=bad)


@check("form.tempo_climb")
def tempo_climb(ctx, step, p):
    """The dance rounds climb: no round starts slower than the one before ends, and the last round is the fastest."""
    arr = (ctx.P or {}).get("arrangement") or []
    if not arr:
        return skip("no arrangement yet")
    by = {a.get("name"): a for a in arr}
    base = (ctx.P or {}).get("bpm") or ctx.bpm
    rows = []
    for s in dance_secs(ctx, p):
        b = (by.get(s["name"]) or {}).get("bpm", base)
        b = [x for x in (b if isinstance(b, list) else [b]) if isinstance(x, (int, float))]
        if b:
            rows.append((s["name"], float(b[0]), float(b[-1]), float(max(b))))
    if len(rows) < 2:
        return skip(f"fewer than two dance rounds at or above {p.get('dance_min_bpm', 0)} bpm")
    tol = float(p.get("tol_bpm", 0))
    bad = []
    for (n0, _, l0, _), (n1, f1, _, _) in zip(rows, rows[1:]):
        if f1 < l0 - tol:
            bad.append(f"{n1} starts at {rnd(f1, 1)} bpm, slower than {n0} ends ({rnd(l0, 1)})")
    top = max(r[3] for r in rows)
    if rows[-1][3] < top - tol:
        bad.append(f"the last round {rows[-1][0]} peaks at {rnd(rows[-1][3], 1)} bpm, under {rnd(top, 1)}")
    return R({r[0]: [rnd(r[1], 1), rnd(r[2], 1)] for r in rows}, {"tol_bpm": tol}, fail=bool(bad), items=bad)


# ================================================================ groove

def _low_high(ctx):
    low, high = [], []
    for t, tr in ctx.tracks.items():
        it = ctx.inst_type(t)
        if it == "toba":
            st = (tr.get("inst") or {}).get("stroke", "boom")
            if st in ("boom", "both"):
                low.append(t)
            if st in ("cinel", "rim", "both"):
                high.append(t)
        elif ctx.is_drum(t):
            k = kind_of(ctx, t)
            (low if k in ("kick", "tom") else high).append(t)
    low += [t for t in ctx.bass_tracks() if t not in low]
    high += [t for t in ctx.chord_tracks() if t not in high and t not in ctx.lead_tracks()]
    return low, high


@check("groove.afterbeat")
def afterbeat(ctx, step, p):
    ds = dance_secs(ctx, p)
    if not ds:
        return skip("no dance sections (arrangement)")
    low, high = _low_high(ctx)
    if not low or not high:
        return R(0, p["share"], fail=True, items=[f"no {'low voice' if not low else 'afterbeat voice'} in the band"])
    lo_on = onsets_by_bar(ctx.notes("written", low))
    hi_on = onsets_by_bar(ctx.notes("written", high))
    ok, n, miss = 0, 0, []
    for s in ds:
        for b, h in halves(s):
            n += 1
            o = 8.0 * h
            good = all(has_on(lo_on.get(b, []), o + x) for x in (0, 4)) and \
                all(has_on(hi_on.get(b, []), o + x) for x in (2, 6))
            ok += good
            if not good:
                miss.append(f"{s['name']} bar {(b - s['bar0'] + 1) * 2 + h + 1} of 2/4")
    share = ok / n if n else 0.0
    return R(rnd(share), p["share"], fail=share < p["share"], items=miss[:20])


@check("groove.low_drum_density")
def low_drum_density(ctx, step, p):
    ds = dance_secs(ctx, p)
    if not ds:
        return skip("no dance sections (arrangement)")
    booms = [t for t, tr in ctx.tracks.items() if ctx.inst_type(t) == "toba" and
             (tr.get("inst") or {}).get("stroke", "boom") in ("boom", "both")]
    if not booms:
        return na("no tobă boom track")
    fills = marked_bars(ctx.marks("groove").get("fills"))
    on = onsets_by_bar(ctx.notes("written", booms))
    bad, worst = [], 0
    for s in ds:
        for b, h in halves(s):
            if (s["name"], b - (s["bar0"] - 1)) in fills:
                continue
            k = len({round(x, 2) for x in on.get(b, []) if 8 * h - TOL <= x < 8 * h + 8 - TOL})
            worst = max(worst, k)
            if k > p["max"]:
                bad.append(f"{s['name']} bar {(b - s['bar0'] + 1) * 2 + h + 1} of 2/4: {k} boom strokes")
    return R(worst, p["max"], fail=bool(bad), items=bad[:20])


# ================================================================ parts

@check("parts.satb_texture")
def satb_texture(ctx, step, p):
    ss = [s for s in secs(ctx) if fold(fsec(ctx, s["name"], "texture") or "") == "four parts"]
    if not ss:
        return na("no section marked `texture: four parts`")
    v = satb(ctx)
    order = ["soprano", "alto", "tenor", "bass"]
    if len(v) < 4:
        return R(len(v), 4, fail=True, items=[f"palette.marks.satb names {sorted(v)}: four parts needed"])
    names = {s["name"] for s in ss}
    ns = {k: [n for n in pitched(ctx, [t]) if n["sec"] in names] for k, t in v.items()}
    bad = []
    for k, lst in ns.items():
        lst = sorted(lst, key=lambda n: n["pos16"])
        for a, b in zip(lst, lst[1:]):
            if b["pos16"] < a["pos16"] + a["dur16"] - TOL:
                bad.append(f"{k} ({v[k]}) bar {a['bar'] + 1}: two notes at once (not monophonic)")
                break
        if not lst:
            bad.append(f"{k} ({v[k]}): silent in the four-part sections")

    def at(k, pos):
        for n in ns[k]:
            if n["pos16"] - TOL <= pos < n["pos16"] + n["dur16"] - TOL:
                return n["midi"]
        return None
    for pos in sorted({n["pos16"] for lst in ns.values() for n in lst}):
        m = [at(k, pos) for k in order]
        for i in range(3):
            if m[i] is not None and m[i + 1] is not None:
                if m[i] < m[i + 1]:
                    bad.append(f"step {rnd(pos, 1)}: {order[i]} below {order[i + 1]} (crossing)")
                elif i < 2 and m[i] - m[i + 1] > p["max_gap"]:
                    bad.append(f"step {rnd(pos, 1)}: {order[i]}-{order[i + 1]} {m[i] - m[i + 1]} semitones apart")
    return R(len(bad), {"max_gap": p["max_gap"]}, fail=bool(bad), items=bad[:20])


@check("parts.melody_on_top")
def melody_on_top(ctx, step, p):
    lead = ctx.lead_tracks()
    ln = pitched(ctx, lead)
    if not ln:
        return skip("no lead notes")
    others = [t for t in part_tracks(ctx)
              if not (is_singer(ctx.tracks[t]) and vox(ctx.tracks[t]) == "vocal")]
    on = pitched(ctx, others)
    tot = top = 0.0
    bad = []
    for n in ln:
        desc = fsec(ctx, n["sec"], "descant")
        e = n["pos16"] + n["dur16"]
        over = [o for o in on if o["track"] != desc and o["pos16"] < e - TOL and
                o["pos16"] + o["dur16"] > n["pos16"] + TOL and o["midi"] > n["midi"]]
        tot += n["dur16"]
        if over:
            bad.append(f"{n['sec']} bar {n['bar'] + 1}: {over[0]['track']} {over[0]['midi']} over the tune {n['midi']}")
        else:
            top += n["dur16"]
    share = top / tot if tot else 1.0
    return R(rnd(share), p["share"], fail=share < p["share"], items=bad[:20])


@check("parts.bass_on_beats")
def bass_on_beats(ctx, step, p):
    ds = dance_secs(ctx, p)
    if not ds:
        return skip("no dance sections (arrangement)")
    bt = ctx.bass_tracks()
    if not bt:
        return R(0, p["share"], fail=True, items=["no bass track"])
    ns = pitched(ctx, bt)
    on = onsets_by_bar(ns)
    walks = marked_bars(ctx.marks("parts").get("walks"))
    changes = sorted({c["s"] for c in ctx.chord_timeline()})
    names = {s["name"] for s in ds}
    ok = n = 0
    for s in ds:
        for b, h in halves(s):
            n += 1
            ok += all(has_on(on.get(b, []), 8 * h + x) for x in (0, 4))
    bad = []
    for x in ns:
        if x["sec"] not in names or (x["pos16"] % 4) <= TOL or 4 - (x["pos16"] % 4) <= TOL:
            continue
        s0 = next(s for s in ds if s["name"] == x["sec"])
        if (x["sec"], x["bar"] - (s0["bar0"] - 1)) in walks:
            continue
        nxt = next((c for c in changes if c > x["pos16"] + TOL), None)
        if nxt is not None and nxt - x["pos16"] <= p.get("approach16", 2) + TOL:
            continue
        bad.append(f"{x['sec']} bar {x['bar'] + 1} step {rnd(x['pos16'] % 16, 2)}: off the beat, unmarked")
    share = ok / n if n else 0.0
    return R(rnd(share), p["share"], fail=share < p["share"] or bool(bad), items=bad[:20])


@check("parts.tiitura_constant")
def tiitura_constant(ctx, step, p):
    ds = dance_secs(ctx, p)
    if not ds:
        return skip("no dance sections (arrangement)")
    ab = ctx.tracks_with(["afterbeat"]) or [t for t in ctx.chord_tracks() if t not in ctx.lead_tracks()]
    if not ab:
        return R(None, p["share"], fail=True, items=["no afterbeat track (role afterbeat)"])
    names = {s["name"] for s in ds}
    ns = [n for n in ctx.notes("written", ab) if n["sec"] in names]
    cells = {}
    for n in ns:
        k = (n["track"], n["bar"], int((n["pos16"] % 16) // 8))
        cells.setdefault(k, set()).add(round((n["pos16"] % 8) * 4) / 4)
    cnt = {}
    for s in ds:
        for b, h in halves(s):
            for t in ab:
                c = tuple(sorted(cells.get((t, b, h), ())))
                cnt[c] = cnt.get(c, 0) + 1
    if not cnt:
        return skip("the afterbeat track plays nothing in the dance sections")
    base, nb = max(cnt.items(), key=lambda kv: kv[1])
    share = nb / sum(cnt.values())
    variants = len([c for c in cnt if c != base and c])
    cad = set(ctx.marks("parts").get("cadence") or [])
    occ = [pos for pn in cad for pos in occurrences(ctx, pn)]
    bad = []
    for n in ns:
        if n["dur16"] > p["max_len16"] + 0.05:
            on_down = (n["pos16"] % 8) <= TOL
            if on_down and any(o - TOL <= n["pos16"] for o in occ):
                continue
            bad.append(f"{n['track']} bar {n['bar'] + 1} step {rnd(n['pos16'] % 16, 2)}: {rnd(n['dur16'], 2)} steps long")
    items = ([f"base pattern {list(base)} covers {rnd(share * 100, 0)}% of the 2/4 bars"] if share < p["share"] else []) + \
        ([f"{variants} variants (at most {p['max_variants']})"] if variants > p["max_variants"] else []) + bad[:15]
    return R({"share": rnd(share), "variants": variants}, {"share": p["share"], "max_variants": p["max_variants"],
                                                            "max_len16": p["max_len16"]},
             fail=share < p["share"] or variants > p["max_variants"] or bool(bad), items=items)


# ---------------------------------------------------------------- parallels between voices on separate tracks

def _line(ctx, t, low=False):
    """[(start, end, midi)] of a track's written notes as one voice: the top note of notes that start together (the
    bottom one for the bass)."""
    by = {}
    for n in pitched(ctx, [t]):
        k = round(n["pos16"], 3)
        cur = by.get(k)
        if cur is None or (n["midi"] < cur[2] if low else n["midi"] > cur[2]):
            by[k] = (n["pos16"], n["pos16"] + n["dur16"], n["midi"])
    return sorted(by.values())


def _sounding(line, x):
    for s0, e0, m in reversed(line):
        if s0 <= x + 1e-6:
            return m if e0 > x + 1e-6 else None
    return None


def _parallels(a, b):
    """[(step, "fifths" | "octaves")] where both voices move the same way from a perfect fifth or octave (or unison)
    to the same interval. None when one voice only doubles the other (every shared moment an octave or unison)."""
    xs = sorted({n[0] for n in a} | {n[0] for n in b})
    out, prev, ivs = [], None, set()
    for x in xs:
        pa, pb = _sounding(a, x), _sounding(b, x)
        if pa is None or pb is None:
            prev = None
            continue
        iv = abs(pa - pb) % 12
        ivs.add(iv)
        if prev:
            qa, qb = prev
            da, db_ = pa - qa, pb - qb
            if da and db_ and (da > 0) == (db_ > 0) and iv == abs(qa - qb) % 12 and iv in (0, 7):
                out.append((x, "octaves" if iv == 0 else "fifths"))
        prev = (pa, pb)
    if ivs == {0}:
        return None
    return out


def _voices(ctx):
    """[(name, track)] top to bottom (the melody, the declared soprano, alto, tenor) and the bass track."""
    v = satb(ctx)
    out = [("melody", t) for t in ctx.lead_tracks() if not ctx.is_drum(t)]
    for k in ("soprano", "alto", "tenor"):
        if k in v and v[k] not in [t for _, t in out]:
            out.append((k, v[k]))
    taken = {t for _, t in out}
    bass = v.get("bass") or next((t for t in ctx.tracks if ctx.role(t) == "bass" and t not in taken
                                  and not ctx.is_drum(t)), None)
    return out, bass if bass not in taken else None


@check("parts.voice_parallels")
def voice_parallels(ctx, step, p):
    """Consecutive perfect fifths or octaves between voices on separate tracks: the outer pair (the top voice against
    the bass) fails, an inner pair warns."""
    if not ctx.sections():
        return skip("no arrangement yet")
    ups, bass = _voices(ctx)
    if not ups or not bass:
        return skip("no melody and bass voice (a lead track and palette.marks.satb.bass or a bass-role track)")
    lines = {t: _line(ctx, t) for _, t in ups}
    lines[bass] = _line(ctx, bass, low=True)
    allv = ups + [("bass", bass)]
    pairs = [(allv[0], allv[-1], True)]
    if not p.get("outer_only"):
        pairs += [(x, y, False) for i, x in enumerate(allv) for y in allv[i + 1:] if (x, y) != (allv[0], allv[-1])]
    hard, soft, doubled = [], [], []
    for (na_, ta), (nb, tb), outer in pairs:
        r = _parallels(lines[ta], lines[tb])
        if r is None:
            doubled.append(f"{ta}/{tb}")
            continue
        for x, kind in r:
            (hard if outer else soft).append(f"{na_} {ta} / {nb} {tb}, bar {int(x // 16) + 1} step "
                                             f"{rnd(x % 16, 2)}: parallel {kind}")
    note = f"doublings skipped: {', '.join(doubled)}" if doubled else None
    return R(len(hard) + len(soft), 0, fail=bool(hard or soft), soft=not hard and bool(soft),
             items=(hard + soft)[:20], note=note)


# ================================================================ performance

def _arts(n):
    try:
        import violin as VI
        return VI._parse_art(n.get("art"))
    except Exception:
        return {a: True for a in n.get("art") or []}


@check("performance.vibrato_placement")
def vibrato_placement(ctx, step, p):
    lead = [t for t in ctx.lead_tracks() if ctx.inst_type(t) == "violin"] or ctx.lead_tracks()
    ns = pitched(ctx, lead, "perf")
    if not ns:
        return skip("no lead notes")
    bad = []
    for t in lead:
        tr = ctx.tracks.get(t) or {}
        inst = tr.get("inst") or {}
        d = inst.get("vib_delay", tr.get("vib_delay", p.get("default_delay", 0.12)))
        if float(d) < p["min_delay_s"]:
            bad.append(f"{t}: vib_delay {d} s (vibrato not delayed after the attack)")
    wr = {(n["track"], n["i"]): n for n in pitched(ctx, lead)}
    for n in ns:
        w = wr.get((n["track"], n["i"]))
        if not w or w["dur16"] > p["max_len16"] + 0.05:
            continue
        tr = ctx.tracks.get(n["track"]) or {}
        depth = (tr.get("inst") or {}).get("vibrato", tr.get("vibrato", 0.28))
        a = _arts(n)
        if depth and n["t"] is not None and n["dur16"] * ctx.six > p["engine_min_s"] and \
                not any(k in a for k in ("nv", "h", "pz", "tr", "sp")):
            bad.append(f"{n['track']} {n['sec']} bar {n['bar'] + 1}: a {rnd(w['dur16'], 2)}-step note gets vibrato "
                       f"(mark nv)")
    return R(len(bad), {"max_len16": p["max_len16"], "min_delay_s": p["min_delay_s"]}, fail=bool(bad), items=bad[:20])


def _grace_iv(a, midi):
    g = a.get("g")
    if g is True or g is None:
        return 1
    if isinstance(g, str) and g.startswith("="):
        from hand import note_to_midi
        try:
            return abs(note_to_midi(g[1:]) - midi)
        except Exception:
            return None
    try:
        return abs(float(g))
    except ValueError:
        return None


@check("performance.grace_placement")
def grace_placement(ctx, step, p):
    lead = ctx.lead_tracks()
    ns = sorted(pitched(ctx, lead), key=lambda n: (n["track"], n["pos16"]))
    gr = []
    for j, n in enumerate(ns):
        a = _arts(n)
        if "g" not in a:
            continue
        nxt = ns[j + 1] if j + 1 < len(ns) and ns[j + 1]["track"] == n["track"] else None
        final_long = n["dur16"] >= p.get("long16", 4) and (nxt is None or nxt["pos16"] - (n["pos16"] + n["dur16"]) >= 1 - TOL)
        on_beat = (n["pos16"] % 4) <= TOL or 4 - (n["pos16"] % 4) <= TOL
        gr.append((n, on_beat or final_long, _grace_iv(a, n["midi"])))
    if not gr:
        return na("no grace notes")
    placed = sum(1 for g in gr if g[1]) / len(gr)
    near = sum(1 for g in gr if g[2] is not None and 1 <= g[2] <= 2) / len(gr)
    items = [f"{n['sec']} bar {n['bar'] + 1} step {rnd(n['pos16'] % 16, 2)}: off the beat" for n, ok, _ in gr if not ok]
    items += [f"{n['sec']} bar {n['bar'] + 1}: grace {iv} semitones away" for n, _, iv in gr
              if iv is None or not 1 <= iv <= 2]
    return R({"placed": rnd(placed), "approach": rnd(near)}, {"placed": p["placed"], "approach": p["approach"]},
             fail=placed < p["placed"] or near < p["approach"], items=items[:20])


def playable(lo, hi, p):
    if lo == hi:
        return True
    opens = p.get("open") or VIOLIN_OPEN
    if hi in opens and lo >= opens[0] or lo in opens:
        return True
    s0, s1 = p["span"]
    for i in range(len(opens) - 1):
        a, b = lo - opens[i], hi - opens[i + 1]
        if 0 <= a <= p["max_pos"] and 0 <= b <= p["max_pos"] and s0 <= b - a <= s1:
            return True
    return False


@check("performance.double_stop_playable")
def double_stop_playable(ctx, step, p):
    lead = ctx.lead_tracks()
    bad, n = [], 0
    for x in pitched(ctx, lead):
        a = _arts(x)
        if "d" not in a:
            continue
        n += 1
        try:
            if a["d"] is True:
                other = x["midi"] - 5  # engine/violin.py: a bare `d` is a fourth below
            elif str(a["d"]).startswith("="):
                from hand import note_to_midi
                other = note_to_midi(str(a["d"])[1:])
            else:
                other = x["midi"] + int(float(a["d"]))
        except (ValueError, KeyError):
            bad.append(f"{x['sec']} bar {x['bar'] + 1}: double stop '{a['d']}' unreadable")
            continue
        lo, hi = sorted((x["midi"], other))
        if not playable(lo, hi, p):
            bad.append(f"{x['sec']} bar {x['bar'] + 1}: {lo}+{hi} not on adjacent strings in one position")
    if not n:
        return na("no double stops")
    return R(len(bad), 0, fail=bool(bad), items=bad[:20])


@check("performance.violin_syntax")
def violin_syntax(ctx, step, p):
    lead = set(ctx.lead_tracks()) or {t for t in ctx.tracks if ctx.inst_type(t) == "violin"}
    bad, n = [], 0
    for ly, pn, t, part in raw_patterns(ctx):
        if t not in lead:
            continue
        spec = part.get("notes") if isinstance(part, dict) else part
        if not isinstance(spec, str):
            continue
        for tok in spec.split():
            n += 1
            ps = tok.split(":")
            try:
                if len(ps) < 3:
                    raise ValueError("needs step:note:len")
                float(ps[0])
                ln = ps[2].split("/", 1)[0]
                float(re.sub(r"[~!.]+$", "", ln.replace("~", "")))
                if len(ps) > 3:
                    float(ps[3])
                if len(ps) > 4:
                    raise ValueError("too many fields")
            except ValueError:
                bad.append(f"{ly}.{pn}.{t}: '{tok}' (want step:note:len/art:vel)")
    if not n:
        return skip("no lead note strings")
    return R(len(bad), 0, fail=bool(bad), items=bad[:20])


def _phrase_ends(ctx):
    """[(abs step, pattern)] of the declared phrase-final note starts."""
    pe = ctx.marks("melody").get("phrase_ends") or {}
    out = []
    for pn, steps in pe.items():
        for o in occurrences(ctx, pn):
            out += [(o + float(s), pn) for s in steps]
    return sorted(out)


@check("performance.phrase_lift")
def phrase_lift(ctx, step, p):
    if not ctx.sections():
        return skip("no arrangement yet")
    pe = _phrase_ends(ctx)
    if not pe:
        return skip("no phrase ends declared (melody.marks.phrase_ends {pattern: [step, ...]})")
    lead = ctx.lead_tracks()
    wr = pitched(ctx, lead)
    pf = {(n["track"], n["i"]): n for n in pitched(ctx, lead, "perf")}
    held = set(ctx.marks("palette").get("held") or [])
    parts = [t for t in part_tracks(ctx) if t not in held]
    pparts = pitched(ctx, parts, "perf")
    meta = ctx.meta() if ctx.render else None
    envs, hop = (meta or {}).get("stems_rms") or {}, (meta or {}).get("rms_hop", 0.05)
    hard, soft, dipped = [], [], 0
    for pos, pn in pe:
        w = next((n for n in wr if abs(n["pos16"] - pos) <= TOL), None)
        if not w:
            hard.append(f"{pn} step {rnd(pos, 1)}: no lead note starts at the declared phrase end")
            continue
        n = pf.get((w["track"], w["i"]))
        nxt = pf.get((w["track"], w["i"] + 1))
        if not n or not nxt:
            continue
        end = n["t"] + n["dur16"] * ctx.six
        gap = nxt["t"] - end
        if gap < p["gap_s"] - 1e-3:
            hard.append(f"{n['sec']} bar {n['bar'] + 1}: {int(gap * 1000)} ms before the next phrase")
        for q in pparts:
            qe = q["t"] + q["dur16"] * ctx.six
            if q["t"] < end - p["window_s"] and qe > end + p["window_s"]:
                d = _dip_db(envs.get(q["track"]), hop, end, p["gap_s"])
                if d is not None and d >= p.get("dip_db", 6):
                    dipped += 1
                    continue
                soft.append(f"{q['track']} {q['sec']} bar {q['bar'] + 1}: holds through the lift"
                            + (f" (dips {rnd(d, 1)} dB)" if d is not None else ""))
    note = (f"the parts' level dip read from the render's stem envelopes ({dipped} held notes dip "
            f"{p.get('dip_db', 6)} dB or more)") if envs else \
        "no render of these layers: a held part that dips without a gap is listed (the dip is read from a render)"
    return R(len(hard) + len(soft), {"gap_s": p["gap_s"], "window_s": p["window_s"], "dip_db": p.get("dip_db", 6)},
             fail=bool(hard or soft), soft=not hard and bool(soft), items=(hard + soft)[:20], note=note)


def _dip_db(env, hop, t, gap):
    """How far (dB) a stem's level falls in the lift after time t (the phrase end, seconds) against the 0.3 s before
    it, from the render's RMS envelope (hop seconds per value). None without an envelope there."""
    if not env:
        return None
    i0, i1 = max(0, int((t - 0.3) / hop)), max(0, int(t / hop))
    j0, j1 = int(t / hop), int((t + max(gap, hop)) / hop) + 1
    pre, post = env[i0:i1], env[j0:j1]
    if not pre or not post:
        return None
    before = (sum(x * x for x in pre) / len(pre)) ** 0.5
    if before <= 1e-6:
        return None
    return 20 * math.log10(before / max(min(post), 1e-6))


@check("performance.ensemble_spread")
def ensemble_spread(ctx, step, p):
    v = satb(ctx)
    exempt = set(p.get("exempt_types") or [])
    tracks = list(v.values()) or [t for t in [*ctx.lead_tracks(), *part_tracks(ctx)]
                                  if t not in ctx.chord_tracks() and ctx.inst_type(t) not in exempt]
    tracks = [t for t in tracks if ctx.inst_type(t) not in exempt]
    if len(tracks) < 2:
        return skip("fewer than two parts played by separate players")
    groups = {}
    for x, y, t in ctx.matched(tracks, ref="written"):
        if y.get("midi") is None:
            continue
        groups.setdefault(round(y["t"], 3), {})[t] = x["t"]
    spreads = [(max(g.values()) - min(g.values())) * 1000 for g in groups.values() if len(g) >= 2]
    if not spreads:
        return skip("no shared onsets")
    med, mx = statistics.median(spreads), max(spreads)
    lo, hi = p["median_ms"]
    return R({"median_ms": rnd(med, 1), "max_ms": rnd(mx, 1)}, {"median_ms": p["median_ms"], "max_ms": p["max_ms"]},
             fail=not lo <= med <= hi or mx > p["max_ms"])


@check("performance.voice_word_alignment")
def voice_word_alignment(ctx, step, p):
    if lead_mode(ctx) != "voice":
        return na("not voice mode")
    if not ctx.sections():
        return skip("no arrangement yet")
    sing = {t for t, tr in ctx.tracks.items() if is_singer(tr) and vox(tr) == "vocal"}
    worded = [(pn, t, part) for _, pn, t, part in raw_patterns(ctx)
              if t in sing and isinstance(part, dict) and part.get("lyrics")]
    if not worded:
        return skip("no line with words")
    bad = []
    for t in sorted({w[1] for w in worded}):
        tr = ctx.tracks[t]
        for k, d in (("push_ms", 0), ("humanize_ms", 4)):
            if float(tr.get(k, d) or 0) != 0:
                bad.append(f"{t}: {k} {tr.get(k, d)} (want 0)")
    for pn, t, part in worded:
        steps = [float(x.split(":")[0]) for x in str(part.get("notes") or "").split() if ":" in x]
        if not steps:
            continue
        first = min(steps)
        ns = sorted(pitched(ctx, [t]), key=lambda n: n["pos16"])
        for o in occurrences(ctx, pn.split(".")[0]):
            st = o + first
            prev = [n for n in ns if n["pos16"] < st - TOL]
            if prev:
                rest = st - max(n["pos16"] + n["dur16"] for n in prev)
                if rest < p["rest16"] - TOL:
                    bad.append(f"{t} {pn} at step {rnd(st, 1)}: {rnd(rest, 2)} steps of rest before the words")
    return R(len(bad), {"push_ms": 0, "humanize_ms": 0, "rest16": p["rest16"]}, fail=bool(bad), items=bad[:20])


# ================================================================ mix

@check("mix.dynamics_light")
def dynamics_light(ctx, step, p):
    forbid = set(p.get("forbid") or [])
    bad = []
    P = ctx.P or {}
    places = [(t, tr) for t, tr in ctx.tracks.items()] + \
        [(f"bus:{b}", tr) for b, tr in (P.get("buses") or {}).items()] + [("mix", P.get("mix") or {})]
    for name, tr in places:
        for f in tr.get("fx") or []:
            ty = f.get("type")
            if ty in forbid:
                bad.append(f"{name}: {ty}")
            elif ty == "comp":
                lim = p["bus_max_ratio"] if name.startswith("bus:") or name == "mix" else p["part_max_ratio"]
                if (f.get("ratio") or 1) > lim:
                    bad.append(f"{name}: comp {f.get('ratio')}:1 (at most {lim}:1)")
    if p.get("no_air"):
        bad += [f"{t}: an air layer" for t in ctx.tracks if ctx.role(t) == "air"]
    return R(len(bad), {k: p[k] for k in ("part_max_ratio", "bus_max_ratio", "bus_max_gr_db")}, fail=bool(bad),
             items=bad, note="the bus's gain reduction is measured on a render by mix.bus_gr")


def _sends(tr):
    out = dict((tr.get("sends") or {}))
    if tr.get("send_reverb"):
        out["reverb"] = tr["send_reverb"]
    if tr.get("send_delay"):
        out["delay"] = tr["send_delay"]
    return {k: v for k, v in out.items() if v}


@check("mix.one_space")
def one_space(ctx, step, p):
    bad = []
    used = {}
    for t, tr in ctx.tracks.items():
        for k, v in _sends(tr).items():
            used.setdefault(k, []).append(t)
    for b, tr in ((ctx.P or {}).get("buses") or {}).items():
        for k in _sends(tr):
            used.setdefault(k, []).append(f"bus:{b}")
    if len(used) > p["max_returns"]:
        bad.append(f"{len(used)} returns in use: {sorted(used)}")
    if p.get("no_delay_strands") and strand(ctx) in p["no_delay_strands"]:
        bad += [f"{t}: a delay send (strand {strand(ctx)})" for t, tr in ctx.tracks.items() if tr.get("send_delay")]
    if p.get("every_track"):
        bad += [f"{t}: no send to the space" for t, tr in ctx.tracks.items()
                if not _sends(tr) and not (tr.get("bus") and _sends(((ctx.P or {}).get("buses") or {}).get(tr["bus"]) or {}))]
    sp = None
    v = satb(ctx)
    if p.get("max_spread") is not None and v:
        amts = [sum(_sends(ctx.tracks[t]).values()) for t in v.values()]
        sp = max(amts) - min(amts)
        if sp > p["max_spread"] + 1e-9:
            bad.append(f"the four parts' sends differ by {rnd(sp, 2)} (at most {p['max_spread']})")
    return R(len(used), {"max_returns": p["max_returns"], "max_spread": p.get("max_spread")}, fail=bool(bad),
             items=bad[:20])


@check("mix.low_boost")
def low_boost(ctx, step, p):
    """No EQ boost below `below_hz` on any track, bus or the mix (eq and lowshelf moves, role presets included), and
    no sub layer (role or instrument `sub`)."""
    if strand(ctx) in (p.get("exempt_strands") or []):
        return na(f"strand {strand(ctx)} is exempt")
    P = ctx.P or {}
    below, mx = p.get("below_hz", 200), p.get("max_db", 0)
    places = [(t, tr, True) for t, tr in ctx.tracks.items()] + \
        [(f"bus:{b}", tr or {}, False) for b, tr in (P.get("buses") or {}).items()] + [("mix", P.get("mix") or {}, False)]
    bad = []
    for name, tr, is_track in places:
        fxs = [f for f in tr.get("fx") or [] if isinstance(f, dict)]
        if is_track and tr.get("eq") and tr["eq"] != "none":
            try:
                import mixbus
                fxs += [dict(f, _preset=True) for f in
                        mixbus.role_eq(ctx.engine_genre, tr.get("role") or ctx.role(name), tr["eq"])]
            except Exception:
                pass
        for f in fxs:
            if f.get("type") not in ("eq", "lowshelf"):
                continue
            hz = f.get("hz", 200 if f["type"] == "lowshelf" else None)
            g = f.get("gain_db", 0)
            if isinstance(hz, (int, float)) and isinstance(g, (int, float)) and hz < below and g > mx:
                bad.append(f"{name}: {f['type']} +{g} dB at {hz} Hz" + (" (role preset)" if f.get("_preset") else ""))
        if is_track and (ctx.role(name) == "sub" or ((tr.get("inst") or {}).get("type") == "sub")):
            bad.append(f"{name}: a sub layer")
    return R(len(bad), {"below_hz": below, "max_db": mx}, fail=bool(bad), items=bad[:20])


@check("mix.bus_gr", needs=("render", "stems"))
def bus_gr(ctx, step, p):
    """The gain reduction of each group bus's first compressor, measured on the loudest section: a window render keeps
    the bus's member tracks, sums them with the bus gain, runs the bus fx before the compressor and the compressor
    itself, and reads the 99th percentile of the 10 ms gain-reduction trace."""
    from .audio import need, ctx_quiet
    n = need(ctx)
    if n:
        return n
    import numpy as np
    P = json.load(open(ctx.render["project"]))
    buses = P.get("buses") or {}
    comp = {b: next(i for i, f in enumerate(B.get("fx") or []) if f.get("type") == "comp")
            for b, B in buses.items() if any(f.get("type") == "comp" for f in (B or {}).get("fx") or [])}
    if not comp:
        return na("no compressor on a group bus")
    nested = sorted(b for b in comp if any((B or {}).get("bus") == b for B in buses.values()))
    members = {b: [t for t, tr in (P.get("tracks") or {}).items() if tr.get("bus") == b] for b in comp}

    def f():
        import clarity as CL
        import studio as ST
        meta = ctx.meta()
        lv = CL.section_levels(meta)
        s = max(meta["sections"], key=lambda x: lv[x["name"]])
        t0, t1 = s["start"], s["end"]
        pre = 2 * 4 * 60.0 / P["bpm"]
        off = max(0.0, t0 - pre)
        a0, a1 = int(round((t0 - off) * 44100)), int(round((t1 - off) * 44100))
        want = {t for ts in members.values() for t in ts}
        out = {}

        def hook(name, st):
            if name in want:
                out[name] = np.array(st[:, a0:a1], dtype=np.float32)
        ctx_quiet(lambda: ST.render(P, window=(t0, t1), stem_hook=hook, pre_roll=pre))
        return s["name"], out
    sec, stems = ctx._once("bus_gr_stems", f)
    import pedalboard as pb
    import studio as ST
    val, bad = {}, []
    for b, i in comp.items():
        if b in nested:
            continue
        xs = [stems[t] for t in members[b] if t in stems]
        if not xs:
            continue
        B = buses[b]
        x = (sum(xs) * np.float32(10 ** (B.get("gain_db", 0) / 20))).astype(np.float32)
        fx = B["fx"]
        if i:
            x = ST.apply_fx(x, fx[:i], P["bpm"], owner=b)
        c = fx[i]
        y = pb.Compressor(c.get("threshold_db", -18), c.get("ratio", 4), c.get("attack_ms", 10),
                          c.get("release_ms", 120))(x, 44100)
        fr = 441
        k = min(x.shape[1], y.shape[1]) // fr
        if k == 0:
            continue
        pi = (x[:, :k * fr].mean(0).reshape(k, fr) ** 2).mean(1)
        po = (y[:, :k * fr].mean(0).reshape(k, fr) ** 2).mean(1)
        live = pi > 1e-7                       # frames above -70 dBFS
        if not live.any():
            continue
        gr = 10 * np.log10(pi[live] / np.maximum(po[live], 1e-12))
        v = float(np.percentile(gr, 99))
        val[b] = rnd(v, 1)
        if v > p["max_db"]:
            bad.append(f"bus {b}: {v:.1f} dB of gain reduction (at most {p['max_db']})")
    if not val:
        return skip("no compressed bus with signal in the loudest section" + (f"; nested buses {nested} are not "
                                                                               "measured" if nested else ""))
    note = f"section {sec}" + (f"; nested buses {nested} not measured" if nested else "")
    return R(val, p["max_db"], fail=bool(bad), items=bad, note=note)


# ================================================================ voice

def _norm_words(t):
    t = unicodedata.normalize("NFD", str(t).lower())
    t = "".join(ch for ch in t if unicodedata.category(ch) != "Mn")
    return re.findall(r"[a-z]+", t.replace("-", "").replace("'", " "))  # a hyphen joins syllables (the lyrics' marks)


def _worded_lines(ctx):
    """[(t0, t1, words, track)] of every worded singer line (vox vocal) in the arrangement, in seconds of the render."""
    import singer
    if not ctx.sections():
        return []
    sing = {t for t, tr in ctx.tracks.items() if is_singer(tr) and vox(tr) == "vocal"}
    out = []
    for _, pn, t, part in raw_patterns(ctx):
        if t not in sing or not isinstance(part, dict) or not part.get("lyrics"):
            continue
        words = " ".join(x[0] for x in singer.parse_lyrics(part["lyrics"]) if x != "_" and x[1] == 0)
        steps = [float(x.split(":")[0]) for x in str(part.get("notes") or "").split() if ":" in x]
        if not words or not steps:
            continue
        ns = pitched(ctx, [t], "perf")
        for o in occurrences(ctx, pn.split(".")[0]):
            sel = [n for n in ns if o + min(steps) - TOL <= n["pos16"] <= o + max(steps) + TOL]
            if sel:
                out.append((min(n["t"] for n in sel), max(n["t"] + n["dur16"] * ctx.six for n in sel), words, t))
    return sorted(out)


def _whisper_count(ctx, p):
    """{heard, total, model, lines} from faster-whisper on the render (the master where there is one, else the mix):
    each worded line cut from 0.5 s before to 0.6 s after, the line's words counted when found in order (diacritics
    ignored, hyphenated syllables joined; sessions 012 and 021). Cached in .v2/checks/<ver>/words_heard.<model>.json."""
    r = ctx.render
    model = p.get("model") or "small"
    cache = os.path.join(ctx.sdir, ".v2", "checks", r["ver"], f"words_heard.{model}.json") if ctx.sdir else None
    if cache and os.path.exists(cache):
        return json.load(open(cache))
    lines = _worded_lines(ctx)
    if not lines:
        return None
    if os.environ.get("SPECTRE_CHECKS_NO_WAIT") != "1":
        repo = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
        subprocess.run(["bash", os.path.join(repo, "tools", "remix", "waitfree.sh"), "whisper"], check=False,
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    os.environ.setdefault("HF_HOME", os.path.expanduser("~/.cache/spectre/svs/hf"))
    import numpy as np
    from faster_whisper import WhisperModel
    wav = r["wav"].replace(".wav", ".master.wav")
    wav = wav if os.path.exists(wav) else r["wav"]
    raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", wav, "-ac", "1", "-ar", "16000", "-f", "f32le", "-"],
                         capture_output=True, check=True).stdout
    x = np.frombuffer(raw, dtype=np.float32)
    lang = "en" if model.endswith(".en") else (p.get("language") or next(
        ((ctx.tracks[t].get("inst") or {}).get("lang") for *_, t in lines if (ctx.tracks[t].get("inst") or {}).get("lang")),
        None) or "en")
    m = WhisperModel(model, device="cpu", compute_type="int8", cpu_threads=4)
    heard = total = 0
    rows = []
    for t0, t1, words, _ in lines:
        a, b = max(0, int((t0 - 0.5) * 16000)), int((t1 + 0.6) * 16000)
        segs, _ = m.transcribe(x[a:b], language=lang, beam_size=5, condition_on_previous_text=False, vad_filter=False)
        text = " ".join(sg.text.strip() for sg in segs)
        got, want = _norm_words(text), _norm_words(words)
        k = n = 0
        for w in want:
            if w in got[k:]:
                k = got.index(w, k) + 1
                n += 1
        heard, total = heard + n, total + len(want)
        rows.append({"t": round(t0, 2), "want": words, "got": text, "heard": n, "of": len(want)})
    res = {"heard": heard, "total": total, "model": model, "language": lang, "render": r["ver"], "lines": rows}
    if cache:
        os.makedirs(os.path.dirname(cache), exist_ok=True)
        json.dump(res, open(cache, "w"), indent=1)
    return res


@check("voice.words_heard", needs=("layers", "render"))
def words_heard(ctx, step, p):
    """The share of the worded lines' words that Whisper hears in the render (run here, cached per render); without a
    render, a count written to mix.marks.words_heard is read instead."""
    if lead_mode(ctx) != "voice":
        return na("not voice mode")
    r = ctx.render
    m = None
    if r and p.get("run", True):
        try:
            m = _whisper_count(ctx, p)
        except Exception as e:  # no model download, no ffmpeg: fall back to a declared count
            m = None
            err = f"Whisper did not run ({type(e).__name__}: {str(e)[:120]})"
        else:
            err = None
        if m is None and err is None:
            return skip("no worded singer line (vox vocal, with lyrics) in the layers")
    else:
        err = None
    note = err
    if m is None:
        m = ctx.marks("mix").get("words_heard")
        if not isinstance(m, dict) or not m.get("total"):
            return skip((err + "; " if err else "") + "no render of these layers to transcribe and no declared "
                        "count (mix.marks.words_heard {heard, total, render})")
        if r and m.get("render") and m["render"] != r["ver"]:
            note = (note + "; " if note else "") + f"the declared count is of {m['render']}, the render is {r['ver']}"
    share = float(m.get("heard", 0)) / float(m["total"])
    items = [f"{x['t']} s: {x['heard']}/{x['of']} ({x['want']!r} heard as {x['got']!r})"
             for x in (m.get("lines") or []) if x["heard"] < x["of"]][:12]
    return R(rnd(share), p["share"], fail=share < p["share"], items=items,
             note=note or (f"Whisper {m.get('model')} on {m.get('render')}" if m.get("lines") else None))
