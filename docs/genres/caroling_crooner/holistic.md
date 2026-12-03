# caroling_crooner: Holistic pass

Genre config for [docs/steps/holistic.md](../../steps/holistic.md). Read that doc whole. Nothing in the pass itself is specific to this genre; this file says what to look at first.

## What to look at first

In this order, because each is a place where the steps of this genre meet:
1. **Lead against orchestra.** A fill that lands on a delayed entry of the return (Performance moved the lead after Parts wrote the fill). The fix is the fill's position, not the lead's.
2. **The noise bed.** Brushes, hi-hat and sleigh bells together above 3 kHz against the lead (`clarity.noise_bed`, and the mix's top end).
3. **The handover.** Whether its carrier is as present as the lead was before it (the lead-level reading of that section).
4. **The lift.** Whether every pitched part took it (parts.general.R13) and the lead's top note is inside its range.

## Rules

None of its own. The shared rules apply unchanged.

## Rule room

**Fixed 100% / free 0% on scope.** The shared value.

## Checks needed

The shared set (`holistic.change_budget`, `holistic.change_has_cause`, `holistic.no_regression`, `holistic.locks_intact`, `holistic.contour_delta`), with the shared defaults.
