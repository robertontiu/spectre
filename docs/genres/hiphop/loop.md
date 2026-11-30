# Hip hop: Loop (genre config for the merge)

Adds to [docs/steps/loop.md](../../steps/loop.md). In this genre **Loop merges Palette, Harmony and Melody**; Groove is a separate step that may run before or after ([workflow.md](workflow.md) "Either order"). Read [palette.md](palette.md), [harmony.md](harmony.md) and [melody.md](melody.md) in this folder with the shared docs.

## What the merged step makes

The **melodic loop**: what a producer would otherwise find on a record. A 1-, 2-, 4- or 8-bar chord loop that rarely resolves, a motif over it, and the sounds that make both, cast as one stack ("the main instrument plus what it lacks") [R: reference.md CRAFT 4; "Layer roles"]. The step also casts the kit and the 808, because it owns the palette.

## How to work (what the merge adds here)

1. **Find it as a sample is found**: sound, chords and motif at once. Try several loops and keep one [R: steps/loop.md 1; producer-workflow.md 6 (Schloss)].
2. **Keep it unresolved.** "The unresolved loop is the engine" [R: reference.md CRAFT 4].
3. **Leave the bottom empty**: everything in the loop sits above 100-200 Hz, so the 808 owns the low end [R: reference.md "EQ map", Keys].
4. **Drums first?** Then this step runs twice: first the kit and the 808 sound only; later the loop, cut to the pocket the drums set ([workflow.md](workflow.md)).
5. **A sampled strand:** render your own "record" (an `ep`, `piano`, `strings` phrase through `lofi`, `srr` at about 26 kHz, `bitcrush` 12, `vinyl`), then chop, pitch and flip it with `sampler` [R: reference.md G 1]. The rendered phrase is palette; the chopped line is melody.

## Rules

- **loop.hiphop.R1** [tool] The loop is 1, 2, 4 or 8 bars, and a loop render with the rough balance exists; in the drums-first school the render includes the drums of Groove's first visit. *Check:* `loop.render_and_balance`, lengths 1, 2, 4, 8. *Source:* [R: reference.md B, Loops; CRAFT 4].
- **loop.hiphop.R2** [tool] The loop leaves the low end to the 808: every loop stem is at least 12 dB down below 100 Hz. *Check:* `clarity.low_end_owner`, sub line 100 Hz. *Source:* keys and samples high-passed at 100-200 Hz, "they must leave the 808 alone" [R: reference.md "EQ map"; CRAFT 8 ("around 100-150 Hz")].
- **loop.hiphop.R3** [judge] The loop is one found thing: the ledger names the main instrument, what each added layer supplies that it lacks (an octave, a body, an attack, air), and the motif; and the hook named is in the `melody` layer at the stated bars. *Source:* [R: reference.md "Layer roles", Melody / sample]; loop.general.R7 [R].
- **loop.hiphop.R4** [judge] The loop holds something back for the hook: the ledger names what the hook will add (a layer, the octave, the full motif), or says the loop is the hook's state and the verse will be made by removal. *Source:* "Hook: the fullest version of the beat"; "Verse: a simpler beat" [R: reference.md CRAFT 6; "Configuration", Role].
- **loop.hiphop.R5** [guide] In `instrument` mode decide now whether the motif is the lead's line or a bed under a separate lead; a loop that is already the whole tune leaves the lead nothing to say. *Source:* [I].

## Rule room

The merge adds no room of its own: the values in [palette.md](palette.md), [harmony.md](harmony.md) and [melody.md](melody.md) apply to their layers (hand-tuned for the merge).

## Shared rules, configured

| Rule | Value here | Source |
|---|---|---|
| loop.general.R2 | layers `palette`, `harmony`, `melody` (not `groove`) | workflow.md |
| loop.general.R3 | 1, 2, 4 or 8 bars | CRAFT 4 |
| loop.general.R4 | applied at Groove, where kick and 808 meet ([groove.md](groove.md) R6) | workflow.md |
| loop.general.R6 | locks the key always; locks tempo when it runs first | workflow.md |

## Shared rules, overridden

- loop.general.R4: off at this step, on at Groove. Reason: the kick and the 808 line do not exist together until Groove has run. Source: workflow.md.

## Checks needed

| Check id | What it measures | Default here | Threshold source | Rules |
|---|---|---|---|---|
| `scope.layer_ownership` | configured: `palette`, `harmony`, `melody` | error | workflow.md | loop.general.R2 |
| `loop.render_and_balance` | a loop render of 1, 2, 4 or 8 bars; balance entries | error | CRAFT | R1 |
| `clarity.low_end_owner` | loop stems below 100 Hz | 12 dB down; warn | iZotope via reference.md; value hand-tuned | R2 |
| `loop.internal_motion`, `ledger.tempo_key_lock` | as shared (the key lock is required here; the tempo lock in whichever step runs first) | shared | shared | loop.general.R5, R6 |
| all `palette.*`, `harmony.*`, `melody.*` checks enabled in this folder's configs | | | | loop.general.R1 |
