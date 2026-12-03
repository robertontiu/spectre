# Review: Palette (dubstep)

Derived from [../palette.md](../palette.md). Read with [docs/steps/review/palette.md](../../../steps/review/palette.md) (3 shared goals; 6 in all). You cannot hear a bass sound and you do not judge whether it is good, heavy or current.

## Goals

- `palette.dubstep.R8` **Each mid-bass sound is declared as a chain.**
  - Evidence: the palette layer's entry for each `upper-bass` sound; the pool definition if a preset is used.
  - Fail when: an entry gives no core type, or no moving parameter with its rate, or no distortion or compression stage, or no split from the sub, and the pool definition does not supply them.

- `palette.dubstep.R9` **Resampled prints name their origin.**
  - Evidence: palette entries marked as prints.
  - Fail when: a print does not name the sound and phrase it was rendered from, or what was done to it. A palette with no prints passes.

- `palette.dubstep.R10` **Two bass voices differ in stated ways.**
  - Evidence: the brief (one voice or two); the palette's statement of differences; the two entries.
  - Fail when: the brief has two voices and the palette states fewer than two differences from the rule's list, or the entries contradict the statement. A one-voice brief passes.
