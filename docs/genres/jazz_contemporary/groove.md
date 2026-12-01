# Contemporary jazz: Groove (genre config)

Adds to [docs/steps/groove.md](../../steps/groove.md). Here Groove runs **merged with Harmony** as the step `cycle` ([workflow.md](workflow.md)) and is the genre's main compositional step. **The bass is in this layer.** Read [harmony.md](harmony.md) with this file: one agent writes both layers.

## What the step composes

1. **The meter and its grouping.** Any meter; an odd or long one is stated as groups of two and three (7/8 as 2+2+3, a grouping the study calls common; a 5/4 melody as 2+3+2+3 over a timeline of 1+2+2+2; an ostinato of 40 eighth notes as 6+7+5+4+6+7+5) [V: Orco 2025].
2. **The ostinato**: a bass line (and the kick with it), usually doubled or answered by the piano's left hand in Parts. Its pitches are the harmony ([harmony.md](harmony.md)); its rhythm states the grouping.
3. **The drum layer and its relation to the ostinato.** Three relations are documented:
   - *with the grouping*: the drums mark the same groups (in one analysed piece the drums follow the quarter- and half-note pulses of a quintuple meter, and the groove follows the melody) [V: Orco];
   - *across it*: a symmetrical layer, most often a 2/4 or 4/4 backbeat in the drum set, against the asymmetrical ostinato; the two realign after a countable number of repetitions (seven 5/8 bars and one 7/8 bar against a 12/8 backbeat; 6/16+6/16+7/16 against 4/4). In one piece the kick stays with the ostinato while cymbals and snare carry the backbeat [V: Schumann 2.8, 3.1, 3.2, 5.1];
   - *broken time*: the straight-eighth, ride-based feel of the ECM tradition: "even 8th notes", "light, airy", non-repetitive, "a possible suggestion of a backbeat", Brazilian-influenced, with a samba or baião figure in the feet as one option [V: Cruise Ship Drummer 2012; tutorial-level source].
4. **Cycles between layers.** A *complete* cycle runs until both layers return to a shared point of alignment; an *incomplete* one is cut before that, often to keep a four-bar phrase [V: Schumann, abstract, 1.2, 2.3].
5. **The feel.** Straight eighths by default. Solos in a funk feel measure as straight (long : short 1.01, middle half 0.99-1.07, 12 solos) [R: reference.md "Measured on the Weimar Jazz Database"]. A swing passage, where the piece has one, uses the measured swing feel [R: reference.md "The swing feel in numbers"].

## Shared rules, configured

| Rule | Value here | Source |
|---|---|---|
| groove.general.R1, feel ranges | straight sections: `swing8` 0.50-0.52 for kit and bass. Swing sections: the ride by tempo (0.67-0.70 at 100-170, falling to 0.57-0.60 at 200 and over), hi-hat foot -10 ms, bass with the ride | straight: Weimar funk-feel solos 1.01 [R]; the 0.52 ceiling hand-tuned. Swing: Friberg & Sundström 2002; Honing & de Haas 2008; Hofmann et al. 2017 [R: reference.md] |
| groove.general.R2, microtiming | SD at most 12 ms; maximum 30 ms | sourced direction (shared); no measurement of straight-eighth jazz time-keeping was read; hand-tuned |
| groove.general.R4 | at least 3 velocity levels on every kit voice with more than 8 hits per bar; ghosts 0.15-0.3 | [R: reference.md "Ghost notes"], hand-tuned there |
| groove.general.R5, syncopation | `warn` only, band 0 to the shared upper limit, and run only on sections in 4/4 | the index and its band were measured on funk and rock breaks in 4/4 (Witek et al. 2014); an odd grouping would be scored against a meter it does not have [I] |
| groove.general.R12, the hierarchy | the bass and kick state the grouping; one other voice (the backbeat, the ride, the hi-hat) answers it | [V: Schumann 5.1]; [I] |
| groove.general.R8, kick against bass | bass masked share at most 45% (shared) | hand-tuned (shared) |
| groove.general.R9, bass follows the chart | at least 60% of chord onsets carry the root or the chart's bass note | an ostinato outlines a chord over several notes; hand-tuned |
| groove.general.R10, `loops.run_bars` | over 12 bars on the groove alone; `warn` | an ostinato repeats by design; the limit is the DJ-genre value [R: PRODUCTION.md 4c], not calibrated on this genre |
| groove.general.R11 | this step locks tempo and key if it runs before Melody | [workflow.md](workflow.md) |

