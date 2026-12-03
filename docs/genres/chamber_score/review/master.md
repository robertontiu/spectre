# Review: Master (chamber_score)

Derived from [../master.md](../master.md). Read with [docs/steps/review/master.md](../../../steps/review/master.md) (3 shared goals; 4 in all). Only `[judge]` rules. You cannot hear; you do not judge whether the master is beautiful.

## Goals

- `master.chamber_score.R3` **A shortfall in dynamics is sent back, not processed.**
  - Evidence: the results of `master.dynamic_complexity`, `master.lra` and `master.contour_delta`; the master layer's settings and overrides; the ledger; queued requests.
  - Fail when: one of those checks warns and the ledger holds neither a queued request to Form or Parts nor a stated reason; or an override raises the level of quiet sections (more glue, a lower threshold, the `normal` path) in answer to such a warning.
