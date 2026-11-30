# Review: Form (jazz_bigband)

Derived from [../form.md](../form.md). Only its `[judge]` rules, as goals. Read together with the shared reviewer doc [docs/steps/review/form.md](../../../steps/review/form.md); how reviewer docs work: [docs/steps/README.md](../../../steps/README.md) "How reviewer docs derive". Floors, never taste.

**You receive:** the brief, the `harmony`, `melody` and `form` layers, the ledger block, the check results (`coherence.two_songs`, `events.drought_bars` and `events.highlight_drought` arrive as `warn` context), the energy view. **You do not judge** whether the plan is exciting.

## Goals

- `form.jazz_bigband.R6` **The plan answers the arranger's questions.**
  - Evidence: the ledger's decisions; the section list.
  - Fail when: the ledger does not state what must happen in the chart, where the high point is, what each soloist plays over and with what accompaniment, or how the chart ends; or the section list contradicts one of those statements.

- `form.jazz_bigband.R7` **Every solo builds, or says why not.**
  - Evidence: the `backgrounds` field across each solo's sections; the ledger.
  - Fail when: a solo's backgrounds are the same from start to end, or get lighter, and the ledger does not say the solo stays with the rhythm section and why.

- `form.jazz_bigband.R8` **Intro, interludes and coda come from the chart's own material.**
  - Evidence: the ledger's stated source for each of those sections.
  - Fail when: one of them has no stated source; or more than one is declared new material.
