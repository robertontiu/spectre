"""Genre checks for hip hop, pop rock, Latin pop, cinematic hybrid and chamber score (docs/genres/<genre>/*.md
"Checks needed"). Each id is off in base (engine/checks/base.d/popscore.json) and switched on by the genre's
checks.json with the doc's threshold.

Strand-dependent values: new ones go in the genre checks.json `strands` block (engine/checks/README.md "Strands");
the older `by_strand` params ({"by_strand": {"<strand>": {param: value}}}, applied over the params when the brief's
strand matches) and `strands` / `skip_strands` (lists: the check runs only in, or is n/a in, those strands) still
work.

Declarations they read (all optional; a check whose declaration is missing says so and skips, or fails where the
doc makes the declaration the rule):
  section kind: form.marks.sections[sec].type (or .kind, or the arrangement entry's "type"), else the section
      name's leading word (verse2 -> verse, hook_b -> hook)
  act: form.marks.sections[sec].act (setup|build|climax|coda), or form.marks.acts [{"type", "sections": [...]}];
      form.marks.acts = "sections" (sounddesign: many short sections, no acts)
  pocket: groove.marks.pocket, else brief.pocket (a hiphop brief key: workflow.json brief_keys):
      boombap|backbeat (2 and 4), halftime (3), double (8th backbeat);
      form.marks.sections[sec].pocket overrides per section; groove.marks.halftime_bars / break_bars: [{"sec", "bar", "bars"?} or "sec:bar", ...]
      (a global bar from 1 still works but breaks when Form renames or reorders sections)
  fills: groove.marks.fills [{"sec", "bar", "bars"}], else a section's "fill": {"pattern"} and patterns named *fill*
  motif: melody.marks.motif {"bars": n} (statements are read every n bars of the lead)
  dropouts: arrangement exit "cut" / "silence", and detail.marks.dropouts [{"sec", "beats", "tracks", "keep"}]
  palette.marks.keyed_notch / duck (kick against 808 or bass), palette.marks.air (the one declared air source)
  harmony.marks.sections[chart].form (verse|chorus|pre|tag|bridge), harmony.marks.one_progression (a reason)
  song sketch: harmony.marks.form_sketch or melody.marks.form_sketch [{"form", "bars"}] (or [[form, bars]])
  groove.marks.cells {set: {track: {"steps": [...], "grid": 16}}}, groove.marks.strum {"track", "steps", "grid"}
  parts.marks.functions {track: "ostinato"|"theme"|"doubling"}; a track's own "function" key
  melody.marks.colour [[track bar from 1, pos16 in the bar], ...] (notes allowed outside the scale)
  form.marks.sections[sec].tempo_reason
"""
import math
import re
from collections import Counter

import numpy as np

from .registry import check
from .music import R, skip, na, rnd, _allowed_pcs, marked_bars
from . import audio as A
from .genre import fsec, secs, sec_bars, _fills

KIT_KICK = ("kick", "kitkick", "jazzkick", "clubkick", "kick909", "kicksub", "kickpunch", "bassdrum")
SNARE_LIKE = ("snare", "kitsnare", "jazzsnare", "snare909", "clap", "clap909", "handclap", "rim", "rim909", "snap")
HAT_TYPES = ("hat", "kithat", "jazzhat", "hat909", "metalhat", "openhat", "openhat909")
RIDE_TYPES = ("kitride", "jazzride", "ride909")
OVERDUB_TYPES = ("shaker", "tambourine", "clap", "clap909", "handclap", "sleighbells", "cowbell", "snap")
TEXTURE_TYPES = ("vinyl", "tape", "rain", "noise", "crackle", "hiss", "texture")
DEVICE_KEYS = ("riser", "rise", "reverse", "downlifter", "impact", "crash", "cut", "lpf", "tapestop", "silence")


# ---------------------------------------------------------------- helpers

def strand(ctx):
    """brief.strand (or brief.proposed.strand): the same strand that picks the checks.json `strands` block."""
    return ctx.strand


def params(ctx, p):
    """The params with the brief's strand's `by_strand` entry applied."""
    q = dict(p)
    q.update(((p.get("by_strand") or {}).get(strand(ctx)) or {}))
    return q


def strand_gate(ctx, p):
    s = strand(ctx) or p.get("null_strand")
    if p.get("strands") and s not in p["strands"]:
        return na(f"not for strand {s!r} (runs in {p['strands']})")
    if p.get("skip_strands") and s in p["skip_strands"]:
        return na(f"off for strand {s!r}")
    return None


def sec_kind(ctx, name):
    k = fsec(ctx, name, "type") or fsec(ctx, name, "kind")
    if k:
        return str(k).lower()
    m = re.match(r"[a-z]+", str(name).lower())
    return m.group(0) if m else str(name).lower()


def kinds_match(kind, wanted):
    return any(kind == w or kind.startswith(w) for w in wanted)


def act_of(ctx, name):
    a = fsec(ctx, name, "act")
    if a:
        return str(a).lower()
    acts = ctx.marks("form").get("acts")
    if isinstance(acts, list):
        for x in acts:
            if name in (x.get("sections") or []):
                return str(x.get("type") or "").lower() or None
    return None


def inst_of(ctx, t):
    tr = ctx.tracks.get(t) or {}
    return tr.get("inst") or ((tr.get("layers") or [{}])[0].get("inst")) or {}


def types_of(ctx, t):
    tr = ctx.tracks.get(t) or {}
    out = {(tr.get("inst") or {}).get("type", "")}
    out |= {(ly.get("inst") or {}).get("type", "") for ly in tr.get("layers") or []}
    return {x for x in out if x}


def kicks(ctx):
    return [t for t in ctx.tracks if ctx.role(t) == "kick" or types_of(ctx, t) & set(KIT_KICK)]


def snares(ctx):
    return [t for t in ctx.tracks if ctx.role(t) in ("snare", "clap")
            or (types_of(ctx, t) & set(SNARE_LIKE) and t not in kicks(ctx))]


def is_type(ctx, t, names):
    return bool(types_of(ctx, t) & set(names))


def lows(ctx):
    """808 and bass tracks."""
    return [t for t in ctx.tracks if t in ctx.bass_tracks() or ctx.role(t) == "808" or "808" in ctx.inst_type(t)]


def guitars(ctx):
    return [t for t in ctx.tracks if ctx.canon_role(t) in ("guitar", "acoustic")
            or any("guitar" in x for x in types_of(ctx, t))]


def pans(ctx, t):
    tr = ctx.tracks.get(t) or {}
    if tr.get("layers") and any("pan" in ly for ly in tr["layers"]):
        return [float(ly.get("pan", 0.0)) for ly in tr["layers"]]
    return [float(tr.get("pan", 0.0) or 0.0)]


def fx_all(ctx, t):
    tr = ctx.tracks.get(t) or {}
    out = list(tr.get("fx") or [])
    for ly in tr.get("layers") or []:
        out += ly.get("fx") or []
    return out


def bar_s(sec):
    return (sec["end"] - sec["start"]) / max(sec.get("bars") or 1, 1)


def meta_secs(ctx):
    out = []
    ss = {s["name"]: s for s in secs(ctx)}
    for s in (ctx.meta() or {}).get("sections", []):
        out.append(dict(s, bars=s.get("bars") or (ss.get(s["name"]) or {}).get("bars") or 1))
    return out


def hz(midi):
    return 440.0 * 2 ** ((midi - 69) / 12.0)


def midi_of_hz(f):
    return 69 + 12 * math.log2(max(f, 1e-6) / 440.0)


def tune_midi(v):
    """An instrument tune or note: Hz (number) or a note name -> midi."""
    if v is None:
        return None
    if isinstance(v, (int, float)):
        return midi_of_hz(float(v))
    try:
        from hand import note_to_midi
        return float(note_to_midi(str(v)))
    except Exception:
        return None


def kick_tune(ctx, t):
    tr = ctx.tracks.get(t) or {}
    cands = [tr.get("inst") or {}] + [ly.get("inst") or {} for ly in tr.get("layers") or []]
    for inst in cands:
        if inst.get("type") == "kicksub" and inst.get("note") is not None:
            return tune_midi(inst["note"])
    for inst in cands:
        if inst.get("tune") is not None and inst.get("type") in KIT_KICK:
            return tune_midi(inst["tune"])
    return None


def short_term(x, win_s=3.0, hop_s=1.0):
    m = A.meter()
    out = []
    n, w, h = x.shape[-1], int(win_s * 44100), int(hop_s * 44100)
    for i in range(0, max(n - w, 0) + 1, h):
        v = A.lufs(x[:, i:i + w], m)
        if v is not None:
            out.append((i / 44100.0, v))
    return out


def band_db(x, lo, hi):
    from scipy import signal
    sos = signal.butter(4, [lo, hi], "bandpass", fs=44100, output="sos")
    y = signal.sosfilt(sos, x.mean(0).astype(np.float64))
    return y


def seg_db(y, a, b):
    s = y[int(a * 44100):int(b * 44100)]
    return float(10 * np.log10(np.mean(s ** 2) + 1e-20)) if len(s) else None


def fills_of(ctx):
    """[(section, bar from 1)]: groove.marks.fills when declared, else the arrangement's own fills (a section's
    "fill": {"pattern"}, which the engine plays over its last bars) and patterns named *fill* (genre.py _fills)."""
    if ctx.marks("groove").get("fills"):
        return _fills(ctx)
    out = set(_fills(ctx))
    pats = (ctx.P or {}).get("patterns", {})
    for s in secs(ctx):
        arr = next((a for a in (ctx.P or {}).get("arrangement", []) if a.get("name") == s["name"]), {})
        f = arr.get("fill")
        if isinstance(f, dict) and f.get("pattern"):
            fb = int(np.ceil((pats.get(f["pattern"]) or {}).get("bars", 1)))
            out.add((s["name"], max(int(s["bars"]) - fb + 1, 1)))
    return sorted(out)


