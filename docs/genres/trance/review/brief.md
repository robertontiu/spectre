# Review: Trance, Brief

Derived from [../brief.md](../brief.md). Only its `[judge]` rules, as goals. How reviewer docs work: [docs/steps/README.md](../../../steps/README.md) "How reviewer docs derive".

**Apply first:** the shared reviewer doc [docs/steps/review/brief.md](../../../steps/review/brief.md) (6 goals). Genre goals here: 1. Together: 7.

## Goals

- `brief.trance.R3` **A radio cut only when the prompt asks.**
  - Evidence: the brief's `cut` and `length`; the user's prompt.
  - Fail when: `cut` is `radio` and nothing in the prompt asks for a short version; or the prompt asks for one and `cut` is `extended` without a conflict entry.
