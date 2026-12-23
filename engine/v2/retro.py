"""The retro: after a delivery, turn avoidable re-runs into doc rules for future tracks (docs/steps/retro.md; V2 7.5).

It runs once per pass, when the queue says the track is complete (or the hard cap ended it), in three parts:

  1. retro agent (prompts/v2/retro.md; model: the library's `models.retro`, Fable) reads retro_pack(): every
     incident of the pass (review fails with their items, requests with their reasons, rulings, failed, handed-off
     and aborted steps, check failures at step-end, open items), the involved step and genre docs, the ledger and
     the retro log. It classifies each incident's cause and writes a JSON report (schema below); `end()` stores it.
  2. creativity check (prompts/v2/retro-check.md; `models.retro_check`, Sonnet): one question per proposal, "would
     this rule forbid a choice a good producer of the genre might make on purpose?" Yes drops it. `verdict()`.
  3. apply (a tool, no agent): kept proposals go into the docs as rules with the next free id, a [judge] rule's goal
     into the matching reviewer doc, and the whole retro into the log docs/v2/retros.md. `apply()`.
  4. fix (owner, 2026-12-01: "The gaps should be addressed in retro not noted as known limitations"): every engine
     gap, the retro agent's and any the orchestrator adds (`add_gap()`), is fixed in the engine before delivery, with
     a test, and closed with `close_gap(fixed=<commit>, test=...)`; only the owner's explicit consent defers one
     (`close_gap(deferred=<their words>)`). The retro is done when no gap is open.

A pass with no proposals goes straight to apply (the log entry is still written: "nothing to learn" is a result).

Report schema (what the retro agent writes):
  {"summary": "...",
   "incidents": [{"id": "I1", "unit": "mix", "what": "...", "cost": "1 re-run (Q2)", "ref": "Q2",
                  "cause": "missed_rule | missing_rule | engine_gap | taste | one_off", "note": "..."}],
   "proposals": [{"id": "P1", "incident": "I1", "action": "add | amend", "scope": "general | <the genre>",
                  "step": "mix", "tag": "guide | judge", "text": "...", "rule": "<id, amend only>",
                  "goal": {"title": "...", "evidence": "...", "fail_when": "..."},  (a [judge] add; amend: optional)
                  "why": "the mistake it prevents, measured"}],
   "engine_gaps": ["..."]}

Rules a retro may write: [guide] or [judge] only ([tool] needs a check: that is an engine gap), no threshold moves
(a number in checks.json is calibration, not a lesson), never a musical prescription.

  retro_pack(sdir) / retro_md(p); check_pack(sdir) / check_md(p); end(sdir, report, ...); verdict(sdir, keep, drop,
  ...); apply(sdir, repo=REPO); add_gap(sdir, text); close_gap(sdir, gid, fixed=, test=, deferred=); state(sdir);
  pending_action(sdir, st, wf) -> next_action dict or None
"""
import datetime
import json
import os
import re

from . import REPO
from . import library as LIB
from . import queue as QU

FILE = "retro.json"
LOG = os.path.join("docs", "v2", "retros.md")
CAUSES = ("missed_rule", "missing_rule", "engine_gap", "taste", "one_off")
ACTIONS = ("add", "amend")
TAGS = ("guide", "judge")
RULE = re.compile(r"^\s*[-*]\s+\*\*([A-Za-z0-9_]+\.[A-Za-z0-9_]+\.R(\d+))\*\*")
GOAL = re.compile(r"^\s*[-*]\s+`([A-Za-z0-9_]+\.[A-Za-z0-9_]+\.R\d+)`")


class RetroError(ValueError):
    pass


def _now():
    return datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def _path(sdir):
    return os.path.join(sdir, FILE)


def load(sdir):
    p = _path(sdir)
    if not os.path.exists(p):
        return {"version": 1, "passes": {}}
    with open(p) as f:
        return json.load(f)


def save(sdir, R):
    with open(_path(sdir), "w") as f:
        json.dump(R, f, indent=1, ensure_ascii=False)
        f.write("\n")


def _ctx(sdir):
    from . import session as SS
    st = SS.load_state(sdir)
    return st, SS.workflow_of(st)


