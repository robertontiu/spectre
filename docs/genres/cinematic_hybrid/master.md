# Cinematic hybrid: Master (genre config)

Adds to [docs/steps/master.md](../../steps/master.md). The settings are in `engine/genres.json` under `cinematic` (`master`, `master_by_strand`).

## Settings by strand

| `strand` | Target | LUFS | Other | Evidence |
|---|---|---|---|---|
| `default` | `cinematic_2012` | -12 | `eq` 0.6, `translate` 0.3, mono below 120 Hz, `dynamics` normal | 454 tracks, median -12.3 [R] |
| `newest` | `cinematic_2019` | -12 | as default | 58 tracks, thin; 2022-26 extrapolated [R] |
| `choir` | `cinematic_choir` | -12 | as default | 273 tracks [R] |
| `score` | `cinematic_film` | -14.5 | `eq` 0.5, `translate` 0.2, mono below 80 Hz, `dynamics` keep | 108 tracks, -15.2; DR 7-12 [R] |
| `sounddesign` | `cinematic_2012` | -11.5 | as default | its own set is lossy and thin (-11.1) [R] |
| `pop` | `cinematic_2012` | -10.5 | as default | thin (-10.6) [R] |
| `anthem` | `cinematic_2012` | -12.5 | as default; check the climax | session 018 [R] |

All: true peak -1 dBTP. `eq`, `translate` and the mono points are hand-tuned. **The loudest-section figure is derived, not measured:** about -8 to -6.5 LUFS short-term for the trailer strands (from album DR 4-6 at a -1 dBTP ceiling, ±1.5 dB) [R: below]. No level here has been validated by the owner's ear beyond session 018 (not yet approved).

## Rules

- **master.cinematic_hybrid.R1** [tool] The master's strand is the brief's, and the target and loudness are that strand's row, within ±0.5 LU, unless an override is listed with a reason. *Checks:* `master.settings_from_genre`, `master.lufs`. *Source:* measured medians [R: below].
- **master.cinematic_hybrid.R2** [tool] In the trailer strands (`default`, `newest`, `choir`, `anthem`, `sounddesign`) the loudest section's short-term loudness lies between -9 and -6.5 LUFS. *Check:* `master.climax_short_term` (new: the maximum short-term loudness of the master). *Source:* the derived norm (-8 to -6.5, ±1.5 dB) [R: below, "The derived loudest section"]; session 018 judged -9.0 short and settled at -8.1 [R: LESSONS.md]; warn, because the figure is derived.
- **master.cinematic_hybrid.R3** [judge] Where the strand's integrated target and the climax range of R2 cannot both be met, the ledger states the conflict, says which was chosen and why (the brief makes the climax the measure, or the integrated level), and the integrated loudness stays inside the measured middle half of the trailer albums (-13.7 to -10.8 LUFS). *Source:* "A strand's integrated target and its climax level can conflict; say so and choose (018)" [R: LESSONS.md]; the middle half is measured [R: below].
- **master.cinematic_hybrid.R4** [tool] PLR is at least 8 dB in the trailer strands and at least 12 dB in `score`. *Check:* `master.plr`. *Source:* "never louder than DR ~5" (derived) and DR 7-12 for score albums [R: below]; DR is not PLR, so both values are hand-tuned; warn.
- **master.cinematic_hybrid.R5** [guide] Lower the loudness target rather than crush the climax. A long quiet first half lowers the integrated level by itself. *Source:* [R: below, the row for the anthem brief].
- **master.cinematic_hybrid.R6** [guide] An EQ band at its limit at 31.5 Hz is expected when nothing is written below D1 by choice: record it as accepted, with that reason. *Source:* LESSONS.md session 018 [R]; shared master.general.R12 asks for the entry.
- **master.cinematic_hybrid.R7** [guide] Trailer-house albums are limited hard as released (DR 4-6; the same album unlimited reads DR 10). That is a habit of the strand, not a goal to exceed. *Source:* Dynamic Range Database [R: below].

## Rule room

**Fixed 100% / free 0%.** The shared value ([docs/steps/README.md](../../steps/README.md) "Rule room"); this config gives no reason to fix more.

## Shared rules, configured

| Rule | Value here | Source |
|---|---|---|
| master.general.R1, R2 | the table above | genres.json [R] |
| master.general.R3 (`master.true_peak`) | -1 dBTP | [R: below, "True peak and playback"] |
| master.general.R5 (`master.plr`, `master.lra`) | PLR as R4; no LRA band (no data) | hand-tuned |
| master.general.R7 (`master.low_end_mono`) | 120 Hz; 80 Hz in `score` | hand-tuned |
| master.general.R9 (`master.width`) | -12 to -5 LU | hand-tuned ([mix.md](mix.md)) |
| master.general.R11 (`master.limiter_gr`) | 3 dB (`normal`); 7 dB (`keep`, in `score`) | shared |

