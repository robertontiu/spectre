# Review: Brief (caroling)

Derived from [../brief.md](../brief.md). Only its `[judge]` rules, as goals. Read together with the shared reviewer doc [docs/steps/review/brief.md](../../../steps/review/brief.md); how reviewer docs work: [docs/steps/README.md](../../../steps/README.md) "How reviewer docs derive". Shared goals plus these: 8 goals.

**You do not judge** whether the ensemble is a good choice, or whether the carol suits the feeling.

## Goals

- `brief.caroling.R3` **No voice sings words unless a voice was asked for.**
  - Evidence: `lead_mode`, `ensemble`, the user's prompt.
  - Fail when: `lead_mode` is `instrument` or `vocal_ready` and `ensemble` names a voice that sings words, or a wordless voice (allowed as an instrument, owner decision 2026-12-01) as the lead; or `ensemble` does not say which instruments (or which one polyphonic instrument) cover soprano, alto, tenor and bass; or, in `instrument` mode, names no lead.

- `brief.caroling.R4` **The source of the tune is stated and allowed.**
  - Evidence: the brief's statement of the tune; the verified list in `reference/carols.md` (CAROL, "It Came Upon the Midnight Clear"; THE FIRST NOWELL).
  - Fail when: the brief does not say "original", a verified carol, or "original with a quoted phrase of" a verified carol; or it names an unverified carol as material to use (naming it as a candidate to verify first passes); or it names anything first published in 1929 or later as material.
