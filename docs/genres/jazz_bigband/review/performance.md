# Review: Performance (jazz_bigband)

Derived from [../performance.md](../performance.md). Only its `[judge]` rules, as goals. Read together with the shared reviewer doc [docs/steps/review/performance.md](../../../steps/review/performance.md); how reviewer docs work: [docs/steps/README.md](../../../steps/README.md) "How reviewer docs derive". Floors, never taste.

**You receive:** the `melody`, `form`, `parts` and `performance` layers, the ledger block, the check results, the piano roll of each section and of the solos. **You do not judge** whether a solo is good or a section sounds tight.

## Goals

- `performance.jazz_bigband.R7` **A section's chairs share their articulation.**
  - Evidence: articulation marks and note lengths per chair in each concerted passage.
  - Fail when: in a concerted passage a chair lacks accents, short notes or falls that its lead chair has on the same notes, in more than a few places. Name the section and passage.

- `performance.jazz_bigband.R8` **Brass effects are kept for the high point.**
  - Evidence: falls, doits and shakes by section; the form's marks.
  - Fail when: such effects occur inside sections not marked `shout`, `tutti` or `high_point`, other than at a section's last phrase.

- `performance.jazz_bigband.R9` **Each solo is anchored on the tune, and is not the tune.**
  - Evidence: the ledger's named cell per solo; the solo; the melody layer.
  - Fail when: a solo has no named cell or the cell is not in it; or the solo restates a section of the tune note for note.
