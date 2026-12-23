# jazz_swing_combo: Groove

Genre config for [docs/steps/groove.md](../../steps/groove.md). Read that doc whole first. Here Groove writes the drums and declares **the time feel of every time-keeping player** (drums, bass, comper). The bass's notes are Parts'; the lead's placement is Performance's.

The time is the instrument in this genre. The swing ratio changes with the tempo, and each player sits at a different place around the beat. Get the time wrong and nothing else will save it [R S1].

## The swing feel in numbers

The swing ratio r is the long eighth over the short one (the beat-upbeat ratio) [B S89]. In engine terms the off-beat eighth falls at `swing8` = r/(1+r) of the beat [R S1]:

| r | 1.0 | 1.3 | 1.5 | 1.6 | 2.0 (triplet) | 2.2 | 2.5 | 3.0 | 3.5 |
|---|---|---|---|---|---|---|---|---|---|
| `swing8` | 0.50 | 0.565 | 0.60 | 0.615 | 0.667 | 0.69 | 0.714 | 0.75 | 0.78 |

What the studies measured [R S28]:
- **The ride's ratio falls as the tempo rises.** [B S90], drummers on records at about 110-330 bpm: from about 3.5:1 at slow tempi to about 1:1 at the fastest; the short note stays near **100 ms** at medium and fast tempi; the "triplet" 2:1 is crossed at one tempo only.
- **It does not keep rising at slow tempi.** [B S91], three drummers at beats of 250-580 ms: the ratio follows the tempo linearly only between 250 and 350 ms beats (170-240 bpm) and levels off at about **2.2:1** at slower tempi. Drummers control it to the millisecond.
- **Soloists swing less than the drums** (on 456 solos: mostly under 1.5:1) [B S90, S92]. The numbers for the lead are in [performance.md](performance.md).
- **Placement:** the hi-hat a little early (2-26 ms), the ride on or slightly late, the bass within about 2 ms of the ride (at 168 and 208 bpm; ratios larger at 168) [B S93]. Listeners reject bass-drum discrepancies over about 20-30 ms [B S94, S95].

**The engine's 16th `swing` does not swing jazz**: it moves only the odd sixteenths. Use the per-track `swing8` [R S1].

## Per player, by tempo class

Values for `groove.feel_declared`. The medium column is from the studies above [R S29]; the bracketed values are the control brief's, held by four runs [R S2].

| Player | medium (100-170) `swing8` | placement (`push_ms`) | up (200+) | ballad (60-90) |
|---|---|---|---|---|
| ride | 0.67-0.70, default 0.69 [control 0.68] | 0 to +5 | 0.57-0.60 (1.3-1.5:1), the short note about 100 ms | 0.714-0.75 and over (2.5-3:1), or no ride: brushes |
| hi-hat (foot) | as the ride for any off-beat stroke | **-10** (range -26 to -2) | as medium | as medium |
| bass drum | as the ride | 0 | as the ride | as the ride |
| snare | 0.62-0.69 | 0 | 0.57-0.60 | 0.69-0.75 |
| brushes | 0.67-0.70 | 0 | 0.57-0.60 | a slow "two" or a 12/8 feel |
| upright bass | 0.62-0.70 for its skips [control 0.64] | **-2** (range -5 to +2: within about 2 ms of the ride) | very even; 0.55-0.60 | 0.67-0.75 |
| comper | 0.62-0.70 [control 0.64; "as the ride", 0.67-0.69, R S28] | 0 | 0.55-0.60 | 0.67-0.75 |

