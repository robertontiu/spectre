# Review: Palette (caroling_crooner)

Derived from [../palette.md](../palette.md). Only its `[judge]` rules, as goals. Read together with the shared reviewer doc [docs/steps/review/palette.md](../../../steps/review/palette.md); how reviewer docs work: [docs/steps/README.md](../../../steps/README.md) "How reviewer docs derive". Floors, never taste.

**You receive:** the brief, the `palette` layer (tracks, roles, `vox` on singer tracks, `marks`), the ledger block, the check results. **You do not judge** whether the instruments are well chosen or the tone settings are tasteful.

## Goals

- `palette.caroling_crooner.R6` **Outside voice mode, no track sings words.**
  - Evidence: the brief's `lead_mode`; every track whose instrument is a singer: its `vox`, its `role`.
  - Fail when: `lead_mode` is not `voice` and a singer track has no `vox: "instrument"`, or carries the role `lead` or `vocal`. Passes when no singer track is cast.

- `palette.caroling_crooner.R7` **The spaces are named.**
  - Evidence: the ledger block's line on spaces; the palette's returns, if any are set here.
  - Fail when: no shared room is named; or more than two spaces are named; or the ledger does not say which sources go to which space.
