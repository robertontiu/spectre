# Transylvanian string band: workflow

The step order for `transylvania_strings` ([V2.md](../../V2.md) 2.2), researched 2026-12-01. Evidence labels as in [docs/steps/README.md](../../steps/README.md); the short source names ([Szalay 2021], [Pávai 1993], [Árendás 2018], [Kotansky]) are spelled out in [reference.md](reference.md). The manifest is `engine/genres/transylvania_strings/workflow.json`.

**Family:** oral tradition, dance band (producer-workflow.md 2.5, 7 [R]). The tunes are a stock attached to each dance; the dance fixes the accompaniment's rhythm; the prímás (primaş, the lead fiddler) chains the tunes and the band follows.

## Order

**B → (P) → M → F → (H) → [G+A] → X → Mix → Holistic → Master.** Detail is skipped.

| # | Step | What it does here | Weight |
|---|---|---|---|
| 1 | Brief | the dance cycle (which dances, in which order, whose: a Romanian, a Hungarian or a mixed village cycle), the function (dance or listening), the harmonisation, the tempo plan | normal |
| 2 | Palette | casting the band: 1-2 violins, 1-2 kontras, one bass, no drum | **light** |
| 3 | Melody | **the first musical step.** The tunes of each dance, plain. Locks the key and each dance's starting tempo | normal |
| 4 | Form | the cycle and the chain: which tune how often, the interludes, the tempo climb inside each dance, the seams between dances, the ending | normal |
| 5 | Harmony | the chords under the tunes as laid out: major triads on the tune's pillar notes (or the functional manner where the brief says so) | **light** |
| 6 | Groove + Parts (one agent) | the kontra rhythm of each dance, the kontra's chords on its three strings, the bass | normal |
| 7 | Performance | **the main step**: figuration, ornaments, bowing, the fiddle's drawn-out notes, how each repeat differs, how each new tune is begun | heavy |
| 8-10 | Mix, Holistic, Master | as shared, with the genre's configs | |

## What the order rests on

| Decision | Verdict | Evidence |
|---|---|---|
| Tunes before everything else | **confirmed** | each dance has its stock: couple dances "are danced to many tunes", men's dances "to several"; "some tunes are suitable to start a dance, while others always come later" [V: Szalay 2021, on Pávai ch. 8]. The repertoire is oral; the prímás "is responsible for the repertoire" [V: Szalay 2021] |
| The dance fixes the accompaniment's rhythm, not the tune | **confirmed** | "the rhythm provided by the accompanying instruments" plays "an important role in defining the dance types"; dancers "can dance to kontra accompaniment even if the melody-playing instrument is missing, but are reluctant to dance to merely melodic accompaniment" [V: Szalay 2021]. So the dance (and with it the kontra rhythm) is a Brief decision, written out in step 6 |
| Form after Melody | **confirmed** | "it is always him [the prímás] who determines the actual sequence of tunes from the stock of a dance"; the accompanists "do not know or care how many times a tune is repeated, or when they will switch to the next one" [V: Szalay 2021]. The chain is made from tunes that already exist |
| Form before Harmony and before the accompaniment | **inferred from two sourced facts** | the chords depend on the dance's tempo and bowing: "the slower the tempo of the dance tune, the larger the share of melody notes that get their own major triad; at a faster tempo ... a harmonic simplification" [V: Árendás 2018 ch. 4, my translation]; "for dances accompanied with two beats bowed at one stroke (dűvő), the possibilities of chord change are restricted. And the same applies to the estam-accompaniment of faster dances" [V: Szalay 2021]. And the accompaniment's entries depend on the chain: the prímás "always begins a tune alone, whereupon the others join in after a few beats or bars" [V: Szalay 2021]. The position itself is [I]: real players do all of it at once |
| Harmony is a light step | **confirmed** | in the old style the chords follow the tune: the bass "attempts to follow the skeletal notes of the tune, while the kontra plays a series of major chords whose roots correspond to the same skeletal notes" [V: Szalay 2021]; kontra and bass players whose ear was "insufficient to perform the harmonization deemed right" still played for dances, "as they could still perform their primary task, to provide rhythmic accompaniment" [V: Szalay 2021] |
| Groove and Parts merged | **confirmed** | the "kontra rhythm" is "the joint rhythm of the kontra's and the bass's playing" (Martin 1965, as given in [V: Árendás 2018 ch. 3.1], my translation); the same bow stroke carries the rhythm and the chord. There is no drum, so the Groove layer alone would be nearly empty |
| The bass belongs to Parts | **confirmed** (inside the merged step) | a played part of single notes on the dance's pulse scheme [V: Pávai 1993 pp. 87-95] |
| Performance is the main step | **confirmed** | "an instrumental performance usually wraps the tune in rich figurations" [V: Szalay 2021]; the dance-house revival set out to learn "the village playing technique", studied in "the bowing or the manner of ornamentation" [V: Árendás 2018 ch. 9, my translation] |
| Detail skipped | **confirmed** | no effect transitions in an acoustic dance band (producer-workflow.md 7, point 9 [R, an inference there]); the seams are the prímás's (Form names them, Performance plays them) |
| (P) light, right after Brief | **inferred** | the cast is nearly fixed; it comes first because the key is chosen for the kontra's compass and the violin's strings ([palette.md](palette.md)) [I] |

