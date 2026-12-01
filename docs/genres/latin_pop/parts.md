# Latin pop: Parts (genre config)

Adds to [docs/steps/parts.md](../../steps/parts.md). Runs merged with Palette ([workflow.md](workflow.md)). The bass is **not** here (Groove wrote it). Parts writes the guitars, piano, strings and pads on the strum template Groove recorded. Source ids resolve in the genre's README.

## The parts by strand

- **Segunda (bachata):** all eight 8ths, with low "bass" notes on downbeats 1, 3 and 4; at its entrance it strums every upbeat and the second downbeat, a syncopated feel against the percussion [S S1] ([palette.md](palette.md) "Instruments and roles"; patterns in [groove.md](groove.md)).
- **Requinto as accompaniment:** an ascending or descending arpeggiated chord, one note on each 8th [S S1]; it fills phrase ends with runs in thirds or sixths (craft); in the mambo it solos (the solo's notes are created in Performance).
- **Bolero, ballad, acoustic:** guitar or piano arpeggios, broken chords or soft syncopated hits; piano or strings as a pad layer in the ballad [S S4].
- **Urbano:** pads and plucks over the kit; an acoustic guitar or cuatro figure [S S14].

## Rules

- **parts.latin_pop.R1** [tool] The rhythm guitar follows the strum template in the groove ledger: its onsets agree with the template in at least 80% of steps, outside bars marked `fill` or `variant`. *Check:* `groove.cell_match`, applied to the part named as the segunda. *Source:* groove.latin_pop.R7 [S S1]; 80% hand-tuned; warn. `bachata` only.
- **parts.latin_pop.R2** [judge] An answer exists and stays out of the line: the ledger names the part that answers the lead (the requinto under a voice or guide melody, a second guitar or piano under an instrumental lead), and its notes fall in the gaps the melody ledger marked. *Source:* a lead that is answered, shared across strands [S S1, S16, S17]; melody.latin_pop.R3; an answer in the gaps instead of through the line is the genre's own call and response and the cheapest unmasking there is [I].
- **parts.latin_pop.R3** [guide] Give the accompaniment's middle away: the segunda sits an octave lower in feel than the lead; pads and strings one at a time. *Source:* the accompaniment leaves the middle for the lead [S S1, S10].
- **parts.latin_pop.R4** [guide] Strings in a ballad or bolero are a swell or a pad for some sections, not a bed under all of them. *Source:* the melodrama and wedding-band neighbours ([brief.md](brief.md)); [I].
- **parts.latin_pop.R5** [guide] Under a sung or guide line, move instruments off the beats that carry soft consonants: it recovered more words than level did. *Source:* [M M5].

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
