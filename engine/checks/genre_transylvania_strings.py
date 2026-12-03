"""Checks of the genre `transylvania_strings` (docs/genres/transylvania_strings/*.md "Checks needed"): the village
string band of violin, kontra (three-string viola bowing chords) and bowed bass. Off in base.d/transylvania_strings.json,
switched on by engine/genres/transylvania_strings/checks.json.

Declarations they read:
  form.marks.sections[sec] (or the arrangement entry):
      dance     the dance the section belongs to: a name ("lassú csárdás", "învârtita", ...) or {"name", "rhythm"}
      rhythm    the kontra rhythm, when the dance name is not in DANCES or the band plays it otherwise:
                rubato | limping_duvo | slow_duvo | fast_duvo | esztam
      ending    true: the closing section (it may slow down)
  form.marks.cycle_order: a reason, when the dances do not run from slow to fast
  harmony.marks.harmonisation: "mixture" (major triads on the tune's pillar notes; the default) or "functional"
  palette.marks.kontra: "three_string" (default; chords inside G3-A4) or "four_string"

Kontra rhythms and tempo ranges: I. Pávai, Az erdélyi és a moldvai magyarság népi tánczenéje (1993), pp. 87-95; the
dance table: the same pages and P. Árendás, A kontra mint kísérőhangszer... (DLA, 2018), chapter 7.
One pattern bar is four quarter pulses (16 steps); in dances counted in 2/4 it holds two bars.
"""
import unicodedata

from .registry import check
from .music import R, skip, na, rnd
from .genre import fsec, secs, sec_bars

RHYTHMS = ("rubato", "limping_duvo", "slow_duvo", "fast_duvo", "esztam")

# dance name (folded: lower case, no diacritics, single spaces) -> kontra rhythm
DANCES = {
    # the slowest couple dances: an asymmetric (limping) slow dűvő
    "akasztos": "limping_duvo", "lassu cigany tanc": "limping_duvo", "lassu ciganytanc": "limping_duvo",
    "szeki lassu": "limping_duvo", "lassu": "limping_duvo", "purtata": "limping_duvo",
    "de-a lungul": "limping_duvo", "de-a lungu": "limping_duvo", "impiedecata": "limping_duvo",
    "romaneste de purtat": "limping_duvo", "joc romanesc": "limping_duvo",
    # steady slow dűvő: the kontra in quarters, two to a bow
    "lassu csardas": "slow_duvo", "ritka csardas": "slow_duvo", "csardas": "slow_duvo", "cigany tanc": "slow_duvo",
    "ciganytanc": "slow_duvo", "tiganeste": "slow_duvo", "tiganesc": "slow_duvo", "szasztanc": "slow_duvo",
    "szaszka": "slow_duvo", "verbunk": "slow_duvo", "pe doi pasi": "slow_duvo",
    # fast dűvő: the kontra in eighths, two to a bow (men's dances and turning couple dances)
    "ritka magyar": "fast_duvo", "ritka legenyes": "fast_duvo", "ritka tempo": "fast_duvo",
    "ritka fogasolas": "fast_duvo", "korcsos": "fast_duvo", "tarnaveana": "fast_duvo",
    "fecioreste rar": "fast_duvo", "ungureste rar": "fast_duvo", "haidau": "fast_duvo",
    "suru magyar": "fast_duvo", "suru legenyes": "fast_duvo", "legenyes": "fast_duvo", "suru tempo": "fast_duvo",
    "pontozo": "fast_duvo", "ponturi": "fast_duvo", "fecioreasca": "fast_duvo", "fecioreste": "fast_duvo",
    "barbunc": "fast_duvo", "ungureste iute": "fast_duvo", "invartita": "fast_duvo", "forgatos": "fast_duvo",
    "negyes": "fast_duvo", "magyar": "fast_duvo",
    # esztam: the bass on the beats, the kontra on the off-beats
    "szokos": "esztam", "ritka szokos": "esztam", "osszerazas": "esztam", "suru csardas": "esztam",
    "friss csardas": "esztam", "szapora": "esztam", "hartag": "esztam", "hategana": "esztam",
    "batuta": "esztam", "cingherita": "esztam", "csingeralas": "esztam",
    # no dance: a listening tune (hallgató, keserves, doină, table song)
    "hallgato": "rubato", "keserves": "rubato", "asztali nota": "rubato", "hajnali": "rubato", "doina": "rubato",
    "de masa": "rubato",
}
BEATS = (0.0, 4.0, 8.0, 12.0)
OFFS = (2.0, 6.0, 10.0, 14.0)
EIGHTHS = tuple(float(x) for x in range(0, 16, 2))
TOL = 0.26  # sixteenths


