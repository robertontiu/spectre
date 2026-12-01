# Latin pop: Master (genre config)

Adds to [docs/steps/master.md](../../steps/master.md). The settings are in `engine/genres.json` under `latinpop` (`master` and `master_by_strand`).

## Settings by strand

| `strand` | Target | LUFS | `eq` / `translate` | Evidence |
|---|---|---|---|---|
| `bolero` | `latinpop_dark` | -12.5 | 0.6 / 0.3 | bolero albums -12.7 [R] |
| `acoustic` (and a bare, amargue bachata) | `latinpop_dark` | -11.5 | 0.6 / 0.3 | acoustic -11.0, the dark set -11.9 [R] |
| `ballad` (and bolero-pop) | `latinpop_ref` | -10.5 | 0.6 / 0.3 | ballad albums -10.2 [R] |
| `bachata` (modern, urban) | `latinpop_bright` | -10 | 0.6 / 0.3 | since 2010 -9.7 [R] |
| `urbano` | `latinpop_urbano` | -10.5 | 0.7 / 0.5 | tag 2015-21 -10.3; romantic dembow albums -10.6 [R] |
| `mexicano` | `latinpop_mexicano` | -10 | 0.5 / 0.3 | 75 tracks, thin [R] |
| `tropical` | `latinpop_ref` | -11.5 | 0.6 / 0.3 | -11.6 [R] |
| none (v1 default) | `latinpop_ref` | -11 | 0.6 / 0.3 | [R] |

All: true peak -1 dBTP, mono below 120 Hz, `dynamics` normal. `eq` and `translate` are hand-tuned. Every curve is extrapolated after 2021.

**Not measured for any strand:** true peak, the loudness of the loudest section, PLR, short-term LRA, stereo width, low-end correlation [R: D below]. The thresholds for those in "Checks needed" are hand-tuned starting values.

## Rules

- **master.latin_pop.R1** [tool] The master's strand is the brief's, and the target and loudness are that strand's row above, within ±0.5 LU, unless an override is listed with a reason. Integrated loudness stays inside -14 to -8 LUFS in every case. *Checks:* `master.settings_from_genre`, `master.lufs`. *Source:* measured strand medians [R: D below]; "A good range is -14 LUFS to -8 LUFS" (Sage Audio, advice) [R: reference.md "Configuration"].
- **master.latin_pop.R2** [tool] PLR is at least 9 dB (8 in `urbano`), and loudness range is at least 5 LU in `bolero` and `ballad`. *Checks:* `master.plr`, `master.lra`. *Source:* the v1 test master read PLR 10.0 at -11 LUFS [R: "The mastering decision" below]; bolero and balada are the most dynamic strands by dynamic complexity [R: D]; all four values are hand-tuned (no PLR or LRA data exist); warn.
- **master.latin_pop.R3** [judge] A track with a dembow or 808 low end is mastered as `urbano`: if the groove layer runs a kick-and-dembow cell or an 808 bass through most of the track, the strand is `urbano`, or the ledger gives the measurement that justifies another target. *Source:* the romantic dembow albums have 3.5-7 dB more at 31.5-63 Hz than `latinpop_ref`: the contradiction v1 flagged in its own first mastering decision [R: D below].
- **master.latin_pop.R4** [guide] Loudness is not what separates the strands, and normalisation turns them all down to the same level: do not chase level. A louder or quieter setting than the strand's row (a dembow-driven track 1-2 dB louder, a bare bolero 1-2 dB quieter) needs a reason in the ledger. *Source:* [R: "The mastering decision" and "Reading it" below]; shared master.general.R14.
- **master.latin_pop.R5** [guide] Where a track sits between strands, measure against each candidate target and keep the closest: for session 014 `latinpop_dark` was 5-7 dB closer on top than `latinpop_ref` or `latinpop_bright`. *Source:* LESSONS.md remix pass [R].
- **master.latin_pop.R6** [guide] A track that is dark for bachata may be right for a bolero: read the top end against the strand's own range before calling it a fault. A darker target also makes the same breath or noise measure worse. *Source:* [R: "Era assessment" below; LESSONS.md remix pass, 014].
- **master.latin_pop.R7** [guide] Expect the EQ near its limit at 100-200 Hz with a nylon-guitar-and-bass band against a borrowed curve; give the bass body at 100-150 Hz and the guitars at 180-250 Hz in the mix, and accept some of the hole. *Source:* [R: "The mastering decision" below]. With `latinpop_ref` the "hole" is smaller: it was the `rock` curve's hump.

