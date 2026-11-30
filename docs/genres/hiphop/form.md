# Hip hop: Form (genre config)

Adds to [docs/steps/form.md](../../steps/form.md). Evidence: [reference.md](reference.md) "Configuration" (Form, Length, Role), CRAFT 6, C "Form and length".

## The sourced form

Intro 4 (to 8), verse 16, hook 8, verse 16, hook 8, (bridge 8), outro 4 (to 8); a pre-chorus of 4 optional; **verses twice the hook's length**; a traditional rap song is about **60-72 bars** [R: reference.md "Configuration" (eMastered)]. Bars are counted in the **felt** bar: a half-time track at 136-160 written runs 92-112 written bars (Spectre 002-006). Everything in multiples of 4 bars. Intro: fewer elements, often the melody alone or filtered. Verse: a simpler beat. Hook: the fullest version [R: reference.md CRAFT 6]. Lengths by strand are in [brief.md](brief.md).

The form is made by **muting and unmuting** the loop and the groove [R: producer-workflow.md 2.2; reference.md CRAFT 6].

## Rules

- **form.hiphop.R1** [tool] Sections are multiples of 4 felt bars; verses are 8, 12 or 16; hooks 4 or 8; the total is 48-80 felt bars and inside the brief's length. *Check:* `form.bar_counts`, unit 4, with a `felt_bar` factor of 2 in the `halftime` pocket. *Source:* [R: reference.md "Configuration", Form]; the 48-80 window is hand-tuned around the sourced 60-72 to admit the short 2020s cuts (2:00-3:00).
- **form.hiphop.R2** [tool] The hook is the fullest state: every hook section's measured loudness and its count of sounding roles are at or above every verse's. *Check:* `form.energy_curve`, with hooks ranked above verses. *Source:* [R: reference.md CRAFT 6; "Configuration", Role]. Off when the form declares an inverted plan (a hook by subtraction) with a reason.
- **form.hiphop.R3** [tool] Something changes every 4-8 bars: no run of identical bars longer than 8, and no stretch over 16 felt bars without an event. *Checks:* `loops.run_bars`, `events.drought_bars`. *Source:* [R: reference.md "Configuration", Rate of change (unsourced craft there); PRODUCTION.md 4c thresholds].
- **form.hiphop.R4** [judge] Each section is made from the loop by a named move: for each section the in/out map says what is muted or added against the hook's full state, and no two adjacent verse halves (bars 1-8 and 9-16) have the same map. *Source:* "add or remove a layer, a hat variation, an 808 pattern flip, a counter-melody" [R: reference.md CRAFT 6].
- **form.hiphop.R5** [judge] In `instrument` mode the form says where the lead plays and where it rests, and the lead rests for at least one section or half-section so its return is an event; in `vocal_ready` mode the form marks the sections left to the voice. *Source:* form.general.R12 [R]; V2 section 9; [I] for the rest.
- **form.hiphop.R6** [guide] The emotional reading of form: build and release is hope; a drop-out with no return is loss; gradual erosion is fading. A switch-up or bridge in the last third is a turn in the story. *Source:* [R: reference.md CRAFT 7].
- **form.hiphop.R7** [guide] The newest sound is short: aim 2:00-3:00, and do not pad it. *Source:* [R: reference.md F 11 (Chartmetric)].

## Rule room

**Fixed 75% / free 25%**, as shared. Fixed: the unit, verse and hook lengths, the hook as the fullest state. Free: order beyond that, the moves, the ending. First value; derivation: [control-run1-analysis.md](../../v2/control-run1-analysis.md).

## Shared rules, configured

| Rule | Value here | Source |
|---|---|---|
| form.general.R1 | unit 4 felt bars | eMastered; CRAFT 6 |
| form.general.R3 | span between quietest and loudest section at least 3 LU (a dense genre: LRA of chart masters mostly 3.7-6.8 LU) | iZotope 2024 via reference.md; value hand-tuned |
| form.general.R6 | drought 16, highlight drought 32, loop runs over 8 | PRODUCTION.md 4c |
| form.general.R7 | off (not a DJ genre) | PRODUCTION.md 4c |
| form.general.R8 | cap 5 | shared, hand-tuned |

## Checks needed

| Check id | What it measures | Default here | Threshold source | Rules |
|---|---|---|---|---|
| `form.bar_counts` | lengths modulo 4 felt bars; verse and hook lengths; total | as R1; error | eMastered; hand-tuned window | R1 |
| `form.energy_curve` | hooks at or above verses in loudness and role count; span | span at least 3 LU; warn | CRAFT; hand-tuned | R2 |
| `loops.run_bars`, `events.drought_bars`, `events.highlight_drought` | existing | over 8; 16; 32 | PRODUCTION.md 4c | R3 |
| `seams.unprepared_swap`, `coherence.two_songs`, `form.references_resolve`, `form.simultaneous_roles` | as shared | shared | shared | form.general |
| `tension.respiro_rise` | off | | not a DJ genre | |
