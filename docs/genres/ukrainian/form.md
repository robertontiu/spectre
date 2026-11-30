# Ukrainian folk for trap: Form (genre config)

Adds to [docs/steps/form.md](../../steps/form.md). A beat's song form with the folk material in its hooks. Evidence labels as in [docs/steps/README.md](../../steps/README.md): [V] verified in this research session (2026-11-30), [R] sourced or measured in this repository, [I] inference, hand-tuned. "reference.md" is the v1 research, carried whole: open the section a rule names.

## The frame

Intro (4-8 bars), hook (8), verse (16), hook (8), verse (16), hook (8), an optional bridge (8), outro (4-8); everything in multiples of 4 bars; something changes every 4-8 bars; 2:30-3:30 in all. Intro: fewer elements, often the melody alone or filtered. Verse: a simpler beat. Hook: the fullest version [R: CRAFT.md 6; engine/genres.json `hiphop`]. Sessions 004-006 ran 2:43-3:01 [R: LESSONS.md]. This is a frame, not a template: do not reuse an earlier track's section list (form.general.R18).

## The folk side

- **Dance music accelerates during the piece** [R: reference.md "The shared core" (Grove)]: built into the form as tempo ramps per section.
- **A slow introduction** in 3/4 or 6/8 can precede a kolomyika, and a faster hutsulka can close it [R: reference.md "Per region", Carpathians].
- **A free section**: a duma or a lament is rubato over a drone; a "field recording" frame (room, distance, a quieter intro) belongs to the arrangement, not to the master [R: reference.md "Rhythms", "Mastering per subdivision"].
- **Session 005's arc**: two forces, the hook as the title (two choir hits), silence as the cost, the opposing force defeated by subtraction (a siren cut off by every shout, then drowned out, then absent); a section was removed because its stomp sounded like an army [R: LESSONS.md].
- **Line repetition as form**: in left-bank long songs the previous line starts the next stanza [R: reference.md "The shared core"].

## Rules

- **form.ukrainian.R1** [tool] Every section the form names as a hook carries the folk theme (a theme reference into the melody layer) and has a folk instrument, or in `vocal_ready` mode the guide melody, in its in/out map. *Check:* `form.hook_has_theme`. *Source:* "the folk material is the foundation, never decoration" [R: reference.md, the modern reference section]; [I] for the form of the check.
- **form.ukrainian.R2** [tool] A tempo change is written as a declared ramp or step per section, and every section's tempo stays inside 130-160 bpm unless the brief carries a tempo `deviation` or the section is marked `free` (rubato). *Check:* `form.tempo_plan`. *Source:* brief range [R: brief.md of this genre]; the tradition's accelerations [R: reference.md, shared core]; warn.
- **form.ukrainian.R3** [guide] Defeat the opposing force by subtraction: cut it off, drown it out, then leave it absent. Silence can be the cost. *Source:* [R: LESSONS.md "A statement needs a dramaturgy (005)"].
- **form.ukrainian.R4** [guide] An accelerando across the last sections is the dance band's habit; check that it does not turn the ending into a celebration the brief excludes. *Source:* [R: reference.md "The shared core", "Rhythms" (hopak)].
- **form.ukrainian.R5** [guide] The strongest sections of the folk-trap sessions were subtractions: the kit out, the folk material alone. Plan one before adding anything. *Source:* [R: LESSONS.md sessions 003, 004, 006].
- **form.ukrainian.R6** [guide] No risers and no major lift by default: a riser read as festival hype, and hard cuts replaced it. Form declares such seams as `cut` with the reason. *Source:* [R: LESSONS.md sessions 002, 003].

## Rule room

**Fixed 75% / free 25%**, as shared (tested and inferred). Fixed: 4-bar units, the length, the folk theme in every hook, tempo inside the range or declared. Free: the section list, the energy curve, where the kit leaves, the ending. First value; derivation of the shared values: [control-run1-analysis.md](../../v2/control-run1-analysis.md).

## Shared rules, configured

| Shared rule | Value in this genre | Source |
|---|---|---|
| form.general.R1 | phrase unit 4 bars; sections of 8 or 16 (intro, outro 4-8); total 2:30-3:30; a `free` section is `irregular` | CRAFT.md 6; genres.json `hiphop` [R] |
| form.general.R6 | `loops.run_bars` over 8; `events.drought_bars` over 16 (shared, calibrated); a drone held on purpose is declared `"loop": "long"` | PRODUCTION.md 4c [R] |
| form.general.R7 | `tension.respiro_rise` off (not a DJ genre) | shared default |
| form.general.R3 | energy span at least 4 LU (shared default); sections without kick or 808 measure about 1 LU lower under the measured targets (004 -1.1, 005 -1.4, 006 -0.9 LU): declare them lower | LESSONS.md remix pass [R] |
| form.general.R4, R5 | a kit-out or free folk section keeps the through-line (the theme, the drone or the cell), so `coherence.two_songs` and `seams.unprepared_swap` stay on; a hard cut into or out of it is declared `"seam": "cut"` | PRODUCTION.md 4b [R]; LESSONS.md 002, 003 [R] |

## Checks needed

| Check id | What it measures | Threshold in this genre | Threshold source | Rules |
|---|---|---|---|---|
| `form.hook_has_theme` | **new.** Each section named hook references the main theme and maps a folk role (or the guide melody) in | all hooks; error | [I] | R1 |
| `form.tempo_plan` | **new.** Per-section tempo against the genre range; changes written as ramps or steps | 130-160 bpm or declared; warn | brief range | R2 |
| `form.bar_counts` | section lengths modulo 4; duration | multiple of 4; 2:30-3:30; error | CRAFT.md 6; genres.json | form.general.R1 |
| `loops.run_bars` | existing | over 8 bars | PRODUCTION.md 4c | form.general.R6 |
| `tension.respiro_rise` | existing | off | shared default | form.general.R7 |

## Sources

- [R] docs/UKRAINIAN.md in [reference.md](reference.md); docs/CRAFT.md 6, 7; docs/LESSONS.md sessions 002-006, 010, the remix pass; engine/genres.json `hiphop`.
