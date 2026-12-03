"""The render's per-track stem cache: a track's audio is kept on disk under a hash of every input that makes it, so a
render where only the mix, a bus, a return, the master or another track changed reads the unchanged tracks back
instead of synthesizing them again (speed pass 2026-12-01; docs/MANUAL.md "Render cache").

Stages, each keyed on its own inputs (engine/studio.py):
- "inst": the instrument stage of a track or a stack layer (notes and holds after the hand, the instrument's params
  and its section automation, the whole-track processor such as the guitar amp), before gain, pan, width and fx.
  A gain, pan or fx change on a track re-runs only its insert chain (gain, pan and width come before the inserts).
- "track": the whole track as it leaves render_track (instrument, layers, gain, pan, width, role EQ and the insert
  chain with its automation), before its `level_db` (applied to the cached signal since 2026-12-02: a fader move
  reuses the track), choke, sidechain, section moves and sends, which run on every render. A `sampler` track (it
  plays another track's render) is keyed by its source's own key and level, or by everything its on-demand render
  of the source reads; with the ears' hooks set (listen --clarity's layer hook, --intonation's dry hook) the signals
  handed to them are stored with the track and handed again on a hit.
- "bus": a group bus's own chain (gain, pan, width, fx) on its summed input, keyed by the input's samples, so a
  change to a return, a send or the master reuses the buses as well as the tracks.

A key covers: the stage's own project data (canonical JSON, floats exact), the tempo, the length, the sample rate,
the project seed and seed mode, the state of the instruments' random stream when the stage starts (in shared-seed
mode the stream runs through every track in order, so a track is reused only when everything before it drew the
same numbers; the stream's state after the stage is stored and restored, so the next track draws exactly as in a
fresh render), the oversampling factor in force, the engine's sound source (every file under engine/ but the workflow, the check registry and the genres'
check and workflow configs, which no render reads: NOT_SOUND_DIRS), the versions of
numpy, scipy, pedalboard, numba and soundfile, the SPECTRE_* environment (bank and tool locations), and for a bank
instrument or impulse response the size and modification time of every file of its library. Whatever the stage
printed (warnings, the bank player's notes) is stored and printed again on a hit.

What is never cached: window renders (the ears' stem analysis of one span), a sampler whose source cannot be keyed
(a cycle), and every render that does not ask for it (`render(..., cache=...)`: `studio.py render` does, section
renders included, unless --no-cache or SPECTRE_STEM_CACHE=0, and so do listen --clarity and --intonation). A track
rendered on a worker process (studio.py "parallel track render") reads and writes the cache as in a serial render;
its key holds the carried state it starts from (fresh on a worker), so switching between serial and parallel renders
a track that follows carried state (a cymbal wash) once more, then each mode reuses its entries.

Location: $SPECTRE_STEM_CACHE, else <$SPECTRE_CACHE or ~/.cache/spectre>/stems (outside the repo). Size cap:
$SPECTRE_STEM_CACHE_GB (default 12), and a disk floor: $SPECTRE_STEM_CACHE_MIN_FREE_GB (default 6) must stay free on
the cache's disk; least recently used entries are deleted first until both hold. Measured 2026-12-02 on 030 (pop_rock,
3:25, 23 tracks, 12 of them stacks): one version's entries (every inst and track stage the render reads) are 4.5 GB in
97 entries, the largest 80 MB (a stereo track stage); the old 6 GB cap held 1.3 versions, so a render after a revert
or an A/B between two versions rendered most tracks again. 12 GB holds the working version and about 7.5 GB of
changed stages: about three versions of a project that size that differ in some tracks (a mix pass), or 2.7 that
share nothing. The floor keeps room for two sessions' WAVs side by side (about 2.5 GB each, AGENTS.md rule 7) on the
16 GB the cloud container had free. Writes are atomic (temp file, then rename), so two renders side by side never
read half an entry.
"""
import hashlib
import io
import json
import os
import sys
import time

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
FORMAT = 1                      # bump to invalidate every entry when the entry layout changes
DEFAULT_GB = 12.0               # measured: about three versions of a 3.5-minute, 23-track project (docstring)
MIN_FREE_GB = 6.0               # left free on the disk: two sessions' WAVs side by side (docstring)
NOT_SOUND_ENV = {"SPECTRE_RENDER_WORKERS"}  # environment no render's sound depends on (how many processes render)
MIN_SEC = 0.2                   # stages faster than this are not stored (not worth the disk)
_CODE = []
_LIBSIG = {}


