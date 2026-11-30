# Review: Harmony (jazz_cool)

Derived from [../harmony.md](../harmony.md). Only its `[judge]` rules, as goals. Read together with the shared reviewer doc [docs/steps/review/harmony.md](../../../steps/review/harmony.md); how reviewer docs work: [docs/steps/README.md](../../../steps/README.md) "How reviewer docs derive". Shared goals plus these: 6 goals.

**You do not judge** whether the changes are interesting or the reharmonisation tasteful.

## Goals

- `harmony.jazz_cool.R1` **A given tune keeps its roots and functions.**
  - Evidence: the brief's `given`; the source chart, if supplied; the harmony layer; the ledger's list of reharmonisations.
  - Fail when: a bar's root or function differs from the given tune's and the difference is neither a colour, an approach of at most one bar, a tritone substitute, a passing chord or a turnaround, nor listed in the ledger with its bars. Name the bars. If the brief has no given tune, this goal passes.

- `harmony.jazz_cool.R4` **The chart's origin is stated.**
  - Evidence: the ledger block.
  - Fail when: the ledger does not say whether the chart is given, a contrafact or an original; or a contrafact is described by naming a tune or recording as its source instead of a form type; or the chart is not stated to be written for this track.
