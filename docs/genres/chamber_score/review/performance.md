# Review: Performance (chamber_score)

Derived from [../performance.md](../performance.md). Read with [docs/steps/review/performance.md](../../../steps/review/performance.md) (6 shared goals; 7 in all). Only `[judge]` rules. You cannot hear; you do not judge whether the playing is touching.

## Goals

- `performance.chamber_score.R4` **Rubato sits at phrase ends or at marked breaks.**
  - Evidence: the performance layer's `rubato` marks, held notes and slowings; the melody layer's phrase marks; the form's marked breaks; the ledger.
  - Fail when: a `rubato` mark or a slowing lies outside the last bar of a phrase or period and outside any marked break, with no note in the ledger. Name the bar.
