# caroling_crooner: Groove

Genre config for [docs/steps/groove.md](../../steps/groove.md). Read that doc whole first. Here Groove writes the drums and the sleigh bells and declares **the time feel of every time-keeping player** (drums, bass, comper). The bass's notes are Parts'; the lead's placement is Performance's. The step runs after Form and before Parts: the rhythm section is the bed the orchestra is written over ([workflow.md](workflow.md)).

This step is what the parent genre lacks: `caroling` has no Groove ([docs/genres/caroling/groove.md](../caroling/groove.md)).

## The feel classes

The brief's `feel` line names one; the form may change it per statement (a ballad chorus that goes into a swing return).

| `feel` | Tempo (quarter) | Drums | Bass feel (Parts writes it) | Eighths |
|---|---|---|---|---|
| `ballad` | 60-90 | brushes: a slow sweep per two beats, soft taps on 2 and 4, the hi-hat foot on 2 and 4; no ride | `two` (beats 1 and 3) | straight, or a slow 12/8 lilt; swung at 2.5-3:1 when they swing |
| `swing` | 100-150 | brushes for the first statement, then the ride with the hi-hat on 2 and 4; a feathered kick | `two`, then `walk` | swung: the ride about 2.2:1 |
| `bounce` | 110-170 | a light two-beat: brushes or a closed hi-hat, the sleigh bells on the beat | `two` | swung lightly, or a shuffle |
| `waltz` | 80-140 in 3/4 | brushes: a sweep on 1, taps on 2 and 3 | beat 1, sometimes 1 and 3 | swung lightly |

Sources of the classes: the tempo and feel bands of the swing combo, measured in the jazz research (ballad 60-90, medium 100-170) [R: docs/JAZZ.md, carried in reference.md]; "35 percent used a broken triplet rhythm, or 'swing rhythm,' that has a shuffle sound" in one count of 78 streamed Christmas songs [V: Discover Magazine on Joe Bennett, search summary only: the page did not load]; the catalogue's tempo estimates ([reference.md](reference.md)). `bounce` and `waltz` are described from the repertoire [I]; no pattern of theirs is measured. **`waltz` needs a 3/4 metre declared in the brief (`metre`) and in the locked marks**; no Spectre track has used one in this genre.

## The swing feel in numbers (carried from the jazz research)

The swing ratio r is the long eighth over the short one; the off-beat eighth falls at `swing8` = r/(1+r) of the beat [R: docs/JAZZ.md "The swing feel in numbers"; published measurements: Friberg & Sundström 2002, Honing & de Haas 2008, Hofmann et al. 2017]:

| r | 1.0 | 1.5 | 2.0 (triplet) | 2.2 | 2.5 | 3.0 |
|---|---|---|---|---|---|---|
| `swing8` | 0.50 | 0.60 | 0.667 | 0.69 | 0.714 | 0.75 |

| Player | `swing` class (100-150) `swing8` | placement (`push_ms`) | `ballad` (60-90) |
|---|---|---|---|
| ride | 0.67-0.70, default 0.69 | 0 to +5 | 0.714-0.75, or no ride: brushes |
| hi-hat (foot) | as the ride | **-10** (range -26 to -2) | as `swing` |
| bass drum | as the ride | 0 | as the ride |
| brushes | 0.67-0.70 | 0 | a slow "two" or a 12/8 feel |
| upright bass | 0.62-0.70 for its skips | **-2** (within about 2 ms of the ride) | 0.67-0.75 |
| comper | 0.62-0.70 | 0 | 0.67-0.75 |
| sleigh bells | straight on the beat (they do not swing) | 0 | n/a |

- **The engine's 16th `swing` does not swing eighths**; use the per-track `swing8` [R: docs/JAZZ.md "Engine mapping"].
- The drummers' ratio levels off at about 2.2:1 below 170 bpm and the hi-hat sits a little early (2-26 ms); listeners reject discrepancies between bass and drums over about 20-30 ms [R: same; Butterfield 2010; Kilchenmann & Senn 2015].
- These are measurements of jazz drummers. Whether a studio orchestra's rhythm section on a Christmas date swings by the same numbers has not been measured; the values are carried, not verified for this genre [I].

## What each voice plays (vocabulary, not patterns to copy)

