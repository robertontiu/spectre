# Techno: Performance

Replaces: docs/steps/performance.md

Genre config for step 8 (Performance). It **replaces** the shared doc: no `performance.general` rule applies to techno, and [review/performance.md](review/performance.md) replaces the shared reviewer doc. Why: the shared doc is about phrasing a lead line (dynamics arcs, timing against the grid, ornaments, breath). Techno keeps the grid and performs the sound: its expression is the automation ride. The step runs merged with Detail as one agent ([workflow.md](workflow.md)).

Evidence tags as in [docs/steps/README.md](../../steps/README.md) "Sources": [V] verified, [B] a book, [R] sourced or measured (the source is named), [I] inference, hand-tuned (a starting value that moves with the owner's verdicts). An id after the tag ([R S6]) names the source group in this genre's README "Sources".

## What the step owns

- **Writes:** the `performance` layer: the rides (a parameter of a sound moving over 8-64 bars: cutoff, resonance, envelope amount, decay, drive, send and return levels, the rumble's low-pass and gain), and the per-note marks of the hook (accent, slide, ghost) where it is an acid line or a riff.
- **Reads:** everything, above all the form's energy levels and seam declarations, and the palette's declared moving parameters.
- **Does not:** change a note of the hook (queue Loop), move any rhythm voice in time (the groove's feel is locked), add transition devices (the `detail` layer, written by the same agent in this workflow), or set static levels (Mix).

## How to work

1. **List the sounds that can move** (the hook, the rumble, the hats' decay, one return) and give each a direction per section from the form's energy curve.
2. **Write rides as long gestures.** Acid cutoff, resonance and envelope amount are automated over 8 to 16 bars; send and wet levels move inside an 8-bar loop [R S5, S6]. Producers record these as live takes, such as opening the hi-hat voice's decay and filter by hand [V S14]. In the engine a ramp is written per section: split a long ride so each section starts where the last one ended [R S10].
3. **Mark the hook.** An acid line needs accents, slides and ghost notes; a 303 slide that overshoots is the idiom [R S3, S5, S6, S7].
4. **Keep promises.** A ride that opens for bars and is then snapped shut at a downbeat, at the same loudness, was heard as forced [R S12].
5. **Use the edge once.** The hook at the edge of self-oscillation, the rumble at its most distorted: at the form's peak, not before [R S11, S9]; hand-tuned.

## Rules

- **performance.techno.R1** [tool] The sound moves: in every 16-bar stretch of the main sections, at least one declared parameter of the hook or the sub source changes by at least the threshold (cutoff half an octave; any other parameter 10% of its range). *Check:* `performance.ride_coverage` (new). *Source:* [R S5, S6]; thresholds hand-tuned.
- **performance.techno.R2** [tool] The grid is kept: the performance layer holds no timing offset for `kick`, `sub`, `clap` or `hats` voices. *Check:* `performance.grid_locked` (new). *Source:* [R S6, S7; docs/steps/performance.md R23].
- **performance.techno.R3** [tool] An acid or riff hook carries at least two kinds of mark among accent, slide, ghost and plain. *Check:* `performance.articulation_variety` (on marks). *Source:* [R S3, S5]; the minimum share of 10% per kind is the shared hand-tuned default.
- **performance.techno.R4** [tool] The hook's notes are unchanged: with marks removed, the performed hook equals the `melody` layer. *Check:* `performance.melody_intact`. *Source:* [R S13].
- **performance.techno.R5** [tool] In `vocal_ready` mode no `lead` track sounds and the guide export exists. *Check:* `performance.vocal_ready`. *Source:* [R S13].
- **performance.techno.R6** [judge] Every ride has a direction that agrees with the form: the ledger lists each ride (sound, parameter, bars, from and to), rides rise or open into sections the form declares as higher in energy and close into lower ones, and a ride that reverses within two bars of a section line is named as a deliberate cut. *Source:* [R S12].
- **performance.techno.R7** [judge] The expressive cues point the way the brief does: the ledger states the track's character in terms of the rides (how open, how resonant, how distorted, how fast they move), the numbers agree with those words, and the words do not describe one of the brief's wrong feelings. *Source:* [B docs/steps/performance.md R12]; [R S11].
- **performance.techno.R8** [guide] Keep the grid and perform the sound: long rides, accents, slides, drift. *Source:* [R S12].
- **performance.techno.R9** [guide] Fury, drive or depth is placed, not constant: distortion and resonance rise layer by layer and section by section. Everything distorted all the time is the wrong feeling. *Source:* [R S11]; hand-tuned.
- **performance.techno.R10** [guide] One ugly thing, taught early and brought back, reads as character: a slide that overshoots, a filter that opens too far once. *Source:* [R S12, S6, S7].

## Rule room

**Fixed 25% / free 75%**, as shared (tested). Fixed: something moves every 16 bars, the grid stays, the hook's notes stay, rides agree with the form. Free: which sounds move, how far, how fast; all marks. First value; derivation of the shared values: [control-run1-analysis.md](../../v2/control-run1-analysis.md).

## Ledger block (additions)

Decisions: each ride in one line (sound, parameter, bars, from, to). Locked: the rides' end states at each section line (Mix must not flatten them). Open items: rides that need a section split or an extra bar (queue Form).

## Checks needed

| Check id | What it measures here | Value, severity | Threshold source | Rules |
|---|---|---|---|---|
| `performance.ride_coverage` | per 16-bar window of the main sections: the largest change of any declared parameter of the hook and the sub source | cutoff at least 0.5 octave, or another parameter at least 10% of its range; error | [R S5, S6]; thresholds hand-tuned | R1 |
| `performance.grid_locked` | timing offsets on kick, sub, clap, hats voices in the performance layer | none; error | [R S6, S7] | R2 |
| `performance.articulation_variety` | kinds of mark on the hook's notes | two kinds with at least 10% each; warn; only for acid and riff hooks | [R S5]; share hand-tuned | R3 |
| `performance.melody_intact` | shared | 100%; error | [R S13] | R4 |
| `performance.vocal_ready` | shared | error (`vocal_ready` only) | [R S13] | R5 |
| `seams.carried_jump` | shared (Detail): a carried sound's automated filter or gain at a boundary | 1 octave; 6 dB; warn | [R S12] | R6 (context for the reviewer) |
