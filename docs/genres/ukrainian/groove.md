# Ukrainian folk for trap: Groove (genre config)

Adds to [docs/steps/groove.md](../../steps/groove.md). The trap kit and the 808 against the folk cell. **The 808 is written here** (kick and 808 are one unit: [workflow.md](workflow.md) "Where the bass lives"). Tempo and key are locked by Melody; if the groove cannot work at the locked tempo, queue Melody (the G ↔ M loop-back). Tags: [V] verified, [B] book, [R] sourced or measured, [I] inference, hand-tuned (docs/steps/README.md "Evidence labels"); an id such as S3 names the source in the genre README.

## The trap side

- **Half time:** 130-160 bpm written, felt at 65-80; snare or clap on beat 3 of each written bar; hats on eighths or sixteenths with rolls (1/32, sixteenth triplets, 1/64 bursts) and pitched rolls [R S44]. A worked example sets 140 bpm, builds a two-bar drum pattern first and turns closed hats into rolls of three 32nd notes [V S11].
- **Feel:** trap is mostly straight (swing 50-52%), with swing kept for hat rolls [R S69]. Main hits at velocity 0.85-1.0, offbeat hats lower, ghost snares 0.3-0.45 [R S69].
- **The 808** is a bass instrument tuned to the key, not a drum: long decay for weight, short for bounce; glides are the signature slide (up: lift; down: sinking); saturation gives it harmonics for small speakers [R S43]. It is added to the drum pattern and its line is kept simple, built on how it meets the drums [V S11]; it commonly follows the kick [R S70].
- **Kick against 808:** either the kick is short and clicky and the 808 follows it, or the 808 ducks under the kick; never both at 50-60 Hz at the same instant [R S43]. A kick tuned to 52 Hz fought the 808 (a +16 dB spike at 50 Hz in a trial master) and was moved to 62 Hz [R S71]. A shorter kick tail under the 808 helped (0.45 to 0.28 s; 0.35 to 0.22 s) [R S72].
- **Rolls point at something**: a hat roll accents the beat it lands on [R S44].

## The folk side

**Rhythm material** [R S73]:
- **Kolomyika** (Hutsul, Carpathian): duple time, a short driving phrase on lines of 4+4+6 syllables; fast, and also slow (protyazhni). The hutsulka is faster and later and often closes a dance after the kolomyika's climax; a slow introduction in 3/4 or 6/8 can precede the kolomyika. The sources give syllable counts, not a drum pattern: a 4+4+6 accent grouping in hats or plucked strings is this config's application [I].
- **Hopak**: energetic, leaping 2/4. At high tempo it reads as celebration or as martial pride.
- **Dumy and laments**: free, recitative, rubato over a drone; no groove. Where one is quoted, the kit rests or holds (see [form.md](form.md)).
- **Dance music accelerates during the piece** (the troisti muzyky habit): a tempo ramp belongs to Form; the groove must survive it.
- **Text accents set against the metre** in dance songs; Lemko material has "characteristically swift tempos ... based on dance rhythms"; left-bank long songs change metre often.
- **Troisti muzyky**: violin + sopilka + buben, violin + tsymbaly + buben, or violin + accordion + buben: the frame drum is the band's only percussion.

**Two time feels as meaning** (tested): machine elements locked dead to the grid, human elements played late; the contrast reads at once as mechanical against alive [R S9].

## Rules

