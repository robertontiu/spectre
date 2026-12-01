# Pop rock: Palette (genre config)

Adds to [docs/steps/palette.md](../../steps/palette.md). A **light** step: casting a band, after the song exists. A rock band is layered by the way it is recorded and doubled, not by stacking synths. Source ids resolve in the genre's README.

## The band

| Part | Layers and jobs | Source |
|---|---|---|
| **Kit** | one drum heard through close and room microphones: kick (shell weight 60-80 Hz, knock 100-200 Hz, beater 1-5 kHz); snare (body 150-250 Hz, crack 2-3.5 kHz, wires and air from 8 kHz, the room); toms; hats, ride, crashes. A `kicksub` layer tuned to the key (`"eq": {"lp": 110}`, 6-8 dB down) for the 60-80 Hz weight the target asks for (+4 dB at 80 Hz) without boosting the shell's boxiness | [S S14]; the layer [M M8] |
| **Rhythm guitars** | two takes hard left and right with **different** tones or voicings; optionally a third in the centre in the last chorus; a clean or acoustic layer under the driven pair for note definition. Where both play the same voicing, one track with two `eguitar` layers works (different `drive`, `dark`, `pickup`, pans -0.85 / +0.85, one layer offset about 12 ms to stand in for a second take; each layer runs its own amp) | [S S27, S30]; the third layer hand-tuned |
| **Bass guitar** | low end (40-120 Hz) and definition (800 Hz-1 kHz, the pick or the amp's growl), often a clean and a driven signal blended: a clean `ebass` layer low-passed near 700 Hz and a driven one (`drive` 0.8, `pick` 0.9) high-passed near 300 Hz, 6 dB down | [S S14]; the blend hand-tuned |
| **Keys** | organ or pad as glue under the guitars; piano for attack on top | hand-tuned |
| **Lead** | the instrument that sings the melody (a lead guitar, piano, a synth lead) | README "Lead mode" |

**Core roles:** `kick`, `snare`, `bass`, `guitar|acoustic`, `hats|cymbals`, `vocal|lead` (engine/eqmaps.json `rock`).

**By period and strand** [S S27, S28, S29, S30, S31, S34, S35, S37]:
- **2000s:** a kit reinforced with its own samples (a cleaner, punchier kick sample; two snare samples); stacked high-gain guitar pairs (three stereo pairs from many takes), close-miked high-gain amps; dry.
- **2010s:** electronic kick and snare layers beside the played kit (arena), synth arps and pads, a synth bass under the bass guitar; indie's "cloud of tone" from delays, tremolo, spring and modulation.
- **2020s:** programmed-as-played or a room kit (the room and overheads carry it, samples and small clinks layered in); warm, lightly processed guitars (vintage combos, pedals, tape echo); vintage synths (Juno, Mellotron, CS-80, ARP 2600); tape colour.
- `punk`: palm-muted power chords, octave hooks, tight dry drums, a lo-fi hook keyboard; `altpop`: drum-machine loops, warbly slightly detuned guitars and keys, analogue synths, saturation on everything; `folkpop`: steel-string acoustic, banjo or mandolin, stomp kick and claps; `ballad`: piano or acoustic led, brushes or no kit in verses.

## Rules

- **palette.pop_rock.R1** [tool] The rhythm guitars are a pair: two guitar tracks (or two layers) panned at least ±0.7 apart whose amp settings differ (drive, tone or pickup). *Check:* `palette.guitar_pair`. *Source:* double-tracking with different tones or guitars is the big-guitar trick [S S27, S30, S43]; ±0.85 worked [M M3]; ±0.7 hand-tuned. Off for `ballad` and for a brief with no rhythm guitar.
- **palette.pop_rock.R2** [tool] The kick's fundamental does not coincide with the bass's lowest sustained notes: at least a minor third apart, or the bass register is declared to avoid them. *Check:* `palette.kick_sub_tuning`. *Source:* a kick head at 56-63 Hz with bass notes at 55 and 62 Hz made a spike no notch could fix; the kick retuned to about 72 Hz with a short decay fixed it. Fix low end by tuning, not EQ [M M3].
- **palette.pop_rock.R3** [tool] Cymbals and hats hold on the phone view, and no tonal layer rings on a sustained cymbal. *Checks:* `phone.top_end`, `ring.tone`. *Source:* a `metalhat` layer on a ride with a 3 s ring was heard as continuous metallic noise; shelved hats, ride and crash keep the top end from being harsh on phones [M M3].
- **palette.pop_rock.R4** [judge] The cast matches the brief's strand and period: the kit kind (played room kit, sample-reinforced, programmed-as-played, machine), the guitar tone family and the keys are named, and none is from the list of nearest wrong sounds for the strand. *Source:* the period and strand list above; palette.general.R10.
- **palette.pop_rock.R5** [judge] The lead instrument can carry a sung line: the palette states its sustain and its range against the melody (a held chorus peak needs an instrument that holds), and in `instrument` mode it is not the wordless `vox`. *Source:* the wordless `vox` was buried behind guitars and read like a flute; a lead guitar or piano carries the melody [M M3, M4]; V2 section 9.
- **palette.pop_rock.R6** [guide] Drum sound: snap and attack. Kick body 80-120 Hz, cut 200-600 Hz, beater 2-4 kHz; snare body 100-200 Hz, box 300-600 Hz out, crack 2-4 kHz, sparkle near 10 kHz; toms 80-120 Hz power, 4-6 kHz attack; rack toms tuned 150-180, floor 85-100; the room and parallel compression make the kit one thing. *Source:* [S S43, S14].
- **palette.pop_rock.R7** [guide] Darken the snare if it fizzes (fewer wires, a shelf from 4.5 kHz, a low-pass near 9 kHz, a little 2.5 kHz crack); give distorted guitars low-shelf body at 160-260 Hz (the engine's `eguitar` is thin at 100-300 Hz, so cut there only on a guitar that has it). *Source:* [M M3].
- **palette.pop_rock.R8** [guide] Bass: picked for drive, fingered for warmth; a clean layer below about 700 Hz and a driven layer above 300 Hz blended. *Source:* [S S14, S28]; the blend hand-tuned.
- **palette.pop_rock.R9** [guide] Engine limits to cast around: `eguitar` has one amp voicing (a high-gain stack into a 4x12; edge-of-breakup via `cleanguitar` with `drive` 0.2-0.3 and `chorus` 0; crunch via `eguitar` `drive` 0.3-0.5 with `dark` 0.2); no fuzz pedal before the amp (approximate with `sat` or `drive` after it); no spring reverb or tape echo (a delay return with `lofi`, a 3-4 kHz low-pass and `sat` stands in); close kit pieces plus `room` (for a two-microphone kit use a strong shared room return, `comp` and `sat` on the kit bus, the pieces drier); default levels of `kithat`, `shaker` and `organ` are 10-15 dB low in a band mix. *Source:* the engine [M]; [M M4].
- **palette.pop_rock.R10** [tool] The cast can reach the target's low end before there is a mix: in each third octave from 50 Hz (the master's counted floor, master.md) to 63 Hz, the target's level against its 80-125 Hz band is no more than 4 dB over the best of the kick's hit and the bass's lowest octave (each rendered alone, the bass power-averaged over its written notes from E1, else the key's scale there) against their own 80-125 Hz. A mix's ratio is a power-weighted mean of its members' ratios, so it can never be over the best member's whatever the balance: a band missed by more than the master EQ's +4 dB boost is one the master cannot reach. The 31.5 and 40 Hz bands are reported, not counted. *Check:* `palette.low_reach`. *Source:* the master EQ's limits (the engine); the 50 Hz floor [M M9]; E1 is a four-string bass's lowest string; the 80-125 Hz reference band is hand-tuned. A kick whose 40 Hz band sat 28 dB under its 50 Hz made the master boost 31.5 and 40 Hz to the limit [M M7].

