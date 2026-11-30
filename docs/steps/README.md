# The shared step library

General craft for each step of the v2 workflow ([docs/V2.md](../V2.md) 2.1), independent of genre. A step agent reads its step doc here **whole**, then its genre's config for the same step (`docs/genres/<genre>/<step>.md`). The reviewer reads only the matching file in [review/](review/).

Status: written 2026-11-30 for the v2 build. Research basis: [docs/v2/producer-workflow.md](../v2/producer-workflow.md), the v1 craft docs ([PRODUCTION.md](../PRODUCTION.md), [CRAFT.md](../CRAFT.md), [LESSONS.md](../LESSONS.md), [MASTERING.md](../MASTERING.md), [voice/MIXING.md](../voice/MIXING.md)) and the sources each step doc lists.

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

A merged step reads its merge doc **and** the docs of every step it merges. The merge doc holds only what the merge adds.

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
| **[R]** | already sourced or measured in this repository (the file is named) |
| **[I]** | inference of the doc's author |
| **hand-tuned** | a number with no source. It is a starting value; move it with each verdict of the owner |

A threshold is usually `hand-tuned` even when the tendency behind it is sourced. Both are stated: "steps dominate melodies [B: Huron]; the 55% floor is hand-tuned".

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
2. **Thresholds are mostly hand-tuned.** The calibrated ones are those v1 calibrated on the owner's verdicts (seams, coherence, events, loops, ring, tension: [PRODUCTION.md](../PRODUCTION.md) 4b, 4c). Every new note-level check (`melody.*`, `parts.*`, `performance.*`) needs a calibration run over published sessions before it is set to `error`; the tables propose `warn` where the risk of a false alarm is highest.
3. **Override syntax and rule-line format** above are proposals for the docs lint, not agreed formats.
4. **The Performance layer's schema** decides what several `performance.*` checks can read (per-note timing offsets, velocities, articulation marks, curves). The checks are specified against the performed events (`studio.performed`), which exist today.
