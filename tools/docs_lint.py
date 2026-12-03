#!/usr/bin/env python3
"""tools/docs_lint.py: the lint of the v2 step docs, genre configs, reviewer docs and their machine counterparts
(docs/steps/README.md "Rule IDs and tags", "How a genre config overrides", "How reviewer docs derive"; V2 3.4).

Rules are list items `- **<step>.<scope>.R<n>** [tool|judge|guide] ...` in docs/steps/<step>.md (scope `general`)
and docs/genres/<genre>/<step>.md (scope = the genre id). Goals are list items starting with the rule id in
backticks in docs/steps/review/<step>.md and docs/genres/<genre>/review/<step>.md. Files in a genre folder that are
not a step doc (README.md, workflow.md, reference.md, anthem.md, ...) are not rule files.

Errors (exit 1):
  rule.id        a rule id not of the form <file's step>.<general | the genre id>.R<n>, or used twice
  rule.tag       a rule without exactly one tag ([tool], [judge] or [guide]) right after its id
  goal.missing   a [judge] rule with no goal in the matching reviewer doc
  goal.cites     a goal citing a rule that does not exist or is not [judge]
  goal.drift     a [judge] rule whose text changed since its goal was written (docs/review-goals.lock.json holds a
                 hash of each [judge] rule's text; after updating the goal, refresh it with --update-lock)
  tool.check     a [tool] rule naming no check (*Check:* `id`; "no new check" for a merge doc reusing its steps'
                 checks) or a check missing from the registry (engine/checks). For a genre with no engine/genres/
                 <genre>/ folder yet (not wired to the engine) a missing check is a warning: pending
  judge.count    more than 10 [judge] rules for one step in one genre (shared + genre; 9-10 is a warning)
  workflow       a workflow manifest (engine/genres/<genre>/workflow.json) that does not validate (non-library steps,
                 bad merges, ...), or a step it runs with no genre doc docs/genres/<genre>/<step>.md
  room.missing   a step doc with no "## Rule room" section (V2 3.4): every library step and merge doc in docs/steps,
                 and every genre doc of a step its workflow runs (a skipped step's stub needs none)
  pool           a pool (engine/genres/<genre>/pool.json) naming an instrument not in the bank or with a licence
                 that is not allowed (engine/bank.py pool_problems)
  override       a line under "Shared rules, overridden" with no reason, or naming a rule that does not exist
  override.off   a [tool] rule switched off in a genre doc whose check is not "off" in the genre's checks.json
  configured     a row under "Shared rules, configured" that states a value (a number) where the rule's check
                 needs a genre threshold (it skips with "needs a genre threshold (checks.json <check> <param>)") and
                 the genre's checks.json has none: the doc states a value the engine never reads (a row stating no
                 number, such as "no genre minimum set", is a warning)

  python3 tools/docs_lint.py [--update-lock] [--json] [--quiet]
"""
import argparse
import hashlib
import json
import os
import re
import sys

TOOLS = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(TOOLS)
ENGINE = os.path.join(REPO, "engine")
sys.path.insert(0, ENGINE)

STEPS_DIR = os.path.join(REPO, "docs", "steps")
GENRES_DIR = os.path.join(REPO, "docs", "genres")
ENGINE_GENRES = os.path.join(ENGINE, "genres")
LOCK = os.path.join(REPO, "docs", "review-goals.lock.json")

RULE = re.compile(r"^\s*[-*]\s+\*\*([A-Za-z0-9_]+\.[A-Za-z0-9_]+\.R\d+)\*\*(.*)$")
RULE_LOOSE = re.compile(r"^\s*[-*]\s+\*\*([a-z_]+\.[A-Za-z0-9_]+\.[A-Za-z]*\d*)\*\*\s*\[(tool|judge|guide)\]")
GOAL = re.compile(r"^\s*[-*]\s+`([A-Za-z0-9_]+\.[A-Za-z0-9_]+\.R\d+)`")
TAG = re.compile(r"\[(tool|judge|guide)\]")
CHECK_REF = re.compile(r"\*Checks?:\*(.*?)(?:\*[A-Z][a-z]+:\*|$)")
OVERRIDE = re.compile(r"^\s*[-*]\s+`?([a-z_]+\.general\.R\d+)`?\s*:\s*(.*)$")
NOT_RULE_FILES = {"README", "workflow", "reference", "anthem"}


class Lint:
    def __init__(self):
        self.errors, self.warnings = [], []

    def err(self, kind, where, msg):
        self.errors.append({"kind": kind, "where": where, "msg": msg})

    def warn(self, kind, where, msg):
        self.warnings.append({"kind": kind, "where": where, "msg": msg})


