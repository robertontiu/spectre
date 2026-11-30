# Pop rock: Form (genre config)

Adds to [docs/steps/form.md](../../steps/form.md). Runs after Parts and locks the timeline the Song step sketched. "Dynamics between sections, not loudness, makes the chorus land." Evidence: [reference.md](reference.md) "Configuration" (Form, Section lengths), "Song form, and dynamics as the main tool", B (lengths), D (form and length by period), G 2.

## The sourced form

- **Order:** intro, verse 1, (pre-chorus), chorus, (tag), verse 2, (pre-chorus), chorus, bridge (middle 8), last chorus (often doubled), outro [R: reference.md "Configuration" (MusicRadar)].
- **Lengths:** sections 8 bars, 4 and 16 common; chorus 8, doubling to 16 late; tag 2-4; intro 4-8 bars.
- **Measured on 2024 number ones** (all genres): 88% start with an intro (average 14 s); 75% end with an outro (average 21 s); 69% have three choruses; 44% a bridge; 38% a pre-chorus; the first chorus at 0:45 on average. Intros fell from over 20 s (mid-1980s) to about 5 s by 2015 [R: reference.md "Configuration" (Hit Songs Deconstructed); A (Léveillé Gauvin 2017)].
- **A shape that fills the length** (at 124 bpm): intro 8, verse 16, pre 4, chorus 8, tag 4, verse 16, pre 4, chorus 8, bridge 8, drop-out 1-2, double chorus 16, outro 8: about 102 bars, 3:17; first chorus at bar 29, about 0:54. Shorter verses (8) are fine if the song still reaches 3:00 [R: reference.md "Song form"]. Do not copy it: it is one worked shape.

## Rules

- **form.pop_rock.R1** [tool] Sections are 4, 8 or 16 bars (a tag or drop-out 1-4, marked); the form has at least two choruses; total length inside the brief's range. *Check:* `form.bar_counts`, with these lengths. *Source:* [R: reference.md "Configuration"].
- **form.pop_rock.R2** [tool] The chorus is louder than the verse before it: each chorus section's loudness exceeds the preceding verse's by at least 2 LU, and the form's span between quietest and loudest section is at least 5 LU (8 for `ballad`). *Check:* `form.energy_curve`, with chorus-over-verse pairs. *Source:* "quiet verse, loud chorus" [R: reference.md "Song form"]; LRA of band records 4-6 LU, a ballad up to 17 LU by automation [R: reference.md F]; the LU values are hand-tuned inside those.
- **form.pop_rock.R3** [tool] The intro is short and the first chorus early: intro at most 16 s (`ballad`: 30 s), first chorus by 1:00. *Check:* `form.timing_marks`. *Source:* intro 14 s average, about 5 s by 2015; first chorus at 0:45 [R: reference.md "Configuration", A, G 2]; ceilings hand-tuned above the averages; warn.
- **form.pop_rock.R4** [judge] Every chorus entry has a named lift: for each chorus the form says what makes it land (a fill and crash, guitars entering, the pre-chorus stepping down first, a bar of drop-out, the doubled length), and no two consecutive choruses use the identical set. *Source:* "The pre-chorus builds the energy the chorus releases"; lift tricks [R: reference.md "Song form"]; form.general.R10 [R].
- **form.pop_rock.R5** [judge] Verse 2 is not verse 1: the in/out map or the players' states differ between them (an added part, a different kit state, a shorter length), or the ledger says the song goes back down on purpose and how that is shown. *Source:* "The relapse belongs in the arc. The second verse goes back down; the song doesn't climb in a straight line" [R: reference.md "Getting through depression"]; "company growing in steps" [R: LESSONS.md session 008].
- **form.pop_rock.R6** [judge] The bridge is a real change of pace before the last chorus: main elements drop out or the kit goes to half time, and the ledger names which. *Source:* "The middle 8 drops main elements out and changes pace" [R: reference.md "Song form"]; "A truly empty ... bridge with the drums returning one at a time did more than a key change would have" [R: LESSONS.md session 008]. A form with no bridge passes if the ledger says what stands in for it.
- **form.pop_rock.R7** [guide] Use one or two lift tricks, not all: key change, half-time bridge, drop-out before the last chorus, a new layer, the doubled chorus. *Source:* [R: reference.md "Song form" (unsourced craft)].
- **form.pop_rock.R8** [guide] The peak can be the whole band adopting the song's cell, not more loudness or a key change. *Source:* [R: LESSONS.md session 009].
- **form.pop_rock.R9** [guide] End with a decision: on the arrival, or with one trace of the dark (the verse figure with the band behind it). *Source:* [R: reference.md "Getting through depression"; LESSONS.md sessions 008, 009].
- **form.pop_rock.R10** [guide] A doubled last chorus must change in its second half; the ears once flagged it as "no contrast" even with melodic and drum changes, so say what changes. *Source:* [R: LESSONS.md session 008, engine quirks].

## Rule room

**Fixed 75% / free 25%**, as shared (tested there). Fixed: section lengths, a chorus that is louder, early arrival, named lifts. Free: the order beyond the sketch, which tricks, the ending. First value; derivation: [control-run1-analysis.md](../../v2/control-run1-analysis.md).

## Shared rules, configured

| Rule | Value here | Source |
|---|---|---|
| form.general.R1 | unit 4 bars | MusicRadar |
| form.general.R3 | see R2 | reference.md F |
| form.general.R6 | drought 16, highlight drought 32, loop runs over 8 | PRODUCTION.md 4c |
| form.general.R7 | off (not a DJ genre) | PRODUCTION.md 4c |
| form.general.R8 | cap 6 roles (kit, bass, two guitars, keys, lead) | [I]; hand-tuned |
| form.general.R11 | the peak is normally the last chorus | reference.md |

## Checks needed

| Check id | What it measures | Default here | Threshold source | Rules |
|---|---|---|---|---|
| `form.bar_counts` | lengths in {4, 8, 16} or marked; at least 2 choruses; duration | error | MusicRadar; the brief | R1 |
| `form.energy_curve` | each chorus minus the verse before it; span | at least 2 LU; span at least 5 LU (`ballad` 8); warn | reference.md F; hand-tuned | R2 |
| `form.timing_marks` (new) | intro length in seconds; first chorus start | at most 16 s (`ballad` 30); at most 1:00; warn | Hit Songs Deconstructed; hand-tuned | R3 |
| `seams.unprepared_swap`, `coherence.two_songs`, `events.drought_bars`, `events.highlight_drought`, `loops.run_bars`, `form.references_resolve`, `form.simultaneous_roles` | as shared | shared (values above) | shared | form.general |
| `tension.respiro_rise` | off | | | |
