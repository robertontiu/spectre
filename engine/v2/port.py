"""Porting a v1 track into v2 (docs/V2.md 7.6): a new v2 session made from a v1 project, in one of two modes.

  essence      only the song's essence is kept: its theme and feeling, and what makes it recognisable (the hook
               motif, the harmonic colour, the tempo feel, the form idea) as REFERENCE, never as locked notes. The
               session starts at Brief with nothing locked but the port block's source and mode; port/essence.md
               (and port/essence.json) holds the v1 brief text, key, tempo, a form outline, the hook motif and the
               chord loop as reference notation, and where to listen to the v1 track. The agents rewrite the song.
  composition  the full composition is kept: the v1 project is split into layers (layers.split, with the genre's
               bass home, skipped steps and tempo layer, and the lead tracks split_leads finds by role, name or
               instrument, so a roleless `vox` lands in melody), and harmony, melody, groove, form and parts stay as
               written; every kept v1 lead line is declared given (brief.given: one entry per pattern and lead track,
               its notes as v1 wrote them, locked at /given in the port block), so melody.given_intact guards it and
               the composed-line checks (melody.phrase_rests, melody.climax) leave it out (030 G2: v1's lines were
               judged as newly composed, failing checks no unit may fix);
               every unit that holds none of the sound steps (palette, performance, detail, mix, holistic, master)
               is marked passed by the port, and its layers are locked whole in the port's ledger block. `next` then
               starts at the first sound unit (Palette, or a merge holding it) and runs everything downstream.

Both modes change every instrument: palette keeps only the track names and their roles as a hint (no inst, layers,
preset or other sound key from v1), and performance, detail, mix and master start empty: the v1 mix, levels, sends,
FX and master settings are neither carried over nor used as targets (V2 7.6; palette.general.R20, mix.general.R31).

  port(src, dest, mode, genre, reason=None, root=None, lead_mode="instrument", creative_model=None, rerun=None)
      src   a v1 project.json, or a v1 session folder (sessions/NNN-name, restored with
            `tools/upload_track.py --fetch NNN` when it is not in the workspace): project.json, and PROMPT.md if any.
            The source is only read: its folder is never modified, moved or renamed, and the port never writes to
            the bucket (the source track's objects stay as they are).
      dest  the NEW track's session: a bare name ("anyway") takes the next free track number (taken_numbers: the
            session folders and the site's published ids); an NNN-name must use a free number other than the
            source's; a path whose last part is either. Refused when it is the source session or inside it.
      rerun composition mode only: units the port would pass that keep their v1 layers as the starting point but
            are not passed or locked, so their step runs on them (e.g. parts and form for an upgraded arrangement)
      Writes the session (session.init), brief.port, the port/ folder, original_prompt.md, the ledger's port block,
      a scorecard `port` entry and v2.json `port`; in composition mode the kept layers and the port's steps_run
      entries ({"port": true, "result": "pass"}), which count as passes but not as runs against the hard cap.
  taken_numbers(root), next_free(root)   the track numbers in use, the next free one ("NNN")
  ported_units(st)   the units the port marked passed (composition mode): only those whose non-audio checks pass on
                     the kept layers
  fill_units(st)     {unit: failed checks}: units whose layers were kept and locked but whose checks failed at the
                     port (030: Brief and Song were marked passed with fields and sketches missing). They are not
                     passed: each runs first in workflow order to fill in what its checks ask, with the port locks on
                     its own layers allowed on that run (fill_allow) and taken again at step-end at the new value
  port_checks(st, u) the checks of u that passed on the ported layers; changed_layers(sdir, st) the layers that differ
                     from what the port wrote. A kept unit's check that passed at the port and fails later is blamed
                     on the unit that changed the layers since (queue.port_regressions), not on the kept unit
  port_frozen(st, fill=False)  ported units not run since the port: a failing check of theirs becomes an open item,
                     never a queued run; they change only through a request that names the port lock (--lock), or a
                     ruling
  recheck_kept(sdir, st, wf, skip)  at a reopening (remix.reopen): the kept units' error checks run again on the
                     layers as they are; a failing unit becomes a fill-in unit, as at a new port (030 was ported before
                     the port ran them: Brief and Song stayed passed with their error checks failing)
  given_entries(sdir, wf, genre, v1_project, source)   (brief.given entries, changed lines): each v1 lead line that
                     the session's layers still hold note for note, found under the v1 pattern name or its split name
                     in any pattern layer (`p.melody`, or `p` in parts for a session split before the leads went to
                     melody, as 030); a line changed since is listed and stays composed
  declare_given(sdir, st, wf=None)   for a composition port made before the port declared the given (no v2.json
                     `port.given`): writes brief.given, a port ledger block (unit "port:given") locking /given, and
                     `port.given` {lines, changed, at, ledger_block} in st (the caller saves it). `tools/v2.py
                     port-given S`, or remix.reopen by itself
  is_port_lock(L, lock_id)   the lock was taken by the port's ledger block
"""
import copy
import datetime
import json
import os
import re

