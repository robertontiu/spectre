"""Checks the caroling_crooner genre adds (docs/genres/caroling_crooner/*.md "Checks needed"): the crooner Christmas
record with a rhythm section. Each is off in the base (base.d/caroling_crooner.json) and switched on by
engine/genres/caroling_crooner/checks.json.

Declarations they read (a check whose declaration is missing skips, or fails where the doc makes it the rule):
  form.marks.sections[sec] (or the arrangement entry): chorus ({"n", "covers"}), lead (who carries the tune in the
      section: the lead track's name, another track or "band"), interlude (true: the band's passage between two
      statements of the lead), chart (the harmony chart of the section, for its key)
  harmony.marks.chorus_form: {"form": "AABA", "bars": 32}; harmony.marks.sections[chart].key: the section's key
  palette tracks: role (lead, bass, keys, guitar, strings, brass, choir, bells, pad ...) and inst
  palette.marks.colour: [track, ...] the tracks that are a seasonal colour (sleigh bells, celesta, glockenspiel,
      chimes, harp) where the role or the instrument's name does not say so; palette.marks.not_colour: [track, ...]
"""
from collections import Counter

from .registry import check
from .music import R, skip, na, rnd
from .ctx import parse_key
from .genre import fsec, secs, chorus_of, chorus_form

COLOUR_WORDS = ("sleigh", "celesta", "celeste", "glock", "chime", "tubular", "handbell", "bell", "harp")


def _inst_text(ctx, t):
    tr = ctx.tracks.get(t) or {}
    inst = tr.get("inst") or ((tr.get("layers") or [{}])[0].get("inst")) or {}
    return " ".join(str(inst.get(k, "")) for k in ("type", "def", "role", "piece", "preset")).lower() + " " + t.lower()


def is_colour(ctx, t):
    """A seasonal colour: declared (palette.marks.colour), the role `bells`, or an instrument named for one."""
    m = ctx.marks("palette")
    if t in (m.get("not_colour") or []):
        return False
    if t in (m.get("colour") or []):
        return True
    return ctx.canon_role(t) == "bells" or any(w in _inst_text(ctx, t) for w in COLOUR_WORDS)


def _mapped(ctx):
    """[(section, covers)] of the sections that state part of the chorus form, in order."""
    out = []
    for s in secs(ctx):
        c = chorus_of(ctx, s["name"])
        if c and c["covers"]:
            out.append((s, c["covers"]))
    return out


# ---------------------------------------------------------------- palette

@check("palette.crooner_cast")
def crooner_cast(ctx, step, p):
    T = ctx.tracks
    if not T:
        return skip("no tracks in the palette yet")
    roles = Counter(ctx.canon_role(t) for t in T if not ctx.is_drum(t))
    leads = len(ctx.tracks_with(("lead", "vocal")))
    bass = len(ctx.bass_tracks())
    kit = [t for t in T if ctx.is_drum(t) and not is_colour(ctx, t)]
    comp = sum(roles[r] for r in p["comp_roles"])
    orch = sorted({ctx.canon_role(t) for t in T if ctx.canon_role(t) in p["orchestra_roles"]})
    bad = []
    if bass != 1:
        bad.append(f"{bass} bass tracks (one upright)")
    if not kit:
        bad.append("no drums (brushes, hi-hat or ride keep the time)")
    if comp < 1:
        bad.append("no comping instrument (piano or guitar)")
    if not 1 <= leads <= p["max_leads"]:
        bad.append(f"{leads} lead tracks (1 to {p['max_leads']})")
    if len(orch) < p["min_orchestra"]:
        bad.append(f"{len(orch)} orchestral families of {p['orchestra_roles']} (at least {p['min_orchestra']})")
    return R({"leads": leads, "bass": bass, "drum_voices": len(kit), "compers": comp, "orchestra": orch},
             {"max_leads": p["max_leads"], "min_orchestra": p["min_orchestra"]}, fail=bool(bad), items=bad)


@check("palette.seasonal_colour")
def seasonal_colour(ctx, step, p):
    if not ctx.tracks:
        return skip("no tracks in the palette yet")
    col = [t for t in ctx.tracks if is_colour(ctx, t)]
    lo, hi = p["count"]
    return R(len(col), [lo, hi], fail=not lo <= len(col) <= hi, items=col if col else ["no seasonal colour cast"])


# ---------------------------------------------------------------- form

@check("form.chorus_total")
def chorus_total(ctx, step, p):
    cf = chorus_form(ctx)
    if not cf or not cf.get("form"):
        return skip("no chorus form declared (harmony.marks.chorus_form)")
    m = _mapped(ctx)
    if not m:
        return skip("no section maps onto the chorus form yet")
    n = sum(len(c) for _, c in m) / len(cf["form"])
    lo, hi = p["range"]
    return R(rnd(n, 2), [lo, hi], fail=not lo - 1e-6 <= n <= hi + 1e-6,
             items=[f"{s['name']}: {c}" for s, c in m])


