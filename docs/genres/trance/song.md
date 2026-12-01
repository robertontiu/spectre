# Trance: Song (Harmony + Melody)

Genre config for step Song (merge: Harmony + Melody). Read the shared doc [docs/steps/song.md](../../steps/song.md) first and whole; this file holds only what trance adds or changes. Where the two disagree, this file wins.

Evidence: [reference.md](reference.md) is the v1 brief carried whole; sections are cited by title. Labels: [V] [B] [R] [I] and hand-tuned as in [docs/steps/README.md](../../steps/README.md); [M] measured, [S] a named source, [H] hand-tuned are the v1 brief's own labels, kept where a value is carried over.

The first musical step: the breakdown's chords and the lead melody, written together. Read [docs/steps/song.md](../../steps/song.md), [harmony.md](../../steps/harmony.md) and [melody.md](../../steps/melody.md), then the genre configs [harmony.md](harmony.md) and [melody.md](melody.md). It locks tempo and key.

**Why song first.** "Usually we start with an eight-bar main theme, with maybe a piano melody or some strings, and drums and a bass line going" (Armin van Buuren) [V: Sound On Sound 2009]. Another trance producer: "I usually start ... with a melody based off a strong chord progression" [V: Magnetic 2024, Scorch Felix]. The theme is the track's identity; sounds, groove and form are built to carry it.

**The theme is sketched over a pulse, not in a vacuum.** Van Buuren's eight bars already have "drums and a bass line going". This step may render its sketch over a stock kick and an offbeat root bass so the line is judged in the genre's motion; that scaffold is not a layer and is thrown away (Groove writes the real one).

**What the two layers hold here**
- `harmony`: the chord loop of each section form: at least the breakdown / main-drop progression, and any second progression (an intro vamp, a lift).
- `melody`: the theme (the hook), and in the `progressive` and `melodic_techno` strands the ostinato cell that is the lead.

**The hook.** Name it in the ledger with bars, notes and chords (song.general.R4). In trance the place where melody and harmony meet is the breakdown's turn into the main drop.

## Shared rules, configured

| Shared rule | Value here | Source |
|---|---|---|
| song.general.R3 `song.section_contrast` | on where the main drop has its own statement: the main-drop statement of the theme is higher than the first-drop or breakdown statement by at least 2 semitones in mean pitch, or reaches a higher top note | [R: reference.md "Ecstasy and euphoria" (the lead an octave up, a new top note); "Arrangement" ("a second wave that goes further than the first")] [S, H]; value hand-tuned |

## Rules

- **song.trance.R1** [judge] The hook is one theme, and the ledger says how it will be held back: which statement is partial or filtered, and where it is first heard whole. *Source:* [R: reference.md "What session 007 learned" (hold the hook back, 80 bars in an extended mix; the release can then be one changed note); docs/steps/song.md R8].
- **song.trance.R2** [guide] Write the breakdown statement first, slow and plain (a piano or the bare lead over pads): if the theme does not hold there, no drop will save it. *Source:* [R: reference.md "Arrangement and the radio edit" (the theme stated slowly); "Leads, chords, plucks, gates, pads" (piano riffs are classic breakdown material)] [S, H].
- **song.trance.R3** [guide] One of the two is the simple one: a workhorse progression under a shaped melody, or a plain ostinato over harmony that moves. *Source:* [R: docs/steps/song.md R7; LESSONS.md session 016 (a five-note cycle over moving harmony)].

## Rule room

The merge adds no room of its own; the values of the steps it merges apply to their layers, as shared (hand-tuned for the merge): Harmony **Fixed 50% / free 50%** (hand-tuned), Melody **Fixed 25% / free 75%** (tested). Fixed: one theme, the plan to withhold it, both layers passing their own checks. Free: everything else. First value; derivation of the shared values: [control-run1-analysis.md](../../v2/control-run1-analysis.md).

## Checks needed

| Check id | What it measures here | Value, severity | Threshold source | Rules |
|---|---|---|---|---|
| `song.section_contrast` | main-drop statement against the first-drop or breakdown statement: mean pitch, top note | 2 semitones higher or a higher top note; warn | reference.md "Ecstasy and euphoria"; value hand-tuned | song.general.R3 |
| `scope.layer_ownership` | configured: `harmony`, `melody` | error | V2 2.1 | song.general.R2 |

## Sources

- [V] M. Senior, "Producing Trance" (interview with Armin van Buuren), Sound On Sound, August 2009: https://www.soundonsound.com/people/armin-van-buuren (opened 2026-11-30).
- [V] Magnetic Magazine (2024-10), Scorch Felix on his production workflow: https://magneticmag.com/2024/10/scorch-felix-shares-his-production-workflow-tips-and-insights-on-navigating-the-modern-music-scene/ (opened 2026-11-30).
- [R] reference.md "Harmony", "Leads, chords, plucks, gates, pads", "Ecstasy and euphoria", "What session 007 learned"; docs/LESSONS.md sessions 007, 013, 016.
