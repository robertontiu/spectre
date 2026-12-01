# caroling_crooner: Song (Harmony + Melody)

Genre config for the merge doc [docs/steps/song.md](../../steps/song.md). One agent writes the song as a lead sheet: the tune and its changes together ([workflow.md](workflow.md)). It reads the shared song, harmony and melody docs and this genre's [harmony.md](harmony.md) and [melody.md](melody.md). This is the workflow's first musical step: it locks tempo and key.

How the merge runs in each case:
- **An original song** is written from either side, as the shared doc says. The title phrase is the hook of song.general.R4.
- **A given carol** fixes the Melody half (parsed, never retyped) and leaves the Harmony half: the carol's hymn harmony re-voiced in this idiom ([harmony.md](harmony.md) "The vocabulary").
- **The key** is chosen here from the lead's range, which Palette has already locked ([palette.md](palette.md)).

Two notes on the merge's shared rules:
- song.general.R3 (contrasting section forms differ measurably): the contrasting section is the bridge of an AABA chorus, or the B and C of an ABAC. The threshold stays the shared default. A given carol with a single strophe has no contrasting section, and the check skips.
- song.general.R4 (melody and harmony meet at the main moment): the main moment is the title phrase, or the bridge's top note.

## Rules

None of its own.

## Rule room

The values of the two steps it merges: Harmony 50 / 50 (75 / 25 for a given carol), Melody 25 / 75 (100 / 0 for a given tune).

## Checks needed

The check sets of [harmony.md](harmony.md) and [melody.md](melody.md); `scope.layer_ownership` configured with both layers; `ledger.tempo_key_lock` in this step's block; `song.section_contrast` as shared.

## Sources

- [workflow.md](workflow.md), "Evidence for each position" (the song as a lead sheet).
