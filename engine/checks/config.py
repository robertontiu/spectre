"""The check configuration, ESLint-like (docs/V2.md 6, 12).

engine/checks/base.json is the shared base: per check id its steps, severity (`error` | `warn` | `off`; a `warn` goes
to the reviewer as context and never blocks), default parameters (`primary` names the one a bare value sets), its
threshold `source` (hand-tuned values say so), the rules it serves and a line of what it measures; `steps` holds the
per-step settings of the base (a measure named under several steps, e.g. `clarity.masked_share`, has a threshold per
step).

A genre's engine/genres/<genre>/checks.json extends it:

  {"extends": "base", "engine_genre": "jazz",
   "checks": {"melody.range": ["error", {"lo": 53, "hi": 74}, "tenor writing range, the control brief"]},
   "steps":  {"form": {"events.drought_bars": ["error", 32]}, "groove": {"groove.syncopation_index": "off"}}}

A setting is "off" | "warn" | "error" | [severity, value-or-params, reason?] | {severity, params, reason, source}.
A bare value sets the check's primary parameter. Resolution order: base check -> base per-step -> genre check ->
genre per-step. A genre may add check ids the base does not run at a step (they must be registered). Every
setting a genre changes should carry its reason (docs_lint reports switched-off rules without one in the doc).
"""
import copy
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
ENGINE = os.path.dirname(HERE)
GENRES = os.path.join(ENGINE, "genres")
SEVERITIES = ("error", "warn", "off")

_cache = {}


def _load(path):
    with open(path) as f:
        return json.load(f)


def base():
    if "base" not in _cache:
        b = _load(os.path.join(HERE, "base.json"))
        # base.d/*.json: fragments of the base, one per genre group (the ids a genre module adds); merged in name
        # order. A fragment may only add ids, never redefine one the base or another fragment holds.
        d = os.path.join(HERE, "base.d")
        if os.path.isdir(d):
            for fn in sorted(os.listdir(d)):
                if not fn.endswith(".json"):
                    continue
                frag = _load(os.path.join(d, fn))
                for cid, spec in frag.get("checks", {}).items():
                    if cid in b["checks"]:
                        raise ValueError(f"base.d/{fn}: check '{cid}' is already in the base")
                    b["checks"][cid] = spec
                for step, ss in frag.get("steps", {}).items():
                    tgt = b.setdefault("steps", {}).setdefault(step, {})
                    for cid, v in ss.items():
                        if cid in tgt:
                            raise ValueError(f"base.d/{fn}: step setting {step}/{cid} is already in the base")
                        tgt[cid] = v
        _cache["base"] = b
    return _cache["base"]


def genre_path(genre):
    return os.path.join(GENRES, genre, "checks.json")


def genre_config(genre):
    """The genre's checks.json ({} when it has none)."""
    if not genre:
        return {}
    p = genre_path(genre)
    if not os.path.exists(p):
        return {}
    g = _load(p)
    ext = g.get("extends", "base")
    if ext != "base":
        raise ValueError(f"{p}: `extends` must be \"base\" (genres never inherit from each other, V2 2.3)")
    return g


def norm_setting(v, primary=None):
    """A setting in any of its forms -> {severity?, params?, reason?, source?}."""
    if v is None:
        return {}
    if isinstance(v, str):
        if v not in SEVERITIES:
            raise ValueError(f"bad severity {v!r} (use {', '.join(SEVERITIES)})")
        return {"severity": v}
    if isinstance(v, list):
        if not v or v[0] not in SEVERITIES:
            raise ValueError(f"bad setting {v!r}: [severity, value or params, reason?]")
        out = {"severity": v[0]}
        if len(v) > 1 and v[1] is not None:
            out["params"] = v[1] if isinstance(v[1], dict) else {primary or "value": v[1]}
        if len(v) > 2:
            out["reason"] = v[2]
        return out
    if isinstance(v, dict):
        out = {k: v[k] for k in ("severity", "params", "reason", "source") if k in v}
        if "severity" in out and out["severity"] not in SEVERITIES:
            raise ValueError(f"bad severity {out['severity']!r}")
        return out
    raise ValueError(f"bad setting {v!r}")


