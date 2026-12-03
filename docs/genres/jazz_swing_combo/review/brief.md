# Review: Brief (jazz_swing_combo)

Derived from [../brief.md](../brief.md). Only its `[judge]` rules, as goals. Read together with the shared reviewer doc [docs/steps/review/brief.md](../../../steps/review/brief.md); how reviewer docs work: [docs/steps/README.md](../../../steps/README.md) "How reviewer docs derive". Floors, never taste.

**You receive:** the user's prompt, the `brief` layer, the ledger block, the check results. **You do not judge** whether the feeling is well chosen or the tempo is the best one inside its range.

## Goals

- `brief.jazz_swing_combo.R4` **The strand is asked for, or absent.**
  - Evidence: the brief's `strand`; the user's prompt.
  - Fail when: `strand` is `classic` and the prompt does not ask for an older or 1960s sound; or `strand` is `xmas` and the prompt does not ask for a Christmas record or repertoire.

- `brief.jazz_swing_combo.R5` **A given tune's tempo treatment is stated.**
  - Evidence: the `tune` line in `constraints`; `tempo_proposed`; the brief's stated reason.
  - Fail when: the tune is given and the brief does not say which treatment it proposes (keep the tune's tempo and swing it; count a fast 2/4 at the half note or slow it to medium swing; a ballad or a double-time feel), or does not state the tune's own tempo. Passes when the tune is original.
