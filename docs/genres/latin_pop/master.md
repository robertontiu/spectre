# Latin pop: Master (genre config)

Adds to [docs/steps/master.md](../../steps/master.md). The settings are in `engine/genres.json` under `latinpop` (`master` and `master_by_strand`). Source ids resolve in the genre's README.

## Settings by strand

| `strand` | Target | LUFS | `eq` / `translate` | Evidence |
|---|---|---|---|---|
| `bolero` | `latinpop_dark` | -12.5 | 0.6 / 0.3 | bolero albums -12.7 [R M1] |
| `acoustic` (and a bare, amargue bachata) | `latinpop_dark` | -11.5 | 0.6 / 0.3 | acoustic -11.0, the dark set -11.9 [R M1] |
| `ballad` (and bolero-pop) | `latinpop_ref` | -10.5 | 0.6 / 0.3 | ballad albums -10.2, curve ≈ ref [R M1, M3] |
| `bachata` (modern, urban) | `latinpop_bright` | -10 | 0.6 / 0.3 | since 2010 -9.7, tag 2013-21 -9.8 [R M1, M2] |
| `urbano` (reggaetón, romantic dembow, Latin trap, Dominican dembow: extrapolated) | `latinpop_urbano` | -10.5 | 0.7 / 0.5 | tag 2015-21 -10.3; romantic dembow albums -10.6; trap -9.6 [R M1, M2]; `translate` as hip hop for an 808 on phones |
| `mexicano` (banda, norteño, sierreño, tumbados: extrapolated) | `latinpop_mexicano` | -10 | 0.5 / 0.3 | banda and norteño -9.6, 75 tracks, 8% lossless, tumbados unmeasured [R M2]; `eq` lower because the data is thin (hand-tuned) |
| `tropical` | `latinpop_ref` | -11.5 | 0.6 / 0.3 | -11.6 [R M2] |
| none (v1 default) | `latinpop_ref` | -11 | 0.6 / 0.3 | between the bolero and modern bachata medians, hand-tuned |
| the newest sound (2024-2026) | the strand's target, marked **extrapolated** | the strand's | | no data after 2021 |

All: true peak -1 dBTP, mono below 120 Hz, `dynamics` normal. `eq` and `translate` are hand-tuned. Every curve is extrapolated after 2021. A separate target exists only where the strand medians differ by more than the data's interquartile spread (about 3.5-4 dB per band in the bass, 2 in the middle): urbano and música mexicana qualify; tropical and the ballad fit `latinpop_ref` [R M2, M3].

**Not measured for any strand:** true peak, the loudness of the loudest section, PLR, short-term LRA, stereo width, low-end correlation. The open catalogue gives only a whole-track loudness estimate (±1-2 dB), a mono Bark-band spectrum and dynamic complexity, nothing after 2021-2022, and no published per-strand measurement was found [R M2]. The thresholds for those in "Checks needed" are hand-tuned starting values; local reference masters are the only way to fill them.

## Rules

- **master.latin_pop.R1** [tool] The master's strand is the brief's, and the target and loudness are that strand's row above, within ±0.5 LU, unless an override is listed with a reason. Integrated loudness stays inside -14 to -8 LUFS in every case. *Checks:* `master.settings_from_genre`, `master.lufs`. *Source:* measured strand medians [R M1, M2]; -14 to -8 LUFS as a good range for Latin masters (advice) [R S10].
- **master.latin_pop.R2** [tool] PLR is at least 9 dB (8 in `urbano`), and loudness range is at least 5 LU in `bolero` and `ballad`. *Checks:* `master.plr`, `master.lra`. *Source:* the engine's test master read PLR 10.0 at -11 LUFS [R M4]; bolero and balada are the most dynamic strands by dynamic complexity [R M2]; all four values are hand-tuned (no PLR or LRA data exist); warn.
- **master.latin_pop.R3** [judge] A track with a dembow or 808 low end is mastered as `urbano`: if the groove layer runs a kick-and-dembow cell or an 808 bass through most of the track, the strand is `urbano`, or the ledger gives the measurement that justifies another target. *Source:* the romantic dembow albums have 3.5-7 dB more at 31.5-63 Hz than `latinpop_ref` and match the reggaetón tag within 1 dB from 50 Hz up [R M1, M2].
- **master.latin_pop.R4** [guide] Loudness is not what separates the strands, and normalisation turns them all down to the same level: do not chase level. A louder or quieter setting than the strand's row (a dembow-driven track 1-2 dB louder, a bare bolero 1-2 dB quieter) needs a reason in the ledger. *Source:* "Reading the measurements" below [R M2]; [R S27]; shared master.general.R14.
- **master.latin_pop.R5** [guide] Where a track sits between strands, measure against each candidate target and keep the closest: for the first Latin pop track `latinpop_dark` was 5-7 dB closer on top than `latinpop_ref` or `latinpop_bright`. *Source:* [R M5].
- **master.latin_pop.R6** [guide] A track that is dark for bachata may be right for a bolero: read the top end against the strand's own range before calling it a fault. A darker target also makes the same breath or noise measure worse. *Source:* [R M3, M5].
- **master.latin_pop.R7** [guide] Expect the EQ near its limit at 100-200 Hz with a nylon-guitar-and-bass band against a borrowed curve; give the bass body at 100-150 Hz and the guitars at 180-250 Hz in the mix, and accept some of the hole. *Source:* [R M4]. With `latinpop_ref` the "hole" is smaller: it was the old borrowed `rock` curve's hump [R M3].

