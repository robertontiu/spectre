# Cool jazz: Groove (genre config)

Adds to [docs/steps/groove.md](../../steps/groove.md). A **light** step here ([workflow.md](workflow.md)): the feel is swing time-keeping, played quietly. The bass is **not** in this layer (Parts). The numbers below are the measured swing feel carried from v1 ([reference.md](reference.md) "The swing feel in numbers", with the studies); nothing measured so far separates cool time-keeping from other swing time-keeping except its level.

## What the step decides

1. **The tools per section**: brushes, sticks or mallets; ride or hi-hat; two-feel or four.
2. **The ride's (or brushes') swing ratio for the locked tempo**, from the table below.
3. **Placement per kit voice.**
4. **How little the drummer comments**: the rhythm section is quiet ("moderate volume, quiet rhythm sections" [V: Columbia Jazz Glossary]; "rhythmic restraint" [V: Carnegie Hall]).

## The feel, by tempo (engine `swing8` = r/(1+r) of the beat)

| Tempo (quarter) | Ride or brushes, long : short | `swing8` | Source |
|---|---|---|---|
| under 100 (ballad) | 2.5:1 to 3.5:1, or a brush sweep in a slow two | 0.71-0.78 | Friberg & Sundström 2002 (up to about 3.5:1 at slow tempi) [R: reference.md] |
| 100-170 | 2.0:1 to 2.3:1 (2.2 default) | 0.67-0.70 | Honing & de Haas 2008 (levels off near 2.2:1 below about 170) [R] |
| 170-240 | falling in a line from 2.2:1 to 1.3-1.5:1 | 0.69 down to 0.57-0.60 | Friberg & Sundström; Honing & de Haas: the short note stays near 100 ms [R] |
| over 240 | 1.0:1 to 1.3:1 | 0.50-0.57 | Friberg & Sundström [R] |

## Per voice, at medium swing (carried from v1 [R: reference.md "Per player"])

| Voice | Pattern | Placement (`push_ms`) | Level |
|---|---|---|---|
| ride cymbal | quarters with the swung eighth before 2 and 4 ("ding, ding-a ding"); the bell for rare accents | 0 to +5 | clearly audible: it is the time |
| hi-hat (foot) | closed on **2 and 4** | **-10** (2 to 26 ms early; Hofmann et al. 2017) | soft |
| bass drum | **feathered**: four soft quarters, felt more than heard (Riley); few accents | 0 | velocity 0.15-0.35, hand-tuned |
| snare | sparse swung comping and ghost notes; a rim click on 4 in a ballad or two-feel | 0 | ghosts 0.15-0.3 (v1, hand-tuned) |
| brushes | a sweep (one circle per beat or per two beats) in one hand, swung taps on 2 and 4 in the other (Thigpen) | 0 | soft |

Listeners reject bass-drum discrepancies over about 20-30 ms (Kilchenmann & Senn 2015; Butterfield 2010) [R]. The hi-hat's early placement is part of the feel: nobody "fixes" it later ([mix.md](mix.md)).

## Shared rules, configured

| Rule | Value here | Source |
|---|---|---|
| groove.general.R1 | ranges per voice from the two tables above | measured, [R: reference.md] |
| groove.general.R2 | SD at most 10 ms per kit voice; maximum 30 ms | drummers control the ratio "to the millisecond" (Honing & de Haas) and discrepancies over 20-30 ms are rejected [R]; the two values are hand-tuned inside that |
| groove.general.R4 | at least 3 velocity levels on ride and snare; ghost notes 0.15-0.3 | [R: reference.md "Ghost notes"], hand-tuned there |
| groove.general.R8, R9 | not applied: the bass is in Parts | V2 2.1 |
| groove.general.R10 | `loops.run_bars` over 8 bars on the kit alone: the ride pattern varies (a skipped skip-note, a comment) at least every 8 bars | song-genre default [R: PRODUCTION.md 4c]; not calibrated on jazz: warn |
| groove.general.R11 | not applied: Harmony locks tempo and key | workflow |
| groove.general.R12, the hierarchy | the ride (or the brushes) states the beat; the hi-hat on 2 and 4 answers it | [R: reference.md "Per player"] |

## Rules

