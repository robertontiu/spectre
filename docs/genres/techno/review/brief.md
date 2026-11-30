# Review: Techno, Brief

Derived from [../brief.md](../brief.md). Only its `[judge]` rules, as goals. How reviewer docs work: [docs/steps/README.md](../../../steps/README.md) "How reviewer docs derive".

**Apply first:** the shared reviewer doc [docs/steps/review/brief.md](../../../steps/review/brief.md) (6 goals). Genre goals here: 2. Together: 8.

## Goals

- `brief.techno.R3` **The brief frames a techno track, not a song.**
  - Evidence: the brief's `ensemble`, `length`, `constraints`, `deviation`; the user's prompt.
  - Fail when: `ensemble` names a lead melody instrument, a verse/chorus form or more than two hook sounds, or `length` is a radio cut, and the prompt did not ask for it; or the prompt asked for it and no conflict entry names it.

- `brief.techno.R4` **In voice mode the voice is fragments.**
  - Evidence: `lead_mode`; the brief's voice description; the prompt.
  - Fail when: `lead_mode` is `voice` and the brief describes a sung song or verses without a conflict entry. If `lead_mode` is not `voice`, this goal does not apply.
