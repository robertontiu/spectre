# Cinematic hybrid: Master (genre config)

Adds to [docs/steps/master.md](../../steps/master.md). The settings are in `engine/genres.json` under `cinematic` (`master`, `master_by_strand`). Source ids resolve in the genre's README.

## Settings by strand

| `strand` | Target | LUFS | Other | Evidence |
|---|---|---|---|---|
| `default` | `cinematic_2012` | -12 | `eq` 0.6, `translate` 0.3, mono below 120 Hz, `dynamics` normal | 454 tracks, median -12.3 [R M1] |
| `newest` | `cinematic_2019` | -12 | as default | 58 tracks, thin; 2022-26 extrapolated [R M1] |
| `choir` | `cinematic_choir` | -12 | as default | 273 tracks [R M1] |
| `score` | `cinematic_film` | -14.5 | `eq` 0.5, `translate` 0.2, mono below 80 Hz, `dynamics` keep | 108 tracks, -15.2; DR 7-12 [R M1, S19] |
| `sounddesign` | `cinematic_2012` | -11.5 | as default | its own set is lossy and thin (-11.1) [R M1] |
| `pop` | `cinematic_2012` | -10.5 | as default | thin (-10.6) [R M1] |
| `anthem` | `cinematic_2012` | -12.5 | as default; check the climax | [R M2] |

All: true peak -1 dBTP. `eq`, `translate` and the mono points are hand-tuned. **The loudest-section figure is derived, not measured:** about -8 to -6.5 LUFS short-term for the trailer strands (from album DR 4-6 at a -1 dBTP ceiling, ±1.5 dB) [I]. No level here has been validated by the owner's ear yet.

## Rules

- **master.cinematic_hybrid.R1** [tool] The master's strand is the brief's, and the target and loudness are that strand's row, within ±0.5 LU, unless an override is listed with a reason. *Checks:* `master.settings_from_genre`, `master.lufs`. *Source:* measured medians [R M1].
- **master.cinematic_hybrid.R2** [tool] In the trailer strands (`default`, `newest`, `choir`, `anthem`, `sounddesign`) the loudest section's short-term loudness lies between -9 and -6.5 LUFS. *Check:* `master.climax_short_term` (new: the maximum short-term loudness of the master). *Source:* the derived norm (-8 to -6.5, ±1.5 dB) [I] ("The derived loudest section" below); a past track judged -9.0 short and settled at -8.1 [R M2]; warn, because the figure is derived.
- **master.cinematic_hybrid.R3** [judge] Where the strand's integrated target and the climax range of R2 cannot both be met, the ledger states the conflict, says which was chosen and why (the brief makes the climax the measure, or the integrated level), and the integrated loudness stays inside the measured middle half of the trailer albums (-13.7 to -10.8 LUFS). *Source:* the conflict met on a past track [R M2]; the middle half is measured [R M1].
- **master.cinematic_hybrid.R4** [tool] PLR is at least 8 dB in the trailer strands and at least 12 dB in `score`. *Check:* `master.plr`. *Source:* never louder than DR about 5 [I] and DR 7-12 for score albums [R S19]; DR is not PLR, so both values are hand-tuned; warn.
- **master.cinematic_hybrid.R5** [guide] Lower the loudness target rather than crush the climax. A long quiet first half lowers the integrated level by itself. *Source:* hand-tuned on the measured values (the `anthem` row below).
- **master.cinematic_hybrid.R6** [guide] An EQ band at its limit at 31.5 Hz is expected when nothing is written below D1 by choice: record it as accepted, with that reason. *Source:* [R M2]; shared master.general.R12 asks for the entry.
- **master.cinematic_hybrid.R7** [guide] Trailer-house albums are limited hard as released (DR 4-6; the same album unlimited reads DR 10). That is a habit of the strand, not a goal to exceed. *Source:* [R S19].

## Rule room

**Fixed 100% / free 0%.** The shared value ([docs/steps/README.md](../../steps/README.md) "Rule room"); this config gives no reason to fix more.

## Shared rules, configured

