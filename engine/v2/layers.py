"""The layered project (docs/V2.md section 5): one file per layer, merged at render time.

A v2 session keeps its project as sessions/NNN-name/project/<layer>.json, one file per layer of the step library
(brief, palette, harmony, melody, groove, form, parts, performance, detail, mix, master). A step agent writes only
its own layer(s); `merge` builds from them, in that fixed order, the single project dict studio.py renders (the
format of docs/MANUAL.md). A v1 session (one project.json, often written by build.py) is loaded unchanged.

The ownership map. Every key of today's project.json has exactly one owning layer:

  top level           brief: title, about, seed, seeds, engine, voice_defaults (legacy: the engine ignores it), and `_`-comments
                      TEMPO LAYER: bpm, key (see below)
                      groove: swing                     form: arrangement, form
                      detail: fx_model                  mix: genre (the EQ-map genre), mix, buses
                      master: master
  tracks.<t>.         palette: inst, layers, preset, role, rumble, choke, choke_by
                      groove: swing, swing8, dyn, roll_pitch
                      performance: push_ms, humanize_ms, humanize, vel_jitter, legato, vib_onset, vib_bloom
                      groove may also set push_ms, humanize_ms, humanize (TRACK_ALSO): the feel is declared once,
                      at Groove, for every time-keeping player (docs/steps/groove.md R1); performance's value, merged
                      after it, overrides it for a track it places (the lead's placement against the ride)
                      performance may also set swing8 (TRACK_ALSO) for a track it places: the lead's swing derives
                      from the ride and its own push (docs/genres/jazz_swing_combo/performance.md, README open item 2)
                      mix: gain_db, level_db, pan, width, fx, eq, send_reverb, send_delay, reverb_predelay_ms, sends,
                           sidechain, bus, mute, hpf
  patterns.<p>        the ONE layer that defines it: harmony, melody, groove, parts, performance or detail
                      (a pattern name defined in two layers is an error)
  arrangement[i].     form: name, bars, play, bpm, seam, tension, loop
                      groove: fill                      (as groove.json "sections": {name: {"fill": ...}})
                      detail: enter, exit, auto, play   (detail.json "sections"; detail's play is APPENDED)
                      mix: auto, `gain_db` only, in a genre whose workflow skips Detail (mix.json "sections": level
                      rides, 036 G12); a ride detail also writes (the holistic pass) is an error

The tempo layer: tempo and key are proposed in Brief (brief.json "proposed": {"bpm", "key"}) and locked by the first
musical step (V2 2.1): the first of harmony, melody, groove, form, parts owned by the first unit of the genre's
workflow that owns one (engine/v2/workflow.py `tempo_layer`; harmony in jazz_swing_combo). Only that layer may set
"bpm" and "key"; until it does, the merge uses brief's proposal.

v2-only keys (not rendered, read by the workflow):
  brief.json        genre (the v2 workflow genre id: engine/genres/<genre>/), lead_mode (instrument | vocal_ready,
                    V2 section 9), prompt, feeling, references, ensemble, length, proposed {bpm, key},
                    metre ("3/4", "6/8", "7/8 (2+2+3)": optional, 4/4 when absent; engine/checks/music.py
                    `parse_metre`) and tempo_plan (optional: named parts and their tempos); both are proposals
                    the first musical step locks with tempo and key (its `marks.metre`)
  harmony.json      key_plan (free form), charts {name: "Sym:len ..."}: the chord charts. A chord part in any layer
                    may say "chords": "@name" (or mix "@a @a @b" tokens); the merge expands each @name to the chart
  performance.json  articulate {pattern: {track: {"<step>" or "<step>:<note>": {vel, len, accent, soft, glide, art,
                    shift}}}}: how a note already written by another layer is played. The merge rewrites only the
                    matched note tokens (vel = the token's explicit velocity; len = its length in 16ths; accent "!";
                    soft "."; glide "~"; art = the articulation list; shift = steps to move it). The step key "*"
                    matches every note of the part. A pattern key "<pattern>@<section>" applies only where that
                    section plays the pattern (a head reused in the out-head, played louder): the merge plays a copy
                    of the pattern there, recorded on the merged section as "play_as" {pattern: copy}; "play"
                    keeps the pattern's own name, so checks that read play lists see the same pattern. Every key
                    names the written note (its step before any shift); a scoped key's changes compose on the
                    pattern's whole-pattern ones, note by note, whatever they moved. A key that names no note is
                    reported by validate (an error for the performance unit's v2.layers_complete check)
  master.json       release {genre, strand, dynamics, target, lufs, tp, eq, translate, published, legacy_master, end_fade}:
                    the release-master settings `tools/v2.py master` passes to `studio.py master`

Rules of the merge: tracks exist only if palette defines them (palette sets their order); every other layer may
only set its own keys on palette's tracks. A chord part's @name must be a chart. Section overlays (groove, detail)
must name a form section; form section names are unique. Patterns a section plays that no layer defines yet are
PENDING (in jazz, form runs before groove and parts): the merge drops them with a notice; a track a pattern plays
before palette has run at all (genres whose Song or Melody comes first) is a STAND-IN, played on a plain piano with
a notice until palette casts it. A send ride (`auto.<track>.sends.<return>`, MANUAL "Send rides") or a ride on a
return (`auto.return:<name>`) into a return mix.returns does not define yet is PENDING too (validate: 'ride on missing
return') (Detail runs before Mix in most genres and writes a throw's windows
first; Mix builds the return): the merge drops the ride with a notice. `validate(...,
complete=True)` makes them errors. The bass (tracks with role bass/sub/upper-bass/808, or without a role an
instrument of type bass/808/upright/ebass/trancebass/sub) is played only from patterns of the genre's bass home (one layer, or per bass kind:
`bass_home`, e.g. the 808 in groove and the double bass in parts),
of performance (solos) or from fill patterns.

A new engine key needs an owning layer here (TOP, TRACK, SECTION) before a layered project can use it.

  load_project(path)        the project dict studio.py renders: a v1 project.json, or a v2 session's merged layers
  read_layers(dir)          {layer: dict} from sessions/NNN/project/
  merge(layers, ...)        (project, notices); raises LayerError on an invalid layer set
  validate(layers, ...)     (errors, warnings)
  split(project, ...)       (layers, notices): a v1 project.json cut into layers (migration and tests)
"""
import copy
import json
import os
import re

from . import library as LIB

LAYERS = LIB.layers()
TEMPO = "@tempo"
TEMPO_KEYS = ("bpm", "key")
MUSICAL = LIB.lib()["musical_layers"]

TOP = {"title": "brief", "about": "brief", "seed": "brief", "seeds": "brief", "engine": "brief", "voice_defaults": "brief",
       "bpm": TEMPO, "key": TEMPO, "swing": "groove", "arrangement": "form", "form": "form", "fx_model": "detail",
       "genre": "mix", "mix": "mix", "buses": "mix", "master": "master"}
TRACK = {}
for _ly, _ks in {"palette": ("inst", "layers", "preset", "role", "rumble", "choke", "choke_by"),
                 "groove": ("swing", "swing8", "dyn", "roll_pitch"),
                 "performance": ("push_ms", "humanize_ms", "humanize", "vel_jitter", "legato", "vib_onset", "vib_bloom"),
                 "mix": ("gain_db", "level_db", "pan", "width", "fx", "eq", "send_reverb", "send_delay", "reverb_predelay_ms",
                         "sends", "sidechain", "bus", "mute", "hpf")}.items():
    TRACK.update({k: _ly for k in _ks})
