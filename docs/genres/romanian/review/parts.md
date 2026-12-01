# Review: Parts (romanian)

Derived from [../parts.md](../parts.md). Only its `[judge]` rules, as goals. Read with [docs/steps/review/parts.md](../../../steps/review/parts.md) (4 shared goals; 6 in all). How reviewer docs work: [docs/steps/README.md](../../../steps/README.md) "How reviewer docs derive".

## Goals

- `parts.romanian.R3` **Each folk part has a role of the tradition and plays as it.**
  - Evidence: the ledger's role per part; the parts layer's notes against the beat grid, the lead and the drone.
  - Fail when: a folk part has no named role; or its notes contradict the role (an "afterbeat" part on the beats, a "drone" that moves every bar, an "answer" that sounds with its call).

- `parts.romanian.R4` **Second lines are of a documented texture.**
  - Evidence: the texture the ledger names; the second lines against the lead (intervals, entries, the last note of each stanza); the brief's region.
  - Fail when: a second line is declared heterophony but is an independent counter-melody; or parallel thirds run throughout while the brief names a region the config does not give thirds to and the ledger gives no reason. If there is no second line, this goal passes.