def enabled_by_env():
    return os.environ.get("SPECTRE_STEM_CACHE", "1").strip().lower() not in ("0", "off", "no", "false")


def root():
    env = os.environ.get("SPECTRE_STEM_CACHE", "").strip()
    if env and env.lower() not in ("0", "1", "on", "off", "yes", "no", "true", "false"):
        return os.path.expanduser(env)
    return os.path.join(os.path.expanduser(os.environ.get("SPECTRE_CACHE", "~/.cache/spectre")), "stems")


# engine files no render or master reads: the v2 workflow (it only builds the project, whose content is in every key),
# the check registry, and each genre's check and workflow configs. Every engine commit used to start a fresh cache
# (030: four workflow and check fixes in one night re-rendered every stem from scratch, 4-5 min a render).
# tools/test_stem_cache.py checks the render path imports none of them.
NOT_SOUND_DIRS = ("v2", "checks")
NOT_SOUND_GENRE_FILES = ("checks.json", "workflow.json")


def _sound_file(rel):
    parts = rel.split(os.sep)
    if parts[0] in NOT_SOUND_DIRS:
        return False
    return not (len(parts) == 3 and parts[0] == "genres" and parts[2] in NOT_SOUND_GENRE_FILES)


def code_version():
    """A hash of the engine's sound source and data (every file under engine/ but caches and the files no render
    reads, NOT_SOUND_DIRS and NOT_SOUND_GENRE_FILES), the libraries' versions and the SPECTRE_* environment: an edit
    that can change a sample starts a fresh cache."""
    if _CODE:
        return _CODE[0]
    h = hashlib.sha256()
    for dp, dns, fns in os.walk(HERE):
        dns[:] = sorted(d for d in dns if d != "__pycache__" and not d.startswith("."))
        for fn in sorted(fns):
            if fn.endswith((".pyc", ".png", ".wav")) or fn.startswith("."):
                continue
            p = os.path.join(dp, fn)
            if not _sound_file(os.path.relpath(p, HERE)):
                continue
            h.update(os.path.relpath(p, HERE).encode())
            with open(p, "rb") as f:
                h.update(hashlib.sha256(f.read()).digest())
    vers = {}
    for mod in ("numpy", "scipy", "pedalboard", "numba", "soundfile"):
        try:
            vers[mod] = __import__(mod).__version__
        except Exception:
            vers[mod] = None
    gdir = os.environ.get("SPECTRE_GENRES_DIR")
    if gdir and os.path.isdir(gdir) and not os.path.abspath(gdir).startswith(HERE + os.sep):
        for dp, dns, fns in os.walk(gdir):  # genre pools outside engine/ (tests, examples): their content too
            dns.sort()
            for fn in sorted(fns):
                with open(os.path.join(dp, fn), "rb") as f:
                    h.update(fn.encode() + hashlib.sha256(f.read()).digest())
    env = {k: v for k, v in os.environ.items() if k.startswith("SPECTRE_") and not k.startswith("SPECTRE_STEM_CACHE")
           and k not in NOT_SOUND_ENV}
    h.update(json.dumps([FORMAT, sys.version, vers, env], sort_keys=True).encode())
    _CODE.append(h.hexdigest())
    return _CODE[0]


def _plain(o):
    if isinstance(o, np.generic):
        return o.item()
    if isinstance(o, np.ndarray):
        return o.tolist()
    if isinstance(o, (set, frozenset)):
        return sorted(o, key=repr)
    return repr(o)


def digest(*parts):
    """sha256 of the parts as canonical JSON (sorted keys, floats written exactly) plus the code version."""
    s = json.dumps([code_version(), parts], sort_keys=True, default=_plain, separators=(",", ":"))
    return hashlib.sha256(s.encode()).hexdigest()