def _apply(eff, s):
    if "severity" in s:
        eff["severity"] = s["severity"]
    if "params" in s:
        eff["params"].update(copy.deepcopy(s["params"]))
    for k in ("reason", "source"):
        if k in s:
            eff[k] = s[k]


def strand_config(genre, strand):
    """The genre's `strands[strand]` block ({} when there is none): {"checks": {...}, "steps": {step: {...}}}, the
    settings a brief.strand overrides on top of the genre's own (V2 2.3: one genre, several strands)."""
    if not strand:
        return {}
    S = (genre_config(genre).get("strands") or {})
    return S.get(strand) or {}


def effective(cid, step, genre=None, strand=None):
    """The resolved setting of one check at one step: {id, step, severity, params, source, reason, rules, what,
    origin} (origin: which layers of config set it). Order: base, base per-step, genre, genre per-step, then the
    brief strand's block (`strands.<strand>.checks`, then `strands.<strand>.steps`)."""
    B = base()
    c = B["checks"].get(cid)
    G = genre_config(genre)
    S = strand_config(genre, strand)
    prim = (c or {}).get("primary")
    eff = {"id": cid, "step": step, "severity": "error", "params": {}, "source": None, "reason": None,
           "rules": [], "what": "", "origin": []}
    if c:
        eff.update(severity=c.get("severity", "error"), params=copy.deepcopy(c.get("params", {})),
                   source=c.get("source"), rules=list(c.get("rules", [])), what=c.get("what", ""))
        eff["origin"].append("base")
    for label, s in (("base.steps", (B.get("steps", {}).get(step) or {}).get(cid)),
                     ("genre", (G.get("checks") or {}).get(cid)),
                     ("genre.steps", ((G.get("steps") or {}).get(step) or {}).get(cid)),
                     ("strand", (S.get("checks") or {}).get(cid)),
                     ("strand.steps", ((S.get("steps") or {}).get(step) or {}).get(cid))):
        if s is not None:
            _apply(eff, norm_setting(s, prim))
            eff["origin"].append(label)
    return eff


def ids_for(steps, genre=None, strand=None):
    """The check ids that run for a unit of these steps (library steps and merge ids such as song, loop): the base
    checks listing any of them, the base per-step additions, and the genre's per-step additions; base order first."""
    B, G = base(), genre_config(genre)
    S = strand_config(genre, strand)
    out = []
    for cid, c in B["checks"].items():
        if c.get("builtin"):
            continue
        if set(c.get("steps", [])) & set(steps):
            out.append(cid)
    for src in (B.get("steps", {}), G.get("steps") or {}, S.get("steps") or {}):
        for st in steps:
            for cid in (src.get(st) or {}):
                if cid not in out and not cid.startswith("_"):
                    out.append(cid)
    return out


def step_of(cid, steps, genre=None, strand=None):
    """Which of the unit's steps a check runs for (the first one listing it)."""
    B, G = base(), genre_config(genre)
    S = strand_config(genre, strand)
    c = B["checks"].get(cid) or {}
    for st in steps:
        if st in c.get("steps", []) or cid in (B.get("steps", {}).get(st) or {}) or \
                cid in ((G.get("steps") or {}).get(st) or {}) or cid in ((S.get("steps") or {}).get(st) or {}):
            return st
    return steps[0] if steps else None


def engine_genre(genre, layers=None):
    """The engine/genres.json genre (mastering, target curves, EQ maps) for a v2 genre: checks.json `engine_genre`,
    else the mix layer's `genre`, else the master layer's release genre, else the v2 id itself when it is one."""
    g = genre_config(genre).get("engine_genre")
    if g:
        return g
    layers = layers or {}
    g = (layers.get("mix") or {}).get("genre") or ((layers.get("master") or {}).get("release") or {}).get("genre")
    if g:
        return g
    try:
        import master as MA
        if genre in MA.load_genres():
            return genre
    except Exception:
        pass
    return None
