# Review: Brief (chamber_score)

Derived from [../brief.md](../brief.md). Read with [docs/steps/review/brief.md](../../../steps/review/brief.md) (6 shared goals; 8 in all). Only `[judge]` rules. You cannot hear; you do not judge taste or whether the brief matches the prompt's mood.

## Goals

- `brief.chamber_score.R3` **The ensemble is a small acoustic family, named by role.**
  - Evidence: the brief's `ensemble` field.
  - Fail when: it does not name a narrator instrument; or it names no instrument that will also carry the theme and does not say the narrator carries it alone; or it lists a drum kit, or a synthesizer as the lead; or it says nothing about the accompaniment.

- `brief.chamber_score.R4` **A genre neighbour is among the wrong feelings.**
  - Evidence: `wrong_feelings`; the neighbours listed in ../brief.md.
  - Fail when: none of the listed wrong feelings is one of those neighbours, in these words or plainly the same thing.
