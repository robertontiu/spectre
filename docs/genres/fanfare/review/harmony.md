# Review: Harmony (fanfare)

Derived from [../harmony.md](../harmony.md). Only its `[judge]` rules, as goals. Read together with the shared reviewer doc [docs/steps/review/harmony.md](../../../steps/review/harmony.md); how reviewer docs work: [docs/steps/README.md](../../../steps/README.md) "How reviewer docs derive". Shared goals plus these: 5 goals. Floors, never taste.

**You receive:** the `harmony` layer, the locked `melody` layer with its marks, the ledger block, the check results, the chord-chart view. **You do not judge** the choice of chords.

## Goals

- `harmony.fanfare.R4` **Each strain's chart closes on the chord of its centre.**
  - Evidence: the charts; `melody.marks.strains` (each strain's `centre`); which chart each strain uses (`melody.marks.on`, or the names).
  - Fail when: the last chord of a strain's chart does not have the strain's declared centre as its root. A chart marked as a drone on the centre passes.