from . import REPO
from . import layers as LY
from . import ledger as LG
from . import scorecard as SC
from . import workflow as W

MODES = ("essence", "composition")
SOUND_STEPS = {"palette", "performance", "detail", "mix", "holistic", "master"}
KEPT = ("harmony", "melody", "groove", "form", "parts")   # the composition layers composition mode keeps
DROPPED = ("performance", "detail", "mix", "master")      # started empty in both modes
BRIEF_KEEP = ("title", "about", "seed", "seeds")          # brief keys composition mode keeps from the split
TRACKS_JSON = os.path.join(REPO, "site", "data", "tracks.json")
LEAD_NAMES = ("vox", "vocal", "voice", "lead", "melody", "tune")


class PortError(ValueError):
    pass


def _now():
    return datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


# ---------------------------------------------------------------- the source

def source(src):
    """{"project": dict, "path", "session" (NNN-name or None), "id" (NNN or None), "prompt" (PROMPT.md text or None),
    "track" (its site/data/tracks.json entry or None)}."""
    if os.path.isdir(src):
        pj = os.path.join(src, "project.json")
        sdir = src
    else:
        pj, sdir = src, os.path.dirname(os.path.abspath(src))
    if not os.path.isfile(pj):
        raise PortError(f"no v1 project at {pj} (restore the session first: tools/upload_track.py --fetch NNN)")
    with open(pj) as f:
        try:
            P = json.load(f)
        except json.JSONDecodeError as e:
            raise PortError(f"{pj}: not JSON ({e})")
    if not isinstance(P, dict) or not isinstance(P.get("tracks"), dict) or not isinstance(P.get("patterns"), dict):
        raise PortError(f"{pj}: not a v1 project (tracks and patterns)")
    if os.path.exists(os.path.join(sdir, "v2.json")):
        raise PortError(f"{sdir} is a v2 session: a v2 track is remixed with tools/v2.py reopen, not ported")
    name = os.path.basename(os.path.normpath(sdir))
    m = re.match(r"^(\d{3})-", name)
    out = {"project": P, "path": pj, "session": name if m else None, "id": m.group(1) if m else None,
           "prompt": None, "track": None}
    pr = os.path.join(sdir, "PROMPT.md")
    if os.path.isfile(pr):
        with open(pr) as f:
            out["prompt"] = f.read()
    if out["id"] and os.path.isfile(TRACKS_JSON):
        try:
            with open(TRACKS_JSON) as f:
                tj = json.load(f)
            rows = tj if isinstance(tj, list) else tj.get("tracks", [])
            out["track"] = next((t for t in rows if isinstance(t, dict) and str(t.get("id")) == out["id"]), None)
        except (OSError, ValueError):
            pass
    return out


def _name(srcb):
    return srcb.get("id") or srcb.get("session") or srcb.get("project")


def _source_block(S):
    t = S["track"] or {}
    b = {"session": S["session"], "id": S["id"], "title": t.get("title") or S["project"].get("title"),
         "project": os.path.relpath(S["path"], REPO) if os.path.abspath(S["path"]).startswith(REPO + os.sep)
         else os.path.basename(S["path"])}
    if t.get("uuid"):
        b["uuid"] = t["uuid"]
    return b


# ---------------------------------------------------------------- reading the v1 song

def _weights(P):
    """{pattern: bars it sounds in the arrangement} (each section's bars, once per section that plays it)."""
    w = {}
    for sec in P.get("arrangement") or []:
        if not isinstance(sec, dict):
            continue
        for p in sec.get("play") or []:
            w[p] = w.get(p, 0) + (sec.get("bars") or 0)
    return w


def _lead_tracks(P):
    out = []
    for t, tr in (P.get("tracks") or {}).items():
        tr = tr if isinstance(tr, dict) else {}
        typ = ((tr.get("inst") or {}).get("type") or "") if isinstance(tr.get("inst"), dict) else ""
        if tr.get("role") in LY.LEAD_ROLES or "vox" in tr or typ in ("vox", "voice") or \
                any(n in t.lower() for n in LEAD_NAMES):
            out.append(t)
    return out


def split_leads(P):
    """The tracks whose lines are the melody: a lead or vocal role, or (no role) a lead name or a voice instrument
    (_lead_tracks), never a bass or a drum. The split sends their lines to the melody layer and the port's palette
    hint gives them the lead role (030: the vox and lead tracks of 008 had no role and stayed in parts)."""
    import instruments as I
    out = []
    for t in _lead_tracks(P):
        tr = P["tracks"][t] if isinstance(P["tracks"][t], dict) else {}
        typ = LY._inst_type(tr)
        if tr.get("role") in LY.LEAD_ROLES or (tr.get("role") is None and typ not in LY.BASS_TYPES and
                                                typ not in I.DRUMS):
            out.append(t)
    return out


