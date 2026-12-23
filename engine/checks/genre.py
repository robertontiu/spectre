"""Genre checks: ids the genre step configs (docs/genres/<genre>/<step>.md "Checks needed") add to the library's.
Each is off in base.json and switched on by the genre's checks.json, with the doc's threshold.

Declarations they read (all optional; a check whose declaration is missing says so and skips, or fails where the doc
makes the declaration the rule):
  form.marks.sections[sec] (or the arrangement entry): chorus {"n": 2, "covers": "AABA"} (or "2 AABA"), lead,
      soloist (a track or a list, where the lead lays out),
      drum_tools (brushes|sticks), bass_feel (two|walk|pedal|tacet), walk_bars (bars of a two-feel section the bass
      walks, 1-based), statement (plain|paraphrase), comp
      (four_to_the_bar), stop_time ([first_bar, last_bar] of a stop-time figure; or true = the whole section), kicks (bars of the section, 1-based, whose downbeat is anticipated; or true = every bar;
      or {"bar": 8, "beat": 1} for a kick that lands on that beat), shout,
      valley, break, stop, solo_peak (letters of the chorus form, e.g. "B", or [first_bar, last_bar]),
      role ("hook"), drone
  form.marks.tempo_plan: a declared tempo plan (exempts form.tempo_plan from the genre range)
  harmony.marks.chorus_form: {"form": "AABA", "bars": 32} or {"irregular": "<reason>", ...}
  harmony.marks.given_chart: a chord string, one symbol per bar, of the parsed source (given tunes)
  harmony.marks.sections[chart]: drone, functional (a reason); harmony.marks.chords["chart:i"]: ["tritone_sub",
      "borrowed", "anticipation"]
  groove.marks.bombs: {"bars": {section: [bar, ...]}} (kicks above the feathering on purpose);
      groove.marks.backbeat: {"sections": [section, ...]} (a declared backbeat)
  groove.marks.cell: {"accents": [step, ...], "grid": 16} or "plain trap"; groove.marks.fills: [{"sec", "bar"}]
  mix.marks.level_budget: {track: reason} (named exceptions); mix.marks.start_balance: a render version or
      {track: level in dB} (the balance the budget counts from, a track's level as _gain_levels adds it up: gain_db +
      level_db + the trailing `gain` fx; default: the mix's first balanced render)
  idiom: brief.proposed.idiom or any layer's marks.idiom ("bebop")
"""
from collections import Counter

import numpy as np

from .registry import check
from .music import R, skip, na, rnd, _allowed_pcs, _pool_range, _pat_tracks, _composed_lines, _given_ask, GIVEN_NA
from . import audio as A


# ---------------------------------------------------------------- shared helpers

def fsec(ctx, sec, key):
    return A.marks_sec(ctx, sec, key)


def secs(ctx):
    return ctx.sections() or []


def sec_bars(s):
    return range(s["bar0"] - 1, s["bar0"] - 1 + s["bars"])


def idiom(ctx):
    v = (ctx.layer("brief").get("proposed") or {}).get("idiom")
    for ly in ("melody", "harmony", "form", "performance", "groove"):
        v = v or ctx.marks(ly).get("idiom")
    return v or (ctx.P or {}).get("idiom")


def chorus_of(ctx, sec):
    c = fsec(ctx, sec, "chorus")
    if c is None:
        return None
    if isinstance(c, dict):
        return {"n": c.get("n"), "covers": str(c.get("covers") or "")}
    if isinstance(c, (int, float)):
        return {"n": int(c), "covers": ""}
    parts = str(c).replace(":", " ").split()
    n = next((int(x) for x in parts if x.isdigit()), None)
    cov = next((x for x in parts if not x.isdigit()), "")
    return {"n": n, "covers": cov}


def chorus_form(ctx):
    cf = ctx.marks("harmony").get("chorus_form")
    if isinstance(cf, str):
        cf = {"form": cf}
    return cf or None


def letter_bars(ctx):
    """Bars of each letter of the chorus form, in order: its chart's own length (chorus_form.charts and
    harmony.marks.sections[chart].bars) where every chart declares one and they add up to the form's bars (040: AABC
    of 4+4+4+8), else equal shares. [] when the form has no length."""
    cf = chorus_form(ctx) or {}
    letters, bars, charts = cf.get("form") or "", cf.get("bars"), cf.get("charts") or []
    if not letters or not bars:
        return []
    ms = ctx.marks("harmony").get("sections") or {}
    own = [(ms.get(c) or {}).get("bars") for c in charts] if len(charts) == len(letters) else []
    if own and all(own) and abs(sum(own) - bars) < 1e-6:
        return own
    return [bars / len(letters)] * len(letters)


def cover_bars(ctx, cov):
    """The lengths `cov` ("A", "BA") may have: one per place it takes in the chorus form; its letters' own sum where
    it is no run of the form."""
    lb = letter_bars(ctx)
    letters = (chorus_form(ctx) or {}).get("form") or ""
    if not lb:
        return []
    at = [i for i in range(len(letters)) if letters.startswith(cov, i)]
    if at:
        return sorted({sum(lb[i:i + len(cov)]) for i in at})
    of = {}
    for c, b in zip(letters, lb):
        of.setdefault(c, b)
    return [sum(of.get(c, sum(lb) / len(lb)) for c in cov)]


def kind_of(ctx, t):
    """kick | ride | hat | sweep | tap | snare | tom | other, for drum tracks."""
    it = ctx.inst_type(t)
    tr = ctx.tracks.get(t) or {}
    inst = tr.get("inst") or {}
    r = ctx.role(t)
    if it == "brushes":
        return "sweep" if inst.get("stroke") == "sweep" else "tap"
    if "ride" in it or (r == "cymbals" and "ride" in t):
        return "ride"
    if "hat" in it or r == "hats":
        return "hat"
    if "kick" in it or r == "kick":
        return "kick"
    if "tom" in it:
        return "tom"
    if "snare" in it or r in ("snare", "clap") or "clap" in it:
        return "snare"
    return "other"


def drum_tracks(ctx, kinds):
    return [t for t in ctx.tracks if ctx.is_drum(t) and kind_of(ctx, t) in kinds]


def is_crash(ctx, t):
    inst = (ctx.tracks.get(t) or {}).get("inst")
    return ctx.is_drum(t) and "crash" in f"{t} {ctx.inst_type(t)} {inst.get('piece') if isinstance(inst, dict) else ''}"


def solo_sections(ctx):
    """The sections somebody solos in: named "solo", given to a `soloist` (and not a statement of the tune), or led by
    solo, bass, drums or trade. `lead: comp` counts only in a form that names no soloist anywhere: where one does, an
    intro or an answered phrase the comp leads is no solo (041)."""
    ss = secs(ctx)
    named = any(fsec(ctx, s["name"], "soloist") for s in ss)
    kinds = ("solo", "bass", "drums", "trade") + (() if named else ("comp",))
    return [s for s in ss if "solo" in s["name"] or fsec(ctx, s["name"], "lead") in kinds
            or (fsec(ctx, s["name"], "soloist") and not fsec(ctx, s["name"], "statement"))]


def solo_runs(ctx):
    """solo_sections as solos: consecutive sections that share a soloist are one solo (a list of lists), so
    a section that hands over ("piano, then the tenor") belongs to the solo it leads into."""
    order = [s["name"] for s in secs(ctx)]
    out = []
    for s in solo_sections(ctx):
        who = set(A.soloist_names(ctx, fsec(ctx, s["name"], "soloist")))
        prev = out[-1][-1] if out else None
        if prev and who & set(A.soloist_names(ctx, fsec(ctx, prev["name"], "soloist"))) \
                and order.index(s["name"]) == order.index(prev["name"]) + 1:
            out[-1].append(s)
        else:
            out.append([s])
    return out


def head_sections(ctx):
    return [s for s in secs(ctx) if fsec(ctx, s["name"], "statement") or "head" in s["name"]]


def letter_of(ctx, sec):
    """The part of the chorus form a section plays ("A", "BA", "AABA"): its chorus mapping's `covers`, else the
    letters of the charts it is marked with (chorus_form.charts[i] is the form's i-th letter); "" when neither says."""
    c = chorus_of(ctx, sec)
    if c and c["covers"]:
        return c["covers"]
    cf = chorus_form(ctx) or {}
    of = dict(zip(cf.get("charts") or [], str(cf.get("form") or "")))
    chs = ctx.marked_charts(sec)
    return "".join(of[c] for c in chs) if chs and all(c in of for c in chs) else ""


def statement_sections(ctx):
    """The sections that state the tune: head_sections; in a form that names and maps none (the one-chorus form Melody
    is checked on before Form, 037: A1 B A2 C), those that play a part of the declared chorus form."""
    hs = head_sections(ctx)
    if hs or any(chorus_of(ctx, s["name"]) for s in secs(ctx)):
        return hs
    return [s for s in secs(ctx) if letter_of(ctx, s["name"]) and s not in solo_sections(ctx)]


def section_leads(ctx, sec):
    """The tracks that carry a section's line: its declared soloists (audio.section_soloists), else the lead."""
    return [t for t in A.section_soloists(ctx, sec) or [] if t in ctx.tracks] or ctx.lead_tracks()


def in_secs(n, ss):
    names = {s["name"] for s in ss}
    return n["sec"] in names


def bar_in_sec(n, s):
    return n["bar"] - (s["bar0"] - 1)


