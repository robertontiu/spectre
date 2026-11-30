# Review: Song (merged Harmony + Melody)

Derived from [../song.md](../song.md). Only its `[judge]` rules, as goals. How reviewer docs work: [../README.md](../README.md) "How reviewer docs derive".

**Apply first, in full:** [harmony.md](harmony.md) and [melody.md](melody.md). The goals below are the two the merge adds.

**You receive:** the brief, the `harmony` and `melody` layers, the ledger block, the check results and the chord-chart and piano-roll views. **You do not judge** whether the song is good.

## Goals

- `song.general.R4` **Melody and harmony meet at the hook.**
  - Evidence: the hook the ledger names (bars, notes, chords); the melody's highest and longest notes in those bars; the chart's section starts, cadences and named surprise.
  - Fail when: no hook is named; or in the hook's bars neither the melody's high point nor its longest note falls on a harmonic arrival the chart marks.

- `song.general.R5` **Each layer stands alone.**
  - Evidence: the two layer files.
  - Fail when: the chart is incomplete without the melody (bars with no chord where the melody plays), or the melody layer carries chord symbols or voicings, or the motif and phrases are not named for the melody alone.
