# Romanian folk for trap: Master (genre config)

Adds to [docs/steps/master.md](../../steps/master.md). Evidence labels as in [docs/steps/README.md](../../steps/README.md): [V] verified in this research session (2026-11-30), [R] sourced or measured in this repository, [I] inference, hand-tuned. "reference.md" is the v1 research, carried whole: open the section a rule names.

## Strands and settings

| Strand | For | Target | `eq` | LUFS | True peak | Basis |
|---|---|---|---|---|---|---|
| `folk_trap` (default) | folk material over an 808-led trap beat (session 004) | `hiphop_2015` | 0.7 | -10.5 | -1 | [R] genres.json `hiphop`; "with a dominant 808, `hiphop_2015`" |
| `fusion` | folk over hip hop or electronics without a dominant 808 (downtempo folklore electronica included) | `ro_fusion` | 0.6 | -11 | -1 | [R, measured] 138 tracks, 6 artists, 1997-2022; 2023-2026 extrapolated |
| `trapmanele` | manele vocals or melodies over trap production | `ro_fusion`; with an 808 trap beat `hiphop_2015` (or `trap_2015`) | 0.5 | -11 | -1 | [R, thin] 14 manele tracks agree with fusion within 1-3 dB |
| `wedding_band` | today's amplified wedding band | `ro_fusion` | 0.5 | -11 | -1 | [R, indirect] no wedding data; the nearest measured amplified band |
| `taraf` | acoustic village taraf, Muntenia or Oltenia | `joc_taraf` | 0.4 | -13 (-12 for a dance-floor version) | -1 | [R, measured] 103 tracks |
| (`fanfare`) | Moldavian brass | | | | | **not a strand here since 2026-12-01**: the genre `fanfare` (target `fanfare_band`, `eq` 0.5, -12 LUFS: [../fanfare/master.md](../fanfare/master.md)). The v1 setting `--genre joc --strand fanfare` (`ro_fanfare`, 105 tracks of one band) stays in engine/genres.json |
| (`transylvania_strings`) | the Transylvanian village string band | | | | | **not a strand here since 2026-12-01**: the genre `transylvania_strings` (target `transylvania_strings`, `eq` 0.3, -16.5 LUFS: [../transylvania_strings/master.md](../transylvania_strings/master.md)). The v1 setting `--genre joc --strand transylvania_strings` (`ro_transylvania_revival`, the interim proxy: 69 tracks of two artists) stays in engine/genres.json |
| `acoustic_unmeasured` | Maramureș, Bihor, Banat, Dobrogea, peasant and pastoral | `joc_taraf` | 0.3 | -14 | -1 | no data: the nearest acoustic set, lighter and quieter; hand-tuned |
| `urban_period` | urban lăutărească, folk orchestra, muzică populară | `joc_taraf` | 0.3 | -13.5 | -1 | period sets are band-limited and not a target; the loudness is their median |

`translate`: 0.3 for `fusion` through either configuration (decided 2026-12-01, hand-tuned: the measured `ro_fusion` curve sits 1.5-8.5 dB below `hiphop_2015` at 31.5-80 Hz and has no dominant 808, so the laptop-speaker lift of 0.5 meant for an 808 is not needed; engine/genres.json `hiphop` strand `ro_fusion` and `joc` strand `fusion` now agree). `folk_trap` keeps `hiphop`'s 0.5. `mono_below` 120 everywhere. No strand takes the dynamic path. The strands from `wedding_band` down are acoustic or band scenes whose **workflow this genre does not verify**: they are carried here so that no measured setting of the v1 research is lost.

## What was measured

