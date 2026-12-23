"""Input packs: what each v2 agent receives, and nothing more (docs/V2.md 2.4, 3.3, 7.3; prompts/v2/).

Every pack is a dict (JSON for the orchestrator) and a markdown rendering (the agent's input). The markdown pastes the
docs' text whole by default (`inline=True`; the agent read every one whole anyway, and each read is a turn);
`inline=False` (tools/v2.py --no-inline) only names them by path.

  step_pack(sdir, unit)       the step agent (prompts/v2/step.md): its unit's step docs and genre configs (a named
                              merge's doc first), the original prompt, the ledger's current blocks (current_blocks)
                              with the locks in force, its own layers as they are now (own_layers, up to
                              OWN_LAYERS_CHARS), the latest render's readout (render_readout: the latest try, else the
                              latest ledger block's render), the
                              open items handed forward, why it runs (first run, a request, a ruling, an invalidation,
                              a review fix with the reviewer's items), the lead mode, its layers and its enqueue rights.
                              Mix's adds every ride into a return and which returns are missing. A ported track
                              (engine/v2/port.py) adds "The port": the mode, the source, the reference and what to keep.
  review_pack(sdir, unit)     the reviewer (prompts/v2/reviewer.md, Sonnet): the reviewer docs ([judge] goals) of the
                              unit, the OUTPUT (its layers, its ledger block, the mechanical check results with warns
                              as context, the latest views; for performance and melody each section's statement,
                              lead and soloist; for parts each part's register per section beside its functions and
                              doublings; for the holistic pass every change record with its layer, the layer diff
                              against the layers before the pass and the worklist from the scorecard, in place of the
                              layers whole), the brief
                              and the original prompt (the brief's and
                              other goals cite it as evidence; the reviewer judges compliance, never the mood). NEVER the producer's reasoning: no journal,
                              no knowledge docs, no request text, no earlier verdict's discussion.
  resolver_pack(sdir)         the resolver (prompts/v2/resolver.md): the full step docs and genre configs of ONLY the
                              involved units, the rule ids as pointers, each request and its reason, the ledger, the
                              locks, the original prompt and the failing check results. Never an uninvolved unit's docs.
  holistic_pack(sdir)         the holistic pass (prompts/v2/holistic.md): the holistic docs, the prompt, the ledger,
                              every open item, the latest render's readout; no enqueue rights.

  current_blocks(L, st)       the latest block of each unit; in a later pass, the pass's block of each unit it re-runs
                              (resolver blocks and the pass's released blocks kept); ledger_current_text renders them
                              with a pointer to `ledger show` for the rest. The resolver and retro keep the whole ledger.

  original_prompt(sdir)       sessions/NNN/original_prompt.md (tools/v2.py init --prompt / --prompt-file), else
                              brief.json "prompt"
"""
import json
import os

from . import REPO
from . import layers as LY
from . import ledger as LG
from . import library as LIB
from . import queue as QU
from . import workflow as W

PROMPT_FILE = "original_prompt.md"
LEAD_NOTES = {
    "instrument": "Lead instrument (default, V2 9): an instrument plays the lead; Performance performs it first.",
    "vocal_ready": "Vocal-ready (V2 9): NO lead instrument in the mix. The melody layer is the guide melody for a "
                   "voice the user adds elsewhere: it is exported as exports/guide_melody.mid with a reference stem "
                   "on a simple instrument (tools/v2.py export-guide), the vocal range (300 Hz-3 kHz) is kept clear "
                   "(parts.vocal_window) and fills are placed between the vocal phrases, never under them "
                   "(tools/v2.py lead-check). A lead-role track may exist only as the muted guide.",
}


def _rel(p):
    return os.path.relpath(p, REPO) if os.path.isabs(p) else p


def _read(p):
    full = p if os.path.isabs(p) else os.path.join(REPO, p)
    with open(full) as f:
        return f.read()


def _ctx(sdir):
    from . import session as SS
    st = SS.load_state(sdir)
    return st, SS.workflow_of(st)


def original_prompt(sdir):
    p = os.path.join(sdir, PROMPT_FILE)
    if os.path.exists(p):
        with open(p) as f:
            return f.read().strip()
    br = LY.read_layers(os.path.join(sdir, "project")).get("brief", {})
    return br.get("prompt") or ""


def lead_mode(sdir, st=None):
    br = LY.read_layers(os.path.join(sdir, "project")).get("brief", {})
    return LIB.lead_mode(br.get("lead_mode") or (st or {}).get("lead_mode") or "instrument")


def port_info(sdir, st, unit, u):
    """The port this session came from (engine/v2/port.py; V2 7.6), as the step pack shows it, or None."""
    from . import port as PT
    br = LY.read_layers(os.path.join(sdir, "project")).get("brief", {})
    blk = br.get("port") or (st.get("port") and {"mode": st["port"]["mode"], "source": st["port"]["source"]})
    if not blk:
        return None
    rerun = list((st.get("port") or {}).get("rerun") or blk.get("rerun") or [])
    return {"mode": blk.get("mode"), "source": blk.get("source"), "reason": blk.get("reason"),
            "reference": blk.get("reference"), "keeps": blk.get("keeps"), "locked": blk.get("locked"),
            "rerun": rerun, "rerun_here": unit in rerun,
            "ported_here": unit in PT.ported_units(st), "sound": bool(set(u["steps"]) & PT.SOUND_STEPS),
            "steps": u["steps"], "fill": PT.fill_units(st), "fill_here": PT.fill_units(st).get(unit) or [],
            "fill_allow": PT.fill_allow(sdir, st, unit)}


