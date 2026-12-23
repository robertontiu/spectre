# Step 6: Form

The timeline: which sections, how long, in what order; the energy curve; who is in and who is out. It happens at different times in different families: in loop-first music the parts exist before the form and the form is made by muting and unmuting; in song and score music the form comes with the song (V2 2.1).

Conventions: [README.md](README.md).

## What the step owns

- **Writes:** the `form` layer: the section list (name, bars, which section form of the harmony and which theme it carries), the in/out map (which tracks or roles sound in each section), the intended energy level per section, tempo changes, the declared nature of each seam (`prepared`, `cut`) and of each long loop or plateau (`loop: long`, `tension: flat`).
- **Reads:** everything written so far.
- **Does not:** write new parts (Parts), the lead's phrasing (Performance), or the devices that realise a transition: risers, fills as effects, filter rides, stops (Detail). Form decides *that* a seam is prepared and by what kind of means; Detail builds it.

## How to work

**What form is for a listener.** Listeners do not track large-scale plans; they track recognisable material coming back. Re-ordering the sections of a classical movement did not change listeners' preference, and listeners barely noticed whether a piece ended in its home key [R S22]. So form is not a diagram to fill. It is three things a listener can feel: **what comes back** (the through-line), **how the energy moves** (tension and release), and **how each change is led into** (the seams).

1. **Name the through-line first.** What carries from the first section to the last: a motif, a sound, a rhythm cell. Unity comes from recurring material transformed, not replaced. New material in a second half is fine when it was foreshadowed or grows out of the first [R S22]. A shared key and kick are not enough: one track kept both and was still heard as "a different song" [R S3].
2. **Draw the energy curve before the section list.** One line: where it starts, where the main peak is, where it rests, how it ends. Loudness and note density carry most of felt tension, and listeners respond to the *direction* of change [R S23, S24]. So a curve needs slopes, not only levels.
3. **Build peaks by withholding.** The strongest responses come from a prepared event in a predictable context: a sudden change of texture or dynamics, the entry of a new voice, a widening of the frequency range, a solo line stepping out [R S17]. Euphoria is made before the release: withhold the hook, keep the first peak smaller, start the breakdown from almost nothing [R S3]. A climb-only arc still needs subtraction placed inside the climb [R S3].
4. **Lay out sections in the genre's phrase units** and decide who is in and out. In loop-first music the practical method is subtractive: fill the timeline with everything, then remove [R S2]. Thin the accompaniment when the lead enters. Engineers count arrangement elements (foundation, pad, rhythm, lead, fills) and limit how many sound at once [B S46].
5. **Design every seam.** A boundary is as strong as the number of things that change at once; what makes it feel forced is that nothing prepared it [R S22]. Three seam shapes: the **drop-out or drop-in** (level, low end, pulse and density move together) and **layering** (the bed stays, things enter or leave) read at once. The **swap** (content changes while energy stays) needs preparation: a ramp toward the new state, an element of the next section entering early, a sound carried across, a return to a state heard before, a signal on the line. A deliberate hard cut is legitimate when the track is built around it, and it is declared.
6. **Make every rest rise.** A breakdown is quiet in level and rising in tension: pitch, noise, density, unresolved harmony, a swelling pad. A level drop with nothing rising inside it is dull [R S23].
7. **Pace the repetition.** Repetition is the medium, and liking follows an inverted U with exposure. A small change every 4-8 bars and a larger one every 8-16 is the working rate in dance music; song genres change faster [R S23].
8. **Keep an expectation ledger.** For each section, what it teaches the listener to expect; and the one or two places where the track breaks it. Random variation everywhere lowers the effect of the one event that matters [R S17].
9. **Design the ending.** Ending at the peak, a decay that is the form, a device that returns one last time: each is a decision. A wind-down outro by habit is not [R S3].

## Rules

