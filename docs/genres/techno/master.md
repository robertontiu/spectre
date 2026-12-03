# Techno: Master

Genre config for step 12 (Master). Read the shared doc [docs/steps/master.md](../../steps/master.md) first and whole; this file holds only what techno adds or changes. Where the two disagree, this file wins.

Evidence tags as in [docs/steps/README.md](../../steps/README.md) "Sources": [V] verified, [B] a book, [R] sourced or measured (the source is named), [I] inference, hand-tuned (a starting value that moves with the owner's verdicts). An id after the tag ([R S6]) names the source group in this genre's README "Sources".

One master serves clubs and streaming: DJ systems normalise nothing, and streaming turns the same file down [R S2, S8]. The integrated level is set from the **loud section**, not from the whole-track catalogue median, because long DJ ends pull whole tracks 4-5 dB down [R S2].

## Settings per strand

**Settings per kind of brief** (engine/genres.json `master_by_strand`):
| Brief | Flags with `--genre techno` | Why |
|---|---|---|
| modern, no strand named (peak-time / driving; default) | `--target techno_2015 --lufs -9.5 --tp -1` | target measured on 424 tracks 2015-21 [R S2]; -9.5 integrated aims a loud section near Peak Time's -8.6 when the main sections are most of the track (hand-tuned; tested in the engine) |
| newest sound (2019-26) | `--strand newest`: `techno_2018`, -9.5 | 2018-21 within 0.5 dB; 2022-26 extrapolated |
| hard techno, schranz, fast hard groove | `--strand hard`: `techno_hard`, **-8** (researched as -8.5), mono below 150 | Hard Techno loud sections -7.3 [R S1]; 150 Hz mono [R S5]; in the engine -8.5 landed the loud sections at -7.9 to -8.0 LUFS short-term, -8 at -7.4 to -7.5 [R S10] |
| industrial / EBM-adjacent | `--strand industrial`: `techno_hard`, -9 | between Hard and Peak Time; hand-tuned |
| hypnotic, raw, deep | `--strand hypnotic`: `techno_2015`, -9.5 | Raw / Deep / Hypnotic -8.7, the flattest [R S1]; hand-tuned |
| dub techno | `--strand dub`: `techno_dub`, -12, `eq` 0.5, dynamics keep | dub techno whole tracks -15.1 [R S2]; hand-tuned |
| minimal | `--strand minimal`: `techno_2015`, -10.5 | Minimal / Deep Tech -10.3 [R S1]; hand-tuned |
| melodic techno | `--strand melodic`: `techno_melodic`, -11, `eq` 0.5 | Melodic House & Techno -10.5 [R S1]; -11 hand-tuned; thin target (51 tracks) |
| minimal era 2000-08 | `--strand minimal_era`: `techno_2000`, -11 | -12.4 whole tracks [R S2]; hand-tuned |
| roots 1990s | `--strand roots`: `techno_1990`, -13, dynamics keep | -14.9 whole tracks, album DR 9-14 [R S2]; hand-tuned |
`eq` 0.7 and `translate` 0.4 (hand-tuned); `max_low_boost_db` +2 (the measured curve is the heaviest in the project: the kick and rumble must supply 50-80 Hz in the mix; a master that boosts 4 dB there into a limiter pumps and loses headroom) (hand-tuned); `mono_below` 120 Hz default (the low-end focus at 50-120 Hz) [R S6, S8], 150 Hz for hard [R S5].

**What the targets rest on** [R S1, S2]:
- Whole-track loudness and the tonal balance per era and strand come from the catalogue (to 2021); the loud section from store previews (current releases, 20-75 per genre). True peak, PLR, short-term LRA and width have no techno-specific measurement.
- Techno is the heaviest genre measured in the project: `techno_2015` holds +15 dB at 63 Hz and +11 at 100 Hz over 1 kHz. The reason is in the music (a kick and rumble against sparse mids), so the mix supplies the low end, not the master's EQ.
- The era moved the sub, not the top: the 1990s and the minimal 2000s carry 4.5-7 dB less at 31.5-63 Hz and are 1-2 dB brighter at 2-5 kHz; 2008-14, 2015-21 and 2018-21 agree within 0.5-1.5 dB in every band. `techno_2018` stands for 2022-26 (extrapolated).
- The strands differ more than recent years: the hard school is 1-2 dB brighter at 2-8 kHz and 1-1.5 dB leaner at 250-500 Hz; dub techno is 3.5-5.5 dB darker from 5 kHz and the quietest (-15.1); melodic techno has 4-4.5 dB less at 50-160 Hz (a clean kick and offbeat sub) and is darker; minimal and acid sit within 1.5 dB of `techno_2015` below 12 kHz.
- Whole tracks sit 4-5 dB under the loud sections (long DJ ends and breakdowns).
- Club masters commonly exceed 0 dBTP (+0.01 to +5.5 dBTP across 100 top-label club tracks); streaming asks -1 dBTP (-2 above -14 LUFS) [R S8]. Albums stay moderately dynamic (DR 9-10 in the 2010s, 6-8 in the 2000s loudness war, 9-14 in the 1990s) [R S2].
- Curves: `engine/targets.json`.

## The engine test

A 4:45 track with 32-bar DJ ends: at `--lufs -8.5` the main and peak sections read -7.9 / -8.0 LUFS short-term; at -8, -7.4 / -7.5 (max -7.3), true peak -1.03 dBTP, limiter at most 1.7 dB; `--genre techno` at -9.5: -8.8 / -8.9 [R S10].

## Shared rules, configured

| Shared rule | Value here | Source |
|---|---|---|
| master.general.R2 `master.lufs` | the strand's `lufs` from the table (default -9.5; `hard` -8; `industrial` -9; `hypnotic`, `newest` -9.5; `minimal` -10.5; `melodic`, `minimal_era` -11; `dub` -12; `roots` -13) | [R S1, S2; engine/genres.json]: measured for the loud sections; the integrated values are hand-tuned; only `hard` and `default` tested in the engine |
| master.general.R3 true peak | -1 dBTP in every strand (club masters commonly exceed 0 dBTP; Spectre masters streaming-safe) | [R S2, S8] |
| master.general.R5 `master.plr`, `master.lra` | no techno measurement. PLR at least 6.5 dB (hand-tuned); LRA not enforced (reported); `dub` and `roots` use `dynamics` keep | hand-tuned; [R S2] |
| master.general.R7 mono point | 120 Hz; 150 Hz in `hard` | [R S2, S8] |
| master.general.R9 width | unmeasured for techno: reported, not enforced | [R S2, S8] |
| master.general.R11 `master.limiter_gr` | 3 dB (`normal` path); the engine test measured 1.7 dB at -8 | [R S10] |

## Rules

- **master.techno.R1** [tool] The loudest two minutes land in the strand's band: `default`, `newest` -9.5 to -8.0 LUFS; `hard` -8.2 to -6.5; `industrial` -9.0 to -7.5; `hypnotic` -9.5 to -8.0; `minimal` -11.5 to -9.5; `melodic` -11.5 to -9.2. Not enforced in `dub`, `roots`, `minimal_era`. *Check:* `master.loud_section` (new). *Source:* [R S1, S10]; the band edges combine the measured middle halves with the engine test and are hand-tuned where they differ.
- **master.techno.R2** [tool] The master did not build the low end: no low band of the master EQ is at its +2 dB cap. *Check:* `master.eq_at_limit`. *Source:* [R S2, S8]; hand-tuned.
- **master.techno.R3** [guide] If the loud sections read under the band, raise `--lufs` by half a dB rather than push the mix's clippers; if they need more than that, queue Mix. *Source:* [R S11]; hand-tuned.
- **master.techno.R4** [guide] Do not chase producers' advice figures: a -6 to -5 LUFS target for hard techno and about -7 for melodic techno are louder than the releases measured (-7.3 and -10.5). *Source:* [R S1] against [R S5, S8].
- **master.techno.R5** [guide] A soft clipper, then a limiter that only catches peaks. If the limiter works more than 3 dB the drive is missing from the mix. *Source:* [R S5, S8].

## Rule room

**Fixed 100% / free 0%**, as shared (tested). Fixed: the strand's settings, the loud-section band, -1 dBTP. Free: nothing beyond listed overrides with a measured reason. First value; derivation of the shared values: [control-run1-analysis.md](../../v2/control-run1-analysis.md).

## Checks needed

| Check id | What it measures here | Value, severity | Threshold source | Rules |
|---|---|---|---|---|
| `master.loud_section` | integrated loudness of the loudest 120 s window of the master | the strand's band above; warn (error in `hard` above -6.5) | [R S1]; edges hand-tuned | R1 |
| `master.eq_at_limit` | shared; the low-boost cap is +2 dB | none; error | [R S2]; hand-tuned | R2 |
| `master.settings_from_genre` | shared; `engine/genres.json` `techno.master` and `master_by_strand` | error | engine/genres.json | master.general.R1 |
