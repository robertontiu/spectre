# jazz_bigband: Performance

Genre config for [docs/steps/performance.md](../../steps/performance.md). Read that doc whole first. In this genre Performance has three jobs, in this order: the **featured lead** (if there is one) playing the tune; the **sections' phrasing**, where thirteen horns must sound like three instruments; and the **improvised solos**, which are created here and are short.

## The lead and the soloists: the measured part

The same findings as for any jazz soloist (carried from JAZZ.md) [R]: soloists swing less than the drums (mostly under 1.5:1; Nelias et al. 2022; Friberg & Sundström 2002); their downbeats are about 30 ms late at 150 bpm while their offbeats stay with the rhythm section, and listeners hear that as more swing; the delay shrinks at faster tempi.

| Tempo | Soloist placement (`push_ms`) |
|---|---|
| about 120 | +30 to +40 (hand-tuned in JAZZ.md) |
| about 150 | +25 to +30 (measured) |
| 200 and over | +15 to +20 |

The recipe: delay the line by d and set **s_lead = s_ride - d / beat**, so its offbeats meet the ride's. At 140 bpm with the ride at 0.69 and d 30 ms: 0.62 [R: JAZZ.md]. Keep random variation small (2-4 ms): the delay is steady.

## Section phrasing

No measurement of section timing is in the repository, so this part is practice and inference, marked as such.
- **One section, one phrase.** The chairs of a section articulate together: the same attacks, the same note lengths, the same releases, following the lead chair ("lead parts (including first trumpet, first trombone, and first alto sax)") [V: Wikipedia "Big band"]; [B: section-playing practice; not opened].
- **Together, but not identical.** A section built from single horns needs a small timing and tuning spread between chairs or it fuses into one giant horn (instrument-research.md section 4) [R]. The spread is small against the placement: a few milliseconds [hand-tuned].
- **Sections sit with the rhythm section, not behind it.** The soloist's late downbeat is a soloist's habit; an ensemble figure caught by the drums has to land with the drums. Section placement 0 to +10 ms, swing between the lead's and the ride's [I; hand-tuned].
- **Short notes short, long notes full, releases together**; accents on the anticipations [B; not opened].
- **Brass effects belong to the shout:** "falls, doits, turns, and shakes" [V: Wikipedia "Shout chorus"].
- **Mutes change level** as well as colour [V: scoredchanges.com]: a muted passage is played, not mixed, quieter.
- **Dynamics are the chart's.** The section's level follows the form's energy: soft pads under a solo, full at the high point.

## Solos

- They are slots in the chart: half a chorus to two choruses over the blowing changes, with the band entering behind [V: Mossman; scoredchanges.com].
- **Anchored on the tune** and not the tune again (LESSONS.md session 021; session 024) [R].
- **Space:** the stronger combo control runs left the soloist silent for 15-35% of the time; the weakest 5% [R: control-run1-analysis.md 4].
- **The solo answers the backgrounds**: it plays in their gaps and rises with them; its peak comes where the form marks `solo_peak`, usually with "hits in the band and/or bigger backings" [V: Rogers].
- The `sax` has slurs, tongued notes, scoops, falls, growl, subtone and late vibrato, and no altissimo (tenor to E5 sounding) [R: LESSONS.md session 021].
- A written solo passage ("written solo sections" [V: Wikipedia]) is a part: Parts writes it, Performance plays it.

## Lead modes

- `vocal_ready`: no lead sounds; the guide melody is exported; the band's fills are performed in the gaps.
- `voice` (experimental): the engine's voice takes `push_ms` and `swing8` like any track; write 1-3 syllables a second, never sixteenths; `hanami-ro` sings A3-D5; there is no scoop, no delayed vibrato (`svs_vibrato` 0.6-0.8 gives a straighter tone) and no breath control; the engine cannot float a ballad phrase [R: JAZZ.md "What the engine's voice can do"]. No sung jazz track has been approved yet (session 021) [R].

## Rules

