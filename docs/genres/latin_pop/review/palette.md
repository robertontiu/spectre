# Review: Palette (latin_pop)

Derived from [../palette.md](../palette.md). Read with [docs/steps/review/palette.md](../../../steps/review/palette.md) (3 shared goals; 5 in all). Only `[judge]` rules. You cannot hear; you do not judge whether a sound is good.

## Goals

- `palette.latin_pop.R3` **The lead can carry a sung line and be answered.**
  - Evidence: the palette's lead definition; the brief's `strand` and `lead_mode`; the cast table in ../palette.md; the ledger.
  - Fail when: the lead is not one of the strand's lead instruments in the table and the ledger gives no reason; or the lead is a sustained pad or a percussion voice. In `vocal_ready` mode this goal passes (there is no lead).

- `palette.latin_pop.R4` **Weak stand-ins are declared.**
  - Evidence: the palette's definitions for percussion, requinto and strings; the "Engine mapping" table in ../palette.md; the ledger's open items.
  - Fail when: a role is cast on an instrument the table rates weak, approximate or missing, and the ledger's open items do not name it.