- **Brushes:** a sweep (a continuous circle, one per beat or per two beats) in one hand, soft taps on 2 and 4 in the other [R: docs/JAZZ.md, per-player table; Riley 1994, Thigpen 1981, not re-opened].
- **Hi-hat, foot:** closed on 2 and 4.
- **Ride** (swing statements): quarters with the swung eighth before 2 and 4.
- **Bass drum:** feathered: very soft quarters, felt more than heard; an accent only to set up a band entrance.
- **Set-ups:** a short fill or a snare and bass-drum hit just before the band's entrances: into the handover, into the return, into the lift [R: docs/genres/jazz_swing_combo/groove.md, which opened Yamaha SupportED 2019].
- **Sleigh bells:** a steady shake on every beat (or every eighth at slow tempos), soft, with no fills. They are a colour: in for the introduction, the handover or the return, out for at least one statement ([palette.md](palette.md) R10) [I].
- **The ending:** a soft cymbal roll or swell under the held chord.

**Bounds, not bars.** A hat foot and a sweep written as one bar "throughout" were the static parts of all four control runs of the swing combo [R: docs/v2/control-run1-analysis.md 4, 6]. The rules fix where each voice belongs and how loud it may be; every velocity, variation and fill is the drummer's.

**Nearest wrong grooves:** a snare backbeat on 2 and 4 (a brush tap at velocity 0.6 read as one in session 027 of the swing combo [R]); a loud kick; one swing ratio for everyone; a drum machine; sleigh bells that never stop.

## Rules

- **groove.caroling_crooner.R1** [tool] Every time-keeping track (each drum voice, the bass, the comper) declares `swing8` (or straight), `push_ms` and its humanizing. *Check:* `groove.feel_declared`. *Source:* the measurements above [R]; no ranges are enforced, because they are not verified for this genre.
- **groove.caroling_crooner.R2** [tool] There is no backbeat: snare or brush-tap hits on beats 2 and 4 keep a mean velocity at or under 0.5 and do not exceed the ride's or the sweep's level by more than 3 dB. *Check:* `groove.backbeat`. *Source:* docs/JAZZ.md "Nearest wrong sounds"; sessions 026, 027 [R]; the values are hand-tuned, so the check warns.
- **groove.caroling_crooner.R3** [tool] The bass drum is feathered: outside marked set-ups its velocities stay at or under 0.35. *Check:* `groove.feathered_kick`. *Source:* Riley via docs/JAZZ.md [R]; hand-tuned.
- **groove.caroling_crooner.R4** [tool] The drums follow the form's `drum_tools`: in a `brushes` section no stick ride pattern sounds, in a `sticks` section the sweep is out. *Check:* `groove.tools_match_form`. *Source:* docs/JAZZ.md "Form and arrangement" [R].
- **groove.caroling_crooner.R5** [tool] Fills are rare and placed: at most one per 8 bars, each in the last bar before a 4- or 8-bar phrase line. *Check:* `groove.fill_rate`. *Source:* the control brief of the swing combo [R]; hand-tuned.
- **groove.caroling_crooner.R6** [tool] The time-keeping voices are not one bar repeated: over any 16 bars they use at least 3 distinct bar patterns or at least 4 velocity levels. *Check:* `groove.pattern_variety`. *Source:* docs/v2/control-run1-analysis.md 4, 6 [R]; hand-tuned, warn.
- **groove.caroling_crooner.R7** [tool] The noise bed stays under the lead (the static guard of [palette.md](palette.md)). *Check:* `clarity.noise_bed`. *Source:* sessions 022, 023 of the swing combo [R].
- **groove.caroling_crooner.R8** [judge] The time has its two anchors in every full-band section: something states the pulse (the sweep, the ride or the bass, named in the ledger) and the hi-hat foot or a soft tap marks 2 and 4 (beats 2 and 3 in a waltz). A bar the ledger names without one of them (a stop, the ending) is intended. *Source:* docs/JAZZ.md "Meter and feel" [R].
- **groove.caroling_crooner.R9** [judge] Every band entrance the form marks (the handover, the return, the lift, a stop) is set up by the drums in the beat or bar before it, or the ledger says the set-up is left out on purpose. *Source:* docs/genres/jazz_swing_combo/groove.md (Yamaha SupportED 2019, opened there) [R].
- **groove.caroling_crooner.R10** [judge] The sleigh bells are a colour, not a bed: they are out for at least one chorus-mapped section, and the ledger says where they sound and why. A track with no sleigh bells passes. *Source:* [palette.md](palette.md) "Nearest wrong sounds" [I].
- **groove.caroling_crooner.R11** [guide] Play the arrangement's dynamics with the tools: softest under the first statement, the ride for the return. *Source:* docs/JAZZ.md checklist [R].
- **groove.caroling_crooner.R12** [guide] Let the hi-hat's and the brushes' velocities breathe with the phrase; a foot that never changes reads as a clock. *Source:* session 027 [R].
- **groove.caroling_crooner.R13** [guide] In a ballad, less: if the sweep and the bass already say where the beat is, leave the taps out of the first statement. *Source:* [I].