- **performance.jazz_bigband.R1** [tool] A soloist or featured lead sits behind the beat by a steady amount (+20 to +40 ms at 100-170 bpm; +10 to +20 at 200 and over) with its offbeats within 12 ms of the ride's. *Check:* `performance.offbeat_lock`. *Source:* Nelias et al. 2022; Friberg & Sundström 2002, via JAZZ.md [R]; edges hand-tuned.
- **performance.jazz_bigband.R2** [tool] A section plays as one: within a concerted passage the chairs' onsets of the same written note lie within 25 ms of each other, their sounding lengths within 20% of the lead chair's, and they are not sample-identical (spread at least 3 ms). *Check:* `performance.section_together`. *Source:* instrument-research.md section 4 [R]; section practice [B]; all three values hand-tuned.
- **performance.jazz_bigband.R3** [tool] Sections land with the rhythm section: a section's mean placement is between 0 and +10 ms, and on marked ensemble figures its onsets are within 15 ms of the drum hit that catches them. *Check:* `performance.figure_lock`. *Source:* [I]; listeners reject discrepancies over about 20-30 ms (Butterfield; Kilchenmann & Senn via JAZZ.md) [R]; hand-tuned.
- **performance.jazz_bigband.R4** [tool] A soloist leaves space: sounding share at most 0.90 over any 8 bars of a solo; no run of more than 8 consecutive eighths at medium tempo. *Checks:* `melody.sounding_share`, `melody.eighth_run`. *Source:* control-run1-analysis.md 4; the combo's control brief [R]; hand-tuned.
- **performance.jazz_bigband.R5** [tool] The solo's highest note and loudest phrase fall where the form marks `solo_peak`, and no note is outside the instrument's range. *Check:* `performance.solo_peak`. *Source:* Rogers [V]; LESSONS.md session 021 [R].
- **performance.jazz_bigband.R6** [tool] The band's dynamics are played: the mean velocity of each horn section differs by at least 0.15 between its softest and loudest section of the chart, and is highest in the `high_point`. *Check:* `performance.section_dynamics`. *Source:* Mossman ("flow of energy (dynamics, density, range...)") [V]; the value is hand-tuned.
- **performance.jazz_bigband.R7** [judge] Each section's chairs share their articulation: within a concerted passage the chairs carry the lead chair's articulation marks (accents, short and long notes, falls) at the same notes. *Source:* Wikipedia "Big band" (lead parts) [V]; section practice [B].
- **performance.jazz_bigband.R8** [judge] Brass effects (falls, doits, shakes) are kept for the high point and its approach: outside sections marked `shout`, `tutti` or `high_point` they occur at most at section ends. *Source:* Wikipedia "Shout chorus" [V].
- **performance.jazz_bigband.R9** [judge] Each improvised solo is anchored on the tune and is not the tune: the ledger names a cell of the tune the solo starts from or returns to, the cell is there, and the solo does not restate a section of the tune note for note. *Source:* LESSONS.md session 021 [R].
- **performance.jazz_bigband.R10** [guide] Phrase a section from its lead chair down: decide the lead's shape, then copy it. *Source:* [B: section practice].
- **performance.jazz_bigband.R11** [guide] Let the soloist rise with the backgrounds and stop before the band's next entry. *Source:* Rogers; Mossman [V].
- **performance.jazz_bigband.R12** [guide] Save the loudest, highest brass for one place. *Source:* scoredchanges.com [V].

## Rule room

**Fixed 25% / free 75%.** The shared value. Fixed: floors (the soloist's placement and space, sections together and with the drums, played dynamics). Free: every solo, every phrase shape, every inflection.

## Shared rules, configured

| Rule | This genre's value | Source |
|---|---|---|
| performance.general.R2 | declared constant placement; SD at most 6 ms for a soloist | JAZZ.md [R] |
| performance.general.R6 | ornament band 0-25%; brass effects as R8 | shared; Wikipedia [V] |
| performance.general.R8 | 100% for the tune wherever a part carries it | melody layer |
| performance.general.R9 | solo notes on beats 1 and 3 fit in at least 70% of cases, tensions as in [harmony.md](harmony.md) | Levine [B]; hand-tuned |
| performance.general.R15 | exposed lines: the featured lead, each section's lead chair in a soli or shout, the soloists | above |

## Ledger block, additions

- **Decisions:** the soloist's `push_ms` and `swing8`; each section's placement, spread and articulation plan; where the effects are; per solo, its tune cell and peak.
- **Locked:** the solos; the sections' placement.
- **Open items:** backgrounds that crowd a solo (for Parts: X → A).

## Checks needed

| Check id | What it measures | Value here | Threshold source | Rules |
|---|---|---|---|---|
| `performance.offbeat_lock` | soloist's `push_ms` by tempo; offbeats against the ride's | +20 to +40, +10 to +20; within 12 ms; error | JAZZ.md; hand-tuned | R1 |
| `performance.section_together` (new) | per concerted passage: onset spread across chairs; length ratio to the lead chair | 3-25 ms; within 20%; warn | hand-tuned | R2 |
| `performance.figure_lock` (new) | section mean placement; section onsets against the drum hit on marked figures | 0 to +10 ms; within 15 ms; warn | hand-tuned | R3 |
| `melody.sounding_share`, `melody.eighth_run` | soloist's sounding share per 8 bars; longest eighth run | at most 0.90; at most 8; warn and error | combo control runs | R4 |
| `performance.solo_peak` | peak position against `solo_peak`; range | inside; error | Rogers [V] | R5 |
| `performance.section_dynamics` (new) | per horn section: mean velocity per form section; its range; where it peaks | range at least 0.15; peak in `high_point`; warn | hand-tuned | R6 |
| `performance.velocity_shape`, `performance.timing_feel`, `performance.articulation_variety`, `performance.breath`, `performance.long_note_motion`, `performance.ornament_density`, `performance.loudness_span`, `performance.melody_intact`, `melody.chord_fit`, `performance.vocal_ready` | as shared, with the values above | see above | shared | shared R1-R10 |

## Sources

- [V] Wikipedia "Big band", "Shout chorus"; Rogers; Mossman; scoredchanges.com (URLs in [workflow.md](workflow.md)).
- [R] docs/JAZZ.md "The swing feel in numbers", "The voice"; docs/LESSONS.md session 021; docs/v2/instrument-research.md section 4; docs/v2/control-run1-analysis.md 4.
- [B] section-playing practice as taught in big-band methods (for example R. Wright, *Inside the Score*); not opened, and no measurement of section timing was found. This is the weakest-sourced part of the genre.
