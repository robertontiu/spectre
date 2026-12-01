# Transylvanian string band: Form (genre config)

Adds to [docs/steps/form.md](../../steps/form.md). Runs **after Melody and before Harmony** ([workflow.md](workflow.md)): it lays the tunes out as a cycle of dances and a chain of tunes inside each dance, with the tempo plan.

## The cycle and the chain

- **The cycle** runs from slow to fast, each dance with its own tempo and kontra rhythm ([brief.md](brief.md), the two tables). The csárdás dances of one cycle "share the same structure and differ in tempo, style, and melody" [V: Kotansky].
- **The chain.** Inside a dance the prímás plays one tune several times and moves to the next; the band does "not know or care how many times a tune is repeated" [V: Szalay 2021]. A workable chain: two to four tunes, each two to four times, an interlude of eight or six bars between some of them [I for the counts; V: Szalay 2021 for the interludes].
- **The tempo climbs.** Inside one dance "an acceleration can often be observed" [V: Pávai 1993 p. 90, my translation]; the Mezőség slow dance is "shaken up" (összerázás) into the faster one, where "the choppy kontra accompaniment becomes continuous" [V: Árendás 2018 ch. 8, my translation]. A dance never slows down; only the closing cadence may broaden.
- **Seams.** Two kinds, both sourced: a **stop and a new start**, where the prímás begins the next tune or dance alone and "the others join in after a few beats or bars"; and a **push**, where the tempo rises into the next dance without a stop [V: Szalay 2021; Árendás 2018 ch. 8]. Inside a dance, at a new tune, the accompanists "either hold the previous chord in the bars of transition, or sound another one at random" [V: Szalay 2021].
- **An opening that is not a dance** (optional): a listening tune (hallgató, keserves, table song, doină) in free time, `rhythm: "rubato"`.
- **The ending:** the last, fastest dance closes on its cadence. No fade [I].

## Declarations (form.marks)

`sections[name].dance`: the dance's local name (or `{"name", "rhythm"}`); `sections[name].rhythm` where the name is not in the engine's table or the band plays it otherwise; `sections[name].ending: true` on a closing section that broadens; `sections[name].metre` for a limping dance (for example `{"sig": "2+3+2+3/8", "bar16": 16}`: four pulses to the pattern bar, short-long-short-long); `cycle_order`: a reason, when the dances do not run from slow to fast; `sections[name].seam`: `stop` or `push`.

## Shared rules, configured

| Rule | Value here | Source |
|---|---|---|
| form.general.R1, `form.bar_counts` | phrase unit 2 pattern bars | lines of four bars, interludes "of eight or six bars" [V: Szalay 2021]; in the 2/4 dances a pattern bar is two bars |
| form.general.R3, `form.energy_curve` | span at least 3 LU across the cycle; warn | a trio has little to add but tempo and bow weight; hand-tuned |
| form.general.R4, seams | a `stop` seam is declared `"seam": "stop"`; the fiddle's lone bars are its preparation | [V: Szalay 2021] |
| form.general.R12 | the lead plays in every dance section; a section where it rests is an interlude played by the band only by declared exception | the prímás carries every tune [V: Szalay 2021] |

## Shared rules, overridden

- form.general.R5: changed to `warn`. Reason: a cycle is by construction a chain of different tunes at different tempos with different accompaniment rhythms, which is what `coherence.two_songs` measures as a split. The cycle is declared (`dance` per section) and checked by form.transylvania_strings.R1 and R2; the flag reaches the reviewer as context. Source: the dance cycle [V: Kotansky; Árendás 2018 ch. 8].
- form.general.R6: changed to `warn`. Reason: the event detectors count entries, exits and highlights, and a trio that plays throughout has few; the events of this music are the change of tune, the change of dance and the tempo steps, which the detectors do not read. `events.drought_bars` and `events.highlight_drought` are `warn` (uncalibrated for this genre; hand-tuned). The loop part (`loops.run_bars`) stays as shared.
- form.general.R7: off. Reason: `tension.respiro_rise` is a DJ-genre check; a dance cycle has no breakdown. `tension.respiro_rise` is `"off"`.