- Between the classes (170-200 bpm) the ride's ratio falls linearly with the beat duration [B S91]: interpolate between 0.69 and 0.59 [I from the measured line].
- The comper's value has two sources that differ slightly (the studies' "as the ride" and the control's 0.64). Both lie in the range; the control's is the only one a finished track of ours has used [R].
- A tempo ramp (the tag's ritardando) should lower nothing by itself: `swing8` is fixed per track, so set it per section where the tempo changes much [R S1].
- Humanizing: consistent placement first. Keep random variation small and correlated; the placement offsets above are steady, not jitter [R S1]. **Do not "fix" the hi-hat's early placement** [R S1].

## What each drum plays (vocabulary, not patterns to copy)

Per player [B S87, S96]:
- **Ride:** "ding, ding-a ding, ding-a": quarters with the swung eighth before 2 and 4; the bell for accents.
- **Hi-hat, foot:** closed on **2 and 4**.
- **Bass drum:** **feathered**: all four quarters very soft, felt more than heard, plus accents ("bombs") that set up ensemble kicks.
- **Snare:** comping: sparse swung accents and ghost notes; a rim click on 4 in a ballad or a two-feel. The soft swung chatter under the ride is the left hand's comping; ghost notes at velocity 0.15-0.3 [hand-tuned].
- **Brushes:** a sweep (a continuous circle, one per beat or per two beats) in one hand, swung taps on 2 and 4 in the other.
- **Set-ups:** the drummer marks the band's accents with a short fill or a snare and bass-drum hit just before them, at the ends of 4- and 8-bar phrases and before each new chorus [B S87, S88]. A traditional set-up for an off-beat figure is the two eighths before it; for a figure on the beat, stop a quarter note before it [V S30].
- **Ensemble kicks:** drums and comper hit the anticipation together (the and of 4), mostly in the head out.
- **Trading fours:** the drums take alternate 4-bar phrases alone.
- **The ending:** a soft cymbal roll or swell under the held chord, let ring.

**Bounds, not bars.** The control brief wrote the hat foot and the sweep as one bar pattern "throughout", and they are one bar repeated 100 times in all four tracks: the static parts of those tracks, static by instruction. Variety in what was left free followed the owner's ranking (distinct ride bar patterns 4, 2, 8, 17; the best run used five velocity levels on the hat) [R S13]. So the rules below fix where the hat and the feathering **belong** and how much may sound, and leave every velocity, every variation and every fill to the drummer.

**Ballads.** The ride plays at 2.5-3:1, or the brushes sweep in a slow "two" or a 12/8 feel [R S1]. **Up-tempo.** The ride is nearly even, the short note about 100 ms; the bass in two or walking very evenly [R S1].

**Nearest wrong grooves** [R S1, S12]:
- straight eighths, or the 16th swing on eighth-note material;
- one swing ratio for everyone;
- a snare backbeat on 2 and 4 (rock or shuffle). a brush tap at velocity 0.6 reads as a backbeat, and so does a tap only 1.7 dB under the comping [R S7];
- a loud kick.

## Rules

- **groove.jazz_swing_combo.R1** [tool] Every time-keeping player (each drum voice, the bass, the comper) declares `swing8` and `push_ms`, and each value lies in the table's range for the track's tempo class. *Check:* `groove.feel_declared`. *Source:* [B S31]; [B S32]; [R S33]; the range edges are hand-tuned.
- **groove.jazz_swing_combo.R2** [tool] The players do not share one ratio: the ride's `swing8` is at least 0.04 above the lead's, and the hi-hat's placement is earlier than the ride's. *Check:* `groove.swing_spread`. *Source:* [R S34]; the 0.04 is hand-tuned (the control's spread was 0.06).
- **groove.jazz_swing_combo.R3** [tool] There is no backbeat: in no section do snare or brush-tap hits on beats 2 and 4 exceed the ride's or the sweep's level by more than the limit, and their mean velocity on 2 and 4 stays at or under 0.5. A section the form marks `shout` or a declared rimshot backbeat (`groove.marks.backbeat`: `{"sections": [...]}`) is exempt. *Check:* `groove.backbeat`. *Source:* [R S1]; [R S12]; the values are hand-tuned.
- **groove.jazz_swing_combo.R4** [tool] The bass drum is feathered: outside marked kicks and bombs its velocities stay at or under 0.35. Marked are the form's `kicks`, the bars of its `stop_time` (`[first, last]`), a kick under a crash on a section's first beat, and the bars in `groove.marks.bombs` (`{"bars": {"solo": [1, 8]}}`, bars from 1 in the section). *Check:* `groove.feathered_kick`. *Source:* [R S35]; the value is hand-tuned.
- **groove.jazz_swing_combo.R5** [tool] The drums follow the form's `drum_tools`: in a `brushes` section no stick ride pattern sounds, in a `sticks` section the sweep is out. *Check:* `groove.tools_match_form`. *Source:* [R S1]
- **groove.jazz_swing_combo.R6** [tool] Fills are rare and placed: at most one per 8 bars, each in the last bar before a 4- or 8-bar phrase line or a chorus line, and none in a section the form declares as the valley. *Check:* `groove.fill_rate`. *Source:* the control brief (held by four runs) [R]; [R S36]; the cap is hand-tuned.
- **groove.jazz_swing_combo.R7** [tool] The time-keeping voices are not one bar repeated: over any 16 bars, the ride (or, in brush sections, the tap and sweep together) uses at least 3 distinct bar patterns or at least 4 velocity levels. *Check:* `groove.pattern_variety`. *Source:* [R S13]; the floor is hand-tuned under the weakest runs' values.
- **groove.jazz_swing_combo.R8** [tool] The noise bed stays under the lead (the static guard). *Check:* `clarity.noise_bed`. *Source:* [R S12]; see [palette.md](palette.md).
- **groove.jazz_swing_combo.R9** [judge] The time has its two anchors in every full-band section: something states the quarter-note pulse (the ride, the sweep or the walking bass named in the ledger) and the hi-hat foot or its stand-in marks 2 and 4. Where the ledger names a bar without one of them (a break, a stop, an ending), that is intended. *Source:* [B S37]; [R S1]
- **groove.jazz_swing_combo.R10** [judge] Every kick, stop and break the form marks is played by the drums at its bar, with a set-up in the beat or bar before it, or the ledger says the set-up is left out on purpose. *Source:* [R S1]; [V S30]
- **groove.jazz_swing_combo.R11** [guide] Play the dynamics of the arrangement: the drummer's level and tools are the track's dynamics. Softest in the valley, sticks and the bell at the top. *Source:* [R S22]; [R S7]
- **groove.jazz_swing_combo.R12** [guide] Vary the ride like a player: drop the skip note, add one before 3, lean on the bell at a phrase end. No two bars need to differ, but no eight should be the same. *Source:* [R S13]; [B S37]
- **groove.jazz_swing_combo.R13** [guide] Let the hi-hat's and the brushes' velocities breathe with the phrase; a foot that never changes reads as a clock [R S38]. *Source:* [R S7]
- **groove.jazz_swing_combo.R14** [guide] Keep the ride's wash drier and more on its partials if it starts to read as noise (`pitched` up, `decay` down). *Source:* [R S7]

## Rule room

**Fixed 50% / free 50%.** The shared value. Fixed: the feel per player and tempo class, who keeps time with which tools in which section, the fill cap, the feathered kick, no backbeat, the variety floor. Free: every bar pattern, every fill, every accent and every velocity. Reason for not going higher: the control fixed about 75% including literal patterns, and those patterns are the static parts of all four tracks [R S13].

## Shared rules, configured

| Rule | This genre's value | Source |
|---|---|---|
| groove.general.R1 | ranges per player and tempo class, table above | [R S1]|
| groove.general.R2 | SD at most 10 ms around the declared position; maximum 30 ms | [R S39]; values hand-tuned |
| groove.general.R4 | ghost notes 0.15-0.3; at least 3 velocity levels on the ride and the snare | [R S19; hand-tuned]|
| groove.general.R6 | `warn`, not `error`: press rolls and brush rolls are part of the vocabulary; the cymbal roll of the ending is exempt | [B S37]; [R S40]|
| groove.general.R10 | `loops.run_bars` over 8 bars | shared |

## Shared rules, overridden

- groove.general.R5: off. Reason: the time-keeping pattern (four feathered quarters, the hi-hat on 2 and 4, the ride) is unsyncopated by design, so the "neither zero" band would fail it; the syncopation of swing is in the comping and the lead. `groove.syncopation_index` is `"off"`. Source: [R S35]
- groove.general.R8: off. Reason: the bass is in Parts in this genre [R S41]. Kick against bass is covered by palette.jazz_swing_combo.R5.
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
| `groove.feel_declared` | per time-keeping track: `swing8` and `push_ms` present and inside the range for the tempo class (needs ranges keyed by tempo class) | table above; error | [R S42]; edges hand-tuned | R1 |
| `groove.swing_spread` (new) | ride `swing8` minus lead `swing8`; hat `push_ms` minus ride `push_ms` (the foot where the kit has one, not the stick hat) | at least 0.04; under 0; error (the lead's value is read after Performance; before it, only the hat part runs) | sourced direction; values hand-tuned | R2 |
| `groove.backbeat` (new) | snare and tap level on beats 2 and 4 against the ride or sweep stem, per section, over the bars where the ride or sweep plays (a section without them is named as not compared); mean velocity on 2 and 4 | not more than 3 dB over; velocity at most 0.5; warn | [R S12]; hand-tuned | R3 |
| `groove.feathered_kick` (new) | kick velocities outside marked kicks and bombs (R4) | at most 0.35; warn | [B S37]; hand-tuned | R4 |
| `groove.tools_match_form` (new) | drum voices sounding per section against the form's `drum_tools`; the own `jazzride` with `ping` 0.3 or less counts as a ride played with a brush | match; error | [R S1]| R5 |
| `groove.fill_rate` (new) | fills per 8 bars; their position against phrase lines; fills in the valley | at most 1; last bar of a phrase; 0 in the valley; warn | the control brief; hand-tuned | R6 |
| `groove.pattern_variety` (new) | distinct bar patterns and velocity levels of the time-keeping voices per 16 bars | at least 3 patterns or 4 levels; warn until calibrated on 024-027 | [R S27]; hand-tuned | R7 |
| `clarity.noise_bed` | see [palette.md](palette.md) | at least 12 dB under; at most 30% | [R S7]| R8 |
| `groove.microtiming_range` | deviation from the declared position | SD at most 10 ms; maximum 30 ms; error | sourced; hand-tuned | shared R2 |
| `groove.humanize_structure` | as shared | at least 0.2; warn | shared | shared R3 |
| `groove.velocity_levels` | levels; ghost range | at least 3; ghosts 0.15-0.3; warn | [R S1]| shared R4 |
| `groove.roll_rate` | as shared | warn | this file | shared R6 |
| `ring.tone`, `loops.run_bars` | existing | existing; over 8 bars | [R S25]| shared R7, R10 |
| `groove.syncopation_index`, `clarity.masked_share` (kick against bass), `bass.follows_chart` (here), `ledger.tempo_key_lock` (here) | n/a | off at this step | this file | (overridden) |
