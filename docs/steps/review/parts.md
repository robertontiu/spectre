# Review: Parts

Derived from [../parts.md](../parts.md). Only its `[judge]` rules, as goals. How reviewer docs work: [../README.md](../README.md) "How reviewer docs derive".

**You receive:** the brief, the `parts` layer, the harmony, melody, groove and form layers, the ledger block (and the harmony and form blocks before it), the check results (including `warn` results) and the instrument-map and piano-roll views. **You do not judge** whether the arrangement is rich, tasteful or idiomatic beyond what the genre's reviewer doc asks, or whether a voicing is a good one.

## Goals

- `parts.general.R10` **Every part has a function, and none is duplicated in the same register.**
  - Evidence: the function the ledger or layer states for each part; each part's register per section.
  - Fail when: a part has no stated function; or two parts in the same section share a function and an octave range and neither is declared a doubling. Name the parts and the section.
  - Also fail when (retro 031-crawl-out, P1): a part plays in a section that none of its stated functions covers (one function given for the whole track while its notes there do another job).

- `parts.general.R11` **Counter-melodies and fills answer the lead.**
  - Evidence: parts named as counter-melody or fill; their note onsets against the lead's notes and rests (piano roll).
  - Fail when: such a part plays most of its notes while the lead is moving and is silent or held in the lead's gaps. If no part is named as a counter-melody or fill, this goal passes.

- `parts.general.R12` **The parts follow the form.**
  - Evidence: the form's declared energy per section and its in/out map; the parts' density, register and voicings in adjacent sections.
  - Fail when: two adjacent sections with different declared energy have identical accompaniment (same notes, same parts); or a section the form thins for the lead carries the same accompaniment as the full sections.

- `parts.general.R13` **Harmonic turns are taken by every part.**
  - Evidence: surprises and key changes marked in the harmony ledger; each pitched part at that bar.
  - Fail when: a pitched part continues on the previous chord or key across the turn and the ledger does not name it a deliberate pedal. If the harmony ledger marks no turn, this goal passes.
