# Speed plan: where a track's time goes and what cuts it

Measured on 030-anyway pass 2 (2026-12-02), a 3:25 pop-rock track on the 4-core, 15.7 GB cloud container. Read from each agent's own transcript (every tool call timed) and from `sessions/<session>/.v2/times.jsonl` (`tools/v2.py times <session> --pass 2`). Owner rule: no new tracks until this is solved; no cut may cost quality.

## The whole pass: 312 min from the first step to the end of Master

| What | Min | Share |
|---|---|---|
| Full renders through `v2.py render` | 85 | 27% |
| Agents' own scripts (almost all solo or trial renders plus a measurement) | 47 | 15% |
| Checks run by the step agents | 36 | 12% |
| Checks at step-end (between steps) | 19 | 6% |
| Listening (`listen`, the ears) | 16 | 5% |
| Master render (in the Master step) | 5 | 2% |
| Model thinking and writing (9 step agents) | 44 | 14% |
| Agent overhead (startup, reading the pack and docs, tool dispatch) | 22 | 7% |
| Reviews (9 reviewers, all passed) | 2 | 1% |
| Orchestrator between steps (reading reports, filling templates, launching) | 37 | 12% |

Rendering in one form or another (the renders plus the agents' own render loops) is about 130 min, 42% of the pass. Everything the computer does (renders, scripts, checks, listening, master) is about 208 min, 67%. The models are about 46 min, 15%.

## Per step

| Step | Wall | Renders | Own scripts | Checks | Listen | Model | Note |
|---|---|---|---|---|---|---|---|
| Palette | 61.4 | 17.9 | 27.7 | 3.7 | 3.9 | 4.5 | own scripts: solo renders to measure pitch per instrument |
| Groove | 15.0 | 7.8 | 0.1 | 1.9 | 2.6 | 1.8 | |
| Parts | 22.0 | 8.5 | 0.3 | 1.7 | 0.1 | 8.5 | |
| Form | 8.5 | 2.5 | 0.1 | 3.4 | 0.1 | 1.3 | |
| Performance | 23.8 | 14.0 | 0.1 | 0.5 | 0.1 | 5.8 | 7 trial renders of solo tracks |
| Detail | 37.3 | 19.9 | 0.5 | 0.8 | 2.9 | 9.3 | 12 renders |
| Mix | 68.6 | 13.2 | 18.2 | 19.6 | 4.2 | 9.0 | full check set run 3 times (stale results); own loops are renders |
| Holistic | 10.7 | 1.1 | 0.1 | 3.9 | 2.3 | 2.5 | |
| Master | 7.0 | 0 | 5.0 (master) | 0.1 | 0 | 1.1 | |
| **Steps** | **254.3** | **84.9** | **52.1** | **35.6** | **16.2** | **43.8** | |

Between steps: 58 min, of which step-end checks 18.6 (`mix.aliasing` 12.0 in 3 runs, one of 10.3 min at Form's end), reviews about 2, and the orchestrator about 37.

Slowest checks over the pass: `mix.aliasing` 25.4 min (7 runs), `clarity.masked_share` 9.1 (21), `mix.trial_master` 5.3 (7), `mix.wet_dry` 4.8 (4), `mix.bus_compression` 3.7 (6), `detail.lead_mask_delta` 3.3 (8). 966 check results came from the cache.

## Already fixed (since pass 2)

- Stale check results (render numbers reused, old results read): the reason Mix ran the full check set 3 times. Expected to save about 11 min in Mix.
- `mix.aliasing` stage memo (G10): a mix-only change went from 123 s to 58 s.
- The intonation ear (`studio.py listen --intonation`): replaces Palette's own pitch-measurement scripts (27.7 min).

## Suggestions, in order

1. **Render on all 4 cores.** A render uses one core today. Render the tracks' stems in parallel worker processes, then mix and master in the parent. Affects every render, every check that renders and every agent loop. Expected: a full cold render from about 4.5 to about 1.5-2 min. Memory must stay under the `waitfree.sh` slot (a render peaks at 2.6 GB; workers share the instrument bank where possible, else the worker count follows free memory).
2. **A mix change renders only the mix.** Keep each track's finished stem (after its inserts) in the stem cache, keyed by everything that shapes it; a fader, pan, send or bus change then re-runs only buses, returns and master. Expected: a Mix loop from 2-5 min to well under 1.
3. **Section renders while iterating.** `v2.py render --section chorus2` (with pre-roll for reverb tails and lookahead), and checks and listen on a section. The whole song renders once at step end. Expected: Detail, Performance and Palette loops 3-5x shorter.
4. **Build the agents' own measurements into the ears.** What they measured by script: per-instrument pitch (now the intonation ear), the hook's level against the band per chorus, how much of the second guitar is masked, solo-track trial renders. As `listen` flags and checks they are cached and cost no model time to write.
5. **Make `mix.aliasing` cheap at step-end.** 12 min of the 19 between steps. Run it only at Palette's and Mix's step-end and when an instrument, insert or bus changes (its inputs), never at Form, Groove or Parts; with suggestion 1 its stage renders also go parallel.
6. **Cache and parallelise `clarity.masked_share`** (21 runs, 9 min): compute the masking per stem pair once per render, read by every check that needs it.
7. **Less orchestrator time between steps** (37 min): `tools/v2.py next` prints the filled brief ready to launch, and step-end, review launch and the next step's start run as one command, so the gap is the review alone.
8. **Agent overhead** (21 min): shorter packs where a step doesn't need a doc whole; fewer tool round trips (one command that renders, listens and runs the touched checks).

Not worth doing: rewriting the tools in Rust. The hot loops are numba, numpy and sfizz already; the time is in how often whole renders run, and on how many cores, not in Python overhead.

## Compute saved, stacked (estimate)

Machine time in pass 2 was 208 min. Each row applies after the rows above it, so nothing is counted twice. Estimates, not measurements: suggestion 1 is measured first, since every other row depends on it.

| Change | Saves | Left |
|---|---|---|
| Pass 2 | | 208 |
| Already fixed (stale results 11, intonation ear in place of Palette's pitch scripts about 20, aliasing memo about 4) | ~35 | ~173 |
| 1. Four cores (about 125 render-bound min at 2-2.5x) | ~75 | ~98 |
| 2. Mix-only re-render | ~9 | ~89 |
| 3. Section renders while iterating | ~18 | ~71 |
| 4. Built-in measurements (mostly saves model time) | ~3 | ~68 |
| 5. `mix.aliasing` only when its inputs change | ~4 | ~64 |
| 6. Shared masking measurement | ~5 | ~59 |

Range: 50-80 min of machine time per pass, down from 208. Suggestions 7 and 8 save orchestrator and agent time, not compute. With model time unchanged (about 46), overhead about 15 and the orchestrator about 10, a pass comes to about 120-140 min.

## Targets

| Step | Pass 2 | Target |
|---|---|---|
| Palette | 61 | 15-20 |
| Groove | 15 | 6-8 |
| Parts | 22 | 12-15 |
| Form | 9 | 5 |
| Performance | 24 | 10-12 |
| Detail | 37 | 15-18 |
| Mix | 69 | 20-25 |
| Holistic | 11 | 6 |
| Master | 7 | 4-5 |
| Between steps | 58 | 10-15 |
| **Pass** | **312** | **about 120-140** |

Model time (about 46 min) does not change; the rest is machine time.

## How to measure each change

Re-run the same pass on a copy of 030 at a fixed point and compare `tools/v2.py times` and the transcript tool times. A change counts only if the render is identical (or null-tests below -90 dBFS against the old path) and every check result is the same.

## Fewer agent calls at the same quality (030 pass 2)

The 9 step agents made 363 tool calls. Every call is a model turn that re-reads the whole context: about 100M input tokens (mostly cache reads) and 706k output tokens over the pass.

| Kind of call | Calls | What drives it |
|---|---|---|
| Checks, one or a few ids at a time | 74 | measuring after each change |
| Reading files (cat, sed, grep) | 73 | docs again, the layers, and engine source to learn what a check measures (Detail: 19) |
| Renders | 45 | |
| Ledger | 45 | the block rejected as over the token cap, then rewritten, often several times (Mix: 10) |
| Own Python scripts | 45 | measurements the ears don't offer; layer edits |
| Listen | 25 | |
| Other (journal, Read, misc) | 56 | |

**A. Waste inside each agent; the decisions don't change, so quality can't drop:**
1. `ledger add --dry-run` and a cap message that names the overage and the longest lines: 1-2 calls instead of up to 10.
2. `check --explain <id>`: what the check measures, its thresholds and the per-section numbers, so no agent reads engine source.
3. One iteration command (`v2.py try`): render (the section), listen, and run the checks the changed layer feeds (the check cache already knows each check's inputs). Replaces 3-4 calls per loop.
4. The pack carries the docs, the agent's layers and the latest readout, so the agent doesn't read them again.
5. The built-in measurements from the speed plan (suggestion 4) remove the own scripts.
Estimate: 363 calls to about 150-180, input tokens about halved.

**B. Fewer agents; changes the design, so it needs an A/B and the owner's ear:**
- Skip a step on a reopen pass when nothing upstream of it changed (Holistic pass 2 was empty).
- Merge short neighbouring steps (Form into Parts, Master into Holistic).
- One-agent-per-step is the experiment's premise (V2.md): merging is the owner's call.

**Proving "same quality":** run the same brief twice, the current flow against the lean one, and compare every check result, the reviewers' verdicts, the retro's gap count, and a blind listen by the owner.

### Turns drive everything else (owner's thesis, checked against pass 2)

- Every render, check and listen is started by a turn, so the machine time follows the turn count: about 0.55 min of machine time per call over the pass.
- Every turn re-reads the context, which grew from about 64k tokens to 125-270k by each agent's end, so tokens grow faster than turns (roughly with their square).
- Only 37 of the 363 calls changed a layer (about 1 in 10; the count is a lower bound, read from the commands). In 7 of 9 steps the last layer change came at 48-78% of the calls; the rest was verifying, the ledger and the journal.
- Not shown yet: whether the later changes made the track better. To measure it, `v2.py try` snapshots the layers at each try, so a step's state at, say, half its tries can be rendered and compared with its final state (checks and a blind listen). That data sets each step's turn budget.

## Measured: 031-crawl-out, a new pop_rock track with every change in (2026-12-03)

Fable steps, Sonnet reviewers, the full workflow from the brief to Master. 030 pass 2 was a port, so its early steps started from existing material; 031 started from nothing. Compare per step, not by total alone.

**Whole pass.**
- From the first step-begin to the last step-end took 349.6 min.
- Taking out a 76.8 min container restart between Song and Palette leaves 272.8 min, against 312 for 030.
- That 272.8 includes the 9 extra runs (below) and 13 min of engine work mid-run. The engine work was the ring.tone scope fix, logged against Groove's second run.
- Between steps: 12.9 min, against 58 (target 10-15).

**Where the time went** (`tools/v2.py times`, all step runs):

| What | Minutes |
|---|---|
| Steps, total | 259.9 |
| Agent thinking and own scripts | 111.4 |
| Checks | 79.8 |
| Listen | 31.1 |
| Render | 28.1 |
| Master | 5.6 |

Render is no longer the bottleneck; checks are. Of the 79.8 check minutes:

| Check | Runs | Minutes |
|---|---|---|
| `mix.aliasing` | 28 | 34.0 |
| `mix.trial_master` | 19 | 16.1 |
| `holistic.no_regression` | 9 | 9.0 |
| `mix.bus_compression` | 19 | 8.9 |
| `mix.wet_dry` | 19 | 8.4 |

A Mix `try` took 5-6 min while its render took 29 s.

**Per step, first run** (wall min / tool calls; 030 pass 2 in brackets):

| Step | 031 | 030 pass 2 |
|---|---|---|
| Palette | 15.1 / 34 | 61.4 / 42 |
| Groove | 8.0 / 19 | 15.0 / 36 |
| Parts | 16.1 / 36 | 22.0 / 52 |
| Form | 9.1 / 27 | 8.5 / 23 |
| Performance | 9.7 / 28 | 23.8 / 48 |
| Detail | 6.8 / 23 | 37.3 / 65 |
| Mix | 62.9 / 45 | 68.6 / 55 |
| Holistic | 14.8 / 35 | 10.7 / 27 |
| Master | 8.2 / 14 | 7.0 / 15 |

- The 9 first runs made 261 tool calls (030: 363, -28%), with 62.2M input tokens (030: about 100M, -38%) and 543k output tokens (030: 706k, -23%).
- Mix alone is 45% of the first-run wall time.

**Reopenings cost more than the lean turns saved.** 031 ran 18 step runs where 030 ran 9:

| Extra runs | Why |
|---|---|
| 3 | review fixes (Parts twice, Mix once) |
| 2 | a Form request to Groove |
| 3 | the invalidation the Groove change caused (Parts, Form, Palette) |
| 1 | a Mix request to Detail; Mix's continuation after it adds the 18th run |

All step runs came to 505 tool calls and 113M input tokens. The 17 Sonnet reviews added 62 calls and 8.2M tokens: cheap.

**What this says.**
1. The lean-turn tools worked per step: calls, tokens and wall time are down in 6 of 9 steps.
2. The next speed lever is the Mix checks: `mix.aliasing` per amp stage and one trial master per try.
   Done in retro G25 (2026-12-03): the per-stage aliasing memo and the one trial master per premaster were already in; `mix.bus_compression` now reads `mix.aliasing`'s window render or its own memo and `mix.wet_dry` its memo. On a copy of 031: a kick-level try 104 s to 74 s, a reverb-only try 57 s to 29 s for the three checks, same values (MANUAL "Window renders kept between runs").
3. The next turn lever is fewer reopenings. Mix needs rides, so a Mix request to Detail should be expected. A check that one step fails but another owns should be deferred, not reopened.
4. Quality: nobody has listened yet. Master leaves the top end 6.4-7.2 dB under the genre target (limit 2), a dark cast traced to Palette and Mix.
