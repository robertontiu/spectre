# game_loop: Harmony

Genre config for [docs/steps/harmony.md](../../steps/harmony.md). Runs inside the merged Song step ([song.md](song.md)). Source ids resolve in [README.md](README.md).

## What the chart is here

A modal chart on one tonic that circles: a few chords, slow changes, no dominant that demands a full close. Two section forms at most: the main one and, optionally, a contrast form that leans on other degrees of the same mode. The chart also writes the **turn**: the last bars of the loop, which end on a chord that wants the first chord.

**Modes.** Dorian and Aeolian carry most of the strand's references (66% of the measured strategy tracks are minor [R M2]). Dorian's raised sixth is what keeps a minor loop from sinking: the IV is major and the ii is minor. In Dorian keep the mode's own cadence (VII to i, IV to i) and leave out the major V, which turns the mode into a minor key (harmony.general.R18).

**The turn.** The chord of the loop's last bar is not the tonic and leads to the first bar's chord by step or by the mode's cadence: in D Dorian, C (VII) or G (IV) into Dm. A turn can also thin to an open fifth on the fourth or seventh degree. The last bar never holds the tonic: tonic into tonic is a stop followed by a start.

## Rules

- **harmony.game_loop.R1** [judge] The whole loop has one tonic: every section form states the same tonic, and a change of mode over it (if any) is declared; no section form is in another key. *Source:* other cues share the key and join on any 8-bar line (README "Adaptive music") [I, from V S7].
- **harmony.game_loop.R2** [tool] At most one chord per bar. *Check:* `harmony.rhythm`, `max_changes_per_bar` 1. *Source:* a slow harmonic rhythm keeps the music in the background and leaves the ostinato as the motion [I]; hand-tuned; warn.
- **harmony.game_loop.R3** [judge] The chart marks the turn: the last bar of the last section form is not the tonic chord, the first bar of the first is the tonic (or a tonic drone), and the ledger names the turn chord and why it leads back. *Source:* no final cadence at the seam; the last bars lead into bar 1 [B S2; V S4]; README "Loop craft".
- **harmony.game_loop.R4** [judge] The chart holds no strong dominant close onto the tonic inside the loop: no major V (or V7) to i at a section end, unless the mode is declared harmonic or melodic minor for that section. *Source:* a full close is an ending, and a loop has none [B S2]; harmony.general.R18 made a floor here.
- **harmony.game_loop.R5** [guide] Four to six chords are enough for five minutes if their order changes: let the contrast form start on a chord the main form only passes through. *Source:* [I].
- **harmony.game_loop.R6** [guide] A drone or pedal on the tonic under changing chords is idiomatic and makes the bed layer stand alone. *Source:* the folk sources of the strand [I]; harmony.general.R17.
- **harmony.game_loop.R7** [guide] Leave the mode's colour note (Dorian's sixth) for the bed and the melody to state; a chart that avoids it reads as plain minor. *Source:* [I].

## Rule room

**Fixed 50% / free 50%.** The shared value. Fixed: one tonic, the turn, no dominant close, the harmonic rhythm's cap. Free: the mode, the chords, their order, the contrast form.

## Shared rules, configured

| Rule | Value here | Source |
|---|---|---|
| harmony.general.R4 (`harmony.rhythm`) | strong positions as shared; at most one change per bar; warn | hand-tuned |
| harmony.general.R5 (`harmony.phrase_grid`) | phrase unit 4 bars, as shared | shared |

## Shared rules, overridden

- harmony.general.R10: applies with this reading: a section's end arrives on a half close or the mode's own cadence; the loop's last phrase arrives on the turn chord, not on the tonic. Reason: the shared rule lets a phrase end "somewhere"; here the last one must not close (R3).

## Checks needed

| Check id | What it measures | Value here | Threshold source | Rules |
|---|---|---|---|---|
| `harmony.rhythm` | shared | at most 1 change per bar; warn | hand-tuned | R2 |
| `harmony.chart_complete`, `harmony.symbols_valid`, `harmony.no_voicings`, `harmony.phrase_grid` | shared | shared values | shared | shared R1-R5 |
