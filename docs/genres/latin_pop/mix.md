# Latin pop: Mix (genre config)

Adds to [docs/steps/mix.md](../../steps/mix.md). The EQ map, glue and build notes below are carried whole from v1. In `voice` mode read [voice.md](voice.md) first: the voice comes first and everything is balanced around it.

## Targets

| Item | Value | Source |
|---|---|---|
| Target curve | by strand: `latinpop_dark` (`bolero`, `acoustic`), `latinpop_ref` (`ballad`, default), `latinpop_bright` (`bachata`), `latinpop_urbano` (`urbano`) | measured [R: master.md] |
| The middle | every strand measured sits within about 3 dB of `latinpop_ref` from 125 Hz to 5 kHz (relative to 1 kHz); the strands differ at the ends | measured [R: reference.md "The shared core" 2] |
| Lead level, instrument | -2 to +2 LU against the rest (K-weighted, gated) | the measured pop vocal levels applied to the instrument lead: -1.1 LU against the rest, -3.2 to +1.6 within one SD, plain BS.1770 on 62 pop and rock multitracks (Ward et al. 2017); 2.7 dB over the accompaniment A-weighted, about 2.4-5.6 dB lower read K-weighted on session 014 (Gerdes & Siedenburg 2023) [R: voice.md; docs/genres/pop_rock/reference.md "A lead instrument: level and space"]; session 014's requinto -1.3 and -0.8 in the mambos it leads alone [M, 2026-12-01] |
| Mono | below 120 Hz | Sage Audio; the engine default [R] |
| Image | centred: "the majority of sonic energy remains in the first 90 degrees"; guitars, bongó and güira panned moderately | Sage Audio [R]; no width measurement exists |
| Width (side minus mid) | -14 to -7 LU | hand-tuned from the centred-image advice and the 2024 top-10 range (MASTERING.md "Stereo width") |
| Reverb return | high-pass 200-500 Hz, low-pass 6-12 kHz | [R: EQ map below] |
| EQ moves | light: presets of -1.5 dB cuts, no boosts, "gentle on the guitars" | [R: below] |

## Rules

- **mix.latin_pop.R1** [tool] From 125 Hz to 5 kHz the premaster lies within 3 dB of the strand's target; outside that band the shared ±4 dB applies. *Check:* `spectrum.target_dev`. *Source:* measured: "the middle of the spectrum is the genre; the ends are the strand" [R: reference.md "The shared core" 2]; using the measured spread as a limit is hand-tuned; warn.
- **mix.latin_pop.R2** [tool] The lead instrument sits -2 to +2 LU against the sum of the rest in the sections it plays. *Check:* `mix.lead_level`. *Source:* as in "Targets": no study measures a lead instrument's level, so the range is the measured pop vocal figures (Ward et al. 2017; Gerdes & Siedenburg 2023 converted) [R]; the old hand-tuned +1 to +3, converted to the K-weighted reading (+4.2 LU on session 014), would be +5.2 to +7.2, which no section of the published 014 reaches [M]; warn.
- **mix.latin_pop.R3** [tool] Returns are filtered: high-pass at or above 200 Hz and a low-pass at or below 12 kHz. *Check:* `mix.returns_filtered`. *Source:* EQ map, reverb return row [R: below].
- **mix.latin_pop.R4** [tool] No static EQ band on a guitar track moves more than 4 dB. *Check:* `mix.eq_extreme`, 4 dB for roles `lead`, `acoustic`, `guitar`. *Source:* "gentle on the guitars, they are the sound of the genre" [R: below]; 4 dB is hand-tuned.
- **mix.latin_pop.R5** [tool] Width lies between -14 and -7 LU. *Check:* `mix.width`. *Source:* as in "Targets"; hand-tuned; warn.
- **mix.latin_pop.R6** [judge] The percussion's two bands are kept apart by level and filter, and the ledger says how: the top voice (güira, maracas, shaker) is high-passed above the bongó's body, and where the lead is masked the ledger records a move on the güira's level or the requinto's register (a queued request to Palette + Parts) before any presence boost. *Source:* [R: EQ map below; voice.md "Mastering": "Fix a masked voice in the mix (requinto register, güira level), never by asking the master for presence"].
- **mix.latin_pop.R7** [guide] Timbales usually get no reverb; congas near the centre or spread so they do not clash; compress hand drums lightly, since a fast attack dulls the slap. *Source:* Sound On Sound 2006 [R: below].
- **mix.latin_pop.R8** [guide] Do not carve the guitars to a curve: taking down the bass's 280 Hz and the guitars' 330 Hz shelves deepened the guitar's own hole at 250-315 Hz and sent the master to its limit. *Source:* LESSONS.md remix pass, 014 [R].
- **mix.latin_pop.R9** [guide] For `urbano`, the hip hop map applies to the kit and the 808; sidechain "attack 20-40 ms, release 80-120 ms", cut 200-400 Hz. *Source:* Mixgraph [R: reference.md C]; [docs/HIPHOP.md](../../HIPHOP.md).

## Rule room

**Fixed 50% / free 50%.** The shared value ([docs/steps/README.md](../../steps/README.md) "Rule room"); this config gives no reason to fix more.

## Shared rules, configured

| Rule | Value here | Source |
|---|---|---|
| mix.general.R1 (`spectrum.target_dev`) | R1 | [R]; hand-tuned |
| mix.general.R4 (`mix.low_end_mono`) | 120 Hz | [R] |
| mix.general.R7 (`mix.lead_level`) | -2 to +2 LU | Ward et al. 2017; Gerdes & Siedenburg 2023 (converted); session 014 |
| mix.general.R10 (`mix.returns_filtered`) | 200 Hz; low-pass at most 12 kHz | [R] |
| mix.general.R11 (`mix.width`) | -14 to -7 LU | hand-tuned |
| mix.general.R13 (`mix.eq_extreme`) | 4 dB on guitars; 6 dB elsewhere | hand-tuned |

