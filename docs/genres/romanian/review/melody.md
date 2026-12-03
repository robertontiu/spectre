# Review: Melody (romanian)

Derived from [../melody.md](../melody.md). Only its `[judge]` rules, as goals. Read with [docs/steps/review/melody.md](../../../steps/review/melody.md) (4 shared goals; 7 in all). How reviewer docs work: [docs/steps/README.md](../../../steps/README.md) "How reviewer docs derive".

## Goals

- `melody.romanian.R3` **The folk material is identified.**
  - Evidence: the ledger block (source or idiom, mode, cell or metre); the melody layer; the brief's subdivision.
  - Fail when: the ledger names no source or idiom; or names no rhythm cell, dance type or text metre; or the notes contradict what it names (a stated grouping or metre that is not there).

- `melody.romanian.R4` **The mode fits the named place.**
  - Evidence: the mode the ledger names; the melody's pitch classes; the brief's region; the `melody.mode_fit` result.
  - Fail when: the melody uses an augmented second or a raised fourth while the brief names Transylvania, Maramureș or another region the config lists as diatonic or pentatonic, and the ledger gives no reason; or the ledger names no mode.

- `melody.romanian.R5` **An anthem quote is exact, whole-phrase and partial.**
  - Evidence: the melody layer's `given` blocks against the phrase table of [anthem.md](../anthem.md); the ledger.
  - Fail when: the full a-b-b melody is stated as one clean performance; a clean quote differs from the block; a fragment ends on the next line's upbeat without the ledger naming that as intended. If the anthem is not quoted, this goal passes.

