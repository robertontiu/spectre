# Review: Melody (jazz_swing_combo)

Derived from [../melody.md](../melody.md). Only its `[judge]` rules, as goals. Read together with the shared reviewer doc [docs/steps/review/melody.md](../../../steps/review/melody.md); how reviewer docs work: [docs/steps/README.md](../../../steps/README.md) "How reviewer docs derive". Floors, never taste.

**You receive:** the brief, the `harmony` and `melody` layers, the ledger block, the check results, the piano-roll view of the head over the chords. **You do not judge** whether the tune is memorable or beautiful.

## Goals

- `melody.jazz_swing_combo.R6` **The head maps onto the chorus form.**
  - Evidence: the chorus form's section letters; the melody per section; the rhythm-match check result.
  - Fail when: a section of the form has no melody; or a repeat of a section is different material from its first statement (beyond a changed ending); or the contrasting section uses the same rhythm and register as the repeated one. A given tune passes.

- `melody.jazz_swing_combo.R7` **The tune is the session's own, or the given file.**
  - Evidence: the brief's `tune` line; the ledger; for a given tune, the `melody.given_intact` result.
  - Fail when: the brief says `original` and the ledger names an existing tune as the head's source; or the brief says `given` and the layer was not produced from the parsed file.
