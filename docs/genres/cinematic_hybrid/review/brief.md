# Review: Brief (cinematic_hybrid)

Derived from [../brief.md](../brief.md). Read with [docs/steps/review/brief.md](../../../steps/review/brief.md) (6 shared goals; 9 in all). Only `[judge]` rules. You cannot hear; you do not judge taste or whether the brief matches the prompt's mood.

## Goals

- `brief.cinematic_hybrid.R3` **The arc is stated in acts, with what grows.**
  - Evidence: the brief's `feeling`, `constraints` and dramaturgy lines; its ledger block.
  - Fail when: the brief names fewer than three acts (or stages) with a line each; or it does not say what is stated small at the start and taken by the whole ensemble at the end (in `sounddesign`: which sound or pulse).

- `brief.cinematic_hybrid.R4` **A given tune has a public-domain source, and protected arrangements are excluded.**
  - Evidence: the brief's `given` entry and `references`.
  - Fail when: a `given` tune names no score or edition; or a later arrangement known to the brief is described as a target or left unmentioned where the prompt refers to it. If nothing is `given`, this goal passes.

- `brief.cinematic_hybrid.R5` **A political subject rules out the singer voicebanks.**
  - Evidence: the user's prompt; the brief's `lead_mode`, `ensemble` and `constraints`.
  - Fail when: the prompt's subject is political (a state, a union of states, a party, a cause, an anthem) and the brief plans a `singer` voice, or does not record the restriction. If the subject is not political, this goal passes.
