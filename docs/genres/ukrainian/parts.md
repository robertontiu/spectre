# Ukrainian folk for trap: Parts (genre config)

Adds to [docs/steps/parts.md](../../steps/parts.md). The folk accompaniment roles and the second lines. The 808 is not here (Groove); an acoustic bass instrument, where one is cast, is. Tags: [V] verified, [B] book, [R] sourced or measured, [I] inference, hand-tuned (docs/steps/README.md "Evidence labels"); an id such as S3 names the source in the genre README.

## Roles and textures of the tradition

- **Troisti muzyky**: violin with sopilka or tsymbaly or accordion, and a buben; the players improvise on dance tunes [R S88].
- **Bandura and tsymbaly as rhythm, not ornament** (ONUKA); the lira's drone with its buzzing trompette; trembita calls between sections [R S99].
- **The documented textures are lines** [R S100]:
  - *unison*, richly ornamented, each player's figures slightly different under one outline (Podillia); monophony in the Carpathians;
  - *consonant and ornamental heterophony*: voices split mostly in thirds; one holds a tone while another ornaments (Polissia; widening southward);
  - *dissonant heterophony*: three-step scales, seconds and clusters until all converge at the cadence (the north border only; now rare);
  - *drone diaphony*: one line ornaments within a third or fourth over a group drone on the first degree, "very high" (the Desna basin and the mouth of the Pripyat; women's spring-summer and wedding songs);
  - *two-register heterophony*: the group in chest register, one line an octave above ("thin voice", sharp, no vibrato) (Middle Dnipro);
  - *functional two-part*: a heterophonic group "bas" plus a solo upper line ("vyvid", "pidholosok") with its own shape, cadencing at the octave (formed in the Middle Dnipro region in the 18th century, now national);
  - *Cossack song*: the lead starts, a second enters higher, the group joins in middle and low registers (the texture carries no martial meaning by itself).
- **Every one of them closes to a unison or an octave at the stanza end.** Stacked or parallel open fifths and fourths are not among them.

## Rules

- **parts.ukrainian.R1** [tool] At 150-400 Hz no more than 4 sources lie within 10 dB of each other in the peak section, and the 808's register stays free: no part other than a declared acoustic bass has sustained notes below 100 Hz. *Checks:* `clarity.lowmid_crowd`, `clarity.low_end_owner`. *Source:* drone, second lines and plucked strings all crowd 300-400 Hz (a boxy master, +6.7 dB at 315 Hz in a first trial) [R S55]; [R S72]; the count is the shared hand-tuned default.
- **parts.ukrainian.R2** [tool] Over a `drone` section the parts stay in the declared mode: their pitch classes are tones of the mode, except notes marked `passing`, `ornament` or `clash`. *Check:* `parts.chart_fidelity`, configured for drones (allowed tones = the mode). *Source:* [R S101]; parts.general.R3 [R]; the 95% share is the shared default.
- **parts.ukrainian.R3** [judge] Each folk part has a role of the tradition, named in the ledger (lead support, afterbeat or rhythm figure, drone, repeat or answer, second line, signal), and plays as that role does: an afterbeat instrument is on the off-beats, a drone holds, an answer follows its call. *Source:* [R S102].
- **parts.ukrainian.R4** [judge] Second lines are of a documented texture, named in the ledger: unison with differing ornaments; consonant or ornamental heterophony (thirds; a held tone against an ornamented one); dissonant heterophony (seconds closing to a unison); drone diaphony; two-register heterophony (an octave above); functional two-part (a group bass and a solo upper line cadencing at the octave); the Cossack three-layer entry. *Source:* [R S103].
- **parts.ukrainian.R5** [guide] Write answers and counter-lines into the lead's rests; a trap counter-melody comes after the drums, the melody and the 808 exist. *Source:* parts.general.R11 [R]; [V S104].
- **parts.ukrainian.R6** [guide] Balance the folk band by who plays and in which octave before any EQ: move a drone up an octave, thin the plucked chords, take a second line out. *Source:* [R S105].

## Rule room

**Fixed 50% / free 50%**, as shared (tested as bounds). Fixed: the low-mid and low-end bounds, the mode over a drone, a named role per part, a documented texture for second lines. Free: which roles and textures, every note of them, how many parts.

## Shared rules, configured

| Shared rule | Value in this genre | Source |
|---|---|---|
| parts.general.R4 | applies only to a declared acoustic bass part; the 808 is checked in Groove | [R S106] |
| parts.general.R5 | heterophony and unison doublings of the lead are declared doublings and exempt from `parts.lead_clearance` | [R S107] |
| parts.general.R7 | `parts.voice_motion` applies to chordal parts only; drones and heterophonic lines are exempt | [I] |
| parts.general.R9 | `parts.parallels` off (shared default): parallel thirds, unisons and octaves are the idiom | [R S39] |

## Checks needed

| Check id | What it measures | Threshold in this genre | Threshold source | Rules |
|---|---|---|---|---|
| `clarity.lowmid_crowd` | existing: sources within 10 dB at 150-400 Hz in the peak section | at most 4; warn | [R S108]; [R S79] | R1 |
| `clarity.low_end_owner` | sustained energy below 100 Hz in parts other than a declared bass | at least 12 dB down; warn | hand-tuned (shared) | R1 |
| `parts.chart_fidelity` | per drone section: pitch classes of the parts against the declared mode | 95% of spans; error | shared share; mode from Melody | R2 |

