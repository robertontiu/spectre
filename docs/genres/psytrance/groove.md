# Psytrance: Groove

Genre config for step 5 (Groove). Read the shared doc [docs/steps/groove.md](../../steps/groove.md) first and whole; this file holds only what psytrance adds or changes. Where the two disagree, this file wins.

Evidence: [reference.md](reference.md) is the v1 brief carried whole; sections are cited by title. Labels: [V] [B] [R] [I] and hand-tuned as in [docs/steps/README.md](../../steps/README.md); [M] measured, [S] a named source, [H] hand-tuned are the v1 brief's own labels, kept where a value is carried over.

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

[R: reference.md 1 (shared core 1-2), 2 (Bass, Bass envelope), 3 (hats row), 8] [S: bonedo.de 1; Native Instruments community for the velocity].

No swing: "machine-tight is the style". A swung groove reads as house [R: reference.md 1, 3]. The kick and bass never overlap, so the bass needs no sidechain; a light, fast duck on the sub only if they do [R: reference.md 2, Sidechain] [S: Computer Music; Gearspace].

## Shared rules, configured

| Shared rule | Value here | Source |
|---|---|---|
| groove.general.R1 feel ranges | every voice: swing 0.5, placement 0. Humanize: none on kick and bass; at most 1 ms on hats and percussion | [R: reference.md 1 (shared core 1); 3, Characteristic imperfection (`humanize_ms` 0 on kick and bass, 1 on hats)] [S] |
| groove.general.R2 microtiming | SD at most 1 ms on every voice | as above |
| groove.general.R3 `groove.humanize_structure` | off: nothing is humanized beyond 1 ms | as above |
| groove.general.R4 velocity levels | kick, snare, clap declared mechanical; the bass has two levels by design (R3 below); hats need 3 levels | hand-tuned |
| groove.general.R5 syncopation band | reported only: the interlock is the genre | hand-tuned |
| groove.general.R9 `bass.follows_chart` | 80% (shared); `fullon` 60%: its bass moves across notes and octaves | [R: reference.md 2, Bass] [S]; values hand-tuned |
| groove.general.R10 `loops.run_bars` | 12 bars (DJ genre); DJ intro and outro reported, not flagged | [R: PRODUCTION.md 4c, calibrated on session 020 v035: seven loop runs of 16-21 bars, 45% of the bars, heard by the owner as "a lot of repetition"] |

## Rules

- **groove.psytrance.R1** [tool] A kick on every beat of every bar in which the kick plays. *Check:* `groove.four_on_floor`. *Source:* [R: reference.md 1, shared core 1] [S].
- **groove.psytrance.R2** [tool] Kick and bass interlock: the bass has no onset on the beat, and it fills 16ths the kick leaves (K-B-B-B, an offbeat, or the strand's variant). *Check:* `groove.kick_slot_clear`. *Source:* [R: reference.md 1, shared core 2] [S].
- **groove.psytrance.R3** [tool] In a K-B-B-B roll the first bass note after each kick is softer than the other two: 0.7 to 0.9 of their velocity. *Check:* `groove.bass_roll_accent` (new). *Source:* [R: reference.md 2, Bass envelope (velocity 80 against 100); 8 (recipe 0.78)] [S]; the window is hand-tuned.
- **groove.psytrance.R4** [tool] No swing and one tempo: every voice has swing 0.5, and the tempo is one value for the track. *Check:* `groove.feel_declared`; `groove.tempo_constant`. *Source:* [R: reference.md 1, shared core 1; 3 ("a swung groove (house)" is wrong)] [S].
- **groove.psytrance.R5** [guide] The pulse voice is the kick; the answering voice is the bass roll. The open hat between the kicks doubles the answer on top. *Source:* [R: reference.md 3, hats row].
- **groove.psytrance.R6** [guide] Vary by the 16-bar block: a hat pattern change, a percussion entry, a bass note that moves in the last bar. Something enters or leaves every 4-8 bars. *Source:* [R: reference.md 1, shared core 5 (Wikipedia: "new layers every four to eight bars")] [S].
- **groove.psytrance.R7** [guide] Use ethnic percussion or a jaw harp as an accent in a break or a turn, not as a loop under the roll. *Source:* [I], from the librarian's roles for this genre (docs/v2/instrument-research.md); the v1 brief names tribal chants and triplet basses for tribal psy only.

## Rule room

**Fixed 50% / free 50%**, as shared (inferred). Fixed: four on the floor, the interlock, the softer first note, no swing, one tempo. Free: the bass variant, the percussion, the hats. First value; derivation of the shared values: [control-run1-analysis.md](../../v2/control-run1-analysis.md).

## Checks needed

| Check id | What it measures here | Value, severity | Threshold source | Rules |
|---|---|---|---|---|
| `groove.four_on_floor` | onsets on all four quarters in every bar with a kick | error | reference.md 1 [S] | R1 |
| `groove.kick_slot_clear` | bass onsets coinciding with kick onsets | none; error | reference.md 1 [S] | R2 |
| `groove.bass_roll_accent` | velocity of the first bass note after each kick over the mean of the next two | 0.7-0.9; warn; only for K-B-B-B patterns | reference.md 2, 8 [S]; window hand-tuned | R3 |
| `groove.feel_declared` | configured: swing 0.5 on every voice; humanize limits above | error | reference.md 1, 3 [S] | R4 |
| `groove.tempo_constant` | distinct tempo values in the groove and form layers | 1; error | reference.md 1 (long DJ tracks) [S]; the rule is [I] | R4; form.psytrance.R5 |

## Sources

- [R] reference.md sections 1, 2, 3, 8; docs/PRODUCTION.md 4c.
