# Trance: Form

Genre config for step 6 (Form). Read the shared doc [docs/steps/form.md](../../steps/form.md) first and whole; this file holds only what trance adds or changes. Where the two disagree, this file wins.

Evidence: [reference.md](reference.md) is the v1 brief carried whole; sections are cited by title. Labels: [V] [B] [R] [I] and hand-tuned as in [docs/steps/README.md](../../steps/README.md); [M] measured, [S] a named source, [H] hand-tuned are the v1 brief's own labels, kept where a value is carried over.

The form is the break routine, twice: breakdown, build, drop. It is the engine of euphoria [R: reference.md "Ecstasy and euphoria" (Solberg & Dibben 2019)] [S].

## The extended cut

Sourced template (bars): DJ intro 16-32, theme 16-32, build 8-16, first drop 16-32, **breakdown 16-64** (typically 32), build 8-16, main drop 32-64, DJ outro 16-32 [R: reference.md "Configuration", Form (BeatKey; Mixgraph; Wikipedia)] [S].

Spectre's extended shape [R: reference.md "Arrangement and the radio edit"; build detail is craft, unsourced: H]:

**Spectre's extended shape** (6:00-8:00; at 138 bpm a bar is 1.74 s, so 232 bars is about 6:43): DJ intro 32 (kick, bass, hats; a filtered hint of the theme in the second 16), groove and theme 32, build 8, first drop 32, **breakdown 32** (no kick: pads, piano or the vocal-like lead, the theme stated slowly), **build 16** (snare roll 4ths, 8ths, 16ths, then 32nds; riser; high-pass sweep on the music; pitch rise; one beat of silence), **main drop 48** (full lead and chords, everything back, a second wave that goes further than the first), DJ outro 32 (back to drums and bass). Structure detail of the build is craft, unsourced.

By strand: `mainfloor` keeps the classic routine; `progressive` one breakdown of 16-32 bars in which the ostinato keeps running, peaks made by widening; `hard` 32-64-bar drops and functional breaks; `melodic_techno` / hypnotic short or almost no breakdowns, change inside sounds [R: reference.md E, F, G row 9, H] [S].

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

How the form is compressed: the DJ ends go; the breakdown shrinks to 16 bars (24 at most) but does not vanish; builds are 8 bars; two drops around one breakdown; the first drop lands at about 0:40-1:05; a hard end, a short tail or an early fade. The measurements and the reasoning (177 paired releases keep a median 52%) are in reference.md "Radio edit".

## What the owner's ear and the sessions taught

