# Latin pop: Mix (genre config)

Adds to [docs/steps/mix.md](../../steps/mix.md). The lead is an instrument (Spectre makes instrumentals only). Source ids resolve in the genre's README.

## Targets

| Item | Value | Source |
|---|---|---|
| Target curve | by strand: `latinpop_dark` (`bolero`, `acoustic`), `latinpop_ref` (`ballad`, default), `latinpop_bright` (`bachata`), `latinpop_urbano` (`urbano`) | [R M3] ([master.md](master.md)) |
| The middle | every strand measured sits within about 3 dB of `latinpop_ref` from 125 Hz to 5 kHz (relative to 1 kHz); the strands differ by 12-20 dB at 31.5-50 Hz and by up to 13 dB at 12.5-16 kHz | [R M2] |
| Lead level, instrument | -2 to +2 LU against the rest (K-weighted, gated) | the measured pop vocal levels applied to the instrument lead: -1.1 LU against the rest, -3.2 to +1.6 within one SD, plain BS.1770 on 62 pop and rock multitracks [R S34]; 2.7 dB over the accompaniment A-weighted, about 2.4-5.6 dB lower read K-weighted [R S35]; [R M6]; the first Latin pop track's requinto -1.3, and -0.8 in the mambos it leads alone [R M6] |
| Mono | below 120 Hz | [R S10]; the engine default |
| Image | centred: most of the energy within the first 90 degrees; guitars, bongó and güira panned moderately | [R S10]; no width measurement exists |
| Width (side minus mid) | -14 to -7 LU | hand-tuned from the centred-image advice [R S10] and the 2024 top-10 range [R S11] |
| Reverb return | high-pass 200-500 Hz, low-pass 6-12 kHz | EQ map below |
| EQ moves | light: presets of -1.5 dB cuts, no boosts, gentle on the guitars | EQ map below; hand-tuned |

## Rules

- **mix.latin_pop.R1** [tool] From 125 Hz to 5 kHz the premaster lies within 3 dB of the strand's target; outside that band the shared ±4 dB applies. *Check:* `spectrum.target_dev`. *Source:* measured: the middle of the spectrum is the genre; the ends are the strand [R M2]; using the measured spread as a limit is hand-tuned; warn.
- **mix.latin_pop.R2** [tool] The lead instrument sits -2 to +2 LU against the sum of the rest in the sections it plays. *Check:* `mix.lead_level`. *Source:* as in "Targets": no study measures a lead instrument's level, so the range is the measured pop vocal figures [R S34, S35] (converted); the old hand-tuned +1 to +3, converted to the K-weighted reading (+4.2 LU on the first Latin pop track), would be +5.2 to +7.2, which no section of that published track reaches [R M6]; warn.
- **mix.latin_pop.R3** [tool] Returns are filtered: high-pass at or above 200 Hz and a low-pass at or below 12 kHz. *Check:* `mix.returns_filtered`. *Source:* EQ map, reverb return row [R S31]; hand-tuned.
- **mix.latin_pop.R4** [tool] No static EQ band on a guitar track moves more than 4 dB. *Check:* `mix.eq_extreme`, 4 dB for roles `lead`, `acoustic`, `guitar`. *Source:* gentle on the guitars, they are the sound of the genre (EQ map below); 4 dB is hand-tuned.
- **mix.latin_pop.R5** [tool] Width lies between -14 and -7 LU. *Check:* `mix.width`. *Source:* as in "Targets"; hand-tuned; warn.
- **mix.latin_pop.R6** [judge] The percussion's two bands are kept apart by level and filter, and the ledger says how: the top voice (güira, maracas, shaker) is high-passed above the bongó's body, and where the lead is masked the ledger records a move on the güira's level or the requinto's register (a queued request to Palette + Parts) before any presence boost. *Source:* EQ map below [R S29]; a masked lead is fixed in the mix (requinto register, güira level), never by asking the master for presence (hand-tuned).
- **mix.latin_pop.R7** [guide] Timbales usually get no reverb; congas near the centre or spread so they do not clash; compress hand drums lightly, since a fast attack dulls the slap. *Source:* [R S29].
- **mix.latin_pop.R8** [guide] Do not carve the guitars to a curve: taking down the bass's 280 Hz and the guitars' 330 Hz shelves deepened the guitar's own hole at 250-315 Hz and sent the master to its limit. *Source:* [R M5].
- **mix.latin_pop.R9** [guide] For `urbano`, treat the kit and the 808 as in hip hop: the 808 owns the low end, the kick and 808 clipped on their bus; sidechain with an attack of 20-40 ms and a release of 80-120 ms, cut 200-400 Hz. *Source:* [R S8]; the hip hop map in engine/eqmaps.json, by analogy.

## Rule room

**Fixed 50% / free 50%.** The shared value ([docs/steps/README.md](../../steps/README.md) "Rule room"); this config gives no reason to fix more.

## Shared rules, configured

