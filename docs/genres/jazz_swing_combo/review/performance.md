# Review: Performance (jazz_swing_combo)

Derived from [../performance.md](../performance.md). Only its `[judge]` rules, as goals. Read together with the shared reviewer doc [docs/steps/review/performance.md](../../../steps/review/performance.md); how reviewer docs work: [docs/steps/README.md](../../../steps/README.md) "How reviewer docs derive". Floors, never taste.

**You receive:** the brief, the `melody`, `form`, `parts` and `performance` layers, the ledger block, the check results, the piano roll of the lead over the chords and the timing-deviation view. **You do not judge** whether a solo is good, swings or moves anyone.

## Goals

- `performance.jazz_swing_combo.R8` **Plain first, bent only where marked.**
  - Evidence: each head statement's `statement` field; performed onsets against the melody layer; ornament marks per statement.
  - Fail when: a statement marked `plain` has notes moved off their written places (beyond the steady placement) or carries ornaments on most phrases; or a statement not marked `paraphrase` changes the order of pitches; or a `paraphrase` statement changes pitches or their order.

- `performance.jazz_swing_combo.R9` **Each solo chorus is anchored on the head, and is not the head.**
  - Evidence: the ledger's named head cell per solo chorus; the solo's notes; the melody layer.
  - Fail when: a solo chorus has no named cell, or the named cell does not occur in it; or a solo chorus restates a whole section of the head note for note, or as the head's pitches in even note values.

- `performance.jazz_swing_combo.R10` **Every soloist is performed.**
  - Evidence: per solo section, the soloing instrument's velocities per phrase, its rests and its note values.
  - Fail when: a solo by any instrument has two or fewer velocity levels in most phrases, or no rests, or one note value on every beat throughout. Name the section.
