"""The instrument bank (docs/V2.md section 8): third-party sampled instruments played through sfizz (SFZ) and
FluidSynth (SF2/SF3), with our own synths as the fallback.

Three files hold it (docs/MANUAL.md "Bank instruments"):
  engine/third_party.json   the LIBRARIES, each recorded once like every other third-party resource: licence (SPDX id,
                            where and when it was checked, attribution text), author, source page, direct links, size,
                            sha256 pinned per downloaded file (the list in engine/bank_files/<id>.json, read through
                            engine/manifest.py), and a "bank" block (format, title, quality rating per role)
  engine/bank.json          the allowed licences and the INSTRUMENT DEFINITIONS: a source (a library's SFZ or SF2 file,
                            or one of our synths), an articulation set and a processing preset
  engine/genres/<genre>/pool.json   a genre's POOL: the definitions it uses, the role each fills, genre overrides of the
                            preset, an optional own-synth fallback per role, and the instruments it still wants

A project plays a bank instrument like any other: `"inst": {"type": "bank", "def": "<definition>"}` (notes and
chords) or `"inst": {"type": "bankkit", "def": "<kit>", "piece": "snare"}` (step strings, one kit piece per track),
or by role through a pool: `"inst": {"type": "bank", "genre": "<genre>", "role": "piano"}`. A role filled by an
own-synth definition renders as that synth.

Rendering: every bank track renders in a fresh child process (`python3 bank.py _player job.json out.npy`): sfizz keeps
one random generator per process (round robins by lorand, random offsets), so a fresh process is what makes a render
bit-identical from one run to the next, whatever was rendered before it in the same process.

Libraries live in $SPECTRE_BANK (default <$SPECTRE_CACHE>/bank, i.e. ~/.cache/spectre/bank), never in the repo; a
missing one is downloaded on demand when a render needs it (`SPECTRE_BANK_OFFLINE=1` turns that off), verified
against the pinned sha256. tools/engine_assets.py `bank ...` installs, trims and checks the bank; tools/librarian.py
stages, measures and rates candidates.
"""
import ctypes
import ctypes.util
import fnmatch
import glob
import hashlib
import json
import os
import re
import subprocess
import sys
import tempfile
import time

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(HERE)
MANIFEST = os.path.join(HERE, "third_party.json")
CATALOGUE = os.path.join(HERE, "bank.json")
SR = 44100  # engine/instruments.py SR (not imported: the player child process stays light)


def cache_root():
    return os.path.expanduser(os.environ.get("SPECTRE_CACHE", "~/.cache/spectre"))


def bank_root():
    return os.path.expanduser(os.environ.get("SPECTRE_BANK", os.path.join(cache_root(), "bank")))


def genres_root():
    """engine/genres (the pools); SPECTRE_GENRES_DIR points elsewhere (tests, examples/bank-test/genres)."""
    return os.path.expanduser(os.environ.get("SPECTRE_GENRES_DIR", os.path.join(HERE, "genres")))


# ------------------------------------------------------------------ the data model

PRESET_KEYS = {"gain_db", "transpose", "tune_hz", "cents", "velocity", "fx", "pedal", "hold_s", "legato_ms",
               "articulation"}
FORMATS = {"sfz": "sfizz", "sf2": "fluidsynth", "sf3": "fluidsynth"}
IR_FORMATS = ("wav", "mat")  # impulse-response libraries: no player, the mix convolves with them (load_ir)
IR_PRESET_KEYS = {"gain_db", "length_s", "start_ms", "fade_ms"}
PLAYERS = ("sfizz", "fluidsynth")
TRACK_TYPES = ("bank", "bankkit")


def load_manifest():
    import manifest  # bank libraries' file lists live in engine/bank_files/ (engine/manifest.py)
    return manifest.load(MANIFEST)


def load_catalogue():
    return json.load(open(CATALOGUE, encoding="utf-8"))


def libraries(m=None):
    """{id: resource} of the bank libraries in engine/third_party.json (the entries with a "bank" block)."""
    m = m or load_manifest()
    return {r["id"]: r for r in m["resources"] if r.get("bank")}


def definitions(cat=None):
    return (cat or load_catalogue())["instruments"]


def pool_path(genre):
    return os.path.join(genres_root(), genre, "pool.json")


def load_pool(genre):
    p = pool_path(genre)
    if not os.path.isfile(p):
        raise ValueError(f"genre '{genre}' has no pool ({p})")
    return json.load(open(p, encoding="utf-8"))


def pool_genres():
    root = genres_root()
    return sorted(g for g in os.listdir(root) if os.path.isfile(os.path.join(root, g, "pool.json"))) \
        if os.path.isdir(root) else []


def note_number(v):
    """A MIDI note from 60, "C4" or "C#3" (C4 = 60, as in engine/hand.py)."""
    if isinstance(v, (int, float)):
        return int(v)
    m = re.fullmatch(r"([A-Ga-g])([#b]?)(-?\d+)", str(v).strip())
    if not m:
        raise ValueError(f"not a note: {v!r}")
    pc = {"c": 0, "d": 2, "e": 4, "f": 5, "g": 7, "a": 9, "b": 11}[m.group(1).lower()]
    pc += {"#": 1, "b": -1, "": 0}[m.group(2)]
    return 12 * (int(m.group(3)) + 1) + pc


# ------------------------------------------------------------------ licences

def licence_verdict(lib, cat=None):
    """-> (allowed, reason, terms) for a library. Allowed only when its SPDX id is on engine/bank.json's list of
    allowed licences: never a non-commercial licence, and a licence whose terms are unclear (not on the list, or not
    recorded) counts as not allowed (docs/V2.md 8.2 and section 12)."""
    allowed = (cat or load_catalogue())["licences"]["allowed"]
    lic = lib.get("licence") or {}
    spdx = str(lic.get("spdx") or "").strip()
    name = str(lic.get("name") or "")
    if re.search(r"(^|[-_ ])NC([-_ ]|$)|non-?commercial", f"{spdx} {name}", re.I):
        return False, f"non-commercial licence ({spdx or name}): never allowed", None
    if not spdx:
        return False, "licence not recorded as an SPDX id: unclear terms count as not allowed", None
    if spdx not in allowed:
        return False, f"licence {spdx} is not on the allowed list in engine/bank.json: unclear terms count as not " \
                      "allowed (adding a licence there is the owner's decision)", None
    terms = dict(allowed[spdx])
    if lic.get("redistribute") is False:  # the source page may forbid repackaging even under an open licence
        terms["redistribute"] = False
    return True, "", terms


def attribution_needed(lib, cat=None):
    ok, _, terms = licence_verdict(lib, cat)
    return bool(ok and terms.get("attribution"))


def may_mirror(lib, cat=None):
    """The private mirror may hold a library only where its licence allows redistribution (docs/V2.md section 12)."""
    ok, _, terms = licence_verdict(lib, cat)
    return bool(ok and terms.get("redistribute"))


# ------------------------------------------------------------------ validation

_ISO = re.compile(r"\d{4}-\d{2}-\d{2}$")


def library_problems(lib, cat=None):
    out = []
    lid = lib.get("id", "?")
    ok, why, terms = licence_verdict(lib, cat)
    if not ok:
        out.append(f"library {lid}: {why}")
    lic = lib.get("licence") or {}
    if not str(lic.get("checked_on", "")).startswith("http"):
        out.append(f"library {lid}: licence.checked_on must be the URL of the source page the licence was read on")
    if not _ISO.match(str(lic.get("checked", ""))):
        out.append(f"library {lid}: licence.checked must be the date it was checked (YYYY-MM-DD)")
    if ok and terms.get("attribution") and not lic.get("attribution"):
        out.append(f"library {lid}: {lic.get('spdx')} requires attribution: record the credit line in licence.attribution")
    for k in ("author", "page", "size", "root", "path", "search_hint"):
        if not lib.get(k):
            out.append(f"library {lid}: missing {k}")
    if lib.get("root") not in (None, "bank"):
        out.append(f"library {lid}: root must be \"bank\"")
    b = lib.get("bank") or {}
    if b.get("format") not in FORMATS and b.get("format") not in IR_FORMATS:
        out.append(f"library {lid}: bank.format must be one of {sorted(FORMATS)} (instruments) or {sorted(IR_FORMATS)} "
                   "(impulse responses)")
    if not b.get("title"):
        out.append(f"library {lid}: bank.title missing (the name the credits print)")
    k = lib.get("kind")
    if k == "files":
        for f in lib.get("files") or []:
            if not (f.get("path") and f.get("url") and isinstance(f.get("size"), int)
                    and re.fullmatch(r"[0-9a-f]{64}", str(f.get("sha256", "")))):
                out.append(f"library {lid}: file {f.get('path')!r} needs path, url, size and a pinned sha256")
                break
            if not f["path"].startswith(lib.get("path", "\0") + "/"):
                out.append(f"library {lid}: file {f['path']!r} is not under the library's path {lib.get('path')!r}")
                break
        if not lib.get("files"):
            out.append(f"library {lid}: no files")
    elif k in ("zip", "tar"):
        if not (lib.get("url") and isinstance(lib.get("size"), int) and re.fullmatch(r"[0-9a-f]{64}", str(lib.get("sha256", "")))):
            out.append(f"library {lid}: an archive needs url, size and a pinned sha256")
        if not (lib.get("unpack") or {}).get("top"):
            out.append(f"library {lid}: an archive needs unpack.top (its top folder)")
    else:
        out.append(f"library {lid}: kind must be files, zip or tar")
    for role, r in (b.get("ratings") or {}).items():
        if r.get("verdict") not in (None, "positive", "weak", "negative"):
            out.append(f"library {lid}: rating {role}: verdict must be positive, weak or negative")
    return out


def _synth_types():
    import instruments as I  # noqa: F401  (heavy: only for validation)
    return set(I.DRUMS) | set(I.TONAL) | set(I.MONO) | set(I.TEXTURES)


