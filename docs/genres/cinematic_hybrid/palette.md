# Cinematic hybrid: Palette (genre config)

Adds to [docs/steps/palette.md](../../steps/palette.md). Runs **early**, before the theme ([workflow.md](workflow.md)): it builds the template the piece is written into. It writes no notes.

## The template

Roles (EQ map vocabulary: `sub`, `low-strings`, `strings`, `brass`, `lead`, `choir`, `kick`, `snare`, `pad`, `return`): see "Layer roles" below for what each supplies and what it must not do.

**Core roles** (for `clarity.role_empty`): `sub`, `low-strings`, `strings`, `brass` or `lead`, and `choir` in the strands `default`, `newest`, `choir`, `anthem`. In `score`, `pop` and `sounddesign` the choir is not core; in `sounddesign` only `sub` and one of `pad`, `kick` are core [R: engine/eqmaps.json `cinematic` core; narrowed by strand from reference.md "Strands", hand-tuned].

**Scale** is the genre's centre: "an orchestra made larger than a concert hall by electronic low end, percussion layers and sound design" [R: reference.md]. The palette therefore has three sizes for the theme (one instrument; a section; everyone) and keeps something back.

## Rules

- **palette.cinematic_hybrid.R1** [tool] Below 60 Hz only `sub`, `kick` (big drums, impacts) and `low-strings` carry energy; every other source is at least 12 dB down there. *Check:* `clarity.low_end_owner`, sub line 60 Hz. *Source:* the sub at 30-60 Hz; the acoustic layer must not "fight the sub below 60 Hz" [R: "Layer roles" below]; 12 dB is the shared hand-tuned value.
- **palette.cinematic_hybrid.R2** [judge] The theme is cast in at least two sizes, and something is held back: the palette names the small voice that states the theme first (one instrument or a soloist) and the large one (a section or a tutti doubling), and the ledger names at least one colour reserved for the climax (trumpets, timpani, the choir, the full percussion or the full hybrid layer). In `sounddesign` it names the signature sound and what is reserved. *Source:* the theme "heard first small ... then answered by everyone" [R: reference.md "Configuration", Role]; trumpets and timpani added only for the full statement (Beethoven's own order) [R: case-ode-relay.md]; the sparse lead-in so "the climax reads larger" [R].
- **palette.cinematic_hybrid.R3** [judge] A braam, hit or other stacked design states what each layer supplies (sub, low brass, the distorted synth layer, the transient, the tail), and no two layers supply the same thing. *Source:* the braam as "low brass and synth layers with distortion" and a sub [R: "Synth layers" below; MANUAL.md `braam`]. This is shared palette.general.R9 made specific to the genre's stacks.
- **palette.cinematic_hybrid.R4** [tool] The air comes from instruments: no added noise layer; the phone view stays under the genre curve. *Check:* `phone.top_end`. *Source:* "the air comes from violins, cymbals and choir, not from synth hiss" [R: mix.md "Low end and top end"]; "Air and width ... must not come from added hiss" [R: below].
- **palette.cinematic_hybrid.R5** [guide] One long hall for orchestra and choir (and for every soloist of a relay, so they sound like one room), a shorter room for drums. *Source:* [R: mix.md "Glue"; "Layer roles", Space].
- **palette.cinematic_hybrid.R6** [guide] Folk or unusual solo instruments are voices in the story, not costume: one stage position each, the same hall. *Source:* game scoring's practice [R: reference.md "Bleeding edge" row 6; case-ode-relay.md].
- **palette.cinematic_hybrid.R7** [guide] Choose the era by its sound design: a sub and a riser (2000s), braams and pulses (2010-2016), ticks, drones, processed voices and silence (2017-). *Source:* [R: reference.md "The tradition and the timeline"].

## Rule room

**Fixed 75% / free 25%.** The shared value ([docs/steps/README.md](../../steps/README.md) "Rule room"); this config gives no reason to fix more.

## Shared rules, configured

| Rule | Value here | Source |
|---|---|---|
| palette.general.R3 (`clarity.role_empty`) | core roles above, by strand | eqmaps.json [R]; hand-tuned by strand |
| palette.general.R5 (`clarity.low_end_owner`) | sub line 60 Hz (R1) | [R] |
| palette.general.R10 (nearest wrong sounds) | the list below | [R] |

## Carried from v1: nearest wrong sounds

Written for session 018's brief; they hold for the genre [I].

**Nearest wrong sounds** (item 7) [H]: a General MIDI-like synth brass (reads 1990s keyboard); a full orchestra in a dry room (reads a sample demo); the 2010 Inception braam on every act change (reads 2011 trailer parody); a choir pad with no articulation; a supersaw lead playing the theme (reads trance); a trap hi-hat bed (reads "epic trap"); bagpipe drones that never stop (reads Scottish tourism); a 4-on-the-floor kick in the triumph (reads EDM anthem).

## Carried from v1: layer roles

### Layering and EQ carving (PRODUCTION.md checklist items 1-3, 5)
**Layer roles** [S where cited, else H]:
| Part | Layers and what each supplies | Must *not* |
|---|---|---|
| Sub / floor | a sine or synth sub under hits and braams (30-60 Hz), sub drops into act changes | follow every orchestral bass note; be wide |
| Low strings and bass | celli and contrabasses (body 60-250 Hz), doubled by a synth bass in the hybrid strand | fight the sub below 60 Hz: high-pass the acoustic layer near the sub's band when both play |
| Ostinato | violins/violas spiccato (attack 2-5 kHz), a pulse synth (transient), piano doubling (definition) | mask the theme's octave |
| Theme | horns (body 200-800 Hz), then strings in octaves (presence 1-3 kHz), then choir and trumpets (top) | sit in the same octave as the ostinato |
| Brass power | trombones, tuba (100-500 Hz), braams (sub + low brass + distorted synth 100-2,000 Hz) | stack with taiko at the same moment without carving |
| Percussion | taiko / big drums (50-150 Hz body + room), toms, timpani, snare ensemble, electronic impacts (transient, sub), cymbal swells (air) | read as one sample (offset layers 10-25 ms, epicomposer) |
| Choir | wordless chant or texture (300 Hz-3 kHz), the climax "ah" | carry words over the full orchestra |
| Air and width | violins' top, cymbals, choir air, reverb | come from added hiss |
| Space | a long hall with pre-delay for orchestra and choir; shorter rooms for drums | wash the ostinato's attacks |

## Carried from v1: synth layers and bass

**Synth layers and bass** [S, H]: a sub and sub drops under the drums; braams (low brass with a distorted synth layer and a sub); pulses and arpeggios; pads under the strings; risers, Shepard-tone rises, reverse swells; distorted bass in the action strands (Fury Road's guitars and "orchestra on speed": [Motion Picture Association interview](https://www.motionpictures.org/?p=71787)).

## Carried from v1: engine mapping

**Updated since this was written:** gaps 1-7 of the "missing" table (brass, orchestral and epic percussion, a contrabass section with verified fast ostinati, the trailer effects, the hall, the wordless choir, orchestral woodwinds) and an accordion were built on 2026-11-26: `brass`, `woodwind`, `timpani`, `bassdrum`, `taiko`, `suscymbal`, `braam`, `impact`, `whoosh`, `shepard`, `hall`, `vox2choir`, `accordion`, `strings_section` `basses` (docs/MANUAL.md "Orchestra and trailer"; A/B and measurements in `examples/production/cinematic/README.md`). Still missing: gaps 8 (other folk instruments), 9 (expression curves per note beyond `bow_env` and the brass and timpani articulations) and 10 (harp). `taiko`, the trailer effects and `accordion` are hand-tuned (no recordings to fit). The table is kept whole as the record of why each was built.

### Engine mapping
What the genre and this brief need, against what the engine has (docs/MANUAL.md, engine/instruments.py, engine/chamber.py, engine/violin.py, read 2026-11-26).

**What the engine has, by role:**
| Need | Engine |
|---|---|
| Strings: violins, violas, celli as sections; spiccato, tremolo, pizzicato, swells | `strings_section` (`violins`, `violas`, `celli`; per-player waveguides; articulations pass to every player: `sp`, `trem`, `pz`, `bow_env` `swell`/`cresc`/`dim`); `violin`, `viola`, `cello` soloists. Fast 16th-note spiccato ostinati in sections: untested |
| Folk soloists | `nai`, `ney`, `violin`, `cimbalom`, `kokle`, `dudas`, `trembita`, `lira`, `oud`, `acguitar`, `fiddle` |
| Piano, celesta, glockenspiel, harp-like plucks | `piano`, `celesta`, `glockenspiel`, `pluck`, `kokle` |
| Drums | `kittom`, `tom`, `toba` (bass drum + cymbal), `kitcrash`, `crash`, `kicksub`/`kickpunch`/`kickclick`, `snare909`, `kitsnare`, `handclap` |
| Synths, sub, pulses, distorted bass | `polysynth`, `supersaw`, `sub`, `fmgrowl`, `wavetable`, `mod` (synced modulation), `sampler` (resampling), `multiband`, `fold`, `hardclip` |
| Transitions | section `exit` (`riser`, `rise`, `reverse`, `cut`, `silence`, `tapestop`), `enter` (`impact`, `crash`, `downlifter`) |
| Space | `reverb` / returns (algorithmic, size, pre-delay, hpf/lpf), `room`, `shimmer`, `granular` |
| Voices | `choir`, `vox2`, `vox2choir`, `vox` (wordless; the `singer` was removed 2026-12-01) |
| Master | the measured-target master; `dynamics` keep for the score strand |

**What is missing**, ranked (what a producer would do without each):
| # | Gap | Rank | Why (source) | Without it |
|---|---|---|---|---|
| 1 | **Brass section**: horns (a section, unison and divisi, open / stopped / *cuivré*, brightness growing with dynamics), trumpets, tenor and bass trombones, tuba; articulations: sustain, marcato, short stabs, swells (sfz-crescendo), rips, falls; section ensembles with player scatter (as `strings_section`) | **essential** | horns "often carry the main melody" (epicomposer); low brass is the acoustic half of the braam (BRAAAM sources); Beethoven adds trumpets for the tutti (bar 164); queue 13 names brass | `polysynth` saws with a filter envelope (reads synth brass), `trembita` (one natural horn: roots and fifths only), `fmgrowl` for a braam's synthetic layer: the climax would read as a 1990s synth or a sample demo |
| 2 | **Orchestral and epic percussion**: **timpani** (tuned, rolls, hard and soft sticks), **taiko / ōdaiko ensemble** (large drums in a room, flams, several players), **orchestral bass drum**, **suspended cymbal swell** (a roll crescendo into a downbeat) and clash cymbals, a **snare ensemble** (optional), metal / anvil hits | **essential** | drum ensembles define the genre (Fury Road's percussion library, "bombastic drums" in trailers: SOS, Vice); timpani with trumpets in Beethoven's tutti | `toba` boom + `kittom` + `kicksub` layered and offset 10-25 ms for a big drum; timpani faked with a tuned `tom` (no roll, no head pitch bend); cymbal swell faked with a reversed `crash` (`exit` `reverse`) |
| 3 | **Contrabass section** (E1 and below, a `strings_section` `basses`) and **verified fast spiccato / marcato ostinati** for sections (repeated 16ths at 100-130 bpm, short bows with an accent, the "short strings" sound) | **essential** | 16th-note string ostinati are the genre's motor (strands); Beethoven's theme starts in celli and basses | celli an octave up plus `sub` or `polysynth` for the octave below; spiccato via `sp` on `strings_section` (untested at speed; may smear or cost render time) |
| 4 | **Trailer FX family**: a **braam** voice (low brass + distorted synth + sub, swelling 1-3 s), **hits/impacts with a sub boom and a long tail**, **whooshes**, reverse swells, a **Shepard-tone riser** | **important** | BRAAAM, Dunkirk sources; the hybrid strand | brass (gap 1) + `fmgrowl` + `sub` stacked by hand; `enter` `impact`, `exit` `riser`/`reverse`; a Shepard rise written as overlapping glides |
| 5 | **A large hall / scoring stage**: early reflections plus a long tail (2.5-3.5 s) with pre-delay, positions on a stage (front-back depth, not only pan) | **important** | trailers want "maximum impact and scale" (epicomposer); choirs want early reflections 15-35 ms and a hall tail (the former docs/voice/MIXING.md, in git history); the relay needs one room | the algorithmic `reverb` at size 0.85-0.95 with pre-delay plus `room` on the drums; depth by level and low-pass |
| 6 | **An epic choir from the engine's own voices**: a section-aware wordless choir (SATB parts, several voices per part with scatter, chanted syllables in rhythm, marcato "ah" hits, a large-choir mode) | **important** | the choir strand, the climax; no `singer` for a political subject | 8-12 `vox2` tracks by hand (seeds, `push_ms`, pans) plus a `choir` pad; untested at climax level |
| 7 | **Orchestral woodwinds**: flute, piccolo, oboe, clarinet, bassoon (Beethoven's counterpoint from bar 116 is a bassoon) | **important** | the countermelody model; doublings of the theme in the tutti | `ney`/`nai` for flute colours, a filtered `polysynth` for reeds (weak); the countermelody on `cello`/`viola` instead |
| 8 | **Missing folk instruments**: accordion; Irish / Scottish pipes and tin whistle; mandolin / bouzouki (tremolo-picked); a frame drum (bodhrán, tambourine); nyckelharpa (sympathetic strings); bandura | **important** for a wider map, **nice to have** for the five-voice relay that exists today | the "united in diversity" idea (more traditions); McCreary's nyckelharpa and hurdy-gurdy | the relay above uses only instruments the engine has; stand-ins: `dudas` for pipes, `nai`/`ney` for whistle, `oud` tremolo for mandolin, `violin` drones for nyckelharpa |
| 9 | **Expression curves per note or section** for long swells (a horn crescendo over 2 bars, a string swell into the climax) beyond `bow_env` | **nice to have** | the swell is a basic orchestral gesture | section `auto` of `gain_db`, `bow_env` `cresc`, velocity ramps |
| 10 | **Harp** (glissandi, arpeggios) | **nice to have** | colour in the triumph | `kokle`, `pluck` arpeggios |

**Minimum for this brief** (standing rule 19): gaps 1, 2 and 3 (brass, orchestral and epic percussion, a contrabass section with verified spiccato ostinati), then 5 and 6 (one hall, a wordless choir from `vox2`, A/B for the owner's ear); 4 and 7 make it current and complete; 8 only if the relay chooses a missing instrument.

## Checks needed

| Check id | What it measures | Value here | Threshold source | Rules |
|---|---|---|---|---|
| `clarity.low_end_owner` | shared | 12 dB down below 60 Hz for non-low roles; warn | [R]; value hand-tuned | R1 |
| `phone.top_end` | shared | existing thresholds | MANUAL.md | R4 |
| `clarity.role_empty` | shared | core roles by strand; error | eqmaps.json [R] | shared R3 |