## Carried from v1: EQ map, glue, where Spectre stands, how to build it

**EQ map** (starting ranges; gentle on the guitars, they are the sound of the genre):
| Instrument | High-pass | Cut / control | Emphasise | Source |
|---|---|---|---|---|
| Requinto (lead guitar) | 100-150 Hz [H] (its lowest string is A2, 110 Hz) | 200-400 Hz mud | 1.5-2.5 kHz presence, 2-5 kHz when it leads; 8-12 kHz air | iZotope EQ cheat sheet (acoustic guitar); [P] plucks |
| Segunda (rhythm guitar) | 70-100 Hz | 200-400 Hz, a little more than on the requinto; give way at 2-4 kHz to the lead and the voice | 100-200 Hz body of its bass notes; 8-12 kHz strum air | iZotope; Houghton (cut the secondary source where the primary lives) |
| Bass guitar | 30-40 Hz | 300-500 Hz mud | 40-120 Hz; 800 Hz-1 kHz definition. Keep lines on A1 and above (docs/MANUAL.md) | iZotope (bass guitar); [M] this repo |
| Bongó, congas | 80-100 Hz [H] | around 200 Hz | a little at 300-400 Hz, "just enough to bring some air around it, some presence"; compress lightly, a fast attack dulls the slap | Sound On Sound 2006 (congas; applied to bongó) |
| Güira, maracas, shakers | 500-2,000 Hz | 3-4 dB around 6 kHz to leave room | 8-12 kHz | Sound On Sound 2006 (shakers, tambourines); [P] hats |
| Piano | 60-100 Hz | 200-500 Hz mud | 60-200 Hz body; 2-5 kHz if masked | iZotope; [P] |
| Strings, pads | 150-250 Hz | 300-600 Hz | 2-4 kHz; air | [P] |
| Voice | this brief, "Mixing the voice" | | | |
| Dembow kit (soft reggaetón-pop) | docs/HIPHOP.md map (kick, 808, snare, clap, hats) | | | |
| Reverb return | 200-500 Hz | 300-600 Hz | low-pass at 6-12 kHz | [P]; Houghton |

Timbales and congas are kept nearer the centre or spread to avoid clashing with each other; timbales usually get no reverb (Sound On Sound 2006) [S].

**Glue** [H]: both guitars to one short room; percussion together; a gentle mix-bus compressor.

**Where Spectre stands** [M] (session 014's project): nine `acguitar` tracks (requinto variants and segunda variants: articulations, not simultaneous layers), one bass, three `darbuka` tracks standing in for the bongó, a shaker for the maracas, one voice. No instrument reaches the top octave: the master measures 5.5-6 dB under the reference albums' median from 5.3 to 12 kHz and 10 dB under at 12-15.5 kHz, which is as dark as the bolero and acoustic albums and far darker than bachata (next section). If a brief wants the bachata brightness, the missing layer is the top of the percussion (a real güira or maracas sound) and string noise on the guitars.

**How to build it in Spectre** (engine since 2026-11-25; docs/MANUAL.md "Production"). Set `"genre": "latinpop"`: light presets (-1.5 dB cuts, no boosts) for the guitars, the hip hop map for a dembow kit.
- *Guitars*: requinto and segunda on a `guitars` bus with one short `room` return (`mix.returns`, size 0.3, `predelay_ms` 10); the requinto's built-in double is its `chorus` fx, not a layer.
- *Percussion*: bongó and güira or maracas on a `perc` bus (light `comp`), the güira with `"humanize": {"ms": 3, "beta": 1.0}` (a player's drift, not jitter).
- *Soft reggaetón-pop*: the dembow kit and an 808 stack as in docs/HIPHOP.md "How to build it in Spectre".
- *Voice*: `singer` with `double`; its own `hall` return ducked by the voice.

Sources for these two sections: iZotope, EQ cheat sheet: https://izotope.com/en/learn/eq-cheat-sheet ; M. Houghton, How to achieve better separation in your mixes, Sound On Sound (2022): https://www.soundonsound.com/techniques/how-achieve-better-separation-your-mixes ; M. Senior, Q. What should I EQ to improve my muddy mixes?, Sound On Sound (2008): https://www.soundonsound.com/sound-advice/q-what-should-eq-improve-my-muddy-mixes ; a professional trance producer's EQ map (2026; docs/TRANCE.md); MusicBrainz search API and AcousticBrainz low-level data (CC0; https://acousticbrainz.org/), measured 2026-11-25; everything else in docs/PRODUCTION.md "Sources". Also: D. Daley, Recording Latin percussion, Sound On Sound (2006): https://www.soundonsound.com/techniques/recording-latin-percussion

## Checks needed

| Check id | What it measures | Value here | Threshold source | Rules |
|---|---|---|---|---|
| `spectrum.target_dev` | shared; against the strand's target | ±3 dB at 125 Hz-5 kHz, ±4 dB elsewhere; warn | measured spread [R]; hand-tuned as a limit | R1 |
| `mix.lead_level` | shared | -2 to +2 LU; warn | Ward et al. 2017; Gerdes & Siedenburg 2023 (converted); session 014 | R2 |
| `mix.returns_filtered` | shared | high-pass at least 200 Hz; low-pass at most 12 kHz; warn | [R] | R3 |
| `mix.eq_extreme` | shared | 4 dB (guitar roles), 6 dB (others); warn | hand-tuned | R4 |
| `mix.width` | shared | -14 to -7 LU; warn | hand-tuned | R5 |
| `mix.low_end_mono` | shared | 0.9 below 120 Hz; error | [R] | shared R4 |
