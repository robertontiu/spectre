# Techno: Master

Genre config for step 12 (Master). Read the shared doc [docs/steps/master.md](../../steps/master.md) first and whole; this file holds only what techno adds or changes. Where the two disagree, this file wins.

Evidence: [reference.md](reference.md) is the v1 brief carried whole; sections are cited by title. Labels: [V] [B] [R] [I] and hand-tuned as in [docs/steps/README.md](../../steps/README.md); [M] measured, [S] a named source, [H] hand-tuned are the v1 brief's own labels, kept where a value is carried over.

One master serves clubs and streaming: on DJ systems "nothing normalises anything", and streaming turns the same file down [R: reference.md "Mastering per subdivision", Shared, varying] [M, S]. The integrated level is set from the **loud section**, not from the whole-track catalogue median, because long DJ ends pull whole tracks 4-5 dB down [R: reference.md "Tonal balance", reading 4] [M].

## Settings per strand

**Settings per kind of brief** (engine/genres.json `master_by_strand`, merged 2026-11-26):
| Brief | Flags with `--genre techno` | Why |
|---|---|---|
| modern, no strand named (peak-time / driving; default) | `--target techno_2015 --lufs -9.5 --tp -1` | target measured on 424 tracks 2015-21; -9.5 integrated aims a loud section near Peak Time's -8.6 when the main sections are most of the track [H; untested] |
| newest sound (2019-26) | `--strand newest`: `techno_2018`, -9.5 | 2018-21 within 0.5 dB; 2022-26 extrapolated |
| hard techno, schranz, fast hard groove (this brief) | `--strand hard`: `techno_hard`, **-8** (researched as -8.5), mono below 150 | Hard Techno loud sections -7.3 [M]; Futureproof's 150 Hz mono [S]; tested in the engine 2026-11-26: -8.5 landed the loud sections at -7.9 to -8.0 LUFS short-term, -8 at -7.4 to -7.5 [M, examples/production/techno/README.md] |
| industrial / EBM-adjacent | `--strand industrial`: `techno_hard`, -9 | between Hard and Peak Time [H] |
| hypnotic, raw, deep | `--strand hypnotic`: `techno_2015`, -9.5 | Raw / Deep / Hypnotic -8.7, the flattest [M]; [H] |
| dub techno | `--strand dub`: `techno_dub`, -12, `eq` 0.5, dynamics keep | dub techno whole tracks -15.1 [M]; [H] |
| minimal | `--strand minimal`: `techno_2015`, -10.5 | Minimal / Deep Tech -10.3 [M]; [H] |
| melodic techno | `--strand melodic`: `techno_melodic`, -11, `eq` 0.5 | Melodic House & Techno -10.5 [M]; as trance's melodic crossover (-11); thin target (51 tracks) |
| minimal era 2000-08 | `--strand minimal_era`: `techno_2000`, -11 | -12.4 whole tracks [M]; [H] |
| roots 1990s | `--strand roots`: `techno_1990`, -13, dynamics keep | -14.9 whole tracks, DR 9-14 [M]; [H] |
`eq` 0.7 and `translate` 0.4 as trance and dubstep [H]; `max_low_boost_db` +2 (the measured curve is the heaviest in the project: the kick and rumble must supply 50-80 Hz in the mix; a master that boosts 4 dB there into a limiter pumps and loses headroom) [H]; `mono_below` 120 Hz default (MusicRadar; Nihil Young's low-end focus at 50-120 Hz), 150 Hz for hard (Futureproof) [S].

What was measured and what was not (true peak, PLR, LRA and width have no techno-specific measurement) is in reference.md "Mastering per subdivision". Target curves: reference.md "Tonal balance"; `engine/targets.json`.

## The engine test (2026-11-26)

A 4:45 track with 32-bar DJ ends: at `--lufs -8.5` the main and peak sections read -7.9 / -8.0 LUFS short-term; at -8, -7.4 / -7.5 (max -7.3), true peak -1.03 dBTP, limiter at most 1.7 dB; `--genre techno` at -9.5: -8.8 / -8.9 [R: reference.md "Built 2026-11-26", gap 4] [M].

## Shared rules, configured

| Shared rule | Value here | Source |
|---|---|---|
| master.general.R2 `master.lufs` | the strand's `lufs` from the table (default -9.5; `hard` -8; `industrial` -9; `hypnotic`, `newest` -9.5; `minimal` -10.5; `melodic`, `minimal_era` -11; `dub` -12; `roots` -13) | [R: reference.md "Settings per kind of brief"; engine/genres.json] [M for the loud sections; H for the integrated values; only `hard` and `default` tested in the engine] |
| master.general.R3 true peak | -1 dBTP in every strand (club masters commonly exceed 0 dBTP; Spectre masters streaming-safe) | [R: reference.md "Mastering per subdivision", Shared, varying] [M, S] |
| master.general.R5 `master.plr`, `master.lra` | no techno measurement. PLR at least 6.5 dB (hand-tuned, from the trance chain test at -8: PLR 7.0); LRA not enforced (reported); `dub` and `roots` use `dynamics` keep | hand-tuned; [R: reference.md "Album dynamics" (DR 9-14 in the 1990s, 9-10 in the 2010s)] |
| master.general.R7 mono point | 120 Hz; 150 Hz in `hard` | [R: reference.md "Settings per kind of brief"] [S] |
| master.general.R9 width | unmeasured for techno: reported, not enforced | [R: reference.md "Mastering per subdivision"] |
| master.general.R11 `master.limiter_gr` | 3 dB (`normal` path); the engine test measured 1.7 dB at -8 | [R: reference.md "Built 2026-11-26", gap 4] [M] |

## Rules

- **master.techno.R1** [tool] The loudest two minutes land in the strand's band: `default`, `newest` -9.5 to -8.0 LUFS; `hard` -8.2 to -6.5; `industrial` -9.0 to -7.5; `hypnotic` -9.5 to -8.0; `minimal` -11.5 to -9.5; `melodic` -11.5 to -9.2. Not enforced in `dub`, `roots`, `minimal_era`. *Check:* `master.loud_section` (new). *Source:* [R: reference.md "Configuration", Loudness of releases (Mixgraph store previews, 900 previews: Hard Techno -7.3, middle half -8.2 to -6.2; Peak Time -8.6, -9.9 to -7.6; Raw / Deep / Hypnotic -8.7, -9.3 to -8.0; Minimal / Deep Tech -10.3; Melodic House & Techno -10.5, -11.5 to -9.2); "Settings for this brief" (never louder than -6.5)] [M]; the band edges combine the measured middle halves with the engine test and are hand-tuned where they differ.
- **master.techno.R2** [tool] The master did not build the low end: no low band of the master EQ is at its +2 dB cap. *Check:* `master.eq_at_limit`. *Source:* [R: reference.md "Settings per kind of brief" (`max_low_boost_db` 2)] [H].
- **master.techno.R3** [guide] If the loud sections read under the band, raise `--lufs` by half a dB rather than push the mix's clippers; if they need more than that, queue Mix. *Source:* [R: reference.md "Settings for this brief", Master] [H].
- **master.techno.R4** [guide] Do not chase producers' advice figures: a "-6 to -5 LUFS" target for hard techno and "around -7" for melodic techno are louder than the releases measured (-7.3 and -10.5). *Source:* [R: reference.md "Mastering per subdivision"] [M against S].
- **master.techno.R5** [guide] A soft clipper, then a limiter that only catches peaks. If the limiter works more than 3 dB the drive is missing from the mix. *Source:* [R: reference.md "Configuration", How loudness is reached] [S].

## Rule room

**Fixed 100% / free 0%**, as shared (tested). Fixed: the strand's settings, the loud-section band, -1 dBTP. Free: nothing beyond listed overrides with a measured reason. First value; derivation of the shared values: [control-run1-analysis.md](../../v2/control-run1-analysis.md).

## Checks needed

| Check id | What it measures here | Value, severity | Threshold source | Rules |
|---|---|---|---|---|
| `master.loud_section` | integrated loudness of the loudest 120 s window of the master | the strand's band above; warn (error in `hard` above -6.5) | reference.md "Configuration" [M]; edges hand-tuned | R1 |
| `master.eq_at_limit` | shared; the low-boost cap is +2 dB | none; error | reference.md "Settings per kind of brief" | R2 |
| `master.settings_from_genre` | shared; `engine/genres.json` `techno.master` and `master_by_strand` | error | MASTERING.md | master.general.R1 |

## Sources

- [R] reference.md "Configuration", "Catalogue measurements", "Mastering per subdivision", "Built 2026-11-26"; docs/MASTERING.md "Genre configurations", "Era targets" (techno curves); engine/genres.json `techno`.
