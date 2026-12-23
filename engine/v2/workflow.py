"""Genre workflow manifests: engine/genres/<genre>/workflow.json (docs/V2.md 2.2 and section 12).

A workflow says which library steps run for a genre, in what order, which are merged, light or skipped, where a step
loops back, the genre's default tie-breaker between steps, where the bass belongs, and the model per step.

Schema (every key but `about`, `source`, `light`, `either_order`, `tempo_key` and `models.per_step` is required):

  {
    "genre": "jazz_swing_combo",           the folder name
    "about": "...", "source": "...",       free text: what the order rests on
    "steps": ["brief", "palette", ...],    the run order of UNITS: a library step id, or the id of a merge declared
                                           under "merge". Starts with "brief"; ends "mix", "holistic", "master".
    "merge": [{"id": "song", "steps": ["harmony", "melody"]}],
                                           any 2-3 step merge (V2 2.1): the named presets Song and Loop, or a custom
                                           id such as "dx" for [D+X] (library.check_merge). The unit owns every
                                           member's layers
    "light": ["palette"],                  steps run light (V2's "( )"): same ownership, a short pass
    "either_order": [["loop", "groove"]],  adjacent units that may start in either order (V2's "⇄")
    "skip": ["detail"],                    library steps that never run for this genre
    "loops_back": [{"from": "performance", "to": "parts", "mutual": true, "why": "..."}],
                                           the sanctioned reopen edges (V2 section 7). `from`/`to` are units, or steps
                                           inside a merge (mapped to their unit); mutual = both directions. A genre
                                           that runs Detail must have mix -> detail (Mix's rides are Detail's)
    "priority": [["melody", "performance"], ["mix"]],
                                           the default tie-breaker (V2 7.3): tiers, highest first. A conflict between
                                           steps in different tiers goes to the higher tier without a ruling; steps
                                           in the same tier, or not listed, need the resolver
    "bass": "parts",                       the bass home: groove | parts | harmony (V2 2.1), or a split by bass kind
                                           (role-based, for genres whose basses differ in kind, e.g. folk-for-trap):
                                           {"default": "parts", "by_role": {"808": "groove", "sub": "groove"},
                                            "by_type": {"upright": "parts"}}: a bass track's home is by_role[role],
                                           else by_type[instrument type], else default (layers.bass_home)
    "tempo_key": "harmony",                optional: the layer that locks tempo and key. Derived when absent (the
                                           first musical layer of the first unit that owns one, V2 2.1: "proposed in
                                           Brief, then locked by the first musical step"); validated when present
    "brief_keys": {"pocket": "reason"},     optional: brief.json keys the genre's docs add beyond the shared ones
                                           (hiphop `pocket`, electronic `cut`): key -> the doc rule that asks for it;
                                           layers.validate accepts them in this genre's brief and nowhere else
    "models": {"creative": "opus", "reviewer": "sonnet", "resolver": "opus", "per_step": {"master": "opus"}}
                                           the model per step (V2 section 10). A session's creative-model override
                                           (prompt time, `tools/v2.py init --creative-model`) replaces the creative
                                           model of every step agent and is recorded in the scorecard
  }

Every library step appears in one unit (alone or merged) or in `skip`. A step may appear in a second unit only when
both are merges (psytrance: Loop[P+G] then [P+M]); its layer is then owned by each of those units in turn.

  load(genre)            the validated workflow (raises WorkflowError listing every problem)
  validate(wf)           the list of problems ([] = valid)
  units(wf)              [{"id", "steps", "layers", "light"}] in run order
  unit_of(wf, step)      the first unit id that runs a step (None if skipped)
  units_of(wf, step)     every unit id that runs a step, in run order
  tempo_layer(wf)        the layer that holds bpm and key
  brief_keys(wf)         the genre's extra brief.json keys ({key: reason})
  model_for(wf, unit, role="creative", override=None)
  steps_run_cap(wf)      the hard cap on steps run per track: 2 x the number of units (V2 section 12)
"""
import json
import os

from . import library as L
from . import ENGINE

GENRES = os.path.join(ENGINE, "genres")
ROLES = ("creative", "reviewer", "resolver")


class WorkflowError(ValueError):
    pass


def path_for(genre):
    return os.path.join(GENRES, genre, "workflow.json")


def genres():
    """Genres that have a workflow file."""
    if not os.path.isdir(GENRES):
        return []
    return sorted(g for g in os.listdir(GENRES) if os.path.exists(path_for(g)))