def hook(P):
    """The hook motif as reference: the lead line of the pattern that sounds longest, or None."""
    w = _weights(P)
    best = None
    for t in _lead_tracks(P):
        for p, pat in (P.get("patterns") or {}).items():
            if isinstance(pat, dict) and t in pat and not (isinstance(pat[t], dict) and "chords" in pat[t]):
                cand = (w.get(p, 0), any(x in p.lower() for x in ("chorus", "hook", "refrain")), p, t)
                if best is None or cand[:2] > best[:2]:
                    best = cand
    if not best:
        return None
    _, _, p, t = best
    return {"track": t, "pattern": p, "bars": P["patterns"][p].get("bars"), "notation": P["patterns"][p][t],
            "sounds_bars": best[0]}


def chord_loop(P):
    """The chord loop as reference: the chord chart that sounds longest, or None."""
    w = _weights(P)
    best = None
    for p, pat in (P.get("patterns") or {}).items():
        if not isinstance(pat, dict):
            continue
        for t, part in pat.items():
            if isinstance(part, dict) and isinstance(part.get("chords"), str):
                cand = (w.get(p, 0), p, part["chords"])
                if best is None or cand[0] > best[0]:
                    best = cand
                break
    if not best:
        return None
    return {"pattern": best[1], "chords": best[2], "sounds_bars": best[0]}


def form_outline(P):
    return [{"name": s.get("name"), "bars": s.get("bars"), "play": list(s.get("play") or [])}
            for s in P.get("arrangement") or [] if isinstance(s, dict)]


def essence(S):
    """The reference dict essence mode writes (port/essence.json)."""
    P, t = S["project"], S["track"] or {}
    secs = form_outline(P)
    bars = sum(s["bars"] or 0 for s in secs)
    bpm = P.get("bpm")
    e = {"source": _source_block(S), "title": t.get("title") or P.get("title"), "about": P.get("about"),
         "feeling": t.get("feeling"), "style": t.get("style"), "genre_v1": t.get("genre"),
         "key": P.get("key"), "bpm": bpm, "swing": P.get("swing"),
         "length": (f"{bars} bars, about {int(bars * 4 * 60 / bpm // 60)}:{int(bars * 4 * 60 / bpm % 60):02d} in 4/4"
                    if bpm and bars else None),
         "form": secs, "hook": hook(P), "chords": chord_loop(P),
         "listen": None}
    if t.get("file"):
        e["listen"] = {"published": t["file"], "restore": f"python3 tools/upload_track.py --fetch {S['id']}"}
    elif S["id"]:
        e["listen"] = {"restore": f"python3 tools/upload_track.py --fetch {S['id']}"}
    return e


def essence_md(e, prompt_file=None):
    L = [f"# Essence of v1 track {e['source'].get('id') or '?'}: {e.get('title') or '(untitled)'}", "",
         "Reference for an essence port (docs/V2.md 7.6). Keep the theme, the feeling and what makes the song "
         "recognisable; change anything else. Everything below is reference, not notes to copy: the new song should "
         "be recognisable as this one, and new.", ""]
    for k, lab in (("feeling", "Feeling (site)"), ("style", "Style (site)"), ("genre_v1", "v1 genre"),
                   ("about", "v1 brief text")):
        if e.get(k):
            L.append(f"- **{lab}:** {e[k]}")
    if prompt_file:
        L.append(f"- **v1 prompt:** `{prompt_file}` (the v1 producer's brief, whole)")
    L.append(f"- **Key:** {e.get('key') or 'not set in the v1 project (read it from the chords)'}; "
             f"**tempo:** {e.get('bpm') or '?'} bpm; **swing:** {e.get('swing') if e.get('swing') is not None else '-'}")
    if e.get("length"):
        L.append(f"- **Length:** {e['length']}")
    L += ["", "## Form outline", ""]
    L += [f"- {s['name']}: {s['bars']} bars ({', '.join(s['play']) or 'silence'})" for s in e["form"]] or ["- none"]
    L += ["", "## Hook motif (v1 notation: step:pitch:length in sixteenths)", ""]
    h = e.get("hook")
    if h:
        L += [f"Track `{h['track']}`, pattern `{h['pattern']}` ({h.get('bars')} bars; sounds {h['sounds_bars']} bars "
              "of the arrangement):", "", "```", json.dumps(h["notation"], ensure_ascii=False), "```"]
    else:
        L.append("No lead line found in the v1 project: the identity is in the chords, the groove and the form.")
    L += ["", "## Chord loop", ""]
    c = e.get("chords")
    L += [f"Pattern `{c['pattern']}` (sounds {c['sounds_bars']} bars): `{c['chords']}`"] if c else ["No chord chart."]
    L += ["", "## Listen", ""]
    li = e.get("listen") or {}
    if li.get("published"):
        L.append(f"The published v1 render: `{li['published']}` (the site's audio).")
    if li.get("restore"):
        L.append(f"The v1 session with its renders: `{li['restore']}` (only when the orchestrator says so; the "
                 "bucket settings come from the environment).")
    if not li:
        L.append("No published render known.")
    return "\n".join(L) + "\n"


# ---------------------------------------------------------------- composition mode

