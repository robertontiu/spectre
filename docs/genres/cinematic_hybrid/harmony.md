# Cinematic hybrid: Harmony (genre config)

Adds to [docs/steps/harmony.md](../../steps/harmony.md). Runs inside Song. Source ids resolve in the genre's README.

## Targets

| Item | Value | Source |
|---|---|---|
| Mode | minor for struggle; the modern idiom spends more time in major or modal major than the choir era: minor share 61% (2001-11), 48% (2012-18), 53% (2019-21); sports themes 30% | [R M1] |
| Harmonic rhythm | slow: ostinati sit on one or two chords; loops such as i-VI-III-VII | [R S8, S4]; "Harmony" below |
| `sounddesign` | static, one pedal note | [R S4] |
| Chart per act | each act states its key and mode | the shared core 1 (brief.md) |

## Rules

- **harmony.cinematic_hybrid.R1** [tool] At most one chord change per bar, two in a bar marked as a cadence. *Check:* `harmony.rhythm`. *Source:* ostinati on one or two chords, harmonically simple writing [R S8, S22]; the count is hand-tuned; warn.
- **harmony.cinematic_hybrid.R2** [judge] The climax is marked in the chart: at the start of the climax act, or at its last statement of the theme, the chart names an arrival (a turn of mode on the same tonic, a move to the relative major, a named cadence, a key lift with its pivot or common tone), or the ledger states that the climax keeps the harmony and grows by scale alone. *Source:* the shared core 1 [R S1, S2]; the cadences below [R S15].
- **harmony.cinematic_hybrid.R3** [guide] The vocabulary: Aeolian minor and modal loops for struggle; the minor-to-major turn on the same tonic for struggle-to-triumph; ♭VI-♭VII-I; the mixed plagal cadence; a chromatic-mediant shift "treated as a new tonic" for wonder. *Source:* [R S15, S16, M1].
- **harmony.cinematic_hybrid.R4** [guide] A key lift is a harmonic event with a pivot or a held common tone, not a gear change before a repeat. A past track's lift read as harmony once every part turned on the beat and the level held within 1 dB. *Source:* [R M2, S15]. Shared harmony.general.R11 and R16 carry the floor.
- **harmony.cinematic_hybrid.R5** [guide] Under a given tune, check what a change of mode needs: a theme with no leading tone turns minor by one lowered degree. *Source:* [R M5].

## Rule room

**Fixed 50% / free 50%.** The shared value ([docs/steps/README.md](../../steps/README.md) "Rule room"); this config gives no reason to fix more.

## Shared rules, configured

| Rule | Value here | Source |
|---|---|---|
| harmony.general.R4 (`harmony.rhythm`) | R1 | hand-tuned |
| harmony.general.R5 (`harmony.phrase_grid`) | 4 bars | shared default |
| harmony.general.R9 (a home) | a pedal or drone counts as the home in `sounddesign` | [R S4] |

## Harmony

Aeolian minor and modal loops for struggle; the canonical struggle-to-triumph is the **minor-to-major turn on the same tonic** (a symphonic finale's own path from minor to the major theme) [R S15, S21]. Film's climactic cadences include the "Picardy-aeolian" ♭VI-♭VII-I (a triumphal conclusion), the mixed plagal cadence with its "transcendent" Romantic associations, and chromatically modulating cadences (the dominant resolving to a chromatic-mediant key, "treated as a new tonic") tied to "wonderment" [R S15]; I-♭VI-IV with polytonal tension for heroism [R S16]. The minor share falls from 61% to 48-53% after 2010 [R M1]: the modern idiom spends more time in major (or modal major) than the choir era.

## Checks needed

| Check id | What it measures | Value here | Threshold source | Rules |
|---|---|---|---|---|
| `harmony.rhythm` | shared | at most 1 change per bar (2 in marked cadence bars); beats 1 and 3; warn | hand-tuned | R1 |