def load(genre_or_path):
    p = genre_or_path if genre_or_path.endswith(".json") else path_for(genre_or_path)
    if not os.path.exists(p):
        raise WorkflowError(f"no workflow file {p} (genres with one: {', '.join(genres()) or 'none'})")
    with open(p) as f:
        wf = json.load(f)
    errs = validate(wf, folder=os.path.basename(os.path.dirname(os.path.abspath(p))))
    if errs:
        raise WorkflowError(f"{p}:\n  " + "\n  ".join(errs))
    return wf


def _merges(wf):
    return {m.get("id"): m.get("steps", []) for m in wf.get("merge", [])}


def units(wf):
    mg = _merges(wf)
    light = set(wf.get("light", []))
    out = []
    for u in wf["steps"]:
        st = mg.get(u, [u])
        # light: the members run light (V2's "( )"), e.g. ["harmony"] in Loop[P+G+(H)]; [] = a full pass
        out.append({"id": u, "steps": list(st), "layers": L.unit_layers(st),
                    "light": [s for s in st if s in light] or ([u] if u in light else [])})
    return out


def unit_ids(wf):
    return list(wf["steps"])


def unit_of(wf, sid):
    for u in units(wf):
        if sid == u["id"] or sid in u["steps"]:
            return u["id"]
    return None


def units_of(wf, sid):
    return [u["id"] for u in units(wf) if sid == u["id"] or sid in u["steps"]]


def unit(wf, uid):
    for u in units(wf):
        if u["id"] == uid:
            return u
    raise KeyError(f"workflow {wf.get('genre')}: no unit '{uid}' (units: {', '.join(unit_ids(wf))})")


BAND_STEPS = ("groove", "parts")   # the steps that write the band under the lead


def unwritten_band(wf, layers, done=()):
    """The units that still have to write the band (Groove, Parts): not passed (`done`: the passed units) and none of
    their band layers holds a pattern yet. What a render says about the whole band (a ringing tone, a jump at a
    boundary) is no verdict while this names anyone (040 G3, G4)."""
    out = []
    for u in units(wf):
        own = [s for s in BAND_STEPS if s in u["steps"]]
        if own and u["id"] not in done and not any((layers.get(ly) or {}).get("patterns") for ly in own):
            out.append(u["id"])
    return out


def tempo_layer(wf):
    """The layer that locks bpm and key: the first musical layer (library order: harmony, melody, groove, form,
    parts) of the first unit, in run order, that owns any."""
    if wf.get("tempo_key"):
        return wf["tempo_key"]
    return _derived_tempo(wf)


def _derived_tempo(wf):
    mus = L.lib()["musical_layers"]
    for u in units(wf):
        if u["layers"] == "all":
            continue
        for ly in mus:
            if ly in u["layers"]:
                return ly
    return None


def steps_run_cap(wf):
    return L.lib()["steps_run_cap_factor"] * len(wf["steps"])


def model_for(wf, uid, role="creative", override=None):
    """The model for a unit's agent. role: creative (the step agent), reviewer, resolver. The session's creative
    override (V2 section 10) wins for creative agents over the genre default and per-step entries."""
    if role not in ROLES:
        raise ValueError(f"role must be one of {ROLES}")
    m = wf.get("models", {})
    if role == "creative":
        if override:
            return override
        return m.get("per_step", {}).get(uid, m.get("creative", L.lib()["models"]["creative"]))
    return m.get(role, L.lib()["models"][role])


def priority_rank(wf, sid):
    """The tier index of a step or unit in the genre's priority (0 = highest), or None if unranked."""
    u = unit_of(wf, sid) or sid
    for i, tier in enumerate(wf.get("priority", [])):
        if sid in tier or u in tier or any(unit_of(wf, x) == u for x in tier):
            return i
    return None


def tie_break(wf, a, b):
    """The winner of a conflict between steps (or units) a and b by the genre's default order, or None when the
    order does not decide it (same tier, or one is unranked): then the resolver rules (V2 7.3)."""
    ra, rb = priority_rank(wf, a), priority_rank(wf, b)
    if ra is None or rb is None or ra == rb:
        return None
    return a if ra < rb else b


