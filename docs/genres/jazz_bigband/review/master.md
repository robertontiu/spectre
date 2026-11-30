# Review: Master (jazz_bigband)

Derived from [../master.md](../master.md). Only its `[judge]` rules, as goals. Read together with the shared reviewer doc [docs/steps/review/master.md](../../../steps/review/master.md); how reviewer docs work: [docs/steps/README.md](../../../steps/README.md) "How reviewer docs derive". Floors, never taste.

**You receive:** the `master` layer, the master report, the ledger block, the check results.

## Goals

- `master.jazz_bigband.R5` **A large EQ cut is traced.**
  - Evidence: the report's EQ moves from 40 Hz up; the ledger.
  - Fail when: a cut of 6 dB or more has no named section and stems in the ledger, with a queued Mix request or a reason for leaving it.