def _ported(wf):
    return [u["id"] for u in W.units(wf) if u["layers"] != "all" and not set(u["steps"]) & SOUND_STEPS]


def composition_layers(P, wf, genre, lead_mode):
    """(layers, notes, dropped): the v1 project split for the genre, sound content dropped."""
    leads = split_leads(P)
    try:
        layers, notes = LY.split(dict(P, seeds="per-track"), bass=wf["bass"] or "parts", skip=wf["skip"],
                                 tempo_layer=W.tempo_layer(wf),  # the port is per-track (below): no shared-seed notices
                                 lead=leads)
    except LY.SplitError as e:
        raise PortError(f"the v1 project does not split: {e}")
    dropped = []
    tl = W.tempo_layer(wf)
    src_brief = layers.get("brief", {})
    br = {k: copy.deepcopy(src_brief[k]) for k in BRIEF_KEEP if k in src_brief}
    br.update(genre=genre, lead_mode=lead_mode)
    br["seeds"] = "per-track"  # every sound step runs again on a port, so the v1 random streams are not kept
    from .session import ENGINE_VERSION  # session imports port: read it here
    br["engine"] = ENGINE_VERSION  # a port is a new session: every sound step runs again, on the current engine
    if P.get("seeds", "shared") != "per-track":
        dropped.append("brief.seeds (shared): per-track, each track its own random streams")
    tempo = layers.get(tl, {})
    if "bpm" in tempo:
        br["tempo_proposed"] = tempo["bpm"]
    if "key" in tempo:
        br["key_proposed"] = tempo["key"]
    dropped += [f"brief.{k}" for k in src_brief if k not in br and not k.startswith("_")]
    layers["brief"] = br
    pal = {}
    for t, tr in (layers.get("palette", {}).get("tracks") or {}).items():
        typ = LY._inst_type(tr)
        role = tr.get("role") or ("bass" if typ in LY.BASS_TYPES else "lead" if t in leads else None)
        pal[t] = {"role": role} if role else {}
    layers["palette"] = {"_port": "track names (and roles) kept from the v1 track as a hint; no instrument is: cast "
                                  "every track fresh from the bank or the genre pool (palette.general.R1, R20)",
                         "tracks": pal}
    dropped.append("palette: every instrument definition (inst, layers, preset and the other sound keys)")
    for ly in DROPPED:
        if layers.get(ly):
            dropped.append(f"{ly}: all of it ({', '.join(k for k in layers[ly] if not k.startswith('_'))})")
        layers.pop(ly, None)
    # a pattern only a dropped layer defined (fx risers, articulation copies) is no longer played
    defined = {p for ly in LY.PATTERN_LAYERS for p in (layers.get(ly, {}).get("patterns") or {})}
    gone = set()
    for sec in layers.get("form", {}).get("arrangement") or []:
        if isinstance(sec, dict) and sec.get("play"):
            keep = [p for p in sec["play"] if p in defined]
            gone |= set(sec["play"]) - set(keep)
            sec["play"] = keep
    if gone:
        dropped.append(f"form: plays of the dropped sound patterns {', '.join(sorted(gone))}")
    for ly in list(layers):
        if not layers[ly] and ly not in ("brief", "palette"):
            del layers[ly]
    return layers, notes, dropped


# ---------------------------------------------------------------- port

def taken_numbers(root=None):
    """Track numbers in use: session folders under `root` (default sessions/) and the site's published ids."""
    from . import session as SS
    nums = set()
    base = root or SS.SESSIONS
    if os.path.isdir(base):
        nums |= {int(m.group(1)) for n in os.listdir(base) for m in [re.match(r"^(\d{3})-", n)] if m}
    if os.path.isfile(TRACKS_JSON):
        try:
            with open(TRACKS_JSON) as f:
                tj = json.load(f)
            rows = tj if isinstance(tj, list) else tj.get("tracks", [])
            nums |= {int(t["id"]) for t in rows if isinstance(t, dict) and str(t.get("id", "")).isdigit()}
        except (OSError, ValueError):
            pass
    return nums


def next_free(root=None):
    return f"{max(taken_numbers(root) or {0}) + 1:03d}"


def _dest(dest, root, S):
    """(name, root) of the NEW session: a bare slug ("anyway") gets the next free track number; an NNN-name must use a
    free number. The new folder is never the source session or inside it (the source stays untouched)."""
    d = os.path.normpath(dest)
    if os.sep in d:
        name, root = os.path.basename(d), os.path.dirname(os.path.abspath(d))
    else:
        name = d
    if not re.match(r"^\d{3}-", name):
        name = f"{next_free(root)}-{name}"
    from . import session as SS
    target = os.path.realpath(os.path.join(root or SS.SESSIONS, name))
    src_dir = os.path.realpath(os.path.dirname(os.path.abspath(S["path"])))
    if target == src_dir or target.startswith(src_dir + os.sep):
        raise PortError(f"the new session {target} is the source session or inside it: a port writes a NEW track "
                        "folder and never touches the source")
    if os.path.exists(target):
        raise PortError(f"{target} already exists: a port writes a new track folder (try a bare name such as "
                        f"'{name[4:]}' for the next free number, {next_free(root)})")
    num = int(name[:3])
    if S["id"] and num == int(S["id"]):
        raise PortError(f"{name} reuses the source track's number {S['id']}: the port is a new track "
                        f"(next free: {next_free(root)})")
    if num in taken_numbers(root):
        raise PortError(f"track number {name[:3]} is taken (a session folder or a published track): the next free "
                        f"is {next_free(root)}")
    return name, root