def validate(wf, folder=None):
    errs = []
    lib = L.lib()
    ids = L.step_ids()
    known = {"genre", "about", "source", "steps", "merge", "light", "either_order", "skip", "loops_back",
             "priority", "bass", "tempo_key", "models", "brief_keys", "_note"}
    for k in wf:
        if k not in known and not k.startswith("_"):
            errs.append(f"unknown key '{k}'")
    for k in ("genre", "steps", "merge", "skip", "loops_back", "priority", "bass", "models"):
        if k not in wf:
            errs.append(f"missing required key '{k}'")
    if errs:
        return errs
    bk = wf.get("brief_keys")
    if bk is not None:
        if not isinstance(bk, dict):
            errs.append("brief_keys must be an object {key: reason}")
        else:
            from v2 import layers as LY
            for k, why in bk.items():
                if not (isinstance(why, str) and why.strip()):
                    errs.append(f"brief_keys.{k}: needs a reason (the doc rule that asks for it)")
                own = LY.TOP.get(k)
                if any(k in v for ly, v in LY.LAYER_KEYS.items() if ly != "brief") or (own and own != "brief"):
                    errs.append(f"brief_keys.{k}: another layer owns this key")
    if folder and wf["genre"] != folder:
        errs.append(f"genre '{wf['genre']}' does not match its folder '{folder}'")
    mg = {}
    for m in wf["merge"]:
        if not isinstance(m, dict) or "id" not in m or "steps" not in m:
            errs.append(f"merge entry {m!r} needs 'id' and 'steps'")
            continue
        if m["id"] in mg:
            errs.append(f"merge '{m['id']}' declared twice")
        errs += L.check_merge(m["id"], m["steps"])
        mg[m["id"]] = m["steps"]
    seen = {}
    for u in wf["steps"]:
        if u in mg:
            members = mg[u]
        elif u in ids:
            members = [u]
        else:
            errs.append(f"steps: '{u}' is neither a library step ({', '.join(ids)}) nor a declared merge")
            continue
        for s in members:
            if s in seen:
                if not (u in mg and seen[s] in mg):
                    errs.append(f"step '{s}' runs twice (in '{seen[s]}' and '{u}'): a step may sit in a second unit "
                                "only when both units are merges (V2 2.2, psytrance Loop[P+G] -> [P+M])")
                continue
            seen[s] = u
    for m in mg:
        if m not in wf["steps"]:
            errs.append(f"merge '{m}' is declared but not in steps")
    for s in wf["skip"]:
        if s not in ids:
            errs.append(f"skip: unknown step '{s}'")
        elif s in seen:
            errs.append(f"step '{s}' is both run (in '{seen[s]}') and skipped")
        elif not L.step(s).get("skippable"):
            errs.append(f"step '{s}' cannot be skipped (V2 2.1)")
    missing = [s for s in ids if s not in seen and s not in wf["skip"]]
    if missing:
        errs.append(f"steps neither run nor skipped: {missing} (every library step is in one unit or in skip)")
    if wf["steps"][:1] != lib["fixed_head"]:
        errs.append(f"the order must start with {lib['fixed_head']}")
    if wf["steps"][-3:] != lib["fixed_tail"]:
        errs.append(f"the order must end {' -> '.join(lib['fixed_tail'])} (V2 2.2: every row ends Mix, Holistic, Master)")
    for s in wf.get("light", []):
        if s not in seen:
            errs.append(f"light: '{s}' is not a step that runs")
    order = wf["steps"]
    for pair in wf.get("either_order", []):
        if not (isinstance(pair, list) and len(pair) == 2 and all(p in order for p in pair)):
            errs.append(f"either_order: {pair!r} must be two units of steps")
        elif abs(order.index(pair[0]) - order.index(pair[1])) != 1:
            errs.append(f"either_order: {pair} must be adjacent in steps")
    valid_ref = set(order) | set(seen)
    for e in wf["loops_back"]:
        if not isinstance(e, dict) or "from" not in e or "to" not in e:
            errs.append(f"loops_back entry {e!r} needs 'from' and 'to'")
            continue
        for k in ("from", "to"):
            if e[k] not in valid_ref:
                errs.append(f"loops_back: '{e[k]}' is not a step or unit that runs")
        if e.get("from") in valid_ref and e.get("to") in valid_ref and not e.get("mutual"):
            fu = seen.get(e["from"], e["from"])
            tu = seen.get(e["to"], e["to"])
            if order.index(fu) <= order.index(tu):
                errs.append(f"loops_back {e['from']} -> {e['to']}: a loop-back goes to an earlier unit "
                            "(set mutual: true for a two-way edge)")
    # Mix's section rides are Detail's automation: wherever Detail runs, Mix may ask it (031 retro G22)
    du = seen.get("detail")
    if du and "mix" in order and not any(
            isinstance(e, dict) and seen.get(e.get("from"), e.get("from")) == "mix"
            and seen.get(e.get("to"), e.get("to")) == du for e in wf["loops_back"]):
        errs.append(f"loops_back: mix -> {'detail' if du == 'detail' else du} is missing (every genre that runs Detail "
                    "lets Mix request its rides: docs/steps/mix.md)")
    pr = [x for tier in wf["priority"] for x in tier]
    for x in pr:
        if x not in valid_ref:
            errs.append(f"priority: '{x}' is not a step or unit that runs")
    if len(pr) != len(set(pr)):
        errs.append("priority: a step is listed in two tiers")
    errs += _check_bass(wf["bass"], lib, seen)
    derived = _derived_tempo(wf) if not errs else None
    if wf.get("tempo_key"):
        if wf["tempo_key"] not in lib["musical_layers"]:
            errs.append(f"tempo_key must be a musical layer {lib['musical_layers']}")
        elif derived and wf["tempo_key"] != derived:
            errs.append(f"tempo_key '{wf['tempo_key']}' is not the first musical step's layer ('{derived}')")
    m = wf["models"]
    for r in ROLES:
        if r in m and not (isinstance(m[r], str) and m[r]):
            errs.append(f"models.{r} must be a model name")
    rm = m.get("resolver")
    if isinstance(rm, str) and not any(x in rm.lower() for x in lib.get("resolver_models", ["opus", "fable"])):
        errs.append(f"models.resolver '{rm}' must be one of {lib.get('resolver_models')} (V2 7.3)")
    for k in m:
        if k not in ROLES + ("per_step",):
            errs.append(f"models: unknown key '{k}'")
    for k in m.get("per_step", {}):
        if k not in valid_ref:
            errs.append(f"models.per_step: '{k}' is not a step or unit that runs")
    return errs