## Carried from v1: mastering per subdivision

### Mastering per subdivision (PRODUCTION.md section 5, item 10)
**What was measured and what was not.** Whole-track loudness, tonal balance and Essentia's dynamic complexity per strand and era come from the catalogue (to 2021); **dynamic range per album to 2026** from the [Dynamic Range Database](https://dr.loudness-war.info/) (the TT DR meter: the peak against the RMS of the loudest 20% of a track, user-submitted rips, album value = mean of tracks; read 2026-11-26). No true-peak or short-term (loudest section) measurement of trailer music exists in open data; the loudest-section figure below is **derived** from DR and stated as such.

**DR by school and year** (album DR, from the database pages for each artist) [M]:
- Trailer houses: Two Steps From Hell DR **6-7** (*Nemesis* 2007, *Invincible* 2010, *SkyWorld* 2012), DR **4-5** (*Burn* 2012, *Battlecry* 2015, *Vanquish* 2016, *Unleashed* 2017, *Dragon* 2019, *Myth* 2022, *Maze of Dreams* 2023), against DR **10** for *Unleashed (Uncompressed Mix)*; Audiomachine DR **4-7** (*Epica* 2011 DR7, *Existence* 2013 DR6, *Decimus* 2015 DR4); Immediate Music *Trailerhead* (2008) DR5, *Triumph* (2012) DR7, *Nu Epiq* (2014) DR6; Bergersen *Illusions* (2011) DR5, *Sun* (2014) DR6, *Seven* (2019) DR7, *Humanity* I-V (2020-23) DR5-7, VI (2026) DR5; E.S. Posthumus DR6-7; Globus *Epicon* DR9.
- Hybrid film scores: Zimmer *The Dark Knight Rises* DR8, *Interstellar* DR10-12, *No Time to Die* DR10, *Dune: Part Two* DR10; Junkie XL *Fury Road* DR7, *Batman v Superman* DR9; Göransson *Tenet* DR7, *Oppenheimer* DR10; Djawadi DR7-12.
- Game: McCreary *God of War* (2018) DR9, *Ragnarök* (2022) DR9.
- Cinematic pop / rock: Imagine Dragons DR4-6 (album masters 2012-2024).
- Folk-epic (for the folk colours of this brief): Wardruna DR6-13 (editions differ), Danheim DR6.

