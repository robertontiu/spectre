"""The check result cache (030 retro G10): a check's result is stored with what it read, and reused when nothing it
read has changed.

    lookup(ctx, cid, step, eff) -> r | None      the stored check output (the dict the check function returned)
    store(ctx, cid, step, eff, r)                 keep it, with the inputs ctx.deps noted while the check ran

Why: holistic.no_regression re-runs every check of the earlier steps twice (on the snapshot and on the current
layers); on 030 that was most of a holistic pass's wall time. The before set is usually exactly what Mix's step-end
measured, and the after set differs from it only where the pass changed something.

The key (one folder per check, sdir/.v2/checks/results/<cid>/<key>.json) is the check id, its step, its effective
severity and params, the genre and strand, and the code version: stemcache.code_version() (the engine's sound code,
library versions, SPECTRE_* environment) plus every file stemcache leaves out (engine/checks/, engine/v2/, the genres'
checks.json and workflow.json). Any engine edit therefore starts fresh. In the folder each entry carries its inputs as
values: the merged project's digest ("P"), single layers or all of them ("layers"), the render's identity (version,
size and modification time of its files), the renders folder's listing, v2.json, the ledger, the scorecard, the
workflow, the unit and the steps (ctx.py ONCE_DEPS and Ctx.dep say which accessor notes which). An entry is a hit only
when every input it names has the same value in the asking Ctx; a check that read the open step's snapshot, raised,
or is listed in NOCACHE is never stored, nor are the holistic and master checks (they compare passes or run trial
masters). Results go through a JSON round trip on both paths, so a cached and a fresh run report the same thing.

SPECTRE_CHECK_CACHE=0 turns the cache off (every check runs).
"""
import hashlib
import json
import os
import sys
import time

FORMAT = 1
KEEP = 8                              # entries per key: the last few layer states (a pass, its snapshot, Mix's end)
NOCACHE = {"brief.fields",            # reads docs/genres/ in the repo
           "melody.given_intact"}     # reads a source file named in marks.given
NOCACHE_PREFIX = ("holistic.", "master.")
_VER = []
HERE = os.path.dirname(os.path.abspath(__file__))
ENGINE = os.path.dirname(HERE)


def enabled():
    return os.environ.get("SPECTRE_CHECK_CACHE", "1") != "0"


def cacheable(cid, step):
    return enabled() and cid not in NOCACHE and not cid.startswith(NOCACHE_PREFIX) and step not in ("holistic",
                                                                                                   "master")


def plain(o):
    """json default: numpy scalars and arrays, sets and tuples as plain values."""
    try:
        import numpy as np
        if isinstance(o, np.generic):
            return o.item()
        if isinstance(o, np.ndarray):
            return o.tolist()
    except ImportError:
        pass
    if isinstance(o, (set, frozenset)):
        return sorted(o, key=repr)
    raise TypeError(f"not JSON: {type(o).__name__}")


def normal(r):
    """The check output as JSON gives it back (what a cached hit returns): the same on both paths."""
    return json.loads(json.dumps(r, default=plain))


def code_version():
    """stemcache.code_version() plus the files it leaves out (the checks, the step workflow, genre check and workflow
    configs): the results of the checks change with those too."""
    if _VER:
        return _VER[0]
    import stemcache as SCH
    h = hashlib.sha256(SCH.code_version().encode())
    for dp, dns, fns in os.walk(ENGINE):
        dns[:] = sorted(d for d in dns if d != "__pycache__" and not d.startswith("."))
        for fn in sorted(fns):
            if fn.endswith((".pyc", ".png", ".wav")) or fn.startswith("."):
                continue
            p = os.path.join(dp, fn)
            rel = os.path.relpath(p, ENGINE)
            if SCH._sound_file(rel):
                continue
            h.update(rel.encode())
            with open(p, "rb") as f:
                h.update(hashlib.sha256(f.read()).digest())
    _VER.append(h.hexdigest()[:20])
    return _VER[0]


