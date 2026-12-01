# Merged steps

One agent may run two or three steps of the library as one unit, switched on in a genre's workflow file (V2 2.1). Two merges have names and docs of their own: [Song](song.md) (Harmony + Melody) and [Loop](loop.md) (Palette + Groove + the hook). **Every other merge** in a genre's row (`[D+X]`, `[G+H]`, `[P+A]`, `[A+G]`, `[P+M]`, ...) has only this doc and the docs of the steps it merges.

Conventions: [README.md](README.md). This doc holds no rule IDs: a merged step is bound by the rules of the steps it merges, with their own IDs. It says how those rules, their checks, the ledger block and the review work when one agent holds several layers.

## What a merge is

- **Declared** in `engine/genres/<genre>/workflow.json` under `merge`: a unit id and its member steps (`{"id": "cycle", "steps": ["groove", "harmony"]}`). Two or three library steps. Brief, Mix, the Holistic pass and Master always run alone. `song` and `loop` are reserved for the named presets; any other id is a custom merge [R: engine/v2/workflow.py; engine/v2/steps.json `custom_merge`].
- **Why merge.** Some crafts are one act in practice: sound, groove and hook at the start of an electronic track; chords and tune in a song; the movement of a filter as both the "performance" and the detail of a techno line [R: [producer-workflow.md](../v2/producer-workflow.md) 2.2, 3, 7]. Merging makes the loop-back between them free. A merge is a statement about the genre's practice, made by its research, not a way to save steps.
- **What it costs.** The agent reads every member's docs whole (V2 7.3), so the context grows; one review covers more goals; a fault in one member's layer keeps the whole unit open.

## What the merged step owns

- **Writes:** the layers of every member step, and no other. The ownership diff rejects a change to any other layer, as for a single step (V2 2.1, "Merged steps").
- **It still produces one layer per member, each with its own shape.** A `[G+H]` unit writes a groove layer and a chord chart, not one mixed file. The merge is in the thinking, not in the files.
- **Locks** tempo and key, and the metre where it is not 4/4, if the unit is the workflow's first musical unit. The values go in the first musical layer among its members, in library order (harmony, melody, groove, form, parts) [R: engine/v2/workflow.py `tempo_layer`].
- **A light member** (`( )` in the V2 table, `light` in the workflow) keeps its ownership and runs as a short pass inside the unit.
- **A step in two units** (psytrance: Palette in `Loop[P+G]` and in `[P+M]`) has its layer owned by each unit in turn. The second unit works under the locks the first one wrote.

## How to work

1. **Read** this doc, then the shared doc and the genre config of every member, whole. Where the genre says what its merge adds (a section of one member's config, or a file named for the unit), read that last.
2. **Order inside the unit is free.** Start from whichever member the material suggests and go back and forth: that is what the merge is for. Nothing a member writes is locked until the unit's ledger block is written.
3. **Keep each member's craft whole.** The usual failure of a merge is that one member swallows the other: a `[G+H]` unit that writes a groove and a one-line chart nobody thought about; a `[D+X]` unit whose automation is detailed and whose line is never phrased. Before closing, go through each member's "Common failures" list on its own.
4. **One render for the unit**, of what its layers add together, and the views of every member that apply.

## Rules, checks and review

- **Rules.** Every `[tool]`, `[judge]` and `[guide]` rule of every member applies, shared and genre, unless the genre config overrides it in the usual way ([README.md](README.md), "How a genre config overrides"). A rule that speaks of a later or earlier step ("Parts must turn on this chord") is settled inside the unit when both steps are members, and is not an open item.
- **Checks.** The unit runs the checks of all its members, each once. A check that several members list (`melody.chord_fit` under Harmony and Melody, `clarity.masked_share` under Groove and Parts) takes the thresholds of the first member that lists it, in the order the workflow names the members; a genre that wants another member's value sets it in its `checks.json` [R: engine/checks/config.py `ids_for`, `step_of`].
- **The ledger block.** One block for the unit, under the same cap as a single step's (about 300 tokens). It carries each member's decisions and locks in the member's own terms, so that a later step finds the chart's locks and the groove's locks where it expects them. With two or three members under one cap, write only what a later step will use.
- **Review.** One review for the unit. The reviewer reads the reviewer docs of every member, shared and genre. The limit of 8-10 `[judge]` goals counts per member step, so a merged unit may carry more in total; a genre that merges keeps its own additions few (the Song merge already carries ten shared goals with its two members).
- **Rule room.** The values of the steps it merges, each for its own layer.

## Loop-backs and the queue

- A loop-back between two members is not a queue request: it happens inside the unit and costs nothing.
- A loop-back edge the workflow names from or to a member step is an edge of the unit (`"from": "performance"` in a `[D+X]` genre means the `dx` unit). Reopening the unit reopens all its layers, and the reopened agent changes only what the request names.
- The caps of V2 7.2 count the unit as one step.

## What changes in each step when it is merged

The member docs are written for a step running alone. Read them with these changes:

| The doc says | In a merge it means |
|---|---|
| "Reads: the X layer" (X a member) | the two are written together; neither is a given |
| "Does not: write ... (X)" (X a member) | the unit writes it, in X's layer and X's shape |
| "Open items: for X" (X a member) | settle it inside the unit |
| "Locked: ..." | locked when the unit's block is written, not before |
| "Render and readout" | one render for the unit; each member's readout numbers |

[groove.md](groove.md) "When Groove is merged" says what changes for the step that is merged most often outside the two named presets.

## Sources

- [R] docs/V2.md 2.1 ("Merged steps": any merge in a genre's row is allowed; Song and Loop are named; allowed by the owner 2026-11-30 as an exception to section 5), 2.2 (the rows), 7.2, 7.3.
- [R] docs/v2/producer-workflow.md 2.2 (sound design, composition and rough mixing as one act in electronic music), 3 (which crafts are separate and which merge), 7 (the two sanctioned merges).
- [R] engine/v2/workflow.py (the manifest: `merge`, `light`, `loops_back`, `tempo_layer`), engine/v2/library.py `check_merge`, engine/checks/config.py (`ids_for`, `step_of`), engine/v2/packs.py (what a merged unit's agent and reviewer are given).
- [R] the genre workflows that use a custom merge: jazz_contemporary (`[G+H]`), latin_pop (`[G+H]`, `[P+A]`), cinematic_hybrid (`[A+G]`), joc_tiganesc (`[G+A]`), techno (`[D+X]`), psytrance (`[P+M]`).
