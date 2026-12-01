# jazz_bigband: Master

Genre config for [docs/steps/master.md](../../steps/master.md). Read that doc whole first. The measured records of this genre are louder and a little less dynamic than combo records, but still well above pop dynamics, so the master keeps the dynamic path.

## Settings

Today: `studio.py master vNNN --genre jazz --strand bigband` (or `xmas`) in engine/genres.json. Carried from JAZZ.md "Mastering per strand" and MASTERING.md [R].

| Brief `strand` | Target curve | LUFS | True peak | Dynamics | `eq` | `translate` | Mono below | Label |
|---|---|---|---|---|---|---|---|---|
| `null` (v1 strand B) | **`jazz_bigband`** | **-12** | -1 dBTP | `keep` | 0.4 | 0.2 | 80 Hz | curve and loudness measured; -12, `eq`, `translate`, the mono point hand-tuned |
| `xmas` (v1 strand C) | `jazz_bigband` | -12 | -1 | `keep` | 0.4 | 0.2 | 80 Hz | measured -12.2 est. LUFS (middle half -13.8 to -10.7); B and C were measured together |

What was measured [R: JAZZ.md "Catalogue measurements"; method: MusicBrainz releases, AcousticBrainz low-level data, `tools/catalogue_stats.py`, `tools/refcurve.py`, 2026-11-28; est. LUFS = -23.7 - ReplayGain, ±1-2 dB]:
- **Loudness:** big band / crooner median est. **-11.8 LUFS** (middle half -16.2 to -9.9); Christmas -12.2 (-13.8 to -10.7); the pooled `jazz_bigband` set -12.0 (-14.7 to -10.1) (MASTERING.md "Era targets"). The spread by album is wide: -8.8 (*To Be Loved*) to -17.9 (*Nobody but Me*) and -16.1 (*Nat King Cole & Me*). The crooner revival mastered near pop levels (-9 to -10 on *Christmas* 2011).
- **Dynamics:** dynamic complexity median 5.2 (middle half 4.1-6.0); Christmas 5.5 (4.7-6.6). Bublé's records are the least dynamic of the whole jazz set (4.1-4.7). All are above the 3.3-4.8 of pop-dynamic strands, which is why `dynamics` is `keep`.
- **How loudness is reached:** "more bus compression and a limiter" than a combo record (hand-tuned reading in JAZZ.md).
- **Tonal balance** (`jazz_bigband`: 11 albums, 145 tracks, 2003-2020; dB re 1 kHz; fit residual at most 1.1 dB):

| band (Hz) | 31.5 | 50 | 63 | 80 | 100 | 125 | 200 | 315 | 500 | 800 | 1k | 1.6k | 2.5k | 4k | 6.3k | 10k | 16k |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `jazz_bigband` | -15.5 | -4.5 | -1 | +0.5 | 0 | -1 | 0 | +1.5 | +2.5 | +1.5 | 0 | -2 | -5.5 | -9.5 | -12 | -15.5 | -23.5 |
| `jazz_combo`, for comparison | -21 | -7 | -1 | +2 | +2.5 | +1 | -0.5 | +1.5 | +1.5 | +1 | 0 | -3.5 | -7 | -12.5 | -15.5 | -16.5 | -24.5 |

  Against the combo: 2 dB less at 80-100 Hz, 1 dB more at 400-800 Hz (the horns), 2-3.5 dB brighter at 3-6 kHz.
- AcousticBrainz has no true-peak, LRA or stereo data. **None of these settings has been tested in the engine: no big-band master of ours exists.**
- Streaming normalises to -14 (Spotify, YouTube), -16 (Apple), -15 (Deezer): a -12 master is turned down 2 dB on the first two. The level is the genre's measured median, not a streaming optimum; a -14 master with the same curve is an allowed override.

**Caution about the curve.** The pooled set mixes five big-band or crooner albums with six Christmas albums, some of them combo-sized (Krall, Elling, Cullum). It is a blend, and all of it is vocal. A purely instrumental big band may sit brighter and fuller in the mids [I].

