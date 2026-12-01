# Trance: Harmony

Genre config for step 3 (Harmony). Read the shared doc [docs/steps/harmony.md](../../steps/harmony.md) first and whole; this file holds only what trance adds or changes. Where the two disagree, this file wins.

Evidence: [reference.md](reference.md) is the v1 brief carried whole; sections are cited by title. Labels: [V] [B] [R] [I] and hand-tuned as in [docs/steps/README.md](../../steps/README.md); [M] measured, [S] a named source, [H] hand-tuned are the v1 brief's own labels, kept where a value is carried over.

Written inside the Song step.

## The genre's harmony

- **Minor keys**, most often A minor, then D, F, G, B and E minor [R: reference.md "Harmony"] [S: BeatKey]. Spectre's trance tracks have also used modes: F minor with major lifts (007), F♯ Phrygian (013), E Dorian (016) [R: LESSONS.md].
- **Progressions:** i-VI-III-VII (Am-F-C-G) is the uplifting workhorse. Others: i-VI-i-V with a major V (Am-F-Am-E) for the emotional cadence, i-iv-VII-III (Am-Dm-G-C), and VI-III-VII-i (F-C-G-Am) for the breakdown uplift [R: reference.md "Harmony"] [S].
- **Lift:** major chords carry the joy; the balance of major and minor sets how happy or sad a progression feels. Suspended chords resolving (Esus4 to E, sus2 colour on the VI) give the yearning-then-arriving feeling. Changing key by 3 or 5 semitones after a long build gives a new direction [R: same] [S].
- **Complexity sweet spot:** when fans rated generated uplifting-trance progressions, enjoyment rose with harmonic complexity up to a point, then fell; very simple progressions were disliked; "awkward" changes kill the dancefloor [R: reference.md "Harmony" (DJ Mag: Herremans)] [S].
- **Harmonic rhythm:** one chord per bar or per two bars, in a loop of 4 or 8 bars, inside 16-bar blocks [R: reference.md "Bass" (engine example `Am:16 F:16 C:16 G:16`); "Configuration", Rate of change] [S, H].

## Shared rules, configured

| Shared rule | Value here | Source |
|---|---|---|
| harmony.general.R4 `harmony.rhythm` | changes on the downbeat; at most 1 change per bar | hand-tuned from the engine recipe and the cited progressions |
| harmony.general.R5 phrase unit | 8 bars (chord loops of 4 or 8 bars) | [R: reference.md "Configuration", Rate of change (16-bar blocks)] [S] |
| harmony.general.R6 `melody.chord_fit` | 70% (shared default); allowed tensions: 9 on minor and major chords, sus2 and sus4 | [R: reference.md "Harmony" (sus colours)]; values hand-tuned |

## Rules

- **harmony.trance.R1** [tool] Each section form's chord loop is 4 or 8 bars long and repeats whole inside its section. *Check:* `harmony.phrase_grid` (unit 4; loop length 4 or 8). *Source:* [R: reference.md "Harmony"; "Configuration"] [S, H].
- **harmony.trance.R2** [judge] The lift is planned: the ledger names where the harmony turns toward light (a major chord arriving, a suspension resolving, a borrowed colour, a prepared key change of 3 or 5 semitones) and the chart has it there; or the ledger says the brief wants no lift and gives the brief's feeling as the reason. *Source:* [R: reference.md "Ecstasy and euphoria" (the breakdown's turn from minor weight to a major lift is the shared moment); "Nearest wrong feelings" (sad trance: "the lift has to arrive")] [S, H].
- **harmony.trance.R3** [guide] Use one unexpected chord colour (sus, add9, a borrowed chord) against a progression the listener can predict. *Source:* [R: reference.md "Nearest wrong feelings", Cheesy; "Harmony", Complexity sweet spot] [S, H].
- **harmony.trance.R4** [guide] In the `progressive` strand let the harmony move under an unchanging ostinato: the same five notes read differently over each chord. *Source:* [R: LESSONS.md session 016 (a Cmaj7 as Lydian light over the same five notes); reference.md H] [H].
- **harmony.trance.R5** [guide] Keep the root motion where the bass can play it between the kicks: the bass follows the chart's roots. *Source:* [R: reference.md "Bass" (`"voicing": "root"`)].

## Rule room

**Fixed 50% / free 50%**, as shared (hand-tuned). Fixed: a short chord loop, a planned lift. Free: the key, the progression, the colour. First value; derivation of the shared values: [control-run1-analysis.md](../../v2/control-run1-analysis.md).

## Checks needed

| Check id | What it measures here | Value, severity | Threshold source | Rules |
|---|---|---|---|---|
| `harmony.phrase_grid` | chord loop length per section form | 4 or 8 bars; warn | reference.md "Harmony"; hand-tuned | R1 |
| `harmony.rhythm` | shared | downbeats; at most 1 change per bar; error and warn | hand-tuned | harmony.general.R4 |

## Sources

- [R] reference.md "Harmony", "Ecstasy and euphoria", "Nearest wrong feelings", H; docs/LESSONS.md sessions 007, 013, 016.
