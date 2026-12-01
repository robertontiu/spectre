"""Jazz genre checks: the ids the step configs of docs/genres/jazz_cool, jazz_bigband and jazz_contemporary add
("Checks needed", marked new). Each is off in base.d/jazz.json and switched on by the genre's checks.json.
form.section_share is also named by docs/genres/joc_tiganesc/form.md; it is implemented once here, with a selector.

Declarations they read (all optional unless the rule makes the declaration the rule; a missing one skips or fails
as the doc says):
  palette  palette.marks.function {track: "comp" | "line"} (a track key `function` is not a layer key)
           palette.marks.chordal: "piano" | "guitar" | "vibraphone" | "none" (also the palette layer's or the
               brief ensemble's `chordal`)
           palette.marks.instrument {track: "tenor_sax"|"alto_sax"|"bari_sax"|"trumpet"|"flugelhorn"|"trombone"|
               "french_horn"|"tuba"|"flute"} (otherwise read from the track name, inst type, voice, def and role)
           palette.marks.sections {"sax": ["alto1", "alto2", "tenor1", "tenor2", "bari"], ...} (big band chairs, the
               lead chair first) or {"sax": {"chairs": [...], "lead": "alto1", "spread_ms": 12}}; without it the
               chairs are grouped by instrument family and the lead is the chair named lead/1, else the first
  form     form.marks.sections[sec] (or the arrangement entry): texture (tutti|shout|soli|section|solo|...),
           backgrounds, high_point, energy, recap, reharmonised, modulation, send_off, bass_feel (walk|walking|two|
           two_feel), feel (swing|straight|...), soloist (a track), plus the fields genre.py reads
  melody   melody.marks.head: [pattern, ...] (the head's patterns in order; default every melody pattern)
           melody.marks.pickup: {pattern: 16ths} or a number (the pickup before bar 1, in 16ths)
           melody.marks.form: {pattern: chart} (the section form a theme is written for)
  groove   groove.marks.meter: {key: spec}, key a section, a pattern or a chart name, or "*" for every one;
           spec {"meter": "7/8", "grouping": [2, 2, 3], "cycle": pulses, "layers": [pulses, pulses],
           "realign": pulses, "phrase": {"bars": 8} | {"pulses": 64}, "incomplete": cut pulse, "broken": true,
           "float": true} or a string "7/8 2+2+3". A pulse is the meter's denominator (16/den engine 16ths); the
           engine's bar is always four beats, so positions are counted from the section's start, never per engine bar.
           groove.marks.fills (genre.py)
  parts    parts.marks.counter: [track, ...] or {track: [sections]}
           parts.marks.harmonised: [{"sec": name, "tracks": [...], "crossing": false}] or {sec: [tracks]}
           parts.marks.doubles: {track: source track}
           parts.marks.figures: [{"sec": name, "bar": 1-based bar of the section, "beat": 1-based beat (4.5 = the
               and of 4)}] (ensemble figures for the drums to catch; form kicks count too)
  brief    strand, deviation, ensemble (the brief layer or its `proposed`)
"""
from collections import Counter
from math import gcd

import numpy as np

from .registry import check
from .music import R, skip, na, rnd
from .genre import (fsec, secs, sec_bars, chorus_of, chorus_form, kind_of, drum_tracks, solo_sections,
                    head_sections, kick_positions, swing8, _fills, _comp_tracks)
from . import audio as A
from .ctx import parse_key, MODES


# ---------------------------------------------------------------- helpers

NOTE = {"C": 0, "D": 2, "E": 4, "F": 5, "G": 7, "A": 9, "B": 11}
WINDS = ("flugelhorn", "trumpet", "bari_sax", "alto_sax", "tenor_sax", "trombone", "french_horn", "tuba", "flute")
FAMILY = {"alto_sax": "sax", "tenor_sax": "sax", "bari_sax": "sax", "trumpet": "trumpet", "flugelhorn": "trumpet",
          "trombone": "trombone"}
CHORDAL_TYPES = ("piano", "jazzpiano", "archtop", "cleanguitar", "acguitar", "guitar", "vibraphone", "ep", "organ")


def midi_of(s):
    """'C4' -> 60, 'Bb3' -> 58, 'F#4' -> 66; numbers pass through."""
    if isinstance(s, (int, float)):
        return int(s)
    s = str(s).strip()
    pc = NOTE[s[0].upper()]
    i = 1
    while i < len(s) and s[i] in "#b":
        pc += 1 if s[i] == "#" else -1
        i += 1
    return pc + 12 * (int(s[i:]) + 1)


def brief(ctx):
    b = ctx.layer("brief") or {}
    out = dict(b.get("proposed") or {}) if isinstance(b.get("proposed"), dict) else {}
    out.update({k: v for k, v in b.items() if k != "proposed"})
    return out


def strand(ctx):
    return brief(ctx).get("strand")


def instrument(ctx, t):
    """One of WINDS for a wind track, else None."""
    m = (ctx.marks("palette").get("instrument") or {}).get(t)
    if m:
        return m if m in WINDS else None
    tr = ctx.tracks.get(t) or {}
    inst = tr.get("inst") or {}
    it = ctx.inst_type(t)
    if it == "singer" or ctx.is_drum(t):
        return None
    s = " ".join(str(x) for x in (t, it, inst.get("voice"), inst.get("def"), inst.get("role"), tr.get("role"))
                 if x).lower()
    for key, name in (("flugel", "flugelhorn"), ("trumpet", "trumpet"), ("tpt", "trumpet"), ("bari", "bari_sax"),
                      ("trombone", "trombone"), ("tbn", "trombone"), ("french", "french_horn"),
                      ("frenchhorn", "french_horn"), ("tuba", "tuba"), ("flute", "flute"), ("alto", "alto_sax"),
                      ("tenor", "tenor_sax")):
        if key in s:
            return name
    if it == "sax":
        return "tenor_sax"
    return None


def function(ctx, t):
    tr = ctx.tracks.get(t) or {}
    pl = ((ctx.layer("palette").get("tracks") or {}).get(t) or {})
    return tr.get("function") or pl.get("function") or (ctx.marks("palette").get("function") or {}).get(t)


def sec_list(ctx):
    return secs(ctx) or []


def sounding_at(ns, x):
    return [n for n in ns if n["pos16"] - 1e-6 <= x < n["pos16"] + max(n["dur16"], 0.25) - 1e-6]


def onset_set(ns, k=2):
    return {round(n["pos16"], k) for n in ns}


def near(x, xs, tol):
    return any(abs(x - y) <= tol for y in xs)


def section_texture(ctx, name):
    return fsec(ctx, name, "texture")


def soloist_tracks(ctx, sname):
    s = fsec(ctx, sname, "soloist")
    if s:
        return [s] if isinstance(s, str) else list(s)
    ld = fsec(ctx, sname, "lead")
    if ld == "comp":
        return _comp_tracks(ctx)
    if ld == "bass":
        return ctx.bass_tracks()
    return ctx.lead_tracks()


def figures(ctx):
    """[(pos16, section)] of the marked ensemble figures (parts.marks.figures) and the form's kicks."""
    out = []
    S = {s["name"]: s for s in sec_list(ctx)}
    for f in ctx.marks("parts").get("figures") or []:
        s = S.get(f.get("sec"))
        if not s:
            continue
        out.append(((s["bar0"] - 1 + int(f.get("bar", 1)) - 1) * 16 + (float(f.get("beat", 1)) - 1) * 4, s["name"]))
    return out + kick_positions(ctx)


def chairs(ctx):
    """{section: {"chairs": [tracks], "lead": track, "spread_ms": x or None}} of the horn sections."""
    D = ctx.marks("palette").get("sections") or {}
    out = {}
    for k, v in D.items():
        if isinstance(v, list):
            v = {"chairs": v}
        ch = [t for t in v.get("chairs") or [] if t in ctx.tracks]
        if ch:
            out[k] = {"chairs": ch, "lead": v.get("lead") if v.get("lead") in ch else ch[0],
                      "spread_ms": v.get("spread_ms")}
    if out:
        return out
    fam = {}
    for t in ctx.tracks:
        f = FAMILY.get(instrument(ctx, t) or "")
        if f:
            fam.setdefault(f, []).append(t)
    for f, ch in fam.items():
        lead = next((t for t in ch if "lead" in t.lower()), None) or \
            next((t for t in ch if t.rstrip().endswith("1")), None) or ch[0]
        out[f] = {"chairs": ch, "lead": lead, "spread_ms": None}
    return out


