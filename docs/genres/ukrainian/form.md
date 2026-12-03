# Ukrainian folk for trap: Form (genre config)

Adds to [docs/steps/form.md](../../steps/form.md). A beat's song form with the folk material in its hooks. Tags: [V] verified, [B] book, [R] sourced or measured, [I] inference, hand-tuned (docs/steps/README.md "Evidence labels"); an id such as S3 names the source in the genre README.

## The frame

Intro (4-8 bars), hook (8), verse (16), hook (8), verse (16), hook (8), an optional bridge (8), outro (4-8); everything in multiples of 4 bars; something changes every 4-8 bars; 2:30-3:30 in all. Intro: fewer elements, often the melody alone or filtered. Verse: a simpler beat. Hook: the fullest version [R S68, S87]. Tested tracks ran 2:43-3:01 [R S9]. This is a frame, not a template.

## The folk side

- **Dance music accelerates during the piece** [R S25]: built into the form as tempo ramps per section.
- **A slow introduction** in 3/4 or 6/8 can precede a kolomyika, and a faster hutsulka can close it [R S88].
- **A free section**: a duma or a lament is rubato over a drone; a "field recording" frame (room, distance, a quieter intro) belongs to the arrangement, not to the master [R S89].
- **The arc of a tested anti-war track**: two forces, the hook as the title (two choir hits), silence as the cost, the opposing force defeated by subtraction (a siren cut off by every shout, then drowned out, then absent); a section was removed because its stomp sounded like an army [R S9].
- **Line repetition as form**: in left-bank long songs the previous line starts the next stanza [R S26].

## Rules

- **form.ukrainian.R1** [tool] Every section the form names as a hook carries the folk theme (a theme reference into the melody layer) and has a folk instrument, or in `vocal_ready` mode the guide melody, in its in/out map. *Check:* `form.hook_has_theme`. *Source:* [R S18]; [I] for the form of the check.
- **form.ukrainian.R2** [tool] A tempo change is written as a declared ramp or step per section, and every section's tempo stays inside 130-160 bpm unless the brief carries a tempo `deviation` or the section is marked `free` (rubato). *Check:* `form.tempo_plan`. *Source:* brief range [R S90]; the tradition's accelerations [R S38]; warn.
- **form.ukrainian.R3** [guide] Defeat the opposing force by subtraction: cut it off, drown it out, then leave it absent. Silence can be the cost. *Source:* [R S91].
- **form.ukrainian.R4** [guide] An accelerando across the last sections is the dance band's habit; check that it does not turn the ending into a celebration the brief excludes. *Source:* [R S92].
- **form.ukrainian.R5** [guide] The strongest sections of the tested folk-trap tracks were subtractions: the kit out, the folk material alone. Plan one before adding anything. *Source:* [R S93].
- **form.ukrainian.R6** [guide] No risers and no major lift by default: a riser read as festival hype, and hard cuts replaced it. Form declares such seams as `cut` with the reason. *Source:* [R S94].

## Rule room

**Fixed 75% / free 25%**, as shared (tested and inferred). Fixed: 4-bar units, the length, the folk theme in every hook, tempo inside the range or declared. Free: the section list, the energy curve, where the kit leaves, the ending.

## Shared rules, configured

| Shared rule | Value in this genre | Source |
|---|---|---|
| form.general.R1 | phrase unit 4 bars; sections of 8 or 16 (intro, outro 4-8); total 2:30-3:30; a `free` section is `irregular` | [R S68]; [R S95] |
| form.general.R6 | `loops.run_bars` over 8; `events.drought_bars` over 16 (shared, calibrated); a drone held on purpose is declared `"loop": "long"` | [R S84] |
| form.general.R7 | `tension.respiro_rise` off (not a DJ genre) | shared default |
| form.general.R3 | energy span at least 4 LU (shared default); sections without kick or 808 measure about 1 LU lower under the measured targets (004 -1.1, 005 -1.4, 006 -0.9 LU): declare them lower | [R S72] |
| form.general.R4, R5 | a kit-out or free folk section keeps the through-line (the theme, the drone or the cell), so `coherence.two_songs` and `seams.unprepared_swap` stay on; a hard cut into or out of it is declared `"seam": "cut"` | [R S96]; [R S97] |

## Checks needed

| Check id | What it measures | Threshold in this genre | Threshold source | Rules |
|---|---|---|---|---|
| `form.hook_has_theme` | **new.** Each section named hook references the main theme and maps a folk role (or the guide melody) in | all hooks; error | [I] | R1 |
| `form.tempo_plan` | **new.** Per-section tempo against the genre range; changes written as ramps or steps | 130-160 bpm or declared; warn | brief range | R2 |
| `form.bar_counts` | section lengths modulo 4; duration | multiple of 4; 2:30-3:30; error | [R S68]; [R S98] | form.general.R1 |
| `loops.run_bars` | existing | over 8 bars | [R S84] | form.general.R6 |
| `tension.respiro_rise` | existing | off | shared default | form.general.R7 |