| Rule | Value here | Source |
|---|---|---|
| mix.general.R1 (`spectrum.target_dev`) | R1 | [R M2]; hand-tuned |
| mix.general.R4 (`mix.low_end_mono`) | 120 Hz | [R S10] |
| mix.general.R7 (`mix.lead_level`) | -2 to +2 LU | [R S34, S35] (converted); [R M6] |
| mix.general.R10 (`mix.returns_filtered`) | 200 Hz; low-pass at most 12 kHz | [R S31]; hand-tuned |
| mix.general.R11 (`mix.width`) | -14 to -7 LU | hand-tuned |
| mix.general.R13 (`mix.eq_extreme`) | 4 dB on guitars; 6 dB elsewhere | hand-tuned |

## The EQ map

Starting ranges; gentle on the guitars, they are the sound of the genre.
| Instrument | High-pass | Cut / control | Emphasise | Source |
|---|---|---|---|---|
| Requinto (lead guitar) | 100-150 Hz (its lowest string is A2, 110 Hz; hand-tuned) | 200-400 Hz mud | 1.5-2.5 kHz presence, 2-5 kHz when it leads; 8-12 kHz air | [R S30]; plucks hand-tuned [R S33] |
| Segunda (rhythm guitar) | 70-100 Hz | 200-400 Hz, a little more than on the requinto; give way at 2-4 kHz to the lead | 100-200 Hz body of its bass notes; 8-12 kHz strum air | [R S30]; cut the secondary source where the primary lives [R S31] |
| Bass guitar | 30-40 Hz | 300-500 Hz mud | 40-120 Hz; 800 Hz-1 kHz definition. Keep lines on A1 and above | [R S30]; [R M4] |
| Bongó, congas | 80-100 Hz (hand-tuned) | around 200 Hz | a little at 300-400 Hz, just enough air and presence around it; compress lightly, a fast attack dulls the slap | [R S29] (congas; applied to bongó) |
| Güira, maracas, shakers | 500-2,000 Hz | 3-4 dB around 6 kHz to leave room | 8-12 kHz | [R S29]; hats hand-tuned [R S33] |
| Piano | 60-100 Hz | 200-500 Hz mud | 60-200 Hz body; 2-5 kHz if masked | [R S30]; hand-tuned [R S33] |
| Strings, pads | 150-250 Hz | 300-600 Hz | 2-4 kHz; air | hand-tuned [R S33] |
| Dembow kit (soft reggaetón-pop) | the hip hop map (kick, 808, snare, clap, hats) in engine/eqmaps.json | | | |
| Reverb return | 200-500 Hz | 300-600 Hz | low-pass at 6-12 kHz | hand-tuned [R S33]; [R S31] |

Timbales and congas are kept nearer the centre or spread to avoid clashing with each other; timbales usually get no reverb [R S29].

**Glue** (hand-tuned): both guitars to one short room; percussion together; a gentle mix-bus compressor.

**Where Spectre stands** [R M5]: the first Latin pop track's project had nine `acguitar` tracks (requinto and segunda variants: articulations, not simultaneous layers), one bass, three `darbuka` tracks standing in for the bongó and a shaker for the maracas. No instrument reached the top octave: the master measures 5.5-6 dB under the reference albums' median from 5.3 to 12 kHz and 10 dB under at 12-15.5 kHz, which is as dark as the bolero and acoustic albums and far darker than bachata [R M3]. If a brief wants the bachata brightness, the missing layer is the top of the percussion (a real güira or maracas sound) and string noise on the guitars.

**How to build it in Spectre.** Set `"genre": "latinpop"`: light presets (-1.5 dB cuts, no boosts) for the guitars, the hip hop map for a dembow kit.
- *Guitars*: requinto and segunda on a `guitars` bus with one short `room` return (`mix.returns`, size 0.3, `predelay_ms` 10); the requinto's built-in double is its `chorus` fx, not a layer.
- *Percussion*: bongó and güira or maracas on a `perc` bus (light `comp`), the güira with `"humanize": {"ms": 3, "beta": 1.0}` (a player's drift, not jitter).
- *Soft reggaetón-pop*: the dembow kit and an 808 stack (`kicksub`/`kickclick`, `808` with glide, `clip` on the drum bus).

## Checks needed

| Check id | What it measures | Value here | Threshold source | Rules |
|---|---|---|---|---|
| `spectrum.target_dev` | shared; against the strand's target | ±3 dB at 125 Hz-5 kHz, ±4 dB elsewhere; warn | measured spread [R M2]; hand-tuned as a limit | R1 |
| `mix.lead_level` | shared | -2 to +2 LU; warn | [R S34, S35] (converted); [R M6] | R2 |
| `mix.returns_filtered` | shared | high-pass at least 200 Hz; low-pass at most 12 kHz; warn | hand-tuned | R3 |
| `mix.eq_extreme` | shared | 4 dB (guitar roles), 6 dB (others); warn | hand-tuned | R4 |
| `mix.width` | shared | -14 to -7 LU; warn | hand-tuned | R5 |
| `mix.low_end_mono` | shared | 0.9 below 120 Hz; error | [R S10] | shared R4 |