- **groove.jazz_cool.R1** [tool] In swing sections in 4/4 the kit plays its swing roles: the foot hi-hat sounds on beats 2 and 4 in at least 90% of bars where sticks play the ride; the bass drum's time-keeping quarters stay at or under velocity 0.35; and a snare stroke louder than the comping level falls on both 2 and 4 in at most 10% of bars (no backbeat). *Check:* `groove.swing_kit_roles`. *Source:* Riley 1994 (feathering; hi-hat on 2 and 4), and "a snare backbeat on 2 and 4 is rock or shuffle, not swing" [R: reference.md "Per player", "Nearest wrong sounds"]; the three thresholds are hand-tuned.
- **groove.jazz_cool.R2** [tool] Drum accents are rare: bass-drum or snare strokes at velocity 0.7 or more number at most 4 per 8 bars outside fills, set-ups and declared ensemble kicks. *Check:* `groove.accent_density`. *Source:* quiet rhythm sections [V: Columbia Jazz Glossary]; rhythmic restraint [V: Carnegie Hall]; the count is hand-tuned.
- **groove.jazz_cool.R3** [judge] The ledger states the drummer's tools and the feel for every section of the form (brushes, sticks or mallets; two-feel or four; ride or hi-hat), changes fall on section or chorus lines, and the patterns in the layer use the tools stated. *Source:* the drummer's tools change by chorus [R: reference.md "Form and arrangement"; Riley 1994].
- **groove.jazz_cool.R4** [judge] Where the meter is not 4/4, the ledger states the grouping (5/4 as 3+2, 9/4 as 2+2+2+3) and the ride or brush pattern and the hi-hat mark that grouping the same way in every bar of the section, or the ledger names the bars where it turns and why. *Source:* meters of 3/4, 5/4 and 9/4 in the style [V: Carnegie Hall]; [I] for the floor.
- **groove.jazz_cool.R5** [guide] Brushes for the first head and for ballads; sticks on the ride for the solos; back to brushes, or down to the hi-hat, for a quiet out head. The drummer's dynamics are the arrangement's dynamics. *Source:* [R: reference.md "Bleeding edge and current practice"].
- **groove.jazz_cool.R6** [guide] Set-ups before written figures: a short fill or a snare and bass-drum stroke just before an ensemble accent, at the ends of 4- and 8-bar phrases and before a new chorus. Keep them one dynamic under what a swing-combo drummer would play. *Source:* Riley 1994; Rayburn Wright 1982 [R: reference.md "Fills, kicks and trading"]; the last sentence is [I].
- **groove.jazz_cool.R7** [guide] Ballads: 2.5-3:1 on the ride or a slow brush two; the lead floats over it (Performance). Up-tempo: nearly even eighths, the short note about 100 ms. *Source:* [R: reference.md "Ballads", "Up-tempo"].
- **groove.jazz_cool.R8** [guide] Trading fours with the drums is available but is the hot combo's device; here a written ensemble passage usually takes that place. *Source:* [R: reference.md "Fills, kicks and trading"]; [I].

## Rule room

**Fixed 50% / free 50%**, as shared (inferred). Fixed: the kit's swing roles in 4/4, the cap on drum accents, the drummer's tools and feel stated per section, a marked grouping where the meter is not 4/4. Free: every bar pattern, every fill and set-up, every velocity. First value; derivation of the shared values: [control-run1-analysis.md](../../v2/control-run1-analysis.md).

## Shared rules, overridden

- groove.general.R5: off. Reason: the syncopation band was measured on funk and rock drum breaks (Witek et al. 2014); a ride pattern with feathered kick and sparse comping has not been calibrated against it and would read as near zero. Source: [I]. `groove.syncopation_index` is `"off"` in this genre's checks.

## Checks needed

| Check id | What it measures | Default here | Threshold source | Rules |
|---|---|---|---|---|
| `groove.feel_declared` | per kit voice: `swing8`, placement, humanizing; inside the tempo table and the per-voice table | error | measured (reference.md) | groove.general.R1 |
| `groove.microtiming_range` | SD and maximum of onset deviation per kit voice | SD at most 10 ms; maximum 30 ms; error | hand-tuned inside the sourced limits | groove.general.R2 |
| `groove.humanize_structure`, `groove.roll_rate`, `ring.tone` | as shared | shared | shared | groove.general.R3, R6, R7 |
| `groove.velocity_levels` | levels on ride and snare; ghost range | at least 3; ghosts 0.15-0.3; warn | hand-tuned (v1) | groove.general.R4 |
| `groove.syncopation_index` | | off | override above | groove.general.R5 |
| `groove.swing_kit_roles` (new) | share of ride bars with the foot hi-hat on 2 and 4; highest velocity of time-keeping bass-drum quarters; share of bars with a loud snare on both 2 and 4 | at least 90%; at most 0.35; at most 10%; warn | Riley via reference.md; values hand-tuned | R1 |
| `groove.accent_density` (new) | kick and snare strokes at velocity 0.7 or more per 8 bars, outside marked fills, set-ups and kicks | at most 4; warn | hand-tuned | R2 |
| `loops.run_bars` | on the kit alone | over 8 bars; warn | PRODUCTION.md 4c; not calibrated on jazz | groove.general.R10 |

## Sources

[V] Columbia Jazz Glossary "cool jazz"; Carnegie Hall "Cool Jazz". [R] [reference.md](reference.md) (Friberg & Sundström 2002; Honing & de Haas 2008; Hofmann, Wesolowski & Goebl 2017; Butterfield 2010; Kilchenmann & Senn 2015; Riley 1994; Thigpen 1981; Rayburn Wright 1982). [B] Witek et al. 2014 as cited in docs/steps/groove.md.