def definition_problems(did, d, libs, cat=None, synth_types=None):
    out = []
    if "synth" in d:
        s = d["synth"]
        st = synth_types if synth_types is not None else _synth_types()
        if d.get("kind") == "kit":  # an own-synth kit: one engine drum per piece
            pcs = s.get("pieces") if isinstance(s, dict) else None
            if not pcs:
                return [f"definition {did}: an own-synth kit needs synth.pieces {{piece: instrument dict}}"]
            for pn, pi in pcs.items():
                if not isinstance(pi, dict) or pi.get("type") not in st or pi.get("type") in TRACK_TYPES:
                    out.append(f"definition {did}: piece {pn} is not an engine instrument")
            return out
        if not isinstance(s, dict) or not s.get("type"):
            return [f"definition {did}: synth needs an instrument dict with a type"]
        if s["type"] not in st or s["type"] in TRACK_TYPES:
            out.append(f"definition {did}: synth type '{s['type']}' is not an engine instrument")
        return out
    lib = libs.get(d.get("library"))
    if lib is None:
        return [f"definition {did}: library '{d.get('library')}' is not a bank library in engine/third_party.json"]
    ok, why, _ = licence_verdict(lib, cat)
    if not ok:
        out.append(f"definition {did}: {why}")
    fmt = (lib.get("bank") or {}).get("format")
    if d.get("kind") == "ir":  # an impulse response: one file (mono, or stereo), or `file` (left) and `right`
        if fmt not in IR_FORMATS:
            out.append(f"definition {did}: an impulse response needs a library of format {' or '.join(IR_FORMATS)}")
        names = {f["path"] for f in lib.get("files") or []} if lib.get("kind") == "files" else None
        for k in ("file", "right"):
            f = d.get(k)
            if k == "file" and not f:
                out.append(f"definition {did}: file (the impulse response inside the library) missing")
            elif f and os.path.splitext(f)[1].lower() not in (".wav", ".flac", ".aif", ".aiff", ".mat"):
                out.append(f"definition {did}: {k} must be a wav, flac, aif or mat file")
            elif f and names is not None and lib["path"] + "/" + f not in names:
                out.append(f"definition {did}: {k} {f!r} is not one of {lib['id']}'s files")
        bad = set(d.get("preset") or {}) - IR_PRESET_KEYS
        if bad:
            out.append(f"definition {did}: unknown preset keys {sorted(bad)} (an impulse response knows: {sorted(IR_PRESET_KEYS)})")
        return out
    player = d.get("player") or FORMATS.get(fmt)
    if player not in PLAYERS:
        out.append(f"definition {did}: player must be sfizz or fluidsynth")
    if not d.get("file"):
        out.append(f"definition {did}: file (the .sfz/.sf2 inside the library) missing")
    elif lib.get("kind") == "files":
        want = lib["path"] + "/" + d["file"]
        if want not in {f["path"] for f in lib["files"]}:
            out.append(f"definition {did}: file {d['file']!r} is not one of {lib['id']}'s files")
        need = files_needed(d, lib)
        if want not in {f["path"] for f in need}:
            out.append(f"definition {did}: its files patterns leave out its own file")
    kind = d.get("kind", "tonal")
    if kind not in ("tonal", "kit"):
        out.append(f"definition {did}: kind must be tonal, kit or ir")
    if d.get("parts"):  # an ensemble split by key (render_track): parts are plain tonal definitions of this library
        defs = definitions()
        for part in d["parts"]:
            pd = defs.get(part.get("def"))
            if pd is None or pd.get("library") != d.get("library") or pd.get("parts") or pd.get("kind", "tonal") != "tonal":
                out.append(f"definition {did}: part {part.get('def')!r} must be a tonal definition of the same library, "
                           "without parts of its own")
            try:
                lo, hi = (note_number(x) for x in part["range"])
                if lo > hi:
                    raise ValueError("range runs downwards")
            except (KeyError, TypeError, ValueError) as e:
                out.append(f"definition {did}: part {part.get('def')!r}: range [low, high] needed ({e})")
        if kind != "tonal":
            out.append(f"definition {did}: parts need kind tonal")
    if kind == "kit":
        if not d.get("pieces"):
            out.append(f"definition {did}: a kit needs pieces")
        for pn, pc in (d.get("pieces") or {}).items():
            try:
                note_number(pc["note"])
                for a in (pc.get("articulations") or {}).values():
                    note_number(a)
            except (KeyError, ValueError) as e:
                out.append(f"definition {did}: piece {pn}: {e}")
    for an, a in (d.get("articulations") or {}).items():
        keys = set(a) - {"hold"}
        if len(keys) != 1 or not keys <= {"keyswitch", "program", "cc"}:
            out.append(f"definition {did}: articulation {an} needs one of keyswitch, program or cc")
        elif "keyswitch" in a:
            try:
                note_number(a["keyswitch"])
            except ValueError as e:
                out.append(f"definition {did}: articulation {an}: {e}")
    art = (d.get("preset") or {}).get("articulation")
    if art and art not in (d.get("articulations") or {}):
        out.append(f"definition {did}: default articulation {art!r} is not in its articulation set")
    bad = set(d.get("preset") or {}) - PRESET_KEYS
    if bad:
        out.append(f"definition {did}: unknown preset keys {sorted(bad)} (known: {sorted(PRESET_KEYS)})")
    return out


def pool_problems(genre, pool, defs, libs, cat=None):
    """Errors in a pool; warnings (unrated instruments) come back separately: -> (errors, warnings)."""
    err, warn = [], []
    if pool.get("genre") != genre:
        err.append(f"pool {genre}: \"genre\" says {pool.get('genre')!r}")
    seen = set()
    for i, e in enumerate(pool.get("instruments") or []):
        where = f"pool {genre} #{i + 1}"
        role, did = e.get("role"), e.get("def")
        if not role or not did:
            err.append(f"{where}: needs role and def")
            continue
        if role in seen:
            err.append(f"{where}: role {role} filled twice")
        seen.add(role)
        for key in ("def", "fallback"):
            x = e.get(key)
            if x is None:
                continue
            d = defs.get(x)
            if d is None:
                err.append(f"{where}: {key} '{x}' is not a bank definition (engine/bank.json)")
                continue
            if d.get("test") and not pool.get("test"):
                err.append(f"{where}: '{x}' is a test definition")
            if key == "fallback" and "synth" not in d:
                err.append(f"{where}: fallback '{x}' must be an own-synth definition")
            if "library" in d:
                lib = libs.get(d["library"])
                ok, why, _ = licence_verdict(lib, cat) if lib else (False, "library missing", None)
                if not ok:
                    err.append(f"{where}: '{x}' uses {d['library']}: {why}")
                elif key == "def":
                    r = ((lib.get("bank") or {}).get("ratings") or {}).get(role) or {}
                    if r.get("verdict") != "positive":
                        warn.append(f"{where}: '{x}' has no positive rating for role {role} yet (librarian, docs/V2.md 8.4)")
        bad = set(e.get("override") or {}) - PRESET_KEYS - IR_PRESET_KEYS - {"synth"}  # synth: merged into an own-synth def
        if bad:
            err.append(f"{where}: unknown override keys {sorted(bad)}")
    for w in pool.get("wanted") or []:
        if w.get("why") not in ("missing", "weak") or not w.get("role"):
            err.append(f"pool {genre}: wanted entries need a role and why (missing or weak)")
    return err, warn


def validate(include_pools=True):
    """Every problem in the bank: -> (errors, warnings)."""
    m, cat = load_manifest(), load_catalogue()
    libs, defs = libraries(m), definitions(cat)
    err, warn = [], []
    for spdx, t in cat["licences"]["allowed"].items():
        if re.search(r"(^|-)NC(-|$)", spdx):
            err.append(f"engine/bank.json: {spdx} is non-commercial and can never be allowed")
        if not {"attribution", "redistribute", "url"} <= set(t):
            err.append(f"engine/bank.json: licence {spdx} needs attribution, redistribute and url")
    for lib in libs.values():
        err += library_problems(lib, cat)
    st = _synth_types()
    for did, d in defs.items():
        err += definition_problems(did, d, libs, cat, st)
    if include_pools:
        for g in pool_genres():
            try:
                e, w = pool_problems(g, load_pool(g), defs, libs, cat)
            except ValueError as ex:
                e, w = [str(ex)], []
            err += e
            warn += w
    return err, warn


# ------------------------------------------------------------------ resolving a track's instrument

def files_needed(d, lib):
    """The library files a definition needs: all of them, or those its "files" patterns (relative to the library's
    folder) match."""
    if lib.get("kind") != "files":
        return []
    pats = d.get("files")
    if not pats and d.get("kind") == "ir":
        pats = [glob.escape(f) for f in (d.get("file"), d.get("right")) if f]
    if not pats:
        return list(lib["files"])
    base = lib["path"] + "/"
    return [f for f in lib["files"] if any(fnmatch.fnmatchcase(f["path"][len(base):], p) for p in pats)]


def pool_entry(genre, role=None, did=None):
    pool = load_pool(genre)
    for e in pool.get("instruments") or []:
        if (role is not None and e.get("role") == role) or (role is None and e.get("def") == did):
            return e
    raise ValueError(f"pool {genre} has no " + (f"role '{role}'" if role is not None else f"instrument '{did}'"))


def resolve_inst(inst, project_genre=None):
    """A track's bank inst -> (definition id, definition, pool entry or None). A role is looked up in the genre's pool
    (`genre`, else the project's "genre"); a def with a `genre` takes that pool's override for it."""
    defs = definitions()
    genre = inst.get("genre") or (project_genre if inst.get("role") else None)
    entry = None
    if inst.get("role"):
        if not genre:
            raise ValueError("a bank inst with a role needs a genre (inst \"genre\" or the project's \"genre\")")
        entry = pool_entry(genre, role=inst["role"])
        did = entry["def"]
        if inst.get("def") and inst["def"] != did:
            raise ValueError(f"role '{inst['role']}' of pool {genre} is '{did}', not '{inst['def']}'")
    else:
        did = inst.get("def")
        if not did:
            raise ValueError("a bank inst needs \"def\" (a definition in engine/bank.json) or \"role\" (with a genre)")
        if genre:
            entry = pool_entry(genre, did=did)
    if did not in defs:
        raise ValueError(f"'{did}' is not a bank definition (engine/bank.json)")
    return did, defs[did], entry


def effective_preset(d, entry, inst, measured_preset=None):
    """definition preset <- the measured preset (engine 2) <- pool override <- the track's own inst keys."""
    p = dict(d.get("preset") or {})
    p.update(measured_preset or {})
    p.update((entry or {}).get("override") or {})
    for k in PRESET_KEYS:
        if k in inst:
            p[k] = inst[k]
    return p


