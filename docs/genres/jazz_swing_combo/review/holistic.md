# Review: Holistic pass (jazz_swing_combo)

Derived from [../holistic.md](../holistic.md). Only its `[judge]` rules, as goals. Read together with the shared reviewer doc [docs/steps/review/holistic.md](../../../steps/review/holistic.md); how reviewer docs work: [docs/steps/README.md](../../../steps/README.md) "How reviewer docs derive". Floors, never taste.

**You receive:** the layer diffs, the change records, the ledger, the check results before and after. **You do not judge** whether a change made the track better.

## Goals

- `holistic.jazz_swing_combo.R2` **No change is made only to clear a warning the roadmap raises.**
  - Evidence: each change record's cited cause.
  - Fail when: a change record's only cause is a `warn` result of `coherence.two_songs`, `events.drought_bars` or `events.highlight_drought`, with no open item or failed review item naming the same place.