def kick_positions(ctx):
    """pos16 of every marked kick: the and of 4 before the marked bar's downbeat, or the beat a {"bar", "beat"} mark
    names (036: a last bar that lands on beat 1)."""
    out = []
    for s in secs(ctx):
        k = fsec(ctx, s["name"], "kicks")
        if not k:
            continue
        for b in range(1, s["bars"] + 1) if k is True else k if isinstance(k, list) else [k]:
            bar, at = (b["bar"], (b["beat"] - 1) * 4) if isinstance(b, dict) and "beat" in b else \
                (b["bar"] if isinstance(b, dict) else b, -2)
            out.append(((s["bar0"] - 1 + int(bar) - 1) * 16 + at, s["name"]))
    return out


def notes_secs(ctx, tracks, kind="written"):
    return [n for n in ctx.notes(kind, tracks)]


def swing8(ctx, t):
    d = {}
    for ly in ("groove", "performance"):
        d.update((ctx.layer(ly).get("tracks") or {}).get(t) or {})
    tr = ctx.tracks.get(t) or {}
    d.update({k: tr[k] for k in ("swing8", "push_ms") if k in tr})
    return d


# ---------------------------------------------------------------- form

@check("form.chorus_grid")
def chorus_grid(ctx, step, p):
    cf = chorus_form(ctx)
    if not cf or not cf.get("form"):
        return {"fail": True, "note": "no chorus form declared (harmony.marks.chorus_form)"}
    letters = cf["form"]
    ss = secs(ctx)

    def fits(s, cov):
        want = cover_bars(ctx, cov)
        return not want or any(abs(s["bars"] - w) < 1e-6 for w in want)
    if not ss:
        return skip("no arrangement yet")
    # The grid runs from the first mapped section to the last: what follows an opening or closing section by name
    # (036: a `turn` between the tag and the ending) belongs to it, whatever it is called.
    named = [any(k in s["name"] for k in ("intro", "tag", "ending", "coda", "outro")) for s in ss]
    on = [i for i, s in enumerate(ss) if (chorus_of(ctx, s["name"]) or {}).get("covers")]
    first, last = (on[0], on[-1]) if on else (len(ss), -1)
    lo = max([i for i in range(first) if named[i]], default=-1) if on else -1
    hi = min([i for i in range(last + 1, len(ss)) if named[i]], default=len(ss)) if on else len(ss)
    inner = [s for i, s in enumerate(ss) if not named[i] and lo < i < hi]
    bad, ok, groups = [], 0, []
    for s in inner:
        c = chorus_of(ctx, s["name"])
        if fsec(ctx, s["name"], "break") or fsec(ctx, s["name"], "stop"):
            # a break or a stop inside a mapped part of the chorus leaves it that part (037); else it is no part of it
            if not c or not c["covers"] or not cf.get("bars") or not fits(s, c["covers"]):
                ok += 1
                continue
        if not c or not c["covers"]:
            bad.append(f"{s['name']}: no chorus mapping")
            continue
        cov = c["covers"]
        if not fits(s, cov):
            want = " or ".join(f"{w:g}" for w in cover_bars(ctx, cov))
            bad.append(f"{s['name']}: {s['bars']} bars for {cov} ({want} expected)")
            continue
        if groups and c["n"] is not None and groups[-1]["n"] == c["n"]:
            groups[-1]["secs"].append(s["name"])
            groups[-1]["cov"] += cov
        else:
            groups.append({"n": c["n"], "secs": [s["name"]], "cov": cov})
    # One chorus may be split into named parts (head_A1 head_A2 head_B head_A3): its consecutive sections together
    # must cover whole sections of the form in order, the full chorus or a part that starts or ends it.
    for g in groups:
        cov = g["cov"]
        if cov == letters or cov in letters and (letters.startswith(cov) or letters.endswith(cov)):
            ok += len(g["secs"])
        else:
            bad += [f"{n}: chorus {g['n']} covers {cov}, not whole sections of {letters} in order" for n in g["secs"]]
    sh = ok / max(len(inner), 1)
    return R(rnd(sh), p["share"], fail=sh < p["share"], items=bad)


@check("form.chorus_change")
def chorus_change(ctx, step, p):
    ss = secs(ctx)
    groups = []
    for s in ss:
        c = chorus_of(ctx, s["name"])
        if not c:
            continue
        if groups and groups[-1]["n"] == c["n"] and c["n"] is not None:
            groups[-1]["secs"].append(s["name"])
        else:
            groups.append({"n": c["n"], "secs": [s["name"]]})
    if len(groups) < 2:
        return skip("fewer than two choruses declared (form.marks.sections[sec].chorus)")
    fields = p.get("fields") or ["lead", "drum_tools", "bass_feel", "statement", "play"]
    # the form's own play lists: the merged arrangement drops the patterns no layer has written yet (039)
    arr = {a.get("name"): a for a in ctx.layer("form").get("arrangement") or ctx.P.get("arrangement") or []}

    def sig(g):
        out = {}
        for f in fields:
            if f == "play":
                out[f] = tuple(sorted({x for sn in g["secs"] for x in (arr.get(sn) or {}).get("play") or []}))
            else:
                out[f] = tuple(fsec(ctx, sn, f) for sn in g["secs"])
        return out
    bad, val = [], []
    for a, b in zip(groups, groups[1:]):
        sa, sb = sig(a), sig(b)
        d = sum(1 for f in fields if sa[f] != sb[f])
        val.append(d)
        if d < p["min_fields"]:
            bad.append(f"chorus {b['n']} ({', '.join(b['secs'])}) repeats chorus {a['n']}")
    return R(val, p["min_fields"], fail=bool(bad), items=bad)


@check("form.hook_has_theme")
def hook_has_theme(ctx, step, p):
    ss = secs(ctx)
    hooks = [s for s in ss if "hook" in s["name"] or fsec(ctx, s["name"], "role") == "hook"]
    if not hooks:
        return skip("no section named or marked as a hook")
    theme = set(ctx.marks("melody").get("theme") or [])
    mel = set((ctx.layer("melody").get("patterns") or {}).keys())
    leads = set(ctx.lead_tracks())
    bad = []
    for s in hooks:
        arr = next((a for a in ctx.P.get("arrangement", []) if a.get("name") == s["name"]), {})
        play = set(arr.get("play") or [])
        ref = play & (theme or mel)
        if not ref and not fsec(ctx, s["name"], "theme"):
            bad.append(f"{s['name']}: no theme pattern in its play list")
            continue
        tr = {t for pn in play for t in _pat_tracks(ctx.P["patterns"].get(pn) or {})}
        if not tr & leads:
            bad.append(f"{s['name']}: no folk lead (or guide melody) track in its in/out map")
    return R(len(bad), 0, fail=bool(bad), items=bad,
             note="the folk role is read as a lead-role track; a theme as melody.marks.theme (else any melody pattern)")


@check("form.tempo_plan")
def tempo_plan(ctx, step, p):
    arr = (ctx.P or {}).get("arrangement") or []
    if not arr:
        return skip("no arrangement yet")
    if ctx.marks("form").get("tempo_plan"):
        return na("a tempo plan is declared (form.marks.tempo_plan)")
    lo, hi = p["range"]
    base = (ctx.P or {}).get("bpm")
    bad = []
    for a in arr:
        b = a.get("bpm", base)
        vals = b if isinstance(b, list) else [b]
        for v in vals:
            if isinstance(v, (int, float)) and not lo <= v <= hi:
                bad.append(f"{a.get('name')}: {v} bpm")
    return R(len(bad), p["range"], fail=bool(bad), items=bad)


# ---------------------------------------------------------------- harmony

@check("harmony.chorus_form")
def chorus_form_check(ctx, step, p):
    cf = chorus_form(ctx)
    if not cf:
        return {"fail": True, "note": "no chorus form declared (harmony.marks.chorus_form)"}
    if cf.get("irregular"):
        return na(f"irregular: {cf['irregular']}")
    f, b = cf.get("form"), cf.get("bars")
    bad = []
    if not f or not all(ch.isalpha() and ch.isupper() for ch in str(f)):
        bad.append(f"section letters {f!r}")
    if b not in p["lengths"]:
        bad.append(f"{b} bars, not one of {p['lengths']}")
    return R({"form": f, "bars": b}, p["lengths"], fail=bool(bad), items=bad)


@check("harmony.given_roots")
def given_roots(ctx, step, p):
    """The root on beat 1 of every bar of the given chart against the song's, from the first plain statement on (else
    the first statement of the tune); before Form, against the chorus form's charts in order."""
    g = ctx.marks("harmony").get("given_chart")
    if not g:
        return na("no given tune chart (harmony.marks.given_chart)")
    import hand as H
    from .ctx import pc_of
    want = [t for t in str(g).replace("|", " ").split() if t not in ("-", ".")]
    tl, a0 = ctx.chord_timeline() or [], 0.0
    if tl:
        at = next((s for s in secs(ctx) if fsec(ctx, s["name"], "statement") == "plain"), None) \
            or next(iter(statement_sections(ctx)), None)
        a0 = (at["bar0"] - 1) * 16.0 if at else 0.0
    else:
        pos = 0.0
        for ch in (chorus_form(ctx) or {}).get("charts") or []:
            if ch in ctx.charts():
                tl += [dict(c, s=c["s"] + pos, e=c["e"] + pos) for c in ctx.chart_timeline(ch)]
                pos += ctx.chart_len16(ch)
    bad, ok, n = [], 0, 0
    for i, sym in enumerate(want):
        c = ctx.chord_at(tl, a0 + i * 16) if tl else None
        try:
            r0 = H.parse_chord(sym)[0]
        except Exception:
            r0 = pc_of(sym)
        if c is None or c["root"] is None or r0 is None:
            continue
        n += 1
        d = (c["root"] - r0) % 12
        dom = 4 in c["ivs"] and 10 in c["ivs"]
        if d == 0 or (d == 6 and dom):
            ok += 1
        else:
            bad.append(f"bar {i + 1}: {c['sym']} for {sym}")
    if not n:
        return skip("no bars to compare")
    sh = ok / n
    return R(rnd(sh), p["share"], fail=sh < p["share"], items=bad)