def prepare_project(P):
    """studio.performed's step: bank insts resolved. A role or def that is an own-synth definition becomes that synth
    (the inst's own keys on top); a sampled one keeps type bank/bankkit with its definition named. A project without
    a bank track is returned as it is."""
    engine = int(P.get("engine") or 1)

    def walk(inst):
        if not isinstance(inst, dict) or inst.get("type") not in TRACK_TYPES:
            return inst
        did, d, entry = resolve_inst(inst, P.get("genre"))
        extra = {k: v for k, v in inst.items() if k not in ("type", "def", "genre", "role")}
        if "synth" in d:
            if d.get("kind") == "kit":
                if inst["type"] != "bankkit":
                    raise ValueError(f"'{did}' is a kit: play it with type bankkit and a piece")
                pcs = d["synth"]["pieces"]
                if inst.get("piece") not in pcs:
                    raise ValueError(f"kit '{did}' needs \"piece\", one of {sorted(pcs)}")
                s = dict(pcs[inst["piece"]])
                s.update({k: v for k, v in extra.items() if k not in PRESET_KEYS and k != "piece"})
                return s
            if inst["type"] == "bankkit":
                raise ValueError(f"'{did}' is not a kit: play it with type bank")
            s = dict(d["synth"])
            s.update(((entry or {}).get("override") or {}).get("synth") or {})
            s.update({k: v for k, v in extra.items() if k not in PRESET_KEYS})
            return s
        kind = d.get("kind", "tonal")
        if kind == "ir":
            raise ValueError(f"'{did}' is an impulse response: use it in a return or fx of type \"ir\", not as an instrument")
        if inst["type"] == "bank" and kind == "kit":
            raise ValueError(f"'{did}' is a kit: play it with type bankkit and a piece")
        if inst["type"] == "bankkit" and kind != "kit":
            raise ValueError(f"'{did}' is not a kit: play it with type bank")
        if inst["type"] == "bankkit" and inst.get("piece") not in (d.get("pieces") or {}):
            raise ValueError(f"bankkit '{did}' needs \"piece\", one of {sorted(d.get('pieces') or {})}")
        out = dict(extra, type=inst["type"])
        out["def"] = did
        if engine >= 2:  # the measured corrections (engine/bank_measured): a project on engine 1 keeps its sound
            out["_preset"] = effective_preset(d, entry, inst, (measured(did) or {}).get("preset"))
            fix = _fix_of(did)
            if fix:
                out["_preset"]["_fix"] = fix
            parts = {pt["def"]: _fix_of(pt["def"]) for pt in d.get("parts") or []}
            if any(parts.values()):
                out["_preset"]["_parts_fix"] = {k: v for k, v in parts.items() if v}
        else:
            out["_preset"] = effective_preset(d, entry, inst)
        out["_genre"] = (inst.get("genre") or (P.get("genre") if inst.get("role") else None))
        return out

    hit = False
    for tr in P.get("tracks", {}).values():
        for i in [tr.get("inst")] + [L.get("inst") for L in tr.get("layers") or []]:
            if isinstance(i, dict) and i.get("type") in TRACK_TYPES:
                hit = True
    if not hit:
        return P
    tracks = {}
    for name, tr in P["tracks"].items():
        tr2 = dict(tr)
        try:
            if tr.get("inst"):
                tr2["inst"] = walk(tr["inst"])
            if tr.get("layers"):
                tr2["layers"] = [dict(L, inst=walk(L.get("inst"))) for L in tr["layers"]]
        except ValueError as e:
            raise ValueError(f"track '{name}': {e}") from None
        tracks[name] = tr2
    return dict(P, tracks=tracks)


def levels_digest(did, engine=2):
    """A short digest of the measured levels a definition plays with (its and its parts' "volume" steps and "preset"
    in engine/bank_measured), or None when it has none (or the project is on engine 1, which doesn't apply them). Two
    renders with different digests play the same notes at different levels."""
    if engine < 2:
        return None
    ids = [did] + [pt["def"] for pt in (definitions().get(did) or {}).get("parts") or []]
    m = {i: {k: v for k, v in (measured(i) or {}).items() if k in ("volume", "preset") and v} for i in ids}
    m = {i: v for i, v in m.items() if v}
    return hashlib.sha1(json.dumps(m, sort_keys=True).encode()).hexdigest()[:10] if m else None


def used(P):
    """The sampled definitions and libraries a project plays: [{track, def, library}] (after prepare_project), with
    "levels" (levels_digest) for an instrument that plays with measured levels."""
    out = []
    engine = int(P.get("engine", 1) or 1)
    for name, tr in P.get("tracks", {}).items():
        if tr.get("mute"):
            continue
        for i in [tr.get("inst")] + [L.get("inst") for L in tr.get("layers") or [] if not L.get("mute")]:
            if isinstance(i, dict) and i.get("type") in TRACK_TYPES:
                d = definitions().get(i["def"]) or {}
                out.append(dict(track=name, **{"def": i["def"]}, library=d.get("library")))
                dg = levels_digest(i["def"], engine)
                if dg:
                    out[-1]["levels"] = dg
    for where, did in ir_uses(P):
        out.append(dict(track=where, **{"def": did}, library=(definitions().get(did) or {}).get("library")))
    return out


# ------------------------------------------------------------------ impulse responses (convolution reverbs, cabinets)

def ir_uses(P):
    """The impulse-response definitions a project names: [(where, definition id)], from returns of type "ir"
    (mix.returns) and "ir" fx on tracks, layers, buses and returns."""
    out = []

    def one(where, cfg):
        if isinstance(cfg, dict) and cfg.get("type") == "ir":
            try:
                did, d, _ = resolve_ir(cfg, P.get("genre"))
            except ValueError:
                return
            out.append((where, did))

    def chain(where, fx):
        for f in fx or []:
            one(where, f)
    mix = P.get("mix") or {}
    for rn, cfg in (mix.get("returns") or {}).items():
        one(f"return:{rn}", cfg)
        chain(f"return:{rn}", (cfg or {}).get("fx"))
    for name, tr in (P.get("tracks") or {}).items():
        if not tr.get("mute"):
            chain(name, tr.get("fx"))
            for L in tr.get("layers") or []:
                chain(name, L.get("fx"))
    for bn, b in (P.get("buses") or {}).items():
        chain(f"bus:{bn}", (b or {}).get("fx"))
    return out


def resolve_ir(cfg, project_genre=None):
    """A return's or fx's `"ir"` -> (definition id, definition, pool entry or None). `ir` names an impulse-response
    definition; `role` (with `genre`, else the project's "genre") looks one up in the genre's pool."""
    defs = definitions()
    entry = None
    if cfg.get("role"):
        genre = cfg.get("genre") or project_genre
        if not genre:
            raise ValueError("an ir with a role needs a genre (\"genre\" beside it, or the project's \"genre\")")
        entry = pool_entry(genre, role=cfg["role"])
        did = entry["def"]
    else:
        did = cfg.get("ir")
        if not did:
            raise ValueError("type ir needs \"ir\" (an impulse-response definition in engine/bank.json) or \"role\"")
    d = defs.get(did)
    if d is None:
        raise ValueError(f"'{did}' is not a bank definition (engine/bank.json)")
    if d.get("kind") != "ir":
        raise ValueError(f"'{did}' is not an impulse response (kind ir)")
    return did, d, entry


def _read_ir_file(path):
    """One impulse-response file -> (float64 array (channels, n), sample rate). A .mat file is the Aachen AIR
    database's layout: the response in `h_air`, its rate in `air_info.fs`."""
    if path.lower().endswith(".mat"):
        import scipy.io as sio
        m = sio.loadmat(path, squeeze_me=True, struct_as_record=False)
        return np.atleast_2d(np.asarray(m["h_air"], dtype=np.float64)), int(m["air_info"].fs)
    import soundfile as sf
    y, sr = sf.read(path, dtype="float64", always_2d=True)
    return y.T, int(sr)


_IR_CACHE = {}