def _files_signature(paths):
    rows = []
    for p in paths:
        try:
            st = os.stat(p)
            rows.append((p, st.st_size, st.st_mtime_ns))
        except OSError:
            rows.append((p, None, None))
    return hashlib.sha256(json.dumps(rows).encode()).hexdigest()


def library_signature(lib_dir):
    """(relative path, size, mtime) of every file of a bank library folder (dot files such as the bank's
    .last_used marker left out): a changed or re-downloaded sample is a new key."""
    if lib_dir in _LIBSIG:
        return _LIBSIG[lib_dir]
    paths = []
    for dp, dns, fns in os.walk(lib_dir):
        dns[:] = sorted(d for d in dns if not d.startswith("."))
        paths += [os.path.join(dp, fn) for fn in sorted(fns) if not fn.startswith(".")]
    _LIBSIG[lib_dir] = _files_signature(paths)
    return _LIBSIG[lib_dir]


def bank_signature(obj, genre=None):
    """The bank files a track's data plays (every `def` of a bank instrument, its ensemble parts, the fx preset of a
    definition, an "ir" fx by name or by role): {definition: signature of its library's files}. Empty when it
    names none."""
    defs, irs = set(), []

    def walk(o):
        if isinstance(o, dict):
            if o.get("type") == "ir":
                irs.append(o)
            elif isinstance(o.get("def"), str):
                defs.add(o["def"])
            for v in o.values():
                walk(v)
        elif isinstance(o, list):
            for v in o:
                walk(v)
    walk(obj)
    if not defs and not irs:
        return {}
    import bank as BK
    D, L = BK.definitions(), BK.libraries()
    out, done_ir = {}, 0
    while True:
        for cfg in irs[done_ir:]:
            try:
                defs.add(BK.resolve_ir(cfg, genre)[0])
            except Exception as e:  # the render itself reports it; the key just records the failure
                defs.add(f"!{e}")
        done_ir = len(irs)
        new = sorted(x for x in defs if x not in out)
        if not new:
            return out
        for did in new:
            d = D.get(did)
            lib = L.get((d or {}).get("library"))
            if lib is None:
                out[did] = None
            elif lib.get("kind") == "files":
                out[did] = _files_signature([os.path.join(BK.bank_root(), f["path"]) for f in BK.files_needed(d, lib)])
            else:
                out[did] = library_signature(BK.library_dir(lib))
            if d:
                walk(d.get("parts") or [])
                walk(d.get("fx") or [])


class _Tee(io.TextIOBase):
    def __init__(self, real, buf, tag, tee=True):
        self.real, self.buf, self.tag, self.tee = real, buf, tag, tee

    def write(self, s):
        if s:
            self.buf.append((self.tag, s))
        return self.real.write(s) if self.tee else len(s)

    def flush(self):
        if self.tee:
            self.real.flush()


class Capture:
    """Prints of a stage (stdout and stderr), passed through and recorded for replay on a hit. tee=False only records
    (a parallel render's worker: the parent prints them in track order)."""

    def __init__(self, tee=True):
        self.tee = tee

    def __enter__(self):
        self.log = []
        self.out, self.err = sys.stdout, sys.stderr
        sys.stdout, sys.stderr = _Tee(self.out, self.log, 1, self.tee), _Tee(self.err, self.log, 2, self.tee)
        return self

    def __exit__(self, *a):
        sys.stdout, sys.stderr = self.out, self.err
        return False


def replay(log):
    for tag, s in log or []:
        (sys.stdout if tag == 1 else sys.stderr).write(s)