**The 31.5 Hz band.** In the combo, the master EQ's 31.5 Hz band sat at its +4 dB limit in 4 of 4 control masters because the target has energy where no instrument plays (control-run1-analysis.md 4, 8) [R]. This target has more there (-15.5 against -21) and the band's lowest notes are the same (the bass's E1 at 41 Hz). The same setting is applied by inference: the at-limit test and the deviation test count from 40 Hz up. Untested here.

## Rules

- **master.jazz_bigband.R1** [tool] The master uses the settings row: target `jazz_bigband`, -12 LUFS, -1 dBTP, `dynamics` keep, `eq` 0.4, `translate` 0.2, mono below 80 Hz. A level between -16 and -10 with a reason from the brief is an allowed override; the dynamics path is not overridable. *Check:* `master.settings_from_genre` (the row, overrides with a reason); `master.locked_settings` (the strand's row, the level range, dynamics not overridable). *Source:* JAZZ.md "Mastering per strand" (measured curve and loudness; hand-tuned level) [R].
- **master.jazz_bigband.R2** [tool] The dynamics are kept: PLR at least 9 dB and loudness range between 4 and 10 LU. *Checks:* `master.plr`, `master.lra`. *Source:* the catalogue's dynamic complexity (5.2, a loose proxy) [R]; our combo masters at -14 measured PLR 13.0 and LRA 5.2-6.8 [R]; a master 2 dB louder gives up about 2 dB of PLR [I]. Both floors are hand-tuned and untested.
- **master.jazz_bigband.R3** [tool] The limiter's largest gain reduction is at most 7 dB. *Check:* `master.limiter_gr`. *Source:* the shared `keep` value; combo masters were clean at 2.5-4.1 dB and faulty at 7.2 and 9.1 [R]; a big band's ensemble hits will ask more of it [I]. Untested.
- **master.jazz_bigband.R4** [tool] The high point is still the loudest section on the master, and the valley before it is still at least 3 LU under it. *Check:* `form.energy_curve`, run on the master. *Source:* control-run1-analysis.md 2, 8 (the combo master narrowed the span by up to 1.3 LU) [R]; [form.md](form.md) R4.
- **master.jazz_bigband.R5** [judge] An EQ cut of 6 dB or more in the report is traced: the ledger names the section and stems it comes from and either a queued Mix request or the reason it stays. *Source:* session 027 (combo: an untraced -8.7 dB cut) [R]; master.general.R12.
- **master.jazz_bigband.R6** [guide] The first master of this genre is a measurement: record PLR, LRA, limiter and laptop loss in the ledger so the floors above can be set from a real track. *Source:* AGENTS.md rules 9 and 10 [R].
- **master.jazz_bigband.R7** [guide] Do not chase the crooner records' -9: that loudness came with the least dynamics of the whole set. *Source:* JAZZ.md "Dynamics" [R].

## Rule room

**Fixed 100% / free 0%.** The shared value.

## Shared rules, configured

| Rule | This genre's value | Source |
|---|---|---|
| master.general.R3 | -1 dBTP | JAZZ.md [R] |
| master.general.R4 | at-limit and deviation tests from 40 Hz up | combo control runs [R]; applied by inference |
| master.general.R5 | PLR at least 9; LRA 4-10 LU | R2 above |
| master.general.R7 | mono below 80 Hz | JAZZ.md [R] |
| master.general.R9 | as [mix.md](mix.md): -14 to -6 LU; `warn` | hand-tuned |
| master.general.R13 | strands `null`, `xmas`; `keep` always | above |

## Checks needed

| Check id | What it measures | Value here | Threshold source | Rules |
|---|---|---|---|---|
| `master.settings_from_genre` | the settings row; overrides with reasons | error | JAZZ.md | R1 |
| `master.locked_settings` | release strand `bigband` (or `xmas`); `dynamics` keep whatever the overrides say; level -16 to -10 | error | JAZZ.md; hand-tuned | R1 |
| `master.lufs` | integrated loudness | -12 ±0.5 LU; error | measured median; hand-tuned level | R1 |
| `master.plr`, `master.lra` | report | at least 9 dB; 4-10 LU; warn | hand-tuned; untested | R2 |
| `master.limiter_gr` | largest gain reduction | at most 7 dB; warn | shared; untested | R3 |
| `form.energy_curve` (on the master) | the high point loudest; the valley's margin | order kept; at least 3 LU; warn | combo control runs | R4 |
| `master.true_peak`, `master.eq_at_limit`, `spectrum.target_dev`, `master.contour_delta`, `master.low_end_mono`, `phone.top_end`, `master.laptop_loss`, `master.width`, `master.head_tail` | as shared, with the values above | see above | shared | shared R3, R4, R6-R10 |

## Sources

- [R] docs/JAZZ.md "Configuration", "Catalogue measurements", "Mastering per strand"; docs/MASTERING.md (genre table; "Era targets" row `jazz_bigband`); engine/genres.json `jazz.master_by_strand`; docs/v2/control-run1-analysis.md 2, 4, 8; sessions 022-027 (combo masters).