def _pass_n(st):
    from . import session as SS
    p = SS.current_pass(st)
    return p["n"] if p else 1


def state(sdir, st=None):
    """This pass's retro record ({} when it has not run)."""
    st = st or _ctx(sdir)[0]
    return load(sdir)["passes"].get(str(_pass_n(st)), {})


def models():
    m = LIB.lib()["models"]
    return m.get("retro", "fable"), m.get("retro_check", "sonnet")


# ---------------------------------------------------------------- incidents

def _since(st):
    """The pass's start time: the retro looks only at this pass's events."""
    from . import session as SS
    p = SS.current_pass(st)
    return (p or {}).get("at") or ""


def incidents(sdir, st=None):
    """Everything in this pass that cost a re-run, a round or an open item, from the scorecard and the queue."""
    from . import session as SS
    st = st or _ctx(sdir)[0]
    since = _since(st)
    S = SS._sc(sdir)
    Q = QU.load(sdir)
    out = []
    for e in S["entries"]:
        if (e.get("at") or "") < since:
            continue
        k, r = e["kind"], e.get("result")
        if k == "review" and r == "fail":
            out.append({"kind": "review_fail", "unit": e.get("unit"), "round": e.get("round"),
                        "items": e.get("items"), "note": e.get("note"), "at": e.get("at")})
        elif k == "step" and r in ("fail", "aborted", "handed_off"):
            out.append({"kind": f"step_{r}", "unit": e.get("unit"), "round": e.get("round"), "at": e.get("at")})
        elif k in ("check", "ownership", "ledger") and r in ("fail", "error"):
            out.append({"kind": "check_fail" if r == "fail" else "tool_error", "unit": e.get("unit"), "id": e.get("id"), "value": e.get("value"),
                        "threshold": e.get("threshold"), "items": e.get("items"), "at": e.get("at")})
        elif k == "ruling":
            out.append({"kind": "ruling", "id": e.get("id"), "note": e.get("note"), "at": e.get("at")})
    for r in Q.get("requests", []):
        if (r.get("at") or "") < since:
            continue
        out.append({"kind": "request", "id": r["id"], "from": r.get("from"), "to": r.get("to"),
                    "status": r.get("status"), "spec": r.get("spec"), "reason": r.get("reason"),
                    "rules": r.get("rules"), "lock": r.get("lock"), "withdrawn": r.get("withdrawn"),
                    "at": r.get("at")})
    for o in Q.get("open_items", []):
        out.append({"kind": "open_item", "unit": o.get("unit"), "source": o.get("source"), "text": o.get("text")})
    return out


def runs_summary(st):
    """Per unit: how many times it ran in the whole track, and with what results."""
    out = {}
    for r in st.get("steps_run", []):
        out.setdefault(r["unit"], []).append("ported" if r.get("port") else r.get("result"))
    return out


# ---------------------------------------------------------------- packs

def _docs_for(wf, genre, units):
    from . import packs as PK
    docs = []
    for u in units:
        try:
            docs += PK.unit_docs(wf, u, ("knowledge", "genre", "review", "genre_review"), genre)
        except Exception:  # a unit name the workflow does not know (a merge alias): skip it
            continue
    seen, out = set(), []
    for d in docs:
        if d not in seen and os.path.exists(os.path.join(REPO, d)):
            seen.add(d)
            out.append(d)
    return out


def retro_pack(sdir):
    from . import packs as PK
    st, wf = _ctx(sdir)
    inc = incidents(sdir, st)
    units = []
    for i in inc:
        for u in (i.get("unit"), i.get("from"), i.get("to")):
            if u and u not in ("review", "owner") and u not in units:
                units.append(u)
    model, check_model = models()
    return {"role": "retro", "session": st["name"], "genre": st["genre"], "pass": _pass_n(st),
            "model": model, "check_model": check_model,
            "docs": ["docs/steps/retro.md", "docs/steps/README.md", LOG], "involved_docs": _docs_for(wf, st["genre"],
                                                                                                    units),
            "incidents": inc, "runs": runs_summary(st), "ledger": PK.ledger_text(sdir),
            "prompt": PK.original_prompt(sdir),
            "output": f"a JSON report (schema in engine/v2/retro.py), then: python3 tools/v2.py retro-end "
                      f"{st['name']} --report <file.json>"}


