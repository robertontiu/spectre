# Review: Brief (caroling_crooner)

Derived from [../brief.md](../brief.md). Only its `[judge]` rules, as goals. Read together with the shared reviewer doc [docs/steps/review/brief.md](../../../steps/review/brief.md); how reviewer docs work: [docs/steps/README.md](../../../steps/README.md) "How reviewer docs derive". Floors, never taste.

**You receive:** the user's prompt, the `brief` layer, the ledger block, the check results. **You do not judge** whether the feeling is well chosen or the tempo is the best one inside its range.

## Goals

- `brief.caroling_crooner.R3` **The variants are stated and warranted.**
  - Evidence: the brief's `strand`; the `feel` and `tune` lines in `constraints`; `tempo_proposed`; the feel classes (ballad 60-90, swing 100-150, bounce 110-170, waltz 80-140); the user's prompt.
  - Fail when: `strand` is `classic` and the prompt does not ask for an older or mid-century sound; or the `feel` or the `tune` line is missing or holds a value outside the listed ones; or `tempo_proposed` lies outside the class the `feel` line names and the brief has no `deviation` for it.

- `brief.caroling_crooner.R4` **A given or quoted tune has a stated, allowed source.**
  - Evidence: the `tune` line; the brief's statement of the tune and its source; the user's prompt.
  - Fail when: the tune is `given` or `quote` and the brief does not name the tune, or does not say where it comes from (a carol verified in the repository, or a file the owner supplied); or it names a copyrighted standard with no statement that the owner supplied it. Passes when the tune is `original`.
