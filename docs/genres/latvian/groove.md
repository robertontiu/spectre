# Latvian folk for trap: Groove (genre config)

Adds to [docs/steps/groove.md](../../steps/groove.md). The trap kit and the 808 against the folk cell. **The 808 is written here** (kick and 808 are one unit: [workflow.md](workflow.md) "Where the bass lives"). Tempo and key are locked by Melody; if the groove cannot work at the locked tempo, queue Melody (the G ↔ M loop-back). Evidence labels as in [docs/steps/README.md](../../steps/README.md): [V] verified in this research session (2026-11-30), [R] sourced or measured in this repository, [I] inference, hand-tuned. "reference.md" is the v1 research, carried whole: open the section a rule names.

## The trap side

- **Half time:** 130-160 bpm written, felt at 65-80; snare or clap on beat 3 of each written bar; hats on eighths or sixteenths with rolls (1/32, sixteenth triplets, 1/64 bursts) and pitched rolls [R: CRAFT.md 2]. A worked example sets 140 bpm, builds a two-bar drum pattern first and turns closed hats into rolls of three 32nd notes [V: Native Instruments].
- **Feel:** trap is mostly straight (swing 50-52%), with swing kept for hat rolls [R: CRAFT.md 1]. Main hits at velocity 0.85-1.0, offbeat hats lower, ghost snares 0.3-0.45 [R: CRAFT.md 1].
- **The 808** is a bass instrument tuned to the key, not a drum: long decay for weight, short for bounce; glides are the signature slide (up: lift; down: sinking); saturation gives it harmonics for small speakers [R: CRAFT.md 3]. It is added to the drum pattern and its line is kept simple, built on how it meets the drums [V: Native Instruments]; it commonly follows the kick [R: producer-workflow.md 5].
- **Kick against 808:** either the kick is short and clicky and the 808 follows it, or the 808 ducks under the kick; never both at 50-60 Hz at the same instant [R: CRAFT.md 3]. A kick tuned to 52 Hz fought the 808 (a +16 dB spike at 50 Hz in a trial master) and was moved to 62 Hz [R: LESSONS.md session 002]. A shorter kick tail under the 808 helped (0.45 to 0.28 s; 0.35 to 0.22 s) [R: LESSONS.md remix pass].
- **Rolls point at something**: a hat roll accents the beat it lands on [R: CRAFT.md 2].

## The folk side

**Rhythm material** [R: reference.md "Modes and rhythm", "What session 006 learned", "Metre and mode across regions"]:
- **The trochee**: strong-weak pairs on the beats in the group sections, in a loose 2/4. Even metres (2/4, 3/4, 6/8) dominate the brief's material; sung songs with shifting metres (5/8, 5/4, 7/8, 2/4+3/4, 4/8+5/8) are documented, with weaker evidence. A pattern bar is four beats, so a 5/8 or 7/8 bar is written as its own step grid.
- **The triplet sway** (session 006): eighth-note triplets in the hats and the trīdeksnis gave a crowd swaying arm in arm. Stab and drum patterns follow the step grid: 12 steps = eighth-note triplets. This is a session device, not a documented folk rhythm [R: LESSONS.md session 006].
- **What marched:** a kick on 1 and 3 drifted toward a soldier's two-step and was moved; straight eighths and quarters march [R: LESSONS.md].
- **The trīdeksnis** rings about 0.4 s above 5 kHz: on beat 1 only, away from the snare, or it glitters into a crash.
- **The syllabic drone** (drone voices speaking the text on one pitch) is a rhythm in itself; massed bagpipes and big drums are the "etnotranss" band sound (Auļi).

## Rules

