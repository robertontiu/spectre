# Dubstep: Form (genre config)

Adds to [docs/steps/form.md](../../steps/form.md). Read [reference.md](reference.md) "Configuration" (Form), "Arrangement, length and versions" and, as a worked example, "Arc of drops and breakdowns".

## The sourced form

| Section | Bars | Notes | Source |
|---|---|---|---|
| Intro | 8-32 | atmosphere, a theme, or a beat for DJs; the first drop typically near bar 32 (about 55 s at 140): "a trope rather than a rule" | Wikipedia; EDMProd |
| Build | 8 (16 with a synth and drum build) | often a **false drop** of 2-4 bars before the real one | EDMProd |
| Drop 1 | 16-32, in 8-bar halves (1A, 1B, sometimes 1C) | a **switch at the half**: the bass voice, the drum loop or the rhythm changes | EDMProd |
| Mid-section | 8-16 | breakdown or a melodic section | Wikipedia |
| Build | 8 | | EDMProd |
| Drop 2 | 16-32 | **never a copy of drop 1**: new drums, a new bass, or another bass style | Cymatics |
| Outro | 8-16 | DJs blend over 16-32 bars at the 70-bpm feel | EDMProd; Mixgraph |

All rows [R: reference.md "Configuration", "Arrangement"]. Total 98 bars upward (EDMProd's riddim map: 2:48 at 140 before an outro); 128-144 bars is 3:39-4:07 at 140. One version, the original: extended mixes and radio edits are under 0.5% of tagged releases [R: reference.md "Versions"]. A VIP is a later reworked version with a new drop.

## Rules

- **form.dubstep.R1** [tool] Sections are multiples of 8 bars, except builds' false drops (2 or 4 bars) and sections marked `irregular`; total length inside the brief's range. *Check:* `form.bar_counts`, phrase unit 8. *Source:* 8-bar blocks [R: reference.md "Configuration" (EDMProd)].
- **form.dubstep.R2** [tool] The form has at least two drop sections, each of 16-32 bars made of 8-bar halves, and the first drop starts between bar 17 and bar 49. *Check:* `form.drops`. *Source:* [R: reference.md "Configuration", Form (the drop "often after the 16th or 32nd measure")]; the window is hand-tuned around that trope; warn on the window, error on the count.
- **form.dubstep.R3** [tool] Drop 2 is not a copy: the share of bars in drop 2 whose drum and riff patterns equal the same bar of drop 1 is at most 50%, or drop 2 uses a bass voice or drum kit that drop 1 does not. *Check:* `form.second_drop_differs`. *Source:* [R: reference.md "Arrangement", Second drop (Cymatics)]; 50% hand-tuned.
- **form.dubstep.R4** [tool] Every rest with the pulse out (breakdown, build) rises into the drop that follows, unless declared `"tension": "flat"`. *Check:* `tension.respiro_rise`, enabled. *Source:* build-and-drop dramaturgy [R: reference.md "The shared core" 4; PRODUCTION.md 4c (a)]. A build that loses energy on purpose declares `flat` [R: reference.md "Arc", Build 2].
- **form.dubstep.R5** [judge] Each drop has a declared switch at its half: the form names what changes at 1A to 1B (and 2A to 2B): the bass voice, the drum loop, the rhythm or a modulation; or declares `"loop": "long"` for a riddim drop that changes only by modulation. *Source:* [R: reference.md "Arrangement", Drops (EDMProd); "Configuration", Rate of change (Futureproof)].
- **form.dubstep.R6** [judge] The form states how drop 2 relates to drop 1 (what is new, and whether the energy is higher, equal or lower), and that statement agrees with the brief's energy direction and with the declared energy levels. *Source:* [R: reference.md "Arrangement" (Cymatics); LESSONS.md session 017 (drop 2 colder and simpler by plan; measured only 1.1 LU under drop 1 against a plan of 1.5-2)].
- **form.dubstep.R7** [judge] Each drop's arrival is prepared by removal: for the bar before each drop the form declares what leaves (drums, sub, everything) and for how long, or declares a cut-in with the reason. *Source:* drum elements removed before the drop "to create a silence gap" [R: reference.md "Drums", Build (EDMProd)]; "an arrival is subtraction at the transition, not better sounds" [R: LESSONS.md session 017 revision].
- **form.dubstep.R8** [guide] The outro can be an absence: the mid-bass leaves first, then the drums, then the sub; on a system the sub's leaving is felt physically. On small speakers the first step reads smaller, so make it more than the motif leaving. *Source:* [R: reference.md "The strand for this brief"; LESSONS.md session 017 "What didn't"].
- **form.dubstep.R9** [guide] A D&B switch (a section at 170-174 for 4-16 bars) and a false drop are current devices; use at most one of each. *Source:* [R: reference.md "Strands", D&B-switch hybrids (UKF 2023); EDMProd]; "at most one" is [I].
- **form.dubstep.R10** [guide] Drop 1 may be the peak. Energy that falls across the track is a form, not a failure, if the brief asks for it. *Source:* [R: LESSONS.md session 017].

## Rule room

**Fixed 75% / free 25%**, as shared. Fixed: 8-bar units, two drops that differ, the switch, the prepared arrival. Free: lengths inside the ranges, the energy direction (set by the brief), the outro, whether drop 1 is the peak. First value; derivation of the shared values: [control-run1-analysis.md](../../v2/control-run1-analysis.md).

## Shared rules, configured

| Rule | Value here | Source |
|---|---|---|
| form.general.R1 | phrase unit 8 | EDMProd |
| form.general.R3 | span between quietest and loudest section at least 6 LU | hand-tuned (drops against intro and outro; no measurement) |
| form.general.R6 | `events.drought_bars` 16, `events.highlight_drought` 32; `loops.run_bars` 8 (tearout 4; riddim drops may declare `long`) | PRODUCTION.md 4c; reference.md "Rate of change" |
| form.general.R7 | on (see R4) | PRODUCTION.md 4c |
| form.general.R8 | cap 6 roles (8 sources: parts.dubstep.R3) | census via reference.md; hand-tuned |
| form.general.R11 | the peak may be drop 1 | LESSONS.md session 017 |

## Checks needed

| Check id | What it measures | Default here | Threshold source | Rules |
|---|---|---|---|---|
| `form.bar_counts` | section lengths modulo 8; duration | multiple of 8; 3:30-4:30 or the brief's range; error | EDMProd; catalogue | R1 |
| `form.drops` (new) | number of sections of kind `drop`; each 16-32 bars in 8-bar halves; start bar of the first | at least 2 (error); first drop at bars 17-49 (warn) | reference.md; window hand-tuned | R2 |
| `form.second_drop_differs` (new) | bar-by-bar pattern equality of drop 2 against drop 1 (drums and riff); voices and kits used | at most 50% equal, or a new voice or kit; error | Cymatics; value hand-tuned | R3 |
| `tension.respiro_rise` | existing | existing thresholds; **on** | PRODUCTION.md 4c | R4 |
| `form.energy_curve` | as shared | correlation at least 0.7; span at least 6 LU; warn | hand-tuned | form.general.R3 |
| `events.drought_bars`, `events.highlight_drought`, `loops.run_bars`, `seams.unprepared_swap`, `coherence.two_songs`, `form.references_resolve`, `form.simultaneous_roles` | as shared, values in the configured table | | | form.general |