- "In previous trance songs the respiro moments (breakdowns) are dull, while in real songs they are used for tension build-up", and loops "go way too long before breaking or releasing the tension" [R: PRODUCTION.md 4c]. A breakdown is quiet in level and rising in tension.
- Peaks come from the music, not the drums: with kick and bass constant from bar 17 to 200 the first full render was a flat ruler [R: LESSONS.md session 016].
- Hold the hook back (80 bars in an extended mix) and keep the first drop in a smaller room; true silence for the bar before a release; a breakdown that starts from almost nothing [R: reference.md "What session 007 learned"].
- The only broad swap among the liked tracks (First Light's breakdown into its third build) was prepared [R: PRODUCTION.md 4b, calibration].

## Shared rules, configured

| Shared rule | Value here | Source |
|---|---|---|
| form.general.R1 phrase unit and length | 8 bars (work in 16-bar blocks; builds may be 8); total by cut: 6:00-7:30 or 3:00-4:00 | [R: reference.md "Configuration"; "Radio edit"] [M, S] |
| form.general.R3 `form.energy_curve` | span at least 4 LU (shared); one track's breakdown to peak measured -12.4 to -7.9 LUFS | [R: LESSONS.md session 016]; floor hand-tuned |
| form.general.R6 `events.drought_bars`, `events.highlight_drought`, `loops.run_bars` | 16; 32; 12 bars. DJ intro and outro reported, not flagged | [R: PRODUCTION.md 4c, calibrated] |
| form.general.R7 `tension.respiro_rise` | on | [R: PRODUCTION.md 4c (a), the owner's verdict on the trance breakdowns] |

## Rules

- **form.trance.R1** [tool] Extended cut: the first and last sections are DJ ends of 16-32 bars with drums and bass (a filtered hint of the theme is allowed in the intro's second half). Radio cut: no DJ ends; the intro is at most 8 bars and carries something that belongs to this track. *Check:* `form.dj_ends` (configured per cut). *Source:* [R: reference.md "Configuration", Form (Mixgraph: DJ intros usually 16 or 32 bars); "Radio edit" (Padley, Sound On Sound; Waterbear)] [S].
- **form.trance.R2** [tool] The break routine exists: at least one section typed `breakdown` without the kick (extended 16-64 bars; radio 16, at most 24), followed by a `build` (8-16 bars; radio 8) and a `drop` of at least 32 bars. Exempt: `strand_detail` `hypnotic`. *Check:* `form.break_routine` (new). *Source:* [R: reference.md "Configuration", Form; "Radio edit"; "Ecstasy and euphoria"; E (hypnotic: "short or almost no breakdowns")] [S].
- **form.trance.R3** [tool] Radio cut: the first drop begins between 0:40 and 1:05; there are two drops and one breakdown. *Check:* `form.radio_shape` (new). *Source:* [R: reference.md "Radio edit" (derived from the bar arithmetic; no trance measurement of the first drop exists)] [H, derived].
- **form.trance.R4** [tool] Every breakdown and build rises into what follows. *Check:* `tension.respiro_rise`. *Source:* [R: PRODUCTION.md 4c (a): owner verdict; Solberg 2014] [S, owner].
- **form.trance.R5** [tool] One tempo: the form declares no tempo change. *Check:* `groove.tempo_constant`. *Source:* [I].
- **form.trance.R6** [judge] The main drop goes further than the first: the ledger names what it adds (the lead an octave up, a new top note, a suspension resolving, a wider stack, the theme whole for the first time) and the layers or the in/out map show it. Louder alone does not pass. *Source:* [R: reference.md "Ecstasy and euphoria" (the drop comes when expected, with *more* than expected); "Arrangement" ("a second wave that goes further than the first"); LESSONS.md session 016 (the ears read two sections as the same when the differences were a clap and a filter)] [S, M].
- **form.trance.R7** [guide] Tease the breakdown: strip to strings, effects and the theme, then bring parts back every couple of bars. Introduce new layers with an incidental. *Source:* [R: reference.md "Arrangement and the radio edit"] [S].
- **form.trance.R8** [guide] In the `progressive` strand the peak is a widening, not an impact: layers arrive over bars, nothing is "dropped" that was not already present in some form. *Source:* [R: reference.md H, "Nearest wrong feelings" (a generic festival EDM drop); LESSONS.md session 016] [H].
- **form.trance.R9** [guide] In a radio cut keep the main drop and shorten the first: the drop after the breakdown is the release the track exists for. *Source:* [R: reference.md "Radio edit", How many drops and breakdowns fit] [H].
- **form.trance.R10** [guide] Balance the rhythm section before arranging by subtraction: a subtraction is heard only against a level the music sets. *Source:* [R: LESSONS.md session 016].

## Rule room

**Fixed 75% / free 25%**, as shared (tested and inferred). Fixed: the cut's ends, the break routine, rising breakdowns, a main drop that adds something named. Free: section counts and lengths inside the ranges, where the peak sits, how it is reached. First value; derivation of the shared values: [control-run1-analysis.md](../../v2/control-run1-analysis.md).

## Checks needed

| Check id | What it measures here | Value, severity | Threshold source | Rules |
|---|---|---|---|---|
| `form.dj_ends` | extended: first and last section length and the roles sounding; radio: intro length | extended 16-32 bars each, drums and bass; radio intro at most 8 bars; error | reference.md "Configuration", "Radio edit" [S] | R1 |
| `form.break_routine` | sections typed breakdown, build, drop in that order; their lengths; kick absent in the breakdown | lengths per cut as in R2; error | reference.md "Configuration" [S] | R2 |
| `form.radio_shape` | time of the first drop's first bar; number of drops and breakdowns | 0:40-1:05; 2 and 1; warn | reference.md "Radio edit" [H, derived] | R3 |
| `tension.respiro_rise` | existing | existing thresholds; warn at Form, error after Detail | PRODUCTION.md 4c | R4 |
| `groove.tempo_constant` | see groove.md | error | [I] | R5 |

## Sources

- [R] reference.md "Configuration", "Arrangement and the radio edit", "Radio edit", "Ecstasy and euphoria", E-H, "What session 007 learned"; docs/PRODUCTION.md 4b, 4c; docs/LESSONS.md sessions 007, 013, 016.
