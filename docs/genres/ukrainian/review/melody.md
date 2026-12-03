# Review: Melody (ukrainian)

Derived from [../melody.md](../melody.md). Only its `[judge]` rules, as goals. Read with [docs/steps/review/melody.md](../../../steps/review/melody.md) (4 shared goals; 7 in all). How reviewer docs work: [docs/steps/README.md](../../../steps/README.md) "How reviewer docs derive".

## Goals

- `melody.ukrainian.R3` **The folk material is identified.**
  - Evidence: the ledger block (source or idiom, mode, cell or metre); the melody layer; the brief's subdivision.
  - Fail when: the ledger names no source or idiom; or names no rhythm cell, dance type or text metre; or the notes contradict what it names (a stated grouping or metre that is not there).

- `melody.ukrainian.R4` **The mode fits the named place.**
  - Evidence: the mode the ledger names; the melody's pitch classes; the brief's region; the `melody.mode_fit` result.
  - Fail when: the brief names a ritual or Polissian source and the melody has an augmented second or a leading tone with no reason in the ledger; or the ledger names no mode.

- `melody.ukrainian.R5` **Stanzas close to the modal centre.**
  - Evidence: the last note of each marked stanza or phrase group of the theme; the mode and centre the ledger names.
  - Fail when: a stanza ends on another degree and the ledger does not name that ending as intended.