def _digest(o):
    return hashlib.sha256(json.dumps(o, sort_keys=True, default=plain).encode()).hexdigest()[:20]


def _stat(p):
    try:
        s = os.stat(p)
        return [s.st_size, s.st_mtime_ns]
    except OSError:
        return None


def _value(ctx, kind, val=None):
    """The current value of one input, read without noting deps (memoized on the Ctx)."""
    key = ("_depval", kind, val)
    if key in ctx.c:
        return ctx.c[key]
    saved, ctx.deps = ctx.deps, False
    try:
        if kind == "P":
            v = _digest([ctx.P, ctx.merge_error])
        elif kind == "layers":
            v = _digest(ctx._all_layers()) if val == "*" else _digest(ctx._all_layers().get(val))
        elif kind == "render":
            from .ctx import render_identity
            r = ctx.render
            v = None if r is None else render_identity(r) + \
                [_stat(r["master_report"]) if r.get("master_report") else None]
        elif kind == "renders":
            d = ctx.renders_dir()
            v = _digest(sorted([fn, _stat(os.path.join(d, fn))] for fn in os.listdir(d))) if os.path.isdir(d) else None
        elif kind == "state":
            v = _digest(ctx.state)
        elif kind == "ledger":
            v = _digest(ctx.ledger)
        elif kind == "scorecard":
            v = _digest(ctx.scorecard)
        elif kind == "wf":
            v = _digest(ctx.wf)
        elif kind == "unit":
            v = ctx._unit
        elif kind == "steps":
            v = list(ctx._steps)
        else:
            v = ["unknown", time.time()]        # an input this module cannot value: never equal, never a hit
    finally:
        ctx.deps = saved
    ctx.c[key] = v
    return v


def _flat(deps):
    """[(kind, val)] of a deps dict (sets of layers and listen tags expanded; listen tags are no input of their own:
    they are covered by the render, since a listen run is only read for the render identity it is stamped with,
    ctx.render_identity, the same value as the "render" input here)."""
    out = []
    for k, v in deps.items():
        if k == "listen":
            continue
        if k == "layers":
            out += [("layers", x) for x in sorted(v)] if "*" not in v else [("layers", "*")]
        else:
            out.append((k, None))
    return out


def _dir(ctx, cid):
    return os.path.join(ctx.sdir, ".v2", "checks", "results", cid)


def uses_step(cid):
    """Whether the check function reads its step argument (8 of 328 do). One that does not gives the same result at
    every step with the same settings: Mix's step-end result for a check that also runs at Palette is the one
    holistic.no_regression's before set (which judges it at Palette) reuses."""
    if cid not in _STEP:
        import dis
        from .registry import get
        chk = get(cid)
        fn = chk.fn if chk else None
        if fn is None or fn.__code__.co_argcount < 2:
            _STEP[cid] = True
        else:
            arg = fn.__code__.co_varnames[1]
            _STEP[cid] = arg in fn.__code__.co_cellvars or any(
                i.opname.startswith("LOAD") and arg in (i.argval if isinstance(i.argval, tuple) else (i.argval,))
                for i in dis.get_instructions(fn))
    return _STEP[cid]


_STEP = {}


def _key(ctx, cid, step, eff):
    return _digest([FORMAT, cid, step if uses_step(cid) else None, eff.get("severity"), eff.get("params"), ctx.genre,
                    ctx.strand, code_version()])


def lookup(ctx, cid, step, eff):
    """(r, listen tags) of a stored entry whose inputs all match the Ctx, or None."""
    if not ctx.sdir or not cacheable(cid, step):
        return None
    p = os.path.join(_dir(ctx, cid), _key(ctx, cid, step, eff) + ".json")
    try:
        with open(p) as f:
            entries = json.load(f).get("entries") or []
    except (OSError, ValueError):
        return None
    for e in entries:
        try:
            if all(_value(ctx, k, v) == want for (k, v), want in zip(map(tuple, e["deps"]), e["vals"])):
                return e["r"], e.get("listen") or []
        except Exception:
            continue
    return None