## Rules

- **form.transylvania_strings.R1** [tool] Every section names its dance, and its tempo lies inside the range of that dance's kontra rhythm: `limping_duvo` 40-80, `slow_duvo` 80-180, `fast_duvo` 69-138, `esztam` 82-240 (quarters a minute; `rubato` sections are exempt). Inside one dance the tempo never falls, from section to section or inside a ramp, except in a section marked `ending`. *Check:* `form.dance_cycle`. *Source:* [V: Pávai 1993 pp. 87-95] (the ranges; "acceleration"); the engine's dance table: engine/checks/genre_transylvania_strings.py `DANCES`.
- **form.transylvania_strings.R2** [tool] The cycle runs from slow to fast: each dance starts with at least as many kontra pulses a minute as the one before it (quarters in the dűvő dances, eighths in the fast dűvő and esztam dances), unless `form.marks.cycle_order` gives a reason. A warning, not an error. *Check:* `form.dance_cycle` (its warn part). *Source:* [V: Kotansky; Árendás 2018 chs 7.7, 8]; the pulse measure is this doc's [I].
- **form.transylvania_strings.R3** [judge] The chain is written down: for each dance the ledger lists its tunes in order, how many times each is played and where an interlude stands, and the arrangement matches the list. A dance of one tune played once, or a dance whose tunes all sound once and never return, needs a reason. *Source:* the chain of tunes [V: Szalay 2021]; the counts are [I].
- **form.transylvania_strings.R4** [guide] Let the tempo climb in steps or short ramps inside each dance, and take the biggest step at a change of dance. *Source:* [V: Pávai 1993 p. 90; Árendás 2018 ch. 8].
- **form.transylvania_strings.R5** [guide] Start each dance with a tune that "is suitable to start a dance"; keep the brightest for last. *Source:* [V: Szalay 2021].
- **form.transylvania_strings.R6** [guide] One dance well played is a track. A cycle of three dances in four minutes gives each too little time to settle; the tradition's cycles last twenty minutes. *Source:* [V: Árendás 2018 ch. 7.4]; [I].
- **form.transylvania_strings.R7** [guide] The peak is the fastest dance at its last tune, not an added layer. What is withheld before it is tempo. *Source:* [I], from the cycle's order.

## Rule room

**Fixed 75% / free 25%.** The shared value. Fixed: the cycle from the brief, the tempo class of each dance, no slowing, the kinds of seam. Free: how many tunes and repeats, where the interludes stand, the size of each tempo step, the length of each dance.

## Ledger block, additions

Locked: the order of the dances; each section's dance, tempo and seam kind; the chain (tune, repeats, interludes) per dance.

## Checks needed

| Check id | What it measures | Default here | Threshold source | Rules |
|---|---|---|---|---|
| `form.dance_cycle` (new) | per section: a declared dance, tempo inside the rhythm's range, no slowing inside a dance (error); dances ordered by kontra pulses a minute (warn) | error and warn | Pávai 1993 pp. 87-95; Kotansky; Árendás 2018 | R1, R2 |
| `form.bar_counts` | section lengths on a unit of 2 pattern bars | error | Szalay 2021 | form.general.R1 |
| `coherence.two_songs` | | warn | a cycle is several dances by construction | form.general.R5 |
| `events.drought_bars`, `events.highlight_drought` | | warn | uncalibrated here | form.general.R6 |
| `tension.respiro_rise` | | off | no breakdown | form.general.R7 |
| `form.energy_curve` | span at least 3 LU | warn | hand-tuned | form.general.R3 |
| `form.references_resolve`, `seams.unprepared_swap`, `loops.run_bars`, `form.simultaneous_roles` | as shared | shared | shared | form.general |

## Sources

[reference.md](reference.md) "Sources".