TRACK_ALSO = {"groove": ("push_ms", "humanize_ms", "humanize"),   # shared feel keys: groove declares, performance may override
              "performance": ("swing8",)}                         # the lead's swing, derived at Performance (jazz)
SECTION = {"name": "form", "bars": "form", "play": "form", "bpm": "form", "seam": "form", "tension": "form",
           "loop": "form", "fill": "groove", "enter": "detail", "exit": "detail", "auto": "detail"}
SECTION_OVERLAY = {"groove": ("fill",), "detail": ("enter", "exit", "auto", "play"), "mix": ("auto",)}
PATTERN_LAYERS = ("harmony", "melody", "groove", "parts", "performance", "detail")
PATTERN_META = ("bars", "free")

# what each layer file may hold (besides `_`-comments); TEMPO_KEYS are added to the tempo layer
LAYER_KEYS = {
    "brief": {"title", "about", "seed", "seeds", "engine", "voice_defaults", "genre", "lead_mode", "prompt", "feeling",
              "references", "ensemble", "length", "proposed", "wrong_feelings", "strand", "constraints",
              "tempo_proposed", "key_proposed", "deviation", "given", "metre", "tempo_plan", "port"},
    "palette": {"tracks", "marks"},
    "harmony": {"key_plan", "charts", "patterns", "marks"},
    "melody": {"patterns", "marks"},
    "groove": {"swing", "tracks", "patterns", "sections", "marks"},
    "form": {"arrangement", "form", "marks"},
    "parts": {"patterns", "marks"},
    "performance": {"tracks", "patterns", "articulate", "marks"},
    "detail": {"patterns", "sections", "fx_model", "marks"},
    "mix": {"genre", "tracks", "mix", "buses", "sections", "marks"},
    "master": {"master", "release", "marks"},
}
# `marks` (every layer but brief): the declarations the step docs name and engine/checks reads, never rendered:
# section forms' keys and `irregular` reasons, chord marks (`anticipation`, `tritone_sub`), the main theme, a given
# tune's source, energy levels, `passing` notes, doublings, solos, `paraphrase` sections, `clash` events, master
# overrides with their reasons. The schema is in engine/checks/README (docs/MANUAL.md "Checks").
TYPES = {"tracks": dict, "patterns": dict, "sections": dict, "charts": dict, "articulate": dict, "arrangement": list,
         "mix": dict, "buses": dict, "master": dict, "release": dict, "form": dict, "proposed": dict, "marks": dict}
RELEASE_KEYS = ("genre", "strand", "dynamics", "target", "lufs", "tp", "eq", "translate", "published",
                "legacy_master", "end_fade")
LEAD_MODES = LIB.lib()["lead_modes"]
BASS_ROLES = {"bass", "sub", "upper-bass", "808"}
BASS_TYPES = {"bass", "808", "upright", "ebass", "trancebass", "sub"}
DRUM_ROLES = {"kick", "snare", "hats", "cymbals", "perc", "clap"}
LEAD_ROLES = {"lead", "vocal"}
DETAIL_ROLES = {"fx"}


class LayerError(ValueError):
    pass


def _is_comment(k):
    return isinstance(k, str) and k.startswith("_")


# ---------------------------------------------------------------- reading

def project_dir(path):
    """The layer folder for a session dir, a project/ dir, or a missing project.json beside a project/ dir."""
    if os.path.isdir(path):
        sub = os.path.join(path, "project")
        return sub if os.path.isdir(sub) else path
    sib = os.path.join(os.path.dirname(os.path.abspath(path)), "project")
    if not os.path.exists(path) and os.path.isdir(sib):
        return sib
    return None


def read_layers(pdir):
    """{layer: dict} for every <layer>.json in pdir. Any other .json there is an error (a typo would silently drop
    a layer otherwise)."""
    out = {}
    for f in sorted(os.listdir(pdir)):
        if not f.endswith(".json"):
            continue
        ly = f[:-5]
        if ly not in LAYERS:
            raise LayerError(f"{os.path.join(pdir, f)}: not a layer file (layers: {', '.join(LAYERS)})")
        with open(os.path.join(pdir, f)) as fh:
            try:
                out[ly] = json.load(fh)
            except json.JSONDecodeError as e:
                raise LayerError(f"{os.path.join(pdir, f)}: {e}")
        if not isinstance(out[ly], dict):
            raise LayerError(f"{os.path.join(pdir, f)}: a layer file holds one JSON object")
    return out


def write_layers(pdir, layers):
    os.makedirs(pdir, exist_ok=True)
    for ly in LAYERS:
        if ly in layers:
            with open(os.path.join(pdir, f"{ly}.json"), "w") as f:
                json.dump(layers[ly], f, indent=1, ensure_ascii=False)
                f.write("\n")


def session_context(pdir):
    """(tempo_layer, bass, skip, genre) from the session's v2.json and its genre workflow, or Nones when the layer
    folder is not in a v2 session (a bare layer set, e.g. in a test)."""
    sess = os.path.dirname(os.path.abspath(pdir))
    p = os.path.join(sess, "v2.json")
    if not os.path.exists(p):
        return None, None, (), None
    with open(p) as f:
        st = json.load(f)
    from . import workflow as W
    wf = W.load(st["genre"])
    return W.tempo_layer(wf), wf["bass"], tuple(wf["skip"]), st["genre"]


def load_project(path):
    """The project dict studio.py renders. A file loads as a v1 project.json exactly as before (json.load). A
    directory (a v2 session or its project/ folder), or a missing project.json next to a project/ folder, is merged
    from its layers; merge notices go to stderr."""
    pdir = project_dir(path)
    if pdir is None:
        with open(path) as f:
            return json.load(f)
    tempo, bass, _skip, _g = session_context(pdir)
    P, notices = merge(read_layers(pdir), tempo_layer=tempo, bass=bass)
    import sys
    for n in notices:
        print(f"v2 merge: {n}", file=sys.stderr)
    return P


# ---------------------------------------------------------------- validation

def _tempo_holder(layers, tempo_layer):
    if tempo_layer:
        return tempo_layer
    have = [ly for ly in MUSICAL if any(k in layers.get(ly, {}) for k in TEMPO_KEYS)]
    return have[0] if have else None


def genre_brief_keys(data):
    """The extra brief keys of the genre a brief names (workflow.json `brief_keys`), or an empty set."""
    g = (data or {}).get("genre")
    if not g:
        return set()
    try:
        from v2 import workflow as W
        return set(W.brief_keys(W.load(g)))
    except Exception:
        return set()