def store(ctx, cid, step, eff, r, deps):
    if not ctx.sdir or not cacheable(cid, step) or deps is None or "nocache" in deps or r.get("error"):
        return
    try:
        flat = _flat(deps)
        vals = [_value(ctx, k, v) for k, v in flat]
        d = _dir(ctx, cid)
        os.makedirs(d, exist_ok=True)
        p = os.path.join(d, _key(ctx, cid, step, eff) + ".json")
        try:
            with open(p) as f:
                entries = json.load(f).get("entries") or []
        except (OSError, ValueError):
            entries = []
        e = {"deps": [list(x) for x in flat], "vals": vals, "r": r, "listen": sorted(deps.get("listen") or []),
             "at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())}
        entries = [x for x in entries if x.get("deps") != e["deps"] or x.get("vals") != vals][-(KEEP - 1):] + [e]
        tmp = f"{p}.{os.getpid()}.tmp"
        with open(tmp, "w") as f:
            json.dump({"entries": entries}, f, default=plain)
        os.replace(tmp, p)
    except Exception as ex:                       # the cache never breaks a check run
        print(f"check cache: not stored for {cid}: {type(ex).__name__}: {ex}", file=sys.stderr)


# ---------------------------------------------------------------------- window renders shared between runs
MEMO_KEEP = 12                        # entries per name: the last few projects measured


def file_digest(path):
    """sha256 of a file's bytes (20 hex), memoized on (path, size, mtime)."""
    k = (path, tuple(_stat(path) or ()))
    if k not in _FILE_SHA:
        h = hashlib.sha256()
        with open(path, "rb") as f:
            for b in iter(lambda: f.read(1 << 20), b""):
                h.update(b)
        _FILE_SHA[k] = h.hexdigest()[:20]
    return _FILE_SHA[k]


_FILE_SHA = {}


def render_memo(ctx, name, key, fn):
    """fn() -> a JSON value, computed once per (name, key, code version) and kept in sdir/.v2/checks/memo/<name>/.
    For a measurement on an in-process render of the current render's project (a window render the checks run):
    every render starts from a fresh process's state (studio.reset_render_state, 2026-12-02), so the result is a
    function of the project file and the window alone. The key is the project file's digest, the window and the
    measurement's settings (or a narrower list of what the measurement reads, as `mix_space.nl_inputs` builds for
    mix.aliasing); a later run (step-end, an invalidation run, holistic.no_regression, a re-render of the
    same project) reads it back instead of rendering again. Off with SPECTRE_CHECK_CACHE=0; the value goes through a
    JSON round trip on both paths, so a hit and a fresh run return the same thing."""
    if not ctx.sdir or not enabled():
        return normal(fn())
    d = os.path.join(ctx.sdir, ".v2", "checks", "memo", name)
    p = os.path.join(d, _digest([FORMAT, name, key, code_version()]) + ".json")
    try:
        with open(p) as f:
            v = json.load(f)["v"]
        os.utime(p)
        return v
    except (OSError, ValueError, KeyError):
        pass
    v = normal(fn())
    try:
        os.makedirs(d, exist_ok=True)
        tmp = f"{p}.{os.getpid()}.tmp"
        with open(tmp, "w") as f:
            json.dump({"key": key, "v": v, "at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())}, f,
                      default=plain)
        os.replace(tmp, p)
        old = sorted((os.path.getmtime(os.path.join(d, x)), x) for x in os.listdir(d) if x.endswith(".json"))
        for _, x in old[:-MEMO_KEEP]:
            os.remove(os.path.join(d, x))
    except Exception as ex:                       # the cache never breaks a check run
        print(f"check cache: {name} not stored: {type(ex).__name__}: {ex}", file=sys.stderr)
    return v
