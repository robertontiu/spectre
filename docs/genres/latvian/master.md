# Latvian folk for trap: Master (genre config)

Adds to [docs/steps/master.md](../../steps/master.md). Evidence labels as in [docs/steps/README.md](../../steps/README.md): [V] verified in this research session (2026-11-30), [R] sourced or measured in this repository, [I] inference, hand-tuned. "reference.md" is the v1 research, carried whole: open the section a rule names.

## Strands and settings

| Strand | For | Target | `eq` | LUFS | True peak | Basis |
|---|---|---|---|---|---|---|
| `folk_trap` (default) | folk-fusion trap (session 006); also a brief that names no subdivision | `hiphop_2015` | 0.7 | -10.5 | -1 | [R] genres.json `hiphop`, strand `folkfusion` |
| `folkpop_band` | band-led folk-pop and ethno-trance without an 808 | `lv_folk_nometal` (stop-gap, thin) | 0.4 | -12 | -1 | [R, measured, thin] 26 tracks, two acts, 2005-2020, 4% lossless; -12 rounds the measured -11.8 (hand-tuned) |

`translate` 0.5 and `mono_below` 120 (the `hiphop` configuration). **Never** the set with folk metal (`lv_folkfusion_with_metal`, 80 tracks, 54 of one metal band): a metal balance, not a folk one. The `folkpop_band` strand is a band scene whose **workflow this genre does not verify**; it is carried so that the measured setting is not lost. Village recordings, choir and festival releases have no data (choir releases are closer to caroling or chamber practice by kind, not by measurement: hand-tuned).

## What was measured

- `lv_folk_nometal` against `hiphop_2015`: 3.4 dB less at 32-97 Hz, about 2 dB less at 183-400 Hz, 4-5 dB less at 6-15 kHz; mid and presence within 0.6 dB at 0.7-5 kHz.
- The folk sets are 4-5 dB darker above 6 kHz: a Latvian folk lead is not brightened to match a trap hat line (hand-tuned reading).
- The release master pushes quiet intros further down than a render's quick master (session 006: -14.4 to -19.4 LUFS): fine for a cold opening, and a reason to read `master.contour_delta`.
- Not measured: true peak, PLR, LRA, width, the low-end mono point. The data is thin: AcousticBrainz stops in 2022 (the 2022-2026 albums are not in it). An immersive (Dolby Atmos) release exists in the scene; the engine is stereo only.

Source: [R: reference.md "Mastering per subdivision"; MASTERING.md "Era targets"; LESSONS.md session 006]. Method: `tools/refcurve.py catalogue` on MusicBrainz artists joined to AcousticBrainz (Bark bands relative to 510 Hz-2 kHz; loudness estimated from ReplayGain), 2026-11-25.

## The trap frame

Chart hip hop averages about -8.3 LUFS; -10.5 is an engine-limited choice (the true-peak guard stops gaining past about -9.5) and streaming normalises to -14. PLR of chart hits since 2010 is about 9.3 dB; the loudness range of the 2024 top-10 set is mostly 3.7-6.8 LU. Sessions 004-006 were mastered at -10.5 LUFS, -1.01 to -1.06 dBTP, laptop loss 1.8-2.1 dB, no warnings [R: engine/genres.json `trap`, `hiphop`; docs/HIPHOP.md "Configuration"; MASTERING.md; LESSONS.md].

## Rules

