# Romanian folk for trap: Parts (genre config)

Adds to [docs/steps/parts.md](../../steps/parts.md). The folk accompaniment roles and the second lines. The 808 is not here (Groove); an acoustic bass instrument, where one is cast, is. Evidence labels as in [docs/steps/README.md](../../steps/README.md): [V] verified in this research session (2026-11-30), [R] sourced or measured in this repository, [I] inference, hand-tuned. "reference.md" is the v1 research, carried whole: open the section a rule names.

## Roles and textures of the tradition

- **Lead over a pulse**: one melody instrument leads; a chord instrument marks the afterbeats; a bass marks the beats [R: reference.md "The shared core"]. In folk-trap the 808 is the bass (Groove); a double bass, where the palette casts one beside or instead of it, is a part.
- **The afterbeat by region**: the cobza's plucked chop in the south (țiitură); the țambal's rhythmic formulas in Wallachia and Muntenia, harmonic arpeggios in Transylvania and Banat; the contră's bowed triads, two chords per bow stroke ("românesc"; off-beat chords only is "nemțesc"); the zongoră's fast strummed major chords in Maramureș, with no bass instrument [R: reference.md "The two dimensions", "Regions"].
- **Heterophony**: the players play slightly different versions of one line at once; some villages harmonise in thirds, others keep a "roughness" [R: reference.md "The shared core", "Scenes and eras"].
- **The voice in the dance**: shouted rhymed couplets (strigături) on the steps' rhythm, everywhere except Banat; in Maramureș the shouts make a polyrhythm with the tune. Without a voice, the role is a rhythmic second layer (claps, stamps, a wordless shout) [R: reference.md "The shared core", "Regions"].

## Rules

- **parts.romanian.R1** [tool] At 150-400 Hz no more than 4 sources lie within 10 dB of each other in the peak section, and the 808's register stays free: no part other than a declared acoustic bass has sustained notes below 100 Hz. *Checks:* `clarity.lowmid_crowd`, `clarity.low_end_owner`. *Source:* drone, second lines and plucked strings all crowd 300-400 Hz (a boxy master, +6.7 dB at 315 Hz in a first trial) [R: LESSONS.md session 006]; "leave a folk band's 150-400 Hz crowd to the arrangement" [R: LESSONS.md remix pass]; the count is the shared hand-tuned default.
- **parts.romanian.R2** [tool] Over a `drone` section the parts stay in the declared mode: their pitch classes are tones of the mode, except notes marked `passing`, `ornament` or `clash`. *Check:* `parts.chart_fidelity`, configured for drones (allowed tones = the mode). *Source:* [harmony.md](harmony.md) of this genre; parts.general.R3 [R]; the 95% share is the shared default.
- **parts.romanian.R3** [judge] Each folk part has a role of the tradition, named in the ledger (lead support, afterbeat or rhythm figure, drone, repeat or answer, second line, signal), and plays as that role does: an afterbeat instrument is on the off-beats, a drone holds, an answer follows its call. *Source:* [R: reference.md, shared core and regional rows as listed above].
- **parts.romanian.R4** [judge] Second lines are of a documented texture, named in the ledger: heterophony (one line in slightly different versions); a second line in thirds (a village practice, not universal); unison with "roughness"; a call answered by the band; a shouted or clapped rhythmic layer against the tune. *Source:* [R: reference.md, as listed above].
- **parts.romanian.R5** [guide] Write answers and counter-lines into the lead's rests; a trap counter-melody comes after the drums, the melody and the 808 exist. *Source:* parts.general.R11 [R]; [V: Native Instruments ("create a counter melody" as the step after the 808)].
- **parts.romanian.R6** [guide] Balance the folk band by who plays and in which octave before any EQ: move a drone up an octave, thin the plucked chords, take a second line out. *Source:* [R: LESSONS.md session 006, remix pass].

## Rule room

**Fixed 50% / free 50%**, as shared (tested as bounds). Fixed: the low-mid and low-end bounds, the mode over a drone, a named role per part, a documented texture for second lines. Free: which roles and textures, every note of them, how many parts. First value; derivation of the shared values: [control-run1-analysis.md](../../v2/control-run1-analysis.md).

## Shared rules, configured

| Shared rule | Value in this genre | Source |
|---|---|---|
| parts.general.R4 | applies only to a declared acoustic bass part; the 808 is checked in Groove | workflow.md |
| parts.general.R5 | heterophony and unison doublings of the lead are declared doublings and exempt from `parts.lead_clearance` | reference.md (heterophony) [R] |
| parts.general.R7 | `parts.voice_motion` applies to chordal parts only; drones and heterophonic lines are exempt | [I] |
| parts.general.R9 | `parts.parallels` off (shared default): parallel thirds, unisons and octaves are the idiom | reference.md [R] |

## Checks needed

| Check id | What it measures | Threshold in this genre | Threshold source | Rules |
|---|---|---|---|---|
| `clarity.lowmid_crowd` | existing: sources within 10 dB at 150-400 Hz in the peak section | at most 4; warn | PRODUCTION.md section 6 (hand-tuned); LESSONS.md 006 | R1 |
| `clarity.low_end_owner` | sustained energy below 100 Hz in parts other than a declared bass | at least 12 dB down; warn | hand-tuned (shared) | R1 |
| `parts.chart_fidelity` | per drone section: pitch classes of the parts against the declared mode | 95% of spans; error | shared share; mode from Melody | R2 |

## Sources

- [R] docs/ROMANIAN.md in [reference.md](reference.md); docs/LESSONS.md session 006 and the remix pass.
- [V] Native Instruments, "How to make a trap beat" (URL in [workflow.md](workflow.md)).
