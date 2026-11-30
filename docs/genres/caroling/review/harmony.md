# Review: Harmony (caroling)

Derived from [../harmony.md](../harmony.md). Only its `[judge]` rules, as goals. Read together with the shared reviewer doc [docs/steps/review/harmony.md](../../../steps/review/harmony.md); how reviewer docs work: [docs/steps/README.md](../../../steps/README.md) "How reviewer docs derive". Shared goals plus these: 7 goals.

**You do not judge** whether the harmonisation is beautiful or inventive.

## Goals

- `harmony.caroling.R5` **Cadences are where the idiom puts them.**
  - Evidence: the chord chart of each verse form; the phrase ends marked in the melody layer.
  - Fail when: the verse's last phrase does not end with a perfect (V-I) or plagal (IV-I) cadence on the tonic; or the verse has no open cadence (a half cadence or a cadence in the dominant) at its middle phrase end; or a secondary dominant stands in the middle of a phrase with no cadence following it. Name the bars. A form marked `reharmonised` is checked only for its final tonic.

- `harmony.caroling.R6` **A re-harmonised form really is one, and leaves the tune alone.**
  - Evidence: the plain and the `reharmonised` section forms; the melody layer; the ledger.
  - Fail when: fewer than a quarter of the chords differ between the two forms; or the ledger does not say which verse the form is for; or the re-harmonisation is tied to a request to change a note of a given melody. If there is no `reharmonised` form, this goal passes.

- `harmony.caroling.R7` **The harmonisation is stated to be the track's own.**
  - Evidence: the ledger block.
  - Fail when: the ledger does not state that the harmonisation was written for this track; or it names a published arrangement, hymnal setting or arranger as the source of the chords or the bass.
