# The shared step library

General craft for each step of the v2 workflow ([docs/V2.md](../V2.md) 2.1), independent of genre. A step agent reads its step doc here **whole**, then its genre's config for the same step (`docs/genres/<genre>/<step>.md`). The reviewer reads only the matching file in [review/](review/).

Status: written 2026-11-30 for the v2 build. Research basis: [docs/v2/producer-workflow.md](../v2/producer-workflow.md) and the sources listed in [SOURCES.md](SOURCES.md), which also holds the full citations, the measurement provenance and the session history behind each rule. The earlier craft, production, mastering and lessons docs were folded into the step docs, [SOURCES.md](SOURCES.md), [docs/agents/genre-research.md](../agents/genre-research.md) and [docs/agents/mastering.md](../agents/mastering.md) on 2026-12-01.

## Index

| # | Step | Knowledge doc | Reviewer doc | Layer it owns |
|---|---|---|---|---|
| 1 | Brief | [brief.md](brief.md) | [review/brief.md](review/brief.md) | `brief` |
| 2 | Palette | [palette.md](palette.md) | [review/palette.md](review/palette.md) | `palette` |
| 3 | Harmony | [harmony.md](harmony.md) | [review/harmony.md](review/harmony.md) | `harmony` |
| 4 | Melody | [melody.md](melody.md) | [review/melody.md](review/melody.md) | `melody` |
| 5 | Groove | [groove.md](groove.md) | [review/groove.md](review/groove.md) | `groove` |
| 6 | Form | [form.md](form.md) | [review/form.md](review/form.md) | `form` |
| 7 | Parts | [parts.md](parts.md) | [review/parts.md](review/parts.md) | `parts` |
| 8 | Performance | [performance.md](performance.md) | [review/performance.md](review/performance.md) | `performance` |
| 9 | Detail | [detail.md](detail.md) | [review/detail.md](review/detail.md) | `detail` |
| 10 | Mix | [mix.md](mix.md) | [review/mix.md](review/mix.md) | `mix` |
| 11 | Holistic pass | [holistic.md](holistic.md) | [review/holistic.md](review/holistic.md) | all (rare) |
| 12 | Master | [master.md](master.md) | [review/master.md](review/master.md) | `master` |
| merge | Song = Harmony + Melody | [song.md](song.md) | [review/song.md](review/song.md) | `harmony`, `melody` |
| merge | Loop = Palette + Groove + the hook | [loop.md](loop.md) | [review/loop.md](review/loop.md) | `palette`, `groove` (and `melody` for the hook where the genre's workflow says so) |
| merge | any other 2-3 step merge in a genre's row (`[D+X]`, `[G+H]`, `[P+A]`, ...) | [merge.md](merge.md) | the reviewer docs of the merged steps | the layers of the merged steps |
| after | The retro (lessons after delivery, not a step) | [retro.md](retro.md) | none (the creativity check, prompts/v2/retro-check.md) | none: writes rules into these docs |

A merged step reads [merge.md](merge.md) (how any merge works: ownership, checks, the one ledger block, the review), its own merge doc where it has one (Song, Loop), **and** the docs of every step it merges. A merge doc holds only what the merge adds; merge.md holds no rules of its own.

## The shape of a step doc

Every knowledge doc has the same sections, in this order (a merge doc has no "Common failures"):
1. **What the step owns** (its layer), what it reads, what it must not touch.
2. **How to work** (method: mechanics and intuition).
3. **Rules** (each with an ID and one tag).
4. **Rule room** (how much the step fixes and how much it leaves free; see "Rule room" below).
5. **Common failures.**
6. **Ledger block** (what the step hands on: decisions, locks, open items, render and readout; [V2.md](../V2.md) section 4).
7. **Views** (the visualization set of V2 6.1 that applies).
8. **Checks needed** (one row per mechanical check the `[tool]` rules need).
9. **Sources.**

Design constraint (V2 7.3): a step doc is read whole by the producer and by the conflict resolver, so each stays small: most are 1,500-2,700 words, and the longest (Performance, the step that carries the "lifeless" risk) is about 4,300. Detail that only one genre needs belongs in that genre's config.

## Rule IDs and tags

**ID format:** `<step>.<scope>.R<n>`.
- `<step>` is the step's file name: `brief`, `palette`, `harmony`, `melody`, `groove`, `form`, `parts`, `performance`, `detail`, `mix`, `holistic`, `master`, and `song`, `loop` for the merge docs.
- `<scope>` is `general` in this library and the genre's id in a genre config (`harmony.jazz_swing_combo.R4`).
- `R<n>` numbers run in file order and are **never reused or renumbered**. A retired rule keeps its line, marked `(retired <date>)`, so old scorecards and rulings still resolve.

**How a rule is written** (the drift tool of V2 3.4 parses this; proposal for `tools/docs_lint.py`):

```
- **harmony.general.R4** [tool] One sentence that can be enforced. *Check:* `harmony.rhythm`. *Source:* ...
```

The ID is bold, at the start of a list item, followed by exactly one tag in square brackets.

**Tags** (exactly one per rule):

| Tag | Meaning | Who enforces it |
|---|---|---|
| `[tool]` | hard and measurable. The rule names its check | the mechanical checker, before any reviewer runs |
| `[judge]` | a hard goal that needs judgment. A floor, never taste | the reviewer, from the reviewer doc |
| `[guide]` | taste and craft | nobody. The producer reads it; it is **never reviewed** |

The `[guide]` tier is deliberate. Tight rules plus compliance review can produce tracks that are correct but lifeless (V2 section 1). A reviewer that enforces taste becomes the composer. So: floors are `[tool]` or `[judge]`; everything that makes a track good above the floor is `[guide]`, and the producer is free in it.

**How many.** At most 8-10 `[judge]` rules per step, shared and genre together (V2 3.2). The shared docs use 3-6 each, to leave the genres room.

## Rule room

V2 3.4: each step config states how much it fixes and how much it leaves free, and the first values come from the 75/25 control (sessions 024-027). The analysis and the derivation are in [docs/v2/control-run1-analysis.md](../v2/control-run1-analysis.md); each step doc carries its value in a "Rule room" section.

**What a value means.** "Fixed N%" is the largest share of the step's own decisions (what its layer holds) that the shared doc and a genre config together should settle in advance through `[tool]` and `[judge]` rules, as content or as bounds. The rest is `[guide]` and belongs to the step agent. It is an estimate, counted decision by decision as the control brief was, in steps of 25; no tool computes it. What earlier steps locked is a step's givens, not part of its share.

| Step | Fixed / free | Evidence |
|---|---|---|
| Brief | 75 / 25 | hand-tuned |
| Palette | 75 / 25 | inferred |
| Harmony | 50 / 50 | hand-tuned |
| Melody | 25 / 75 | tested |
| Groove | 50 / 50 | inferred |
| Form | 75 / 25 | tested (fixed share), inferred (free quarter) |
| Parts | 50 / 50 | tested as bounds |
| Performance | 25 / 75 | tested |
| Detail | 25 / 75 | hand-tuned |
| Mix | 50 / 50 | tested |
| Holistic pass | 100 / 0 on scope | hand-tuned |
| Master | 100 / 0 | tested |
| Song, Loop | the values of the steps they merge | hand-tuned for the merge |

Evidence: **tested** means the control ran the step near this share and the result is measured; **inferred** means the value moves away from the control's share for a stated reason; **hand-tuned** means sessions 024-027 say nothing usable about the step. No value is an optimum: the control varied the model, not the room, with one run per model.

**Four rules of room for whoever writes a genre config** (each from a measured case in the analysis):
1. **Fix bounds, not bars.** A hard rule fixes a range, a cap, an order, a placement or a margin. It does not write a pattern "throughout" unless velocities and bar-to-bar variation stay free.
2. **A hard rule says what is measured** (a level budget counts track gain plus section automation; a fixed pattern says whether a fill may break it).
3. **A given that sets off a check carries its exemption.** When a brief, a genre config or a lock makes a `[tool]` check fire by construction, the same config switches that check to `warn` or off for the case, with the reason.
4. **Floors go where a run fell through.** A fault that the weakest control run shows and the others pass (a lead that never rests, one velocity per section) is worth a `[tool]` floor. Everything above the floor stays `[guide]`.

**In a genre config.** The config's step file states its own value in the same form (`**Fixed N% / free M%.**`). A value above the shared one needs a reason line, as an override does (a given tune fixes Melody at 100%). A value below needs none.

## Evidence labels

Every enforceable statement is sourced, or marked as unsourced (AGENTS.md rule 9).

| Label | Meaning |
|---|---|
| **[V]** | verified in the session that wrote the doc: the page was opened or its abstract found, and it says this |
| **[B]** | a named book or paper cited from prior knowledge, **not re-opened**. Check the passage before building further on it |
| **[R]** | already sourced or measured in this repository or this project's sessions |
| **[I]** | inference of the doc's author |
| **hand-tuned** | a number with no source. It is a starting value; move it with each verdict of the owner |

A threshold is usually `hand-tuned` even when the tendency behind it is sourced. Both are stated: "steps dominate melodies [B S65]; the 55% floor is hand-tuned".

**Ids, not citations.** A tag is followed by source ids (`[R S3]`, `[B S65, S68]`, `*Source:* [R S9]; 12 dB is hand-tuned`). Every id resolves in [SOURCES.md](SOURCES.md): authors, titles, years, links, quotes, the sessions a rule came from and its calibration history live there and only there. Packed docs (step docs, review docs, genre step docs, prompts/v2) carry the rule, its numbers, the reasoning that helps decide, and the tag with its ids; nothing else. SOURCES.md is a reader file and is never packed. A new source gets the next free id there.

## How a genre config overrides or replaces a shared doc

V2 2.3: sharing is layered between general craft and each genre, and flat between genres. A genre config (`docs/genres/<genre>/<step>.md`) may do four things. The syntax below is a proposal for the docs lint.

1. **Add rules** with its own IDs (`harmony.jazz_swing_combo.R1` ...). This is the normal case. Techno's harmony config may be three lines.
2. **Set a threshold** of a shared `[tool]` rule. This is done in the genre's `checks.json` (V2 section 6), not by rewriting the rule; the config mentions it in a table "Shared rules, configured": rule ID, the genre's value, the source.
3. **Switch a shared rule off or change its tag**, one line each, in a section "Shared rules, overridden":
   ```
   - melody.general.R2: off. Reason: the lead is a one-note acid line. Source: ...
   - groove.general.R2: replaced by groove.techno.R3.
   ```
   A reason is required. An override without one is a lint error. A `[tool]` rule switched off must also be `"off"` in `checks.json`, and the lint compares the two.
4. **Replace the shared doc entirely**, where the craft really differs. The config's first line after the title is `Replaces: docs/steps/<step>.md`. Then no `<step>.general` rule applies to that genre, the producer reads only the genre doc, and the genre's reviewer doc replaces the shared reviewer doc in the same way. Use this rarely: it gives the genre "its own brain" for that step and costs the shared research.

What a genre config cannot do: inherit from another genre. Seeding a new genre from a related one is a copy at writing time (V2 2.3).

Where a shared rule and a genre rule disagree and no override line says which wins, the genre rule wins and the lint reports the missing override line.

## How reviewer docs derive

- `docs/steps/review/<step>.md` is **derived** from `docs/steps/<step>.md`. It holds **only** the `[judge]` rules, rewritten as goals: what must be true, what evidence to look at, when it fails.
- Every goal names the rule it comes from by ID. A goal carries no new requirement: if the knowledge doc does not say it, the reviewer does not ask it.
- `[tool]` rules do not appear (the checker has already run them; on a fail the reviewer is never called). `[guide]` rules do not appear, ever.
- The reviewer gets the rules and the output, never the producer's reasoning (V2 3.3). So each goal names evidence that exists without the journal: the layer files, the ledger block, check results (including `warn` results, which arrive as context) and the views.
- The reviewer can't hear (V2 3.1). No goal asks whether something sounds good, feels right or matches the prompt's mood. Goals ask whether a stated thing exists, is consistent, or is placed where the doc says.
- Verdict per goal: `pass`, or `fail` with the item and the bars or files concerned. No advice on how to fix it, and no comments on taste.
- Genre reviewer docs (`docs/genres/<genre>/review/<step>.md`) derive from the genre config the same way. The reviewer of a step reads the shared reviewer doc plus the genre's, unless the genre replaced the step.

**Drift** (V2 3.4): the lint flags a `[judge]` rule with no goal, a goal citing a rule that does not exist or is not `[judge]`, and a goal whose source rule's text changed after the goal was written. To make the last one checkable, each goal line carries the rule ID in backticks at its start.

## Checks

Each step doc ends with "Checks needed": a table of the mechanical checks its `[tool]` rules call for. A later engineering pass builds `engine/checks/` from these tables.

- **Check IDs** follow V2 section 6's examples (`events.drought_bars`, `coherence.two_songs`): `<family>.<name>`. Families that already exist inside `listen` keep their names: `events`, `loops`, `ring`, `tension`, `seams`, `coherence`, `clarity`, `phone`, `spectrum`. New families are named for the step whose layer they read (`harmony.*`, `melody.*`, ...), plus `ledger.*` for the handoff and `scope.*` for ownership.
- One check may serve several steps (the registry lists the steps a check applies to). The tables repeat such a check in each step that uses it.
- **Default thresholds** in the tables are the base config. A genre moves them in its `checks.json`. Almost all are `hand-tuned` and are marked so.
- **Severity** is `error` unless the table says `warn`. A `warn` goes to the reviewer as context and never blocks (V2 section 12).
- Some measures are proposed under two step names because they run on different renders (`mix.low_end_mono` and `master.low_end_mono`; `mix.width` and `master.width`; `mix.section_contour`, `holistic.contour_delta` and `master.contour_delta`). The registry may implement each family as one check with the step as a parameter.
- Two checks are common to every step and are not repeated in the tables: `scope.layer_ownership` (the ownership diff of V2 section 5: a step changed only its own layer) and `ledger.block_shape` (the step appended one block with the four fields, under the size cap).

### Metre

The engine's bar is always 16 sixteenth steps, and `bpm` always counts quarter notes. A track in another metre writes its bars inside that grid, and **every rule and check that speaks of bars, phrase lengths or strong beats means bars of the metre, never engine bars**.

| Metre | Steps per bar | Strong positions (steps) | Engine bars and metre bars |
|---|---|---|---|
| 4/4 | 16 | 0, 8 (the genre may set others) | the same |
| 3/4 | 12 | 0 | 3 engine bars = 4 bars |
| 6/8 | 12 (an eighth = 2 steps) | 0, 6 | 3 engine bars = 4 bars; the dotted quarter = bpm / 1.5 |
| 2/4 | 8 | 0 | 1 engine bar = 2 bars |
| 7/8 as 2+2+3 | 14 | 0, 4, 8 | 7 engine bars = 8 bars |
| 7/16 as 2+2+3 | 7 | 0, 2, 4 | 7 engine bars = 16 bars |
| any *n*/*d* | *n* × 16 / *d* | the start of each group | |

- **Declared** as `metre`: `"3/4"`, `"6/8"`, `"7/8 (2+2+3)"`, or `{"sig": "7/16", "grouping": [2, 2, 3], "bar16": 16, "offset16": 0}`. The grouping must sum to the bar. Without a grouping, 4/4 is 2+2, a compound metre (6/8, 9/8, 12/8) is in threes, and any other metre has one strong position, the downbeat.
- **Where:** Brief proposes it (`brief.metre`); the first musical step locks it with tempo and key (`marks.metre` in its layer, and a line under "Locked"); a chart or a section in another metre says so itself (`harmony.marks.sections.<chart>.metre`, `form.marks.sections.<section>.metre`). The most specific declaration wins. Nothing declared means 4/4.
- **`bar16`** is for a pattern that takes its own grid: a 7-step drum string in one pattern bar makes one engine bar one bar of the dance, with the tempo set so that the bar lasts as long as the dance's bar. Then `"bar16": 16`, and bars are engine bars again.
- **`offset16`** is an upbeat written before the first barline (a carol's pickup bar: 16 steps, the upbeat at its end).
- **Which checks count this way:** `harmony.chart_complete`, `harmony.rhythm`, `harmony.phrase_grid`, `melody.chord_fit`, `melody.phrase_rests`, `form.bar_counts`, `loop.internal_motion`, `loop.render_and_balance`. `groove.syncopation_index` is defined for 4/4 and is not measured in another metre. The spans the listening checks were calibrated on by ear (`events.drought_bars`, `events.highlight_drought`, `loops.run_bars`) are durations stated in engine bars of four quarter notes; they stay in engine bars in every metre, their result says so, and a genre in another metre sets its own limit. Genre checks that count beats of a 4/4 bar (the jazz checks in `engine/checks/genre.py`) apply to 4/4 genres only.
- **A helper for new checks:** `metre_of(ctx, sec, chart)`, `metre_pos` and `on_strong` in `engine/checks/music.py`.

## Views

V2 6.1 gives a view set per step. Each step doc lists the views that apply and marks any view beyond V2's table as a proposal. Numbers lead, pictures support: a view is requested when a number needs explaining, not by default.

## The ledger block every step appends

Fixed shape (V2 section 4), about 300 tokens at most:
- **Decisions:** one line each.
- **Locked:** what later steps must not undo. Each step doc says what its locks are.
- **Open items:** passed forward, including review items still failing after two rounds.
- **Render and readout:** the latest render's version and the numbers of this step's checks.

## Open issues for the build

1. **Rule room has first values, not tested optima.** They are stated per step ("Rule room" above and in each step doc) and derived in [docs/v2/control-run1-analysis.md](../v2/control-run1-analysis.md). Four of the twelve are hand-tuned (Brief, Harmony, Detail, Holistic pass), because the control fixed those steps completely or never ran them, and two more (Palette, Groove) move away from the control's share by inference. The control varied the model and not the room (one run per model, one genre), so no value is shown to be better than its neighbours. Revise them after control run 2 (the same brief through the v2 workflow). The same analysis lists the checks that collided with fixed items in the control (`coherence.two_songs`, `events.drought_bars`, `master.eq_at_limit` at 31.5 Hz): the `jazz_swing_combo` config has to settle those before run 2.
2. **Thresholds are mostly hand-tuned.** The calibrated ones are those v1 calibrated on the owner's verdicts (seams, coherence, events, loops, ring, tension: [SOURCES.md](SOURCES.md) S22, S23) and those of the first calibration run below. Every other note-level check (`melody.*`, `parts.*`, `performance.*`) still needs one before it is set to `error`; the tables propose `warn` where the risk of a false alarm is highest.

   **Calibration run 1 (2026-12-01).** The note-level checks were run on the twelve sessions whose `project.json` is in the working tree (016-023, published and approved by ear; 024-027, the control, which the owner ranked 024 < 025 < 026 < 027), each cut into layers with `layers.split`. No audio was rendered. A v1 project has no Melody/Performance split, no theme, `passing` or `given` marks, and counts arps and solos as lead, so a fail there is evidence only where the cause is clear. `engine/checks/base.json` records each result in the check's `source`.

   | Result | Checks |
   |---|---|
   | **Changed by the measurement** | `form.bar_counts` (per-section multiples of 4 failed 8 of 12: now groups of up to three sections and a free ending, 12 of 12 pass); `groove.roll_rate` (clap stays an error; three published tracks roll a snare faster: a warn); `performance.velocity_shape` (range 0.15 to 0.05; the correlation over the whole line); `performance.timing_feel` (the "or a declared placement" of its rule was not implemented, so two of the three best control runs failed); `parts.lead_clearance` (0.10 to 0.20) and `parts.voice_motion` (2.5 to 3.5), both of which failed the best-ranked runs; `palette.roles_declared` (roles outside the genre's own map failed 5 of 12: a warn) |
   | **Supported as they are** (the value separates the weakest control run from the better ones, or no approved track falls outside it) | `performance.breath` 10 s (121.9 s, 16.8 s against 6.6 s, 4.6 s); `performance.timing_feel` autocorrelation 0.2 (0.08 against 0.60-0.81); `groove.humanize_structure` 0.2 (0.01-0.09 against 0.27-0.87); `performance.long_note_motion` 60% (15% against 100%); `parts.low_interval_limit` (15 cases against 0); `melody.chord_fit` 70% (all at 73-97%); `melody.motif_recurrence` 40% (all at 60-100%); `groove.microtiming_range` (largest SD 7.9 ms, largest deviation 14.7 ms); `mix.eq_extreme` 6 dB (11 of 12 at 5 dB or less) |
   | **Measured, not settled: still hand-tuned** | `melody.phrase_rests` 8 bars (the control runs sit at 8.0, 8.0, 7.9, 2.4, so it does not separate them, and four published v1 tracks exceed it); `melody.interval_profile` 50% steps (the control runs measure 40-46% with their solos counted); `melody.range` span 19 (the best control run spans 21); `melody.leap_recovery` (7 of 10 pass); `groove.syncopation_index` (5 of 12 measure exactly 0); `bass.follows_chart` (control runs 0.83-1.0, three published tracks 0.19-0.41, cause not traced); `performance.ornament_density` |
   | **Not measurable on v1 sessions** | `melody.climax` (no theme marks); `parts.chart_fidelity` (no `passing` marks: all 9 measurable sessions fall under 0.95); `melody.given_intact`, `performance.melody_intact`; every `harmony.*` check on charts (v1 has none); every check that needs a render (not rendered in this run); sessions 010 and 012 (their projects are not in the working tree; not pulled) |

   Four tracks ranked once by one listener, and eight approved ones, are a small sample: "calibrated" here means "no longer contradicts what was measured", not "optimal".
3. **Override syntax and rule-line format** above are proposals for the docs lint, not agreed formats.
4. **The Performance layer's schema** decides what several `performance.*` checks can read (per-note timing offsets, velocities, articulation marks, curves). The checks are specified against the performed events (`studio.performed`), which exist today.