def fold(s):
    s = unicodedata.normalize("NFKD", str(s or "")).replace("ş", "s").replace("ţ", "t")
    s = "".join(c for c in s if not unicodedata.combining(c)).lower()
    return " ".join(s.replace("_", " ").split())


def dance_of(ctx, sec):
    """(name, rhythm) of a section, or (None, None) when nothing is declared."""
    d = fsec(ctx, sec, "dance")
    rh = fsec(ctx, sec, "rhythm")
    name = None
    if isinstance(d, dict):
        name, rh = d.get("name"), rh or d.get("rhythm")
    elif d:
        name = str(d)
    if not rh and name:
        rh = DANCES.get(fold(name))
    return name, rh


def kontra_tracks(ctx):
    return [t for t in ctx.chord_tracks() if not _voice(ctx, t) and t not in ctx.lead_tracks()]


VOICE_TYPES = ("vox", "vox2", "vox2choir", "choir")
VOICE_ROLES = ("choir", "calls", "vocal", "vox", "voice")


def _voice(ctx, t):
    """A wordless synthesised voice (whoops, calls, a choir pad): an instrument, but not a kontra."""
    return ctx.inst_type(t) in VOICE_TYPES or ctx.role(t) in VOICE_ROLES


def _has(onsets, pos):
    return any(abs(o - pos) <= TOL for o in onsets)


def _only(onsets, grid):
    return all(any(abs(o - g) <= TOL for g in grid) for o in onsets)


def _bar_onsets(ctx, tracks):
    """{track: {bar: onset positions inside the bar, in sixteenths}} of the written notes."""
    out = {}
    for n in ctx.notes("written", tracks):
        if n["midi"] is None:
            continue
        out.setdefault(n["track"], {}).setdefault(n["bar"], set()).add(round(n["pos16"] - n["bar"] * 16, 2))
    return {t: {b: _cluster(v) for b, v in d.items()} for t, d in out.items()}


def _cluster(pos):
    """A strummed chord's notes start a fraction of a sixteenth apart: one onset per cluster (its first note)."""
    out = []
    for x in sorted(pos):
        if not out or x - out[-1] > TOL:
            out.append(x)
    return out


# ---------------------------------------------------------------- palette

@check("palette.string_band")
def string_band(ctx, step, p):
    """The band is strings only: 1-2 violins lead, 1-2 kontras, one bass, no drum; wordless voices are not counted."""
    T = [t for t in ctx.tracks if not _voice(ctx, t)]
    if not T:
        return skip("no tracks yet")
    drums = [t for t in T if ctx.is_drum(t)]
    bass = [t for t in T if t in ctx.bass_tracks()]
    leads = [t for t in T if t in ctx.lead_tracks() and t not in bass]
    kontra = [t for t in kontra_tracks(ctx) if t in T]
    bad = []
    if drums:
        bad.append(f"drum tracks {drums}: the string band has no drum")
    if len(bass) != 1:
        bad.append(f"{len(bass)} bass tracks (one)")
    lo, hi = p["kontras"]
    if not lo <= len(kontra) <= hi:
        bad.append(f"{len(kontra)} kontra (chord) tracks ({lo}-{hi})")
    lo, hi = p["leads"]
    if not lo <= len(leads) <= hi:
        bad.append(f"{len(leads)} lead tracks ({lo}-{hi})")
    n = len(T) - len(drums)
    lo, hi = p["players"]
    if not lo <= n <= hi:
        bad.append(f"{n} instruments ({lo}-{hi})")
    return R({"instruments": n, "leads": len(leads), "kontras": len(kontra), "bass": len(bass),
              "drums": len(drums)}, p, fail=bool(bad), items=bad)


# ---------------------------------------------------------------- form

