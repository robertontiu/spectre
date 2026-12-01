# Techno: Melody

Genre config for step 4 (Melody). Read the shared doc [docs/steps/melody.md](../../steps/melody.md) first and whole; this file holds only what techno adds or changes. Where the two disagree, this file wins.

Evidence: [reference.md](reference.md) is the v1 brief carried whole; sections are cited by title. Labels: [V] [B] [R] [I] and hand-tuned as in [docs/steps/README.md](../../steps/README.md); [M] measured, [S] a named source, [H] hand-tuned are the v1 brief's own labels, kept where a value is carried over.

Minimal, and written inside the Loop step. There is no theme. The `melody` layer holds the **hook's notes** when the hook is pitched: a riff of "one or two notes", an acid line of 8 or 16 steps in a minor mode, a stab pattern, a chopped loop's pitches [R: reference.md "Sound design", Acid, Stabs; "Configuration" Role] [S]. Accents, slides and ghost notes of an acid line are **not** written here: they are performance marks (performance.md). The `melodic` strand writes its arp or pluck figure here and keeps the shared Melody rules.

If the hook is unpitched (a noise hit, a percussion loop), the layer says so in one line and holds no notes.

## Shared rules, overridden

- melody.general.R2: off. Reason: a riff of one or two notes, or an acid line with octave jumps, is the idiom; the interval profile of song melodies does not apply.
- melody.general.R3: off. Reason: as R2.
- melody.general.R5: off. Reason: the hook is a continuous loop; its rests are inside the pattern.
- melody.general.R9: off. Reason: a loop has no climax note; the peak is made by the sound opening (performance.md).
- melody.general.R10: replaced by loop.general.R7 (the hook is named and present) and melody.techno.R2. Reason: a techno hook is a loop, so its presence is checked by the loop rules, not by a melodic hook test.
- melody.general.R11: off. Reason: no phrases with ends; the pattern loops.

## Rules

- **melody.techno.R1** [tool] The hook's pattern is a loop of 1 to 8 bars (an acid line: 8 or 16 steps), and that pattern is the one stated in the 8-bar loop render. *Check:* `melody.hook_length` (new). *Source:* [R: reference.md "The shared core" 3 (one loop of 1-8 bars); "Sound design", Acid] [S].
- **melody.techno.R2** [judge] The hook stays a loop: across the track its note pattern repeats at its loop length, and changes to it are single notes at phrase lines or a reduction to a fragment, each named in the ledger. A hook that grows into a tune with phrases and answers fails, outside the `melodic` strand. *Source:* [R: reference.md "The shared core" 4; "Layer roles", Hook sound (must not "play a song-like melody")] [S].
- **melody.techno.R3** [guide] Fewer notes, more sound: let cutoff, resonance, decay and accents carry what a melody would. *Source:* [R: reference.md "Sound design", Acid; "Strands", Acid techno ("the line evolves instead of sections changing")] [S].
- **melody.techno.R4** [guide] Keep the hook in the 200 Hz-4 kHz band and out of the kick's and the hats' regions. *Source:* [R: reference.md "Layer roles", Hook sound] [S].

## Rule room

**Fixed 25% / free 75%**, as shared (tested). Fixed: the hook is a short loop. Free: its notes, its length within 8 bars, whether it is pitched at all. First value; derivation of the shared values: [control-run1-analysis.md](../../v2/control-run1-analysis.md).

## Checks needed

| Check id | What it measures here | Value, severity | Threshold source | Rules |
|---|---|---|---|---|
| `melody.hook_length` | the hook pattern's length in bars or steps; identity with the pattern in the loop render | 1-8 bars; error | reference.md "The shared core" [S] | R1 |
| `melody.notes_only` | shared, unchanged: no accent, slide or velocity marks in this layer | error | V2 2.1 | melody.general.R8 |

## Sources

- [R] reference.md "The shared core", "Sound design", "Layer roles", "Strands of the modern era".
