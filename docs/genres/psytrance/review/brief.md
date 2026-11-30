# Review: Psytrance, Brief

Derived from [../brief.md](../brief.md). Only its `[judge]` rules, as goals. How reviewer docs work: [docs/steps/README.md](../../../steps/README.md) "How reviewer docs derive".

**Apply first:** the shared reviewer doc [docs/steps/review/brief.md](../../../steps/review/brief.md) (6 goals). Genre goals here: 2. Together: 8.

## Goals

- `brief.psytrance.R3` **Hi-tech only on request.**
  - Evidence: the brief's `strand` and `tempo_proposed`; the user's prompt.
  - Fail when: `strand` is `hitech` and the prompt asks for neither hi-tech nor a tempo of 170 or more.

- `brief.psytrance.R4` **A second subject is a seasoning with stated places.**
  - Evidence: the brief's `feeling`, `constraints`, `wrong_feelings`.
  - Fail when: the prompt carries a second subject and the brief neither limits where it appears nor lists its takeover as a wrong feeling. If the prompt has no second subject, this goal does not apply.
