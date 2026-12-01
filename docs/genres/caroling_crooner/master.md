# caroling_crooner: Master

Genre config for [docs/steps/master.md](../../steps/master.md). Read that doc whole first. The engine genre is `caroling_crooner` (engine/genres.json); `tools/v2.py master` passes its settings to `studio.py master --genre caroling_crooner [--strand classic]`.

## Settings per strand

| `strand` | Target | LUFS | TP | `eq` | `translate` | Mono below | Dynamics | Why |
|---|---|---|---|---|---|---|---|---|
| `null` (default, the modern record) | **`caroling_crooner`** | **-14** | -1 | 0.4 | 0.2 | 80 Hz | `keep` | curve: 15 revival albums, 193 tracks, 1992-2020 (fit residual at most 1.1 dB). Loudness: the sung revival records measure est. -12.1 (middle half -14.3 to -10.5), the instrumental records of the same sound -15.8 (-19.1 to -13.3); -14 lies inside both middle halves and is where streaming services normalise. Dynamic complexity 5.4 (4.6-6.5): the range of the jazz strands that keep the dynamic path |
| `classic` (on request) | `caroling_crooner_classic` | -14 | -1 | 0.3 | 0.2 | 80 Hz | `normal`; `max_low_boost_db` 0 | curve: 14 albums recorded 1942-1968, 163 tracks, measured in reissues. Loudness: their median -14.1 (-15.8 to -12.5). Dynamic complexity 4.7 (4.1-5.3): pop-dynamic, as v1 found for the same records. No low-end boosts: the low end is lean and the most spread part of the set |

All numbers: [reference.md](reference.md) "Catalogue measurements" [R, measured 2026-12-01]. The -14 of the default strand is a **choice inside measured ranges** (hand-tuned); the brief may ask for the sung records' -12 or an instrumental record's -16 as a deviation with its reason. `eq`, `translate` and the mono point are the jazz strands' hand-tuned values [R: docs/JAZZ.md "Mastering per strand"].

**What the measurements cannot say.** AcousticBrainz has no true peak, loudness range or stereo data, so PLR, LRA and width below are seeded from Spectre's swing-combo masters and are hand-tuned for this genre. No track of this genre has been mastered.

**How the modern records got loud.** The revival's sung records were mastered near pop levels: est. -10.8 to -9.7 on the four albums of 2011-2014, with dynamic complexity 4.6 on the two loudest [R: reference.md]. The default does not follow them there: the target level is -14 and the dynamics are kept.