- **master.latvian.R1** [tool] The master layer names this genre and a strand of the table above, and its target, `eq`, loudness, true peak, `translate` and `mono_below` are that strand's, except overrides listed with a reason. *Check:* `master.settings_from_genre`. *Source:* the table above [R].
- **master.latvian.R2** [tool] Integrated loudness is the strand's value within 0.5 LU (default -10.5 LUFS); true peak at or below -1 dBTP for WAV and MP3. *Checks:* `master.lufs`, `master.true_peak`. *Source:* [R: engine/genres.json `hiphop`; MASTERING.md (Spotify asks for -1 dBTP)]; the tolerance is the shared hand-tuned value.
- **master.latvian.R3** [tool] For the default strand: PLR at least 8 dB and loudness range between 3 and 8 LU. For the measured folk strands the check reports and does not fail (no PLR or LRA was measured for them). *Checks:* `master.plr`, `master.lra`. *Source:* chart PLR about 9.3 dB since 2010 and LRA mostly 3.7-6.8 LU [R: HIPHOP.md "Configuration" (Țînț & Drăgulin 2025; iZotope 2024)]; both bounds are hand-tuned around those; warn.
- **master.latvian.R4** [tool] Laptop loss is at most 3 LU, the phone check passes, the low end is mono below 120 Hz, and width lies between -16 and -8.5 LU. *Checks:* `master.laptop_loss`, `phone.top_end`, `master.low_end_mono`, `master.width`. *Source:* sessions 004-006 measured 1.8-2.1 dB of laptop loss [R: LESSONS.md]; width as in [mix.md](mix.md); 3 LU is the shared hand-tuned limit.
- **master.latvian.R5** [guide] The folk targets are thin or stop-gap: follow them where the mix can, and report a gap; never carve a folk instrument to reach a borrowed curve. *Source:* master.general.R17 [R]; [R: reference.md, mastering section].
- **master.latvian.R6** [guide] Make the plain master of the default strand first and keep it as the fallback when a folk-strand master is tried. *Source:* [R: LESSONS.md remix pass ("make the remaster-only candidate first")].

## Rule room

**Fixed 100% / free 0%**, as shared (tested). Fixed: the strand's settings and every bound above. Free: nothing by design; an override needs a measured reason (master.general.R14). First value; derivation of the shared values: [control-run1-analysis.md](../../v2/control-run1-analysis.md).

## Shared rules, configured

| Shared rule | Value in this genre | Source |
|---|---|---|
| master.general.R13 | the strand is the brief's; where the brief names none: `folk_trap` if the 808 leads, else the band strand of the table; the ledger says which and why | the table above [R] |
| master.general.R6 | `master.contour_delta` within 1.5 LU (shared); a quiet, kit-less intro is expected to fall and may be named in the ledger | LESSONS.md session 006 [R] |
| master.general.R11 | `master.limiter_gr` at most 3 dB on the normal path (shared); chart hip hop averages about 3.5 dB | HIPHOP.md [R]; MASTERING.md [R] |

## Checks needed

| Check id | What it measures | Threshold in this genre | Threshold source | Rules |
|---|---|---|---|---|
| `master.settings_from_genre` | genre and strand present; settings equal the strand's or are listed overrides | error | the strand table | R1 |
| `master.lufs` | integrated loudness against the strand's target | ±0.5 LU (default -10.5); error | genres.json; tolerance hand-tuned (shared) | R2 |
| `master.true_peak` | true peak at 4x, WAV and MP3 | at most -1 dBTP; error | MASTERING.md | R2 |
| `master.plr` | PLR | at least 8 dB (default strand); report only on folk strands; warn | HIPHOP.md; hand-tuned | R3 |
| `master.lra` | loudness range | 3-8 LU (default strand); report only on folk strands; warn | HIPHOP.md; hand-tuned | R3 |
| `master.laptop_loss` | loudness change after a 180 Hz high-pass | at most 3 LU; warn | hand-tuned (shared); sessions 004-006 | R4 |
| `phone.top_end` | existing | existing thresholds | MANUAL.md | R4 |
| `master.low_end_mono` | low-end left-right correlation below 120 Hz | at least 0.9; error | genres.json; value hand-tuned (shared) | R4 |
| `master.width` | side minus mid loudness | -16 to -8.5 LU; warn | MASTERING.md; lower bound hand-tuned | R4 |

## Sources

- [R] docs/LATVIAN.md in [reference.md](reference.md) (its mastering section, measured 2026-11-25); docs/MASTERING.md "Era targets" and the target tables; engine/genres.json `trap`, `hiphop`, `joc`; engine/targets.json; docs/HIPHOP.md "Configuration"; docs/LESSONS.md sessions 004-006 and the remix pass.