def rel(p):
    return os.path.relpath(p, REPO)


def lib_steps():
    from v2 import library as LIB
    return [s["id"] for s in LIB.lib()["steps"]], [m["id"] for m in LIB.lib()["merges"]]


def rule_files():
    """[(path, step, scope, genre or None)]: every step doc that may hold rules."""
    steps, merges = lib_steps()
    names = set(steps) | set(merges)
    out = []
    for fn in sorted(os.listdir(STEPS_DIR)):
        st = fn[:-3]
        if fn.endswith(".md") and st in names:
            out.append((os.path.join(STEPS_DIR, fn), st, "general", None))
    for g in sorted(os.listdir(GENRES_DIR)):
        gd = os.path.join(GENRES_DIR, g)
        if not os.path.isdir(gd):
            continue
        for fn in sorted(os.listdir(gd)):
            st = fn[:-3]
            if fn.endswith(".md") and st not in NOT_RULE_FILES:
                out.append((os.path.join(gd, fn), st, g, g))
    return out


def parse_rules(L):
    """{id: {id, tag, text, path, line, step, scope, genre, checks, retired}}"""
    rules = {}
    steps, merges = lib_steps()
    names = set(steps) | set(merges)
    for path, st, scope, genre in rule_files():
        fence = False
        with open(path, encoding="utf-8") as fh:
            lines = fh.read().splitlines()
        for i, ln in enumerate(lines, 1):
            if ln.strip().startswith("```"):
                fence = not fence
            if fence:
                continue
            m = RULE.match(ln)
            if not m:
                if RULE_LOOSE.match(ln):
                    L.err("rule.id", f"{rel(path)}:{i}", f"malformed rule id '{RULE_LOOSE.match(ln).group(1)}'")
                continue
            rid, rest = m.group(1), m.group(2)
            where = f"{rel(path)}:{i}"
            if st not in names:
                L.err("rule.id", where, f"{rid}: '{os.path.basename(path)}' is not a library step or merge doc "
                                        "(rules live only in step docs)")
            p_step, p_scope, _ = rid.split(".")
            if p_step != st or p_scope != scope:
                L.err("rule.id", where, f"{rid}: expected {st}.{scope}.R<n> in this file")
            if rid in rules:
                L.err("rule.id", where, f"{rid} used twice (also {rules[rid]['path']}:{rules[rid]['line']})")
                continue
            retired = "(retired" in rest[:40]
            tags = TAG.findall(rest[:40])
            lead = re.match(r"\s*\[(tool|judge|guide)\]", rest)
            if not lead or len(tags) != 1:
                if not retired:
                    L.err("rule.tag", where, f"{rid}: exactly one tag ([tool], [judge] or [guide]) right after the id "
                                             f"(found {tags or 'none'})")
            tag = lead.group(1) if lead else (tags[0] if tags else None)
            text = rest[lead.end():].strip() if lead else rest.strip()
            # a rule's text runs on over its indented continuation lines
            j = i
            while j < len(lines) and lines[j].startswith("  ") and not RULE.match(lines[j]) \
                    and not lines[j].lstrip().startswith(("- **", "* **")):
                text += " " + lines[j].strip()
                j += 1
            ck = []
            for cm in CHECK_REF.finditer(text):
                ck += re.findall(r"`([a-z_]+\.[a-z0-9_]+)`", cm.group(1))
            rules[rid] = {"id": rid, "tag": tag, "text": text, "path": rel(path), "line": i, "step": st,
                          "scope": scope, "genre": genre, "checks": ck, "retired": retired}
    return rules


def review_file(step, genre=None):
    if genre:
        return os.path.join(GENRES_DIR, genre, "review", f"{step}.md")
    return os.path.join(STEPS_DIR, "review", f"{step}.md")


def parse_goals():
    """{rule id: [where, ...]} of every goal line in every reviewer doc."""
    goals = {}
    dirs = [os.path.join(STEPS_DIR, "review")] + [os.path.join(GENRES_DIR, g, "review")
                                                  for g in sorted(os.listdir(GENRES_DIR))]
    for d in dirs:
        if not os.path.isdir(d):
            continue
        for fn in sorted(os.listdir(d)):
            if not fn.endswith(".md"):
                continue
            p = os.path.join(d, fn)
            with open(p, encoding="utf-8") as fh:
                for i, ln in enumerate(fh.read().splitlines(), 1):
                    m = GOAL.match(ln)
                    if m:
                        goals.setdefault(m.group(1), []).append(f"{rel(p)}:{i}")
    return goals


