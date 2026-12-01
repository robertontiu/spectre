# Fanfare: Master (genre config)

Adds to [docs/steps/master.md](../../steps/master.md). Measurements and the curve: [reference.md](reference.md) section 4; settings: engine/genres.json **`fanfare`** (the engine genre this v2 genre's `checks.json` names).

## Settings (engine/genres.json `fanfare.master`)

| Setting | Value | Basis |
|---|---|---|
| target curve | **`fanfare_band`** | measured: 77 tracks of Fanfare Ciocărlia's five own albums, 1998-2016 (data/catalogue_references.json `albums.fanfare`, strand `band`) |
| loudness | **-12 LUFS** | measured median -12.2 est. LUFS (middle half -13.7 to -11.2) |
| true peak | -1 dBTP | the shared ceiling |
| `eq` | 0.5 | carried over from the former strand: one band's records stand for the genre, so the curve is followed at half strength; hand-tuned |
| `translate` | 0.3 | carried over; hand-tuned |
| `mono_below` | 120 Hz | carried over; hand-tuned |
| dynamics path | `normal` | dynamic complexity 3.2 (middle half 2.7 to 4.0), as dynamic as pop masters; the `keep` path is for the acoustic genres that measure 5 and more |

There is **one strand** (`null`). The genre has no `master_by_strand`.

History, so old notes resolve: until 2026-12-01 a fanfare brief was mastered as `--genre joc --strand fanfare` (target `ro_fanfare`, -12 LUFS, `eq` 0.5; measured 2026-11-25 on 105 recordings credited to the band, collaborations included). That entry stays in engine/genres.json for v1 as an alias that masters as this genre (target `fanfare_band` since 2026-12-01). `fanfare_band` and `ro_fanfare` agree within 1.5 dB from 32 Hz to 15.5 kHz, so a track mastered either way meets the same target within the limiter's tolerance.

## Rules

- **master.fanfare.R1** [tool] The master uses the genre's settings: target `fanfare_band`, -12 LUFS, -1 dBTP, `eq` 0.5; a loudness override stays between -13.5 and -11 and carries its reason. *Check:* `master.settings_from_genre`, `master.lufs`. *Source:* the measured median and middle half [R: reference.md section 4].
- **master.fanfare.R2** [guide] A top end under the curve above 5 kHz is not a fault by itself: the records spread 5-8 dB there. Do not raise `eq` to close it; look at the reeds' and trumpets' tone in Palette first. *Source:* the per-band spread [R: reference.md section 4]; master.general.R17.
- **master.fanfare.R3** [guide] If the master seems to need much more top and more level, the brief is probably asking for the amplified urban band (3.5-8 dB brighter above 5 kHz, 2.3 dB louder), which is another genre. *Source:* reference.md section 4, finding 2 [R].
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
| `master.settings_from_genre` | settings against engine/genres.json `fanfare`; an override needs its reason | error | genres.json | R1 |
| `master.lufs` | integrated loudness | -12 ± 0.5 LU; error | measured | R1; master.general.R2 |
| `spectrum.target_dev` | top-end deviation from `fanfare_band` | at most 4 dB at 1-16 kHz; warn | measured spread; hand-tuned | master.general.R4 |
| `master.lra` | loudness range | 3-10 LU; warn | hand-tuned | master.general.R5 |
| `master.plr` | PLR | at least 8 dB; warn | hand-tuned | master.general.R5 |
| `master.width` | side minus mid | -16 to -8 LU; warn | hand-tuned | master.general.R9 |
| `master.true_peak`, `master.eq_at_limit`, `master.contour_delta`, `master.low_end_mono`, `phone.top_end`, `master.laptop_loss`, `master.head_tail`, `master.limiter_gr` | as shared | shared | shared | master.general |

## Sources

[R] reference.md section 4; engine/genres.json (`fanfare`; `joc.master_by_strand.fanfare` for the history); engine/targets.json (`fanfare_band`, `ro_fanfare`); docs/MASTERING.md "Era targets" (method).
