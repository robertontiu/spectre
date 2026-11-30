# Review: Palette (pop rock)

Derived from [../palette.md](../palette.md). Read with [docs/steps/review/palette.md](../../../steps/review/palette.md) (3 shared goals; 5 in all).

## Goals

- `palette.pop_rock.R4` **The cast is named and matches strand and period.**
  - Evidence: the brief's `strand` and `period`; the palette's kit kind, guitar tone family and keys; the config's list of nearest wrong sounds.
  - Fail when: the kit kind or the guitar tone family is not named; or a chosen sound is on the list for the brief's strand.

- `palette.pop_rock.R5` **The lead instrument can carry the sung line.**
  - Evidence: the lead's definition (sustain, range); the melody's range and its longest note; `lead_mode`.
  - Fail when: the palette says nothing about the lead's sustain and range against the melody; the melody leaves the lead's range; or `lead_mode` is `instrument` and the lead is `vox` or `singer`.
