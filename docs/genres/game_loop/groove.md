# game_loop: Groove

Genre config for [docs/steps/groove.md](../../steps/groove.md). Source ids resolve in [README.md](README.md). **Merged into Parts** ([workflow.md](workflow.md)): the agent that orchestrates writes the `groove` layer too. The drums are a section of the ensemble and one delivery layer (`drums`). The bass is **not** in this layer (it is in Parts).

What the `groove` layer holds here: the patterns of the low drum (taiko or concert bass drum), the frame drums and the shaker, and their declared feel.

## The drum language

- **A slow frame, a faster skin.** The low drum marks a two- or four-bar cycle with few strokes (beat 1, an answer late in the bar or in the next bar); the frame drums carry a quiet pattern in eighths or sixteenths with two or three stroke colours; the shaker, if present, is the quietest voice and plays even subdivisions.
- **Soft strokes.** The reference in-play tracks sit about 2 dB under their games' battle tracks [R M3], and the drums are the first thing a fight cue adds to. This loop's drums are the quiet end of what the instruments do.
- **No backbeat, no fills that announce.** A stroke on 2 and 4 turns the ensemble into a kit. A fill into a section line marks the line; a fill into the seam marks the restart.

## Rules

- **groove.game_loop.R1** [judge] The drums carry no accent device: no stroke above the layer's own top dynamic is written as a single hit on a section line or on the seam, no roll or fill ends on the cycle's last bar line, and no pattern places its loudest strokes on beats 2 and 4. *Source:* a music transient on a boundary can be taken for a game event and marks the loop point (README "Mixing under sound effects", "Loop craft") [I]; the kit reading [I].
- **groove.game_loop.R2** [judge] The `drums` layer stands alone: the low drum's cycle and the frame-drum pattern together state the bar (a listener can find beat 1 from the drums alone), and in every section whose `layers` include `drums` at least one drum voice plays. *Source:* "each layer should still have a complete musical thought" [V S7, quoting Sweet].
- **groove.game_loop.R3** [guide] Vary the frame-drum pattern by stroke colour before you vary it by rhythm: the same rhythm with the muted and open strokes exchanged is a new bar to the ear and the same bar to the dancer. *Source:* [I]; groove.general.R10.
- **groove.game_loop.R4** [guide] Leave the low drum out of at least one section so that its return is an event. *Source:* form.general.R14; [I].
- **groove.game_loop.R5** [guide] Place the drums a little behind the pulse instruments (5-15 ms) and humanise them more than the harp: the ostinato keeps the time, the drums breathe around it. *Source:* hand-tuned; the feel is declared (groove.general.R1).

## Rule room

**Fixed 50% / free 50%.** The shared value. Fixed: no accent devices, the layer standing alone. Free: the patterns, the cycle, the stroke colours, the feel inside the shared ranges.

## Shared rules, configured

| Rule | Value here | Source |
|---|---|---|
| groove.general.R10 (`loops.run_bars`) | 8 near-identical bars; warn | hand-tuned |
| groove.general.R2 (`groove.microtiming_range`) | shared values | shared |

## Shared rules, overridden

- groove.general.R5: off. Reason: the syncopation index is defined on a kick, snare and hat pattern; there is no kit. Source: docs/steps/README.md "Metre". `groove.syncopation_index` is `"off"`.
- groove.general.R8, R9: off. Reason: the bass is in Parts (V2 2.1); parts.general.R4 covers it.
- groove.general.R12: applies with this reading: the voice that states the beat is the low drum's cycle, and the answer is the frame drums' pattern. Reason: no backbeat (R1).
- groove.general.R13: applies with this reading: a turn figure may sit in the last half-bar before a section line inside the cycle, at or under the pattern's own level; none sits before the seam. Reason: R1.

## Checks needed

| Check id | What it measures | Value here | Threshold source | Rules |
|---|---|---|---|---|
| `groove.syncopation_index` | shared | off | no kit | shared R5 |
| `loops.run_bars` | shared | 8 bars; warn | hand-tuned | shared R10 |
| `groove.feel_declared`, `groove.microtiming_range`, `groove.humanize_structure`, `groove.velocity_levels`, `ring.tone` | shared | shared values | shared | shared |
