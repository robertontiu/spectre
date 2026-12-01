# Review: Form (fanfare)

Derived from [../form.md](../form.md). Only its `[judge]` rules, as goals. Read together with the shared reviewer doc [docs/steps/review/form.md](../../../steps/review/form.md); how reviewer docs work: [docs/steps/README.md](../../../steps/README.md) "How reviewer docs derive". Shared goals plus these: 7 goals. Floors, never taste.

**You receive:** the `form` layer with its marks, the melody and harmony layers, the ledger block, the check results, the form views. **You do not judge** the order of the strains as dramaturgy.

## Goals

- `form.fanfare.R2` **Every section has a kind, and the chain is listed.**
  - Evidence: `form.marks.sections` (each section's `kind`); the ledger's decisions.
  - Fail when: a section has no kind, or one outside `intro`, `strain`, `cue`, `solo`, `return`, `ending`; or the ledger does not list the chain with each strain's centre.

- `form.fanfare.R3` **A cue before the improvisation, a known strain after it.**
  - Evidence: the arrangement order; the section kinds; which melody pattern each section plays.
  - Fail when: an improvisation section is not directly preceded by a section of kind `cue` (or one marked `break`); or the section after it plays no strain heard before it. Passes when the track has no improvisation section.

