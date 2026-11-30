# Contemporary jazz: Master (genre config)

Adds to [docs/steps/master.md](../../steps/master.md). Measurements, curves and reasoning: [reference.md](reference.md) "Catalogue measurements", "Mastering per strand".

## Settings per strand

To be written into `engine/genres.json` under a `jazz_contemporary` key by the engineering pass (this research does not edit `engine/`).

| `strand` | Target curve | LUFS | TP | `eq` | `translate` | `mono_below` | Dynamics path | Basis |
|---|---|---|---|---|---|---|---|---|
| `acoustic` (default) | `jazz_contemporary_acoustic` (12 albums, 122 tracks, 1999-2018) | **-15.5** | -1 | 0.4 | 0.2 | 80 | `keep` | measured median -15.4 (middle half -18.1 to -14.3); dynamic complexity 5.5 (4.5-6.9); `eq`, `translate`, mono point carried from v1's jazz settings (hand-tuned there) |
| `groove` | `jazz_contemporary_groove` (9 albums, 99 tracks, 2007-2020) | **-15.5** | -1 | 0.4 | 0.2 | 100 | `keep` (see R3) | measured median -15.7 (-16.7 to -13.9); dynamic complexity 4.9 (3.8-6.0); mono point hand-tuned |

- **One level for both strands.** Their medians differ by 0.3 LU, inside the ±1-2 dB uncertainty of the estimate; the pooled median of the 221 tracks is -15.5.
- **The two target curves do not exist in `engine/targets.json` yet.** `python3 tools/catalogue_stats.py targets --run` builds them from `data/catalogue_references.json` and adds them. No existing target is a fair stop-gap. `jazz_combo` has 6-9 dB less at 63-100 Hz than the acoustic strand's records (8-10.5 dB less than the groove strand's). `rock_2015` is 5-7 dB brighter than the acoustic strand at 2-10 kHz and has 5-5.5 dB less at 50-100 Hz; for the groove strand it is the nearest existing curve (1.5-3.5 dB brighter at 2-10 kHz, 5-8.5 dB less below 100 Hz). A master made before the curves are added must say which curve it used (R2).
- None of these settings has been used on a track.

## Shared rules, configured

| Rule | Value here | Source |
|---|---|---|
| master.general.R1 | the table above | measured |
| master.general.R2 | -15.5, ±0.5 LU | measured, pooled |
| master.general.R3, ceiling | -1 dBTP for WAV and MP3 | v1 jazz setting [R]; Spotify's guidance for masters at or under -14 [R: MASTERING.md] |
| master.general.R4, top-end deviation | warn at 3 dB at 1-16 kHz (shared 2) | the strands' curves differ from each other by 3.5-5.5 dB up there, and a track may sit between them; hand-tuned |
| master.general.R5, PLR | at least 14 dB (`acoustic`), 12 dB (`groove`); warn | no PLR is measurable from the catalogue data; hand-tuned; the first tracks will calibrate it |
| master.general.R5, LRA | no band set; report only. The form asks for a 6 LU section span, so an LRA under 6 LU is reported as a note | AcousticBrainz has no LRA; [form.md](form.md) |
| master.general.R7 | mono below 80 Hz (`acoustic`), 100 Hz (`groove`) | hand-tuned |
| master.general.R9, width | unmeasured; warn outside -16 to -8 LU (`acoustic`), -14 to -6 LU (`groove`) | hand-tuned |
| master.general.R11, limiter | at most 7 dB on the `keep` path (shared); expect far less at -15.5 | shared |
| master.general.R13 | both strands use `dynamics: keep` unless R3 applies | measured dynamic complexity [R: reference.md] |

## Rules

- **master.jazz_contemporary.R1** [tool] The master uses no clipper and no multiband stage in the `acoustic` strand, and its level is the strand's (-15.5) unless the brief names another. *Check:* `master.settings_from_genre`, configured so that these settings cannot be overridden without an entry. *Source:* "the mix is the master": mastering limited to level matching [V: Tape Op 91]; measured loudness [R: reference.md].
- **master.jazz_contemporary.R2** [judge] If the master was made against a stop-gap target (any curve other than the strand's own), the ledger says so, names the curve and lists the bands where the report's deviation is explained by the difference between the two curves. *Source:* PRODUCTION.md section 5, item 4 [R]; master.general.R17.
- **master.jazz_contemporary.R3** [judge] A `groove`-strand master that leaves the `keep` path for the normal dynamic path records a measured reason in the ledger: the premaster's section loudness span or crest shows the track is of the dense kind (a span under 6 LU by design, declared in the form), and the report shows the form's contour kept within the shared limit. *Source:* the groove strand's dynamic complexity (4.9, middle half 3.8-6.0) sits at the upper edge of the pop-dynamic strands of other genres (3.3-4.8) [R: reference.md; docs/JAZZ.md "Dynamics"], so both paths are defensible; master.general.R14.
- **master.jazz_contemporary.R4** [guide] Do not make up in the master for a thin low end: the curve's 8-10 dB at 63-100 Hz is the bass and the kick as recorded. Send it back to Mix. *Source:* master.general.R17; PRODUCTION.md section 5, item 5 [R].
- **master.jazz_contemporary.R5** [guide] The quiet opening is part of the track: check the master's first section against the premaster's, and do not let the level solve pull it up. *Source:* master.general.R6, R18.

## Checks needed

| Check id | What it measures | Default here | Threshold source | Rules |
|---|---|---|---|---|
| `master.settings_from_genre` | settings against the table; `acoustic`: no clipper, no multiband; overrides listed with a reason | error | this config | R1; master.general.R1 |
| `master.lufs` | -15.5 | ±0.5 LU; error | measured | master.general.R2 |
| `master.true_peak` | WAV and MP3 | at most -1 dBTP; error | v1; MASTERING.md | master.general.R3 |
| `spectrum.target_dev` | top-end deviation against the strand's curve | at most 3 dB at 1-16 kHz; warn | hand-tuned | master.general.R4 |
| `master.plr` | PLR | at least 14 dB (`acoustic`), 12 dB (`groove`); warn | hand-tuned | master.general.R5 |
| `master.lra` | loudness range | report only; a note under 6 LU | no measurement | master.general.R5 |
| `master.low_end_mono` | below 80 Hz (`acoustic`), 100 Hz (`groove`) | at least 0.9; error | hand-tuned | master.general.R7 |
| `master.width` | side minus mid | by strand, as above; warn | hand-tuned, unmeasured | master.general.R9 |
| `master.eq_at_limit`, `master.contour_delta`, `phone.top_end`, `master.laptop_loss`, `master.head_tail`, `master.limiter_gr` | as shared | shared | shared | master.general |

## Sources

[V] Tape Op 91, "Jan Erik Kongshaug" (URL in [mix.md](mix.md)). [R] [reference.md](reference.md); docs/MASTERING.md "Era targets", "dynamics"; docs/PRODUCTION.md section 5; docs/JAZZ.md "Dynamics".