@check("form.dance_cycle")
def dance_cycle(ctx, step, p):
    """Every section names its dance; its tempo sits in the range of the dance's kontra rhythm; a dance never
    slows down (but its ending); the cycle runs from slow to fast (warn)."""
    arr = (ctx.P or {}).get("arrangement") or []
    if not arr:
        return skip("no arrangement yet")
    base = (ctx.P or {}).get("bpm")
    bad, soft, rows = [], [], []
    for a in arr:
        nm = a.get("name")
        name, rh = dance_of(ctx, nm)
        if not name and not rh:
            bad.append(f"{nm}: no dance declared (form.marks.sections[{nm}].dance)")
            continue
        if rh not in RHYTHMS:
            bad.append(f"{nm}: dance '{name}' has no known kontra rhythm (declare `rhythm`: {', '.join(RHYTHMS)})")
            continue
        b = a.get("bpm", base)
        vals = [v for v in (b if isinstance(b, list) else [b]) if isinstance(v, (int, float))]
        rows.append({"sec": nm, "dance": fold(name or rh), "rhythm": rh, "bpm": vals})
        if rh == "rubato" or not vals:
            continue
        lo, hi = p["tempo"][rh]
        for v in vals:
            if not lo <= v <= hi:
                bad.append(f"{nm}: {v} bpm outside {lo}-{hi} ({rh})")
        if vals[-1] < vals[0] - 1e-6 and not fsec(ctx, nm, "ending"):
            bad.append(f"{nm}: slows down ({vals[0]} to {vals[-1]} bpm)")
    timed = [r for r in rows if r["rhythm"] != "rubato" and r["bpm"]]
    for x, y in zip(timed, timed[1:]):
        if x["dance"] == y["dance"] and y["bpm"][0] < x["bpm"][-1] - p["tol_bpm"] \
                and not fsec(ctx, y["sec"], "ending"):
            bad.append(f"{y['sec']}: starts slower than {x['sec']} ended, inside one dance ({y['dance']})")
    if not ctx.marks("form").get("cycle_order"):
        dens = lambda r, v: v * (2 if r["rhythm"] in ("fast_duvo", "esztam") else 1)  # noqa: E731  pulses a minute
        for x, y in zip(timed, timed[1:]):
            if x["dance"] != y["dance"] and dens(y, y["bpm"][0]) < dens(x, x["bpm"][0]) - 1e-6:
                soft.append(f"{y['sec']} ({y['dance']}) is slower than {x['sec']} ({x['dance']}) before it")
    dances = []
    for r in rows:
        if not dances or dances[-1] != r["dance"]:
            dances.append(r["dance"])
    return R({"dances": dances, "sections": len(rows)}, p["tempo"], fail=bool(bad), soft=bool(soft) and not bad,
             items=bad + soft, note="kontra pulses a minute: quarters in the dűvő dances count once, eighths twice")


# ---------------------------------------------------------------- groove / parts

def _bar_ok(rh, k_on, b_on):
    """Does one bar of kontra onsets (and the bass's) carry the rhythm? -> True | False | 'even' (a limp levelled)."""
    if rh == "slow_duvo":
        return all(_has(k_on, x) for x in BEATS) and _only(k_on, EIGHTHS)
    if rh == "fast_duvo":
        return all(_has(k_on, x) for x in EIGHTHS)
    if rh == "esztam":
        off = sum(_has(k_on, x) for x in OFFS)
        on = sum(_has(k_on, x) for x in BEATS)
        if off >= 3 and on <= 1:  # the kontra on the off-beats (a beat allowed at a cadence)
            return True
        # one kontra in fast dűvő under a bass that plays the beats only (Mezőség)
        return bool(b_on) and all(_has(k_on, x) for x in EIGHTHS) and _only(b_on, BEATS)
    if rh == "limping_duvo":
        if not 3 <= len(k_on) <= 5:
            return False
        return "even" if _only(k_on, BEATS) else True
    return True


@check("groove.kontra_rhythm")
def kontra_rhythm(ctx, step, p):
    """Share of a dance's bars in which the kontra (with the bass) plays the dance's kontra rhythm."""
    kt = kontra_tracks(ctx)
    if not kt:
        return skip("no kontra (chord) track yet")
    S = secs(ctx)
    if not S:
        return skip("no arrangement yet")
    kon = _bar_onsets(ctx, kt)
    bon = _bar_onsets(ctx, ctx.bass_tracks())
    b_all = {}
    for d in bon.values():
        for b, v in d.items():
            b_all[b] = sorted(set(b_all.get(b, [])) | set(v))
    val, bad, soft, undeclared = {}, [], [], []
    for s in S:
        name, rh = dance_of(ctx, s["name"])
        if rh not in RHYTHMS:
            undeclared.append(s["name"])
            continue
        if rh == "rubato":
            continue
        ok = n = even = 0
        for b in sec_bars(s):
            res = [_bar_ok(rh, kon[t][b], b_all.get(b, [])) for t in kt if b in kon.get(t, {})]
            if not res:
                continue  # the kontra rests (a tune started alone, a stop)
            n += 1
            if any(r is True for r in res):
                ok += 1
            elif any(r == "even" for r in res):
                even += 1
        if not n:
            continue
        sh = (ok + even) / n
        val[s["name"]] = {"rhythm": rh, "share": rnd(sh), "bars": n}
        if sh < p["share"]:
            bad.append(f"{s['name']}: {rh} in {ok + even} of {n} bars")
        elif even > n / 2:
            soft.append(f"{s['name']}: the limping pulse is written even in {even} of {n} bars")
    if undeclared:
        bad.append(f"no dance or rhythm declared: {', '.join(undeclared)}")
    return R(val, p["share"], fail=bool(bad), soft=bool(soft) and not bad, items=bad + soft)


