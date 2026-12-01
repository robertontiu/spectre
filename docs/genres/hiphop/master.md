# Hip hop: Master (genre config)

Adds to [docs/steps/master.md](../../steps/master.md). Settings come from `engine/genres.json`: `hiphop` (with `master_by_strand`), `boombap`, `hiphop_golden`, `trap`. Source ids resolve in the genre's README. The measured tables are under "Measured" below.

## Settings by strand

| Brief | Configuration | Target | LUFS | dBTP | Mono below | Source |
|---|---|---|---|---|---|---|
| streaming trap, drill, rage, plugg, jerk; no strand named | `--genre hiphop` | `hiphop_2015` (347 tracks tagged hip hop, 2015-21) | -10.5 | -1 | 120 Hz | catalogue -10.4 to -10.6 agrees with -10.5 [R M1, M2]; charts are louder (-8.3) [R S9] |
| a pure trap, drill or rage brief (optional) | `--genre hiphop --strand trap` | `trap_2015` (463 tracks; within 1-1.5 dB of `hiphop_2015`) | -10.5 | -1 | 120 | [R M2] |
| boom-bap today, drumless | `--genre boombap` | `boombap_2010` (193 tracks, 2010-21) | -10.5 | -1 | 120 | 5 dB less under 32 Hz than trap, 2-3.5 dB darker above 6.4 kHz; -10.3 measured [R M2] |
| golden age, 1990s East or West Coast, G-funk | `--genre hiphop_golden` | `boombap_golden` (257 tracks, 1988-99) | -14 | -1 | 150 | measured median -14.5 [R M2]; -14 and 150 Hz hand-tuned inside measured and sourced values [R S35] |
| lo-fi | `--genre boombap --lufs -13` | `boombap_2010` | -12 to -14 | -1 | 120 | craft, unsourced |
| Spectre's released 001-006, 011 | `--published` | `hiphop` [R S10] or `beat` (`trap`) | -10.5 | -1 | 120 | [R M6] |

`eq` 0.7, `translate` 0.5 (hand-tuned); dynamics path `normal`. **Not measured:** drill; everything tonal after 2021; the loudest-section loudness and true peaks of any subdivision (only the all-genre 2024 chart set: short-term maximum about -6 LUFS, 2-4 LU over integrated; 80% above 0 dBTP) [R S9]. **Open item carried from v1:** a louder `hiphop` master (about -9 LUFS) is still to be tested on one track before the entry changes.

## Measured

