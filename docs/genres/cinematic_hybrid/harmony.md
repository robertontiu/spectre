# Cinematic hybrid: Harmony (genre config)

Adds to [docs/steps/harmony.md](../../steps/harmony.md). Runs inside Song.

## Targets

| Item | Value | Source |
|---|---|---|
| Mode | minor for struggle; the modern idiom spends more time in major or modal major than the choir era: minor share 61% (2001-11), 48% (2012-18), 53% (2019-21); sports themes 30% | catalogue [R: reference.md] |
| Harmonic rhythm | slow: ostinati sit on one or two chords; loops such as i-VI-III-VII | [R: reference.md "Strands"; below] |
| `sounddesign` | static, one pedal note | [R: reference.md "Strands"] |
| Chart per act | each act states its key and mode | [R: reference.md "The shared core" 1] |

## Rules

- **harmony.cinematic_hybrid.R1** [tool] At most one chord change per bar, two in a bar marked as a cadence. *Check:* `harmony.rhythm`. *Source:* ostinati "on one or two chords", harmonically simple writing [R: reference.md "Strands"; producer-workflow.md 6]; the count is hand-tuned; warn.
- **harmony.cinematic_hybrid.R2** [judge] The climax is marked in the chart: at the start of the climax act, or at its last statement of the theme, the chart names an arrival (a turn of mode on the same tonic, a move to the relative major, a named cadence, a key lift with its pivot or common tone), or the ledger states that the climax keeps the harmony and grows by scale alone. *Source:* the climax as "the loudest, densest and highest moment" [R: reference.md "The shared core" 1]; the cadences below (Lehman 2013) [R].
- **harmony.cinematic_hybrid.R3** [guide] The vocabulary: Aeolian minor and modal loops for struggle; the minor-to-major turn on the same tonic for struggle-to-triumph; ♭VI-♭VII-I; the mixed plagal cadence; a chromatic-mediant shift "treated as a new tonic" for wonder. *Source:* [R: below].
- **harmony.cinematic_hybrid.R4** [guide] A key lift is a harmonic event with a pivot or a held common tone, not a gear change before a repeat. Session 018's lift read as harmony once every part turned on the beat and the level held within 1 dB. *Source:* [R: case-ode-relay.md; LESSONS.md session 018]. Shared harmony.general.R11 and R16 carry the floor.
- **harmony.cinematic_hybrid.R5** [guide] Under a given tune, check what a change of mode needs: a theme with no leading tone turns minor by one lowered degree. *Source:* [R: case-ode-relay.md, the minor form of the theme].

## Rule room

**Fixed 50% / free 50%.** The shared value ([docs/steps/README.md](../../steps/README.md) "Rule room"); this config gives no reason to fix more.

## Shared rules, configured

| Rule | Value here | Source |
|---|---|---|
| harmony.general.R4 (`harmony.rhythm`) | R1 | hand-tuned |
| harmony.general.R5 (`harmony.phrase_grid`) | 4 bars | shared default |
| harmony.general.R9 (a home) | a pedal or drone counts as the home in `sounddesign` | [R] |

## Carried from v1

**Harmony** [S]: Aeolian minor and modal loops for struggle; the canonical struggle-to-triumph is the **minor-to-major turn on the same tonic** (Beethoven's 9th itself: D minor to the D major Ode); Hollywood's climactic cadences include the "Picardy-aeolian" ♭VI-♭VII-I (Steiner's *Key Largo*, its "triumphal conclusion"), the mixed plagal cadence with its "transcendent" Romantic associations, and chromatically modulating cadences (the dominant resolving to a chromatic-mediant key, "treated as a new tonic") that Lehman ties to "wonderment" ([Lehman, Hollywood Cadences, MTO 19.4, 2013](https://www.mtosmt.org/issues/mto.13.19.4/mto.13.19.4.lehman.php)); Zimmer's *Man of Steel* I-♭VI-IV with polytonal tension for heroism ([Hooktheory](https://www.hooktheory.com/blog/cinematic-chord-progressions/)). In the catalogue the minor share falls from 61% to 48-53% after 2010 [M]: the modern idiom spends more time in major (or modal major) than the choir era.

## Checks needed

| Check id | What it measures | Value here | Threshold source | Rules |
|---|---|---|---|---|
| `harmony.rhythm` | shared | at most 1 change per bar (2 in marked cadence bars); beats 1 and 3; warn | hand-tuned | R1 |
