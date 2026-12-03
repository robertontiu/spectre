# Review: Performance (caroling_crooner)

Derived from [../performance.md](../performance.md). Only its `[judge]` rules, as goals. Read together with the shared reviewer doc [docs/steps/review/performance.md](../../../steps/review/performance.md); how reviewer docs work: [docs/steps/README.md](../../../steps/README.md) "How reviewer docs derive". Floors, never taste.

**You receive:** the brief, the `melody`, `form`, `groove`, `parts` and `performance` layers, the ledger block, the check results, the pitch-and-timing view of the lead. **You do not judge** whether the phrasing is moving or the tone is beautiful. You cannot hear it.

## Goals

- `performance.caroling_crooner.R5` **The first statement is plain; only a marked statement is bent.**
  - Evidence: the form's `statement` per section; performed lead onsets against the written tune per section (the `performance.melody_intact` result); ornaments per section.
  - Fail when: in a statement marked `plain`, notes are moved beyond the steady placement or ornaments sit on more than a few notes; or a moved note lies in a statement not marked `paraphrase`; or in a `paraphrase` statement a pitch is changed or the order of pitches broken.

- `performance.caroling_crooner.R6` **The handover's carrier is performed.**
  - Evidence: in each handover section: the velocities of the track that carries the tune, phrase by phrase; the gaps at its phrase ends.
  - Fail when: the carrier's phrases have two velocity levels or fewer, or its notes run through the phrase ends with no gap. Passes when the form has no handover.
