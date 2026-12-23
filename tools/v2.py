#!/usr/bin/env python3
"""tools/v2.py: the v2 step workflow on the command line (docs/V2.md; engine/v2/).

A v2 session is sessions/NNN-name/ with v2.json, project/<layer>.json, ledger.json and scorecard.json
(engine/v2/session.py). Sessions are named NNN-name and looked up under sessions/ (or given as a path).

Session
  init NNN-name --genre G [--lead-mode instrument|vocal_ready] [--creative-model M] [--title T]
       [--prompt TEXT | --prompt-file FILE]
        create the session: project/brief.json (genre, lead mode), an empty ledger and scorecard, and
        original_prompt.md (the owner's prompt, given whole to every pack; V2 2.4). The genre needs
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
  step-end S [--allow L<n> ...] [--tokens-in N] [--tokens-out N] [--cost USD] [--note TEXT] [--abort] [--defer UNIT]
            [--no-checks] [--no-audio]
        close the step: scope.layer_ownership (non-owned changes reverted, the step fails), the layers validate,
        the locks hold (--allow: lock ids a queued request sanctioned), ledger.block_shape (exactly one new block of
        the fixed shape under the cap). Exit 1 on failure; the step stays open to be fixed. --abort restores the
        snapshot and closes the step as aborted

Checks and views (engine/checks; docs/MANUAL.md "Checks"; V2 6, 6.1)
  check S [STEP|UNIT] [--id ID ...] [--no-audio] [--json]
        run the configured checks of a step (default: the open step) against the current layers, with the genre's
        engine/genres/<genre>/checks.json; one line per check: pass/fail/warn/skip/off, the value against the
        threshold. Exit 1 when an error-level check fails (what step-end would refuse)
  check --list [STEP] [--genre G]  the registry: ids, steps, severities, thresholds and sources
  view S [STEP] [--view NAME ...] [--no-png] [--json]
        write the step's views (steps.json `views`, overridable per genre) to <session>/renders/views/<step>/:
        a compact JSON of numbers beside each PNG; prints the JSON paths and the numbers

Ledger (ledger.json)
  ledger add S --decision TEXT ... --lock TEXT[@layer:/json/pointer] ... --open TEXT ...
               --render vNNN --readout TEXT [--model M] [--block FILE.json]
        append the open step's block (--block: a JSON file holding decisions/locked/open/render instead). A lock
        with @layer:/pointer is machine-checked: its value is captured now (e.g. --lock "tempo 132@harmony:/bpm").
        With no step open, only a ruling may be added: --ruling ID --priority N (>= 1) [--unit UNIT]
        --dry-run (add or replace): build and check the block and print its size against the cap and its longest
        fields; nothing is written. A block over the cap is refused with the overage and its longest fields
  ledger replace S [same flags]    the open step rewrites the block it added in this run; a re-run that has added
        none yet adds its block as a replacement of the unit's latest block (`replaces`). Fields not given are carried; "" empties one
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

The step agent's loop (engine/v2/loop.py)
  try S [--section NAME ...] [--id CHECK ...] [--all] [--note TEXT] [--no-render] [--no-audio]
        one iteration of the open step in one call: render (--section passed to render; whole when it has none) and
        the terse listen in one slot, then the open step's checks (unchanged ones are check-cache hits) and any
        --id (in the holistic step, or with --all, also those of every earlier unit that has passed: its worklist);
        prints ONE readout: the render id, the listen lines, the checks that are not pass, and what moved
        since the run's previous try. The agent's layers, the note and the readout are kept in
        .v2/tries/<unit>/<n>/. Exit 1 when an error-level check fails
  tries S [--unit U] [--json]      the tries kept; --unit U --project N [-o DIR]: the whole project at try N, to render

Engine passthrough (each waits for a slot first: tools/remix/waitfree.sh, AGENTS.md rule 7; --no-wait skips it)
  render S [--solo T] [--no-cache] [--listen [--detail]]
                                   studio.py render on the merged layers, BEAT_DIR = the session; unchanged tracks
                                   come from the stem cache (identical output). --listen: then the overview listen
                                   in the same slot, terse (sections as one LUFS line); --detail: the full table
  listen S [-- listen flags]       studio.py listen in the session
  master S [vNNN] [-- master flags]  studio.py master; flags default from project/master.json "release"

The queue, the caps and the resolver (V2 7; engine/v2/queue.py, resolver.py, packs.py)
  next S [--json]                  what the orchestrator runs now: finish_step, resolve, review, run_step, done or
                                   hard_cap, with the commands (the queue is synced from the steps run first)
  next S --brief [--out FILE] [--json]   the same, as the filled prompt template (prompts/v2/step.md, reviewer.md,
                                   holistic.md, resolver.md, retro.md, retro-check.md) with its pack pasted in: a
                                   header (action, model, template, begin/end commands), a line, then the brief
  advance S [--allow L<n> ...] [--tokens-in/--tokens-out/--cost/--note] [--defer UNIT] [--begin] [--out FILE]
                                   step-end for the open step (if any), then `next --brief`; a failing step-end stops
                                   there (the step stays open). --begin: also step-begin the next step
  request S --from UNIT --to UNIT --spec TEXT --reason TEXT [--lock L<n> ...] [--rule ID ...] [--no-requeue-self]
        a step agent asks for an earlier unit to re-run (V2 7.1). Queued, or held for the resolver when it closes a
        cycle, repeats an edge (per-edge cap 2) or passes the reopen budget (4); refused (an open item) for a unit
        without enqueue rights (holistic; units a ruling involved) or past the hard cap
  owner-request S --units U1,U2 --spec TEXT --reason TEXT   the owner asks units to run again, in that order;
                                   the holistic pass runs again after them if it has passed (no reopen-graph edge)
  queue S [--json]                 requests, items, reviews, open items, rulings, invalidation, barred units
  unit-checks S UNIT [--json]      the unit's mechanical checks against the current layers (smart invalidation's test)
  step-pack S UNIT [--no-inline] [--json]    the step agent's input pack (prompts/v2/step.md): its docs pasted whole
                                   (--no-inline: named only), its own layers as they are now, the latest render's
                                   readout, the ledger's current blocks (`ledger show` has the history) and the locks
  review-pack S UNIT [--no-inline] [--json]  the reviewer's input pack (prompts/v2/reviewer.md, Sonnet): [judge] goals
                                   and the output, never the producer's reasoning
  review S UNIT --verdict pass|fail [--item TEXT ...] [--open TEXT ...] [--model M] [--note] [--tokens-in/--tokens-out/--cost] [--out FILE]
        record a verdict (scorecard `review`): a fail in round 1 queues a review fix, in round 2 its items become
        open items and the track moves on. --open files an open item for later steps with either verdict (every
        later pack and the holistic worklist carry it, and a holistic change record may name it). --out: then write the next
        brief to FILE (as `next --brief --out`)
  resolve pack S [--inline] [--json]      the resolver's input pack (prompts/v2/resolver.md): only the involved units
  resolve apply S --ruling FILE.json [--model opus|fable]   apply the resolver's ruling (ledger, queue, log)
  holistic-pack S [--no-inline] [--json]  the holistic pass's pack (prompts/v2/holistic.md)
  retro-pack S [--json]            the post-delivery retro's pack (prompts/v2/retro.md, V2 7.5)
  retro-end S --report F [--model --tokens-in --tokens-out --cost]   record the retro report (proposals, causes)
  retro-check-pack S [--json]      the creativity check's pack (prompts/v2/retro-check.md)
  retro-check S --keep P1 --drop 'P2: why' [...]   record the creativity check's verdicts
  retro-apply S                    write the kept rules into docs/steps, docs/genres and the log docs/v2/retros.md
  retro-gaps S [--add TEXT]        the pass's engine gaps (fixed in the retro, before delivery); --add one you found
  retro-gap S G1 --fixed <commit> --test <test> | --deferred "<the owner's consent>"   close one engine gap
  rulings [--json]                 the rulings log across tracks; rule pairs that conflict in several tracks

Remix, remaster, new version (V2 7.4; engine/v2/remix.py; prompts/v2/remix.md)
  reopen S UNIT --reason TEXT [--new-version] [--render vNNN] [--brief FILE] [--by WHO]
        reopen a FINISHED track (next says done) as a new pass: master = a remaster, mix or holistic = a remix (the
        composition frozen), an earlier unit only with --new-version (the owner asked for a compositional change).
        Releases the locks the pass's units took (one ledger block), archives the queue, and `next` then runs the
        unit and every unit after it, each checked and reviewed again. --render: the version it starts from
        (the published one); --brief: the filled prompts/v2/remix.md, named in every pack of the pass
  passes S [--json]                the track's passes (the first make is pass 1)

Porting a v1 track (V2 7.6; engine/v2/port.py)
  port V1 NAME|NNN-name --mode essence|composition --genre G [--reason TEXT] [--rerun U,U] [--lead-mode M]
       [--creative-model M] [--root]
        a NEW v2 track from a v1 project.json or session folder (restore it first: tools/upload_track.py --fetch
        NNN); a bare NAME takes the next free track number. The source folder and its bucket objects are only read,
        never changed. essence: Brief starts, nothing locked, port/essence.md holds the song's essence as reference
        (theme, feeling, key, tempo, form outline, hook motif, chord loop, where to listen); composition: the v1
        composition is split into layers and its units pass and lock by the port, `next` starts at the first sound
        unit (--rerun: those units keep the v1 layers but run again on them). Both: no v1 instrument, performance,
        detail, mix or master is carried over (palette keeps track names and roles). A later step changes a ported
        unit through `request ... --lock` naming the port lock, as for any lock. Composition: the v1 lead lines are
        declared given (brief.given, locked): melody.given_intact guards them, the composed-line checks leave them out
  port-given S                     a composition port made before that (030): declare its kept v1 lead lines given
        now (those still as v1 wrote them; the changed ones stay composed). A reopening does it by itself

Lead modes (V2 9; engine/v2/leadmode.py)
  lead-check S [--render] [--no-wait]   the lead mode against the layers; in vocal_ready also
                                   performance.vocal_ready, fills between phrases and (--render) parts.vocal_window
  export-guide S [--no-ref] [--stems] [--no-wait]   vocal_ready: exports/guide_melody.mid and the reference stem
                                   exports/guide_melody_ref.wav (--stems: exports/stems/<track>.wav too)

step-begin marks the queue item it serves as running; step-end adds the locks that item may break, and ruling locks
on layers the unit does not own, to --allow by itself.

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

from v2 import checkrun as CR  # noqa: E402
from v2 import layers as LY  # noqa: E402
from v2 import leadmode as LM  # noqa: E402
from v2 import ledger as LG  # noqa: E402
from v2 import packs as PK  # noqa: E402
from v2 import port as PT  # noqa: E402
from v2 import provisional as PV  # noqa: E402
from v2 import queue as QU  # noqa: E402
from v2 import remix as RM  # noqa: E402
from v2 import resolver as RS  # noqa: E402
from v2 import retro as RT  # noqa: E402
from v2 import scorecard as SC  # noqa: E402
from v2 import session as SS  # noqa: E402
from v2 import workflow as W  # noqa: E402

ERRORS = (SS.SessionError, LY.LayerError, LY.SplitError, LG.LedgerError, SC.ScorecardError, W.WorkflowError,
          KeyError, QU.QueueError, RS.ResolverError, RM.RemixError, RT.RetroError, PT.PortError, ValueError)


def _sess(a):
    return SS.resolve(a.session, root=getattr(a, "root", None))


def cmd_init(a):
    prompt = a.prompt
    if a.prompt_file:
        with open(a.prompt_file) as f:
            prompt = f.read()
    d = SS.init(a.name, a.genre, lead_mode=a.lead_mode, creative_model=a.creative_model, root=a.root, title=a.title)
    if prompt:
        with open(os.path.join(d, PK.PROMPT_FILE), "w") as f:
            f.write(prompt.strip() + "\n")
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
    sdir = _sess(a)
    r = SS.step_begin(sdir, a.unit, model=a.model, requested_by=a.requested_by, reason=a.reason, lock=a.lock,
                      out_of_order=a.out_of_order)
    it = QU.mark_running(sdir, r["unit"])
    if it:
        print(f"serves queue item {it['id']} ({it['kind']}): {it.get('spec') or ''}")
    print(f"step {r['unit']} open (run {r['run']} of at most {r['cap']}, review round {r['round']} of "
          f"{LY.LIB.lib()['review_rounds']}, attempt {r['attempt']} of this unit in this pass"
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
    sdir = _sess(a)
    allow = list(a.allow or ())
    cur = SS.load_state(sdir).get("current")
    if cur and not a.abort:
        wf = SS.workflow_of(SS.load_state(sdir))
        auto = [x for x in QU.running_allow(sdir, cur["unit"]) + RS.ruling_allow(sdir, cur["unit"], wf)
                if x not in allow]
        if auto:
            print(f"allowed by the queue item or a ruling: {', '.join(auto)}")
        allow += auto
    r = SS.step_end(sdir, allow=allow, tokens_in=a.tokens_in, tokens_out=a.tokens_out,
                    cost_usd=a.cost, note=a.note, abort=a.abort, checks=not a.no_checks, audio=not a.no_audio,
                    defer=a.defer, arrangement=getattr(a, "arrangement", None))
    if r.get("aborted"):
        print(f"step {r['unit']} aborted; restored {r['reverted'] or 'nothing'}")
        return 1
    for n in r.get("notes") or []:
        print(n)
    for w in r["warnings"]:
        print(f"warning: {w}")
    for f in r["failures"]:
        print(f"FAIL {f}")
    if r.get("handed_off"):
        print(f"step {r['unit']}: handed off to {r['handed_off']}, closed without passing (it runs again after)")
        return 0
    if r.get("capped"):
        print(f"step {r['unit']}: capped, closed without passing (no run left under the hard cap; the failures are "
              "an open item)")
        return 0
    if r.get("deferred"):
        print(f"step {r['unit']}: deferred to {r['deferred']}, closed without passing (an open item there; it runs "
              "the same checks)")
        return 0
    if not r["ok"] and r.get("defer_to"):
        print(f"step {r['unit']}: failed, still open: every failure is a check {r['defer_to']} (not run yet) also "
              f"runs. If the fix is {r['defer_to']}'s, close with step-end --defer {r['defer_to']} (an open item "
              "there); else fix and step-end again, or --abort")
        return 1
    print(f"step {r['unit']}: {'passed, closed' if r['ok'] else 'failed, still open (fix and step-end again, or --abort)'}")
    return 0 if r["ok"] else 1


def _step_arg(a, sdir):
    if a.step:
        return a.step
    cur = SS.load_state(sdir).get("current")
    if not cur:
        raise SS.SessionError("no step is open: name the step (tools/v2.py check S STEP)")
    return cur["unit"]


def cmd_check(a):
    import checks as CK
    from checks import config as CF
    if a.list:
        rows = []
        st1 = a.step or a.session  # with --list the one positional is the step
        steps = [st1] if st1 else None
        for cid in CK.ids():
            c = CF.base()["checks"].get(cid, {})
            sts = steps or (c.get("steps") or ["(genre)"])
            for st in sts:
                strand = getattr(a, "strand", None)
                if steps and cid not in CF.ids_for(steps, a.genre, strand):
                    continue
                eff = CF.effective(cid, st if st != "(genre)" else None, a.genre, strand)
                rows.append({"id": cid, "step": st, "severity": eff["severity"], "params": eff["params"],
                             "source": eff["source"], "needs": list(CK.get(cid).needs)})
        if a.json:
            print(json.dumps(rows, indent=1))
        else:
            for r in rows:
                print(f"{r['id']:<34} {r['step']:<12} {r['severity']:<5} {json.dumps(r['params'])[:70]}  "
                      f"[{r['source'] or '-'}]")
        return 0
    if a.explain:
        from checks import explain as EX
        genre, strand = a.genre, getattr(a, "strand", None)
        if a.session and not genre:
            from checks.ctx import Ctx
            c = Ctx(_sess(a), genre=SS.workflow_of(SS.load_state(_sess(a))).get("genre"))
            genre, strand = c.genre, strand or c.strand
        try:
            d = EX.explain(a.explain, genre, strand, steps=[a.step] if a.step else None)
        except KeyError:
            raise SS.SessionError(f"no check '{a.explain}' in the registry (tools/v2.py check --list)")
        print(json.dumps(d, indent=1, default=str) if a.json else EX.text(d))
        return 0
    if not a.session:
        raise SS.SessionError("name a session, or use --list")
    sdir = _sess(a)
    unit = _step_arg(a, sdir)
    wf = SS.workflow_of(SS.load_state(sdir))
    steps = next((list(u["steps"]) for u in W.units(wf) if u["id"] == unit), [unit])
    layers, note = _checked_layers(sdir, unit)
    if note and not a.json:
        print(note)
    res = CK.run_unit(sdir, unit, steps=steps, ids=a.id or None, audio=not a.no_audio, wf=wf,
                      genre=wf.get("genre"), layers=layers)
    if a.json:
        print(json.dumps(res, indent=1, default=str))
    else:
        for r in res:
            print(f"{r['result'].upper():<4}  [{r['severity']}] {r['message']}")
        sm = CK.summary(res)
        print(f"{unit}: {sm['pass']} pass, {sm['fail']} fail, {sm['warn']} warn, {sm['skip']} skip, {sm['off']} off"
              + (f", {sm['error']} tool error(s)" if sm.get("error") else ""))
        line = CK.changed_line(res)
        if line:
            print(line)
    return 1 if any(CK.blocks(r) for r in res) else 0


def _checked_layers(sdir, unit):
    """(the layers step-end would check for the open unit, the provisional arrangement's line), when that unit runs
    before Form on a provisional arrangement (the one `try --arrangement` kept, or one built from the patterns); else
    (None, None): the layer files as they are."""
    cur = SS.load_state(sdir).get("current")
    if not cur or cur.get("unit") != unit:
        return None, None
    layers = LY.read_layers(SS.paths(sdir)["project"])
    try:
        pv = PV.resolve(sdir, cur, layers)
    except PV.ProvisionalError as e:
        return None, f"provisional: {e}"
    return (PV.apply(layers, pv["form"]), PV.line(pv)) if pv else (None, None)


def cmd_view(a):
    from checks import views as VW
    sdir = _sess(a)
    step = _step_arg(a, sdir)
    layers, note = _checked_layers(sdir, step)
    if note and not a.json:
        print(note)
    res = VW.run(sdir, step, names=a.view or None, png=not a.no_png, layers=layers)
    if a.json:
        print(json.dumps({k: v["data"] for k, v in res.items()}, indent=1, default=str))
    else:
        for n, v in res.items():
            print(f"{n}: {v['json'] or '-'}" + (f"  (+ {os.path.basename(v['png'])})" if v["png"] else ""))
            print("  " + json.dumps(v["data"], default=str)[:400])
    return 0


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
    # add | replace
    st = SS.load_state(sdir)
    cur = st.get("current")
    prev = own = None
    if a.action == "replace":   # the open step rewrites the block it added in this run (locks re-captured)
        if not cur:
            raise SS.SessionError("no step is open: only the open step replaces its own block")
        with open(os.path.join(P["snap"], "ledger.json")) as f:
            n_old = len(json.load(f)["blocks"])
        if len(L["blocks"]) > n_old and L["blocks"][-1].get("unit") == cur["unit"]:
            own = L["blocks"][-1]
        else:
            # a re-run with no block yet replaces the unit's latest block (031 retro G23: Mix's round 2 added a
            # duplicate, #18 of #17): the ledger is append-only, so its new block supersedes that one
            prev = LG.latest_block(L, cur["unit"])
            if prev is None:
                raise SS.SessionError(f"'{cur['unit']}' has no block to replace: tools/v2.py ledger add")
    if a.block:
        with open(a.block) as f:
            src = json.load(f)
        if not isinstance(src, dict):
            raise LG.LedgerError(f"{a.block}: a block file is an object with decisions, locked, open, render")
        src["locked"] = LG.lock_specs(src.get("locked"))
        given = {k: k in src for k in LG.SHAPE}
        given["version"] = "version" in (src.get("render") or {})
    else:
        # an empty value ("") gives a field and leaves it empty: how `replace` clears one
        src = {"decisions": [x for x in a.decision or [] if x], "locked": [LG.parse_lock(x) for x in a.lock or [] if x],
               "open": [x for x in a.open or [] if x],
               "render": {"version": None if a.render in (None, "none", "-") else a.render, "readout": a.readout or ""}}
        given = {"decisions": bool(a.decision), "locked": bool(a.lock), "open": bool(a.open),
                 "render": bool(a.render or a.readout), "version": bool(a.render)}
    if own or prev:   # a field not given is kept (037: a replace with --open alone dropped the decisions and locks)
        src = LG.carry_over(own or prev, src, given=given)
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
    if own:
        L["blocks"].pop()
        b["n"] = own["n"]
        LG.keep_lock_ids(b, own)
        if "replaces" in own:
            b["replaces"] = own["replaces"]
    elif prev is not None:
        LG.mark_replaces(b, prev)
    if own or prev:   # information, not a refusal
        gone = LG.dropped_lines(own or prev, b)
        if gone:
            print(f"not in the new block, {len(gone)} line(s) of #{(own or prev)['n']}:")
            for k, x in gone:
                print(f"  {'decision' if k == 'decisions' else k}: {x}")
    if getattr(a, "dry_run", False):
        return _ledger_dry_run(b, unit, a.action)
    LG.append(L, b)
    LG.save(P["ledger"], L)
    if not cur:
        S = SC.load(P["scorecard"])
        SC.add(S, kind="ruling", id=a.ruling, unit=unit, model=model, role="resolver",
               note="; ".join(b["decisions"])[:300] or None, items=[lk["id"] for lk in b["locked"]] or None)
        SC.save(P["scorecard"], S)
    what = (f"added, replacing #{prev['n']}," if prev is not None else
            "replaced" if a.action == "replace" else "added")
    print(f"ledger block #{b['n']} {what} for {unit} (~{LG.tokens(b)} of {LG.CAP} tokens; locks "
          f"{', '.join(lk['id'] for lk in b['locked']) or 'none'})")
    return 0


def _ledger_dry_run(b, unit, action):
    """ledger add|replace --dry-run: the block is built and checked (shape, cap, lock paths) and nothing is written."""
    n, errs = LG.tokens(b), LG.check_block(b)
    print(f"dry run, nothing written: the {action} block for {unit} is ~{n} of {LG.CAP} tokens"
          + (": fits" if not errs else f": {len(errs)} problem(s)"))
    for e in errs:
        print(f"  {e}")
    if not errs:
        top = LG.field_tokens(b)[:3]
        if top:
            print("  longest fields: " + ", ".join(f"{w} ~{t}" for w, t, _ in top))
    return 1 if errs else 0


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


def _stale_render(sdir, layers):
    """A warning when the session has something to render and no full render matches the current layers (with the
    provisional arrangement of the open step before Form), or None. Retro 032 G2: a palette re-run edited after its
    try, and step-end failed clarity.role_empty, ring.tone and phone.top_end with 'no render of the current layers'."""
    import glob
    from checks import ctx as CX
    st = SS.load_state(sdir)
    cur, wf = st.get("current"), SS.workflow_of(st)
    if cur:
        try:
            pv = PV.resolve(sdir, cur, layers)
        except PV.ProvisionalError:
            pv = None
        if pv:
            layers = PV.apply(layers, pv["form"])
    c = CX.Ctx(sdir, unit=(cur or {}).get("unit"), layers=layers, genre=wf.get("genre"), wf=wf)
    P = c.P
    if not P or not any(s.get("play") for s in P.get("arrangement") or []):
        return None                     # nothing plays yet: nothing to render
    if c.render is not None:
        return None
    vs = sorted(glob.glob(os.path.join(sdir, "renders", "v[0-9][0-9][0-9].project.json")))
    newest = os.path.basename(vs[-1]).split(".")[0] if vs else None
    return ("no render of the current layers" + (f" (the newest, {newest}, is of earlier layers)" if newest else "")
            + ": step-end's audio checks will fail 'no render of the current layers'; run "
            f"`python3 tools/v2.py try {os.path.basename(sdir)}` before you finish")


def cmd_validate(a):
    sdir = _sess(a)
    tempo, bass = _ctx(sdir)
    layers = LY.read_layers(SS.paths(sdir)["project"])
    errs, warns = LY.validate(layers, tempo_layer=tempo, bass=bass, complete=a.complete)
    if not errs:
        try:
            w = _stale_render(sdir, layers)
        except Exception as e:     # a warning only: never let it break validate
            w = f"could not tell whether a render matches the current layers ({type(e).__name__}: {e})"
        if w:
            warns.append(w)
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


def _out(a, obj, md):
    print(json.dumps(obj, indent=1, ensure_ascii=False, default=str) if getattr(a, "json", False) else md)


def cmd_next(a):
    if getattr(a, "brief", False):
        return cmd_next_brief(a)
    r = QU.next_action(_sess(a))
    if a.json:
        print(json.dumps(r, indent=1, ensure_ascii=False))
        return 0
    print(f"{r['action']}: {r['say']}")
    for k in ("model", "command", "begin", "end", "then"):
        if r.get(k):
            print(f"  {k}: {r[k]}")
    for o in r.get("open_items") or []:
        print(f"  open item ({o['unit']}, {o['source']}): {o['text']}")
    return 0


def cmd_owner_request(a):
    r = QU.owner_request(_sess(a), [u.strip() for u in a.units.split(",") if u.strip()], a.spec, a.reason)
    print(f"owner request {r['id']}: {' -> '.join(r['units'])} queued ({', '.join(r['items'])})")
    return 0


def cmd_request(a):
    r = QU.request(_sess(a), a.from_, a.to, a.spec, a.reason, lock=a.lock, rules=a.rule or (),
                   requeue_self=not a.no_requeue_self)
    if a.json:
        print(json.dumps(r, indent=1, ensure_ascii=False))
    else:
        print(f"request {r['request']['id']} {r['request']['from']} -> {r['request']['to']}: {r['status']}"
              + (f" ({r['message']})" if r.get("message") else ""))
        if r.get("resolver"):
            print(f"resolver {r['resolver']['id']}: {r['resolver']['trigger']} ({r['resolver']['detail']})"
                  + (", decided by the genre tie-breaker" if r.get("tie_break") else ""))
    return 1 if r["status"] == "open_item" else 0


def cmd_withdraw(a):
    r = QU.withdraw(_sess(a), a.from_, a.request, a.why)
    print(f"request {r['id']} {r['from']} -> {r['to']}: withdrawn")
    return 0


def cmd_queue(a):
    sdir = _sess(a)
    QU.sync(sdir)
    if a.json:
        print(json.dumps(QU.load(sdir), indent=1, ensure_ascii=False))
    else:
        print(QU.show(sdir))
    return 0


def cmd_unit_checks(a):
    r = CR.unit_checks(_sess(a), a.unit)
    if a.json:
        print(json.dumps(r, indent=1, ensure_ascii=False, default=str))
    else:
        print(f"{r['unit']}: registry {r['registry']}")
        for x in r["results"]:
            print(f"  {x['result']:5} {x['id']}: {x.get('message', '')}")
    return 1 if r["failed"] else 0


def _inline(a):
    """Packs paste their docs by default (the agent read every one whole anyway); --no-inline only names them."""
    return not getattr(a, "no_inline", False)


def cmd_step_pack(a):
    p = PK.step_pack(_sess(a), a.unit, inline=_inline(a))
    _out(a, p, PK.step_md(p, inline=_inline(a)))


def cmd_review_pack(a):
    p = PK.review_pack(_sess(a), a.unit, inline=_inline(a))
    _out(a, p, PK.review_md(p, inline=_inline(a)))


def cmd_holistic_pack(a):
    p = PK.holistic_pack(_sess(a), inline=_inline(a))
    _out(a, p, PK.holistic_md(p, inline=_inline(a)))


def cmd_retro_pack(a):
    p = RT.retro_pack(_sess(a))
    _out(a, p, RT.retro_md(p))


def cmd_retro_end(a):
    with open(a.report) as f:
        rep = json.load(f)
    rec = RT.end(_sess(a), rep, model=a.model, tokens_in=a.tokens_in, tokens_out=a.tokens_out, cost_usd=a.cost)
    print(f"retro: {len(rec['incidents'])} incident(s), {len(rec['proposals'])} proposal(s), "
          f"{len(rec['engine_gaps'])} engine gap(s) -> {rec['status']}")
    return 0


def cmd_retro_check_pack(a):
    p = RT.check_pack(_sess(a))
    _out(a, p, RT.check_md(p))


def cmd_retro_check(a):
    rec = RT.verdict(_sess(a), keep=a.keep or (), drop=a.drop or (), model=a.model, tokens_in=a.tokens_in,
                     tokens_out=a.tokens_out, cost_usd=a.cost)
    kept = [k for k, v in rec["verdicts"].items() if v["keep"]]
    print(f"retro check: kept {', '.join(kept) or 'none'} of {len(rec['verdicts'])}")
    return 0


def cmd_retro_gaps(a):
    if a.add:
        g = RT.add_gap(_sess(a), a.add)
        print(f"added {g['id']}: {g['text']}")
    st = SS.load_state(_sess(a))
    rec = RT.state(_sess(a), st)
    for g in rec.get("engine_gaps", []):
        g = g if isinstance(g, dict) else {"id": "-", "text": g, "status": "logged (before the fix stage)"}
        extra = (f" {g.get('commit')} ({g.get('test')})" if g["status"] == "fixed" else
                 f" ({g.get('owner_consent')})" if g["status"] == "deferred" else "")
        print(f"  {g['id']} [{g['status']}{extra}] {g['text']}")
    print(f"retro status: {rec.get('status')}")
    return 0


def cmd_retro_gap(a):
    g = RT.close_gap(_sess(a), a.gap, fixed=a.fixed, test=a.test, deferred=a.deferred)
    print(f"{g['id']} {g['status']}; open gaps left: "
          f"{len(RT._open_gaps(RT.state(_sess(a), SS.load_state(_sess(a)))))}")
    return 0


def cmd_retro_apply(a):
    applied = RT.apply(_sess(a))
    for pid, x in applied.items():
        print(f"  {pid}: {x['rule']} in {x['doc']}" + (f" (goal in {x['goal_doc']})" if x.get("goal_doc") else ""))
    print(f"retro applied: {len(applied)} rule(s); log {RT.LOG}. Next: python3 tools/docs_lint.py "
          "(--update-lock after checking any new [judge] goal), then commit the docs by path")
    return 0


def cmd_review(a):
    r = QU.record_review(_sess(a), a.unit, a.verdict, items=a.item or (), opens=a.open or (), model=a.model, note=a.note,
                         tokens_in=a.tokens_in, tokens_out=a.tokens_out, cost_usd=a.cost)
    print(f"review {r['unit']} round {r['round']}: {r['verdict']} -> {r['action']}")
    for o in r["open_items"]:
        print(f"  open item: {o['text']}")
    if r.get("dropped"):
        print(f"  dropped {r['dropped']} open review item(s) of earlier rounds: this pass answers them")
    for t in r.get("closed") or []:
        print(f"  closed by the holistic pass: {t}")
    if a.out:   # the next brief in the same call, as advance --out does (031 retro G12)
        sdir = _sess(a)
        nx = QU.next_action(sdir)
        if not _print_brief(a, sdir, nx):
            print(f"{nx['action']}: {nx['say']} (no agent brief for this action)")
    return 0


def cmd_resolve(a):
    if a.action == "log":
        if a.json:
            print(json.dumps(RS.log_summary(), indent=1, ensure_ascii=False))
        else:
            for r in RS.read_log():
                print(f"{r.get('session')} {r['id']} ({r['trigger']}, {r.get('by')}): {'; '.join(r['decisions'])}")
        return 0
    sdir = _sess(a)
    if a.action == "pack":
        p = PK.resolver_pack(sdir, inline=a.inline)
        _out(a, p, PK.resolver_md(p, inline=a.inline))
        return 0
    if not a.ruling:
        raise QU.QueueError("resolve apply needs --ruling FILE.json")
    with open(a.ruling) as f:
        R = json.load(f)
    rec = RS.apply(sdir, R, model=a.model)
    print(f"ruling {rec['id']} applied (priority {rec['priority']}, ledger block #{rec['ledger_block']}): "
          f"locks {', '.join(rec['locks']) or 'none'}; queued {', '.join(rec['items']) or 'nothing'}; "
          f"barred {', '.join(rec['barred'])}")
    for o in rec["open"]:
        print(f"  open item: {o}")
    return 0


def cmd_rulings(a):
    s = RS.log_summary()
    if a.json:
        print(json.dumps(s, indent=1, ensure_ascii=False))
        return 0
    print(f"{s['rulings']} rulings; per genre: {s['per_genre']}")
    for x in s["docs_fix"]:
        print(f"  docs fix: {' vs '.join(x['rules'])} conflicted in {len(x['tracks'])} tracks ({', '.join(x['tracks'])})")
    return 0


def cmd_port(a):
    rerun = [u.strip() for u in (a.rerun or "").split(",") if u.strip()]
    r = PT.port(a.source, a.dest, a.mode, a.genre, reason=a.reason, root=a.root, lead_mode=a.lead_mode,
                creative_model=a.creative_model, rerun=rerun)
    print(f"ported ({r['mode']}) into the new track {r['session']} (the source is untouched)")
    if r["ported"]:
        print(f"  passed and locked by the port: {', '.join(r['ported'])} (locks {', '.join(r['locks'])})")
    for u, failed in (r.get("fill") or {}).items():
        print(f"  kept and locked, failing its checks, runs first to fill in: {u} ({', '.join(failed)})")
    if r["rerun"]:
        print(f"  kept as the starting point, run again: {', '.join(r['rerun'])}")
    for d in r["dropped"]:
        print(f"  dropped: {d}")
    for n in r["notes"]:
        print(f"  notice: {n}")
    print(f"  reference: {r['reference']}")
    print(SS.status(r["session"]))
    return 0


def cmd_port_given(a):
    sdir = _sess(a)
    st = SS.load_state(sdir)
    if st.get("current"):
        raise PT.PortError(f"step '{st['current']['unit']}' is open: finish it first")
    from v2.atomic import kept_on_error
    P = SS.paths(sdir)
    with kept_on_error([os.path.join(P["project"], "brief.json"), P["ledger"], P["state"]]):   # all or nothing
        g = PT.declare_given(sdir, st)
        SS.save_state(sdir, st)
    print(f"given (brief.given, locked in ledger block #{g.get('ledger_block', '-')}): "
          f"{', '.join(g['lines']) or 'no line is still as v1 wrote it'}")
    if g["changed"]:
        print(f"  changed since the port, measured as composed: {', '.join(g['changed'])}")
    return 0


def cmd_reopen(a):
    sdir = _sess(a)
    brief = a.brief
    if brief:
        if not os.path.isfile(brief):
            raise RM.RemixError(f"no brief file '{brief}'")
        brief = os.path.relpath(os.path.abspath(brief), REPO)
    r = RM.reopen(sdir, a.unit, a.reason, new_version=a.new_version, render=a.render, brief=brief, by=a.by,
                  engine=a.engine)
    if r.get("engine"):
        print(f"brief.engine {r['engine']['from']} -> {r['engine']['to']}: the pass renders on the new engine")
    print(f"pass {r['n']} ({r['kind']}) opened at {r['unit']}: runs {', '.join(r['units'])} (cap {r['cap']} steps); "
          f"released {', '.join(r['released']) or 'no locks'} (ledger block #{r['ledger_block']})")
    print(r["frozen"])
    for u, failed in (r.get("fill") or {}).items():
        print(f"  kept by the port, failing its checks, runs first to fill in: {u} ({', '.join(failed)})")
    print(f"next: python3 tools/v2.py next {os.path.basename(sdir)}")
    return 0


def cmd_times(a):
    from v2 import times as TM
    rep = TM.report(_sess(a), pas=a.pass_)
    print(json.dumps(rep, indent=1) if a.json else TM.fmt(rep))
    return 0


def cmd_passes(a):
    ps = RM.passes(_sess(a))
    if a.json:
        print(json.dumps(ps, indent=1, ensure_ascii=False))
        return 0
    print("pass 1: the first make")
    for p in ps:
        print(f"pass {p['n']}: {p['kind']} from {p['unit']} ({p['at']}, by {p['by']}; from {p.get('render') or '-'}): "
              f"{p['reason']}")
    return 0


def cmd_lead_check(a):
    sdir = _sess(a)
    wf = SS.workflow_of(SS.load_state(sdir))
    layers = LY.read_layers(SS.paths(sdir)["project"])
    errs, warns = LM.check(layers)
    print(f"lead mode: {LM.mode_of(layers)}")
    for w in warns:
        print(f"warning: {w}")
    for e in errs:
        print(f"ERROR {e}")
    bad = len(errs)
    if LM.mode_of(layers) == "vocal_ready":
        r = LM.vocal_ready_check(sdir, wf)
        print(f"{r['id']}: {r['result']}" + "".join(f"\n  {x}" for x in r.get("items", [])))
        bad += r["result"] == "fail"
        f = LM.fills_between_phrases(layers, wf)
        print(f"parts.fills_between_phrases: {f['result']} ({f['phrases']} phrases; under phrases: "
              f"{f['under_phrases'] or 'none'}; gaps without a fill: {len(f['gaps_without_fill'])})")
        bad += f["result"] == "fail"
        if a.render:
            _wait("render", a)
            v = LM.vocal_window(sdir, wf)
            print(f"parts.vocal_window: {v['result']} (occupancy {v.get('value')}, max {v.get('threshold')})")
    return 1 if bad else 0


def cmd_export_guide(a):
    sdir = _sess(a)
    wf = SS.workflow_of(SS.load_state(sdir))
    if not a.no_ref or a.stems:
        _wait("render", a)
    r = LM.export_guide(sdir, wf, ref_stem=not a.no_ref)
    print(f"wrote {r['midi']} ({r['notes']} guide notes, {r['seconds']} s, tracks {', '.join(r['guide_tracks'])})")
    if r.get("ref_stem"):
        print(f"wrote {r['ref_stem']}")
    if a.stems:
        st = LM.export_stems(sdir, wf)
        print(f"wrote {len(st)} stems to {os.path.join(sdir, 'exports', 'stems')}")
    return 0


def _wait(kind, a):
    if getattr(a, "no_wait", False):
        return
    from v2 import times as TM
    with TM.timed(TM.session_of(_sess(a)) if getattr(a, "session", None) else None, "wait", slot=kind):
        subprocess.run(["bash", os.path.join(TOOLS, "remix", "waitfree.sh"), kind], check=True)


def _studio(sdir, args):
    env = dict(os.environ, BEAT_DIR=sdir)
    return subprocess.run([sys.executable, os.path.join(ENGINE, "studio.py")] + args, env=env, cwd=sdir).returncode


def cmd_render(a):
    sdir = _sess(a)
    _wait("render", a)
    args = (["render", getattr(a, "project_file", None) or os.path.join(sdir, "project")]
            + (["--solo", a.solo] if a.solo else [])
            + (["--no-cache"] if a.no_cache else []) + [x for sec in (a.section or []) for x in ("--section", sec)])
    if a.section:  # a section render: listen reads the section files it wrote, never the latest full render
        env = dict(os.environ, BEAT_DIR=sdir)
        r = subprocess.run([sys.executable, os.path.join(ENGINE, "studio.py")] + args, env=env, cwd=sdir,
                           stdout=subprocess.PIPE, text=True)
        sys.stdout.write(r.stdout)
        sys.stdout.flush()
        if r.returncode or not a.listen:
            return r.returncode
        wavs = [os.path.join(sdir, "renders", ln.split()[1]) for ln in r.stdout.splitlines()
                if ln.startswith("rendered v") and ".sec-" in ln]
        rc = 0
        for w in wavs:  # the same slot: no second wait
            rc = _studio(sdir, ["listen", "--wav", w] + ([] if a.detail else ["--terse"])) or rc
        _print_changed_checks(sdir)
        return rc
    rc = _studio(sdir, args)
    if rc or not a.listen:
        return rc
    rc = _studio(sdir, ["listen"] + ([] if a.detail else ["--terse"]))  # the same slot: no second wait
    _print_changed_checks(sdir)
    return rc


def _print_changed_checks(sdir):
    """The open step's checks whose code or settings changed since its step-begin (030 retro G11)."""
    try:
        from checks import version as VE
        line = VE.changed_line(VE.changed(sdir))
    except Exception:
        line = None
    if line:
        print(line)


def _listen_genre_args(sdir, rest):
    """listen --phone without --genre: the session genre's engine genre, as phone.top_end uses it (031 retro G18:
    --phone fell back to hiphop's target while the check measured against the session's)."""
    if "--phone" not in rest or any(x == "--genre" or x.startswith("--genre=")
                                                                    for x in rest):
        return []
    try:
        from checks import config as CF
        st = SS.load_state(sdir)
        g = CF.engine_genre(SS.workflow_of(st).get("genre"), LY.read_layers(SS.paths(sdir)["project"]))
    except Exception:
        g = None
    return ["--genre", g] if g else []


def cmd_listen(a):
    sdir = _sess(a)
    _wait("render", a)
    return _studio(sdir, ["listen"] + a.rest + _listen_genre_args(sdir, a.rest))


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
        elif v is None:   # written as null: the genre's own setting or row (as music.release_choice reads it): no flag
            continue
        else:
            flags += [opt, str(v)]
    _wait("master", a)
    return _studio(sdir, ["master"] + ([a.version] if a.version else []) + flags + a.rest)

# ---------------------------------------------------------------- the step loop and the orchestrator's briefs
# (engine/v2/loop.py; docs/v2/speed-plan.md "Fewer agent calls at the same quality")

def _capture(fn):
    """Run fn() with file descriptors 1 and 2 sent to a temporary file (the subprocesses it starts inherit them);
    return (its return code, everything written)."""
    import tempfile
    sys.stdout.flush()
    sys.stderr.flush()
    with tempfile.TemporaryFile(mode="w+") as tmp:
        o1, o2 = os.dup(1), os.dup(2)
        os.dup2(tmp.fileno(), 1)
        os.dup2(tmp.fileno(), 2)
        py = sys.stdout, sys.stderr   # Python's own writers too, wherever they point (a test's capture)
        w = open(tmp.fileno(), "w", closefd=False, buffering=1)
        sys.stdout = sys.stderr = w
        try:
            try:
                rc = fn()
            except SystemExit as e:   # argparse refusing a flag
                rc = e.code if isinstance(e.code, int) else 2
        finally:
            w.flush()
            sys.stdout, sys.stderr = py
            sys.stdout.flush()
            sys.stderr.flush()
            os.dup2(o1, 1)
            os.dup2(o2, 2)
            os.close(o1)
            os.close(o2)
        tmp.seek(0)
        return rc, tmp.read()


def _try_render(a, sdir, project_file=None):
    """The render and terse listen of one try, in one slot: through `render --listen` itself, with --section passed
    through when given (a full render when this render command has no --section). Returns (rc, render id, output,
    the sections rendered)."""
    from v2 import loop as LP
    _wait("render", a)
    base = (["render", a.session, "--listen", "--no-wait"] + (["--root", a.root] if a.root else [])
            + (["--project-file", project_file] if project_file else []))  # a provisional arrangement (G4)
    secs = list(a.section or [])
    note = ""
    if secs:
        rc, out = _capture(lambda: main(base + [x for n in secs for x in ("--section", n)]))
        if rc == 2 and "--section" in out and "unrecognized" in out:
            note = "note: this render command has no --section: rendered the whole track\n"
            secs = []
        else:
            return rc, LP.render_id(out), out, secs
    rc, out = _capture(lambda: main(base))
    return rc, LP.render_id(out), note + out, secs


def _provisional(a, sdir, cur, wf):
    """(resolved, layers, project file) of the provisional arrangement (engine/v2/provisional.py) while the form layer
    is empty, or (None, None, None)."""
    layers = LY.read_layers(SS.paths(sdir)["project"])
    pv = PV.resolve(sdir, cur, layers, path=getattr(a, "arrangement", None), keep=True)
    if not pv:
        return None, None, None
    layers = PV.apply(layers, pv["form"])
    return pv, layers, (None if a.no_render else PV.project_file(sdir, layers, wf))


def _try_steps(st, cur, wf, every=False):
    """The steps whose checks a try runs: the open unit's, and in the holistic step (or with --all) those of every
    other unit that has passed, the holistic pass and Master aside (039 G12: the holistic agent re-ran them unit by unit to build its
    worklist). The unit's own come first: a check two of them list runs at the open unit's settings."""
    steps = list(cur["steps"])
    if every or "holistic" in steps:
        done = SS.passed_units(st)
        for u in W.units(wf):
            if u["id"] in done and u["id"] != cur["unit"] and not {"holistic", "master"} & set(u["steps"]):
                steps += [s for s in [*u["steps"], u["id"]] if s not in steps]
    return steps


def cmd_try(a):
    """One iteration of a step agent: render (or --no-render), terse listen, the open step's checks (cached when
    their inputs did not change) plus --id, one compact readout; the agent's layers are kept as try n. When the
    project is the one the latest try that rendered had (same sections), it says 'nothing changed since vNNN' and keeps
    that render instead of rendering again (--force renders anyway); marks and the release settings in master.json are
    not in a render. In the master step the checks that wait for the master report are listed as not run yet (040 G12)."""
    import time
    import checks as CK
    from v2 import loop as LP
    from v2 import times as TM
    sdir = _sess(a)
    st = SS.load_state(sdir)
    cur = st.get("current")
    if not cur:
        raise SS.SessionError("no step is open: `try` iterates the open step (step-begin first)")
    t0 = time.monotonic()
    wf = SS.workflow_of(st)
    pv, layers, pfile = _provisional(a, sdir, cur, wf)
    rid, out, secs = None, "", []
    digest, same = LP.project_digest(sdir), None
    if not a.no_render and not a.force and not pv:
        same = LP.unchanged_since(sdir, digest, a.section)
    if same:
        rid, secs = same["render"], list(same.get("sections") or [])
        print(f"try: nothing changed since {rid} (try {same['n']} of {same['unit']}): not rendered again; "
              "its listen is repeated below (--force renders anyway)")
    elif not a.no_render:
        rc, rid, out, secs = _try_render(a, sdir, *([pfile] if pfile else []))
        if rc:
            tail = "\n".join(out.rstrip().splitlines()[-15:])
            print(f"try: the render or listen failed (exit {rc}); nothing recorded. Its last lines:\n{tail}")
            return rc
    lk = {"layers": layers} if pv else {}
    steps = _try_steps(st, cur, wf, getattr(a, "all", False))
    with TM.timed(sdir, "cmd", cmd="try-checks"):
        res = CK.run_unit(sdir, cur["unit"], steps=steps, audio=not a.no_audio, wf=wf,
                          genre=wf.get("genre"), **lk)
        extra = [i for i in a.id or [] if i not in {r["id"] for r in res}]
        if extra:
            res += CK.run_unit(sdir, cur["unit"], steps=steps, ids=extra, audio=not a.no_audio, wf=wf,
                               genre=wf.get("genre"), **lk)
    if "master" in cur["steps"]:
        from checks import master_checks as MC
        res = MC.not_mastered_yet(res)
    meta = LP.record_try(sdir, cur, note=a.note, render=rid, results=res, log_text=out, sections=secs,
                         listen_lines=same["listen"] if same else LP.parse_listen(out), project=digest,
                         reused=bool(same))
    TM.log(sdir, "try", time.monotonic() - t0, n=meta["n"], render=rid)
    if pv:
        PV.keep_with_try(sdir, cur["unit"], meta["n"], pv)
        print(PV.line(pv))
    print(meta["readout"])
    if len(steps) > len(cur["steps"]):
        print(f"(checks of {cur['unit']} and of the passed steps {', '.join(steps[len(cur['steps']):])})")
    old = LP.older_master(sdir, rid) if "master" in cur["steps"] else None
    if old:
        print(old)
    line = CK.changed_line(res)
    if line:
        print(line)
    print(f"(try {meta['n']} kept: {os.path.relpath(os.path.join(LP.tries_dir(sdir, cur['unit']), str(meta['n'])))})")
    return 1 if any(CK.blocks(r) for r in res) else 0


def cmd_tries(a):
    from v2 import loop as LP
    sdir = _sess(a)
    if a.project is not None:
        if not a.unit:
            raise SS.SessionError("--project N needs --unit U")
        out = a.output or os.path.join(sdir, ".v2", "tries", a.unit, f"{a.project}-project")
        LP.try_project(sdir, a.unit, a.project, out)
        print(f"wrote {out}: the whole project at try {a.project} of {a.unit} "
              f"(render it: BEAT_DIR=<scratch> python3 engine/studio.py render {out})")
        return 0
    ms = LP.list_tries(sdir, a.unit)
    if a.json:
        print(json.dumps(ms, indent=1, ensure_ascii=False, default=str))
        return 0
    if not ms:
        print("no tries yet (tools/v2.py try <session>)")
        return 0
    for m in ms:
        res = m.get("results") or []
        f = sum(r["result"] == "fail" for r in res)
        w = sum(r["result"] == "warn" for r in res)
        print(f"{m['unit']:<12} try {m['n']:>3}  pass {m.get('pass') or 1}  {m['at']}  {m.get('render') or '-':<5} "
              f"{f} fail {w} warn" + (f"  {m['note']}" if m.get("note") else ""))
    return 0


def _print_brief(a, sdir, nx=None):
    """The filled template for what runs now, ready for a sub-agent (engine/v2/loop.py brief); False when the
    action has no agent."""
    from v2 import loop as LP
    b = LP.brief(sdir, nx)
    if b is None:
        return False
    if getattr(a, "json", False):
        print(json.dumps(b, indent=1, ensure_ascii=False))
    elif getattr(a, "out", None):
        with open(a.out, "w") as f:
            f.write(b["text"])
        print(LP.brief_header(b).rsplit("\n", 2)[0])
        print(f"brief written to {a.out} (~{len(b['text']) // 4} tokens): hand it to the sub-agent whole")
    else:
        print(LP.brief_header(b))
        print(b["text"])
    return True


def cmd_next_brief(a):
    sdir = _sess(a)
    nx = QU.next_action(sdir)
    if not _print_brief(a, sdir, nx):
        print(f"{nx['action']}: {nx['say']} (no agent brief for this action)")
        for k in ("command", "then"):
            if nx.get(k):
                print(f"  {k}: {nx[k]}")
    return 0


def cmd_advance(a):
    """step-end for the open step (if one is open), then the next brief; --begin also opens the next step."""
    import shlex
    sdir = _sess(a)
    if SS.load_state(sdir).get("current"):
        argv = ["step-end", a.session] + (["--root", a.root] if a.root else [])
        for x in a.allow or ():
            argv += ["--allow", x]
        for flag, v in (("--tokens-in", a.tokens_in), ("--tokens-out", a.tokens_out), ("--cost", a.cost),
                        ("--note", a.note)):
            if v is not None:
                argv += [flag, str(v)]
        argv += ["--no-audio"] if a.no_audio else []
        argv += ["--defer", a.defer] if a.defer else []
        rc = main(argv)
        if rc:
            print("advance: step-end did not pass, so the step stays open and no brief follows: its agent fixes "
                  "the failures above, then advance again")
            return rc
    nx = QU.next_action(sdir)
    shown = _print_brief(a, sdir, nx)
    if not shown:
        print(f"{nx['action']}: {nx['say']}")
        for k in ("command", "then"):
            if nx.get(k):
                print(f"  {k}: {nx[k]}")
    if a.begin and nx["action"] == "run_step" and nx.get("begin"):
        argv = shlex.split(nx["begin"])[2:]   # python3 tools/v2.py step-begin <name> UNIT ...
        argv[1] = a.session                    # the session as given here (a path, or a name under --root)
        return main(argv + (["--root", a.root] if a.root else []))
    return 0


# Commands that run without the session's state lock: long audio runs (an agent's state-changing commands must not
# wait minutes on them) and packs and views that only read. Every other command takes it (SS.state_lock).
NO_LOCK = {"render", "listen", "master", "view", "ledger", "scorecard", "status", "workflow", "validate",
           "unit-checks", "check", "own-check", "lead-check", "export-guide", "holistic-pack", "retro-pack",
           "retro-check-pack", "rulings", "passes", "retro-gaps", "step-pack", "review-pack",
           "try", "tries", "advance"}   # advance: its step-end and step-begin take the lock themselves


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
    p.add_argument("--lead-mode", default="instrument",
                   choices=LY.LEAD_MODES + list(LY.LIB.lib()["lead_mode_aliases"]))
    p.add_argument("--creative-model")
    p.add_argument("--prompt", help="the owner's original prompt (original_prompt.md)")
    p.add_argument("--prompt-file")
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
    p.add_argument("--defer", metavar="UNIT", help="close a step that fails only checks a later, not yet run unit "
                   "also runs, as deferred to it (its fix is that unit's)")
    p.add_argument("--no-checks", action="store_true", help="skip the registry checks (tests only)")
    p.add_argument("--no-audio", action="store_true", help="skip the registry checks that read a render")
    p.add_argument("--arrangement", metavar="FILE", help="before Form: check on this provisional arrangement "
                   "(engine/v2/provisional.py; default: the one this run's try kept, else form_sketch + marks."
                   "sketch_play); never written to the form layer")
    p.set_defaults(fn=cmd_step_end)
    p = sub.add_parser("check", help="run a step's registry checks")
    p.add_argument("session", nargs="?", help="NNN-name under sessions/, or a path")
    p.add_argument("step", nargs="?", help="a library step or unit (default: the open step)")
    p.add_argument("--root", help="the sessions folder (default: sessions/)")
    p.add_argument("--id", action="append", help="run only this check id (repeat)")
    p.add_argument("--no-audio", action="store_true", help="skip the checks that read a render")
    p.add_argument("--list", action="store_true", help="list the registry instead")
    p.add_argument("--explain", metavar="ID", help="what the check measures, how, and its settings for the session's "
                   "genre and steps (or --genre/--strand without a session)")
    p.add_argument("--strand", help="with --list: the brief strand whose checks.json `strands` block applies")
    p.add_argument("--genre", help="with --list: the genre whose checks.json applies")
    p.add_argument("--json", action="store_true")
    p.set_defaults(fn=cmd_check)
    p = sess(sub.add_parser("view", help="write a step's views (JSON numbers + PNG)"))
    p.add_argument("step", nargs="?", help="default: the open step")
    p.add_argument("--view", action="append", help="only this view (repeat)")
    p.add_argument("--no-png", action="store_true")
    p.add_argument("--json", action="store_true")
    p.set_defaults(fn=cmd_view)
    p = sub.add_parser("ledger", help="the track ledger")
    p.add_argument("action", choices=("add", "replace", "show", "check"),
                   help="replace: the open step rewrites the block it added in this run; a re-run with no block yet "
                   "replaces the unit's latest block (fields not given are carried from it)")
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
    p.add_argument("--dry-run", action="store_true",
                   help="add/replace: build and check the block, print its token estimate, write nothing")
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
    p = sess(sub.add_parser("next", help="what the orchestrator runs now"))
    p.add_argument("--json", action="store_true")
    p.add_argument("--brief", action="store_true", help="print the filled prompt template for it, pack included")
    p.add_argument("--out", help="with --brief: write the brief to this file, print only its header")
    p.set_defaults(fn=cmd_next)
    p = sess(sub.add_parser("owner-request", help="the owner asks units to run again (the holistic pass follows)"))
    p.add_argument("--units", required=True, help="units in the order they run, e.g. mix,detail")
    p.add_argument("--spec", required=True, help="what to do")
    p.add_argument("--reason", required=True, help="the owner's reason")
    p.set_defaults(fn=cmd_owner_request)
    p = sess(sub.add_parser("request", help="ask an earlier unit to re-run (V2 7.1)"))
    p.add_argument("--from", dest="from_", required=True)
    p.add_argument("--to", required=True)
    p.add_argument("--spec", required=True, help="a short spec of the change")
    p.add_argument("--reason", required=True)
    p.add_argument("--lock", action="append", help="a lock id the change breaks (repeat for several)")
    p.add_argument("--rule", action="append", help="a rule id the request rests on (repeat)")
    p.add_argument("--no-requeue-self", action="store_true")
    p.add_argument("--json", action="store_true")
    p.set_defaults(fn=cmd_request)
    p = sess(sub.add_parser("withdraw", help="the open step takes back its own queued request (V2 7.1)"))
    p.add_argument("request", help="the request id (Q1)")
    p.add_argument("--from", dest="from_", required=True)
    p.add_argument("--why", required=True)
    p.set_defaults(fn=cmd_withdraw)
    p = sess(sub.add_parser("queue", help="the queue state"))
    p.add_argument("--json", action="store_true")
    p.set_defaults(fn=cmd_queue)
    p = sess(sub.add_parser("unit-checks", help="a unit's mechanical checks against the current layers"))
    p.add_argument("unit")
    p.add_argument("--json", action="store_true")
    p.set_defaults(fn=cmd_unit_checks)
    for name, fn, hlp in (("step-pack", cmd_step_pack, "the step agent's input pack"),
                          ("review-pack", cmd_review_pack, "the reviewer's input pack")):
        p = sess(sub.add_parser(name, help=hlp))
        p.add_argument("unit")
        p.add_argument("--inline", action="store_true", help="paste the docs' text into the pack (the default)")
        p.add_argument("--no-inline", action="store_true", help="name the docs instead of pasting them")
        p.add_argument("--json", action="store_true")
        p.set_defaults(fn=fn)
    p = sess(sub.add_parser("holistic-pack", help="the holistic pass's input pack"))
    p.add_argument("--inline", action="store_true", help="the default")
    p.add_argument("--no-inline", action="store_true", help="name the docs instead of pasting them")
    p.add_argument("--json", action="store_true")
    p.set_defaults(fn=cmd_holistic_pack)
    p = sess(sub.add_parser("retro-pack", help="the post-delivery retro's input pack (V2 7.5)"))
    p.add_argument("--json", action="store_true")
    p.set_defaults(fn=cmd_retro_pack)
    p = sess(sub.add_parser("retro-end", help="record the retro agent's report"))
    p.add_argument("--report", required=True, help="the retro report JSON (schema: engine/v2/retro.py)")
    p.add_argument("--model")
    p.add_argument("--tokens-in", type=int)
    p.add_argument("--tokens-out", type=int)
    p.add_argument("--cost", type=float)
    p.set_defaults(fn=cmd_retro_end)
    p = sess(sub.add_parser("retro-check-pack", help="the creativity check's input pack"))
    p.add_argument("--json", action="store_true")
    p.set_defaults(fn=cmd_retro_check_pack)
    p = sess(sub.add_parser("retro-check", help="record the creativity check: keep or drop each proposal"))
    p.add_argument("--keep", action="append", help="a proposal id to keep")
    p.add_argument("--drop", action="append", help="'P2: why' (a proposal id and the reason)")
    p.add_argument("--model")
    p.add_argument("--tokens-in", type=int)
    p.add_argument("--tokens-out", type=int)
    p.add_argument("--cost", type=float)
    p.set_defaults(fn=cmd_retro_check)
    p = sess(sub.add_parser("retro-apply", help="write the kept retro rules into the docs and the log"))
    p.set_defaults(fn=cmd_retro_apply)
    p = sess(sub.add_parser("retro-gaps", help="list (or --add) the pass's engine gaps"))
    p.add_argument("--add", help="an engine gap found outside the retro report, with its evidence")
    p.set_defaults(fn=cmd_retro_gaps)
    p = sess(sub.add_parser("retro-gap", help="close one engine gap: fixed with a test, or deferred by the owner"))
    p.add_argument("gap")
    p.add_argument("--fixed", help="the commit that fixes it")
    p.add_argument("--test", help="the test that fails without the fix")
    p.add_argument("--deferred", help="the owner's own words consenting to leave it open")
    p.set_defaults(fn=cmd_retro_gap)
    p = sess(sub.add_parser("review", help="record a reviewer verdict"))
    p.add_argument("unit")
    p.add_argument("--verdict", required=True, choices=("pass", "fail"))
    p.add_argument("--item", action="append", help="a failed goal, citing its rule id (repeat)")
    p.add_argument("--open", action="append", help="an open item for later steps, with a pass or a fail: a "
                   "cross-layer problem that is not this unit's fail (repeat)")
    p.add_argument("--model")
    p.add_argument("--note")
    p.add_argument("--tokens-in", type=int)
    p.add_argument("--tokens-out", type=int)
    p.add_argument("--cost", type=float)
    p.add_argument("--out", help="then write the next brief (next --brief) to this file, print only its header")
    p.set_defaults(fn=cmd_review)
    p = sub.add_parser("resolve", help="the resolver: pack, apply a ruling, or the log")
    p.add_argument("action", choices=("pack", "apply", "log"))
    p.add_argument("session", nargs="?")
    p.add_argument("--root")
    p.add_argument("--ruling", help="the ruling JSON file (apply)")
    p.add_argument("--model")
    p.add_argument("--inline", action="store_true")
    p.add_argument("--json", action="store_true")
    p.set_defaults(fn=cmd_resolve)
    p = sub.add_parser("rulings", help="the rulings log across tracks")
    p.add_argument("--json", action="store_true")
    p.set_defaults(fn=cmd_rulings)
    p = sess(sub.add_parser("reopen", help="reopen a finished track: remaster, remix or new version (V2 7.4)"))
    p.add_argument("unit", help="master (remaster), mix or holistic (remix), an earlier unit with --new-version")
    p.add_argument("--reason", required=True)
    p.add_argument("--new-version", action="store_true", help="the owner asked for a compositional change")
    p.add_argument("--render", help="the version the pass starts from (the published one, vNNN)")
    p.add_argument("--brief", help="the filled prompts/v2/remix.md")
    p.add_argument("--by", default="owner", help="who asked (default: owner)")
    p.add_argument("--engine", type=int, help="move the track to this engine version (the owner's call: it changes "
                                              "its sound; MANUAL \"engine\")")
    p.set_defaults(fn=cmd_reopen)
    p = sess(sub.add_parser("times", help="where the track's production time went, per step (engine/v2/times.py)"))
    p.add_argument("--pass", dest="pass_", type=int, help="only this pass")
    p.add_argument("--json", action="store_true")
    p.set_defaults(fn=cmd_times)
    p = sub.add_parser("port", help="redo a v1 track in v2: essence or composition (V2 7.6)")
    p.add_argument("source", help="a v1 project.json or v1 session folder")
    p.add_argument("dest", help="the NEW track's session: a bare name takes the next free number (anyway -> "
                                "NNN-anyway), or a free NNN-name, under sessions/ (or --root), or a path")
    p.add_argument("--mode", required=True, choices=PT.MODES)
    p.add_argument("--genre", required=True)
    p.add_argument("--reason", help="what the owner asked for (default: a v2 redo of the track)")
    p.add_argument("--lead-mode", default="instrument",
                   choices=LY.LEAD_MODES + list(LY.LIB.lib()["lead_mode_aliases"]))
    p.add_argument("--creative-model")
    p.add_argument("--rerun", help="composition: units to keep as written but run again on that starting point "
                                   "instead of passing them (comma-separated, e.g. parts,form)")
    p.add_argument("--root")
    p.set_defaults(fn=cmd_port)
    p = sess(sub.add_parser("port-given", help="a composition port made before the port declared its kept v1 lead "
                                               "lines given: declare them now (brief.given, locked)"))
    p.set_defaults(fn=cmd_port_given)
    p = sess(sub.add_parser("passes", help="the track's passes"))
    p.add_argument("--json", action="store_true")
    p.set_defaults(fn=cmd_passes)
    p = sess(sub.add_parser("lead-check", help="the lead mode against the layers"))
    p.add_argument("--render", action="store_true", help="also measure parts.vocal_window (a render)")
    p.add_argument("--no-wait", action="store_true")
    p.set_defaults(fn=cmd_lead_check)
    p = sess(sub.add_parser("export-guide", help="vocal_ready: the guide melody MIDI and reference stem"))
    p.add_argument("--no-ref", action="store_true")
    p.add_argument("--stems", action="store_true")
    p.add_argument("--no-wait", action="store_true")
    p.set_defaults(fn=cmd_export_guide)
    p = sess(sub.add_parser("render", help="studio.py render on the merged layers"))
    p.add_argument("--solo")
    p.add_argument("--no-cache", action="store_true", help="render every track afresh (identical output, slower)")
    p.add_argument("--section", action="append", metavar="NAME[,NAME...]",
                   help="render only these adjacent sections (exactly as in the full render) to "
                   "renders/vNNN.sec-<names>.wav; repeat for more spans; with --listen each is listened to")
    p.add_argument("--listen", action="store_true", help="then the overview listen, terse, in the same slot")
    p.add_argument("--detail", action="store_true", help="with --listen: the full per-section table")
    p.add_argument("--no-wait", action="store_true")
    p.add_argument("--project-file", help=argparse.SUPPRESS)   # try's provisional arrangement (G4)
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
    p = sess(sub.add_parser("try", help="one iteration of the open step: render, listen, its checks, one readout"))
    p.add_argument("--section", action="append", help="render only this section (repeat; a full render when the "
                                                       "render command has no --section)")
    p.add_argument("--id", action="append", help="also run this check id (repeat)")
    p.add_argument("--all", action="store_true", help="also the checks of every other unit that has passed, except "
                   "the holistic pass and Master (the holistic step always runs them)")
    p.add_argument("--note", help="what this try changed, one line (kept with the try)")
    p.add_argument("--no-render", action="store_true", help="checks only, on the latest render")
    p.add_argument("--force", action="store_true", help="render even when nothing changed since the latest try")
    p.add_argument("--no-audio", action="store_true", help="skip the checks that read a render")
    p.add_argument("--no-wait", action="store_true")
    p.add_argument("--arrangement", metavar="FILE", help="before Form: render and check this provisional arrangement "
                   "([{name, bars, play, chart?}], or {arrangement, patterns} with audition patterns while no layer has "
                   "notes; default: harmony.marks.form_sketch + the layers' marks.sketch_play); "
                   "never written to the form layer, kept for this run's step-end")
    p.set_defaults(fn=cmd_try)
    p = sess(sub.add_parser("tries", help="the tries kept by `try`"))
    p.add_argument("--unit")
    p.add_argument("--project", type=int, metavar="N", help="with --unit: write the whole project at try N")
    p.add_argument("-o", "--output", help="with --project: the folder (default .v2/tries/<unit>/<N>-project)")
    p.add_argument("--json", action="store_true")
    p.set_defaults(fn=cmd_tries)
    p = sess(sub.add_parser("advance", help="step-end for the open step, then the next brief"))
    p.add_argument("--allow", action="append")
    p.add_argument("--tokens-in", type=int)
    p.add_argument("--tokens-out", type=int)
    p.add_argument("--cost", type=float)
    p.add_argument("--note")
    p.add_argument("--no-audio", action="store_true")
    p.add_argument("--defer", metavar="UNIT", help="step-end --defer")
    p.add_argument("--begin", action="store_true", help="also step-begin the next step when it is one")
    p.add_argument("--out", help="write the brief to this file, print only its header")
    p.add_argument("--json", action="store_true")
    p.set_defaults(fn=cmd_advance)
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
        sdir = None
        if a.cmd not in NO_LOCK and getattr(a, "session", None):
            try:
                sdir = _sess(a)
            except SS.SessionError:
                sdir = None   # a command that creates its session, or a bad name the command itself reports
        tdir = None
        if a.cmd in TIMED and getattr(a, "session", None):
            try:
                tdir = sdir or _sess(a)
            except SS.SessionError:
                tdir = None
        from v2 import times as TM
        with (TM.timed(tdir, "cmd", cmd=a.cmd) if tdir else _nullctx()):
            if sdir:
                with SS.state_lock(sdir):
                    return a.fn(a) or 0
            return a.fn(a) or 0
    except ERRORS as e:
        print(f"error: {e}", file=sys.stderr)
        return 2


TIMED = ("check", "step-end", "unit-checks", "own-check")  # whole commands in the timing log (engine/v2/times.py)


def _nullctx():
    import contextlib
    return contextlib.nullcontext()


if __name__ == "__main__":
    sys.exit(main())
