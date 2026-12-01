# Trance: Form

Genre config for step 6 (Form). Read the shared doc [docs/steps/form.md](../../steps/form.md) first and whole; this file holds only what trance adds or changes. Where the two disagree, this file wins.

Evidence tags as in [docs/steps/README.md](../../steps/README.md): [R] sourced, [M] measured, [S] a practitioner source, [V] verified, [B] a book, [I] inference, hand-tuned (a starting value that moves with the owner's verdicts). An id after the tag (S6) names the source group; the full citations are in this genre's README.

The form is the break routine, twice: breakdown, build, drop. It is the engine of euphoria [S S4].

## The extended cut

Sourced template (bars): DJ intro 16-32, theme 16-32, build 8-16, first drop 16-32, **breakdown 16-64** (typically 32), build 8-16, main drop 32-64, DJ outro 16-32 [S S1].

Spectre's extended shape [R S1, S2]; hand-tuned:

**Spectre's extended shape** (6:00-8:00; at 138 bpm a bar is 1.74 s, so 232 bars is about 6:43): DJ intro 32 (kick, bass, hats; a filtered hint of the theme in the second 16), groove and theme 32, build 8, first drop 32, **breakdown 32** (no kick: pads, piano or the vocal-like lead, the theme stated slowly), **build 16** (snare roll 4ths, 8ths, 16ths, then 32nds; riser; high-pass sweep on the music; pitch rise; one beat of silence), **main drop 48** (full lead and chords, everything back, a second wave that goes further than the first), DJ outro 32 (back to drums and bass). Structure detail of the build is craft, unsourced.

By strand: `mainfloor` keeps the classic routine; `progressive` one breakdown of 16-32 bars in which the ostinato keeps running, peaks made by widening; `hard` 32-64-bar drops and functional breaks; `melodic_techno` / hypnotic short or almost no breakdowns, change inside sounds [S S10].

## The radio cut (only when the brief's `cut` is `radio`)

**Spectre's radio shape** (a starting point; at 138 bpm, 120 bars = 3:29; allowed 3:00-4:00, aim 3:15-3:50, the measured middle half):
| Section | Bars | Starts | What it does |
|---|---|---|---|
| intro | 8 | 0:00 | something that belongs to THIS track within 5-15 s (the motif, the voice, a filtered drop texture), not drums for DJs |
| theme / groove | 8-16 | 0:14 | kick, bass and the theme, at less than full power |
| build | 8 | 0:42 | snare roll, riser, sweep, a gap |
| first drop | 16 | 0:56 | the hook, held below the main drop |
| breakdown | 16 (max 24) | 1:23 | no kick; the theme exposed |
| build | 8 | 1:51 | the bigger build |
| main drop | 32 | 2:05 | the hook at full power, a second half that goes further |
| outro | 4-16 | 3:01 | a hard end or a short tail |

How the form is compressed: the DJ ends go; the breakdown shrinks to 16 bars (24 at most) but does not vanish; builds are 8 bars; two drops around one breakdown; the first drop lands at about 0:40-1:05; a hard end, a short tail or an early fade. Measured: 177 paired releases keep a median 52% of the extended mix's length [M S2].

## What the owner's ear and earlier tracks taught

- "In previous trance songs the respiro moments (breakdowns) are dull, while in real songs they are used for tension build-up", and loops "go way too long before breaking or releasing the tension" [R S13]. A breakdown is quiet in level and rising in tension.
- Peaks come from the music, not the drums: with kick and bass constant from bar 17 to 200 the first full render was a flat ruler [R S13].
- Hold the hook back (80 bars in an extended mix) and keep the first drop in a smaller room; true silence for the bar before a release; a breakdown that starts from almost nothing [R S13].
- The only broad swap among the liked tracks (a breakdown into a third build) was prepared [R S13].

## Shared rules, configured

| Shared rule | Value here | Source |
|---|---|---|
| form.general.R1 phrase unit and length | 8 bars (work in 16-bar blocks; builds may be 8); total by cut: 6:00-7:30 or 3:00-4:00 | [M/S S1, S2] |
| form.general.R3 `form.energy_curve` | span at least 4 LU (shared); one track's breakdown to peak measured -12.4 to -7.9 LUFS | [R S13]; floor hand-tuned |
| form.general.R6 `events.drought_bars`, `events.highlight_drought`, `loops.run_bars` | 16; 32; 12 bars. DJ intro and outro reported, not flagged | [R S13] |
| form.general.R7 `tension.respiro_rise` | on | [R S13] |

## Rules

- **form.trance.R1** [tool] Extended cut: the first and last sections are DJ ends of 16-32 bars with drums and bass (a filtered hint of the theme is allowed in the intro's second half). Radio cut: no DJ ends; the intro is at most 8 bars and carries something that belongs to this track. *Check:* `form.dj_ends` (configured per cut). *Source:* [S S1, S2].
- **form.trance.R2** [tool] The break routine exists: at least one section typed `breakdown` without the kick (extended 16-64 bars; radio 16, at most 24), followed by a `build` (8-16 bars; radio 8) and a `drop` of at least 32 bars. Exempt: `strand_detail` `hypnotic`. *Check:* `form.break_routine` (new). *Source:* [S S1, S2, S4, S10].
- **form.trance.R3** [tool] Radio cut: the first drop begins between 0:40 and 1:05; there are two drops and one breakdown. *Check:* `form.radio_shape` (new). *Source:* [R S2]; hand-tuned.
- **form.trance.R4** [tool] Every breakdown and build rises into what follows. *Check:* `tension.respiro_rise`. *Source:* [S S13, S4].
- **form.trance.R5** [tool] One tempo: the form declares no tempo change. *Check:* `groove.tempo_constant`. *Source:* [I].
- **form.trance.R6** [judge] The main drop goes further than the first: the ledger names what it adds (the lead an octave up, a new top note, a suspension resolving, a wider stack, the theme whole for the first time) and the layers or the in/out map show it. Louder alone does not pass. *Source:* [S/M S4, S1, S13].
- **form.trance.R7** [guide] Tease the breakdown: strip to strings, effects and the theme, then bring parts back every couple of bars. Introduce new layers with an incidental. *Source:* [S S1, S2].
- **form.trance.R8** [guide] In the `progressive` strand the peak is a widening, not an impact: layers arrive over bars, nothing is "dropped" that was not already present in some form. *Source:* [R S10, S13]; hand-tuned.
- **form.trance.R9** [guide] In a radio cut keep the main drop and shorten the first: the drop after the breakdown is the release the track exists for. *Source:* [R S2]; hand-tuned.
- **form.trance.R10** [guide] Balance the rhythm section before arranging by subtraction: a subtraction is heard only against a level the music sets. *Source:* [R S13].

## Rule room

**Fixed 75% / free 25%**, as shared (tested and inferred). Fixed: the cut's ends, the break routine, rising breakdowns, a main drop that adds something named. Free: section counts and lengths inside the ranges, where the peak sits, how it is reached. First value; derivation of the shared values: [control-run1-analysis.md](../../v2/control-run1-analysis.md).

## Checks needed

| Check id | What it measures here | Value, severity | Threshold source | Rules |
|---|---|---|---|---|
| `form.dj_ends` | extended: first and last section length and the roles sounding; radio: intro length | extended 16-32 bars each, drums and bass; radio intro at most 8 bars; error | [S S1, S2] | R1 |
| `form.break_routine` | sections typed breakdown, build, drop in that order; their lengths; kick absent in the breakdown | lengths per cut as in R2; error | [S S1] | R2 |
| `form.radio_shape` | time of the first drop's first bar; number of drops and breakdowns | 0:40-1:05; 2 and 1; warn | [R S2]; hand-tuned (derived) | R3 |
| `tension.respiro_rise` | existing | existing thresholds; warn at Form, error after Detail | [R S13] | R4 |
| `groove.tempo_constant` | see groove.md | error | [I] | R5 |
