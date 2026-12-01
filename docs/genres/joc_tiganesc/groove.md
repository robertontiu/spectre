# Joc țigănesc: Groove (genre config)

Adds to [docs/steps/groove.md](../../steps/groove.md). **Runs merged with Parts, as one agent** ([workflow.md](workflow.md) "The merged step"): read [parts.md](parts.md) with this file. This layer holds the drum and percussion patterns and the band's time feel; the bass and the afterbeat chords are in the `parts` layer. Background: [reference/band-and-patterns.md](reference/band-and-patterns.md) ("Rhythm patterns per instrument", percussion).

## The feel

**2/4**, felt in two, or at fast tempos in one per bar. Bass on the beats, chords on the afterbeats ("oom-pa", the *estam* of fast movements) [R: reference/mix-and-master.md, Configuration, "Meter and feel"]. **The band is steady**: "the bass and the afterbeat never waver; the violin's freedom is heard against them" [R: reference/tradition.md "Chaos"]. The accompaniment is the metric anchor of this music [V: Rădulescu 1993]. And it lifts: "the 2/4 here lifts and turns (the dancers hop and turn), it doesn't march" [R: tradition.md].

Tempo and key are locked by Melody; the tempo climb between rounds is Form's.

## Patterns (one pattern bar = two bars of 2/4 = 16 steps) [R: band-and-patterns.md]

| Voice | Pattern | Use |
|---|---|---|
| Tobă, `boom` | `X...x...X...x...` on the beats | the feet |
| Tobă, `both` or `cinel` | `X.......X.......` on the 1 of each 2/4 bar; on the afterbeats in the hottest round | accent, heat |
| Tobă, `rim` | knocks | a sparse section |
| Snare (`kitsnare` as tobă mică) | afterbeats `..x...x...x...x.` with ghost sixteenths (`o`) before them; rolls (`R`, `T`) into a new round | the crack |
| Darbuka | `doum` on the beats, `tek` on afterbeats and sixteenths, `ka` ghosts | modern wedding colour |
| Claps, snaps | afterbeats, or 2 and 4 of the 2/4 pair | the dancers: they join as the wedding heats up |

Percussion in the tradition: two-skin drums with a cymbal on top, struck with a mallet on the skin and a thin stick on the rim or cymbal; the fanfares' big drum; today's bands add the kit and the čoček rhythm; the dancers clap and snap their fingers [R: band-and-patterns.md].

## Shared rules, configured

| Rule | Value here | Source |
|---|---|---|
| groove.general.R1, feel | every drum and percussion voice: swing straight, placement 0 ms, humanizing `consistent placement` or `structured drift` | "steady" [R]; no measured placement data for lăutar bands |
| groove.general.R2, microtiming | SD at most 10 ms per voice; maximum 30 ms | tighter than the shared default because the band is the anchor [V: Rădulescu 1993; R]; values hand-tuned |
| groove.general.R4, velocities | at least 3 levels on tobă and snare; ghosts 0.15-0.45 (shared) | ghost sixteenths before the afterbeat [R] |
| groove.general.R5, syncopation | above 0 (the afterbeat) and at or under the shared upper limit | no measured band |
| groove.general.R6, roll rate | as shared: no snare or clap faster than sixteenths. At 110-140 a sixteenth roll into a round is 7-9 hits a second | LESSONS.md 019 [R]. The engine's `R`/`T` roll marks must be checked against this |
| groove.general.R8, R9 | not applied here: the bass is in Parts | [workflow.md](workflow.md) |
| groove.general.R10, variation | `loops.run_bars`: over 8 pattern bars (one long strain) | "something changes every strain" [R: Configuration, "Rate of change"; hand-tuned there] |
| groove.general.R11 | does not apply: Melody locked tempo and key | [workflow.md](workflow.md) |

## Rules

