# Review: Melody (latvian)

Derived from [../melody.md](../melody.md). Only its `[judge]` rules, as goals. Read with [docs/steps/review/melody.md](../../../steps/review/melody.md) (4 shared goals; 7 in all). How reviewer docs work: [docs/steps/README.md](../../../steps/README.md) "How reviewer docs derive".

## Goals

- `melody.latvian.R3` **The folk material is identified.**
  - Evidence: the ledger block (source or idiom, mode, cell or metre); the melody layer; the brief's subdivision.
  - Fail when: the ledger names no source or idiom; or names no rhythm cell, dance type or text metre; or the notes contradict what it names (a stated grouping or metre that is not there).

- `melody.latvian.R4` **The mode fits the named place.**
  - Evidence: the mode the ledger names; the melody's pitch classes; the brief's region; the `melody.mode_fit` result.
  - Fail when: the melody contains an augmented second; or a chromatic degree outside the named mode appears with no reason in the ledger; or the ledger names no mode.

- `melody.latvian.R5` **The theme is a short repeating cell.**
  - Evidence: the theme's phrase marks in the melody layer; the motif the ledger names.
  - Fail when: the theme's basic phrase is longer than 4 bars (2 in a brief that names the recited style), or it does not return as a repeat or small variant within its section form.

