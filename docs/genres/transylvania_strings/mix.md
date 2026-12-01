# Transylvanian string band: Mix (genre config)

Adds to [docs/steps/mix.md](../../steps/mix.md). Three or four acoustic players in one room. The measured picture: [reference.md](reference.md) "Catalogue measurements"; the target curve `transylvania_strings` (engine/targets.json).

## What the measurements say

Against 1 kHz the reference set carries its weight at 80-125 Hz (the bass: +0.5 to +2 dB) and at 315-500 Hz (the kontra's dense middle: +2 to +3 dB), falls steadily from 2 kHz (-3.5 dB) to -9 dB at 5 kHz and -14.5 dB at 8 kHz, and has little under 50 Hz (-9.5 dB at 50 Hz). Against the taraf curve (`joc_taraf`) the old proxy for this scene read "2-3.5 dB lighter at 50-183 Hz" (no drum) and "2.5-3.5 dB brighter at 5-10 kHz" [R: reference.md "Carried from the Romanian research"]. The four village-band tracks that could be measured are darker again: 2 to 5 dB under the revival set from 3.7 kHz up. Dynamic complexity 3.5 (middle half 3.0 to 4.6): as steady as a pop master, because nobody drops out.

## Shared rules, configured

| Rule | Value here | Source |
|---|---|---|
| mix.general.R1, `spectrum.target_dev` | target `transylvania_strings`; regions under 40 Hz not counted | the curve's 31.5-40 Hz rest on one Bark band and the smoothness term (engine/targets.json `fit.note`) |
| mix.general.R2, `clarity.masked_share` | lead at most 35% masked | hand-tuned (the value of the acoustic combo genres) |
| mix.general.R3 | at most 3 sources within 10 dB at 150-400 Hz; core roles `lead`, `comp`, `bass` | three players; hand-tuned |
| mix.general.R4, `mix.low_end_mono` | mono below 120 Hz | copied from the acoustic Romanian settings; unmeasured (AcousticBrainz is mono) |
| mix.general.R7, `mix.lead_level` | the fiddle +2.2 to +8.2 LU against the rest of the band (K-weighted, gated); warn | the prímás stands in front; converted from hand-tuned: 0 to 6 dB by the earlier unweighted stem reading, plus the 2.2 LU between the two readings on the nearest measured band (the joc session 010, violin over accompaniment and bass) [M, 2026-12-01]; unconfirmed: no Transylvanian track exists, and the published joc violin reads -7.3 to +1.1 |
| mix.general.R11, `mix.width` | side minus mid -20 to -8 LU; warn | hand-tuned; unmeasured |
| mix.general.R16 | the space concept is one small room | R1 below |

## Rules

- **mix.transylvania_strings.R1** [tool] One room: at most one reverb return, and every instrument sends to it; no delay return. *Check:* `mix.space_count`. *Source:* a band of three in a village room or a dance house [I]; the count is hand-tuned.
- **mix.transylvania_strings.R2** [tool] No pumping: no sidechain between tracks, and a bus compressor, if any, has a ratio of at most 2. A warning. *Check:* `mix.bus_comp`. *Source:* acoustic folk "never resorts to a highly compressed and dense sound" [R: docs/genres/joc_tiganesc/master.md, after Sage Audio]; the ratio is hand-tuned.
- **mix.transylvania_strings.R3** [guide] Do not brighten toward a modern master. The reference set is 9 dB down at 5 kHz and the village tracks darker still; a top end under the curve is the dry band. *Source:* [reference.md](reference.md) "Catalogue measurements".
- **mix.transylvania_strings.R4** [guide] Keep the kontra's 300-500 Hz body: it is the band's middle and the curve has it. Clear the fiddle from it by arrangement and register, not by a deep cut. *Source:* the measured curve; mix.general.R23.
- **mix.transylvania_strings.R5** [guide] The fiddle in front and close; the kontra and the bass a step behind, near the centre; a second kontra or violin to the other side. No widening, no doubling, no throws. *Source:* [I].
- **mix.transylvania_strings.R6** [guide] Wordless calls sit in the room, behind the band; a sung voice sits beside the fiddle, not over it ([workflow.md](workflow.md) "Lead modes"; docs/voice/MIXING.md for the voice chain). *Source:* [V: Szalay 2021] (the fiddle goes on under the singing).

## Rule room

**Fixed 50% / free 50%.** The shared value. Fixed: the target, the one room, the mono point, no pumping. Free: the balance inside the stated ranges, the room's size and colour, each player's place.

## Checks needed

| Check id | What it measures | Default here | Threshold source | Rules |
|---|---|---|---|---|
| `mix.space_count` | returns; every instrument sends to a space | at most 1 return; error | hand-tuned | R1 |
| `mix.bus_comp` | sidechains between tracks; bus compressor ratio | none; at most 2; warn | hand-tuned | R2 |
| `spectrum.target_dev` | deviation from `transylvania_strings`, from 40 Hz up | warn | targets.json | mix.general.R1 |
| `clarity.masked_share` | lead masked share | at most 35%; error | hand-tuned | mix.general.R2 |
| `clarity.lowmid_crowd` | sources within 10 dB at 150-400 Hz | more than 3; warn | hand-tuned | mix.general.R3 |
| `mix.low_end_mono` | correlation below 120 Hz | error | copied; unmeasured | mix.general.R4 |
| `mix.lead_level` | lead against the rest | +2.2 to +8.2 LU; warn | converted from hand-tuned (session 010) | mix.general.R7 |
| `mix.width` | side minus mid | -20 to -8 LU; warn | hand-tuned | mix.general.R11 |
| `mix.mono_fold`, `mix.headroom`, `phone.top_end`, `ring.tone`, `mix.section_contour`, `mix.returns_filtered`, `clarity.crest`, `mix.eq_extreme`, `performance.loudness_span`, `clarity.role_empty` | as shared | shared | shared | mix.general |

## Sources

[reference.md](reference.md) "Catalogue measurements", "Sources".
