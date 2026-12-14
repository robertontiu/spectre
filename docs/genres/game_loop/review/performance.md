# Review: Performance (game_loop)

Derived from [../performance.md](../performance.md). Only its `[judge]` rules, as goals. Read with [docs/steps/review/performance.md](../../../steps/review/performance.md); the shared goal for performance.general.R16 (an improvised solo) does not apply. You cannot hear.

**You receive:** the brief, the `form`, `parts` and `performance` layers, the ledger block, the check results, the performance views.

## Goals

- `performance.game_loop.R1` **The tempo is fixed.**
  - Evidence: section and track fields for tempo ramps, `bpm` changes, ritardando, fermata or rubato in the performance layer and the form.
  - Fail when: any is declared inside the cycle. An `intro` section before the loop point may carry one.

- `performance.game_loop.R2` **Both ends of the cycle match.**
  - Evidence: each curve of the performance layer at the cycle's first and last point; the flute's notes in the last bar.
  - Fail when: a curve's value at the end of the cycle differs from its value at the start; or a flute note starts in the last bar and lasts beyond the bar line.
