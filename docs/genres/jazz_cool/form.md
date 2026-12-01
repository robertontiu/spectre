# Cool jazz: Form (genre config)

Adds to [docs/steps/form.md](../../steps/form.md). Form owns the **roadmap**: how many times the chorus form is played, who has it each time, and the arranged sections around it. The chorus form itself is Harmony's.

## The roadmap in this genre

| Section | Length | What happens | Source |
|---|---|---|---|
| Intro | 4-8 bars, written | horns alone, a canon or a pedal figure, or the rhythm section setting the feel; not a vamp-until-ready | [R: reference.md "Form and arrangement"] for the length (hand-tuned there); classical procedures [V: Wikipedia "Cool jazz"; Carnegie Hall] |
| Head | one chorus | the lead plays the head with the counter-line or harmonised horns; drums on brushes, bass in two or walking | [V: Wikipedia "Birth of the Cool" ("Move")] |
| Solos | **1-2 choruses each, often half a chorus**; 1-3 soloists | over the head's changes; backgrounds may enter in the second half | measured: 2 choruses median, 67 s median for 54 cool solos [R: reference.md] |
| Ensemble passage or interlude | 8-32 bars, written | a harmonised line for the horns, a fugue-like exchange, a modulation, or the drums trading with the ensemble | "formal arrangements" [V: Wikipedia "Cool jazz"]; the MJQ's classical forms [V] |
| Out head | one chorus, or the last half | as the head, or varied: the counter-line on top, a key change only if the tune bears it | [R: reference.md] |
| Ending | 2-8 bars, written | a composed coda, a ritardando onto a held chord, or the last 2-4 bars repeated (the tag) | [R: reference.md "Form and arrangement"] |

**Length.** See [brief.md](brief.md) for the measured range. The nonet's sides were about three minutes because they were made for 78 rpm discs [V: "Birth of the Cool"]; that is the short end and is a period constraint, not a target.

**Rate of change.** Something changes every chorus [R: reference.md]: who leads, whether the counter-line plays, the drummer's tools, the bass's two or four, a background entering. Inside a chorus the texture changes at the bridge.

**Energy.** The curve is shallow. The genre is "moderate volume" throughout [V: Columbia Jazz Glossary]; the peak is the ensemble passage or the out head, reached by adding voices and moving the drummer to sticks, not by loudness.

## Shared rules, configured

| Rule | Value here | Source |
|---|---|---|
| form.general.R1, phrase unit | 4 bars; sections of the chorus form's length; a 2-bar break or pickup section is `irregular` with its reason | [B: Berliner] |
| form.general.R3, energy span | at least 3 LU between the quietest and the loudest section (shared default 4); rank correlation as shared | "moderate volume" [V]; the value is hand-tuned and has no session behind it |
| form.general.R6, `events.drought_bars`, `events.highlight_drought` | `warn` only | calibrated on DJ and song genres [R: PRODUCTION.md 4c]; never run on swing |
| form.general.R6, `loops.run_bars` | over 8 bars; `warn` | as above |
| form.general.R7, `tension.respiro_rise` | off | off outside DJ genres by default (shared) |
| form.general.R8, simultaneous roles | at most 5 (shared default); a harmonised horn group counts as one role | [B: Owsinski]; the grouping is [I] |
| form.general.R13, endings | a fade-out is not available: the ending is written | [R: reference.md "Form and arrangement"]; [I] for excluding the fade (period fades exist on some 1950s sides) |

## Rules