- The scenes split on top and in the low end, not in the mids: against the acoustic taraf the fusion records are 7-12 dB brighter at 5-15 kHz and 3-7.5 dB heavier at 50-80 Hz; `ro_fusion` matches `hiphop_2015` within 2 dB from 160 Hz up, with 1.5-8.5 dB less at 31.5-80 Hz (fewer 808 subs).
- Loudness follows the scene: Transylvanian proxy -15.1 (the genre `transylvania_strings` has since measured its own reference list: [../transylvania_strings/reference.md](../transylvania_strings/reference.md) "Catalogue measurements"), taraf -13.1, period recordings -13.6, fanfare -11.7, manele -11.0, fusion -10.9 LUFS (estimates from ReplayGain, ±1-2 dB).
- Dynamic complexity: fanfare 3.0, fusion 3.3, manele 3.4, taraf 3.7, period 4.9: as dynamic as pop masters, so the normal path.
- Not measured for any scene: true peak, PLR, LRA, width, the loudest section. AcousticBrainz is mono and ends in 2022: nothing here measures 2023-2026.
- Period recordings are band-limited by their technology: not a target. Tempo estimates do not separate the scenes.

Source: [R: reference.md "Mastering by subdivision"; MASTERING.md "Era targets"]. Method: `tools/refcurve.py catalogue` on MusicBrainz artists joined to AcousticBrainz (Bark bands relative to 510 Hz-2 kHz; loudness estimated from ReplayGain), 2026-11-25.

## The trap frame

Chart hip hop averages about -8.3 LUFS; -10.5 is an engine-limited choice (the true-peak guard stops gaining past about -9.5) and streaming normalises to -14. PLR of chart hits since 2010 is about 9.3 dB; the loudness range of the 2024 top-10 set is mostly 3.7-6.8 LU. Sessions 004-006 were mastered at -10.5 LUFS, -1.01 to -1.06 dBTP, laptop loss 1.8-2.1 dB, no warnings [R: engine/genres.json `trap`, `hiphop`; docs/HIPHOP.md "Configuration"; MASTERING.md; LESSONS.md].

## Rules

- **master.romanian.R1** [tool] The master layer names this genre and a strand of the table above, and its target, `eq`, loudness, true peak, `translate` and `mono_below` are that strand's, except overrides listed with a reason. *Check:* `master.settings_from_genre`. *Source:* the table above [R].
- **master.romanian.R2** [tool] Integrated loudness is the strand's value within 0.5 LU (default -10.5 LUFS); true peak at or below -1 dBTP for WAV and MP3. *Checks:* `master.lufs`, `master.true_peak`. *Source:* [R: engine/genres.json `hiphop`; MASTERING.md (Spotify asks for -1 dBTP)]; the tolerance is the shared hand-tuned value.
- **master.romanian.R3** [tool] For the default strand: PLR at least 8 dB and loudness range between 3 and 8 LU. For the measured folk strands the check reports and does not fail (no PLR or LRA was measured for them). *Checks:* `master.plr`, `master.lra`. *Source:* chart PLR about 9.3 dB since 2010 and LRA mostly 3.7-6.8 LU [R: HIPHOP.md "Configuration" (Țînț & Drăgulin 2025; iZotope 2024)]; both bounds are hand-tuned around those; warn.
- **master.romanian.R4** [tool] Laptop loss is at most 3 LU, the phone check passes, the low end is mono below 120 Hz, and width lies between -16 and -8.5 LU. *Checks:* `master.laptop_loss`, `phone.top_end`, `master.low_end_mono`, `master.width`. *Source:* sessions 004-006 measured 1.8-2.1 dB of laptop loss [R: LESSONS.md]; width as in [mix.md](mix.md); 3 LU is the shared hand-tuned limit.
- **master.romanian.R5** [guide] The folk targets are thin or stop-gap: follow them where the mix can, and report a gap; never carve a folk instrument to reach a borrowed curve. *Source:* master.general.R17 [R]; [R: reference.md, mastering section].
- **master.romanian.R6** [guide] Make the plain master of the default strand first and keep it as the fallback when a folk-strand master is tried. *Source:* [R: LESSONS.md remix pass ("make the remaster-only candidate first")].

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

- [R] docs/ROMANIAN.md in [reference.md](reference.md) (its mastering section, measured 2026-11-25); docs/MASTERING.md "Era targets" and the target tables; engine/genres.json `trap`, `hiphop`, `joc`; engine/targets.json; docs/HIPHOP.md "Configuration"; docs/LESSONS.md sessions 004-006 and the remix pass.