## Rules

- **groove.jazz_contemporary.R1** [tool] Every section's groove declares its meter and its grouping, and the grouping's groups sum to the bar (or to the declared cycle) in pulses. *Check:* `groove.meter_grouping`. *Source:* meters are heard and written as groupings [V: Orco 2025; Schumann].
- **groove.jazz_contemporary.R2** [tool] The grouping is audible in the low voices: in at least 80% of the bars of a section, the bass or the kick has an onset on the first pulse of every group. Sections declared `broken` or `float` are exempt. *Check:* `groove.grouping_cued`. *Source:* sufficiently strong cues from drums and bass let a listener re-synchronise with the meter [V: Orco, paraphrased]; the 80% share is hand-tuned.
- **groove.jazz_contemporary.R3** [tool] Where two layers of different lengths are declared, the layer lengths and their point of realignment are stated in pulses, the realignment falls on a phrase line of at most 8 bars of the longer layer or 64 pulses (whichever the section declares), or the cycle is marked `incomplete` with the pulse where it is cut. *Check:* `groove.cycle_alignment`. *Source:* complete and incomplete cycles; cycles cut to keep four-bar phrases [V: Schumann 1.2, 2.3]; 4- and 8-measure hypermeter [V: Orco]; the 8-bar limit is hand-tuned.
- **groove.jazz_contemporary.R4** [tool] Straight sections are straight: no kit or bass voice has a `swing8` above 0.52, and the engine's 16th `swing` is at most 0.54. *Check:* `groove.feel_declared`. *Source:* "even 8th notes" [V: Cruise Ship Drummer 2012]; measured straight eighths in funk-feel solos [R: reference.md]; the tolerances are hand-tuned.
- **groove.jazz_contemporary.R5** [judge] The ledger states, for every section, which of the three relations the drums have to the ostinato (with the grouping, across it, broken time) and the kit's patterns agree: "with" shows accents on the group starts, "across" shows a regular pattern of a different length, "broken" shows no pattern repeated for more than two bars. *Source:* [V: Orco; Schumann 2.8; Cruise Ship Drummer 2012].
- **groove.jazz_contemporary.R6** [judge] Where the meter or the tempo changes between sections, the ledger states the pivot: the pulse that stays equal, or the ratio of the modulation (a subdivision regrouped, or a tuplet becoming the new pulse). *Source:* two methods of metric modulation, by subdivision grouping and by tuplet grouping [V: Orco].
- **groove.jazz_contemporary.R7** [tool] In sections declared `swing`, the bass walks or plays a two-feel from the chart: chord tones on at least 85% of beats 1 and 3, the foot hi-hat on 2 and 4, and the ride's ratio from the tempo table. *Checks:* `bass.follows_chart`, `groove.feel_declared`. *Source:* [R: reference.md "Per player" (Riley 1994; Wikipedia "Walking bass"; Friberg & Sundström 2002)]; the share is hand-tuned.
- **groove.jazz_contemporary.R8** [judge] (the merge) The ostinato and the chart are one design: the ledger states the cell in one line (grouping, the bass's pitches, the chord or mode they outline), and the harmony layer's chord onsets fall on group starts of that cell or are marked `anticipation`. *Source:* bar lengths set by harmonic and melodic content [V: Schumann 2.8]; [workflow.md](workflow.md), "Groove and Harmony as one step".
- **groove.jazz_contemporary.R9** [guide] Write the cell so that it can be sung: two or three pitches, one long group. If it cannot be clapped after two hearings it is a pattern, not a groove. *Source:* melody.general.R14; musicians train groupings by singing, clapping and tapping them [V: Orco].
- **groove.jazz_contemporary.R10** [guide] Give the drummer a second relation for a later section: with the grouping in the theme, across it under the solo. The change of relation is the strongest form device this genre has. *Source:* a later section splits or changes the second layer [V: Schumann 3.1]; [I].
- **groove.jazz_contemporary.R11** [guide] Reduce a cell when it returns (5 to 4, 7 to 5, 5 to 3): it reads as the same idea moving faster. *Source:* developmental cycles with non-even diminution [V: Schumann 2.7].
- **groove.jazz_contemporary.R12** [guide] Keep the hi-hat or the ride as the listener's ruler when the kick and bass are at their most irregular. *Source:* [V: Schumann 5.1 (cymbals and snare on the backbeat, kick with the ostinato)]; [I].
- **groove.jazz_contemporary.R13** [guide] In 4/4 pieces the interest moves to displacement and cross-rhythm: a three-against-four figure in one voice, a bar-line shifted by an eighth. *Source:* "displacing things within the context of standard forms" [V: Orco, quoting a musician]; groove.general.R19.

## Rule room

**Fixed 50% / free 50%**, as shared (inferred). Fixed: a declared meter and grouping that sum to the bar or cycle, the grouping audible in the low voices, stated layer lengths and their realignment, straight sections straight, the drums' stated relation to the ostinato, a stated pivot where meter or tempo changes, the swing recipe in sections declared `swing`, the ostinato and the chart as one design. Free: the meter, the grouping and the cell themselves, every pattern, every fill, every velocity. The step runs merged with Harmony as `cycle`; each layer keeps its own value (hand-tuned for the merge). First value; derivation of the shared values: [control-run1-analysis.md](../../v2/control-run1-analysis.md).

## Checks needed

| Check id | What it measures | Default here | Threshold source | Rules |
|---|---|---|---|---|
| `groove.meter_grouping` (new) | per section: a meter, a grouping, and the sum of the groups against the bar or cycle length in pulses | equal; error | Orco; Schumann | R1 |
| `groove.grouping_cued` (new) | share of bars in which bass or kick has an onset on every group start | at least 80%; warn | Orco; share hand-tuned | R2 |
| `groove.cycle_alignment` (new) | for declared layer pairs: least common multiple of the layer lengths against the declared realignment point and the phrase limit; or an `incomplete` mark with its cut | realignment within 8 bars or 64 pulses, or marked; error | Schumann; limit hand-tuned | R3 |
| `groove.feel_declared` | per voice: `swing8`, placement, humanizing; straight sections at most 0.52; swing sections by the tempo table | error | reference.md; tolerances hand-tuned | R4, R7; groove.general.R1 |
| `bass.follows_chart` | root or chart bass note on chord onsets; in `swing` sections chord tones on beats 1 and 3 | at least 60%; at least 85%; warn | hand-tuned | R7; groove.general.R9 |
| `groove.microtiming_range` | SD and maximum per voice | 12 ms; 30 ms; error | hand-tuned | groove.general.R2 |
| `groove.syncopation_index` | 4/4 sections only | warn | config above | groove.general.R5 |
| `clarity.masked_share` | bass against kick | at most 45%; warn | shared | groove.general.R8 |
| `loops.run_bars` | on the groove alone | over 12 bars; warn | not calibrated on this genre | groove.general.R10 |
| `groove.humanize_structure`, `groove.velocity_levels`, `groove.roll_rate`, `ring.tone`, `ledger.tempo_key_lock` | as shared | shared | shared | groove.general |

## Sources

[V] Orco 2025; Schumann; "A crash course in the ECM feel", Cruise Ship Drummer! 2012: https://cruiseshipdrummer.com/2012/02/22/a-crash-course-in-the-ecm-feel/ (a drum educator's blog: tutorial-level). [R] [reference.md](reference.md); docs/PRODUCTION.md 4c; docs/steps/groove.md.
