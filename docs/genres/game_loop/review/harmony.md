# Review: Harmony (game_loop)

Derived from [../harmony.md](../harmony.md). Only its `[judge]` rules, as goals. Read with [docs/steps/review/harmony.md](../../../steps/review/harmony.md). You cannot hear; you do not judge whether the chords are interesting.

**You receive:** the brief, the `harmony` layer, the ledger block, the check results, the chord chart view.

## Goals

- `harmony.game_loop.R1` **One tonic.**
  - Evidence: each section form's key and mode.
  - Fail when: two section forms state different tonics; or a mode change over the tonic is present and not declared in the ledger.

- `harmony.game_loop.R3` **The turn is written.**
  - Evidence: the last bar of the last section form; the first bar of the first; the ledger.
  - Fail when: the last bar's chord is the tonic chord; or the first bar's is neither the tonic chord nor a tonic drone; or the ledger does not name the turn chord.

- `harmony.game_loop.R4` **No dominant close.**
  - Evidence: the chart's section ends; each section form's declared mode.
  - Fail when: a section form ends major V or V7 followed by the tonic chord (within the form or into the next), and that section's mode is not declared harmonic or melodic minor.
