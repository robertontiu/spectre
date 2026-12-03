# jazz_bigband: workflow

The order of work for a big-band or crooner-orchestra chart. V2 2.2 has **no row** for this genre: V2 2.3 only says it is split from jazz because it is "score-first" with its own measured targets. This file proposes the row and gives its evidence. Machine form: `engine/genres/jazz_bigband/workflow.json` (written later). Evidence labels as in [docs/steps/README.md](../../steps/README.md).

## The row (new; proposed)

Codes: B Brief, P Palette, H Harmony, M Melody, F Form, A Parts, G Groove, X Performance, D Detail.

| | |
|---|---|
| **Order** | B → (P) → Song[H+M] → F → A → G → X → Mix → Holistic → Master |
| **Light** | Palette (the band's chairs are conventional) |
| **Merged** | Song = Harmony + Melody (the tune arrives, or is written, as a lead sheet) |
| **Skipped** | Detail |
| **Loop-backs** | A → H (reharmonisation for a soli or the shout); A → F (the plan changes while writing: an interlude, a send-off, a longer shout); G → A (a figure the drums cannot set up); X → A (backgrounds too busy under a solo) |
| **Bass** | Parts (a walking or two-feel line; in a real chart often chord slashes) |
| **First musical step** | Song: it locks tempo and key |
| **Family** | the score model (producer-workflow.md 2.3), on jazz material |

**How it differs from `jazz_swing_combo`:** Parts is the main craft and is fully written (section voicings, backgrounds, solis, a shout chorus); it comes **before** Groove, because the drums set up the horns' figures; solos are short and sit inside the chart, with backgrounds; Harmony and Melody are one step.

## Evidence for each position

| Position | Why it is here | Evidence |
|---|---|---|
| B first, and heavier than in a combo | the arranger first answers who plays, who listens, what the chart is for, who the soloists are | Mossman, *Arranging for Big Band 1-2-3*, "1st step: Answer the big questions" [V] |
| (P) light | "a big band usually consists of 10 or more musicians with four sections"; the chairs are given, the choices are doubles, mutes and who solos | Wikipedia "Big band" [V]; scoredchanges.com, "Planning an arrangement" (the colour list) [V] |
| Song[H+M] | the arranger starts from a song: "Do I know this song, or have access to accurate lead sheets"; "the arranger adapts the work of composers" | Mossman [V]; Wikipedia "Big band" [V] |
| F before A | "2nd step: Plan the form ... The entire roadmap, including intro, theme, interludes, solos, solis, tuttis, recap and coda. Look at the form with respect to the flow of energy"; "Where will the highpoint of the chart happen?"; "Before you start writing, spend a little time planning the shape of your arrangement" | Mossman [V]; scoredchanges.com [V] |
| A is the main step and is written | "big bands relied on written compositions and arrangements"; arrangers "notate all or most of the score"; the first chorus is written first ("I almost always write the setting of the theme first"), then backgrounds, solis, the shout | Wikipedia "Big band" [V]; Mossman, steps 5-6 [V] |
| G after A | rhythm parts "are easiest to write once the melody and harmony are sketched"; a drum chart gives style, tempo and the location of kicks, and the drummer sets the figures up | Rogers, "The Shout Chorus" [V]; Yamaha SupportED 2019 [V]; Fidyk and Hudson Music drum-chart guides [V, search summary only] |
| ... but the feel is chosen early | "Decide on a rhythm section approach that supports the overall mood of your chart" while writing the first chorus | Mossman, step 5 [V]. Here the **form** carries the feel per section as labels (swing, two-feel, brushes or sticks), and Groove writes the drums after the horns exist |
| X last | section phrasing and the solos are played over the finished chart; solos are slots the form made | Mossman, "Solos and backgrounds" [V] |
| D skipped | transitions are written interludes and drum set-ups; there are no engine devices | [I], as in the combo |

## Loop-backs

| From | To | When | Evidence |
|---|---|---|---|
| Parts | Harmony | a soli or a shout wants passing chords or a reharmonised chorus: tutti sections "traditionally involve massive reharmonization" | Mossman [V] |
| Parts | Form | "you need only plan this far in advance ... the music will take over": an interlude, a send-off scored over the first bars of the solo changes, a longer or shorter shout | scoredchanges.com [V]; Mossman, "Interludes" [V] |
| Groove | Parts | a figure cannot be set up (no room before it), or two figures collide | [I] from the set-up practice |
| Performance | Parts | "Backgrounds are often too busy anyway ... simpler is better" | Mossman [V] |
| Mix | Parts | balance by orchestration: who plays, how many, in which register | the v1 production guide 2, point 7 [R] |
| Master | Mix | one peak the limiter has to take | sessions 023, 027 (combo) [R]; untested here |

## Priority between steps (the tie-breaker, V2 7.3)

1. **Melody** (the tune and the lead line of every ensemble passage: "write the lead line first" [V: Rogers]).
2. **Form** (the architectural plan; the chart's high point).
3. **Parts** (the written score).
4. **Harmony** (reharmonisation serves the parts: A → H resolves for Parts, inside "keeping the tune's roots" where the tune is given).
5. **Performance** (section phrasing; the solos). In a solo section the soloist beats the backgrounds (X → A resolves for X).
6. **Groove.**
7. **Palette.**
8. **Mix.**
9. **Master.**

Position 1 and the last two follow V2 7.3. The rest is this file's inference from the sources above [I]: in a score-first genre the written arrangement outranks what is played over it, the reverse of the combo.

## Variants

| Variant | What changes | Where |
|---|---|---|
| jazz Christmas (v1 strand C) | repertoire and length; the master row is the same | [brief.md](brief.md), [master.md](master.md) |
| crooner orchestra with strings | a string section added as a pad and a counter-line | [palette.md](palette.md), [parts.md](parts.md) |
| lead mode | `vocal_ready` is the classic crooner chart without the singer | [README.md](README.md) |

## Model notes

- Creative steps Opus, reviewer Sonnet, resolver Opus or Fable (V2 section 10).
- **No Spectre track has been made in this genre.** v1 ruled it out: "the engine has only section brass, no sax section and no shout-chorus writing" (the v1 jazz brief "Strands") [R]. Every threshold in this genre's configs is therefore unverified against a track of ours, and the first track is a test of the configs as much as of the engine.
- Parts is by far the largest step: 13 horn lines plus rhythm, written note by note. It is the step most likely to need a strong model and more than one pass [I].

## Sources

- [V] M. P. Mossman, "Arranging for Big Band 1-2-3" (clinic handout, presented by Hal Leonard): https://wcupa.edu/music/documents/jazzMaterials/mossman/Arranging%20for%20Big%20Band%20123.pdf
- [V] "Planning an arrangement", scoredchanges.com (2018): https://www.scoredchanges.com/how-to/planninganarrangement.pdf
- [V] E. Rogers, big band arranging series: "Form & Structure" https://www.evanrogersmusic.com/blog-contents/big-band-arranging/form-and-structure ; "The Shout Chorus" https://evanrogersmusic.com/blog-contents/big-band-arranging/the-shout-chorus ; "Voicings (Part 1)" https://www.evanrogersmusic.com/blog-contents/big-band-arranging/voicings-part1
- [V] Wikipedia, "Big band": https://en.wikipedia.org/wiki/Big_band ; "Shout chorus": https://en.wikipedia.org/wiki/Shout_chorus ; "Head arrangement": https://en.wikipedia.org/wiki/Head_arrangement
- [V] Sammy K., "Setting Up Jazz Figures on the Drum Set", Yamaha SupportED 2019: https://hub.yamaha.com/music-educators/instruments/perc/jazz-figures-drum-set
- [V, search summary only: pages not opened] S. Fidyk, *Inside the Big Band Drum Chart* (Midwest Clinic handout); Hudson Music, *The Drummer's Guide to Big Band* sample (section figures against ensemble figures).
- [V] P. McGuinness, "Big Band Arranging", DownBeat Jazz School, November 2016: https://downbeat.com/jazzschool/detail/big-band-arranging (concept first, then the melody's treatment, a build to a shout at the bridge).
- [R] docs/V2.md 2.1-2.3, 7; docs/v2/producer-workflow.md 2.3, 8; the v1 jazz brief "Strands"; the v1 production guide 2.
- [B] S. Nestico, *The Complete Arranger*; R. Wright (1982), *Inside the Score*. Not re-opened. All pages above opened 2026-11-30.
