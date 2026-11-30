# Hip hop: Master (genre config)

Adds to [docs/steps/master.md](../../steps/master.md). Settings come from `engine/genres.json`: `hiphop` (with `master_by_strand`), `boombap`, `hiphop_golden`, `trap`. Evidence: [reference.md](reference.md) "Configuration", "The decision", "Era assessment", C, E, H; [MASTERING.md](../../MASTERING.md) "Genre configurations", "Era targets".

## Settings by strand

| Brief | Configuration | Target | LUFS | dBTP | Mono below | Source |
|---|---|---|---|---|---|---|
| streaming trap, drill, rage, plugg, jerk; no strand named | `--genre hiphop` | `hiphop_2015` (347 tracks tagged hip hop, 2015-21) | -10.5 | -1 | 120 Hz | catalogue -10.4 to -10.6 agrees with -10.5; charts are louder (-8.3) |
| a pure trap, drill or rage brief (optional) | `--genre hiphop --strand trap` | `trap_2015` (463 tracks; within 1-1.5 dB of `hiphop_2015`) | -10.5 | -1 | 120 | reference.md C, E |
| boom-bap today, drumless | `--genre boombap` | `boombap_2010` (193 tracks, 2010-21) | -10.5 | -1 | 120 | 5 dB less under 32 Hz than trap, 2-3.5 dB darker above 6.4 kHz; -10.3 measured |
| golden age, 1990s East or West Coast, G-funk | `--genre hiphop_golden` | `boombap_golden` (257 tracks, 1988-99) | -14 | -1 | 150 | measured median -14.5; -14 and 150 Hz hand-tuned inside measured and sourced values |
| lo-fi | `--genre boombap --lufs -13` | `boombap_2010` | -12 to -14 | -1 | 120 | CRAFT 8 (craft, unsourced) |
| Spectre's released 001-006, 011 | `--published` | `hiphop` (Pestana et al. 2013) or `beat` (`trap`) | -10.5 | -1 | 120 | reference.md "The decision" |

`eq` 0.7, `translate` 0.5 (hand-tuned); dynamics path `normal`. **Not measured:** drill; everything tonal after 2021; the loudest-section loudness and true peaks of any subdivision (only the all-genre 2024 chart set: short-term maximum about -6 LUFS, 2-4 LU over integrated; 80% above 0 dBTP) [R: reference.md E, I]. **Open item carried from v1:** a louder `hiphop` master (about -9 LUFS) is still to be tested on one track before the entry changes.

## Rules

- **master.hiphop.R1** [tool] The configuration matches the strand as in the table. *Check:* `master.settings_from_genre`, with the strand map. *Source:* [R: reference.md H].
- **master.hiphop.R2** [tool] PLR is at or above 8.5 dB (`golden`: 11 dB). *Check:* `master.plr`. *Source:* chart hits about 9.3 dB since 2010; 12.6 dB in 1990 [R: reference.md "Configuration", Dynamics; E (Țînț & Drăgulin 2025)]; the floors are hand-tuned a little under those means; warn.
- **master.hiphop.R3** [tool] Loudness range is 3-8 LU (`golden`: 4-10). *Check:* `master.lra`. *Source:* the 2024 top-10 set mostly 3.7-6.8 LU, all genres [R: reference.md "Configuration"]; bands hand-tuned around it; warn.
- **master.hiphop.R4** [tool] The limiter takes at most 4 dB. *Check:* `master.limiter_gr`. *Source:* "keep limiter gain reduction around 3.5 dB on average" [R: reference.md "Configuration", Dynamics (Splice)]; 4 dB as a maximum is hand-tuned.
- **master.hiphop.R5** [tool] The loudest hook's short-term loudness is no more than 4 LU over the integrated level. *Check:* `master.loud_section_lufs`, relative form. *Source:* chart masters' short-term maximum 2-4 LU over integrated [R: reference.md E (iZotope 2024)]; warn.
- **master.hiphop.R6** [judge] Where the master's EQ sits at its limit at 31.5-63 Hz, the ledger sends the item to Mix or Groove (808 level, notes, tuning) or accepts it with the measured reason; it is not fixed by raising the master's EQ strength. *Source:* the remasters of 001-005 sat 7-10 dB over the curve at 40 Hz and the master cut at its limit [R: reference.md "Aggressive hip hop"; MASTERING.md]; master.general.R12 [R].
- **master.hiphop.R7** [guide] The -1 dBTP ceiling is deliberate (MP3 encoding adds about 0.5 dB of true peak; streaming normalises anyway). Do not chase chart true peaks. *Source:* [R: reference.md "The decision"].
- **master.hiphop.R8** [guide] A gentle high-pass around 30 Hz keeps 808 rumble from eating headroom; that belongs in the mix. *Source:* [R: reference.md "Configuration", Tonal balance (Splice)].
- **master.hiphop.R9** [guide] With a voice, check the words on the master: the limiter works on every kick and 808 note. *Source:* [R: reference.md "Mixing the voice", Mastering].

## Rule room

**Fixed 100%**, as shared (tested there).

## Shared rules, configured

| Rule | Value here | Source |
|---|---|---|
| master.general.R3 | -1 dBTP | reference.md "The decision" |
| master.general.R5 | R2, R3 | |
| master.general.R7 | mono point 120 Hz (150 `golden`) | engine default; vinyl practice |
| master.general.R8 | laptop loss at most 4 LU (an 808-led genre) | hand-tuned |
| master.general.R9 | width at most -8.5 LU side minus mid | iZotope 2024; bound hand-tuned |
| master.general.R11 | 4 dB | Splice |

## Checks needed

| Check id | What it measures | Default here | Threshold source | Rules |
|---|---|---|---|---|
| `master.settings_from_genre` | configuration against the strand map | error | reference.md H | R1 |
| `master.plr` | PLR | at least 8.5 (11 `golden`); warn | Țînț & Drăgulin; hand-tuned | R2 |
| `master.lra` | loudness range | 3-8 LU (4-10 `golden`); warn | iZotope 2024; hand-tuned | R3 |
| `master.limiter_gr` | largest limiter gain reduction | at most 4 dB; warn | Splice; hand-tuned | R4 |
| `master.loud_section_lufs` | loudest hook's short-term loudness minus integrated | at most +4 LU; warn | iZotope 2024 | R5 |
| `master.lufs`, `master.true_peak`, `master.eq_at_limit`, `spectrum.target_dev`, `master.contour_delta`, `master.low_end_mono`, `phone.top_end`, `master.laptop_loss`, `master.width`, `master.head_tail` | as shared, values in the configured table | | | master.general |