| Rule | Value here | Source |
|---|---|---|
| master.general.R1, R2 | the table above | genres.json; [R M1] |
| master.general.R3 (`master.true_peak`) | -1 dBTP | [R S18] |
| master.general.R5 (`master.plr`, `master.lra`) | PLR as R4; no LRA band (no data) | hand-tuned |
| master.general.R7 (`master.low_end_mono`) | 120 Hz; 80 Hz in `score` | hand-tuned |
| master.general.R9 (`master.width`) | -12 to -5 LU | hand-tuned ([mix.md](mix.md)) |
| master.general.R11 (`master.limiter_gr`) | 3 dB (`normal`); 7 dB (`keep`, in `score`) | shared |

## Mastering per subdivision

**What is measured and what is not.** Whole-track loudness, tonal balance and dynamic complexity per strand and era come from the catalogue, to 2021 [R M1]; album dynamic range (the TT DR meter: the peak against the RMS of the loudest 20% of a track; album value the mean of its tracks) to 2026 from a public database of user readings [R S19]. No true-peak or short-term (loudest section) measurement of trailer music exists in open data; the loudest-section figure below is derived from DR [I].

**DR by school** [R S19]: trailer houses DR 6-7 to about 2012, DR 4-5 since (2012-2023 albums), against DR 10 for the same album released unlimited; other trailer houses DR 4-7; epic-choir albums DR 5-7; hybrid film scores DR 7-12; game scores DR 9; cinematic pop and rock albums DR 4-6; folk-epic albums DR 6-13.