- **form.general.R1** [tool] Section lengths stay on the genre's phrase unit (default 4 bars, counted in bars of the section's metre): each section is a multiple of the unit, or it and the sections right after it (a group of at most three) add up to one: a 6-bar head and its 2-bar break, a 7-bar build and its 1-bar cliff. The track's ending is free. A section marked `irregular` with a reason is exempt. Every section is a whole number of bars of its metre; the total duration lies inside the brief's length range. *Check:* `form.bar_counts`. *Source:* [R S8, S23, S7]; the group size of three is the largest the measured tracks needed, hand-tuned beyond that.
- **form.general.R2** [tool] Every section references a section form that exists in the harmony layer and themes that exist in the melody layer; every track named in the in/out map exists. *Check:* `form.references_resolve`. *Source:* [R S1].
- **form.general.R3** [tool] The rendered energy follows the declared curve: the rank order of the sections' declared energy levels and of their measured loudness agree at or above the threshold, and the span between the quietest and loudest section is at least the genre's minimum. *Check:* `form.energy_curve`. *Source:* [R S24, S3]; defaults (rank correlation at least 0.7; span at least 4 LU) are hand-tuned.
- **form.general.R4** [tool] No seam is a broad, unprepared swap, unless the section is declared `"seam": "cut"`. *Check:* `seams.unprepared_swap`. *Source:* [R S22].
- **form.general.R5** [tool] The track does not split into two songs, unless the form declares `"acts": "intended"`. *Check:* `coherence.two_songs`. *Source:* [R S22, S23].
- **form.general.R6** [tool] No stretch runs longer than the genre's limit without an event, and no loop runs unchanged longer than the genre's limit, unless declared `"loop": "long"`. *Checks:* `events.drought_bars`, `loops.run_bars`. *Source:* [R S23].
- **form.general.R7** [tool] In genres that enable it, every rest of four bars or more with the pulse out rises into what follows, unless declared `"tension": "flat"`. *Check:* `tension.respiro_rise`. *Source:* [R S23].
- **form.general.R8** [tool] At no point do more arrangement roles sound together than the genre's cap, counted as distinct roles within 10 dB of the loudest in the section's census. *Check:* `form.simultaneous_roles`. *Source:* [B S46]; the default cap of 5 is hand-tuned; warn.
- **form.general.R9** [judge] The through-line is named and present: the ledger names what carries across the whole track (a motif, a sound, a cell), the section list shows it in the first section and the last, and every section that introduces new melodic material either was foreshadowed earlier or carries the through-line beside the new material. *Source:* [R S22].
- **form.general.R10** [judge] Every seam has a named kind: for each boundary the form states drop-out, drop-in, layering or swap, and for each swap either the means of preparation (ramp, early entry, carried sound, return, signal) or `cut` with the reason. *Source:* [R S22].
- **form.general.R11** [judge] The form has one main peak and something is withheld before it: the ledger names the peak section, the declared energy is highest there (ties with at most one other section), and at least one element or a level step is held back in the section or sections before it so that the peak adds something. *Source:* [R S17, S3].
- **form.general.R12** [judge] The in/out map makes room for the lead: in sections where the lead (or, in `vocal_ready` mode, the guide melody) plays, the map removes or thins at least one accompaniment role that occupies the lead's register in sections where it does not, or the ledger states why the texture stays full. *Source:* [R S10, S2].
- **form.general.R13** [judge] The ending is a stated decision: the ledger says how the track ends (on the peak, by decay, by a return, by a fade that the genre config allows) and the last section matches it. *Source:* [R S3].
- **form.general.R14** [guide] Subtraction is the strongest tool. A section where the beat leaves, a bar of true silence before the release, a peak with something removed first. *Source:* [R S3].
- **form.general.R15** [guide] Build certainty, then spend one surprise. Name it in the ledger and check after rendering that it is audible. *Source:* [R S17].
- **form.general.R16** [guide] A peak can be the whole band adopting the track's cell, or the hook finally stated plainly, instead of more loudness or a key change. *Source:* [R S3].
- **form.general.R17** [guide] The smallest section must be the clearest. When the texture shrinks, what remains is exposed. *Source:* [R S3].
- **form.general.R18** [guide] (retired: anti-repetition paused, ORCHESTRATION.md standing rule 22) Do not reuse a favourite track's structure.
- **form.general.R19** [guide] A decay, a count-down or a growing chain can *be* the form when it is the subject. *Source:* [R S3].
- **form.general.R20** [guide] When the form counts on notes a later step still owes (a solo, a doubling withheld for the peak, a line Performance will write), put that pattern's name in the section's play list now and name it and its owner under Open items: the merge treats a pattern no layer defines yet as pending and drops it with a notice until the later step defines it under that name, so that step needs no request to reopen the locked section list. *Source:* [R S6].
- **form.general.R21** [tool] Two sections in a row do not sound almost the same, unless the form declares the second a repeat: `form.marks.sections.<s>.repeat`, `true` (of the section before it) or the name of the section it repeats (A2 of a tune's A1). Declare it only where the sameness is meant. *Check:* `form.near_twins`. *Source:* the ear's limits, hand-tuned; warn; retro of session 040-god-rest-ye-merry, G11 [R: docs/v2/retros.md].

## Rule room

**Fixed 75% / free 25%.** First value; evidence: tested for the fixed share, inferred for the free quarter.

The fixed share is the genre's section plan: section kinds and lengths, the energy order (R3), the length. Free: the surprise, how each seam is prepared, the through-line, where events fall.

The control fixed about 90%: 4 of 4 runs held it and each track got its arc from it. The stronger runs used the free part to build their own idea onto a fixed section; the weaker ones restated the fixed items as their plan. R5 and R6 fired because of fixed items in 4 and 3 of the 4 runs: a genre form config that makes a check fire by construction switches it to `warn` or off in the same file. A genre config states its own value; one above this needs a reason line. Derivation and limits: [control-run1-analysis.md](../v2/control-run1-analysis.md), section 7.

## Common failures

- **Sections written separately and butted together**: the forced seam: a swap of content at the same energy with nothing in the bars before moving toward it.
- **A second half that is a different song**: a new lead and new melody heard for the first time late in the track; a shared key and kick do not hold the halves together.
- **A ruler-flat energy curve**: constant kick and bass, layers added and removed with no change in level.
- **A dull rest**: the same pad and arpeggio for 16-48 bars, then a short riser.
- **Loops that run too long before anything breaks.**
- **The peak with nothing held back**, so it is only louder.
- **Surprise everywhere**, which is none.
- **Many feelings with nothing constant**: one mechanism carried through (a rhythmic cell living in the figure, the hook and the kick) lets each section change colour without the track falling apart; the peak can be the whole band adopting it [R S3].
- **Tension by adding**: tension without release comes from denying (a roll that stops early, a beat missing at a boundary, a chord withheld) [R S3].
- **A habitual outro.**

## Ledger block

- **Decisions:** the through-line; the section list with bars; the peak; the kind of each seam; the ending; the expectation and its planned break.
- **Locked:** the section order and lengths, the peak's position, the through-line, the declared cuts. Detail may need a bar added for a stop or a cut point: that is a queued request (Detail to Form [R S2]).
- **Open items:** seams Detail must build; parts Parts must thin or add; sections flagged and justified.
- **Render and readout:** the arrangement render's version; section loudness table; seams, coherence, events, loops, tension results.

## Views (V2 6.1, "Arrangement")

- **Energy curve per section:** measured loudness per section (and per bar) against the declared levels.
- **Instrument map:** which tracks play where (the existing lanes view), with the events, seams and coherence overlays that exist today.

## Checks needed

| Check id | What it measures | Default | Threshold source | Rules |
|---|---|---|---|---|
| `form.bar_counts` | section lengths in bars of their metre against the phrase unit, alone or as a group of up to three consecutive sections; the ending free; whole bars of the metre; duration against the brief's `length` | on the 4-bar unit; inside the range; error | [R S7]; genre configs (`unit`, `group`, `free_ending`, per-section ranges); the brief | R1 |
| `form.references_resolve` | every referenced section form, theme and track exists | error | [R S1] | R2 |
| `form.energy_curve` | Spearman correlation between declared energy levels and measured section loudness; loudest minus quietest section in LU; with `lift_lu` (a genre's setting, e.g. pop_rock), each chorus minus the verse before it, every short pair named | at least 0.7; at least 4 LU; warn | hand-tuned | R3 |
| `seams.unprepared_swap` | existing `listen --seams` flag; a warn while Groove or Parts has not written the band (the verdict is then Mix's) | existing thresholds (preparation under 0.3 on a broad swap; the key-change rules) | [R S22] | R4 |
| `form.near_twins` | the ear's "sounds almost identical" line: two sections in a row whose mean band difference, loudness and onset rate all differ by less than the limits (quick master); a declared repeat and a section with unwritten patterns are not counted; skips while Groove or Parts has not written the band | 0.8 dB, 0.8 LU, 0.5 onsets a second; warn | hand-tuned (the ear's own limits) | R21 |
| `coherence.two_songs` | existing `listen --coherence` flag | under 58% shared cells and best-match motif under 0.45 | [R S23] | R5 |
| `events.drought_bars` | existing `listen --events`: bars without any event; without a highlight | over 16; over 32 (`events.highlight_drought`, which skips while the play lists name patterns no layer defines yet, saying which: the unit that defines them runs it; 033) | [R S23] | R6 |
| `loops.run_bars` | existing `listen --loops` | over 12 bars (DJ genres), over 8 (song genres) | [R S23] | R6 |
| `tension.respiro_rise` | existing `listen --tension` flag | rise under 0.6, last eight bars falling, or a climb over less than 40% of a rest of 12 bars or more | [R S23]; off by default outside DJ genres | R7 |
| `form.simultaneous_roles` | distinct roles within 10 dB of the loudest per section (from the clarity census) | at most 5; warn | [R S46]; value hand-tuned | R8 |
