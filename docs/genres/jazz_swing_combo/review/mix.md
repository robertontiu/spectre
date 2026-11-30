# Review: Mix (jazz_swing_combo)

Derived from [../mix.md](../mix.md). Only its `[judge]` rules, as goals. Read together with the shared reviewer doc [docs/steps/review/mix.md](../../../steps/review/mix.md); how reviewer docs work: [docs/steps/README.md](../../../steps/README.md) "How reviewer docs derive". Floors, never taste.

**You receive:** the `mix` layer, the ledger block, the check results, the spectrum-against-target view per section. **You do not judge** the balance by taste or whether the room is the right size.

## Goals

- `mix.jazz_swing_combo.R9` **The static guard is not traded for the curve.**
  - Evidence: the premaster's deviation from the target at 8-12.5 kHz in brush sections; the filters and levels of sweep, tap, hat and ride before and after the mix; the ledger.
  - Fail when: the mix opened a guard filter (a higher low-pass on sweep, tap, hat or ride than the palette locked) or raised one of those stems, and the ledger gives the target curve as the reason; or the deficit is there and the ledger does not record it as the guard's cost.