@check("parts.kontra_voicing")
def kontra_voicing(ctx, step, p):
    """The kontra's chords: two or three notes at a time, all inside the three-string instrument's compass."""
    kt = kontra_tracks(ctx)
    if not kt:
        return skip("no kontra (chord) track yet")
    four = ctx.marks("palette").get("kontra") == "four_string"
    lo, hi = p["four_string"] if four else (p["lo"], p["hi"])
    groups, start = {}, {}  # a strummed chord's notes start within a fraction of a sixteenth: one group
    for n in sorted(ctx.notes("written", kt), key=lambda x: (x["track"], x["pos16"])):
        if n["midi"] is None:
            continue
        t = n["track"]
        if t not in start or n["pos16"] - start[t] > TOL:
            start[t] = n["pos16"]
        groups.setdefault((t, start[t]), []).append(n["midi"])
    if not groups:
        return skip("the kontra plays no notes yet")
    out_rng = sorted({f"{t}: {m}" for (t, _), ms in groups.items() for m in ms if not lo <= m <= hi})
    sizes = [len(set(ms)) for ms in groups.values()]
    wrong = sum(1 for z in sizes if not p["min_notes"] <= z <= p["max_notes"])
    sh = wrong / len(sizes)
    bad = [f"outside MIDI {lo}-{hi}: {x}" for x in out_rng[:12]]
    if sh > p["size_tol"]:
        bad.append(f"{wrong} of {len(sizes)} chords do not have {p['min_notes']}-{p['max_notes']} notes")
    return R({"lowest": min(m for ms in groups.values() for m in ms),
              "highest": max(m for ms in groups.values() for m in ms), "chords": len(sizes),
              "wrong_size_share": rnd(sh)}, {"lo": lo, "hi": hi, "notes": [p["min_notes"], p["max_notes"]]},
             fail=bool(bad), items=bad)


# ---------------------------------------------------------------- harmony

def _harmonisation(ctx):
    return ctx.marks("harmony").get("harmonisation") or "mixture"


def _timeline(ctx):
    tl = ctx.chord_timeline() if ctx.sections() else []
    if tl:
        return tl
    return [c for name in ctx.charts() for c in ctx.chart_timeline(name)]


@check("harmony.major_mixture")
def major_mixture(ctx, step, p):
    """In the mixture harmonisation every chord is a major triad or a dominant seventh, never a minor chord."""
    if _harmonisation(ctx) != "mixture":
        return na(f"harmonisation declared '{_harmonisation(ctx)}' (harmony.marks.harmonisation)")
    tl = _timeline(ctx)
    if not tl:
        return skip("no chords yet")
    allowed = [frozenset(x) for x in p["allowed"]]
    seen, bad = set(), []
    for c in tl:
        if c["sym"] in seen:
            continue
        seen.add(c["sym"])
        if c["root"] is None or frozenset(i % 12 for i in c["ivs"]) not in allowed:
            bad.append(c["sym"])
    return R({"symbols": len(seen), "not_major": len(bad)}, "major triads and dominant sevenths only",
             fail=bool(bad), items=bad)


@check("harmony.pillar_roots")
def pillar_roots(ctx, step, p):
    """Share of chords whose root is a pillar note of the tune under them: the lead note sounding longest in the
    chord's span, or the one it starts on (the melody-governed harmony of the kontra)."""
    if _harmonisation(ctx) != "mixture":
        return na(f"harmonisation declared '{_harmonisation(ctx)}' (harmony.marks.harmonisation)")
    if not ctx.sections():
        return skip("no arrangement yet: the chords are not laid under the tune")
    tl = ctx.chord_timeline()
    lead = [n for n in ctx.notes("written", ctx.lead_tracks()) if n["midi"] is not None]
    if not tl or not lead:
        return skip("no chords or no lead line yet")
    hit = tone = n = 0
    miss = []
    for c in tl:
        if c["root"] is None:
            continue
        dur, first = {}, None
        for x in lead:
            a, b = max(x["pos16"], c["s"]), min(x["pos16"] + max(x["dur16"], 0.25), c["e"])
            if b - a <= 1e-6:
                continue
            pc = x["midi"] % 12
            dur[pc] = dur.get(pc, 0.0) + (b - a)
            if first is None or x["pos16"] < first[0]:
                first = (x["pos16"], pc)
        if not dur:
            continue  # the tune rests under this chord
        n += 1
        pillars = {max(dur, key=dur.get), first[1]}
        tones = {(c["root"] + i) % 12 for i in c["ivs"]}
        if c["root"] in pillars:
            hit += 1
        else:
            miss.append(f"{c['sec']} {c['sym']} at 16th {rnd(c['s'], 1)}")
        if pillars & tones:
            tone += 1
    if not n:
        return skip("the lead never sounds under a chord")
    sh = hit / n
    return R({"root_share": rnd(sh), "chord_tone_share": rnd(tone / n), "chords": n}, p["share"],
             fail=sh < p["share"], items=miss[:12] if sh < p["share"] else None)
