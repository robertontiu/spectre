# Psytrance: Harmony

Genre config for step 3 (Harmony). Read the shared doc [docs/steps/harmony.md](../../steps/harmony.md) first and whole; this file holds only what psytrance adds or changes. Where the two disagree, this file wins.

Evidence tags as in [docs/steps/README.md](../../steps/README.md): [R] sourced, [M] measured, [S] a practitioner source, [V] verified, [B] a book, [I] inference, hand-tuned (a starting value that moves with the owner's verdicts). An id after the tag (S6) names the source group; the full citations are in this genre's README.

Nearly skipped, and written inside the Loop step. The `harmony` layer is one line: the root (the note the kick is tuned to and the bass rolls on) and the mode, minor or modal (Dorian, Phrygian) [R S1, S10]; hand-tuned.

The one place with chords is the **big breakdown**, where festival and full-on tracks state a theme over pads [R S2, S4, S1, S5]. The layer may hold one extra section form for it: a pedal on the root or a short progression over it. It is written by the Loop step as a pedal; if the Melody step's theme wants other chords, it queues this layer (the loop-back M → H; one line changes).

## Shared rules, configured

| Shared rule | Value here | Source |
|---|---|---|
| harmony.general.R4 `harmony.rhythm` | 0 changes per bar outside the breakdown's section form; there at most 1 per 2 bars | hand-tuned |
| harmony.general.R5 phrase unit | 8 bars | [R S1, S2]; unit hand-tuned |
| harmony.general.R6 `melody.chord_fit` | allowed tones: every tone of the declared mode; 70% | hand-tuned |

## Shared rules, overridden

- harmony.general.R9: off outside the breakdown's section form. Reason: a one-root chart has its home by definition; harmony.psytrance.R1 replaces it.
- harmony.general.R10: off outside the breakdown's section form. Reason: the drive has no cadences; phrase ends are marked by the groove and by the cliff (detail.md).

## Rules

- **harmony.psytrance.R1** [tool] The chart declares one root and one mode for the whole track; only a section form named for the breakdown may hold more than one chord, and it keeps the root as its pedal or its first and last chord. *Check:* `harmony.chart_complete`; `harmony.rhythm`. *Source:* [S S1, S10]; hand-tuned.
- **harmony.psytrance.R2** [tool] The root is the kick's note and the bass's note. *Check:* `palette.kick_tuning`; `bass.follows_chart`. *Source:* [S S1, S10].
- **harmony.psytrance.R3** [guide] Colour comes from the mode's characteristic note in the leads (the ♭2 of Phrygian, the raised 6 of Dorian), not from chord changes. *Source:* [I]; [R S11] names the modes.

## Rule room

**Fixed 50% / free 50%**, as shared (hand-tuned). Fixed: one root, one mode, the kick and bass on the root. Free: which mode; the breakdown's chords. First value; derivation of the shared values: [control-run1-analysis.md](../../v2/control-run1-analysis.md).

## Checks needed

| Check id | What it measures here | Value, severity | Threshold source | Rules |
|---|---|---|---|---|
| `harmony.chart_complete` | shared; a drone entry per section form passes | error | V2 2.1 | R1 |
| `harmony.rhythm` | changes per bar | 0 (breakdown form: at most 1 per 2 bars); error | hand-tuned | R1 |
| `palette.kick_tuning` | see palette.md | error | [R S1, S10] | R2 |
| `bass.follows_chart` | shared; the bass on the root | 80% (`fullon` 60%); warn | hand-tuned | R2 |
