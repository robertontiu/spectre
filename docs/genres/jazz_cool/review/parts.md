# Review: Parts (jazz_cool)

Derived from [../parts.md](../parts.md). Only its `[judge]` rules, as goals. Read together with the shared reviewer doc [docs/steps/review/parts.md](../../../steps/review/parts.md); how reviewer docs work: [docs/steps/README.md](../../../steps/README.md) "How reviewer docs derive". Shared goals plus these: 8 goals.

**You do not judge** whether the counterpoint is elegant, the voicings are good or the arrangement is idiomatic beyond these goals.

## Goals

- `parts.jazz_cool.R5` **Something written accompanies every head statement.**
  - Evidence: the form's head sections; each part's stated function; the notes of the pitched parts in those sections (instrument map, piano roll); the palette's line instruments.
  - Fail when: in a head statement no pitched part other than the bass and the comper plays with a stated function of counter-melody, harmonised line, guide-tone line or answer and fill, and the palette has two or more line instruments. Name the section.

- `parts.jazz_cool.R6` **Backgrounds stay behind the solo.**
  - Evidence: parts playing in solo sections other than bass, drums and comper; their entry bar; their note lengths against the head's counter-line; the ledger's list of exposed lines.
  - Fail when: a background starts on the solo's first bar; or it is as dense as or denser than the head's counter-line; or the ledger lists it as an exposed line. If no background is written, this goal passes.

- `parts.jazz_cool.R7` **The comper makes room for the horn choir.**
  - Evidence: passages declared `harmonised` or `counter` with three or more horns; the comper's notes there; the ledger.
  - Fail when: the comper plays through such a passage as densely as elsewhere and the ledger gives no reason. With `chordal: none` this goal passes.

- `parts.jazz_cool.R9` **Without a piano, a named voice carries the guide tones.**
  - Evidence: the palette's `chordal`; the ledger's statement per section; the `parts.chart_fidelity_by_chordal` result per section.
  - Fail when: `chordal` is `none` and a section has no named guide-tone voice, or the check result for a section is under the configured share with no entry in the ledger's open items. Otherwise this goal passes.