def retro_md(p):
    L = [f"# Retro: {p['session']} ({p['genre']}), pass {p['pass']}", "",
         f"Model: {p['model']}. Read these whole first: " + ", ".join(f"`{d}`" for d in p["docs"]) + ".", "",
         "## Runs per unit (the whole track)", ""]
    for u, rs in p["runs"].items():
        L.append(f"- {u}: {len(rs)} run(s): {', '.join(str(r) for r in rs)}")
    L += ["", f"## Incidents in this pass ({len(p['incidents'])})", ""]
    if not p["incidents"]:
        L.append("None: every step passed first time. Write an empty report; the log records a clean run.")
    for i, x in enumerate(p["incidents"], 1):
        L.append(f"{i}. `{x['kind']}` " + json.dumps({k: v for k, v in x.items() if k != "kind" and v},
                                                      ensure_ascii=False))
    L += ["", "## Docs of the involved steps (read the ones an incident touches, whole)", ""]
    L += [f"- `{d}`" for d in p["involved_docs"]] or ["- none"]
    L += ["", "## The ledger", "", "```", p["ledger"].strip(), "```", "", "## The original prompt", "",
          p["prompt"].strip(), "", "## Output", "", p["output"]]
    return "\n".join(L) + "\n"


def check_pack(sdir):
    st, wf = _ctx(sdir)
    rec = state(sdir, st)
    if rec.get("status") != "proposed":
        raise RetroError(f"no proposals waiting for the creativity check (retro status: {rec.get('status')})")
    genre = st["genre"]
    rooms = [d for d in (f"docs/genres/{genre}/{pp['step']}.md" if pp["scope"] != "general"
                         else f"docs/steps/{pp['step']}.md" for pp in rec["proposals"])]
    return {"role": "retro_check", "session": st["name"], "genre": genre, "model": models()[1],
            "docs": ["docs/steps/retro.md"], "rule_room_in": sorted(set(rooms)),
            "proposals": rec["proposals"], "incidents": rec["incidents"],
            "output": f"python3 tools/v2.py retro-check {st['name']} --keep P1 ... --drop 'P2: why' ..."}


def check_md(p):
    L = [f"# Retro creativity check: {p['session']} ({p['genre']})", "",
         "Read `docs/steps/retro.md` \"The creativity check\" and the \"Rule room\" section of each doc named "
         "below. Judge each proposal alone: **would it forbid or steer a choice a good producer of this genre might "
         "make on purpose?** If yes, or if it moves a threshold, or prescribes a sound, note, form or feel, drop it "
         "and say why in one line. Keep it only if it prevents a measurable mistake or a hand-off omission.", "",
         "Rule room docs: " + ", ".join(f"`{d}`" for d in p["rule_room_in"]), "", "## Proposals", ""]
    inc = {i["id"]: i for i in p["incidents"]}
    for pp in p["proposals"]:
        i = inc.get(pp.get("incident"), {})
        L += [f"### {pp['id']} ({pp['action']} {pp.get('rule') or ''} {pp['step']}.{pp['scope']}, [{pp['tag']}])",
              "", f"- Rule text: {pp['text']}", f"- Prevents: {pp.get('why', '')}",
              f"- Incident {pp.get('incident')}: {i.get('what', '')} (cost: {i.get('cost', '')})", ""]
    L += ["## Output", "", p["output"]]
    return "\n".join(L) + "\n"


# ---------------------------------------------------------------- recording