def digests(layers):
    """{layer: sha1 of its JSON}: what the port wrote, so a later change of a layer can be told from the kept one."""
    import hashlib
    return {ly: hashlib.sha1(json.dumps(d, sort_keys=True, ensure_ascii=False).encode()).hexdigest()
            for ly, d in layers.items()}


def _unit_checks(sdir, wf, units):
    """{unit: {"failed": [...], "passed": [...]}}: each unit's checks on the ported layers (checkrun.unit_checks)."""
    from . import checkrun as CR
    out = {}
    for u in units:
        res = CR.unit_checks(sdir, u, wf, audio=False)   # no render yet: the audio checks run after Palette
        out[u] = {"failed": list(res["failed"]), "registry": res["registry"],
                  "passed": sorted({r["id"] for r in res["results"] if r["result"] == "pass"} - set(res["failed"]))}
    return out


def port(src, dest, mode, genre, reason=None, root=None, lead_mode="instrument", creative_model=None, rerun=None):
    from . import queue as QU
    from . import session as SS
    if mode not in MODES:
        raise PortError(f"mode must be one of {MODES}")
    S = source(src)
    wf = W.load(genre)
    name, root = _dest(dest, root, S)
    reason = " ".join((reason or "the owner asked for this v1 track to be redone in v2").split())
    srcb = _source_block(S)
    title = srcb.get("title")
    layers, notes, dropped, ported = None, [], [], []
    if mode == "composition":
        layers, notes, dropped = composition_layers(S["project"], wf, genre, LY.LIB.lead_mode(lead_mode))
        errs, _ = LY.validate(layers, tempo_layer=W.tempo_layer(wf), bass=wf["bass"])
        if errs:
            raise PortError("the ported layers do not validate:\n  " + "\n  ".join(errs))
        ported = _ported(wf)
        try:
            rerun = [QU._unit(wf, u) for u in (rerun or [])]
        except QU.QueueError as e:
            raise PortError(str(e))
        bad = [u for u in rerun if u not in ported]
        if bad:
            raise PortError(f"--rerun takes units the port would pass ({', '.join(ported)}), not {', '.join(bad)}")
        ported = [u for u in ported if u not in rerun]
    elif rerun:
        raise PortError("--rerun is for composition mode (an essence port runs every unit anyway)")
    sdir = SS.init(name, genre, lead_mode=lead_mode, creative_model=creative_model, root=root, title=title)
    P = SS.paths(sdir)
    pdir = os.path.join(sdir, "port")
    os.makedirs(pdir)
    rel = (lambda p: os.path.relpath(p, REPO)) if os.path.abspath(sdir).startswith(REPO + os.sep) else (lambda p: p)
    prompt_file = None
    if S["prompt"]:
        prompt_file = rel(os.path.join(pdir, "v1-prompt.md"))
        with open(os.path.join(pdir, "v1-prompt.md"), "w") as f:
            f.write(S["prompt"])
    with open(os.path.join(pdir, "v1-project.json"), "w") as f:
        json.dump(S["project"], f, indent=1, ensure_ascii=False)
        f.write("\n")
    e = essence(S)
    with open(os.path.join(pdir, "essence.json"), "w") as f:
        json.dump(e, f, indent=1, ensure_ascii=False)
        f.write("\n")
    with open(os.path.join(pdir, "essence.md"), "w") as f:
        f.write(essence_md(e, prompt_file))
    blk = {"source": srcb, "mode": mode, "reason": reason, "reference": rel(os.path.join(pdir, "essence.md")),
           "v1_project": rel(os.path.join(pdir, "v1-project.json"))}
    if mode == "essence":
        blk["keeps"] = []
        blk["locked"] = []
    else:
        blk["locked"] = ported
        blk["dropped"] = dropped
        if rerun:
            blk["rerun"] = rerun
    fill, checked, given = {}, {}, []
    if mode == "composition":
        layers["brief"]["port"] = blk
        if title:
            layers["brief"]["title"] = title
        LY.write_layers(P["project"], layers)
        # the kept v1 lead lines are given: melody.given_intact guards them and the composed-line checks leave them
        # out (030: phrase_rests judged v1's verse lines and hook as newly composed, an error no unit may fix)
        given, _ = given_entries(sdir, wf, genre, S["project"], blk["v1_project"])
        if given:
            layers["brief"]["given"] = _with_given(layers["brief"], given)
            LY.write_layers(P["project"], {"brief": layers["brief"]})
        # a unit is passed only when its checks pass on the ported layers; one that fails is a fill-in unit: not
        # passed, its kept material locked by path, its step runs to add what the checks ask (030: Brief and Song
        # were passed with brief.fields, harmony.chart_complete and song.forms_and_sketch failing)
        checked = _unit_checks(sdir, wf, ported)
        fill = {u: c["failed"] for u, c in checked.items() if c["failed"]}
        ported = [u for u in ported if u not in fill]
        blk["locked"] = ported
        if fill:
            blk["fill"] = fill
            layers["brief"]["port"] = blk
            LY.write_layers(P["project"], {"brief": layers["brief"]})
    else:
        br = LY.read_layers(P["project"])["brief"]
        br["port"] = blk
        LY.write_layers(P["project"], {"brief": br})
    # the owner's prompt for every pack
    pr = [f"Port of the v1 track {_name(srcb)} "
          f"({title or 'untitled'}) into v2, genre {genre}, mode {mode}. {reason}"]
    if mode == "essence":
        pr.append("Keep the song's essence: its theme and feeling, and what makes it recognisable (the hook motif, the "
                  "harmonic colour, the tempo feel, the form idea), as reference, never as notes to copy. Change "
                  f"anything else: recognisable, and new. The reference: {blk['reference']}.")
    else:
        pr.append(f"Keep the composition as written (the units {', '.join(ported) or 'none'} are passed and locked by "
                  f"the port{'; ' + ', '.join(fill) + ' keep their material locked and run to fill in what their checks ask' if fill else ''}); redo "
                  "every sound: new instruments from the bank or the genre pool, new performance, detail, mix and "
                  "master. The v1 mix, levels, sends, FX and master are neither carried over nor targets.")
        if rerun:
            pr.append(f"The units {', '.join(rerun)} keep the v1 material as their starting point and run again: an "
                      "upgraded version of it, not a rewrite.")
        pr.append("A later step that needs a locked unit changed asks for it through the queue (tools/v2.py request "
                  "... --lock naming the port lock), as for any lock.")
    if prompt_file:
        pr.append(f"The v1 producer's brief: {prompt_file}.")
    with open(os.path.join(sdir, "original_prompt.md"), "w") as f:
        f.write("\n\n".join(pr) + "\n")
    # the ledger's port block: the port block's source and mode, and (composition) every kept layer, whole
    lay = LY.read_layers(P["project"])
    locks = [{"text": "port source, as ported", "layer": "brief", "path": "/port/source"},
             {"text": "port mode, as ported", "layer": "brief", "path": "/port/mode"}]
    if given:
        locks.append({"text": GIVEN_LOCK, "layer": "brief", "path": "/given"})
    for u in ported + list(fill):
        for ly in W.unit(wf, u)["layers"]:
            if ly in KEPT and lay.get(ly):
                locks.append({"text": f"ported {ly}, as written in v1", "layer": ly, "path": ""})
    dec = [f"port of v1 {_name(srcb)} ({mode}): {reason[:120]}",   # whole in brief.port; the block has a token cap
           f"source: v1 track {srcb.get('id') or '-'} ({srcb.get('session') or srcb.get('project')}), read only: its "
           "folder and its bucket objects stay as they are; this is a new track",
           (f"passed by the port: {', '.join(ported)}" if ported else "nothing locked but the port block; Brief "
            "starts")] + ([f"kept as written, run again from that starting point: {', '.join(rerun)}"] if rerun else []) + \
          ([f"kept and locked but failing their checks, run first to fill in: {', '.join(fill)}"] if fill else [])
    L = LG.load(P["ledger"])
    b = LG.new_block(L, "port", "port", None, None, dec, locks, [], {"version": None,
                     "readout": "no v2 render yet; the v1 render is the reference (port/essence.md)"}, layers=lay)
    LG.append(L, b)
    LG.save(P["ledger"], L)
    st = SS.load_state(sdir)
    now = _now()
    for u in ported:
        uu = W.unit(wf, u)
        st["steps_run"].append({"unit": u, "steps": uu["steps"], "layers": uu["layers"], "model": None, "round": 0,
                                "attempt": 0, "began": now, "ended": now, "reopen": False, "requested_by": "port",
                                "reason": f"ported from v1 ({mode})", "lock": None, "out_of_order": False,
                                "result": "pass", "port": True})
    st["port"] = {"source": srcb, "mode": mode, "reason": reason, "units": ported, "rerun": rerun or [],
                  "fill": fill, "checks": {u: c["passed"] for u, c in checked.items()},
                  **({"given": {"lines": [f"{g['pattern']}.{g['track']}" for g in given], "changed": [],
                                "at": now, "ledger_block": b["n"]}} if mode == "composition" else {}),
                  "digests": digests(lay) if mode == "composition" else {},
                  "ledger_block": b["n"], "at": now, "notes": notes}
    SS.save_state(sdir, st)
    Q = QU.load(sdir)
    Q["synced"] = len(st["steps_run"])
    QU.save(sdir, Q)
    S_ = SC.load(P["scorecard"])
    SC.add(S_, kind="port", unit="port", step="port", role="tool", result=mode, reason=reason,
           items=ported or None, note=f"from v1 {_name(srcb)}")
    SC.save(P["scorecard"], S_)
    return {"session": sdir, "mode": mode, "ported": ported, "rerun": rerun or [], "fill": fill, "dropped": dropped,
            "notes": notes,
            "locks": [lk["id"] for lk in b["locked"]], "reference": blk["reference"]}