# ---------------------------------------------------------------- meters (jazz_contemporary)

def parse_meter(spec):
    if spec is None:
        return None
    if isinstance(spec, str):
        parts = spec.split()
        spec = {"meter": parts[0]}
        if len(parts) > 1:
            spec["grouping"] = parts[1]
    d = dict(spec)
    m = str(d.get("meter") or "")
    try:
        num, den = (int(x) for x in m.split("/"))
    except Exception:
        num, den = None, None
    g = d.get("grouping")
    if isinstance(g, str):
        try:
            g = [int(x) for x in g.replace(",", "+").split("+") if x.strip()]
        except ValueError:
            g = None
    d.update(num=num, den=den, pulse16=(16.0 / den if den else None), grouping=g)
    lay = [int(x) for x in d.get("layers") or []]
    d["layers"] = lay
    if d.get("cycle"):
        d["cyc"] = int(d["cycle"])
    elif len(lay) >= 2:
        c = lay[0]
        for x in lay[1:]:
            c = c * x // gcd(c, x)
        d["cyc"] = c
    else:
        d["cyc"] = num
    return d


def meter_for(ctx, keys):
    M = ctx.marks("groove").get("meter") or {}
    if isinstance(M, (str,)) or (isinstance(M, dict) and "meter" in M):
        return parse_meter(M)
    for k in list(keys) + ["*"]:
        if k in M:
            return parse_meter(M[k])
    return None


def section_keys(ctx, s):
    arr = next((a for a in (ctx.P or {}).get("arrangement", []) if a.get("name") == s["name"]), {})
    return [s["name"]] + list(arr.get("play") or []) + [x for x in [fsec(ctx, s["name"], "chart")] if x]


def units(ctx):
    """Sections with their meter spec, or (before Form) the groove patterns: [(name, start16, len16, spec, notes)]."""
    out = []
    ss = sec_list(ctx)
    if ss:
        for s in ss:
            out.append((s["name"], (s["bar0"] - 1) * 16.0, s["bars"] * 16.0, meter_for(ctx, section_keys(ctx, s)),
                        None))
        return out
    for pn, pat in (ctx.layer("groove").get("patterns") or {}).items():
        out.append((pn, 0.0, float(pat.get("bars", 1)) * 16, meter_for(ctx, [pn]), ctx.pattern_notes(pn)))
    return out


# ================================================================ form

@check("form.section_share")
def section_share(ctx, step, p):
    """Share of the track (bars, or seconds) in the selected sections; for solos also choruses per solo."""
    ss = sec_list(ctx)
    if not ss:
        return skip("no arrangement")
    sel = p.get("select", "solo")
    if sel == "solo":
        chosen = solo_sections(ctx)
    else:
        f, vals = sel.get("field"), sel.get("values") or [sel.get("value")]
        chosen = [s for s in ss if fsec(ctx, s["name"], f) in vals or (fsec(ctx, s["name"], f) is True and True in vals)]
    if p.get("measure", "bars") == "duration":
        tot = sum(s["end"] - s["start"] for s in ss)
        part = sum(s["end"] - s["start"] for s in chosen)
    else:
        tot = sum(s["bars"] for s in ss)
        part = sum(s["bars"] for s in chosen)
    sh = part / tot if tot else 0.0
    bad = []
    if p.get("max") is not None and sh > p["max"]:
        bad.append(f"{sh:.0%} of the track in {sel if isinstance(sel, str) else sel.get('field')} sections")
    if p.get("min") is not None and sh < p["min"]:
        bad.append(f"{sh:.0%} of the track in the selected sections, under {p['min']:.0%}")
    val = {"share": rnd(sh)}
    if sel == "solo" and p.get("max_choruses") is not None:
        cf = chorus_form(ctx) or {}
        cb = cf.get("bars")
        lim = p["max_choruses"] if cb != 12 else p.get("max_choruses_blues", p["max_choruses"])
        ch = {}
        for s in chosen:
            c = chorus_of(ctx, s["name"]) or {}
            n = c.get("n") or (s["bars"] / cb if cb else None)
            if n is None:
                continue
            ch[s["name"]] = rnd(n, 2)
            if n > lim + 1e-6:
                bad.append(f"{s['name']}: {n:g} choruses (at most {lim})")
        val["choruses"] = ch
    return R(val, {k: p.get(k) for k in ("max", "min", "max_choruses") if p.get(k) is not None}, fail=bool(bad),
             items=bad)


@check("form.high_point")
def high_point(ctx, step, p):
    ss = sec_list(ctx)
    if not ss:
        return skip("no arrangement")
    hp = [s for s in ss if fsec(ctx, s["name"], "high_point")]
    if not hp:
        return R(None, "one section marked high_point", fail=True, items=["no section marked high_point"])
    s = hp[0]
    bad, soft_bad = [], []
    tex = section_texture(ctx, s["name"])
    if tex not in p["textures"]:
        bad.append(f"{s['name']}: texture {tex!r}, not {' or '.join(p['textures'])}")
    en = {x["name"]: fsec(ctx, x["name"], "energy") for x in ss}
    if en.get(s["name"]) is None:
        bad.append(f"{s['name']}: no declared energy")
    elif any(v is not None and v > en[s["name"]] for k, v in en.items() if k != s["name"]):
        bad.append(f"{s['name']}: not the highest declared energy")
    total = ss[-1]["end"] - ss[0]["start"]
    pos = (s["start"] - ss[0]["start"]) / total if total else 0
    if pos < p["start_min"] - 1e-6:
        bad.append(f"{s['name']}: starts at {pos:.0%} of the track (at least {p['start_min']:.0%})")
    body = [x for x in ss if "coda" not in x["name"].lower() and fsec(ctx, x["name"], "texture") != "coda"]
    if body and s["start"] > body[-1]["start"] + 1e-6:
        bad.append(f"{s['name']}: starts after the last section before the coda")
    val = {"section": s["name"], "texture": tex, "start": rnd(pos, 2)}
    note = "loudness part not measured (no render)"
    if ctx.render is not None and ctx.meta():
        L = A.section_lufs(ctx) or {}
        if L.get(s["name"]) is not None:
            val["lufs"] = rnd(L[s["name"]], 1)
            loud = max((k for k in L if L[k] is not None), key=lambda k: L[k])
            if loud != s["name"]:
                soft_bad.append(f"loudest section is {loud} ({L[loud]:.1f} LUFS), not {s['name']}")
            note = None
    fail = bool(bad or soft_bad)
    return R(val, {"textures": p["textures"], "start_min": p["start_min"], "loudest": True}, fail=fail,
             items=bad + soft_bad, soft=fail and not bad, note=note)


@check("form.recap_partial")
def recap_partial(ctx, step, p):
    ss = sec_list(ctx)
    rc = [s for s in ss if "recap" in s["name"].lower() or fsec(ctx, s["name"], "recap")
          or fsec(ctx, s["name"], "statement") == "recap"]
    if not rc:
        return skip("no recap section (name 'recap' or form mark recap)")
    letters = str((chorus_form(ctx) or {}).get("form") or "")
    out, bad, unk = {}, [], []
    for s in rc:
        c = chorus_of(ctx, s["name"]) or {}
        cov = str(c.get("covers") or "")
        if not cov or cov == "none":
            unk.append(s["name"])
            continue
        n = len(cov) * (c.get("n") or 1)
        out[s["name"]] = n
        if n > p["max_sections"] and not (fsec(ctx, s["name"], "reharmonised") or fsec(ctx, s["name"], "modulation")):
            bad.append(f"{s['name']}: covers {n} chorus sections ({cov}) of {len(letters) or '?'}, unmarked")
    if not out:
        return skip(f"recap without a declared chorus coverage: {unk}")
    return R(out, p["max_sections"], fail=bool(bad), items=bad)


# ================================================================ groove

