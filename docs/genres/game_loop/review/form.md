# Review: Form (game_loop)

Derived from [../form.md](../form.md). Only its `[judge]` rules, as goals. Read with [docs/steps/review/form.md](../../../steps/review/form.md); the shared goals for form.general.R11 (one main peak) and R13 (the ending) do not apply in this genre (overridden in form.md). You cannot hear; you do not judge whether the loop is interesting.

**You receive:** the brief, the `harmony`, `melody` and `form` layers, the ledger block, the check results (`events.*`, `loops.run_bars` and `form.energy_curve` arrive as `warn` context), the in/out view.

## Goals

- `form.game_loop.R4` **The seam is the least marked boundary.**
  - Evidence: the section list with each section's `type` and `layers`; the melody's bars from the in/out view; section fields `fade`, `seam`, tempo changes; the ledger's seam line.
  - Fail when: the last section of the cycle is not typed `turn`; or the layer sets of the last and first section differ by more than one layer; or `pulse` is missing from either; or the melody sounds in the last 4 bars or the first 8 bars of the cycle; or a section inside the cycle declares a fade, a ritardando, a tempo change or `"seam": "cut"`; or the ledger has no line stating the seam. An `intro` section before the loop point is outside the cycle and is not judged here.

- `form.game_loop.R5` **The layer plan is declared and moves.**
  - Evidence: each section's `type` and `layers`.
  - Fail when: a section of the cycle lists no `layers`; or `pulse` is missing from one; or two adjacent sections have the same type and the same layer set; or no section is `thin` and none drops `drums`.

- `form.game_loop.R6` **The melody is rationed.**
  - Evidence: the bars of the sections whose `layers` include `melody`, against the cycle's bars; the ledger.
  - Fail when: those bars are more than half of the cycle; or the theme is stated in more than one section and the ledger does not say how each later statement differs.