PORT_NOTES = {
    "essence": "This track is an **essence port** of a v1 song. Keep its essence: the theme and the feeling, and the "
               "elements that make it recognisable as `port.keeps` in the brief names them (the hook motif, the "
               "harmonic colour, the tempo feel, the form idea). Everything else is yours to change. The reference "
               "is reference, not notes to copy: the new song should be recognisable as that one, and new "
               "(brief.general.R17, R18, song.general.R9).",
    "composition": "This track is a **composition port** of a v1 song. Its composition (harmony, melody, groove, form, "
                   "the parts' notes) is kept as written and locked by the port's ledger block; everything about "
                   "sound is redone. Cast every instrument fresh from the bank or the genre pool: no v1 instrument, "
                   "level, send, FX or master setting is carried over or used as a target (palette.general.R20, "
                   "mix.general.R31). A kept part that does not fit its new instrument goes back through a request "
                   "naming the port lock (`--lock L<n>`): the changed layer is locked again at step-end.",
}


def port_md(pt):
    src = pt.get("source") or {}
    L = ["", "## The port", "", PORT_NOTES.get(pt["mode"], ""),
         f"Source: v1 track {src.get('id') or src.get('session') or '?'} ({src.get('title') or 'untitled'}); "
         f"reason: {pt.get('reason') or '-'}."]
    if pt.get("reference"):
        L.append(f"Reference: `{pt['reference']}` (read it whole before you decide anything that it touches).")
    if pt["mode"] == "essence":
        if "brief" in pt["steps"]:
            L.append("You write `port.keeps` in the brief: the recognisability elements this version keeps, one "
                     "short line each (at least one). `port.source` and `port.mode` are locked.")
        elif pt.get("keeps"):
            L.append("The brief keeps: " + "; ".join(str(k) for k in pt["keeps"]))
    else:
        if pt.get("locked"):
            L.append(f"Ported (passed by the port, locked): {', '.join(pt['locked'])}.")
        if pt.get("fill"):
            L.append(f"Kept but failing their checks at the port (run to fill in): {', '.join(pt['fill'])}.")
        if pt.get("fill_here"):
            L.append(f"Your layers hold the v1 track's material, kept and locked by the port, but it fails "
                     f"{', '.join(pt['fill_here'])} (the check results say why). Keep what the v1 track wrote, fill in "
                     "only what those checks ask (a missing field, a sketch, a chart) and say in the ledger what you "
                     "added."
                     + (f" The port locks on your layers ({', '.join(pt['fill_allow'])}) are allowed on this run and "
                        "taken again at step-end at their new value." if pt.get("fill_allow") else ""))
        if pt.get("rerun_here"):
            L.append("Your layers hold the v1 track's material as the port kept it: it is your starting point, not "
                     "locked. Upgrade it (keep what makes it work, improve what does not, for the new instruments) "
                     "rather than writing it anew, and say in the ledger what you kept and what you changed.")
    return L


def ledger_text(sdir):
    L = LG.load(os.path.join(sdir, "ledger.json"))
    return LG.show(L) or "(empty: this is the first step)"


def current_blocks(L, st):
    """The blocks a step agent needs (docs/v2/speed-plan.md "Fewer agent calls"): the latest block of each unit, and
    in a reopened pass (V2 7.4) only this pass's blocks plus the latest block of each unit the pass does not re-run
    (the port, the frozen composition). A unit's earlier blocks are superseded by its later run; the blocks of units
    this pass re-runs, from before the pass, describe layers about to be redone (their locks were released).
    Rulings and reopenings stay. The locks in force are listed apart (locks_in_force), from the whole ledger."""
    from . import session as SS
    blocks = L["blocks"]
    pss = SS.current_pass(st) if st else None
    start = 0
    if pss:   # the pass starts at its reopening block (the last block that released locks)
        start = max((i for i, b in enumerate(blocks) if b.get("released")), default=0)
    rerun = set(pss["units"]) if pss else set()
    keep, latest = [], {}
    for i, b in enumerate(blocks):
        if b.get("step") == "resolver" or (b.get("released") and i >= start):
            keep.append(b)
            continue
        u = b.get("unit")
        if i < start and u in rerun:
            continue
        latest[u] = b
    keep += latest.values()
    return sorted(keep, key=lambda b: b.get("n") or 0)


def ledger_current_text(sdir, st=None):
    """The ledger as a step pack shows it: current_blocks, a pointer to the whole history, the lock count."""
    from . import session as SS
    L = LG.load(os.path.join(sdir, "ledger.json"))
    if not L["blocks"]:
        return "(empty: this is the first step)"
    if st is None:
        st, _ = _ctx(sdir)
    kept = current_blocks(L, st)
    txt = LG.show(dict(L, blocks=kept)).rsplit("\n", 1)[0] if kept else ""
    m, t = LG.effective_locks(L)
    head = (f"({len(kept)} of {len(L['blocks'])} blocks: the latest block of each unit"
            + (", from this pass for the units it re-runs" if SS.current_pass(st) else "")
            + f"; the superseded ones: python3 tools/v2.py ledger show {st['name']})")
    return "\n".join(x for x in (head, txt, f"locks in force: {len(m)} machine-checked, {len(t)} text") if x)


OWN_LAYERS_CHARS = 80000   # about 20k tokens: performance on 030 is 47k characters; every layer (holistic) is 190k


def own_layers(sdir, layers, budget=None):
    """The unit's own layers as they are now, for its pack (the agent reads them anyway), or None when together
    they pass `budget` characters (the holistic pass owns every layer: it reads the ones its items name)."""
    budget = OWN_LAYERS_CHARS if budget is None else budget
    data = LY.read_layers(os.path.join(sdir, "project"))
    out = {ly: data[ly] for ly in layers if ly in data}
    size = sum(len(json.dumps(v, ensure_ascii=False, separators=(",", ":"))) for v in out.values())
    return out if size <= budget else None


