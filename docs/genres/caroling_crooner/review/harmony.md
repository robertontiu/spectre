# Review: Harmony (caroling_crooner)

Derived from [../harmony.md](../harmony.md). Only its `[judge]` rules, as goals. Read together with the shared reviewer doc [docs/steps/review/harmony.md](../../../steps/review/harmony.md); how reviewer docs work: [docs/steps/README.md](../../../steps/README.md) "How reviewer docs derive". Floors, never taste.

**You receive:** the brief, the `harmony` layer (charts, `marks.chorus_form`, `marks.sections`, `marks.given_chart`), the `melody` layer, the ledger block, the check results, the chord chart view. **You do not judge** whether the progression is beautiful or the shadow chord is well placed.

## Goals

- `harmony.caroling_crooner.R5` **The home key is major, unless asked otherwise.**
  - Evidence: the locked key in the ledger block; the brief; for a given carol, the source's key.
  - Fail when: the locked key is minor, the brief does not ask for a minor song, and the tune is not a given minor carol.

- `harmony.caroling_crooner.R6` **A given tune's harmony is kept.**
  - Evidence: `marks.given_chart` against the chorus chart; the keys in `marks.sections`; the `harmony.given_roots` and `melody.chord_fit` results.
  - Fail when: a section of the chorus is in a key other than the home key and is not a lift the ledger names; or the tonic chord of the source is replaced where the tune cadences; or a strong-beat note of the given melody is neither a chord tone nor an allowed tension of the chord under it. Passes for an original song.

- `harmony.caroling_crooner.R7` **The introduction and the ending use the song's own harmony.**
  - Evidence: the introduction's and the ending's charts against the chorus chart; the ledger block.
  - Fail when: the introduction's or the ending's chords are not drawn from the chorus (its last phrase, a turnaround of the key, a held tonic sixth or major seventh) and the ledger names no other choice with a reason.