@check("harmony.sub_count")
def sub_count(ctx, step, p):
    cm = ctx.marks("harmony").get("chords") or {}
    per = Counter(k.split(":")[0] for k, v in cm.items() if "tritone_sub" in (v or []))
    bad = [f"{c}: {n}" for c, n in per.items() if n > p["max"]]
    return R(dict(per), p["max"], fail=bool(bad), items=bad, note="counted per chart (one chorus each)")


@check("harmony.colour_share")
def colour_share(ctx, step, p):
    tl = [c for c in (ctx.chord_timeline() or []) if c.get("root") is not None]
    if not tl:  # before Form there is no arrangement: read every chart once (Harmony runs first in most rows)
        tl = [c for ch in ctx.charts() for c in ctx.chart_timeline(ch) if c.get("root") is not None]
    if not tl:
        return skip("no chords")
    col = [c for c in tl if any(iv in c["ivs"] for iv in (9, 10, 11)) or any(iv > 12 for iv in c["ivs"])]
    sh = len(col) / len(tl)
    plain = sorted({c["sym"] for c in tl if c not in col})
    return R(rnd(sh), p["share"], fail=sh < p["share"], items=plain)


@check("harmony.chord_count")
def chord_count(ctx, step, p):
    hs = ctx.marks("harmony").get("sections") or {}
    out, bad = {}, []
    for ch in ctx.charts():
        m = hs.get(ch) or {}
        if m.get("functional"):
            continue
        if m.get("drone"):
            out[ch] = 1
            continue
        syms = {t[2] for t in ctx.chart_tokens(ch) if t[2] not in ("-", ".", "|", "N.C.", "NC")}
        out[ch] = len(syms)
        if len(syms) > p["max"]:
            bad.append(f"{ch}: {len(syms)} chords ({' '.join(sorted(syms))})")
    if not out:
        return skip("no charts")
    return R(out, p["max"], fail=bool(bad), items=bad)


@check("harmony.mode_fit")
def harmony_mode_fit(ctx, step, p):
    dm = ctx.declared_mode()
    if not dm:
        return {"fail": True, "note": "no declared mode (melody.marks.mode)"}
    pcs = set(dm[2])
    cm = ctx.marks("harmony").get("chords") or {}
    tot = inn = 0
    bad = []
    for c in ctx.chord_timeline() or []:
        if c.get("root") is None or "borrowed" in (cm.get(f"{c.get('chart')}:{c.get('i')}") or []):
            continue
        for iv in c["ivs"]:
            tot += 1
            if (c["root"] + iv) % 12 in pcs:
                inn += 1
            elif c["sym"] not in bad:
                bad.append(c["sym"])
    if not tot:
        return skip("no chords")
    sh = inn / tot
    return R(rnd(sh), p["share"], fail=sh < p["share"], items=bad)


# ---------------------------------------------------------------- melody

def _theme_notes(ctx):
    theme = ctx.marks("melody").get("theme") or []
    lead = ctx.lead_tracks()
    pats = theme or list((ctx.layer("melody").get("patterns") or {}).keys())
    out = []
    for pn in pats:
        out += [n for n in ctx.pattern_notes(pn, lead) if n["midi"] is not None]
    return out


@check("melody.mode_fit")
def melody_mode_fit(ctx, step, p):
    dm = ctx.declared_mode()
    if not dm:
        return {"fail": True, "note": "no declared mode (melody.marks.mode)"}
    ns = _theme_notes(ctx)
    if not ns:
        return skip("no theme notes")
    pcs = set(dm[2])
    out = [n for n in ns if n["midi"] % 12 not in pcs]
    sh = 1 - len(out) / len(ns)
    return R(rnd(sh), p["share"], fail=sh < p["share"],
             items=sorted({f"pc {n['midi'] % 12}" for n in out}))


def _solo_or_lead_lines(ctx, step):
    if step == "performance" and solo_sections(ctx):
        out = []
        for s in solo_sections(ctx):
            out += [ln for ln in ctx.lead_lines(section_leads(ctx, s["name"])) if ln["name"] == s["name"]]
        return out
    return ctx.lead_lines()


@check("melody.eighth_run")
def eighth_run(ctx, step, p):
    """The longest run of eighths or shorter in a lead line (at Performance in each solo section's line, by whoever
    solos), on the written grid: swing moves the offbeats, not the note values. A chord counts once; the note before a
    rest counts."""
    lim = p["bebop"] if idiom(ctx) == "bebop" else p["max"]
    worst, where = 0, None
    lines = _solo_or_lead_lines(ctx, step)
    for ln in lines:
        g = _onset_groups(ln["notes"])
        ons = sorted(g)
        run = 0
        for a, b in zip(ons, ons[1:] + [None]):
            run = run + 1 if max(n["dur16"] for n in g[a]) <= 2.05 else 0
            if run > worst:
                worst, where = run, f"{ln['name']} bar {g[a][0]['bar'] + 1}"
            if b is None or b - a > 2.05:
                run = 0
    if not lines:
        return skip("no lead lines")
    return R(worst, lim, fail=worst > lim, items=[where] if worst > lim else None)


def _onsets_by_bar(ns, bar0):
    d = {}
    for n in ns:
        d.setdefault(n["bar"] - bar0, set()).add(round(n["pos16"] % 16, 2))
    return d


@check("melody.section_rhythm_match")
def section_rhythm_match(ctx, step, p):
    """Per repeat of a section, the share of bars whose onsets equal its first statement's: the first head section on
    the same part of the chorus form (letter_of; an A against the first A, a B against the first B), or the first head
    where the form maps no parts."""
    heads = statement_sections(ctx)
    lines = {ln["name"]: ln for ln in ctx.lead_lines()}
    hs = [s for s in heads if s["name"] in lines]
    if len(hs) < 2:
        return skip("fewer than two head statements with a lead")
    out, bad, stated = {}, [], {}
    for s in hs:
        ref = stated.setdefault(letter_of(ctx, s["name"]), s)
        if ref is s and (letter_of(ctx, s["name"]) or s is hs[0]):
            continue
        ref = hs[0] if ref is s else ref
        first = _onsets_by_bar(lines[ref["name"]]["notes"], ref["bar0"] - 1)
        cur = _onsets_by_bar(lines[s["name"]]["notes"], s["bar0"] - 1)
        n = min(s["bars"], ref["bars"])
        same = sum(1 for b in range(n) if cur.get(b, set()) == first.get(b, set()))
        sh = same / max(n, 1)
        out[s["name"]] = rnd(sh)
        if sh < p["share"]:
            bad.append(f"{s['name']}: {sh:.0%} of bars match {ref['name']}")
    if not out:
        return skip("no head section is stated twice")
    return R(out, p["share"], fail=bool(bad), items=bad)


@check("melody.sounding_share")
def sounding_share(ctx, step, p):
    """The share of the time the line sounds (a chord counts once): the lead in the sections that state the tune, the
    section's soloist in the solos. At Melody a section that plays the given tune is left out: it is kept as it is."""
    if not secs(ctx):
        return skip("no arrangement yet")
    out, bad = {}, []

    def share(tracks, a16, b16):
        tot, at = 0.0, a16
        for n in sorted((n for n in ctx.notes("written", tracks) if n["midi"] is not None), key=lambda n: n["pos16"]):
            e = min(n["pos16"] + n["dur16"], b16)
            tot += max(0.0, e - max(n["pos16"], at))
            at = max(at, e)
        return tot / max(b16 - a16, 1e-9)
    heads, given = statement_sections(ctx), 0
    if step == "melody":
        heads, given = _composed_lines(ctx, heads)
        if given and not heads:
            return na(GIVEN_NA)
    for s in heads:
        a = (s["bar0"] - 1) * 16
        v = share(ctx.lead_tracks(), a, a + s["bars"] * 16)
        out[s["name"]] = rnd(v)
        if v > p["head"]:
            bad.append(f"{s['name']}: {v:.2f}")
    if step != "melody":
        for s in solo_sections(ctx):
            for k in range(0, s["bars"], 8):
                a = (s["bar0"] - 1 + k) * 16
                v = share(section_leads(ctx, s["name"]), a, a + min(8, s["bars"] - k) * 16)
                out[f"{s['name']}@{k + 1}"] = rnd(v)
                if v > p["solo"]:
                    bad.append(f"{s['name']} bars {k + 1}-{k + 8}: {v:.2f}")
    notes = [f"{given} given statement(s) left out" if given else None, _given_ask(ctx) if step == "melody" else None]
    return R(out, {"head": p["head"], "solo": p["solo"]}, fail=bool(bad), items=bad,
             note="; ".join(x for x in notes if x) or None)


# ---------------------------------------------------------------- groove

def hat_foot(ctx, hats):
    """The hat played with the foot (the pedal chick on 2 and 4), else the first hat: by its name, its kit piece
    (`hat` is the pedal, `hatstick` the stick), or the own hat's stroke."""
    def foot(t):
        inst = (ctx.tracks.get(t) or {}).get("inst")
        inst = inst if isinstance(inst, dict) else {}
        return "foot" in t or "pedal" in t or inst.get("stroke") == "foot" \
            or inst.get("art") == "pedal" or (inst.get("piece") == "hat" and not inst.get("art"))
    return next((t for t in hats if foot(t)), hats[0])

