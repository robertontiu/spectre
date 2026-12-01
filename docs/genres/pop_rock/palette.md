# Pop rock: Palette (genre config)

Adds to [docs/steps/palette.md](../../steps/palette.md). A **light** step: casting a band, after the song exists. Evidence: [reference.md](reference.md) "Tempo and the kit" (Sound), "Guitars", "Bass and keys", "Layering and EQ carving", D and E (drum sound, guitar layering and tone by period and strand), I (engine gaps), "What session 008 learned".

## The band

| Part | Layers and jobs | Source |
|---|---|---|
| **Kit** | one drum heard through close and room microphones: kick (shell weight 60-80 Hz, knock 100-200 Hz, beater 1-5 kHz); snare (body 150-250 Hz, crack 2-3.5 kHz, wires and air from 8 kHz, the room); toms; hats, ride, crashes. A `kicksub` layer tuned to the key (6-8 dB down) for the 60-80 Hz weight the target asks for | iZotope cheat sheet; reference.md "How to build it" |
| **Rhythm guitars** | two takes hard left and right with **different** tones or voicings; optionally a third in the centre in the last chorus; a clean or acoustic layer under the driven pair for note definition | reference.md "Layer roles" |
| **Bass guitar** | low end (40-120 Hz) and definition (800 Hz-1 kHz), often a clean and a driven signal blended | iZotope |
| **Keys** | organ or pad as glue under the guitars; piano for attack on top | hand-tuned in v1 |
| **Lead** | the instrument that sings the melody (a lead guitar, piano, a synth lead); in `voice` mode the voice with a quiet wide double | README "Lead mode" |

**Core roles:** `kick`, `snare`, `bass`, `guitar|acoustic`, `hats|cymbals`, `vocal|lead` [R: engine/eqmaps.json `rock`].

**By period and strand** (reference.md D, E): 2000s: sample-reinforced kit, stacked high-gain guitar pairs, dry; 2010s: electronic kick and snare layers, synth arps and pads, a "cloud of tone" from delays and modulation (indie); 2020s: programmed-as-played or a room kit, warm lightly processed guitars, vintage synths, tape colour; `punk`: palm-muted power chords, octave hooks, tight dry drums; `altpop`: drum-machine loops, warbly guitars and keys, saturation; `folkpop`: steel-string acoustic, stomp kick and claps; `ballad`: piano or acoustic led, brushes or no kit in verses.

## Rules

- **palette.pop_rock.R1** [tool] The rhythm guitars are a pair: two guitar tracks (or two layers) panned at least ±0.7 apart whose amp settings differ (drive, tone or pickup). *Check:* `palette.guitar_pair`. *Source:* "Double-tracking is the big-guitar trick: two takes panned hard left and right, with different tones or guitars"; ±0.85 in session 008 [R: reference.md "Guitars", "What session 008 learned"; C]; ±0.7 hand-tuned. Off for `ballad` and for a brief with no rhythm guitar.
- **palette.pop_rock.R2** [tool] The kick's fundamental does not coincide with the bass's lowest sustained notes: at least a minor third apart, or the bass register is declared to avoid them. *Check:* `palette.kick_sub_tuning`. *Source:* a kick head at 56-63 Hz with bass notes at 55 and 62 Hz made a spike no notch could fix; the kick was retuned to about 72 Hz [R: reference.md "What session 008 learned"; LESSONS.md "Fix low end by tuning, not EQ (008)"].
- **palette.pop_rock.R3** [tool] Cymbals and hats hold on the phone view, and no tonal layer rings on a sustained cymbal. *Checks:* `phone.top_end`, `ring.tone`. *Source:* a `metalhat` layer on a ride with a 3 s ring was heard as continuous metallic noise [R: LESSONS.md remix pass (008)]; shelved hats, ride and crash [R: reference.md "What session 008 learned"].
- **palette.pop_rock.R4** [judge] The cast matches the brief's strand and period: the kit kind (played room kit, sample-reinforced, programmed-as-played, machine), the guitar tone family and the keys are named, and none is from the list of nearest wrong sounds for the strand. *Source:* [R: reference.md D, E]; palette.general.R10 [R].
- **palette.pop_rock.R5** [judge] The lead instrument can carry a sung line: the palette states its sustain and its range against the melody (a held chorus peak needs an instrument that holds), and in `instrument` mode it is not the wordless `vox`. *Source:* the wordless `vox` "gets buried behind guitars" and "reads like a flute"; "a lead guitar or piano can carry the melody" [R: reference.md "What session 008 learned"; LESSONS.md sessions 008, 009]; V2 section 9.
- **palette.pop_rock.R6** [guide] Drum sound: snap and attack. Kick body 80-120 Hz, cut 200-600 Hz, beater 2-4 kHz; snare body 100-200 Hz, box 300-600 Hz out, crack 2-4 kHz, sparkle near 10 kHz; toms 80-120 Hz power, 4-6 kHz attack; rack toms tuned 150-180, floor 85-100; the room and parallel compression make the kit one thing. *Source:* [R: reference.md "Tempo and the kit", Sound].
- **palette.pop_rock.R7** [guide] Darken the snare if it fizzes (fewer wires, a shelf from 4.5 kHz, a low-pass near 9 kHz, a little 2.5 kHz crack); give distorted guitars low-shelf body at 160-260 Hz (the engine's `eguitar` is thin there). *Source:* [R: reference.md "What session 008 learned"; "EQ map", local caveat].
- **palette.pop_rock.R8** [guide] Bass: picked for drive, fingered for warmth; a clean layer below about 700 Hz and a driven layer above 300 Hz blended. *Source:* [R: reference.md "Bass and keys"; "How to build it"].
- **palette.pop_rock.R9** [guide] Engine limits to cast around: one amp voicing on `eguitar` (edge-of-breakup via `cleanguitar` with `drive` 0.2-0.3); no fuzz pedal before the amp; no spring reverb or tape echo; close kit pieces plus `room` (for a two-microphone kit use a strong shared room return); default levels of `kithat`, `shaker` and `organ` are 10-15 dB low in a band mix. *Source:* [R: reference.md I; LESSONS.md session 009].
- **palette.pop_rock.R10** [tool] The cast can reach the target's low end before there is a mix: in each third octave from 50 Hz (the master's counted floor, master.md) to 63 Hz, the target's level against its 80-125 Hz band is no more than 4 dB over the best of the kick's hit and the bass's lowest octave (each rendered alone, the bass power-averaged over its written notes from E1, else the key's scale there) against their own 80-125 Hz. A mix's ratio is a power-weighted mean of its members' ratios, so it can never be over the best member's whatever the balance: a band missed by more than the master EQ's +4 dB boost is one the master cannot reach. The 31.5 and 40 Hz bands are reported, not counted. *Check:* `palette.low_reach`. *Source:* the master EQ's limits [R: MASTERING.md "Implementation"]; the 50 Hz floor measured on rock_2015's catalogue (master.md "Shared rules, configured") [C]; E1 is a four-string bass's lowest string; the 80-125 Hz reference band is hand-tuned. 029: the kick's 40 Hz band sat 28 dB under its 50 Hz and the master boosted 31.5 and 40 Hz to the limit.

