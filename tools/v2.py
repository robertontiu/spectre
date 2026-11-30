#!/usr/bin/env python3
"""tools/v2.py: the v2 step workflow on the command line (docs/V2.md; engine/v2/).

A v2 session is sessions/NNN-name/ with v2.json, project/<layer>.json, ledger.json and scorecard.json
(engine/v2/session.py). Sessions are named NNN-name and looked up under sessions/ (or given as a path).

Session
  init NNN-name --genre G [--lead-mode instrument|vocal-ready|voice] [--creative-model M] [--title T]
        create the session: project/brief.json (genre, lead mode), an empty ledger and scorecard. The genre needs
        engine/genres/<G>/workflow.json. --creative-model is the owner's prompt-time choice of creative model (V2
        section 10): every step agent of the track runs on it, and the scorecard records it (default: the
        workflow's, opus)
  status S                         the units, which passed, the open step, reopenings, the next unit

Workflow
  workflow show [G]                the order, ownership, models, loop-backs and priority (all genres if none)
  workflow validate [G]            validate workflow files; exit 1 on any problem

One step (one unit: a library step or a sanctioned merge)
  step-begin S UNIT [--model M] [--requested-by UNIT --reason TEXT --lock L<n>] [--out-of-order]
        open the step: snapshot project/ and the ledger. Reopening a unit that passed is recorded with who asked,
        why and which lock it breaks (V2 section 7)
  own-check S [--revert]           the ownership diff so far (exit 1 on a violation; --revert reverts them)
  step-end S [--allow L<n> ...] [--tokens-in N] [--tokens-out N] [--cost USD] [--note TEXT] [--abort]
        close the step: scope.layer_ownership (non-owned changes reverted, the step fails), the layers validate,
        the locks hold (--allow: lock ids a queued request sanctioned), ledger.block_shape (exactly one new block of
        the fixed shape under the cap). Exit 1 on failure; the step stays open to be fixed. --abort restores the
        snapshot and closes the step as aborted

Ledger (ledger.json)
  ledger add S --decision TEXT ... --lock TEXT[@layer:/json/pointer] ... --open TEXT ...
               --render vNNN --readout TEXT [--model M] [--block FILE.json]
        append the open step's block (--block: a JSON file holding decisions/locked/open/render instead). A lock
        with @layer:/pointer is machine-checked: its value is captured now (e.g. --lock "tempo 132@harmony:/bpm").
        With no step open, only a ruling may be added: --ruling ID --priority N (>= 1) [--unit UNIT]
  ledger show S [--last N] [--json]
  ledger check S                   shape and cap of every block; locks against the current layers (exit 1 on a problem)

Scorecard (scorecard.json)
  scorecard add S --kind step|check|review|reopen|ruling|ownership|ledger [--step --unit --model --role --round
               --id --result --value --threshold --items a,b --note --from --reason --lock --tokens-in --tokens-out
               --cost]       e.g. a reviewer verdict: --kind review --unit harmony --model sonnet --role reviewer
                             --result fail --items harmony.jazz_swing_combo.R4
  scorecard show S [--json]        totals per step and per model

Layers
  merge S [-o FILE] [--strict]     the merged project (what studio.py renders) to stdout or FILE
  validate S [--complete]          validate the layers (--complete: pending patterns and stale articulation are errors)
  split PROJECT.json OUTDIR [--genre G | --bass groove|parts|harmony --skip STEP ... --tempo LAYER] [--no-charts]
        cut a v1 project.json into layer files (migration, tests); prints what it had to change

Engine passthrough (each waits for a slot first: tools/remix/waitfree.sh, AGENTS.md rule 7; --no-wait skips it)
  render S [--solo T]              studio.py render on the merged layers, BEAT_DIR = the session
  listen S [-- listen flags]       studio.py listen in the session
  master S [vNNN] [-- master flags]  studio.py master; flags default from project/master.json "release"

Exit codes: 0 ok, 1 a check failed, 2 a usage or state error.
"""
import argparse
import json
import os
import subprocess
import sys