def _swing_secs(ctx):
    out = []
    for s in sec_list(ctx):
        feel = fsec(ctx, s["name"], "feel")
        if feel in ("straight", "even", "latin", "funk", "ballad_rubato", "rubato"):
            continue
        sp = meter_for(ctx, section_keys(ctx, s))
        if sp and sp.get("num") and (sp["num"], sp["den"]) != (4, 4):
            continue
        out.append(s)
    return out


@check("groove.swing_kit_roles")
def swing_kit_roles(ctx, step, p):
    ss = _swing_secs(ctx)
    if not ss:
        return skip("no swing section in 4/4")
    ride, hat = drum_tracks(ctx, {"ride"}), drum_tracks(ctx, {"hat"})
    kick, sn = drum_tracks(ctx, {"kick"}), drum_tracks(ctx, {"snare", "tap"})
    names = {s["name"] for s in ss}
    rn = [n for n in ctx.notes("written", ride) if n["sec"] in names]
    hn = ctx.notes("written", hat)
    ride_bars = sorted({n["bar"] for n in rn})
    hb = {}
    for n in hn:
        hb.setdefault(n["bar"], set()).add(round(n["pos16"] % 16))
    hat_ok = sum(1 for b in ride_bars if {4, 12} <= hb.get(b, set()))
    hat_sh = hat_ok / len(ride_bars) if ride_bars else None
    fig = [x for x, _ in figures(ctx)]
    fills = {(s, b) for s, b in _fills(ctx)}
    S = {s["name"]: s for s in ss}
    kq = [n for n in ctx.notes("written", kick) if n["sec"] in names and abs(n["pos16"] % 4) < 0.1
          and not near(n["pos16"], fig, 2) and (n["sec"], n["bar"] - S[n["sec"]]["bar0"] + 2) not in fills]
    kmax = max((n["vel"] or 0 for n in kq), default=None)
    snn = [n for n in ctx.notes("written", sn) if n["sec"] in names and n["vel"] is not None]
    off = [n["vel"] for n in snn if round(n["pos16"] % 16, 1) not in (4.0, 12.0)]
    comp = float(np.median(off)) if off else p["comp_vel"]
    bars = [b for s in ss for b in sec_bars(s)]
    loud = {}
    for n in snn:
        ph = round(n["pos16"] % 16, 1)
        if ph in (4.0, 12.0) and n["vel"] > comp + p["loud_margin"]:
            loud.setdefault(n["bar"], set()).add(ph)
    bb = sum(1 for b in bars if loud.get(b) == {4.0, 12.0})
    bb_sh = bb / len(bars) if bars else 0.0
    bad = []
    if hat_sh is not None and hat_sh < p["hat_share"]:
        bad.append(f"foot hi-hat on 2 and 4 in {hat_sh:.0%} of ride bars")
    if kmax is not None and kmax > p["kick_max"]:
        bad.append(f"time-keeping bass drum up to velocity {kmax:.2f}")
    if bb_sh > p["backbeat_share"]:
        bad.append(f"loud snare on both 2 and 4 in {bb_sh:.0%} of bars")
    return R({"hat_share": rnd(hat_sh, 2) if hat_sh is not None else None, "kick_max": rnd(kmax, 2),
              "backbeat_share": rnd(bb_sh, 2)},
             {"hat_share": p["hat_share"], "kick_max": p["kick_max"], "backbeat_share": p["backbeat_share"]},
             fail=bool(bad), items=bad, note=None if ride_bars else "no ride bars: the hi-hat part not measured")