def render_readout(sdir, unit, L=None):
    """The latest render's readout for a pack: this unit's latest `tools/v2.py try` (its compact readout), else the
    latest try of any unit, else the latest ledger block's render line."""
    from . import loop as LP
    txt, m = LP.latest_readout(sdir, unit)
    if txt:
        return f"(from try {m['n']} of {m['unit']}, {m['at']})\n{txt}"
    L = L or LG.load(os.path.join(sdir, "ledger.json"))
    for b in reversed(L["blocks"]):
        r = b.get("render") or {}
        if r.get("version") or r.get("readout"):
            return f"(from ledger block #{b['n']}, {b.get('unit')}) {r.get('version') or '-'}: {r.get('readout') or ''}"
    return None


def locks_in_force(sdir):
    L = LG.load(os.path.join(sdir, "ledger.json"))
    m, t = LG.effective_locks(L)
    out = []
    for (ly, pth), lk in sorted(m.items()):
        out.append({"id": lk["id"], "text": lk["text"], "layer": ly, "path": pth, "value": lk.get("value"),
                    "priority": lk.get("priority", 0), "ruling": lk.get("ruling"), "by": lk.get("step")})
    for lk in t:
        out.append({"id": lk["id"], "text": lk["text"], "priority": lk.get("priority", 0), "ruling": lk.get("ruling"),
                    "by": lk.get("step")})
    return out


def unit_docs(wf, uid, kinds, genre=None):
    u = W.unit(wf, uid)
    return LIB.unit_docs(uid, u["steps"], genre or wf["genre"], kinds=kinds, repo=REPO)


def _doc_block(paths, inline):
    lines = []
    for p in paths:
        if inline:
            lines += [f"#### {p}", "", _read(p).strip(), ""]
        else:
            lines.append(f"- `{p}` (read it whole)")
    return lines


def _brief_text(path):
    for p in (path, os.path.join(REPO, path)):
        try:
            with open(p) as f:
                return f.read()
        except OSError:
            pass
    return None


def _why(Q, unit, st):
    """Why this run happens: the queue item it serves (or a first run)."""
    done = {i["id"] for i in Q["items"] if i["status"] in ("done", "dropped")}
    it = next((i for i in Q["items"] if i["unit"] == unit and i["status"] == "running"), None) or \
        next((i for i in Q["items"] if i["unit"] == unit and i["status"] == "pending"
              and all(a in done for a in i["after"])), None)
    if not it:
        from . import session as SS
        pss = SS.current_pass(st)
        if pss and unit in pss["units"] and unit not in SS.passed_units(st):
            return {"kind": pss["kind"], "pass": pss["n"], "spec": pss.get("spec") or pss["reason"],
                    "reason": pss["reason"], "frozen": pss.get("frozen"), "reopened": pss["unit"],
                    "brief": pss.get("brief")}
        ran = unit in SS.passed_units(st)
        return {"kind": "manual" if ran else "first"}
    why = {"kind": it["kind"], "item": it["id"], "spec": it.get("spec"), "reason": it.get("reason"),
           "allow": it.get("allow", [])}
    if it["kind"] == "request":
        q = next((q for q in Q["requests"] if q["id"] == it["ref"]), {})
        why.update({"request": q.get("id"), "from": q.get("from"), "lock": q.get("lock"), "rules": q.get("rules")})
    if it["kind"] == "ruling":
        r = next((r for r in Q["rulings"] if r["id"] == it["ref"]), {})
        why.update({"ruling": r.get("id"), "decisions": r.get("decisions"), "winner": r.get("winner")})
    if it["kind"] == "review_fix":
        why["review_items"] = (Q["review"].get(unit) or {}).get("last", {}).get("items")
    return why


# ---------------------------------------------------------------- step agent

def open_items_forward(sdir, st, Q):
    """The open items a pack hands forward: the queue's, then those of the ledger's current blocks (source `ledger #n`)
    that the queue does not already hold (041 G2: the section said `none` while block #12 had one)."""
    out = list(Q["open_items"])
    have = {str(o.get("text")) for o in out}
    L = LG.load(os.path.join(sdir, "ledger.json"))
    for b in current_blocks(L, st):
        for t in b.get("open") or []:
            if str(t) not in have:
                have.add(str(t))
                out.append({"unit": b.get("unit"), "text": t, "source": f"ledger #{b.get('n')}"})
    return out


def step_pack(sdir, unit, inline=False):
    st, wf = _ctx(sdir)
    unit = QU._unit(wf, unit)
    u = W.unit(wf, unit)
    Q = QU.sync(sdir)
    mode = lead_mode(sdir, st)
    docs = unit_docs(wf, unit, ("knowledge", "genre"))
    ok, why_not = QU.can_enqueue(Q, unit)
    pack = {"role": "step", "session": st["name"], "genre": st["genre"], "unit": unit, "steps": u["steps"],
            "layers": u["layers"], "light": u["light"],
            "model": W.model_for(wf, unit, override=st.get("creative_model")),
            "docs": docs, "prompt": original_prompt(sdir), "lead_mode": mode, "lead_note": LEAD_NOTES[mode],
            "ledger": ledger_current_text(sdir, st), "locks": locks_in_force(sdir),
            "own_layers": own_layers(sdir, LIB.layers() if u["layers"] == "all" else u["layers"]),
            "readout": render_readout(sdir, unit),
            "open_items": open_items_forward(sdir, st, Q),
            "why": _why(Q, unit, st), "may_enqueue": ok, "enqueue_note": why_not, "port": port_info(sdir, st, unit, u),
            "round": QU.next_review_round(Q, unit), "rounds": LIB.lib()["review_rounds"],
            "journal": os.path.join(_rel(sdir), "journal.md"),
            "layer_files": [os.path.join(_rel(sdir), "project", f"{ly}.json") for ly in
                            (LIB.layers() if u["layers"] == "all" else u["layers"])]}
    if "mix" in u["steps"]:
        pack["return_rides"] = return_rides(sdir)
    return pack


