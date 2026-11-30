# jazz_bigband: Song (Harmony + Melody)

Genre config for the merge doc [docs/steps/song.md](../../steps/song.md). In this genre one agent writes the tune as a lead sheet: the changes and the head together ([workflow.md](workflow.md)). It reads the shared song, harmony and melody docs and this genre's [harmony.md](harmony.md) and [melody.md](melody.md). This is the workflow's first musical step: it locks tempo and key.

Nothing is added to the merge itself. The genre's rules for the two layers are in the two step files; the big-band craft starts in Form and Parts.

One note on the merge's shared rules:
- song.general.R3 (contrasting section forms differ measurably): the contrasting section is the bridge of an AABA chorus. The threshold stays the shared default.
- song.general.R4 (melody and harmony meet at the main moment): the "hook" is the tune's title phrase or its bridge peak; the chart's high point (the shout) is Form's and Parts', not this step's.

## Rules

None of its own.

## Rule room

The values of the two steps it merges: Harmony 50 / 50 (75 / 25 for a given tune), Melody 25 / 75 (100 / 0 for a given tune).

## Checks needed

The check sets of [harmony.md](harmony.md) and [melody.md](melody.md); `scope.layer_ownership` configured with both layers; `ledger.tempo_key_lock` in this step's block.

## Sources

- [V] Mossman, step 1 (the arranger starts from a song and its lead sheet): [workflow.md](workflow.md).
