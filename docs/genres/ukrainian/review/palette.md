# Review: Palette (ukrainian)

Derived from [../palette.md](../palette.md). Only its `[judge]` rules, as goals. Read with [docs/steps/review/palette.md](../../../steps/review/palette.md) (3 shared goals; 5 in all). How reviewer docs work: [docs/steps/README.md](../../../steps/README.md) "How reviewer docs derive".

## Goals

- `palette.ukrainian.R4` **Folk instruments hold the lead and a foundation role.**
  - Evidence: the palette layer's instrument list and roles; the ledger block.
  - Fail when: no folk instrument has the role `lead` (in `instrument` mode); or every folk instrument other than the lead is cast as texture or fill. In `vocal_ready` mode only the foundation role is asked.

- `palette.ukrainian.R5` **Stand-ins are declared.**
  - Evidence: the palette layer's definitions against the folk instruments the ledger and brief name; the stand-in list in the genre config.
  - Fail when: an instrument from the stand-in list plays a folk instrument and the ledger does not name it as a stand-in with its limit.

