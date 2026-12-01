# Fanfare: Groove (genre config)

Adds to [docs/steps/groove.md](../../steps/groove.md). **Runs merged with Parts, as one agent** ([workflow.md](workflow.md) "The merged step"): read [parts.md](parts.md) with this file. This layer holds the big drum, the second percussion and the band's time feel; the tubas and the afterbeat horns are in the `parts` layer. Background: [reference.md](reference.md) sections 2 and 3.

## The feel

**2/4, a fixed duple pulse.** "The duple meter of the accompanying pulse is always clear and fixed" [V: TOL pp. 71-72]. The beat is the band's, not the drummer's alone: the big drum's boom and the tubas mark the beats, the cymbal and the tenor and baritone horns the afterbeats. The first half of that sentence is sourced (tubas and the big drum "provide the accompaniment" [V: EZ-brass]); the afterbeat figure is the lăutar dance band's *estam* carried over [R: docs/genres/joc_tiganesc/groove.md] and is **[I]** for the brass band: no source read describes it note by note.

Straight time: nothing in the sources speaks of swing, and the nearest swung brass (a second line, a big band) is a wrong sound ([brief.md](brief.md)). Tempo and key are locked by Melody.

## Patterns (one pattern bar = two bars of 2/4 = 16 steps; a beat = 4 steps)

Starting points. The instrument is the engine's `toba`, "struck by one player with a felt mallet and a rod" [R: docs/MANUAL.md]; the patterns are [I] from the feel above and from the joc genre's drum table [R].

| Voice | Pattern | Use |
|---|---|---|
| `boom` (the mallet on the head) | `X...x...X...x...` | every beat |
| `cinel` (the cymbal) | `..x...x...x...x.` | the afterbeats |
| `both` | `X...............` on the first beat of a strain, or on every beat of the last strain | the accent |
| `rim` | knocks | a thin first statement |
| second percussion (snare) | afterbeats with ghost semiquavers before them; a roll into a new strain | larger bands only |
| manea | the boom and the cymbal play the dance's syncopated cell (declare it in `groove.marks.cell`) instead of the even beat | "accompanying instruments announcing a syncopated Arab- or Turkish-related" rhythm [V: TOL p. 82] |

## Rules

- **groove.fanfare.R1** [tool] In every dance section a low voice (the big drum's boom or a tuba) sounds on at least 90% of the beats, counted over the `groove` and `parts` layers together. Sections the form marks `free`, `rubato`, `break` or `stop` are left out. *Check:* `groove.duple_pulse`. *Source:* "the duple meter of the accompanying pulse is always clear and fixed" [V: TOL pp. 71-72]; the 90% is hand-tuned.
- **groove.fanfare.R2** [judge] The ledger names the dance the groove plays (hora, sârba, bătută, manea, march) and it matches the brief; for a manea the syncopated cell is declared in `groove.marks.cell`. *Source:* the dance style is what the players agree on [V: TOL p. 57]; the manea's rhythm [V: TOL p. 82].
- **groove.fanfare.R3** [guide] The drum is one player with two hands: boom and cymbal answer each other and never both run semiquavers. *Source:* [R: docs/MANUAL.md `toba`; V: TOL p. 8].
- **groove.fanfare.R4** [guide] Announce a new strain: a `both` stroke, a bar of rim, a short roll on the second percussion. Fills point at the strain line (groove.general.R13). *Source:* [I], after the joc genre [R].
- **groove.fanfare.R5** [guide] Vary velocity, not the pattern: the pulse is fixed, the accents move (a harder boom on the first beat of each 2/4 bar, a lighter one on the second). *Source:* rule of room 1 [R: docs/steps/README.md]; [I].
- **groove.fanfare.R6** [guide] Hold the drum back for one statement of a strain, or drop to the rim, so that its return lifts: the band's density is the only "arrangement" this music has. *Source:* [I].

## Rule room

**Fixed 50% / free 50%.** The shared value. Fixed: the duple pulse, the straight feel, the tight timing. Free: the strokes, the accents, the fills, how the drum thins and returns.

## Shared rules, configured

| Rule | Value here | Source |
|---|---|---|
| groove.general.R1, feel | every voice: swing straight, placement 0 ms, humanizing declared | "clear and fixed" [V: TOL]; no measured placement data |
| groove.general.R2, microtiming | SD at most 10 ms per voice; maximum 30 ms | tighter than the shared default because the band's pulse is the anchor; values hand-tuned (as the joc genre) |
| groove.general.R4, velocities | the shared floor | shared |
| groove.general.R5, syncopation | the shared band (above zero: the afterbeat; a manea sits higher) | shared |
| groove.general.R6, roll rate | as shared: at quarter = 180 a semiquaver roll is already 12 strokes a second, so rolls are short | LESSONS.md 019 [R] |
| groove.general.R10, variation | `loops.run_bars`: at most 8 pattern bars unchanged | "something changes every strain"; hand-tuned |

## Shared rules, overridden

- groove.general.R8: off. Reason: the bass (the tubas) is in Parts, and the same merged unit runs `clarity.masked_share` at Parts.
- groove.general.R9: off. Reason: as above; parts.general.R4 checks the tuba against the chart (`bass.follows_chart` at Parts).
- groove.general.R11: off. Reason: Melody locked tempo and key ([workflow.md](workflow.md)).

## Ledger block, additions

- **Decisions:** the dance; the drum's pattern per strain; where the drum thins or stops.
- **Locked:** the feel (straight, placement 0).

## Checks needed

| Check id | What it measures | Value here | Threshold source | Rules |
|---|---|---|---|---|
| `groove.duple_pulse` (new) | per dance section: share of beats with a tuba or big-drum onset (error); share of afterbeats with an accompaniment onset (the warn part, parts.fanfare.R1) | at least 90% of beats; error | reference; share hand-tuned | R1 |
| `groove.microtiming_range` | SD and maximum per voice | 10 ms; 30 ms; error | hand-tuned | groove.general.R2 |
| `loops.run_bars` | near-identical bars | at most 8 pattern bars | hand-tuned | groove.general.R10 |
| `clarity.masked_share`, `bass.follows_chart`, `ledger.tempo_key_lock` | not run in Groove | off here | this file | (groove.general.R8, R9, R11, off) |
| `groove.feel_declared`, `groove.humanize_structure`, `groove.velocity_levels`, `groove.syncopation_index`, `groove.roll_rate`, `ring.tone` | as shared | shared | shared | groove.general |

## Sources

[V] TOL, EZ-brass; [R] docs/genres/joc_tiganesc/groove.md; docs/MANUAL.md (`toba`); docs/LESSONS.md (019).