def rule_hash(r):
    return hashlib.sha256(re.sub(r"\s+", " ", r["text"]).strip().encode("utf-8")).hexdigest()[:16]


def replaced_steps(genre):
    """Steps a genre replaces whole (`Replaces: docs/steps/<step>.md` after the title)."""
    out = set()
    gd = os.path.join(GENRES_DIR, genre)
    for fn in os.listdir(gd):
        if fn.endswith(".md"):
            with open(os.path.join(gd, fn), encoding="utf-8") as fh:
                head = fh.read(600)
            if re.search(r"^Replaces:\s*docs/steps/" + re.escape(fn), head, re.M):
                out.add(fn[:-3])
    return out


def lint_goals(L, rules, goals, update_lock):
    lock = {}
    if os.path.exists(LOCK):
        with open(LOCK) as fh:
            lock = json.load(fh).get("rules", {})
    judge = {k: r for k, r in rules.items() if r["tag"] == "judge" and not r["retired"]}
    for rid, r in judge.items():
        want = rel(review_file(r["step"], r["genre"]))
        here = [w for w in goals.get(rid, []) if w.startswith(want + ":")]
        if not here:
            L.err("goal.missing", f"{r['path']}:{r['line']}", f"{rid} is [judge] but has no goal in {want}")
    for gid, ws in goals.items():
        r = rules.get(gid)
        for w in ws:
            if r is None:
                L.err("goal.cites", w, f"goal cites {gid}, which does not exist")
            elif r["tag"] != "judge":
                L.err("goal.cites", w, f"goal cites {gid}, which is [{r['tag']}], not [judge]")
    new = {rid: rule_hash(r) for rid, r in sorted(judge.items())}
    if update_lock:
        with open(LOCK, "w") as fh:
            json.dump({"_about": "tools/docs_lint.py: a hash of the text of every [judge] rule, taken when its goal "
                                 "was last checked against it. A changed hash is goal drift: update the goal in the "
                                 "reviewer doc, then run tools/docs_lint.py --update-lock.", "rules": new},
                      fh, indent=1, sort_keys=False)
            fh.write("\n")
        return
    if not lock:
        L.err("goal.drift", rel(LOCK), "no lock file: run tools/docs_lint.py --update-lock once the goals are checked")
        return
    for rid, h in new.items():
        if rid not in lock:
            L.err("goal.drift", f"{judge[rid]['path']}:{judge[rid]['line']}",
                  f"{rid} is new since the lock: check its goal, then --update-lock")
        elif lock[rid] != h:
            L.err("goal.drift", f"{judge[rid]['path']}:{judge[rid]['line']}",
                  f"{rid}'s text changed since its goal was written: update the goal, then --update-lock")


def lint_tool_checks(L, rules):
    import checks as CK
    reg = set(CK.ids())
    builtin = {"scope.layer_ownership", "ledger.block_shape"}
    for rid, r in rules.items():
        if r["tag"] != "tool" or r["retired"]:
            continue
        if not r["checks"]:
            if "no new check" not in r["text"]:
                L.err("tool.check", f"{r['path']}:{r['line']}", f"{rid} is [tool] but names no check (*Check:* `id`)")
            continue
        # a genre not yet wired to the engine (no engine/genres/<genre>/) has its new checks pending: a warning
        wired = r["genre"] is None or os.path.isdir(os.path.join(ENGINE_GENRES, r["genre"]))
        for c in r["checks"]:
            if c not in reg and c not in builtin:
                (L.err if wired else L.warn)(
                    "tool.check", f"{r['path']}:{r['line']}",
                    f"{rid}: check `{c}` is not in the registry (engine/checks)" +
                    ("" if wired else f" (pending: no engine/genres/{r['genre']}/ yet)"))


def genres():
    return sorted(g for g in os.listdir(GENRES_DIR) if os.path.isdir(os.path.join(GENRES_DIR, g)))


def lint_judge_count(L, rules):
    steps, merges = lib_steps()
    shared = {}
    for r in rules.values():
        if r["tag"] == "judge" and not r["retired"]:
            key = (r["genre"], r["step"])
            shared[key] = shared.get(key, 0) + 1
    for g in genres():
        rep = replaced_steps(g)
        for st in steps + merges:
            n = shared.get((g, st), 0) + (0 if st in rep else shared.get((None, st), 0))
            if not os.path.exists(os.path.join(GENRES_DIR, g, f"{st}.md")):
                continue
            where = f"docs/genres/{g}/{st}.md"
            if n > 10:
                L.err("judge.count", where, f"{n} [judge] rules for {st} in {g} (shared + genre): at most 8-10")
            elif n > 8:
                L.warn("judge.count", where, f"{n} [judge] rules for {st} in {g} (shared + genre): at the 8-10 limit")


