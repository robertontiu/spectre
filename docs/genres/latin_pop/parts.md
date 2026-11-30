# Latin pop: Parts (genre config)

Adds to [docs/steps/parts.md](../../steps/parts.md). Runs merged with Palette ([workflow.md](workflow.md)). The bass is **not** here (Groove wrote it). Parts writes the guitars, piano, strings and pads on the strum template Groove recorded.

## The parts by strand

- **Segunda (bachata):** all eight 8ths, "with low 'bass' notes on downbeats one, three, and four"; at its entrance it "strums every upbeat and the second downbeat", a syncopated feel against the percussion [R: palette.md "Instruments and roles"; patterns in groove.md].
- **Requinto as accompaniment:** an "ascending or descending arpeggiated chord", one note on each 8th; it fills phrase ends with runs in thirds or sixths; in the mambo it solos (the solo's notes are created in Performance) [R: palette.md; harmony.md, craft].
- **Bolero, ballad, acoustic:** guitar or piano "arpeggios, broken chords, or soft syncopated hits"; piano or strings as a pad layer in the ballad [R: palette.md].
- **Urbano:** pads and plucks over the kit; an acoustic guitar or cuatro figure [R: reference.md C].

## Rules

- **parts.latin_pop.R1** [tool] The rhythm guitar follows the strum template in the groove ledger: its onsets agree with the template in at least 80% of steps, outside bars marked `fill` or `variant`. *Check:* `groove.cell_match`, applied to the part named as the segunda. *Source:* [R: groove.latin_pop.R7; Ubisoft part 3]; 80% hand-tuned; warn. `bachata` only.
- **parts.latin_pop.R2** [judge] An answer exists and stays out of the line: the ledger names the part that answers the lead (the requinto under a voice or guide melody, a second guitar or piano under an instrumental lead), and its notes fall in the gaps the melody ledger marked. *Source:* [R: reference.md "The shared core" 4; melody.latin_pop.R3]; "the requinto answers in the gaps instead of playing through the words, which is the genre's own call-and-response and the cheapest unmasking there is" [R: voice.md].
- **parts.latin_pop.R3** [guide] Give the accompaniment's middle away: the segunda sits an octave lower in feel than the lead; pads and strings one at a time. *Source:* "the accompaniment leaves the middle for it" [R: reference.md "Configuration", Role].
- **parts.latin_pop.R4** [guide] Strings in a ballad or bolero are a swell or a pad for some sections, not a bed under all of them. *Source:* the melodrama and wedding-band neighbours [R: brief.md]; [I].
- **parts.latin_pop.R5** [guide] Under a sung or guide line, move instruments off the beats that carry soft consonants: it recovered more words than level did. *Source:* LESSONS.md "The smallest section must be the clearest (014)" [R].

## Rule room

**Fixed 50% / free 50%.** The shared value ([docs/steps/README.md](../../steps/README.md) "Rule room"); this config gives no reason to fix more.

## Shared rules, configured

| Rule | Value here | Source |
|---|---|---|
| parts.general.R3 (`parts.chart_fidelity`) | tensions of [harmony.md](harmony.md) "Targets" | hand-tuned |
| parts.general.R4 (`bass.follows_chart`) | not run here (the bass is in Groove) | V2 2.1 |
| parts.general.R7 (`parts.voice_motion`) | strummed guitar parts exempt (chord shapes move in blocks) | [I] |
| parts.general.R9 (`parts.parallels`) | off (default) | |

## Shared rules, overridden

- parts.general.R4: off. Reason: the bass is written in Groove in this genre (V2 2.1); groove.latin_pop.R4 runs the same check there.

## Checks needed

| Check id | What it measures | Value here | Threshold source | Rules |
|---|---|---|---|---|
| `groove.cell_match` | the segunda's onsets against the strum template | 80%; warn; `bachata` only | hand-tuned | R1 |
| `bass.follows_chart` | shared | off at this step | V2 2.1 | shared R4 |
