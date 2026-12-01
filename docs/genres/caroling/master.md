# Caroling: Master (genre config)

Adds to [docs/steps/master.md](../../steps/master.md). All measurements, curves, per-album numbers and the reasoning: [reference/strands-and-masters.md](reference/strands-and-masters.md); curves and provenance also in [docs/MASTERING.md](../../MASTERING.md) "Era targets" and engine/genres.json (`caroling`, the v1 engine key, unchanged).

## Settings per strand (engine/genres.json `caroling.master`, `master_by_strand`)

| `strand` | Target curve | LUFS | TP | `eq` | Low-end boosts | Dynamics path | Basis |
|---|---|---|---|---|---|---|---|
| `null` (default, current) | `caroling_ref` (5 albums, 67 tracks) | -18 | -1 | 0.3 | none | normal | measured 2026-12-01: the median of 49 instrumental carol records (622 tracks) is -18.3 (middle half -21.1 to -15.6). Until then -14, a choice between the Holiday 100 average (-12.9) and the choirs (-22) |
| `street` | `caroling_ref` | -16 | -1 | 0.3 | none | normal | no measured masters; hand-tuned (2 dB over the measured default) |
| `handbells` | `caroling_ref` | -16 | -1 | 0.3 | none | keep | thin data (18 mostly secular tracks; no handbell Christmas record has open data); hand-tuned |
| `choir` | `caroling_choir` (23 albums, 106 tracks) | -18 | -1 | 0.3 | none | keep | measured median -22.3; classical guidance -16 to -20; -18 hand-tuned |
| `brass` | `caroling_choir` | -18 | -1 | 0.3 | none | keep | measured brass carols -18.1 (8 albums, 44 tracks, one ensemble dominant): as dark as the choirs, no own curve; measured again -19.3 (9 albums of 7 ensembles, 120 tracks, 2026-12-01) |
| `crooner` | `caroling_ref` | -14 | -1 | 0.3 | none | normal | reissues' median -14.1; curve within 4.5 dB of the crooner curve. The record with a rhythm section is mastered by [`caroling_crooner`](../caroling_crooner/master.md) to its own targets (`caroling_crooner`, and `caroling_crooner_classic` for the mid-century sound, measured 2026-12-01) |
| `midcentury_era` | `caroling_ref` | -16 | -1 | 0.3 | none | normal | hand-tuned between -10.5 and -23.3 |
| `acappella` (voice mode only) | `caroling_acappella` (8 albums, 87 tracks) | -12 | -1 | 0.5 | allowed | normal | measured median -12.5 |

`translate` 0.2 everywhere (0.3 for `acappella`); `mono_below` 120. History: 012 was released with `--target rock --eq 0.5` at -14 (`master --published` reproduces it); `caroling_ref` replaced `rock` on 2026-11-25.

**What an instrumental carol changes (2026-11-30).** Every target above except `brass` and `handbells` was measured on **sung** records. For the default mode this config maps the ensemble to the nearest strand ([brief.md](brief.md)) and keeps the settings, because the curves describe the room and the low and top ends more than the voice: no low end below 100 Hz and a dark top in the church strands, a fuller picture in the studio strands. That mapping is [I]. The first measured instrumental evidence was the brass set: -18.1 LUFS (middle half -20.8 to -16.2), dynamic complexity 5.6, very lean below 100 Hz, as dark on top as the choirs [R].