def return_rides(sdir):
    """For Mix: every ride the other layers wrote into a return (layers.return_rides), and whether mix.returns builds
    that return yet (031 retro G21: two Detail throws were unheard until Mix happened to build `throw`)."""
    try:
        layers = LY.read_layers(os.path.join(sdir, "project"))
    except LY.LayerError:
        return []
    have = LY._returns(layers)
    return [{"layer": ly, "section": s, "owner": t, "return": rn, "built": rn in have}
            for ly, s, t, rn in LY.return_rides(layers)]


def step_md(pack, inline=True):
    p = pack
    L = [f"# Step: {p['unit']}" + (f" (merges {' + '.join(p['steps'])})" if len(p["steps"]) > 1 else ""),
         "", f"Session `{p['session']}`, genre `{p['genre']}`, model {p['model']}. "
         f"You own: {', '.join(p['layers']) if p['layers'] != 'all' else 'every layer'}"
         + (f" (light pass: {', '.join(p['light'])})" if p["light"] else "") + ".",
         f"Review round {p['round']} of {p['rounds']}: the reviewer's pack for this run says the same round.",
         "", "## Why this run", ""]
    w = p["why"]
    if w["kind"] == "first":
        L.append("First run of this unit.")
    else:
        L.append(f"Re-run ({w['kind']}): {w.get('spec') or ''}")
        if w.get("reason"):
            L.append(f"Reason: {w['reason']}")
        if w.get("from"):
            L.append(f"Requested by {w['from']} ({w.get('request')}); lock it breaks: {w.get('lock') or 'none'}; "
                     f"rules: {', '.join(w.get('rules') or []) or '-'}")
        if w.get("decisions"):
            L.append(f"Ruling {w['ruling']} binds you (winner: {w.get('winner') or 'split'}):")
            L += [f"- {d}" for d in w["decisions"]]
        if w.get("review_items"):
            L.append("The reviewer's failed items (fix exactly these):")
            L += [f"- {x}" for x in w["review_items"]]
        if w.get("allow"):
            L.append(f"You may change locked values: {', '.join(w['allow'])} (sanctioned by the queue).")
        if w.get("pass"):
            L.append(f"This is pass {w['pass']} of the track, a {w['kind']} reopened at {w['reopened']} (docs/V2.md "
                     "7.4). Your earlier locks were released; take them again in your ledger block. "
                     + (w.get("frozen") or ""))
            if w.get("brief"):
                bt = _brief_text(w["brief"]) if inline else None
                L += ([f"The pass's brief (`{w['brief']}`, prompts/v2/remix.md filled), whole:", "", bt.strip(), ""]
                      if bt else [f"The pass's brief: `{w['brief']}` (prompts/v2/remix.md, filled): read it whole."])
    if p.get("port"):
        L += port_md(p["port"])
    L += ["", "## The original prompt", "", p["prompt"] or "(none recorded)", "", "## Lead mode", "", p["lead_note"],
          "", ("## Your docs, whole (the rules with [tool], [judge], [guide] tags; they are here: do not read the "
               "files again)" if inline else "## Your docs (read each whole: the rules with [tool], [judge], [guide] tags)"),
          ""]
    L += _doc_block(p["docs"], inline)
    L += ["", "## The track ledger", "", "```", p["ledger"], "```", "", "## Locks in force (do not undo)", ""]
    L += [f"- {lk['id']}: {lk['text']}" + (f" [{lk['layer']}{lk['path']}]" if lk.get("layer") else "")
          + (f" (ruling {lk['ruling']}, priority {lk['priority']})" if lk.get("ruling") else "") for lk in p["locks"]] \
        or ["- none"]
    L += ["", "## Open items handed forward", ""]
    L += [f"- ({o['source']}, {o['unit']}) {o['text']}" for o in p["open_items"]] or ["- none"]
    L += ["", "## The latest render", "", p.get("readout") or "(no render yet)"]
    if p.get("return_rides"):
        miss = sorted({r["return"] for r in p["return_rides"] if not r["built"]})
        L += ["", "## Rides into returns (other layers'; build every return they name)", ""]
        L += [f"- {r['layer']}, section {r['section']}: {r['owner']}"
              + ("" if r["owner"].startswith("return:") else f" sends into {r['return']}")
              + ("" if r["built"] else f" (return '{r['return']}' missing: not in the render until mix.returns has it)")
              for r in p["return_rides"]]
        if miss:
            L.append(f"Missing returns: {', '.join(miss)}. Build each in mix.returns, or ask the ride's owner to drop it.")
    if p.get("own_layers") is not None:
        L += ["", "## Your layers now (as of this pack; once you edit one, its file is the truth: do not read them "
              "again to see what is here)", ""]
        for ly, data in p["own_layers"].items():
            t = "\n".join(_compact_lines(data))
            L += [f"### {ly}.json", "", "```json"] + ([WRAP_NOTE] if " \\\n" in t else []) + [t, "```", ""]
    elif "own_layers" in p:
        L += ["", "## Your layers", "", "Too large to paste together here: read the ones your work touches."]
    L += ["", "## Your files", "", "Write only: " + ", ".join(f"`{f}`" for f in p["layer_files"]),
          f"Journal: append your section to `{p['journal']}`.",
          "", "## Enqueue", "",
          ("You may file a request to an earlier step that has run (tools/v2.py request)." if p["may_enqueue"]
           else f"You may NOT file requests: {p['enqueue_note']}. Write disagreements as open items.")]
    return "\n".join(L) + "\n"


# ---------------------------------------------------------------- reviewer