@check("groove.swing_spread")
def swing_spread(ctx, step, p):
    rides = drum_tracks(ctx, {"ride"})
    hats = drum_tracks(ctx, {"hat"})
    bad, val = [], {}
    if rides and hats:
        hat = hat_foot(ctx, hats)
        rp, hp = swing8(ctx, rides[0]).get("push_ms", 0), swing8(ctx, hat).get("push_ms", 0)
        val["hat_minus_ride_ms"], val["hat"] = hp - rp, hat
        if not hp - rp < 0:
            bad.append(f"hat ({hat}) push_ms {hp} not ahead of the ride's {rp}")
    if step != "groove" and rides:
        rs = swing8(ctx, rides[0]).get("swing8")
        for t in ctx.lead_tracks():
            ls = swing8(ctx, t).get("swing8")
            if rs is None or ls is None:
                bad.append(f"{t}: swing8 not declared")
                continue
            val[t] = {"ride_minus_lead": rnd(rs - ls), "lead": ls}
            if rs - ls < p["min_spread"] - 1e-9:
                bad.append(f"{t}: ride {rs} minus lead {ls} = {rs - ls:.2f}")
            lo, hi = p["medium_bpm"]
            if lo <= (ctx.bpm or 0) <= hi and ls > p["lead_max"]:
                bad.append(f"{t}: swing8 {ls} over {p['lead_max']} at medium tempo")
    if not val and not bad:
        return skip("no ride or lead")
    return R(val, {"min_spread": p["min_spread"], "lead_max": p["lead_max"], "hat_minus_ride": "< 0"},
             fail=bool(bad), items=bad)


def _beat(n):
    return (n["pos16"] % 16) / 4


@check("groove.backbeat")
def backbeat(ctx, step, p):
    """No backbeat outside the `shout` sections and those of a declared one (groove.marks.backbeat.sections): the mean
    velocity on 2 and 4, and with a render the snare and tap's level over the ride or sweep, in the bars where one of
    those plays (a section without them, 041's stick hat, has nothing to compare with and is named)."""
    sn = drum_tracks(ctx, {"snare", "tap"})
    if not sn:
        return na("no snare or tap")
    ns = ctx.notes("written", sn)
    out, bad = {}, []
    decl = ctx.marks("groove").get("backbeat")
    named = (decl.get("sections") if isinstance(decl, dict) else None) or []
    ss = [s for s in secs(ctx) if not fsec(ctx, s["name"], "shout") and s["name"] not in named]
    if secs(ctx) and not ss:
        return na("every section is marked shout or has a declared backbeat")
    for s in ss:
        v = [n["vel"] for n in ns if n["sec"] == s["name"] and abs(_beat(n) - round(_beat(n))) < 0.05
             and round(_beat(n)) in (1, 3) and n["vel"] is not None]
        if v:
            m = float(np.mean(v))
            out[s["name"]] = rnd(m, 2)
            if m > p["max_vel"]:
                bad.append(f"{s['name']}: mean velocity {m:.2f} on 2 and 4")
    note = None
    if ctx.render is not None and ctx.meta():
        ref = drum_tracks(ctx, {"ride", "sweep"})
        e1, hop = A.stem_env(ctx, sn)
        e2, _ = A.stem_env(ctx, ref)
        rn, none = ctx.notes("written", ref) if ref else [], []

        def level(e, s, bars):
            w = (s["end"] - s["start"]) / max(s["bars"], 1e-6)
            seg = np.concatenate([e[int((s["start"] + b * w) / hop):int((s["start"] + (b + 1) * w) / hop)]
                                  for b in bars] or [np.zeros(0)])
            return float(10 * np.log10(seg.mean() + 1e-20)) if len(seg) else None
        for s in ss:
            bars = sorted({bar_in_sec(n, s) for n in rn if n["sec"] == s["name"]})
            a, b = (level(e1, s, bars), level(e2, s, bars)) if e1 is not None and e2 is not None else (None, None)
            if a is None or b is None:
                none.append(s["name"])
            elif a - b > p["max_db_over"]:
                bad.append(f"{s['name']}: snare/tap {a - b:+.1f} dB over the ride/sweep")
        note = "level: RMS of the stems over the bars where the ride or sweep plays (not only the hits on 2 and 4)"
        if none:
            note += "; not compared (no ride or sweep there): " + ", ".join(none)
    else:
        note = "level part not measured (no render)"
    if decl and not named:
        note = (note + "; " if note else "") + "groove.marks.backbeat names no `sections`: nothing is exempt"
    return R(out, {"max_vel": p["max_vel"], "max_db_over": p["max_db_over"]}, fail=bool(bad), items=bad, note=note)


@check("groove.feathered_kick")
def feathered_kick(ctx, step, p):
    """Every kick is feathered but the declared ones: the form's `kicks`, the bars of its `stop_time` figure, the bars
    of groove.marks.bombs.bars, and a kick under a crash on a section's first beat."""
    k = drum_tracks(ctx, {"kick"})
    if not k:
        return na("no kick")
    kp = {pos for pos, _ in kick_positions(ctx)}
    bombs = ctx.marks("groove").get("bombs")
    bombs = (bombs.get("bars") if isinstance(bombs, dict) else None) or {}
    crash = {round(n["pos16"], 1) for n in ctx.notes("written", [t for t in ctx.tracks if is_crash(ctx, t)])}
    free = set()                       # (section, bar from 0)
    starts = set()
    for s in secs(ctx):
        free |= {(s["name"], int(b) - 1) for b in (bombs.get(s["name"]) or [] if isinstance(bombs, dict) else [])}
        st = fsec(ctx, s["name"], "stop_time")
        if st is True:
            free |= {(s["name"], b) for b in range(int(np.ceil(s["bars"])))}
        elif isinstance(st, list) and st:
            free |= {(s["name"], b) for b in range(int(st[0]) - 1, int(st[-1]))}
        a0 = round((s["bar0"] - 1) * 16.0, 1)
        if a0 in crash:
            starts.add(a0)
    at = {s["name"]: s for s in secs(ctx)}

    def declared(n):
        s = at.get(n["sec"])
        return any(-4 <= n["pos16"] - x <= 2 for x in kp) or round(n["pos16"], 1) in starts \
            or (s is not None and (n["sec"], bar_in_sec(n, s)) in free)
    ns = [n for n in ctx.notes("written", k) if n["vel"] is not None]
    hot = [n for n in ns if n["vel"] > p["max_vel"] and not declared(n)
           and n.get("art") != "!"]
    mx = max((n["vel"] for n in ns), default=0)
    return R(rnd(mx, 2), p["max_vel"], fail=bool(hot),
             items=[f"{n['sec']} bar {n['bar'] + 1}: {n['vel']:.2f}" for n in hot])


@check("groove.tools_match_form")
def tools_match_form(ctx, step, p):
    bad, n = [], 0
    stick = set(p.get("stick_types") or [])
    brush_ping = p.get("brush_ping", 0.3)

    def is_stick(t):
        """A stick voice: an own synth of `stick_types`, or a bank kit's piece in `stick_pieces` (037: a sampled flat
        ride) unless the kit is recorded with brushes. The own ride with its stick ping turned down to `brush_ping` or
        less is played by a brush."""
        inst = (ctx.tracks.get(t) or {}).get("inst")
        if isinstance(inst, dict) and inst.get("piece"):
            return inst["piece"] in (p.get("stick_pieces") or []) and "brush" not in \
                f"{inst.get('def', '')} {inst.get('role', '')}"
        ping = inst.get("ping", 1.0) if isinstance(inst, dict) else 1.0
        return ctx.inst_type(t) in stick and not (ctx.inst_type(t) == "jazzride" and ping <= brush_ping)
    for s in secs(ctx):
        tools = fsec(ctx, s["name"], "drum_tools")
        if not tools:
            continue
        n += 1
        sounding = {x["track"] for x in ctx.notes("written") if x["sec"] == s["name"] and ctx.is_drum(x["track"])}
        if tools == "brushes":
            w = sorted(t for t in sounding if is_stick(t))
            if w:
                bad.append(f"{s['name']} (brushes): stick voices {w}")
        elif tools == "sticks":
            w = [t for t in sounding if kind_of(ctx, t) == "sweep"]
            if w:
                bad.append(f"{s['name']} (sticks): sweep {w}")
    if not n:
        return {"fail": True, "note": "no section declares drum_tools"}
    return R(len(bad), 0, fail=bool(bad), items=bad)


def _fills(ctx):
    out = []
    for f in ctx.marks("groove").get("fills") or []:
        out.append((f.get("sec"), int(f.get("bar", 1))))
    if out:
        return out
    for s in secs(ctx):
        arr = next((a for a in ctx.P.get("arrangement", []) if a.get("name") == s["name"]), {})
        for pn in arr.get("play") or []:
            if "fill" in pn.lower():
                pat = ctx.P["patterns"].get(pn) or {}
                bars = int(np.ceil(pat.get("bars", 1)))
                at = pat.get("at_bar") or (s["bars"] - bars + 1)
                out.append((s["name"], int(at)))
    return out