def validate_layer(ly, data, tempo_layer=None):
    """Errors in one layer file on its own: keys it may not hold, container types, keys of tracks and sections.
    A brief may also hold its genre's `brief_keys` (workflow.json)."""
    errs = []
    if ly not in LAYERS:
        return [f"unknown layer '{ly}'"]
    allowed = set(LAYER_KEYS[ly])
    if ly == "brief":
        allowed |= genre_brief_keys(data)
    if ly in MUSICAL and (tempo_layer is None or tempo_layer == ly):
        allowed |= set(TEMPO_KEYS)
    for k, v in data.items():
        if _is_comment(k):
            continue
        if k not in allowed:
            if k in TEMPO_KEYS:
                why = f"tempo and key belong to the tempo layer ('{tempo_layer}')"
            else:
                own = TOP.get(k)
                why = f"'{k}' belongs to {own}" if own and own != TEMPO else "no layer owns this key"
            errs.append(f"{ly}: key '{k}' not allowed ({why})")
            continue
        if k in TYPES and not isinstance(v, TYPES[k]):
            errs.append(f"{ly}: '{k}' must be a {TYPES[k].__name__}")
    if errs:
        return errs
    for t, tr in (data.get("tracks") or {}).items():
        if not isinstance(tr, dict):
            errs.append(f"{ly}: track '{t}' must be an object")
            continue
        for k in tr:
            if _is_comment(k):
                continue
            own = TRACK.get(k)
            if own != ly and k not in TRACK_ALSO.get(ly, ()):
                errs.append(f"{ly}: tracks.{t}.{k} belongs to {own or 'no layer (add it to engine/v2/layers.py TRACK)'}")
    if ly in SECTION_OVERLAY:
        for s, ov in (data.get("sections") or {}).items():
            if not isinstance(ov, dict):
                errs.append(f"{ly}: sections.{s} must be an object")
                continue
            for k in ov:
                if not _is_comment(k) and k not in SECTION_OVERLAY[ly]:
                    errs.append(f"{ly}: sections.{s}.{k} is not {ly}'s (it may set {', '.join(SECTION_OVERLAY[ly])})")
            if ly == "mix" and not _is_comment(s):
                for t, a in (ov.get("auto") or {}).items():
                    if not isinstance(a, dict) or [k for k in a if k != "gain_db"]:
                        errs.append(f"mix: sections.{s}.auto.{t} may hold a level ride only ({{\"gain_db\": ...}})")
            if "play" in ov and not isinstance(ov["play"], list):
                errs.append(f"{ly}: sections.{s}.play must be a list")
    if ly == "form":
        names = []
        for i, sec in enumerate(data.get("arrangement") or []):
            if not isinstance(sec, dict):
                errs.append(f"form: arrangement[{i}] must be an object")
                continue
            for k in sec:
                if not _is_comment(k) and SECTION.get(k) != "form":
                    errs.append(f"form: arrangement[{i}].{k} belongs to {SECTION.get(k) or 'no layer'}"
                                + (" (an overlay in that layer's \"sections\")" if k in SECTION else ""))
            for k in ("name", "bars"):
                if k not in sec:
                    errs.append(f"form: arrangement[{i}] needs '{k}'")
            names.append(sec.get("name"))
        dup = sorted({n for n in names if names.count(n) > 1 and n is not None})
        if dup:
            errs.append(f"form: section names must be unique (other layers overlay sections by name): {dup}")
    for p, pat in (data.get("patterns") or {}).items():
        if not isinstance(pat, dict):
            errs.append(f"{ly}: pattern '{p}' must be an object")
    if ly == "harmony":
        for c, s in (data.get("charts") or {}).items():
            if not isinstance(s, str):
                errs.append(f"harmony: chart '{c}' must be a chord string")
            elif "@" in s:
                errs.append(f"harmony: chart '{c}' may not reference another chart")
    if ly == "brief":
        if "lead_mode" in data and data["lead_mode"] not in LEAD_MODES + list(LIB.lib()["lead_mode_aliases"]):
            errs.append(f"brief: lead_mode must be one of {LEAD_MODES}")
        for k in data.get("proposed") or {}:
            if k not in TEMPO_KEYS:
                errs.append(f"brief: proposed.{k} (proposed holds only bpm and key)")
    if ly == "master":
        for k in data.get("release") or {}:
            if k not in RELEASE_KEYS:
                errs.append(f"master: release.{k} is not a studio.py master setting ({', '.join(RELEASE_KEYS)})")
    if ly == "performance":
        for p, by in (data.get("articulate") or {}).items():
            if not isinstance(by, dict) or not all(isinstance(v, dict) for v in by.values()):
                errs.append(f"performance: articulate.{p} must be {{track: {{step: {{...}}}}}}")
                continue
            for t, steps in by.items():
                for key, ch in steps.items():
                    if not isinstance(ch, dict):
                        errs.append(f"performance: articulate.{p}.{t}.{key} must be an object")
                        continue
                    if key != "*" and not re.match(r"^-?\d+(\.\d+)?(:[^:\s]+)?$", key):
                        errs.append(f"performance: articulate.{p}.{t}: key '{key}' is not '<step>' or '<step>:<note>'")
                    for k in ch:
                        if k not in ARTIC_KEYS:
                            errs.append(f"performance: articulate.{p}.{t}.{key}.{k} (allowed: {', '.join(ARTIC_KEYS)})")
    return errs


def bass_kind(tr):
    """(role, instrument type) of a bass track, or None when the track is not a bass."""
    role = tr.get("role")
    typ = _inst_type(tr)
    if role in BASS_ROLES or (role is None and typ in BASS_TYPES):
        return role, typ
    return None


def bass_home(bass, tr):
    """The layer that writes a bass track's patterns. `bass` is the workflow's bass: one home ("parts") or a split by
    kind {"default", "by_role": {role: home}, "by_type": {inst type: home}} (role first, then type, then default)."""
    if not isinstance(bass, dict):
        return bass
    k = bass_kind(tr) or (tr.get("role"), _inst_type(tr))
    role, typ = k
    if role in (bass.get("by_role") or {}):
        return bass["by_role"][role]
    if typ in (bass.get("by_type") or {}):
        return bass["by_type"][typ]
    return bass.get("default")


def bass_homes(bass):
    """Every home a workflow's bass names."""
    if not isinstance(bass, dict):
        return [bass] if bass else []
    out = [bass.get("default")] + list((bass.get("by_role") or {}).values()) + list((bass.get("by_type") or {}).values())
    return [h for i, h in enumerate(out) if h and h not in out[:i]]


def describe_bass(bass):
    if not isinstance(bass, dict):
        return str(bass)
    parts = [f"{k} in {v}" for k, v in (bass.get("by_role") or {}).items()]
    parts += [f"{k} (type) in {v}" for k, v in (bass.get("by_type") or {}).items()]
    return f"{bass.get('default')} ({', '.join(parts)})" if parts else str(bass.get("default"))


def bass_tracks(palette):
    out = set()
    for t, tr in (palette.get("tracks") or {}).items():
        role = tr.get("role")
        typ = _inst_type(tr)
        if role in BASS_ROLES or (role is None and typ in BASS_TYPES):
            out.add(t)
    return out


def _inst_type(tr):
    inst = tr.get("inst") or {}
    if inst.get("type"):
        return inst["type"]
    if tr.get("layers"):
        return ((tr["layers"][0] or {}).get("inst") or {}).get("type")
    return None


