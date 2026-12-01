# Psytrance: Groove

Genre config for step 5 (Groove). Read the shared doc [docs/steps/groove.md](../../steps/groove.md) first and whole; this file holds only what psytrance adds or changes. Where the two disagree, this file wins.

Evidence tags as in [docs/steps/README.md](../../steps/README.md): [R] sourced, [M] measured, [S] a practitioner source, [V] verified, [B] a book, [I] inference, hand-tuned (a starting value that moves with the owner's verdicts). An id after the tag (S6) names the source group; the full citations are in this genre's README.

Runs inside the Loop step. **The bass lives here** (V2 2.1): kick and bass are one interlocking pattern.

## The grid

| Voice | Pattern | Feel |
|---|---|---|
| kick | every beat | straight, `humanize_ms` 0 |
| bass | the three 16ths after each kick (K-B-B-B), each note a 16th, **the first one softer** so the line rolls (velocity about 80 against 100; the engine recipe uses 0.78) | straight, `humanize_ms` 0 |
| bass variants | full-on: galloping across octaves; progressive: one or two notes, or a single offbeat note between kicks (Hamburg school); tribal psy: triplets; hi-tech: 1/16 or 1/32 rolls with octave jumps | straight |
| closed hat | 16ths | straight, `humanize_ms` at most 1 |
| open hat | the offbeat, between the kicks | straight |
| snare, clap | 2 and 4 (a 909 snare, a clap and a stereo snare layered) | straight |
| ride | as drive in the drops | straight |
| crash | 16-bar boundaries | |

[S S1, S4].

No swing: machine-tight is the style. A swung groove reads as house [R S1, S2, S10]. The kick and bass never overlap, so the bass needs no sidechain; a light, fast duck on the sub only if they do [S S4].

## Shared rules, configured

| Shared rule | Value here | Source |
|---|---|---|
| groove.general.R1 feel ranges | every voice: swing 0.5, placement 0. Humanize: none on kick and bass; at most 1 ms on hats and percussion | [S S1, S2] |
| groove.general.R2 microtiming | SD at most 1 ms on every voice | as above |
| groove.general.R3 `groove.humanize_structure` | off: nothing is humanized beyond 1 ms | as above |
| groove.general.R4 velocity levels | kick, snare, clap declared mechanical; the bass has two levels by design (R3 below); hats need 3 levels | hand-tuned |
| groove.general.R5 syncopation band | reported only: the interlock is the genre | hand-tuned |
| groove.general.R9 `bass.follows_chart` | 80% (shared); `fullon` 60%: its bass moves across notes and octaves | [S S2, S4]; values hand-tuned |
| groove.general.R10 `loops.run_bars` | 12 bars (DJ genre); DJ intro and outro reported, not flagged | [R S9] |

## Rules

- **groove.psytrance.R1** [tool] A kick on every beat of every bar in which the kick plays. *Check:* `groove.four_on_floor`. *Source:* [S S1, S2].
- **groove.psytrance.R2** [tool] Kick and bass interlock: the bass has no onset on the beat, and it fills 16ths the kick leaves (K-B-B-B, an offbeat, or the strand's variant). *Check:* `groove.kick_slot_clear`. *Source:* [S S1, S2].
- **groove.psytrance.R3** [tool] In a K-B-B-B roll the first bass note after each kick is softer than the other two: 0.7 to 0.9 of their velocity. *Check:* `groove.bass_roll_accent` (new). *Source:* [S S2, S4]; the window is hand-tuned.
- **groove.psytrance.R4** [tool] No swing and one tempo: every voice has swing 0.5, and the tempo is one value for the track. *Check:* `groove.feel_declared`; `groove.tempo_constant`. *Source:* [S S1, S2].
- **groove.psytrance.R5** [guide] The pulse voice is the kick; the answering voice is the bass roll. The open hat between the kicks doubles the answer on top. *Source:* [R S1, S10].
- **groove.psytrance.R6** [guide] Vary by the 16-bar block: a hat pattern change, a percussion entry, a bass note that moves in the last bar. Something enters or leaves every 4-8 bars. *Source:* [S S1, S2].
- **groove.psytrance.R7** [guide] Use ethnic percussion or a jaw harp as an accent in a break or a turn, not as a loop under the roll. *Source:* [I] from the instrument roles [R S13]; the research names tribal chants and triplet basses for tribal psy only [S S2].

## Rule room

**Fixed 50% / free 50%**, as shared (inferred). Fixed: four on the floor, the interlock, the softer first note, no swing, one tempo. Free: the bass variant, the percussion, the hats. First value; derivation of the shared values: [control-run1-analysis.md](../../v2/control-run1-analysis.md).

## Checks needed

| Check id | What it measures here | Value, severity | Threshold source | Rules |
|---|---|---|---|---|
| `groove.four_on_floor` | onsets on all four quarters in every bar with a kick | error | [S S1, S2] | R1 |
| `groove.kick_slot_clear` | bass onsets coinciding with kick onsets | none; error | [S S1, S2] | R2 |
| `groove.bass_roll_accent` | velocity of the first bass note after each kick over the mean of the next two | 0.7-0.9; warn; only for K-B-B-B patterns | [S S2, S4, S13]; window hand-tuned | R3 |
| `groove.feel_declared` | configured: swing 0.5 on every voice; humanize limits above | error | [S S1, S2, S10] | R4 |
| `groove.tempo_constant` | distinct tempo values in the groove and form layers | 1; error | [S S1, S2] (long DJ tracks); the rule is [I] | R4; form.psytrance.R5 |