def _validate(rep, genre):
    errs = []
    ids = set()
    for i in rep.get("incidents", []):
        if not i.get("id") or not i.get("what"):
            errs.append(f"incident {i}: needs id and what")
        if i.get("cause") not in CAUSES:
            errs.append(f"incident {i.get('id')}: cause must be one of {CAUSES}")
        ids.add(i.get("id"))
    steps = {x["id"] for x in LIB.lib().get("steps", [])} | {"song", "loop"}
    pids = set()
    for pp in rep.get("proposals", []):
        w = f"proposal {pp.get('id')}"
        if not pp.get("id") or pp["id"] in pids:
            errs.append(f"{w}: needs a unique id")
        pids.add(pp.get("id"))
        if pp.get("incident") not in ids:
            errs.append(f"{w}: names incident {pp.get('incident')}, which is not in the report")
        if pp.get("action") not in ACTIONS:
            errs.append(f"{w}: action must be one of {ACTIONS}")
        if pp.get("tag") not in TAGS:
            errs.append(f"{w}: tag must be one of {TAGS} ([tool] needs a check: list it under engine_gaps)")
        if pp.get("scope") not in ("general", genre):
            errs.append(f"{w}: scope must be 'general' or this track's genre '{genre}'")
        if steps and pp.get("step") not in steps:
            errs.append(f"{w}: step '{pp.get('step')}' is not a library step")
        if not (pp.get("text") or "").strip():
            errs.append(f"{w}: no rule text")
        if pp.get("action") == "amend":
            want = f"{pp.get('step')}.{pp.get('scope')}."
            if not str(pp.get("rule", "")).startswith(want):
                errs.append(f"{w}: amend names the rule it sharpens, an id starting {want}")
        elif pp.get("tag") == "judge":
            g = pp.get("goal") or {}
            if not all(g.get(k) for k in ("title", "evidence", "fail_when")):
                errs.append(f"{w}: a new [judge] rule needs a goal (title, evidence, fail_when)")
    return errs


def end(sdir, rep, model=None, tokens_in=None, tokens_out=None, cost_usd=None):
    st, _ = _ctx(sdir)
    errs = _validate(rep, st["genre"])
    if errs:
        raise RetroError("retro report rejected:\n  " + "\n  ".join(errs))
    R = load(sdir)
    n = str(_pass_n(st))
    rec = {"status": "proposed" if rep.get("proposals") else "checked", "at": _now(),
           "model": model or models()[0], "summary": rep.get("summary", ""), "incidents": rep.get("incidents", []),
           "proposals": rep.get("proposals", []), "engine_gaps": [_gap(i, g, "retro") for i, g in
                                                                     enumerate(rep.get("engine_gaps", []), 1)],
           "verdicts": {},
           "tokens": {"in": tokens_in, "out": tokens_out, "cost_usd": cost_usd}}
    R["passes"][n] = rec
    save(sdir, R)
    _score(sdir, "retro", model or models()[0], tokens_in, tokens_out, cost_usd,
           f"{len(rec['incidents'])} incidents, {len(rec['proposals'])} proposals")
    return rec


def verdict(sdir, keep=(), drop=(), model=None, tokens_in=None, tokens_out=None, cost_usd=None):
    """drop: 'P2: why' strings. Every proposal must get exactly one verdict."""
    st, _ = _ctx(sdir)
    R = load(sdir)
    n = str(_pass_n(st))
    rec = R["passes"].get(n)
    if not rec or rec.get("status") != "proposed":
        raise RetroError("no proposals waiting for the creativity check")
    v = {}
    for k in keep:
        v[k] = {"keep": True}
    for d in drop:
        pid, _, why = d.partition(":")
        pid = pid.strip()
        if not why.strip():
            raise RetroError(f"--drop '{d}': say why ('P2: it prescribes ...')")
        if pid in v:
            raise RetroError(f"{pid} is both kept and dropped")
        v[pid] = {"keep": False, "why": why.strip()}
    ids = {pp["id"] for pp in rec["proposals"]}
    if set(v) != ids:
        raise RetroError(f"every proposal needs one verdict: missing {sorted(ids - set(v))}, "
                         f"unknown {sorted(set(v) - ids)}")
    rec["verdicts"] = v
    rec["status"] = "checked"
    rec["check_model"] = model or models()[1]
    save(sdir, R)
    _score(sdir, "retro_check", rec["check_model"], tokens_in, tokens_out, cost_usd,
           f"kept {sum(x['keep'] for x in v.values())} of {len(v)}")
    return rec


def _score(sdir, step, model, ti, to, cost, note):
    from . import scorecard as SC
    from . import session as SS
    P = SS.paths(sdir)
    S = SC.load(P["scorecard"])
    SC.add(S, kind="retro", step=step, unit=step, model=model, role="tool" if step == "apply" else
           ("reviewer" if step == "retro_check" else "creative"), tokens_in=ti, tokens_out=to, cost_usd=cost,
           note=note)
    SC.save(P["scorecard"], S)


