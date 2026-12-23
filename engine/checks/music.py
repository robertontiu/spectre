"""Checks on the written layers: the brief, palette declarations, harmony, melody, the groove as written and as
performed, parts, performance, detail and mix declarations (docs/steps/*.md "Checks needed"). No audio: every
check here reads the layers and the schedules of the merged project (engine/checks/ctx.py).
"""
import copy
import json
import math
import os
import re

import numpy as np

from .registry import check

LONG_STRONG = (0, 8)


def R(value=None, threshold=None, fail=False, items=None, note=None, soft=False, **kw):
    d = {"value": value, "threshold": threshold, "fail": bool(fail), "soft": bool(soft)}
    if items:
        d["items"] = [str(i) for i in items][:40]
    if note:
        d["note"] = note
    d.update(kw)
    return d


def skip(why):
    return {"skip": why}


def na(why):
    return {"na": why}


def rnd(x, k=3):
    try:
        return round(float(x), k)
    except Exception:
        return x


def _range(s):
    """'120-160' or [120, 160] -> (lo, hi); prose: the first a-b number pair."""
    if isinstance(s, (list, tuple)) and len(s) == 2:
        return float(s[0]), float(s[1])
    if isinstance(s, (int, float)):
        return float(s), float(s)
    m = re.search(r"(\d+(?:\.\d+)?)\s*-\s*(\d+(?:\.\d+)?)", str(s or ""))
    return (float(m.group(1)), float(m.group(2))) if m else None


def _secs(s):
    """'3:15' -> 195; 195 -> 195."""
    if isinstance(s, (int, float)):
        return float(s)
    m = re.match(r"^\s*(\d+):(\d{2})\s*$", str(s))
    return int(m.group(1)) * 60 + int(m.group(2)) if m else None


def _len_range(s):
    if isinstance(s, (list, tuple)) and len(s) == 2:
        return _secs(s[0]), _secs(s[1])
    m = re.search(r"(\d+:\d{2})\s*-\s*(\d+:\d{2})", str(s or ""))
    return (_secs(m.group(1)), _secs(m.group(2))) if m else None


def _deviation(brief, field):
    dv = brief.get("deviation") or []
    if isinstance(dv, dict):
        dv = [{"field": k, "reason": v} for k, v in dv.items()]
    for d in dv:
        if isinstance(d, dict) and d.get("field") == field and d.get("reason"):
            return d["reason"]
        if isinstance(d, str) and d.startswith(field):
            return d
    return None


def _lag1(x):
    x = np.asarray(x, float)
    if len(x) < 4 or np.std(x) < 1e-9:
        return None
    return float(np.corrcoef(x[:-1], x[1:])[0, 1])


def _pat_tracks(p):
    return [k for k in p if k not in ("bars", "free") and not k.startswith("_")]