## Nearest wrong sounds (used by palette.general.R10)

Hand-tuned from reference.md D, E and "Nearest wrong feelings": everything distorted all the time in an `arena` or `ballad` brief (reads `punk`); stomp-clap and gang "whoa-oh" outside `folkpop` (reads motivational anthem); a programmed 808 kit in a band-in-a-room brief (reads `altpop`); high-gain scooped guitars in a 2020s analogue brief (reads 2000s); a stacked 2000s wall in a `1990s` Britpop brief; a synth pad carrying the chorus where the guitars should.

## Rule room

**Fixed 75% / free 25%**, as shared (inferred there). Fixed: the band's roles, the guitar pair, the low-end tuning, the strand's kit kind. Free: every tone. First value; derivation: [control-run1-analysis.md](../../v2/control-run1-analysis.md).

## Shared rules, configured

| Rule | Value here | Source |
|---|---|---|
| palette.general.R3 | core roles above | engine/eqmaps.json `rock` |
| palette.general.R5 | sub line 100 Hz; low-end roles `kick`, `bass`; a 70 Hz high-pass on most other sources is the mix norm | Houghton via reference.md |
| palette.general.R6 | the lead instrument: 700 Hz-4 kHz no more than 12 dB under its strongest band | shared; the `vox` lacked 1.6-2 kHz (LESSONS.md 008) |

## Checks needed

| Check id | What it measures | Default here | Threshold source | Rules |
|---|---|---|---|---|
| `palette.guitar_pair` (new) | two rhythm-guitar tracks or layers: pan distance; whether amp settings differ | at least 1.4 apart (±0.7); settings differ; warn | reference.md; value hand-tuned | R1 |
| `palette.kick_sub_tuning` | kick fundamental against the bass's lowest sustained notes | at least 3 semitones; warn | LESSONS.md 008 | R2 |
| `palette.low_reach` (new) | per third octave from 50 to 63 Hz: the target's level against 80-125 Hz minus the best of the kick's hit and the bass's lowest octave, rendered alone | at most 4 dB; 31.5-40 Hz not counted; warn | MASTERING.md limits; master.md floor | R10 |
| `phone.top_end`, `ring.tone` | existing | existing thresholds, `--genre rock` | LESSONS.md | R3 |
| `palette.in_pool`, `palette.roles_declared`, `clarity.role_empty`, `clarity.stack_overlap`, `clarity.low_end_owner`, `palette.lead_bite` | as shared | shared | shared | palette.general |