# ---------------------------------------------------------------- helpers for the engine

def ported_units(st):
    return list((st.get("port") or {}).get("units") or [])


def fill_units(st):
    """{unit: [checks that failed at the port]}: units the port kept but could not pass (they run to fill in)."""
    return dict((st.get("port") or {}).get("fill") or {})


def fill_allow(sdir, st, unit):
    """The port locks a fill-in unit's first run may change (its own kept layers), retaken at step-end at the new
    value (session._retake_moved_locks); [] for any other unit or once the unit has run."""
    if unit not in fill_units(st) or unit not in port_frozen(st, fill=True):
        return []
    from . import session as SS
    own = set(W.unit(SS.workflow_of(st), unit)["layers"])
    L = LG.load(os.path.join(sdir, "ledger.json"))
    return [lk["id"] for b in L.get("blocks", []) if b.get("step") == "port"
            for lk in b.get("locked") or [] if lk.get("layer") in own and lk.get("path") == ""]


def port_checks(st, unit):
    """The checks of `unit` that passed on the ported layers (empty for a unit the port did not check)."""
    return set(((st.get("port") or {}).get("checks") or {}).get(unit) or [])


def changed_layers(sdir, st):
    """The layers whose content differs from what the port wrote (a layer the port did not write counts as changed
    once it holds anything)."""
    dg = (st.get("port") or {}).get("digests") or {}
    if not dg:
        return []
    now = digests({ly: d for ly, d in LY.read_layers(os.path.join(sdir, "project")).items() if d})
    return sorted(ly for ly in now if now[ly] != dg.get(ly))


