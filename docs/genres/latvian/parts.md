# Latvian folk for trap: Parts (genre config)

Adds to [docs/steps/parts.md](../../steps/parts.md). The folk accompaniment roles and the second lines. The 808 is not here (Groove); an acoustic bass instrument, where one is cast, is. Tags: [V] verified, [B] book, [R] sourced or measured, [I] inference, hand-tuned (docs/steps/README.md "Evidence labels"); an id such as S3 names the source in the genre README.

## Roles and textures of the tradition

- **Teikšana** (south-west Kurzeme, the Suiti; north Latgale): the *teicēja* calls the verse; the *locītāja* repeats the same text, often lower; the *vilcējas* ("pullers") hold the drone. After half of the quatrain the repeater enters while the drone sounds [R S46].
- **Drone types**: the bagpipe-type drone (one held tone) and the syllabic drone (the text spoken on one pitch); the Suiti's variable drone; a "sharp, intense" drone timbre [R S46].
- **The half part (pusbolss)** of north and north-east Latgale: a single high, penetrating upper line that enters after the half-cadence or just before the cadence, never at the start; in thirds to the main part or an octave above the lower part; "performed powerfully, at a slow tempo" [R S46].
- **Thirds with the melody on top** in Latgale and Augšzeme; the Auleja bolsi style; a rudimentary drone in Sēlija; wedding antiphony between two groups [R S92].
- **The kokle** strikes and strums (low damped strings, open-fifth strums); an arpeggio turns it into a pastoral postcard. Kurzeme type: small, 5-9 strings, on the lap; Latgale type: larger, with a "wing", up to 12 strings [R S93].
- **On instruments** (the default lead mode) the roles go to instruments: the call to the lead, the repeat to a second instrument or the lead's lower octave, the drone to the dūdas, the kokle's low strings or a held tone ([performance.md](performance.md) "Lead modes").

## Rules

- **parts.latvian.R1** [tool] At 150-400 Hz no more than 4 sources lie within 10 dB of each other in the peak section, and the 808's register stays free: no part other than a declared acoustic bass has sustained notes below 100 Hz. *Checks:* `clarity.lowmid_crowd`, `clarity.low_end_owner`. *Source:* drone, second lines and plucked strings all crowd 300-400 Hz (a boxy master, +6.7 dB at 315 Hz in a first trial) [R S35]; [R S70]; the count is the shared hand-tuned default.
- **parts.latvian.R2** [tool] Over a `drone` section the parts stay in the declared mode: their pitch classes are tones of the mode, except notes marked `passing`, `ornament` or `clash`. *Check:* `parts.chart_fidelity`, configured for drones (allowed tones = the mode). *Source:* [R S94]; parts.general.R3 [R]; the 95% share is the shared default.
- **parts.latvian.R3** [judge] Each folk part has a role of the tradition, named in the ledger (lead support, afterbeat or rhythm figure, drone, repeat or answer, second line, signal), and plays as that role does: an afterbeat instrument is on the off-beats, a drone holds, an answer follows its call. *Source:* [R S95].
- **parts.latvian.R4** [judge] Second lines are of a documented texture, named in the ledger: call, repeat and drone (the repeat after the call, on the same notes, often lower); a bagpipe-type or syllabic drone on the tonic or fifth; the half part (entering late in the phrase, in thirds or at the octave); thirds with the melody on top (Latgale, Augšzeme); antiphony between two groups. *Source:* [R S96].
- **parts.latvian.R5** [guide] Write answers and counter-lines into the lead's rests; a trap counter-melody comes after the drums, the melody and the 808 exist. *Source:* parts.general.R11 [R]; [V S97].
- **parts.latvian.R6** [guide] Balance the folk band by who plays and in which octave before any EQ: move a drone up an octave, thin the plucked chords, take a second line out. *Source:* [R S98].

## Rule room

**Fixed 50% / free 50%**, as shared (tested as bounds). Fixed: the low-mid and low-end bounds, the mode over a drone, a named role per part, a documented texture for second lines. Free: which roles and textures, every note of them, how many parts.

## Shared rules, configured

| Shared rule | Value in this genre | Source |
|---|---|---|
| parts.general.R4 | applies only to a declared acoustic bass part; the 808 is checked in Groove | [R S99] |
| parts.general.R5 | heterophony and unison doublings of the lead are declared doublings and exempt from `parts.lead_clearance` | [R S100] |
| parts.general.R7 | `parts.voice_motion` applies to chordal parts only; drones and heterophonic lines are exempt | [I] |
| parts.general.R9 | `parts.parallels` off (shared default): parallel thirds, unisons and octaves are the idiom | [R S39] |

## Checks needed

| Check id | What it measures | Threshold in this genre | Threshold source | Rules |
|---|---|---|---|---|
| `clarity.lowmid_crowd` | existing: sources within 10 dB at 150-400 Hz in the peak section | at most 4; warn | [R S101]; [R S37] | R1 |
| `clarity.low_end_owner` | sustained energy below 100 Hz in parts other than a declared bass | at least 12 dB down; warn | hand-tuned (shared) | R1 |
| `parts.chart_fidelity` | per drone section: pitch classes of the parts against the declared mode | 95% of spans; error | shared share; mode from Melody | R2 |