def validate(layers, tempo_layer=None, bass=None, complete=False):
    """(errors, warnings) for a whole layer set: each layer on its own, then across layers."""
    errs, warns = [], []
    tempo = _tempo_holder(layers, tempo_layer)
    for ly, data in layers.items():
        errs += validate_layer(ly, data, tempo_layer=tempo_layer)
    if errs:
        return errs, warns
    if tempo_layer is None:
        have = [ly for ly in MUSICAL if any(k in layers.get(ly, {}) for k in TEMPO_KEYS)]
        if len(have) > 1:
            errs.append(f"bpm/key set in more than one layer {have}: only the tempo layer may set them")
    if layers.get("mix") and not layers["mix"].get("genre") and brief_engine_genre(layers):
        warns.append(f"mix: no `genre`: the render has no role EQ presets and the quick master no genre (the steps "
                     f"before Mix heard '{brief_engine_genre(layers)}', the brief's engine genre); Mix sets it")
    pal = layers.get("palette", {}).get("tracks") or {}
    for ly, data in layers.items():
        for t in data.get("tracks") or {}:
            if ly != "palette" and t not in pal:
                errs.append(f"{ly}: track '{t}' is not in palette (palette defines the tracks)")
    for t, tr in pal.items():  # a ported track (engine/v2/port.py) is named before palette casts it
        if isinstance(tr, dict) and not uncast(tr):
            continue
        msg = f"palette: track '{t}' has no instrument yet (inst or layers)"
        (errs if complete else warns).append(msg + ("" if complete else f": it plays a stand-in ({STANDIN['type']})"))
    owner = {}
    for ly in PATTERN_LAYERS:
        for p in layers.get(ly, {}).get("patterns") or {}:
            if p in owner:
                errs.append(f"pattern '{p}' is defined in both {owner[p]} and {ly}")
            owner[p] = ly
    charts = layers.get("harmony", {}).get("charts") or {}
    for p, ly in owner.items():
        for t, part in layers[ly]["patterns"][p].items():
            if t in PATTERN_META or _is_comment(t):
                continue
            if t not in pal:
                if not pal:  # palette has not run yet (Song or Melody first): a stand-in until it casts the track
                    warns.append(f"{ly}: pattern '{p}' plays track '{t}' on a stand-in ({STANDIN['type']}): "
                                 f"palette has not cast it yet")
                else:
                    errs.append(f"{ly}: pattern '{p}' uses track '{t}', which palette does not define")
            if isinstance(part, dict) and isinstance(part.get("chords"), str):
                refs = [x[1:] for x in part["chords"].split() if x.startswith("@")]
                for r in refs:
                    if r not in charts:
                        errs.append(f"{ly}: pattern '{p}' track '{t}': chart '@{r}' is not in harmony charts")
                if not refs and ly != "harmony":
                    warns.append(f"{ly}: pattern '{p}' track '{t}' writes its own chord chart instead of referencing "
                                 "harmony's (@name): Harmony owns the chart, Parts the voicing (V2 2.1)")
    secs = [s.get("name") for s in layers.get("form", {}).get("arrangement") or []]
    fills = set()
    for ly in SECTION_OVERLAY:
        for s, ov in (layers.get(ly, {}).get("sections") or {}).items():
            if s not in secs:
                errs.append(f"{ly}: sections.{s} is not a form section ({', '.join(map(str, secs)) or 'none yet'})")
            if ly == "groove" and isinstance(ov.get("fill"), dict) and ov["fill"].get("pattern"):
                fills.add(ov["fill"]["pattern"])
    errs += mix_ride_errors(layers, pal)
    warns += unread_marks(layers) + unread_dyn(layers)
    plays = [(s.get("name"), p) for s in layers.get("form", {}).get("arrangement") or [] for p in s.get("play", [])]
    plays += [(s, p) for s, ov in (layers.get("detail", {}).get("sections") or {}).items() for p in ov.get("play", [])]
    plays += [(f"fill of {s}", ov["fill"]["pattern"]) for s, ov in (layers.get("groove", {}).get("sections") or {}).items()
              if isinstance(ov.get("fill"), dict) and ov["fill"].get("pattern")]
    pending = sorted({(s, p) for s, p in plays if p not in owner}, key=str)
    for s, p in pending:
        (errs if complete else warns).append(f"section '{s}' plays pattern '{p}', which no layer defines yet (pending)")
    for ly, s, t, rn in pending_rides(layers):
        key = f"auto.{t}" if t.startswith("return:") else f"auto.{t}.sends.{rn}"
        (errs if complete else warns).append(
            f"{ly}: section '{s}' {key}: ride on missing return '{rn}': it is not in mix.returns yet (pending: the "
            f"ride is left out of the render until Mix builds the return) (mix)")
    warns += stray_marks(layers)
    art = layers.get("performance", {}).get("articulate") or {}
    if art:  # stale articulation (the line was rewritten under it): a notice while working, an error when complete
        pats = {p: layers[ly]["patterns"][p] for p, ly in owner.items()}
        plain, scoped = _split_articulate(art, pats)
        for msg in _articulate(pats, plain, charts, dry=True):
            (errs if complete else warns).append(f"performance: {msg}")
        for key, (p, s, by) in scoped.items():
            if s not in secs:
                errs.append(f"performance: articulate.{key}: '{s}' is not a form section ({', '.join(map(str, secs))})")
            elif (s, p) not in plays:
                (errs if complete else warns).append(f"performance: articulate.{key}: section '{s}' does not play "
                                                     f"pattern '{p}'")
            for msg in _articulate({key: pats[p]}, {key: by}, charts, dry=True, under={key: plain.get(p)}):
                (errs if complete else warns).append(f"performance: {msg}")
    errs += pitch_art_errors(layers)
    if bass:
        pal_t = layers.get("palette", {}).get("tracks") or {}
        bt = bass_tracks(layers.get("palette", {}))
        for p, ly in owner.items():
            if ly == "performance" or p in fills:
                continue
            hit = [(t, bass_home(bass, pal_t[t])) for t in layers[ly]["patterns"][p] if t in bt]
            hit = [(t, h) for t, h in hit if h != ly]
            if hit:
                errs.append(f"{ly}: pattern '{p}' plays the bass ({', '.join(t for t, _ in hit)}), which this genre "
                            f"keeps in {', '.join(sorted({h for _, h in hit}))}")
    from . import leadmode as LM  # the lead mode against palette, melody, performance (V2 9)
    le, lw = LM.check(layers)
    errs += le
    warns += lw
    if tempo and not any(k in layers.get(tempo, {}) for k in ("bpm",)):
        br = layers.get("brief", {})
        # brief.general.R1's `tempo_proposed` answers the warning (041); it is not merged (it may count another beat,
        # a 6/8 carol's dotted quarter), so a finished project still needs the bpm itself
        if "bpm" not in (br.get("proposed") or {}) and (complete or br.get("tempo_proposed") in (None, "")):
            (errs if complete else warns).append(f"no bpm yet: neither {tempo} nor brief.proposed sets it")
    return errs, warns


# ---------------------------------------------------------------- articulate

def pitch_art_errors(layers):
    """A pitch move (scoop, bend, fall, doit, g, vib) on a bank track whose token the wheel cannot read (an unknown
    suffix: engine/bank.py `pitch_art_problem`); at render it was ignored with a warning (retro 030 G11)."""
    pal = layers.get("palette", {}).get("tracks") or {}
    bank = {t for t, tr in pal.items() if isinstance(tr, dict) and (
        _inst_type(tr) == "bank" or any(((x or {}).get("inst") or {}).get("type") == "bank"
                                        for x in tr.get("layers") or []))}
    if not bank:
        return []
    import bank as BK
    errs = []
    for ly in PATTERN_LAYERS:
        for p, pat in (layers.get(ly, {}).get("patterns") or {}).items():
            for t, part in (pat if isinstance(pat, dict) else {}).items():
                spec = part.get("notes") if isinstance(part, dict) else part
                if t not in bank or not isinstance(spec, str) or ":" not in spec:
                    continue
                for tok in spec.split():
                    try:
                        arts = parse_token(tok)["art"] or []
                    except LayerError:
                        continue
                    for a in arts:
                        why = BK.pitch_art_problem(a)
                        if why:
                            errs.append(f"{ly}: pattern '{p}' track '{t}' note '{tok}': {why}")
    for p, by in (layers.get("performance", {}).get("articulate") or {}).items():
        for t, steps in (by or {}).items():
            if t not in bank:
                continue
            for key, ch in (steps or {}).items():
                for a in (ch or {}).get("art") or []:
                    why = BK.pitch_art_problem(str(a))
                    if why:
                        errs.append(f"performance: articulate.{p}.{t}.{key}: {why}")
    return errs