## Nearest wrong sounds (used by palette.general.R10)

Hand-tuned: everything distorted all the time in an `arena` or `ballad` brief (reads `punk`); stomp-clap and gang "whoa-oh" outside `folkpop` (reads motivational anthem); a programmed 808 kit in a band-in-a-room brief (reads `altpop`); high-gain scooped guitars in a 2020s analogue brief (reads 2000s); a stacked 2000s wall in a `1990s` Britpop brief; a synth pad carrying the chorus where the guitars should.

## Rule room

**Fixed 75% / free 25%**, as shared (inferred there). Fixed: the band's roles, the guitar pair, the low-end tuning, the strand's kit kind. Free: every tone.

## Shared rules, configured

| Rule | Value here | Source |
|---|---|---|
| palette.general.R3 | core roles above | engine/eqmaps.json `rock` |
| palette.general.R5 | sub line 100 Hz; low-end roles `kick`, `bass`; a 70 Hz high-pass on most other sources is the mix norm | [S S15] |
| palette.general.R6 | the lead instrument: 700 Hz-4 kHz no more than 12 dB under its strongest band | shared; a `vox` lead lacked 1.6-2 kHz [M M3] |

## Checks needed

| Check id | What it measures | Default here | Threshold source | Rules |
|---|---|---|---|---|
| `palette.guitar_pair` (new) | two rhythm-guitar tracks or layers: pan distance; whether amp settings differ | at least 1.4 apart (±0.7); settings differ; warn | hand-tuned | R1 |
| `palette.kick_sub_tuning` | kick fundamental against the bass's lowest sustained notes | at least 3 semitones; warn | [M M3] | R2 |
| `palette.low_reach` (new) | per third octave from 50 to 63 Hz: the target's level against 80-125 Hz minus the best of the kick's hit and the bass's lowest octave, rendered alone | at most 4 dB; 31.5-40 Hz not counted; warn | master EQ limits; [M M9] | R10 |
| `phone.top_end`, `ring.tone` | existing | existing thresholds, `--genre rock` | [M M3] | R3 |
| `palette.in_pool`, `palette.roles_declared`, `clarity.role_empty`, `clarity.stack_overlap`, `clarity.low_end_owner`, `palette.lead_bite` | as shared | shared | shared | palette.general |
