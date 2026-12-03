# Review: Psytrance, Performance

Derived from [../performance.md](../performance.md). Only its `[judge]` rules, as goals. How reviewer docs work: [docs/steps/README.md](../../../steps/README.md) "How reviewer docs derive".

**This doc replaces** [docs/steps/review/performance.md](../../../steps/review/performance.md) for psytrance (the knowledge doc replaces the shared one). Goals here: 2.

## Goals

- `performance.psytrance.R6` **Every ride has a direction that agrees with the form.**
  - Evidence: the ledger's list of rides; the `performance` layer; the form's declared energy per section.
  - Fail when: a ride in the layer is not listed; a ride moves against the declared energy direction without being named; or a ride reverses by more than an octave of cutoff within two bars of a boundary that is not a declared cut. Name the bars.

- `performance.psytrance.R7` **Call and answer move differently.**
  - Evidence: the Melody ledger's pairs; the rides of each voice in the `performance` layer.
  - Fail when: both voices of a named pair carry the same ride (same parameter, direction and rate) through a whole section, or one of them has no ride at all.
