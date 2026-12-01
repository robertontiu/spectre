# Review: Holistic pass

Derived from [../holistic.md](../holistic.md). Only its `[judge]` rules, as goals. How reviewer docs work: [../README.md](../README.md) "How reviewer docs derive".

**You receive:** the layer diffs of the pass, its change records, the ledger before the pass and the pass's block, the check results before and after, the scorecard's open review items, any resolver rulings. **You do not judge** whether the track got better, or whether the pass should have done more. A pass with no changes passes every goal except R10.

## Goals

- `holistic.general.R7` **No new material.**
  - Evidence: the diffs of the melody, harmony, form, parts, palette and detail layers.
  - Fail when: the diff adds a theme or motif, a section, a chord progression or an instrument. An octave doubling of an existing part, or notes changed inside an existing part under a change record, pass.

- `holistic.general.R8` **Each change is the small one.**
  - Evidence: each change record's item (the bars, part or parameter it names) against the extent of the diff attributed to it.
  - Fail when: a change reaches bars, parts or parameters its item does not concern; or one record covers a rewrite of a whole part or section. Name the record.

- `holistic.general.R9` **Change records are complete and match the diff.**
  - Evidence: every change record; every hunk of the layer diffs.
  - Fail when: a record lacks the layer, the change, the item, or a before-and-after number; or a diff hunk has no record; or a record describes a change the diff does not show.

- `holistic.general.R10` **Unclosed items stay visible.**
  - Evidence: the worklist (ledger open items naming more than one layer, failing or warning checks before the pass, failed review items, unexecuted rulings); the pass's "Open items"; the check results after.
  - Fail when: a worklist item is neither closed (a change record plus a now-passing check, or a recorded reason it no longer applies) nor listed under "Open items" with its measurement.
  - Also fail when (retro 028-last-tram, P1): A check that still warns after the pass is an unclosed worklist item even where the genre config says the pass does not act on that warn: it gets its own line under "Open items" with the measurement (the render line does not count). Not acting is the genre's rule; not recording is a miss.