# ---------------------------------------------------------------- apply

def _doc(step, scope, repo):
    return os.path.join(repo, "docs", "steps", f"{step}.md") if scope == "general" else \
        os.path.join(repo, "docs", "genres", scope, f"{step}.md")


def _review_doc(step, scope, repo):
    return os.path.join(repo, "docs", "steps", "review", f"{step}.md") if scope == "general" else \
        os.path.join(repo, "docs", "genres", scope, "review", f"{step}.md")


def _section_end(lines, heading):
    """Index after the last non-blank line of the section `## heading`, or None."""
    start = next((i for i, ln in enumerate(lines) if ln.strip().lower() == f"## {heading}".lower()), None)
    if start is None:
        return None
    end = next((i for i in range(start + 1, len(lines)) if lines[i].startswith("## ")), len(lines))
    while end > start + 1 and not lines[end - 1].strip():
        end -= 1
    return end


def _block_end(lines, i):
    """The line after rule i's block (its continuation lines and sub-bullets)."""
    j = i + 1
    while j < len(lines) and lines[j].startswith("  ") and not RULE.match(lines[j]):
        j += 1
    return j


def _add_rule(pp, session, repo):
    path = _doc(pp["step"], pp["scope"], repo)
    if not os.path.exists(path):
        raise RetroError(f"{pp['id']}: {os.path.relpath(path, repo)} does not exist")
    with open(path, encoding="utf-8") as f:
        lines = f.read().split("\n")
    prefix = f"{pp['step']}.{pp['scope']}.R"
    nums = [int(m.group(2)) for m in map(RULE.match, lines) if m and m.group(1).startswith(prefix)]
    rid = f"{prefix}{max(nums, default=0) + 1}"
    src = f"*Source:* retro of session {session}, {pp['id']} [R: {LOG}]."
    line = f"- **{rid}** [{pp['tag']}] {pp['text'].strip()} {src}"
    at = _section_end(lines, "Rules")
    if at is None:
        at = len(lines)
        while at and not lines[at - 1].strip():
            at -= 1
        lines[at:at] = ["", "## Rules", ""]
        at += 3
    lines.insert(at, line)
    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))
    return rid, os.path.relpath(path, repo)


def _amend_rule(pp, session, repo):
    path = _doc(pp["step"], pp["scope"], repo)
    with open(path, encoding="utf-8") as f:
        lines = f.read().split("\n")
    i = next((k for k, ln in enumerate(lines) if (m := RULE.match(ln)) and m.group(1) == pp["rule"]), None)
    if i is None:
        raise RetroError(f"{pp['id']}: rule {pp['rule']} not found in {os.path.relpath(path, repo)}")
    tm = re.search(r"\*\*\s+\[(\w+)\]", lines[i])
    target_tag = tm.group(1) if tm else None
    lines.insert(_block_end(lines, i), f"  *Retro ({session}, {pp['id']}):* {pp['text'].strip()}")
    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))
    return pp["rule"], os.path.relpath(path, repo), target_tag


def _add_goal(pp, rid, session, repo, amend=False):
    path = _review_doc(pp["step"], pp["scope"], repo)
    g = pp.get("goal") or {}
    if not os.path.exists(path):
        raise RetroError(f"{pp['id']}: reviewer doc {os.path.relpath(path, repo)} does not exist")
    with open(path, encoding="utf-8") as f:
        lines = f.read().split("\n")
    if amend:
        i = next((k for k, ln in enumerate(lines) if (m := GOAL.match(ln)) and m.group(1) == rid), None)
        if i is None:
            raise RetroError(f"{pp['id']}: no goal for {rid} in {os.path.relpath(path, repo)}")
        add = g.get("fail_when") or pp["text"].strip()
        lines.insert(_block_end(lines, i), f"  - Also fail when (retro {session}, {pp['id']}): {add}")
    else:
        at = _section_end(lines, "Goals")
        if at is None:
            raise RetroError(f"{pp['id']}: no '## Goals' section in {os.path.relpath(path, repo)}")
        lines[at:at] = ["", f"- `{rid}` **{g['title'].strip()}**", f"  - Evidence: {g['evidence'].strip()}",
                        f"  - Fail when: {g['fail_when'].strip()}"]
    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))
    return os.path.relpath(path, repo)


