# Trance: Song (Harmony + Melody)

Genre config for step Song (merge: Harmony + Melody). Read the shared doc [docs/steps/song.md](../../steps/song.md) first and whole; this file holds only what trance adds or changes. Where the two disagree, this file wins.

Evidence tags as in [docs/steps/README.md](../../steps/README.md): [R] sourced, [M] measured, [S] a practitioner source, [V] verified, [B] a book, [I] inference, hand-tuned (a starting value that moves with the owner's verdicts). An id after the tag (S6) names the source group; the full citations are in this genre's README.

The first musical step: the breakdown's chords and the lead melody, written together. Read [docs/steps/song.md](../../steps/song.md), [harmony.md](../../steps/harmony.md) and [melody.md](../../steps/melody.md), then the genre configs [harmony.md](harmony.md) and [melody.md](melody.md). It locks tempo and key.

**Why song first.** Leading trance producers start with an eight-bar main theme (a piano melody or strings, with drums and a bass line going) or with a melody over a strong chord progression [V S6, S10]. The theme is the track's identity; sounds, groove and form are built to carry it.

**The theme is sketched over a pulse, not in a vacuum.** Those eight bars already have drums and a bass line going. This step may render its sketch over a stock kick and an offbeat root bass so the line is judged in the genre's motion; that scaffold is not a layer and is thrown away (Groove writes the real one).

**What the two layers hold here**
- `harmony`: the chord loop of each section form: at least the breakdown / main-drop progression, and any second progression (an intro vamp, a lift).
- `melody`: the theme (the hook), and in the `progressive` and `melodic_techno` strands the ostinato cell that is the lead.

**The hook.** Name it in the ledger with bars, notes and chords (song.general.R4). In trance the place where melody and harmony meet is the breakdown's turn into the main drop.

## Shared rules, configured

| Shared rule | Value here | Source |
|---|---|---|
| song.general.R3 `song.section_contrast` | on where the main drop has its own statement: the main-drop statement of the theme is higher than the first-drop or breakdown statement by at least 2 semitones in mean pitch, or reaches a higher top note | [S S4, S1]; value hand-tuned |

## Rules

- **song.trance.R1** [judge] The hook is one theme, and the ledger says how it will be held back: which statement is partial or filtered, and where it is first heard whole. *Source:* [R S13; docs/steps/song.md R8].
- **song.trance.R2** [guide] Write the breakdown statement first, slow and plain (a piano or the bare lead over pads): if the theme does not hold there, no drop will save it. *Source:* [S S1, S2]; hand-tuned.
- **song.trance.R3** [guide] One of the two is the simple one: a workhorse progression under a shaped melody, or a plain ostinato over harmony that moves. *Source:* [R S13, S3; docs/steps/song.md R7].

## Rule room

The merge adds no room of its own; the values of the steps it merges apply to their layers, as shared (hand-tuned for the merge): Harmony **Fixed 50% / free 50%** (hand-tuned), Melody **Fixed 25% / free 75%** (tested). Fixed: one theme, the plan to withhold it, both layers passing their own checks. Free: everything else. First value; derivation of the shared values: [control-run1-analysis.md](../../v2/control-run1-analysis.md).

## Checks needed

| Check id | What it measures here | Value, severity | Threshold source | Rules |
|---|---|---|---|---|
| `song.section_contrast` | main-drop statement against the first-drop or breakdown statement: mean pitch, top note | 2 semitones higher or a higher top note; warn | [S S4]; value hand-tuned | song.general.R3 |
| `scope.layer_ownership` | configured: `harmony`, `melody` | error | V2 2.1 | song.general.R2 |