TOOLS = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(TOOLS)
ENGINE = os.path.join(REPO, "engine")
sys.path.insert(0, ENGINE)  # engine/ first: `v2` is the engine package, not this file

from v2 import layers as LY  # noqa: E402
from v2 import ledger as LG  # noqa: E402
from v2 import scorecard as SC  # noqa: E402
from v2 import session as SS  # noqa: E402
from v2 import workflow as W  # noqa: E402

ERRORS = (SS.SessionError, LY.LayerError, LY.SplitError, LG.LedgerError, SC.ScorecardError, W.WorkflowError,
          KeyError)


def _sess(a):
    return SS.resolve(a.session, root=getattr(a, "root", None))


def cmd_init(a):
    d = SS.init(a.name, a.genre, lead_mode=a.lead_mode, creative_model=a.creative_model, root=a.root, title=a.title)
    print(f"created {d}")
    print(SS.status(d))


def cmd_status(a):
    print(SS.status(_sess(a)))


def cmd_workflow(a):
    gs = [a.genre] if a.genre else W.genres()
    bad = 0
    for g in gs:
        try:
            wf = W.load(g)
        except W.WorkflowError as e:
            print(e)
            bad += 1
            continue
        print(W.describe(wf) if a.action == "show" else f"{g}: ok")
    return 1 if bad else 0


def cmd_step_begin(a):
    r = SS.step_begin(_sess(a), a.unit, model=a.model, requested_by=a.requested_by, reason=a.reason, lock=a.lock,
                      out_of_order=a.out_of_order)
    print(f"step {r['unit']} open (run {r['run']} of at most {r['cap']}, round {r['round']}"
          f"{', a reopening' if r['reopen'] else ''}): writes {'every layer' if r['layers'] == 'all' else ', '.join(r['layers'])}; "
          f"model {r['model']}")
    for n in r["notes"]:
        print(f"note: {n}")


def cmd_own_check(a):
    d = SS.own_check(_sess(a), revert_violations=a.revert)
    print(f"changed {d['changed'] or '-'}  added {d['added'] or '-'}  removed {d['removed'] or '-'}")
    for f, why in d["violations"]:
        print(f"VIOLATION {f}: {why}" + (" (reverted)" if a.revert else ""))
    return 1 if d["violations"] else 0


def cmd_step_end(a):
    r = SS.step_end(_sess(a), allow=a.allow or (), tokens_in=a.tokens_in, tokens_out=a.tokens_out,
                    cost_usd=a.cost, note=a.note, abort=a.abort)
    if r.get("aborted"):
        print(f"step {r['unit']} aborted; restored {r['reverted'] or 'nothing'}")
        return 1
    for w in r["warnings"]:
        print(f"warning: {w}")
    for f in r["failures"]:
        print(f"FAIL {f}")
    print(f"step {r['unit']}: {'passed, closed' if r['ok'] else 'failed, still open (fix and step-end again, or --abort)'}")
    return 0 if r["ok"] else 1