- **groove.joc_tiganesc.R1** [tool] In every dance section the duple pulse is complete: across the `groove` and `parts` layers together, a low voice (tobă boom or bass) sounds on each beat and a high or mid voice (snare, cinel, clap or the afterbeat chord) on each afterbeat, in at least 90% of the bars, outside stops the form declares. *Check:* `groove.afterbeat` (new). *Source:* "bass on the beats, chords on the afterbeats"; "a clear duple pulse in the accompaniment" [R: Configuration]; 90% is hand-tuned.
- **groove.joc_tiganesc.R2** [tool] The low drum does not play every eighth: in dance sections the tobă's `boom` has no more than two strokes per bar of 2/4, outside declared fills. *Check:* `groove.low_drum_density` (new). *Source:* the wrong feeling "a battle or a stampede: a pounding four-on-the-floor or a march" [R: tradition.md]; the limit is hand-tuned from the pattern above.
- **groove.joc_tiganesc.R3** [judge] The percussion grows with the room: the ledger gives the percussion of each round, the first dance round is the sparsest in voices, and claps and snaps enter after it (or the ledger says why the room is already clapping at the start). *Source:* "let them join as the wedding heats up" [R: band-and-patterns.md]; the climb as dramaturgy [R: LESSONS.md, 010].
- **groove.joc_tiganesc.R4** [guide] Keep one drum player in mind: boom and cymbal are one person's two hands, so they answer each other and do not both run sixteenths. *Source:* "one player, two layers by construction" [R: mix-and-master.md "Layer roles"].
- **groove.joc_tiganesc.R5** [guide] Announce a new round: a snare roll, a `both` stroke, a bar of rim. Rolls point at the round line (groove.general.R13). *Source:* [R: band-and-patterns.md].
- **groove.joc_tiganesc.R6** [guide] For the slow opening use the same oom-pa at the slow tempo, not a free lament: bass on the beat, the chop on the afterbeat. It worked as "a metred slow-dance door". *Source:* [R: band-and-patterns.md "What session 010 learned"].
- **groove.joc_tiganesc.R7** [guide] The darbuka is the modern wedding's colour; in a plain `taraf` casting leave it out or bring it only into the hottest round. *Source:* [R: band-and-patterns.md].
- **groove.joc_tiganesc.R8** [guide] Subtraction inside the climb: hold the percussion back for one pass of a strain so that its return lifts. *Source:* "it read best when the band was held back for the first fused pass" [R: LESSONS.md, 010].

## Rule room

**Fixed 50% / free 50%**, as shared (inferred). Fixed: a complete duple pulse across the groove and parts layers, the cap on the low drum's strokes, percussion that grows with the rounds. Free: every pattern, every fill, the velocities, which percussion plays. The step runs merged with Parts; each layer keeps its own value (hand-tuned for the merge). First value; derivation of the shared values: [control-run1-analysis.md](../../v2/control-run1-analysis.md).

## Checks needed

| Check id | What it measures | Default here | Threshold source | Rules |
|---|---|---|---|---|
| `groove.afterbeat` (new) | per bar of 2/4 in dance sections: a low onset on each beat and a mid or high onset on each afterbeat, over the `groove` and `parts` layers | at least 90% of bars; error | reference; share hand-tuned | R1 |
| `groove.low_drum_density` (new) | tobă `boom` strokes per bar of 2/4 outside fills | at most 2; warn | hand-tuned | R2 |
| `groove.feel_declared` | straight; placement 0 | error | this config | groove.general.R1 |
| `groove.microtiming_range` | SD and maximum per voice | 10 ms; 30 ms; error | hand-tuned | groove.general.R2 |
| `loops.run_bars` | near-identical bars | over 8 pattern bars | reference; hand-tuned | groove.general.R10 |
| `clarity.masked_share`, `bass.follows_chart` | not run in Groove (run in Parts) | off here | this config | groove.general.R8, R9 |
| `groove.humanize_structure`, `groove.velocity_levels`, `groove.syncopation_index`, `groove.roll_rate`, `ring.tone` | as shared | shared | shared | groove.general |

## Sources

[R] reference/band-and-patterns.md, reference/mix-and-master.md, reference/tradition.md; docs/LESSONS.md (010, 019). [V] S. Rădulescu 1993 (see [workflow.md](workflow.md)).
