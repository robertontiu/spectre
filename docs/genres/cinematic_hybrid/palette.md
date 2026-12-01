# Cinematic hybrid: Palette (genre config)

Adds to [docs/steps/palette.md](../../steps/palette.md). Runs **early**, before the theme ([workflow.md](workflow.md)): it builds the template the piece is written into. It writes no notes.

## The template

Roles (EQ map vocabulary: `sub`, `low-strings`, `strings`, `brass`, `lead`, `choir`, `kick`, `snare`, `pad`, `return`): see "Layer roles" below for what each supplies and what it must not do.

**Core roles** (for `clarity.role_empty`): `sub`, `low-strings`, `strings`, `brass` or `lead`, and `choir` in the strands `default`, `newest`, `choir`, `anthem`. In `score`, `pop` and `sounddesign` the choir is not core; in `sounddesign` only `sub` and one of `pad`, `kick` are core (engine/eqmaps.json `cinematic` core; narrowed by strand from brief.md "The strands", hand-tuned). Source ids resolve in the genre's README.

**Scale** is the genre's centre: "an orchestra made larger than a concert hall by electronic low end, percussion layers and sound design" [R S8, S10]. The palette therefore has three sizes for the theme (one instrument; a section; everyone) and keeps something back.

## Rules

- **palette.cinematic_hybrid.R1** [tool] Below 60 Hz only `sub`, `kick` (big drums, impacts) and `low-strings` carry energy; every other source is at least 12 dB down there. *Check:* `clarity.low_end_owner`, sub line 60 Hz. *Source:* the sub at 30-60 Hz; the acoustic layer must not "fight the sub below 60 Hz" ("Layer roles" below, hand-tuned); 12 dB is the shared hand-tuned value.
- **palette.cinematic_hybrid.R2** [judge] The theme is cast in at least two sizes, and something is held back: the palette names the small voice that states the theme first (one instrument or a soloist) and the large one (a section or a tutti doubling), and the ledger names at least one colour reserved for the climax (trumpets, timpani, the choir, the full percussion or the full hybrid layer). In `sounddesign` it names the signature sound and what is reserved. *Source:* the theme "heard first small ... then answered by everyone" [R S4]; trumpets and timpani added only for the full statement (Beethoven's own order) [R S21, M5]; the sparse lead-in so the climax reads larger [R S1].
- **palette.cinematic_hybrid.R3** [judge] A braam, hit or other stacked design states what each layer supplies (sub, low brass, the distorted synth layer, the transient, the tail), and no two layers supply the same thing. *Source:* the braam as "low brass and synth layers with distortion" and a sub [R S9]; docs/MANUAL.md `braam`. This is shared palette.general.R9 made specific to the genre's stacks.
- **palette.cinematic_hybrid.R4** [tool] The air comes from instruments: no added noise layer; the phone view stays under the genre curve. *Check:* `phone.top_end`. *Source:* "the air comes from violins, cymbals and choir, not from synth hiss" [R M1]; air and width must not come from added hiss ("Layer roles" below, hand-tuned).
- **palette.cinematic_hybrid.R5** [guide] One long hall for orchestra and choir (and for every soloist of a relay, so they sound like one room), a shorter room for drums. *Source:* [R S5]; "Layer roles" below, Space.
- **palette.cinematic_hybrid.R6** [guide] Folk or unusual solo instruments are voices in the story, not costume: one stage position each, the same hall. *Source:* game scoring's practice [R S14, M5].
- **palette.cinematic_hybrid.R7** [guide] Choose the era by its sound design: a sub and a riser (2000s), braams and pulses (2010-2016), ticks, drones, processed voices and silence (2017-). *Source:* [R S9, S10, S8].

## Rule room

**Fixed 75% / free 25%.** The shared value ([docs/steps/README.md](../../steps/README.md) "Rule room"); this config gives no reason to fix more.

## Shared rules, configured

| Rule | Value here | Source |
|---|---|---|
| palette.general.R3 (`clarity.role_empty`) | core roles above, by strand | eqmaps.json; hand-tuned by strand |
| palette.general.R5 (`clarity.low_end_owner`) | sub line 60 Hz (R1) | hand-tuned |
| palette.general.R10 (nearest wrong sounds) | the list below | hand-tuned |

## Nearest wrong sounds

Hand-tuned (they hold for the genre [I]): a General MIDI-like synth brass (reads 1990s keyboard); a full orchestra in a dry room (reads a sample demo); the 2010 braam on every act change (reads 2011 trailer parody); a choir pad with no articulation; a supersaw lead playing the theme (reads trance); a trap hi-hat bed (reads "epic trap"); bagpipe drones that never stop (reads Scottish tourism); a 4-on-the-floor kick in the triumph (reads EDM anthem).

## Layer roles

Sourced where a cell cites [R S5], else hand-tuned:

| Part | Layers and what each supplies | Must *not* |
|---|---|---|
| Sub / floor | a sine or synth sub under hits and braams (30-60 Hz), sub drops into act changes | follow every orchestral bass note; be wide |
| Low strings and bass | celli and contrabasses (body 60-250 Hz), doubled by a synth bass in the hybrid strand | fight the sub below 60 Hz: high-pass the acoustic layer near the sub's band when both play |
| Ostinato | violins/violas spiccato (attack 2-5 kHz), a pulse synth (transient), piano doubling (definition) | mask the theme's octave |
| Theme | horns (body 200-800 Hz), then strings in octaves (presence 1-3 kHz), then choir and trumpets (top) | sit in the same octave as the ostinato |
| Brass power | trombones, tuba (100-500 Hz), braams (sub + low brass + distorted synth 100-2,000 Hz) | stack with taiko at the same moment without carving |
| Percussion | taiko / big drums (50-150 Hz body + room), toms, timpani, snare ensemble, electronic impacts (transient, sub), cymbal swells (air) | read as one sample (offset layers 10-25 ms [R S5]) |
| Choir | wordless chant or texture (300 Hz-3 kHz), the climax "ah" | carry words over the full orchestra |
| Air and width | violins' top, cymbals, choir air, reverb | come from added hiss |
| Space | a long hall with pre-delay for orchestra and choir; shorter rooms for drums | wash the ostinato's attacks |

## Synth layers and bass

A sub and sub drops under the drums; braams (low brass with a distorted synth layer and a sub) [R S9]; pulses and arpeggios; pads under the strings; risers, Shepard-tone rises, reverse swells [R S10]; distorted bass in the action strands (guitars and an "orchestra on speed" in a hybrid action score) [R S10].

## Current practice (2024-2026)

What a current cue has that an older one does not; the engine answer in brackets:
1. **Loud, limited masters stay the norm** in trailer-house releases (DR 4-5 in 2022-2026 albums) while film-score albums stay dynamic (DR 9-11) [R S19] ([master.md](master.md); `score` with `dynamics` keep).
2. **Invented and repurposed instruments** (a cello bowed like a long horn, scraped metal) [R S10] (partly: `sampler` resampling, `granular`, `comb`, `resonator`).
3. **Pulse instead of ostinato**: ticks, heartbeats, single repeated notes, Shepard-tone rises [R S10, S4] (any tonal or drum track as a tick; `shepard`).
4. **Folk instruments as setting** in epic scores: nyckelharpa, hardanger fiddle, hurdy-gurdy, Nordic folk with choir, a folk band with an orchestra [R S14] (partly: "Engine mapping" below; the relay in [case-ode-relay.md](case-ode-relay.md)).
5. **Game-trailer and advertising scale**: AAA game trailers and ads following the trailer arc [R S13] ([form.md](form.md)).
6. **Silence and the sparse lead-in** as the climax device [R S2, S3] (`exit` `silence`, `cut`).
7. **The newest tonal target** `cinematic_2019` (2019-21; 2022-26 extrapolated) and **tempo up** to about 120 written (thin) [R M1].

## Engine mapping

The engine has the genre's core: `strings_section` (`violins`, `violas`, `celli`, `basses`; `sp`, `trem`, `pz`, `bow_env` `swell`/`cresc`/`dim`), `brass`, `woodwind`, `timpani`, `bassdrum`, `taiko`, `suscymbal`, the trailer effects `braam`, `impact`, `whoosh`, `shepard`, the `hall`, the wordless `vox2choir`, `vox2` and `choir`, folk soloists (`nai`, `ney`, `violin`, `cimbalom`, `kokle`, `dudas`, `trembita`, `lira`, `oud`, `accordion`, `fiddle`), `piano`, `celesta`, `glockenspiel`, synths and sub (`polysynth`, `supersaw`, `sub`, `fmgrowl`, `wavetable`), section `exit` and `enter` transitions, and `dynamics` keep for the score strand (docs/MANUAL.md "Orchestra and trailer") [R M4]. `taiko`, the trailer effects and `accordion` are hand-tuned (no recordings to fit).

**Still missing**, with what to do without each [R M4]:

| Gap | Rank | Without it |
|---|---|---|
| **Other folk instruments**: Irish / Scottish pipes and tin whistle; mandolin / bouzouki (tremolo-picked); a frame drum (bodhrán, tambourine); nyckelharpa (sympathetic strings); bandura | important for a wider map of traditions | stand-ins: `dudas` for pipes, `nai`/`ney` for whistle, `oud` tremolo for mandolin, `violin` drones for nyckelharpa |
| **Expression curves per note or section** for long swells (a horn crescendo over 2 bars, a string swell into the climax) beyond `bow_env` and the brass and timpani articulations | nice to have (the swell is a basic orchestral gesture) | section `auto` of `gain_db`, `bow_env` `cresc`, velocity ramps |
| **Harp** (glissandi, arpeggios) | nice to have (colour in the triumph) | `kokle`, `pluck` arpeggios |

## Checks needed

| Check id | What it measures | Value here | Threshold source | Rules |
|---|---|---|---|---|
| `clarity.low_end_owner` | shared | 12 dB down below 60 Hz for non-low roles; warn | hand-tuned | R1 |
| `phone.top_end` | shared | existing thresholds | MANUAL.md | R4 |
| `clarity.role_empty` | shared | core roles by strand; error | eqmaps.json | shared R3 |
