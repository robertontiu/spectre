# Review: Melody (caroling_crooner)

Derived from [../melody.md](../melody.md). Only its `[judge]` rules, as goals. Read together with the shared reviewer doc [docs/steps/review/melody.md](../../../steps/review/melody.md); how reviewer docs work: [docs/steps/README.md](../../../steps/README.md) "How reviewer docs derive". Floors, never taste.

**You receive:** the brief, the `harmony` and `melody` layers, the ledger block, the check results, the piano roll of the tune over the chart. **You do not judge** whether the tune is memorable or the title phrase is good.

## Goals

- `melody.caroling_crooner.R6` **The tune maps onto the chorus form.**
  - Evidence: `harmony.marks.chorus_form`; the melody patterns per section of the form; the `melody.section_rhythm_match` result.
  - Fail when: a section of the form has no melody; or a repeat of a section is different material (more than its ending changed); or the bridge (the B of an AABA, the B or C of an ABAC) repeats the A section's rhythm and register. A given carol with a single strophe passes the bridge test.

- `melody.caroling_crooner.R7` **The tune is the session's own, or its source is named and allowed.**
  - Evidence: the brief's `tune` line; the ledger block; `melody.marks.given`.
  - Fail when: the brief says `original` and the ledger names a source tune; or the brief says `given` or `quote` and the ledger does not name the source file, or the source is neither a carol verified in docs/genres/caroling/reference/carols.md nor a file the owner supplied.