def cmd_ledger(a):
    sdir = _sess(a)
    P = SS.paths(sdir)
    L = LG.load(P["ledger"])
    if a.action == "show":
        if a.json:
            blocks = L["blocks"][-a.last:] if a.last else L["blocks"]
            print(json.dumps(dict(L, blocks=blocks), indent=1, ensure_ascii=False))
        else:
            print(LG.show(L, last=a.last))
        return 0
    if a.action == "check":
        bad = 0
        for b in L["blocks"]:
            for e in LG.check_block(b):
                print(f"block #{b.get('n')}: {e}")
                bad += 1
        broken, _ = LG.check_locks(L, LY.read_layers(P["project"]))
        for v in broken:
            lk = v["lock"]
            print(f"lock {lk['id']} broken: {lk['text']} ({lk['layer']}{lk['path']}: {json.dumps(lk.get('value'))[:60]} "
                  f"-> {json.dumps(v['now'])[:60]})")
            bad += 1
        m, t = LG.effective_locks(L)
        print(f"{len(L['blocks'])} blocks, {len(m)} machine locks, {len(t)} text locks: "
              f"{'ok' if not bad else str(bad) + ' problem(s)'}")
        return 1 if bad else 0
    # add
    st = SS.load_state(sdir)
    cur = st.get("current")
    if a.block:
        with open(a.block) as f:
            src = json.load(f)
    else:
        src = {"decisions": a.decision or [], "locked": [LG.parse_lock(x) for x in a.lock or []],
               "open": a.open or [],
               "render": {"version": None if a.render in (None, "none", "-") else a.render, "readout": a.readout or ""}}
    if cur:
        if a.ruling:
            raise SS.SessionError("a ruling is added between steps, not inside one")
        step, unit, model, rnd, prio = cur["unit"], cur["unit"], a.model or cur["model"], cur["round"], 0
    else:
        if not a.ruling:
            raise SS.SessionError("no step is open: step-begin first (only a ruling, --ruling ID --priority N, is "
                                  "added between steps)")
        if not a.priority or a.priority < 1:
            raise SS.SessionError("a ruling's locks carry its priority: --priority N (>= 1)")
        wf = SS.workflow_of(st)
        step, unit, model, rnd, prio = "resolver", a.unit or f"ruling:{a.ruling}", \
            a.model or W.model_for(wf, None, role="resolver"), None, a.priority
    b = LG.new_block(L, step, unit, model, rnd, src.get("decisions", []), src.get("locked", []), src.get("open", []),
                     src.get("render"), layers=LY.read_layers(P["project"]), priority=prio,
                     ruling=a.ruling)
    LG.append(L, b)
    LG.save(P["ledger"], L)
    if not cur:
        S = SC.load(P["scorecard"])
        SC.add(S, kind="ruling", id=a.ruling, unit=unit, model=model, role="resolver",
               note="; ".join(b["decisions"])[:300] or None, items=[lk["id"] for lk in b["locked"]] or None)
        SC.save(P["scorecard"], S)
    print(f"ledger block #{b['n']} added for {unit} (~{LG.tokens(b)} of {LG.CAP} tokens; locks "
          f"{', '.join(lk['id'] for lk in b['locked']) or 'none'})")
    return 0


def cmd_scorecard(a):
    P = SS.paths(_sess(a))
    S = SC.load(P["scorecard"])
    if a.action == "show":
        print(json.dumps(SC.summary(S), indent=1) if a.json else SC.show(S))
        return 0
    val = a.value
    try:
        val = float(val) if val is not None else None
    except ValueError:
        pass
    SC.add(S, kind=a.kind, step=a.step, unit=a.unit, model=a.model, role=a.role, round=a.round, id=a.id,
           result=a.result, value=val, threshold=a.threshold, items=a.items.split(",") if a.items else None,
           note=a.note, reason=a.reason, lock=a.lock, tokens_in=a.tokens_in, tokens_out=a.tokens_out,
           cost_usd=a.cost, **{"from": a.from_})
    SC.save(P["scorecard"], S)
    print(f"scorecard: {a.kind} entry added ({len(S['entries'])} entries)")
    return 0


def _ctx(sdir):
    tempo, bass, skip, genre = LY.session_context(os.path.join(sdir, "project"))
    return tempo, bass


def cmd_merge(a):
    sdir = _sess(a)
    tempo, bass = _ctx(sdir)
    P, notes = LY.merge(LY.read_layers(SS.paths(sdir)["project"]), tempo_layer=tempo, bass=bass, strict=a.strict)
    for n in notes:
        print(f"notice: {n}", file=sys.stderr)
    txt = json.dumps(P, indent=1, ensure_ascii=False)
    if a.output:
        with open(a.output, "w") as f:
            f.write(txt + "\n")
        print(f"wrote {a.output}", file=sys.stderr)
    else:
        print(txt)
    return 0


def cmd_validate(a):
    sdir = _sess(a)
    tempo, bass = _ctx(sdir)
    errs, warns = LY.validate(LY.read_layers(SS.paths(sdir)["project"]), tempo_layer=tempo, bass=bass,
                              complete=a.complete)
    for w in warns:
        print(f"warning: {w}")
    for e in errs:
        print(f"ERROR {e}")
    print(f"{len(errs)} error(s), {len(warns)} warning(s)")
    return 1 if errs else 0