| Subdivision | Whole track, est. LUFS | Loudest section | Dynamics | How the level is reached | Low end | Top | Playback |
|---|---|---|---|---|---|---|---|
| **Epic choir 2001-2011** | -12.0 (-13.1 to -11.1) | derived: about -8 to -7 LUFS short-term (DR 5-7 at -1 dBTP) | DC 4.3, DR 5-7 | limited album masters | +3 to +3.5 dB at 63-100 Hz | `cinematic_choir` | albums, trailers |
| **Hybrid trailer 2012-2018** | **-12.5** (-13.7 to -10.8) | derived: about **-7 to -6** short-term (DR 4-5) | DC 6.2, DR 4-6 | heavy limiting: a released album DR 5, its unlimited mix DR 10 | +3.5 to +4 dB at 63-100 Hz; wide supporting layers [R S5] | `cinematic_2012` | trailers (mixed by the trailer's re-recording mixer to 85 dB Leq(m) in cinemas [R S18]), albums, streaming |
| **2019-2026** | -11.8 (2019-21, thin); 2022-26 not measured | as above (DR 4-5) | DC 6.7; DR 4-5 | as above | not measured after 2021 | `cinematic_2019` (58 tracks); 2022-26 **extrapolated** | as above; game-trailer and advertising use growing [R S13] |
| **Sound-design trailer** | -11.1 (thin, lossy) | not measured | DC 7.5 | limiting; silences raise the DC | heavy sub (+7 to +8.5 at 31.5-63 Hz, lossy set) | brighter (lossy, unreliable) | editors' tools |
| **Hybrid film score (album)** | **-15.2** (-18.7 to -13.5) | not derivable (DR 7-12 spans quiet cues) | DC 6.0-6.4, DR 7-12 | mild limiting on the album bus | the heaviest low end of the family (+6.5 to +9 dB at 31.5-80 Hz) | `cinematic_film`: 5-6.5 dB darker above 8 kHz | streaming, albums; cinema via stems |
| **Cinematic pop / rock anthem** | -10.6 (thin) | pop-like (DR 4-6) | DC 6.8 (thin) | pop limiting | | as `cinematic_2012` (thin) | streaming, radio |
| **Game score** | -21 (mixed with ambient cues) | | DC 5.9, DR 9 | the game's own mix; in-game about -24 LKFS on consoles | | | consoles, streaming |
| **Sports / broadcast** (contrast) | -12.3 (one album) | | DC 5.3 | broadcast: -23 LUFS programme loudness [R S18] | | | broadcast |

Sources for the table: [R M1] for loudness, DC and tonal balance; [R S19] for DR; the loudest section is derived [I].

**The derived loudest section** [I]. DR is the peak minus the loudest 20% of the RMS (plus 3 dB, sine calibration). At a -1 dBTP ceiling, DR 5 puts the loud RMS at about -6 dBFS and the short-term loudness of the loud sections at roughly -8 to -6 LUFS (the RMS-to-LUFS offset depends on the spectrum, about 0-2 dB for full-range orchestral material), ±1.5 dB. A released trailer-house album is therefore about as loud in its climax as a trance or dubstep master in its drop, and 4-5 dB less loud on average because its acts start quietly.

**True peak and playback** [R S18]: no published trailer-music true-peak practice exists; a trailer's level in cinemas is set by the re-recording mix to 85 dB Leq(m) (a 2-3 minute average, M-weighted), broadcast trailers by -23 LUFS programme loudness, streaming by normalisation (-14 LUFS, -1 dBTP, -2 dBTP above -14). Spectre releases a standalone stereo track on streaming: **-1 dBTP**. Stems for film or trailer delivery are -14 to -10 LUFS: not Spectre's case.

**Settings per kind of brief:**

| Brief | Settings | Why |
|---|---|---|
| modern hybrid, no strand named (`default`) | `cinematic_2012`, -12 LUFS, -1 dBTP, dynamics normal | 454 tracks 2012-21, median -12.3 [R M1]; read the climax: about -8 to -6.5 short-term; never louder than DR about 5 [I] |
| newest sound (`newest`) | `cinematic_2019`, -12 | thin (58 tracks), 1.5-2.3 dB darker on top; 2022-26 extrapolated; the DR of 2019-26 albums unchanged (4-5) [R M1, S19] |
| epic choir (`choir`) | `cinematic_choir`, -12 | 273 tracks, within 1.5 dB of `cinematic_2012` [R M1] |
| hybrid film score, pulse score (`score`) | `cinematic_film`, -14.5, dynamics keep, `eq` 0.5, mono below 80 Hz | 108 tracks, median -15.2 [R M1]; DR 7-12 [R S19]; the dynamic path of a score master |
| sound-design trailer (`sounddesign`) | `cinematic_2012`, -11.5 | its own set is lossy and thin; -11.1 measured [R M1] |
| cinematic pop / rock anthem (`pop`) | `cinematic_2012`, -10.5 | -10.6 (thin) [R M1]; pop DR 4-6 [R S19] |
| a long quiet first act before a full climax (`anthem`) | `cinematic_2012`, -12.5; check that the final act reaches about -8 to -7 LUFS short-term and the first act stays quiet | a long quiet first half lowers the integrated level, so -12.5 integrated with a climax near -7.5 short-term is a DR 5-6 track, the trailer-house norm; lower the LUFS rather than crush the climax (hand-tuned on the measured values) |
| sports / broadcast | not a strand to make | a contrast |

`eq` 0.6 (the narrow spreads would allow 0.7; 0.6 leaves room for a folk section's own colour) and `translate` 0.3 (between the score genres' 0.2 and pop's 0.4), hand-tuned; mono below 120 Hz (sub hits and braams in the trailer strands; 80 for `score`), hand-tuned.

## Checks needed

| Check id | What it measures | Value here | Threshold source | Rules |
|---|---|---|---|---|
| `master.settings_from_genre` | shared | error | genres.json | R1 |
| `master.lufs` | shared | the strand's value ±0.5 LU; error | [R M1] | R1 |
| `master.climax_short_term` (new) | maximum short-term loudness of the master | -9 to -6.5 LUFS in the trailer strands; warn | derived [I] | R2 |
| `master.plr` | shared | at least 8 dB (12 in `score`); warn | hand-tuned | R4 |
| `master.low_end_mono` | shared | 0.9 below 120 Hz (80 in `score`); error | hand-tuned | shared R7 |
| `master.width` | shared | -12 to -5 LU; warn | hand-tuned | shared R9 |
