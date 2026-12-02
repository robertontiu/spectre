"""Check versions (030 retro G11): which version of a check's code and settings measured a result, and which checks
changed while a step was open.

    check_version(cid, eff) -> "cccccccc.ssssssss"   code part . settings part
    begin(sdir, steps, genre, strand)                 at step-begin: .v2/snap/check_versions.json
    changed(sdir, results=None, steps=None, ...)      -> [(cid, "code"|"settings"|"code, settings")]
    changed_line(changes)                             -> "changed since step-begin: ..." or None

The code part hashes the check function's code (its syntax tree: docstrings and comments left out), every function
of engine/ it calls by name (followed through the module it sits in and the modules it names), engine/checks/ctx.py
(the measurements every check reads through) and, for a check that listens (needs "listen") or reads stems,
engine/clarity.py. The settings part hashes the effective severity and params (base.json and the genre's
checks.json). In 030 a clarity method changed mid-Mix (one full render instead of a window per section) and three
verdicts moved with nothing in the record to say why: every result now carries `version`, and `method` ("full" or
"window") where it read clarity.json; tools/v2.py check and render --listen print the checks whose code changed
since the step began, and step-end lists them as a warning."""
import ast
import hashlib
import inspect
import json
import os
import textwrap
import types

HERE = os.path.dirname(os.path.abspath(__file__))
ENGINE = os.path.dirname(HERE)
FILE = "check_versions.json"
_SRC = {}
_CODE = {}


def _h(b):
    return hashlib.sha256(b).hexdigest()


def _file_hash(p):
    if p not in _SRC:
        try:
            with open(p, "rb") as f:
                _SRC[p] = _h(f.read())
        except OSError:
            _SRC[p] = None
    return _SRC[p]


def _ours(o):
    f = getattr(o, "__file__", None) or getattr(getattr(o, "__code__", None), "co_filename", None)
    return bool(f) and os.path.abspath(f).startswith(ENGINE + os.sep)


def _names(code):
    out = set(code.co_names)
    for c in code.co_consts:
        if isinstance(c, types.CodeType):
            out |= _names(c)
    return out


def _walk(fn, seen):
    """The engine functions fn reaches by name: itself, the globals it names, and names on the modules it names."""
    if fn in seen or not isinstance(fn, types.FunctionType) or not _ours(fn):
        return
    seen.add(fn)
    names = _names(fn.__code__)
    g = fn.__globals__
    for n in names:
        o = g.get(n)
        if isinstance(o, types.FunctionType):
            _walk(o, seen)
        elif isinstance(o, types.ModuleType) and _ours(o):
            for m in names:
                a = getattr(o, m, None)
                if isinstance(a, types.FunctionType):
                    _walk(a, seen)


def _code_text(f):
    """The function's code without its docstrings or comments (the syntax tree): a docstring edit (what --explain
    reads) is no change of the check."""
    try:
        src = textwrap.dedent(inspect.getsource(f))
    except (OSError, TypeError):
        return f.__code__.co_code.hex()
    try:
        tree = ast.parse(src)
    except SyntaxError:
        return src
    for n in ast.walk(tree):
        b = getattr(n, "body", None)
        if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef, ast.Module)) and b and \
                isinstance(b[0], ast.Expr) and isinstance(b[0].value, ast.Constant) and \
                isinstance(b[0].value.value, str):
            n.body = b[1:] or [ast.Pass()]
    return ast.dump(tree)


def code_part(cid):
    if cid in _CODE:
        return _CODE[cid]
    from .registry import get
    chk = get(cid)
    if chk is None:
        return None
    seen = set()
    _walk(chk.fn, seen)
    parts = []
    for f in sorted(seen, key=lambda f: (f.__module__, f.__qualname__)):
        src = _code_text(f)
        parts.append(f"{f.__module__}.{f.__qualname__}:{_h(src.encode())}")
    files = [os.path.join(HERE, "ctx.py")]
    if set(chk.needs) & {"listen", "stems"}:
        files.append(os.path.join(ENGINE, "clarity.py"))
    parts += [f"{os.path.relpath(p, ENGINE)}:{_file_hash(p)}" for p in files]
    _CODE[cid] = _h("\n".join(parts).encode())[:8]
    return _CODE[cid]


def settings_part(eff):
    return _h(json.dumps([eff.get("severity"), eff.get("params")], sort_keys=True, default=str).encode())[:8]


def check_version(cid, eff):
    c = code_part(cid)
    return None if c is None else f"{c}.{settings_part(eff)}"


def versions(steps, genre, strand=None):
    from . import config
    out = {}
    for cid in config.ids_for(steps, genre, strand):
        st = config.step_of(cid, steps, genre, strand)
        v = check_version(cid, config.effective(cid, st, genre, strand))
        if v:
            out[cid] = v
    return out


def _path(sdir):
    return os.path.join(sdir, ".v2", "snap", FILE)


def begin(sdir, steps, genre, strand=None):
    """Store the versions of the unit's checks beside the step's snapshot (session.step_begin)."""
    if strand is None:
        from .ctx import Ctx
        strand = Ctx(sdir, genre=genre).strand
    p = _path(sdir)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, "w") as f:
        json.dump({"steps": list(steps), "genre": genre, "strand": strand,
                   "versions": versions(steps, genre, strand)}, f, indent=1)


def stored(sdir):
    try:
        with open(_path(sdir)) as f:
            return json.load(f)
    except (OSError, ValueError):
        return None


def _what(a, b):
    ca, sa = a.split(".")
    cb, sb = b.split(".")
    return ", ".join(w for w, x, y in (("code", ca, cb), ("settings", sa, sb)) if x != y)


def changed(sdir, results=None, steps=None, genre=None, strand=None):
    """[(cid, what)] of the checks whose version differs from the one stored at step-begin: from results (their
    `version`) or, without results, measured now for steps. [] when no step is open or nothing changed."""
    s = stored(sdir)
    if not s:
        return []
    old = s.get("versions") or {}
    if results is not None:
        now = {r["id"]: r.get("version") for r in results if r.get("version")}
    else:
        now = versions(steps or s.get("steps") or [], genre or s.get("genre"), strand if strand else s.get("strand"))
    return [(cid, _what(old[cid], v)) for cid, v in sorted(now.items()) if cid in old and v and old[cid] != v]


def changed_line(ch):
    if not ch:
        return None
    return ("changed since step-begin: " + ", ".join(f"{cid} ({w})" for cid, w in ch)
            + " (the check measured differently when the step began: a verdict that moved may be the check's, "
            "not the track's)")


def method_of(ctx, tags):
    """'full' or 'window' from the clarity.json of the listen runs a check read (None when it read none, or an older
    clarity.json without a method: 'unknown'). Only a run measured on this render counts (its done.json carries the
    render's identity: ctx.render_identity)."""
    from .ctx import render_identity
    r = ctx.render if tags else None
    if not r:
        return None
    ms, ident = set(), render_identity(r)
    for t in tags:
        d = os.path.join(ctx.sdir or "", ".v2", "checks", r["ver"], t)
        p = os.path.join(d, "clarity.json")
        try:
            with open(os.path.join(d, "done.json")) as f:
                if (json.load(f).get("render") or [])[:len(ident)] != ident:
                    continue
        except (OSError, ValueError):
            continue
        if os.path.exists(p):
            try:
                with open(p) as f:
                    ms.add(json.load(f).get("method") or "unknown")
            except (OSError, ValueError):
                pass
    return "+".join(sorted(ms)) or None
