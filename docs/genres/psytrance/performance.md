# Psytrance: Performance

Replaces: docs/steps/performance.md

Genre config for step 8 (Performance). It **replaces** the shared doc: no `performance.general` rule applies to psytrance, and [review/performance.md](review/performance.md) replaces the shared reviewer doc. Why: the shared doc is about phrasing a lead line against the grid (dynamics arcs, placement, ornaments, breath). Psytrance keeps the grid machine-tight; its expression is the modulation of the lead sounds, and the workflow research puts it inside Detail. The step runs merged with Detail as one agent ([workflow.md](workflow.md)).

Evidence: [reference.md](reference.md) is the v1 brief carried whole; sections are cited by title. Labels: [V] [B] [R] [I] and hand-tuned as in [docs/steps/README.md](../../steps/README.md); [M] measured, [S] a named source, [H] hand-tuned are the v1 brief's own labels, kept where a value is carried over.

## What the step owns

- **Writes:** the `performance` layer: the movement of the conversing voices (acid cutoff and envelope amount, FM index, filter and gate patterns, pitch sweeps of a lead), per section and per phrase, and the per-note marks of an acid line (accent, slide).
- **Reads:** the motifs and the theme, the palette's declared parameters, the form's energy levels, the Melody step's open items (it lists what movement each line needs).
- **Does not:** change a note (queue Melody), move anything in time (the grid is locked for every voice), add transition devices (the `detail` layer, same agent), set static levels (Mix).

## How to work

1. **Give each voice of the conversation its own movement**, so the answer is heard as a different speaker: one opens while the other closes.
2. **Let a filter open across a section** (the drive's standard move) and reset at the block line [R: reference.md 4, Drive 1].
3. **Mark the acid**: accents and slides; the engine automates `cutoff` and `env_mod` per section [R: reference.md 8].
4. **In the breakdown, state the theme plainly**; in the build, filter its last bars up into the cliff [R: reference.md 4, Build 2].
5. **Automation is used mainly in build-ups** (pitch and filter moves on kick and bass too) [V: bonedo.de Crashkurs 4]: those are the `detail` layer's; keep the two layers' rides consistent.

## Rules

- **performance.psytrance.R1** [tool] The leads move: in every 16-bar block of a drive or drop, at least one declared parameter of a sounding lead voice changes by at least the threshold (cutoff half an octave; another parameter 10% of its range). *Check:* `performance.ride_coverage`. *Source:* [R: reference.md 2, Leads; 4 ("a filter opens across the section"); 8] [S]; thresholds hand-tuned.
- **performance.psytrance.R2** [tool] The grid is kept: the performance layer holds no timing offset over 1 ms for any voice. *Check:* `performance.grid_locked`. *Source:* [R: reference.md 1, shared core 1; 3, Characteristic imperfection ("grid-tight timing is right")] [S].
- **performance.psytrance.R3** [tool] An acid line carries at least two kinds of mark among accent, slide and plain. *Check:* `performance.articulation_variety` (on marks). *Source:* [R: reference.md 2, Leads ("303 lines with accents and slides")] [S]; the 10% share is the shared hand-tuned default.
- **performance.psytrance.R4** [tool] The notes are unchanged: with marks removed, each performed voice equals the `melody` layer; a `given` tune exactly. *Check:* `performance.melody_intact`. *Source:* [R: V2 section 5 (locks); LESSONS.md session 021].
- **performance.psytrance.R5** [tool] In `vocal_ready` mode no `lead` track sounds in the breakdown's vocal window and the guide export exists. *Check:* `performance.vocal_ready`. *Source:* [R: V2 sections 9, 12].
- **performance.psytrance.R6** [judge] Every ride has a direction that agrees with the form: the ledger lists each ride (voice, parameter, bars, from and to); rides open into sections of higher declared energy and close into lower ones; a ride that reverses within two bars of a section line is named as a deliberate cut. *Source:* [R: PRODUCTION.md 4b (a change that moves away from where the next section lands, then swaps, reads as forced)].
- **performance.psytrance.R7** [judge] The conversation is audible in the movement: for each pair of voices the Melody ledger names as call and answer, their rides differ (opposite directions, different parameters, or different rates). *Source:* [R: reference.md 1, shared core 4].
- **performance.psytrance.R8** [guide] Keep the grid and perform the sound. *Source:* [R: PRODUCTION.md 4, point 4].
- **performance.psytrance.R9** [guide] Fast modulation is a colour, slow modulation is form: an FM index moving at note rate is the squelch; the same index rising over 16 bars is the build. *Source:* [R: reference.md 8 (`fmgrowl`: `mod` on `index` at note rates)]; the distinction is [I].

## Rule room

**Fixed 25% / free 75%**, as shared (tested). Fixed: the leads move every block, the grid stays, the notes stay, rides agree with the form. Free: which parameters, how far, how fast. First value; derivation of the shared values: [control-run1-analysis.md](../../v2/control-run1-analysis.md).

## Ledger block (additions)

Decisions: each ride in one line. Locked: the rides' end states at each section line. Open items: a ride that needs a bar or a block split (queue Form).

## Checks needed

| Check id | What it measures here | Value, severity | Threshold source | Rules |
|---|---|---|---|---|
| `performance.ride_coverage` | per 16-bar block of drive and drop sections: the largest change of any declared parameter of a sounding lead voice | cutoff at least 0.5 octave, or another parameter at least 10% of its range; error | reference.md 4 [S]; thresholds hand-tuned | R1 |
| `performance.grid_locked` | timing offsets on any voice in the performance layer | at most 1 ms; error | reference.md 1, 3 [S] | R2 |
| `performance.articulation_variety` | kinds of mark on acid lines | two kinds with at least 10% each; warn | reference.md 2; share hand-tuned | R3 |
| `performance.melody_intact` | shared | 100%; error | V2 section 5 | R4 |
| `performance.vocal_ready` | shared | error (`vocal_ready` only) | V2 9, 12 | R5 |

## Sources

- [V] bonedo.de Crashkurs 4 (as in loop.md). [R] reference.md sections 1-4, 8; docs/PRODUCTION.md 4, 4b; docs/steps/performance.md (R8, R10, R23 are restated here).
