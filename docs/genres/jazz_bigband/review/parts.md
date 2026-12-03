# Review: Parts (jazz_bigband)

Derived from [../parts.md](../parts.md). Only its `[judge]` rules, as goals. Read together with the shared reviewer doc [docs/steps/review/parts.md](../../../steps/review/parts.md); how reviewer docs work: [docs/steps/README.md](../../../steps/README.md) "How reviewer docs derive". Floors, never taste.

**You receive:** the brief, the `harmony`, `melody`, `form` and `parts` layers, the ledger block, the check results, a map of who plays where. **You do not judge** the voicings' taste.

## Goals

- `parts.jazz_bigband.R8` **The arrangement is made from the tune.**
  - Evidence: for each background, soli, interlude and shout line, the ledger's named motif; the part; the melody layer.
  - Fail when: a line has no named source motif; or the named motif (or the stated transformation of it) is not in the line; or more than one section is declared new material.

- `parts.jazz_bigband.R9` **Someone has the tune, and its colour changes as planned.**
  - Evidence: per theme and recap section, the part named as carrying the tune; its notes against the melody layer; the form's `texture` per section.
  - Fail when: a theme or recap section has no part carrying the tune; or that part's pitches are not the melody's at some octave; or two successive sections whose `texture` differs are carried by the same instruments in the same voicing type.

- `parts.jazz_bigband.R10` **The shout is the whole band.**
  - Evidence: the sections playing in the shout; the rhythm relation between brass and saxes; the highest written note of the chart and where it is.
  - Fail when: a horn section is tacet through the shout; or the writing is neither concerted nor a call and response; or the chart's highest written note lies outside the shout and its approach.