def review_pack(sdir, unit, inline=False):
    from . import checkrun as CR
    st, wf = _ctx(sdir)
    unit = QU._unit(wf, unit)
    u = W.unit(wf, unit)
    Q = QU.sync(sdir)
    layers = LY.read_layers(os.path.join(sdir, "project"))
    own = LIB.layers() if u["layers"] == "all" else u["layers"]
    L = LG.load(os.path.join(sdir, "ledger.json"))
    block = next((b for b in reversed(L["blocks"]) if b.get("unit") == unit), None)
    chk = CR.unit_checks(sdir, unit, wf)
    rv = Q["review"].get(unit) or {}
    views = unit_views(sdir, u["steps"])
    extra = {}
    if "holistic" in u["steps"]:
        extra["change_records"] = change_records(layers)
    if set(u["steps"]) & {"performance", "melody"}:
        extra["statements"] = statements(layers)
    if "parts" in u["steps"]:
        extra["registers"] = part_registers(sdir, layers, wf, st["genre"])
    out_layers = {ly: layers.get(ly) for ly in own}
    if "holistic" in u["steps"]:
        # 031 retro G24: every layer whole made a ~34.6k-token pack without the diff R9 and the worklist R10 ask for;
        # the pass's output is its diff (the layers stay readable by path)
        extra.update(holistic_review(sdir, layers, st))
        out_layers = {}
    return {**extra, "role": "reviewer", "session": st["name"], "genre": st["genre"], "unit": unit, "steps": u["steps"],
            "model": W.model_for(wf, unit, role="reviewer"), "round": rv.get("round", 1),
            "rounds": LIB.lib()["review_rounds"],
            "docs": unit_docs(wf, unit, ("review", "genre_review")),
            "brief": layers.get("brief", {}), "prompt": original_prompt(sdir), "lead_mode": lead_mode(sdir, st),
            "output": out_layers, "ledger_block": block,
            "checks": chk["results"], "registry": chk["registry"],
            "views": views,
            "context_layers": sorted(ly for ly in layers if ly not in out_layers)}


DIFF_CHARS = 160   # a changed value longer than this is shown as its changed tokens (hand-tuned: one pack line)


def _short(v, width=DIFF_CHARS):
    s = v if isinstance(v, str) else json.dumps(v, ensure_ascii=False)
    return s if len(s) <= width else s[:width - 3] + "..."


def _diff_value(a, b):
    """One hunk's text: `before -> after`, or for long strings (pattern lanes) the changed tokens only."""
    if isinstance(a, str) and isinstance(b, str) and max(len(a), len(b)) > DIFF_CHARS:
        import difflib
        ta, tb = a.split(), b.split()
        parts = []
        for op, i1, i2, j1, j2 in difflib.SequenceMatcher(a=ta, b=tb, autojunk=False).get_opcodes():
            if op != "equal":
                parts.append(f"token {i1 + 1}: " + (f"-[{' '.join(ta[i1:i2])}] " if i2 > i1 else "")
                             + (f"+[{' '.join(tb[j1:j2])}]" if j2 > j1 else ""))
        return _short("; ".join(parts), DIFF_CHARS * 3)
    return f"{_short(a) if a is not None else '(absent)'} -> {_short(b) if b is not None else '(absent)'}"


def layer_diff(before, after, path=""):
    """[(JSON pointer, hunk text)]: every leaf that differs between two layers (a list compared by index; a whole new
    or removed subtree is one hunk)."""
    if isinstance(before, dict) and isinstance(after, dict):
        out = []
        for k in list(before) + [k for k in after if k not in before]:
            out += layer_diff(before.get(k), after.get(k), f"{path}/{k}") if k in before and k in after else \
                [(f"{path}/{k}", _diff_value(before.get(k), after.get(k)))]
        return out
    if isinstance(before, list) and isinstance(after, list) and len(before) == len(after):
        out = []
        for i, (x, y) in enumerate(zip(before, after)):
            out += layer_diff(x, y, f"{path}/{i}")
        return out
    return [] if before == after else [(path or "/", _diff_value(before, after))]


def pre_holistic(sdir, st):
    """(folder of the project before the latest holistic run, its step-begin time), or (None, began): the open
    step's snapshot, else the closed one (.v2/last) when it is holistic's (the review right after the pass), else
    holistic's first try's base (later steps' changes then show too, and changes made before that try do not)."""
    cur = st.get("current") or {}
    began = cur.get("began") if cur.get("unit") == "holistic" else next(
        (r.get("began") for r in reversed(st.get("steps_run") or []) if r.get("unit") == "holistic"), None)
    if not began:
        return None, None
    for d in ("snap", "last"):
        mp = os.path.join(sdir, ".v2", d, "manifest.json")
        if os.path.exists(mp):
            with open(mp) as f:
                if json.load(f).get("at") == began:
                    return os.path.join(sdir, ".v2", d, "project"), began
    from . import loop as LP
    b = os.path.join(LP.tries_dir(sdir, "holistic"), LP._base_name(began), "project")
    return (b, began) if os.path.isdir(b) else (None, began)