## Rule room

**Fixed 100% / free 0%.** The shared value ([docs/steps/README.md](../../steps/README.md) "Rule room"); this config gives no reason to fix more.

## Shared rules, configured

| Rule | Value here | Source |
|---|---|---|
| master.general.R1, R2 | the table above | genres.json; [R M1, M2] |
| master.general.R3 (`master.true_peak`) | -1 dBTP | engine default (lossy codecs add about 0.5 dB) |
| master.general.R5 (`master.plr`, `master.lra`) | R2 | hand-tuned |
| master.general.R7 (`master.low_end_mono`) | 120 Hz | [R S10] |
| master.general.R9 (`master.width`) | -14 to -7 LU | hand-tuned ([mix.md](mix.md)) |

## The measurements behind the settings

**The engine test** [R M4] (8 bars of bachata derecho and majao on the engine's instruments: requinto on `acguitar` an octave up with a chorus, segunda, bass, bongó on two high `tom`s, güira on `shaker`; 128 bpm), mastered on the old borrowed curve (the mean of a published pop and rock average spectrum [R S28]) at `eq` 0.6 and -11 LUFS: -11.0 LUFS, -1.07 dBTP, PLR 10.0, no warnings, top end within 3.5 dB of the curve. The EQ sat at its limits at 100-200 Hz (-13 dB at 125 Hz after EQ) and 31-40 Hz: a nylon-guitar-and-bass band has a hole where that curve wants body. The first test, with the bass down to E1/F1, put 40 Hz 7.8 dB over the curve: keep bass lines on A1 and above.

**The Latin records against that curve** [R M3] (Bark bands, medians, dB relative to each track's level at 510 Hz-2 kHz; the tags `latin pop`, `bachata`, `bolero`, `latin`: 1,932 tracks 1995-2021, heavy with urbano from 2015; and the 24 reference albums):
| Band (Hz, as analysed) | tags 1995-99 | tags 2010-14 | tags 2015-21 | the 24 albums | boleros | acoustic | bachata | old borrowed curve | first Latin pop track |
|---|---|---|---|---|---|---|---|---|---|
| 32-97 (bass) | +8.7 | +9.9 | +12.2 | +9.5 | +6 to +9 | +11 | +6 to +13 | +6.2 | +7.7 |
| 97-140 | +6.2 | +5.7 | +6.1 | +5.6 | +2.5 to +5 | +7 to +8 | +3 to +8 | +9.1 | +8.8 |
| 140-183 | +3.9 | +2.9 | +3.4 | +3.4 | +2 to +4 | +4 to +5 | +2 to +7 | +8.2 | +7.7 |
| 183-291 | +6.7 | +6.3 | +6.4 | +6.7 | +5 to +7 | +8 to +11.5 | +5 to +9 | +9.2 | +10.0 |
| 5300-6400 | -6.8 | -6.8 | -6.6 | -6.2 | -5 to -10 | -13 to -15 | -4 to -7 | -7.3 | -12.0 |
| 7700-9500 | -7.4 | -6.9 | -6.4 | -5.8 | -7 to -10 | -13 to -14 | -3 to -6 | -9.8 | -11.4 |
| 9500-12000 | -8.9 | -7.9 | -7.5 | -6.9 | -9 to -12 | -13 | +1 to -7 | -12.3 | -13.1 |
| 12000-15500 | -12.0 | -11.5 | -10.3 | -11.3 | -12 to -15 | -21 | -4 to -11 | -16.6 | -21.7 |

- **What changed:** the bass band rose 3.5 dB, almost all after 2014 (the urbano years); the top rose about 1.5 dB. Most of the bass rise is likely the urbano share of the catalogue growing (the reggaetón tag itself gained only 1.5-2 dB) [I]. Estimated loudness of the 24 albums: median -11.1 LUFS (middle half -14.9 to -9.5).
- **The borrowed curve against Latin records** asked for 3.3 dB less in the bass band, 2.5-5 dB more at 97-291 Hz and 2.5-5.5 dB less from 6.4 kHz up than the albums have: its "hole at 100-160 Hz" was the curve's hump, not a hole in the band.
- **The first Latin pop track** carried the borrowed curve's low mids (3-4 dB over the albums from 97 to 510 Hz). Its top, 5.5-6 dB under the all-album median and 10 dB under at 12-15.5 kHz, is inside the range of the bolero and acoustic albums: dark for bachata, not for a bolero with nylon guitars.
- **The targets:** `latinpop_ref`, the default (the 24 albums with data, 301 tracks): against the borrowed curve +6 to +8 dB at 31.5-63 Hz, -2.5 to -4.5 dB at 125-250 Hz, +2 to +6 dB from 6.3 kHz up; points 31.5 Hz -11, 40 -7, 50 -2, 63 +2.5, 80 +4, 100 +4, 125 +2, 160 +2, 200 +1.5, 250 +3, 315 +2.5, 400 +2, 500 +2.5, 630 +3, 800 +2, 1k 0, 1.25k -1, 1.6k -1.5, 2k -3, 2.5k -3.5, 3.15k -5, 4k -6.5, 5k -7, 6.3k -6.5, 8k -6, 10k -7.5, 12.5k -10.5, 16k -17.5 (dB re 1 kHz). `latinpop_dark` (the bolero and acoustic albums, 66 tracks; 4.5-6 dB darker at 6.3-12.5 kHz) and `latinpop_bright` (the bachata albums, 81 tracks; 1-3 dB brighter). `latinpop_urbano` (the reggaetón tag 2015-21, 262 tracks) and `latinpop_mexicano` (75 tracks, thin) from the strand table below. Curves, n, spread and validation in engine/targets.json; the released tracks keep their masters until the owner approves a remaster (`master --published` reproduces their settings).

**Mastering per strand** [R M2] (estimated integrated loudness, median and middle half; dynamic complexity in dB, higher means more movement; [R] rows are advice):
| Strand | Integrated (est. LUFS) | Dynamic complexity | How the loudness is reached | Low end and width | Top end | Playback |
|---|---|---|---|---|---|---|
| **Bolero** | -12.7 (-15.0 to -11.5; 49) | **4.3** (3.7-5.0): the most dynamic | light: the lead first, compressed a little, ridden by hand [R S36]; avoid additional compression where possible [R S10] | acoustic bass or guitar bass; a centred image [R S10] | the darkest: `latinpop_dark` (16 kHz -22.5) | streaming and radio; -16 to -12 LUFS advised for traditional styles [R S10] |
| **Balada, Latin pop ballad** | -10.2 (-12.5 to -9.4; 72) | **4.4** (3.9-5.7) | as bolero, with a pop limiter (hand-tuned) | as bolero; a bass guitar | ≈ `latinpop_ref` (within 1.5 dB up to 10 kHz, 1.5-3.5 dB brighter above) | radio, streaming |
| **Acoustic pop** | -11.0 (-13.5 to -10.1; 29) | 3.7 (3.1-4.3) | light (hand-tuned) | small; centred | dark (`latinpop_dark`) | streaming |
| **Bachata** | albums -10.9, since 2010 **-9.7**; tag -10.5 (-12.0 to -9.5; 90), 2013-21 -9.8 | **3.0-3.4**: among the most even of all (trance 3.2) | a steady band at one level: the güira and guitars never stop, so there is little to ride (hand-tuned, from the 8th-note texture) | electric bass, mono; guitars and bongó panned moderately [R S10] | bright: `latinpop_bright`; the tag even brighter at 12.5-16 kHz (-6.5, -9.5) | dancing and streaming [R S21] |
| **Reggaetón, romantic dembow** | tag 2004-09 -10.0, 2015-17 -10.2, 2018-20 -10.3, 2021 -10.8; romantic dembow albums -10.6 | 3.6-3.9 | limiting toward as loud as other current releases [R S26]; the 808 and kick clipped on their bus as in hip hop (by analogy); a sidechained low end [R S8]; [R S14] | **mono low end** carrying the heaviest sub of the genre (`latinpop_urbano`: +5.5 to +6 at 50-63 Hz re 1 kHz); width above it from pads, doubles and throws, a widened copy about 20 dB down [R S39] | as `latinpop_ref`, with 1-1.5 dB more at 2-5 kHz | streaming first; also club and perreo parties [R S20] |
| **Latin trap, Dominican dembow** | Latin trap set -9.6 (-12.1 to -8.1; 100): the loudest urbano reading; dembow not measured | 3.7 | as reggaetón (by analogy) | 808 mono; trap within 1 dB of reggaetón below 200 Hz | as reggaetón, 0.5-1.5 dB darker at 2-5 kHz | streaming; dembow: clubs [R S6] |
| **Música mexicana** (banda, norteño; tumbados unmeasured) | -9.6 (-12.7 to -7.8; 75): the loudest measured strand | 3.4 (2.8-3.8) | not documented; the brass pushed hard is in the playing, not the master [R S16] | **the leanest sub of all** (31.5-50 Hz 6-9 dB under `latinpop_ref`): tuba, tololoche and bass guitar, no 808 | dark at 6.3-10 kHz (3-3.5 dB under `latinpop_ref`), less steep above | streaming (tumbados the large majority of the category's streams) and live [R S14] |
| **Tropical** (salsa, cumbia, merengue) | -11.6 (-13.9 to -9.4; 475); 2017-21 -12.1 | 3.4 (2.9-4.1) | not documented | ≈ `latinpop_ref` | ≈ `latinpop_ref` to 8 kHz, 2-4 dB darker at 10-16 kHz | dance, radio, streaming |

**Reading the measurements** [R M2], with the caveats above:
- **Loudness is not what separates the strands** in released masters to 2021: everything except the bolero sits at -9.6 to -11.6 LUFS (the estimate is good to ±1-2 dB). The bolero is 1.5-3 dB quieter. Urbano masters were *not* measurably louder than bachata or banda in this data; the advice that Latin masters go louder when hip-hop elements are present [R S10] is not contradicted for the 2020s (no data) but is not visible before 2022. Streaming normalisation turns all of them down to the same level anyway, so a louder master gains nothing on playback [R S27].
- **Dynamics separate the slow strands from the rest:** bolero and balada move most between quiet and loud (4.3-4.4 dB), bachata least (3.0-3.4), urbano and tropical in between. Keep the bolero's and ballad's verse-to-chorus step in the master.
- **Low end separates three families:** urbano (an 808 or synth sub, +5.5 to +6.5 dB at 50-63 Hz re 1 kHz), the band strands (bachata, ballad, tropical: -1 to +2 at 50 Hz), and the acoustic-brass strands (bolero -1.5, banda and norteño -6 at 50 Hz).
- **The top separates bachata (bright) from bolero and acoustic (dark)**; urbano, ballad and tropical sit near the middle, banda and norteño a little dark (3 dB at 6.3-10 kHz).
- **Width and mono point:** no measurement; every strand keeps mono below 120 Hz [R S10]. Not a reason for a strand setting.

## Checks needed

| Check id | What it measures | Value here | Threshold source | Rules |
|---|---|---|---|---|
| `master.settings_from_genre` | shared; `strand` required | error | genres.json | R1 |
| `master.lufs` | shared | the strand's value ±0.5 LU; inside -14 to -8; error | measured medians [R M1, M2]; [R S10] | R1 |
| `master.plr` | shared | at least 9 dB (8 in `urbano`); warn | hand-tuned | R2 |
| `master.lra` | shared | at least 5 LU in `bolero`, `ballad`; no band elsewhere; warn | hand-tuned | R2 |
| `master.true_peak` | shared | -1 dBTP; error | engine default | shared R3 |
| `master.low_end_mono` | shared | 0.9 below 120 Hz; error | [R S10] | shared R7 |
| `master.width` | shared | -14 to -7 LU; warn | hand-tuned | shared R9 |