**Relation to other targets** [R: reference.md "Tonal balance"]:
- `caroling_ref` (the parent genre's default) is 4-6 dB leaner at 40-100 Hz and 3.5-6.5 dB darker at 4-10 kHz than `caroling_crooner` (10-14 dB darker above that): the parent's curve does not fit this record. v1 mastered its `crooner` strand to `caroling_ref` because the classic reissues lie within 4.5 dB of it from 125 Hz to 8 kHz; that still holds for `caroling_crooner_classic`.
- `jazz_bigband` is within 1.5 dB of `caroling_crooner` at every band (five albums are in both lists). The two targets are, for mastering purposes, the same curve; the genres differ in workflow and loudness choice, not in tonal balance ([README.md](README.md) "Granularity").

## Rules

- **master.caroling_crooner.R1** [tool] The master uses the row of the settings table for the brief's `strand`. A level between -18 and -11 with a reason from the brief is an allowed override; for the default strand the dynamics path is not overridable. *Check:* `master.settings_from_genre`. *Source:* reference.md "Catalogue measurements" [R]; the override band is the union of the three measured middle halves, rounded.
- **master.caroling_crooner.R2** [tool] The dynamics are kept: PLR at least 10 dB and loudness range between 4 and 10 LU. *Checks:* `master.plr`, `master.lra`. *Source:* seeded from the swing combo's masters (PLR 13.0; LRA 5.2-6.8) [R: docs/genres/jazz_swing_combo/master.md]; the floors are hand-tuned and warn.
- **master.caroling_crooner.R3** [tool] The limiter only catches peaks: its largest gain reduction is at most 6 dB on the `keep` path (3 dB on the `normal` path of strand `classic`). *Check:* `master.limiter_gr`. *Source:* the swing combo's sessions 022-027 [R]; hand-tuned, warn.
- **master.caroling_crooner.R4** [tool] The file ends on the ring of the last chord or the colour's last note, faded once: the last 100 ms are under -60 dBFS. *Check:* `master.head_tail`. *Source:* session 027 of the swing combo [R].
- **master.caroling_crooner.R5** [judge] An EQ cut or boost of 6 dB or more in the report is traced: the ledger names the stem and section it comes from and either a queued Mix request or the reason it stays. *Source:* master.general.R12; session 027 of the swing combo [R].
- **master.caroling_crooner.R6** [guide] No air shelf to reach the curve in `instrument` mode: the instrumental records are 2-3 dB darker than the sung ones from 2.5 to 10 kHz. *Source:* reference.md [R].
- **master.caroling_crooner.R7** [guide] Do not chase the revival's -10: that loudness came with the least dynamics of the set. *Source:* reference.md [R].
- **master.caroling_crooner.R8** [guide] For `classic`, narrow the image and roll off the top in the mix, not in the master. *Source:* docs/JAZZ.md (hand-tuned) [R].

## Rule room

**Fixed 100% / free 0%.** The shared value: the settings come from the table.

## Shared rules, configured

| Rule | This genre's value | Source |
|---|---|---|
| master.general.R2 | target ±0.5 LU (default) | shared |
| master.general.R3 | -1 dBTP | docs/JAZZ.md [R] |
| master.general.R4 | the at-limit test counts from 40 Hz up | nothing plays below the upright's E1 (41 Hz) [R] |
| master.general.R5 | PLR at least 10; LRA 4-10 LU (`warn`) | R2 above |
| master.general.R7 | mono below 80 Hz; correlation at least 0.9 | docs/JAZZ.md [R] |
| master.general.R9 | side minus mid -16 to -8 LU; `warn`; strand `classic` narrower by intent | hand-tuned |
| master.general.R11 | 6 dB (`keep`), 3 dB (`normal`) | R3 above |
| master.general.R13 | strands `null`, `classic`; `keep` for the default, `normal` for `classic` | above |

## Ledger block, additions

- **Decisions:** the strand and its row; any override with its reason; the measured LUFS, true peak, PLR, LRA and the largest limiter gain reduction.
- **Open items:** warnings left standing, each with its reason.

## Checks needed

| Check id | What it measures | Value here | Threshold source | Rules |
|---|---|---|---|---|
| `master.settings_from_genre` | the master layer's settings against engine/genres.json `caroling_crooner` and its strand | equal, or an override with a reason; error | measured | R1 |
| `master.plr`, `master.lra` | PLR; loudness range | at least 10 dB; 4-10 LU; warn | the swing combo; hand-tuned | R2 |
| `master.limiter_gr` | the limiter's largest gain reduction | 6 dB (`keep`), 3 dB (`normal`); warn | hand-tuned | R3 |
| `master.head_tail` | head silence; the tail's level | shared defaults; warn | shared | R4 |
| `master.lufs`, `master.true_peak`, `master.eq_at_limit`, `master.contour_delta`, `master.low_end_mono`, `master.laptop_loss`, `master.width`, `phone.top_end`, `spectrum.target_dev` | as shared | from 40 Hz; -1 dBTP; width -16 to -8 LU | shared; above | shared R2-R4, R6-R9 |

## Sources

- [R] reference.md "Catalogue measurements", "Tonal balance", "Mastering per strand"; docs/JAZZ.md "Mastering per strand"; docs/genres/jazz_swing_combo/master.md; docs/genres/caroling/master.md; engine/genres.json `caroling_crooner`; engine/targets.json `caroling_crooner`, `caroling_crooner_classic`.
