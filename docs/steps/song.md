# Merge: Song (Harmony + Melody)

One agent writes the chords and the melody together. Switched on per genre, for song-first and score genres (V2 2.1). Songwriters write the two as one act: the "song" is one of the three stable layers of a record (song, arrangement, track), and writing harmony and melody in separate hands contradicts how songs are made [R S2].

Conventions: [README.md](README.md). **Read first:** [merge.md](merge.md) (how any merged step works), then [harmony.md](harmony.md) and [melody.md](melody.md) in full. Every rule of both applies. This doc holds only what the merge adds.

## What the merged step owns

- **Writes:** the `harmony` and `melody` layers, and no other. The ownership diff rejects a change to any other layer (V2 2.1, "Merged steps").
- **Locks** tempo and key if it is the workflow's first musical step.
- It still produces **two layers with two shapes**: a chord chart with no voicings, and a line with no performance data. The merge is in the thinking, not in the files.

## How to work

1. **Start from either side, and go back and forth.** A chord loop that suggests a line, or a sung phrase that asks for chords: both are normal, and the loop-back between melody and harmony is the commonest in song writing [R S2]. The merge exists so that this loop-back costs nothing.
2. **Write the hook first**, the phrase the track is known by, with its chords. Then write what leads to it.
3. **Make the sections differ where a listener can hear it.** Verse and chorus (or theme A and theme B) are told apart by several things at once: register (the chorus usually sits higher), rhythm of the melody (longer notes on the hook, busier verses or the reverse), harmonic rhythm, and where the phrase starts against the bar [B S69]. A boundary is felt when several features change together [R S22].
4. **Let the two peak together.** The line's high point lands on a harmonic event: the arrival of the chorus's first chord, the borrowed chord, the cadence. A melodic peak over nothing, or a harmonic surprise under a resting melody, each spends its effect alone.
5. **Test each alone.** Sing or render the melody with no chords: does it still say where home is? Render the chords with no melody: do they move? If either is dead alone, the other is carrying it.
6. **Keep one thing simple.** A rich progression wants a plain line; an angular line wants plain chords. Enjoyment falls when complexity passes a point [R S17].
7. **Write the chord form of each section and the theme of each section, not the track.** How many times each returns, and in what order, is Form's.

**Hearing it before Form.** Write the order of sections as `harmony.marks.form_sketch` [{form, bars}] and map the melody's patterns onto it in `melody.marks.sketch_play` {section: [patterns]} (a repeated form is numbered from its second time: `verse`, `verse2`); `try` renders and checks that provisional arrangement, the chords coming from the charts the sketch names. It is never written to the form layer ([MANUAL.md](../MANUAL.md), "Layered projects").

## Rules

- **song.general.R1** [tool] Both layers exist and each passes its own step's checks: every `harmony.*` and `melody.*` check enabled for the genre runs on the merged step's output. *Check:* the check sets of Harmony and Melody (no new check). *Source:* [R S1].
- **song.general.R2** [tool] The merged step changes only the `harmony` and `melody` layers. *Check:* `scope.layer_ownership`, configured with both layers. *Source:* [R S1].
- **song.general.R3** [tool] Where the genre has contrasting section forms (verse and chorus, A and B), their themes differ measurably: the mean pitch of the section the genre marks as the peak section is higher than the other's by at least the threshold, or their note-length distributions differ by at least the threshold. *Check:* `song.section_contrast`. *Source:* [B S69]; defaults (2 semitones, or a 25% difference in median note length) are hand-tuned; warn; genres with one section form switch it off.
- **song.general.R4** [judge] Melody and harmony meet at the track's main moment: the ledger names the hook (bars, notes, chords), and at the hook the melody's high point or longest note coincides with a harmonic arrival the chart marks (the section's first chord, a cadence, the named surprise). *Source:* [B S69]; [R S17].
- **song.general.R5** [judge] Each layer stands alone as its step doc requires: the chart reads as a complete chart without reference to the melody, and the melody layer names its motif and phrases without relying on chord symbols written into it. The reviewer applies the Harmony and Melody reviewer docs in full. *Source:* [R S1].
  *Retro (033-snow-globe, P1):* No chord name or chord function stands anywhere in the melody layer: not in its marks (a hook's chords, colour notes), not in a phrase role, not in its `_` text. Say what the melody needs in the melody's own terms (note names, scale degrees, 'the peak', 'the one chromatic note'); the hook's chords go in the ledger (R4) and stay in the harmony layer.
- **song.general.R6** [guide] Go back and forth freely; change a chord for the line or a note for the chord. That freedom is the reason for the merge. *Source:* [R S2].
- **song.general.R7** [guide] One of the two is the simple one. *Source:* [R S17]; [I].
- **song.general.R8** [guide] Write the hook first and make everything else lead to it; withhold it where the form will want to. *Source:* [R S3].
- **song.general.R9** [judge] In an essence port the hook refers to the elements `brief.port.keeps` names (its contour, rhythm or chord loop, recognisable against `port/essence.md`) and is written for the new genre, not copied note for note from the v1 hook; nothing else of the v1 song is taken over unless `port.keeps` names it. *Source:* [R S84].

## Rule room

The merge adds no room of its own: the harmony layer is written under Harmony's value (fixed 50% / free 50%, hand-tuned) and the melody layer under Melody's (fixed 25% / free 75%, tested). Evidence for the merge itself: hand-tuned.

One indirect point from the control, where the chart was given and the tune was free: three of four runs found the tune's idea (a common tone) in the chart, which supports writing the two together. Derivation and limits: [control-run1-analysis.md](../v2/control-run1-analysis.md), section 7.

## Ledger block

One block, with the contents of both steps' blocks ([harmony.md](harmony.md), [melody.md](melody.md)), plus: the hook (bars, notes, chords) and how the section forms contrast. The size cap is one block's (about 300 tokens), so keep each line to what a later step needs.

## Views

The Harmony and Melody view sets together (V2 6.1): chord chart, chroma over time, piano roll over the chords, contour, range.

## Checks needed

| Check id | What it measures | Default | Threshold source | Rules |
|---|---|---|---|---|
| (all `harmony.*` and `melody.*` checks) | as in the two step docs | as there | as there | R1 |
| `scope.layer_ownership` | configured: `harmony` and `melody` | error | [R S1] | R2 |
| `song.section_contrast` | mean pitch and median note length of each section form's theme, compared | peak section at least 2 semitones higher, or note lengths differ by 25%; warn | [R S69]; values hand-tuned | R3 |