def _log(rec, st, n, applied, repo):
    path = os.path.join(repo, LOG)
    if not os.path.exists(path):
        raise RetroError(f"{LOG} is missing")
    v = rec.get("verdicts", {})
    L = ["", f"## {st['name']} ({st['genre']}), pass {n}, {rec['at'][:10]}", "",
         rec.get("summary") or "(no summary)", ""]
    if rec["incidents"]:
        L.append("Incidents:")
        L += [f"- {i['id']} {i.get('unit', '')}: {i['what']} Cost: {i.get('cost', '?')}. Cause: {i['cause']}"
              + (f" ({i['note']})" if i.get("note") else "") for i in rec["incidents"]]
    else:
        L.append("Incidents: none.")
    for pp in rec["proposals"]:
        if v.get(pp["id"], {}).get("keep"):
            a = applied.get(pp["id"], {})
            L.append(f"- Kept {pp['id']}: {pp['action']} `{a.get('rule')}` in {a.get('doc')}: {pp['text']}")
        else:
            L.append(f"- Dropped {pp['id']} (creativity check: {v.get(pp['id'], {}).get('why', '?')}): {pp['text']}")
    for g in rec.get("engine_gaps", []):
        L.append(f"- Engine gap {g['id']} (fixed in the retro, before delivery): {g['text']}")
    with open(path, "a", encoding="utf-8") as f:
        f.write("\n".join(L) + "\n")


def apply(sdir, repo=None):
    """Write the kept proposals into the docs and the retro into the log. Returns the applied map."""
    repo = repo or REPO
    st, _ = _ctx(sdir)
    R = load(sdir)
    n = str(_pass_n(st))
    rec = R["passes"].get(n)
    if not rec or rec.get("status") != "checked":
        raise RetroError(f"nothing to apply (retro status: {(rec or {}).get('status')})")
    applied = {}
    for pp in rec["proposals"]:
        if not rec["verdicts"].get(pp["id"], {}).get("keep"):
            continue
        if pp["action"] == "add":
            rid, doc = _add_rule(pp, st["name"], repo)
            target_tag = pp["tag"]
        else:
            rid, doc, target_tag = _amend_rule(pp, st["name"], repo)
        a = {"rule": rid, "doc": doc}
        # an amend of a [judge] rule changes the text its reviewer goal was written from: the goal gets the same
        # sentence as an extra fail condition, so the reviewer checks it and docs_lint's goal.drift stays honest
        if (pp["action"] == "add" and pp["tag"] == "judge") or (pp["action"] == "amend" and target_tag == "judge"):
            a["goal_doc"] = _add_goal(pp, rid, st["name"], repo, amend=pp["action"] == "amend")
        applied[pp["id"]] = a
    _log(rec, st, n, applied, repo)
    rec["applied"] = applied
    rec["status"] = "fixing" if _open_gaps(rec) else "done"
    rec["applied_at"] = _now()
    save(sdir, R)
    _score(sdir, "apply", None, None, None, None, f"{len(applied)} rule(s) written")
    return applied


# ---------------------------------------------------------------- fix: engine gaps closed before delivery

def _gap(i, g, by):
    if isinstance(g, dict):
        return g
    return {"id": f"G{i}", "text": str(g), "by": by, "status": "open"}


def _open_gaps(rec):
    return [g for g in rec.get("engine_gaps", []) if g.get("status") == "open"]


def _current(sdir):
    st, _ = _ctx(sdir)
    R = load(sdir)
    n = str(_pass_n(st))
    rec = R["passes"].get(n)
    if not rec:
        raise RetroError("no retro recorded for this pass yet (retro-end first)")
    return st, R, n, rec


def add_gap(sdir, text, by="orchestrator"):
    """An engine gap found outside the retro report (the orchestrator's own notes of the run): fixed like the rest."""
    if not text.strip():
        raise RetroError("an engine gap needs its text and evidence")
    st, R, n, rec = _current(sdir)
    gaps = rec.setdefault("engine_gaps", [])
    g = {"id": f"G{len(gaps) + 1}", "text": text.strip(), "by": by, "status": "open"}
    gaps.append(g)
    if rec.get("status") == "done":
        rec["status"] = "fixing"
    save(sdir, R)
    return g


