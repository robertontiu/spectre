# Step 6: Form

The timeline: which sections, how long, in what order; the energy curve; who is in and who is out. It happens at different times in different families: in loop-first music the parts exist before the form and the form is made by muting and unmuting; in song and score music the form comes with the song (V2 2.1).

Conventions: [README.md](README.md). Background this doc condenses: [PRODUCTION.md](../PRODUCTION.md) 4, 4b, 4c.

## What the step owns

- **Writes:** the `form` layer: the section list (name, bars, which section form of the harmony and which theme it carries), the in/out map (which tracks or roles sound in each section), the intended energy level per section, tempo changes, the declared nature of each seam (`prepared`, `cut`) and of each long loop or plateau (`loop: long`, `tension: flat`).
- **Reads:** everything written so far.
- **Does not:** write new parts (Parts), the lead's phrasing (Performance), or the devices that realise a transition: risers, fills as effects, filter rides, stops (Detail). Form decides *that* a seam is prepared and by what kind of means; Detail builds it.

## How to work

**What form is for a listener.** Listeners do not track large-scale plans; they track recognisable material coming back. Re-ordering the sections of a classical movement did not change listeners' preference, and listeners barely noticed whether a piece ended in its home key [R: PRODUCTION.md 4b, Karno & Konečni 1992; Cook 1987]. So form is not a diagram to fill. It is three things a listener can feel: **what comes back** (the through-line), **how the energy moves** (tension and release), and **how each change is led into** (the seams).

1. **Name the through-line first.** What carries from the first section to the last: a motif, a sound, a rhythm cell. Unity comes from recurring material transformed, not replaced. New material in a second half is fine when it was foreshadowed or grows out of the first [R: PRODUCTION.md 4b]. A shared key and kick are not enough: one track kept both and was still heard as "a different song" [R: LESSONS.md, session 020].
2. **Draw the energy curve before the section list.** One line: where it starts, where the main peak is, where it rests, how it ends. Loudness and note density carry most of felt tension, and listeners respond to the *direction* of change [R: PRODUCTION.md 4c, Farbood 2012]. So a curve needs slopes, not only levels.
3. **Build peaks by withholding.** The strongest responses come from a prepared event in a predictable context: a sudden change of texture or dynamics, the entry of a new voice, a widening of the frequency range, a solo line stepping out [R: PRODUCTION.md 4]. Euphoria is made before the release: withhold the hook, keep the first peak smaller, start the breakdown from almost nothing [R: LESSONS.md session 007]. A climb-only arc still needs subtraction placed inside the climb [R: LESSONS.md session 010].
4. **Lay out sections in the genre's phrase units** and decide who is in and out. In loop-first music the practical method is subtractive: fill the timeline with everything, then remove [R: producer-workflow.md 2.2, DeSantis]. Thin the accompaniment when the lead enters. Engineers count arrangement elements (foundation, pad, rhythm, lead, fills) and limit how many sound at once [B: Owsinski].
5. **Design every seam.** A boundary is as strong as the number of things that change at once; what makes it feel forced is that nothing prepared it [R: PRODUCTION.md 4b]. Three seam shapes: the **drop-out or drop-in** (level, low end, pulse and density move together) and **layering** (the bed stays, things enter or leave) read at once. The **swap** (content changes while energy stays) needs preparation: a ramp toward the new state, an element of the next section entering early, a sound carried across, a return to a state heard before, a signal on the line. A deliberate hard cut is legitimate when the track is built around it, and it is declared.
6. **Make every rest rise.** A breakdown is quiet in level and rising in tension: pitch, noise, density, unresolved harmony, a swelling pad. A level drop with nothing rising inside it is dull [R: PRODUCTION.md 4c (a)].
7. **Pace the repetition.** Repetition is the medium, and liking follows an inverted U with exposure. A small change every 4-8 bars and a larger one every 8-16 is the working rate in dance music; song genres change faster [R: PRODUCTION.md 4c (c)].
8. **Keep an expectation ledger.** For each section, what it teaches the listener to expect; and the one or two places where the track breaks it. Random variation everywhere lowers the effect of the one event that matters [R: PRODUCTION.md 4, "What follows for a producer agent"].
9. **Design the ending.** Ending at the peak, a decay that is the form, a device that returns one last time: each is a decision. A wind-down outro by habit is not [R: LESSONS.md sessions 010, 011].

## Rules