- **groove.latvian.R1** [tool] Every rhythm voice declares its feel inside these ranges: kick, snare, clap and 808 straight (swing 50-52%), placement 0 ms unless declared; hats eighth-note triplets on a 12-step grid for the sway, or straight sixteenths; folk percussion and plucked afterbeats may sit 0-30 ms late with consistent placement or structured drift. *Check:* `groove.feel_declared`. *Source:* [R: CRAFT.md 1 (trap swing 50-52%; a snare 5-15 ms late reads laid back); LESSONS.md sessions 005, 008 (human parts 20-30 ms behind)]; the 30 ms ceiling is hand-tuned.
- **groove.latvian.R2** [tool] In sections where the kit plays, the snare or clap falls on beat 3 of the written bar in at least 80% of bars; other placements are additions. Sections marked as an acoustic strand or `kit: out` are exempt. *Check:* `groove.backbeat_position`. *Source:* [R: CRAFT.md 2; engine/genres.json `hiphop` ("backbeat ... on 3 in half-time trap")]; 80% is hand-tuned.
- **groove.latvian.R3** [tool] The folk cell or feel the Melody and Groove ledger blocks name is in the patterns: in the hook sections at least one percussion or accompaniment voice carries its accent grouping in at least half of the bars. Declared `plain trap` is exempt. *Check:* `groove.cell_present`. *Source:* "a folk rhythm can carry the theme" [R: LESSONS.md 004]; the share is hand-tuned; warn.
- **groove.latvian.R4** [tool] The low end is one instrument: the 808's masked share against the kick is at most 45%; the 808 plays the chart's root or bass note, or the drone's pitch class, on at least 80% of chord onsets; and over any 8 bars the 808 sounds at least two different pitches (unless the section is marked `808: one note` with a reason). *Checks:* `clarity.masked_share`, `bass.follows_chart`, `groove.bass_pitch_variety`. *Source:* 59% masked was a fault, 31% after the fix [R: LESSONS.md remix pass]; a one-note 808 left gaps in the low spectrum that the master filled with +4 dB lifts [R: LESSONS.md session 005]; values hand-tuned; warn.
- **groove.latvian.R5** [tool] No low voice (kick, stomp, tom, bass drum) hits every quarter note at one velocity for more than 4 bars, unless the section declares `march: intended`. *Check:* `groove.even_quarters`. *Source:* "an even stomp on every quarter reads as an army" [R: LESSONS.md 005]; a kick on 1 and 3 drifted toward a soldier's two-step [R: LESSONS.md 006]; 4 bars is hand-tuned; warn.
- **groove.latvian.R6** [judge] The ledger names the groove's folk cell truthfully: the metre and feel (for example "trochaic pairs under a triplet sway", "loose 2/4"), or "plain half-time trap" by choice. *Source:* [R: LESSONS.md "Triplets sway, straight 8ths and quarters march (006)"; reference.md "What session 006 learned"].
- **groove.latvian.R7** [guide] Put the sway in the high voices (hats, jingles) and keep the low end sparse: a crowd leans, it does not step. *Source:* [R: LESSONS.md session 006].
- **groove.latvian.R8** [guide] Keep the trīdeksnis to beat 1 and off the snare. *Source:* [R: reference.md "What session 006 learned"].
- **groove.latvian.R9** [guide] Sometimes the strongest 808 moment is the silence before it returns; a missing kick on the 1 after a fill hits harder than a kick. *Source:* [R: CRAFT.md 1, 3].
- **groove.latvian.R10** [guide] Sliding 808s with off-placed snares and triplet hats (drill) read as tension and threat: a drill verse turned into menace in session 004. *Source:* [R: CRAFT.md 2; LESSONS.md session 004].

## Rule room

**Fixed 50% / free 50%**, as shared (inferred). Fixed: the half-time backbeat as a placement share, the feel ranges, the low-end bounds, the presence of the named cell. Free: every pattern, every roll and fill, the velocities, the 808's line and glides. First value; derivation of the shared values: [control-run1-analysis.md](../../v2/control-run1-analysis.md).

## Shared rules, configured

| Shared rule | Value in this genre | Source |
|---|---|---|
| groove.general.R2 | microtiming SD at most 15 ms and single onsets at most 40 ms for kit voices (shared defaults) | shared; hand-tuned |
| groove.general.R4 | main hits 0.85-1.0; ghost notes 0.30-0.45; the kick, the 808 and machine-world voices may be declared mechanical | CRAFT.md 1 [R]; LESSONS.md 005 [R] |
| groove.general.R6 | applies to clap and snare; hat rolls up to 1/64 are the idiom and exempt | CRAFT.md 2 [R] |
| groove.general.R8 | 808 against kick: at most 45% masked | LESSONS.md remix pass [R]; hand-tuned |
| groove.general.R10 | `loops.run_bars`: over 8 bars (a song genre) | PRODUCTION.md 4c [R]; CRAFT.md 6: change something every 4-8 bars |

## Shared rules, overridden

- groove.general.R11 (tempo and key lock): off. Reason: Melody is the first musical step and locks both; Groove may queue Melody to move the tempo inside 130-160 (groove.general.R20).

## Checks needed

| Check id | What it measures | Threshold in this genre | Threshold source | Rules |
|---|---|---|---|---|
| `groove.feel_declared` | swing, placement and humanizing per rhythm voice, inside the ranges above | kit 50-52% swing; folk voices 0-30 ms late; error | CRAFT.md 1; ceiling hand-tuned | R1 |
| `groove.backbeat_position` | **new.** Share of bars (kit sections) with a snare or clap onset on beat 3 | at least 80%; warn | CRAFT.md 2; share hand-tuned | R2 |
| `groove.cell_present` | **new.** Share of hook bars in which a voice's accents match the declared grouping (accent positions given in the ledger as step indices) | at least 50%; warn | hand-tuned | R3 |
| `clarity.masked_share` | existing: the 808's masked share against the kick | at most 45%; warn | LESSONS.md remix pass; hand-tuned | R4 |
| `bass.follows_chart` | the 808 on chord onsets: root, the chart's bass note, or the drone's pitch class | at least 80%; warn | hand-tuned (shared) | R4 |
| `groove.bass_pitch_variety` | **new.** Distinct 808 pitch classes per 8 bars | at least 2; warn | LESSONS.md session 005; hand-tuned | R4 |
| `groove.even_quarters` | **new.** Longest run of bars in which one low voice hits all four quarters at one velocity | at most 4 bars; warn | LESSONS.md 005, 006; hand-tuned | R5 |
| `loops.run_bars` | existing `listen --loops` | over 8 bars | PRODUCTION.md 4c | groove.general.R10 |

## Sources

- [R] docs/LATVIAN.md in [reference.md](reference.md); docs/CRAFT.md 1-3; docs/LESSONS.md sessions 002, 004-006, the remix pass; engine/genres.json `trap`, `hiphop`; docs/v2/producer-workflow.md 5.
- [V] Native Instruments, "How to make a trap beat": https://www.native-instruments.com/blogs/blog/how-to-make-a-trap-beat