**The instrumental set (2026-12-01, the owner's "measure first").** 49 instrumental Christmas records, 622 tracks with data (data/catalogue_references.json `albums.caroling_instrumental`): est. **-18.3 LUFS** (middle half -21.1 to -15.6). By ensemble: brass -19.3 (120 tracks), organ -21.1 (70), piano -18.9 (131), small ensembles of guitar, harp and strings -16.9 (261), orchestral reissues -15.0 (40, thin); no handbell Christmas record has data. By period: until 2008 -19.2 (524 tracks); 2009-2019 -11.6 (98 tracks, nine albums, eight of them solo or duo guitar, cello and harp releases). The set contradicts both earlier candidates: -14 is 4 dB over its median, and -19 is the level of the records until 2008, not of the whole set. **The default follows the set's median, rounded to -18** (the estimate is good to 1-2 dB): the level of the `choir` and `brass` strands, which the ensembles this genre casts reach in every period that has data for them. The default's curve stays `caroling_ref`: it lies within 5.7 dB (mean 2.0) of the instrumental median, which carries 2-4.5 dB more at 100-400 Hz and is 5-6 dB darker at 6.4-12 kHz; an own instrumental curve has not been adopted (README, open issues). Tables and reasoning: [R: "Instrumental carol records"].

## Shared rules, configured

| Rule | Value here | Source |
|---|---|---|
| master.general.R1 | the table above; the genre key in genres.json is `caroling` | [R] |
| master.general.R3, ceiling | -1 dBTP (MP3 adds about 0.5 dB) | [R: Configuration] |
| master.general.R4, top-end deviation | `warn` at 4 dB instead of 2 at 1-16 kHz | the curves are wide (middle half 12-18 dB on top for `caroling_ref`); "accept a top-end note" [R]; 4 dB hand-tuned |
| master.general.R5, LRA | 6-8 LU expected; `warn` under 6 | Holiday 100 LRA 7.0 average; "keep the verse-to-verse arc ... LRA 6-8 LU; no dense limiting" [R: Configuration, Dynamics]. 012 measured LRA 5.2, PLR 12.9, dynamic complexity 2.9: "mastered like a pop carol" [R] |
| master.general.R5, PLR | at least 12 dB (normal path), at least 14 dB (`keep` path) | 012's 12.9 at -14 [R, measured]; classical masters about 18-22 [R, inferred there]; both minimums hand-tuned |
| master.general.R7 | mono below 120 Hz | [R] |
| master.general.R9, width | unmeasured (mono catalogue data); `midcentury_era`: mono or narrow is a mix decision | [R: "Low end, width and top, by strand"] |
| master.general.R11, limiter | at most 3 dB (normal), 7 dB (`keep`), as shared; already at -14 "the limiter barely works" | [R] |
| master.general.R13 | acoustic strands `choir`, `brass`, `handbells` use `dynamics: keep` | MASTERING.md "dynamics" [R] |

## Rules

- **master.caroling.R1** [tool] Strand `acappella` is used only when the brief's `lead_mode` is `voice`. *Check:* `master.settings_from_genre`, configured with the strand list per lead mode. *Source:* [R: strands-and-masters.md, strand D]; V2 9.
- **master.caroling.R2** [tool] The master applies no tonal boost below 200 Hz (strand `acappella` excepted). *Check:* `master.settings_from_genre` (`max_low_boost_db` is 0 and not overridden). *Source:* "no low-end boosts at all (clean-up and a ceiling only)" [R: "Era assessment"].
- **master.caroling.R3** [judge] Where the brief names no strand, the ledger says which ensemble the track has and why the default (or a strand) was chosen for it, using the mapping in brief.md; a brass, organ or handbell track mastered on the default settings (the mixed curve, the normal dynamics path) without that reason fails. *Source:* "two masters, not one"; "for a choir carol that is the wrong end" [R: "Mastering by strand", items 1 and 6]; master.general.R13.
- **master.caroling.R4** [guide] The default's loudness is a measured median (-18.3 on 622 instrumental tracks, set to -18); the strands `street`, `handbells`, `choir` and `midcentury_era` are choices inside sourced ranges. The measured choirs sit at -22, organ at -21, brass at -19; the solo guitar, cello and harp carol records of 2009-2019 at -11.6, which a brief that wants that record may ask for as a `deviation`. *Source:* [R: "The mastering decision"; "Which master each brief uses"].
- **master.caroling.R5** [guide] A quiet master stays quiet on streaming: a service raises a quiet track only as far as its true peak allows, so a master of PLR *p* plays at most at about -1 - *p* LUFS. A louder target only adds limiting. *Source:* Spotify, via [R: "Low end, width and top", Playback; MASTERING.md].
- **master.caroling.R6** [guide] If the report shows the EQ at its limit at the low end with a borrowed or mixed curve, that is the curve and not a fault; do not chase it. In voice mode read voice/MIXING.md section 4 before brightening anything. *Source:* [R: "The mastering decision"]; master.general.R17, R20.

## Rule room

**Fixed 100% / free 0%**, as shared (tested). Fixed: the strand's settings, strand `acappella` only in `voice` mode, no tonal boost below 200 Hz, a stated reason for the strand chosen. Free: nothing by design; an override needs a measured reason (master.general.R14). First value; derivation of the shared values: [control-run1-analysis.md](../../v2/control-run1-analysis.md).

## Checks needed

| Check id | What it measures | Default here | Threshold source | Rules |
|---|---|---|---|---|
| `master.settings_from_genre` | settings against genres.json `caroling` and the strand; `acappella` only with `lead_mode: voice`; `max_low_boost_db` 0 not overridden | error | genres.json | R1, R2 |
| `master.lufs` | per strand: -18 (default), -16, -18, -14, -12 | ±0.5 LU; error | table above | master.general.R2 |
| `master.true_peak` | -1 dBTP | error | reference | master.general.R3 |
| `spectrum.target_dev` | top-end deviation against the strand's curve | at most 4 dB; warn | hand-tuned | master.general.R4 |
| `master.lra` | loudness range | at least 6 LU; warn | iZotope via reference | master.general.R5 |
| `master.plr` | PLR | at least 12 dB (normal), 14 dB (`keep`); warn | hand-tuned | master.general.R5 |
| `master.low_end_mono` | below 120 Hz | at least 0.9; error | reference | master.general.R7 |
| `master.eq_at_limit`, `master.contour_delta`, `phone.top_end`, `master.laptop_loss`, `master.width` (warn, unmeasured), `master.head_tail`, `master.limiter_gr` | as shared | shared | shared | master.general |

## Sources

[R] reference/strands-and-masters.md (all sections); docs/MASTERING.md "Era targets", "dynamics", "Quiet masters on streaming"; engine/genres.json.