# instruments that read a note's articulation marks ("/tr+1"); the others drop them (036 G10)
ART_TYPES = {"violin", "cello", "viola", "sax", "ney", "nai", "bank", "upright", "archtop", "brass", "woodwind", "timpani",
             "accordion", "fmgrowl", "wavetable", "sampler", "polysynth"}


def reads_marks(tr):
    """Whether a palette track's instrument (any layer of a stack) reads articulation marks."""
    insts = [tr.get("inst")] + [(x or {}).get("inst") for x in tr.get("layers") or []]
    return any(i.get("type") in ART_TYPES or (i.get("type") == "supersaw" and i.get("model", 1) == 2)
               for i in insts if i)


def _palette_cast(layers):
    return {t: tr for t, tr in ((layers.get("palette") or {}).get("tracks") or {}).items()
            if isinstance(tr, dict) and not uncast(tr) and _inst_type(tr)}


def unread_marks(layers):
    """Warnings, one per track: articulation marks written for an instrument that reads none, so nobody hears them."""
    deaf = {t: tr for t, tr in _palette_cast(layers).items() if not reads_marks(tr)}
    hit = {}
    for ly in PATTERN_LAYERS:
        for p, pat in ((layers.get(ly) or {}).get("patterns") or {}).items():
            for t, part in (pat if isinstance(pat, dict) else {}).items():
                spec = part.get("notes") if isinstance(part, dict) else part
                if t in deaf and isinstance(spec, str) and "/" in spec:
                    for tok in spec.split():
                        if ":" in tok and "/" in tok:
                            hit.setdefault((ly, t), []).append(f"'{tok}' in pattern '{p}'")
    for p, by in ((layers.get("performance") or {}).get("articulate") or {}).items():
        for t, steps in (by or {}).items():
            for key, ch in (steps or {}).items():
                if t in deaf and (ch or {}).get("art"):
                    hit.setdefault(("performance", t), []).append(f"'{','.join(map(str, ch['art']))}' in "
                                                                  f"articulate.{p}.{t}.{key}")
    return [f"{ly}: track '{t}' ({_inst_type(deaf[t])}) reads no articulation marks, so nobody hears "
            f"{', '.join(xs[:3])}{f' and {len(xs) - 3} more' if len(xs) > 3 else ''}: write what they stand for as notes, or "
            f"drop them" for (ly, t), xs in hit.items()]


def unread_dyn(layers):
    """Warnings, one per track: a drum track's `dyn` on step strings it does not reach before engine 3 (hand.py
    `dyn_pos`): any grid but 16 steps a bar, and rolls."""
    if int((layers.get("brief") or {}).get("engine") or 1) >= 3:
        return []
    out = []
    for t, tr in ((layers.get("groove") or {}).get("tracks") or {}).items():
        if not (isinstance(tr, dict) and tr.get("dyn")):
            continue
        pats = []
        for ly in PATTERN_LAYERS:
            for p, pat in ((layers.get(ly) or {}).get("patterns") or {}).items():
                part = pat.get(t) if isinstance(pat, dict) else None
                if isinstance(part, str) and part.split() and ":" not in part:
                    s = re.sub(r"[\s|]", "", part)
                    if len(s) != 16 * pat.get("bars", 1) or re.search("[rtqsz]", s, re.I):
                        pats.append(p)
        if pats:
            out.append(f"groove: track '{t}': `dyn` does not reach pattern{'s' if len(pats) > 1 else ''} "
                       f"{', '.join(pats)}: before engine 3 it shapes only plain hits of 16-step bars (write the bar in "
                       "16 steps, or the velocities as digits)")
    return out


def mix_ride_errors(layers, pal):
    """Errors for mix's section rides: Detail's in a genre that runs Detail, on a track or bus the project has, and
    not on a level detail.json rides in the same section."""
    secs = (layers.get("mix") or {}).get("sections") or {}
    if not any(ov.get("auto") for ov in secs.values()):
        return []
    g = (layers.get("brief") or {}).get("genre")
    try:
        from . import workflow as W
        skips = "detail" in W.load(g)["skip"]
    except Exception:  # no genre, or none with a workflow: nothing says that Detail is skipped
        skips = False
    if not skips:
        return ["mix: sections.<name>.auto belongs to detail: mix rides a section level only in a genre whose workflow "
                f"skips Detail (brief genre: {g})"]
    have = set(pal) | set((layers.get("mix") or {}).get("buses") or {})
    ds = (layers.get("detail") or {}).get("sections") or {}
    errs = []
    for s, ov in secs.items():
        for t in ov.get("auto") or {}:
            if t not in have:
                errs.append(f"mix: sections.{s}.auto.{t}: no such track or bus")
            elif "gain_db" in (((ds.get(s) or {}).get("auto") or {}).get(t) or {}):
                errs.append(f"mix: sections.{s}.auto.{t}.gain_db: detail rides the same level; keep one of them")
    return errs


ARTIC_KEYS = ("vel", "len", "accent", "soft", "glide", "art", "shift")


def _num(x):
    x = float(x)
    return str(int(x)) if x == int(x) else repr(x)


def parse_token(tok):
    """A note token step:note:len[~][!|.][/art,..][:vel] (hand.note_events) as a dict; `token(d)` writes it back."""
    parts = tok.split(":")
    if len(parts) < 3:
        raise LayerError(f"note token '{tok}' must be step:note:len[~][!|.]")
    lenstr, art = parts[2], None
    if "/" in lenstr:
        lenstr, a = lenstr.split("/", 1)
        art = [x for x in a.split(",") if x]
    num = re.sub(r"[~!.]+$", "", lenstr.replace("~", ""))
    return {"step": parts[0], "note": parts[1], "len": num, "glide": "~" in lenstr, "accent": "!" in lenstr,
            "soft": "!" not in lenstr and lenstr.endswith("."), "art": art,
            "vel": parts[3] if len(parts) > 3 else None, "extra": parts[4:]}


def token(d):
    s = d["len"] + ("~" if d["glide"] else "") + ("!" if d["accent"] else ("." if d["soft"] else ""))
    if d["art"]:
        s += "/" + ",".join(d["art"])
    out = f"{d['step']}:{d['note']}:{s}"
    if d["vel"] is not None:
        out += f":{d['vel']}"
    for x in d["extra"]:
        out += f":{x}"
    return out


def _apply_change(d, ch):
    d = dict(d)
    if "vel" in ch:
        d["vel"] = None if ch["vel"] is None else _num(ch["vel"])
    if "len" in ch:
        d["len"] = _num(ch["len"])
    if "accent" in ch:
        d["accent"] = bool(ch["accent"])
        if d["accent"]:
            d["soft"] = False
    if "soft" in ch:
        d["soft"] = bool(ch["soft"])
        if d["soft"]:
            d["accent"] = False
    if "glide" in ch:
        d["glide"] = bool(ch["glide"])
    if "art" in ch:
        d["art"] = list(ch["art"]) if ch["art"] else None
    if "shift" in ch:
        d["step"] = _num(float(d["step"]) + float(ch["shift"]))
    return d


def _split_articulate(art, patterns):
    """(plain, scoped): performance's articulate keys split into whole-pattern ones and section-scoped ones,
    "<pattern>@<section>" -> (pattern, section, {track: {step: change}}). A key naming no pattern stays plain, so
    `_articulate` reports it."""
    plain, scoped = {}, {}
    for key, by in art.items():
        p, at, s = key.rpartition("@")
        if key not in patterns and at and p in patterns:
            scoped[key] = (p, s, by)
        else:
            plain[key] = by
    return plain, scoped


