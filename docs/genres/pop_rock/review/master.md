# Review: Master (pop rock)

Derived from [../master.md](../master.md). Read with [docs/steps/review/master.md](../../../steps/review/master.md) (3 shared goals; 4 in all).

## Goals

- `master.pop_rock.R6` **A top-end cap or an EQ limit is sent back or accepted with the measurement.**
  - Evidence: the master report (`eq_at_limit`, top-end boost and remaining deviation); the ledger's entry; the override list (EQ strength).
  - Fail when: the cap or a limit is reached and the ledger has no entry; or the entry is a raised EQ strength. Not reached: pass.
