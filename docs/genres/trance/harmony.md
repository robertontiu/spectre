# Trance: Harmony

Genre config for step 3 (Harmony). Read the shared doc [docs/steps/harmony.md](../../steps/harmony.md) first and whole; this file holds only what trance adds or changes. Where the two disagree, this file wins.

Evidence tags as in [docs/steps/README.md](../../steps/README.md): [R] sourced, [M] measured, [S] a practitioner source, [V] verified, [B] a book, [I] inference, hand-tuned (a starting value that moves with the owner's verdicts). An id after the tag (S6) names the source group; the full citations are in this genre's README.

Written inside the Song step.

## The genre's harmony

- **Minor keys**, most often A minor, then D, F, G, B and E minor [R S3] [S S1]. Spectre's trance tracks have also used modes: F minor with major lifts, F♯ Phrygian, E Dorian [R S13].
- **Progressions:** i-VI-III-VII (Am-F-C-G) is the uplifting workhorse. Others: i-VI-i-V with a major V (Am-F-Am-E) for the emotional cadence, i-iv-VII-III (Am-Dm-G-C), and VI-III-VII-i (F-C-G-Am) for the breakdown uplift [S S3].
- **Lift:** major chords carry the joy; the balance of major and minor sets how happy or sad a progression feels. Suspended chords resolving (Esus4 to E, sus2 colour on the VI) give the yearning-then-arriving feeling. Changing key by 3 or 5 semitones after a long build gives a new direction [S S3].
- **Complexity sweet spot:** when fans rated generated uplifting-trance progressions, enjoyment rose with harmonic complexity up to a point, then fell; very simple progressions were disliked; "awkward" changes kill the dancefloor [S S3, S4].
- **Harmonic rhythm:** one chord per bar or per two bars, in a loop of 4 or 8 bars, inside 16-bar blocks [S S1]; hand-tuned.

## Shared rules, configured

| Shared rule | Value here | Source |
|---|---|---|
| harmony.general.R4 `harmony.rhythm` | changes on the downbeat; at most 1 change per bar | hand-tuned from the engine recipe and the cited progressions |
| harmony.general.R5 phrase unit | 8 bars (chord loops of 4 or 8 bars) | [S S1] |
| harmony.general.R6 `melody.chord_fit` | 70% (shared default); allowed tensions: 9 on minor and major chords, sus2 and sus4 | [R S3]; values hand-tuned |

## Rules

- **harmony.trance.R1** [tool] Each section form's chord loop is 4 or 8 bars long and repeats whole inside its section. *Check:* `harmony.phrase_grid` (unit 4; loop length 4 or 8). *Source:* [S S3, S1]; hand-tuned.
- **harmony.trance.R2** [judge] The lift is planned: the ledger names where the harmony turns toward light (a major chord arriving, a suspension resolving, a borrowed colour, a prepared key change of 3 or 5 semitones) and the chart has it there; or the ledger says the brief wants no lift and gives the brief's feeling as the reason. *Source:* [S S4, S10]; hand-tuned.
- **harmony.trance.R3** [guide] Use one unexpected chord colour (sus, add9, a borrowed chord) against a progression the listener can predict. *Source:* [S S10, S3]; hand-tuned.
- **harmony.trance.R4** [guide] In the `progressive` strand let the harmony move under an unchanging ostinato: the same five notes read differently over each chord. *Source:* [R S13, S10]; hand-tuned.
- **harmony.trance.R5** [guide] Keep the root motion where the bass can play it between the kicks: the bass follows the chart's roots. *Source:* [R S1].

## Rule room

**Fixed 50% / free 50%**, as shared (hand-tuned). Fixed: a short chord loop, a planned lift. Free: the key, the progression, the colour. First value; derivation of the shared values: [control-run1-analysis.md](../../v2/control-run1-analysis.md).

## Checks needed

| Check id | What it measures here | Value, severity | Threshold source | Rules |
|---|---|---|---|---|
| `harmony.phrase_grid` | chord loop length per section form | 4 or 8 bars; warn | [S S3]; hand-tuned | R1 |
| `harmony.rhythm` | shared | downbeats; at most 1 change per bar; error and warn | hand-tuned | harmony.general.R4 |
