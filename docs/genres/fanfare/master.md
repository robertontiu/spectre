# Fanfare: Master (genre config)

Adds to [docs/steps/master.md](../../steps/master.md). Measurements: [mix.md](mix.md) "What the records measure" and below; settings: engine/genres.json **`fanfare`** (the engine genre this v2 genre's `checks.json` names).

## Settings (engine/genres.json `fanfare.master`)

| Setting | Value | Basis |
|---|---|---|
| target curve | **`fanfare_band`** | [R S85] |
| loudness | **-12 LUFS** | measured median -12.2 est. LUFS (middle half -13.7 to -11.2) |
| true peak | -1 dBTP | the shared ceiling |
| `eq` | 0.5 | carried over from the former strand: one band's records stand for the genre, so the curve is followed at half strength; hand-tuned |
| `translate` | 0.3 | carried over; hand-tuned |
| `mono_below` | 120 Hz | carried over; hand-tuned |
| dynamics path | `normal` | dynamic complexity 3.2 (middle half 2.7 to 4.0), as dynamic as pop masters; the `keep` path is for the acoustic genres that measure 5 and more |

There is **one strand** (`null`). The genre has no `master_by_strand`.

**The curve `fanfare_band`** (77 tracks, 5 releases, 1998-2016; 12% of the files lossless; fit residual mean 0.65 dB), dB re 1 kHz: 31.5 Hz -25.5, 40 -17, 50 -8.5, 63 -1.5, 80 +2, 100 +2, 125 +0.5, 160 -0.5, 200 -0.5, 250 0, 315 0, 400 0, 500 0, 630 -1, 800 -0.5, 1k 0, 1.25k 0, 1.6k -1, 2k -1.5, 2.5k -2, 3.15k -3, 4k -5, 5k -8, 6.3k -10, 8k -11.5, 10k -14.5, 12.5k -18.5, 16k -22.5. The 31.5-40 Hz values rest on one Bark band and the smoothness term (about ±3 dB), 16 kHz on nine lossless files. Spread between tracks: 2-3 dB at 400 Hz-2 kHz, 4-6 dB at 40-250 Hz, 5-8 dB from 3 kHz up [R S85].

**The collaborations are left out.** Against the band's own albums the records with guests are 3-3.5 dB brighter from 5 kHz up and 1.5-2 dB fuller at 100-250 Hz; the urban hybrid (brass with violins, accordion and a kit) is 3.5-8 dB brighter from 5 kHz up and 2.3 dB louder (-9.9 est. LUFS) [R S23]. The former proxy `ro_fanfare` (all of the band's recordings, collaborations included; engine/genres.json keeps it as the v1 alias `joc --strand fanfare`, which masters as this genre) lies within 1.5 dB of `fanfare_band` from 32 Hz to 15.5 kHz, so a track mastered either way meets the same target within the limiter's tolerance.

## Rules

- **master.fanfare.R1** [tool] The master uses the genre's settings: target `fanfare_band`, -12 LUFS, -1 dBTP, `eq` 0.5; a loudness override stays between -13.5 and -11 and carries its reason. *Check:* `master.settings_from_genre`, `master.lufs`. *Source:* the measured median and middle half [R S14].
- **master.fanfare.R2** [guide] A top end under the curve above 5 kHz is not a fault by itself: the records spread 5-8 dB there. Do not raise `eq` to close it; look at the reeds' and trumpets' tone in Palette first. *Source:* the per-band spread [R S14]; master.general.R17.
- **master.fanfare.R3** [guide] If the master seems to need much more top and more level, the brief is probably asking for the amplified urban band (3.5-8 dB brighter above 5 kHz, 2.3 dB louder), which is another genre. *Source:* [R S23].
- **master.fanfare.R4** [guide] The band is loud from the first strain; the form's rise is in the band's density. Read the contour check, and accept a small loudness range. *Source:* dynamic complexity 3.2 [R].

## Rule room

**Fixed 100% / free 0%.** The shared value: the settings are the genre's.

## Shared rules, configured

| Rule | Value here | Source |
|---|---|---|
| master.general.R1 | the table above; engine genre `fanfare`; no strand | measured |
| master.general.R2 | -12 LUFS ± 0.5 | measured median |
| master.general.R3 | -1 dBTP | shared |
| master.general.R4, top-end deviation | `warn` at 4 dB over 1-16 kHz (shared: 2 dB) | the set spreads 5-8 dB from 3 kHz up; hand-tuned |
| master.general.R5, LRA | 3-10 LU | unmeasured for the genre; hand-tuned around a steady, loud band |
| master.general.R5, PLR | at least 8 dB | unmeasured; hand-tuned |
| master.general.R7 | mono below 120 Hz | hand-tuned |
| master.general.R9, width | side minus mid -16 to -8 LU | unmeasured; hand-tuned |
| master.general.R13 | no strand to choose; a brief that names a kit or keyboards is flagged in Brief, not solved here | brief.fanfare.R4 |

## Checks needed

| Check id | What it measures | Value here | Threshold source | Rules |
|---|---|---|---|---|
| `master.settings_from_genre` | settings against engine/genres.json `fanfare`; an override needs its reason | error | [R S86] | R1 |
| `master.lufs` | integrated loudness | -12 ± 0.5 LU; error | measured | R1; master.general.R2 |
| `spectrum.target_dev` | top-end deviation from `fanfare_band` | at most 4 dB at 1-16 kHz; warn | measured spread; hand-tuned | master.general.R4 |
| `master.lra` | loudness range | 3-10 LU; warn | hand-tuned | master.general.R5 |
| `master.plr` | PLR | at least 8 dB; warn | hand-tuned | master.general.R5 |
| `master.width` | side minus mid | -16 to -8 LU; warn | hand-tuned | master.general.R9 |
| `master.true_peak`, `master.eq_at_limit`, `master.contour_delta`, `master.low_end_mono`, `phone.top_end`, `master.laptop_loss`, `master.head_tail`, `master.limiter_gr` | as shared | shared | shared | master.general |