def port_frozen(st, fill=False):
    """Ported units that have not run since the port (in any pass); fill=True: the fill-in units too."""
    ran = {r["unit"] for r in st.get("steps_run", []) if not r.get("port")}
    return [u for u in ported_units(st) + (list(fill_units(st)) if fill else []) if u not in ran]


GIVEN_LOCK = "v1 lead lines, given"


def given_entries(sdir, wf, genre, v1_project, source=None):
    """(entries, changed): the v1 lead lines (split_leads) as the split writes them, compared with the session's
    layers note for note (written pitches, ctx.pattern_notes). A line still as v1 wrote it is a given entry
    {"source", "pattern", "track", "notes" (MIDI), "port": true} for brief.given: melody.given_intact guards it and
    the composed-line checks (melody.phrase_rests, melody.climax: music._composed_lines) leave it out. A line a unit
    has changed since is composed now and listed in `changed` ("pattern.track"). Found in whichever layer holds the
    line (030, ported before e8d1fad, has its lead lines in parts)."""
    import io
    import contextlib
    from checks.ctx import Ctx
    with contextlib.redirect_stdout(io.StringIO()):
        lay1, _, _ = composition_layers(v1_project, wf, genre, "instrument")
    leads = split_leads(v1_project)
    c1 = Ctx(None, layers=lay1, genre=genre, wf=wf)
    cn = Ctx(sdir, genre=genre, wf=wf)
    ported = (c1.P or {}).get("patterns") or {}
    have = (cn.P or {}).get("patterns") or {}

    def name_in(pats, p, t):   # the split keeps the v1 name, or adds the layer (verse.melody, verse.parts)
        return next((n for n in [p] + [f"{p}.{ly}" for ly in LY.PATTERN_LAYERS]
                     if t in (pats.get(n) or {})), None)

    out, changed = [], []
    for p, pat in sorted((v1_project.get("patterns") or {}).items()):
        if not isinstance(pat, dict):
            continue
        for t in leads:
            if t not in pat or (isinstance(pat[t], dict) and "chords" in pat[t]):
                continue
            n1, nn = name_in(ported, p, t), name_in(have, p, t)
            want = [n["midi"] for n in c1.pattern_notes(n1, [t]) if n["midi"] is not None] if n1 else []
            if not want:
                continue
            got = [n["midi"] for n in cn.pattern_notes(nn, [t]) if n["midi"] is not None] if nn else None
            if got == want:
                out.append({"source": source or "port/v1-project.json", "pattern": nn, "track": t, "notes": want,
                            "port": True})
            else:
                changed.append(f"{nn or p}.{t}")
    return out, changed


def _with_given(brief, entries):
    """brief.given with the port's entries in place of any earlier port entries (a given the brief had stays)."""
    g = brief.get("given")
    keep = [x for x in (g if isinstance(g, list) else [g] if g else []) if not (isinstance(x, dict) and x.get("port"))]
    return keep + entries


