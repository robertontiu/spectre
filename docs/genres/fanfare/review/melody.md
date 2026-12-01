# Review: Melody (fanfare)

Derived from [../melody.md](../melody.md). Only its `[judge]` rules, as goals. Read together with the shared reviewer doc [docs/steps/review/melody.md](../../../steps/review/melody.md); how reviewer docs work: [docs/steps/README.md](../../../steps/README.md) "How reviewer docs derive". Shared goals plus these: 6 goals. Floors, never taste.

**You receive:** the brief, the `melody` layer with its marks, the ledger block, the check results, the piano-roll view. **You do not judge** whether the tune is a good one.

## Goals

- `melody.fanfare.R4` **Each strain is a period.**
  - Evidence: the melody patterns named in `melody.marks.strains`; the piano-roll view.
  - Fail when: a declared strain's second half does not restate its first half's opening (at the same pitch or a step away, for at least the first beat's notes); or the two halves end on the same note with the same rhythm, so that nothing sets the close apart. A given (borrowed) tune is exempt: it keeps its own phrase shape.

- `melody.fanfare.R5` **At least two strains, and the ledger says what sets them apart.**
  - Evidence: `melody.marks.strains`; the ledger's decisions.
  - Fail when: only one strain is declared and the ledger gives no reason; or two or more are declared and the ledger does not name the difference (another centre, another mode, another register); or the named difference is not in the notes (the same centre and the same range within a tone).