**The waves** [R M2] (catalogue tracks; dB relative to each track's 510 Hz-2 kHz level, medians; "under 32" reads about 1-4 dB high):

| Band (Hz, as analysed) | boom-bap 1988-99 | trap 2009-14 | trap 2015-21 | boom-bap 2010-21 | `hip hop` 2015-21 |
|---|---|---|---|---|---|
| tracks | 257 | 296 | 463 | 193 | 353 |
| under 32 | +5.3 | +5.8 | **+7.1** | **+2.1** | +6.2 |
| 32-97 (kick and 808) | +16.2 | +15.2 | +15.6 | +14.6 | +15.8 |
| 97-140 | **+10.8** | +6.2 | +6.8 | +9.1 | +7.8 |
| 140-183 | **+6.6** | +3.2 | +3.3 | +5.9 | +4.4 |
| 183-291 | +7.6 | +4.6 | +4.7 | +7.2 | +5.8 |
| 6385-7698 | **-7.2** | -4.2 | -3.9 | -6.1 | -5.1 |
| 7698-9485 | **-8.6** | -4.4 | -4.3 | -6.5 | -5.3 |
| 9485-11983 | **-11.6** | -4.8 | -5.7 | -8.9 | -6.5 |
| 11983-15493 | -13.7 | -7.6 | -9.2 | -12.7 | -10.6 |
| est. LUFS, median (middle half) | **-14.5 (-17.8 to -12.0)** | -10.3 (-11.9 to -8.9) | -10.4 (-12.3 to -9.3) | -10.3 (-11.7 to -9.5) | -10.6 (-12.2 to -9.3) |

Reading it: **trap is one sound from 2009 to 2021** (every band within about 1.5 dB; only the sub rises) and sits within 1-1.5 dB of the `hip hop` set, so `hiphop_2015` stays the default. **Golden-age boom-bap is a different record**: 3-4.5 dB more at 97-183 Hz (the sampled kick's knock and the record's bass), 3-6 dB darker from 6.4 kHz up (uncertain by 1.5-3 dB: most files are lossy) and about 4 dB quieter; the SP-1200 has nothing above about 13 kHz [R S18]. **The revival** is as loud as trap with the boom-bap balance: 5 dB less under 32 Hz, 2-2.5 dB more at 97-291 Hz, 2-3.5 dB darker above 6.4 kHz. Boom-bap loudness jumped around 2000 (about -16.7 LUFS in 1988-93, -13.3 in 1994-99, -10.7 in 2000-05, near -10 after). Regions to 2009 [R M3]: the West Coast has about 3.5 dB more under 32 Hz than the East; the South already has trap's balance; no regional target (the East is within about 2 dB of `boombap_golden`, the South within about 1.5 dB of `hiphop_2015`). Cloud rap sits within about 2 dB of `hiphop_2015`, -10.7 LUFS [R M3].

**Against the targets** [R M1]: the band under 32 Hz rose nearly 4 dB from the late 1990s to 2015-21 and 97-183 Hz fell about 3 dB; the old `hiphop` curve [R S10] asked for 5 dB less in the kick-and-808 band than 2015-21 hip hop has. Spectre's earlier masters were 2-6 dB short at 32-97 Hz, 1-4 dB heavy at 97-183 Hz and 1-4 dB dark from 6.4 kHz up. `hiphop_2015` (347 tracks) corrects this: +6 to +12 dB at 31.5-63 Hz against the old curve, -2 to -5 dB at 100-250 Hz, +1 to +3 dB from 6.3 kHz. More top must come from tonal content, not from noise sources that read as static on phones [R M6].

**Mastering per subdivision:**

| | Golden-age boom-bap | Trap, drill, streaming rap | 2020s underground | Revival |
|---|---|---|---|---|
| Integrated loudness | about -14.5 LUFS [R M2]; the 1990 top 30, all genres, -12.5 [R S3] | catalogue about -10.4 [R M2]; chart hits about -8.3, all genres [R S9]; hip hop and pop -11 to -7 [R S8] | not measured | about -10.3 [R M2] |
| Loudest section | no source | short-term maximum about -6 LUFS, 2-4 LU over integrated [R S9] | no source | no source |
| True peak | no source | 80% of the 2024 chart set above 0 dBTP, half between 0.00 and +0.75 [R S9] | no source | no source |
| Dynamics | PLR 12.6 dB in 1990 [R S3] | PLR about 9.3 dB since 2010; LRA mostly 3.7-6.8 LU [R S3, S9] | no source | no source |
| How the loudness is reached | no source | the 808 is the largest peak, so kick and 808 (or the drum bus) are clipped before the limiter [R S34]; the drum bus "almost hitting red" [R S30] | distortion and clipping as the sound itself [R S26, S36] (weak) | no source |
| Low-end mono and width | vinyl needs mono bass: cutting engineers sum the lows to mono, in one walkthrough up to about 200 Hz [R S35] | the narrowest genre in the 2024 chart set (all-genre mean -8.5 LU side minus mid) [R S9] | no source | no source |
| Playback | vinyl, radio, cassette, car (hand-tuned: no source with numbers) | streaming normalised to -14 (Spotify, Tidal), -13 (YouTube), -16 (Apple) [R S7]; phones, so the 808 needs harmonics around 100 Hz [R S30] | streaming (hand-tuned) | streaming (hand-tuned) |

The underground's defining move, clipping hard into a ceiling, is not a master setting: do it in the mix (`clip` on the 808 and drum buses, drive on the 808) [R M9].

## Rules

- **master.hiphop.R1** [tool] The configuration matches the strand as in the table. *Check:* `master.settings_from_genre`, with the strand map. *Source:* [R M1, M2].
- **master.hiphop.R2** [tool] PLR is at or above 8.5 dB (`golden`: 11 dB). *Check:* `master.plr`. *Source:* chart hits about 9.3 dB since 2010; 12.6 dB in 1990 [R S3]; the floors are hand-tuned a little under those means; warn.
- **master.hiphop.R3** [tool] Loudness range is 3-8 LU (`golden`: 4-10). *Check:* `master.lra`. *Source:* the 2024 top-10 set mostly 3.7-6.8 LU, all genres [R S9]; bands hand-tuned around it; warn.
- **master.hiphop.R4** [tool] The limiter takes at most 4 dB. *Check:* `master.limiter_gr`. *Source:* "keep limiter gain reduction around 3.5 dB on average" [R S7]; 4 dB as a maximum is hand-tuned.
- **master.hiphop.R5** [tool] The loudest hook's short-term loudness is no more than 4 LU over the integrated level. *Check:* `master.loud_section_lufs`, relative form. *Source:* chart masters' short-term maximum 2-4 LU over integrated [R S9]; warn.
- **master.hiphop.R6** [judge] Where the master's EQ sits at its limit at 31.5-63 Hz, the ledger sends the item to Mix or Groove (808 level, notes, tuning) or accepts it with the measured reason; it is not fixed by raising the master's EQ strength. *Source:* the remasters of 001-005 sat 7-10 dB over the curve at 40 Hz and the master cut at its limit [R M5]; master.general.R12 [R].
- **master.hiphop.R7** [guide] The -1 dBTP ceiling is deliberate (MP3 encoding adds about 0.5 dB of true peak; streaming normalises anyway). Do not chase chart true peaks. *Source:* [R M6].
- **master.hiphop.R8** [guide] A gentle high-pass around 30 Hz keeps 808 rumble from eating headroom; that belongs in the mix. *Source:* [R S7].
- **master.hiphop.R9** [guide] Check the lead on the master: the limiter works on every kick and 808 note, so a lead that sits on those beats is ducked with them. *Source:* craft.

## Rule room

**Fixed 100%**, as shared (tested there).

## Shared rules, configured

| Rule | Value here | Source |
|---|---|---|
| master.general.R3 | -1 dBTP | [R M6] |
| master.general.R5 | R2, R3 | |
| master.general.R7 | mono point 120 Hz (150 `golden`) | engine default; vinyl practice [R S35] |
| master.general.R8 | laptop loss at most 4 LU (an 808-led genre) | hand-tuned |
| master.general.R9 | width at most -8.5 LU side minus mid | [R S9]; bound hand-tuned |
| master.general.R11 | 4 dB | [R S7] |

## Checks needed

| Check id | What it measures | Default here | Threshold source | Rules |
|---|---|---|---|---|
| `master.settings_from_genre` | configuration against the strand map | error | [R M1, M2] | R1 |
| `master.plr` | PLR | at least 8.5 (11 `golden`); warn | [R S3]; hand-tuned | R2 |
| `master.lra` | loudness range | 3-8 LU (4-10 `golden`); warn | [R S9]; hand-tuned | R3 |
| `master.limiter_gr` | largest limiter gain reduction | at most 4 dB; warn | [R S7]; hand-tuned | R4 |
| `master.loud_section_lufs` | loudest hook's short-term loudness minus integrated | at most +4 LU; warn | [R S9] | R5 |
| `master.lufs`, `master.true_peak`, `master.eq_at_limit`, `spectrum.target_dev`, `master.contour_delta`, `master.low_end_mono`, `phone.top_end`, `master.laptop_loss`, `master.width`, `master.head_tail` | as shared, values in the configured table | | | master.general |