def _check_bass(b, lib, seen):
    from .layers import BASS_ROLES, BASS_TYPES
    errs = []
    homes = lib["bass_homes"]
    if isinstance(b, dict):
        for k in b:
            if k not in lib["bass_split"]["keys"] and not k.startswith("_"):
                errs.append(f"bass: unknown key '{k}' (a split is default, by_role, by_type)")
        if "default" not in b:
            errs.append("bass: a split needs a default home")
        named = [("default", b.get("default"))]
        for key, kinds in (("by_role", BASS_ROLES), ("by_type", BASS_TYPES)):
            m = b.get(key) or {}
            if not isinstance(m, dict):
                errs.append(f"bass.{key} must map a bass kind to a home")
                continue
            for kind, h in m.items():
                if kind not in kinds:
                    errs.append(f"bass.{key}: '{kind}' is not a bass {key[3:]} ({', '.join(sorted(kinds))})")
                named.append((f"{key}.{kind}", h))
        if not (b.get("by_role") or b.get("by_type")):
            errs.append("bass: a split names at least one kind in by_role or by_type (else write the single home)")
    elif isinstance(b, str):
        named = [("bass", b)]
    else:
        return ["bass is a home (groove | parts | harmony) or a split {default, by_role, by_type}"]
    for where, h in named:
        if h not in homes:
            errs.append(f"{where}: bass home must be one of {homes}")
        elif h not in seen:
            errs.append(f"{where}: bass home '{h}' is skipped")
    return errs


def _bass_text(b):
    from .layers import describe_bass
    return describe_bass(b)


def describe(wf):
    """One line per unit, for `tools/v2.py workflow show`."""
    lines = [f"{wf['genre']}: {len(wf['steps'])} units, hard cap {steps_run_cap(wf)} steps run, bass in "
             f"{_bass_text(wf['bass'])}, tempo and key locked by {tempo_layer(wf)}"]
    for i, u in enumerate(units(wf), 1):
        mark = f" (light: {','.join(u['light'])})" if u["light"] else ""
        lay = "all" if u["layers"] == "all" else ",".join(u["layers"])
        lines.append(f"  {i:2d}. {u['id']}{mark}: owns {lay}; model {model_for(wf, u['id'])}")
    lines.append(f"  skip: {', '.join(wf['skip']) or '-'}")
    for e in wf["loops_back"]:
        lines.append(f"  loop-back: {e['from']} {'<->' if e.get('mutual') else '->'} {e['to']}  ({e.get('why', '')})")
    lines.append("  priority: " + (" > ".join("/".join(t) for t in wf["priority"]) or "-"))
    return "\n".join(lines)


def brief_keys(wf):
    """The genre's extra brief.json keys ({key: reason}; {} when it adds none)."""
    v = (wf or {}).get("brief_keys")
    return dict(v) if isinstance(v, dict) else {}
