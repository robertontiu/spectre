# jazz_bigband: Groove

Genre config for [docs/steps/groove.md](../../steps/groove.md). Read that doc whole first. Groove runs **after Parts** here: it writes the drums against the finished horn parts and declares the time feel of every time-keeping player (drums, bass, guitar, piano). A big-band drummer does two jobs: keep the time, and **set up and catch the band's figures**.

## The swing feel in numbers

The same measurements as the small combo, because the studies measured drummers and rhythm sections, not band sizes (carried from JAZZ.md "The swing feel in numbers") [R]. The off-beat eighth falls at `swing8` = r/(1+r) of the beat: 2:1 is 0.667, 2.2:1 is 0.69, 1.5:1 is 0.60, 3:1 is 0.75.
- The ride's ratio falls as the tempo rises: about 3.5:1 at slow tempi to about 1:1 at the fastest, the short note near 100 ms at medium and fast tempi (Friberg & Sundström 2002).
- It levels off at about 2.2:1 below about 170 bpm (Honing & de Haas 2008).
- The hi-hat is a little early (2-26 ms), the ride on or slightly late, the bass within about 2 ms of the ride; bass-drum discrepancies over about 20-30 ms are rejected (Hofmann et al. 2017; Butterfield 2010; Kilchenmann & Senn 2015).

| Player | medium (100-170) `swing8` | `push_ms` | up (200+) | ballad (60-90) |
|---|---|---|---|---|
| ride | 0.67-0.70, default 0.69 | 0 to +5 | 0.57-0.60 | 0.714-0.75, or brushes |
| hi-hat (foot) | as the ride | -10 (range -26 to -2) | as medium | as medium |
| bass drum | as the ride | 0 | as the ride | as the ride |
| snare, brushes | 0.62-0.70 | 0 | 0.57-0.60 | 0.69-0.75 |
| upright bass | 0.62-0.70 | -2 (range -5 to +2) | 0.55-0.60 | 0.67-0.75 |
| guitar, piano | 0.62-0.70 | 0 | 0.55-0.60 | 0.67-0.75 |

Range edges are hand-tuned. The engine's 16th `swing` does not swing jazz; use `swing8` per track [R: JAZZ.md "Engine mapping"]. Whether a big band's rhythm section swings at the same ratios as a trio's has not been measured in the sources the repo holds [I].

## Time, and figures

- **Time** is the combo's: the ride pattern, the hi-hat foot on 2 and 4, a feathered bass drum (all four quarters very soft), a snare that comps in ghost notes (0.15-0.3), brushes for soft sections (Riley 1994; Thigpen 1981, via JAZZ.md) [R]. With a guitar playing four to the bar the rhythm section is "in four" [R: JAZZ.md timeline].
- **Figures** are the band's written rhythms. A drum chart gives "the basics of style, tempo, and location of 'kicks'" [V, search summary: Hudson Music]. For the drummer a figure "may mean one of three things": play it, leave it, or set it up [V: Yamaha SupportED 2019].
  - **Section figures** (one section, often behind a soloist): "the time continues on the cymbal, and the note is played traditionally by the snare drum or bass drum" [V: Yamaha]; section figures "often support a soloist" [V, search summary: Fidyk].
  - **Ensemble figures** (the whole band; "usually the main musical idea") get the set-up and the weight: the bass drum and a cymbal on the figure [V: Yamaha; search summary: Fidyk].
  - **Setting up:** before an off-beat figure, "the two eighth notes preceding the figure, and then the written note"; before a figure on the beat, "stopping on beat 1 and leaving a space before playing beat 2 is a traditional approach"; a drag, a flam or a roll adds colour [V: Yamaha].
- **The shout** may be a conversation: "call and response ... between the ensemble and the drummer" [V: Wikipedia "Shout chorus"]; "building tension before climactic notes by adding a few extra bars or a drum fill" [V: Rogers].
- **Dynamics:** the drummer's level and tools are the band's dynamics, as in the combo: brushes or a soft ride under the theme, sticks and crashes at the high point [R: JAZZ.md checklist].