@check("form.key_lift")
def key_lift(ctx, step, p):
    ss = secs(ctx)
    if not ss:
        return skip("no arrangement yet")
    total = sum(s["bars"] for s in ss)
    seq, at = [], 0
    for s in ss:
        k = parse_key(ctx.section_key(s["name"]))
        if k is not None:
            seq.append((k[0], s["name"], at / max(total, 1)))
        at += s["bars"]
    if not seq:
        return skip("no key declared")
    lifts, bad = [], []
    for (a, _, _), (b, name, pos) in zip(seq, seq[1:]):
        if a == b:
            continue
        up = (b - a) % 12
        lifts.append({"at": name, "semitones": up if up <= 6 else up - 12, "pos": rnd(pos, 2)})
        if up not in p["steps"]:
            bad.append(f"{name}: key moves by {up if up <= 6 else up - 12} semitones (allowed: up {p['steps']})")
        elif pos < p["after"]:
            bad.append(f"{name}: the lift comes at {pos:.0%} of the track (not before {p['after']:.0%})")
    if len(lifts) > p["max"]:
        bad.append(f"{len(lifts)} key changes (at most {p['max']})")
    return R({"lifts": lifts}, {"max": p["max"], "steps": p["steps"], "after": p["after"]}, fail=bool(bad), items=bad)


@check("form.lead_handover")
def lead_handover(ctx, step, p):
    cf = chorus_form(ctx)
    m = _mapped(ctx)
    if not m:
        return skip("no section maps onto the chorus form yet")
    if cf and cf.get("form"):
        n = sum(len(c) for _, c in m) / len(cf["form"])
        if n < p["from_choruses"]:
            return na(f"{n:.2f} choruses: no room for a handover (from {p['from_choruses']})")
    decl = [(s, fsec(ctx, s["name"], "lead"), bool(fsec(ctx, s["name"], "interlude"))) for s, _ in m]
    named = [ld for _, ld, il in decl if ld and not il]
    if not named:
        return {"fail": True, "note": "no section declares who carries the tune (form.marks.sections[sec].lead)"}
    lt = ctx.lead_tracks()
    main = next((x for x in named if x in lt), named[0])  # the lead track, else whoever states the tune first
    hand = [s for s, ld, il in decl if il or (ld and ld != main)]
    lo, hi = p["bars"]
    bad = []
    if not hand:
        bad.append(f"every statement is carried by '{main}': no passage is handed to the band or a second voice")
    for s in hand:
        if not lo <= s["bars"] <= hi:
            bad.append(f"{s['name']}: a handover of {s['bars']} bars ({lo} to {hi})")
    last = decl[-1]
    if p.get("lead_returns", True) and hand and (last[2] or (last[1] and last[1] != main)):
        bad.append(f"{last[0]['name']}: the last statement is not the lead's ('{main}' returns to finish)")
    return R({"lead": main, "handovers": [s["name"] for s in hand]}, {"bars": [lo, hi]}, fail=bool(bad), items=bad)


# ---------------------------------------------------------------- parts

@check("parts.fills_in_gaps")
def fills_in_gaps(ctx, step, p):
    lead = [n for n in ctx.notes("written", ctx.lead_tracks()) if n["midi"] is not None]
    if not lead:
        return skip("no lead line yet")
    lt = set(ctx.lead_tracks())
    tr = [t for t in ctx.tracks if t not in lt and not ctx.is_drum(t) and ctx.canon_role(t) in p["roles"]]
    if not tr:
        return na(f"no track with a role of {p['roles']}")
    mov = [n for n in ctx.notes("written", tr) if n["midi"] is not None and n["dur16"] < p["long16"]]
    if len(mov) < p["min_notes"]:
        return na(f"{len(mov)} moving notes in the orchestra (pads only)")
    spans = sorted((n["pos16"], n["pos16"] + n["dur16"], n["midi"]) for n in lead)
    under, by_track = 0, Counter()
    for n in mov:
        hit = [s for s in spans if s[0] - 1e-6 <= n["pos16"] < s[1] - p["tail16"]]
        if not hit:
            continue
        if p.get("doubling_ok", True) and any(abs(s[0] - n["pos16"]) < 0.26 and (s[2] - n["midi"]) % 12 == 0
                                               for s in hit):
            continue  # the celesta or the strings doubling the tune at the unison or the octave
        under += 1
        by_track[n["track"]] += 1
    sh = under / len(mov)
    return R(rnd(sh), p["max_under"], fail=sh > p["max_under"],
             items=[f"{t}: {c} moving notes under the lead" for t, c in by_track.most_common()] if sh > p["max_under"] else None)
