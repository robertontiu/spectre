# Review: Master (hip hop)

Derived from [../master.md](../master.md). Read with [docs/steps/review/master.md](../../../steps/review/master.md) (3 shared goals; 4 in all).

## Goals

- `master.hiphop.R6` **An EQ limit at 31.5-63 Hz is sent back or accepted with a measured reason.**
  - Evidence: the master report's `eq_at_limit`; the ledger's entry; the override list (EQ strength).
  - Fail when: the EQ is at its limit in that region and the ledger has no entry; or the entry is a raised EQ strength. No limit reached: pass.
