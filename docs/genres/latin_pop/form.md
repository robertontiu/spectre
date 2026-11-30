# Latin pop: Form (genre config)

Adds to [docs/steps/form.md](../../steps/form.md).

## Targets

| Item | Value | Source |
|---|---|---|
| Form | song form in 8-bar sections: intro 4-8 (often the lead guitar or piano alone), verse, chorus, verse, chorus, a bridge or instrumental break, final chorus, outro | [R: reference.md "Configuration", Form] |
| Bachata | derecho in the verses, majao in the choruses, mambo in the bridge or interlude ("the most energetic section", instruments "free to improvise") | Ubisoft parts 1-2 [R] |
| Length | the brief's range (by strand: [brief.md](brief.md)) | catalogue [R] |
| Rate of change | by section (8 bars): the percussion changes with the section; the arrangement grows by adding the second guitar, bass, percussion, strings or piano | Ubisoft; hand-tuned craft [R: reference.md "Configuration"] |
| Dynamics | keep the verse-to-chorus step and the quiet intro. Dynamic complexity: bolero 4.3, ballad 4.4 (they move most), bachata 3.0-3.4 (as even as trance), urbano 3.6-3.9 | [R: master.md D] |

## Rules

- **form.latin_pop.R1** [tool] Every section has a type (`intro`, `verse`, `chorus`, `bridge`, `break`, `outro`), and the list has at least one verse and one chorus. *Check:* `form.bar_counts`, extended with section types (or a new `form.section_types`). *Source:* song form [R: reference.md "The shared core" 3].
- **form.latin_pop.R2** [tool] In `bachata`, each section's percussion follows the mapping: verses the derecho set, choruses the majao set, a bridge or break the mambo set, unless the section is marked `variant` with a reason. *Check:* `groove.cell_match`, run per section against the mapped set. *Source:* Ubisoft part 1 [R: reference.md "Configuration", Form].
- **form.latin_pop.R3** [tool] The loudness span between the quietest and the loudest section is at least 5 LU in `bolero` and `ballad` and at least 3 LU in the other strands. *Check:* `form.energy_curve`. *Source:* the direction is measured (bolero and balada move most, bachata least: dynamic complexity) [R: master.md D]; "keep the verse-to-chorus step and the quiet intro" [R]; the LU values are hand-tuned (dynamic complexity is a loose proxy for loudness range, r 0.44 on Spectre's masters: MASTERING.md).
- **form.latin_pop.R4** [judge] A change of rhythm cell or of genre at a section boundary (a beat switch: dembow to house, mambo to merengue) is declared: the form marks that seam as a `cut` or names its preparation, and declares `"acts": "intended"` if the two halves share no theme. *Source:* mixed-genre form as current practice [R: reference.md E, row 11]; shared form.general.R4, R5.
- **form.latin_pop.R5** [guide] The loudest moment need not be the last chorus: session 014 put the confession in the middle and made the last chorus the smallest. When the last chorus shrinks, it must be the clearest. *Source:* LESSONS.md session 014; "The smallest section must be the clearest (014)" [R].
- **form.latin_pop.R6** [guide] Use the majao and the mambo as the track's turns, not as a party, when the subject is intimate. The power-ballad climax and the key lift are habits to question. *Source:* [R: reference.md, the recommendation and the strand table's risks].
- **form.latin_pop.R7** [guide] Urbano and pop singles run about 3:00 now; ballads, bachata and tumbados keep 3:30-4:00. *Source:* [R: reference.md E, row 10].

## Rule room

**Fixed 75% / free 25%.** The shared value ([docs/steps/README.md](../../steps/README.md) "Rule room"); this config gives no reason to fix more.

## Shared rules, configured

| Rule | Value here | Source |
|---|---|---|
| form.general.R1 (`form.bar_counts`) | phrase unit 4 bars (8-bar sections, 4-bar intros) | [R] |
| form.general.R6 (`loops.run_bars`, `events.drought_bars`) | 8 bars; 16 bars (song genre defaults) | PRODUCTION.md 4c [R] |
| form.general.R7 (`tension.respiro_rise`) | off (not a DJ genre) | shared default |
| form.general.R8 (`form.simultaneous_roles`) | 5 (default) | hand-tuned |

## Checks needed

| Check id | What it measures | Value here | Threshold source | Rules |
|---|---|---|---|---|
| `form.bar_counts` (or new `form.section_types`) | shared, plus: every section typed; at least one verse and one chorus | error | [R] | R1 |
| `groove.cell_match` | per section, against the set the mapping names (`bachata`) | 80%; warn | [R]; hand-tuned | R2 |
| `form.energy_curve` | shared | span at least 5 LU (`bolero`, `ballad`), 3 LU (others); rank correlation 0.7; warn | hand-tuned | R3 |
