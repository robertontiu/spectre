"""What a check measures, how, and against what, for an agent that should not read engine source
(`tools/v2.py check <session> --explain <id>`).

    explain(cid, genre=None, strand=None, steps=None) -> dict    the parts below, as data
    text(d) -> str                                               the same, for a reader

The parts come from what the registry already holds: `what` and the threshold `source` from base.json (or a base.d
fragment), `how` from the check function's docstring, `reads` from its `needs` and `prefetch`, the family's notes from
its module's docstring, and per step the effective setting (severity, parameters, source, reason, the rules it serves,
which config layers set it) for the genre and strand. A check without a docstring of its own gets a `how` built from
its `what` and what it reads; tools/test_check_explain.py holds every audio check to a docstring of its own.
"""
import inspect

from . import cache as CC
from . import config as CF
from .registry import get

NEEDS = {
    "layers": "the session's layer files (the merged project; no audio)",
    "render": "an audio render of the current layers (its WAV, premaster and meta)",
    "premaster": "the render's premaster WAV",
    "master": "a master of the current render and its report",
    "listen": "a listen run on the render (cached per render)",
    "stems": "per-stem audio or features of the render (cached per render)",
    "ledger": "the session's ledger",
    "scorecard": "the session's scorecard (earlier steps' measures)",
}
PREFETCH = {
    "clarity": "listen --clarity (per-section stem levels, masking, census; computed once per render, shared by every "
               "check and view that reads it)",
    "ride": "listen --ride (event, loop and tension maps)",
    "seams": "listen --seams (section seams and the coherence split)",
    "ring": "listen --ring (persistent narrowband tones; at groove on the rhythm voices' stems only)",
    "trial_master": "a trial master of the render",
}
MEMO = {"mix.aliasing": "the result is kept per what its window capture reads (the loudest section's events, the "
                        "nonlinear stages' tracks and buses up to their inputs, tempo and seeds), and each stage per "
                        "its input signal: a change that reaches no nonlinear stage (another track, a send, a return, "
                        "a level after the chain, the master) reuses it",
        "mix.section_contour": "the mix-less reference render is kept per its project"}


# checks built into step-end (engine/v2/session.py step_end), not registered: base.json marks them `builtin`
BUILTIN = {
    "scope.layer_ownership": "Step-end compares every layer file with the snapshot step-begin took. A file the unit "
                             "does not own that changed, appeared or disappeared is put back as it was, and the step "
                             "fails naming it.",
    "ledger.block_shape": "Step-end fails unless the run added exactly one ledger block, for this unit, with "
                          "decisions, locked, open and render in their fixed shape and within the token cap, and the "
                          "earlier blocks are unchanged (a changed one is restored).",
}


def _steps_of(cid, genre, strand):
    """Every step the check runs at for this genre and strand, in base order then the per-step additions."""
    B, G = CF.base(), CF.genre_config(genre)
    S = CF.strand_config(genre, strand)
    out = list((B["checks"].get(cid) or {}).get("steps") or [])
    for src in (B.get("steps") or {}, G.get("steps") or {}, S.get("steps") or {}):
        for st, ss in src.items():
            if cid in (ss or {}) and st not in out:
                out.append(st)
    return out


def _how(chk, what):
    if chk.doc:
        return " ".join(chk.doc.split()), True
    audio = set(chk.needs) & {"render", "premaster", "master", "listen", "stems"}
    base = what or chk.id
    tail = "measured on the audio" if audio else "read from the layers (the written notes, patterns and settings; " \
                                                 "no audio)"
    return f"{base[0].upper()}{base[1:]}: {tail}; the check fails where the measure breaks the parameters below.", False


def _family(chk):
    mod = inspect.getmodule(chk.fn)
    doc = (getattr(mod, "__doc__", None) or "").strip()
    return " ".join(doc.split("\n\n")[0].split()) if doc else ""


def explain(cid, genre=None, strand=None, steps=None):
    """The explanation of one registered check as a dict, or raise KeyError for an unknown id."""
    chk = get(cid)
    spec = CF.base()["checks"].get(cid) or {}
    if chk is None and spec.get("builtin") and cid in BUILTIN:
        e = CF.effective(cid, None, genre, strand)
        return {"id": cid, "what": spec.get("what") or "", "how": BUILTIN[cid], "how_from_docstring": True,
                "reads": ["the session's files and the open step's snapshot"], "runs_first": [], "primary": None,
                "source": spec.get("source"), "rules": list(spec.get("rules") or []), "genre": genre, "strand": strand,
                "family": "built into step-end (engine/v2/session.py): step-end runs it at every step, "
                          "`check` by hand does not",
                "steps": [{k: e[k] for k in ("step", "severity", "params", "source", "reason", "rules", "origin")}],
                "cache": "never cached: measured at every step-end"}
    if chk is None:
        raise KeyError(cid)
    sts = list(steps) if steps else _steps_of(cid, genre, strand)
    per = []
    for st in sts or [None]:
        e = CF.effective(cid, st, genre, strand)
        per.append({k: e[k] for k in ("step", "severity", "params", "source", "reason", "rules", "origin")})
    how, own = _how(chk, spec.get("what"))
    if not CC.cacheable(cid, sts[0] if sts else None):
        cache = "never cached: measured on every run"
    else:
        cache = "cached per check: reused while nothing it read (the inputs `reads` names) has changed"
    if cid in MEMO:
        cache += "; " + MEMO[cid]
    return {"id": cid, "what": spec.get("what") or "", "how": how, "how_from_docstring": own,
            "reads": [f"{n}: {NEEDS.get(n, n)}" for n in chk.needs],
            "runs_first": [PREFETCH.get(k, k) for k in chk.prefetch],
            "primary": spec.get("primary"), "source": spec.get("source"), "rules": list(spec.get("rules") or []),
            "family": _family(chk), "genre": genre, "strand": strand, "steps": per, "cache": cache}


def text(d):
    import json
    out = [d["id"], f"  what:    {d['what'] or '-'}", f"  how:     {d['how']}"]
    out.append("  reads:   " + "; ".join(d["reads"]))
    if d["runs_first"]:
        out.append("  runs:    " + "; ".join(d["runs_first"]))
    out.append(f"  numbers: {d['source'] or '-'}")
    if d["rules"]:
        out.append("  rules:   " + ", ".join(d["rules"]))
    out.append(f"  config:  genre {d['genre'] or '(base)'}" + (f", strand {d['strand']}" if d["strand"] else "") +
               (f"; a bare value sets `{d['primary']}`" if d["primary"] else ""))
    for s in d["steps"]:
        line = f"    {s['step'] or '(no step)'}: {s['severity']} {json.dumps(s['params'])}"
        out.append(line)
        extra = [f"set by {' > '.join(s['origin'])}"]
        if s["source"] and s["source"] != d["source"]:
            extra.append(f"source: {s['source']}")
        if s["reason"]:
            extra.append(f"reason: {s['reason']}")
        out.append("      " + "; ".join(extra))
    out.append(f"  cache:   {d['cache']}")
    if d["family"]:
        out.append(f"  family:  {d['family']}")
    return "\n".join(out)
