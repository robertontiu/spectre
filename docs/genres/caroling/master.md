# Caroling: Master (genre config)

Adds to [docs/steps/master.md](../../steps/master.md). All measurements, curves, per-album numbers and the reasoning: [reference/strands-and-masters.md](reference/strands-and-masters.md); curves and provenance also in [docs/MASTERING.md](../../MASTERING.md) "Era targets" and engine/genres.json (`caroling`, the v1 engine key, unchanged).

## Settings per strand (engine/genres.json `caroling.master`, `master_by_strand`)

| `strand` | Target curve | LUFS | TP | `eq` | Low-end boosts | Dynamics path | Basis |
|---|---|---|---|---|---|---|---|
| `null` (default, current) | `caroling_ref` (5 albums, 67 tracks) | -14 | -1 | 0.3 | none | normal | between the Holiday 100 average (-12.9) and the choirs (-22); a choice inside a sourced range, hand-tuned |
| `street` | `caroling_ref` | -16 | -1 | 0.3 | none | normal | no measured masters; hand-tuned |
| `handbells` | `caroling_ref` | -16 | -1 | 0.3 | none | keep | thin data (18 tracks); hand-tuned |
| `choir` | `caroling_choir` (23 albums, 106 tracks) | -18 | -1 | 0.3 | none | keep | measured median -22.3; classical guidance -16 to -20; -18 hand-tuned |
| `brass` | `caroling_choir` | -18 | -1 | 0.3 | none | keep | measured brass carols -18.1 (8 albums, 44 tracks, one ensemble dominant): as dark as the choirs, no own curve |
| `crooner` | `caroling_ref` | -14 | -1 | 0.3 | none | normal | reissues' median -14.1; curve within 4.5 dB of the crooner curve. The record with a rhythm section is mastered by [`caroling_crooner`](../caroling_crooner/master.md) to its own targets (`caroling_crooner`, and `caroling_crooner_classic` for the mid-century sound, measured 2026-12-01) |
| `midcentury_era` | `caroling_ref` | -16 | -1 | 0.3 | none | normal | hand-tuned between -10.5 and -23.3 |
| `acappella` (voice mode only) | `caroling_acappella` (8 albums, 87 tracks) | -12 | -1 | 0.5 | allowed | normal | measured median -12.5 |

`translate` 0.2 everywhere (0.3 for `acappella`); `mono_below` 120. History: 012 was released with `--target rock --eq 0.5` at -14 (`master --published` reproduces it); `caroling_ref` replaced `rock` on 2026-11-25.

**What an instrumental carol changes (2026-11-30).** Every target above except `brass` and `handbells` was measured on **sung** records. For the default mode this config maps the ensemble to the nearest strand ([brief.md](brief.md)) and keeps the settings, because the curves describe the room and the low and top ends more than the voice: no low end below 100 Hz and a dark top in the church strands, a fuller picture in the studio strands. That mapping is [I]. The measured instrumental evidence is the brass set: -18.1 LUFS (middle half -20.8 to -16.2), dynamic complexity 5.6, very lean below 100 Hz, as dark on top as the choirs [R]. An instrumental-carol target (brass, strings, organ and handbell Christmas records) has not been measured: open issue (README).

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
| master.general.R11, limiter | at most 3 dB (normal), 7 dB (`keep`), as shared; at -14 "the limiter barely works" | [R] |
| master.general.R13 | acoustic strands `choir`, `brass`, `handbells` use `dynamics: keep` | MASTERING.md "dynamics" [R] |

## Rules

- **master.caroling.R1** [tool] Strand `acappella` is used only when the brief's `lead_mode` is `voice`. *Check:* `master.settings_from_genre`, configured with the strand list per lead mode. *Source:* [R: strands-and-masters.md, strand D]; V2 9.
- **master.caroling.R2** [tool] The master applies no tonal boost below 200 Hz (strand `acappella` excepted). *Check:* `master.settings_from_genre` (`max_low_boost_db` is 0 and not overridden). *Source:* "no low-end boosts at all (clean-up and a ceiling only)" [R: "Era assessment"].
- **master.caroling.R3** [judge] Where the brief names no strand, the ledger says which ensemble the track has and why the default (or a strand) was chosen for it, using the mapping in brief.md; a brass, organ or handbell track mastered on the default pop-level settings without that reason fails. *Source:* "two masters, not one"; "for a choir carol that is the wrong end" [R: "Mastering by strand", items 1 and 6]; master.general.R13.
- **master.caroling.R4** [guide] Loudness is a choice inside a sourced range here, not a measured median. If the owner wants the classical level, the measured choirs sit at -22 and the brass at -18. *Source:* [R: "The mastering decision"; "Which master each brief uses"].
- **master.caroling.R5** [guide] A quiet master stays quiet on streaming: a service raises a quiet track only as far as its true peak allows, so a master of PLR *p* plays at most at about -1 - *p* LUFS. A louder target only adds limiting. *Source:* Spotify, via [R: "Low end, width and top", Playback; MASTERING.md].
- **master.caroling.R6** [guide] If the report shows the EQ at its limit at the low end with a borrowed or mixed curve, that is the curve and not a fault; do not chase it. In voice mode read voice/MIXING.md section 4 before brightening anything. *Source:* [R: "The mastering decision"]; master.general.R17, R20.

## Checks needed

| Check id | What it measures | Default here | Threshold source | Rules |
|---|---|---|---|---|
| `master.settings_from_genre` | settings against genres.json `caroling` and the strand; `acappella` only with `lead_mode: voice`; `max_low_boost_db` 0 not overridden | error | genres.json | R1, R2 |
| `master.lufs` | per strand: -14, -16, -18, -12 | ±0.5 LU; error | table above | master.general.R2 |
| `master.true_peak` | -1 dBTP | error | reference | master.general.R3 |
| `spectrum.target_dev` | top-end deviation against the strand's curve | at most 4 dB; warn | hand-tuned | master.general.R4 |
| `master.lra` | loudness range | at least 6 LU; warn | iZotope via reference | master.general.R5 |
| `master.plr` | PLR | at least 12 dB (normal), 14 dB (`keep`); warn | hand-tuned | master.general.R5 |
| `master.low_end_mono` | below 120 Hz | at least 0.9; error | reference | master.general.R7 |
| `master.eq_at_limit`, `master.contour_delta`, `phone.top_end`, `master.laptop_loss`, `master.width` (warn, unmeasured), `master.head_tail`, `master.limiter_gr` | as shared | shared | shared | master.general |

## Sources

[R] reference/strands-and-masters.md (all sections); docs/MASTERING.md "Era targets", "dynamics", "Quiet masters on streaming"; engine/genres.json.