def holistic_review(sdir, layers, st):
    """For the holistic reviewer (docs/steps/review/holistic.md): `diff` {layer: [(pointer, hunk)]} of the layers
    against the state before the pass (R7-R9), `diff_from` where that state came from, and `worklist` (R10) from
    the scorecard before the pass: the failed review items, the open items reviews filed (`review --open`), the
    checks whose latest result failed or warned, the rulings, and the open items of the ledger's current blocks."""
    d, began = pre_holistic(sdir, st)
    diff = {}
    if d:
        before = LY.read_layers(d)
        for ly in LIB.layers():
            hunks = layer_diff(before.get(ly) or {}, layers.get(ly) or {})
            if hunks:
                diff[ly] = hunks
    from . import scorecard as SC
    S = SC.load(os.path.join(sdir, "scorecard.json"))
    pre = [e for e in S.get("entries") or [] if not began or not e.get("at") or e["at"] < began]
    last = {}
    for e in pre:
        if e.get("kind") == "check" and e.get("id"):
            last[e["id"]] = e
    L = LG.load(os.path.join(sdir, "ledger.json"))
    opened = [f"#{b['n']} {b.get('unit')}: {o}" for b in current_blocks(L, st)
              if not began or (b.get("at") or "") < began for o in b.get("open") or []]
    wl = {"review_items": [f"{e.get('unit')} round {e.get('round')}: {i}" for e in pre
                           if e.get("kind") == "review" and e.get("result") == "fail" for i in e.get("items") or []],
          "review_open": [f"{e.get('unit')} round {e.get('round')}: {i}" for e in pre
                          if e.get("kind") == "review" for i in e.get("open") or []],
          "checks": [f"{k} ({e.get('unit') or e.get('step')}): {e['result']}" + (f" {_short(e['value'], 60)}"
                     if e.get("value") is not None else "") for k, e in last.items()
                     if e.get("result") in ("fail", "warn")],
          "rulings": [_short({k: v for k, v in e.items() if k not in ("kind", "tokens_in", "tokens_out", "cost_usd")},
                             400) for e in pre if e.get("kind") == "ruling"],
          "ledger_open": opened}
    return {"diff": diff, "diff_from": os.path.relpath(d, sdir) if d else None, "worklist": wl}


def unit_views(sdir, steps):
    """The views a unit's reviewer reads: every file engine/checks/views.py wrote for each of the unit's steps, in
    <session>/renders/views/<step>/ (<view>.json numbers first, its PNG beside it). 029: the packs read <session>/views,
    where nothing is written, and every review said 'Views: none'."""
    out = []
    for step in steps:
        d = os.path.join(sdir, "renders", "views", step)
        if os.path.isdir(d):
            out += [os.path.join(_rel(sdir), "renders", "views", step, f) for f in sorted(os.listdir(d))
                    if f.endswith((".json", ".png"))]
    return out


PITCH_NAMES = ("C", "C#", "D", "Eb", "E", "F", "F#", "G", "Ab", "A", "Bb", "B")


def _pitch(m):
    m = int(round(m))
    return f"{PITCH_NAMES[m % 12]}{m // 12 - 1}"


def part_registers(sdir, layers, wf=None, genre=None):
    """For the parts reviewer (parts.general.R10): {"sections": {section: {track: [lowest, highest]}}, "functions",
    "doublings"}: each part's lowest and highest written note per section (the parts layer's own notes, as
    parts.chart_fidelity reads them), beside parts.marks.functions and .doublings, so every same-function pair in one
    register is visible at once (031 retro G2: four R10 pairs took three review rounds, one or two found each time).
    {"error": text} when the notes cannot be read (no arrangement yet)."""
    from . import checkrun as CR
    marks = (layers.get("parts") or {}).get("marks") or {}
    out = {"functions": marks.get("functions"), "doublings": marks.get("doublings"), "sections": {}}
    if CR._registry() is None:
        return dict(out, error="the checks package is not importable")
    try:
        from checks.ctx import Ctx
        from checks import music as MU
        ctx = Ctx(sdir, layers=layers, genre=genre, wf=wf)
        ns = [n for n in MU._parts_notes(ctx, MU._part_tracks(ctx)) if n["midi"] is not None]
    except Exception as e:   # the pack is still useful without the table; say why it is missing
        return dict(out, error=f"{type(e).__name__}: {e}")
    rng = {}
    for n in ns:
        lo, hi = rng.setdefault(n["sec"], {}).setdefault(n["track"], [n["midi"], n["midi"]])
        rng[n["sec"]][n["track"]] = [min(lo, n["midi"]), max(hi, n["midi"])]
    order = [s.get("name") for s in (layers.get("form") or {}).get("arrangement") or [] if isinstance(s, dict)]
    for s in sorted(rng, key=lambda x: order.index(x) if x in order else len(order)):
        out["sections"][s] = {t: [_pitch(lo), _pitch(hi)] for t, (lo, hi) in sorted(rng[s].items(),
                                                                                   key=lambda kv: kv[1][0])}
    return out


STATEMENT_KEYS = ("statement", "lead", "soloist", "solo_peak", "chorus", "theme")


def change_records(layers):
    """Every holistic change record, each with its layer: the `layer` it names, and `in` the file it sits in."""
    out = []
    for ly, data in layers.items():
        for r in ((data or {}).get("marks") or {}).get("changes") or []:
            if isinstance(r, dict):
                out.append({"layer": r.get("layer"), "in": ly, **{k: v for k, v in r.items() if k != "layer"}})
    return out


def statements(layers):
    """What each section states, for the performance (and melody) reviewer: the form's per-section `statement`
    (plain | paraphrase), `lead`, `soloist`, `solo_peak`, chorus and theme, and the performance layer's own `solo` and
    `paraphrase` section lists and its `marks.statements` notes (028: R8 was judged without them)."""
    fm = ((layers.get("form") or {}).get("marks") or {}).get("sections") or {}
    arr = {a.get("name"): a for a in (layers.get("form") or {}).get("arrangement") or [] if isinstance(a, dict)}
    secs = {}
    for name in list(arr) + [s for s in fm if s not in arr]:
        d = {k: (fm.get(name) or {}).get(k, (arr.get(name) or {}).get(k)) for k in STATEMENT_KEYS}
        d = {k: v for k, v in d.items() if v is not None}
        if d:
            secs[name] = d
    pm = (layers.get("performance") or {}).get("marks") or {}
    return {"sections": secs, "performance": {k: pm[k] for k in ("solo", "paraphrase", "statements") if k in pm}}


