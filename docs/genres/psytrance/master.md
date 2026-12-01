# Psytrance: Master

Genre config for step 12 (Master). Read the shared doc [docs/steps/master.md](../../steps/master.md) first and whole; this file holds only what psytrance adds or changes. Where the two disagree, this file wins.

Evidence: [reference.md](reference.md) is the v1 brief carried whole; sections are cited by title. Labels: [V] [B] [R] [I] and hand-tuned as in [docs/steps/README.md](../../steps/README.md); [M] measured, [S] a named source, [H] hand-tuned are the v1 brief's own labels, kept where a value is carried over.

## What was measured

- **`psytrance_2015`**: tags psytrance, psychedelic trance, psy-trance, full on, progressive psytrance; first release 2015-2021; **458 tracks**, 57% lossless; fit residual mean 0.17 dB. Whole-track loudness (from ReplayGain) **-11.6 LUFS** (middle half -12.8 to -10.2).
- **`psytrance_prog`**: by artist (Neelix, Ticon, Liquid Soul, Interactive Noise, Ace Ventura, Zen Mechanics, Captain Hook), 165 tracks 2000-2021, 60% lossless: **-12.1** (-12.9 to -11.1); against `psytrance_2015` +1 to +2 dB at 63-250 Hz and +1 to +1.5 dB at 6-12.5 kHz.
- *Full-on set, not kept as a target*: by artist (Bliss, Infected Mushroom, Ajja, Astrix, Tristan, Sonic Species, Electro Sun, Vini Vici...), 219 tracks 1996-2021, 39% lossless, about 3% unrelated matches from an ambiguous name: -11.9 (-13.4 to -10.8); its curve reads within **1.5 dB (mean 0.3)** of `psytrance_2015`, so full-on uses that target.
- Against `trance_2015`: psytrance is +3.5 to +5 dB at 40-125 Hz, +1 dB at 160-250 Hz, and within 1 dB from 400 Hz up.
- *The loud section*: Mixgraph's store previews (120 s, BS.1770, measured 2026-08-11): **Psy-Trance -7.9 LUFS** (-8.6 to -7.2; LRA 4.9) [M: docs/TRANCE.md J]. Whole tracks sit 4 dB lower than the previews because of long intros and outros and quiet breakdowns; both numbers are true of what they measure.
- No psy-specific true-peak, width or PLR data exist; the club practice of docs/TRANCE.md J applies (clipper before the limiter, mono under about 120 Hz, DJ playback with nothing normalised).

## Settings by strand

| Strand | `--strand` | Target | `lufs` (integrated) | Aim for the loudest 2 min | Why |
|---|---|---|---|---|---|
| Festival psy and full-on | (default) or `fullon` | `psytrance_2015` | **-8.5** [H] | about -8 (Psy-Trance previews -7.9) | measured target; level a choice near the previews |
| Progressive psy | `progressive` | `psytrance_prog` | **-9.5** [H] | -9 to -8.5 | quieter whole tracks (-12.1); no preview figure; Progressive House previews -10.1 is the nearest |
| Night full-on / twilight | `night` | `psytrance_2015` | -8.5 [H] | about -8 | no separate data |
| Hi-tech | `hitech` | `psytrance_2015` | -8.5 [H] | about -8 | not measured |

True peak -1 dBTP everywhere (streaming-safe; club masters often go over 0, docs/TRANCE.md J). `max_low_boost_db` 2: let the mix bring the low end, not the master's EQ.

## The first engine check

**First engine check** (examples/psytrance-test.json, 33 s, 145 bpm, `master --genre psytrance`): -8.6 LUFS, TP -1.03 dBTP, PLR 7.6, LRA 5.1, short-term max -7.1. The master's EQ hit its limit cutting 40-50 Hz (-8 dB): the test's kick sub (F#1, drive 0.25) plus a bass with its own sub ran about 5 dB over the target there. **In a track, set the kick and bass sub levels against the target with `listen --clarity` before mastering**, not by the master's EQ.

No psytrance track has been approved by the owner at these levels; every `lufs` value above is [H] against measured previews.

## Shared rules, configured

| Shared rule | Value here | Source |
|---|---|---|
| master.general.R2 `master.lufs` | -8.5 (`default`, `fullon`, `night`, `hitech`); -9.5 (`progressive`) | [R: reference.md 6; engine/genres.json] [H against M] |
| master.general.R3 true peak | -1 dBTP | [R: reference.md 6] |
| master.general.R5 `master.plr`, `master.lra` | PLR at least 6.5 dB (the first engine check: 7.6); LRA reported (check: 5.1; previews 4.9 over 2 minutes) | [R: reference.md 6] [M]; the floor is hand-tuned |
| master.general.R7 mono point | 120 Hz | [R: reference.md 6] |
| master.general.R9 width | unmeasured for psy: reported, not enforced | [R: reference.md 6 ("no psy-specific true-peak, width or PLR data exist")] |

## Rules

- **master.psytrance.R1** [tool] The loudest two minutes land in the strand's band: `default`, `fullon`, `night`, `hitech` -8.8 to -7.2 LUFS (aim about -8); `progressive` -9.5 to -8.2 (aim -9 to -8.5). *Check:* `master.loud_section`. *Source:* [R: reference.md 6 (Mixgraph store previews, Psy-Trance: -7.9 LUFS, middle half -8.6 to -7.2; whole tracks 4 dB lower)] [M]; the band edges are hand-tuned around the aims.
- **master.psytrance.R2** [tool] The master did not build or remove the low end: no low band of the master EQ is at a limit (boosts are capped at +2 dB; the first check hit the -8 dB cut limit at 40-50 Hz). *Check:* `master.eq_at_limit`. *Source:* [R: reference.md 6, First engine check; `max_low_boost_db` 2] [M].
- **master.psytrance.R3** [guide] Read the loudest two minutes, not the integrated number: a 7-9 minute track with DJ ends and a 64-bar breakdown sits about 4 dB under its drive. *Source:* [R: reference.md 6, The loud section] [M].
- **master.psytrance.R4** [guide] If the EQ sits at a low limit, queue the Loop step (kick and bass sub levels), do not raise the cap. *Source:* [R: reference.md 6; LESSONS.md "When the bass carries the sub"].

## Rule room

**Fixed 100% / free 0%**, as shared (tested). Fixed: the strand's settings, the loud-section band, -1 dBTP. Free: nothing beyond listed overrides with a measured reason. First value; derivation of the shared values: [control-run1-analysis.md](../../v2/control-run1-analysis.md).

## Checks needed

| Check id | What it measures here | Value, severity | Threshold source | Rules |
|---|---|---|---|---|
| `master.loud_section` | integrated loudness of the loudest 120 s window | the strand's band; warn | reference.md 6 [M]; edges hand-tuned | R1 |
| `master.eq_at_limit` | shared; low-boost cap +2 dB | none; error | reference.md 6 | R2 |
| `master.settings_from_genre` | shared; `engine/genres.json` `psytrance` | error | MASTERING.md | master.general.R1 |

## Sources

- [R] reference.md section 6 and "Seeded from trance" (J; Mastering, industry practice); docs/MASTERING.md "Genre configurations", "Era targets"; engine/genres.json `psytrance`; engine/targets.json (`psytrance_2015`, `psytrance_prog`).
