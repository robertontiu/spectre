# game_loop: Mix

Genre config for [docs/steps/mix.md](../../steps/mix.md). Source ids resolve in [README.md](README.md). The mix is made for a place it will never hear: under hits, abilities and interface sounds, at a level the game sets. It also has to come apart: four layers, each usable alone, that sum to the whole.

## The mix, in one paragraph

Orchestration first, light moves: the ensemble is acoustic and the balance is written before it is mixed. One hall. The pulse in front, the bed around it, the drums behind and dry, the flute inside the room and behind the pulse. Nothing owns 2-5 kHz. Nothing by intent under 50 Hz. Mono-safe.

## EQ map

`engine/eqmaps.json` `game_loop`. All rows hand-tuned from the score genres' maps [R S20], narrowed for music under effects; moves of 1-3 dB, wider only to fix a named fault (mix.general.R13). Cross-check: the same roles in `chamberscore` and `cinematic` put their "own" bands higher for strings (8-16 kHz) and the lead (1.5-4 kHz); here those bands are deliberately not owned, which is this genre's disagreement with them, not an error in either.

| Role | High-pass | Control | Owns | Why |
|---|---|---|---|---|
| `low-strings` (cellos, contrabass) | 35-45 Hz | 200-400 Hz | 60-200 Hz | the low end's body; nothing under 50 Hz by intent |
| `kick` (the low drum) | 35-45 Hz | 250-500 Hz | 60-120 Hz | a soft stroke's fundamental; no click to add |
| `pluck` (harp, dulcimer) | 80-120 Hz | 200-400 Hz | 600 Hz-1.8 kHz | the figure's notes; the strike above 2 kHz is left as it falls, not lifted |
| `lead` (flute) | 200-300 Hz | 2.5-4.5 kHz | 700 Hz-2 kHz | the tone, not the edge |
| `choir`, `pad` | 150-250 Hz | 200-500 Hz and 2-5 kHz | 400 Hz-1.2 kHz | vowel body, no presence peak |
| `strings` (upper) | 120-200 Hz | 2-5 kHz | 300 Hz-1.2 kHz | warmth, not sheen |
| `perc` (frame drums) | 80-120 Hz | 2.5-5 kHz | 150-400 Hz | the skin's body; the slap is tamed |
| `hats` (shaker) | 300-600 Hz | 2.5-5 kHz | 6-10 kHz | quiet air; the only owner of the top |
| `return` | 200-300 Hz | 300-600 Hz | low-pass 6-9 kHz | one hall, filtered |

## Glue

- **One space.** Every layer sends to the same hall (the engine's `hall`, decay about 1.5-2 s, pre-delay 15-25 ms); the drums send least. The reverb is part of each layer's stem: a layer played alone carries its own share of the room.
- **No bus compression that reacts across layers.** A compressor on the mix bus keyed by the drums makes the pulse pump when the game mutes the drums' stem and not otherwise: the stems would no longer sum to the mix. Per-track levelling only, light (the acoustic genres' `dynamics` keep path does the rest at the master).
- **No sidechain ducking between layers**, for the same reason.
- **Saturation**: none needed; a little on the low drum at most.

## Rules

