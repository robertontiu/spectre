# game_loop: Parts

Genre config for [docs/steps/parts.md](../../steps/parts.md). Runs merged with Groove ([groove.md](groove.md), [workflow.md](workflow.md)): one agent writes the `parts` and `groove` layers. Source ids resolve in [README.md](README.md). The step writes the ostinato, the bed and any answering line into the form's layer plan. Its test is unusual: **every delivery layer is heard alone by the game**, so every layer has to be music without the others.

## The parts

- **The ostinato** (`pulse`: harp and hammered dulcimer). A one- or two-bar figure built from the motif's notes or rhythm, in eighths or sixteenths, that carries the chord. The two instruments interlock or sit an octave apart; they do not double every note. One cell changes at least every 8 bars (a note, an octave, a rest, which instrument takes the top).
- **The bed** (`bed`: low strings, choir pad, a drone). Long notes: the chart's roots and fifths in the cellos and bass, the colour notes in the pad. It moves at the harmony's pace and never in the ostinato's rhythm.
- **The bass** is the bed's lowest voice (contrabass or cellos): roots on the chord onsets, sustained, no line of its own.
- **Answers** (`melody`). Where the form's layer plan has room, the harp's top voice or a choir line answers the flute in its rests. An answer belongs to the `melody` layer, so that dropping the layer removes the whole conversation.

## Rules

- **parts.game_loop.R1** [judge] Each layer stands alone. For every delivery layer the ledger states in one line what a listener hears when it plays by itself, and the written parts bear it out: `pulse` states the chord of every bar without the bed (the figure contains the root and the third or fifth); `bed` holds a complete chord without the pulse (root and one other chord tone at least); no part of one layer is only a doubling of a part in another; and in every section where the form lists a layer, at least one of its tracks plays in at least half of the bars. *Source:* "each layer should still have a complete musical thought containing dynamics and emotional levels" [V S7, quoting Sweet]; layers "stand alone and feel like a song" [V S13, excerpt]; the half is hand-tuned.
- **parts.game_loop.R2** [judge] The ostinato plays through the seam: the `pulse` figure sounds in the cycle's last bar and first bar with no rest of more than one beat across the bar line, and its last bar is not a written-out stop (no single held note, no figure that ends on beat 1 of a bar that does not exist). *Source:* the last bars lead into bar 1 [B S2; V S4]; form.game_loop.R4.
- **parts.game_loop.R3** [judge] The two pulse instruments are not one instrument: over any 8 bars the harp and the dulcimer share at most half of their note onsets at the same pitch class, or one of them rests. *Source:* README "Layer roles" (two instruments on one line is one thick instrument) [I]; the half is hand-tuned.
- **parts.game_loop.R4** [tool] At 150-400 Hz at most four sources sound within 10 dB of each other. *Check:* `clarity.lowmid_crowd`, `max_sources` 4. *Source:* shared; cellos, harp, frame drums and choir all have their body there (README "Layer roles"); hand-tuned; warn.
- **parts.game_loop.R5** [guide] Give the dulcimer the figure's upper notes at one soft dynamic and let the harp carry the dynamics: the dulcimer patch has one layer ([palette.md](palette.md) "The hammered dulcimer"). *Source:* [R M4].
- **parts.game_loop.R6** [guide] Vary the ostinato where the ear is busy elsewhere (under a flute phrase) and keep it plain where it is exposed (a `thin` section). *Source:* form.general.R17; [I].
- **parts.game_loop.R7** [guide] Keep every part's weight out of 2-5 kHz: write the dulcimer no higher than about D6 and the flute's answers in the harp, not in a piccolo register. *Source:* [mix.md](mix.md) R2 [I].
- **parts.game_loop.R8** [guide] A sustained bed that never moves is a drone; let one inner voice step once per chord, slowly. Cellos divided in two are enough. *Source:* parts.general.R7; [I].

## Rule room

**Fixed 50% / free 50%.** The shared value. Fixed: each layer alone, the ostinato through the seam, the two pulse instruments apart, the low-mid cap. Free: the figure, the voicings, the answers, where the variation falls.

## Shared rules, configured

| Rule | Value here | Source |
|---|---|---|
| parts.general.R3 (`parts.chart_fidelity`) | shared; an open fifth in the bed is allowed where the pulse supplies the third | shared; [I] |
| parts.general.R6 (`clarity.masked_share`, `clarity.role_empty`, `clarity.lowmid_crowd`) | shared values; 4 sources at 150-400 Hz | hand-tuned |
| parts.general.R12 | read against the layer plan: between adjacent sections whose `layers` differ, the parts of the entering or leaving layer start or stop at the section line | form.game_loop.R5 |

## Shared rules, overridden

- parts.general.R5: applies with this reading: the accompaniment that must clear the lead is the harp's and the choir's upper voices; the low strings are below the flute by more than an octave and are not counted. Reason: the shared check reads sustained notes near the lead in the same octave, which is the same thing here.

## Checks needed

| Check id | What it measures | Value here | Threshold source | Rules |
|---|---|---|---|---|
| `clarity.lowmid_crowd` | shared | 4 sources; warn | hand-tuned | R4 |
| `parts.range`, `parts.low_interval_limit`, `parts.chart_fidelity`, `parts.lead_clearance`, `parts.voice_motion`, `bass.follows_chart`, `clarity.masked_share`, `clarity.role_empty` | shared | shared values | shared | shared |