def _articulate(patterns, art, charts=None, dry=False, under=None):
    """Apply performance's articulate overlay to `patterns` in place (dry: only report). Returns problems.
    Every key is matched on the written note (the pattern as its layer wrote it), never on a note an earlier change
    moved. under: {pattern: overlay} applied first on the same written notes, its own misses not reported (a
    section-scoped copy "<p>@<s>" gets the whole-pattern cues of <p> under it, composed note by note, shift
    included: G4, 030 lost every scoped cue on a shifted note)."""
    probs = []
    for p, by in art.items():
        if p not in patterns:
            probs.append(f"articulate: pattern '{p}' does not exist")
            continue
        below = (under or {}).get(p) or {}
        for t in list(by) + [x for x in below if x not in by]:  # under's tracks too (reported where under is)
            steps, own = by.get(t) or {}, t in by
            part = patterns[p].get(t)
            if part is None:
                if own:
                    probs.append(f"articulate: pattern '{p}' has no part for track '{t}'")
                continue
            if isinstance(part, dict):
                if "notes" not in part:
                    if own:
                        probs.append(f"articulate: '{p}'.'{t}' is not a note part (chords and drum steps are not "
                                     f"articulated)")
                    continue
                spec = part["notes"]
            elif isinstance(part, str) and ":" in part:
                spec = part
            else:
                if own:
                    probs.append(f"articulate: '{p}'.'{t}' is not a note part (chords and drum steps are not "
                                 f"articulated)")
                continue
            toks = spec.split()
            parsed = [parse_token(x) for x in toks]
            cur = list(parsed)
            base = below.get(t) or {}
            for report, (key, ch) in [(False, kc) for kc in base.items()] + [(True, kc) for kc in steps.items()]:
                st, _, note = key.partition(":")
                hits = list(range(len(parsed))) if key == "*" else [
                    i for i, d in enumerate(parsed)
                    if abs(float(d["step"]) - float(st)) < 1e-9 and (not note or d["note"] == note)]
                if not hits:
                    if report:
                        probs.append(f"articulate: '{p}'.'{t}' has no note at {key} (stale after a rewrite of the "
                                     f"line? keys name the written step, before any shift)")
                    continue
                for i in hits:  # matched on the written note; changes from several keys ("*" and a step) compose
                    cur[i] = _apply_change(cur[i], ch)
                    toks[i] = token(cur[i])
            if not dry:
                new = " ".join(toks)
                if isinstance(part, dict):
                    patterns[p][t] = dict(part, notes=new)
                else:
                    patterns[p][t] = new
    return probs


# ---------------------------------------------------------------- merge

def _expand_chords(part, charts):
    s = part["chords"]
    if "@" not in s:
        return part
    toks = []
    for x in s.split():
        if x.startswith("@"):
            if x[1:] not in charts:
                raise LayerError(f"chart '{x}' is not in harmony charts")
            toks.append(charts[x[1:]])
        else:
            toks.append(x)
    return dict(part, chords=" ".join(toks))


STANDIN = {"type": "piano"}  # the instrument a track plays before palette casts it (genres with Song or Melody first)
STANDIN_HITS = {"type": "kitsnare"}  # the stand-in of a track whose parts are hit strings ("x...x..."): a drum


def _hits(layers, t):
    """True when track `t` plays hit strings (a drum part: no step:note:len token) in some pattern."""
    for ly in PATTERN_LAYERS:
        for pat in ((layers.get(ly) or {}).get("patterns") or {}).values():
            part = pat.get(t) if isinstance(pat, dict) else None
            if isinstance(part, str) and part.split() and not any(":" in tok for tok in part.split()):
                return True
    return False


def standin(layers, t, tr=None):
    """The stand-in instrument of an uncast track: a drum one for a drum role or hit strings, else STANDIN (030: a
    ported kit on the piano stand-in raised in every check that schedules notes before Palette cast it)."""
    if (tr or {}).get("role") in DRUM_ROLES or _hits(layers, t):
        return dict(STANDIN_HITS)
    return dict(STANDIN)
SOUND_KEYS = ("inst", "layers", "preset", "vox")


def uncast(tr):
    """A palette track that names no sound yet (a ported track keeps its name and role only)."""
    return not any(tr.get(k) for k in SOUND_KEYS)


def _returns(layers):
    return set(((layers.get("mix") or {}).get("mix") or {}).get("returns") or {})


def return_rides(layers):
    """[(layer, section, owner, return)]: the rides of the sections' effective `auto` (form's own, then groove's and
    detail's overlays, as the merge applies them) that need a return: a send ride (owner a track or bus,
    `auto.<owner>.sends.<return>`) and a ride on the return itself (owner `return:<name>`). The Mix pack lists them
    (031 retro G21: Detail's throws waited on a return Mix did not know it had to build)."""
    gs = (layers.get("groove") or {}).get("sections") or {}
    ds = (layers.get("detail") or {}).get("sections") or {}
    out = []
    for sec in (layers.get("form") or {}).get("arrangement") or []:
        if not isinstance(sec, dict):
            continue
        nm = sec.get("name")
        src, auto = "form", sec.get("auto")
        for ly, ov in (("groove", gs.get(nm)), ("detail", ds.get(nm))):
            if isinstance(ov, dict) and "auto" in ov:
                src, auto = ly, ov["auto"]
        for t, a in (auto or {}).items() if isinstance(auto, dict) else ():
            if isinstance(t, str) and t.startswith("return:"):
                out.append((src, nm, t, t[len("return:"):]))
                continue
            sends = a.get("sends") if isinstance(a, dict) else None
            for rn in (sends or {}) if isinstance(sends, dict) else ():
                out.append((src, nm, t, rn))
    return out


PLACE_MARKS = (("groove", "fills"), ("groove", "halftime_bars"), ("groove", "break_bars"), ("parts", "passing"))


def stray_marks(layers):
    """Warnings for the marks that place something in the song (PLACE_MARKS) at a place outside the form: a section
    the form does not have (renamed or cut), a bar past its end, or a global bar or song position past the song's
    end. The checks read such a mark as marking nothing (031 retro G14: Groove's half-time and fill marks and Parts'
    passing notes kept the sketch's numbers after Form reordered and renamed sections). Silent before Form."""
    arr = [s for s in (layers.get("form") or {}).get("arrangement") or [] if isinstance(s, dict)]
    if not arr:
        return []
    bars = {}
    for s in arr:
        try:
            bars[s.get("name")] = int(s.get("bars") or 0)
        except (TypeError, ValueError):
            bars[s.get("name")] = 0
    total = sum(bars.values())
    out = []
    for ly, key in PLACE_MARKS:
        for i, m in enumerate(((layers.get(ly) or {}).get("marks") or {}).get(key) or []):
            sec = bar = None
            if isinstance(m, dict):
                sec, bar = m.get("sec"), m.get("bar", 1)
            elif isinstance(m, str) and ":" in m and key != "passing":
                sec, bar = m.rsplit(":", 1)
            if sec is not None:
                try:
                    bar = int(bar)
                except (TypeError, ValueError):
                    bar = None
                if sec not in bars:
                    out.append(f"{ly}: marks.{key}[{i}] names section '{sec}', which is not a form section "
                               f"({', '.join(map(str, bars))}): it marks nothing")
                elif bar is None or not 1 <= bar <= bars[sec]:
                    out.append(f"{ly}: marks.{key}[{i}] bar {bar} is outside section '{sec}' (bars 1-{bars[sec]}): "
                               "it marks nothing")
                continue
            pos = None
            try:
                pos = float(str(m).rsplit(":", 1)[1]) / 16 if key == "passing" else float(m) - 1
            except (TypeError, ValueError, IndexError):
                pass
            if pos is not None and not 0 <= pos < total:
                out.append(f"{ly}: marks.{key}[{i}] ({m}) is past the song's {total} bars: address it by section "
                           "and bar ({\"sec\": name, \"bar\": n}), which follows Form's changes")
    return out


