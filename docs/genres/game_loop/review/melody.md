# Review: Melody (game_loop)

Derived from [../melody.md](../melody.md). Only its `[judge]` rules, as goals. Read with [docs/steps/review/melody.md](../../../steps/review/melody.md). You cannot hear; you do not judge whether the tune is good.

**You receive:** the brief, the `harmony` and `melody` layers, the ledger block, the check results, the piano-roll view.

## Goals

- `melody.game_loop.R1` **The theme is sparse.**
  - Evidence: the theme's phrases and rests in the melody layer; the length of the section form it is written over; the `melody.form_sparseness` result, which counts the three limits per form and names each miss (a warn: confirm its items in the layer, it does not replace this goal).
  - Fail when: a phrase is longer than 4 bars; or a phrase is followed by a rest shorter than half its own length (the theme's last phrase is followed by the rest up to the form's end); or the theme's sounding bars exceed half of the form's bars.
  - Also fail when (retro 032-two-hearts, P1): any section form's theme, a contrast form's included, breaks one of the three limits, each counted inside its own form (the same count as above, now stated in the rule).

- `melody.game_loop.R4` **The theme does not close.**
  - Evidence: the last note of each phrase, its length and beat; the tonic from the harmony layer.
  - Fail when: the theme's last phrase ends on the tonic; or more than one phrase ends on a tonic that is at least a half note long and starts on a strong beat.