**Against the nearest genre.** `joc_tiganesc` runs `B → (P) → M → H → [G+A] → F → X`: one țiitură for the whole piece, so the band is written before the form. Here every dance of the cycle has its own kontra rhythm and tempo, and the chords thin out as the tempo rises, so Form comes before Harmony and before the band. That, the ensemble and the measured target ([master.md](master.md)) are the basis of the split ([README.md](README.md) "Granularity").

## Loop-backs

| From → to | Why |
|---|---|
| X ↔ M | figuration reshapes the line. Ornaments, passing notes and octave changes are Performance's; a repeat that changes the tune's pitches or rhythm is a variant tune and is Melody's |
| X → [G+A] | the accompaniment waits: "the fiddle's drawing-out of a note with a more complicated ornamental formula, which the accompaniment waits for" [V: Pávai 1993 pp. 87-88, my translation]; and it joins a new tune after the fiddle has begun it |
| F → M | the chain needs another tune of the dance's stock, or an interlude |
| H → F | a tempo at which the chords cannot follow the pillar notes |

## Priority between steps (the tie-breaker, V2 7.3)

1. **Groove and Parts, for time.** The dance's pulse wins every conflict about time: the dance is danced to the kontra rhythm [V: Szalay 2021]; "the rhythm was often more important than the stopped notes" [V: Árendás 2018 ch. 8, my translation]. One exception is sanctioned and belongs to the fiddle: in the slowest dances the band waits for a drawn-out note (the X → [G+A] loop-back).
2. **Melody and Performance, for notes.** The chords follow the tune, never the reverse.
3. **Mix.**

Harmony and Form are unranked: their conflicts go to the resolver. The order of 2 and 3 is as in the other acoustic genres [I].

## Where the bass lives

**Parts**, written by the merged Groove + Parts agent.

## The merged step: what the merge adds

No merge doc exists for Groove + Parts in the shared library (the same gap `joc_tiganesc` reports). The merged agent reads both shared docs and both genre configs ([groove.md](groove.md), [parts.md](parts.md)). One agent writes the `groove` and `parts` layers together; both steps' checks run; the reviewer applies both reviewer docs. Tempo and key are already locked by Melody, so groove.general.R11 does not apply.

## Lead modes (V2 section 9)

| Mode | What changes |
|---|---|
| `instrument` (default) | the violin leads, as the genre has always been played |
| wordless voices (any mode) | dancers' whoops, whistles and calls without words are instruments (`vox: "instrument"`): short, on the dance's pulse, never the lead, not counted as players ([palette.md](palette.md)) |
| `vocal_ready` | the violin is absent; the band plays the dances; `exports/guide_melody.mid` carries the tunes. The tunes of the sung dances (the slow couple dances, the slow csárdás) are vocal tunes and are singable as written; the men's dance tunes are instrumental and get a plainer guide line, said in the brief |
| `voice` (experimental, only when the prompt asks) | **the fiddle keeps the lead beside the voice** (`voice_keeps_lead` in the manifest). The research: dancers sing during the slow dances while the band plays on; "when the dancers sing, the musician will, in turn, play in a more cantabile manner, with smooth ornamentation, and mostly omitting figurations. However, it is mandatory to go on with the melody as long as the dancers still sing it" [V: Szalay 2021]; a dancer "often sings only to one or the other half of the tune" [V: Pávai 1993 pp. 177-178, my translation]; in the akasztós "couples singing opposite the band" begin the dance [V: Kotansky]. So the voice sings the tune with the fiddle (heterophony), in the dances that are sung; it does not replace it. Shouted dance verses with words (csujogatás, strigături) are voice mode as well, since they are words; they shape "the tempo and possibly the rhythm" [V: Szalay 2021], not the tune |

Languages: Romanian words only through the voice the owner approved for Romanian (docs/voice/languages/ro.md); no Hungarian voice is approved, so Hungarian words are not sung ([README.md](README.md) "Open issues").

## Model notes

- Creative model: the track's default; reviewer Sonnet; resolver Opus or Fable (V2 section 10).
- Performance carries the genre; if one step gets a stronger model, it is that one [I].
- **Bars.** One pattern bar is four quarter pulses (16 steps); the engine's `bpm` is the quarter the sources give. In the dances counted in 2/4 (fast dűvő and esztam dances) one pattern bar holds two bars of 2/4. Every count in these docs says which bar it means.

## Sources

[reference.md](reference.md) "Sources" (all read 2026-12-01 unless marked [R]); docs/v2/producer-workflow.md 2.5, 7; docs/V2.md 2.1, 2.2, 9; docs/genres/joc_tiganesc/workflow.md.
