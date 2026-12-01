# Romanian folk for trap: Parts (genre config)

Adds to [docs/steps/parts.md](../../steps/parts.md). The folk accompaniment roles and the second lines. The 808 is not here (Groove); an acoustic bass instrument, where one is cast, is. Tags: [V] verified, [B] book, [R] sourced or measured, [I] inference, hand-tuned (docs/steps/README.md "Evidence labels"); an id such as S3 names the source in the genre README.

## Roles and textures of the tradition

- **Lead over a pulse**: one melody instrument leads; a chord instrument marks the afterbeats; a bass marks the beats [R S2]. In folk-trap the 808 is the bass (Groove); a double bass, where the palette casts one beside or instead of it, is a part.
- **The afterbeat by region**: the cobza's plucked chop in the south (țiitură); the țambal's rhythmic formulas in Wallachia and Muntenia, harmonic arpeggios in Transylvania and Banat; the contră's bowed triads, two chords per bow stroke ("românesc"; off-beat chords only is "nemțesc"); the zongoră's fast strummed major chords in Maramureș, with no bass instrument [R S102].
- **Heterophony**: the players play slightly different versions of one line at once; some villages harmonise in thirds, others keep a "roughness" [R S103].
- **The voice in the dance**: shouted rhymed couplets (strigături) on the steps' rhythm, everywhere except Banat; in Maramureș the shouts make a polyrhythm with the tune. Without a voice, the role is a rhythmic second layer (claps, stamps, a wordless shout) [R S104].

## Rules

- **parts.romanian.R1** [tool] At 150-400 Hz no more than 4 sources lie within 10 dB of each other in the peak section, and the 808's register stays free: no part other than a declared acoustic bass has sustained notes below 100 Hz. *Checks:* `clarity.lowmid_crowd`, `clarity.low_end_owner`. *Source:* drone, second lines and plucked strings all crowd 300-400 Hz (a boxy master, +6.7 dB at 315 Hz) [R S61]; [R S54]; the count is the shared hand-tuned default.
- **parts.romanian.R2** [tool] Over a `drone` section the parts stay in the declared mode: their pitch classes are tones of the mode, except notes marked `passing`, `ornament` or `clash`. *Check:* `parts.chart_fidelity`, configured for drones (allowed tones = the mode). *Source:* [R S105]; parts.general.R3 [R]; the 95% share is the shared default.
- **parts.romanian.R3** [judge] Each folk part has a role of the tradition, named in the ledger (lead support, afterbeat or rhythm figure, drone, repeat or answer, second line, signal), and plays as that role does: an afterbeat instrument is on the off-beats, a drone holds, an answer follows its call. *Source:* [R S106].
- **parts.romanian.R4** [judge] Second lines are of a documented texture, named in the ledger: heterophony (one line in slightly different versions); a second line in thirds (a village practice, not universal); unison with "roughness"; a call answered by the band; a shouted or clapped rhythmic layer against the tune. *Source:* [R S107].
- **parts.romanian.R5** [guide] Write answers and counter-lines into the lead's rests; a trap counter-melody comes after the drums, the melody and the 808 exist. *Source:* parts.general.R11 [R]; [V S108].
- **parts.romanian.R6** [guide] Balance the folk band by who plays and in which octave before any EQ: move a drone up an octave, thin the plucked chords, take a second line out. *Source:* [R S109].

## Rule room

**Fixed 50% / free 50%**, as shared (tested as bounds). Fixed: the low-mid and low-end bounds, the mode over a drone, a named role per part, a documented texture for second lines. Free: which roles and textures, every note of them, how many parts.

## Shared rules, configured

| Shared rule | Value in this genre | Source |
|---|---|---|
| parts.general.R4 | applies only to a declared acoustic bass part; the 808 is checked in Groove | [R S110] |
| parts.general.R5 | heterophony and unison doublings of the lead are declared doublings and exempt from `parts.lead_clearance` | [R S111] |
| parts.general.R7 | `parts.voice_motion` applies to chordal parts only; drones and heterophonic lines are exempt | [I] |
| parts.general.R9 | `parts.parallels` off (shared default): parallel thirds, unisons and octaves are the idiom | [R S43] |

## Checks needed

| Check id | What it measures | Threshold in this genre | Threshold source | Rules |
|---|---|---|---|---|
| `clarity.lowmid_crowd` | existing: sources within 10 dB at 150-400 Hz in the peak section | at most 4; warn | [R S112]; [R S86] | R1 |
| `clarity.low_end_owner` | sustained energy below 100 Hz in parts other than a declared bass | at least 12 dB down; warn | hand-tuned (shared) | R1 |
| `parts.chart_fidelity` | per drone section: pitch classes of the parts against the declared mode | 95% of spans; error | shared share; mode from Melody | R2 |

