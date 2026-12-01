# Latvian folk for trap: Form (genre config)

Adds to [docs/steps/form.md](../../steps/form.md). A beat's song form with the folk material in its hooks. Tags: [V] verified, [B] book, [R] sourced or measured, [I] inference, hand-tuned (docs/steps/README.md "Evidence labels"); an id such as S3 names the source in the genre README.

## The frame

Intro (4-8 bars), hook (8), verse (16), hook (8), verse (16), hook (8), an optional bridge (8), outro (4-8); everything in multiples of 4 bars; something changes every 4-8 bars; 2:30-3:30 in all. Intro: fewer elements, often the melody alone or filtered. Verse: a simpler beat. Hook: the fullest version [R S66, S83]. Tested tracks ran 2:43-3:01 [R S10]. This is a frame, not a template.

## The folk side

- **The chain grows**: the Suiti call, repeat and drone worked as a trap hook as it is; each hook adds a link (a repeater, a drone voice, a second instrument), which reads as a crowd joining [R S44, S37].
- **The best moment of the tested folk-trap track** was a single bar of the call over the drone alone before the last hook [R S35].
- **Endurance, not attack**: a patient arc with no triumph; a cold, quiet opening (a release master pushed a tested intro from -14.4 to -19.4 LUFS: fine for a cold opening, worth knowing) [R S37].
- **Chained quatrains**: the soloist chains quatrains freely over one tune, so singing can last for hours; refrain songs return to "līgo" or "rotā"; wedding antiphony (apdziedāšanās) alternates two groups teasing each other in turn, improvising the words [R S30].
- **The taure's call** of climbing harmonics marks a section line [R S44].

## Rules

- **form.latvian.R1** [tool] Every section the form names as a hook carries the folk theme (a theme reference into the melody layer) and has a folk instrument, or in `vocal_ready` mode the guide melody, in its in/out map. *Check:* `form.hook_has_theme`. *Source:* [R S18]; [I] for the form of the check.
- **form.latvian.R2** [tool] A tempo change is written as a declared ramp or step per section, and every section's tempo stays inside 130-160 bpm unless the brief carries a tempo `deviation` or the section is marked `free` (rubato). *Check:* `form.tempo_plan`. *Source:* brief range [R S84]; the tradition's accelerations [R S38]; warn.
- **form.latvian.R3** [guide] Let the form be the chain: the same hook, one more link each time, and one moment where everything but the call and the drone is gone. *Source:* [R S37].
- **form.latvian.R4** [guide] End without a lift: no key change up, no final tutti louder than the last hook, if the subject is endurance. *Source:* [R S85].
- **form.latvian.R5** [guide] The strongest sections of the folk-trap sessions were subtractions: the kit out, the folk material alone. Plan one before adding anything. *Source:* [R S86].
- **form.latvian.R6** [guide] No risers and no major lift by default: a riser read as festival hype, and hard cuts replaced it. Form declares such seams as `cut` with the reason. *Source:* [R S87].

## Rule room

**Fixed 75% / free 25%**, as shared (tested and inferred). Fixed: 4-bar units, the length, the folk theme in every hook, tempo inside the range or declared. Free: the section list, the energy curve, where the kit leaves, the ending.

## Shared rules, configured

| Shared rule | Value in this genre | Source |
|---|---|---|
| form.general.R1 | phrase unit 4 bars; sections of 8 or 16 (intro, outro 4-8); total 2:30-3:30; a `free` section is `irregular` | [R S66]; [R S88] |
| form.general.R6 | `loops.run_bars` over 8; `events.drought_bars` over 16 (shared, calibrated); a drone held on purpose is declared `"loop": "long"` | [R S80] |
| form.general.R7 | `tension.respiro_rise` off (not a DJ genre) | shared default |
| form.general.R3 | energy span at least 4 LU (shared default); sections without kick or 808 measure about 1 LU lower under the measured targets (004 -1.1, 005 -1.4, 006 -0.9 LU): declare them lower | [R S70] |
| form.general.R4, R5 | a kit-out or free folk section keeps the through-line (the theme, the drone or the cell), so `coherence.two_songs` and `seams.unprepared_swap` stay on; a hard cut into or out of it is declared `"seam": "cut"` | [R S89]; [R S90] |

## Checks needed

| Check id | What it measures | Threshold in this genre | Threshold source | Rules |
|---|---|---|---|---|
| `form.hook_has_theme` | **new.** Each section named hook references the main theme and maps a folk role (or the guide melody) in | all hooks; error | [I] | R1 |
| `form.tempo_plan` | **new.** Per-section tempo against the genre range; changes written as ramps or steps | 130-160 bpm or declared; warn | brief range | R2 |
| `form.bar_counts` | section lengths modulo 4; duration | multiple of 4; 2:30-3:30; error | [R S66]; [R S91] | form.general.R1 |
| `loops.run_bars` | existing | over 8 bars | [R S80] | form.general.R6 |
| `tension.respiro_rise` | existing | off | shared default | form.general.R7 |

