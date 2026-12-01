# Cool jazz: Master (genre config)

Adds to [docs/steps/master.md](../../steps/master.md). Measurements, curves and reasoning: [reference.md](reference.md) "Catalogue measurements", "Mastering per strand".

## Settings per strand

Written into `engine/genres.json` as strands of the `jazz` genre: `cool` (default) and `cool_classic` in `master_by_strand` (the genre's `checks.json` sets `engine_genre: jazz`, as `jazz_swing_combo` does). Master with `--genre jazz --strand <name>`, or `release: {"genre": "jazz", "strand": ...}` in the master layer.

| `strand` | Target curve | LUFS | TP | `eq` | `translate` | `mono_below` | Dynamics path | Basis |
|---|---|---|---|---|---|---|---|---|
| `null` (default, modern) | `jazz_cool_modern` (13 albums, 134 tracks, 1990-2018) | **-16** | -1 | 0.4 | 0.2 | 80 | `keep` | measured median -15.7 (middle half -17.4 to -13.3); dynamic complexity 5.6; `eq`, `translate`, mono point carried from v1's jazz settings (hand-tuned there) |
| `classic` | `jazz_cool_classic` (13 albums recorded 1949-1963, measured in reissues, 113 tracks) | -17 | -1 | 0.4 | 0.2 | 80 | `keep` | measured median -16.7 (-20.3 to -14.8); reissue masters; width hand-tuned in [mix.md](mix.md) |

**The two target curves are in `engine/targets.json`** (built 2026-12-01 with `tools/refcurve.py catalogue` from `data/catalogue_references.json`, the commands `python3 tools/catalogue_stats.py targets` prints; they reproduce the tables in [reference.md](reference.md) band for band).

None of these settings has been used on a track.

## Shared rules, configured

| Rule | Value here | Source |
|---|---|---|
| master.general.R1 | the table above | measured |
| master.general.R2 | -16 (classic -17), ±0.5 LU | measured medians, rounded |
| master.general.R3, ceiling | -1 dBTP for WAV and MP3 | v1 jazz setting [R]; Spotify's guidance for masters at or under -14 [R: MASTERING.md] |
| master.general.R4, top-end deviation | warn at 3 dB at 1-16 kHz (shared 2) | the measured spread of the modern set is 5-9 dB between quartiles above 2 kHz, wider than the vocal combo's 3-5 dB; 3 dB is hand-tuned |
| master.general.R5, PLR | at least 14 dB on the `keep` path; warn | no PLR is measurable from the catalogue data; hand-tuned from the `keep` path's behaviour [R: MASTERING.md "dynamics"]; the first track will calibrate it |
| master.general.R5, LRA | no band set; report only | AcousticBrainz has no LRA; dynamic complexity is a loose proxy (r 0.44 on Spectre's masters [R: docs/JAZZ.md "Dynamics"]) |
| master.general.R7 | mono below 80 Hz | v1, hand-tuned |
| master.general.R9, width | unmeasured; warn outside -16 to -8 LU; `classic` has no lower limit | hand-tuned |
| master.general.R11, limiter | at most 7 dB on the `keep` path (shared); expect far less at -16 | shared |
| master.general.R13 | every strand uses `dynamics: keep` | measured dynamic complexity 5.4-5.6 [R: reference.md] |

## Rules

- **master.jazz_cool.R1** [tool] The master uses `dynamics: keep`, no clipper and no multiband stage, and applies no tonal boost above 6.3 kHz. *Check:* `master.settings_from_genre` (the table, overrides with a reason); `master.locked_settings` (the release strand, `dynamics` keep and no boost above 6.3 kHz, not overridable). *Source:* loudness is reached "barely" (Senior 2008; White 2019) [R: reference.md "Mixing"]; the measured dark top (3.5-5 dB under the vocal combo curve at 6.3-10 kHz) [R: reference.md "Tonal balance"].
- **master.jazz_cool.R2** [judge] If the master was made against a stop-gap target (any curve other than the strand's own), the ledger says so, names the curve and lists the bands where the report's deviation is explained by the difference between the two curves. *Source:* PRODUCTION.md section 5, item 4 (a borrowed curve is labelled a stop-gap) [R]; master.general.R17.
- **master.jazz_cool.R3** [guide] A quieter master is as idiomatic as a louder one: the measured albums run from -22.7 to -10.5. Stay at the strand's level unless the brief asks otherwise; never raise the level to make the track "present". *Source:* measured [R: reference.md]; master.general.R16.
- **master.jazz_cool.R4** [guide] The `classic` strand's sound is made in the mix (narrow, midrange-forward) and only confirmed here: do not let the master's EQ pull a modern mix 9 dB down at 16 kHz. *Source:* master.general.R17; [I].

## Rule room

**Fixed 100% / free 0%**, as shared (tested). Fixed: the strand's settings, `dynamics: keep` with no clipper or multiband stage, no tonal boost above 6.3 kHz, a declared stop-gap target. Free: nothing by design; an override needs a measured reason (master.general.R14). First value; derivation of the shared values: [control-run1-analysis.md](../../v2/control-run1-analysis.md).

## Checks needed

| Check id | What it measures | Default here | Threshold source | Rules |
|---|---|---|---|---|
| `master.settings_from_genre` | settings against the table; overrides listed with a reason | error | this config | R1; master.general.R1 |
| `master.locked_settings` | release strand `cool` (or `cool_classic`); `dynamics` is `keep` (no clipper, no multiband) whatever the overrides say; no EQ boost at or above 6.3 kHz in the master report | error | this config | R1 |
| `master.lufs` | -16 (classic -17) | ±0.5 LU; error | measured | master.general.R2 |
| `master.true_peak` | WAV and MP3 | at most -1 dBTP; error | v1; MASTERING.md | master.general.R3 |
| `spectrum.strand_target_dev` (`spectrum.target_dev` off) | top-end deviation against the strand's curve | at most 3 dB at 1-16 kHz; warn | hand-tuned | master.general.R4 |
| `master.plr` | PLR | at least 14 dB; warn | hand-tuned | master.general.R5 |
| `master.lra` | loudness range | report only | no measurement | master.general.R5 |
| `master.low_end_mono` | below 80 Hz | at least 0.9; error | v1, hand-tuned | master.general.R7 |
| `master.width` | side minus mid | -16 to -8 LU; warn | hand-tuned, unmeasured | master.general.R9 |
| `master.eq_at_limit`, `master.contour_delta`, `phone.top_end`, `master.laptop_loss`, `master.head_tail`, `master.limiter_gr` | as shared | shared | shared | master.general |

## Sources

[R] [reference.md](reference.md) "Catalogue measurements", "Mastering per strand", "Mixing"; docs/MASTERING.md "Era targets", "dynamics"; docs/PRODUCTION.md section 5; docs/JAZZ.md "Dynamics", "Mastering per strand".
