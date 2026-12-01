"""The v2 step library (docs/V2.md 2.1): twelve steps, the layer each owns, the merges, the bass homes.

The data lives in engine/v2/steps.json; this module loads it once and answers questions about it.

  steps()                  the 12 step dicts in library order
  step(id)                 one step dict (KeyError on an unknown id)
  layers()                 the 11 layers in merge order (brief ... master)
  merge(id)                a named merge preset (song, loop) or None
  check_merge(id, members) problems with a workflow's merge ([] = fine): any 2-3 step merge (custom_merge), Song and
                           Loop checked against their presets
  unit_docs(uid, members, genre)  a unit's docs in reading order (merge doc, then each member's)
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
import re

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
        assert set(m.get("allowed", [])) <= set(ids), f"steps.json: merge {m['id']} allows an unknown step"
    assert set(L["custom_merge"]["never"]) <= set(ids), "steps.json: custom_merge.never names an unknown step"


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


def lead_mode(m):
    """The canonical lead mode (V2 9): instrument | vocal_ready | voice; accepts the alias vocal-ready. Raises
    KeyError for anything else."""
    L = lib()
    m = L.get("lead_mode_aliases", {}).get(m, m)
    if m not in L["lead_modes"]:
        raise KeyError(f"lead mode '{m}' is not one of {L['lead_modes']}")
    return m


def merge(mid):
    """A named merge preset (song, loop) or None."""
    for m in lib()["merges"]:
        if m["id"] == mid:
            return m
    return None


def merge_ids():
    return [m["id"] for m in lib()["merges"]]


MERGE_ID_RE = re.compile(r"^[a-z][a-z0-9_]*$")


def check_merge(mid, members):
    """Problems with a workflow merging `members` under the unit id `mid` ([] = fine). V2 2.1 (clarified 2026-11-30):
    any merge of 2-3 steps in a genre's row is allowed; Song (exactly Harmony + Melody) and Loop (Groove plus any of
    Palette, Melody, Harmony) are named presets whose ids carry their definition. Any other id is a custom merge of
    2-3 library steps (`custom_merge` in steps.json); the fixed head and tail (brief; mix, holistic, master) never
    merge. The ownership diff of a merged unit covers exactly its members' layers."""
    cm = lib()["custom_merge"]
    errs = []
    if not isinstance(members, list):
        return [f"merge '{mid}': steps must be a list"]
    unknown = [s for s in members if s not in step_ids()]
    if unknown:
        errs.append(f"merge '{mid}': unknown steps {unknown}")
    if len(set(members)) != len(members):
        errs.append(f"merge '{mid}': a step is listed twice")
    if not (cm["min_steps"] <= len(members) <= cm["max_steps"]):
        errs.append(f"merge '{mid}' merges {len(members)} step(s): a merge has {cm['min_steps']}-{cm['max_steps']}")
    fixed = [s for s in members if s in cm["never"]]
    if fixed:
        errs.append(f"merge '{mid}': {fixed} always run alone (the fixed head and tail: {', '.join(cm['never'])})")
    m = merge(mid)
    if m is None:
        if not (isinstance(mid, str) and MERGE_ID_RE.match(mid)):
            errs.append(f"merge id '{mid}' must be lower case letters, digits and _ (e.g. 'dx', 'groove_harmony')")
        elif mid in step_ids():
            errs.append(f"merge id '{mid}' is a library step id: name the merged unit something else")
        return errs
    if m.get("exact") and sorted(members) != sorted(m["steps"]):
        errs.append(f"merge '{mid}' is the named preset {'+'.join(m['steps'])}, not {'+'.join(members)} "
                    "(give a custom merge its own id)")
    if not m.get("exact"):
        missing = [s for s in m.get("required", []) if s not in members]
        extra = [s for s in members if s not in m.get("allowed", m["steps"])]
        if missing:
            errs.append(f"merge '{mid}' (the named preset) must include {missing}")
        if extra:
            errs.append(f"merge '{mid}' (the named preset) may only merge {m.get('allowed', m['steps'])}, not {extra} "
                        "(give a custom merge its own id)")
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
    """Paths (repo-relative) of the docs a step agent and its reviewer read (V2 section 12). For a named merge id the
    merge doc (docs/steps/song.md, loop.md) is returned; the caller adds the merged steps' docs (`unit_docs`)."""
    d = lib()["docs"]
    out = {"knowledge": d["knowledge"].format(step=sid), "review": d["review"].format(step=sid)}
    if genre:
        out["genre"] = d["genre"].format(step=sid, genre=genre)
        out["genre_review"] = d["genre_review"].format(step=sid, genre=genre)
    return out


def unit_docs(uid, members, genre=None, kinds=("knowledge", "genre"), repo=None):
    """The docs of one unit, in reading order: for any merged unit the general merge doc (docs/steps/merge.md), for
    a named merge (Song, Loop) its own merge doc next, then every member step's docs. kinds: which of
    knowledge, genre, review, genre_review. A genre doc whose first line after the title says `Replaces:
    docs/steps/<step>.md` replaces the shared one (docs/steps/README.md, point 4). Only existing files are returned
    when `repo` is given (the repo root); otherwise every path."""
    ids = ([uid] if merge(uid) is not None and uid not in members else []) + list(members)
    out = []
    if len(members) > 1 and "knowledge" in kinds:  # any merged unit: the general merge doc (docs/steps/merge.md)
        gm = lib()["docs"]["knowledge"].format(step="merge")
        if repo is None or os.path.exists(os.path.join(repo, gm)):
            out.append(gm)
    for sid in ids:
        d = docs_for(sid, genre)
        replaced = False
        if repo and genre and "genre" in d:
            gp = os.path.join(repo, d["genre"])
            if os.path.exists(gp):
                with open(gp) as f:
                    head = f.read(2000)
                replaced = re.search(r"^Replaces:\s*docs/steps/" + re.escape(sid) + r"\.md", head, re.M) is not None
        for k in kinds:
            if k not in d:
                continue
            if replaced and k in ("knowledge", "review"):
                continue
            p = d[k]
            if repo is None or os.path.exists(os.path.join(repo, p)):
                if p not in out:
                    out.append(p)
    return out


def checks_for(sid):
    """The default check ids of a step (the registry extension point), plus the checks common to every step."""
    return list(lib()["common_checks"]) + list(step(sid).get("checks", []))


def views_for(sid):
    return list(step(sid).get("views", []))
