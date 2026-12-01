# Review: Performance (Transylvanian string band)

Derived from [../performance.md](../performance.md). Only its `[judge]` rules, as goals. Read together with the shared reviewer doc [docs/steps/review/performance.md](../../../steps/review/performance.md); how reviewer docs work: [docs/steps/README.md](../../../steps/README.md) "How reviewer docs derive". Shared goals plus these: 8 goals.

**You do not judge** the choice or beauty of ornaments, or whether the playing sounds like a village fiddler.

## Goals

- `performance.transylvania_strings.R1` **Under singing the fiddle plays on, and plainer.**
  - Evidence: sections that carry a sung voice or are marked as sung; the performed lead in those sections and in the unsung repeats of the same tune (notes per bar, ornament marks; the `performance.ornament_density` value per section if given).
  - Fail when: the fiddle rests in a sung section; or its ornament and figuration density there is not lower than in the unsung repeats of the same tune. If no section is sung, this goal passes.

- `performance.transylvania_strings.R2` **The prímás leads every seam.**
  - Evidence: the ledger's line per new tune and new dance (alone for the first beats or bars, or a pick-up passage in the bar before); the performed lead and the accompaniment around each seam.
  - Fail when: a seam has no such line; or the lead neither starts before the band nor plays a pick-up into the new tune where the ledger says it does.