- **form.general.R1** [tool] Section lengths stay on the genre's phrase unit (default 4 bars, counted in bars of the section's metre): each section is a multiple of the unit, or it and the sections right after it (a group of at most three) add up to one: a 6-bar head and its 2-bar break, a 7-bar build and its 1-bar cliff. The track's ending is free. A section marked `irregular` with a reason is exempt. Every section is a whole number of bars of its metre; the total duration lies inside the brief's length range. *Check:* `form.bar_counts`. *Source:* phrase units [R: CRAFT.md 6; PRODUCTION.md 4c]; the brief [R]. Calibrated on sessions 016-027: a multiple of 4 per section failed 8 of the 12 (their off-unit sections come in groups of 6+2, 7+1, 30+2, 3+1 bars and in endings of 5 and 11+3); with groups and a free ending all 12 pass. The group size of three is the largest those sessions needed; hand-tuned beyond that. (The v1 "bar counts" writing check.)
- **form.general.R2** [tool] Every section references a section form that exists in the harmony layer and themes that exist in the melody layer; every track named in the in/out map exists. *Check:* `form.references_resolve`. *Source:* V2 section 5 (layers merge at render time) [R].
- **form.general.R3** [tool] The rendered energy follows the declared curve: the rank order of the sections' declared energy levels and of their measured loudness agree at or above the threshold, and the span between the quietest and loudest section is at least the genre's minimum. *Check:* `form.energy_curve`. *Source:* loudness dominates felt tension [R: Farbood 2012]; "peaks come from the music, not the drums" (an arc that stays a ruler) [R: LESSONS.md session 016]; defaults (rank correlation at least 0.7; span at least 4 LU) are hand-tuned. (The v1 "loudness span" writing check.)
- **form.general.R4** [tool] No seam is a broad, unprepared swap, unless the section is declared `"seam": "cut"`. *Check:* `seams.unprepared_swap`. *Source:* PRODUCTION.md 4b, calibrated on the owner's verdicts [R].
- **form.general.R5** [tool] The track does not split into two songs, unless the form declares `"acts": "intended"`. *Check:* `coherence.two_songs`. *Source:* PRODUCTION.md 4b and 4c recalibration [R].
- **form.general.R6** [tool] No stretch runs longer than the genre's limit without an event, and no loop runs unchanged longer than the genre's limit, unless declared `"loop": "long"`. *Checks:* `events.drought_bars`, `loops.run_bars`. *Source:* PRODUCTION.md 4c, calibrated [R].
- **form.general.R7** [tool] In genres that enable it, every rest of four bars or more with the pulse out rises into what follows, unless declared `"tension": "flat"`. *Check:* `tension.respiro_rise`. *Source:* PRODUCTION.md 4c (a), calibrated on DJ genres [R].
- **form.general.R8** [tool] At no point do more arrangement roles sound together than the genre's cap, counted as distinct roles within 10 dB of the loudest in the section's census. *Check:* `form.simultaneous_roles`. *Source:* the limit on simultaneous arrangement elements [B: Owsinski]; the default cap of 5 is hand-tuned; warn.
- **form.general.R9** [judge] The through-line is named and present: the ledger names what carries across the whole track (a motif, a sound, a cell), the section list shows it in the first section and the last, and every section that introduces new melodic material either was foreshadowed earlier or carries the through-line beside the new material. *Source:* PRODUCTION.md 4b [R].
- **form.general.R10** [judge] Every seam has a named kind: for each boundary the form states drop-out, drop-in, layering or swap, and for each swap either the means of preparation (ramp, early entry, carried sound, return, signal) or `cut` with the reason. *Source:* PRODUCTION.md 4b [R].
- **form.general.R11** [judge] The form has one main peak and something is withheld before it: the ledger names the peak section, the declared energy is highest there (ties with at most one other section), and at least one element or a level step is held back in the section or sections before it so that the peak adds something. *Source:* PRODUCTION.md 4 (documented triggers); LESSONS.md sessions 007, 010 [R].
- **form.general.R12** [judge] The in/out map makes room for the lead: in sections where the lead (or, in `vocal_ready` mode, the guide melody) plays, the map removes or thins at least one accompaniment role that occupies the lead's register in sections where it does not, or the ledger states why the texture stays full. *Source:* "arrangement first" [R: PRODUCTION.md 2]; producer-workflow.md 4 (Form to Parts thinning) [R].
- **form.general.R13** [judge] The ending is a stated decision: the ledger says how the track ends (on the peak, by decay, by a return, by a fade that the genre config allows) and the last section matches it. *Source:* LESSONS.md sessions 010, 011 [R].
- **form.general.R14** [guide] Subtraction is the strongest tool. A section where the beat leaves, a bar of true silence before the release, a peak with something removed first. *Source:* LESSONS.md "What transfers everywhere" [R].
- **form.general.R15** [guide] Build certainty, then spend one surprise. Name it in the ledger and check after rendering that it is audible. *Source:* PRODUCTION.md 4 [R].
- **form.general.R16** [guide] A peak can be the whole band adopting the track's cell, or the hook finally stated plainly, instead of more loudness or a key change. *Source:* LESSONS.md sessions 009, 021 [R].
- **form.general.R17** [guide] The smallest section must be the clearest. When the texture shrinks, what remains is exposed. *Source:* LESSONS.md session 014 [R].
- **form.general.R18** [guide] (retired 2026-12-01: anti-repetition paused by the owner, ORCHESTRATION.md standing rule 22) Do not reuse a favourite track's structure.
- **form.general.R19** [guide] A decay, a count-down or a growing chain can *be* the form when it is the subject. *Source:* LESSONS.md sessions 006, 011, 014 [R].
- **form.general.R20** [guide] When the form counts on notes a later step still owes (a solo, a doubling withheld for the peak, a line Performance will write), put that pattern's name in the section's play list now and name it and its owner under Open items: the merge treats a pattern no layer defines yet as pending and drops it with a notice until the later step defines it under that name, so that step needs no request to reopen the locked section list. *Source:* retro of session 029-clockwork, P2 [R: docs/v2/retros.md].