class StemCache:
    def __init__(self, path=None, cap_gb=None, min_sec=MIN_SEC, min_free_gb=None):
        self.path = path or root()
        self.min_sec = min_sec
        if cap_gb is None:
            try:
                cap_gb = float(os.environ.get("SPECTRE_STEM_CACHE_GB", DEFAULT_GB))
            except ValueError:
                cap_gb = DEFAULT_GB
        if min_free_gb is None:
            try:
                min_free_gb = float(os.environ.get("SPECTRE_STEM_CACHE_MIN_FREE_GB", MIN_FREE_GB))
            except ValueError:
                min_free_gb = MIN_FREE_GB
        self.cap = int(cap_gb * 1e9)
        self.min_free = int(min_free_gb * 1e9)
        self.hits, self.misses, self.written = [], [], 0
        self.evicted, self.floor_short = 0, False
        os.makedirs(self.path, exist_ok=True)

    def _f(self, key):
        return os.path.join(self.path, key[:2], key + ".npz")

    def get(self, key, label=None):
        """(arrays dict, meta dict) or None."""
        f = self._f(key)
        try:
            with np.load(f, allow_pickle=False) as z:
                arrays = {k: z[k] for k in z.files if k != "_meta"}
                meta = json.loads(bytes(z["_meta"]).decode())
            os.utime(f)  # least recently used: a hit is a use
        except (OSError, ValueError, KeyError, EOFError):
            if label:
                self.misses.append(label)
            return None
        except Exception:  # a damaged entry (zip errors) is a miss
            if label:
                self.misses.append(label)
            return None
        if label:
            self.hits.append(label)
        return arrays, meta

    def put(self, key, arrays, meta):
        f = self._f(key)
        os.makedirs(os.path.dirname(f), exist_ok=True)
        tmp = f"{f}.{os.getpid()}.{time.time_ns()}.tmp"
        try:
            with open(tmp, "wb") as fh:
                np.savez(fh, _meta=np.frombuffer(json.dumps(meta, default=_plain).encode(), np.uint8),
                         **{k: v for k, v in arrays.items() if v is not None})
            os.replace(tmp, f)
            self.written += os.path.getsize(f)
        except OSError as e:  # a full disk never fails a render: the stage simply is not cached
            print(f"stem cache: not written ({e})", file=sys.stderr)
            try:
                os.remove(tmp)
            except OSError:
                pass

    def _free(self):
        try:
            return __import__("shutil").disk_usage(self.path).free
        except OSError:
            return None

    def evict(self):
        """Delete least recently used entries until the cache fits its cap and the disk has min_free left (as far
        as the cache's own entries can make room). -> bytes freed."""
        ents = []
        for dp, _, fns in os.walk(self.path):
            for fn in fns:
                p = os.path.join(dp, fn)
                try:
                    st = os.stat(p)
                except OSError:
                    continue
                if fn.endswith(".tmp") and time.time() - st.st_mtime > 3600:  # a crashed writer's leftovers
                    ents.append((0, st.st_size, p))
                elif fn.endswith(".npz"):
                    ents.append((st.st_mtime, st.st_size, p))
        total, freed = sum(e[1] for e in ents), 0
        free = self._free()
        for _, size, p in sorted(ents):
            if total <= self.cap and (free is None or free + freed >= self.min_free):
                break
            try:
                os.remove(p)
                total -= size
                freed += size
            except OSError:
                pass
        self.evicted += freed
        # the floor still not met with the cache emptied (another cache or session filled the disk): nothing this
        # render stored stays, so the next render rebuilds every stage; summary() says so instead of a silent miss
        self.floor_short = free is not None and free + freed < self.min_free
        return freed

    def summary(self):
        tr = [h for h in self.hits if h[0] == "track"]
        ins = [h for h in self.hits if h[0] == "inst"]
        bus = [h for h in self.hits if h[0] == "bus"]
        return (f"stem cache: {len(tr)} track(s) whole, {len(ins)} instrument stage(s)"
                + (f" and {len(bus)} bus(es)" if bus else "") + f" reused, "
                f"{len(self.misses)} stage(s) rendered ({self.path})"
                + (f"; disk below the {self.min_free / 1e9:g} GB free floor, so {self.evicted / 1e6:.0f} MB of entries "
                   "were deleted and the next render reuses nothing: free disk space or lower "
                   "SPECTRE_STEM_CACHE_MIN_FREE_GB" if self.floor_short else ""))