## Rule room

**Fixed 50% / free 50%.** The shared value. Fixed: who keeps time with which tools in which section, the feathered kick, no backbeat, the fill cap, the variety floor. Free: every bar pattern, every fill, every accent and every velocity.

## Shared rules, configured

| Rule | This genre's value | Source |
|---|---|---|
| groove.general.R2 | SD at most 10 ms around the declared position; maximum 30 ms | Butterfield; Kilchenmann & Senn via docs/JAZZ.md [R]; hand-tuned |
| groove.general.R4 | ghost notes 0.15-0.3; at least 3 velocity levels | docs/JAZZ.md (hand-tuned there) [R] |
| groove.general.R6 | `warn`: brush rolls and the cymbal roll of the ending are vocabulary | Riley [B] |
| groove.general.R10 | `loops.run_bars` over 8 bars | shared |

## Shared rules, overridden

- groove.general.R5: off. Reason: the time-keeping pattern (a feathered kick, the hi-hat on 2 and 4, a sweep or the ride) is unsyncopated by design, so the "neither zero" band would fail it. `groove.syncopation_index` is `"off"`.
- groove.general.R8: off. Reason: the bass is in Parts in this genre ([workflow.md](workflow.md)); kick against bass is covered by palette.caroling_crooner.R5.
- groove.general.R9: off. Reason: as above; parts.general.R4 applies instead.
- groove.general.R11: off. Reason: Song is the first musical step and holds the tempo and key lock.

## Ledger block, additions

- **Decisions:** the feel class per statement; the feel as declared per player; where the set-ups and the sleigh bells are.
- **Locked:** every player's `swing8` and `push_ms`. Performance derives the lead's from the ride's.
- **Open items:** band entrances the comper and the orchestra must hit with the drums (for Parts).

## Checks needed

| Check id | What it measures | Value here | Threshold source | Rules |
|---|---|---|---|---|
| `groove.feel_declared` | per time-keeping track: swing, placement and humanizing declared | fields only; error | above | R1 |
| `groove.backbeat` | snare and tap level and velocity on beats 2 and 4 | at most 3 dB over; velocity at most 0.5; warn | sessions 026, 027; hand-tuned | R2 |
| `groove.feathered_kick` | kick velocities outside marked set-ups | at most 0.35; warn | hand-tuned | R3 |
| `groove.tools_match_form` | drum voices per section against `drum_tools` | match; error | docs/JAZZ.md | R4 |
| `groove.fill_rate` | fills per 8 bars and their position | at most 1; warn | hand-tuned | R5 |
| `groove.pattern_variety` | distinct bar patterns and velocity levels per 16 bars | 3 patterns or 4 levels; warn | control runs; hand-tuned | R6 |
| `clarity.noise_bed` | see [palette.md](palette.md) | at least 12 dB under; warn at this step | session 023 | R7 |
| `groove.microtiming_range`, `groove.humanize_structure`, `groove.velocity_levels`, `groove.roll_rate`, `ring.tone`, `loops.run_bars` | as shared | SD 10 ms, max 30; ghosts 0.15-0.3; roll rate warn | shared; docs/JAZZ.md | shared R2-R4, R6, R7, R10 |
| `groove.syncopation_index`, `clarity.masked_share`, `bass.follows_chart`, `ledger.tempo_key_lock` (at this step) | n/a | off | this file | (overridden) |

## Sources

- [R] docs/JAZZ.md "The swing feel in numbers", "Meter and feel", "Nearest wrong sounds", "Engine mapping"; docs/genres/jazz_swing_combo/groove.md; docs/v2/control-run1-analysis.md 4, 6; sessions 026, 027.
- Yamaha SupportED 2019 was opened by the swing combo's research, not here. Discover Magazine on Bennett's count: search summary only (the page did not load).
- [B] J. Riley (1994), *The Art of Bop Drumming*; E. Thigpen (1981), *The Sound of Brushes*. Not re-opened.