- **mix.game_loop.R1** [judge] The layers are declared and independent: `mix.marks.loop_layers` maps every track to one of `pulse`, `bed`, `drums`, `melody` as the palette assigned it; no bus holds tracks of two layers unless it is the layer-free master bus; no compressor, ducker or dynamic EQ on any track or bus is keyed by a track of another layer; and no compressor sits on a bus that carries more than one layer. *Source:* layers are independent files that play in several configurations [V S5]; a stem must not carry the gain movement of something that is not in it (stem practice; `engine/gameloop.py`) [R S9]; README "Adaptive music".
- **mix.game_loop.R2** [tool] The premaster stays at or under its target at 2-5 kHz: the mean deviation over those third octaves lies between -6 and +1 dB, and the regional deviations stay inside the shared limit from 50 Hz up. *Check:* `spectrum.target_dev`, `window_hz` 2000-5000, `window_db` -6 to +1, `min_hz` 50. *Source:* the band where effects and interface sounds read and the ear is most sensitive [B S17; V S11, excerpt]; the target is itself 5.5-15.5 dB under 1 kHz there [R M2]; the bounds are hand-tuned; warn. The master keeps what the mix leaves here: it does not boost 2-5 kHz (`no_boost_hz` in engine/genres.json, [master.md](master.md) "Settings"), and the deviation is laid where the master lays it (the mean of 500 Hz-2 kHz).
- **mix.game_loop.R3** [tool] The melody sits behind the bed: the flute's loudness is 1 to 9 LU under the rest of the mix in the sections it plays, and it is not more than half masked. *Checks:* `mix.lead_level`, range -9 to -1; `clarity.masked_share`, `lead_max` 0.5 at the mix. *Source:* the tune is what tires first and works best understated [V S4, S6]; the range and the 0.5 are hand-tuned; the level is a warn, burial an error.
- **mix.game_loop.R4** [tool] The low end is mono below 100 Hz. *Check:* `mix.low_end_mono`, `below_hz` 100. *Source:* phones and many televisions fold or drop it; the game's effects own the sub (README "Mixing under sound effects"); 100 Hz is hand-tuned (the reference records themselves are not mono there: correlation 0.6 [R M1]).
- **mix.game_loop.R5** [judge] Section dynamics are played, not ridden: per track, gain plus section automation stays within ±2 dB of the mix's starting balance across the cycle, and no automation value differs between the cycle's last and first bar. *Source:* a level ride that wraps is a step at the seam (README "Seamless-loop rendering", item 2); layer stems must each carry the dynamics [V S7]; ±2 dB is hand-tuned.
- **mix.game_loop.R6** [judge] The ledger records, for each layer, its loudness alone and what the four sum to, and states that the mix was checked in mono and at a low monitoring level. *Source:* the game plays the layers in several configurations and at a low level under effects [V S5, S10 excerpt]; mix.general.R5.
- **mix.game_loop.R7** [guide] Mix at the level the game will play it: quiet, with something else on top. Put a noise burst or a click track over the render when judging the balance; what disappears under it is too soft, what cuts through it is in the effects' band. For R6's low-level check, `tools/v2.py listen <session> --low-level` (engine/lowlevel.py) plays the mix at 55 dB SPL and names, for the mix and each `loop_layers` layer alone, the third octaves still over the threshold of hearing and those that drop out against 80 dB SPL; quote its verdicts in the ledger. *Source:* [I, from S10, S11]; the ear: retro 032 G4.
- **mix.game_loop.R8** [guide] Tame transients at the source (a softer stroke, a lower velocity) before reaching for a compressor: the measured references keep 12-19 dB of crest per region [R M1], and a flattened drum is still a drum in the effects' way. *Source:* [I].
- **mix.game_loop.R9** [guide] Width from the room and from placing the two pulse instruments apart, not from wideners: the references sit at side minus mid -4 LU [R M1], and the mix is checked in mono. *Source:* mix.general.R5; [I].

## Rule room

**Fixed 50% / free 50%.** The shared value. Fixed: independent layers, the 2-5 kHz window, the melody behind the bed, mono low end, played dynamics. Free: the balance inside the hierarchy, the hall, the EQ moves inside the map.

## Shared rules, configured

| Rule | Value here | Source |
|---|---|---|
| mix.general.R1 (`spectrum.target_dev`) | target `gameloop_ref`; regions from 50 Hz; the 2-5 kHz window of R2; warn | [R M2]; hand-tuned |
| mix.general.R2 (`clarity.masked_share`) | lead at most 0.5 masked at the mix (0.35 shared); any stem 0.9 | hand-tuned: the lead sits behind the bed by design (rule of room 3) |
| mix.general.R4 (`mix.low_end_mono`) | 100 Hz | hand-tuned |
| mix.general.R7 (`mix.lead_level`) | -9 to -1 LU; warn | hand-tuned |
| mix.general.R10 (`mix.returns_filtered`) | high-pass at 200 Hz or over | the EQ map's return row |
| mix.general.R11 (`mix.width`) | side minus mid -12 to -3 LU; warn | [R M1]: median -4.1, middle half -6.1 to -1.7; the range hand-tuned around it |
| mix.general.R12 (`clarity.crest`) | no genre minimum set | the references' crest is 12-19 dB per region [R M1]; not calibrated on a render |

## Shared rules, overridden

- mix.general.R15: applies with this reading: the hierarchy is pulse, bed, drums, melody (the melody last), and the levels follow it. Reason: the shared rule expects the lead at the top; here it is behind the bed (R3).
- mix.general.R27: applies with this reading: front and back are set by level, with the pulse in front and the drums behind it; the lead-over-drums margin has no genre minimum. Reason: the lead is not the front source in this genre.

## Checks needed

| Check id | What it measures | Value here | Threshold source | Rules |
|---|---|---|---|---|
| `spectrum.target_dev` | shared, with the genre window | 2-5 kHz at -6 to +1 dB; from 50 Hz; warn | hand-tuned | R2 |
| `mix.lead_level` | shared | -9 to -1 LU; warn | hand-tuned | R3 |
| `clarity.masked_share` | shared | lead 0.5, any 0.9 at the mix; error | hand-tuned | R3 |
| `mix.low_end_mono` | shared | below 100 Hz; error | hand-tuned | R4 |
| `mix.width` | shared | -12 to -3 LU; warn | measured, range hand-tuned | shared R11 |
| `mix.returns_filtered` | shared | 200 Hz; warn | EQ map | shared R10 |
| `mix.mono_fold`, `mix.headroom`, `mix.trial_master`, `mix.shared_space`, `phone.top_end`, `ring.tone` | shared | shared values | shared | shared |

R6's low-level check is an ear, not a check: `listen --low-level` (R7) reports it for the ledger and the reviewer reads it there.
