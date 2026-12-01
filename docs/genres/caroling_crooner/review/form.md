# Review: Form (caroling_crooner)

Derived from [../form.md](../form.md). Only its `[judge]` rules, as goals. Read together with the shared reviewer doc [docs/steps/review/form.md](../../../steps/review/form.md); how reviewer docs work: [docs/steps/README.md](../../../steps/README.md) "How reviewer docs derive". Floors, never taste.

**You receive:** the brief, the `harmony`, `melody` and `form` layers (`form.marks.sections`), the ledger block, the check results, the timeline view. **You do not judge** whether the routine is the most effective one or the ending is moving.

## Goals

- `form.caroling_crooner.R6` **The lead states the tune first, plainly.**
  - Evidence: `form.marks.sections` in order: `chorus`, `lead`, `statement`, `interlude`, `chart`; the ledger block.
  - Fail when: the first chorus-mapped section is not the lead's, or its `statement` is not `plain`; or a handover or a key lift comes before the chorus form has been stated once in full by the lead; and the ledger names no reason.

- `form.caroling_crooner.R7` **The track ends as a band ends.**
  - Evidence: the last sections of the form; the ledger's line on the ending; the brief's `strand`.
  - Fail when: the ledger names no ending, or names a fade of running music while `strand` is not `classic`. A fade of the last chord's ring is not a fade of running music.