def pending_rides(layers):
    """return_rides into a return mix.returns does not define (the merge leaves them out of the render)."""
    have = _returns(layers)
    return [r for r in return_rides(layers) if r[3] not in have]


def _drop_pending_rides(arr, have):
    """Remove send rides into returns not in `have` from merged sections (validate reported them as pending)."""
    for s in arr:
        auto = s.get("auto")
        if not isinstance(auto, dict):
            continue
        for t in list(auto):
            a = auto[t]
            if not (isinstance(a, dict) and isinstance(a.get("sends"), dict)):
                continue
            for rn in [r for r in a["sends"] if r not in have]:
                del a["sends"][rn]
            if not a["sends"]:
                del a["sends"]
            if not a:
                del auto[t]
        if not auto:
            del s["auto"]


def brief_engine_genre(layers):
    """The engine genre the brief's v2 genre maps to (engine/genres/<genre>/checks.json `engine_genre`), or None."""
    v2g = (layers.get("brief") or {}).get("genre")
    if isinstance(v2g, str) and re.fullmatch(r"[a-z0-9_]+", v2g):
        p = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "genres", v2g, "checks.json")
        try:
            with open(p) as f:
                eg = json.load(f).get("engine_genre")
            if eg:
                return eg
        except (OSError, ValueError):
            pass
    return None


def project_genre(layers):
    """The merged project's `genre` (the engine genre: EQ map, target curve, quick master): the mix layer's. Until
    Mix has written its layer (no mix.json yet), the one the brief's v2 genre maps to, so steps before Mix hear the
    role EQ presets Mix will hear (retro 032 G11). A mix layer without `genre` (a port of a v1 project that had none)
    keeps the project genreless, as its v1 render was; validate warns."""
    mix = layers.get("mix")
    if mix:
        return mix.get("genre")
    return brief_engine_genre(layers)


def merge(layers, tempo_layer=None, bass=None, strict=False, guide=False):
    """(project, notices): the single project dict studio.py renders, built from the layers in the fixed order
    brief, palette, harmony, melody, groove, form, parts, performance, detail, mix, master. Raises LayerError when
    the layer set is invalid (validate's errors). strict: pending patterns are errors too. In vocal_ready mode
    (brief.lead_mode, V2 9) the lead-role track is the guide melody and is muted in the mix; guide=True leaves it
    unmuted (engine/v2/leadmode.py builds the guide export with it)."""
    errs, warns = validate(layers, tempo_layer=tempo_layer, bass=bass, complete=strict)
    if errs:
        raise LayerError("the layers do not merge:\n  " + "\n  ".join(errs))
    notices = list(warns)
    g = lambda ly: layers.get(ly, {})
    P = {}
    br = g("brief")
    for k in ("title", "about"):
        if k in br:
            P[k] = br[k]
    tempo = _tempo_holder(layers, tempo_layer)
    src = g(tempo) if tempo else {}
    for k in TEMPO_KEYS:
        if k in src:
            P[k] = src[k]
        elif k in (br.get("proposed") or {}):
            P[k] = br["proposed"][k]
            if k == "bpm":
                notices.append(f"bpm {P[k]} is brief's proposal: {tempo or 'the tempo layer'} has not locked it")
    if "swing" in g("groove"):
        P["swing"] = g("groove")["swing"]
    for k in ("seed", "seeds", "engine", "voice_defaults"):
        if k in br:
            P[k] = br[k]
    eg = project_genre(layers)
    if eg:
        P["genre"] = eg
    # tracks: palette's order; each layer adds its own keys
    tracks = {}
    for t, tr in (g("palette").get("tracks") or {}).items():
        tracks[t] = copy.deepcopy(tr)
        if uncast(tr):  # named (a port), not cast yet: a stand-in until palette casts it (validate warns)
            tracks[t]["inst"] = standin(layers, t, tr)
    for ly in ("groove", "performance", "mix"):
        for t, tr in (g(ly).get("tracks") or {}).items():
            tracks[t].update(copy.deepcopy(tr))
    if not tracks:  # palette has not run yet: every track a pattern plays gets a stand-in (validate warns)
        for ly in PATTERN_LAYERS:
            for pat in (g(ly).get("patterns") or {}).values():
                for t in pat:
                    if t not in PATTERN_META and not _is_comment(t) and t not in tracks:
                        tracks[t] = {"inst": standin(layers, t)}
                        if ly == "melody":
                            tracks[t]["role"] = "lead"
    P["tracks"] = tracks
    # patterns: each defined by one layer; chord charts expanded; performance's articulation applied
    charts = g("harmony").get("charts") or {}
    pats = {}
    for ly in PATTERN_LAYERS:
        for p, pat in (g(ly).get("patterns") or {}).items():
            pat = copy.deepcopy(pat)
            for t, part in pat.items():
                if isinstance(part, dict) and isinstance(part.get("chords"), str):
                    pat[t] = _expand_chords(part, charts)
            pats[p] = pat
    art = g("performance").get("articulate") or {}
    plain, scoped = _split_articulate(art, pats)
    written = {p: copy.deepcopy(pats[p]) for p, _, _ in scoped.values()}
    probs = _articulate(pats, plain, charts) if plain else []
    swap = {}   # section -> {pattern: its section-scoped copy}
    for key, (p, s, by) in scoped.items():  # a copy of the written pattern, played in s only, with the pattern's
        pats[key] = copy.deepcopy(written[p])  # whole-pattern cues and its own composed on the written notes
        probs += _articulate(pats, {key: by}, charts, under={key: plain.get(p)})
        swap.setdefault(s, {})[p] = key
    notices += [f"performance: {m}" for m in probs if f"performance: {m}" not in notices]  # never silent
    P["patterns"] = pats
    # arrangement: form's sections with groove's and detail's overlays; pending patterns dropped
    gs, ds = g("groove").get("sections") or {}, g("detail").get("sections") or {}
    ms = g("mix").get("sections") or {}
    arr = []
    for sec in g("form").get("arrangement") or []:
        s = copy.deepcopy(sec)
        nm = s.get("name")
        play = list(s.get("play", [])) + list((ds.get(nm) or {}).get("play", []))
        for k, v in (gs.get(nm) or {}).items():
            s[k] = copy.deepcopy(v)
        for k, v in (ds.get(nm) or {}).items():
            if k != "play":
                s[k] = copy.deepcopy(v)
        for t, a in ((ms.get(nm) or {}).get("auto") or {}).items():  # mix's level rides, beside detail's
            s.setdefault("auto", {}).setdefault(t, {}).update(copy.deepcopy(a))
        if "play" in s or play:
            s["play"] = [p for p in play if p in pats]
            sw = {p: k for p, k in (swap.get(nm) or {}).items() if p in s["play"]}
            if sw:
                s["play_as"] = sw
        f = s.get("fill")
        if isinstance(f, dict) and f.get("pattern") and f["pattern"] not in pats:
            del s["fill"]
        arr.append(s)
    P["arrangement"] = arr
    if "form" in g("form"):
        P["form"] = g("form")["form"]
    if "fx_model" in g("detail"):
        P["fx_model"] = g("detail")["fx_model"]
    for k in ("mix", "buses"):
        if k in g("mix"):
            P[k] = copy.deepcopy(g("mix")[k])
    if "mix" not in P:
        P["mix"] = {}
    _drop_pending_rides(P["arrangement"], set(P["mix"].get("returns") or {}))
    if "master" in g("master"):
        P["master"] = copy.deepcopy(g("master")["master"])
    for k, v in br.items():
        if _is_comment(k):
            P[k] = v
    if not guide and LIB.lead_mode(br.get("lead_mode") or "instrument") == "vocal_ready":
        for t, tr in tracks.items():
            if tr.get("role") in LEAD_ROLES and not tr.get("mute"):
                tr["mute"] = True
                notices.append(f"vocal_ready: '{t}' is the guide melody (exports/guide_melody.mid), muted in the mix")
    return P, notices