def load_ir(did, d=None, preset=None):
    """An impulse-response definition -> float32 (2, n) at the engine's rate, ready to convolve with: the leading
    silence before the direct sound removed (`start_ms` keeps it: the room's own pre-delay), cut to `length_s` with a
    `fade_ms` fade-out, and scaled so each channel has unit energy (white noise comes back at the level it went in),
    then `gain_db`. Mono files feed both sides; `right` names a second file for the right channel."""
    d = d or definitions()[did]
    p = dict(d.get("preset") or {})
    p.update(preset or {})
    key = (did, json.dumps(p, sort_keys=True))
    if key in _IR_CACHE:
        return _IR_CACHE[key]
    lib = libraries()[d["library"]]
    ensure(did, d, lib)
    chans = []
    for f in (d["file"], d.get("right")):
        if not f:
            continue
        y, sr = _read_ir_file(os.path.join(library_dir(lib), f))
        if sr != SR:
            from scipy.signal import resample_poly
            y = resample_poly(y, SR, sr, axis=1)
        chans += list(y)
    if len(chans) == 1:
        chans = chans * 2
    n = max(len(c) for c in chans[:2])
    h = np.zeros((2, n))
    for i, c in enumerate(chans[:2]):
        h[i, :len(c)] = c
    if "start_ms" in p:
        a = int(float(p["start_ms"]) / 1000 * SR)
    else:  # the direct sound: the first sample within 20 dB of the peak, less 1 ms
        a = max(0, int(np.argmax(np.abs(h).max(axis=0) >= 0.1 * np.abs(h).max())) - SR // 1000)
    h = h[:, a:]
    if p.get("length_s"):
        h = h[:, :max(1, int(float(p["length_s"]) * SR))]
    k = min(h.shape[1], max(1, int(float(p.get("fade_ms", 50)) / 1000 * SR)))
    h[:, -k:] *= np.linspace(1.0, 0.0, k)
    h /= np.sqrt((h ** 2).sum(axis=1, keepdims=True)) + 1e-20
    h = (h * 10 ** (float(p.get("gain_db", 0)) / 20)).astype(np.float32)
    _IR_CACHE[key] = h
    return h


def convolve_ir(x, did, d=None, preset=None):
    """Stereo (2, n) convolved with the definition's impulse response, the same length as the input (the tail past
    the end is cut, as for every other return). Deterministic."""
    from scipy.signal import oaconvolve
    h = load_ir(did, d, preset)
    n = x.shape[1]
    return np.stack([oaconvolve(x[i].astype(np.float64), h[i].astype(np.float64))[:n] for i in range(2)]).astype(np.float32)


# ------------------------------------------------------------------ storage hooks used by a render

def library_dir(lib):
    return os.path.join(bank_root(), lib["path"])


def installed(d, lib):
    """Every file the definition needs is on disk (size checked; `engine_assets.py bank status --verify` checks sha256)."""
    if lib.get("kind") == "files":
        return all(os.path.isfile(os.path.join(bank_root(), f["path"]))
                   and os.path.getsize(os.path.join(bank_root(), f["path"])) == f["size"] for f in files_needed(d, lib))
    return all(os.path.isfile(os.path.join(library_dir(lib), f)) for f in (d["file"], d.get("right")) if f)


def touch(lib):
    """Least-recently-used bookkeeping: a marker file's mtime per library (no shared state file to race on)."""
    p = os.path.join(library_dir(lib), ".last_used")
    try:
        os.makedirs(os.path.dirname(p), exist_ok=True)
        with open(p, "a"):
            os.utime(p, None)
    except OSError:
        pass


def ensure(did, d, lib):
    """Install a definition's files if they are missing (a trimmed instrument is fetched again on demand)."""
    if installed(d, lib):
        touch(lib)
        return
    if os.environ.get("SPECTRE_BANK_OFFLINE") == "1":
        raise RuntimeError(f"bank instrument '{did}' is not installed and SPECTRE_BANK_OFFLINE=1: run "
                           f"`python3 tools/engine_assets.py bank install --def {did}`")
    sys.path.insert(0, os.path.join(REPO, "tools"))
    import bank_assets as BA
    print(f"bank: '{did}' is not installed: fetching {lib['id']} on demand", file=sys.stderr)
    if not BA.install_definition(did):
        raise RuntimeError(f"bank instrument '{did}' could not be installed (see above); the render stops rather "
                           "than play another instrument")
    touch(lib)


# ------------------------------------------------------------------ note events -> MIDI messages

_ORDER = {"prog": 0, "cc": 1, "pw": 1, "ks_off": 2, "off": 3, "ks_on": 4, "on": 5}

# Pitch articulations on a tonal bank instrument, played with the pitch wheel (one wheel per track: it moves every
# note sounding at that moment, so they suit a single line). Names as on `sax`: `g-2`, `g+1`, `g=C5` a grace note
# (the note starts at that pitch and moves to its own after PITCH["grace_s"], a hammer-on, pull-off or slide on the
# same pick); `scoop`, `scoop-2` start below and rise (fast); `bend`, `bend-2` a string bend up into the note (picked
# below, bent up); `fall`, `fall-3` and `doit`, `doit+2` leave the end; `vib`, `vib+30` vibrato (depth in cents),
# `vib+30@0.4` starting 0.4 s into the note, `vib@40%` after 40% of the note, `vib+30@0.4~0.3` blooming to its depth
# over 0.3 s (a track's `vib_onset` and `vib_bloom` give the defaults for its plain `vib`: retro 030 G7, pop_rock R2
# asks for the onset after a third of a held note). The moves take a length of their own in the same form: `scoop~0.04`,
# `scoop-0.5~0.04` rises in 0.04 s (default PITCH["scoop_s"]); `bend-2~0.08` bends in 0.08 s, `bend-2@0.05~0.08` after
# 0.05 s on the picked pitch (defaults bend_s, bend_wait_s; `@40%` of the note also works); `fall-3~0.1`, `doit~0.1`
# leave the end over 0.1 s (at most half the note). Seconds; retro 030 G11: a whole-tone bend on a 1.2 s note read
# -15 to -18 cents in the mean because its 0.18 s could not be shortened.
# Every time and depth here is hand-tuned [H]: no measurement of jazz-guitar bends or vibrato was found.
PITCH = {"grace_s": 0.06, "grace_move_s": 0.012, "scoop_s": 0.08, "scoop": -1.0, "bend_wait_s": 0.03,
         "bend_s": 0.15, "bend": -1.0, "fall_s": 0.25, "fall": -5.0, "doit": 5.0, "vib_cents": 20.0,
         "vib_hz": 5.5, "vib_delay_s": 0.12, "vib_fade_s": 0.1, "step_s": 0.005}
_PITCH_ART = re.compile(r"^(?:(vib)([+\-]?\d*\.?\d*(?:@\d*\.?\d+%?)?(?:~\d*\.?\d+)?)"
                        r"|(scoop|fall|doit)((?:[+\-]\d*\.?\d+)?(?:~\d*\.?\d+)?)"
                        r"|(bend)((?:[+\-]\d*\.?\d+)?(?:@\d*\.?\d+%?)?(?:~\d*\.?\d+)?)"
                        r"|(g)((?:[+\-]\d*\.?\d+|=[^@~\s]+)?))$")
_PITCH_NAME = re.compile(r"^(vib|scoop|bend|fall|doit|g)(?![a-z])")   # a token that means a pitch move (validate)
_VIB = re.compile(r"^([+\-]?\d*\.?\d*)(?:@(\d*\.?\d+)(%?))?(?:~(\d*\.?\d+))?$")
_MOVE = re.compile(r"^([+\-]\d*\.?\d+)?(?:@(\d*\.?\d+)(%?))?(?:~(\d*\.?\d+))?$")


def _onset_s(v, dur):
    """An onset as seconds: a number of seconds, or "40%" of the note's length."""
    if isinstance(v, str) and v.strip().endswith("%"):
        return float(v.strip()[:-1]) / 100 * dur
    return float(v)


def vib_spec(v, dur, onset=None, bloom=None):
    """A `vib` token's value (True, "+30", "+30@0.4", "@40%~0.3") on a note of `dur` s -> (depth cents, onset s,
    bloom s); `onset` and `bloom` are the track's defaults (vib_onset, vib_bloom), the PITCH constants under them."""
    P = PITCH
    m = _VIB.match(v) if isinstance(v, str) else None
    dep = float(m.group(1)) if m and m.group(1) not in ("", "+", "-") else P["vib_cents"]
    if m and m.group(2):
        on = _onset_s(m.group(2) + m.group(3), dur)
    else:
        on = _onset_s(onset, dur) if onset is not None else P["vib_delay_s"]
    bl = float(m.group(4)) if m and m.group(4) else (float(bloom) if bloom is not None else P["vib_fade_s"])
    return dep, on, max(bl, 1e-3)


def pitch_arts(art):
    """The pitch articulations of a note's articulation list -> {name: value or True}; other names are left out."""
    out = {}
    for a in art or []:
        m = _PITCH_ART.match(a.strip())
        if m:
            i = next(j for j in (1, 3, 5, 7) if m.group(j))
            out[m.group(i)] = m.group(i + 1) or True
    return out


def pitch_art_problem(a):
    """None, or why the articulation `a` names a pitch move (vib, scoop, bend, fall, doit, g) the wheel cannot play
    (an unknown suffix: `scoop-1@0.1`, `scoop~fast`); validate reports it (a bad token was ignored with a warning)."""
    a = a.strip()
    if not _PITCH_NAME.match(a) or _PITCH_ART.match(a):
        return None
    return (f"articulation '{a}' is not a pitch move the bank plays: vib[+cents][@s|@%][~s], scoop|fall|doit[-+semis]"
            f"[~s], bend[-+semis][@s|@%][~s], g-2 / g=C5")


def move_spec(name, v, dur):
    """A scoop / bend / fall / doit token's value (True, "-2", "-2~0.08", "@0.05~0.1") on a note of `dur` s ->
    (semitones, start s, length s): the start is when a scoop or bend begins to move (bend: after bend_wait_s), the
    length how long the move takes (fall and doit: at most half the note)."""
    P = PITCH
    m = _MOVE.match(v) if isinstance(v, str) else None
    semis = float(m.group(1)) if m and m.group(1) else P[name]
    start = 0.0
    if name == "bend":
        start = _onset_s(m.group(2) + m.group(3), dur) if m and m.group(2) else P["bend_wait_s"]
    dflt = {"scoop": P["scoop_s"], "bend": P["bend_s"]}.get(name, P["fall_s"])
    ln = float(m.group(4)) if m and m.group(4) else dflt
    if name in ("fall", "doit"):
        ln = min(ln, dur / 2)
    return semis, start, max(ln, 1e-3)


def _semis(v, default, base=None):
    if v is True or v in (None, ""):
        return float(default)
    if isinstance(v, str) and v.startswith("="):
        return float(note_number(v[1:]) - base)
    return float(v)


def pitch_curve(pa, k, dur, vib=None):
    """(times from the note's start in s, semitones off the note) for a note's pitch articulations, or None. `vib`:
    the track's {"onset", "bloom"} for a plain `vib`."""
    if not pa:
        return None
    P = PITCH
    t = np.arange(0.0, dur + 1e-9, P["step_s"])
    y = np.zeros_like(t)
    rc = lambda x: 0.5 - 0.5 * np.cos(np.pi * np.clip(x, 0.0, 1.0))
    if "g" in pa:
        g = _semis(pa["g"], -1, k)
        y += g * (1 - rc((t - P["grace_s"]) / P["grace_move_s"]))
    for name in ("scoop", "bend"):
        if name in pa:
            semis, st, ln = move_spec(name, pa[name], dur)
            y += semis * (1 - rc((t - st) / ln))
    for name in ("fall", "doit"):
        if name in pa:
            semis, _, ln = move_spec(name, pa[name], dur)
            y += semis * rc((t - (dur - ln)) / ln)
    if "vib" in pa:
        dep, on, bl = vib_spec(pa["vib"], dur, **(vib or {}))
        c = dep / 100
        y += c * rc((t - on) / bl) * np.sin(2 * np.pi * P["vib_hz"] * np.maximum(t - on, 0))
    return t, y


def sfz_bend_cents(path, defines=None, depth=0):
    """(down, up) pitch-wheel range in cents of an SFZ program: its bend_down / bend_up (the most common value,
    #includes followed), else the SFZ default (-200, 200)."""
    def walk(p, d):
        try:
            s = open(p, errors="replace").read()
        except OSError:
            return ""
        for k, v in (defines or {}).items():
            s = s.replace("$" + k, str(v))
        if d < 8:
            for inc in re.findall(r'#include\s+"([^"]+)"', s):
                s += "\n" + walk(os.path.join(os.path.dirname(path), inc), d + 1)
        return s
    s = walk(path, depth)
    out = []
    for key, dflt in (("bend_down", -200.0), ("bend_up", 200.0)):
        v = re.findall(rf"\b{key}=(-?\d+(?:\.\d+)?)", s)
        out.append(float(max(set(v), key=v.count)) if v else dflt)
    return tuple(out)
# ------------------------------------------------------------------ measured corrections (engine 2)
# engine/bank_measured/<definition>.json: what tools/librarian.py `tuning` and `levels` measured on a definition's own
# samples, applied only to projects on engine 2 or later (brief "engine"; docs/MANUAL.md "engine"), so a project made
# before keeps its sound:
#   "tune":   {sample: cents}  each sample's offset from equal temperament (A4 = 440 Hz) at its own key, read from the
#                              sample file (librarian `tuning`), with the sign that corrects it
#   "drift":  {sample: [[t, cents], ...]}  the time-varying rest of that correction (librarian `tuning`, drift_curve):
#                              from the note's start (s of the sample), linear between points, the first value held
#                              before the first point and the last after the last; written into the sample itself
#                              (sfz_fixed_text, drift_bake: the sample resampled along its curve into a cached copy
#                              the region plays), so the note sits at the written pitch from its pluck's sharp start
#                              to its tail, follows the sample's material at any playback rate (a note k semitones
#                              off its sample's key) and keeps following it through a release. A sample with loop
#                              points of its own in the file (a RIFF smpl chunk) plays the curve as a pitch envelope
#                              instead (drift_eg), with that envelope's limits.
#   "volume": {sample: dB}     a level step added to every sample of a velocity layer, measured through the player
#                              (librarian `levels`) so that a layer starts no quieter than the one under it ends
#   "preset": {...}            processing-preset keys measured with them (the velocity map), between the definition's
#                              preset and the pool's override
# Samples are named as the SFZ names them (default_path + sample, "/" for "\"). SFZ libraries only (every pool
# definition is one); the corrections are written into the program's text as it is loaded (sfz_fixed_text).
MEASURED_DIR = os.path.join(HERE, "bank_measured")


def measured(did):
    """The measured corrections of a definition (engine/bank_measured/<did>.json), or None."""
    f = os.path.join(MEASURED_DIR, did + ".json")
    return json.load(open(f, encoding="utf-8")) if os.path.exists(f) else None


def _fix_of(did):
    m = measured(did) or {}
    fix = {k: m[k] for k in ("tune", "volume", "drift") if m.get(k)}
    return fix or None


_SFZ_HEADER = re.compile(r"<(\w+)>")
_SFZ_OPCODE = re.compile(r"([A-Za-z0-9_$]+)=")
_SFZ_INCLUDE = re.compile(r'#include\s+"([^"]+)"')
_SFZ_DEFINE = re.compile(r"#define\s+(\$\w+)\s+(\S+)")


def sfz_inline(path, depth=0, root=None):
    """An SFZ program's text with every #include replaced by that file's text (paths from the program's own folder,
    else from the including file's), comments kept."""
    root = root or os.path.dirname(path)
    try:
        s = open(path, encoding="utf-8", errors="replace").read()
    except OSError:
        return ""

    def inc(m):
        if depth >= 8:
            return ""
        rel = m.group(1).replace("\\", "/")
        for base in (root, os.path.dirname(path)):
            f = os.path.join(base, rel)
            if os.path.exists(f):
                return "\n" + sfz_inline(f, depth + 1, root) + "\n"
        return ""
    return _SFZ_INCLUDE.sub(inc, s)


def _blank_comments(s):
    """The text with // and /* */ comments overwritten by spaces (offsets kept)."""
    return re.sub(r"/\*.*?\*/|//[^\n]*", lambda m: re.sub(r"[^\n]", " ", m.group(0)), s, flags=re.S)


def sfz_regions(text, defines=None):
    """The regions of an inlined SFZ text -> [{"end": the offset where the region's text ends, "op": its opcodes with
    the <global>/<master>/<group> ones it inherits, "sample": the sample as named (default_path + sample, "/")}]."""
    t = _blank_comments(text)
    ext = {("$" + str(k).lstrip("$")): str(v) for k, v in (defines or {}).items()}
    defs = dict(ext)
    dl = [(m.start(), m.group(1), m.group(2)) for m in _SFZ_DEFINE.finditer(t)]  # in order: a later one redefines
    di = 0
    t = _SFZ_DEFINE.sub(lambda m: " " * len(m.group(0)), t)

    def sub(v):
        if "$" in v:
            for n in sorted(defs, key=len, reverse=True):
                v = v.replace(n, defs[n])
        return v
    heads = list(_SFZ_HEADER.finditer(t))
    ctl, glo, mas, grp = {}, {}, {}, {}
    out = []
    for i, h in enumerate(heads):
        end = heads[i + 1].start() if i + 1 < len(heads) else len(t)
        while di < len(dl) and dl[di][0] < end:
            if dl[di][1] not in ext:  # a definition given from outside wins (sfizz_add_external_definitions)
                defs[dl[di][1]] = dl[di][2]
            di += 1
        body = t[h.end():end]
        ops = {}
        ms = list(_SFZ_OPCODE.finditer(body))
        for j, m in enumerate(ms):
            ops[sub(m.group(1))] = sub(body[m.end():ms[j + 1].start() if j + 1 < len(ms) else len(body)].strip())
        kind = h.group(1)
        if kind == "control":
            ctl.update(ops)
        elif kind == "global":
            glo, mas, grp = ops, {}, {}
        elif kind == "master":
            mas, grp = ops, {}
        elif kind == "group":
            grp = ops
        elif kind == "region":
            op = {**glo, **mas, **grp, **ops}
            if "sample" in op:
                smp = (ctl.get("default_path", "") + op["sample"]).replace("\\", "/")
                out.append(dict(end=end, op=op, sample=re.sub(r"/+", "/", smp).removeprefix("./"),
                                default_path=ctl.get("default_path", "").replace("\\", "/")))
    return out


_SFZ_EG = re.compile(r"^eg(\d+)_")
DRIFT_HOLD_S = 100.0  # the drift envelope's last point is held this long after a note-off (longer than any tail)


def drift_eg(points, n):
    """A drift curve [[t s, cents], ...] as the opcodes of flex EG number n (sfizz: egN_timeX, egN_levelX in -1..1
    times egN_pitch cents; point 0 at once, each next one reached linearly after its time; held at the sustain point,
    the last; on a note-off the stage after it, which runs from where the envelope is to the last level over
    DRIFT_HOLD_S, so the release keeps the correction it had)."""
    depth = max(abs(c) for _, c in points)
    if depth <= 0:
        return ""
    ops = [f"eg{n:02d}_pitch={depth:.2f}"]
    prev = 0.0
    for i, (t, c) in enumerate(points):
        ops.append(f"eg{n:02d}_time{i}={max(float(t) - prev, 0.0) if i else 0:.4g} eg{n:02d}_level{i}={c / depth:.4f}")
        prev = float(t) if i else 0.0
    last = len(points)
    ops.append(f"eg{n:02d}_sustain={last - 1} eg{n:02d}_time{last}={DRIFT_HOLD_S:g} "
               f"eg{n:02d}_level{last}={points[-1][1] / depth:.4f}")
    return " ".join(ops)


# ---- drift curves written into the samples (drift_bake)
# A pitch envelope cannot carry a drift curve whole in sfizz: it runs in the note's time, not the sample's (a note
# played k semitones off its sample's key plays the sample 2^(k/12) times as fast, so a curve ran up to 6% per
# semitone early or late), and on a note-off a flex EG jumps past its sustain point (FlexEnvelope.cpp, sfizz 1.2.3),
# so the release rang with the sample's own drift. Resampling the sample along its curve puts the correction into
# the material itself: whatever rate it is played at and however long it rings, every moment of it carries its own
# correction. The copy is made once per sample and curve, kept under <cache>/drift (a cache: rebuilt when missing).
DRIFT_BAKE_VERSION = 1   # part of every copy's name: a change to the resampler makes new copies
DRIFT_TAPS = 32          # windowed-sinc length (Kaiser, beta DRIFT_BETA): stopband under -80 dB
DRIFT_BETA = 8.0
DRIFT_PHASES = 2048      # kernel table resolution (linear between phases: under -100 dB of interpolation error)
_SFZ_POS = ("offset", "end", "loop_start", "loopstart", "loop_end", "loopend")


def drift_dir():
    """Where the drift-corrected copies live: $SPECTRE_DRIFT_DIR, default <cache>/drift."""
    return os.path.expanduser(os.environ.get("SPECTRE_DRIFT_DIR", os.path.join(cache_root(), "drift")))


def drift_positions(points, n_in, sr):
    """Where each output frame of a sample resampled along its drift curve reads the original: (positions in input
    frames, float64). The curve [[t s, cents], ...] is in the original's time (held before its first point and after
    its last); at input time t the copy plays 2^(cents/1200) times as fast, so its pitch there is moved by that many
    cents: output time tau(s) = integral of 2^(-cents(s)/1200) ds, inverted."""
    s = np.arange(n_in, dtype=np.float64)
    ts = np.array([float(p[0]) for p in points]) * sr
    cs = np.array([float(p[1]) for p in points])
    inv = 2.0 ** (-np.interp(s, ts, cs) / 1200.0)       # d tau / d s
    tau = np.concatenate([[0.0], np.cumsum(0.5 * (inv[1:] + inv[:-1]))])
    m = int(np.floor(tau[-1])) + 1
    return np.interp(np.arange(m, dtype=np.float64), tau, s)


_KERNEL = {}


def _drift_kernel(fc):
    """The windowed-sinc table: (DRIFT_PHASES + 1, DRIFT_TAPS), row j for a read point j / DRIFT_PHASES of a frame
    past tap 0 of the window (taps -TAPS/2+1 .. TAPS/2), each row summing to 1 (DC kept)."""
    key = round(fc, 6)
    if key not in _KERNEL:
        half = DRIFT_TAPS // 2
        k = np.arange(-half + 1, half + 1, dtype=np.float64)
        fr = np.arange(DRIFT_PHASES + 1, dtype=np.float64)[:, None] / DRIFT_PHASES
        u = k[None, :] - fr
        w = np.i0(DRIFT_BETA * np.sqrt(np.clip(1.0 - (u / half) ** 2, 0.0, None))) / np.i0(DRIFT_BETA)
        h = fc * np.sinc(fc * u) * w
        _KERNEL[key] = h / h.sum(axis=1, keepdims=True)
    return _KERNEL[key]


def drift_resample(x, pos, fc=0.98):
    """x (frames, channels) read at fractional positions pos -> (len(pos), channels) float32, by a windowed sinc
    whose cutoff fc (of Nyquist) sits under the fastest rate's fold (a curve moves a sample by a few percent at most)."""
    half = DRIFT_TAPS // 2
    ch = x.shape[1]
    xp = np.concatenate([np.zeros((half, ch)), np.asarray(x, np.float64), np.zeros((half + 1, ch))])
    tab = _drift_kernel(fc)
    k = np.arange(-half + 1, half + 1)
    out = np.empty((len(pos), ch), dtype=np.float32)
    for a in range(0, len(pos), 16384):
        p = pos[a:a + 16384]
        i0 = np.floor(p).astype(np.int64)
        q = (p - i0) * DRIFT_PHASES
        j = np.minimum(q.astype(np.int64), DRIFT_PHASES - 1)
        g = (q - j)[:, None]
        h = tab[j] * (1.0 - g) + tab[j + 1] * g
        idx = np.clip(i0[:, None] + k[None, :] + half, 0, len(xp) - 1)
        out[a:a + len(p)] = np.einsum("nk,nkc->nc", h, xp[idx])
    return out


def _riff_has_loops(path):
    """True when a WAV file carries a smpl chunk (loop points sfizz would play from the file)."""
    if not path.lower().endswith(".wav"):
        return False
    try:
        with open(path, "rb") as f:
            head = f.read(12)
            if head[:4] not in (b"RIFF", b"RF64") or head[8:12] != b"WAVE":
                return False
            while True:
                ck = f.read(8)
                if len(ck) < 8:
                    return False
                if ck[:4] == b"smpl":
                    return True
                n = int.from_bytes(ck[4:8], "little")
                f.seek(n + (n & 1), 1)
    except OSError:
        return False


def _sample_file(root, name):
    """A sample's file as sfizz finds it: the path under the program's folder, else matched case-insensitively part by
    part (FilePool::checkSample). None if missing."""
    p = os.path.join(root, name)
    if os.path.exists(p):
        return p
    cur = root
    for part in name.split("/"):
        if part in (".", ".."):
            cur = os.path.join(cur, part)
            continue
        nxt = os.path.join(cur, part)
        if not os.path.exists(nxt):
            try:
                hit = next((e for e in os.listdir(cur) if e.lower() == part.lower()), None)
            except OSError:
                return None
            if hit is None:
                return None
            nxt = os.path.join(cur, hit)
        cur = nxt
    return cur


def drift_bake(src, points):
    """The cached copy of sample file `src` resampled along its drift curve (drift_positions, drift_resample) -> its
    path, made on first use (written to a temporary name, then renamed: parallel renders may make it at once)."""
    import hashlib
    st = os.stat(src)
    key = hashlib.sha1(json.dumps([DRIFT_BAKE_VERSION, DRIFT_TAPS, DRIFT_BETA, os.path.realpath(src), st.st_size,
                                   st.st_mtime_ns, points]).encode()).hexdigest()[:24]
    out = os.path.join(drift_dir(), key + ".wav")
    if os.path.exists(out):
        return out
    import soundfile as sf
    x, sr = sf.read(src, dtype="float64", always_2d=True)
    y = drift_resample(x, drift_positions(points, len(x), sr))
    os.makedirs(drift_dir(), exist_ok=True)
    tmp = f"{out}.{os.getpid()}.tmp"
    sf.write(tmp, y, sr, subtype="FLOAT", format="WAV")
    os.replace(tmp, out)
    return out


def _region_keys(op):
    """The keys a region answers (lokey..hikey, or key), or None when they cannot be read."""
    try:
        if "key" in op:
            k = _sfz_note(op["key"])
            return k, k
        return _sfz_note(op.get("lokey", 0)), _sfz_note(op.get("hikey", 127))
    except ValueError:
        return None


def _sfz_note(v):
    """An SFZ key: a number or a note name (c4 = 60)."""
    v = str(v).strip()
    if re.fullmatch(r"-?\d+", v):
        return int(v)
    return note_number(v[0].upper() + v[1:])


def sfz_fixed_text(path, defines, fix, keys=None):
    """A program's text with the measured corrections written into it: every region of a corrected sample gets its
    own tune= / volume= (what it inherits plus the correction) at the end of its opcodes, and a region of a sample
    with a drift curve plays the sample's drift-corrected copy (drift_bake: sample= pointing at it, offset and loop
    opcodes moved with the material) or, for a sample with loop points in its file, its drift envelope (drift_eg, on
    the first flex EG number the region does not use). `keys` (the notes a job plays) limits the copies made to the
    regions those keys can sound (every region when None, or when the program shifts its keys)."""
    text = sfz_inline(path)
    root = os.path.dirname(path)
    if keys is not None and re.search(r"\b(note_offset|octave_offset)\s*=", text):
        keys = None
    ins = []
    made = []
    for r in sfz_regions(text, defines):
        add = []
        for key in ("tune", "volume"):
            c = (fix.get(key) or {}).get(r["sample"])
            if c:
                add.append(f"{key}={float(r['op'].get(key, 0) or 0) + float(c):.2f}")
        dc = (fix.get("drift") or {}).get(r["sample"])
        if dc:
            kr = _region_keys(r["op"])
            sounds = keys is None or kr is None or any(kr[0] <= k <= kr[1] for k in keys)
            src = _sample_file(root, r["sample"]) if sounds else None
            if not sounds:
                pass  # no note of this job reaches it: left as it is
            elif src and not _riff_has_loops(src):
                t0 = time.time()
                baked = drift_bake(src, dc)
                made.append(time.time() - t0)
                rel = os.path.relpath(baked, os.path.join(root, r.get("default_path") or "")).replace("\\", "/")
                pos_ops = {k: r["op"][k] for k in _SFZ_POS if k in r["op"]}
                if pos_ops:  # positions in the original's frames -> the copy's
                    import soundfile as sf
                    info = sf.info(src)
                    pos = drift_positions(dc, info.frames, info.samplerate)
                    for k, v in pos_ops.items():
                        try:
                            add.append(f"{k}={int(round(np.interp(float(v), pos, np.arange(len(pos)))))}")
                        except ValueError:
                            pass
                add.append(f"\nsample={rel}")  # last, on its own line: a sample name runs to the line's end
            else:
                used = [int(m.group(1)) for k in r["op"] for m in [_SFZ_EG.match(k)] if m]
                eg = drift_eg(dc, max(used, default=0) + 1)
                if eg:
                    add.append(eg)
        if add:
            ins.append((r["end"], "\n" + " ".join(add) + "\n"))
    for at, s in sorted(ins, reverse=True):
        text = text[:at] + s + text[at:]
    slow = sum(t for t in made if t > 0.05)
    if slow > 1.0:
        print(f"bank: drift copies of {os.path.basename(path)} made in {slow:.1f} s (once: cached in {drift_dir()})",
              file=sys.stderr)
    return text


_warned = set()


def _warn(key, msg):
    if key not in _warned:
        _warned.add(key)
        print(msg, file=sys.stderr)


def velocity(v, preset):
    """The engine's 0-1 velocity -> the player's (hd, 0-1): `curve`, `min`, `max`; then, where the definition measured
    one, `levels`: [[MIDI velocity, dB], ...], the velocities at which the library's level reaches a new maximum
    (ascending in both). A library whose velocity layers overlap in level (a louder layer starting quieter than the
    top of the one below, as Meatbass's pizzicato at 97) then plays on those points only: the velocity (after `curve`)
    sets a target level linear in dB between the levels at `min` and `max`, and the player is sent the loudest point
    at or under it, so the level rises evenly with the velocity and never falls."""
    c = preset.get("velocity") or {}
    v = float(np.clip(v, 0.0, 1.0)) ** float(c.get("curve", 1.0))
    lo, hi = float(c.get("min", 0.0)), float(c.get("max", 1.0))
    lv = c.get("levels")
    if lv:
        vs = np.array([float(a) for a, _ in lv])
        dbs = np.array([float(b) for _, b in lv])
        a, b = (float(np.interp(x * 127, vs, dbs)) for x in (lo, hi))
        i = int(np.searchsorted(dbs, a + (b - a) * v + 1e-9, side="right")) - 1
        return float(vs[max(i, 0)]) / 127
    return float(np.clip(lo + (hi - lo) * v, 1.0 / 127, 1.0))


def messages(name, inst, d, evs, bpm, total_n, kit=False):
    """The performed events of one track -> sorted MIDI messages [sample, kind, a, b] for the player.
    tonal: note on/off (velocity 0..1, hd), the articulation of each note (a `/stac` token; a note without one plays
    the preset's default articulation; a keyswitch, program change or CC is sent only when the articulation
    changes; `"hold": true` keyswitches are held through the note), legato
    overlap for glided notes (`~`), the sustain pedal on a beat grid (`"pedal": beats`); kit: the piece's note (or
    the track's `"art"` alternative) for `"hold_s"` per hit."""
    p = inst.get("_preset") or {}
    arts = d.get("articulations") or {}
    tr = float(p.get("transpose", 0))
    msgs = []

    def put(t, kind, a, b=0.0):
        msgs.append([max(0, int(round(t * SR))), kind, a, b])

    def art_msgs(t, name_, on):
        a = arts[name_]
        if "program" in a:
            if on:
                put(t, "prog", int(a["program"]))
        elif "cc" in a:
            if on:
                put(t, "cc", int(a["cc"][0]), int(a["cc"][1]))
        else:
            k = note_number(a["keyswitch"])
            put(t, "ks_on" if on else "ks_off", k, 1.0 if on else 0.0)
            if on and not a.get("hold"):
                put(t + 0.001, "ks_off", k)

    evs = sorted(evs, key=lambda e: e["t"])
    if kit:
        pc = d["pieces"][inst["piece"]]
        key = note_number(pc["note"])
        if inst.get("art"):
            alt = (pc.get("articulations") or {}).get(inst["art"])
            if alt is None:
                raise ValueError(f"track '{name}': piece {inst['piece']} has no articulation {inst['art']!r} "
                                 f"(has {sorted(pc.get('articulations') or {})})")
            key = note_number(alt)
        hold = float(p.get("hold_s", 0.5))
        pedal = None
        if any(e.get("art") == "pedal" for e in evs):  # pedal-hat steps (`p`/`P`, retro 031 G15)
            alt = (pc.get("articulations") or {}).get("pedal")
            if alt is None:
                raise ValueError(f"track '{name}': pedal-hat steps (p/P) need a piece with a \"pedal\" articulation; "
                                 f"{inst['def']} piece {inst['piece']} has {sorted(pc.get('articulations') or {})}")
            pedal = note_number(alt)
        for e in evs:
            if e.get("ps"):
                _warn(f"ps-{name}", f"warning: track '{name}': bank kits do not pitch rolls (roll_pitch); ignored")
            k = pedal if e.get("art") == "pedal" else key
            put(e["t"], "on", k, velocity(e["vel"], p))
            put(e["t"] + hold, "off", k)
    else:
        current = p.get("articulation")
        if current:
            art_msgs(0.0, current, True)
        lo, hi = (note_number(x) for x in d.get("range", [0, 127]))
        notes = []
        for e in evs:
            k = int(round(e["midi"] + tr))
            if not 0 <= k <= 127:
                _warn(f"range-{name}-{k}", f"warning: track '{name}': note {k} is outside MIDI; skipped")
                continue
            if not lo <= k <= hi:
                _warn(f"range-{name}", f"warning: track '{name}': notes outside {d.get('range')} (the samples' range) "
                      "play stretched or silent")
            want = None
            for a in e.get("art") or []:
                if a in arts:
                    want = a
                elif _PITCH_ART.match(a.strip()):
                    pass                                   # played with the pitch wheel (below)
                else:
                    _warn(f"art-{name}-{a}", f"warning: track '{name}': articulation {a!r} is not in {inst['def']}'s "
                          f"set {sorted(arts)}; ignored")
            want = want or p.get("articulation")
            notes.append(dict(t=e["t"], end=e["t"] + max(e["dur"], 0.02), k=k, v=velocity(e["vel"], p),
                              glide=e.get("glide"), art=want, pa=pitch_arts(e.get("art"))))
        leg = float(p.get("legato_ms", 10)) / 1000
        for i, n in enumerate(notes):  # a glided note: the one before it is still held when it starts
            if n["glide"] and i and notes[i - 1]["end"] >= n["t"] - 0.05:
                notes[i - 1]["end"] = max(notes[i - 1]["end"], n["t"] + leg)
        last_on = {}
        for n in notes:  # the same key again before its note-off: the earlier note ends there
            j = last_on.get(n["k"])
            if j is not None and notes[j]["end"] > n["t"]:
                notes[j]["end"] = n["t"]
            last_on[n["k"]] = notes.index(n)
        for n in notes:
            if n["art"] and n["art"] != current:
                art_msgs(n["t"] - 0.002, n["art"], True)
                current = n["art"]
            held = current and arts.get(current, {}).get("hold") and "keyswitch" in arts[current]
            if held:
                put(n["t"] - 0.002, "ks_on", note_number(arts[current]["keyswitch"]), 1.0)
            put(n["t"], "on", n["k"], n["v"])
            put(n["end"], "off", n["k"])
            if held:
                put(n["end"], "ks_off", note_number(arts[current]["keyswitch"]))
        wheel = 0.0
        for i, n in enumerate(notes):  # pitch articulations: the wheel, set before the note-on, back to 0 after
            pc = pitch_curve(n["pa"], n["k"], n["end"] - n["t"], inst.get("_vib"))
            if pc is None:
                if wheel:
                    put(n["t"], "pw", 0.0)
                    wheel = 0.0
                continue
            if any(m is not n and m["t"] < n["end"] and m["end"] > n["t"] for m in notes):
                _warn(f"pw-{name}", f"warning: track '{name}': a pitch articulation (vib, g, scoop, bend, fall, "
                      "doit) on a note that overlaps another: the pitch wheel moves every sounding note of the track")
            for tt, y in zip(*pc):
                if abs(y - wheel) > 1e-4 or tt == 0:
                    put(n["t"] + tt - (0.001 if tt == 0 else 0), "pw", float(y))
                    wheel = float(y)
            nxt = notes[i + 1]["t"] if i + 1 < len(notes) else n["end"] + 0.5
            if wheel:
                put(min(n["end"] + 0.3, nxt - 0.001), "pw", 0.0)   # after the release has mostly gone
                wheel = 0.0
        ped = p.get("pedal")
        if ped and notes:
            beats = {"beat": 1, "bar": 4}.get(ped, ped)
            step = float(beats) * 60.0 / bpm
            t, t_end = 0.0, max(n["end"] for n in notes)
            first = min(n["t"] for n in notes)
            while t < t_end:
                if t + step > first:
                    put(t, "cc", 64, 0)            # lift at the grid line
                    put(t + 0.04, "cc", 64, 127)   # and press again just after the new chord
                t += step
            put(t_end + 0.01, "cc", 64, 0)
    msgs = [m for m in msgs if m[0] < total_n]
    msgs.sort(key=lambda m: (m[0], _ORDER[m[1]]))
    return msgs


# ------------------------------------------------------------------ rendering a track

def render_track(name, inst, evs, total_n, bpm):
    """A bank track -> (stereo float32 (2, total_n), preset fx list). Gain, tuning and the articulation set come from
    the definition's processing preset (with the pool's override and the track's own keys on top)."""
    did = inst["def"]
    d = definitions()[did]
    lib = libraries()[d["library"]]
    ensure(did, d, lib)
    p = inst.get("_preset") or {}
    if inst.get("_auto"):
        _warn(f"auto-{name}", f"warning: track '{name}': section \"inst\" automation does not reach bank instruments")
    if d.get("parts"):  # an ensemble: definitions of the same library, each playing the notes inside its own key span
        shift = float(p.get("transpose", 0))
        acc = np.zeros((2, int(total_n)), dtype=np.float32)
        played = set()
        for part in d["parts"]:
            lo, hi = (note_number(x) for x in part["range"])
            sub = [e for e in evs if lo <= int(round(e["midi"] + shift)) <= hi]
            played |= {id(e) for e in sub}
            if not sub:
                continue
            own = dict(definitions()[part["def"]].get("preset") or {})
            pp = dict(own, **{k: v for k, v in p.items() if k not in ("gain_db", "fx")})
            pp["gain_db"] = float(own.get("gain_db", 0)) + float(part.get("gain_db", 0))
            pp.pop("fx", None)  # one processing chain for the ensemble: its own preset's
            for k in ("_fix", "_parts_fix"):
                pp.pop(k, None)
            if (p.get("_parts_fix") or {}).get(part["def"]):
                pp["_fix"] = p["_parts_fix"][part["def"]]
            acc += render_track(name, dict(inst, **{"def": part["def"], "_preset": pp, "_auto": None}), sub, total_n, bpm)[0]
        if len(played) < len(evs):
            _warn(f"range-{name}", f"warning: track '{name}': notes outside every part of '{did}' "
                  f"({d.get('range')}) are not played")
        g = 10 ** (float(p.get("gain_db", 0)) / 20)
        return (acc * np.float32(g) if g != 1 else acc), fixed_fx(d) + list(p.get("fx") or [])
    msgs = messages(name, inst, d, evs, bpm, total_n, kit=inst["type"] == "bankkit")
    tune = float(p.get("tune_hz", 440.0)) * 2 ** (float(p.get("cents", 0)) / 1200)
    job = dict(player=d.get("player") or FORMATS[lib["bank"]["format"]], path=os.path.join(library_dir(lib), d["file"]),
               sr=SR, total_n=int(total_n), msgs=msgs, tune_hz=tune, bank=int(d.get("bank", 0)),
               program=int(d.get("program", 0)), defines=dict(d.get("defines") or {}), channel=9 if d.get("kind") == "kit" and d.get("drum_channel", True)
               and (d.get("player") or FORMATS[lib["bank"]["format"]]) == "fluidsynth" else 0)
    if p.get("_fix"):
        if job["player"] != "sfizz":
            _warn(f"fix-{did}", f"warning: '{did}': measured corrections need an SFZ program: not applied")
        else:
            job["fix"] = p["_fix"]
    st = run_player(job)
    g = 10 ** (float(p.get("gain_db", 0)) / 20)
    if g != 1:
        st *= np.float32(g)
    return st, fixed_fx(d) + list(p.get("fx") or [])


def fixed_fx(d):
    """A definition's `fixed_fx`: processing that belongs to the instrument itself (a damped variant's notches, retro
    032 G14), run before the preset's `fx`. Unlike the preset's `fx`, which a pool override or the inst's own `fx`
    replaces (later wins), nothing replaces it. A definition without it adds nothing."""
    return [dict(f) for f in d.get("fixed_fx") or []]


def run_player(job):
    """Render one job in a fresh child process (see the module docstring: determinism) -> (2, n) float32. A player that
    fails is run once more and the retry is said on stderr (039: sfizz failed three times across a night's checks on
    jobs that render; cause not found); a second failure raises with its exit code and stderr."""
    with tempfile.TemporaryDirectory(prefix="spectre-bank-") as tmp:
        jf, of = os.path.join(tmp, "job.json"), os.path.join(tmp, "out.npy")
        json.dump(job, open(jf, "w"))
        for again in (True, False):
            r = subprocess.run([sys.executable, os.path.abspath(__file__), "_player", jf, of], cwd=tmp,
                               capture_output=True, text=True)
            if r.returncode == 0:
                break
            why = f"exit {r.returncode}: {r.stderr.strip()[-2000:] or 'no message'}"
            if not again:
                raise RuntimeError(f"bank player ({job['player']}) failed twice on {job['path']} ({why})")
            print(f"bank player ({job['player']}) failed on {job['path']} ({why}); running it once more", file=sys.stderr)
        for line in r.stderr.splitlines():
            if line.startswith("bank:"):
                print(line, file=sys.stderr)
        return np.load(of)


# ------------------------------------------------------------------ the players (child process)

def find_sfizz():
    env = os.environ.get("SPECTRE_SFIZZ_LIB")
    if env:
        return env
    for p in sorted(glob.glob(os.path.join(cache_root(), "tools", "sfizz", "lib*", "libsfizz.so*"))) \
            + sorted(glob.glob(os.path.join(cache_root(), "tools", "sfizz", "lib*", "libsfizz*.dylib"))):
        return p
    return ctypes.util.find_library("sfizz")


def find_fluidsynth():
    env = os.environ.get("SPECTRE_FLUIDSYNTH_LIB")
    if env:
        return env
    return ctypes.util.find_library("fluidsynth") or next(
        (p for p in ("libfluidsynth.so.3", "libfluidsynth.so.2") if _loads(p)), None)


def _loads(p):
    try:
        ctypes.CDLL(p)
        return True
    except OSError:
        return False


def players_status():
    """{player: path or None}."""
    return {"sfizz": find_sfizz(), "fluidsynth": find_fluidsynth()}


BLOCK = 1024


def _play_sfizz(job):
    path = find_sfizz()
    if not path:
        raise RuntimeError("sfizz is not installed: run tools/setup.sh (it builds sfizz into "
                           "~/.cache/spectre/tools/sfizz) or `python3 tools/engine_assets.py bank players`")
    L = ctypes.CDLL(path)
    L.sfizz_create_synth.restype = ctypes.c_void_p
    for fn, args in (("sfizz_free", [ctypes.c_void_p]),
                     ("sfizz_set_sample_rate", [ctypes.c_void_p, ctypes.c_float]),
                     ("sfizz_set_samples_per_block", [ctypes.c_void_p, ctypes.c_int]),
                     ("sfizz_enable_freewheeling", [ctypes.c_void_p]),
                     ("sfizz_set_tuning_frequency", [ctypes.c_void_p, ctypes.c_float]),
                     ("sfizz_load_string", [ctypes.c_void_p, ctypes.c_char_p, ctypes.c_char_p]),
                     ("sfizz_add_external_definitions", [ctypes.c_void_p, ctypes.c_char_p, ctypes.c_char_p]),
                     ("sfizz_get_num_regions", [ctypes.c_void_p]),
                     ("sfizz_get_num_active_voices", [ctypes.c_void_p]),
                     ("sfizz_send_hd_note_on", [ctypes.c_void_p, ctypes.c_int, ctypes.c_int, ctypes.c_float]),
                     ("sfizz_send_hd_note_off", [ctypes.c_void_p, ctypes.c_int, ctypes.c_int, ctypes.c_float]),
                     ("sfizz_send_cc", [ctypes.c_void_p, ctypes.c_int, ctypes.c_int, ctypes.c_int]),
                     ("sfizz_send_program_change", [ctypes.c_void_p, ctypes.c_int, ctypes.c_int]),
                     ("sfizz_send_hd_pitch_wheel", [ctypes.c_void_p, ctypes.c_int, ctypes.c_float]),
                     ("sfizz_render_block", [ctypes.c_void_p, ctypes.POINTER(ctypes.POINTER(ctypes.c_float)),
                                             ctypes.c_int, ctypes.c_int])):
        getattr(L, fn).argtypes = args
    L.sfizz_load_string.restype = ctypes.c_bool
    s = L.sfizz_create_synth()
    try:
        L.sfizz_set_sample_rate(s, float(job["sr"]))
        L.sfizz_set_samples_per_block(s, BLOCK)
        L.sfizz_enable_freewheeling(s)  # offline: wait for every sample to stream in (no dropped audio)
        L.sfizz_set_tuning_frequency(s, float(job["tune_hz"]))
        # Every sample whole in memory (hint_ram_based): streamed reads past the preload (8192 frames) are served by
        # a background thread, and whether they arrive in time differed from run to run (measured on the test
        # instrument, 2026-11-30); in RAM a render is the same every time. The file's own text follows unchanged,
        # loaded under its own path so its samples and #includes resolve as before.
        # A definition's "defines" ({name: value}): #define values given from outside, for a library written for a
        # player that sets them itself (Sforzando's $sample_dir, which sfizz leaves empty).
        for k, v in (job.get("defines") or {}).items():
            L.sfizz_add_external_definitions(s, str(k).encode(), str(v).encode())
        if job.get("fix"):  # the measured corrections (engine 2): the program's text with them written in
            keys = {int(m[2]) for m in job["msgs"] if m[1] == "on"}
            text = b"<control> hint_ram_based=1\n" + sfz_fixed_text(job["path"], job.get("defines"), job["fix"],
                                                                     keys).encode()
        else:
            text = b"<control> hint_ram_based=1\n" + open(job["path"], "rb").read()
        if not L.sfizz_load_string(s, job["path"].encode(), text) or L.sfizz_get_num_regions(s) == 0:
            raise RuntimeError(f"sfizz could not load {job['path']}")
        bend = job.get("bend_cents") or sfz_bend_cents(job["path"], job.get("defines"))
        n = job["total_n"]
        out = np.zeros((2, n), dtype=np.float32)
        bl, br = np.zeros(BLOCK, dtype=np.float32), np.zeros(BLOCK, dtype=np.float32)
        ptrs = (ctypes.POINTER(ctypes.c_float) * 2)(bl.ctypes.data_as(ctypes.POINTER(ctypes.c_float)),
                                                    br.ctypes.data_as(ctypes.POINTER(ctypes.c_float)))
        msgs, i = job["msgs"], 0
        for b0 in range(0, n, BLOCK):
            m = min(BLOCK, n - b0)
            sent = False
            while i < len(msgs) and msgs[i][0] < b0 + m:
                at, kind, a, v = msgs[i]
                dl = at - b0
                if kind in ("on", "ks_on"):
                    L.sfizz_send_hd_note_on(s, dl, int(a), float(v))
                elif kind in ("off", "ks_off"):
                    L.sfizz_send_hd_note_off(s, dl, int(a), 0.0)
                elif kind == "cc":
                    L.sfizz_send_cc(s, dl, int(a), int(v))
                elif kind == "prog":
                    L.sfizz_send_program_change(s, dl, int(a))
                elif kind == "pw":   # semitones -> the wheel's -1..1 over the program's bend_down / bend_up
                    c = 100.0 * float(a)
                    r = bend[1] if c >= 0 else -bend[0]
                    if abs(c) > r + 1e-6:
                        print(f"bank: a pitch articulation of {c:+.0f} cents is past the program's bend range "
                              f"({bend[0]:+.0f}/{bend[1]:+.0f} cents): clipped", file=sys.stderr)
                    L.sfizz_send_hd_pitch_wheel(s, dl, float(np.clip(c / r, -1.0, 1.0)) if r else 0.0)
                i += 1
                sent = True
            if not sent and L.sfizz_get_num_active_voices(s) == 0 and (i >= len(msgs) or msgs[i][0] >= b0 + m):
                if i >= len(msgs):
                    break
                continue  # silence until the next message: nothing to render
            L.sfizz_render_block(s, ptrs, 2, m)
            out[0, b0:b0 + m] = bl[:m]
            out[1, b0:b0 + m] = br[:m]
        return out
    finally:
        L.sfizz_free(s)


def _play_fluidsynth(job):
    path = find_fluidsynth()
    if not path:
        raise RuntimeError("FluidSynth is not installed: run tools/setup.sh (apt-get install libfluidsynth3, or "
                           "brew install fluid-synth)")
    L = ctypes.CDLL(path)
    vp, ci, cd, cc = ctypes.c_void_p, ctypes.c_int, ctypes.c_double, ctypes.c_char_p
    sig = {"new_fluid_settings": ([], vp), "new_fluid_synth": ([vp], vp),
           "fluid_settings_setnum": ([vp, cc, cd], ci), "fluid_settings_setint": ([vp, cc, ci], ci),
           "fluid_synth_sfload": ([vp, cc, ci], ci), "fluid_synth_program_select": ([vp, ci, ci, ci, ci], ci),
           "fluid_synth_noteon": ([vp, ci, ci, ci], ci), "fluid_synth_noteoff": ([vp, ci, ci], ci),
           "fluid_synth_cc": ([vp, ci, ci, ci], ci), "fluid_synth_get_active_voice_count": ([vp], ci),
           "fluid_synth_pitch_bend": ([vp, ci, ci], ci), "fluid_synth_pitch_wheel_sens": ([vp, ci, ci], ci),
           "fluid_synth_set_interp_method": ([vp, ci, ci], ci),
           "fluid_synth_activate_octave_tuning": ([vp, ci, ci, cc, ctypes.POINTER(cd), ci], ci),
           "fluid_synth_activate_tuning": ([vp, ci, ci, ci, ci], ci),
           "fluid_synth_write_float": ([vp, ci, vp, ci, ci, vp, ci, ci], ci),
           "delete_fluid_synth": ([vp], None), "delete_fluid_settings": ([vp], None),
           "fluid_set_log_function": ([ci, vp, vp], vp)}
    for fn, (args, res) in sig.items():
        getattr(L, fn).argtypes, getattr(L, fn).restype = args, res
    for lvl in range(5):  # quiet: FluidSynth's own log goes nowhere (errors surface as return codes)
        L.fluid_set_log_function(lvl, None, None)
    st = L.new_fluid_settings()
    L.fluid_settings_setnum(st, b"synth.sample-rate", float(job["sr"]))
    L.fluid_settings_setnum(st, b"synth.gain", 1.0)
    for k, v in ((b"synth.reverb.active", 0), (b"synth.chorus.active", 0), (b"synth.cpu-cores", 1),
                 (b"synth.polyphony", 256), (b"synth.dynamic-sample-loading", 0)):
        L.fluid_settings_setint(st, k, v)  # no built-in effects: space and colour are the engine's fx
    syn = L.new_fluid_synth(st)
    try:
        sf = L.fluid_synth_sfload(syn, job["path"].encode(), 1)
        if sf < 0:
            raise RuntimeError(f"FluidSynth could not load {job['path']}")
        ch = int(job.get("channel", 0))
        if L.fluid_synth_program_select(syn, ch, sf, int(job["bank"]), int(job["program"])) != 0:
            raise RuntimeError(f"{job['path']} has no preset bank {job['bank']} program {job['program']}")
        L.fluid_synth_set_interp_method(syn, -1, 7)  # 7th-order interpolation (offline quality)
        L.fluid_synth_pitch_wheel_sens(syn, ch, 12)  # the wheel spans an octave each way (pitch articulations)
        cents = 1200 * np.log2(float(job["tune_hz"]) / 440.0)
        if abs(cents) > 1e-9:
            arr = (cd * 12)(*([cents] * 12))
            L.fluid_synth_activate_octave_tuning(syn, 0, 0, b"spectre", arr, 1)
            L.fluid_synth_activate_tuning(syn, ch, 0, 0, 1)
        n = job["total_n"]
        out = np.zeros((2, n), dtype=np.float32)
        msgs, i, pos = job["msgs"], 0, 0

        def render_to(end):
            nonlocal pos
            while pos < end:
                m = min(BLOCK * 4, end - pos)
                if L.fluid_synth_get_active_voice_count(syn) == 0:
                    pos = end  # silence: nothing sounding until the next message
                    return
                lb, rb = out[0, pos:pos + m], out[1, pos:pos + m]
                L.fluid_synth_write_float(syn, m, lb.ctypes.data, 0, 1, rb.ctypes.data, 0, 1)
                pos += m

        while i < len(msgs):
            at = msgs[i][0]
            render_to(at)
            while i < len(msgs) and msgs[i][0] == at:
                _, kind, a, v = msgs[i]
                if kind in ("on", "ks_on"):
                    L.fluid_synth_noteon(syn, ch, int(a), max(1, min(127, int(round(float(v) * 127)))))
                elif kind in ("off", "ks_off"):
                    L.fluid_synth_noteoff(syn, ch, int(a))
                elif kind == "cc":
                    L.fluid_synth_cc(syn, ch, int(a), int(v))
                elif kind == "prog":
                    L.fluid_synth_program_select(syn, ch, sf, int(job["bank"]), int(a))
                elif kind == "pw":   # semitones over a 12-semitone wheel (set below)
                    L.fluid_synth_pitch_bend(syn, ch, int(np.clip(round(8192 + float(a) / 12 * 8192), 0, 16383)))
                i += 1
        render_to(n)
        return out
    finally:
        L.delete_fluid_synth(syn)
        L.delete_fluid_settings(st)


def _child(jf, of):
    job = json.load(open(jf))
    out = {"sfizz": _play_sfizz, "fluidsynth": _play_fluidsynth}[job["player"]](job)
    if not np.all(np.isfinite(out)):
        raise RuntimeError("the player produced non-finite samples")
    np.save(of, out)


# ------------------------------------------------------------------ credits

def credit_line(lib, cat=None, role=None):
    """{"text", "url"} for a library, in the shape of site/data/tracks.json "credits"."""
    lic = lib.get("licence") or {}
    ok, _, terms = licence_verdict(lib, cat)
    title = lib["bank"]["title"]
    if ok and terms.get("attribution"):
        text = lic["attribution"]
    else:
        text = f"{title} by {lib['author']}, {lic.get('name') or lic.get('spdx')}"
    if role:
        text = f"{role[:1].upper()}{role[1:]}: {text}"
    url = (terms or {}).get("url") if ok and terms.get("attribution") else lib.get("page")
    return {"text": text, "url": url} if url else {"text": text}


def project_credits(P):
    """Per-track credits derivable from the instruments a project plays: one line per library, in tracks.json's
    "credits" shape (attribution-required libraries first)."""
    P = prepare_project(P)
    libs, cat = libraries(), load_catalogue()
    seen, out = {}, []
    for u in used(P):
        if u["library"] and u["library"] not in seen:
            seen[u["library"]] = True
            out.append(libs[u["library"]])
    out.sort(key=lambda lib: not attribution_needed(lib, cat))
    return [credit_line(lib, cat) for lib in out]


def site_credits():
    """The credits page's data (site/data/credits.json): every bank library a genre pool uses, with its licence and
    attribution, and the genres and roles it fills. Test definitions and test pools are left out."""
    libs, cat, defs = libraries(), load_catalogue(), definitions()
    rows = {}
    for g in pool_genres():
        pool = load_pool(g)
        if pool.get("test"):
            continue
        for e in pool.get("instruments") or []:
            d = defs.get(e.get("def")) or {}
            if "library" not in d or d.get("test"):
                continue
            lib = libs[d["library"]]
            ok, _, terms = licence_verdict(lib, cat)
            if not ok:
                continue
            r = rows.setdefault(lib["id"], dict(
                id=lib["id"], title=lib["bank"]["title"], author=lib["author"], page=lib["page"],
                licence=dict(name=lib["licence"].get("name") or lib["licence"]["spdx"], spdx=lib["licence"]["spdx"],
                             url=terms["url"]),
                attribution=lib["licence"].get("attribution") if terms.get("attribution") else None,
                uses=[]))
            r["uses"].append(dict(genre=g, role=e["role"]))
    out = sorted(rows.values(), key=lambda r: (r["attribution"] is None, r["title"].lower()))
    for r in out:
        r["uses"].sort(key=lambda u: (u["genre"], u["role"]))
    return {"about": "Generated by `python3 tools/engine_assets.py bank credits --site` from engine/third_party.json, "
                     "engine/bank.json and engine/genres/*/pool.json. Do not edit by hand.",
            "libraries": out}


if __name__ == "__main__":
    if len(sys.argv) == 4 and sys.argv[1] == "_player":
        _child(sys.argv[2], sys.argv[3])
    else:
        sys.exit("bank.py is a module (studio.py, tools/engine_assets.py bank, tools/librarian.py); "
                 "`bank.py _player job.json out.npy` is its child process")