def cmd_split(a):
    with open(a.project) as f:
        P = json.load(f)
    bass, skip, tempo = a.bass, a.skip or [], a.tempo
    if a.genre:
        wf = W.load(a.genre)
        bass, skip, tempo = wf["bass"], wf["skip"], W.tempo_layer(wf)
    layers, notes = LY.split(P, bass=bass or "parts", skip=skip, tempo_layer=tempo or "harmony",
                             charts=not a.no_charts)
    if a.genre:
        layers.setdefault("brief", {})["genre"] = a.genre
    LY.write_layers(a.outdir, layers)
    for n in notes:
        print(f"notice: {n}")
    print(f"wrote {', '.join(sorted(layers))} to {a.outdir}")
    return 0


def _wait(kind, a):
    if getattr(a, "no_wait", False):
        return
    subprocess.run(["bash", os.path.join(TOOLS, "remix", "waitfree.sh"), kind], check=True)


def _studio(sdir, args):
    env = dict(os.environ, BEAT_DIR=sdir)
    return subprocess.run([sys.executable, os.path.join(ENGINE, "studio.py")] + args, env=env, cwd=sdir).returncode


def cmd_render(a):
    sdir = _sess(a)
    _wait("render", a)
    return _studio(sdir, ["render", os.path.join(sdir, "project")] + (["--solo", a.solo] if a.solo else []))


def cmd_listen(a):
    sdir = _sess(a)
    _wait("render", a)
    return _studio(sdir, ["listen"] + a.rest)


def cmd_master(a):
    sdir = _sess(a)
    flags = []
    mp = os.path.join(SS.paths(sdir)["project"], "master.json")
    rel = {}
    if os.path.exists(mp):
        with open(mp) as f:
            rel = json.load(f).get("release") or {}
    given = " ".join(a.rest)
    for k, v in rel.items():
        opt = "--" + k.replace("_", "-")
        if opt in given:
            continue  # an explicit flag wins over master.json
        if isinstance(v, bool):
            flags += [opt] if v else []
        else:
            flags += [opt, str(v)]
    _wait("master", a)
    return _studio(sdir, ["master"] + ([a.version] if a.version else []) + flags + a.rest)