- **form.jazz_cool.R1** [tool] Improvised solo sections take at most half of the track's bars, and no single solo runs longer than 2 choruses (3 where the chorus form is the 12-bar blues). *Check:* `form.section_share`. *Source:* arrangement and composition over improvised solos [V: Carnegie Hall; Wikipedia "West Coast jazz"]; measured solo length, median 2 choruses and middle half 1-3 [R: reference.md "Measured on the Weimar Jazz Database"]; the 50% share is hand-tuned.
- **form.jazz_cool.R2** [tool] Every section's bars are a whole or a marked half of a section form declared in the harmony layer (the chorus form, the intro, an interlude, the coda), and the head is stated complete at least once near the start and once near the end (the last statement may be the last half). *Check:* `form.references_resolve` (the sections), `form.head_statements` (the head near the start and the end). *Source:* the head arrangement [B: Berliner 1994; R: reference.md]; "Budo" bookends its solos [V: "Birth of the Cool"].
- **form.jazz_cool.R3** [judge] Every chorus after the first differs from the one before it in at least one arranged element that the form names: who has the line, the counter-line or background in or out, the drummer's tools, the bass's feel, a stop-time or break. *Source:* "something changes every chorus" [R: reference.md "Form and arrangement"].
- **form.jazz_cool.R4** [judge] The roadmap has at least one written section that is neither a head statement nor a solo (an arranged intro, an interlude, an ensemble passage, a composed ending); for a group of four or fewer the ledger may instead name the head's counter-line as the written element. *Source:* formal arrangements [V: Wikipedia "Cool jazz"]; composition and arrangement emphasised [V: "West Coast jazz"]; the pianoless quartet's counterpoint [V: Wikipedia "Gerry Mulligan"].
- **form.jazz_cool.R5** [guide] Give the first solo to the instrument that did not have the head, and bring a soft background in for its second half: the listener hears the arrangement return before the soloist has finished. *Source:* [B: Nestico]; [I].
- **form.jazz_cool.R6** [guide] The peak can be the quietest dense moment: all the horns in close harmony at mezzo-piano. Do not reach for a shout chorus; that belongs to the big band. *Source:* horns blended "like a choir" [V: "Birth of the Cool"]; form.general.R16.
- **form.jazz_cool.R7** [guide] A classical device (a canon at the bar, a fugue exposition on the head's first phrase, a rondo with the head as refrain) is available once per track, as the intro, the interlude or the plan itself. *Source:* [V: Carnegie Hall; Wikipedia "Cool jazz"].
- **form.jazz_cool.R8** [guide] Prefer a second soloist or the ensemble passage to a longer solo when the track needs length. *Source:* [R: reference.md, "use a second solo chorus or trading fours for a longer track"], adapted [I].

## Rule room

**Fixed 75% / free 25%**, as shared (tested and inferred). Fixed: the caps on the solos' share and length, sections that are a whole or a marked half of a declared section form, the complete head, a named arranged change in every chorus after the first, at least one written section that is neither head nor solo. Free: the number of choruses, who has each, the order of the arranged sections, the arc. First value; derivation of the shared values: [control-run1-analysis.md](../../v2/control-run1-analysis.md).

## Checks needed

| Check id | What it measures | Default here | Threshold source | Rules |
|---|---|---|---|---|
| `form.section_share` (new) | share of the track's bars in sections typed `solo`; choruses per solo | at most 50%; at most 2 (3 for a 12-bar form); warn | Weimar measurement; share hand-tuned | R1 |
| `form.references_resolve` | as shared | error | shared | R2, form.general.R2 |
| `form.head_statements` | a complete head (adjacent head sections covering the chorus form) starting in the first third of the track's bars, and a head (complete or its last half) ending in the last third | error | this config | R2 |
| `form.bar_counts` | as shared, with the brief's length range | error | brief.md | form.general.R1 |
| `form.energy_curve` | rank correlation as shared; span | at least 0.7; at least 3 LU; warn | hand-tuned | form.general.R3 |
| `seams.unprepared_swap`, `coherence.two_songs` | as shared | shared | shared | form.general.R4, R5 |
| `events.drought_bars`, `events.highlight_drought`, `loops.run_bars` | as shared | warn | not calibrated on swing | form.general.R6 |
| `tension.respiro_rise` | | off | shared default | form.general.R7 |
| `form.simultaneous_roles` | a declared harmonised group counts once | at most 5; warn | hand-tuned | form.general.R8 |

## Sources

[V] Wikipedia "Cool jazz", "Birth of the Cool", "West Coast jazz", "Gerry Mulligan"; Carnegie Hall "Cool Jazz"; Columbia Jazz Glossary. [B] Berliner 1994; Nestico. [R] [reference.md](reference.md); docs/PRODUCTION.md 4c.