@check("groove.accent_density")
def accent_density(ctx, step, p):
    tr = drum_tracks(ctx, {"kick", "snare", "tap"})
    if not tr:
        return na("no kick or snare")
    ss = {s["name"]: s for s in sec_list(ctx)}
    fills = set(_fills(ctx))
    fig = [x for x, _ in figures(ctx)]
    hot = []
    for n in ctx.notes("written", tr):
        if (n["vel"] or 0) < p["vel"] or n.get("art") == "!":
            continue
        s = ss.get(n["sec"])
        if s and (n["sec"], n["bar"] - (s["bar0"] - 1) + 1) in fills:
            continue
        if near(n["pos16"], fig, 4):  # a set-up or the figure itself
            continue
        hot.append(n)
    per = Counter(n["bar"] // 8 for n in hot)
    worst = max(per.values(), default=0)
    bad = [f"bars {k * 8 + 1}-{k * 8 + 8}: {v} accents" for k, v in sorted(per.items()) if v > p["max_per_8"]]
    return R(worst, p["max_per_8"], fail=bool(bad), items=bad)


@check("groove.figures_caught")
def figures_caught(ctx, step, p):
    F = figures(ctx)
    if not F:
        return skip("no marked figures (parts.marks.figures or form kicks)")
    dr = [t for t in ctx.tracks if ctx.is_drum(t) and (kind_of(ctx, t) in ("kick", "snare", "tap")
                                                         or "crash" in (ctx.inst_type(t) + t).lower())]
    on = [n["pos16"] for n in ctx.notes("written", dr)]
    miss = [f"{s} at 16th {x:g}" for x, s in F if not near(x, on, p["tol16"])]
    sh = 1 - len(miss) / len(F)
    return R(rnd(sh), p["share"], fail=sh < p["share"], items=miss)


@check("groove.time_continues")
def time_continues(ctx, step, p):
    tr = drum_tracks(ctx, {"ride", "sweep"})
    if not tr:
        return na("no ride or sweep")
    ss = [s for s in sec_list(ctx) if s in solo_sections(ctx) or
          fsec(ctx, s["name"], "backgrounds") not in (None, "none") or fsec(ctx, s["name"], "texture") == "solo"]
    if not ss:
        return skip("no solo or backgrounds sections")
    ns = ctx.notes("written", tr)
    out, bad = {}, []
    for s in ss:
        a, b = (s["bar0"] - 1) * 16.0, (s["bar0"] - 1 + s["bars"]) * 16.0
        sn = sorted((n for n in ns if a - 1e-6 <= n["pos16"] < b), key=lambda n: n["pos16"])
        cur, gap = a, 0.0
        for n in sn:
            gap = max(gap, n["pos16"] - cur)
            end = n["pos16"] + (n["dur16"] if kind_of(ctx, n["track"]) == "sweep" else 0)
            cur = max(cur, end, n["pos16"])
        gap = max(gap, b - cur - 4)  # the last beat of the section may ring
        out[s["name"]] = rnd(gap / 4, 2)
        if gap / 4 > p["max_gap_beats"] + 1e-6:
            bad.append(f"{s['name']}: the time stops for {gap / 4:g} beats")
    return R(out, p["max_gap_beats"], fail=bool(bad), items=bad)


@check("groove.meter_grouping")
def meter_grouping(ctx, step, p):
    U = units(ctx)
    if not U:
        return skip("no sections and no groove patterns")
    out, bad = {}, []
    for name, a, ln, sp, _ in U:
        if not sp or not sp.get("num"):
            bad.append(f"{name}: no meter declared (groove.marks.meter)")
            continue
        g = sp.get("grouping")
        if not g:
            bad.append(f"{name}: {sp['meter']} without a grouping")
            continue
        sm = sum(g)
        out[name] = f"{sp['meter']} {'+'.join(str(x) for x in g)}"
        if sm != sp["num"] and sm != sp.get("cyc"):
            bad.append(f"{name}: groups sum to {sm} pulses, the bar has {sp['num']}"
                       + (f" and the cycle {sp['cyc']}" if sp.get("cyc") != sp["num"] else ""))
    return R(out, "groups sum to the bar or the cycle", fail=bool(bad), items=bad)


@check("groove.grouping_cued")
def grouping_cued(ctx, step, p):
    low = drum_tracks(ctx, {"kick"}) + ctx.bass_tracks()
    if not low:
        return na("no bass or kick")
    out, bad = {}, []
    for name, a, ln, sp, pn in units(ctx):
        if not sp or not sp.get("grouping") or not sp.get("pulse16") or sp.get("broken") or sp.get("float"):
            continue
        g, ps = sp["grouping"], sp["pulse16"]
        unit = sum(g) * ps
        starts = list(np.cumsum([0] + g[:-1]) * ps)
        ns = pn if pn is not None else ctx.notes("written", low)
        on = sorted(n["pos16"] - a for n in ns if n["track"] in low and a - 1e-6 <= n["pos16"] < a + ln)
        k = int(ln // unit + 1e-6)
        if not k:
            continue
        ok = sum(1 for i in range(k) if all(near(i * unit + x, on, p["tol16"]) for x in starts))
        out[name] = rnd(ok / k, 2)
        if ok / k < p["share"]:
            bad.append(f"{name}: every group start cued in {ok / k:.0%} of {k} bars")
    if not out:
        return skip("no section with a declared grouping (or all broken/float)")
    return R(out, p["share"], fail=bool(bad), items=bad)


@check("groove.cycle_alignment")
def cycle_alignment(ctx, step, p):
    M = ctx.marks("groove").get("meter") or {}
    specs = {k: parse_meter(v) for k, v in M.items()} if isinstance(M, dict) and "meter" not in M else \
        {"*": parse_meter(M)} if M else {}
    out, bad = {}, []
    for k, sp in specs.items():
        if not sp or len(sp["layers"]) < 2:
            continue
        lay = sp["layers"]
        c = lay[0]
        for x in lay[1:]:
            c = c * x // gcd(c, x)
        if sp.get("incomplete") is not None:
            if not isinstance(sp["incomplete"], (int, float)) or isinstance(sp["incomplete"], bool):
                bad.append(f"{k}: incomplete without the pulse where it is cut")
            out[k] = {"lcm": c, "incomplete": sp["incomplete"]}
            continue
        ph = sp.get("phrase") or {}
        longer = max(lay)
        if "bars" in ph:
            lim = min(int(ph["bars"]), p["max_bars"]) * longer
        elif "pulses" in ph:
            lim = min(int(ph["pulses"]), p["max_pulses"])
        else:
            lim = max(p["max_bars"] * longer, p["max_pulses"])
        rl = sp.get("realign")
        out[k] = {"lcm": c, "realign": rl, "limit": lim}
        if rl is None:
            bad.append(f"{k}: layers {lay} without a declared realignment")
        elif int(rl) % c:
            bad.append(f"{k}: realignment at {rl} pulses, the layers meet every {c}")
        elif int(rl) > lim:
            bad.append(f"{k}: realignment at {rl} pulses, past the phrase limit {lim}")
    if not out:
        return skip("no layered cycle declared")
    return R(out, {"max_bars": p["max_bars"], "max_pulses": p["max_pulses"]}, fail=bool(bad), items=bad)


# ================================================================ harmony

@check("harmony.cycle_fit")
def cycle_fit(ctx, step, p):
    ch = ctx.charts() or {}
    if not ch:
        return skip("no section forms (charts)")
    out, bad, assumed = {}, [], []
    for name in ch:
        users = [s["name"] for s in sec_list(ctx) if fsec(ctx, s["name"], "chart") == name]
        sp = meter_for(ctx, [name] + users)
        if not sp or not sp.get("num"):
            sp = parse_meter("4/4")
            assumed.append(name)
        if sp.get("incomplete") is not None:
            out[name] = "incomplete"
            continue
        pulses = ctx.chart_len16(name) / sp["pulse16"]
        cyc = sp.get("cyc") or sp["num"]
        out[name] = {"pulses": rnd(pulses, 2), "cycle": cyc}
        if abs(pulses / cyc - round(pulses / cyc)) > 1e-6:
            bad.append(f"{name}: {pulses:g} pulses is not a multiple of the {cyc}-pulse cycle")
    return R(out, "a whole number of cycles", fail=bool(bad), items=bad,
             note=f"no meter declared for {assumed}: 4/4 assumed" if assumed else None)


@check("harmony.modal_clean")
def modal_clean(ctx, step, p):
    hs = ctx.marks("harmony").get("sections") or {}
    mod = {k: v for k, v in hs.items() if isinstance(v, dict) and v.get("modal")}
    for s in sec_list(ctx):
        c = fsec(ctx, s["name"], "chart")
        if fsec(ctx, s["name"], "modal") and c and c not in mod:
            mod[c] = hs.get(c) or {}
    if not mod:
        return skip("no section form declared modal")
    out, bad = {}, []
    for name, d in mod.items():
        k = parse_key(f"{d.get('key', '')} {d.get('mode', '')}".strip()) if d.get("key") else None
        if not k or k[1] not in MODES:
            bad.append(f"{name}: modal without a key centre and a known mode")
            continue
        fifth = (k[0] + MODES[k[1]][4]) % 12 if len(MODES[k[1]]) >= 7 else None
        if fifth is None:
            continue
        hits = [c["sym"] for c in ctx.chart_timeline(name) if c["root"] is not None and c["root"] % 12 == fifth
                and 4 in c["ivs"] and 10 in c["ivs"]]
        out[name] = len(hits)
        if hits:
            bad.append(f"{name}: dominant seventh on the 5th degree ({', '.join(sorted(set(hits)))})")
    return R(out, 0, fail=bool(bad), items=bad)


# ================================================================ melody

def _melody_patterns(ctx):
    pats = ctx.layer("melody").get("patterns") or {}
    head = ctx.marks("melody").get("head")
    names = [h for h in (head if isinstance(head, list) else [head] if head else []) if h in pats] or list(pats)
    return [(n, pats[n]) for n in names]


def _pickup(ctx, pn):
    pk = ctx.marks("melody").get("pickup")
    if isinstance(pk, dict):
        return float(pk.get(pn) or 0)
    return float(pk or 0)


@check("melody.matches_form")
def matches_form(ctx, step, p):
    P = _melody_patterns(ctx)
    if not P:
        return skip("no melody patterns")
    if p["mode"] == "chorus":
        cf = chorus_form(ctx) or {}
        if not cf.get("bars"):
            return R(None, "the chorus form", fail=True, items=["no chorus form declared (harmony.marks.chorus_form)"])
        ln = sum(float(pat.get("bars", 1)) * 16 - _pickup(ctx, n) for n, pat in P)
        bad = [] if abs(ln - cf["bars"] * 16) < 1e-6 else \
            [f"head {ln / 16:g} bars ({', '.join(n for n, _ in P)}), chorus form {cf['bars']}"
             + ("" if ctx.marks("melody").get("pickup") else "; pickups unmarked")]
        return R(rnd(ln / 16, 2), cf["bars"], fail=bool(bad), items=bad)
    out, bad = {}, []
    forms = ctx.marks("melody").get("form") or {}
    for n, pat in P:
        sp = meter_for(ctx, [forms.get(n), n] if forms.get(n) else [n])
        if not sp or not sp.get("num"):
            bad.append(f"{n}: no meter for its section form")
            continue
        pulses = (float(pat.get("bars", 1)) * 16 - _pickup(ctx, n)) / sp["pulse16"]
        cyc = sp.get("cyc") or sp["num"]
        out[n] = {"pulses": rnd(pulses, 2), "cycle": cyc}
        if abs(pulses / cyc - round(pulses / cyc)) > 1e-6:
            bad.append(f"{n}: {pulses:g} pulses is not a multiple of the {cyc}-pulse cycle")
    return R(out, "a whole number of cycles", fail=bool(bad), items=bad)


def _band(p, inst):
    b = (p.get("bands") or {}).get(inst)
    return (midi_of(b[0]), midi_of(b[1])) if b else None


@check("melody.tessitura")
def tessitura(ctx, step, p):
    scope = p.get("scope", "head")
    groups = {}
    if scope == "winds":
        lead = set(ctx.lead_tracks())
        for t in ctx.tracks:
            if t not in lead and _band(p, instrument(ctx, t) or ""):
                groups[t] = [n for n in ctx.notes("written", [t]) if n["midi"] is not None]
    elif scope == "solos":
        for s in solo_sections(ctx):
            for t in soloist_tracks(ctx, s["name"]):
                if _band(p, instrument(ctx, t) or ""):
                    groups[f"{s['name']}:{t}"] = [n for n in ctx.notes("written", [t])
                                                  if n["sec"] == s["name"] and n["midi"] is not None]
    else:
        hs = {s["name"] for s in head_sections(ctx)}
        for t in ctx.lead_tracks():
            if not _band(p, instrument(ctx, t) or ""):
                continue
            if sec_list(ctx):
                ns = [n for n in ctx.notes("written", [t]) if n["midi"] is not None and (not hs or n["sec"] in hs)]
            else:
                ns = [n for pn, _ in _melody_patterns(ctx) for n in ctx.pattern_notes(pn, [t]) if n["midi"] is not None]
            groups[t] = ns
    groups = {k: v for k, v in groups.items() if v}
    if not groups:
        return skip(f"no wind {'lead' if scope != 'winds' else 'part'} with a band ({scope})")
    out, bad = {}, []
    for k, ns in groups.items():
        lo, hi = _band(p, instrument(ctx, k.split(":")[-1]))
        sh = sum(1 for n in ns if lo <= n["midi"] <= hi) / len(ns)
        out[k] = rnd(sh, 2)
        if sh < p["share"]:
            bad.append(f"{k}: {sh:.0%} of notes in {lo}-{hi}")
    return R(out, p["share"], fail=bool(bad), items=bad)


# ================================================================ palette

@check("palette.cast")
def cast(ctx, step, p):
    T = ctx.tracks
    if not T:
        return skip("no tracks")
    B = brief(ctx)
    dev = B.get("deviation")
    kit = [t for t in T if ctx.is_drum(t)]
    inst = [t for t in T if not ctx.is_drum(t)]
    n = len(inst) + (1 if kit else 0)
    bass = [t for t in inst if t in ctx.bass_tracks()]
    comp = [t for t in inst if function(ctx, t) == "comp"]
    bad, waived = [], []
    lo, hi = p["players"]
    line = []
    if not lo <= n <= hi:
        line.append(f"{n} players ({lo}-{hi})")
    if not bass:
        line.append("no bass")
    if not kit:
        line.append("no drum kit")
    (waived if dev else bad).extend(line)
    if len(comp) > p["max_compers"]:
        bad.append(f"{len(comp)} compers: {comp}")
    val = {"players": n, "compers": len(comp), "bass": len(bass), "kit": bool(kit)}
    if p.get("chordal"):
        ens = B.get("ensemble") if isinstance(B.get("ensemble"), dict) else {}
        ch = ctx.marks("palette").get("chordal") or ctx.layer("palette").get("chordal") or ens.get("chordal")
        val["chordal"] = ch
        if ch not in p["chordal"]:
            bad.append(f"chordal {ch!r} is not one of {p['chordal']}")
        cho = [t for t in inst if ctx.inst_type(t) in CHORDAL_TYPES or ctx.role(t) in ("keys", "guitar")]
        if len(cho) > 1:
            un = [t for t in cho if function(ctx, t) not in ("comp", "line")]
            if [t for t in cho if function(ctx, t) == "comp"] and un:
                bad.append(f"second chordal instrument not declared a line: {un}")
            elif not [t for t in cho if function(ctx, t) == "comp"]:
                bad.append(f"{len(cho)} chordal instruments, none declared the comper: {cho}")
    if p.get("forbid") and strand(ctx) == p.get("forbid_strand", "acoustic"):
        txt = str(B).lower()
        for t in inst:
            it, r = ctx.inst_type(t), ctx.role(t)
            hit = next((x for x in p["forbid"] if x in (it, r)), None)
            if hit and hit not in txt:
                bad.append(f"{t}: {hit} in the {strand(ctx)} strand, not named by the brief")
    return R(val, {k: p[k] for k in ("players", "max_compers") if k in p}, fail=bool(bad), items=bad + waived,
             note=f"line-up waived by the brief's deviation: {waived}" if waived else None)


@check("palette.section_spread")
def section_spread(ctx, step, p):
    C = chairs(ctx)
    if not C:
        return skip("no horn sections")
    out, bad = {}, []
    lo, hi = p["spread_ms"]
    for k, d in C.items():
        sig = {}
        for t in d["chairs"]:
            tr = ctx.tracks.get(t) or {}
            i = tr.get("inst") or {}
            sig[t] = tuple(str(i.get(x)) for x in ("type", "def", "voice", "sample", "cents", "tune_hz", "detune",
                                                   "transpose"))
        dup = [t for t in d["chairs"] if list(sig.values()).count(sig[t]) > 1]
        sp = d.get("spread_ms")
        if sp is None:
            pm = [float((swing8(ctx, t).get("push_ms") or 0)) for t in d["chairs"]]
            sp = max(pm) - min(pm) if len(pm) > 1 else None
        out[k] = {"chairs": len(d["chairs"]), "copies": dup, "spread_ms": rnd(sp, 1) if sp is not None else None}
        if dup:
            bad.append(f"{k}: chairs {dup} share tuning and sample set")
        if sp is None or not lo <= sp <= hi:
            bad.append(f"{k}: timing spread {sp if sp is not None else 'not declared'} (ms; {lo}-{hi})")
    return R(out, p, fail=bool(bad), items=bad)


# ================================================================ parts

@check("parts.bass_style")
def bass_style(ctx, step, p):
    bt = ctx.bass_tracks()
    if not bt:
        return na("no bass")
    ns = [n for n in ctx.notes("written", bt) if n["midi"] is not None]
    out, bad = {}, []
    for s in sec_list(ctx):
        f = fsec(ctx, s["name"], "bass_feel")
        need = {"walk": {0, 4, 8, 12}, "walking": {0, 4, 8, 12}, "two": {0, 8}, "two_feel": {0, 8}}.get(f)
        if not need:
            continue
        on = {}
        for n in ns:
            if n["sec"] == s["name"]:
                on.setdefault(n["bar"], set()).add(round(n["pos16"] % 16, 1))
        bars = list(sec_bars(s))
        ok = sum(1 for b in bars if {float(x) for x in need} <= on.get(b, set()))
        out[s["name"]] = rnd(ok / len(bars), 2)
        if ok / len(bars) < p["share"]:
            bad.append(f"{s['name']} ({f}): the basic rhythm in {ok / len(bars):.0%} of bars")
    if not out:
        return skip("no section declares bass_feel walk or two")
    return R(out, p["share"], fail=bool(bad), items=bad)


def _counter_tracks(ctx):
    c = ctx.marks("parts").get("counter")
    if isinstance(c, dict):
        return {t: set(v or []) for t, v in c.items() if t in ctx.tracks}
    out = {t: set() for t in (c or []) if t in ctx.tracks}
    for t, tr in ctx.tracks.items():
        if tr.get("part") == "counter":
            out.setdefault(t, set())
    return out


@check("parts.counter_independence")
def counter_independence(ctx, step, p):
    C = _counter_tracks(ctx)
    if not C:
        return skip("no part declared counter")
    ln = sorted((n for n in ctx.notes("written", ctx.lead_tracks()) if n["midi"] is not None),
                key=lambda n: n["pos16"])
    if not ln:
        return na("no lead")
    out, bad = {}, []
    for t, only in C.items():
        cn = sorted((n for n in ctx.notes("written", [t]) if n["midi"] is not None and (not only or n["sec"] in only)),
                    key=lambda n: n["pos16"])
        if not cn:
            continue
        lp = {round(n["pos16"], 2): n for n in ln}
        co = [n for n in cn if round(n["pos16"], 2) in lp]
        sh = len(co) / len(cn)
        good = tot = 0
        prev_c = {round(n["pos16"], 2): cn[i - 1] for i, n in enumerate(cn) if i}
        prev_l = {round(n["pos16"], 2): ln[i - 1] for i, n in enumerate(ln) if i}
        for n in co:
            k = round(n["pos16"], 2)
            if k not in prev_c or k not in prev_l:
                continue
            dc, dl = n["midi"] - prev_c[k]["midi"], lp[k]["midi"] - prev_l[k]["midi"]
            if dc == 0 and dl == 0:
                continue
            tot += 1
            if dc == 0 or dl == 0 or (dc > 0) != (dl > 0):
                good += 1
        mo = good / tot if tot else None
        out[t] = {"coincide": rnd(sh, 2), "contrary_oblique": rnd(mo, 2) if mo is not None else None}
        if sh > p["max_coincide"]:
            bad.append(f"{t}: {sh:.0%} of onsets with the lead")
        if mo is not None and mo < p["min_contrary"]:
            bad.append(f"{t}: contrary or oblique in {mo:.0%} of joint moves")
    if not out:
        return skip("counter parts have no notes")
    return R(out, {"max_coincide": p["max_coincide"], "min_contrary": p["min_contrary"]}, fail=bool(bad), items=bad)


def _harmonised(ctx):
    h = ctx.marks("parts").get("harmonised") or []
    if isinstance(h, dict):
        h = [{"sec": k, "tracks": v} for k, v in h.items()]
    return [x for x in h if isinstance(x, dict) and x.get("tracks")]


@check("parts.block_voicing")
def block_voicing(ctx, step, p):
    H = _harmonised(ctx)
    if not H:
        return skip("no passage declared harmonised")
    lead = ctx.lead_tracks()
    out, bad = {}, []
    for h in H:
        sec = h.get("sec")
        mel = h.get("melody")
        mt = [mel] if mel else lead
        vt = [t for t in h["tracks"] if t not in mt]
        ln = [n for n in ctx.notes("written", mt) if n["midi"] is not None and (sec is None or n["sec"] == sec)]
        vn = [n for n in ctx.notes("written", vt) if n["midi"] is not None and (sec is None or n["sec"] == sec)]
        if not ln or not vn:
            continue
        lo = onset_set(ln)
        sh = sum(1 for n in vn if round(n["pos16"], 2) in lo) / len(vn)
        above, gap = 0, 0
        for n in ln:
            ch = sorted({x["midi"] for x in sounding_at(vn, n["pos16"])} | {n["midi"]})
            if ch[-1] > n["midi"]:
                above += 1
            if len(ch) > 1:
                gap = max(gap, max(b - a for a, b in zip(ch, ch[1:])))
        key = sec or "all"
        out[key] = {"together": rnd(sh, 2), "melody_not_top": above, "max_gap": gap}
        if sh < p["together"]:
            bad.append(f"{key}: {sh:.0%} of voice onsets with the melody")
        if above and not h.get("crossing"):
            bad.append(f"{key}: a voice above the melody at {above} onsets")
        if gap > p["max_gap"]:
            bad.append(f"{key}: adjacent voices {gap} semitones apart")
    if not out:
        return skip("harmonised passages have no notes")
    return R(out, {k: p[k] for k in ("together", "max_gap")}, fail=bool(bad), items=bad)


def _concerted(ctx, p):
    return [s for s in sec_list(ctx) if section_texture(ctx, s["name"]) in p["textures"]]


@check("parts.concerted")
def concerted(ctx, step, p):
    C, ss = chairs(ctx), _concerted(ctx, p)
    if not C:
        return skip("no horn sections")
    if not ss:
        return skip(f"no section with texture {p['textures']}")
    names = {s["name"] for s in ss}
    out, bad = {}, []
    for k, d in C.items():
        ld = onset_set([n for n in ctx.notes("written", [d["lead"]]) if n["sec"] in names and n["midi"] is not None])
        low = [n for n in ctx.notes("written", [t for t in d["chairs"] if t != d["lead"]])
               if n["sec"] in names and n["midi"] is not None]
        if not low or not ld:
            continue
        sh = sum(1 for n in low if round(n["pos16"], 2) in ld) / len(low)
        out[k] = rnd(sh, 2)
        if sh < p["share"]:
            bad.append(f"{k}: {sh:.0%} of lower-chair onsets with the lead chair")
    if not out:
        return skip("no section plays in the concerted sections")
    return R(out, p["share"], fail=bool(bad), items=bad)


@check("parts.lead_on_top")
def lead_on_top(ctx, step, p):
    C, ss = chairs(ctx), _concerted(ctx, p)
    if not C or not ss:
        return skip("no horn sections or no concerted section")
    names = {s["name"] for s in ss}
    bad = []
    for k, d in C.items():
        ld = [n for n in ctx.notes("written", [d["lead"]]) if n["sec"] in names and n["midi"] is not None]
        for n in ctx.notes("written", [t for t in d["chairs"] if t != d["lead"]]):
            if n["sec"] not in names or n["midi"] is None:
                continue
            s = sounding_at(ld, n["pos16"])
            if s and n["midi"] > max(x["midi"] for x in s):
                bad.append(f"{k}: {n['track']} above the lead at {n['sec']} bar {n['bar'] + 1}")
    tp = C.get("trumpet")
    horns = [t for d in C.values() for t in d["chairs"]]
    if tp:
        hn = [n for n in ctx.notes("written", horns) if n["midi"] is not None]
        for s in ss:
            if section_texture(ctx, s["name"]) not in p.get("tutti", ["tutti", "shout"]):
                continue
            for n in [x for x in hn if x["sec"] == s["name"] and x["track"] == tp["lead"]]:
                top = max(x["midi"] for x in sounding_at(hn, n["pos16"]))
                if top > n["midi"]:
                    bad.append(f"{s['name']} bar {n['bar'] + 1}: the lead trumpet is not the top of the tutti")
    return R(len(bad), 0, fail=bool(bad), items=bad)


@check("parts.horn_rest")
def horn_rest(ctx, step, p):
    C = chairs(ctx)
    if not C:
        return skip("no horn sections")
    ss = sec_list(ctx)
    total = sum(s["bars"] for s in ss) if ss else None
    out, bad = {}, []
    for d in C.values():
        for t in d["chairs"]:
            ns = sorted((n for n in ctx.notes("written", [t]) if n["midi"] is not None), key=lambda n: n["pos16"])
            if not ns:
                out[t] = {"longest_bars": 0, "tacet_bars": total}
                continue
            longest, start, end = 0.0, ns[0]["pos16"], ns[0]["pos16"] + ns[0]["dur16"]
            for n in ns[1:]:
                if n["pos16"] - end >= p["rest_beats"] * 4 - 1e-6:
                    longest = max(longest, end - start)
                    start = n["pos16"]
                end = max(end, n["pos16"] + n["dur16"])
            longest = max(longest, end - start) / 16
            playing = {b for n in ns for b in range(int(n["pos16"] // 16), int((n["pos16"] + n["dur16"] - 1e-6) // 16) + 1)}
            tacet = (total - len(playing)) if total else None
            out[t] = {"longest_bars": rnd(longest, 1), "tacet_bars": tacet}
            if longest > p["max_bars"]:
                bad.append(f"{t}: {longest:g} bars without a {p['rest_beats']}-beat rest")
            if tacet is not None and tacet < p["min_tacet"]:
                bad.append(f"{t}: tacet for {tacet} bars")
    return R(out, {k: p[k] for k in ("max_bars", "min_tacet")}, fail=bool(bad), items=bad)


@check("parts.background_density")
def background_density(ctx, step, p):
    C = chairs(ctx)
    ss = solo_sections(ctx)
    if not C or not ss:
        return skip("no horn sections or no solo sections")
    out, bad = {}, []
    for s in ss:
        solo = set(soloist_tracks(ctx, s["name"]))
        horns = [t for d in C.values() for t in d["chairs"] if t not in solo]
        ns = [n for n in ctx.notes("written", horns) if n["sec"] == s["name"] and n["midi"] is not None]
        if not ns:
            out[s["name"]] = {"share": 0.0}
            continue
        a = (s["bar0"] - 1) * 16
        grid = np.zeros(s["bars"] * 16, bool)
        for n in ns:
            i, j = int(n["pos16"] - a), int(np.ceil(n["pos16"] + n["dur16"] - a))
            grid[max(i, 0):max(min(j, len(grid)), 0)] = True
        sh = float(grid.mean())
        ml = float(np.mean([n["dur16"] for n in ns]))
        first = (min(n["pos16"] for n in ns) - a) / 16
        out[s["name"]] = {"share": rnd(sh, 2), "mean_len16": rnd(ml, 1), "first_bar": int(first) + 1}
        if sh > p["max_share"]:
            bad.append(f"{s['name']}: horns sound {sh:.0%} of the solo")
        if ml < p["min_len16"]:
            bad.append(f"{s['name']}: mean background note {ml:.1f} 16ths")
        if first < p["free_bars"] and not fsec(ctx, s["name"], "send_off"):
            bad.append(f"{s['name']}: backgrounds start in bar {int(first) + 1}")
    return R(out, {k: p[k] for k in ("max_share", "min_len16", "free_bars")}, fail=bool(bad), items=bad)


def _doubles(ctx):
    d = dict(ctx.marks("parts").get("doubles") or {})
    for t, tr in ctx.tracks.items():
        if tr.get("doubles"):
            d.setdefault(t, tr["doubles"])
    return {t: s for t, s in d.items() if t in ctx.tracks}


@check("parts.doubling_exact")
def doubling_exact(ctx, step, p):
    D = _doubles(ctx)
    if not D:
        return skip("no part declared a doubling (doubles)")
    out, bad = {}, []
    for t, src in D.items():
        sn = [n for n in ctx.notes("written", [src] if src in ctx.tracks else ctx.lead_tracks())
              if n["midi"] is not None]
        tn = [n for n in ctx.notes("written", [t]) if n["midi"] is not None]
        if not tn:
            continue
        ok = sum(1 for n in tn if any(abs(n["pos16"] - x["pos16"]) <= p["tol16"] and n["midi"] % 12 == x["midi"] % 12
                                      for x in sn))
        sh = ok / len(tn)
        out[t] = rnd(sh, 3)
        if sh < p["share"]:
            bad.append(f"{t}: {sh:.0%} of notes with {src}")
    if not out:
        return skip("doubling parts have no notes")
    return R(out, p["share"], fail=bool(bad), items=bad)


@check("parts.low_register_clear")
def low_register_clear(ctx, step, p):
    bt = ctx.bass_tracks()
    if not bt:
        return na("no bass")
    bn = [n for n in ctx.notes("written", bt) if n["midi"] is not None]
    ex = set(bt) | set(_doubles(ctx)) | {t for t in ctx.tracks if ctx.is_drum(t)}
    lim = p["below"] if isinstance(p["below"], int) else midi_of(p["below"])
    bad = []
    for n in ctx.notes("written", [t for t in ctx.tracks if t not in ex]):
        if n["midi"] is None or n["midi"] >= lim:
            continue
        a, b = n["pos16"], n["pos16"] + max(n["dur16"], 0.25)
        if any(x["pos16"] < b - 1e-6 and a < x["pos16"] + max(x["dur16"], 0.25) - 1e-6 for x in bn):
            bad.append(f"{n['track']}: midi {n['midi']} under the bass at {n['sec']} bar {n['bar'] + 1}")
    return R(len(bad), 0, fail=bool(bad), items=bad,
             note="notes under the line that fall in the bass's rests pass (the pedal and answer case)")


# ================================================================ performance

STRAIGHT = ("straight", "even", "latin", "funk")


@check("performance.swing_recipe")
def swing_recipe(ctx, step, p):
    lead = ctx.lead_tracks()
    if not lead:
        return na("no lead")
    rides = drum_tracks(ctx, {"ride", "sweep"})
    rs = next((swing8(ctx, t).get("swing8") for t in rides if swing8(ctx, t).get("swing8") is not None), None)
    beat = 60000.0 / (ctx.bpm or 120)
    out, bad = {}, []
    ss = sec_list(ctx)
    for t in lead:
        d = swing8(ctx, t)
        ls, pm = d.get("swing8"), float(d.get("push_ms") or 0)
        mine = {n["sec"] for n in ctx.notes("written", [t])}
        straight = bool(ss) and bool(mine) and all(fsec(ctx, s, "feel") in STRAIGHT for s in mine)
        if straight or (not rides and p.get("straight_max") is not None):
            v = ls if ls is not None else 0.5
            out[t] = {"swing8": v, "straight": True}
            if p.get("straight_max") is not None and v > p["straight_max"]:
                bad.append(f"{t}: swing8 {v} in straight sections (at most {p['straight_max']})")
            continue
        if rs is None:
            out[t] = {"swing8": ls, "note": "no ride swing8"}
            continue
        if ls is None:
            bad.append(f"{t}: no swing8 declared")
            continue
        want = rs - pm / beat
        out[t] = {"swing8": ls, "ride": rs, "push_ms": pm, "expected": rnd(want, 3)}
        if abs(ls - want) > p["tol"] + 1e-9:
            bad.append(f"{t}: swing8 {ls}, the recipe gives {want:.3f}")
        if ls > rs:
            bad.append(f"{t}: swing8 {ls} above the ride's {rs}")
    if not out:
        return skip("no lead swing declared")
    return R(out, {k: p.get(k) for k in ("tol", "straight_max")}, fail=bool(bad), items=bad)


@check("performance.solo_density")
def solo_density(ctx, step, p):
    ss = solo_sections(ctx)
    if not ss:
        return skip("no solo sections")
    cb = (chorus_form(ctx) or {}).get("bars")
    out, bad = {}, []
    lo, hi = p["solo_range"]
    for s in ss:
        ns = [n for n in ctx.notes("written", soloist_tracks(ctx, s["name"])) if n["sec"] == s["name"]
              and n["midi"] is not None]
        dur = s["end"] - s["start"]
        if not ns or dur <= 0:
            continue
        d = len(ns) / dur
        row = {"solo": rnd(d, 2)}
        if not lo <= d <= hi:
            bad.append(f"{s['name']}: {d:.1f} notes/s over the solo ({lo}-{hi})")
        if cb and p.get("chorus_max") is not None and s["bars"] > cb:
            sec_per_bar = dur / s["bars"]
            per = []
            for k in range(int(np.ceil(s["bars"] / cb))):
                b0 = s["bar0"] - 1 + k * cb
                nb = min(cb, s["bars"] - k * cb)
                c = sum(1 for n in ns if b0 <= n["bar"] < b0 + nb) / (nb * sec_per_bar)
                per.append(rnd(c, 2))
                if c > p["chorus_max"]:
                    bad.append(f"{s['name']} chorus {k + 1}: {c:.1f} notes/s")
            row["choruses"] = per
        elif p.get("chorus_max") is not None and d > p["chorus_max"]:
            bad.append(f"{s['name']}: {d:.1f} notes/s in its chorus")
        out[s["name"]] = row
    if not out:
        return skip("solo sections have no soloist notes")
    return R(out, {"solo_range": p["solo_range"], "chorus_max": p.get("chorus_max")}, fail=bool(bad), items=bad)


def _matched_written(ctx, tracks):
    """[(perf event, written event, track)] for these tracks, with the written 16th position added."""
    s = ctx.schedule("written")
    if not s:
        return []
    return [(a, b, t, b["t"] / s["six"]) for a, b, t in ctx.matched(tracks, ref="written")]


@check("performance.section_together")
def section_together(ctx, step, p):
    C, ss = chairs(ctx), _concerted(ctx, p)
    if not C or not ss:
        return skip("no horn sections or no concerted section")
    rng = [((s["bar0"] - 1) * 16, (s["bar0"] - 1 + s["bars"]) * 16) for s in ss]
    lo, hi = p["spread_ms"]
    out, bad = {}, []
    for k, d in C.items():
        M = [m for m in _matched_written(ctx, d["chairs"]) if m[1].get("midi") is not None
             and any(a <= m[3] < b for a, b in rng)]
        by = {}
        for pe, we, t, pos in M:
            by.setdefault(round(pos, 2), {})[t] = (pe, we)
        spreads, long_bad = [], 0
        for pos, g in by.items():
            if len(g) < 2:
                continue
            ts = [pe["t"] for pe, _ in g.values()]
            spreads.append((max(ts) - min(ts)) * 1000)
            if d["lead"] in g:
                L = g[d["lead"]][0].get("dur") or 0
                for t, (pe, _) in g.items():
                    if t != d["lead"] and L > 0 and abs((pe.get("dur") or 0) - L) / L > p["len_tol"]:
                        long_bad += 1
        if not spreads:
            continue
        sp = np.array(spreads)
        out[k] = {"median_ms": rnd(np.median(sp), 1), "max_ms": rnd(sp.max(), 1), "length_off": long_bad}
        if sp.max() > hi:
            bad.append(f"{k}: onsets spread up to {sp.max():.0f} ms")
        if np.median(sp) < lo:
            bad.append(f"{k}: median spread {np.median(sp):.1f} ms (sample-identical)")
        if long_bad:
            bad.append(f"{k}: {long_bad} chair notes off the lead's length by more than {p['len_tol']:.0%}")
    if not out:
        return skip("no concerted notes with a performed schedule")
    return R(out, {"spread_ms": p["spread_ms"], "len_tol": p["len_tol"]}, fail=bool(bad), items=bad)


@check("performance.figure_lock")
def figure_lock(ctx, step, p):
    C = chairs(ctx)
    if not C:
        return skip("no horn sections")
    lo, hi = p["placement_ms"]
    F = [x for x, _ in figures(ctx)]
    dr = [t for t in ctx.tracks if ctx.is_drum(t)]
    D = _matched_written(ctx, dr) if F else []
    out, bad = {}, []
    for k, d in C.items():
        M = [m for m in _matched_written(ctx, d["chairs"]) if m[1].get("midi") is not None]
        on = [(pe["t"] - we["t"]) * 1000 for pe, we, _, pos in M if abs(pos % 4) < 0.05]
        if not on:
            continue
        mp = float(np.mean(on))
        row = {"placement_ms": rnd(mp, 1)}
        if not lo - 1e-9 <= mp <= hi + 1e-9:
            bad.append(f"{k}: mean placement {mp:+.1f} ms")
        offs = []
        for f in F:
            hits = [pe["t"] for pe, _, _, pos in D if abs(pos - f) < 0.3]
            mine = [pe["t"] for pe, _, _, pos in M if abs(pos - f) < 0.3]
            if hits and mine:
                offs.append(max(abs(a - min(hits, key=lambda h: abs(h - a))) for a in mine) * 1000)
        if offs:
            row["figure_max_ms"] = rnd(max(offs), 1)
            if max(offs) > p["figure_ms"]:
                bad.append(f"{k}: {sum(1 for o in offs if o > p['figure_ms'])} figures more than {p['figure_ms']} ms "
                           f"from the drum hit")
        out[k] = row
    if not out:
        return skip("no performed horn notes")
    return R(out, {"placement_ms": p["placement_ms"], "figure_ms": p["figure_ms"]}, fail=bool(bad), items=bad)


@check("performance.section_dynamics")
def section_dynamics(ctx, step, p):
    C, ss = chairs(ctx), sec_list(ctx)
    if not C or not ss:
        return skip("no horn sections or no arrangement")
    hp = {s["name"] for s in ss if fsec(ctx, s["name"], "high_point")}
    out, bad = {}, []
    for k, d in C.items():
        ns = [n for n in ctx.notes("written", d["chairs"]) if n["midi"] is not None and n["vel"] is not None]
        m = {}
        for s in ss:
            v = [n["vel"] for n in ns if n["sec"] == s["name"]]
            if v:
                m[s["name"]] = float(np.mean(v))
        if len(m) < 2:
            continue
        rg = max(m.values()) - min(m.values())
        top = max(m, key=m.get)
        out[k] = {"range": rnd(rg, 2), "peak": top}
        if rg < p["min_range"]:
            bad.append(f"{k}: velocity range {rg:.2f} across the chart")
        if hp and top not in hp:
            bad.append(f"{k}: loudest in {top}, not in the high point")
    if not out:
        return skip("no horn section plays in two sections")
    return R(out, p["min_range"], fail=bool(bad), items=bad)


# ================================================================ mix

def _drumish(ctx, name):
    if name in ctx.tracks:
        return ctx.is_drum(name)
    mem = [t for t, tr in ctx.tracks.items() if tr.get("bus") == name]
    return bool(mem) and all(ctx.is_drum(t) for t in mem)


def _keys(x):
    out = []
    for d in (x if isinstance(x, list) else [x]):
        if isinstance(d, dict):
            s = d.get("source") or d.get("key")
            out += s if isinstance(s, list) else [s]
        elif d:
            out.append(d)
    return [k for k in out if k]


@check("mix.bus_dynamics")
def bus_dynamics(ctx, step, p):
    p = dict(p)
    st = strand(ctx)
    p.update((p.get("strands") or {}).get(st) or {})
    bad = []
    items = list(ctx.tracks.items()) + [(f"bus:{b}", tr) for b, tr in ((ctx.P or {}).get("buses") or {}).items()]
    for n, tr in items:
        ks = _keys(tr.get("sidechain")) + [k for f in tr.get("fx") or [] for k in _keys(f) if f.get("type") in
                                           ("duck", "sidechain", "comp", "pump")]
        for k in ks:
            if p.get("sidechain", "drums") == "any" or _drumish(ctx, k):
                bad.append(f"{n}: sidechain/ducking keyed from {k}")
    for b, tr in ((ctx.P or {}).get("buses") or {}).items():
        drum = _drumish(ctx, b)
        for f in tr.get("fx") or []:
            if f.get("type") == "comp" and (f.get("ratio") or 1) > p["max_ratio"] and not (drum and p.get("drum_bus_ok")):
                bad.append(f"bus:{b}: compressor {f.get('ratio')}:1 (at most {p['max_ratio']}:1)")
            if f.get("type") == "limiter" and p.get("limiter") == "bypass" and not f.get("bypass"):
                bad.append(f"bus:{b}: a limiter on the bus (remove or bypass it in the premaster)")
    return R(len(bad), {k: p.get(k) for k in ("max_ratio", "max_gr_db", "limiter", "limiter_max_db") if k in p},
             fail=bool(bad), items=bad, note="gain reduction not measured (the engine reports none per bus)"
             + (f"; strand {st}" if st else ""))


TIMING_KEYS = ("push_ms", "offset_ms", "delay_ms", "align_ms", "nudge_ms")


@check("mix.timing_untouched")
def timing_untouched(ctx, step, p):
    mx = ctx.layer("mix").get("tracks") or {}
    if not mx:
        return R(0, p["max_ms"], note="the mix layer sets no track keys")
    before = {}
    for ly in ("palette", "groove", "parts", "performance"):
        for t, d in (ctx.layer(ly).get("tracks") or {}).items():
            before.setdefault(t, {}).update({k: d[k] for k in TIMING_KEYS if k in d})
    bad, worst = [], 0.0
    for t, d in mx.items():
        for k in TIMING_KEYS:
            if k in d:
                diff = abs(float(d[k] or 0) - float(before.get(t, {}).get(k) or 0))
                worst = max(worst, diff)
                if diff > p["max_ms"]:
                    bad.append(f"{t}: {k} moved by {diff:g} ms in the mix")
        for f in d.get("fx") or []:
            if f.get("type") in ("align", "nudge") or (f.get("type") == "delay" and not f.get("send")
                                                        and (f.get("mix", 1) >= 1)):
                bad.append(f"{t}: a {f.get('type')} insert in the mix")
    return R(rnd(worst, 2), p["max_ms"], fail=bool(bad), items=bad)


@check("mix.section_balance", needs=("render",))
def section_balance(ctx, step, p):
    C, ss = chairs(ctx), _concerted(ctx, p)
    if not C or not ss:
        return skip("no horn sections or no concerted section")
    if ctx.render is None or not ctx.meta():
        return skip("no render")
    out, bad = {}, []
    for k, d in C.items():
        le, hop = A.stem_env(ctx, [d["lead"]])
        if le is None:
            continue
        for t in d["chairs"]:
            if t == d["lead"]:
                continue
            e, _ = A.stem_env(ctx, [t])
            if e is None:
                continue
            for s in ss:
                a, b = A.env_db(e, hop, s["start"], s["end"]), A.env_db(le, hop, s["start"], s["end"])
                if a is None or b is None:
                    continue
                out[f"{s['name']}:{t}"] = rnd(a - b, 1)
                if a - b > p["max_db_over"]:
                    bad.append(f"{s['name']}: {t} {a - b:+.1f} dB over the lead chair {d['lead']}")
    if not out:
        return skip("no chair stems in the render")
    return R(out, p["max_db_over"], fail=bool(bad), items=bad, note="section RMS of the stems")
