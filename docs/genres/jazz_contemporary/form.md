# Contemporary jazz: Form (genre config)

Adds to [docs/steps/form.md](../../steps/form.md). Form lays out sections that already have their cycles and themes: which follows which, where the solos are and what they run over, and the track's dynamic arc.

## The shapes this genre uses

No single plan is standard. What the sources and the reference lists show:

- **Sections defined by their cycles.** A piece may run one layered cycle through most of its length with short stable phrases between ("structural"), bring a second layer in for a short stretch to build tension ("phrasal"), or bring back its first ostinato later, reduced, against a new one ("developmental") [V: Schumann 2.5-2.7]. In one studied piece cycles fill 59% of its length (112 of 168 bars) [V: Schumann, fn. 24].
- **A and B sections with their own meters or groupings** [V: Orco, on "Poles" and "Pendulum"].
- **Solo sections** over the theme's form, over a vamp that grows, or over separate changes ([harmony.md](harmony.md) R3). A solo over a vamp ends on a cue: a written figure, a unison, a cut. This is [I]: the analyses read do not describe solo sections.
- **A wide dynamic arc.** A mixer who works with one of the reference bands describes music that moves between long solos, quiet piano parts and loud driving sections [V: SonicScoop, on Nic Hard and Snarky Puppy]. Quiet openings and long builds are common in the piano-trio records [I, from the reference list].
- **The head-solos-head plan** of the standard is available and is one option, not the default.

**Length.** See [brief.md](brief.md): the measured middle half is 4:13-7:22 (acoustic) and 3:59-6:32 (groove).

## Shared rules, configured

| Rule | Value here | Source |
|---|---|---|
| form.general.R1, phrase unit | section lengths are whole multiples of the section's metric cycle (not of 4 engine bars); stated in the piece's own bars and in pulses | [V: Schumann 2.3]; [R: reference.md "Engine mapping", meters] |
| form.general.R3, energy span | at least 6 LU between the quietest and loudest section (shared 4); rank correlation as shared | a wide arc [V: SonicScoop]; the value is hand-tuned and has no session behind it |
| form.general.R4, seams | as shared; a cut onto a unison figure is declared `"seam": "cut"` | [R: PRODUCTION.md 4b] |
| form.general.R5, `coherence.two_songs` | as shared; a form with contrasting A and B meters declares `"acts": "intended"` only if no theme or cell crosses between them | [R: PRODUCTION.md 4b] |
| form.general.R6, `events.drought_bars`, `events.highlight_drought` | `warn` only | calibrated on DJ and song genres [R: PRODUCTION.md 4c]; never run on this genre |
| form.general.R6, `loops.run_bars` | over 12 bars; `warn`; a vamp under a solo is declared `"loop": "long"` | an ostinato repeats by design |
| form.general.R7, `tension.respiro_rise` | off | off outside DJ genres by default (shared) |
| form.general.R8, simultaneous roles | at most 5 (shared) | hand-tuned (shared) |
| form.general.R13, endings | a cut on a unison, a return of the opening cell alone, or the ostinato thinning out are all in the idiom; a plain fade of the full band is not | [I] |

## Rules

- **form.jazz_contemporary.R1** [tool] Every section names the section form (and so the cycle) it uses, its length is a whole multiple of that cycle unless marked `incomplete`, and its bar numbers are given both in the piece's meter and in engine bars. *Check:* `form.bar_counts`, configured to count in metric cycles. *Source:* [V: Schumann 2.3]; the engine's four-beat pattern bar [R: reference.md "Engine mapping"].
- **form.jazz_contemporary.R2** [judge] Every solo section declares a trajectory: the energy it starts at, the energy it ends at, and how it exits (a written figure, a unison with the theme, a cut, a return of the cell). A solo section with a flat declared energy and no named exit fails. *Source:* [I] from the vamp solo of the idiom; form.general.R11 (something is withheld before the peak).
- **form.jazz_contemporary.R3** [judge] The opening cell or theme returns after the middle of the track, the same, reduced or re-metered, and the ledger says where; or the form is declared through-composed and the ledger names what carries from the first section to the last. *Source:* developmental cycles (an early ostinato returns later, reduced) [V: Schumann 2.7]; form.general.R9.
- **form.jazz_contemporary.R4** [guide] Change the drums' relation to the ostinato at a section line before you change anything else. *Source:* groove.jazz_contemporary.R10.
- **form.jazz_contemporary.R5** [guide] Put the quietest section late: a breakdown to the ostinato alone, or to the theme on one instrument, before the last statement. *Source:* form.general.R14, R17; LESSONS.md "What transfers everywhere" [R].
- **form.jazz_contemporary.R6** [guide] One place where the cycle breaks (a bar of 4/4, a silence of one group) is the track's surprise; name it. *Source:* form.general.R15; incomplete cycles [V: Schumann 1.2].
- **form.jazz_contemporary.R7** [guide] Let a solo take the track to its peak and the theme come back on top of it, instead of returning to a quiet head. *Source:* [I]; form.general.R16.

## Rule room

**Fixed 75% / free 25%**, as shared (tested and inferred). Fixed: every section on a named section form in whole cycles, with its bars counted in the piece's meter and in engine bars, a declared trajectory and exit for every solo section, the return of the opening cell or theme or a declared through-composed form. Free: the order, number and lengths of the sections, where the solos are, the arc. First value; derivation of the shared values: [control-run1-analysis.md](../../v2/control-run1-analysis.md).

## Checks needed

| Check id | What it measures | Default here | Threshold source | Rules |
|---|---|---|---|---|
| `form.bar_counts` | section lengths in pulses modulo the section's metric cycle; both bar numberings present; duration against the brief's `length` | whole multiples or `incomplete`; inside the range; error | Schumann; brief.md | R1; form.general.R1 |
| `form.references_resolve` | as shared | error | shared | form.general.R2 |
| `form.energy_curve` | rank correlation; span | at least 0.7; at least 6 LU; warn | hand-tuned | form.general.R3 |
| `seams.unprepared_swap`, `coherence.two_songs` | as shared | shared | shared | form.general.R4, R5 |
| `events.drought_bars`, `events.highlight_drought` | as shared | warn | not calibrated on this genre | form.general.R6 |
| `loops.run_bars` | on the full track | over 12 bars; warn; `"loop": "long"` exempts a solo vamp | not calibrated on this genre | form.general.R6 |
| `tension.respiro_rise` | | off | shared default | form.general.R7 |
| `form.simultaneous_roles` | as shared | at most 5; warn | hand-tuned | form.general.R8 |

## Sources

[V] Orco 2025; Schumann (URLs in [workflow.md](workflow.md)); SonicScoop, "Mix Analysis: How Nic Hard Mixed 'Shofukan' by Snarky Puppy": https://sonicscoop.com/?p=59449 . [R] [reference.md](reference.md); docs/PRODUCTION.md 4b, 4c; docs/LESSONS.md.
