# jazz_swing_combo: Groove

Genre config for [docs/steps/groove.md](../../steps/groove.md). Read that doc whole first. Here Groove writes the drums and declares **the time feel of every time-keeping player** (drums, bass, comper). The bass's notes are Parts'; the lead's placement is Performance's.

The time is the instrument in this genre. The swing ratio changes with the tempo, and each player sits at a different place around the beat. Get the time wrong and nothing else will save it [R: JAZZ.md, opening].

## The swing feel in numbers

The swing ratio r is the long eighth over the short one (Benadon 2006's beat-upbeat ratio). In engine terms the off-beat eighth falls at `swing8` = r/(1+r) of the beat [R: JAZZ.md]:

| r | 1.0 | 1.3 | 1.5 | 1.6 | 2.0 (triplet) | 2.2 | 2.5 | 3.0 | 3.5 |
|---|---|---|---|---|---|---|---|---|---|
| `swing8` | 0.50 | 0.565 | 0.60 | 0.615 | 0.667 | 0.69 | 0.714 | 0.75 | 0.78 |

What the studies measured (all carried from JAZZ.md "The swing feel in numbers"; published measurements) [R]:
- **The ride's ratio falls as the tempo rises.** Friberg & Sundström (2002), drummers on records at about 110-330 bpm: from about 3.5:1 at slow tempi to about 1:1 at the fastest; the short note stays near **100 ms** at medium and fast tempi; the "triplet" 2:1 is crossed at one tempo only.
- **It does not keep rising at slow tempi.** Honing & de Haas (2008), three drummers at beats of 250-580 ms: the ratio follows the tempo linearly only between 250 and 350 ms beats (170-240 bpm) and levels off at about **2.2:1** at slower tempi. Drummers control it to the millisecond.
- **Soloists swing less than the drums** (Friberg & Sundström; Nelias et al. 2022 on 456 solos: mostly under 1.5:1). The numbers for the lead are in [performance.md](performance.md).
- **Placement:** the hi-hat a little early (2-26 ms), the ride on or slightly late, the bass within about 2 ms of the ride (Hofmann, Wesolowski & Goebl 2017, at 168 and 208 bpm; ratios larger at 168). Listeners reject bass-drum discrepancies over about 20-30 ms (Butterfield 2010; Kilchenmann & Senn 2015).

**The engine's 16th `swing` does not swing jazz**: it moves only the odd sixteenths. Use the per-track `swing8` [R: JAZZ.md "Engine mapping"].

## Per player, by tempo class

Values for `groove.feel_declared`. The medium column is from the studies above (the rounding is hand-tuned in JAZZ.md); the bracketed values are the control brief's, held by four runs [R: prompts/control/fixed-point.md].

| Player | medium (100-170) `swing8` | placement (`push_ms`) | up (200+) | ballad (60-90) |
|---|---|---|---|---|
| ride | 0.67-0.70, default 0.69 [control 0.68] | 0 to +5 | 0.57-0.60 (1.3-1.5:1), the short note about 100 ms | 0.714-0.75 and over (2.5-3:1), or no ride: brushes |
| hi-hat (foot) | as the ride for any off-beat stroke | **-10** (range -26 to -2) | as medium | as medium |
| bass drum | as the ride | 0 | as the ride | as the ride |
| snare | 0.62-0.69 | 0 | 0.57-0.60 | 0.69-0.75 |
| brushes | 0.67-0.70 | 0 | 0.57-0.60 | a slow "two" or a 12/8 feel |
| upright bass | 0.62-0.70 for its skips [control 0.64] | **-2** (range -5 to +2: within about 2 ms of the ride) | very even; 0.55-0.60 | 0.67-0.75 |
| comper | 0.62-0.70 [control 0.64; JAZZ.md: "as the ride", 0.67-0.69] | 0 | 0.55-0.60 | 0.67-0.75 |

- Between the classes (170-200 bpm) the ride's ratio falls linearly with the beat duration (Honing & de Haas): interpolate between 0.69 and 0.59 [I from the measured line].
- The comper's value has two sources that differ slightly (the studies' "as the ride" and the control's 0.64). Both lie in the range; the control's is the only one a finished track of ours has used [R].
- A tempo ramp (the tag's ritardando) should lower nothing by itself: `swing8` is fixed per track, so set it per section where the tempo changes much [R: JAZZ.md "Engine mapping", gap 6].
- Humanizing: consistent placement first. Keep random variation small and correlated; the placement offsets above are steady, not jitter [R: JAZZ.md "Characteristic imperfection"]. **Do not "fix" the hi-hat's early placement** [R: JAZZ.md "Mixing"].

## What each drum plays (vocabulary, not patterns to copy)

Carried from JAZZ.md's per-player table (Riley 1994; Thigpen 1981) [R]:
- **Ride:** "ding, ding-a ding, ding-a": quarters with the swung eighth before 2 and 4; the bell for accents.
- **Hi-hat, foot:** closed on **2 and 4**.
- **Bass drum:** **feathered**: all four quarters very soft, felt more than heard, plus accents ("bombs") that set up ensemble kicks.
- **Snare:** comping: sparse swung accents and ghost notes; a rim click on 4 in a ballad or a two-feel. The soft swung chatter under the ride is the left hand's comping; ghost notes at velocity 0.15-0.3 [hand-tuned in JAZZ.md].
- **Brushes:** a sweep (a continuous circle, one per beat or per two beats) in one hand, swung taps on 2 and 4 in the other.
- **Set-ups:** the drummer marks the band's accents with a short fill or a snare and bass-drum hit just before them, at the ends of 4- and 8-bar phrases and before each new chorus (Riley; Rayburn Wright). A traditional set-up for an off-beat figure is the two eighths before it; for a figure on the beat, stop a quarter note before it [V: Yamaha SupportED 2019, "Setting Up Jazz Figures on the Drum Set"].
- **Ensemble kicks:** drums and comper hit the anticipation together (the and of 4), mostly in the head out.
- **Trading fours:** the drums take alternate 4-bar phrases alone.
- **The ending:** a soft cymbal roll or swell under the held chord, let ring.

**Bounds, not bars.** The control brief wrote the hat foot and the sweep as one bar pattern "throughout", and they are one bar repeated 100 times in all four tracks: the static parts of those tracks, static by instruction. Variety in what was left free followed the owner's ranking (distinct ride bar patterns 4, 2, 8, 17; the best run used five velocity levels on the hat) [R: control-run1-analysis.md 4, 6]. So the rules below fix where the hat and the feathering **belong** and how much may sound, and leave every velocity, every variation and every fill to the drummer.

**Ballads.** The ride plays at 2.5-3:1, or the brushes sweep in a slow "two" or a 12/8 feel [R: JAZZ.md "Ballads"]. **Up-tempo.** The ride is nearly even, the short note about 100 ms; the bass in two or walking very evenly [R: JAZZ.md "Up-tempo"].

**Nearest wrong grooves** [R: JAZZ.md "Nearest wrong sounds"; sessions 026, 027]:
- straight eighths, or the 16th swing on eighth-note material;
- one swing ratio for everyone;
- a snare backbeat on 2 and 4 (rock or shuffle). A brush tap at velocity 0.6 read as a backbeat in session 027; in 026 a tap only 1.7 dB under the comping did;
- a loud kick.

## Rules

- **groove.jazz_swing_combo.R1** [tool] Every time-keeping player (each drum voice, the bass, the comper) declares `swing8` and `push_ms`, and each value lies in the table's range for the track's tempo class. *Check:* `groove.feel_declared`. *Source:* Friberg & Sundström 2002; Honing & de Haas 2008; Hofmann et al. 2017, via JAZZ.md [R]; the range edges are hand-tuned.
- **groove.jazz_swing_combo.R2** [tool] The players do not share one ratio: the ride's `swing8` is at least 0.04 above the lead's, and the hi-hat's placement is earlier than the ride's. *Check:* `groove.swing_spread`. *Source:* soloists swing less than the drums (Friberg & Sundström; Nelias et al. 2022) and the hi-hat is early (Hofmann et al.), via JAZZ.md [R]; the 0.04 is hand-tuned (the control's spread was 0.06).
- **groove.jazz_swing_combo.R3** [tool] There is no backbeat: in no section do snare or brush-tap hits on beats 2 and 4 exceed the ride's or the sweep's level by more than the limit, and their mean velocity on 2 and 4 stays at or under 0.5. A section the form marks `shout` or a declared rimshot backbeat is exempt. *Check:* `groove.backbeat`. *Source:* JAZZ.md "Nearest wrong sounds" [R]; sessions 026 and 027 [R]; the values are hand-tuned.
- **groove.jazz_swing_combo.R4** [tool] The bass drum is feathered: outside marked kicks and bombs its velocities stay at or under 0.35. *Check:* `groove.feathered_kick`. *Source:* Riley via JAZZ.md ("felt more than heard") [R]; the value is hand-tuned.
- **groove.jazz_swing_combo.R5** [tool] The drums follow the form's `drum_tools`: in a `brushes` section no stick ride pattern sounds, in a `sticks` section the sweep is out. *Check:* `groove.tools_match_form`. *Source:* JAZZ.md "Form and arrangement" [R].
- **groove.jazz_swing_combo.R6** [tool] Fills are rare and placed: at most one per 8 bars, each in the last bar before a 4- or 8-bar phrase line or a chorus line, and none in a section the form declares as the valley. *Check:* `groove.fill_rate`. *Source:* the control brief (held by four runs) [R]; set-ups at phrase ends (Riley, via JAZZ.md) [R]; the cap is hand-tuned.
- **groove.jazz_swing_combo.R7** [tool] The time-keeping voices are not one bar repeated: over any 16 bars, the ride (or, in brush sections, the tap and sweep together) uses at least 3 distinct bar patterns or at least 4 velocity levels. *Check:* `groove.pattern_variety`. *Source:* control-run1-analysis.md 4, 6 (ride patterns 4, 2, 8, 17 followed the ranking; the fixed hat and sweep were static) [R]; the floor is hand-tuned under the weakest runs' values.
- **groove.jazz_swing_combo.R8** [tool] The noise bed stays under the lead (the static guard). *Check:* `clarity.noise_bed`. *Source:* sessions 022, 023 [R]; see [palette.md](palette.md).
- **groove.jazz_swing_combo.R9** [judge] The time has its two anchors in every full-band section: something states the quarter-note pulse (the ride, the sweep or the walking bass named in the ledger) and the hi-hat foot or its stand-in marks 2 and 4. Where the ledger names a bar without one of them (a break, a stop, an ending), that is intended. *Source:* Riley; JAZZ.md "Meter and feel" [R].
- **groove.jazz_swing_combo.R10** [judge] Every kick, stop and break the form marks is played by the drums at its bar, with a set-up in the beat or bar before it, or the ledger says the set-up is left out on purpose. *Source:* JAZZ.md "Fills, kicks and trading" [R]; Yamaha SupportED 2019 [V].
- **groove.jazz_swing_combo.R11** [guide] Play the dynamics of the arrangement: the drummer's level and tools are the track's dynamics. Softest in the valley, sticks and the bell at the top. *Source:* JAZZ.md checklist; session 027 [R].
- **groove.jazz_swing_combo.R12** [guide] Vary the ride like a player: drop the skip note, add one before 3, lean on the bell at a phrase end. No two bars need to differ, but no eight should be the same. *Source:* control-run1-analysis.md 4 [R]; Riley [B].
- **groove.jazz_swing_combo.R13** [guide] Let the hi-hat's and the brushes' velocities breathe with the phrase; a foot that never changes reads as a clock (the open question of session 027's ending). *Source:* session 027 entries 15, 20 [R].
- **groove.jazz_swing_combo.R14** [guide] Keep the ride's wash drier and more on its partials if it starts to read as noise (`pitched` up, `decay` down). *Source:* session 027 entry 6 [R].

## Rule room

**Fixed 50% / free 50%.** The shared value. Fixed: the feel per player and tempo class, who keeps time with which tools in which section, the fill cap, the feathered kick, no backbeat, the variety floor. Free: every bar pattern, every fill, every accent and every velocity. Reason for not going higher: the control fixed about 75% including literal patterns, and those patterns are the static parts of all four tracks (control-run1-analysis.md 6, 7) [R].

## Shared rules, configured

| Rule | This genre's value | Source |
|---|---|---|
| groove.general.R1 | ranges per player and tempo class, table above | JAZZ.md [R] |
| groove.general.R2 | SD at most 10 ms around the declared position; maximum 30 ms | listeners reject discrepancies over about 20-30 ms (Butterfield; Kilchenmann & Senn) [R]; values hand-tuned |
| groove.general.R4 | ghost notes 0.15-0.3; at least 3 velocity levels on the ride and the snare | JAZZ.md (hand-tuned there) [R] |
| groove.general.R6 | `warn`, not `error`: press rolls and brush rolls are part of the vocabulary; the cymbal roll of the ending is exempt | Riley [B]; the lesson came from a 909 clap (LESSONS.md session 019) |
| groove.general.R10 | `loops.run_bars` over 8 bars | shared |

## Shared rules, overridden

- groove.general.R5: off. Reason: the time-keeping pattern (four feathered quarters, the hi-hat on 2 and 4, the ride) is unsyncopated by design, so the "neither zero" band would fail it; the syncopation of swing is in the comping and the lead. `groove.syncopation_index` is `"off"`. Source: Riley via JAZZ.md [R].
- groove.general.R8: off. Reason: the bass is in Parts in this genre (workflow.md). Kick against bass is covered by palette.jazz_swing_combo.R5.
- groove.general.R9: off. Reason: as above; parts.general.R4 applies instead.
- groove.general.R11: off. Reason: Harmony is the first musical step and holds the tempo and key lock.

## Ledger block, additions

- **Decisions:** the tempo class; the feel table as declared (ride, hat, kick, snare, brushes, bass, comper); the feel in words; where the fills and set-ups are.
- **Locked:** every player's `swing8` and `push_ms`. Performance derives the lead's from the ride's ([performance.md](performance.md)).
- **Open items:** kicks the comper must hit with the drums (for Parts).

## Views

Onset grid per drum voice with the swung eighth positions marked; timing deviation per player against the ride (V2 6.1 "Rhythm").

## Checks needed

| Check id | What it measures | Value here | Threshold source | Rules |
|---|---|---|---|---|
| `groove.feel_declared` | per time-keeping track: `swing8` and `push_ms` present and inside the range for the tempo class (needs ranges keyed by tempo class) | table above; error | published measurements via JAZZ.md; edges hand-tuned | R1 |
| `groove.swing_spread` (new) | ride `swing8` minus lead `swing8`; hat `push_ms` minus ride `push_ms` | at least 0.04; under 0; error (the lead's value is read after Performance; before it, only the hat part runs) | sourced direction; values hand-tuned | R2 |
| `groove.backbeat` (new) | snare and tap level on beats 2 and 4 against the ride or sweep stem, per section; mean velocity on 2 and 4 | not more than 3 dB over; velocity at most 0.5; warn | sessions 026, 027; hand-tuned | R3 |
| `groove.feathered_kick` (new) | kick velocities outside marked kicks | at most 0.35; warn | Riley; hand-tuned | R4 |
| `groove.tools_match_form` (new) | drum voices sounding per section against the form's `drum_tools` | match; error | JAZZ.md | R5 |
| `groove.fill_rate` (new) | fills per 8 bars; their position against phrase lines; fills in the valley | at most 1; last bar of a phrase; 0 in the valley; warn | the control brief; hand-tuned | R6 |
| `groove.pattern_variety` (new) | distinct bar patterns and velocity levels of the time-keeping voices per 16 bars | at least 3 patterns or 4 levels; warn until calibrated on 024-027 | control runs, measured; hand-tuned | R7 |
| `clarity.noise_bed` | see [palette.md](palette.md) | at least 12 dB under; at most 30% | session 023 | R8 |
| `groove.microtiming_range` | deviation from the declared position | SD at most 10 ms; maximum 30 ms; error | sourced; hand-tuned | shared R2 |
| `groove.humanize_structure` | as shared | at least 0.2; warn | shared | shared R3 |
| `groove.velocity_levels` | levels; ghost range | at least 3; ghosts 0.15-0.3; warn | JAZZ.md | shared R4 |
| `groove.roll_rate` | as shared | warn | this file | shared R6 |
| `ring.tone`, `loops.run_bars` | existing | existing; over 8 bars | PRODUCTION.md 4c | shared R7, R10 |
| `groove.syncopation_index`, `clarity.masked_share` (kick against bass), `bass.follows_chart` (here), `ledger.tempo_key_lock` (here) | n/a | off at this step | this file | (overridden) |

## Sources

- [V] Sammy K., "Setting Up Jazz Figures on the Drum Set", Yamaha SupportED 2019 V3: https://hub.yamaha.com/music-educators/instruments/perc/jazz-figures-drum-set (opened 2026-11-30).
- [R] docs/JAZZ.md "Configuration", "The swing feel in numbers", "Layer roles and the EQ map" (imperfection, nearest wrong sounds), "Engine mapping"; prompts/control/fixed-point.md; docs/v2/control-run1-analysis.md 4, 6, 7; sessions 026, 027. The studies, as cited in JAZZ.md "Sources": Friberg & Sundström 2002 (doi:10.1525/mp.2002.19.3.333); Honing & de Haas 2008 (doi:10.1525/mp.2008.25.5.471); Nelias et al. 2022 (doi:10.1038/s42005-022-00995-z); Corcoran & Frieler 2021 (doi:10.1525/mp.2021.38.4.372; findings not opened: producer-workflow.md); Hofmann, Wesolowski & Goebl 2017 (doi:10.1080/09298215.2017.1355394); Butterfield 2010; Kilchenmann & Senn 2015; Benadon 2006.
- [B] J. Riley (1994), *The Art of Bop Drumming*; E. Thigpen (1981), *The Sound of Brushes*; R. Wright (1982), *Inside the Score*. Not re-opened.
