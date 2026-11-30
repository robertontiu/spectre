# Review: Parts (caroling)

Derived from [../parts.md](../parts.md). Only its `[judge]` rules, as goals. Read together with the shared reviewer doc [docs/steps/review/parts.md](../../../steps/review/parts.md); how reviewer docs work: [docs/steps/README.md](../../../steps/README.md) "How reviewer docs derive". Shared goals plus these: 7 goals.

**You do not judge** whether a voicing is a good one. The `[tool]` checks have already tested spacing, crossing, parallels and ranges.

## Goals

- `parts.caroling.R4` **A descant is a descant.**
  - Evidence: any part declared `descant`; the verse the form names for it; its notes against the tune (piano roll).
  - Fail when: it sounds in a verse the form did not name; or it lies below the tune; or it is the tune at the octave (that is a doubling); or more than one instrument plays it. If no part is declared a descant, this goal passes.

- `parts.caroling.R5` **Bells and colour instruments support; sleigh bells are rare.**
  - Evidence: the notes of bell, glockenspiel, celesta, harp and sleigh-bell parts against the tune and the chart; the form's sections.
  - Fail when: a colour instrument plays a melody that is neither the tune, nor chord tones, nor a peal or interlude the form names; or sleigh bells play in sections the form does not name for them; or sleigh bells play on every beat through the whole track.

- `parts.caroling.R6` **(Voice mode) Words are on every voice of a worded line, or the others are silent.**
  - Evidence: the lyrics of each voice track per line.
  - Fail when: one voice carries the words while other voices sing a vowel at the same time. In `instrument` and `vocal_ready` mode this goal passes.