## Rule room

**Fixed 100% / free 0%.** The shared value ([docs/steps/README.md](../../steps/README.md) "Rule room"); this config gives no reason to fix more.

## Shared rules, configured

| Rule | Value here | Source |
|---|---|---|
| master.general.R1, R2 | the table above | genres.json [R] |
| master.general.R3 (`master.true_peak`) | -1 dBTP | MANUAL.md [R] |
| master.general.R5 (`master.plr`, `master.lra`) | R2 | hand-tuned |
| master.general.R7 (`master.low_end_mono`) | 120 Hz | Sage Audio [R] |
| master.general.R9 (`master.width`) | -14 to -7 LU | hand-tuned ([mix.md](mix.md)) |

## Carried from v1: the mastering decision

#### The mastering decision: `latinpop`, the `rock` curve reused, -11 LUFS
- **Loudness -11 LUFS.** The intimate strands sit at the quiet end of the measured range: boleros about -13, acoustic pop -11, ballads -10.2, modern bachata -9.7, reggaeton-pop -10.6; Sage Audio advises about -12 for a dynamic Latin master. -11 is a choice inside that range (between the bolero and the modern bachata medians), not a measured median of one strand. A dembow-driven reggaeton-pop track could go 1-2 dB louder (`--lufs -10`), a bare bolero 1-2 dB quieter (`--lufs -12.5`): only with a reason, noted in the journal.
- **Curve: `rock`, reused**: it is the mean of Pestana et al.'s *pop* and *rock* average spectra, the closest measured curve to a Latin pop record (no Latin curve exists). It asks for 100-400 Hz body (bass guitar, guitar bodies, piano) and a natural top-end decay that suits nylon guitars and voice. `eq` 0.6 (hand-tuned): lighter than the band genres because the curve is borrowed; `translate` 0.3: most strands have a bass guitar or bass line.
- **Test** (`examples/latinpop-test.json`: 8 bars of bachata derecho and majao on the existing instruments (requinto on `acguitar` an octave up with a chorus, segunda, bass, bongó on two high `tom`s, güira on `shaker`) and a Spanish `hanami-es-soft` line; 128 bpm): `master --genre latinpop` reaches -11.0 LUFS, -1.07 dBTP, PLR 10.0, no warnings, top end within 3.5 dB of the curve (5 kHz -3.5). The EQ sits at its limits at 100-200 Hz (-13 dB at 125 Hz after EQ) and 31-40 Hz: a nylon-guitar-and-bass band has a hole where the curve wants body, the same as `examples/poprock-test.json` against this curve. The first test, with the bass down to E1/F1, also put 40 Hz 7.8 dB over the curve: keep bass lines on A1 and above. Give the bass body at 100-150 Hz and the guitars at 180-250 Hz in the mix, and accept some of the hole: a bare bolero or bachata is lighter at 125 Hz than a pop-rock record. **Status: reused measured curve, hand-tuned EQ strength and loudness choice; replace with a curve measured on Latin references when one exists.** *(2026-11-25: superseded in part. The default is now `latinpop_ref`; a dembow-driven track measures 3.5-7 dB heavier at 31.5-63 Hz than it, so it belongs with the urbano target, and each strand has its own loudness: "Granularity", section D.)*

## Carried from v1: era assessment of the master target

#### Era assessment of the master target (2026-11-25)
**What the current target is.** `latinpop` reuses the `rock` curve (Pestana et al. 2013, pop and rock number-one singles 1950-2010) at `eq` 0.6 and -11 LUFS; docs/MANUAL.md already warns that a nylon-guitar-and-bass band "shows a hole at 100-160 Hz against it".