def lint_workflows(L):
    from v2 import workflow as W
    if not os.path.isdir(ENGINE_GENRES):
        return
    for g in sorted(os.listdir(ENGINE_GENRES)):
        p = os.path.join(ENGINE_GENRES, g, "workflow.json")
        if not os.path.exists(p):
            continue
        try:
            with open(p) as fh:
                wf = json.load(fh)
        except Exception as e:
            L.err("workflow", rel(p), f"not JSON: {e}")
            continue
        probs = W.validate(wf)
        for pr in probs:
            L.err("workflow", rel(p), pr)
        if probs:
            continue
        for u in W.units(wf):
            for st in u["steps"]:
                d = os.path.join(GENRES_DIR, g, f"{st}.md")
                if not os.path.exists(d):
                    L.err("workflow", rel(p), f"step {st} runs in {g} but has no genre doc {rel(d)}")
                elif not has_room(d):
                    L.err("room.missing", rel(d), f"step {st} runs in {g} but its genre doc has no \"## Rule room\"")


def has_room(path):
    with open(path, encoding="utf-8") as fh:
        return any(ln.strip() == "## Rule room" for ln in fh)


def lint_shared_room(L):
    steps, merges = lib_steps()
    for st in steps + merges:
        d = os.path.join(REPO, "docs", "steps", f"{st}.md")
        if os.path.exists(d) and not has_room(d):
            L.err("room.missing", rel(d), f"shared step doc {st} has no \"## Rule room\"")


def lint_pools(L):
    import bank as BK
    try:
        m, cat = BK.load_manifest(), BK.load_catalogue()
    except Exception as e:
        L.err("pool", "engine/bank.json", f"the bank does not load: {e}")
        return
    libs, defs = BK.libraries(m), BK.definitions(cat)
    for g in BK.pool_genres():
        try:
            e, w = BK.pool_problems(g, BK.load_pool(g), defs, libs, cat)
        except ValueError as ex:
            e, w = [str(ex)], []
        for x in e:
            L.err("pool", rel(BK.pool_path(g)), x)
        for x in w:
            L.warn("pool", rel(BK.pool_path(g)), x)


def overrides(genre):
    """[(rule id, text, where)] of the lines under each 'Shared rules, overridden' heading of a genre's docs."""
    out = []
    gd = os.path.join(GENRES_DIR, genre)
    for fn in sorted(os.listdir(gd)):
        if not fn.endswith(".md") or fn[:-3] in NOT_RULE_FILES:
            continue
        p = os.path.join(gd, fn)
        inside = False
        with open(p, encoding="utf-8") as fh:
            for i, ln in enumerate(fh.read().splitlines(), 1):
                if ln.startswith("#"):
                    inside = "shared rules, overridden" in ln.lower()
                    continue
                if inside:
                    m = OVERRIDE.match(ln)
                    if m:
                        out.append((m.group(1), m.group(2), f"{rel(p)}:{i}", fn[:-3]))
    return out


def lint_overrides(L, rules):
    from checks import config as CF
    for g in genres():
        cpath = os.path.join(ENGINE_GENRES, g, "checks.json")
        has_cfg = os.path.exists(cpath)
        missing_cfg = []
        for rid, text, where, step in overrides(g):
            r = rules.get(rid)
            if r is None:
                L.err("override", where, f"overrides {rid}, which does not exist")
                continue
            low = text.lower()
            replaced = low.startswith("replaced by")
            if "reason:" not in low:
                (L.warn if replaced else L.err)("override", where, f"{rid}: an override needs 'Reason:'")
            if not re.match(r"off\b", low) or r["tag"] != "tool":
                continue
            for cid in r["checks"]:
                if not has_cfg:
                    missing_cfg.append(cid)
                    continue
                steps = [r["step"]]
                offs = [CF.effective(cid, st, g)["severity"] == "off" for st in steps]
                if not all(offs):
                    L.err("override.off", where, f"{rid} is off here but its check `{cid}` is not \"off\" in "
                                                 f"{rel(cpath)} (step {r['step']})")
        if missing_cfg:
            L.warn("override.off", f"docs/genres/{g}", f"no engine/genres/{g}/checks.json: checks of [tool] rules "
                                                       f"switched off in the docs are not off: {sorted(set(missing_cfg))}")


