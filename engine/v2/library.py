"""The v2 step library (docs/V2.md 2.1): twelve steps, the layer each owns, the sanctioned merges, the bass homes.

The data lives in engine/v2/steps.json; this module loads it once and answers questions about it.

  steps()                  the 12 step dicts in library order
  step(id)                 one step dict (KeyError on an unknown id)
  layers()                 the 11 layers in merge order (brief ... master)
  merge(id)                a sanctioned merge (song, loop) or None
  check_merge(id, members) problems with a workflow's use of a merge ([] = fine)
  unit_layers(unit_steps)  the layers a unit (one step, or a merge's steps) owns; "all" for the holistic pass
  docs_for(step, genre)    the knowledge and reviewer doc paths of V2 section 12 (they may not exist yet)

Extension points (for the next build steps, V2 sections 6 and 6.1):
  - each step's `checks` is the list of check ids (engine/checks registry) the step runs by default; the two
    checks common to every step (`common_checks`: scope.layer_ownership, ledger.block_shape) are run by
    engine/v2/session.py at step-end and need no registry. A genre's checks.json will extend/override these.
  - each step's `views` names the visualizations of V2 6.1; a views module can map these names to renderers.
"""
import json
import os

_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "steps.json")
_LIB = None


def lib():
    """The parsed steps.json (cached)."""
    global _LIB
    if _LIB is None:
        with open(_PATH) as f:
            _LIB = json.load(f)
        _validate(_LIB)
    return _LIB


def _validate(L):
    ids = [s["id"] for s in L["steps"]]
    assert len(ids) == 12 and len(set(ids)) == 12, "steps.json: the library has exactly 12 distinct steps"
    owned = [s["layers"][0] for s in L["steps"] if s["layers"] != "all"]
    assert owned == L["layers"], "steps.json: every step but holistic owns one layer, in merge order"
    for m in L["merges"]:
        assert set(m["steps"]) <= set(ids), f"steps.json: merge {m['id']} names an unknown step"


def steps():
    return lib()["steps"]


def step_ids():
    return [s["id"] for s in steps()]


def step(sid):
    for s in steps():
        if s["id"] == sid:
            return s
    raise KeyError(f"unknown step '{sid}' (the library: {', '.join(step_ids())})")


def layers():
    return list(lib()["layers"])


def merge(mid):
    for m in lib()["merges"]:
        if m["id"] == mid:
            return m
    return None


def merge_ids():
    return [m["id"] for m in lib()["merges"]]


def check_merge(mid, members):
    """Problems with a workflow merging `members` under the name `mid`. Only the library's sanctioned merges are
    allowed (V2 2.1: Song = Harmony + Melody, Loop = Palette + Groove + the hook); the ownership diff of a merged
    step covers exactly its members' layers."""
    m = merge(mid)
    if m is None:
        return [f"merge '{mid}' is not a sanctioned merge (the library has: {', '.join(merge_ids())}); "
                "a new merge is a library change (engine/v2/steps.json), not a workflow one"]
    errs = []
    unknown = [s for s in members if s not in step_ids()]
    if unknown:
        errs.append(f"merge '{mid}': unknown steps {unknown}")
    if len(set(members)) != len(members):
        errs.append(f"merge '{mid}': a step is listed twice")
    if m.get("exact") and sorted(members) != sorted(m["steps"]):
        errs.append(f"merge '{mid}' is exactly {'+'.join(m['steps'])}, not {'+'.join(members)}")
    if not m.get("exact"):
        missing = [s for s in m.get("required", []) if s not in members]
        extra = [s for s in members if s not in m.get("allowed", m["steps"])]
        if missing:
            errs.append(f"merge '{mid}' must include {missing}")
        if extra:
            errs.append(f"merge '{mid}' may only merge {m.get('allowed', m['steps'])}, not {extra}")
        if len(members) < 2:
            errs.append(f"merge '{mid}' needs at least two steps")
    return errs


def unit_layers(unit_steps):
    """The layers a unit owns: the union of its steps' layers, or "all" if the unit is the holistic pass."""
    out = []
    for sid in unit_steps:
        ly = step(sid)["layers"]
        if ly == "all":
            return "all"
        out += [x for x in ly if x not in out]
    return out


def docs_for(sid, genre=None):
    """Paths (repo-relative) of the docs a step agent and its reviewer read (V2 section 12). For a merge id the
    merge doc (docs/steps/song.md, loop.md) is returned; the caller adds the merged steps' docs."""
    d = lib()["docs"]
    out = {"knowledge": d["knowledge"].format(step=sid), "review": d["review"].format(step=sid)}
    if genre:
        out["genre"] = d["genre"].format(step=sid, genre=genre)
        out["genre_review"] = d["genre_review"].format(step=sid, genre=genre)
    return out


def checks_for(sid):
    """The default check ids of a step (the registry extension point), plus the checks common to every step."""
    return list(lib()["common_checks"]) + list(step(sid).get("checks", []))


def views_for(sid):
    return list(step(sid).get("views", []))