def declare_given(sdir, st, wf=None):
    """Declare the kept v1 lead lines as given (brief.given, given_entries) on a session ported before the port did
    it, lock brief/given in a ledger block of the port (step "port", unit "port:given") and record v2.json
    port.given. Mutates `st` (the caller saves it); writes the brief layer and the ledger, so a caller with more to do
    after it wraps the lot in atomic.kept_on_error (remix.reopen, `tools/v2.py port-given`). Refused on an essence port
    or when the port already declared it. 030 (pass 2): melody.phrase_rests measured v1's verse lines and hook as
    newly composed (7.75-7.81 bars), an error no unit may fix."""
    from . import session as SS
    po = st.get("port") or {}
    if po.get("mode") != "composition":
        raise PortError("only a composition port keeps v1 lines (an essence port keeps none)")
    if "given" in po:
        raise PortError("the port's given lines are already declared (v2.json port.given)")
    wf = wf or SS.workflow_of(st)
    pdir = os.path.join(sdir, "project")
    br = LY.read_layers(pdir).get("brief") or {}
    src = (br.get("port") or {}).get("v1_project") or "port/v1-project.json"
    with open(os.path.join(sdir, "port", "v1-project.json")) as f:
        v1 = json.load(f)
    entries, changed = given_entries(sdir, wf, st["genre"], v1, src)
    po["given"] = {"lines": [f"{e['pattern']}.{e['track']}" for e in entries], "changed": changed, "at": _now()}
    if not entries:
        return po["given"]
    old = digests({"brief": br})["brief"]
    br["given"] = _with_given(br, entries)
    LY.write_layers(pdir, {"brief": br})
    dg = po.get("digests")
    if dg and dg.get("brief") == old:   # the port's own record, not a change by a unit (changed_layers)
        dg["brief"] = digests({"brief": br})["brief"]
    lp = os.path.join(sdir, "ledger.json")
    L = LG.load(lp)
    dec = [f"the v1 lead lines kept as v1 wrote them are given: {', '.join(po['given']['lines'])[:300]}",
           "melody.given_intact guards them; melody.phrase_rests and melody.climax leave them out"]
    if changed:
        dec.append(f"changed since the port, measured as composed: {', '.join(changed)[:300]}")
    b = LG.new_block(L, "port", "port:given", None, None, dec,
                     [{"text": GIVEN_LOCK, "layer": "brief", "path": "/given"}], [],
                     {"version": None, "readout": "no render: the written lines against port/v1-project.json"},
                     layers={"brief": br})
    LG.append(L, b)
    LG.save(lp, L)
    po["given"]["ledger_block"] = b["n"]
    return po["given"]


def recheck_kept(sdir, st, wf, skip=()):
    """Run the error checks of the units the port passed that have not run since (port_frozen; not those in `skip`,
    the units a reopening pass runs anyway) on the layers as they are now; a unit that fails a check is turned into a
    fill-in unit, as a new port does (fill_units): its port steps_run entry no longer counts as a pass (result
    "fill"), v2.json port.units and brief.port.locked drop it, port.fill and brief.port.fill name its failing checks.
    A check that passed at the port (port_checks) and fails now is a regression the queue blames on the unit that
    changed the layers (queue.port_regressions), so it does not make the kept unit a fill-in. Mutates `st` (the
    caller saves it) and writes brief.port. Returns {unit: failed checks} of the units turned into fill-in units.
    030 (ported before the port ran these checks): Brief and Song stayed 'ported, runs 0' with brief.fields,
    harmony.chart_complete and song.forms_and_sketch failing, re-logged as open items no unit could close."""
    po = st.get("port") or {}
    if po.get("mode") != "composition":
        return {}
    units = [u for u in port_frozen(st) if u not in set(skip)]
    if not units:
        return {}
    checked = _unit_checks(sdir, wf, units)
    fill = {}
    for u in units:
        bad = [c for c in checked[u]["failed"] if c not in port_checks(st, u)]
        if bad:
            fill[u] = bad
    if not fill:
        return {}
    po["units"] = [u for u in po.get("units") or [] if u not in fill]
    po["fill"] = dict(po.get("fill") or {}, **fill)
    for r in st["steps_run"]:
        if r.get("port") and r["unit"] in fill and r.get("result") == "pass":
            r["result"] = "fill"
    pdir = os.path.join(sdir, "project")
    br = LY.read_layers(pdir).get("brief") or {}
    if isinstance(br.get("port"), dict):
        old = digests({"brief": br})["brief"]
        br["port"]["locked"] = [u for u in br["port"].get("locked") or [] if u not in fill]
        br["port"]["fill"] = dict(br["port"].get("fill") or {}, **fill)
        LY.write_layers(pdir, {"brief": br})
        dg = po.get("digests")
        if dg and dg.get("brief") == old:   # the port's own record changed, not the brief's content
            dg["brief"] = digests({"brief": br})["brief"]
    return fill


def is_port_lock(L, lock_id):
    return any(b.get("step") == "port" and any(lk.get("id") == lock_id for lk in b.get("locked") or [])
               for b in L.get("blocks", []))