**Measured** [M] (method, validation and limits in docs/genres/trance/README.md (S9); AcousticBrainz Bark-band data, medians, dB relative to each track's level at 510 Hz-2 kHz). Two yardsticks: the MusicBrainz tags `latin pop`, `bachata`, `bolero`, `latin` (1,932 tracks 1995-2021; from 2015 heavy with urbano), and the **albums of "Catalogue measurements" above** (299 tracks with data, 24 albums).
| Band (Hz, as analysed) | tags 1995-99 | tags 2010-14 | tags 2015-21 | the 24 albums | boleros (Luis Miguel, *Romance* trilogy) | acoustic (Lafourcade, *Musas*, *Hasta la raíz*) | bachata (Aventura, Romeo Santos, Prince Royce) | `rock` curve | 014 Lo que no supe decir |
|---|---|---|---|---|---|---|---|---|---|
| 32-97 (bass) | +8.7 | +9.9 | +12.2 | +9.5 | +6 to +9 | +11 | +6 to +13 | +6.2 | +7.7 |
| 97-140 | +6.2 | +5.7 | +6.1 | +5.6 | +2.5 to +5 | +7 to +8 | +3 to +8 | +9.1 | +8.8 |
| 140-183 | +3.9 | +2.9 | +3.4 | +3.4 | +2 to +4 | +4 to +5 | +2 to +7 | +8.2 | +7.7 |
| 183-291 | +6.7 | +6.3 | +6.4 | +6.7 | +5 to +7 | +8 to +11.5 | +5 to +9 | +9.2 | +10.0 |
| 5300-6400 | -6.8 | -6.8 | -6.6 | -6.2 | -5 to -10 | -13 to -15 | -4 to -7 | -7.3 | -12.0 |
| 7700-9500 | -7.4 | -6.9 | -6.4 | -5.8 | -7 to -10 | -13 to -14 | -3 to -6 | -9.8 | -11.4 |
| 9500-12000 | -8.9 | -7.9 | -7.5 | -6.9 | -9 to -12 | -13 | +1 to -7 | -12.3 | -13.1 |
| 12000-15500 | -12.0 | -11.5 | -10.3 | -11.3 | -12 to -15 | -21 | -4 to -11 | -16.6 | -21.7 |

- **What changed** [M]: the bass band rose 3.5 dB, almost all of it after 2014 (the urbano years); the top rose about 1.5 dB. Estimated loudness of the 24 albums: median -11.1 LUFS (middle half -14.9 to -9.5), in line with this brief's -11.
- **The curve against Latin records:** `rock` asks for 3.3 dB less in the bass band, 2.5-5 dB more at 97-291 Hz and 2.5-5.5 dB less from 6.4 kHz up than the 24 albums have. The "hole at 100-160 Hz" the manual warns about is the curve's hump, not a hole in the band.
- **014 Lo que no supe decir** carries the curve's low mids (3-4 dB over the albums from 97 to 510 Hz). Its top, 5.5-6 dB under the all-album median and 10 dB under at 12-15.5 kHz, is **inside the range of the two strands it belongs to**: the bolero trilogy and the acoustic albums are just as dark. It is dark for bachata, not for a bolero with nylon guitars.
- **A current target.** *Interim* [M, fitted to the 24 albums as in docs/genres/trance/README.md (S9); adopted 2026-11-25 as `latinpop_ref`, below]: 31.5 Hz -11, 40 -7, 50 -2, 63 +2.5, 80 +4, 100 +4, 125 +2, 160 +2, 200 +1.5, 250 +3, 315 +2.5, 400 +2, 500 +2.5, 630 +3, 800 +2, 1k 0, 1.25k -1, 1.6k -1.5, 2k -3, 2.5k -3.5, 3.15k -5, 4k -6.5, 5k -7, 6.3k -6.5, 8k -6, 10k -7.5, 12.5k -10.5, 16k -17.5 (dB re 1 kHz). The strands differ by up to 10 dB on top, so one `latinpop` curve is too coarse: at least a bright one (bachata, pop) and a dark one (bolero, acoustic) are needed. *Definitive:* 20-30 current masters per strand measured locally (PRODUCTION.md "Era-appropriate targets").
- **Adopted (2026-11-25): `latinpop_ref`**, the default target of `--genre latinpop` (the 24 albums with data, 301 tracks): against the borrowed `rock` curve +6 to +8 dB at 31.5-63 Hz, -2.5 to -4.5 dB at 125-250 Hz, +2 to +6 dB from 6.3 kHz up. The two strand curves the paragraph above asks for exist as named targets: `--target latinpop_dark` (Luis Miguel's *Romance* trilogy, Lafourcade's *Musas* and *Hasta la raíz*; 66 tracks; 4.5-6 dB darker at 6.3-12.5 kHz) for a bolero or acoustic track such as 014, and `--target latinpop_bright` (Aventura, Romeo Santos, Prince Royce; 81 tracks; 1-3 dB brighter) for bachata. It is the same measurement refit by `tools/refcurve.py` (which reproduces the medians above within 0.4 dB; curve, n, spread and validation in docs/MASTERING.md "Era targets", provenance in engine/genres.json); the released tracks keep their masters until the owner approves a remaster (`master --published` reproduces their settings).

## Carried from v1: mastering per subdivision

#### D. Mastering per subdivision
**What could be measured, and what could not.** The open catalogue gives, per track, a whole-track loudness estimate (ReplayGain, LUFS ≈ -23.7 - RG, ±1-2 dB), a mono Bark-band spectrum and Essentia's dynamic complexity; it gives **no** true peak, no loudness of the loudest section, no PLR or short-term LRA, no stereo width or low-end correlation (AcousticBrainz analysed a mono downmix), and nothing after 2021-2022. No published per-strand measurement of those was found (searched for reggaetón, Latin trap and corrido mastering figures and for measured hits such as "Despacito": only advice and sales pages). So the rows below are measured where marked [M], sourced where marked [S], and the rest are Spectre's settings [H]. Local reference masters (`tools/refcurve.py measure`, PRODUCTION.md section 3) are the only way to fill the empty cells.

| Strand | Integrated (est. LUFS, median and middle half) [M] | Dynamics: dynamic complexity, dB [M] | Loudest section, true peak, PLR, width | How the loudness is reached | Low end and width | Top end [M] | Playback the masters are made for |
|---|---|---|---|---|---|---|---|
| **Bolero** | -12.7 (-15.0 to -11.5; 49) | **4.3** (3.7-5.0): the most dynamic | not measured | light: the voice first, compressed "a little bit", ridden by hand (Gatica, SOS) [S]; "When possible, it's best to not use additional compression" (Sage) | acoustic bass or guitar bass; a centred image (Sage) [S] | the darkest: `latinpop_dark` (16 kHz -22.5) | streaming and radio; "-16 to -12 LUFS" for traditional styles (Sage) [S] |
| **Balada, Latin pop ballad** | -10.2 (-12.5 to -9.4; 72) | **4.4** (3.9-5.7) | not measured | as bolero, with a pop limiter [H] | as bolero; a bass guitar | ≈ `latinpop_ref` (the ballad albums within 1.5 dB of it up to 10 kHz, 1.5-3.5 dB brighter above) | radio, streaming |
| **Acoustic pop** | -11.0 (-13.5 to -10.1; 29) | 3.7 (3.1-4.3) | not measured | light [H] | small; centred | dark (`latinpop_dark` holds Lafourcade's two acoustic albums) | streaming |
| **Bachata** | albums -10.9, since 2010 **-9.7**; tag -10.5 (-12.0 to -9.5; 90), 2013-21 -9.8 | **3.0-3.4**: among the most even of all (trance 3.2) | not measured | a steady band at one level: the güira and guitars never stop, so there is little to ride [H, from the 8th-note texture] | electric bass, mono; guitars and bongó panned moderately (Sage) | bright: `latinpop_bright`; the tag even brighter at 12.5-16 kHz (-6.5, -9.5) | dancing and streaming [S: The Source 2025, on bachata as social dance] |
| **Reggaetón, romantic dembow** | tag 2004-09 -10.0, 2015-17 -10.2, 2018-20 -10.3, 2021 -10.8; romantic dembow albums -10.6 | 3.6-3.9 | not measured | limiting toward "as loud as other projects that are out" (Leonard, AJC 2026) [S]; the 808 and kick clipped on their bus as in hip hop (docs/HIPHOP.md) [S, by analogy]; a sidechained low end (Mixgraph; Despacito) [S] | **mono low end** carrying the heaviest sub of the genre (`latinpop_urbano`: +5.5 to +6 at 50-63 Hz re 1 kHz); width above it from pads, doubles and throws [S: Gudwin's widened copy 20 dB down] | as `latinpop_ref`, with 1-1.5 dB more at 2-5 kHz (the vocal band) | streaming first; also club and perreo parties (El Perreo, Miami New Times) [S] |
| **Latin trap, Dominican dembow** | Latin trap set -9.6 (-12.1 to -8.1; 100): the loudest urbano reading; dembow not measured | 3.7 | not measured | as reggaetón [S, by analogy] | 808 mono; trap within 1 dB of reggaetón below 200 Hz | as reggaetón, 0.5-1.5 dB darker at 2-5 kHz | streaming; dembow: clubs ("club-friendly": Wikipedia, Dominican dembow) |
| **Música mexicana** (banda, norteño; tumbados unmeasured) | -9.6 (-12.7 to -7.8; 75): the loudest measured strand | 3.4 (2.8-3.8) | not measured | not documented; brass "pushed hard, sounding almost overblown" (Soundtrap) is in the playing, not the master | **the leanest sub of all** (31.5-50 Hz 6-9 dB under `latinpop_ref`): tuba, tololoche and bass guitar, no 808 | dark at 6.3-10 kHz (3-3.5 dB under `latinpop_ref`), less steep above | streaming (tumbados "over 77% of Música Mexicana streams on Spotify": Wikipedia) and live |
| **Tropical** (salsa, cumbia, merengue) | -11.6 (-13.9 to -9.4; 475); 2017-21 -12.1 | 3.4 (2.9-4.1) | not measured | not documented | ≈ `latinpop_ref` | ≈ `latinpop_ref` to 8 kHz, 2-4 dB darker at 10-16 kHz | dance, radio, streaming |

**Reading it** [M, with the caveats above]:
- **Loudness is not what separates the strands** in released masters to 2021: everything except the bolero sits at -9.6 to -11.6 LUFS (and the estimate is good to ±1-2 dB). The bolero is 1.5-3 dB quieter. Urbano masters were *not* measurably louder than bachata or banda in this data; Sage's advice that Latin masters go louder "when hip-hop elements are present" is not contradicted for the 2020s (no data) but is not visible before 2022. Streaming normalisation (Spotify -14 LUFS, Apple Music about -16) turns all of them down to the same level anyway, so a louder master gains nothing on playback (Spotify for Artists, "Loudness normalization"; Apple's figure as reported by mastering guides).
- **Dynamics separate the sung-slow strands from the rest:** bolero and balada move most between quiet and loud (4.3-4.4 dB), bachata least (3.0-3.4, as even as trance), urbano and tropical in between. Keep the bolero's and ballad's verse-to-chorus step in the master (the existing `latinpop` setting already limits lightly at -11).
- **Low end separates three families:** urbano (an 808 or synth sub, +5.5 to +6.5 dB at 50-63 Hz re 1 kHz), the band strands (bachata, ballad, tropical: -1 to +2 at 50 Hz), and the acoustic-brass strands (bolero -1.5, banda and norteño -6 at 50 Hz).
- **The top separates bachata (bright) from bolero and acoustic (dark)**; urbano, ballad and tropical sit near the middle, banda and norteño a little dark (3 dB at 6.3-10 kHz).
- **Width and mono point:** no measurement; every strand keeps the genre's mono below 120 Hz (Sage; the engine default) [S]. Not a reason for a strand setting.

**Targets and settings per kind of brief.** A separate target only where the medians differ by more than the data's interquartile spread (about 3.5-4 dB per band in the bass, 2 in the middle): urbano and música mexicana qualify; tropical and the ballad do not (they fit `latinpop_ref`).
| Brief names | `--target` | `--lufs` | `--eq` / `--translate` | Evidence | Status |
|---|---|---|---|---|---|
| bolero | `latinpop_dark` | **-12.5** | 0.6 / 0.3 | bolero albums -12.7 [M] | target exists; loudness proposed |
| acoustic pop, a bare (amargue) bachata | `latinpop_dark` | -11.5 | 0.6 / 0.3 | acoustic -11.0, the dark set -11.9 [M] | exists; proposed |
| balada, Latin pop ballad, bolero-pop | `latinpop_ref` | -10.5 | 0.6 / 0.3 | ballad albums -10.2, curve ≈ ref [M] | exists; proposed |
| modern or urban bachata | `latinpop_bright` | **-10** | 0.6 / 0.3 | since 2010 -9.7, tag 2013-21 -9.8 [M] | exists; proposed |
| reggaetón, **romantic dembow / reggaetón-pop**, Latin trap, Dominican dembow (extrapolated) | **`latinpop_urbano`** (new) | -10.5 | 0.7 / **0.5** | tag 2015-21 -10.3, romantic dembow albums -10.6, trap -9.6 [M]; translate as hip hop for an 808 on phones | **proposed** (until adopted: `hiphop_2015`, which has about 3 dB more at 40-63 Hz) |
| banda, norteño, sierreño, **corridos tumbados** (extrapolated) | **`latinpop_mexicano`** (new) | -10 | 0.5 / 0.3 | banda and norteño -9.6, 75 tracks, 8% lossless [M]; tumbados unmeasured; `eq` lower because the data is thin [H] | **proposed, thin** |
| salsa, cumbia, merengue | `latinpop_ref` | -11.5 | 0.6 / 0.3 | tropical -11.6 [M] | exists; proposed |
| nothing named | `latinpop_ref` (the default) | -11 | 0.6 / 0.3 | unchanged | |
| the newest sound (2024-2026) | the strand's target above, marked **extrapolated** (no data after 2021) | the strand's | | | |

**A contradiction with this doc, flagged:** "The mastering decision" above gives the soft reggaetón-pop strand the default `latinpop` curve and at most "1-2 dB louder". The romantic dembow albums measured here (Camilo, Sebastián Yatra, Luis Fonsi, Karol G, Reik; 60 tracks, 2019-2020) have **3.5-7 dB more at 31.5-63 Hz than `latinpop_ref`** and match the reggaetón tag within 1 dB from 50 Hz up: a romantic dembow track should master toward `latinpop_urbano` (or `hiphop_2015` until it exists), not the default. Their loudness (-10.6) agrees with the existing advice.

## Checks needed

| Check id | What it measures | Value here | Threshold source | Rules |
|---|---|---|---|---|
| `master.settings_from_genre` | shared; `strand` required | error | genres.json | R1 |
| `master.lufs` | shared | the strand's value ±0.5 LU; inside -14 to -8; error | measured medians [R] | R1 |
| `master.plr` | shared | at least 9 dB (8 in `urbano`); warn | hand-tuned | R2 |
| `master.lra` | shared | at least 5 LU in `bolero`, `ballad`; no band elsewhere; warn | hand-tuned | R2 |
| `master.true_peak` | shared | -1 dBTP; error | [R] | shared R3 |
| `master.low_end_mono` | shared | 0.9 below 120 Hz; error | [R] | shared R7 |
| `master.width` | shared | -14 to -7 LU; warn | hand-tuned | shared R9 |