# ====================================================================== metre
# The engine's bar is always 16 sixteenth steps. A piece in another metre writes its bars inside that grid (a 3/4
# bar is 12 steps, a 6/8 bar 12, a 7/8 bar 14, a 7/16 bar 7: n * 16 / d), or makes one pattern bar one bar of the
# metre by giving the pattern its own grid (`bar16: 16`: a 7-step string in "bars": 1). A check that counts bars,
# phrase lengths or strong positions asks `metre_of` and counts in the metre's bars, never in engine bars.
def parse_metre(m):
    """'3/4', '6/8', '7/8 (2+2+3)', '2+2+3/8' or {"sig", "grouping", "bar16", "offset16"} ->
    {sig, n, den, bar16, unit16, groups, strong, offset16, plain}; None when it does not parse.
    bar16: sixteenth steps per bar of the metre; unit16: steps per counted unit; strong: the step of each group's
    start inside the bar (the positions a chord change or a strong-beat note is measured against); offset16: steps
    before the first barline (an upbeat written into the pattern); plain: 4/4 on the engine's own bar."""
    d = m if isinstance(m, dict) else {}
    sig = str(d.get("sig") or d.get("metre") or d.get("meter") or "") if d else str(m or "")
    mm = re.search(r"(\d+(?:\s*\+\s*\d+)*)\s*/\s*(\d+)", sig)
    if not mm:
        return None
    nums = [int(x) for x in re.split(r"\s*\+\s*", mm.group(1))]
    n, den = sum(nums), int(mm.group(2))
    grp = d.get("grouping") or d.get("groups") or (nums if len(nums) > 1 else None)
    g2 = re.search(r"(\d+(?:\s*\+\s*\d+)+)", sig[mm.end():])
    if grp is None and g2:
        grp = g2.group(1)
    if isinstance(grp, str):
        grp = [int(x) for x in re.split(r"\s*\+\s*", grp.strip())]
    if den not in (1, 2, 4, 8, 16, 32) or n < 1:
        return None
    if grp is None:
        grp = [2, 2] if (n, den) == (4, 4) else [3] * (n // 3) if den >= 8 and n % 3 == 0 and n > 3 else [n]
    try:
        grp = [int(x) for x in grp]
    except (TypeError, ValueError):
        return None
    if sum(grp) != n or min(grp) < 1:
        return None
    unit16 = 16.0 / den
    bar16 = float(d.get("bar16") or n * unit16)
    if d.get("bar16"):
        unit16 = bar16 / n
    strong, acc = [], 0
    for g in grp:
        strong.append(acc * unit16)
        acc += g
    return {"sig": f"{n}/{den}", "n": n, "den": den, "bar16": bar16, "unit16": unit16, "groups": grp,
            "strong": strong, "offset16": float(d.get("offset16") or 0),
            "plain": (n, den) == (4, 4) and abs(bar16 - 16) < 1e-9}


METRE_44 = parse_metre("4/4")


def metre_of(ctx, sec=None, chart=None):
    """The metre a section, a chart or the track is written in: form.marks.sections[sec].metre, then
    harmony.marks.sections[chart].metre (the section's own chart when it names one), then the locked metre
    (`marks.metre` of melody, harmony, groove or form: the first musical step writes it with tempo and key), then
    the brief's proposal (`brief.metre`); 4/4 when nothing is declared or the declaration does not parse."""
    fm = (ctx.marks("form").get("sections") or {}).get(sec) or {} if sec else {}
    hs = ctx.marks("harmony").get("sections") or {}
    cands = [fm.get("metre") if isinstance(fm, dict) else None,
             (hs.get(chart) or {}).get("metre") if chart else None,
             (hs.get(fm.get("chart")) or {}).get("metre") if isinstance(fm, dict) and fm.get("chart") else None,
             (hs.get(sec) or {}).get("metre") if sec else None]
    cands += [ctx.marks(ly).get("metre") for ly in ("melody", "harmony", "groove", "form")]
    cands.append(ctx.layer("brief").get("metre"))
    for c in cands:
        if c:
            m = parse_metre(c)
            if m:
                return m
    return METRE_44


def metre_pos(pos16, m, start16=0.0):
    """(bar index, step inside the bar) of a position in sixteenths, counted in the metre's bars from start16."""
    x = pos16 - start16 - m["offset16"]
    b = int(np.floor(x / m["bar16"] + 1e-6))
    return b, x - b * m["bar16"]


def on_strong(pos, strong, bar16, tol=0.26):
    return any(min(abs(pos - s), bar16 - abs(pos - s)) < tol for s in strong)


def _strong(p, m):
    """The strong positions of a check: its `strong` parameter in 4/4 (the genre sets the list), the metre's group
    starts otherwise, or `strong_by_metre` {"6/8": [0, 6]} where the genre gives its own."""
    by = p.get("strong_by_metre") or {}
    if m["sig"] in by:
        return [float(x) for x in by[m["sig"]]]
    return [float(x) for x in p.get("strong", [0, 8])] if m["plain"] else m["strong"]


# ====================================================================== brief
@check("brief.fields")
def brief_fields(ctx, step, p):
    from v2 import library as LIB
    from v2 import workflow as W
    b = ctx.layer("brief")
    alias = {"tempo_proposed": ("proposed", "bpm"), "key_proposed": ("proposed", "key")}
    bad = []
    for k in p.get("required") or []:
        if k in b:
            continue
        if k in alias and alias[k][1] in (b.get(alias[k][0]) or {}):
            continue
        if k == "strand" and "strand" not in b and not p.get("strands"):
            bad.append("strand (null where the genre has none)")
            continue
        bad.append(k)
    wf_ = b.get("wrong_feelings")
    if "wrong_feelings" in b and (not isinstance(wf_, list) or len(wf_) < p.get("wrong_feelings_min", 2)):
        bad.append(f"wrong_feelings: at least {p.get('wrong_feelings_min', 2)} entries")
    f = b.get("feeling")
    if isinstance(f, str) and len([s for s in re.split(r"(?<=[.!?])\s+", f.strip()) if s]) > 1:
        bad.append("feeling: one sentence")
    if "lead_mode" in b:
        try:
            LIB.lead_mode(b["lead_mode"])
        except KeyError:
            bad.append(f"lead_mode {b['lead_mode']!r}")
    g = b.get("genre")
    if g and g not in W.genres() and not os.path.isdir(os.path.join(ctx_repo(), "docs", "genres", g)):
        bad.append(f"genre {g!r} is not registered")
    dev_ok = p.get("strands_with_deviation") or []   # strands accepted only with a deviation entry
    if p.get("strand_not_null") and "strand" in b and b.get("strand") is None:
        bad.append("strand: null (the genre's brief names its strand)")
    if p.get("strands") and b.get("strand") not in p["strands"] + [None]:
        if b.get("strand") in dev_ok and _deviation(b, "strand"):
            pass
        elif b.get("strand") in dev_ok:
            bad.append(f"strand {b.get('strand')!r} needs a deviation entry (field 'strand') with its reason")
        else:
            bad.append(f"strand {b.get('strand')!r} not one of {p['strands']}")
    for k, allowed in (p.get("values") or {}).items():   # a genre brief key's values, e.g. {"pocket": [...]}
        if k in b and b[k] not in allowed:
            bad.append(f"{k} {b[k]!r} not one of {allowed}")
    if "length" in b and not (_len_range(b["length"]) or _range(b["length"])):
        bad.append("length: a range (m:ss-m:ss)")
    if p.get("constraints_lines") and isinstance(b.get("constraints"), list) and \
            len(b["constraints"]) > p["constraints_lines"]:
        bad.append(f"constraints: at most {p['constraints_lines']} lines")
    if b.get("metre") is not None:
        m = parse_metre(b["metre"])
        if not m:
            bad.append(f"metre {b['metre']!r}: write beats/unit with its grouping, e.g. 3/4, 6/8, 7/8 (2+2+3)")
        elif p.get("metres") and m["sig"] not in p["metres"]:
            bad.append(f"metre {m['sig']} not one of {p['metres']}")
    if b.get("tempo_plan") is not None:
        bad += _tempo_plan_errors(b["tempo_plan"])
    pt = b.get("port")   # a ported track (tools/v2.py port, V2 7.6): its source and mode are locked in the ledger
    if isinstance(pt, dict) and pt.get("mode") == "essence" and \
            not [k for k in (pt.get("keeps") or []) if isinstance(k, str) and k.strip()]:
        bad.append("port.keeps: an essence port names at least one element the new track keeps (brief.general.R17)")
    return R(len(bad), 0, fail=bool(bad), items=bad)


def _tempo_plan_errors(tp):
    """brief.tempo_plan: {name: bpm | "none" | {"bpm": n, "metre": "3/4", "free": true}} or a list of
    {"part" or "section", "bpm", ...}: every stated tempo a positive number, every stated metre parseable."""
    rows = list(tp.items()) if isinstance(tp, dict) else \
        [(r.get("part") or r.get("section") or f"#{i + 1}", r) for i, r in enumerate(tp) if isinstance(r, dict)] \
        if isinstance(tp, list) else None
    if not rows:
        return ["tempo_plan: a map of named parts to tempos (or a list of {part, bpm}), at least one entry"]
    bad = []
    for k, v in rows:
        if str(k).startswith("_") or v in (None, "none"):
            continue
        d = v if isinstance(v, dict) else {"bpm": v}
        bpm = d.get("bpm")
        if bpm is None and (d.get("free") or d.get("rubato")):
            continue
        r = _range(bpm) if not isinstance(bpm, bool) else None
        if not r or r[0] <= 0:
            bad.append(f"tempo_plan.{k}: no tempo ({bpm!r})")
        if d.get("metre") is not None and not parse_metre(d["metre"]):
            bad.append(f"tempo_plan.{k}: metre {d['metre']!r}")
    return bad


def ctx_repo():
    return os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


@check("brief.in_genre_range")
def brief_in_genre_range(ctx, step, p):
    b = ctx.layer("brief")
    gc = ctx.genre_cfg or {}
    bpm = b.get("tempo_proposed", (b.get("proposed") or {}).get("bpm"))
    out, items, val = False, [], {}
    bands = p.get("tempo_classes") or ([p["tempo"]] if p.get("tempo") else None)
    src = "checks.json"
    if p.get("tempo_by_metre"):   # {"3/4": [[150, 180]], "4/4": [[72, 104]]}: the pocket of the brief's metre
        m = parse_metre(b.get("metre")) if b.get("metre") is not None else None
        if m and m["sig"] in p["tempo_by_metre"]:
            bands, src = p["tempo_by_metre"][m["sig"]], f"checks.json, metre {m['sig']}"
    if p.get("tempo_by_class"):   # {"ballad": [[60, 90]], "medium": [[100, 170]]}: the band of the brief's tempo class
        cls = b.get("tempo_class")
        for line in b.get("constraints") or []:
            if isinstance(line, str) and line.split(":")[0].strip() == "tempo_class":
                cls = line.split(":", 1)[1].strip().split()[0] if line.split(":", 1)[1].strip() else cls
        cls = cls or p.get("default_class")
        if cls in p["tempo_by_class"]:
            bands, src = p["tempo_by_class"][cls], f"checks.json, tempo class {cls}"
    if not bands and gc.get("tempo"):
        r = _range(gc["tempo"])
        bands = [r] if r else None
        src = "engine/genres.json (first range in its tempo text)"
    tr = _range(bpm) if bpm is not None else None
    if tr and bands:
        val["tempo"] = bpm
        ok = any(lo - 1e-9 <= tr[0] and tr[1] <= hi + 1e-9 for lo, hi in (_range(x) for x in bands))
        if not ok and not _deviation(b, "tempo_proposed") and not _deviation(b, "tempo"):
            out = True
            items.append(f"tempo {bpm} outside {bands}")
    ln = (p.get("length_by_strand") or {}).get(b.get("strand")) or p.get("length") or gc.get("length")
    lr = _len_range(ln) if ln else None
    br = _len_range(b.get("length")) if b.get("length") else None
    if lr and br:
        val["length"] = b.get("length")
        if (br[0] < lr[0] - 1e-6 or br[1] > lr[1] + 1e-6) and not _deviation(b, "length"):
            out = True
            items.append(f"length {b.get('length')} outside {ln if isinstance(ln, str) and len(ln) < 20 else lr}")
    if not val:
        return skip("no tempo or length proposal, or no genre range")
    return R(val, {"tempo": bands, "length": lr, "from": src}, fail=out, items=items)


@check("ledger.tempo_key_lock", needs=("ledger",))
def tempo_key_lock(ctx, step, p):
    wf = ctx.wf
    if not wf:
        return skip("no workflow")
    from v2 import workflow as W
    tl = W.tempo_layer(wf)
    first = next((u["id"] for u in W.units(wf) if tl in u["layers"]), None)
    blocks = ctx.ledger.get("blocks", [])
    bad, soft = [], []
    seen_first = False
    bm = ctx.layer("brief").get("metre")
    for b in blocks:
        locked = [lk for lk in b.get("locked") or [] if isinstance(lk, dict)]
        tk = [lk for lk in locked if lk.get("layer") in (tl, "@tempo") and str(lk.get("path", "")).strip("/") in ("bpm", "key")
              or re.search(r"\b(tempo|bpm|key)\b", str(lk.get("text", "")), re.I)]
        if b.get("unit") == first:
            seen_first = True
            if not tk and step != "brief":
                bad.append(f"the {first} block locks neither tempo nor key")
            pm = parse_metre(bm) if bm else None
            if pm and not pm["plain"] and step != "brief" and not any(
                    re.search(r"\b(metre|meter)\b", str(lk.get("text", "")) + " " + str(lk.get("path", "")), re.I)
                    for lk in locked):
                soft.append(f"the brief proposes {pm['sig']}; the {first} block does not lock the metre")
        elif not seen_first and tk:
            bad.append(f"the {b.get('unit')} block locks tempo or key before {first}")
    if step == "brief":
        bb = [b for b in blocks if b.get("unit") == "brief"]
        if not bb:
            return skip("no brief block yet")
    elif not seen_first:
        return skip(f"the {first} step has not written its block yet")
    return R(len(bad), 0, fail=bool(bad), soft=bool(soft), items=bad + soft,
             note=f"tempo layer {tl}, first musical unit {first}")


# ====================================================================== palette (declarations)
@check("palette.in_pool")
def palette_in_pool(ctx, step, p):
    import bank as BK
    g = ctx.genre
    try:
        pool = BK.load_pool(g)
    except Exception:
        return skip(f"the genre has no pool (engine/genres/{g}/pool.json); docs_lint lists it")
    defs = BK.definitions()
    libs = BK.libraries()
    entries = pool.get("instruments") or []
    by_def = {e.get("def"): e for e in entries}
    by_role = {e.get("role"): e for e in entries}
    synth_types = set()  # the own synths a role may play: its def or its fallback; a kit: each piece's synth
    for e in entries:
        for k in ("def", "fallback"):
            sy = (defs.get(e.get(k)) or {}).get("synth") or {}
            synth_types |= {sy.get("type")} | {(pc or {}).get("type") for pc in (sy.get("pieces") or {}).values()}
    bad = []
    for t, tr in ctx.tracks.items():
        insts = [tr.get("inst")] if tr.get("inst") else [la.get("inst") for la in tr.get("layers") or []]
        for inst in insts:
            inst = inst or {}
            if inst.get("type") in ("bank", "bankkit"):
                e = by_role.get(inst.get("role")) if inst.get("role") else by_def.get(inst.get("def"))
                if not e:
                    bad.append(f"{t}: {inst.get('def') or inst.get('role')} not in the pool")
                    continue
                d = defs.get(e["def"]) or {}
                if "library" in d:
                    ok, why, _ = BK.licence_verdict(libs.get(d["library"]))
                    if not ok:
                        bad.append(f"{t}: {e['def']}: {why}")
            elif inst.get("type") not in synth_types:
                bad.append(f"{t}: own synth '{inst.get('type')}' has no pool entry")
    return R(len(bad), 0, fail=bool(bad), items=bad)


@check("palette.roles_declared")
def roles_declared(ctx, step, p):
    import clarity as CL
    em, gname = CL.load_eqmap(ctx.engine_genre)
    roles, aliases = CL.role_vocabulary()
    rows = set((em or {}).get("roles", {}))
    vocab = roles | set(aliases) | rows | set(p.get("extra") or [])
    forbidden = set(p.get("forbidden") or [])
    bad, soft, n = [], [], {}
    for t, tr in ctx.tracks.items():
        r = tr.get("role")
        if not r:
            bad.append(f"{t}: no role")
            continue
        c = aliases.get(r, r)
        n[c] = n.get(c, 0) + 1
        if r not in vocab:
            bad.append(f"{t}: role '{r}' is not in the role vocabulary (engine/eqmaps.json _roles) or the {gname} map")
        elif r in forbidden or c in forbidden:
            bad.append(f"{t}: role '{r}' is not used in this genre")
        elif em and r not in rows and c not in ("fx", "other", "return"):
            soft.append(f"{t}: role '{r}' has no row in the {gname} EQ map (no EQ check, no eq preset)")
    for role, lim in (p.get("counts") or {}).items():
        lo, hi = (lim if isinstance(lim, (list, tuple)) else (lim, lim))
        if not lo <= n.get(role, 0) <= hi:
            bad.append(f"{n.get(role, 0)} tracks with the role '{role}' (want {lo}-{hi})" if lo != hi else
                       f"{n.get(role, 0)} tracks with the role '{role}' (want {lo})")
    return R(len(bad), 0, fail=bool(bad), soft=bool(soft), items=bad + soft,
             note=None if em else "no EQ map for the genre: roles checked against the shared vocabulary only")


# ====================================================================== harmony
def _section_forms(ctx):
    hs = ctx.marks("harmony").get("sections") or {}
    return hs


@check("harmony.chart_complete")
def chart_complete(ctx, step, p):
    ch = ctx.charts()
    if not ch:
        return R(0, ">=1 chart", fail=True, items=["harmony.charts is empty"])
    hs = _section_forms(ctx)
    bad = []
    for name in ch:
        ln = ctx.chart_len16(name)
        d = hs.get(name) or {}
        m = metre_of(ctx, chart=name)
        b16 = m["bar16"]
        nb = ln / b16
        if abs(nb - round(nb)) > 1e-6:
            bad.append(f"{name}: {nb:g} bars of {m['sig']} (not whole; a bar is {b16:g} sixteenths)")
        if d.get("bars") and abs(d["bars"] * b16 - ln) > 1e-6:
            bad.append(f"{name}: lengths sum to {nb:g} bars of {m['sig']}, declared {d['bars']}")
        if not d.get("key") and not (ctx.P or {}).get("key"):
            bad.append(f"{name}: no key (harmony.marks.sections.{name}.key)")
        if not d.get("mode") and not (ctx.P or {}).get("key"):
            bad.append(f"{name}: no mode")
        toks = str(ch[name]).split()
        lead = next((t for t in toks), "")
        if lead.startswith("-") and not d.get("irregular"):
            bad.append(f"{name}: starts with a rest (bar not covered)")
    return R(len(bad), 0, fail=bool(bad), items=bad)


@check("harmony.symbols_valid")
def symbols_valid(ctx, step, p):
    from hand import parse_chord
    bad = []
    for name, s in ctx.charts().items():
        for tok in str(s).split():
            sym = tok.rsplit(":", 1)[0] if ":" in tok else tok
            if sym in ("-", "N.C."):
                continue
            try:
                parse_chord(sym)
            except Exception:
                bad.append(f"{name}: {sym}")
            if ":" in tok:
                try:
                    float(tok.rsplit(":", 1)[1])
                except ValueError:
                    bad.append(f"{name}: length in {tok}")
    return R(len(bad), 0, fail=bool(bad), items=bad)


@check("harmony.no_voicings")
def no_voicings(ctx, step, p):
    from hand import parse_chord
    H = ctx.layer("harmony")
    bad = []
    for name, s in (H.get("charts") or {}).items():
        if not isinstance(s, str):
            bad.append(f"{name}: not a chord string")
            continue
        for tok in s.split():
            sym = tok.rsplit(":", 1)[0]
            if not re.search(r"[A-G][#b]?-?\d$", sym):
                continue
            try:   # a symbol the hand parses as a chord is a chord (A5 is a power chord, C6/C7/C9 extensions)
                parse_chord(sym)
            except ValueError:
                bad.append(f"{name}: {tok} (octave-specific)")
    allow = p.get("bass_voice")
    if allow is None:  # the genre's bass home decides: a workflow with the bass in Harmony writes it here (caroling)
        home = (ctx.wf or {}).get("bass")
        allow = home == "harmony" or (isinstance(home, dict) and "harmony" in
                                      [home.get("default")] + list((home.get("by_role") or {}).values()) +
                                      list((home.get("by_type") or {}).values()))
    bass = set(ctx.bass_tracks())
    voices = []
    for pn, pat in (H.get("patterns") or {}).items():
        for t, part in pat.items():
            if t in ("bars", "free") or t.startswith("_"):
                continue
            if not (isinstance(part, dict) and "chords" in part):
                if allow and t in bass:
                    if t not in voices:
                        voices.append(t)
                    over = _overlaps(ctx.pattern_notes(pn, [t]))
                    if over:
                        bad.append(f"pattern {pn}.{t}: the bass voice is not one line ({over} notes sound together)")
                else:
                    bad.append(f"pattern {pn}.{t}: notes in the harmony layer" +
                               (" (only a bass track may hold the one bass voice)" if allow else ""))
            elif any(k in part for k in ("register", "voicing", "rhythm", "style")):
                bad.append(f"pattern {pn}.{t}: per-instrument fields")
    if len(voices) > 1:
        bad.append(f"{len(voices)} bass voices in the harmony layer ({', '.join(voices)}): one is allowed")
    return R(len(bad), 0, fail=bool(bad), items=bad,
             note="one monophonic bass voice allowed (the bass home is Harmony)" if allow else None)


def _overlaps(notes):
    """How many notes of a line start together with another (a chord or a second voice). Notes that only overlap at
    their ends are a slur on a monophonic instrument, not a second voice."""
    ns = sorted((n for n in notes if n["midi"] is not None), key=lambda n: n["pos16"])
    return sum(1 for a, b in zip(ns, ns[1:]) if b["pos16"] - a["pos16"] < 1e-3)


def _chord_marks(ctx):
    return ctx.marks("harmony").get("chords") or {}


@check("harmony.rhythm")
def harmony_rhythm(ctx, step, p):
    cm = _chord_marks(ctx)
    bad, over, used = [], [], {}
    for name in ctx.charts():
        m = metre_of(ctx, chart=name)
        strong = _strong(p, m)
        used[m["sig"]] = sorted(strong)
        per_bar = {}
        for s, ln, sym, i in ctx.chart_tokens(name):
            b, pos = metre_pos(s, m)
            per_bar[b] = per_bar.get(b, 0) + 1
            if not on_strong(pos, strong, m["bar16"], 1e-3) and "anticipation" not in (cm.get(f"{name}:{i}") or []):
                bad.append(f"{name} bar {b + 1} pos {pos:g}: {sym}")
        mx = p.get("max_changes_per_bar", 2)
        # a bar marked as a cadence (harmony.marks.sections[chart].cadence_bars, bars from 1) may hold cadence_max
        cad = set(((ctx.marks("harmony").get("sections") or {}).get(name) or {}).get("cadence_bars") or []) \
            if p.get("cadence_max") else set()
        over += [f"{name} bar {b + 1}: {n} changes" for b, n in per_bar.items()
                 if n > (p["cadence_max"] if b + 1 in cad else mx)]
    return R({"off_strong": len(bad), "bars_over": len(over)},
             {"strong": used.get("4/4") if list(used) == ["4/4"] else used, "max_changes_per_bar":
              p.get("max_changes_per_bar", 2)}, fail=bool(bad), soft=bool(over), items=bad + over)


@check("harmony.phrase_grid")
def phrase_grid(ctx, step, p):
    u = p.get("unit", 4)
    hs = _section_forms(ctx)
    bad = []
    for name in ctx.charts():
        m = metre_of(ctx, chart=name)
        bars = ctx.chart_len16(name) / m["bar16"]
        irr = (hs.get(name) or {}).get("irregular")
        if abs(bars / u - round(bars / u)) > 1e-6 and not irr:
            bad.append(f"{name}: {bars:g} bars" + ("" if m["plain"] else f" of {m['sig']}"))
        elif p.get("lengths") and not irr and int(round(bars)) not in p["lengths"]:
            # e.g. [8, 16]: the section form is a period; an `irregular` one need only be a multiple of the unit
            bad.append(f"{name}: {bars:g} bars" + ("" if m["plain"] else f" of {m['sig']}") + f", not {p['lengths']}")
    return R(len(bad), f"multiple of {u}" + (f", {p['lengths']}" if p.get("lengths") else ""), fail=bool(bad),
             items=bad)


def _tensions(p):
    t = p.get("tensions") or {}
    return t


def _allowed_pcs(c, tens=None, drone=None):
    if drone:
        return set(drone)
    if c is None or c["root"] is None:
        return None
    s = {(c["root"] + iv) % 12 for iv in c["ivs"]}
    if not {6, 8, 20} & set(c["ivs"]):
        s.add((c["root"] + 7) % 12)   # a chord whose spelling drops the fifth (9, 7b9, 13) still has it: only an altered fifth excludes it
    if c.get("bass") is not None:
        s.add(c["bass"])
    # the genre's table is keyed by quality ("7", "m7b5"; harmony.md); a full symbol ("G7") goes before it, and a
    # quality the table has no row for keeps the default
    m = re.fullmatch(r"[A-G][#b]?(.*?)(?:/[A-G][#b]?)?", str(c["sym"]).strip())
    q = next((k for k in (c["sym"], m.group(1) if m else None) if k in (tens or {})), None)
    if q is not None:
        extra = tens[q] or []
    else:  # default allowed tensions (hand-tuned): 9 on any chord, 11 on minor, 13 on dominant
        extra = [2] + ([5] if 3 in c["ivs"] and 4 not in c["ivs"] else []) + ([9] if 10 in c["ivs"] and 4 in c["ivs"] else [])
    s |= {(c["root"] + int(x)) % 12 for x in extra}
    return s


def _drone_for(ctx, sec):
    return ctx.drone_pcs(sec)


@check("melody.chord_fit")
def chord_fit(ctx, step, p):
    lines = ctx.lead_lines()
    solo = None
    if p.get("solo_only"):   # e.g. Performance: the composed melody was scored at Melody; only a declared solo is new
        solo = set(ctx.marks("performance").get("solo") or [])
        if not solo:
            return na("no declared solo (performance.marks.solo): the composed melody was measured at Melody")
        lines = [ln for ln in lines if ln["name"] in solo]
    if not lines:
        return skip("no lead notes" + (" in the solo sections " + ", ".join(sorted(solo)) if solo else ""))
    tot = fit = 0
    miss = []
    on = ctx.marks("melody").get("on") or {}
    for ln in lines:
        if ln["tl"] is None:
            continue
        m = metre_of(ctx, sec=ln["name"], chart=on.get(ln["name"]))
        strong = _strong(p, m)
        start = (ln["bar0"] - 1) * 16.0
        dr = _drone_for(ctx, ln["name"])
        for n in ln["notes"]:
            if not on_strong(metre_pos(n["pos16"], m, start)[1], strong, m["bar16"]):
                continue
            c = ctx.chord_at(ln["tl"], n["pos16"])
            al = _allowed_pcs(c, _tensions(p), dr)
            if al is None:
                continue
            tot += 1
            if n["midi"] % 12 in al:
                fit += 1
            else:
                miss.append(f"{ln['name']} bar {n['bar'] + 1}: {n['midi']} over {c['sym'] if c else 'drone'}")
    if not tot:
        return skip("no strong-beat lead notes aligned to a chord (melody.marks.on maps a pattern to a chart)")
    sh = fit / tot
    return R(rnd(sh), p.get("share", 0.7), fail=sh < p.get("share", 0.7), items=miss[:15],
             note=("solo sections only: " + ", ".join(sorted(solo))) if solo else None)


# ====================================================================== melody
def _lead_notes(ctx, kind="written"):
    out = []
    for ln in ctx.lead_lines(kind=kind):
        out += ln["notes"]
    return out


def _pool_range(ctx, t):
    try:
        import bank as BK
        pool = BK.load_pool(ctx.genre)
    except Exception:
        return None
    tr = ctx.tracks.get(t) or {}
    inst = tr.get("inst") or {}
    if isinstance(inst, dict) and inst.get("type") == "sax":   # the synth knows its horns; the pool gives no range
        import sax
        v = sax.VOICES.get(inst.get("voice", "tenor"))
        if v:
            return v["lo"], v["hi"]
    for e in pool.get("instruments") or []:
        if e.get("role") in (tr.get("role"), inst.get("role")) or (inst.get("def") and e.get("def") == inst.get("def")):
            r = e.get("range") or (BK.definitions().get(e.get("def")) or {}).get("range")
            if r:
                return BK.note_number(r[0]), BK.note_number(r[1])
    return None


def _nn(v):
    if v is None:
        return None
    import bank as BK
    return BK.note_number(v)


@check("melody.range")
def melody_range(ctx, step, p):
    ns = _lead_notes(ctx)
    if not ns:
        return skip("no lead notes")
    lo, hi = _nn(p.get("lo")), _nn(p.get("hi"))
    # each lead track against its own instrument's range (a sax and a piano sharing the line, 041)
    rng = {t: (lo, hi) if lo is not None else _pool_range(ctx, t) for t in dict.fromkeys(n["track"] for n in ns)}
    free = [t for t, r in rng.items() if not r]
    m = [n["midi"] for n in ns]
    span = max(m) - min(m)
    out = [f"{n['sec']} bar {n['bar'] + 1}: {n['midi']}" for n in ns
           if rng[n["track"]] and not rng[n["track"]][0] <= n["midi"] <= rng[n["track"]][1]]
    val, wide = {"low": min(m), "high": max(m), "span": span}, []
    for kind, mx in (p.get("span_by_kind") or {}).items():   # e.g. {"verse": 9}: per section, by the name's kind
        for sec in sorted({n["sec"] for n in ns if re.sub(r"[_\d]+$", "", str(n["sec"])) == kind}):
            sm = [n["midi"] for n in ns if n["sec"] == sec]
            val.setdefault("span_by_section", {})[sec] = max(sm) - min(sm)
            if max(sm) - min(sm) > mx:
                wide.append(f"{sec}: span {max(sm) - min(sm)} over {mx}")
    lim = {t: list(r) if r else [None, None] for t, r in rng.items()}
    return R(val, {"range": next(iter(lim.values())) if len(lim) == 1 else lim, "span": p.get("span", 19), "span_by_kind": p.get("span_by_kind")},
             fail=bool(out), soft=span > p.get("span", 19) or bool(wide), items=out + wide,
             note=f"no range in the pool or the genre config for {', '.join(map(str, free))}: span only" if free else None)


@check("melody.interval_profile")
def interval_profile(ctx, step, p):
    iv = []
    for ln in ctx.lead_lines():
        m = [n["midi"] for n in ln["notes"]]
        iv += [abs(b - a) for a, b in zip(m, m[1:])]
    if len(iv) < 4:
        return skip("too few intervals")
    iv = np.array(iv)
    st, big = float((iv <= 2).mean()), float((iv > 12).mean())
    return R({"steps": rnd(st), "over_octave": rnd(big)}, {"steps_min": p["steps_min"], "over_octave_max":
             p["over_octave_max"]}, fail=st < p["steps_min"] or big > p["over_octave_max"])


@check("melody.leap_recovery")
def leap_recovery(ctx, step, p):
    tot = ok = 0
    miss = []
    for ln in ctx.lead_lines():
        m = [n["midi"] for n in ln["notes"]]
        if len(m) < 4:
            continue
        med = float(np.median(m))
        lo3, hi3 = np.percentile(m, 33.3), np.percentile(m, 66.7)
        for i in range(1, len(m) - 1):
            if abs(m[i] - m[i - 1]) >= p.get("leap", 7) and (m[i] >= hi3 or m[i] <= lo3):
                tot += 1
                if (m[i + 1] - m[i]) * (med - m[i]) > 0:
                    ok += 1
                else:
                    miss.append(f"{ln['name']}: {m[i - 1]}->{m[i]}->{m[i + 1]}")
    if not tot:
        return na("no leaps into the outer thirds")
    return R(rnd(ok / tot), p["share"], fail=ok / tot < p["share"], items=miss[:10], value_n=tot)


def _given_scope(ctx):
    """(patterns, whole): what a declared given tune covers. A given tune cannot be changed to meet a check on how a
    line is composed, so those checks leave it out (rule room 3: "a given that sets off a check carries its
    exemption"). `given` is melody.marks.given or brief.given: {"source", "pattern" (a name or a list), ...}, a list
    of those, or a bare source name (the whole melody is given). An entry marked `"quote": true` is a quoted phrase
    inside an original tune: it exempts nothing. Nor does an entry of brief.given without a `pattern` (041: the tune's
    description, with one chorus of six given): the brief cannot know the patterns, so melody.marks.given must name
    them (_given_ask says so)."""
    g = _given(ctx)
    brief = not ctx.marks("melody").get("given")
    pats, whole = set(), False
    for x in (g if isinstance(g, list) else [g] if g else []):
        if isinstance(x, dict):
            if x.get("quote"):
                continue
            pp = x.get("pattern")
            pp = pp if isinstance(pp, list) else [pp] if pp else []
            pats |= set(pp)
            whole = whole or (not pp and not brief)
        elif x:
            whole = True
    return pats, whole


def _given_ask(ctx):
    """What to declare when brief.given describes a tune without naming its patterns and marks.given is not set."""
    g = ctx.layer("brief").get("given")
    if ctx.marks("melody").get("given") or not g:
        return None
    if any(isinstance(x, dict) and not x.get("quote") and not x.get("pattern") for x in (g if isinstance(g, list) else [g])):
        return "brief.given names no pattern, so no line counts as given: name them in melody.marks.given"
    return None


def _given_note(ctx, given):
    return "; ".join(x for x in (f"{given} given line(s) left out" if given else None, _given_ask(ctx)) if x) or None


def _composed_lines(ctx, lines):
    """(the lines this track composed, how many given ones were left out)."""
    pats, whole = _given_scope(ctx)
    if whole:
        return [], len(lines)
    if not pats:
        return lines, 0
    plays = {a["name"]: set(a.get("play") or []) for a in ctx.layer("form").get("arrangement") or []}
    keep = [ln for ln in lines if ln["name"] not in pats and not (plays.get(ln["name"], set()) & pats)]
    return keep, len(lines) - len(keep)


GIVEN_NA = "the tune is given: it is kept as it is (melody.given_intact), not measured as a composed line"


@check("melody.phrase_rests")
def phrase_rests(ctx, step, p):
    lm = (p.get("by_lead_mode") or {}).get(ctx.layer("brief").get("lead_mode"))
    if lm:   # e.g. {"vocal_ready": {"max_bars": 2, "rest16": 4}}: room for a vocal
        p = dict(p, **lm)
    worst, where = 0.0, None
    over = []   # (run, where) of every line and lead track over the limit, its longest run each (033 G1)
    rest16 = p.get("rest16", 4)
    lines, given = _composed_lines(ctx, ctx.lead_lines()) if p.get("given_exempt", True) else (ctx.lead_lines(), 0)
    if given and not lines:
        return na(GIVEN_NA)
    for ln in lines:
        if not ln["notes"]:
            continue
        m = metre_of(ctx, sec=ln["name"])
        b16, a0 = m["bar16"], (ln["bar0"] - 1) * 16.0 + m["offset16"]
        # per lead track (G3, 030 pass 2): a hand-over from one lead to another is two phrases, not one; the
        # pooled walk read the outro's two guitars (3.75 + 3.88 bars back to back) as one 7.88-bar line
        by_track = {}
        for n in ln["notes"]:
            by_track.setdefault(n.get("track"), []).append(n)
        for tn, ns in by_track.items():
            start = ns[0]["pos16"]
            lw, lwhere = 0.0, None
            for a, b in zip(ns, ns[1:] + [None]):
                end = a["pos16"] + a["dur16"]
                if b is None or b["pos16"] - end >= rest16 - 1e-6:
                    run = (end - start) / b16
                    if run > lw:
                        lw = run
                        lwhere = f"{ln['name']} bars {(start - a0) / b16 + 1:.0f}-{(end - a0) / b16 + 1:.0f}" + \
                            ("" if m["plain"] else f" of {m['sig']}") + \
                            (f" ({tn})" if tn is not None and len(by_track) > 1 else "")
                    if b is not None:
                        start = b["pos16"]
            if lw > worst:
                worst, where = lw, lwhere
            if lw > p["max_bars"] + 1e-6:
                over.append((lw, lwhere))
    # every line over the limit, longest first (033 G1: the check named only B at 15.68; A, A2 and A3 read 15.67
    # with the same fault, and the request that fixed B left them for another round)
    items = [f"{w}: {r:.2f} bars" for r, w in sorted(over, key=lambda x: -x[0])] if over else \
        ([where] if where else None)
    return R(rnd(worst, 2), p["max_bars"], fail=worst > p["max_bars"] + 1e-6, items=items,
             note=_given_note(ctx, given))


@check("melody.form_sparseness")
def form_sparseness(ctx, step, p):
    """A sparse theme, counted per form (game_loop melody R1, retro 032 G3): every phrase at most `max_bars` long,
    every phrase followed by a rest of at least `rest_ratio` of its length (the last one's rest counted only up to the
    form's end: the step does not know what comes after), and the bars any note sounds in at most `share` of the
    form. A form is a section (after Form) or a melody pattern (before it); phrases split at rests of `gap16`."""
    max_bars, ratio, share, gap16 = p.get("max_bars", 4), p.get("rest_ratio", 0.5), p.get("share", 0.5), \
        p.get("gap16", 4)
    lines, given = _composed_lines(ctx, ctx.lead_lines()) if p.get("given_exempt", True) else (ctx.lead_lines(), 0)
    if given and not lines:
        return na(GIVEN_NA)
    lines = [ln for ln in lines if ln["notes"]]
    if not lines:
        return skip("no lead line")
    worst, items = 0.0, []
    for ln in lines:
        m = metre_of(ctx, sec=ln["name"])
        b16 = m["bar16"]
        a0 = (ln["bar0"] - 1) * 16.0
        form16 = ln["bars"] * 16.0
        nbars = max(1, int(round(form16 / b16)))
        ns = sorted(ln["notes"], key=lambda n: n["pos16"])
        # phrases on the merged spans (overlapping notes of two lead tracks are one sounding stretch)
        spans = []
        for n in ns:
            s0, s1 = n["pos16"], n["pos16"] + n["dur16"]
            if spans and s0 - spans[-1][1] < gap16 - 1e-6:
                spans[-1][1] = max(spans[-1][1], s1)
            else:
                spans.append([s0, s1])
        where = lambda x0, x1: f"bars {int(np.floor((x0 - a0) / b16 + 1e-6)) + 1}-" \
                               f"{int(np.floor((x1 - a0 - 1e-6) / b16)) + 1}"
        for i, (s0, s1) in enumerate(spans):
            ln16 = s1 - s0
            if ln16 / b16 > max_bars + 1e-6:
                items.append(f"{ln['name']} {where(s0, s1)}: a phrase of {ln16 / b16:.2f} bars against a limit of "
                             f"{max_bars:g}")
            last = i == len(spans) - 1
            nxt = min(spans[i + 1][0], a0 + form16) if not last else a0 + form16
            rest = max(0.0, nxt - s1)
            if rest < ratio * ln16 - 1e-6:
                items.append(f"{ln['name']} {where(s0, s1)}: " + ("the last phrase" if last else "the phrase") +
                             f" ({ln16:g} sixteenths) is followed by only {rest:g} sixteenths of rest" +
                             (" up to the form's end" if last else "") + f"; at least {ratio * ln16:g} wanted")
        bars = set()
        for n in ns:
            x0, x1 = n["pos16"] - a0, n["pos16"] + n["dur16"] - a0
            bars |= set(range(int(np.floor(x0 / b16 + 1e-6)), int(np.floor((x1 - 1e-6) / b16)) + 1))
        bars = {b for b in bars if 0 <= b < nbars}
        dur = sum(s1 - s0 for s0, s1 in spans) / b16
        sh = len(bars) / nbars
        worst = max(worst, sh)
        if sh > share + 1e-6:
            items.append(f"{ln['name']} sounds in {len(bars)} of {nbars} bars (~{dur:.2f} bars by duration) against "
                         f"a limit of {share * nbars:g}")
    return R(rnd(worst, 2), share, fail=bool(items), items=items[:10] or None,
             note=_given_note(ctx, given))


def _cells(m, k=4):
    iv = [b - a for a, b in zip(m, m[1:])]
    return [tuple(iv[i:i + k - 1]) for i in range(len(iv) - k + 2)]


def _theme_lines(ctx):
    theme = ctx.marks("melody").get("theme") or []
    lines = ctx.lead_lines()
    if theme and not ctx.sections():
        lines = [ln for ln in lines if ln["name"] in theme]
    elif theme:
        fm = ctx.marks("form").get("sections") or {}
        th = [ln for ln in lines if (fm.get(ln["name"]) or {}).get("theme")]
        lines = th or lines
    return lines


@check("melody.motif_recurrence")
def motif_recurrence(ctx, step, p):
    cells = []
    for ln in _theme_lines(ctx):
        cells += _cells([n["midi"] for n in ln["notes"]])
    if len(cells) < 4:
        return skip("theme too short for 4-note cells")
    from collections import Counter
    c = Counter(cells)
    sh = sum(1 for x in cells if c[x] >= 2) / len(cells)
    return R(rnd(sh), p["share"], fail=sh < p["share"])


def _given(ctx):
    return ctx.marks("melody").get("given") or ctx.layer("brief").get("given")


def _note_values(src):
    """(notes, values) of a given entry's `notes`: a list of names or MIDI numbers (values None), or engine line
    tokens, a string or a list, "start:note:length" in sixteenths (values [(start, length)])."""
    toks = src.split() if isinstance(src, str) else list(src)
    if not toks or not all(isinstance(t, str) and t.count(":") >= 2 for t in toks):
        return toks, None
    f = [t.split(":") for t in toks]
    return [x[1] for x in f], [(float(x[0]), float(x[2])) for x in f]


def _given_rhythm(ctx, g, want, vals, got):
    """[None or what is wrong, per note] of a given entry's note values against its source's after the declared
    `retiming` ({"scale": x, "notes": {"<note from 1>": [start, length]}}, the source's sixteenths, scaled first), or
    why the rhythm was not compared (a str). The two lines are laid over each other where most notes agree."""
    from collections import Counter
    if not vals:
        return "rhythm not compared: the given entry has no note values (notes as start:note:length)"
    rt = g.get("retiming")
    if rt and not isinstance(rt, dict):
        return "rhythm not compared: the re-timing is told in words, not as {scale, notes}"
    rt = rt or {}
    k = float(rt.get("scale", 1))
    vals = [(a * k, b * k) for a, b in vals]
    for i, v in (rt.get("notes") or {}).items():
        if 1 <= int(i) <= len(vals):
            vals[int(i) - 1] = (float(v[0]), float(v[1]))
    diff = Counter(round(n["pos16"] - v[0], 1) for v, n in zip(vals, got))
    off = diff.most_common(1)[0][0] if diff else 0.0
    out = []
    for i, (v, n) in enumerate(zip(vals, got)):
        a, b = n["pos16"] - off, n["dur16"]
        out.append(None if abs(a - v[0]) <= 0.1 and abs(b - v[1]) <= 0.1 else
                   f"note {i + 1}: at {a:g} for {b:g} sixteenths, {v[0]:g} for {v[1]:g} in the source")
    return out


def _given_one(ctx, g):
    """(want, got, rhythm) of one given entry: MIDI lists, and _given_rhythm's answer; or the reason it cannot be
    measured (a str)."""
    if not isinstance(g, dict) or not g.get("pattern"):
        return "melody.marks.given needs {source, pattern, track, notes or source file}"
    src = g.get("notes")
    if src is None and g.get("source") and os.path.exists(os.path.join(ctx_repo(), g["source"])):
        sp = os.path.join(ctx_repo(), g["source"])
        if sp.endswith(".json"):
            d = json.load(open(sp))
            src = d.get("notes") if isinstance(d, dict) else d
    if not src:
        return "no parsed source notes (marks.given.notes or a .json source)"
    src, vals = _note_values(src)
    want = [int(x) + int(g.get("transpose", 0)) for x in (src if isinstance(src[0], (int, float)) else
                                                           [_nn(s) for s in src])]
    pats = g["pattern"] if isinstance(g["pattern"], list) else [g["pattern"]]
    got, at = [], 0.0
    for pn in pats:
        got += [dict(n, pos16=n["pos16"] + at) for n in ctx.pattern_notes(pn, [g["track"]] if g.get("track") else None)
                if n["midi"] is not None]
        at += 16.0 * (((ctx.P or {}).get("patterns") or {}).get(pn) or {}).get("bars", 1)
    return want, [n["midi"] for n in got], _given_rhythm(ctx, g, want, vals, got)


def _given_equal(want, got, rhythm):
    """(notes whose pitch and, where compared, note value equal the source's, what is wrong in the rhythm)."""
    r = rhythm if isinstance(rhythm, list) else [None] * len(got)
    return sum(1 for a, b, x in zip(want, got, r) if a == b and not x), [x for x in r if x]


@check("melody.given_intact")
def given_intact(ctx, step, p):
    """One given entry (a dict) or a list of them (a composition port declares one per kept v1 lead line,
    engine/v2/port.py given_entries): every entry's written notes equal its source, pitch and, where the entry
    carries them, note value; the note says where the rhythm was not compared."""
    g = _given(ctx)
    if not g:
        return na("no given tune")
    share = p.get("share", 1.0)
    if not isinstance(g, list):
        r = _given_one(ctx, g)
        if isinstance(r, str):
            return skip(r)
        want, got, rh = r
        k = min(len(want), len(got))
        same, wrong = _given_equal(want, got, rh)
        eq = same / max(len(want), 1)
        return R(rnd(eq), share, fail=eq < share or len(got) != len(want), items=wrong[:12] or None,
                 note=f"{len(got)} notes written, {len(want)} in the source; compared {k}; " +
                 (rh if isinstance(rh, str) else "pitches and note values"))
    tot = same = 0
    bad, unread, flat = [], [], 0
    for x in g:
        r = _given_one(ctx, x)
        name = f"{x.get('pattern')}.{x.get('track') or '*'}" if isinstance(x, dict) else str(x)
        if isinstance(r, str):
            unread.append(f"{name}: {r}")
            continue
        want, got, rh = r
        flat += isinstance(rh, str)
        eq, wrong = _given_equal(want, got, rh)
        tot, same = tot + len(want), same + eq
        if eq < share * len(want) or len(got) != len(want):
            bad.append(f"{name}: {eq} of {len(want)} notes equal, {len(got)} written" +
                       (f" ({wrong[0]})" if wrong else ""))
    if not tot:
        return skip("; ".join(unread[:3]) or "no measurable given entry")
    sh = same / tot
    return R(rnd(sh), share, fail=bool(bad), items=(bad + unread)[:12] or None,
             note=f"{len(g) - len(unread)} given line(s) compared" + (f", {len(unread)} not readable" if unread else "") +
             (f"; rhythm not compared in {flat} (no note values, or a re-timing told in words)" if flat else ""))


def _given_parts(ctx):
    """(set of (pattern, track or None), whole): the lines a declared given tune (not a quote) names, by pattern and
    track as written in the melody layer; `whole` when the whole melody is given (a bare source, an entry with no
    pattern; not brief.given's, see _given_scope)."""
    g = _given(ctx)
    brief = not ctx.marks("melody").get("given")
    parts, whole = set(), False
    for x in (g if isinstance(g, list) else [g] if g else []):
        if isinstance(x, dict):
            if x.get("quote"):
                continue
            pp = x.get("pattern")
            pp = pp if isinstance(pp, list) else [pp] if pp else []
            parts |= {(q, x.get("track") or None) for q in pp}
            whole = whole or (not pp and not brief)
        elif x:
            whole = True
    return parts, whole


@check("melody.notes_only")
def notes_only(ctx, step, p):
    """No non-default velocities (more than one velocity value in a part), no articulations (`/...`), accents
    (`!`, a trailing `.`), glides (`~` on the length, before any `/`) or per-part fields beyond notes. A glide in a
    declared given line is the source's (v1 wrote `32:E4:8~`): it is part of the given tune, which the melody step
    may not change (melody.given_intact), so it does not count there; anywhere else a glide is an ornament the
    performance step adds. A `~` inside an articulation (`/scoop~0.04`, a bank pitch move's length) is part of the
    articulation and counts as that."""
    bad = []
    gparts, gwhole = _given_parts(ctx)
    for pn, pat in (ctx.layer("melody").get("patterns") or {}).items():
        for t in _pat_tracks(pat):
            given = gwhole or (pn, t) in gparts or (pn, None) in gparts
            part = pat[t]
            spec = part.get("notes") if isinstance(part, dict) else part
            if isinstance(part, dict):
                extra = sorted(k for k in part if k != "notes")
                if extra:
                    bad.append(f"{pn}.{t}: fields {extra}")
            vels, marks = set(), []
            for tok in str(spec or "").split():
                f = tok.split(":")
                if len(f) > 3:
                    vels.add(f[3])
                ln = f[2] if len(f) > 2 else ""
                num = ln.split("/", 1)[0]
                if "/" in ln or "!" in num or num.endswith(".") or ("~" in num and not given):
                    marks.append(tok)
            if len(vels) > 1:
                bad.append(f"{pn}.{t}: {len(vels)} velocity values")
            if marks:
                bad.append(f"{pn}.{t}: marks in {', '.join(marks[:3])}" + (f" (+{len(marks) - 3})" if len(marks) > 3 else ""))
    for t in (ctx.layer("melody").get("tracks") or {}):
        bad.append(f"tracks.{t} in the melody layer")
    return R(len(bad), 0, fail=bool(bad), items=bad, note=_given_ask(ctx) if bad else None)


@check("melody.climax")
def climax(ctx, step, p):
    lines = _theme_lines(ctx)
    if not lines:
        return skip("no theme")
    given = 0
    if p.get("given_exempt", True):
        lines, given = _composed_lines(ctx, lines)
        if given and not lines:
            return na(GIVEN_NA)
    bad, val = [], []
    for ln in lines:
        m = [n["midi"] for n in ln["notes"]]
        if not m:
            continue
        top = max(m)
        idx = [i for i, x in enumerate(m) if x == top]
        pos = ln["notes"][idx[0]]["pos16"] - ln["notes"][0]["pos16"]
        span = ln["notes"][-1]["pos16"] - ln["notes"][0]["pos16"] or 1
        val.append({"line": ln["name"], "count": len(idx), "at": rnd(pos / span, 2)})
        if len(idx) > p["max_count"] or pos / span < p["after"]:
            bad.append(f"{ln['name']}: top {top} x{len(idx)} at {pos / span:.0%}")
    return R(val[:8], {"max_count": p["max_count"], "after": p["after"]}, fail=bool(bad), items=bad,
             note=_given_note(ctx, given))


# ====================================================================== groove
def _rhythm_tracks(ctx):
    out = []
    for pn, pat in (ctx.layer("groove").get("patterns") or {}).items():
        out += [t for t in _pat_tracks(pat) if t in ctx.tracks and t not in out]
    return out


@check("groove.feel_declared")
def feel_declared(ctx, step, p):
    G = ctx.layer("groove").get("tracks") or {}
    Pf = ctx.layer("performance").get("tracks") or {}
    bad = []
    rng = dict(p.get("ranges") or {})
    fms = ctx.marks("form").get("sections") or {}
    for mark, extra in (p.get("ranges_if_marked") or {}).items():   # e.g. {"behind": {"snare": {"push_ms": [0, 30]}}}
        if any(isinstance(v, dict) and v.get(mark) for v in fms.values()):   # push is per track, not per section
            rng.update(extra)
    for t in _rhythm_tracks(ctx):
        d = dict(G.get(t) or {}, **(Pf.get(t) or {}))
        tr = ctx.tracks.get(t) or {}
        d.update({k: tr[k] for k in ("swing", "swing8", "push_ms", "humanize_ms", "humanize") if k in tr})
        for alt in p.get("fields") or []:
            if not any(a in d for a in alt.split("|")) and not (alt.startswith("swing") and "swing" in ctx.layer("groove")):
                bad.append(f"{t}: no {alt}")
        for k, r in (rng.get(ctx.role(t)) or rng.get(t) or {}).items():
            if k in d and isinstance(d[k], (int, float)) and not (r[0] <= d[k] <= r[1]):
                bad.append(f"{t}: {k} {d[k]} outside {r}")
        sw = p.get("swing")   # the 16th swing band of the genre or strand, e.g. [0.55, 0.66]
        if sw and isinstance(d.get("swing"), (int, float)) and ctx.role(t) not in (p.get("swing_skip_roles") or []) \
                and not (sw[0] - 1e-9 <= d["swing"] <= sw[1] + 1e-9):
            bad.append(f"{t}: swing {d['swing']} outside {sw}")
    gsw = ctx.layer("groove").get("swing")
    if p.get("swing") and isinstance(gsw, (int, float)) and not (p["swing"][0] - 1e-9 <= gsw <= p["swing"][1] + 1e-9):
        bad.append(f"groove swing {gsw} outside {p['swing']}")
    return R(len(bad), 0, fail=bool(bad), items=bad,
             note="push_ms and humanizing are performance-owned keys (layers.py): read from both layers")


def _dev_ms(ctx, tracks, ref="nominal"):
    out = {}
    for a, b, t in ctx.matched(tracks, ref):
        out.setdefault(t, []).append((a["t"] - b["t"]) * 1000)
    return out


@check("groove.microtiming_range")
def microtiming_range(ctx, step, p):
    tr = _rhythm_tracks(ctx)
    d = _dev_ms(ctx, tr)
    if not d:
        return skip("no performed rhythm events")
    val, bad = {}, []
    for t, x in d.items():
        x = np.array(x)
        sd, mx = float(np.std(x)), float(np.abs(x).max())
        val[t] = [rnd(sd, 1), rnd(mx, 1)]
        if sd > p["sd_ms"] or mx > p["max_ms"]:
            bad.append(f"{t}: SD {sd:.1f} ms, max {mx:.1f} ms")
    return R(val, {"sd_ms": p["sd_ms"], "max_ms": p["max_ms"]}, fail=bool(bad), items=bad)


@check("groove.humanize_structure")
def humanize_structure(ctx, step, p):
    d = _dev_ms(ctx, _rhythm_tracks(ctx))
    val, bad = {}, []
    for t, x in d.items():
        if np.std(x) < 0.5:
            continue
        ac = _lag1(x)
        if ac is None:
            continue
        val[t] = rnd(ac, 2)
        if ac < p["autocorr"]:
            bad.append(f"{t}: lag-1 {ac:.2f}")
    if not val:
        return na("no humanized voice")
    return R(val, p["autocorr"], fail=bool(bad), items=bad)


@check("groove.velocity_levels")
def velocity_levels(ctx, step, p):
    s = ctx.schedule("written")
    if not s:
        return skip("no arrangement")
    nb = max(s["total"] / (s["six"] * 16), 1)
    val, bad = {}, []
    g0, g1 = p.get("ghost", [0.15, 0.45])
    for t in _rhythm_tracks(ctx):
        ev = s["events"].get(t) or []
        if len(ev) / nb < p.get("min_hits_per_bar", 8):
            continue
        v = np.array([e["vel"] for e in ev if e.get("vel") is not None])
        lv = len(set(np.round(v / 0.05).astype(int)))
        gh = v[v < g1]
        val[t] = lv
        if lv < p["levels"]:
            bad.append(f"{t}: {lv} levels")
        if len(gh) and (gh.min() < g0 - 1e-6):
            bad.append(f"{t}: ghost notes at {gh.min():.2f} (< {g0})")
    if not val:
        return na("no busy voice")
    return R(val, {"levels": p["levels"], "ghost": [g0, g1]}, fail=bool(bad), items=bad)


LHL = [0, -4, -3, -4, -2, -4, -3, -4, -1, -4, -3, -4, -2, -4, -3, -4]


def lhl_syncopation(onsets):
    """Longuet-Higgins and Lee syncopation of a 16-step onset set (one bar)."""
    s = 0
    for i in range(16):
        if i in onsets:
            j = (i + 1) % 16
            while j != i and j not in onsets:
                if LHL[j] > LHL[i]:
                    s += LHL[j] - LHL[i]
                    break
                j = (j + 1) % 16
    return s


@check("groove.syncopation_index")
def syncopation_index(ctx, step, p):
    s = ctx.schedule("written")
    if not s:
        return skip("no arrangement")
    m = metre_of(ctx)
    if not m["plain"]:
        return na(f"the index and its band are defined for 4/4 (Witek et al. 2014 measured 4/4 breaks); the metre is "
                  f"{m['sig']}: the genre's own check carries the grouping")
    drums = [t for t in ctx.tracks if ctx.is_drum(t)]
    bars = {}
    for t in drums:
        for e in s["events"].get(t) or []:
            p16 = e["t"] / s["six"]
            if abs(p16 - round(p16)) < 0.2:
                bars.setdefault(int(round(p16)) // 16, set()).add(int(round(p16)) % 16)
    if not bars:
        return skip("no drum onsets")
    v = float(np.mean([lhl_syncopation(o) for o in bars.values()]))
    mx = p.get("max")
    if mx is None:
        return R(rnd(v, 2), {"min": p.get("min", 0)}, fail=v <= p.get("min", 0), note="upper bound needs a genre threshold")
    return R(rnd(v, 2), [p.get("min", 0), mx], fail=v <= p.get("min", 0) or v > mx)


@check("groove.roll_rate")
def roll_rate(ctx, step, p):
    s = ctx.schedule("written")
    if not s:
        return skip("no arrangement")
    hard, warn = set(p.get("roles", ["clap"])), set(p.get("warn_roles", ["snare"]))
    lim = p.get("min16", 1.0)
    val, bad, soft = {}, [], []
    for t in ctx.tracks:
        r = ctx.role(t)
        if r not in hard | warn:
            continue
        ts = sorted(e["t"] for e in s["events"].get(t) or [])
        d = np.diff(ts) / s["six"] if len(ts) > 1 else []
        d = [x for x in d if x > 1e-3]
        if not d:
            continue
        val[t] = rnd(min(d), 3)
        if min(d) < lim - 1e-3:
            (bad if r in hard else soft).append(f"{t} ({r}): {min(d):.3g} sixteenths")
    if not val:
        return na("no clap or snare")
    return R(min(val.values()), lim, fail=bool(bad), soft=bool(soft), items=bad + soft)


@check("bass.follows_chart")
def follows_chart(ctx, step, p):
    tl = ctx.chord_timeline()
    bs = ctx.bass_tracks()
    if not tl or not bs:
        return skip("no chord timeline or no bass")
    ns = [n for n in ctx.notes("written", bs) if n["midi"] is not None]
    tot = ok = 0
    miss = []
    for c in tl:
        on = [n for n in ns if c["s"] - 0.5 <= n["pos16"] < c["s"] + 2]
        if not on:
            continue
        tot += 1
        pc = on[0]["midi"] % 12
        allow = {c["root"], c["bass"]} - {None}
        dr = ctx.drone_pcs(c["sec"]) if p.get("drone_ok", True) else None
        if dr and (ctx.marks("form").get("sections") or {}).get(c["sec"], {}).get("drone"):
            fm = ctx.marks("form")["sections"][c["sec"]]["drone"]
            from .ctx import pc_of
            d0 = pc_of(fm) if isinstance(fm, str) else None
            if d0 is not None:
                allow.add(d0)
        if pc in allow:
            ok += 1
        else:
            miss.append(f"{c['sec']} {c['sym']} at bar {c['s'] / 16 + 1:.0f}: bass {on[0]['midi']}")
    if not tot:
        return skip("no bass note at a chord onset")
    return R(rnd(ok / tot), p["share"], fail=ok / tot < p["share"], items=miss[:12])


# ====================================================================== form (declarations)
@check("form.bar_counts")
def bar_counts(ctx, step, p):
    arr = ctx.layer("form").get("arrangement") or []
    if not arr:
        return R(0, ">=1 section", fail=True, items=["no arrangement"])
    u = p.get("unit", 4)
    fm = ctx.marks("form").get("sections") or {}
    secrules = p.get("sections") or {}
    felt = p.get("felt_bar") or {}           # {pocket: written bars per felt bar}, e.g. {"halftime": 2}
    lengths = p.get("lengths")               # allowed lengths (felt bars) of every section, e.g. [4, 8, 16]
    marked = p.get("marked")                 # {"keys": ["tag", "dropout"], "range": [1, 4]}: a marked short section
    bad, kinds, felt_total, named = [], {}, 0.0, []
    # A section may be off the phrase unit when its neighbours bring the count back: a 6-bar head and its 2-bar
    # break, a 7-bar build and its 1-bar cliff, a 30-bar chorus and a 2-bar break. Measured on sessions 016-027:
    # every off-unit section is resolved inside a group of at most 3 consecutive sections, except the ending.
    group_max, free_end = p.get("group", 3), p.get("free_ending", True)
    grp, acc = [], 0

    def close(final=False):
        if grp and acc % u and not (final and free_end):
            bad.append(" + ".join(grp) + f": {acc} bars, off the {u}-bar unit" + ("" if len(grp) > 1 else
                       " and not resolved by the next sections"))
    for i, a in enumerate(arr):
        m = metre_of(ctx, sec=a["name"])
        n = (a.get("bars", 0) * 16.0 - m["offset16"]) / m["bar16"]   # the section's length in bars of its metre
        of = "" if m["plain"] else f" of {m['sig']}"
        irregular = (fm.get(a["name"]) or {}).get("irregular")
        if abs(n - round(n)) > 1e-6:
            if not irregular:
                bad.append(f"{a['name']}: {a.get('bars', 0)} engine bars are {n:g} bars{of} (not whole)")
            continue
        n = int(round(n))
        kind = re.sub(r"[_\d]+$", "", a["name"])
        kinds[kind] = kinds.get(kind, 0) + 1
        fk = felt.get(pocket_of_section(ctx, a["name"])) if felt else None
        if fk:
            if n % fk and not irregular:
                bad.append(f"{a['name']}: {n} written bars are not whole felt bars (x{fk})")
                continue
            n, of = n // fk, f"{of} felt"
        felt_total += n
        sm = fm.get(a["name"]) or {}
        if marked and any(sm.get(k) for k in marked.get("keys") or []):
            lo, hi = _range(marked.get("range") or [1, 4])
            if not lo <= n <= hi:
                bad.append(f"{a['name']}: marked {n} bars{of} (genre {marked.get('range')})")
            continue
        r = secrules.get(a["name"]) or secrules.get(kind)
        why = next((sm[k] for k in ("irregular", "rubato") if isinstance(sm.get(k), str) and sm[k].strip()), None)
        if r and p.get("departures") and why and why.strip() != "break":
            named.append(f"{a['name']} {n} bars{of}: {why.strip()}")   # off the genre's range on purpose, with a reason
            continue
        if r:
            if isinstance(r, list) and len(r) != 2 or isinstance(r, dict):
                ok = n in (r.get("in") if isinstance(r, dict) else r)
            else:
                lo, hi = _range(r)
                ok = lo <= n <= hi
            if not ok:
                bad.append(f"{a['name']}: {n} bars{of} (genre {r})")
            if p.get("departures") and grp and (acc + n) % u == 0:   # it completes the unit before it (30 + a 2-bar break)
                grp, acc = [], 0
            continue
        if lengths and not irregular:
            if n not in lengths:
                bad.append(f"{a['name']}: {n} bars{of} (genre {lengths})")
            continue
        if irregular:
            continue
        if not grp and n % u == 0:
            continue
        grp.append(f"{a['name']} {n}{of}")
        acc += n
        if acc % u == 0:
            grp, acc = [], 0
        elif len(grp) >= group_max:
            close()
            grp, acc = [], 0
    close(final=True)
    for k, need in (p.get("min_kinds") or {}).items():   # e.g. {"chorus": 2}
        if kinds.get(k, 0) < need:
            bad.append(f"{kinds.get(k, 0)} {k} section(s), at least {need}")
    if p.get("total_bars"):
        lo, hi = _range(p["total_bars"])
        if not lo <= felt_total <= hi:
            bad.append(f"total {felt_total:g} {'felt ' if felt else ''}bars outside {p['total_bars']}")
    total = sum(section_seconds(a, ctx.bpm) for a in arr)
    lr = _len_range(ctx.layer("brief").get("length"))
    if lr and not (lr[0] - 5 <= total <= lr[1] + 5):
        bad.append(f"total {int(total // 60)}:{int(total % 60):02d} outside the brief's {ctx.layer('brief').get('length')}")
    return R({"total_s": rnd(total, 1), "bars": felt_total}, {"unit": u, "length": lr, "total_bars": p.get("total_bars")},
             fail=bool(bad), items=bad, note=f"named departures: {'; '.join(named)}" if named else None)


def section_seconds(a, bpm):
    """A section's duration from the tempo map: its own `bpm` (a number, or [start, end] for a linear ramp:
    beats * 60 * ln(b2/b1) / (b2 - b1)), else the project tempo. Engine bars are 4 quarter beats."""
    beats = a.get("bars", 0) * 4.0
    v = a.get("bpm", bpm)
    try:
        vs = [float(x) for x in (v if isinstance(v, list) else [v])]
    except (TypeError, ValueError):
        vs = [float(bpm)]
    if len(vs) >= 2 and abs(vs[-1] - vs[0]) > 1e-6 and vs[0] > 0 and vs[-1] > 0:
        return beats * 60.0 * math.log(vs[-1] / vs[0]) / (vs[-1] - vs[0])
    return beats * 60.0 / (vs[0] or bpm)


def pocket_of_section(ctx, sec):
    """The pocket a section is felt in: form.marks.sections[sec].pocket, groove.marks.pocket, then brief.pocket
    (a genre brief key, workflow.json brief_keys), or None."""
    fm = (ctx.marks("form").get("sections") or {}).get(sec) or {}
    return (fm.get("pocket") if isinstance(fm, dict) else None) or ctx.marks("groove").get("pocket") \
        or ctx.layer("brief").get("pocket")


@check("form.references_resolve")
def references_resolve(ctx, step, p):
    arr = ctx.layer("form").get("arrangement") or []
    pats = set()
    for ly in ("harmony", "melody", "groove", "parts", "performance", "detail"):
        pats |= set(ctx.layer(ly).get("patterns") or {})
    owned_later = set()
    if ctx.wf:
        from v2 import workflow as W
        order = W.unit_ids(ctx.wf)
        me = ctx.unit if ctx.unit in order else None
        if me:
            for u in W.units(ctx.wf)[order.index(me) + 1:]:
                owned_later |= set(u["layers"])
    bad, pending = [], []
    for a in arr:
        for pn in a.get("play", []):
            if pn not in pats:
                pending.append(f"{a['name']}: {pn}")
    fm = ctx.marks("form").get("sections") or {}
    for s, d in fm.items():
        if s not in {a["name"] for a in arr}:
            bad.append(f"marks.sections.{s}: no such section")
        if isinstance(d, dict) and d.get("chart") and d["chart"] not in ctx.charts():
            bad.append(f"{s}: chart {d['chart']} not in harmony")
        if isinstance(d, dict) and isinstance(d.get("charts"), list):
            bad += [f"{s}: chart {c} not in harmony" for c in d["charts"] if c not in ctx.charts()]
        if isinstance(d, dict) and isinstance(d.get("theme"), str) and d["theme"] not in pats:
            bad.append(f"{s}: theme {d['theme']} not a pattern")
    # patterns no later step can define are errors; pending ones a later unit owns are fine
    if pending and not owned_later & {"groove", "parts", "performance", "detail", "melody"}:
        bad += [f"{x} (no layer defines it and no later step can)" for x in pending]
    return R(len(bad), 0, fail=bool(bad), items=bad, note=f"{len(pending)} pending patterns left to later steps" if pending else None)


# ====================================================================== parts
def _part_tracks(ctx):
    out = []
    for pat in (ctx.layer("parts").get("patterns") or {}).values():
        out += [t for t in _pat_tracks(pat) if t in ctx.tracks and t not in out]
    return out


def _parts_notes(ctx, tracks=None):
    """The written notes of the patterns the parts layer defines, and only those (the same note objects as
    ctx.notes("written")). A track only parts patterns play keeps all its notes; on a track other layers play too
    (an octave double Parts writes on the lead's track), the notes of the other layers' patterns are taken out: the
    project is scheduled once more with the parts patterns emptied, and each of its notes on that track removes the
    full schedule's note of the same pitch nearest in time (within an eighth: chord spreads draw from the random
    generator, so a re-schedule moves onsets by a few ms)."""
    def f():
        P = ctx.P
        own = set(ctx.layer("parts").get("patterns") or {})
        full = ctx.notes("written")
        if not P or not P.get("arrangement") or not own or not full:
            return []
        is_own = lambda name: name.split("@")[0] in own   # p@sec: performance's per-section copy of a pattern
        tr = P.get("tracks") or {}
        pats = P.get("patterns") or {}
        mine = {t for n, pat in pats.items() if is_own(n) and isinstance(pat, dict) for t in pat if t in tr}
        other = {t for n, pat in pats.items() if not is_own(n) and isinstance(pat, dict) for t in pat if t in tr}
        shared = mine & other
        keep = [n for n in full if n["track"] in mine and n["track"] not in shared]
        if shared:
            import copy
            Q = copy.deepcopy(P)
            for name, pat in (Q.get("patterns") or {}).items():
                if is_own(name) and isinstance(pat, dict):
                    for k in [k for k in pat if k in tr]:
                        del pat[k]
            s = ctx.schedule("written", P=Q)
            rest = {}
            for t in shared:
                for e in (s["events"].get(t) or []) if s else []:
                    rest.setdefault((t, e.get("midi")), []).append(e["t"] / s["six"])
            for t in shared:
                cand = [n for n in full if n["track"] == t]
                taken = set()
                for (tt, m), poss in rest.items():
                    if tt != t:
                        continue
                    pool = [n for n in cand if n["midi"] == m]
                    for p16 in poss:
                        best = min((n for n in pool if id(n) not in taken), key=lambda n: abs(n["pos16"] - p16),
                                   default=None)
                        if best is not None and abs(best["pos16"] - p16) <= 2:
                            taken.add(id(best))
                keep += [n for n in cand if id(n) not in taken]
            keep.sort(key=lambda n: (n["t"], n["midi"] or 0))
        return keep
    allv = ctx._once("parts_notes", f)
    return allv if tracks is None else [n for n in allv if n["track"] in set(tracks)]


def _lead_doubles(ctx, ns):
    """The parts notes in `ns` that double the melody: a note of a declared doubling (parts.marks.functions names its
    pattern or its track "doubling", or it is written on a lead track) that starts with a melody note (within a
    32nd) at the unison or an octave. The melody is every lead-track note the parts layer did not write."""
    fn = ctx.marks("parts").get("functions") or {}
    lead = set(ctx.lead_tracks())
    decl_t = {t for t in ctx.tracks if fn.get(t) == "doubling" or (ctx.tracks[t] or {}).get("function") == "doubling"}
    decl_p = {pn for pn, v in fn.items() if v == "doubling" and pn in (ctx.layer("parts").get("patterns") or {})}
    for pn in decl_p:
        decl_t |= {t for t in _pat_tracks(ctx.layer("parts")["patterns"][pn]) if t in ctx.tracks}
    decl_t |= lead
    own = {id(n) for n in _parts_notes(ctx, lead)}
    mel = [n for n in ctx.notes("written", lead) if n["midi"] is not None and id(n) not in own]
    out = set()
    for n in ns:
        if n["track"] not in decl_t:
            continue
        if any(abs(m["pos16"] - n["pos16"]) <= 0.5 and (m["midi"] - n["midi"]) % 12 == 0 for m in mel):
            out.add(id(n))
    return out


@check("parts.range")
def parts_range(ctx, step, p):
    rng = dict(p.get("ranges") or {})
    bad, checked = [], 0
    for t in _part_tracks(ctx) + ctx.lead_tracks():
        r = rng.get(t) or rng.get(ctx.role(t)) or rng.get(ctx.inst_type(t))
        r = (_nn(r[0]), _nn(r[1])) if r else _pool_range(ctx, t)
        if not r:
            continue
        checked += 1
        for n in ctx.notes("written", [t]):
            if n["midi"] is not None and not r[0] <= n["midi"] <= r[1]:
                bad.append(f"{t} {n['sec']} bar {n['bar'] + 1}: {n['midi']} (range {r[0]}-{r[1]})")
    if not checked:
        return skip("no ranges (pool.json or the genre's checks.json parts.range.ranges)")
    return R(len(bad), 0, fail=bool(bad), items=bad[:20])


def _sustained(ctx, tracks, min16=4, parts_only=False):
    ns = _parts_notes(ctx, tracks) if parts_only else ctx.notes("written", tracks)
    return [n for n in ns if n["midi"] is not None and n["dur16"] >= min16 - 1e-6]


@check("parts.low_interval_limit")
def low_interval_limit(ctx, step, p):
    tr = [t for t in _part_tracks(ctx) if not ctx.is_drum(t)]
    ns = _sustained(ctx, tr, 2, parts_only=True)
    bad = []
    by_t = {}
    for n in ns:
        by_t.setdefault(round(n["pos16"], 2), []).append(n["midi"])
    for t0, m in by_t.items():
        m = sorted(set(m))
        for a, b in zip(m, m[1:]):
            iv = b - a
            if a < p["fifth_from"] and iv < 7:
                bad.append(f"16th {t0:g}: {a}-{b}")
            elif a < p["third_from"] and iv < 3:
                bad.append(f"16th {t0:g}: {a}-{b}")
    return R(len(bad), {"fifth_below": p["fifth_from"], "third_below": p["third_from"]}, fail=bool(bad), items=bad[:12])


def section_bar(ctx, m):
    """A mark's place as (section dict, bar from 1 in it), or None: {"sec": name, "bar": n} or "name:n" (031 retro
    G14: a mark that names its section follows Form's renames and reorders; a global bar number does not)."""
    if isinstance(m, dict):
        sec, bar = m.get("sec"), m.get("bar", 1)
    elif isinstance(m, str) and ":" in m:
        sec, bar = m.rsplit(":", 1)
    else:
        return None
    s = next((x for x in ctx.sections() if x["name"] == sec), None)
    try:
        bar = int(bar)
    except (TypeError, ValueError):
        return None
    return (s, bar) if s and 1 <= bar <= s["bars"] else None


def marked_bars(ctx, items):
    """{global bar from 0} of a bar list mark (groove.marks.halftime_bars, break_bars): each item a global bar from 1
    (the older form), or a section and a bar in it ({"sec", "bar", "bars"?} or "sec:bar"); a place outside the form
    marks nothing (layers.validate warns about it)."""
    out = set()
    for m in items or []:
        if isinstance(m, (int, float)) and not isinstance(m, bool):
            out.add(int(m) - 1)
            continue
        if isinstance(m, str) and m.strip().isdigit():
            out.add(int(m) - 1)
            continue
        at = section_bar(ctx, m)
        if at:
            s, bar = at
            n = int(m.get("bars", 1)) if isinstance(m, dict) else 1
            out.update(s["bar0"] - 1 + b - 1 for b in range(bar, min(bar + max(n, 1), s["bars"] + 1)))
    return out


def passing_keys(ctx):
    """{"track:pos16"} of parts.marks.passing: each item "track:pos16" (a song position, the older form) or
    {"track", "sec", "bar", "step"} (step: the 16th in the bar from 0), which follows Form's renames and reorders."""
    out = set()
    for x in ctx.marks("parts").get("passing") or []:
        if isinstance(x, dict):
            at = section_bar(ctx, x)
            if at and x.get("track") is not None:
                s, bar = at
                out.add(f"{x['track']}:{round((s['bar0'] - 1 + bar - 1) * 16 + float(x.get('step') or 0))}")
        else:
            out.add(str(x))
    return out


@check("parts.chart_fidelity")
def chart_fidelity(ctx, step, p):
    tl = ctx.chord_timeline()
    if not tl:
        return skip("no chord timeline")
    tr = [t for t in _part_tracks(ctx) if not ctx.is_drum(t)]
    ns = [n for n in _parts_notes(ctx, tr) if n["midi"] is not None]
    dbl = _lead_doubles(ctx, ns)   # a declared doubling of the lead follows the melody's notes, passing ones too
    ns = [n for n in ns if id(n) not in dbl]
    pas = passing_keys(ctx)
    tot = ok = 0
    miss = []
    bt = set(ctx.bass_tracks())

    def home(n):
        """The chord a note sounds against: a push (it starts in the last beat and ties over the change, and the next
        chord takes it) belongs to the next chord."""
        c = ctx.chord_at(tl, n["pos16"] + 0.5)
        if c and n["pos16"] + n["dur16"] > c["e"] + 0.5 and c["e"] - n["pos16"] <= 4:
            nx = ctx.chord_at(tl, c["e"])
            if nx and n["midi"] % 12 in (_allowed_pcs(nx, _tensions(p), ctx.drone_pcs(nx["sec"])) or set()):
                return nx
        return c
    at = {}
    for n in ns:
        h = home(n)
        if h is not None:
            at.setdefault(id(h), []).append(n)
    for c in tl:
        if c["e"] - c["s"] < p.get("min16", 4):
            continue
        sn = at.get(id(c)) or []
        if not sn:
            continue
        tot += 1
        dr = ctx.drone_pcs(c["sec"])
        allowed = _allowed_pcs(c, _tensions(p), dr) or set()
        got = {n["midi"] % 12 for n in sn}
        # a note tied over from the chord before sounds here too (038: Cb held from Abm7 into Db9 is its seventh);
        # it supplies a chord tone, and is judged as a stray only under the chord it was struck on
        need = min(4.0, (c["e"] - c["s"]) / 2)
        held = {n["midi"] % 12 for n in ns if n["pos16"] < c["s"] and
                min(n["pos16"] + n["dur16"], c["e"]) - c["s"] >= need - 1e-6}
        stray = {g for g in got - allowed if not any(str(n["track"]) + ":" + str(round(n["pos16"])) in pas for n in sn)}
        defining = {(c["root"] + iv) % 12 for iv in c["ivs"] if iv % 12 in (3, 4, 10, 11)} if not dr else set()
        if all(n["track"] in bt for n in sn):   # the bass alone (a strolling bar): judged for strays only
            defining = set()
        if not stray and defining <= got | held | ({c["bass"]} if c["bass"] is not None else set()) | \
                {n["midi"] % 12 for n in ctx.notes("written", ctx.bass_tracks()) if n["midi"] is not None and
                 c["s"] - 0.5 <= n["pos16"] < c["e"] - 0.5}:
            ok += 1
        else:
            miss.append(f"{c['sec']} {c['sym']} bar {c['s'] / 16 + 1:.0f}: " +
                        (f"undeclared pcs {sorted(stray)}" if stray else f"missing {sorted(defining - got - held)}"))
    if not tot:
        return skip("no part notes over chords")
    return R(rnd(ok / tot), p["share"], fail=ok / tot < p["share"], items=miss[:12])


@check("parts.lead_clearance")
def lead_clearance(ctx, step, p):
    lead = [n for n in ctx.notes("written", ctx.lead_tracks()) if n["midi"] is not None]
    acc = _sustained(ctx, [t for t in _part_tracks(ctx) if t not in ctx.lead_tracks() and not ctx.is_drum(t)], 2)
    if not lead:
        return skip("no lead")
    tot = hit = 0.0
    for n in lead:
        tot += n["dur16"]
        for a in acc:
            if a["pos16"] <= n["pos16"] < a["pos16"] + a["dur16"] and abs(a["midi"] - n["midi"]) <= p["semitones"] \
                    and a["midi"] // 12 == n["midi"] // 12:
                hit += n["dur16"]
                break
    sh = hit / tot if tot else 0
    return R(rnd(sh), p["share"], fail=sh > p["share"])


def _chord_groups(ctx, tracks, parts_only=False):
    g = {}
    for n in _sustained(ctx, tracks, 2, parts_only):
        g.setdefault((n["track"], round(n["pos16"], 1)), []).append(n["midi"])
    return g


@check("parts.voice_motion")
def voice_motion(ctx, step, p):
    tr = [t for t in _part_tracks(ctx) if t not in ctx.bass_tracks() and not ctx.is_drum(t)]
    g = _chord_groups(ctx, tr)
    moves = []
    for t in tr:
        seq = [sorted(v) for (tt, pos), v in sorted(g.items()) if tt == t and len(v) >= 3]
        for a, b in zip(seq, seq[1:]):
            k = min(len(a), len(b))
            moves.append(np.mean([abs(x - y) for x, y in zip(a[-k:], b[-k:])]))
    if not moves:
        return na("no sustained harmony parts")
    m = float(np.mean(moves))
    return R(rnd(m, 2), p["max_mean"], fail=m > p["max_mean"])


@check("parts.parallels")
def parallels(ctx, step, p):
    tr = [t for t in _part_tracks(ctx) if not ctx.is_drum(t)]
    g = _chord_groups(ctx, tr, parts_only=True)
    bad = []
    for t in tr:
        seq = [(pos, sorted(v)) for (tt, pos), v in sorted(g.items()) if tt == t and len(v) >= 2]
        for (p0, a), (p1, b) in zip(seq, seq[1:]):
            ia, ib = (a[-1] - a[0]) % 12, (b[-1] - b[0]) % 12
            if ia == ib and ia in (0, 7) and a[0] != b[0]:
                bad.append(f"{t} 16th {p1:g}")
    return R(len(bad), 0, fail=bool(bad), items=bad[:10])


# ====================================================================== performance
# What an instrument can do decides which performance checks apply to it (a kokle cannot swell a held note, an organ
# has no touch dynamics, a violin does not run out of breath). The family of a track comes from, in this order:
# palette.marks.family {track: family}; the pool entry's or the bank definition's "family"; the instrument type;
# for a bank instrument, a keyword in its definition id or pool role. Unknown stays None: a check then applies its
# default (`unknown` in the table below).
FAMILIES = ("wind", "voice", "bowed", "plucked", "struck", "organ", "bellows", "drone", "synth", "drums")
FAMILY_BY_TYPE = {
    "sax": "wind", "woodwind": "wind", "brass": "wind", "nai": "wind", "ney": "wind", "trembita": "wind",
    "vox": "voice", "vox2": "voice", "vox2choir": "voice", "choir": "voice",
    "violin": "bowed", "fiddle": "bowed", "viola": "bowed", "cello": "bowed", "strings": "bowed",
    "strings_section": "bowed",
    "acguitar": "plucked", "cleanguitar": "plucked", "eguitar": "plucked", "archtop": "plucked", "kokle": "plucked",
    "oud": "plucked", "pluck": "plucked", "upright": "plucked", "ebass": "plucked",
    "piano": "struck", "jazzpiano": "struck", "ep": "struck", "bell": "struck", "celesta": "struck",
    "glockenspiel": "struck", "musicbox": "struck", "vibraphone": "struck", "cimbalom": "struck", "timpani": "struck",
    "organ": "organ", "accordion": "bellows", "dudas": "drone", "lira": "drone",
    "polysynth": "synth", "supersaw": "synth", "lead": "synth", "pad": "synth", "acid": "synth", "wavetable": "synth",
    "fmgrowl": "synth", "sine": "synth", "808": "synth", "sub": "synth", "bass": "synth", "trancebass": "synth",
    "air": "synth", "sampler": "synth",
}
FAMILY_KEYWORDS = [
    (r"sax|clarinet|flute|oboe|bassoon|cor_anglais|piccolo|recorder|whistle|pan_?flute|nai|kaval|fluier|sopilka|duduk|"
     r"taragot|trumpet|cornet|trombone|horn|tuba|euphonium|brass|woodwind|ocarina", "wind"),
    (r"choir|voice|vocal|vox", "voice"),
    (r"bagpipe|hurdy|lira|drone", "drone"),
    (r"accordion|bandoneon|melodica|harmonium", "bellows"),
    (r"organ", "organ"),
    (r"violin|viola|cello|contrabass|fiddle|strings", "bowed"),
    (r"guitar|harp|mandolin|cobza|kokle|bandura|oud|lute|psaltery|zither|banjo|upright|bass", "plucked"),
    (r"piano|celesta|glock|vibra|marimba|xylo|bell|chime|cimbalom|dulcimer|timpani|harpsichord|clav", "struck"),
    (r"kit|drum|perc|taiko|darbuka", "drums"),
]
# which families a check measures (base.json may replace a list per check with `families`); unknown: whether a track
# of no known family is measured
APPLIES = {
    "performance.breath": {"families": ["wind", "voice"], "unknown": False},                       # needs air
    "performance.long_note_motion": {"families": ["wind", "voice", "bowed", "bellows", "synth"], "unknown": True},
    "performance.velocity_shape": {"families": ["wind", "voice", "bowed", "plucked", "struck", "bellows", "synth"],
                                   "unknown": True},                                               # touch dynamics
    "performance.articulation_variety": {"families": ["wind", "voice", "bowed", "plucked", "struck", "organ",
                                                      "bellows", "synth"], "unknown": True},
}


def family_of(ctx, t):
    """The instrument family of a track (one of FAMILIES) or None."""
    d = (ctx.marks("palette").get("family") or {}).get(t)
    if d in FAMILIES:
        return d
    tr = ctx.tracks.get(t) or {}
    inst = tr.get("inst") or ((tr.get("layers") or [{}])[0].get("inst")) or {}
    ty = inst.get("type", "")
    if ty in ("bank", "bankkit"):
        text = f"{inst.get('def') or ''} {inst.get('role') or ''}".lower()
        try:
            import bank as BK
            e = None
            for x in (BK.load_pool(inst.get("genre") or ctx.genre).get("instruments") or []):
                if (inst.get("role") and x.get("role") == inst["role"]) or (inst.get("def") and x.get("def") == inst["def"]):
                    e = x
                    break
            dd = BK.definitions().get((e or {}).get("def") or inst.get("def")) or {}
            fam = (e or {}).get("family") or dd.get("family")
            if fam in FAMILIES:
                return fam
            text += f" {(e or {}).get('def') or ''} {dd.get('kind') or ''}".lower()
        except Exception:
            pass
        if ty == "bankkit":
            return "drums"
        for pat, fam in FAMILY_KEYWORDS:
            if re.search(pat, text):
                return fam
        return None
    if ctx.is_drum(t):
        return "drums"
    if ty in FAMILY_BY_TYPE:
        return FAMILY_BY_TYPE[ty]
    if ctx.canon_role(t) == "vocal":
        return "voice"
    return None


def applicable(ctx, cid, p, tracks=None):
    """(tracks the check measures, {track: family} of those it leaves out): the lead tracks (or `tracks`) whose
    family is in the check's list. `families` in the parameters replaces the list, `exempt_insts` (track names or
    instrument types) removes tracks, `unknown` says whether a track of no known family is measured."""
    spec = APPLIES.get(cid, {"families": list(FAMILIES), "unknown": True})
    fams = set(p.get("families") or spec["families"])
    unknown = p.get("unknown", spec["unknown"])
    ex = set(p.get("exempt_insts") or [])
    keep, out = [], {}
    for t in (ctx.lead_tracks() if tracks is None else tracks):
        fam = family_of(ctx, t)
        if t in ex or ctx.inst_type(t) in ex:
            out[t] = "exempt"
        elif (fam in fams) if fam else unknown:
            keep.append(t)
        else:
            out[t] = fam or "unknown"
    return keep, out


def _not_applicable(cid, out):
    # a skip, not a pass: nothing was measured (030: four leads of other families were scored as passes)
    return skip(f"not measured on {', '.join(f'{t} ({f})' for t, f in sorted(out.items()))}: {cid} needs "
              f"{'/'.join(APPLIES.get(cid, {}).get('families', []))}") if out else None


def _left_out(out):
    return f"not measured on {', '.join(f'{t} ({f})' for t, f in sorted(out.items()))}" if out else None


def _phrases(notes, gap16=4):
    out, cur = [], []
    for n in notes:
        if cur and n["pos16"] - (cur[-1]["pos16"] + cur[-1]["dur16"]) >= gap16 - 1e-6:
            out.append(cur)
            cur = []
        cur.append(n)
    if cur:
        out.append(cur)
    return out


def _rubato_secs(ctx):
    fm = ctx.marks("form").get("sections") or {}
    return {s for s, d in fm.items() if isinstance(d, dict) and d.get("rubato")}


@check("performance.velocity_shape")
def velocity_shape(ctx, step, p):
    if not ctx.lead_tracks():
        return skip("no lead")
    tr, out = applicable(ctx, "performance.velocity_shape", p)
    if not tr:
        return _not_applicable("performance.velocity_shape", out)
    ph, ac = [], []
    for t in tr:  # phrases per instrument: two leads answering each other are two lines
        ns = [n for n in ctx.notes("perf", [t]) if n["midi"] is not None]
        ph += [x for x in _phrases(ns) if len(x) >= 4]
        # the correlation of a note's velocity with the next note's, over the whole line: inside a phrase of four
        # to seven notes (the median on sessions 022-027) the estimate is biased negative and mostly noise
        a = _lag1([n["vel"] for n in ns]) if len(ns) >= 8 else None
        if a is not None:
            ac.append(a)
    if not ph:
        return skip("no phrase of 4 notes or more")
    rng = [max(n["vel"] for n in x) - min(n["vel"] for n in x) for x in ph]
    sh = float(np.mean([r >= p["range"] for r in rng]))
    acm = float(np.mean(ac)) if ac else 0.0
    return R({"share": rnd(sh), "autocorr": rnd(acm, 2)}, {"range": p["range"], "share": p["share"],
             "autocorr": p["autocorr"]}, fail=sh < p["share"] or acm <= p["autocorr"], note=_left_out(out))


def _shift_ms(ctx, tracks):
    """{id(nominal event): ms}: each nominal event's articulate `shift` in ms (nominal minus the same schedule
    merged with the shifts taken out, matched by index per track). 031 G6: a lead written behind note by note
    measured as on the grid."""
    art = (ctx.layer("performance").get("articulate") or {})
    if not any("shift" in (ch or {}) for by in art.values() for st in (by or {}).values()
               for ch in (st or {}).values() if isinstance(ch, dict)):
        return {}
    L = copy.deepcopy(ctx.layers)
    for by in (L["performance"].get("articulate") or {}).values():
        for st in (by or {}).values():
            for ch in (st or {}).values():
                if isinstance(ch, dict):
                    ch.pop("shift", None)
    from .ctx import Ctx
    a = ctx.schedule("nominal")
    b = Ctx(ctx.sdir, layers=L, genre=ctx.genre, wf=ctx.wf).schedule("nominal")
    out = {}
    for t in tracks:
        ea, eb = (a or {}).get("events", {}).get(t) or [], (b or {}).get("events", {}).get(t) or []
        if ea and len(ea) == len(eb):
            out.update({id(x): (x["t"] - y["t"]) * 1000 for x, y in zip(ea, eb)})
    return out


@check("performance.timing_feel")
def timing_feel(ctx, step, p):
    rub = _rubato_secs(ctx) if p.get("rubato_exempt", True) else set()
    lt = ctx.lead_tracks()
    pairs = ctx.matched(lt, "written")
    if not pairs:
        return skip("no lead")
    s = ctx.schedule("written")
    secs = s["sections"]

    def sec(t):
        return next((x["name"] for x in secs if x["start"] - 1e-6 <= t < x["end"]), None)
    nom = ctx.schedule("nominal")
    # the nominal schedule keeps the declared swing: compare perf with it, push included in the mean
    pr = ctx.matched(lt, "nominal")
    d = np.array([(a["t"] - b["t"]) * 1000 for a, b, _ in pr])
    # the written placement: articulate shifts are the page's, so they count toward the placement (G6)
    shm = _shift_ms(ctx, lt)
    sh = np.array([shm.get(id(b), 0.0) for _, b, _ in pr]) if shm else np.zeros(len(d))
    sec_of = [sec(b["t"]) for _, b, _ in pairs][:len(d)]
    keep = np.array([x not in rub for x in sec_of]) if len(sec_of) == len(d) else np.ones(len(d), bool)
    push = np.mean([ctx.tracks.get(t, {}).get("push_ms", 0) for t in lt])
    dd = d + push + sh  # nominal already holds push and the shifts: add them back for the placement
    sd = float(np.std(d))
    # a paraphrased statement moves notes on purpose, by up to a beat (genre R8, 037 gap): a note whose written
    # shift goes over the maximum there is a new place in the bar, not feel, so it leaves the maximum and the mean
    para = {k for k, v in (ctx.marks("form").get("sections") or {}).items()
            if isinstance(v, dict) and v.get("statement") == "paraphrase"} | set(
        ctx.marks("performance").get("paraphrase") or [])
    moved = np.array([x in para for x in sec_of]) & (np.abs(sh) > p["max_ms"]) if len(sec_of) == len(d) \
        else np.zeros(len(d), bool)
    beat = 60000.0 / float(ctx.bpm or 120)
    far = moved & (np.abs(sh) > beat + p["max_ms"])
    keep = keep & (~moved | far)
    felt = dd[~moved] if (~moved).any() else dd
    mx = float(np.abs(dd[keep]).max()) if keep.any() else 0.0
    ac = _lag1(d) or 0.0
    val = {"sd_ms": rnd(sd, 1), "max_ms": rnd(mx, 1), "autocorr": rnd(ac, 2),
           "placement_ms": rnd(float(np.mean(felt)), 1)}
    if moved.any():
        val["paraphrase_moves"] = int(moved.sum())
    lo, hi = p["sd_ms"]
    # a declared constant placement other than zero (R2): push_ms, or articulate shifts written behind or ahead
    placed = abs(push + (float(np.mean(sh)) if len(sh) else 0.0)) >= p.get("placement_min_ms", 1.0)
    fail = sd > hi or (sd < lo and not placed) or mx > p["max_ms"] or ac < p["autocorr"]
    if p.get("placement_ms"):
        a, b = p["placement_ms"]
        fail = fail or not (a <= np.mean(felt) <= b)
    items = []
    fms = ctx.marks("form").get("sections") or {}
    for mark, (a_, b_) in (p.get("placement_by_mark") or {}).items():   # e.g. {"behind": [20, 30]}
        for nm in [k for k, v in fms.items() if isinstance(v, dict) and v.get(mark)]:
            sel = np.array([x == nm for x in sec_of]) if len(sec_of) == len(dd) else None
            if sel is None or not sel.any():
                continue
            mpl = float(np.mean(dd[sel]))
            val.setdefault("placement_by_section", {})[nm] = rnd(mpl, 1)
            if not a_ <= mpl <= b_:
                fail = True
                items.append(f"{nm} ({mark}): mean placement {mpl:+.1f} ms outside [{a_}, {b_}]")
    if p.get("swing_points") is not None:   # the lead's declared 16th swing against the hats' (points of 100)
        gsw = ctx.layer("groove").get("swing")
        gsw = gsw if isinstance(gsw, (int, float)) else 0.5

        def swing_of(t):
            v = (ctx.tracks.get(t) or {}).get("swing")
            return v if isinstance(v, (int, float)) else gsw
        hats = [t for t in ctx.tracks if "hat" in str(ctx.role(t) or t).lower()]
        if hats:
            hs = float(np.mean([swing_of(t) for t in hats]))
            val["swing_gap"] = rnd(max(abs(swing_of(t) - hs) for t in lt) * 100, 1)
            if val["swing_gap"] > p["swing_points"] + 1e-6:
                fail = True
                items.append(f"lead swing {val['swing_gap']} points from the hats' {hs:.2f}")
    _ = nom
    return R(val, {k: p[k] for k in ("sd_ms", "max_ms", "autocorr", "placement_ms", "swing_points", "placement_by_mark")
                   if k in p},
             fail=fail, items=items or None, note=f"rubato sections exempt from the maximum: {sorted(rub)}" if rub else None)


@check("performance.articulation_variety")
def articulation_variety(ctx, step, p):
    if not ctx.lead_tracks():
        return skip("no lead")
    tr, out = applicable(ctx, "performance.articulation_variety", p)
    if not tr:
        return _not_applicable("performance.articulation_variety", out)
    cls, kinds, total = [], {}, 0
    for t in tr:  # per instrument: the gap to the next note of the same line
        ns = [n for n in ctx.notes("perf", [t]) if n["midi"] is not None]
        total += len(ns)
        for a, b in zip(ns, ns[1:]):
            ioi = b["t"] - a["t"]
            if ioi <= 0:
                continue
            r = a["dur16"] * ctx.six / ioi
            cls.append(0 if r > 0.95 else 1 if r >= 0.6 else 2)
        for n in ns:  # the instrument's own marks: a slur, a tongued or bowed stroke, a pizzicato, a staccato
            for a in (n.get("art") or []) if isinstance(n.get("art"), (list, tuple)) else []:
                k = re.match(r"[a-z]+", str(a).lower())
                if k and not ORN.match(str(a)):
                    kinds[k.group(0)] = kinds.get(k.group(0), 0) + 1
    if total < 8:
        return skip("too few lead notes")
    sh = [cls.count(k) / len(cls) for k in range(3)] if cls else [0, 0, 0]
    n_ok = sum(1 for x in sh if x >= p["share"])
    marked = sorted(k for k, c in kinds.items() if c / total >= p["share"])
    plain = 1 if marked and sum(kinds.values()) < total else 0    # unmarked notes are a kind of their own
    return R({"legato": rnd(sh[0]), "normal": rnd(sh[1]), "short": rnd(sh[2]), "marks": marked},
             {"classes": p["classes"], "share": p["share"]},
             fail=n_ok < p["classes"] and len(marked) + plain < p["classes"], note=_left_out(out))


@check("performance.breath")
def breath(ctx, step, p):
    """max_s: the longest stretch of continuous lead sound without a gap of gap_ms, per lead of a measured family.
    max_s_by_family {family: s} sets a family's own maximum (a genre's choice, sourced or marked hand-tuned in its
    checks.json). A lead the check leaves out is a skip, never a pass (030: four leads of no listed family were
    scored as passes)."""
    tr, out = applicable(ctx, "performance.breath", p)
    if not tr:
        fams = "/".join(p.get("families") or APPLIES["performance.breath"]["families"])
        return skip(f"no {fams} lead to measure" + (f" ({', '.join(f'{t}: {f}' for t, f in sorted(out.items()))})"
                                                     if out else ""))
    per = p.get("max_s_by_family") or {}
    worst, where, fail = 0.0, None, False
    for t in tr:
        lim = per.get(family_of(ctx, t) or "", p["max_s"])
        ns = [n for n in ctx.notes("perf", [t]) if n["midi"] is not None]
        if not ns:
            continue
        st = ns[0]["t"]
        end = st
        for a, b in zip(ns, ns[1:] + [None]):
            end = max(end, a["t"] + a["dur16"] * ctx.six)   # a chord or an overlap: the longest note ends the sound
            if b is None or b["t"] - end >= p["gap_ms"] / 1000:
                run = end - st
                fail = fail or run > lim
                if run > worst:
                    worst, where = run, f"{t} at {st:.1f} s"
                if b is not None:
                    st = end = b["t"]
    thr = dict(per, default=p["max_s"]) if per else p["max_s"]
    return R(rnd(worst, 2), thr, fail=fail, items=[where] if where else None, note=_left_out(out))


def _wheel_vibs(ctx, t, long_ms):
    """A wheel-played bank lead's long notes that carry `vib`: [(note, onset s, dur s)] (engine/bank.py vib_spec: the
    token's @onset, else the track's vib_onset, else the bank's 0.12 s)."""
    import bank as BK
    tr = ctx.tracks.get(t) or {}
    if ctx.inst_type(t) not in ("bank",):
        return []
    out = []
    for n in ctx.notes("perf", [t]):
        dur = n["dur16"] * ctx.six
        if n["midi"] is None or dur * 1000 < long_ms:
            continue
        pa = BK.pitch_arts(n.get("art"))
        if "vib" in pa:
            out.append((n, BK.vib_spec(pa["vib"], dur, tr.get("vib_onset"), tr.get("vib_bloom"))[1], dur))
    return out


# models that move every held note by themselves and read no `/vib` mark: their vibrato (or breath) plays unless the
# inst zeroes the key named (engine/instruments.py mono_voice; retro 032 G12: a nai's delayed 4.6 Hz vibrato and its
# breath were not seen). The violin, the sax and the voices read `/vib`: their long notes still ask for it written
# (test_checks.py test_performance_families), as before.
MOVING_MODELS = {"nai": ("vibrato", "breath"), "ney": ("vibrato", "breath"), "fiddle": ("vibrato",),
                 "trembita": ("vibrato",), "lead": ("vibrato",)}
MOTION_KEYS = ("vib_depth", "vibrato", "vib", "swell", "breath")


def _track_insts(tr):
    """Every instrument a track plays: its inst, or each layer's inst of a stack (`layers: [{inst, ...}]`)."""
    out = [tr["inst"]] if isinstance(tr.get("inst"), dict) else []
    out += [ly["inst"] for ly in tr.get("layers") or [] if isinstance(ly, dict) and isinstance(ly.get("inst"), dict)]
    return out


def _inst_moves(inst):
    """Whether an instrument moves a held note: a motion key set, or a model whose own vibrato/breath is not zeroed."""
    if any(inst.get(k) for k in MOTION_KEYS):
        return True
    keys = MOVING_MODELS.get(inst.get("type"))
    return bool(keys) and any(inst.get(k, 1) for k in keys)


@check("performance.long_note_motion")
def long_note_motion(ctx, step, p):
    """Share of long lead notes that move; with `onset_share` (pop_rock R2: a third), every vibrato on a long note
    starts after that share of the note, read from the notes on any family of lead whose vibrato the engine plays
    from a token (a bank instrument's pitch wheel: retro 030 G7, the plucked guitar leads were not measured)."""
    if not ctx.lead_tracks():
        return na("no lead")
    lt, out = applicable(ctx, "performance.long_note_motion", p)
    osh = p.get("onset_share")
    late, nv = [], 0
    if osh:
        for t in ctx.lead_tracks():
            for n, on, dur in _wheel_vibs(ctx, t, p["long_ms"]):
                nv += 1
                if on < osh * dur - 1e-6:
                    late.append(f"{t} bar {n['bar'] + 1} ({n['sec']}): vibrato at {on:.2f} s of a {dur:.2f} s note "
                                f"(after {osh:.0%}: {osh * dur:.2f} s)")
    if not lt and not nv:
        return _not_applicable("performance.long_note_motion", out)
    tot = mv = 0
    for t in lt:  # per instrument: one lead's vibrato does not move another lead's long notes
        ns = [n for n in ctx.notes("perf", [t]) if n["midi"] is not None and
              n["dur16"] * ctx.six * 1000 >= p["long_ms"]]
        moving_inst = any(_inst_moves(i) for i in _track_insts(ctx.tracks.get(t) or {}))
        tot += len(ns)
        mv += sum(1 for n in ns if n.get("art") or n.get("glide") or moving_inst)
    if not tot and not nv:
        return na("no long lead notes")
    sh = mv / tot if tot else None
    val = rnd(sh) if not osh else {"share": rnd(sh) if sh is not None else None, "early_vibrato": len(late)}
    thr = p["share"] if not osh else {"share": p["share"], "onset_share": osh}
    return R(val, thr, fail=(sh is not None and sh < p["share"]) or bool(late), items=late,
             note="a long note moves through its articulation (/swell, /vib, glide) or the instrument's vibrato or breath"
             + (f"; {_left_out(out)}" if out else ""))


ORN = re.compile(r"^(g|grace|tr|trill|mord|turn|scoop|fall|doit|shake|orn|ac|acc|flip|bend)", re.I)
# a cut is an ornament on the end-blown flutes (engine/instruments.py _wind_marks, retro 032 G13); on the sax it ends
# the note with the tongue, not an ornament, so it counts only where the flute model reads it
CUT = re.compile(r"^cut([-+=]|$)")
CUT_INSTS = {"nai", "ney"}


@check("performance.ornament_density")
def ornament_density(ctx, step, p):
    rub = _rubato_secs(ctx) if p.get("rubato_exempt", True) else set()
    ns = [n for n in ctx.notes("perf", ctx.lead_tracks()) if n["midi"] is not None]
    if not ns:
        return skip("no lead")
    cuts = {t for t in ctx.lead_tracks() if ctx.inst_type(t) in CUT_INSTS}

    def is_orn(a, t):
        return bool(ORN.match(a) or (t in cuts and CUT.match(a)))
    orn = [bool(n.get("art") and any(is_orn(a, n["track"]) for a in n["art"])) for n in ns]
    kinds = [tuple(sorted(a for a in (n.get("art") or []) if is_orn(a, n["track"]))) for n in ns]
    ns_s = sorted(range(len(ns)), key=lambda i: (ns[i]["track"], ns[i]["pos16"]))
    for a, b in zip(ns_s, ns_s[1:]):   # a grace written out (an instrument with no `g`): a 32nd or less, the next note a step away within
        # 0.75 sixteenth (performed timing moves both)
        x, y = ns[a], ns[b]
        if x["track"] == y["track"] and x["dur16"] <= 0.5 and 0 < y["pos16"] - x["pos16"] <= 0.75 \
                and 1 <= abs(y["midi"] - x["midi"]) <= 2:
            orn[a], kinds[a] = True, ("written grace",)
    d = sum(orn) / len(ns)
    run = best = 0
    for i, (o, n) in enumerate(zip(orn, ns)):
        if n["sec"] in rub:
            run = 0
            continue
        run = run + 1 if o and i and kinds[i] == kinds[i - 1] else (1 if o else 0)
        best = max(best, run)
    lo, hi = p["band"]
    return R({"density": rnd(d), "max_run": best}, {"band": p["band"], "max_run": p["max_run"]},
             fail=not (lo <= d <= hi) or best > p["max_run"])


@check("performance.melody_intact")
def melody_intact(ctx, step, p):
    mel = ctx.layer("melody").get("patterns") or {}
    if not mel:
        return skip("no melody layer")
    L = ctx.layers
    base = {ly: d for ly, d in L.items() if ly != "performance"}
    from .ctx import Ctx
    c0 = Ctx(ctx.sdir, layers=dict(base, performance={}), genre=ctx.genre, wf=ctx.wf)
    para = set(ctx.marks("performance").get("paraphrase") or [])
    solo = set(ctx.marks("performance").get("solo") or [])
    lt = ctx.lead_tracks()
    a = [(n["sec"], n["midi"]) for n in c0.notes("written", lt) if n["midi"] is not None and n["sec"] not in para]
    def snapped_sec(n):
        """A performed note's section by its onset snapped to the nearest 16th: a downbeat note shifted a little
        early (an anticipation) stays in its own section."""
        s = ctx.section_of16(round(n["pos16"]))
        return s["name"] if s else n["sec"]
    perf = [dict(n, sec=snapped_sec(n)) for n in ctx.notes("written", lt)]
    b = [(n["sec"], n["midi"]) for n in perf if n["midi"] is not None and n["sec"] not in para]
    solo_secs = {n["sec"] for n in perf} - {s for s, _ in a}
    b = [x for x in b if x[0] not in solo_secs]
    if not a:
        return skip("no composed lead sections")
    # per section: the melody's pitches as a subsequence of the performed line (a true LCS), so added notes (an
    # octave double, a written grace, a scoop) cost nothing and cannot shift the alignment into the next repeat
    by_a, by_b = {}, {}
    for sec, m in a:
        by_a.setdefault(sec, []).append(m)
    for sec, m in b:
        by_b.setdefault(sec, []).append(m)
    kept, per = 0, {}
    for sec, ma in by_a.items():
        k = _lcs_len(ma, by_b.get(sec, []))
        kept += k
        per[sec] = k / len(ma)
    sh = kept / len(a)
    thr = p["given_share"] if _given(ctx) else p["share"]
    _ = solo
    items = [f"{sec}: {v:.0%} of the melody's notes kept in order" for sec, v in per.items() if v < 1]
    return R(rnd(sh), thr, fail=sh < thr, items=items[:12] or None,
             note=f"paraphrase sections exempt: {sorted(para)}" if para else None)


def _lcs_len(x, y):
    """Length of the longest common subsequence of two pitch lists."""
    if not x or not y:
        return 0
    prev = [0] * (len(y) + 1)
    for xi in x:
        cur = [0]
        for j, yj in enumerate(y):
            cur.append(prev[j] + 1 if xi == yj else max(prev[j + 1], cur[j]))
        prev = cur
    return prev[-1]


@check("performance.vocal_ready")
def vocal_ready(ctx, step, p):
    from v2 import library as LIB
    try:
        lm = LIB.lead_mode(ctx.layer("brief").get("lead_mode") or "instrument")
    except KeyError:
        return skip("unknown lead mode")
    if lm != "vocal_ready":
        return na("not vocal_ready")
    bad = []
    lt = ctx.lead_tracks()
    if not lt:
        bad.append("no guide melody (a lead-role track) exists")
    for t in lt:
        if not (ctx.P or {}).get("tracks", {}).get(t, {}).get("mute"):
            bad.append(f"{t} sounds in the mix")
    return R(len(bad), 0, fail=bool(bad), items=bad)


# ====================================================================== detail
@check("detail.in_key")
def detail_in_key(ctx, step, p):
    pats = ctx.layer("detail").get("patterns") or {}
    tr = set()
    for pat in pats.values():
        tr |= {t for t in _pat_tracks(pat) if t in ctx.tracks and not ctx.is_drum(t)}
    if not tr:
        return na("no tuned detail events")
    tl = ctx.chord_timeline()
    mode = ctx.declared_mode()
    clash = set(map(str, ctx.marks("detail").get("clash") or []))
    bad, tot = [], 0
    for n in ctx.notes("written", tr):
        if n["midi"] is None:
            continue
        tot += 1
        c = ctx.chord_at(tl, n["pos16"]) if tl else None
        ok = (c and n["midi"] % 12 in (_allowed_pcs(c) or set())) or (mode and n["midi"] % 12 in mode[2])
        if not ok and f"{n['track']}:{n['bar'] + 1}" not in clash:
            bad.append(f"{n['track']} bar {n['bar'] + 1}: {n['midi']}")
    return R(len(bad), 0, fail=bool(bad), items=bad[:12], value_n=tot)


# ====================================================================== mix (declarations)
def _returns(ctx):
    return ((ctx.P or {}).get("mix") or {}).get("returns") or {}


@check("mix.returns_filtered")
def returns_filtered(ctx, step, p):
    rs = _returns(ctx)
    if not rs:
        return na("no named returns")
    bad = []
    for n, r in rs.items():
        if (r.get("hpf") or 0) < p["hpf_min"]:
            bad.append(f"{n}: hpf {r.get('hpf')}")
        if p.get("lpf") and not r.get("lpf"):
            bad.append(f"{n}: no lpf")
    return R(len(bad), {"hpf_min": p["hpf_min"], "lpf": p.get("lpf")}, fail=bool(bad), items=bad)


def _eq_bands(ctx, t, tr):
    """(label, gain dB) of a track's EQ moves: fx `eq` bands, an `eq` dict of overrides, and "auto" (the role
    preset of mixbus.role_eq)."""
    out = []
    for fx in tr.get("fx") or []:
        if isinstance(fx, dict) and fx.get("type") == "eq" and isinstance(fx.get("gain_db"), (int, float)):
            out.append((f"{fx.get('hz')} Hz", fx["gain_db"]))
    spec = tr.get("eq")
    if spec and spec != "none":
        try:
            import mixbus
            for fx in mixbus.role_eq(ctx.engine_genre, tr.get("role") or ctx.role(t), spec):
                if fx.get("type") == "eq":
                    out.append((f"{fx.get('hz')} Hz (role preset)", fx["gain_db"]))
        except Exception:
            pass
    return out


def _eq_filters(ctx, t, tr):
    """[(type, Hz, gain dB, q)] of a track's static EQ: its fx `eq`, `lowshelf` and `highshelf`, and the role preset's
    bands, with the defaults of studio.apply_fx."""
    fxs = [fx for fx in tr.get("fx") or [] if isinstance(fx, dict)]
    spec = tr.get("eq")
    if spec and spec != "none":
        try:
            import mixbus
            fxs += mixbus.role_eq(ctx.engine_genre, tr.get("role") or ctx.role(t), spec)
        except Exception:
            pass
    d = {"eq": (None, 1.0), "lowshelf": (200, 0.7071), "highshelf": (6000, 0.7071)}
    return [(fx["type"], fx.get("hz", d[fx["type"]][0]), fx["gain_db"],
             fx.get("q", 1.0) if fx["type"] == "eq" else d[fx["type"]][1])
            for fx in fxs if fx.get("type") in d and isinstance(fx.get("gain_db"), (int, float))
            and isinstance(fx.get("hz", d[fx["type"]][0]), (int, float))]


def eq_curve(filters, f, sr=44100):
    """The summed response (dB) at frequencies f of (type, Hz, gain dB, q) filters: the peak and shelf biquads of the
    Audio EQ Cookbook, which the render's pedalboard filters are."""
    z = np.exp(-2j * np.pi * np.asarray(f, float) / sr)
    tot = np.zeros(len(z))
    for typ, hz, g, q in filters:
        A, w = 10 ** (g / 40), 2 * np.pi * min(hz, sr * 0.49) / sr
        c, al = math.cos(w), math.sin(w) / (2 * q)
        if typ == "eq":
            b, a = (1 + al * A, -2 * c, 1 - al * A), (1 + al / A, -2 * c, 1 - al / A)
        else:
            s, r = (1 if typ == "lowshelf" else -1), 2 * math.sqrt(A) * al
            b = (A * (A + 1 - s * (A - 1) * c + r), s * 2 * A * (A - 1 - s * (A + 1) * c), A * (A + 1 - s * (A - 1) * c - r))
            a = (A + 1 + s * (A - 1) * c + r, -s * 2 * (A - 1 + s * (A + 1) * c), A + 1 + s * (A - 1) * c - r)
        tot += 20 * np.log10(np.abs((b[0] + b[1] * z + b[2] * z ** 2) / (a[0] + a[1] * z + a[2] * z ** 2)))
    return tot


@check("mix.eq_extreme")
def eq_extreme(ctx, step, p):
    """The largest static EQ move of any track: each band alone, and the peak of its bands and shelves together (039:
    +5.5 dB at 43 Hz, +4.3 at 40 and a +3 dB shelf are one move of +12). Filters (hpf, lpf) are not counted."""
    bad, worst = [], 0.0
    for t, tr in ctx.tracks.items():
        fl = _eq_filters(ctx, t, tr)
        if fl:
            f = np.unique(np.concatenate([np.geomspace(20, 20000, 400), [min(max(x[1], 20), 20000) for x in fl]]))
            y = eq_curve(fl, f)
            i = int(np.argmax(np.abs(y)))
            worst = max(worst, abs(float(y[i])))
            if abs(y[i]) > p["max_db"] + 0.05 and abs(y[i]) > max((abs(g) for typ, _, g, _ in fl if typ == "eq"),
                                                                 default=0) + 0.05:
                bad.append(f"{t} all bands together: {y[i]:+.1f} dB at {f[i]:.0f} Hz (" +
                           ", ".join(f"{typ} {hz:g} Hz {g:+g}" for typ, hz, g, _ in fl) + ")")
        for k, g in _eq_bands(ctx, t, tr):
            worst = max(worst, abs(g))
            if abs(g) > p["max_db"]:
                bad.append(f"{t} {k}: {g:+} dB")
    return R(rnd(worst, 1), p["max_db"], fail=bool(bad), items=bad)


# ====================================================================== master (declarations)
@check("master.settings_from_genre")
def settings_from_genre(ctx, step, p):
    M = ctx.layer("master")
    rel = M.get("release") or {}
    ov = ctx.marks("master").get("overrides") or {}
    if not ctx.engine_genre or not ctx.genre_cfg:
        return R(1, 0, fail=True, items=["no engine genre (master.release.genre or the genre's checks.json engine_genre)"])
    g, want, err = release_settings(ctx, strict=True)
    if err:
        return R(1, 0, fail=True, items=[err])
    bad = []
    for k in ("lufs", "tp", "eq", "translate", "target", "dynamics"):
        v = rel.get(k, (M.get("master") or {}).get(k))
        if v is not None and want.get(k) is not None and v != want[k] and not ov.get(k):
            bad.append(f"{k} {v} (genre {want[k]}) with no override reason")
    return R(len(bad), 0, fail=bool(bad), items=bad, note=f"settings of {g}" + (f", strand {rel['strand']}" if
             rel.get("strand") else ""))


def release_choice(ctx):
    """(genre, strand, release) of the master this track takes: master.release, or before the master step
    mix.marks.release, what the mix is made for ({"strand": null, "lufs": -16}: 036-038, a small Christmas group on the
    default row, not xmas's big-band one). `strand` written as null is a choice, not a gap: the genre's own row.
    Without a `strand` there: brief.strand where it names one of the genre's."""
    import master as MA
    rel = ctx.layer("master").get("release") or ctx.marks("mix").get("release") or {}
    g = rel.get("genre") or ctx.engine_genre
    if not g:
        return None, None, rel
    if "strand" in rel:
        return g, rel["strand"], rel
    return g, (ctx.strand if ctx.strand in MA.strands(g) else None), rel


def release_settings(ctx, strict=False):
    """(genre, settings, error) of the master this track takes (engine/master.py resolve_settings, which follows a
    strand that points to another genre or its strand), as release_choice picks its genre and strand. strict: a release strand the genre lacks is an error; otherwise
    the genre's own master stands in."""
    import master as MA
    g, st, _rel = release_choice(ctx)
    if not g:
        return None, {}, "no engine genre"
    try:
        g2, s = MA.resolve_settings(g, strand=st)
    except SystemExit as e:
        if strict or st is None:
            return g, {}, str(e)
        g2, s = MA.resolve_settings(g)
    return g2, s, None


# ====================================================================== merges
@check("song.section_contrast")
def section_contrast(ctx, step, p):
    lines = ctx.lead_lines()
    if len(lines) < 2:
        return skip("fewer than two sections of melody")
    fm = ctx.marks("form").get("sections") or {}
    peak = max(lines, key=lambda ln: ((fm.get(ln["name"]) or {}).get("energy") or 0, np.mean([n["midi"] for n in ln["notes"]])))
    rest = [ln for ln in lines if ln is not peak]
    pm = np.mean([n["midi"] for n in peak["notes"]])
    om = np.mean([n["midi"] for ln in rest for n in ln["notes"]])
    pl = np.mean([n["dur16"] for n in peak["notes"]])
    ol = np.mean([n["dur16"] for ln in rest for n in ln["notes"]])
    up = pm - om
    lr = abs(pl - ol) / max(ol, 1e-6)
    return R({"pitch_up": rnd(up, 2), "length_ratio": rnd(lr, 2), "peak": peak["name"]}, {"semitones": p["semitones"],
             "length_ratio": p["length_ratio"]}, fail=up < p["semitones"] and lr < p["length_ratio"])


@check("loop.internal_motion")
def internal_motion(ctx, step, p):
    pats = {}
    for ly in ("groove", "melody", "harmony", "palette"):
        pats.update(ctx.layer(ly).get("patterns") or {})
    if not pats:
        return skip("no loop patterns")
    differs = False
    m = metre_of(ctx)
    for pn, pat in pats.items():
        if pat.get("bars", 1) * 16 / m["bar16"] < 2 - 1e-6:
            continue
        ns = ctx.pattern_notes(pn)
        bars = {}
        for n in ns:
            b, pos = metre_pos(n["pos16"], m)
            bars.setdefault(b, []).append((n["track"], round(pos, 2), n["midi"]))
        if len({tuple(sorted(v)) for v in bars.values()}) > 1:
            differs = True
    moving = any(ctx.marks(ly).get("moving") for ly in ("groove", "palette", "melody", "harmony")) or \
        any("auto" in (a or {}) for a in (ctx.layer("detail").get("sections") or {}).values())
    bad = ([] if differs else ["every bar of the loop is the same"]) + ([] if moving else
                                                                        ["no declared moving parameter (marks.moving)"])
    return R({"bar_differs": differs, "moving": bool(moving)}, True, fail=bool(bad), items=bad)