@check("groove.fill_rate")
def fill_rate(ctx, step, p):
    fills = _fills(ctx)
    sd = {s["name"]: s for s in secs(ctx)}
    bad = []
    per = Counter()
    for sec, bar in fills:
        s = sd.get(sec)
        if not s:
            continue
        per[(sec, (bar - 1) // 8)] += 1
        if fsec(ctx, sec, "valley"):
            bad.append(f"{sec}: fill in the valley")
        if bar % 4 != 0 and bar != s["bars"]:
            bad.append(f"{sec} bar {bar}: not the last bar of a phrase")
    for (sec, k), c in per.items():
        if c > p["per8"]:
            bad.append(f"{sec} bars {k * 8 + 1}-{k * 8 + 8}: {c} fills")
    return R(len(fills), p["per8"], fail=bool(bad), items=bad,
             note="fills read from groove.marks.fills, else from patterns named *fill*")


@check("groove.pattern_variety")
def pattern_variety(ctx, step, p):
    tk = drum_tracks(ctx, {"ride", "hat", "sweep", "kick"})
    ns = ctx.notes("written", tk)
    if not ns:
        return skip("no time-keeping voices")
    last = max(n["bar"] for n in ns) + 1
    bad, vals = [], []
    for w in range(0, last, 16):
        sub = [n for n in ns if w <= n["bar"] < w + 16]
        if not sub or (last - w) < 8:
            continue
        pats = {tuple(sorted((n["track"], round(n["pos16"] % 16, 1)) for n in sub if n["bar"] == b))
                for b in range(w, w + 16)}
        lv = {round(n["vel"] / 0.05) for n in sub if n["vel"] is not None}
        vals.append((len(pats), len(lv)))
        if len(pats) < p["patterns"] and len(lv) < p["levels"]:
            bad.append(f"bars {w + 1}-{w + 16}: {len(pats)} patterns, {len(lv)} velocity levels")
    return R(vals, {"patterns": p["patterns"], "levels": p["levels"]}, fail=bool(bad), items=bad)


@check("groove.backbeat_position")
def backbeat_position(ctx, step, p):
    sn = drum_tracks(ctx, {"snare"}) + [t for t in ctx.tracks if ctx.role(t) == "clap" and ctx.is_drum(t)]
    ns = ctx.notes("written", list(set(sn)))
    if not ns:
        return skip("no snare or clap")
    bars = sorted({n["bar"] for n in ns})
    kit_bars = set()
    for s in secs(ctx):
        if any(n["sec"] == s["name"] for n in ns):
            kit_bars |= set(sec_bars(s))
    kit_bars = kit_bars or set(bars)
    on3 = {n["bar"] for n in ns if abs(n["pos16"] % 16 - 8) < 0.5}
    sh = len(on3 & kit_bars) / max(len(kit_bars), 1)
    return R(rnd(sh), p["share"], fail=sh < p["share"])


def _808(ctx):
    return [t for t in ctx.tracks if ctx.role(t) == "808" or "808" in ctx.inst_type(t)]


@check("groove.bass_pitch_variety")
def bass_pitch_variety(ctx, step, p):
    b = _808(ctx)
    ns = [n for n in ctx.notes("written", b) if n["midi"] is not None]
    if not ns:
        return na("no 808 notes")
    last = max(n["bar"] for n in ns) + 1
    bad, vals = [], []
    for w in range(0, last, 8):
        sub = [n for n in ns if w <= n["bar"] < w + 8]
        if not sub:
            continue
        k = len({n["midi"] % 12 for n in sub})
        vals.append(k)
        if k < p["min"]:
            bad.append(f"bars {w + 1}-{w + 8}: {k} pitch class")
    return R(min(vals) if vals else None, p["min"], fail=bool(bad), items=bad)


@check("groove.even_quarters")
def even_quarters(ctx, step, p):
    low = [t for t in ctx.tracks if ctx.role(t) in ("kick", "808", "bass", "sub")]
    worst, where = 0, None
    for t in low:
        ns = ctx.notes("written", [t])
        bars = {}
        for n in ns:
            bars.setdefault(n["bar"], []).append(n)
        run = 0
        for b in range(0, max(bars) + 2 if bars else 0):
            bn = bars.get(b, [])
            q = {round(n["pos16"] % 16, 2) for n in bn}
            vels = {round(n["vel"] or 0, 2) for n in bn}
            even = {0.0, 4.0, 8.0, 12.0} <= q and len(vels) == 1
            run = run + 1 if even else 0
            if run > worst:
                worst, where = run, f"{t} to bar {b + 1}"
    return R(worst, p["max_bars"], fail=worst > p["max_bars"], items=[where] if worst > p["max_bars"] else None)


@check("groove.cell_present")
def cell_present(ctx, step, p):
    cell = ctx.marks("groove").get("cell") or ctx.marks("melody").get("cell")
    if cell == "plain trap" or (isinstance(cell, dict) and cell.get("plain")):
        return na("declared plain trap")
    if not isinstance(cell, dict) or not cell.get("accents"):
        return {"fail": True, "note": "no cell declared (groove.marks.cell {accents: [step...], grid})"}
    grid = cell.get("grid", 16)
    acc = {a * 16 / grid for a in cell["accents"]}
    hooks = [s for s in secs(ctx) if "hook" in s["name"] or fsec(ctx, s["name"], "role") == "hook"]
    if not hooks:
        return skip("no hook sections")
    bars = [b for s in hooks for b in sec_bars(s)]
    ns = [n for n in ctx.notes("written") if n["track"] not in ctx.lead_tracks()]
    by = {}
    for n in ns:
        by.setdefault((n["bar"], n["track"]), []).append(n)
    hit = 0
    for b in bars:
        for (bb, t), bn in by.items():
            if bb != b:
                continue
            mx = max((n["vel"] or 0) for n in bn)
            ap = {round(n["pos16"] % 16, 1) for n in bn if (n["vel"] or 0) >= p["accent_ratio"] * mx}
            if acc <= ap:
                hit += 1
                break
    sh = hit / max(len(bars), 1)
    return R(rnd(sh), p["share"], fail=sh < p["share"],
             note=f"an accent: velocity at least {p['accent_ratio']} of the voice's loudest in the bar")


# ---------------------------------------------------------------- palette

@check("palette.ensemble_size")
def ensemble_size(ctx, step, p):
    T = ctx.tracks
    kit = [t for t in T if ctx.is_drum(t)]
    inst = [t for t in T if not ctx.is_drum(t)]
    n = len(inst) + (1 if kit else 0)
    roles = Counter(ctx.role(t) for t in inst)
    leads = sum(roles[r] for r in ("lead", "vocal"))
    comp = sum(roles[r] for r in ("keys", "guitar", "acoustic", "organ", "comp"))
    bass = sum(roles[r] for r in ("bass", "sub", "808"))
    bad = []
    lo, hi = p["players"]
    if not lo <= n <= hi:
        bad.append(f"{n} instruments")
    if bass != 1:
        bad.append(f"{bass} bass")
    if not kit:
        bad.append("no kit")
    if leads > p["max_leads"]:
        bad.append(f"{leads} leads")
    if comp > p["max_compers"]:
        bad.append(f"{comp} compers")
    return R({"instruments": n, "leads": leads, "compers": comp, "bass": bass}, p, fail=bool(bad), items=bad)


@check("palette.no_stacks")
def no_stacks(ctx, step, p):
    bad = [t for t, tr in ctx.tracks.items() if tr.get("layers") or (tr.get("inst") or {}).get("double")]
    return R(len(bad), 0, fail=bool(bad), items=bad)


def _fx(tr, typ):
    return [f for f in tr.get("fx") or [] if f.get("type") == typ]


@check("palette.static_guard")
def static_guard(ctx, step, p):
    bad, seen = [], 0
    lim = p["limits"]
    for t, tr in ctx.tracks.items():
        k = kind_of(ctx, t) if ctx.is_drum(t) else None
        if k not in lim or ctx.inst_type(t) not in p["own_synth"]:
            continue
        seen += 1
        L = lim[k]
        lp = [f.get("hz") for f in _fx(tr, "lpf")]
        hp = [f.get("hz") for f in _fx(tr, "hpf")]
        if "lpf" in L and (not lp or min(x for x in lp if x) > L["lpf"]):
            bad.append(f"{t} ({k}): low-pass {lp or 'none'} over {L['lpf']} Hz")
        if "slope" in L and lp and not any((f.get("slope") or 12) >= L["slope"] for f in _fx(tr, "lpf")):
            bad.append(f"{t} ({k}): low-pass slope under {L['slope']} dB/oct")
        if "hpf" in L and (not hp or max(x or 0 for x in hp) < L["hpf"]):
            bad.append(f"{t} ({k}): high-pass {hp or 'none'} under {L['hpf']} Hz")
    if not seen:
        return na("no own-synth brush, hat or ride")
    return R(len(bad), lim, fail=bool(bad), items=bad)


# ---------------------------------------------------------------- parts

def _bass_feel_secs(ctx, feel):
    return [s for s in secs(ctx) if fsec(ctx, s["name"], "bass_feel") == feel]


@check("bass.walking")
def walking(ctx, step, p):
    bt = ctx.bass_tracks()
    ns = [n for n in ctx.notes("written", bt) if n["midi"] is not None]
    if not ns:
        return na("no bass notes")
    tl = ctx.chord_timeline() or []
    walk, two = _bass_feel_secs(ctx, "walk"), _bass_feel_secs(ctx, "two")
    if not walk and not two:
        return skip("no section declares bass_feel walk or two")
    out, bad = {}, []
    for s in walk:
        sn = [n for n in ns if n["sec"] == s["name"]]
        if not sn:
            continue
        on4 = lambda x: min(x % 4, 4 - x % 4) < 0.05   # noqa: E731  (pos16 is a float: 575.9999 is on the beat)
        qs = sum(1 for n in sn if on4(n["pos16"])) / len(sn)
        st = [(n, ctx.chord_at(tl, n["pos16"]) if tl else None) for n in sn if min(n["pos16"] % 8, 8 - n["pos16"] % 8) < 0.05]
        st = [(n, c) for n, c in st if c is not None]   # beats with no chord timeline are not scored
        ct = sum(1 for n, c in st if n["midi"] % 12 in (_allowed_pcs(c, {c["sym"]: []}) or set()))
        cs = ct / len(st) if st else None
        out[s["name"]] = {"quarters": rnd(qs, 2), "chord_tones_1_3": rnd(cs, 2) if cs is not None else None}
        if qs < p["quarters"]:
            bad.append(f"{s['name']}: {qs:.0%} quarter notes")
        if cs is not None and cs < p["chord_tones"]:
            bad.append(f"{s['name']}: {cs:.0%} chord tones on 1 and 3")
    for s in two:
        sn = [n for n in ns if n["sec"] == s["name"]]
        wb = fsec(ctx, s["name"], "walk_bars") or []   # the bars Form lets the bass walk (036: into the last A)
        wb = {s["bar0"] - 2 + int(b) for b in (wb if isinstance(wb, list) else [wb])}
        per = Counter(n["bar"] for n in sn if n["bar"] not in wb and
                      min(n["pos16"] % 8, 8 - n["pos16"] % 8) >= 0.05)  # 7.9999 is beat 3
        w = [b for b, c in per.items() if c > p["skips"]]
        if w:
            bad.append(f"{s['name']}: {len(w)} bars with more than {p['skips']} skip")
    return R(out, {"quarters": p["quarters"], "chord_tones": p["chord_tones"], "skips": p["skips"]},
             fail=bool(bad), items=bad)


def _comp_tracks(ctx):
    return [t for t in ctx.chord_tracks() if t not in ctx.lead_tracks()]


def _comper_notes(ctx):
    """The compers' written notes, by one_comper's rule: a track that plays only single notes in a section (039: the
    vibraphone's riffs behind the tenor) is a line there, not a comper, and its notes in that section are left out."""
    ns = [n for n in ctx.notes("written", _comp_tracks(ctx)) if n["midi"] is not None]
    at = {}
    for n in ns:
        at.setdefault((n["track"], n["sec"], round(n["pos16"], 2)), set()).add(n["midi"])
    chordal = {k[:2] for k, m in at.items() if len(m) >= 2}
    return [n for n in ns if (n["track"], n["sec"]) in chordal]


def _onset_groups(ns):
    g = {}
    for n in ns:
        g.setdefault(round(n["pos16"], 2), []).append(n)
    return g


@check("parts.comp_density")
def comp_density(ctx, step, p):
    ct = _comp_tracks(ctx)
    if not ct:
        return na("no comper")
    out, bad = {}, []
    ns = _comper_notes(ctx)
    if not ns:
        return skip("no comper plays chords")
    for s in secs(ctx):
        if fsec(ctx, s["name"], "comp") == "four_to_the_bar":
            continue
        bars = list(sec_bars(s))
        sn = [n for n in ns if n["sec"] == s["name"]]
        if not sn:
            continue
        on = {}
        for n in sn:
            on.setdefault(n["bar"], set()).add(round(n["pos16"] % 16, 2))
        four = sum(1 for b in bars if {0.0, 4.0, 8.0, 12.0} <= on.get(b, set()))
        sparse = sum(1 for b in bars if len(on.get(b, set())) <= 1)
        f, sp = four / len(bars), sparse / len(bars)
        out[s["name"]] = {"four": rnd(f, 2), "sparse": rnd(sp, 2)}
        if f > p["max_four"]:
            bad.append(f"{s['name']}: {f:.0%} of bars on all four beats")
        if sp < p["min_sparse"] and len(bars) >= 8:
            bad.append(f"{s['name']}: {sp:.0%} of bars silent or one stab")
    return R(out, {"max_four": p["max_four"], "min_sparse": p["min_sparse"]}, fail=bool(bad), items=bad)


def _lead_sounding(ctx):
    return [n for n in ctx.notes("written", ctx.lead_tracks()) if n["midi"] is not None]


@check("parts.lead_doubling")
def lead_doubling(ctx, step, p):
    ct = _comp_tracks(ctx)
    ln = _lead_sounding(ctx)
    if not ct or not ln:
        return na("no comper or no lead")
    g = _onset_groups([n for n in ctx.notes("written", ct) if n["midi"] is not None])
    d = sum(1 for n in ln if round(n["pos16"], 2) in g and
            max(x["midi"] for x in g[round(n["pos16"], 2)]) % 12 == n["midi"] % 12)
    sh = d / len(ln)
    return R(rnd(sh), p["max"], fail=sh > p["max"])


@check("parts.comp_below_lead")
def comp_below_lead(ctx, step, p):
    ct = _comp_tracks(ctx)
    ln = _lead_sounding(ctx)
    if not ct or not ln:
        return na("no comper or no lead")
    g = _onset_groups(_comper_notes(ctx))
    if not g:
        return skip("no comper plays chords")
    tot = ok = 0
    for pos, grp in g.items():
        lead = [n for n in ln if n["pos16"] - 1e-6 <= pos < n["pos16"] + n["dur16"]]
        if not lead:
            continue
        tot += 1
        if max(x["midi"] for x in grp) <= max(n["midi"] for n in lead):
            ok += 1
    if not tot:
        return skip("the comper never plays while the lead sounds")
    sh = ok / tot
    return R(rnd(sh), p["share"], fail=sh < p["share"])


@check("parts.one_comper")
def one_comper(ctx, step, p):
    """parts R6: at most one comper plays CHORDS in a chorus. A comper that only plays single notes there (039: the
    vibraphone's riffs behind the tenor, the piano comping) is a line, not a second comper."""
    ct = _comp_tracks(ctx)
    if len(ct) < 2:
        return na("one comper or none")
    ns = ctx.notes("written", ct)
    groups = {}
    for s in secs(ctx):
        if fsec(ctx, s["name"], "shout"):
            continue
        c = chorus_of(ctx, s["name"])
        key = (c or {}).get("n") or s["name"]
        at = {}
        for n in ns:
            if n["sec"] == s["name"] and n["midi"] is not None:
                at.setdefault((n["track"], round(n["pos16"], 2)), set()).add(n["midi"])
        groups.setdefault(key, set()).update(t for (t, _), m in at.items() if len(m) >= 2)
    bad = [f"chorus {k}: {sorted(v)}" for k, v in groups.items() if len(v) > p["max"]]
    return R(max((len(v) for v in groups.values()), default=0), p["max"], fail=bool(bad), items=bad)


@check("parts.kicks_aligned")
def kicks_aligned(ctx, step, p):
    kp = kick_positions(ctx)
    if not kp:
        return na("no kicks marked")
    ct = _comp_tracks(ctx)
    on = {round(n["pos16"], 1) for n in ctx.notes("written", ct)}
    miss = [f"{sec} at 16th {pos:g}" for pos, sec in kp if not any(abs(pos - x) <= 0.5 for x in on)]
    sh = 1 - len(miss) / len(kp)
    return R(rnd(sh), p["share"], fail=sh < p["share"], items=miss)


# ---------------------------------------------------------------- performance

@check("performance.offbeat_lock")
def offbeat_lock(ctx, step, p):
    bpm = ctx.bpm or 0
    bad, val = [], {}
    band = next((b["push_ms"] for b in p["bands"] if b["bpm"][0] <= bpm <= b["bpm"][1]), None)
    for t in ctx.lead_tracks():
        pm = swing8(ctx, t).get("push_ms")
        val[t] = {"push_ms": pm}
        if band and (pm is None or not band[0] <= pm <= band[1]):
            bad.append(f"{t}: push_ms {pm} outside {band} at {bpm} bpm")
    rides = drum_tracks(ctx, {"ride"})
    sch = ctx.schedule("nominal")
    if rides and sch:
        six = sch["six"]
        rp = {round(b["t"] / six, 2): a["t"] for a, b, _ in ctx.matched(rides, "nominal")}
        d = []
        for a, b, t in ctx.matched(ctx.lead_tracks(), "nominal"):
            k = round(b["t"] / six, 2)
            if abs(k % 4 - 2) < 0.05 and k in rp:
                d.append(abs(a["t"] - rp[k]) * 1000)
        if d:
            m = float(np.median(d))
            val["offbeat_ms"] = rnd(m, 1)
            if m > p["within_ms"]:
                bad.append(f"lead offbeats {m:.1f} ms from the ride's (median)")
    note = None if "offbeat_ms" in val else "no lead offbeat falls on a ride offbeat: judged on the declared push_ms only"
    return R(val, {"bands": p["bands"], "within_ms": p["within_ms"]}, fail=bool(bad), items=bad, note=note)


def _peak_span(ctx, s):
    sp = fsec(ctx, s["name"], "solo_peak")
    if not sp:
        return None
    a0 = (s["bar0"] - 1) * 16
    if isinstance(sp, list):
        return a0 + (sp[0] - 1) * 16, a0 + sp[1] * 16
    cf = chorus_form(ctx) or {}
    letters = cf.get("form")
    lb = letter_bars(ctx)
    if not lb:
        return None
    c = chorus_of(ctx, s["name"]) or {}
    cov = c.get("covers") or letters
    i0 = max(letters.find(cov), 0)
    lens = (lb[i0:i0 + len(cov)] if cov in letters else []) or [sum(lb) / len(lb)] * len(cov)
    spans, at = [], a0
    for ch, b in zip(cov, lens):
        if ch in sp:
            spans.append((at, at + b * 16))
        at += b * 16
    return (min(x[0] for x in spans), max(x[1] for x in spans)) if spans else None


@check("performance.solo_peak")
def solo_peak(ctx, step, p):
    """Per solo: the highest note and the loudest 2-bar phrase inside its `solo_peak`. A solo cut in sections (one
    soloist, side by side) peaks where any of them declares it; where every one declares a peak, each is read alone."""
    bad, n = [], 0
    runs = []
    for run in solo_runs(ctx):
        spans = [_peak_span(ctx, s) for s in run]
        if len(run) > 1 and all(spans):
            runs += [([s], [sp]) for s, sp in zip(run, spans)]
        else:
            runs.append((run, [sp for sp in spans if sp]))
    allns = [x for x in ctx.notes("written", ctx.lead_tracks()) if x["midi"] is not None]
    for run, spans in runs:
        names = {s["name"] for s in run}
        label = run[0]["name"] if len(run) == 1 else f"{run[0]['name']}..{run[-1]['name']}"
        ns = [x for x in allns if x["sec"] in names]
        if not ns:
            continue
        n += 1
        if not spans:
            bad.append(f"{label}: no solo_peak declared")
            continue

        def inside(pos):
            return any(a - 0.01 <= pos < b - 0.01 for a, b in spans)   # pos16 is derived from seconds: rounding
        top = max(x["midi"] for x in ns)
        tops = [x for x in ns if x["midi"] == top]
        if not inside(tops[0]["pos16"]):
            bad.append(f"{label}: highest note at bar {tops[0]['bar'] + 1}, outside the peak")
        by = {}
        for x in ns:
            by.setdefault(x["bar"] // 2, []).append(x["vel"] or 0)
        loud = max(by, key=lambda k: np.mean(by[k]))
        if not inside(loud * 32):
            bad.append(f"{label}: loudest 2-bar phrase at bar {loud * 2 + 1}, outside the peak")
        r = _pool_range(ctx, tops[0]["track"])
        if r and (top > r[1] or min(x["midi"] for x in ns) < r[0]):
            bad.append(f"{label}: notes outside the instrument's range")
    if not n:
        return skip("no solo sections with a lead")
    return R(len(bad), 0, fail=bool(bad), items=bad)


def _cells4(ns):
    m = [n["midi"] for n in sorted(ns, key=lambda n: n["pos16"])]
    iv = [b - a for a, b in zip(m, m[1:])]
    return [tuple(iv[i:i + 3]) for i in range(len(iv) - 2)]


@check("coherence.lead_on_head")
def lead_on_head(ctx, step, p):
    lead = ctx.lead_tracks()
    ns = [n for n in ctx.notes("written", lead) if n["midi"] is not None]
    hs = {s["name"] for s in head_sections(ctx)}
    ss = solo_sections(ctx)
    if not hs or not ss:
        return skip("no head or no solo sections")
    head = set(_cells4([n for n in ns if n["sec"] in hs]))
    out = {}
    for s in ss:
        c = _cells4([n for n in ns if n["sec"] == s["name"]])
        if c:
            out[s["name"]] = rnd(sum(1 for x in c if x in head) / len(c))
    thr = p.get("min")
    bad = [k for k, v in out.items() if thr is not None and v < thr]
    return R(out, thr, fail=bool(bad), items=bad,
             note="uncalibrated: reported only" if thr is None else None)


# ---------------------------------------------------------------- mix

def _all_fx(ctx):
    out = []
    for t, tr in (ctx.tracks or {}).items():
        out.append((t, tr))
    for b, tr in ((ctx.P or {}).get("buses") or {}).items():
        out.append((f"bus:{b}", tr))
    return out


@check("mix.bus_comp")
def bus_comp(ctx, step, p):
    bad, comped = [], []
    for n, tr in _all_fx(ctx):
        if tr.get("sidechain"):
            bad.append(f"{n}: sidechain from {tr['sidechain'].get('source') if isinstance(tr['sidechain'], dict) else tr['sidechain']}")
        if n.startswith("bus:"):
            for f in _fx(tr, "comp"):
                comped.append(n[4:])
                if (f.get("ratio") or 1) > p["max_ratio"]:
                    bad.append(f"{n}: ratio {f.get('ratio')}:1")
    kw, note = {}, "no bus compressor" if not comped else NO_GR
    if p["max_gr_db"] is None:                       # the genre limits the ratio alone
        note = None
    elif comped and ctx.render is not None:
        from .genre_popscore import bus_gr
        g = bus_gr(ctx, comped)
        kw["gr_db"] = {b: [rnd(x, 1) for x in g["gr"][b]] for b in comped if g["gr"].get(b)}
        bad += [f"bus:{b}: gain reduction up to {v[1]:.1f} dB in {g['section']} (at most {p['max_gr_db']:g})"
                for b, v in kw["gr_db"].items() if v[1] > p["max_gr_db"] + 1e-9]
        note = GR_NOTE
    return R(len(bad), {"sidechains": 0, "max_ratio": p["max_ratio"], "max_gr_db": p["max_gr_db"]}, fail=bool(bad),
             items=bad, note=note, **kw)


NO_GR = "no render of these layers: gain reduction not measured, ratio only"
GR_NOTE = "gr_db: [mean, max] gain reduction over 100 ms windows of a window render"


@check("mix.track_comp")
def track_comp(ctx, step, p):
    """Every compressor on a track: its ratio, and its gain reduction in the section where the track is loudest
    (genre_popscore.track_gr: a window render of that track alone)."""
    comped = [t for t, tr in ctx.tracks.items() if _fx(tr, "comp") and not tr.get("mute")]
    bad = [f"{t}: ratio {f.get('ratio')}:1" for t, tr in ctx.tracks.items() for f in _fx(tr, "comp")
           if (f.get("ratio") or 1) > p["max_ratio"]]
    kw, note = {}, "no track compressor" if not comped else NO_GR
    if comped and ctx.render is not None:
        from .genre_popscore import track_gr
        g = track_gr(ctx, comped)
        kw["gr_db"] = {t: v["gr"] for t, v in g.items() if v["gr"]}
        bad += [f"{t}: gain reduction up to {v['gr'][1]:.1f} dB in {v['section']} (at most {p['max_gr_db']:g})"
                for t, v in g.items() if v["gr"] and v["gr"][1] > p["max_gr_db"] + 1e-9]
        note = GR_NOTE + " of the track alone, in its loudest section"
    return R(len(bad), {"max_ratio": p["max_ratio"], "max_gr_db": p["max_gr_db"]}, fail=bool(bad), items=bad,
             note=note, **kw)


@check("mix.space_count")
def space_count(ctx, step, p):
    mx = (ctx.P or {}).get("mix") or {}
    rets = list((mx.get("returns") or {}).keys())
    bad = []
    if len(rets) > p["max_returns"]:
        bad.append(f"{len(rets)} returns: {rets}")
    for t, tr in ctx.tracks.items():
        if ctx.role(t) == "vocal":
            continue
        if not (tr.get("sends") or tr.get("send_reverb") or tr.get("bus") and
                ((ctx.P.get("buses") or {}).get(tr["bus"]) or {}).get("sends")):
            bad.append(f"{t}: no send to a space")
    return R(len(rets), p["max_returns"], fail=bool(bad), items=bad)


def _gain_levels(P, t):
    """Per section of P's arrangement, the track's gain levels: its static level plus each value of the section's
    `auto` gain_db (the static level alone where the section automates none). The static level is every level the
    mix sets: `gain_db` (into the chain), `level_db` (after it) and the trailing `gain` fx of the track's chain (the
    gains after its last other fx, where a mix keeps a level before `level_db` existed: 030). A positive trailing
    gain right after EQ makes up what the EQ cut: up to the deepest cut of that EQ it is no move (036); what goes
    past it counts."""
    tr = (P.get("tracks") or {}).get(t) or {}
    g = (tr.get("gain_db", 0) or 0) + (tr.get("level_db", 0) or 0)
    fx = list(tr.get("fx") or [])
    trail = cut = 0.0
    while fx and isinstance(fx[-1], dict) and fx[-1].get("type") == "gain":
        trail += fx.pop().get("db", 0) or 0
    while fx and isinstance(fx[-1], dict) and fx[-1].get("type") in ("eq", "lowshelf", "highshelf"):
        cut = min(cut, fx.pop().get("gain_db", 0) or 0)
    g += min(trail, 0.0) + max(trail + cut, 0.0)
    out = []
    for a in P.get("arrangement") or []:
        v = ((a.get("auto") or {}).get(t) or {}).get("gain_db")
        vs = [x for x in (v if isinstance(v, list) else [v]) if isinstance(x, (int, float))]
        out.append([g + x for x in vs] or [g])
    return out or [[g]]


def _when(s):
    import datetime
    try:
        return datetime.datetime.strptime(s, "%Y-%m-%dT%H:%M:%SZ").replace(
            tzinfo=datetime.timezone.utc).timestamp()
    except Exception:
        return None


def start_balance(ctx, pre):
    """The mix's starting balance, as (merged project, label): `mix.marks.start_balance` (a render version, "v014",
    or {track: level in dB}); else the first render made since Mix began in this pass whose track levels (_gain_levels:
    gain_db, level_db, trailing gains, section automation) differ from the layers before mix (the balance the Mix
    agent first rendered); else None (the current balance is the start). A render made before a sampled instrument was
    levelled anew (audio.stale_levels) is passed over, and the label says so: its fader answers another instrument
    level."""
    import glob
    import json
    import os
    sb = ctx.marks("mix").get("start_balance")
    rd = ctx.renders_dir()
    if isinstance(sb, dict):
        P = {"tracks": {t: {"gain_db": float(g)} for t, g in sb.items() if isinstance(g, (int, float))},
             "arrangement": [{} for _ in (ctx.P or {}).get("arrangement") or []]}
        return P, "mix.marks.start_balance"
    if isinstance(sb, str):
        pj = os.path.join(rd, f"{sb}.project.json")
        if os.path.exists(pj):
            return json.load(open(pj)), f"{sb} (mix.marks.start_balance)"
    st = ctx.state or {}
    try:
        from v2 import session as SS
        base = SS.pass_base(st) if st.get("steps_run") is not None else 0
    except Exception:
        base = 0
    runs = (st.get("steps_run") or [])[base:] + ([st["current"]] if st.get("current") else [])
    began = [_when(r.get("began", "")) for r in runs if "mix" in (r.get("steps") or [r.get("unit")])]
    began = [b for b in began if b is not None]
    if not began or not ctx.sdir:
        return None
    t0 = min(began) - 1
    stale = {}
    for pj in sorted(glob.glob(os.path.join(rd, "v[0-9][0-9][0-9].project.json"))):
        if os.path.getmtime(pj) < t0:
            continue
        try:
            R0 = json.load(open(pj))
        except Exception:
            continue
        if any(_gain_levels(dict(R0, arrangement=[]), t) != _gain_levels(dict(pre, arrangement=[]), t)
               for t in ctx.tracks) or \
                any((a.get("auto") or {}) != (b.get("auto") or {}) for a, b in
                    zip(R0.get("arrangement") or [], pre.get("arrangement") or [])):
            ver = os.path.basename(pj).split(".")[0]
            old = A.stale_levels(ctx, ver)
            if old:
                stale[ver] = old
                continue
            return R0, ver + (f" (not {next(iter(stale))}: levelled anew since: "
                              f"{', '.join(next(iter(stale.values())))})" if stale else "")
    return None


@check("mix.level_budget")
def level_budget(ctx, step, p):
    """Every track reaches Mix at the gains the earlier steps left (in 028 all 0 dB), so the budget counts from the
    mix's starting balance (start_balance), not from those: the moves made after the balance is first set."""
    from v2 import layers as LY
    pre_layers = {k: v for k, v in (ctx.layers or {}).items() if k != "mix"}
    try:
        pre = LY.merge(pre_layers)[0]
    except Exception as e:
        return skip(f"the layers before mix do not merge: {e}")
    sb = start_balance(ctx, pre)
    if sb is None:
        return R({}, p["max_db"], note="no render of a mix balance since Mix began: the current balance is the "
                 "starting balance the budget counts from")
    P0, label = sb
    named = ctx.marks("mix").get("level_budget") or {}
    bad, val = [], {}
    for t in ctx.tracks:
        now, then = _gain_levels(ctx.P, t), _gain_levels(P0, t)
        if len(now) != len(then):                       # the form changed: compare the track's whole range
            now, then = [sum(now, [])], [sum(then, [])]
        worst = max(max(abs(max(a) - max(b)), abs(min(a) - min(b))) for a, b in zip(now, then))
        val[t] = rnd(worst, 1)
        if worst > p["max_db"] and t not in named:
            bad.append(f"{t}: {worst:.1f} dB")
    return R(val, p["max_db"], fail=bool(bad), items=bad, note=f"against the starting balance {label}")


@check("mix.peak_outlier", needs=("render",))
def peak_outlier(ctx, step, p):
    """The premaster's per-bar peaks: the highest over the 95th percentile; fails over max_db."""
    if ctx.render is None:
        return {"fail": True, "note": A.NO_RENDER}
    x = A.audio(ctx, "premaster")
    bar = 4 * 60 / (ctx.bpm or 120)
    hop = int(bar * 44100)
    pk = [float(np.abs(x[:, i:i + hop]).max()) for i in range(0, x.shape[1] - hop // 2, hop)]
    pk = [20 * np.log10(v + 1e-12) for v in pk if v > 1e-5]
    if len(pk) < 8:
        return skip("too few bars")
    d = max(pk) - float(np.percentile(pk, 95))
    return R(rnd(d, 2), p["max_db"], fail=d > p["max_db"], note="bars at the project bpm")


@check("mix.duck_keys")
def duck_keys(ctx, step, p):
    b = _808(ctx)
    if not b:
        return na("no 808")
    kicks = [t for t in ctx.tracks if ctx.role(t) == "kick"]
    bad = []
    for t in b:
        tr = ctx.tracks[t]
        keys = set()
        sc = tr.get("sidechain")
        for d in (sc if isinstance(sc, list) else [sc]):
            if isinstance(d, dict):
                s = d.get("source") or d.get("key")
                keys |= set(s if isinstance(s, list) else [s])
        for f in tr.get("fx") or []:
            s = f.get("key") or f.get("source")
            if s:
                keys |= set(s if isinstance(s, list) else [s])
        miss = [k for k in kicks if k not in keys]
        if miss:
            bad.append(f"{t}: not keyed from {miss}")
    return R(len(bad), "every kick track", fail=bool(bad), items=bad)


# ---------------------------------------------------------------- clarity

def top_share(ctx, noise, sec, lo_hz=3000):
    """{noise stem: the share of a section's frames (clarity.band_power's, 93 ms) in which it is the loudest stem above
    lo_hz}, from a window render of the render's project (as audio.stem_bands), kept between runs."""
    import json
    import clarity as CL
    import studio as ST
    from . import cache as CC
    pj = ctx.render["project"]
    t0, t1 = sec["start"], sec["end"]

    def run():
        P = json.load(open(pj))
        pre = 2 * 4 * 60.0 / P["bpm"]
        off = max(0.0, t0 - pre)
        a, b = int(round((t0 - off) * 44100)), int(round((t1 - off) * 44100))
        out = {}

        def hook(name, st):
            bp = CL.band_power(((st[0, a:b] + st[1, a:b]) * 0.5).astype(np.float32))
            out[name] = bp[np.asarray(CL.THIRD) >= lo_hz].sum(0)
        A.ctx_quiet(lambda: ST.render(P, window=(t0, t1), stem_hook=hook, pre_roll=pre))
        return loudest_share(out)
    sh = CC.render_memo(ctx, "top_share", [CC.file_digest(pj), t0, t1, lo_hz], run)
    return {t: sh.get(t, 0.0) for t in noise}


def loudest_share(power):
    """{stem: 1-D power per frame} -> {stem: the share of the frames where it is the loudest; silent frames are not}."""
    names = list(power)
    m = min((len(power[n]) for n in names), default=0)
    if not m:
        return {}
    X = np.stack([np.asarray(power[n][:m], float) for n in names])
    top = np.where(X.max(0) > 0, X.argmax(0), -1)
    return {n: float((top == i).mean()) for i, n in enumerate(names)}


@check("clarity.noise_bed", needs=("render", "stems"))
def noise_bed(ctx, step, p):
    """A kit with brushes (a sweep or a tap stem): per section, from the render's stem RMS envelopes, the lead's level
    over the sweep stems' (at least min_db_under); at mix also that a tap stem is never the loudest stem; and, where
    max_top_share is set, the share of frames in which a noise stem (sweep, tap, hat) is the loudest above 3 kHz, in the
    section where the brushes stand highest against the lead."""
    sw = drum_tracks(ctx, {"sweep"})
    tap = drum_tracks(ctx, {"tap"})
    if not sw + tap:
        return na("no brush sweep or tap in the kit (a stick kit's hats are not measured here)")
    if ctx.render is None:
        return {"fail": True, "note": A.NO_RENDER}
    if not (ctx.meta() or {}).get("stems_rms"):
        return skip("the render has no stem levels")
    bad, val, measured = [], {}, False
    st = ctx.meta()["stems_rms"]
    el, hop = A.stem_env(ctx, ctx.lead_tracks())
    es, _ = A.stem_env(ctx, sw)
    eb, _ = A.stem_env(ctx, sw + tap)
    near = None                        # (no lead, lead minus brushes, section): where the noise bed is most exposed
    for s in secs(ctx):
        def lv(e):
            return A.env_db(e, hop, s["start"], s["end"]) if e is not None else None
        a, b, n = lv(el), lv(es), lv(eb)
        if a is not None and b is not None and min(a, b) > -90:
            measured = True
            val[s["name"]] = rnd(a - b, 1)
            if a - b < p["min_db_under"]:
                bad.append(f"{s['name']}: sweep {a - b:.1f} dB under the lead")
        if n is not None and n > -90:
            on = a is not None and a > -90       # a section where the lead plays, where there is one
            d = (not on, a - n if on else -n, s)
            near = min(near or d, d, key=lambda x: x[:2])
        if step == "mix" and tap:
            measured = True
            by = {n: A.env_db(np.asarray(st[n], float) ** 2, hop or 0.05, s["start"], s["end"]) for n in st}
            by = {k: v for k, v in by.items() if v is not None}
            if by and max(by, key=by.get) in tap:
                bad.append(f"{s['name']}: the tap is the loudest stem")
    note, over = None, []
    if p.get("max_top_share") is not None and near:
        sec = near[2]
        sh = top_share(ctx, drum_tracks(ctx, {"sweep", "tap", "hat"}), sec)
        measured = True
        val["top_share"] = {t: rnd(v, 2) for t, v in sh.items()}
        note = f"share of frames loudest above 3 kHz: measured in {sec['name']}, where the brushes are nearest the lead"
        over = [f"{sec['name']}: {t} is the loudest stem above 3 kHz in {v:.0%} of the frames" for t, v in sh.items()
                if v > p["max_top_share"]]
    if not measured:
        return skip("the brushes never sound with the lead in this render")
    # the share alone only warns: its line is hand-tuned, and 036-038, approved by ear, measure 38-79%
    return R(val, {"min_db_under": p["min_db_under"], "max_top_share": p.get("max_top_share")}, fail=bool(bad + over),
             soft=bool(over and not bad), items=bad + over, note=note)
