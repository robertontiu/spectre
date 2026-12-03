# Review: Groove (jazz_contemporary)

Derived from [../groove.md](../groove.md). Only its `[judge]` rules, as goals. Read together with the shared reviewer doc [docs/steps/review/groove.md](../../../steps/review/groove.md); how reviewer docs work: [docs/steps/README.md](../../../steps/README.md) "How reviewer docs derive". Shared goals plus these: 6 goals. This step runs merged with Harmony: the same reviewer also reads the Harmony reviewer docs.

**You do not judge** whether the groove feels good or the meter is clever.

## Goals

- `groove.jazz_contemporary.R5` **The drums' relation to the ostinato is stated and played.**
  - Evidence: the ledger's statement per section (with the grouping, across it, broken time); the kit's onsets and accents against the declared grouping (onset grid).
  - Fail when: a section has no stated relation; or "with" is stated and the kit's accents do not fall on the group starts; or "across" is stated and the kit has no regular pattern of its own length; or "broken" is stated and one pattern repeats unchanged for more than two bars. Name the section.

- `groove.jazz_contemporary.R6` **A change of meter or tempo has a stated pivot.**
  - Evidence: the meters and tempi of adjacent sections; the ledger.
  - Fail when: two adjacent sections differ in meter or tempo and the ledger names neither a pulse that stays equal nor a ratio. If no section changes meter or tempo, this goal passes.

- `groove.jazz_contemporary.R8` **The ostinato and the chart are one design.**
  - Evidence: the ledger's one-line statement of the cell; the groove layer's bass line; the harmony layer's chord onsets against the declared grouping.
  - Fail when: the ledger does not state the cell; or the bass's pitches over a chord do not belong to the chord or mode the ledger names; or chord onsets fall inside a group without an `anticipation` mark. Name the bars.