# ---------------------------------------------------------------- split (v1 -> layers)

class SplitError(ValueError):
    pass


def _part_layer(t, part, tr, bass, skip, lead=()):
    role = tr.get("role")
    typ = _inst_type(tr)
    if role in BASS_ROLES or (role is None and typ in BASS_TYPES):
        return bass_home(bass, tr)
    if role in DRUM_ROLES:
        return "groove"
    if role is None:
        import instruments as I  # the engine's drum list (engine/ is on sys.path when studio or tools/v2 run)
        if typ in I.DRUMS:
            return "groove"
    if isinstance(part, dict) and "chords" in part:
        return "parts"
    if role in LEAD_ROLES or t in lead:
        return "melody"
    if role in DETAIL_ROLES and "detail" not in skip:
        return "detail"
    return "parts"


def split(P, bass="parts", skip=(), tempo_layer="harmony", charts=True, lead=()):
    """(layers, notices): a v1 project dict cut into layers by the ownership map. Parts go by their track: drums to
    groove, the bass to the bass home, chord parts to parts (their chord string becomes a harmony chart unless
    harmony is skipped or charts=False), lead and vocal lines to melody, fx to detail, everything else to parts;
    a fill pattern goes whole to groove. `lead` names further tracks whose lines are the melody although their v1
    track carries no lead role (a port finds them by name or instrument: port._lead_tracks). A pattern whose parts land in several layers becomes one pattern per layer
    (`<name>.<layer>`) played in its place: with shared seeds ("seeds" absent or "shared") that changes the order
    of random draws, so the render may differ (a notice says so). Raises SplitError on a key no layer owns."""
    skip, lead = set(skip), set(lead or ())
    L = {ly: {} for ly in LAYERS}
    notices = []
    for k, v in P.items():
        if _is_comment(k):
            L["brief"][k] = v
            continue
        own = TOP.get(k)
        if own is None and k not in ("tracks", "patterns"):
            raise SplitError(f"top-level key '{k}' has no owning layer (add it to engine/v2/layers.py TOP)")
        if own == TEMPO:
            L[tempo_layer][k] = v
            L["brief"].setdefault("proposed", {})[k] = v
        elif own == "form" and k == "arrangement":
            pass
        elif own:
            L[own][k] = copy.deepcopy(v)
    tracks = P.get("tracks", {})
    for t, tr in tracks.items():
        for k, v in tr.items():
            own = "palette" if _is_comment(k) else TRACK.get(k)
            if own is None:
                raise SplitError(f"tracks.{t}.{k} has no owning layer (add it to engine/v2/layers.py TRACK)")
            L[own].setdefault("tracks", {}).setdefault(t, {})[k] = copy.deepcopy(v)
        L["palette"].setdefault("tracks", {}).setdefault(t, {})  # palette defines every track
    # reorder palette tracks to the project's order
    L["palette"]["tracks"] = {t: L["palette"]["tracks"][t] for t in tracks}
    arr = P.get("arrangement", [])
    fills = {s["fill"]["pattern"] for s in arr if isinstance(s.get("fill"), dict) and s["fill"].get("pattern")}
    shared = P.get("seeds", "shared") != "per-track"
    rename = {}
    chart_of = {}
    for p, pat in P.get("patterns", {}).items():
        meta = {k: copy.deepcopy(v) for k, v in pat.items() if k in PATTERN_META or _is_comment(k)}
        groups = {}
        for t, part in pat.items():
            if t in meta:
                continue
            if t not in tracks:
                raise SplitError(f"pattern '{p}' uses unknown track '{t}'")
            ly = "groove" if p in fills else _part_layer(t, part, tracks[t], bass, skip, lead)
            groups.setdefault(ly, {})[t] = copy.deepcopy(part)
        if not groups:
            groups = {"parts": {}}
        order = list(groups)
        if len(order) > 1:
            names = [f"{p}.{ly}" for ly in order]
            rename[p] = names
            seq = [("groove" if p in fills else _part_layer(t, part, tracks[t], bass, skip, lead))
                   for t, part in pat.items() if t not in meta]
            runs = [x for i, x in enumerate(seq) if i == 0 or seq[i - 1] != x]
            contiguous = len(runs) == len(set(runs))
            if shared:
                notices.append(f"pattern '{p}' split into {', '.join(names)}"
                               + ("" if contiguous else " (its parts interleave layers)")
                               + ": with shared seeds the render may differ (random draws change order)")
        for ly in order:
            if ly in skip:
                notices.append(f"pattern '{p}': parts for {ly}, which the workflow skips")
            name = p if len(order) == 1 else f"{p}.{ly}"
            newpat = dict(meta, **groups[ly])
            if charts and "harmony" not in skip:
                # one chart per distinct chord string, named after the pattern (or pattern.track when the
                # pattern's chord parts disagree); a string already charted is referenced, not repeated
                cps = {t: pp["chords"] for t, pp in groups[ly].items()
                       if isinstance(pp, dict) and isinstance(pp.get("chords"), str) and "@" not in pp["chords"]}
                for t, s in cps.items():
                    if s not in chart_of:
                        cname = p if len(set(cps.values())) == 1 else f"{p}.{t}"
                        while cname in chart_of.values():
                            cname += "'"
                        chart_of[s] = cname
                        L["harmony"].setdefault("charts", {})[cname] = s
                    newpat[t] = dict(groups[ly][t], chords="@" + chart_of[s])
            L[ly].setdefault("patterns", {})[name] = newpat
    form_arr = []
    for sec in arr:
        s = {}
        nm = sec.get("name")
        for k, v in sec.items():
            if k == "play_as":  # a merge product (performance's section-scoped articulate), not a layer key
                notices.append(f"arrangement section '{nm}': play_as {v} dropped; the copies stay as patterns")
                continue
            own = "form" if _is_comment(k) else SECTION.get(k)
            if own is None:
                raise SplitError(f"arrangement section '{nm}': key '{k}' has no owning layer "
                                 "(add it to engine/v2/layers.py SECTION)")
            if own == "form":
                s[k] = copy.deepcopy(v)
            else:
                L[own].setdefault("sections", {}).setdefault(nm, {})[k] = copy.deepcopy(v)
                if own in skip:
                    notices.append(f"section '{nm}': '{k}' belongs to {own}, which the workflow skips")
        if "play" in s:
            s["play"] = [x for p in s["play"] for x in rename.get(p, [p])]
        form_arr.append(s)
    L["form"]["arrangement"] = form_arr
    return {ly: d for ly, d in L.items() if d}, notices