| Subdivision | Whole track, est. LUFS | Loudest section | Dynamics | How the level is reached | Low end, width | Top | Playback | Label |
|---|---|---|---|---|---|---|---|---|
| **Epic choir 2001-2011** | -12.0 (-13.1 to -11.1) | derived: about -8 to -7 LUFS short-term (DR 5-7 at -1 dBTP) | DC 4.3, DR 5-7 | limited album masters | +3 to +3.5 dB at 63-100 Hz | `cinematic_choir` | albums, trailers | [M]; loudest section [derived] |
| **Hybrid trailer 2012-2018** | **-12.5** (-13.7 to -10.8) | derived: about **-7 to -6** short-term (DR 4-5) | DC 6.2, DR 4-6 | heavy limiting: the released *Unleashed* DR5, its uncompressed mix DR10 | +3.5 to +4 dB at 63-100 Hz; wide supporting layers (epicomposer) | `cinematic_2012` | trailers (cut by editors, mixed by the trailer's re-recording mixer to TASA's 85 dB Leq(m) in cinemas), albums, streaming | [M]; [S] [TASA via canadianaudiologist.ca](https://canadianaudiologist.ca/movies-too-loud-still/?output=pdf) |
| **2019-2026** | -11.8 (2019-21, thin); 2022-26 not measured | as above (DR 4-5 in 2019-2026) | DC 6.7; DR 4-5 | as above | not measured after 2021 | `cinematic_2019` (58 tracks), 2022-26 **extrapolated** | as above; game-trailer and advertising use growing (UPM 2024) | [M] thin; DR to 2026 [M] |
| **Sound-design trailer** | -11.1 (thin, lossy) | not measured | DC 7.5 | limiting; silences raise the DC | heavy sub (+7 to +8.5 at 31.5-63 Hz, lossy set) | brighter (lossy, unreliable) | editors' tools | [M] thin |
| **Hybrid film score (album)** | **-15.2** (-18.7 to -13.5) | not derivable (DR 7-12 spans quiet cues) | DC 6.0-6.4, DR 7-12 | mild limiting on the album bus (SOS on a score album, docs/CHAMBER_SCORE.md E) | heaviest low end of the family (+6.5 to +9 dB at 31.5-80 Hz) | `cinematic_film`: 5-6.5 dB darker above 8 kHz | streaming, albums; cinema via stems | [M]; [S] |
| **Cinematic pop / rock anthem** | -10.6 (thin) | pop-like (Imagine Dragons DR4-6) | DC 6.8 (thin) | pop limiting | | as `cinematic_2012` (thin) | streaming, radio | [M] thin |
| **Game score** | -21 (mixed with ambient cues) | | DC 5.9, DR 9 | the game's own mix; in-game -24 ±2 LKFS consoles (CHAMBER_SCORE.md E) | | | consoles, streaming | [M]; [S] |
| **Sports / broadcast** (contrast) | -12.3 (one album) | | DC 5.3 | broadcast: EBU R128 -23 LUFS programme loudness ([EBU R128](https://tech.ebu.ch/docs/r/r128-2014.pdf)) | | | broadcast | [M] thin; [S] |

**The derived loudest section.** DR is the peak minus the loudest 20% of the RMS (plus 3 dB, sine calibration). At a -1 dBTP ceiling, DR 5 puts the loud RMS at about -6 dBFS and the short-term loudness of the loud sections at roughly -8 to -6 LUFS (the RMS-to-LUFS offset depends on the spectrum, about 0-2 dB for full-range orchestral material) [derived, ±1.5 dB]. The released trailer-house album is therefore about as loud in its climax as a trance or dubstep master in its drop, and 4-5 dB less loud on average because its acts start quietly.

**True peak and playback** [S]: no published trailer-music true-peak practice was found; a trailer's level in cinemas is set by the re-recording mix to TASA's 85 dB Leq(m) (a 2-3 minute average, M-weighted; lowered from 87 in 1997), broadcast trailers by EBU R128 (-23 LUFS, which lists trailers among the items it covers), streaming by normalisation (Spotify -14 LUFS, -1 dBTP, -2 dBTP above -14: [Spotify](https://support.spotify.com/artists/article/loudness-normalization/)). Spectre releases a standalone stereo track on streaming: **-1 dBTP**. Stems for film or trailer delivery are -14 to -10 LUFS ([Sage Audio](https://www.sageaudio.com/articles/mastering-music-for-film-and-video)): not Spectre's case.

**Settings per kind of brief** (proposed for `engine/genres.json`, `master_by_strand`):
| Brief | Flags with `--genre cinematic` | Why |
|---|---|---|
| modern hybrid, no strand named (default) | `--target cinematic_2012 --lufs -12 --tp -1` (dynamics normal) | 454 tracks 2012-21, the measured median -12.3 [M]; read the climax: about -8 to -6.5 short-term; never louder than DR ~5 [derived] |
| newest sound (2019-2026) | `--target cinematic_2019 --lufs -12 --tp -1` | thin (58 tracks), 1.5-2.3 dB darker on top; 2022-26 extrapolated; the DR of 2019-26 albums unchanged (4-5) |
| epic choir (2000s) | `--target cinematic_choir --lufs -12 --tp -1` | 273 tracks, within 1.5 dB of `cinematic_2012` |
| hybrid film score (album), pulse score | `--target cinematic_film --lufs -14.5 --tp -1 --dynamics keep`, `eq` 0.5, `mono_below` 80 | 108 tracks, -15.2 median [M]; DR 7-12 [M]; the dynamic path as for chamber score [S] |
| sound-design trailer | `--target cinematic_2012 --lufs -11.5` | its own set is lossy and thin; -11.1 measured [M thin] |
| cinematic pop / rock anthem | `--target cinematic_2012 --lufs -10.5` | -10.6 (thin) [M]; pop DR4-6 [M] |
| sports / broadcast | not a strand to make | a contrast |
| **this brief (queue 13: struggle → triumph, folk relay)** | `--target cinematic_2012 --lufs -12.5 --tp -1`; check that the final act reaches about -8 to -7 LUFS short-term and the struggle stays quiet | a long quiet first half lowers the integrated level, so -12.5 integrated with a climax near -7.5 short-term is a DR 5-6 track, the trailer-house norm; lower `--lufs` rather than crush the climax [H on the measured values] |
`eq` 0.6 (the narrow spreads would allow 0.7; 0.6 leaves room for the folk sections' own colour) and `translate` 0.3 (between the score genres' 0.2 and pop's 0.4) [H]; `mono_below` 120 (sub hits and braams in the trailer strands; 80 for the score strand, as chamber score) [H].

## Checks needed

| Check id | What it measures | Value here | Threshold source | Rules |
|---|---|---|---|---|
| `master.settings_from_genre` | shared | error | genres.json | R1 |
| `master.lufs` | shared | the strand's value ±0.5 LU; error | measured medians [R] | R1 |
| `master.climax_short_term` (new) | maximum short-term loudness of the master | -9 to -6.5 LUFS in the trailer strands; warn | derived [R] | R2 |
| `master.plr` | shared | at least 8 dB (12 in `score`); warn | hand-tuned | R4 |
| `master.low_end_mono` | shared | 0.9 below 120 Hz (80 in `score`); error | hand-tuned | shared R7 |
| `master.width` | shared | -12 to -5 LU; warn | hand-tuned | shared R9 |