**Bounds, not bars** [R: control-run1-analysis.md 6, 7; docs/steps/README.md "Rule room"]: the rules fix the feel, which figures are caught and how many fills there may be. Patterns, velocities and the fills themselves are the drummer's. The combo control showed that a hat or brush pattern written as one bar "throughout" becomes the static part of the track.

**Nearest wrong grooves:** straight eighths; one swing ratio for everyone; a rock backbeat (allowed only as a declared rimshot backbeat in a shout); a drummer who fills through the soloist; figures caught with no set-up, or set up so heavily that the time stops [R: JAZZ.md; V: Yamaha].

## Rules

- **groove.jazz_bigband.R1** [tool] Every time-keeping player declares `swing8` and `push_ms` inside the table's range for the tempo class. *Check:* `groove.feel_declared`. *Source:* Friberg & Sundström 2002; Honing & de Haas 2008; Hofmann et al. 2017, via JAZZ.md [R]; edges hand-tuned.
- **groove.jazz_bigband.R2** [tool] Every ensemble figure Parts marked is caught: the drums have a hit on it (bass drum, snare or crash) in at least 90% of marked figures. *Check:* `groove.figures_caught`. *Source:* Yamaha SupportED 2019 [V]; Hudson Music (search summary) [V]; the share is hand-tuned.
- **groove.jazz_bigband.R3** [tool] Under section figures and solos the time continues: the ride or the sweep does not stop for more than one beat in sections the form marks `solo` or `backgrounds`. *Check:* `groove.time_continues`. *Source:* Yamaha [V].
- **groove.jazz_bigband.R4** [tool] The bass drum is feathered outside figures: velocities at or under 0.35 except on marked figures and set-ups. *Check:* `groove.feathered_kick`. *Source:* Riley via JAZZ.md [R]; hand-tuned.
- **groove.jazz_bigband.R5** [tool] There is no backbeat outside a section the form marks `shout`: snare or tap hits on 2 and 4 stay at or under velocity 0.5 on average. *Check:* `groove.backbeat`. *Source:* JAZZ.md "Nearest wrong sounds" [R]; hand-tuned on combo sessions.
- **groove.jazz_bigband.R6** [tool] Fills are placed: each fill ends on a phrase line, a section line or a marked figure, and there are at most 2 per 8 bars outside the shout. *Check:* `groove.fill_rate`. *Source:* set-ups before figures and phrase ends (Yamaha [V]; Riley, Rayburn Wright via JAZZ.md [R]); the cap is hand-tuned (a chart has more to set up than a combo head).
- **groove.jazz_bigband.R7** [tool] The time-keeping voices are not one bar repeated: over any 16 bars the ride (or the brushes) uses at least 3 distinct bar patterns or 4 velocity levels. *Check:* `groove.pattern_variety`. *Source:* control-run1-analysis.md 4, 6 (measured on a combo) [R]; hand-tuned.
- **groove.jazz_bigband.R8** [tool] The drums follow the form's `drum_tools` per section. *Check:* `groove.tools_match_form`. *Source:* JAZZ.md checklist [R].
- **groove.jazz_bigband.R9** [judge] Ensemble figures are set up: before each marked ensemble figure (or run of figures) the drums play a set-up in the beat or two before it, or leave the space the tradition leaves; a figure that arrives with the time simply continuing is named in the ledger as intended. *Source:* Yamaha [V].
- **groove.jazz_bigband.R10** [judge] The drums do not fill through a soloist or the tune: in sections with a solo horn or the theme, fills sit at phrase ends and in the lead's rests. *Source:* Yamaha (figures may be left alone) [V]; Mossman (space for the soloist) [V].
- **groove.jazz_bigband.R11** [guide] Short notes of a figure go to the snare, long ones to a cymbal with the bass drum. *Source:* [B: big-band drumming practice; not opened]; mark as unverified.
- **groove.jazz_bigband.R12** [guide] The bigger the figure, the longer the set-up; a single off-beat push needs two eighths, the shout's entry can take a bar. *Source:* Yamaha; Rogers [V].
- **groove.jazz_bigband.R13** [guide] Play the chart's dynamics: lowest under the first solo bars, highest in the shout. *Source:* scoredchanges.com [V].

