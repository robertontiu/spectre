# Review: Master (jazz_contemporary)

Derived from [../master.md](../master.md). Only its `[judge]` rules, as goals. Read together with the shared reviewer doc [docs/steps/review/master.md](../../../steps/review/master.md); how reviewer docs work: [docs/steps/README.md](../../../steps/README.md) "How reviewer docs derive". Shared goals plus these: 5 goals.

**You do not judge** how the master sounds or whether the target curve is the right one.

## Goals

- `master.jazz_contemporary.R2` **A stop-gap target is declared and its effect listed.**
  - Evidence: the master layer's target; the strand's own target in the genre config; the ledger block; the report's tonal deviations.
  - Fail when: the target used is not the strand's own curve and the ledger does not name it as a stop-gap, or does not list the bands where the deviation comes from the difference between the two curves. If the strand's own curve was used, this goal passes.

- `master.jazz_contemporary.R3` **Leaving the `keep` path has a measured reason.**
  - Evidence: the master layer's `dynamics`; the brief's strand; the form's declared energy span; the premaster's section loudness and crest in the check results; the report's contour check; the ledger.
  - Fail when: the strand is `groove`, the master does not use `keep`, and the ledger gives no measurement showing a dense track, or the contour check fails. Fail also when the strand is `acoustic` and the master does not use `keep`. If the master uses `keep`, this goal passes.
