# Joc țigănesc: Master (genre config)

Adds to [docs/steps/master.md](../../steps/master.md). Measurements, curves and reasoning: [reference/mix-and-master.md](reference/mix-and-master.md) (Configuration, "The mastering decision", "Era assessment", "Master settings per scene"); curves and provenance also in [docs/MASTERING.md](../../MASTERING.md) "Era targets" and engine/genres.json under the v1 key **`joc`** (unchanged; this genre's id in v2 is `joc_tiganesc`).

## Settings per strand (engine/genres.json `joc.master`, `master_by_strand`)

| `strand` | Target curve | LUFS | TP | `eq` | Basis |
|---|---|---|---|---|---|
| `taraf` (default, `null`) | `joc_taraf` (103 Taraf de Haïdouks recordings, releases 1993-2015) | **-13** | -1 | 0.4 | measured median -13.1 (middle half -15.5 to -12.1); -12 at most for a dance-floor version |
| `wedding_band` | `ro_fusion` | -11 | -1 | 0.5 | no wedding recordings measured; the nearest measured amplified band |
| `manele` | `ro_fusion` | -11 | -1 | 0.5 | 14 recordings (thin) agree within 1-3 dB; with an 808 beat use the host genre |
| `fusion` | `ro_fusion` | -11 | -1 | 0.6 | 138 recordings, 6 artists, 1997-2022 |
| (`fanfare`) | the genre `fanfare` (`fanfare_band`) | -12 | -1 | 0.5 | not a strand of this genre since 2026-12-01: [../fanfare/master.md](../fanfare/master.md); the v1 name stays in engine/genres.json as an alias that masters as that genre (until then `ro_fanfare`, 105 recordings of one band) |
| (`transylvania_strings`) | the genre `transylvania_strings` | -16.5 | -1 | 0.3 | not a strand of this genre since 2026-12-01: [../transylvania_strings/master.md](../transylvania_strings/master.md); the v1 name stays as an alias that masters as that genre (until then the interim proxy `ro_transylvania_revival`) |
| `acoustic_unmeasured` | `joc_taraf` | -14 | -1 | 0.3 | no data; hand-tuned lighter and quieter |
| `urban_period` | `joc_taraf` | -13.5 | -1 | 0.3 | period recordings are not a target |

`translate` 0.3 and `mono_below` 120 in every strand. **Dynamics path `normal` in every strand**: the taraf measures dynamic complexity 3.7, the fanfare 3.0, fusion 3.3, as dynamic as pop masters (genres.json note; docs/ROMANIAN.md) [R].

History, kept so old scorecards resolve: the first release of 010 used the borrowed `rock` curve at -11 LUFS with `eq` 0.7 (`master --published` reproduces it); `joc_taraf` replaced it on 2026-11-25 and the loudness moved to -13 on 2026-11-26 (the owner's decision following the research; 010 was remastered at -13). The -11 had been "a choice inside a sourced range" (folk masters -14 to -10 [R: Sage Audio]); the measured taraf sits lower, and research decides. The folk curve of Pestana et al. 2013 (Fig. 5) was never extracted.

## Shared rules, configured

| Rule | Value here | Source |
|---|---|---|
| master.general.R1 | the table above; genre key `joc` | [R] |
| master.general.R3, ceiling | -1 dBTP (MP3 adds about 0.5 dB) | [R: Configuration] |
| master.general.R4, top-end deviation | `warn` at 6 dB above 6.4 kHz for `taraf` (2 dB elsewhere, as shared) | the set spreads 8-11 dB above 6.4 kHz; one band's records stand for the genre, hence the light `eq` [R] |
| master.general.R5, LRA | at least 6 LU | "a loudness range of at least 6 LU"; folk "never resorts to a highly compressed and dense sound" [R: Sage Audio] |
| master.general.R5, PLR | at least 10 dB | no measured PLR for the genre; hand-tuned |
| master.general.R7 | mono below 120 Hz | [R] |
| master.general.R9, width | side minus mid at most -8.5 LU | as [mix.md](mix.md) |
| master.general.R13 | a brief with no strand takes `taraf`; an amplified wedding band must be named in the brief | "it stands for the acoustic taraf; a brief that means today's amplified wedding band should say so" [R] |

## Rules

- **master.joc_tiganesc.R1** [tool] For strand `taraf` the integrated loudness target is -13 LUFS, or between -13 and -12 with an override whose reason names a dance-floor version; never louder. *Check:* `master.settings_from_genre`, `master.lufs`. *Source:* "-13 for an acoustic taraf brief, -12 at most for a dance-floor version" [R: "Master settings per scene"].
- **master.joc_tiganesc.R2** [guide] The engine cannot target a loudness range: the arc (a quieter opening, the climax loudest) has to be in the arrangement and survive the limiter. Read the report's LRA and the contour check. *Source:* [R: "The mastering decision"].
- **master.joc_tiganesc.R3** [guide] A top end under the curve is the dry band. Do not raise `eq` to close it. *Source:* [R: LESSONS.md, 010]; master.general.R17.
- **master.joc_tiganesc.R4** [guide] The two lăutar worlds are 9-11 dB apart above 7.7 kHz (the acoustic taraf against a modern amplified band). If the master seems to need a much brighter target, the brief's strand is probably the question, not the EQ. *Source:* [R: "Era assessment"].

## Rule room

**Fixed 100% / free 0%**, as shared (tested). Fixed: the strand's settings, the loudness ceiling of strand `taraf`. Free: nothing by design; an override needs a measured reason (master.general.R14). First value; derivation of the shared values: [control-run1-analysis.md](../../v2/control-run1-analysis.md).

## Checks needed

| Check id | What it measures | Default here | Threshold source | Rules |
|---|---|---|---|---|
| `master.settings_from_genre` | settings against genres.json `joc` and the strand; a loudness override for `taraf` only within -13 to -12 and with a reason | error | genres.json; reference | R1 |
| `master.lufs` | per strand: -13, -11, -12, -16.5, -14, -13.5 | ±0.5 LU; error | table above | R1; master.general.R2 |
| `master.true_peak` | -1 dBTP | error | reference | master.general.R3 |
| `spectrum.target_dev` | top-end deviation | at most 2 dB at 1-6.4 kHz; 6 dB above (`taraf`); warn | reference; hand-tuned | master.general.R4 |
| `master.lra` | loudness range | at least 6 LU; warn | Sage Audio via reference | master.general.R5 |
| `master.plr` | PLR | at least 10 dB; warn | hand-tuned | master.general.R5 |
| `master.width` | side minus mid | at most -8.5 LU; warn | reference; hand-tuned | master.general.R9 |
| `master.eq_at_limit`, `master.contour_delta`, `master.low_end_mono`, `phone.top_end`, `master.laptop_loss`, `master.head_tail`, `master.limiter_gr` | as shared | shared | shared | master.general |

## Sources

[R] reference/mix-and-master.md; docs/MASTERING.md "Era targets"; engine/genres.json (`joc`); docs/ROMANIAN.md "Mastering by subdivision" (cited by the v1 doc, not carried here: it belongs to the `romanian` genre's conversion); docs/LESSONS.md (010).
