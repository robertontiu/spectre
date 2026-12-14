# Review: Parts (game_loop)

Derived from [../parts.md](../parts.md). Only its `[judge]` rules, as goals. Read with [docs/steps/review/parts.md](../../../steps/review/parts.md) and the Groove reviewer docs (the steps run merged). You cannot hear; you do not judge whether the ostinato is beautiful.

**You receive:** the brief, the `harmony`, `melody`, `form`, `parts` and `groove` layers, the palette's layer list, the ledger block, the check results, the piano-roll and in/out views.

## Goals

- `parts.game_loop.R1` **Each layer stands alone.**
  - Evidence: the ledger's line per layer; the notes of each layer's tracks against the chart; the form's `layers` per section.
  - Fail when: the ledger has no line for a layer; or in a bar the `pulse` tracks together lack the chord's root or lack both its third and fifth; or the `bed` tracks together hold fewer than two chord tones including the root; or a track's notes are, for a whole section, the same pitches and onsets as a track of another layer; or a section lists a layer and no track of that layer plays in at least half of its bars.

- `parts.game_loop.R2` **The ostinato plays through the seam.**
  - Evidence: the `pulse` tracks' notes in the cycle's last and first bar.
  - Fail when: no `pulse` track sounds in the last bar or in the first; or the last onset of the last bar and the first onset of the first bar are more than one beat apart across the bar line; or the last bar is a single held note.

- `parts.game_loop.R3` **Harp and dulcimer are two instruments.**
  - Evidence: the onsets and pitch classes of the harp and dulcimer tracks, per 8 bars.
  - Fail when: in some 8-bar span both play and more than half of the onsets of the one with fewer notes coincide in time and pitch class with the other's.
