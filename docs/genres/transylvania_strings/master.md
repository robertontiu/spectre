# Transylvanian string band: Master (genre config)

Adds to [docs/steps/master.md](../../steps/master.md). Curves also in engine/targets.json and engine/genres.json under the key **`transylvania_strings`**.

## Settings (engine/genres.json `transylvania_strings.master`)

| `strand` | Target curve | LUFS | TP | `eq` | `translate` | mono below | Basis |
|---|---|---|---|---|---|---|---|
| `village` (default) and `revival` | `transylvania_strings` (38 tracks of four albums by two dance-house revival bands, first released 1986-1997) | **-16.5** | -1 | 0.3 | 0.3 | 120 Hz | see below |

Dynamics path `normal` (dynamic complexity 3.5, middle half 3.0 to 4.6: as a pop master).

**What the target is, and is not.** The catalogue (MusicBrainz joined to AcousticBrainz, which closed in 2022) holds **no** recording of a village band of this tradition: of 142 tracks on the ten village and field releases checked, none has data. What it holds are dance-house revival bands from Hungary. So the target is still a proxy in kind. It replaces the interim proxy `ro_transylvania_revival` (two artists' whole catalogues, 69 tracks), which mixed in a cimbalom band that is not this ensemble (23 of the 69 tracks, 2.4 to 4.4 dB heavier at 32-97 Hz than the string band's 46). The new curve lies within 2.2 dB of the old set's medians in every band from 32 Hz to 15.5 kHz. Four village-band tracks on a mixed compilation (two bands, 1997) could be measured as a cross-check: they are 2 to 5 dB darker from 3.7 kHz up, 3.5 to 4 dB fuller at 183-398 Hz, and louder (-13.3 est. LUFS). Four tracks do not make a target; they say which way a village record leans.

**The curve.** The target `transylvania_strings`, dB re 1 kHz: 50 Hz -9.5, 63 -3.5, 80 +0.5, 100 +2, 125 +1, 160 -0.5, 250 +1, 400 +3, 500 +3, 800 +1, 1.6 kHz -2, 2.5 k -4, 4 k -6, 5 k -9, 6.3 k -12, 8 k -14.5, 10 k -17.5, 12.5 k -23 (fit residual at most 1.2 dB; 31.5-40 Hz and 16 kHz rest on the smoothness term) [R S55]. The measured revival set: 38 tracks, est. LUFS -16.5 (middle half -17.7 to -15.2), dynamic complexity 3.5 (3.0 to 4.6), minor keys 8 of 38, no lossless file. Its tempo estimates (median 131, middle half 110 to 152) cannot tell a dance from its double-time reading and set no threshold [R S55].

**Loudness.** -16.5 LUFS, the median of the measured revival albums (middle half -17.7 to -15.2; releases of 1986-1997, quiet by today's practice): the owner's decision, following the measurement. The four village tracks measure -13.3 and the old proxy -15.1; every estimate is ±1-2 dB. A village-strand master louder than -16.5 is an override with a reason that names a measurement (master.general.R14).

## Shared rules, configured

| Rule | Value here | Source |
|---|---|---|
| master.general.R1 | the table above; genre key `transylvania_strings` | [R S59] |
| master.general.R3, ceiling | -1 dBTP | hand-tuned; unmeasured (the catalogue has no true peak) |
| master.general.R4, `spectrum.target_dev` | counted from 40 Hz; a top-end deficit up to 6 dB above 5 kHz is a warning only | the set has no lossless file (16 kHz rests on the smoothness term) and the village tracks are darker than the curve |
| master.general.R4, `master.eq_at_limit` | counted from 40 Hz | 31.5-40 Hz rest on the smoothness term |
| master.general.R5, LRA | at least 4 LU; warn | hand-tuned; [R S60] |
| master.general.R5, PLR | at least 10 dB; warn | hand-tuned; unmeasured |
| master.general.R7 | mono below 120 Hz | copied; unmeasured |
| master.general.R9, `master.width` | side minus mid -20 to -8 LU; warn | hand-tuned; unmeasured |
| master.general.R13 | a brief with no strand takes `village`; both strands share the settings | the table |

## Rules

- **master.transylvania_strings.R1** [tool] The master takes its settings from the genre `transylvania_strings`: target `transylvania_strings`, -16.5 LUFS, -1 dBTP, `eq` 0.3. A louder or quieter target is an override with a reason that names a measurement (master.general.R14). *Check:* `master.settings_from_genre`, `master.lufs`. *Source:* the table above; [R S59].
- **master.transylvania_strings.R2** [guide] Keep `eq` light. The curve stands for the revival bands' records; pulling a dry village mix hard toward it brightens the fiddle's noise. A top end under the curve is the band. *Source:* the village cross-check; master.general.R17.
- **master.transylvania_strings.R3** [guide] The form's rise is tempo, and a limiter cannot add it: if the fastest dance does not read as the peak, the answer is in Form or Performance. *Source:* [R S61]; master.general.R6.

## Rule room

**Fixed 100% / free 0%.** The shared value.

## Checks needed

| Check id | What it measures | Default here | Threshold source | Rules |
|---|---|---|---|---|
| `master.settings_from_genre` | settings against genres.json `transylvania_strings` | error | [R S59] | R1; master.general.R1 |
| `master.lufs` | -16.5 LUFS | ±0.5 LU; error | the table | R1; master.general.R2 |
| `master.true_peak` | -1 dBTP | error | copied | master.general.R3 |
| `spectrum.target_dev` | deviation from the target from 40 Hz; top-end deficit to 6 dB | warn | hand-tuned | master.general.R4 |
| `master.eq_at_limit` | no EQ band at its limit, from 40 Hz | error | [R S62] | master.general.R4 |
| `master.lra` | loudness range | at least 4 LU; warn | hand-tuned | master.general.R5 |
| `master.plr` | PLR | at least 10 dB; warn | hand-tuned | master.general.R5 |
| `master.width` | side minus mid | -20 to -8 LU; warn | hand-tuned | master.general.R9 |
| `master.contour_delta`, `master.low_end_mono`, `phone.top_end`, `master.laptop_loss`, `master.head_tail`, `master.limiter_gr` | as shared | shared | shared | master.general |

