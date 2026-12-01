# Review: Parts (caroling_crooner)

Derived from [../parts.md](../parts.md). Only its `[judge]` rules, as goals. Read together with the shared reviewer doc [docs/steps/review/parts.md](../../../steps/review/parts.md); how reviewer docs work: [docs/steps/README.md](../../../steps/README.md) "How reviewer docs derive". Floors, never taste.

**You receive:** the brief, the `harmony`, `melody`, `form`, `groove` and `parts` layers (and `performance` when this is a re-run after Performance), the ledger block with each track's function per section, the check results, the piano roll of orchestra and lead. **You do not judge** whether the voicings are beautiful or the fills are inventive.

## Goals

- `parts.caroling_crooner.R6` **Under the lead the orchestra holds or rests.**
  - Evidence: per section the lead carries: each orchestral track's declared function; its notes against the lead's notes and rests; the `parts.fills_in_gaps` result.
  - Fail when: an orchestral track with no declared function plays in such a section; or a track declared as fill or answer has most of its notes while the lead sounds; or a moving line under the lead is declared neither counter-line nor doubling. Name the section and the track.

- `parts.caroling_crooner.R7` **The orchestra builds across the routine.**
  - Evidence: orchestral tracks sounding per section and their highest note; the first A of the first statement; the return; the ledger.
  - Fail when: the return has neither more sounding orchestral tracks nor a higher top voice than the first statement, or the first A of the first statement already carries fills, and the ledger gives no reason.

- `parts.caroling_crooner.R8` **The handover's tune is played.**
  - Evidence: the sections the form hands over (`lead` not the main lead, or `interlude`); the notes of the track named there against the melody layer; the main lead's notes in that section.
  - Fail when: the named track does not carry the tune (or the phrase the ledger names) in that section; or the main lead sounds through it. Passes when the form has no handover.

- `parts.caroling_crooner.R9` **The seasonal colours are punctuation.**
  - Evidence: per colour track (`palette.marks.colour`, role `bells`, sleigh bells): the bars in which it sounds over the track's bars; the ledger's list of where each sounds.
  - Fail when: a colour track sounds in half or more of the track's bars; or the ledger does not name where it sounds.
