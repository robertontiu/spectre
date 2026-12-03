# Review: Master (jazz_swing_combo)

Derived from [../master.md](../master.md). Only its `[judge]` rules, as goals. Read together with the shared reviewer doc [docs/steps/review/master.md](../../../steps/review/master.md); how reviewer docs work: [docs/steps/README.md](../../../steps/README.md) "How reviewer docs derive". Floors, never taste.

**You receive:** the `master` layer, the master report, the ledger block, the check results. **You do not judge** how the master sounds.

## Goals

- `master.jazz_swing_combo.R6` **A large EQ cut is traced.**
  - Evidence: the report's EQ moves; the ledger.
  - Fail when: the report shows a cut of 6 dB or more in any band from 40 Hz up and the ledger does not name the stem and section it comes from, with either a queued Mix request or a reason for leaving it.
