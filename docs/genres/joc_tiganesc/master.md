# Joc țigănesc: Master (genre config)

Adds to [docs/steps/master.md](../../steps/master.md). The settings live in engine/genres.json under the engine key **`joc`** (this genre's id in v2 is `joc_tiganesc`).

## Settings per strand (engine/genres.json `joc.master`, `master_by_strand`)

| `strand` | Target curve | LUFS | TP | `eq` | Basis |
|---|---|---|---|---|---|
| `taraf` (default, `null`) | `joc_taraf` (103 Taraf de Haïdouks recordings, releases 1993-2015) | **-13** | -1 | 0.4 | measured median -13.1 (middle half -15.5 to -12.1); -12 at most for a dance-floor version |
| `wedding_band` | `ro_fusion` | -11 | -1 | 0.5 | no wedding recordings measured; the nearest measured amplified band |
| `manele` | `ro_fusion` | -11 | -1 | 0.5 | 14 recordings (thin) agree within 1-3 dB; with an 808 beat use the host genre |
| `fusion` | `ro_fusion` | -11 | -1 | 0.6 | 138 recordings, 6 artists, 1997-2022 |
| (`fanfare`) | the genre `fanfare` (`fanfare_band`) | -12 | -1 | 0.5 | [R S79]; [R S80] |
| (`transylvania_strings`) | the genre `transylvania_strings` | -16.5 | -1 | 0.3 | [R S81]; [R S82] |
| `acoustic_unmeasured` | `joc_taraf` | -14 | -1 | 0.3 | no data; hand-tuned lighter and quieter |
| `urban_period` | `joc_taraf` | -13.5 | -1 | 0.3 | period recordings are not a target |

`translate` 0.3 and `mono_below` 120 in every strand. **Dynamics path `normal` in every strand**: the taraf measures dynamic complexity 3.7, the fanfare 3.0, fusion 3.3, as dynamic as pop masters [R S9].

**Why -13, not the folk range's -11.** Folk masters run -14 to -10 LUFS (-10 for full commercial arrangements, sparse ones quieter; acoustic records are often left near -16 because they "live on dynamics"); streaming normalizes to -14 (Spotify) and -16 (Apple); chart pop averages -8.3 [R S83]. The measured taraf sits at -13.1, so -11 would be louder than three quarters of its records: research decides. A published master made with the earlier settings (the borrowed `rock` curve, -11, `eq` 0.7) is reproduced by `master --published`.

**What the curve stands on** [R S74] (Bark bands, medians, dB relative to each track's level at 510 Hz-2 kHz; 100 Taraf de Haïdouks recordings against the broad `folk`/`balkan` tags, a brass band, a modern amplified band and the pop-rock curve):

| Band (Hz) | `folk` tags 2010-14 | Taraf de Haïdouks | Fanfare Ciocărlia | Mahala Raï Banda | `rock` curve |
|---|---|---|---|---|---|
| 32-97 | +5.6 | +7.9 | +7.9 | +9.7 | +6.2 |
| 97-140 | +4.5 | +5.8 | +4.9 | +6.3 | +9.1 |
| 140-183 | +3.8 | +2.4 | +2.4 | +3.9 | +8.2 |
| 183-291 | +7.5 | +5.2 | +5.6 | +6.0 | +9.2 |
| 5300-6400 | -11.8 | -11.8 | -8.3 | -5.7 | -7.3 |
| 7700-9500 | -11.9 | -17.7 | -10.3 | -6.9 | -9.8 |
| 9500-12000 | -13.8 | -20.3 | -12.6 | -9.1 | -12.3 |
| 12000-15500 | -17.9 | -20.8 | -16.2 | -10.9 | -16.6 |

- An acoustic string band is leaner in the low mids and much darker on top than pop rock: `rock` asks for 3-6 dB more at 97-291 Hz and 4.5-8 dB more at 5.3-12 kHz than the taraf has. Against the amplified band the same curve is 1.5-6 dB too dark: the two lăutar worlds are 9-11 dB apart above 7.7 kHz.
- `joc_taraf` against `rock`: +2 to +4 dB at 40-80 Hz, -4 to -5 dB at 125-250 Hz, -3 to -7 dB from 4 kHz up. The fitted curve (dB re 1 kHz): 31.5 Hz -16.5, 40 -12, 50 -6, 63 -0.5, 80 +3, 100 +4, 125 +2, 160 +0.5, 200 0, 250 +1.5, 315 +1.5, 400 +2, 500 +2, 630 +2, 800 +1.5, 1k 0, 1.25k -1, 1.6k -1.5, 2k -3, 2.5k -4, 3.15k -6, 4k -8.5, 5k -11, 6.3k -13.5, 8k -17.5, 10k -20.5, 12.5k -21.5, 16k -28.5. The set spreads 8-11 dB (middle half) above 6.4 kHz, hence the light `eq`.
- Among published genre averages, folk has the lowest spectral centroid (603 Hz): a "natural top-end decay" [R S84]. That folk average curve was never extracted; `joc_taraf` stands on one band.

## Shared rules, configured

| Rule | Value here | Source |
|---|---|---|
| master.general.R1 | the table above; genre key `joc` | [R] |
| master.general.R3, ceiling | -1 dBTP (MP3 adds about 0.5 dB) | [R S52] |
| master.general.R4, top-end deviation | `warn` at 6 dB above 6.4 kHz for `taraf` (2 dB elsewhere, as shared) | the set spreads 8-11 dB above 6.4 kHz; one band's records stand for the genre, hence the light `eq` [R] |
| master.general.R5, LRA | at least 6 LU | "a loudness range of at least 6 LU"; folk "never resorts to a highly compressed and dense sound" [R S83] |
| master.general.R5, PLR | at least 10 dB | no measured PLR for the genre; hand-tuned |
| master.general.R7 | mono below 120 Hz | [R] |
| master.general.R9, width | side minus mid at most -8.5 LU | [R S85] |
| master.general.R13 | a brief with no strand takes `taraf`; an amplified wedding band must be named in the brief | "it stands for the acoustic taraf; a brief that means today's amplified wedding band should say so" [R] |

## Rules

- **master.joc_tiganesc.R1** [tool] For strand `taraf` the integrated loudness target is -13 LUFS, or between -13 and -12 with an override whose reason names a dance-floor version; never louder. *Check:* `master.settings_from_genre`, `master.lufs`. *Source:* [R S86].
- **master.joc_tiganesc.R2** [guide] The engine cannot target a loudness range: the arc (a quieter opening, the climax loudest) has to be in the arrangement and survive the limiter. Read the report's LRA and the contour check. *Source:* [R S84].
- **master.joc_tiganesc.R3** [guide] A top end under the curve is the dry band. Do not raise `eq` to close it. *Source:* [R S13]; master.general.R17.
- **master.joc_tiganesc.R4** [guide] The two lăutar worlds are 9-11 dB apart above 7.7 kHz (the acoustic taraf against a modern amplified band). If the master seems to need a much brighter target, the brief's strand is probably the question, not the EQ. *Source:* [R S74].

## Rule room

**Fixed 100% / free 0%**, as shared (tested). Fixed: the strand's settings, the loudness ceiling of strand `taraf`. Free: nothing by design; an override needs a measured reason (master.general.R14).

## Checks needed

| Check id | What it measures | Default here | Threshold source | Rules |
|---|---|---|---|---|
| `master.settings_from_genre` | settings against genres.json `joc` and the strand; a loudness override for `taraf` only within -13 to -12 and with a reason | error | [R S9, S86] | R1 |
| `master.lufs` | per strand: -13, -11, -12, -16.5, -14, -13.5 | ±0.5 LU; error | table above | R1; master.general.R2 |
| `master.true_peak` | -1 dBTP | error | [R S52] | master.general.R3 |
| `spectrum.target_dev` | top-end deviation | at most 2 dB at 1-6.4 kHz; 6 dB above (`taraf`); warn | [R S74]; hand-tuned | master.general.R4 |
| `master.lra` | loudness range | at least 6 LU; warn | [R S87] | master.general.R5 |
| `master.plr` | PLR | at least 10 dB; warn | hand-tuned | master.general.R5 |
| `master.width` | side minus mid | at most -8.5 LU; warn | [R S52]; hand-tuned | master.general.R9 |
| `master.eq_at_limit`, `master.contour_delta`, `master.low_end_mono`, `phone.top_end`, `master.laptop_loss`, `master.head_tail`, `master.limiter_gr` | as shared | shared | shared | master.general |

