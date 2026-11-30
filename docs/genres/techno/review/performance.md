# Review: Techno, Performance

Derived from [../performance.md](../performance.md). Only its `[judge]` rules, as goals. How reviewer docs work: [docs/steps/README.md](../../../steps/README.md) "How reviewer docs derive".

**This doc replaces** [docs/steps/review/performance.md](../../../steps/review/performance.md) for techno (the knowledge doc replaces the shared one). Goals here: 2.

## Goals

- `performance.techno.R6` **Every ride has a direction that agrees with the form.**
  - Evidence: the ledger's list of rides; the `performance` layer's automation; the form's declared energy per section and seam kinds.
  - Fail when: a ride in the layer is not listed; a ride moves against the declared energy direction of the section it leads into without being named; or a ride reverses by more than an octave of cutoff within two bars of a boundary that is not a declared cut. Name the bars.

- `performance.techno.R7` **The rides' character is stated, matches the numbers, and is not a wrong feeling.**
  - Evidence: the ledger's statement; the ride ranges in the layer; the brief's `feeling` and `wrong_feelings`.
  - Fail when: no character is stated; the words contradict the numbers ("pressure builds" with every ride flat or falling); or the stated character is one the brief lists as wrong.