def close_gap(sdir, gid, fixed=None, test=None, deferred=None, repo=None):
    """Close one gap: `fixed` (the commit) with `test` (the test that fails without the fix), or `deferred` (the
    owner's own words consenting to leave it). The last one closed finishes the retro and logs the closures."""
    if bool(fixed) == bool(deferred):
        raise RetroError("close a gap with --fixed <commit> --test <test> or --deferred '<the owner's consent>'")
    if fixed and not test:
        raise RetroError("a fixed gap names the test that covers it (--test)")
    st, R, n, rec = _current(sdir)
    g = next((x for x in rec.get("engine_gaps", []) if x["id"] == gid), None)
    if not g:
        raise RetroError(f"no engine gap {gid} (have: {', '.join(x['id'] for x in rec.get('engine_gaps', []))})")
    if g["status"] != "open":
        raise RetroError(f"{gid} is already {g['status']}")
    g.update({"status": "fixed", "commit": fixed, "test": test} if fixed else
             {"status": "deferred", "owner_consent": deferred})
    g["closed_at"] = _now()
    if not _open_gaps(rec) and rec.get("status") == "fixing":
        rec["status"] = "done"
        path = os.path.join(repo or REPO, LOG)
        L = [f"- Engine gaps of {st['name']} pass {n}, closed:"]
        for x in rec["engine_gaps"]:
            L.append(f"  - {x['id']} " + (f"fixed in {x['commit']} (test {x['test']})" if x["status"] == "fixed"
                                           else f"deferred with the owner's consent: {x['owner_consent']}")
                     + f": {x['text']}")
        with open(path, "a", encoding="utf-8") as f:
            f.write("\n".join(L) + "\n")
    save(sdir, R)
    _score(sdir, "fix", None, None, None, None, f"{gid} {g['status']}")
    return g


# ---------------------------------------------------------------- the queue's view

def pending_action(sdir, st, wf, terminal):
    """The retro's next_action, or None when this pass's retro is done. `terminal`: the done/hard_cap dict it
    precedes (kept under "then")."""
    rec = state(sdir, st)
    s = rec.get("status")
    sess = st["name"]
    model, check_model = models()
    end = terminal["action"]
    if s == "done":
        return None
    out = _pending(rec, s, sess, model, check_model, end)
    out["terminal"] = terminal
    return out


def _pending(rec, s, sess, model, check_model, end):
    if not s:
        return {"action": "retro", "model": model, "then_action": end,
                "say": f"the track is {'complete' if end == 'done' else 'stopped by the hard cap'}: run the retro "
                       "(prompts/v2/retro.md) on its pack before delivery, so this track's avoidable re-runs become "
                       "doc rules for the next",
                "command": f"python3 tools/v2.py retro-pack {sess}",
                "then": f"python3 tools/v2.py retro-end {sess} --report <report.json>"}
    if s == "proposed":
        return {"action": "retro_check", "model": check_model, "then_action": end,
                "say": f"creativity check of {len(rec['proposals'])} retro proposal(s) (prompts/v2/retro-check.md)",
                "command": f"python3 tools/v2.py retro-check-pack {sess}",
                "then": f"python3 tools/v2.py retro-check {sess} --keep P1 --drop 'P2: why'"}
    if s == "fixing":
        op = _open_gaps(rec)
        return {"action": "retro_fix", "model": None, "then_action": end,
                "say": f"fix {len(op)} engine gap(s) in the engine before delivery, each with a test that fails "
                       "without it (an engineering agent: docs/agents/engine-rules.md); only the owner's explicit "
                       "consent defers one: " + "; ".join(f"{g['id']}: {g['text']}" for g in op),
                "command": f"python3 tools/v2.py retro-gaps {sess}",
                "then": f"python3 tools/v2.py retro-gap {sess} {op[0]['id']} --fixed <commit> --test <test>"}
    return {"action": "retro_apply", "model": None, "then_action": end,
            "say": "write the kept retro rules into the docs and the log (a tool, no agent); then run "
                   "tools/docs_lint.py and commit the doc changes by path",
            "command": f"python3 tools/v2.py retro-apply {sess}"}