def main(argv=None):
    ap = argparse.ArgumentParser(prog="tools/v2.py", description=__doc__.split("\n\n")[0],
                                 formatter_class=argparse.RawDescriptionHelpFormatter, epilog=__doc__)
    sub = ap.add_subparsers(dest="cmd", required=True)

    def sess(p):
        p.add_argument("session", help="NNN-name under sessions/, or a path")
        p.add_argument("--root", help="the sessions folder (default: sessions/)")
        return p

    p = sub.add_parser("init", help="create a v2 session")
    p.add_argument("name")
    p.add_argument("--genre", required=True)
    p.add_argument("--lead-mode", default="instrument", choices=LY.LEAD_MODES)
    p.add_argument("--creative-model")
    p.add_argument("--title")
    p.add_argument("--root")
    p.set_defaults(fn=cmd_init)
    sess(sub.add_parser("status", help="where the session stands")).set_defaults(fn=cmd_status)
    p = sub.add_parser("workflow", help="show or validate genre workflows")
    p.add_argument("action", choices=("show", "validate"))
    p.add_argument("genre", nargs="?")
    p.set_defaults(fn=cmd_workflow)
    p = sess(sub.add_parser("step-begin", help="open a step"))
    p.add_argument("unit")
    p.add_argument("--model")
    p.add_argument("--requested-by")
    p.add_argument("--reason")
    p.add_argument("--lock", help="the lock id the reopening breaks")
    p.add_argument("--out-of-order", action="store_true")
    p.set_defaults(fn=cmd_step_begin)
    p = sess(sub.add_parser("own-check", help="the ownership diff of the open step"))
    p.add_argument("--revert", action="store_true")
    p.set_defaults(fn=cmd_own_check)
    p = sess(sub.add_parser("step-end", help="close the open step (checks)"))
    p.add_argument("--allow", action="append", help="a lock id a queued request sanctioned (repeat)")
    p.add_argument("--tokens-in", type=int)
    p.add_argument("--tokens-out", type=int)
    p.add_argument("--cost", type=float, help="USD")
    p.add_argument("--note")
    p.add_argument("--abort", action="store_true")
    p.set_defaults(fn=cmd_step_end)
    p = sub.add_parser("ledger", help="the track ledger")
    p.add_argument("action", choices=("add", "show", "check"))
    sess(p)
    p.add_argument("--decision", action="append")
    p.add_argument("--lock", action="append", help="TEXT or TEXT@layer:/json/pointer")
    p.add_argument("--open", action="append")
    p.add_argument("--render", help="the render version, e.g. v004 ('none' before the first render)")
    p.add_argument("--readout")
    p.add_argument("--block", help="a JSON file with decisions, locked, open, render")
    p.add_argument("--model")
    p.add_argument("--ruling")
    p.add_argument("--priority", type=int)
    p.add_argument("--unit")
    p.add_argument("--last", type=int)
    p.add_argument("--json", action="store_true")
    p.set_defaults(fn=cmd_ledger)
    p = sub.add_parser("scorecard", help="the scorecard")
    p.add_argument("action", choices=("add", "show"))
    sess(p)
    p.add_argument("--kind", choices=SC.KINDS)
    for k in ("step", "unit", "model", "id", "result", "threshold", "items", "note", "reason", "lock"):
        p.add_argument("--" + k)
    p.add_argument("--role", choices=SC.ROLES)
    p.add_argument("--round", type=int)
    p.add_argument("--value")
    p.add_argument("--from", dest="from_")
    p.add_argument("--tokens-in", type=int)
    p.add_argument("--tokens-out", type=int)
    p.add_argument("--cost", type=float)
    p.add_argument("--json", action="store_true")
    p.set_defaults(fn=cmd_scorecard)
    p = sess(sub.add_parser("merge", help="the merged project"))
    p.add_argument("-o", "--output")
    p.add_argument("--strict", action="store_true")
    p.set_defaults(fn=cmd_merge)
    p = sess(sub.add_parser("validate", help="validate the layers"))
    p.add_argument("--complete", action="store_true")
    p.set_defaults(fn=cmd_validate)
    p = sub.add_parser("split", help="cut a v1 project.json into layers")
    p.add_argument("project")
    p.add_argument("outdir")
    p.add_argument("--genre")
    p.add_argument("--bass", choices=("groove", "parts", "harmony"))
    p.add_argument("--skip", action="append")
    p.add_argument("--tempo", choices=LY.MUSICAL)
    p.add_argument("--no-charts", action="store_true")
    p.set_defaults(fn=cmd_split)
    p = sess(sub.add_parser("render", help="studio.py render on the merged layers"))
    p.add_argument("--solo")
    p.add_argument("--no-wait", action="store_true")
    p.set_defaults(fn=cmd_render)
    p = sess(sub.add_parser("listen", help="studio.py listen in the session"))
    p.add_argument("--no-wait", action="store_true")
    p.add_argument("rest", nargs=argparse.REMAINDER)
    p.set_defaults(fn=cmd_listen)
    p = sess(sub.add_parser("master", help="studio.py master in the session"))
    p.add_argument("version", nargs="?")
    p.add_argument("--no-wait", action="store_true")
    p.add_argument("rest", nargs=argparse.REMAINDER)
    p.set_defaults(fn=cmd_master)
    a = ap.parse_args(argv)
    if hasattr(a, "rest"):
        rest, a.rest = list(a.rest), []
        while rest:  # our own options may come after the session; the rest goes to studio.py
            x = rest.pop(0)
            if x == "--root" and rest:
                a.root = rest.pop(0)
            elif x.startswith("--root="):
                a.root = x.split("=", 1)[1]
            elif x == "--no-wait":
                a.no_wait = True
            elif x != "--":
                a.rest.append(x)
    if getattr(a, "version", None) and a.version.startswith("-"):
        a.rest, a.version = [a.version] + a.rest, None  # `master S -- --lufs -9`: a flag, not a version
    try:
        return a.fn(a) or 0
    except ERRORS as e:
        print(f"error: {e}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