def review_md(p, inline=True):
    L = [f"# Review: {p['unit']} (round {p['round']} of {p['rounds']})", "",
         f"Genre `{p['genre']}`, lead mode {p['lead_mode']}. You check compliance with the [judge] goals below, "
         "against the output. You do not see the producer's reasoning, on purpose.", "",
         "## Your goals (the reviewer docs)", ""]
    L += _doc_block(p["docs"], inline) or ["- (no reviewer doc found: report that, verdict pass with a note)"]
    L += ["", "## The original prompt (evidence for goals that cite it)", "", p.get("prompt") or "(none recorded)"]
    L += ["", "## The brief", "", "```json", json.dumps(p["brief"], indent=1, ensure_ascii=False), "```"]
    if "statements" in p:
        st = p["statements"]
        L += ["", "## What each section states (form.marks.sections; performance marks)", ""]
        L += [f"- {s}: " + ", ".join(f"{k} {json.dumps(v, ensure_ascii=False)}" for k, v in d.items())
              for s, d in st["sections"].items()] or ["- no section declares a statement, lead or soloist"]
        L += [f"- performance.marks.{k}: {json.dumps(v, ensure_ascii=False)}" for k, v in st["performance"].items()]
    if "registers" in p:
        rg = p["registers"]
        L += ["", "## Each part's register per section (parts.general.R10: lowest-highest written note, low to high), "
              "beside its stated functions and doublings", ""]
        L += [f"- {s}: " + ", ".join(f"{t} {lo}-{hi}" for t, (lo, hi) in d.items()) for s, d in rg["sections"].items()] \
            or [f"- (no table: {rg.get('error') or 'the parts layer writes no notes yet'})"]
        for k in ("functions", "doublings"):
            v = rg.get(k)
            L += [f"parts.marks.{k}:"] + ([f"- {a}: {b}" for a, b in v.items()] if isinstance(v, dict)
                                         else [f"- {json.dumps(v, ensure_ascii=False)}"])
        L.append("Check every section against every pair: list each pair that fails, with its section and bars, in the "
                 "one R10 item.")
    if "change_records" in p:
        L += ["", "## The change records (every layer's marks.changes; `layer` as the record names it, `in` its file)",
              ""]
        L += [f"- {json.dumps(r, ensure_ascii=False)}" for r in p["change_records"]] or ["- none"]
    if "diff" in p:
        L += ["", "## The layer diff of the pass (the output: every leaf that differs from the layers before the pass, "
              f"read from `{p.get('diff_from') or 'nowhere'}`)", ""]
        if not p.get("diff_from"):
            L.append("- no state before the pass was found (no snapshot, no try base): judge R7-R9 from the change "
                     "records and say the diff was missing")
        for ly, hunks in p["diff"].items():
            L += [f"### {ly}", ""] + [f"- `{ptr}`: {h}" for ptr, h in hunks] + [""]
        if p.get("diff_from") and not p["diff"]:
            L.append("- no layer changed")
        wl = p["worklist"]
        L += ["", "## The worklist before the pass (scorecard and ledger, for R10)", ""]
        for k, title in (("review_items", "Failed review items"), ("review_open", "Open items reviews filed"),
                         ("checks", "Checks whose latest result failed or "
                          "warned"), ("rulings", "Rulings"), ("ledger_open", "Ledger open items")):
            L += [f"{title}:"] + ([f"- {x}" for x in wl[k]] or ["- none"])
    L += ["", "## The output: the unit's layers", ""] if p["output"] else []
    for ly, data in p["output"].items():
        L += [f"### {ly}.json", "", "```json", *_layer_text(data, ly), "```", ""]
    L += ["## Its ledger block", "", "```json", json.dumps(p["ledger_block"], indent=1, ensure_ascii=False), "```", "",
          f"## Mechanical checks (registry: {p['registry']}; warns are context, not verdicts)", ""]
    L += [f"- {c['id']}: {c['result']}" + (f" ({c['severity']})" if c.get("severity") else "")
          + (f": {c['message']}" if c.get("message") else "") for c in p["checks"]] or ["- none"]
    L += ["", "## Views", ""] + ([f"- `{v}`" for v in p["views"]] or ["- none"])
    proj = os.path.join("sessions", p["session"], "project")
    ctx = ", ".join(f"`{os.path.join(proj, ly + '.json')}`" for ly in p["context_layers"])
    L += ["", f"Other layers, for context (read-only; read one when a goal depends on its marks, such as the form's "
          f"`statement` or `lead` per section): {ctx or 'none'}."]
    return "\n".join(L) + "\n"


# ---------------------------------------------------------------- resolver

def resolver_pack(sdir, inline=False):
    from . import checkrun as CR
    st, wf = _ctx(sdir)
    Q = QU.sync(sdir)
    case = Q.get("resolver")
    if not case or case["status"] != "pending":
        raise ValueError("no resolver case is pending")
    inv = case["involved"]
    docs = []
    for u in inv:
        for d in unit_docs(wf, u, ("knowledge", "genre")):
            if d not in docs:
                docs.append(d)
    reqs = [r for r in Q["requests"] if r["id"] in case["requests"] or
            (r["from"] in inv and r["to"] in inv and r["status"] != "refused")]
    rules = sorted({x for r in reqs for x in r.get("rules") or []})
    fails = {}
    for u in inv:
        res = CR.unit_checks(sdir, u, wf)
        bad = [r for r in res["results"] if r["result"] in ("fail", "error")]
        if bad:
            fails[u] = bad
    ranks = {u: W.priority_rank(wf, u) for u in inv}
    return {"role": "resolver", "session": st["name"], "genre": st["genre"], "case": case,
            "model": W.model_for(wf, None, role="resolver"), "involved": inv,
            "docs": docs, "rules": rules, "requests": reqs, "prompt": original_prompt(sdir),
            "ledger": ledger_text(sdir), "locks": locks_in_force(sdir), "failing_checks": fails,
            "priority": {"ranks": ranks, "tiers": wf.get("priority", []),
                         "note": "the genre tie-breaker did not decide (an involved unit is unranked, or two share "
                                 "the top tier)"},
            "units": {u: W.unit(wf, u)["layers"] for u in inv}}