## Rule room

**Fixed 75% / free 25%.** First value; evidence: tested for the fixed share, inferred for the free quarter.

The fixed share is the genre's section plan: section kinds and lengths, the energy order (R3), the length. Free: the surprise, how each seam is prepared, the through-line, where events fall.

The control fixed about 90%: 4 of 4 runs held it and each track got its arc from it. The stronger runs used the free part to build their own idea onto a fixed section; the weaker ones restated the fixed items as their plan. R5 and R6 fired because of fixed items in 4 and 3 of the 4 runs: a genre form config that makes a check fire by construction switches it to `warn` or off in the same file. A genre config states its own value; one above this needs a reason line. Derivation and limits: [control-run1-analysis.md](../v2/control-run1-analysis.md), section 7.

## Common failures

- **Sections written separately and butted together**: the forced seam (session 019, bar 81).
- **A second half that is a different song** (session 020).
- **A ruler-flat energy curve**: constant kick and bass, layers added and removed with no change in level.
- **A dull rest**: the same pad and arpeggio for 16-48 bars, then a short riser.
- **Loops that run too long before anything breaks.**
- **The peak with nothing held back**, so it is only louder.
- **Surprise everywhere**, which is none.
- **A habitual outro.**

## Ledger block

- **Decisions:** the through-line; the section list with bars; the peak; the kind of each seam; the ending; the expectation and its planned break.
- **Locked:** the section order and lengths, the peak's position, the through-line, the declared cuts. Detail may need a bar added for a stop or a cut point: that is a queued request (Detail to Form: producer-workflow.md 4).
- **Open items:** seams Detail must build; parts Parts must thin or add; sections flagged and justified.
- **Render and readout:** the arrangement render's version; section loudness table; seams, coherence, events, loops, tension results.

## Views (V2 6.1, "Arrangement")

- **Energy curve per section:** measured loudness per section (and per bar) against the declared levels.
- **Instrument map:** which tracks play where (the existing lanes view), with the events, seams and coherence overlays that exist today.

## Checks needed

| Check id | What it measures | Default | Threshold source | Rules |
|---|---|---|---|---|
| `form.bar_counts` | section lengths in bars of their metre against the phrase unit, alone or as a group of up to three consecutive sections; the ending free; whole bars of the metre; duration against the brief's `length` | on the 4-bar unit; inside the range; error | calibrated on sessions 016-027; genre configs (`unit`, `group`, `free_ending`, per-section ranges); the brief | R1 |
| `form.references_resolve` | every referenced section form, theme and track exists | error | V2 section 5 | R2 |
| `form.energy_curve` | Spearman correlation between declared energy levels and measured section loudness; loudest minus quietest section in LU | at least 0.7; at least 4 LU; warn | hand-tuned | R3 |
| `seams.unprepared_swap` | existing `listen --seams` flag | existing thresholds (preparation under 0.3 on a broad swap; the key-change rules) | PRODUCTION.md 4b, calibrated on 6 tracks | R4 |
| `coherence.two_songs` | existing `listen --coherence` flag | under 58% shared cells and best-match motif under 0.45 | PRODUCTION.md 4c, calibrated | R5 |
| `events.drought_bars` | existing `listen --events`: bars without any event; without a highlight | over 16; over 32 (`events.highlight_drought`) | PRODUCTION.md 4c, calibrated | R6 |
| `loops.run_bars` | existing `listen --loops` | over 12 bars (DJ genres), over 8 (song genres) | PRODUCTION.md 4c | R6 |
| `tension.respiro_rise` | existing `listen --tension` flag | rise under 0.6, last eight bars falling, or a climb over less than 40% of a rest of 12 bars or more | PRODUCTION.md 4c; off by default outside DJ genres | R7 |
| `form.simultaneous_roles` | distinct roles within 10 dB of the loudest per section (from the clarity census) | at most 5; warn | Owsinski; value hand-tuned | R8 |

## Sources

- [R] docs/PRODUCTION.md 4, 4b, 4c and their source lists (Huron 2006; Solberg 2014; Solberg & Dibben 2019; Butler 2006; Bregman 1990; Lerdahl & Jackendoff 1983; Bruderer et al. 2006-2010; Karno & Konečni 1992; Cook 1987; Margulis 2014; Farbood 2012; Cheung et al. 2019; Chmiel & Schubert 2017; Snoman).
- [R] docs/LESSONS.md "Across genres" (sessions 006, 007, 009-011, 014, 016, 019-021); docs/CRAFT.md 6-7; docs/v2/producer-workflow.md 2.2, 4 (DeSantis; Gelineck & Serafin).
- [B] B. Owsinski, *The Mixing Engineer's Handbook* (the five arrangement elements and the limit on how many sound at once).
