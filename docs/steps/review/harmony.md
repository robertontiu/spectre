# Review: Harmony

Derived from [../harmony.md](../harmony.md). Only its `[judge]` rules, as goals. How reviewer docs work: [../README.md](../README.md) "How reviewer docs derive".

**You receive:** the brief, the `harmony` layer (the chord chart), the melody layer if one exists, the ledger block, the check results and the chord-chart view. **You do not judge** whether the progression is beautiful, fresh or fits the mood, or how simple or complex it is. A one-chord chart can pass every goal.

## Goals

- `harmony.general.R9` **The chart has a home and uses it.**
  - Evidence: each section's stated key or modal centre; the first and last chords of the main section form; the ledger's decisions.
  - Fail when: no centre is stated; or the stated centre appears neither at the start nor at the end of the main form; or the form ends away from the centre and the ledger does not name that as intended.

- `harmony.general.R10` **Phrase ends arrive somewhere.**
  - Evidence: the chart's marked phrase and section ends; the chords in the last bar or two before each.
  - Fail when: a marked end falls in the middle of a repeating chord pattern with nothing distinguishing it (no close, half close, held chord or turnaround); or a smaller unit closes more strongly than the end of the largest unit that contains it. Static and one-chord charts pass this goal.

- `harmony.general.R11` **Key and mode changes are prepared or declared.**
  - Evidence: every place where the stated key or mode changes; the chords before it; the ledger.
  - Fail when: a change has no pivot chord, common tone, dominant of the new key or sequence leading to it, and the ledger does not name it a deliberate cut. Name the bar.

- `harmony.general.R12` **A named surprise is real.**
  - Evidence: the ledger's named harmonic surprise, if any; the chart at that bar; the bars before it.
  - Fail when: the ledger names a surprise that the chart does not contain; or the pattern it departs from was not stated at least twice before; or most bars around it also carry new chord colours, so it does not stand apart. If the ledger names no surprise, this goal passes.