def lead_statements(ctx, bars):
    """[[notes of one statement], ...]: the lead's written notes cut every `bars` bars, from its first note."""
    ns = [n for n in ctx.notes("written", ctx.lead_tracks()) if n["midi"] is not None]
    if not ns:
        return []
    b0 = ns[0]["bar"]
    out = {}
    for n in ns:
        out.setdefault((n["bar"] - b0) // bars, []).append(n)
    return [out[k] for k in sorted(out)]


def motif_bars(ctx):
    m = ctx.marks("melody").get("motif")
    if isinstance(m, dict) and m.get("bars"):
        return float(m["bars"])
    if isinstance(m, (int, float)):
        return float(m)
    return None


def shape(st, ref_bar):
    return [(round(n["pos16"] - ref_bar * 16, 2), n["midi"]) for n in st]


# ---------------------------------------------------------------- brief-level and form

@check("form.section_types")
def section_types(ctx, step, p):
    ss = secs(ctx)
    if not ss:
        return skip("no sections")
    key = p.get("key", "type")
    if key == "act" and ctx.marks("form").get("acts") == "sections":
        if p.get("alt_ok"):
            return R("sections", "acts", fail=False, note="declared acts: sections (many short sections)")
    types = p.get("types") or []
    seen, bad = [], []
    for s in ss:
        k = act_of(ctx, s["name"]) if key == "act" else sec_kind(ctx, s["name"])
        if not k or (types and not kinds_match(k, types)):
            bad.append(f"{s['name']}: {key} {k!r} not one of {types}")
            continue
        base = next(w for w in types if k == w or k.startswith(w)) if types else k
        if not seen or seen[-1] != base:
            seen.append(base)
    req = p.get("required") or []
    miss = [r for r in req if r not in seen]
    if miss:
        bad.append(f"missing {miss}")
    if p.get("ordered") and not miss:
        first = [seen.index(r) for r in req]
        if first != sorted(first):
            bad.append(f"{req} not in that order: {seen}")
    return R(seen, {"types": types, "required": req}, fail=bool(bad), items=bad)


@check("form.timing_marks")
def timing_marks(ctx, step, p):
    p = params(ctx, p)
    ss = secs(ctx)
    if not ss:
        return skip("no sections")
    intro = 0.0
    for s in ss:
        if kinds_match(sec_kind(ctx, s["name"]), ["intro"]):
            intro = s["end"]
        else:
            break
    ch = next((s for s in ss if kinds_match(sec_kind(ctx, s["name"]), ["chorus"])), None)
    bad = []
    if intro > p["intro_max_s"]:
        bad.append(f"intro {intro:.1f} s > {p['intro_max_s']} s")
    if ch is None:
        bad.append("no chorus")
    elif ch["start"] > p["chorus_by_s"]:
        bad.append(f"first chorus at {ch['start']:.1f} s > {p['chorus_by_s']} s")
    return R({"intro_s": rnd(intro, 1), "first_chorus_s": rnd(ch["start"], 1) if ch else None},
             {"intro_max_s": p["intro_max_s"], "chorus_by_s": p["chorus_by_s"]}, fail=bool(bad), items=bad,
             note="seconds at the written tempo (section bpm ramps not applied)")


@check("form.leadin_drop", needs=("render",))
def leadin_drop(ctx, step, p):
    """On the premaster's lo_hz-hi_hz band: the climax act's first bar over the last bar before it; fails under
    min_db."""
    n = A.need(ctx)
    if n:
        return n
    ms = meta_secs(ctx)
    i = next((k for k, s in enumerate(ms) if act_of(ctx, s["name"]) == "climax"), None)
    if i is None:
        return skip("no section in a climax act (form.marks.sections[sec].act)")
    if i == 0:
        return skip("the climax act opens the track")
    x = A.audio(ctx, "premaster")
    if x is None:
        return skip("no premaster WAV")
    y = band_db(x, p["lo_hz"], p["hi_hz"])
    pre, cl = ms[i - 1], ms[i]
    a = seg_db(y, pre["end"] - bar_s(pre), pre["end"])
    b = seg_db(y, cl["start"], cl["start"] + bar_s(cl))
    if a is None or b is None:
        return skip("empty bar")
    d = b - a
    return R(rnd(d, 1), p["min_db"], fail=d < p["min_db"],
             note=f"{p['lo_hz']}-{p['hi_hz']} Hz: last bar of {pre['name']} against the first of {cl['name']}")


@check("form.tempo_map")
def tempo_map(ctx, step, p):
    p = params(ctx, p)
    ss = ctx.layer("form").get("arrangement") or []
    if not ss:
        return skip("no arrangement in the form layer")
    bad, vals = [], {}
    b = ctx.layer("brief")
    meter = str(next((ctx.marks(ly).get("metre") for ly in ("melody", "harmony", "groove", "form")
                      if ctx.marks(ly).get("metre")), None)          # the locked metre first, then the proposal
                or (b.get("proposed") or {}).get("meter") or b.get("metre") or b.get("meter")
                or ctx.marks("form").get("meter") or "")
    pocket = None
    for sig, rng in (p.get("pocket_by_meter") or {}).items():
        if sig in meter:
            pocket = rng
    pocket = pocket or p.get("pocket")
    close = p.get("close") or [70, 80]
    for s in ss:
        v = s.get("bpm")
        if v is None:
            bad.append(f"{s['name']}: no tempo")
            continue
        vs = [float(x) for x in (v if isinstance(v, list) else [v])]
        vals[s["name"]] = v
        reason = fsec(ctx, s["name"], "tempo_reason")
        for x in vs:
            inp = pocket and pocket[0] <= x <= pocket[1]
            inc = close[0] <= x <= close[1]
            if pocket and not (inp or inc or reason):
                bad.append(f"{s['name']}: {x:g} outside the pocket {pocket} and the close {close}")
    for ly in ("harmony", "melody", "groove", "parts", "performance", "detail", "mix"):
        for s in ctx.layer(ly).get("arrangement") or []:
            if "bpm" in s:
                bad.append(f"{ly} layer sets a tempo in {s.get('name')}")
        if ctx.layer(ly).get("bpm") is not None and ly not in ("harmony", "melody"):
            bad.append(f"{ly} layer sets the project bpm")
    note = None if pocket else "no meter in the brief: the pocket is not checked"
    return R(vals, {"pocket": pocket, "close": close}, fail=bool(bad), items=bad, note=note)


# ---------------------------------------------------------------- song and harmony

def _chart_beats(ctx, name):
    """The chart as one chord symbol per beat."""
    out = []
    for tok in str(ctx.charts().get(name, "")).split():
        sym, ln = tok.rsplit(":", 1) if ":" in tok else (tok, "16")
        try:
            k = max(int(round(float(ln) / 4)), 1)
        except ValueError:
            k = 4
        out += [sym] * k
    return out


def _period_bars(seq):
    n = len(seq)
    for pb in range(1, n // 4 + 1):
        L = pb * 4
        if n % L == 0 and all(seq[i] == seq[i % L] for i in range(n)):
            return pb
    return max(n // 4, 1)


def chart_form(ctx, name):
    d = (ctx.marks("harmony").get("sections") or {}).get(name) or {}
    f = d.get("form")
    if f:
        return str(f).lower()
    m = re.match(r"[a-z]+", name.lower())
    return m.group(0) if m else name.lower()


@check("harmony.loop_form")
def loop_form(ctx, step, p):
    ch = ctx.charts()
    if not ch:
        return skip("no charts")
    forms, per = set(), {}
    for nm in ch:
        seq = _chart_beats(ctx, nm)
        if not seq:
            continue
        pb = _period_bars(seq)
        per[nm] = pb
        forms.add(tuple(seq[:pb * 4]))
    main = max(ch, key=lambda nm: len(_chart_beats(ctx, nm)))
    bad = []
    if per.get(main) not in p["lengths"]:
        bad.append(f"main form {main}: {per.get(main)} bars, not in {p['lengths']}")
    if len(forms) > p["max_forms"]:
        bad.append(f"{len(forms)} distinct chord forms > {p['max_forms']}")
    return R({"period_bars": per, "forms": len(forms)}, {"lengths": p["lengths"], "max_forms": p["max_forms"]},
             fail=bool(bad), items=bad)


@check("harmony.forms_differ")
def forms_differ(ctx, step, p):
    ch = ctx.charts()
    v = [nm for nm in ch if chart_form(ctx, nm).startswith("verse")]
    c = [nm for nm in ch if chart_form(ctx, nm).startswith("chorus")]
    if not v or not c:
        return skip("no verse or no chorus chart")
    one = ctx.marks("harmony").get("one_progression")
    same = []
    for a in v:
        for b in c:
            sa, sb = _chart_beats(ctx, a), _chart_beats(ctx, b)
            pa, pb = _period_bars(sa), _period_bars(sb)
            if sa[:pa * 4] == sb[:pb * 4]:
                same.append(f"{a} = {b}")
    if same and one:
        return R(same, "differ", fail=False, note=f"one-progression song declared: {one}")
    return R(len(same), 0, fail=bool(same), items=same)


def sketch(ctx):
    for ly in ("harmony", "melody"):
        s = ctx.marks(ly).get("form_sketch")
        if s:
            out = []
            for x in s:
                if isinstance(x, dict):
                    out.append((str(x.get("form") or x.get("name")), float(x.get("bars", 0))))
                else:
                    out.append((str(x[0]), float(x[1])))
            return out
    for b in ctx.ledger.get("blocks", []):
        s = (b or {}).get("form_sketch") if isinstance(b, dict) else None
        if s:
            return [(str(x.get("form")), float(x.get("bars", 0))) if isinstance(x, dict) else (str(x[0]), float(x[1]))
                    for x in s]
    return None


@check("song.forms_and_sketch")
def forms_and_sketch(ctx, step, p):
    ch = ctx.charts()
    lens = p["lengths"]
    bad, val = [], {}
    have = set()
    for nm in ch:
        f = chart_form(ctx, nm)
        base = next((k for k in lens if f.startswith(k)), None)
        if base is None:
            continue
        have.add(base)
        bars = ctx.chart_len16(nm) / 16.0
        val[nm] = bars
        if bars not in [float(x) for x in lens[base]]:
            bad.append(f"{nm} ({base}): {bars:g} bars, not in {lens[base]}")
    for r in p.get("required") or ["verse", "chorus"]:
        if r not in have:
            bad.append(f"no {r} form")
    sk = sketch(ctx)
    if not sk:
        bad.append("no form sketch (harmony.marks.form_sketch [{form, bars}])")
    else:
        from .music import _len_range
        tot = sum(b for _, b in sk) * 4 * 60.0 / ctx.bpm
        val["sketch_s"] = rnd(tot, 1)
        lr = _len_range(ctx.layer("brief").get("length"))
        if lr and not (lr[0] - 1e-6 <= tot <= lr[1] + 1e-6):
            bad.append(f"sketch length {tot:.0f} s outside the brief's {lr}")
    return R(val, lens, fail=bool(bad), items=bad)


@check("song.first_chorus_time")
def first_chorus_time(ctx, step, p):
    g = strand_gate(ctx, p)
    if g:
        return g
    sk = sketch(ctx)
    if not sk:
        return {"fail": True, "note": "no form sketch (harmony.marks.form_sketch)"}
    t, bar = None, 0.0
    for f, b in sk:
        if f.lower().startswith("chorus"):
            t = bar * 4 * 60.0 / ctx.bpm
            break
        bar += b
    if t is None:
        return {"fail": True, "note": "no chorus in the sketch"}
    return R(rnd(t, 1), p["max_s"], fail=t > p["max_s"])


# ---------------------------------------------------------------- melody

@check("melody.motif_length")
def motif_length(ctx, step, p):
    mb = motif_bars(ctx)
    if mb is None:
        return {"fail": True, "note": "no motif declared (melody.marks.motif {bars})"}
    lim = p["max_bars"]
    loop = ctx.marks("harmony").get("loop_bars") or ctx.marks("loop").get("bars")
    if loop:
        lim = min(lim, float(loop))
    return R(mb, lim, fail=mb > lim)


@check("melody.small_changes")
def small_changes(ctx, step, p):
    mb = motif_bars(ctx)
    if mb is None:
        return skip("no motif declared (melody.marks.motif {bars})")
    sts = lead_statements(ctx, int(mb))
    if len(sts) < 2:
        return skip("fewer than two statements of the motif")
    b0 = sts[0][0]["bar"]
    first = shape(sts[0], b0)
    diffs = []
    for k, st in enumerate(sts[1:], 1):
        sh = shape(st, b0 + k * int(mb))
        a, b = Counter(first), Counter(sh)
        common = sum((a & b).values())
        diffs.append(1 - common / max(len(first), len(sh), 1))
    varied = sum(d > 0 for d in diffs) / len(diffs)
    over = [f"statement {k + 2}: {d:.0%} of notes differ" for k, d in enumerate(diffs) if d > p["max_diff"]]
    fail = varied < p["vary_share"] or bool(over)
    items = over + ([f"only {varied:.0%} of statements vary"] if varied < p["vary_share"] else [])
    return R({"varied": rnd(varied), "max_diff": rnd(max(diffs))},
             {"vary_share": p["vary_share"], "max_diff": p["max_diff"]}, fail=fail, items=items)


@check("melody.diatonic_share")
def diatonic_share(ctx, step, p):
    from .ctx import parse_key
    col = {(int(b), float(q)) for b, q in (ctx.marks("melody").get("colour") or [])}
    tot = ok = 0
    out = []
    for ln in ctx.lead_lines():
        sec = ln["name"]
        pk = parse_key(ctx.section_key(sec)) or ctx.declared_mode()
        if not pk or not pk[2]:
            continue
        sc = set(pk[2])
        for n in ln["notes"]:
            tot += 1
            if n["midi"] % 12 in sc or (n["bar"] + 1, round(n["pos16"] % 16, 2)) in col:
                ok += 1
            else:
                out.append(f"{sec} track bar {n['bar'] + 1}: midi {n['midi']}")
    if not tot:
        return skip("no theme notes, or no key")
    sh = ok / tot
    return R(rnd(sh), p["share"], fail=sh < p["share"], items=out[:12])


# ---------------------------------------------------------------- groove

def pocket_of(ctx, sec):
    return fsec(ctx, sec, "pocket") or ctx.marks("groove").get("pocket") or ctx.layer("brief").get("pocket") \
        or "backbeat"


BACKBEAT = {"backbeat": (4, 12), "boombap": (4, 12), "halftime": (8,), "double": (2, 6, 10, 14)}


@check("groove.backbeat_share")
def backbeat_share(ctx, step, p):
    sn = snares(ctx)
    if not sn:
        return na("no snare, clap or rim")
    ns = [n for n in ctx.notes("written", sn) if (n["vel"] or 0) > 0]
    gm = ctx.marks("groove")
    exempt = {(s, b) for s, b in fills_of(ctx)}
    ht = marked_bars(ctx, gm.get("halftime_bars"))
    brk = marked_bars(ctx, gm.get("break_bars"))
    hits = {}
    for n in ns:
        hits.setdefault(n["bar"], set()).add(round(n["pos16"] % 16, 1))
    tot = good = 0
    bad = []
    for s in secs(ctx):
        if kinds_match(sec_kind(ctx, s["name"]), p.get("exempt_kinds") or ["break"]) or fsec(ctx, s["name"], "break"):
            continue
        if not any(b in hits for b in sec_bars(s)):
            continue
        pk = pocket_of(ctx, s["name"])
        for i, b in enumerate(sec_bars(s)):
            if (s["name"], i + 1) in exempt or b in brk:
                continue
            want = BACKBEAT["halftime" if b in ht else pk if pk in BACKBEAT else "backbeat"]
            tot += 1
            h = hits.get(b, set())
            if all(any(abs(x - w) <= p["tol16"] for x in h) for w in want):
                good += 1
            elif len(bad) < 12:
                bad.append(f"{s['name']} bar {i + 1} ({pk})")
    if not tot:
        return skip("no bars with a backbeat voice")
    sh = good / tot
    return R(rnd(sh), p["share"], fail=sh < p["share"], items=bad if sh < p["share"] else None,
             note="fill bars (groove.marks.fills), break sections and break_bars exempt")


ROLL_IOIS = (2 / 3, 1 / 3, 0.5, 0.25)


@check("groove.roll_target")
def roll_target(ctx, step, p):
    hats = [t for t in ctx.tracks if ctx.role(t) == "hats" or is_type(ctx, t, HAT_TYPES)]
    if not hats:
        return na("no hats")
    bad, n_rolls = [], 0
    for t in hats:
        ns = [n for n in ctx.notes("written", [t]) if (n["vel"] or 0) > 0]
        mx = max((n["vel"] for n in ns), default=1) or 1
        i = 0
        while i < len(ns) - 1:
            j = i
            while j + 1 < len(ns) and ns[j + 1]["pos16"] - ns[j]["pos16"] < 0.95:
                j += 1
            if j - i + 1 >= p["min_hits"]:
                n_rolls += 1
                iois = [ns[k + 1]["pos16"] - ns[k]["pos16"] for k in range(i, j)]
                odd = [x for x in iois if not any(abs(x - r) < p["tol16"] for r in ROLL_IOIS)]
                where = f"{t} {ns[i]['sec']} track bar {ns[i]['bar'] + 1}"
                if odd:
                    bad.append(f"{where}: rate {odd[0]:.2f} 16ths not a roll rate")
                tgt = ns[j + 1] if j + 1 < len(ns) else None
                if tgt is not None:
                    q = tgt["pos16"] % 16
                    on_beat = abs(q - round(q / 4) * 4) < 0.1
                    acc8 = abs(q - round(q / 2) * 2) < 0.1 and (tgt["vel"] or 0) >= p["accent"] * mx
                    if not (on_beat or acc8):
                        bad.append(f"{where}: lands on 16th {q:.2f}, not a beat or an accented 8th")
            i = j + 1
    if not n_rolls:
        return na("no hat rolls")
    return R(n_rolls, 0, fail=bool(bad), items=bad, note=f"{n_rolls} rolls")


@check("groove.section_patterns")
def section_patterns(ctx, step, p):
    kit = [t for t in ctx.tracks if ctx.is_drum(t) and not is_type(ctx, t, OVERDUB_TYPES)]
    ns = ctx.notes("written", kit)
    if not ns:
        return na("no kit")
    kk = set(kicks(ctx))
    ride = {t for t in kit if is_type(ctx, t, RIDE_TYPES) or "ride" in t}
    hat = {t for t in kit if is_type(ctx, t, HAT_TYPES)}

    def prof(sec):
        sn = [n for n in ns if n["sec"] == sec["name"]]
        return {"tk": tuple(sorted({"ride" if n["track"] in ride else "hat" for n in sn if n["track"] in ride | hat})),
                "kick": tuple(sorted(Counter(round(n["pos16"] % 16, 1) for n in sn if n["track"] in kk))),
                "dens": len(sn) / max(sec["bars"], 1)}
    vs = [s for s in secs(ctx) if kinds_match(sec_kind(ctx, s["name"]), ["verse"])]
    cs = [s for s in secs(ctx) if kinds_match(sec_kind(ctx, s["name"]), ["chorus"])]
    if not vs or not cs:
        return skip("no verse or no chorus section")
    bad = []
    for v in vs:
        for c in cs:
            a, b = prof(v), prof(c)
            dd = abs(a["dens"] - b["dens"]) / max(a["dens"], b["dens"], 1e-6)
            if a["tk"] == b["tk"] and set(a["kick"]) == set(b["kick"]) and dd < p["density_ratio"]:
                bad.append(f"{v['name']} / {c['name']}: same time-keeper, kick pattern and density")
    return R(len(bad), 0, fail=bool(bad), items=bad)


@check("groove.playable_kit")
def playable_kit(ctx, step, p):
    kit = [t for t in ctx.tracks if ctx.is_drum(t) and not is_type(ctx, t, OVERDUB_TYPES)
           and ctx.role(t) not in ("perc",)]
    ns = [n for n in ctx.notes("written", kit) if (n["vel"] or 0) > 0]
    if not ns:
        return na("no kit")
    at = {}
    for n in ns:
        at.setdefault(round(n["pos16"], 1), set()).add(n["track"])
    worst = max(len(v) for v in at.values())
    bad = [f"bar {int(k // 16) + 1} step {k % 16:g}: {sorted(v)}" for k, v in at.items() if len(v) > p["max_voices"]]
    ride = [t for t in kit if is_type(ctx, t, RIDE_TYPES) or "ride" in t]
    hat = [t for t in kit if is_type(ctx, t, HAT_TYPES) and t not in ride]
    if ride and hat:
        def eighths(ts):
            c = Counter()
            for n in ns:
                if n["track"] in ts and abs(n["pos16"] % 2) < 0.1:
                    c[n["bar"]] += 1
            return {b for b, k in c.items() if k >= 4}
        both = sorted(eighths(ride) & eighths(hat))
        bad += [f"bar {b + 1}: hat and ride both on 8ths" for b in both[:8]]
    return R(worst, p["max_voices"], fail=bool(bad), items=bad[:16])


@check("groove.fill_density")
def fill_density(ctx, step, p):
    fills = fills_of(ctx)
    if not fills:
        return na("no fills")
    sd = {s["name"]: s for s in secs(ctx)}
    gm = {(f.get("sec"), int(f.get("bar", 1))): f for f in ctx.marks("groove").get("fills") or []}
    absb = []
    bad = []
    for sec, bar in fills:
        s = sd.get(sec)
        if not s:
            continue
        absb.append(s["bar0"] - 1 + bar - 1)
        ln = float((gm.get((sec, bar)) or {}).get("bars", 1))
        if ln > p["max_bars"]:
            bad.append(f"{sec} bar {bar}: fill of {ln:g} bars")
    absb.sort()
    for a, b in zip(absb, absb[1:]):
        if b - a < p["per_bars"]:
            bad.append(f"fills at bars {a + 1} and {b + 1}: closer than {p['per_bars']} bars")
    land = set(kicks(ctx)) | {t for t in ctx.tracks if is_type(ctx, t, ("crash", "kitcrash")) or "crash" in t}
    ons = {round(n["pos16"], 1) for n in ctx.notes("written", list(land)) if (n["vel"] or 0) > 0}
    ends = [a + 1 for a in absb]
    for e in ends:
        if e * 16 < max(ons, default=0) + 1 and not any(abs(o - e * 16) < 0.6 for o in ons):
            bad.append(f"fill ending before bar {e + 1}: no crash or kick on its downbeat")
    return R(len(fills), {"per_bars": p["per_bars"], "max_bars": p["max_bars"]}, fail=bool(bad), items=bad)


def _cell_templates(ctx):
    return ctx.marks("groove").get("cells") or {}


def _agree(onsets, steps, grid):
    st = {int(round(s)) for s in steps}
    on = {int(round(o * grid / 16.0)) % grid for o in onsets}
    return sum((i in st) == (i in on) for i in range(grid)) / float(grid)


@check("groove.cell_match")
def cell_match(ctx, step, p):
    p = params(ctx, p)
    g = strand_gate(ctx, p)
    if g:
        return g
    gm = ctx.marks("groove")
    exempt = {(s, b) for s, b in fills_of(ctx)} | {(v.get("sec"), int(v.get("bar", 1))) for v in
                                                   gm.get("variants") or [] if isinstance(v, dict)}
    jobs = []
    if p.get("part"):
        st = gm.get(p["part"]) or {}
        tr = st.get("track") or ctx.marks("parts").get(p["part"]) or ctx.marks("palette").get(p["part"])
        if not tr or not st.get("steps"):
            return {"fail": True, "note": f"no groove.marks.{p['part']} {{track, steps, grid}}"}
        for s in secs(ctx):
            jobs.append((s, {tr: st}))
    else:
        cells = _cell_templates(ctx)
        if not cells:
            return {"fail": True, "note": "no cell templates (groove.marks.cells {set: {track: {steps, grid}}})"}
        sets = p.get("sets_by_kind") or {}
        default = next(iter(cells))
        for s in secs(ctx):
            k = sec_kind(ctx, s["name"])
            want = fsec(ctx, s["name"], "cell") or next((v for kk, v in sets.items() if kinds_match(k, [kk])), None)
            if fsec(ctx, s["name"], "variant"):
                continue
            jobs.append((s, cells.get(want or default) or {}))
    if not secs(ctx):
        return skip("no sections")
    tot, agree, bad = 0, 0.0, []
    for s, tmpl in jobs:
        for tr, t in tmpl.items():
            if tr not in ctx.tracks:
                continue
            ns = [n for n in ctx.notes("written", [tr]) if n["sec"] == s["name"]]
            if not ns:
                continue
            grid = int(t.get("grid", 16))
            span = float(t.get("bars", 1))
            for i, b in enumerate(sec_bars(s)):
                if (s["name"], i + 1) in exempt or i % max(int(span), 1):
                    continue
                on = [n["pos16"] - b * 16 for n in ns if b * 16 <= n["pos16"] < (b + span) * 16]
                a = _agree([o * 16 / (16 * span) for o in on], t.get("steps") or [], grid)
                tot += 1
                agree += a
                if a < p["share"] and len(bad) < 12:
                    bad.append(f"{s['name']} bar {i + 1} {tr}: {a:.0%}")
    if not tot:
        return skip("no cell instrument plays")
    sh = agree / tot
    return R(rnd(sh), p["share"], fail=sh < p["share"], items=bad,
             note="onsets only (velocities, strokes and fills free)")


@check("groove.stack_scatter")
def stack_scatter(ctx, step, p):
    ex = set(p.get("exempt_types") or [])
    hit = [t for t in ctx.tracks if (ctx.is_drum(t) or ctx.role(t) in ("perc", "kick", "fx"))
           and not (types_of(ctx, t) & ex)]
    ns = [n for n in ctx.notes("written", hit) if (n["vel"] or 0) > 0]
    at = {}
    for n in ns:
        at.setdefault(round(n["pos16"] / 4, 0), set()).add(n["track"])
    stacks = [v for v in at.values() if len(v) >= 2]
    if not stacks:
        return na("no stacked hits")

    def off(t):
        tr = ctx.tracks.get(t) or {}
        return float(tr.get("push_ms", 0) or 0)
    bad = []
    for combo in {tuple(sorted(v)) for v in stacks}:
        o = [off(t) for t in combo]
        spread = max(o) - min(o)
        hm = max(float((ctx.tracks.get(t) or {}).get("humanize_ms", 0) or 0) for t in combo)
        if not (p["lo_ms"] <= spread <= p["hi_ms"]) and hm < p["lo_ms"]:
            bad.append(f"{list(combo)}: offset spread {spread:g} ms")
    return R(len(bad), 0, fail=bool(bad), items=bad,
             note="offsets read from push_ms; a humanize_ms of at least the lower bound counts as scatter")


# ---------------------------------------------------------------- bass

@check("bass.in_key")
def bass_in_key(ctx, step, p):
    from .ctx import parse_key
    b = lows(ctx)
    ns = [n for n in ctx.notes("written", b) if n["midi"] is not None and not n.get("glide")]
    if not ns:
        return na("no 808 or bass notes")
    bad = []
    for n in ns:
        pk = parse_key(ctx.section_key(n["sec"]))
        if not pk or not pk[2]:
            return skip("no locked key")
        if n["midi"] % 12 not in set(pk[2]):
            bad.append(f"{n['track']} {n['sec']} track bar {n['bar'] + 1}: midi {n['midi']}")
    sh = 1 - len(bad) / len(ns)
    return R(rnd(sh), p["share"], fail=sh < p["share"] - 1e-9, items=bad[:12])


@check("bass.glides")
def bass_glides(ctx, step, p):
    rule = (p.get("by_strand") or {}).get(strand(ctx))
    if not rule:
        return na(f"glides free in strand {strand(ctx)!r}")
    b = lows(ctx)
    ns = [n for n in ctx.notes("written", b) if n["midi"] is not None]
    if not ns:
        return na("no 808 notes")
    g = sum(1 for n in ns if n.get("glide"))
    bars = max(n["bar"] for n in ns) - min(n["bar"] for n in ns) + 1
    per8 = g / max(bars / 8.0, 1e-6)
    bad = []
    if rule.get("max") is not None and g > rule["max"]:
        bad.append(f"{g} glides (strand allows {rule['max']})")
    if rule.get("min_per8") is not None and per8 < rule["min_per8"]:
        bad.append(f"{per8:.2f} glides per 8 bars < {rule['min_per8']}")
    return R({"glides": g, "per8": rnd(per8, 2)}, rule, fail=bool(bad), items=bad)


@check("bass.range")
def bass_range(ctx, step, p):
    g = strand_gate(ctx, p)
    if g:
        return g
    floor = p["floor_midi"]
    ns = [n for n in ctx.notes("written", lows(ctx)) if n["midi"] is not None]
    if not ns:
        return na("no bass notes")
    lo = min(n["midi"] for n in ns)
    bad = [f"{n['track']} {n['sec']} track bar {n['bar'] + 1}: midi {n['midi']}" for n in ns if n["midi"] < floor]
    return R(lo, int(floor), fail=bool(bad), items=bad[:12])


@check("bass.sub_fundamental")
def sub_fundamental(ctx, step, p):
    """808 and sub notes at range_hz (shared with dubstep); without an 808 or sub track, the lowest bass."""
    g = strand_gate(ctx, p)
    if g:
        return g
    b = [t for t in lows(ctx) if ctx.role(t) in ("808", "sub") or ctx.canon_role(t) in ("808", "sub")
         or "808" in ctx.inst_type(t)] or lows(ctx)
    ns = [n for n in ctx.notes("written", b) if n["midi"] is not None and not n.get("glide")]
    if not ns:
        return na("no 808, sub or bass notes")
    lo, hi = p.get("range_hz") or [p["lo_hz"], p["hi_hz"]]
    inside = [n for n in ns if lo - 0.5 <= hz(n["midi"]) <= hi + 0.5]
    sh = len(inside) / len(ns)
    out = sorted({n["midi"] for n in ns if not lo - 0.5 <= hz(n["midi"]) <= hi + 0.5})
    return R(rnd(sh), p["share"], fail=sh < p["share"], items=[f"midi {m} ({hz(m):.0f} Hz)" for m in out],
             note=f"notes at {lo}-{hi} Hz")


# ---------------------------------------------------------------- palette

@check("palette.bass_harmonics", needs=("render", "stems"))
def bass_harmonics(ctx, step, p):
    """From the per-stem third-octave bands: each 808 or bass stem's `fund` band level over its `harm` band; fails
    over max_under_db."""
    g = strand_gate(ctx, p)
    if g:
        return g
    n = A.need(ctx)
    if n:
        return n
    b = [t for t in lows(ctx)]
    if not b:
        return na("no 808 or bass")
    sb = A.stem_bands(ctx)
    TH = A.third()
    out, bad = {}, []
    for t in b:
        if t not in sb:
            continue
        pw = np.asarray(sb[t], float)
        f = [i for i, c in enumerate(TH) if p["fund"][0] <= c <= p["fund"][1]]
        h = [i for i, c in enumerate(TH) if p["harm"][0] <= c <= p["harm"][1]]
        a = 10 * np.log10(pw[f].sum() + 1e-20)
        c = 10 * np.log10(pw[h].sum() + 1e-20)
        out[t] = rnd(a - c, 1)
        if a - c > p["max_under_db"]:
            bad.append(f"{t}: {p['harm']} Hz {a - c:.1f} dB under its {p['fund']} Hz")
    if not out:
        return skip("no stem of the 808 or bass")
    return R(out, p["max_under_db"], fail=bool(bad), items=bad)


@check("palette.kick_tail", needs=("render",))
def kick_tail(ctx, step, p):
    """From the kick stem's RMS envelope: the median drop 150 ms (after_ms) after each hit (first 64); fails under
    min_db."""
    k = kicks(ctx)
    if not k or not lows(ctx):
        return na("no kick under an 808 or bass")
    n = A.need(ctx)
    if n:
        return n
    e, hop = A.stem_env(ctx, k)
    if e is None:
        return skip("no kick stem")
    db = 10 * np.log10(e + 1e-20)
    lag = int(round(p["after_ms"] / 1000.0 / hop))
    ns = [x for x in ctx.notes("perf", k) if (x["vel"] or 0) > 0]
    drops = []
    for x in ns[:64]:
        i = int(x["t"] / hop)
        if i + lag >= len(db):
            continue
        pk = db[max(i - 1, 0):i + 2].max()
        drops.append(pk - db[i + lag])
    if not drops:
        return skip("no kick hits in the render")
    d = float(np.median(drops))
    return R(rnd(d, 1), p["min_db"], fail=d < p["min_db"],
             note=f"median over hits, stem RMS envelope (hop {hop * 1000:.0f} ms: coarse); a hit followed by another "
                  f"within {p['after_ms']} ms reads short")


@check("palette.kick_sub_tuning")
def kick_sub_tuning(ctx, step, p):
    pm = ctx.marks("palette")
    if pm.get("keyed_notch") or pm.get("duck") or pm.get("kick_sub_apart"):
        return na("keyed notch, duck or kick_sub_apart declared")
    k = kicks(ctx)
    b = lows(ctx)
    if not k or not b:
        return na("no kick with an 808 or bass")
    if p.get("sidechain_ok", True) and any(((ctx.tracks[t].get("sidechain") or {}).get("source")) in k for t in b):
        return na("the bass is ducked by the kick (sidechain)")
    km = [x for x in (kick_tune(ctx, t) for t in k) if x is not None]
    if not km:
        return skip("no kick tune declared (inst tune in Hz, or a kicksub note)")
    ns = [n for n in ctx.notes("written", b) if n["midi"] is not None and n["dur16"] >= p.get("min_dur16", 0)]
    if p.get("sections"):
        ns = [n for n in ns if kinds_match(sec_kind(ctx, n["sec"]), p["sections"])]
    if not ns:
        return na("no bass notes in scope")
    kk = set(n["sec"] for n in ctx.notes("written", k))
    bad = set()
    for n in ns:
        if kk and n["sec"] not in kk:
            continue
        for m in km:
            d = abs(((n["midi"] - m) + 6) % 12 - 6)
            if d < p["min_semitones"] - 1e-6:
                bad.add(f"midi {n['midi']} ({hz(n['midi']):.0f} Hz) against the kick at {hz(m):.0f} Hz")
    return R(len(bad), 0, fail=bool(bad), items=sorted(bad),
             note=f"distance in semitones, octave-folded; at least {p['min_semitones']}")


def _low_notes(ctx, b, lo):
    """The bass notes the low-reach reading plays: the written ones in the lowest octave from `lo` (MIDI), else the
    key's scale notes there, else all twelve."""
    ns = sorted({n["midi"] for n in ctx.notes("written", b) if n["midi"] is not None and lo <= n["midi"] < lo + 12})
    if ns:
        return ns, "the written notes"
    from .ctx import parse_key
    k = parse_key(ctx.section_key() or "")
    if k and k[2]:
        return [m for m in range(lo, lo + 12) if m % 12 in set(k[2])], "the key's scale"
    return list(range(lo, lo + 12)), "all twelve notes"


def _pow_bands(x):
    import master as MA
    x = np.asarray(x, float)
    return 10 ** (np.asarray(MA.third_octave(x.mean(0) if x.ndim == 2 else x), float) / 10)


@check("palette.low_reach")
def low_reach(ctx, step, p):
    """How far the cast can reach the master target's low end before there is a mix: the kick's hit and the bass's
    lowest octave (power averaged over its notes) rendered alone, each third octave from the master's counted floor
    (master.eq_at_limit min_hz) to `max_hz` against the member's own `ref_hz` band, beside the target's same ratio.
    Whatever the balance, a mix's ratio is at most its loudest member's (a power-weighted mean of the members'), so a
    band the best member misses by more than the master EQ's boost limit (`max_deficit_db`) is one the master cannot
    reach; bands under min_hz are reported, not counted."""
    from . import config
    from . import genre_electronic as GE
    from .music import release_settings
    import master as MA
    k, b = kicks(ctx), lows(ctx)
    if not k and not b:
        return na("no kick and no bass")
    g, s, _e = release_settings(ctx)
    tgt = s.get("target")
    if not tgt or tgt not in MA.TARGETS:
        return skip("no master target")
    TH = np.asarray(MA.THIRD, float)
    floor = config.effective("master.eq_at_limit", "master", ctx.genre, ctx.strand)["params"].get("min_hz") or 0
    rlo, rhi = p["ref_hz"]
    ref = (TH >= rlo) & (TH <= rhi)
    T = 10 ** (MA.target_curve(TH, tgt) / 10)
    t_rel = 10 * np.log10(T / T[ref].mean())
    members = {}
    for t in k:
        x = GE.drum_hit(ctx, t)
        if x is not None and np.any(x):
            members[t] = (_pow_bands(x), "one hit")
    lo = p.get("low_midi", 28)
    for t in b:
        notes, how = _low_notes(ctx, t, lo)
        acc = []
        for m in notes:
            x = GE.solo(ctx, t, f"0:{GE.note_name(m)}:16")
            if x is not None and np.any(x):
                acc.append(_pow_bands(x))
        if acc:
            members[t] = (np.mean(acc, 0), f"{len(acc)} notes from {GE.note_name(lo)} ({how})")
    if not members:
        return skip("no kick or bass rendered alone")
    rel = {t: 10 * np.log10(pw / pw[ref].mean() + 1e-20) for t, (pw, _) in members.items()}
    val, bad, uncounted = {}, [], []
    for i, f in enumerate(TH):
        if f > p["max_hz"]:
            break
        best = max(rel, key=lambda t: rel[t][i])
        need = float(t_rel[i] - rel[best][i])
        val[f"{f:g}"] = rnd(need, 1)
        if f < floor:
            uncounted.append(f"{f:g} Hz {need:+.1f} dB")
        elif need > p["max_deficit_db"]:
            bad.append(f"{f:g} Hz: the target is {need:.1f} dB over the best member ({best}) against {rlo:g}-{rhi:g} Hz")
    note = (f"target {tgt}; members: " + ", ".join(f"{t} ({h})" for t, (_, h) in members.items())
            + f"; counted from {floor:g} Hz (master.eq_at_limit min_hz)"
            + (f"; not counted: {', '.join(uncounted)}" if uncounted else ""))
    return R(val, p["max_deficit_db"], fail=bool(bad), items=bad, note=note)


@check("palette.texture_lpf")
def texture_lpf(ctx, step, p):
    tx = [t for t in ctx.tracks if ctx.role(t) == "texture" or is_type(ctx, t, TEXTURE_TYPES)]
    if not tx:
        return na("no texture")
    air = ctx.marks("palette").get("air")
    bad = []
    for t in tx:
        if t == air:
            continue
        lp = [f.get("hz") for f in fx_all(ctx, t) if f.get("type") == "lpf"]
        inst = inst_of(ctx, t)
        lp += [inst.get("lp")] if inst.get("lp") else []
        if not lp or not any(p["lo_hz"] <= float(x) <= p["hi_hz"] for x in lp if x):
            bad.append(f"{t}: low-pass {lp or 'none'}")
    return R(len(bad), 0, fail=bool(bad), items=bad, note=f"low-pass at {p['lo_hz']}-{p['hi_hz']} Hz")


@check("palette.guitar_pair")
def guitar_pair(ctx, step, p):
    g = strand_gate(ctx, p)
    if g:
        return g
    gs = guitars(ctx)
    cand = []
    for t in gs:
        for k, pn in enumerate(pans(ctx, t)):
            cand.append((t, k, pn))
    L = [c for c in cand if c[2] <= -p["min_pan"]]
    Rr = [c for c in cand if c[2] >= p["min_pan"]]
    if not L or not Rr:
        return {"fail": True, "note": f"no guitar pair panned ±{p['min_pan']} or wider",
                "value": [(c[0], c[2]) for c in cand], "threshold": p["min_pan"]}

    def amp(c):
        tr = ctx.tracks[c[0]]
        inst = (tr.get("layers") or [{}])[c[1]].get("inst") if tr.get("layers") else tr.get("inst")
        inst = inst or {}
        return tuple(inst.get(k) for k in ("drive", "tone", "pickup", "dark", "type", "def"))
    ok = any(amp(a) != amp(b) for a in L for b in Rr)
    return R([(c[0], c[2]) for c in L + Rr], p["min_pan"], fail=not ok,
             items=None if ok else ["the pair's amp settings are identical (drive, tone, pickup)"])


# ---------------------------------------------------------------- parts

def guitar_pair_tracks(ctx, min_pan):
    gs = guitars(ctx)
    L = [t for t in gs if min(pans(ctx, t)) <= -min_pan]
    Rr = [t for t in gs if max(pans(ctx, t)) >= min_pan]
    return (L[0], Rr[0]) if L and Rr and L[0] != Rr[0] else None


@check("parts.pair_differs")
def pair_differs(ctx, step, p):
    pr = guitar_pair_tracks(ctx, p["min_pan"])
    if not pr:
        return na("no panned guitar pair")
    a, b = pr
    na_ = ctx.notes("written", [a])
    nb = ctx.notes("written", [b])
    ba, bb = {}, {}
    for n in na_:
        ba.setdefault(n["bar"], []).append(n)
    for n in nb:
        bb.setdefault(n["bar"], []).append(n)
    both = sorted(set(ba) & set(bb))
    if not both:
        return na("the pair never plays together")
    diff = 0
    for k in both:
        x, y = ba[k], bb[k]
        px = sorted({n["midi"] for n in x if n["midi"] is not None})
        py = sorted({n["midi"] for n in y if n["midi"] is not None})
        rx = sorted({round(n["pos16"] % 16, 1) for n in x})
        ry = sorted({round(n["pos16"] % 16, 1) for n in y})
        if px != py or rx != ry:
            diff += 1
    sh = diff / len(both)
    return R(rnd(sh), p["share"], fail=sh < p["share"], note=f"{a} / {b}: voicing (pitches) or rhythm per bar")


@check("parts.bass_kick_lock")
def bass_kick_lock(ctx, step, p):
    k = kicks(ctx)
    b = [t for t in ctx.bass_tracks()]
    if not k or not b:
        return na("no kick or bass")
    cs = [s["name"] for s in secs(ctx) if kinds_match(sec_kind(ctx, s["name"]), p.get("sections") or ["chorus"])]
    if not cs:
        return skip("no chorus section")
    ko = [n["pos16"] for n in ctx.notes("written", k) if n["sec"] in cs and (n["vel"] or 0) > 0]
    bo = sorted(n["pos16"] for n in ctx.notes("written", b) if n["sec"] in cs)
    if not ko:
        return skip("no kick in the choruses")
    hit = sum(1 for x in ko if any(abs(x - y) <= p["tol16"] for y in bo))
    sh = hit / len(ko)
    return R(rnd(sh), p["share"], fail=sh < p["share"])


def functions(ctx):
    f = dict(ctx.marks("parts").get("functions") or {})
    for t, tr in ctx.tracks.items():
        if tr.get("function"):
            f.setdefault(t, tr["function"])
    return f


@check("parts.register_overlap")
def register_overlap(ctx, step, p):
    fn = functions(ctx)
    ost = [t for t, v in fn.items() if v == "ostinato" and t in ctx.tracks]
    theme = [t for t, v in fn.items() if v == "theme" and t in ctx.tracks] or ctx.lead_tracks()
    if not ost or not theme:
        return na("no part with the function ostinato, or no theme")
    bad, worst = [], None
    for s in secs(ctx):
        th = [n["midi"] for n in ctx.notes("written", theme) if n["sec"] == s["name"] and n["midi"] is not None]
        if not th:
            continue
        for t in ost:
            om = [n["midi"] for n in ctx.notes("written", [t]) if n["sec"] == s["name"] and n["midi"] is not None]
            if not om:
                continue
            ov = min(max(om), max(th)) - max(min(om), min(th))
            worst = ov if worst is None else max(worst, ov)
            if ov > p["max_semitones"]:
                bad.append(f"{s['name']}: {t} overlaps the theme by {ov} semitones")
    if worst is None:
        return na("ostinato and theme never sound together")
    return R(worst, p["max_semitones"], fail=bool(bad), items=bad)


@check("parts.kit_absent")
def kit_absent(ctx, step, p):
    allowed = set(p.get("allowed_types") or [])
    kit = [t for t in ctx.tracks if is_type(ctx, t, p["kit_types"]) and not is_type(ctx, t, allowed)]
    bad = [f"{t}: a kit voice ({sorted(types_of(ctx, t))})" for t in kit]
    perc = [t for t in ctx.tracks if ctx.is_drum(t) and t not in kit]
    for t in perc:
        ns = [n for n in ctx.notes("written", [t]) if (n["vel"] or 0) > 0]
        by = {}
        for n in ns:
            by.setdefault(n["bar"], {})[round(n["pos16"] % 16, 1)] = n["vel"]
        bb = 0
        for b, h in by.items():
            if 4.0 in h and 12.0 in h:
                other = [v for q, v in h.items() if q in (0.0, 8.0)]
                if min(h[4.0], h[12.0]) > (max(other) if other else 0) * p["accent_ratio"]:
                    bb += 1
        if by and bb / len(by) >= p["backbeat_share"]:
            bad.append(f"{t}: accents 2 and 4 in {bb}/{len(by)} bars")
    return R(len(bad), 0, fail=bool(bad), items=bad)


# ---------------------------------------------------------------- performance

@check("performance.repeat_variation")
def repeat_variation(ctx, step, p):
    mb = motif_bars(ctx)
    if mb is None:
        return skip("no motif declared (melody.marks.motif {bars})")
    sts = lead_statements(ctx, int(mb))
    if len(sts) < 2:
        return skip("fewer than two statements of the motif")

    def sig(st):   # the written velocities: the hand's random jitter is not a chosen variation
        return [(round((n["vel"] or 0) / p["vel_step"]), n.get("art"), round(n["dur16"], 1)) for n in st]
    sg = [sig(s) for s in sts]
    bad = []
    for w in range(1, len(sg), p["every"]):
        grp = sg[w:w + p["every"]]
        if len(grp) < p["every"]:
            break
        if all(g == sg[w - 1] for g in grp):
            bad.append(f"statements {w + 1}-{w + p['every']}: identical velocity shape and articulation")
    return R(len(bad), 0, fail=bool(bad), items=bad)


@check("performance.glide_range")
def glide_range(ctx, step, p):
    out, bad = {}, []
    for t in ctx.tracks:
        ns = [n for n in ctx.notes("written", [t]) if n.get("glide")]
        if not ns:
            continue
        g = inst_of(ctx, t).get("glide_ms")
        if g is None:
            continue
        out[t] = g
        if not p["lo_ms"] <= float(g) <= p["hi_ms"]:
            bad.append(f"{t}: glide_ms {g}")
    if not out:
        return na("no glides with a declared glide_ms")
    return R(out, [p["lo_ms"], p["hi_ms"]], fail=bool(bad), items=bad)


# ---------------------------------------------------------------- detail

def _exits(ctx):
    return {a.get("name"): a for a in (ctx.P or {}).get("arrangement", [])}


@check("detail.section_setup")
def section_setup(ctx, step, p):
    ss = secs(ctx)
    arr = _exits(ctx)
    fills = {s for s, _ in fills_of(ctx)}
    dd = ctx.marks("detail").get("devices") or []
    bad, n = [], 0
    for i, s in enumerate(ss):
        if i == 0 or not kinds_match(sec_kind(ctx, s["name"]), p["kinds"]):
            continue
        n += 1
        prev = ss[i - 1]["name"]
        a = arr.get(prev) or {}
        dev = bool(a.get("exit")) or bool(a.get("fill")) or prev in fills or \
            bool((arr.get(s["name"]) or {}).get("enter")) or \
            any(isinstance(d, dict) and d.get("sec") in (prev, s["name"]) for d in dd)
        if not dev:
            bad.append(f"{s['name']}: no device or drop-out at the end of {prev}")
    if not n:
        return skip(f"no {p['kinds']} section after the first")
    return R(n - len(bad), n, fail=bool(bad), items=bad)


def dropouts(ctx):
    out = []
    for a in (ctx.P or {}).get("arrangement", []):
        ex = a.get("exit") or {}
        if isinstance(ex.get("cut"), dict):
            tr = ex["cut"].get("tracks", "all")
            out.append({"sec": a["name"], "beats": float(ex["cut"].get("beats", 1)),
                        "tracks": "all" if tr in ("all", ["all"]) else list(tr), "keep": []})
        if ex.get("silence"):
            out.append({"sec": a["name"], "beats": float(ex["silence"]), "tracks": "all", "keep": []})
    for d in ctx.marks("detail").get("dropouts") or []:
        out.append({"sec": d.get("sec"), "beats": float(d.get("beats", 4)), "tracks": d.get("tracks", "all"),
                    "keep": d.get("keep") or []})
    return out


def _first_after(a, hop):
    """The start time env_db reads from so its first frame lies wholly after `a`: the meta's frames are centred
    (frame k spans k*hop +- hop/2), and a float edge (031: a / hop = 3635.99999) used to let the frame that straddles
    the cut in, which read the bar before's level (chorus 3b's one-beat cut at 21 dB, the stems at -180 dB after)."""
    return (math.ceil(a / hop + 0.5 - 1e-6) + 1e-3) * hop


@check("detail.dropout_depth", needs=("render",))
def dropout_depth(ctx, step, p):
    """Per declared drop-out (detail.marks.dropouts): each named track's level in the drop-out window against the
    bar before it, from the render's per-track envelopes after the silence exits (a full drop-out also counts buses
    and returns); fails under min_db (tracks under floor_db before it are skipped)."""
    ds = dropouts(ctx)
    if not ds:
        return na("no drop-out declared")
    n = A.need(ctx)
    if n:
        return n
    ms = {s["name"]: s for s in meta_secs(ctx)}
    meta = ctx.meta() or {}
    kr = meta.get("k_rms") or {}
    st = (kr.get("tracks") if kr else meta.get("stems_rms")) or {}
    if not st:
        return skip("no stems_rms in the render's meta")
    hop0 = meta.get("rms_hop", 0.05)

    def env(t):   # the signal as it reaches the mix (k_rms: after the silence exits) or, on an older render, the stem
        if t in st and len(st[t]):
            return np.asarray(st[t], float) ** 2, hop0
        return None, hop0
    bad, vals = [], {}
    for d in ds:
        s = ms.get(d["sec"])
        if not s:
            continue
        beat = bar_s(s) / 4
        b, a = s["end"], s["end"] - d["beats"] * beat
        r0 = a - 4 * beat
        names = list(st) if d["tracks"] == "all" else [t for t in d["tracks"] if t in st]
        names = [t for t in names if t not in d["keep"]]
        extra = {}
        if kr and d["tracks"] == "all" and not d["keep"]:   # a full drop-out: buses' and returns' tails count too
            extra = {f"{lab} {n}": v for k, lab in (("buses", "bus"), ("returns", "return"))
                     for n, v in (kr.get(k) or {}).items()}
        worst = None
        for t in names + list(extra):
            e, hop = (np.asarray(extra[t], float) ** 2, hop0) if t in extra else env(t)
            if e is None:
                continue
            ref, win = A.env_db(e, hop, r0, a - hop), A.env_db(e, hop, _first_after(a, hop), b)
            if ref is None or win is None or ref < p["floor_db"]:
                continue
            drop = ref - win
            worst = drop if worst is None else min(worst, drop)
            if drop < p["min_db"]:
                bad.append(f"{d['sec']} {t}: {drop:.1f} dB under the bar before")
        vals[d["sec"]] = rnd(worst, 1) if worst is not None else None
    return R(vals, p["min_db"], fail=bool(bad), items=bad,
             note="per track, after the silence exits; in a full drop-out also every bus and return (tails included)"
             if kr else "per stem (tails of the stem included); this render's meta has no bus or return envelopes: "
             "render again")


# the drum kit's own pieces (kick, snare, hats, ride, crash, toms): Groove's and the drummer's, never an overdub
KIT_PIECE_TYPES = (set(KIT_KICK) | set(HAT_TYPES) | set(RIDE_TYPES) | {
    "snare", "kitsnare", "jazzsnare", "snare909", "rim", "rim909", "brushes", "crash", "kitcrash",
    "tom", "kittom", "jazztom", "tom909", "kickclick"}) - set(OVERDUB_TYPES)


def kit_member(ctx, t):
    """True for a drum-kit piece: an own-synth kit type, or a bankkit piece of a drum kit (a sampled kit.* definition,
    or a synth kit whose piece plays a kit type). Overdub types (shaker, tambourine, claps...) are never kit pieces."""
    if is_type(ctx, t, OVERDUB_TYPES):
        return False
    if is_type(ctx, t, KIT_PIECE_TYPES):
        return True
    tr = ctx.tracks.get(t) or {}
    insts = [tr.get("inst")] if tr.get("inst") else [la.get("inst") for la in tr.get("layers") or []]
    for inst in insts:
        if not isinstance(inst, dict) or inst.get("type") != "bankkit":
            continue
        try:
            import bank as BK
            did, d, _ = BK.resolve_inst(inst, ctx.genre)
        except Exception:
            continue
        pcs = (d.get("synth") or {}).get("pieces")
        if pcs is not None:
            if (pcs.get(inst.get("piece")) or {}).get("type") in KIT_PIECE_TYPES:
                return True
        elif str(did).startswith("kit.") and inst.get("piece") not in OVERDUB_TYPES:
            return True
    return False


@check("detail.sweetening_level", needs=("render",))
def sweetening_level(ctx, step, p):
    """Per section, from the render's stem envelopes: each percussion overdub's level under the snare's; fails under
    min_under_db."""
    # overdubs: overdub types, or other percussion (role perc) that is not a piece of the drum kit (the kit's fill
    # toms carry role perc in pop_rock's palette; they are Groove's, not sweetening)
    sw = [t for t in ctx.tracks if is_type(ctx, t, OVERDUB_TYPES)
          or (ctx.role(t) in ("perc",) and not kit_member(ctx, t))]
    sn = [t for t in snares(ctx) if t not in sw]
    if not sw or not sn:
        return na("no sweetening, or no snare")
    n = A.need(ctx)
    if n:
        return n
    es, hop = A.stem_env(ctx, sn)
    if es is None:
        return skip("no snare stem")
    bad, vals = [], {}
    for t in sw:
        e, _ = A.stem_env(ctx, [t])
        if e is None:
            continue
        for s in meta_secs(ctx):
            a, b = A.env_db(e, hop, s["start"], s["end"]), A.env_db(es, hop, s["start"], s["end"])
            if a is None or b is None or a < -80 or b < -80:
                continue
            d = b - a
            vals[f"{t}@{s['name']}"] = rnd(d, 1)
            if d < p["min_under_db"]:
                bad.append(f"{t} in {s['name']}: {d:.1f} dB under the snare")
    if not vals:
        return skip("sweetening and snare never sound together")
    return R(vals, p["min_under_db"], fail=bool(bad), items=bad, note="section RMS of the stems")


def device_list(ctx):
    """[(kind, section)] of the arrangement's enter and exit devices and the detail layer's own."""
    out = []
    for a in (ctx.P or {}).get("arrangement", []):
        for side in ("enter", "exit"):
            for k in (a.get(side) or {}):
                out.append((k, a["name"]))
        if a.get("fill"):
            pn = str((a["fill"] or {}).get("pattern", "")) if isinstance(a["fill"], dict) else str(a["fill"])
            if re.search(r"roll|build", pn, re.I):
                out.append(("build_roll", a["name"]))
    for d in ctx.marks("detail").get("devices") or []:
        if isinstance(d, dict) and d.get("kind"):
            out.append((str(d["kind"]), d.get("sec")))
    for t in ctx.tracks:
        for ty in types_of(ctx, t):
            if ty in ("impact", "braam", "whoosh", "shepard", "subdrop"):
                for s in {n["sec"] for n in ctx.notes("written", [t])}:
                    out.append((ty, s))
    return out


@check("detail.device_kinds")
def device_kinds(ctx, step, p):
    g = strand_gate(ctx, p)
    if g:
        return g
    deny = set(p["deny"])
    bad = sorted({f"{k} in {s}" for k, s in device_list(ctx) if k in deny})
    return R(len(bad), 0, fail=bool(bad), items=bad, note=f"not allowed in this strand: {sorted(deny)}")


@check("detail.device_rate")
def device_rate(ctx, step, p):
    des = [t for t in ctx.tracks if is_type(ctx, t, p["types"])]
    if not des:
        return na("no signature device track")
    ss = secs(ctx)
    acts = {s["name"]: act_of(ctx, s["name"]) for s in ss}
    bounds = [s["bar0"] - 1 for i, s in enumerate(ss) if i and acts[s["name"]] != acts[ss[i - 1]["name"]]]
    bad = []
    for t in des:
        ns = [n for n in ctx.notes("written", [t]) if acts.get(n["sec"]) != "climax"]
        bars = sorted({n["bar"] for n in ns})
        for a, b in zip(bars, bars[1:]):
            if b - a < p["per_bars"]:
                bad.append(f"{t}: bars {a + 1} and {b + 1} (closer than {p['per_bars']})")
        allb = {n["bar"] for n in ctx.notes("written", [t])}
        if len(bounds) >= 2 and all(any(abs(x - b0) <= 1 for x in allb) for b0 in bounds):
            bad.append(f"{t}: at every act boundary")
    return R(len(bad), 0, fail=bool(bad), items=bad[:12], note="climax act exempt from the spacing")


# ---------------------------------------------------------------- mix

@check("mix.drums_on_top", needs=("render",))
def drums_on_top(ctx, step, p):
    """Per hook section, from the render's stem envelopes: every melodic stem (bass, 808 and vocal exempt) at most
    tol_db over the kick and the snare."""
    n = A.need(ctx)
    if n:
        return n
    k, s = kicks(ctx), snares(ctx)
    if not k or not s:
        return na("no kick or snare")
    st = (ctx.meta() or {}).get("stems_rms") or {}
    mel = [t for t in st if t in ctx.tracks and not ctx.is_drum(t) and t not in lows(ctx)
           and ctx.role(t) not in ("vocal",)]
    hooks = [x for x in meta_secs(ctx) if kinds_match(sec_kind(ctx, x["name"]), p.get("sections") or ["hook"])]
    if not hooks:
        return skip("no hook section")
    bad = []
    for x in hooks:
        lv = {}
        for t in [*k, *s, *mel]:
            e, hop = A.stem_env(ctx, [t])
            if e is not None:
                lv[t] = A.env_db(e, hop, x["start"], x["end"])
        dk = max((lv[t] for t in k if lv.get(t) is not None), default=None)
        ds = max((lv[t] for t in s if lv.get(t) is not None), default=None)
        for t in mel:
            v = lv.get(t)
            if v is None or v < -80:
                continue
            for nm, d in (("kick", dk), ("snare", ds)):
                if d is not None and v > d + p["tol_db"]:
                    bad.append(f"{x['name']}: {t} {v - d:+.1f} dB over the {nm}")
    return R(len(bad), 0, fail=bool(bad), items=bad, note="section RMS of the stems (not short-term LUFS)")


@check("mix.stage")
def mix_stage(ctx, step, p):
    bad = []
    centre = set(kicks(ctx)) | {t for t in snares(ctx) if ctx.role(t) != "clap"} | set(ctx.bass_tracks()) | \
        set(ctx.lead_tracks())
    for t in sorted(centre):
        pn = pans(ctx, t)
        if max(abs(x) for x in pn) > p["centre_max"] + 1e-9:
            bad.append(f"{t}: pan {pn}")
    if not p.get("no_pair") and guitar_pair_tracks(ctx, p["pair_min"]) is None and len(guitars(ctx)) >= 2:
        bad.append(f"no rhythm-guitar pair at ±{p['pair_min']}")
    return R(len(bad), 0, fail=bool(bad), items=bad)


def _eq_cuts(fx, lo, hi):
    out = []
    for f in fx:
        if f.get("type") == "eq" and lo <= float(f.get("hz", 0)) <= hi:
            out.append(float(f.get("gain_db", 0)))
        if f.get("type") == "mseq":
            out += _eq_cuts(f.get("mid") or [], lo, hi)
    return out


@check("mix.lead_slot")
def lead_slot(ctx, step, p):
    gs = guitars(ctx)
    if not gs:
        return na("no guitars")
    buses = (ctx.P or {}).get("buses") or {}
    bad, vals = [], {}
    for t in gs:
        cuts = _eq_cuts(fx_all(ctx, t), p["lo_hz"], p["hi_hz"])
        b = (ctx.tracks.get(t) or {}).get("bus")
        if b in buses:
            cuts += _eq_cuts(buses[b].get("fx") or [], p["lo_hz"], p["hi_hz"])
        ok = [c for c in cuts if -p["cut_db"][1] - 1e-9 <= c <= -p["cut_db"][0] + 1e-9]
        vals[t] = cuts
        if not ok:
            bad.append(f"{t}: no cut of {p['cut_db'][0]}-{p['cut_db'][1]} dB at {p['lo_hz']}-{p['hi_hz']} Hz ({cuts})")
    return R(vals, p["cut_db"], fail=bool(bad), items=bad,
             note="the guitar track's or its bus's static EQ (automated cuts are not read)")


SEND_KEYS = ("send_reverb", "send_delay", "sends")
DEVICE_KEYS = ("impact", "crash", "downlifter", "riser", "reverse", "rise")


def _sends_only(P, keep):
    """A copy of the project whose sends come only from the tracks and buses in `keep` (the others' static sends
    and section send rides removed) and with no transition devices (their bus feeds the shared reverb)."""
    import copy
    Q = copy.deepcopy(P)
    for coll in (Q.get("tracks") or {}, Q.get("buses") or {}):
        for n, tr in coll.items():
            if n not in keep and isinstance(tr, dict):
                for k in SEND_KEYS:
                    tr.pop(k, None)
    for sec in Q.get("arrangement") or []:
        for k in ("enter", "exit"):
            for d in DEVICE_KEYS:
                (sec.get(k) or {}).pop(d, None)
        for n, au in (sec.get("auto") or {}).items():
            if n not in keep and isinstance(au, dict):
                for k in SEND_KEYS:
                    au.pop(k, None)
    return Q


def wet_measure(ctx, lead):
    """The lead's and the band's wet-to-dry figures, measured: two window renders of the peak section (the
    stem_bands choice), one with only the lead's sends, one with only the band's; in each, BS.1770 gated loudness
    (A.gated_lufs over the meta's k_rms) of the dry signal minus that of the returns. Lead dry: the lead tracks;
    band dry: the other tracks on no bus and the top-level buses less the lead. -> {section, lead_under, band_under}
    (None where that side has no wet or no dry signal)."""
    def f():
        import json
        import clarity as CL
        import studio as ST
        P = json.load(open(ctx.render["project"]))
        meta = ctx.meta()
        lv = CL.section_levels(meta)
        sx = max(meta["sections"], key=lambda x: lv[x["name"]])
        t0, t1 = sx["start"], sx["end"]
        pre = 2 * 4 * 60.0 / P["bpm"]
        band = [n for n in list(P.get("tracks") or {}) + list(P.get("buses") or {}) if n not in lead]

        def side(keep, dry_of_lead):
            _, m = A.ctx_quiet(lambda: ST.render(_sends_only(P, set(keep)), window=(t0, t1), pre_roll=pre))
            kr, hop, off = m.get("k_rms") or {}, m.get("rms_hop", 0.05), m.get("window_offset", 0.0)
            sq = {k: {n: np.asarray(v, float) ** 2 for n, v in (kr.get(k) or {}).items()}
                  for k in ("tracks", "buses", "returns")}
            allv = [v for d in sq.values() for v in d.values() if len(v)]
            if not allv:
                return None
            n = min(len(v) for v in allv)
            dry = np.zeros(n)
            if dry_of_lead:
                for t in lead:
                    if t in sq["tracks"]:
                        dry += sq["tracks"][t][:n]
            else:
                trs, bus = P.get("tracks") or {}, P.get("buses") or {}
                for t, v in sq["tracks"].items():
                    if t not in lead and not (trs.get(t) or {}).get("bus"):
                        dry += v[:n]
                for b, v in sq["buses"].items():
                    if not (bus.get(b) or {}).get("bus"):
                        lin = sum((sq["tracks"][t][:n] for t in lead if t in sq["tracks"] and A._reaches(P, t, b)),
                                  np.zeros(n))
                        dry += np.maximum(v[:n] - lin, 0.0)
            wet = sum((v[:n] for r, v in sq["returns"].items() if r != "(fx)"), np.zeros(n))
            a, b = t0 - off, t1 - off
            ld, lw = A.gated_lufs(dry, hop, a, b), A.gated_lufs(wet, hop, a, b)
            return None if ld is None or lw is None else ld - lw
        return {"section": sx["name"], "lead_under": side(lead, True), "band_under": side(band, False)}

    def g():  # kept per project file and window (cache.render_memo): a render of the same project renders nothing
        from . import cache as CC
        s = A.window_section(ctx)
        return CC.render_memo(ctx, "wet_measure", [CC.file_digest(ctx.render["project"]), s["start"], s["end"],
                                                   list(lead)], f)
    return ctx._once(("wet_measure", tuple(lead)), g)


def lead_distance(ctx):
    """The brief's ask for a distant lead, recorded by the mix step as `mix.marks.lead_distance` (the brief's own
    words)."""
    return ctx.marks("mix").get("lead_distance")


@check("mix.wet_dry", needs=("render",))
def wet_dry(ctx, step, p):
    """Two window renders of the peak section (only the lead's sends, only the band's sends), K-weighted gated
    loudness: how far the lead's returns sit under its dry signal (within range_db) and how much wetter the lead is
    than the band (at most max_over_band_db). The range applies when the lead is wetter than the band or the brief
    asks for distance."""
    lt = [t for t in ctx.lead_tracks()]
    if not lt:
        return skip("no lead")
    n = A.need(ctx)
    if n:
        return n
    w = wet_measure(ctx, lt)
    lead, bd = w["lead_under"], w["band_under"]
    if lead is None:
        return na(f"the lead sends nothing to a return in {w['section']}: dry")
    dist = lead_distance(ctx)
    wetter = bd is None or lead < bd
    val = {"section": w["section"], "lead_under_db": rnd(lead, 1),
           "band_under_db": rnd(bd, 1) if bd is not None else None}
    thr = {"range_db": p["range_db"], "max_over_band_db": p["max_over_band_db"]}
    if not wetter and not dist:
        return R(val, thr, fail=False,
                 note=f"measured in {w['section']} (window renders with only the lead's, then only the band's sends; "
                      "K-weighted gated loudness): the lead is no wetter than its band, so the range does not apply "
                      "(mix.general.R16)")
    bad = []
    if not p["range_db"][0] <= lead <= p["range_db"][1]:
        bad.append(f"lead's returns {lead:.1f} dB under its dry signal, not {p['range_db'][0]:g}-{p['range_db'][1]:g}")
    if bd is not None and bd - lead > p["max_over_band_db"]:
        bad.append(f"lead {bd - lead:.1f} dB wetter than the band ({bd:.1f} dB under)")
    why = "the brief asks for distance" if dist else "the lead is wetter than its band"
    return R(val, thr, fail=bool(bad), items=bad,
             note=f"measured in {w['section']} (window renders with only the lead's, then only the band's sends; "
                  f"K-weighted gated loudness); range applied: {why}")


COMP_TYPES = ("comp", "glue", "compressor")


def gr_db(x_in, x_out, sr=44100, win_s=0.1, floor_db=40.0):
    """Gain reduction of a compressor from its input and output (2, n): per 100 ms window, input RMS minus output
    RMS in dB (pedalboard's Compressor has no makeup gain, so the difference is the reduction); windows more than
    `floor_db` under the loudest input window are left out. -> (mean, max) in dB, or None when silent."""
    w = max(int(sr * win_s), 1)
    n = min(x_in.shape[-1], x_out.shape[-1]) // w * w
    if n < w:
        return None
    a = np.sqrt(np.mean(np.asarray(x_in, np.float64)[..., :n].reshape(-1, n // w, w) ** 2, axis=(0, 2)))
    b = np.sqrt(np.mean(np.asarray(x_out, np.float64)[..., :n].reshape(-1, n // w, w) ** 2, axis=(0, 2)))
    ok = a > a.max() * 10 ** (-floor_db / 20) if a.max() > 0 else np.zeros_like(a, bool)
    if not ok.any():
        return None
    g = np.maximum(20 * np.log10((a[ok] + 1e-12) / (b[ok] + 1e-12)), 0.0)
    return float(g.mean()), float(g.max())


def bus_gr(ctx, buses):
    """{bus: (mean, max) dB} of every compressor on the named buses, measured in a window render of the loudest
    section (the stem_bands hook pattern): studio.apply_fx is wrapped so a bus chain runs one fx at a time and each
    compressor's input and output are kept (mix_space.split_comp). mix.aliasing's window render measures the same
    when it runs first (mix_space.shared_bus_gr), and the result is kept per what the buses' input reads
    (mix_space.nl_inputs with the compressor types, buses only; cache.render_memo): a change that does not reach
    a compressor bus (a return, a send, another track's sound) renders nothing (031 retro G25)."""
    from . import mix_space as MS

    def f():
        import json
        import clarity as CL
        import studio as ST
        sh = MS.shared_bus_gr(ctx, buses)
        if sh is not None:
            return sh
        P = json.load(open(ctx.render["project"]))
        meta = ctx.meta()
        lv = CL.section_levels(meta)
        sx = max(meta["sections"], key=lambda x: lv[x["name"]])
        t0, t1 = sx["start"], sx["end"]
        pre = 2 * 4 * 60.0 / P["bpm"]
        a0, a1 = int(round((t0 - max(0.0, t0 - pre)) * 44100)), int(round((t1 - max(0.0, t0 - pre)) * 44100))
        orig, out = ST.apply_fx, {}

        def wrapped(st, fx_list, bpm, owner=None):
            if owner not in buses or not any((x or {}).get("type") in COMP_TYPES for x in fx_list or []):
                return orig(st, fx_list, bpm, owner=owner)
            return MS.split_comp(orig, st, fx_list, bpm, owner, a0, a1, out)
        ST.apply_fx = wrapped
        try:
            A.ctx_quiet(lambda: ST.render(P, window=(t0, t1), pre_roll=pre))
        finally:
            ST.apply_fx = orig
        return {"section": sx["name"], "gr": {b: (max(m for m, _ in v), max(x for _, x in v)) for b, v in out.items()}}

    def g():
        from . import cache as CC
        ins = MS.nl_inputs(ctx, set(COMP_TYPES), [], buses_only=True) if CC.enabled() and ctx.sdir else None
        if ins is None:                                # not narrowed: the project file and the window
            s = A.window_section(ctx)
            ins = [CC.file_digest(ctx.render["project"]), s["start"], s["end"]]
        return CC.render_memo(ctx, "bus_gr", [ins, sorted(buses), list(COMP_TYPES)], f)
    return ctx._once(("bus_gr", tuple(sorted(buses))), g)


def track_gr(ctx, tracks):
    """{track: {"section", "gr": [mean, max] dB or None}}: the gain reduction of the compressors in each named track's
    own chain (the hardest working one), measured in a window render of that track alone over the section where its
    stem is loudest (mix_space.split_comp, on the side: the track's audio stays the whole chain's)."""
    from . import mix_space as MS

    def one(t):
        import json
        import studio as ST
        P = json.load(open(ctx.render["project"]))
        sx, t0, t1 = where[t]
        pre = 2 * 4 * 60.0 / P["bpm"]
        a = t0 - max(0.0, t0 - pre)
        a0, a1 = int(round(a * 44100)), int(round((a + t1 - t0) * 44100))
        orig, out = ST.apply_fx, {}

        def wrapped(st, fx_list, bpm, owner=None):
            if owner == t:
                MS.split_comp(orig, np.array(st, np.float32), fx_list or [], bpm, owner, a0, a1, out)
            return orig(st, fx_list, bpm, owner=owner)
        ST.apply_fx = wrapped
        try:
            A.ctx_quiet(lambda: ST.render(P, solo=t, window=(t0, t1), pre_roll=pre, quiet=True))
        finally:
            ST.apply_fx = orig
        v = out.get(t)
        return {"section": sx, "gr": [rnd(max(m for m, _ in v), 1), rnd(max(x for _, x in v), 1)] if v else None}

    def g():
        from . import cache as CC
        return {t: CC.render_memo(ctx, "track_gr", [CC.file_digest(ctx.render["project"]), t, where[t]],
                                  lambda t=t: one(t)) for t in where}
    where = {}
    for t in dict.fromkeys(tracks):
        e, hop = A.stem_env(ctx, [t])
        lv = {} if e is None else {(s["name"], s["start"], s["end"]): A.env_db(e, hop, s["start"], s["end"])
                                   for s in ctx.meta()["sections"]}
        lv = {k: v for k, v in lv.items() if v is not None and v > -90}
        if lv:
            where[t] = list(max(lv, key=lv.get))
    return ctx._once(("track_gr", tuple(sorted(where))), g)


def bus_members(P, bname):
    """The tracks that reach a bus, directly or through the buses that feed it."""
    buses = P.get("buses") or {}
    out, todo, seen = [], [bname], set()
    while todo:
        b = todo.pop()
        if b in seen:
            continue
        seen.add(b)
        out += [t for t, tr in (P.get("tracks") or {}).items() if (tr or {}).get("bus") == b]
        todo += [c for c, v in buses.items() if (v or {}).get("bus") == b]
    return out


def bus_limits(ctx, P, bname, p):
    """(max_ratio, max_gr_db, kind) for one bus: `by_kind.drums` where every track on the bus is a drum, else the
    check's own max_ratio and max_gr_db."""
    mem = bus_members(P, bname)
    k = (p.get("by_kind") or {}).get("drums")
    if k and mem and all(ctx.is_drum(t) for t in mem):
        return k.get("max_ratio", p["max_ratio"]), k.get("max_gr_db", p["max_gr_db"]), "drums"
    return p["max_ratio"], p["max_gr_db"], None


@check("mix.bus_compression")
def bus_compression(ctx, step, p):
    P = ctx.P or {}
    chains = {f"bus {b}": (v.get("fx") or []) for b, v in (P.get("buses") or {}).items()}
    mixfx = ((P.get("mix") or {}).get("fx") or [])
    bad, vals, notes = [], {}, []
    comp_buses = []
    lim = {nm: bus_limits(ctx, P, nm[4:], p) for nm in chains}
    lim["mix bus"] = (p["max_ratio"], p["max_gr_db"], None)
    for nm, fx in list(chains.items()) + [("mix bus", mixfx)]:
        for f in fx:
            if f.get("type") in COMP_TYPES:
                r = float(f.get("ratio", 4))   # studio.apply_fx's default ratio
                vals[nm] = {"ratio": r}
                if lim[nm][2]:
                    vals[nm]["limits"] = lim[nm][2]
                if r > lim[nm][0] + 1e-9:
                    bad.append(f"{nm}: ratio {r:g}:1 (at most {lim[nm][0]:g}:1)")
                if nm.startswith("bus "):
                    comp_buses.append(nm[4:])
    if mixfx and any(f.get("type") in COMP_TYPES for f in mixfx):
        notes.append("mix.fx is not rendered by the engine (the mix-bus glue is the master's): ratio only")
    if comp_buses and ctx.render is not None:
        g = bus_gr(ctx, comp_buses)
        for b in comp_buses:
            m = (g["gr"] or {}).get(b)
            if m is None:
                continue
            vals[f"bus {b}"].update(gr_mean_db=rnd(m[0], 1), gr_max_db=rnd(m[1], 1))
            mx = lim[f"bus {b}"][1]
            if m[1] > mx + 1e-9:
                bad.append(f"bus {b}: gain reduction up to {m[1]:.1f} dB in {g['section']} (at most {mx:g})")
        notes.append(f"gain reduction measured on 100 ms windows of {g['section']} (window render)")
    elif comp_buses:
        notes.append("no render of these layers: gain reduction not measured, ratio only")
    rep = ctx.master_report() if hasattr(ctx, "master_report") else None
    glue = (rep or {}).get("glue") if isinstance(rep, dict) else None
    if glue:
        vals["master glue"] = {"gr_mean_db": glue.get("gr_mean"), "gr_max_db": glue.get("gr_max")}
        notes.append("master glue reported, not judged (the master's own stage)")
    if not vals:
        return na("no bus compressor")
    return R(vals, {"max_ratio": p["max_ratio"], "max_gr_db": p["max_gr_db"]}, fail=bool(bad), items=bad,
             note="; ".join(notes) or None)


@check("mix.fx_allowed")
def fx_allowed(ctx, step, p):
    deny = set(p["deny"])
    P = ctx.P or {}
    bad = []
    for t in ctx.tracks:
        for f in fx_all(ctx, t):
            if f.get("type") in deny:
                bad.append(f"{t}: {f['type']}")
        if ctx.role(t) in (p.get("deny_roles") or []) or types_of(ctx, t) & set(p.get("deny_types") or []):
            bad.append(f"{t}: role or instrument {ctx.role(t)!r} not allowed")
    for b, v in (P.get("buses") or {}).items():
        for f in v.get("fx") or []:
            if f.get("type") in deny:
                bad.append(f"bus {b}: {f['type']}")
    return R(len(bad), 0, fail=bool(bad), items=bad, note=f"denied: {sorted(deny)}")


# ---------------------------------------------------------------- master

def _master_or_fail(ctx):
    from . import master_checks as MC
    rep, e = MC.report(ctx)
    if e:
        return None, e
    x = A.audio(ctx, "master")
    if x is None:
        return None, skip("no master WAV")
    return x, None


@check("master.loud_section_lufs", needs=("master",))
def loud_section_lufs(ctx, step, p):
    """Relative form (default): the loud sections' short-term maximum minus integrated, at most max_over_lu.
    Band form (a `band` [lo, hi] param, shared with dubstep): the median short-term loudness over the loudest of
    those sections lies in the band; error above, warn below."""
    x, e = _master_or_fail(ctx)
    if e:
        return e
    integ = A.lufs(x)
    ms = meta_secs(ctx)
    hooks = [s for s in ms if kinds_match(sec_kind(ctx, s["name"]), p.get("sections") or ["hook"])] or ms
    st = short_term(x)
    if p.get("band"):
        lo, hi = p["band"]
        meds = [(float(np.median(v)), s["name"]) for s in hooks
                for v in [[y for t, y in st if s["start"] <= t and t + 3 <= s["end"] + 1e-6]] if v]
        if not meds:
            return skip("no short-term reading inside the sections")
        v, name = max(meds)
        return R(rnd(v, 1), [lo, hi], fail=v > hi, soft=v < lo, note=f"median short-term over {name}")
    mx = max((v for t, v in st if any(s["start"] <= t and t + 3 <= s["end"] + 1e-6 for s in hooks)), default=None)
    if mx is None or integ is None:
        return skip("no short-term reading inside the sections")
    d = mx - integ
    return R(rnd(d, 2), p["max_over_lu"], fail=d > p["max_over_lu"],
             note=f"short-term (3 s) maximum {mx:.1f} LUFS against integrated {integ:.1f}")


@check("master.climax_short_term", needs=("master",))
def climax_short_term(ctx, step, p):
    """The master's maximum short-term (3 s) loudness; fails outside `range`."""
    g = strand_gate(ctx, p)
    if g:
        return g
    x, e = _master_or_fail(ctx)
    if e:
        return e
    st = short_term(x)
    if not st:
        return skip("track too short")
    mx = max(v for _, v in st)
    lo, hi = p["range"]
    return R(rnd(mx, 2), p["range"], fail=not lo <= mx <= hi, note="maximum short-term (3 s) loudness of the master")


@check("master.no_inversion", needs=("master",))
def no_inversion(ctx, step, p):
    """Per chorus on the master: its loudness over the verse before it by at least min_lu."""
    x, e = _master_or_fail(ctx)
    if e:
        return e
    lv = A.section_lufs(ctx, "master") or {}
    ss = secs(ctx)
    bad, last_v = [], None
    for s in ss:
        k = sec_kind(ctx, s["name"])
        if kinds_match(k, ["verse"]):
            last_v = s["name"]
        elif kinds_match(k, ["chorus"]) and last_v:
            a, b = lv.get(last_v), lv.get(s["name"])
            if a is not None and b is not None and b <= a + p["min_lu"]:
                bad.append(f"{s['name']} {b:.1f} LUFS not over {last_v} {a:.1f}")
    return R(len(bad), 0, fail=bool(bad), items=bad)


def dynamic_complexity(x, frame_s=0.2):
    """An approximation of Essentia's DynamicComplexity (Streich 2007): frame loudness in dB (0.2 s frames), the
    mean absolute deviation from a power-weighted global level; silence at the ends ignored. Not calibrated
    against Essentia (not installable here; the exact weighting is unverified): compare with catalogue values
    loosely."""
    y = x.mean(0).astype(np.float64)
    n = int(frame_s * 44100)
    k = len(y) // n
    if k < 2:
        return None
    e = (y[:k * n].reshape(k, n) ** 2).mean(1)
    db = 10 * np.log10(e + 1e-20)
    keep = np.flatnonzero(db > -90)
    if len(keep) < 2:
        return None
    db = db[keep[0]:keep[-1] + 1]
    w = 10 ** (db / 10)
    g = float(np.sum(w * db) / np.sum(w))
    return float(np.mean(np.abs(db - g)))


@check("master.dynamic_complexity", needs=("master",))
def dynamic_complexity_check(ctx, step, p):
    """The master's dynamic complexity (loudness-weighted mean absolute deviation of 0.2 s frame loudness, an
    approximation of Essentia's); fails under min."""
    x, e = _master_or_fail(ctx)
    if e:
        return e
    v = dynamic_complexity(x)
    if v is None:
        return skip("track too short")
    return R(rnd(v, 2), p["min"], fail=v < p["min"],
             note="an approximation of Essentia's dynamic complexity, not calibrated against it")