## Rule room

**Fixed 50% / free 50%.** The shared value. Fixed: the feel per player, catching ensemble figures, continuing time under solos, the feathered kick, the fill cap, the variety floor. Free: every pattern, fill, set-up and velocity.

## Shared rules, configured

| Rule | This genre's value | Source |
|---|---|---|
| groove.general.R1 | the table above | JAZZ.md [R] |
| groove.general.R2 | SD at most 10 ms; maximum 30 ms | Butterfield; Kilchenmann & Senn via JAZZ.md [R]; hand-tuned |
| groove.general.R4 | ghosts 0.15-0.3; at least 3 velocity levels | JAZZ.md [R] |
| groove.general.R6 | `warn`: press rolls and cymbal rolls are vocabulary | Riley [B] |
| groove.general.R10 | `loops.run_bars` over 8 bars | shared |

## Shared rules, overridden

- groove.general.R5: off. Reason: the time-keeping pattern is unsyncopated by design; the syncopation is in the horns' figures. `groove.syncopation_index` is `"off"`.
- groove.general.R8, R9: off. Reason: the bass is in Parts.
- groove.general.R11: off. Reason: the Song step holds the tempo and key lock.

## Ledger block, additions

- **Decisions:** the feel table; which marked figures are ensemble figures and how each is set up; where the fills are.
- **Locked:** every time-keeping player's `swing8` and `push_ms`.
- **Open items:** figures that could not be set up (for Parts: G → A).

## Checks needed

| Check id | What it measures | Value here | Threshold source | Rules |
|---|---|---|---|---|
| `groove.feel_declared` | per track, values in range for the tempo class | error | JAZZ.md; edges hand-tuned | R1 |
| `groove.figures_caught` (new) | share of Parts' marked ensemble figures with a drum hit at the same position | at least 90%; warn | Yamaha [V]; hand-tuned | R2 |
| `groove.time_continues` (new) | longest gap in the ride or sweep in solo and background sections | at most one beat; warn | Yamaha [V] | R3 |
| `groove.feathered_kick` | kick velocities outside figures and set-ups | at most 0.35; warn | Riley; hand-tuned | R4 |
| `groove.backbeat` | mean snare and tap velocity on 2 and 4 outside `shout` | at most 0.5; warn | combo sessions; hand-tuned | R5 |
| `groove.fill_rate` | fills per 8 bars; where they end | at most 2 outside the shout; on a line or a figure; warn | hand-tuned | R6 |
| `groove.pattern_variety` | bar patterns and velocity levels per 16 bars | at least 3 or 4; warn | combo control runs; hand-tuned | R7 |
| `groove.tools_match_form` | drum voices against `drum_tools` | match; error | JAZZ.md | R8 |
| `groove.microtiming_range`, `groove.humanize_structure`, `groove.velocity_levels`, `groove.roll_rate`, `ring.tone`, `loops.run_bars` | as shared, with the values above | see above | shared | shared R2-R4, R6, R7, R10 |

## Sources

- [V] Sammy K., Yamaha SupportED 2019; Rogers, "The Shout Chorus"; Wikipedia "Shout chorus"; scoredchanges.com; Mossman (URLs in [workflow.md](workflow.md)). [V, search summary only] Fidyk; Hudson Music.
- [R] docs/JAZZ.md "The swing feel in numbers", "Engine mapping", "Layer roles and the EQ map"; docs/v2/control-run1-analysis.md 4, 6, 7. Studies as cited in JAZZ.md "Sources".
- [B] J. Riley (1994), *The Art of Bop Drumming*; E. Thigpen (1981), *The Sound of Brushes*. Not re-opened.