CONFIGURED_ROW = re.compile(r"^\|\s*`?([a-z_]+\.general\.R\d+)`?\s*\|(.*)$")
NEEDS_THRESHOLD = re.compile(r"needs a genre threshold \(checks\.json ([a-z_]+\.[a-z0-9_]+) ([a-z0-9_ ]+)\)")


def configured_rows(genre):
    """[(rule id, value text, where)] of the table rows under each 'Shared rules, configured' heading."""
    out = []
    gd = os.path.join(GENRES_DIR, genre)
    for fn in sorted(os.listdir(gd)):
        if not fn.endswith(".md") or fn[:-3] in NOT_RULE_FILES:
            continue
        p = os.path.join(gd, fn)
        inside = False
        with open(p, encoding="utf-8") as fh:
            for i, ln in enumerate(fh.read().splitlines(), 1):
                if ln.startswith("#"):
                    inside = "shared rules, configured" in ln.lower()
                    continue
                m = CONFIGURED_ROW.match(ln) if inside else None
                if m:
                    out.append((m.group(1), m.group(2).split("|")[0].strip(), f"{rel(p)}:{i}"))
    return out


def threshold_checks():
    """{check id: [param, ...]}: the checks that skip without a genre threshold, read from their own skip notes
    ('needs a genre threshold (checks.json <id> <param>[ or <param>])') in engine/checks/*.py."""
    out = {}
    d = os.path.join(ENGINE, "checks")
    for fn in sorted(os.listdir(d)):
        if fn.endswith(".py"):
            with open(os.path.join(d, fn), encoding="utf-8") as fh:
                for m in NEEDS_THRESHOLD.finditer(fh.read()):
                    out.setdefault(m.group(1), []).extend(x for x in m.group(2).split(" or ") if x.strip())
    return out


def lint_configured(L, rules):
    """A 'Shared rules, configured' row states a value; where the rule's check needs a genre threshold, the genre's
    checks.json must carry it, or the check skips and the stated value is never read (029-clockwork: clarity.crest
    and master.width)."""
    from checks import config as CF
    need = threshold_checks()
    for g in genres():
        if not os.path.exists(os.path.join(ENGINE_GENRES, g, "checks.json")):
            continue
        for rid, val, where in configured_rows(g):
            r = rules.get(rid)
            if r is None or r["tag"] != "tool" or r["retired"]:
                continue
            for cid in r["checks"]:
                if cid not in need:
                    continue
                eff = CF.effective(cid, r["step"], g)
                if eff["severity"] == "off":
                    continue
                if all(eff["params"].get(k) is None for k in need[cid]):
                    # a row that states a number states a threshold: an error; a row with none ('no genre
                    # minimum set', 'see R5') says the check reads as context: a warning
                    (L.err if re.search(r"\d", val) else L.warn)("configured", where, f"{rid} is configured here ('{val}') but `{cid}` has no "
                                               f"{' or '.join(need[cid])} in engine/genres/{g}/checks.json: "
                                               "the check skips")


def run(update_lock=False):
    L = Lint()
    rules = parse_rules(L)
    goals = parse_goals()
    lint_goals(L, rules, goals, update_lock)
    lint_tool_checks(L, rules)
    lint_judge_count(L, rules)
    lint_workflows(L)
    lint_shared_room(L)
    lint_pools(L)
    lint_overrides(L, rules)
    lint_configured(L, rules)
    return L, rules


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0], epilog=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--update-lock", action="store_true", help="refresh docs/review-goals.lock.json")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--quiet", action="store_true", help="errors only")
    a = ap.parse_args(argv)
    L, rules = run(update_lock=a.update_lock)
    if a.json:
        print(json.dumps({"errors": L.errors, "warnings": L.warnings, "rules": len(rules)}, indent=1))
    else:
        for e in L.errors:
            print(f"ERROR {e['kind']:<13} {e['where']}: {e['msg']}")
        if not a.quiet:
            for w in L.warnings:
                print(f"warn  {w['kind']:<13} {w['where']}: {w['msg']}")
        tags = {}
        for r in rules.values():
            tags[r["tag"]] = tags.get(r["tag"], 0) + 1
        print(f"{len(rules)} rules ({', '.join(f'{k} {v}' for k, v in sorted(tags.items(), key=str))}); "
              f"{len(L.errors)} errors, {len(L.warnings)} warnings" + ("; lock updated" if a.update_lock else ""))
    return 1 if L.errors else 0


if __name__ == "__main__":
    sys.exit(main())