- **groove.ukrainian.R1** [tool] Every rhythm voice declares its feel inside these ranges: kick, snare, clap and 808 straight (swing 50-52%), placement 0 ms unless declared; hats straight sixteenths; rolls as accents; folk percussion and plucked afterbeats may sit 0-30 ms late with consistent placement or structured drift. *Check:* `groove.feel_declared`. *Source:* [R S74, S75]; the 30 ms ceiling is hand-tuned.
- **groove.ukrainian.R2** [tool] In sections where the kit plays, the snare or clap falls on beat 3 of the written bar in at least 80% of bars; other placements are additions. Sections marked as an acoustic strand or `kit: out` are exempt. *Check:* `groove.backbeat_position`. *Source:* [R S44, S76]; 80% is hand-tuned.
- **groove.ukrainian.R3** [tool] The folk cell or feel the Melody and Groove ledger blocks name is in the patterns: in the hook sections at least one percussion or accompaniment voice carries its accent grouping in at least half of the bars. Declared `plain trap` is exempt. *Check:* `groove.cell_present`. *Source:* [R S77]; the share is hand-tuned; warn.
- **groove.ukrainian.R4** [tool] The low end is one instrument: the 808's masked share against the kick is at most 45%; the 808 plays the chart's root or bass note, or the drone's pitch class, on at least 80% of chord onsets; and over any 8 bars the 808 sounds at least two different pitches (unless the section is marked `808: one note` with a reason). *Checks:* `clarity.masked_share`, `bass.follows_chart`, `groove.bass_pitch_variety`. *Source:* 59% masked was a fault, 31% after the fix [R S72]; a one-note 808 left gaps in the low spectrum that the master filled with +4 dB lifts [R S78]; values hand-tuned; warn.
- **groove.ukrainian.R5** [tool] No low voice (kick, stomp, tom, bass drum) hits every quarter note at one velocity for more than 4 bars, unless the section declares `march: intended`. *Check:* `groove.even_quarters`. *Source:* [R S49]; a kick on 1 and 3 drifted toward a soldier's two-step [R S79]; 4 bars is hand-tuned; warn.
- **groove.ukrainian.R6** [judge] The ledger names the groove's folk cell truthfully: the dance or song type and its grouping (for example "kolomyika, 4+4+6"), or "plain half-time trap" by choice. *Source:* [R S80, S20].
- **groove.ukrainian.R7** [guide] Give each side of a two-force track its own time feel: the machine on the grid, the people late. *Source:* [R S81].
- **groove.ukrainian.R8** [guide] Let bandura or tsymbaly play a rhythm figure inside the beat, as a hat or a rim would. *Source:* [R S46].
- **groove.ukrainian.R9** [guide] Sometimes the strongest 808 moment is the silence before it returns; a missing kick on the 1 after a fill hits harder than a kick. *Source:* [R S82].
- **groove.ukrainian.R10** [guide] Sliding 808s with off-placed snares and triplet hats (drill) read as tension and threat: a drill verse turned into menace in a tested track. *Source:* [R S44, S83].

## Rule room

**Fixed 50% / free 50%**, as shared (inferred). Fixed: the half-time backbeat as a placement share, the feel ranges, the low-end bounds, the presence of the named cell. Free: every pattern, every roll and fill, the velocities, the 808's line and glides.

## Shared rules, configured

| Shared rule | Value in this genre | Source |
|---|---|---|
| groove.general.R2 | microtiming SD at most 15 ms and single onsets at most 40 ms for kit voices (shared defaults) | shared; hand-tuned |
| groove.general.R4 | main hits 0.85-1.0; ghost notes 0.30-0.45; the kick, the 808 and machine-world voices may be declared mechanical | [R S69]; [R S49] |
| groove.general.R6 | applies to clap and snare; hat rolls up to 1/64 are the idiom and exempt | [R S44] |
| groove.general.R8 | 808 against kick: at most 45% masked | [R S72]; hand-tuned |
| groove.general.R10 | `loops.run_bars`: over 8 bars (a song genre) | [R S84]; [R S85] |

## Shared rules, overridden

- groove.general.R11 (tempo and key lock): off. Reason: Melody is the first musical step and locks both; Groove may queue Melody to move the tempo inside 130-160 (groove.general.R20).

## Checks needed

| Check id | What it measures | Threshold in this genre | Threshold source | Rules |
|---|---|---|---|---|
| `groove.feel_declared` | swing, placement and humanizing per rhythm voice, inside the ranges above | kit 50-52% swing; folk voices 0-30 ms late; error | [R S69]; ceiling hand-tuned | R1 |
| `groove.backbeat_position` | **new.** Share of bars (kit sections) with a snare or clap onset on beat 3 | at least 80%; warn | [R S44]; share hand-tuned | R2 |
| `groove.cell_present` | **new.** Share of hook bars in which a voice's accents match the declared grouping (accent positions given in the ledger as step indices) | at least 50%; warn | hand-tuned | R3 |
| `clarity.masked_share` | existing: the 808's masked share against the kick | at most 45%; warn | [R S72]; hand-tuned | R4 |
| `bass.follows_chart` | the 808 on chord onsets: root, the chart's bass note, or the drone's pitch class | at least 80%; warn | hand-tuned (shared) | R4 |
| `groove.bass_pitch_variety` | **new.** Distinct 808 pitch classes per 8 bars | at least 2; warn | [R S78]; hand-tuned | R4 |
| `groove.even_quarters` | **new.** Longest run of bars in which one low voice hits all four quarters at one velocity | at most 4 bars; warn | [R S86]; hand-tuned | R5 |
| `loops.run_bars` | existing `listen --loops` | over 8 bars | [R S84] | groove.general.R10 |

