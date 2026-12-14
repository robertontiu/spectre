# game_loop: Holistic pass

Genre config for [docs/steps/holistic.md](../../steps/holistic.md). Source ids resolve in [README.md](README.md). The method is the shared one. One thing is added to the worklist, because no step before the Master hears the loop go round.

## The wrap, on the worklist

Before any other item, the pass renders the last two bars of the cycle followed by the first two (or the whole cycle twice, where a section render cannot wrap) and reads the boundary as it reads any other seam: the layer set, the levels, any cut tail, any parameter that jumps. A fault it finds there is a worklist item like any other and is fixed inside the change budget, or passed on as an open item.

The whole-track checks the pass re-runs use this genre's values: `form.energy_curve` 2-6 LU, `events.*` and `loops.run_bars` as warnings ([form.md](form.md)), `spectrum.target_dev` with the 2-5 kHz window ([mix.md](mix.md)).

## Rules

- **holistic.game_loop.R1** [judge] The ledger block of the pass states what was found at the wrap (nothing, or each fault with its bar and track) and, for each fault, the change record that closes it or the open item that carries it. *Source:* README "Seamless-loop rendering"; no earlier step hears the cycle repeat [I].
- **holistic.game_loop.R2** [guide] After any change, check again that each layer still stands alone and that the four still sum: a fix made in the full mix is often made in one layer only. *Source:* [V S7]; [I].

## Rule room

**Fixed 100% / free 0% on scope.** The shared value ([docs/steps/README.md](../../steps/README.md) "Rule room").

## Checks needed

None beyond the shared ones.