def resolver_md(p, inline=False):
    c = p["case"]
    L = [f"# Resolver case {c['id']}: {c['trigger']}", "", f"{c['detail']}. Involved: {', '.join(p['involved'])} "
         f"(genre `{p['genre']}`).", "", "## The dispute is about these rules (pointers: read them in the docs)", ""]
    L += [f"- {r}" for r in p["rules"]] or ["- (no rule ids cited by the requests: find them in the docs)"]
    L += ["", "## The requests and their reasons", ""]
    L += [f"- {r['id']} {r['from']} -> {r['to']} [{r['status']}]: {r['spec']} (reason: {r['reason']}; breaks lock "
          f"{r.get('lock') or 'none'})" for r in p["requests"]]
    L += ["", "## The genre priority", "", f"Tiers (highest first): {p['priority']['tiers']}; ranks of the involved "
          f"units: {p['priority']['ranks']}. {p['priority']['note']}.", "",
          "## The original prompt", "", p["prompt"] or "(none recorded)", "",
          "## The involved steps' docs and genre configs (read each whole)", ""]
    L += _doc_block(p["docs"], inline)
    L += ["", "## The ledger", "", "```", p["ledger"], "```", "", "## Locks in force", ""]
    L += [f"- {lk['id']}: {lk['text']}" + (f" [{lk['layer']}{lk['path']}]" if lk.get("layer") else "")
          for lk in p["locks"]] or ["- none"]
    L += ["", "## Failing check results", ""]
    for u, bad in p["failing_checks"].items():
        L += [f"- {u}: {b['id']}: {b.get('message', '')}" for b in bad]
    if not p["failing_checks"]:
        L.append("- none")
    L += ["", "## Layers each involved unit owns", ""] + [f"- {u}: {', '.join(ly) if ly != 'all' else 'all'}"
                                                          for u, ly in p["units"].items()]
    return "\n".join(L) + "\n"


# ---------------------------------------------------------------- holistic

def holistic_pack(sdir, inline=False):
    p = step_pack(sdir, "holistic")
    p["role"] = "holistic"
    p["may_enqueue"] = False
    p["enqueue_note"] = "the holistic pass has no enqueue privilege (docs/steps/holistic.md)"
    return p


def holistic_md(p, inline=True):
    return step_md(p, inline).replace("# Step: holistic", "# Holistic pass (before master)", 1)


LAYER_CHARS = 60000   # a reviewed layer longer than this, even compact, is cut, and the cut says so


LINE_CHARS = 1500    # a compact layer's lines stay under this: an agent's file reader cuts long lines (029: a 41,901-character line)


def _compact_lines(v, key=None, depth=0, width=LINE_CHARS):
    """Compact JSON over several lines: a value that fits `width` on one line stays whole, a longer object or array
    opens one line per member (indented one space per level), and a longer string wraps at its spaces, each wrapped
    line ending in a backslash: the next line continues the string after one space (WRAP_NOTE says so in the pack)."""
    pre = " " * depth + (json.dumps(key, ensure_ascii=False) + ":" if key is not None else "")
    one = json.dumps(v, ensure_ascii=False, separators=(",", ":"))
    if len(pre) + len(one) <= width or not v:
        return [pre + one]
    if isinstance(v, str):
        # a long string (a part's note list) wraps at spaces; a line ending in " \\" continues on the next, and the
        # lines joined by one space (without their indent) are the string exactly
        toks, lines, cur = json.dumps(v, ensure_ascii=False)[1:-1].split(" "), [], []
        for w in toks:
            if cur and len(" ".join(cur + [w])) + depth + len(pre) + 3 > width:
                lines.append(" ".join(cur))
                cur = []
            cur.append(w)
        lines.append(" ".join(cur))
        ind = " " * (depth + 1)
        return ([pre + '"' + lines[0] + " \\"] + [ind + x + " \\" for x in lines[1:-1]] + [ind + lines[-1] + '"']
                if len(lines) > 1 else [pre + one])
    if not isinstance(v, (dict, list)):
        return [pre + one]
    items = list(v.items()) if isinstance(v, dict) else [(None, x) for x in v]
    out = [pre + ("{" if isinstance(v, dict) else "[")]
    for i, (k, x) in enumerate(items):
        sub = _compact_lines(x, k, depth + 1, width)
        if i < len(items) - 1:
            sub[-1] += ","
        out += sub
    out.append(" " * depth + ("}" if isinstance(v, dict) else "]"))
    return out


WRAP_NOTE = ("(compact: one line per member; a line ending in a backslash continues its string on the next line, "
             "the two joined by one space)")


def _layer_text(data, ly):
    """A reviewed layer whole: indented, or compact when long; never silently cut (a reviewer judges all of it)."""
    t = json.dumps(data, indent=1, ensure_ascii=False)
    if len(t) > 20000 or max(map(len, t.split("\n"))) > LINE_CHARS:
        t = "\n".join(_compact_lines(data))
        if " \\\n" in t:
            t = WRAP_NOTE + "\n" + t
    if len(t) <= LAYER_CHARS:
        return [t]
    return [t[:LAYER_CHARS], f"... cut at {LAYER_CHARS} characters: read the rest in the session's project/{ly}.json"]

