# Fanfare: workflow

The step order for `fanfare` ([V2.md](../../V2.md) 2.2), researched 2026-12-01. Evidence labels as in [docs/steps/README.md](../../steps/README.md); the evidence itself is in [reference.md](reference.md) section 3 (TOL = Toledo 2013, fieldwork in Zece Prăjini). The manifest is `engine/genres/fanfare/workflow.json`.

**Family:** oral tradition, dance band (producer-workflow.md 2.5, 7 [R]). The tune is a given the players all know; the band lays one accompaniment under it; the life is in how the lead horns play it.

## Order

**B → P → M → (H) → [G+A] → F → X → Mix → Holistic → Master.** Detail is skipped.

| # | Step | What it does here | Weight |
|---|---|---|---|
| 1 | Brief | the dance type and its function, the starting key, the tempo, the band's size | normal |
| 2 | Palette | builds the band: which horn leads, how each section is made from single instruments | normal |
| 3 | Melody | **the first musical step.** The strains, plain. Locks key and tempo | normal |
| 4 | Harmony | a few chords under each strain; the groove chords of the improvisation section | **light** |
| 5 | Groove + Parts (one agent) | the band's accompaniment as one formula: the big drum, the tubas on the beat, the horns' afterbeat; doublings of the tune | normal |
| 6 | Form | the chain of strains and repeats, the cue, the improvisation section, the return, the ending | normal |
| 7 | Performance | **the main step**: tonguing, graces, trills, mordents, the variation of each repeat, the improvisation | heavy |
| 8-10 | Mix, Holistic, Master | as shared, with the genre's configs | |

## The order, checked against the sources

V2 2.2 has no fanfare row: until 2026-12-01 the scene was a mastering strand of `romanian`, whose doc said its workflow was "the oral-tradition dance-band one of the joc țigănesc genre (`B → M → H → [G+A] → F → X`), **not verified here**". This file verifies it.

| Part of the order | Verdict | Evidence |
|---|---|---|
| The brief names the dance and the key | **confirmed** | "all it takes is indicating the dance style (Hora, Manea, Sirba, Batuta, etc.), and the starting tonality" [V: TOL p. 57] |
| Melody before Harmony | **confirmed** | pieces "are often made up of pre-composed melodies, which are arranged and developed to performer's taste and ability" [V: TOL p. 57]; tunes are learned by imitating the line, and sung when imitation fails [V: TOL p. 60] |
| Harmony is light | **confirmed** | "The musical complexities in these dance styles lie mostly in the melodic line, while harmonizations tend to play a less prominent role than in Western common practice" [V: TOL p. 70]; "frequently accompanied only by tonic drones" in the raised-fourth mode [V: TOL p. 85, quoting Manuel 1989] |
| Groove and Parts as one step | **confirmed for the fact, inferred for the merge** | the accompaniment is one thing to the players: "the accompanying instruments continue performing the piece's rhythmic and harmonic groove" [V: TOL p. 114]; "Tubas, trombone, and big drum provide the accompaniment" [V: EZ-brass]. In a brass band the drum, the tubas and the afterbeat horns make the beat together, so drum patterns cannot be written apart from the tuba and the afterbeat [I]. The lăutar band's accompaniment is one formula, the *țiitură* [R: docs/genres/joc_tiganesc/workflow.md, Rădulescu 1993]; no source read here says the same of a brass band in so many words |
| The bass (tuba) belongs to Parts | **confirmed by inference** | a played part inside the accompaniment [I] |
| Form after the band, before Performance | **inferred** | in life the form is made while playing: players "alternated in assembling together four-beat and eight-beat melodic phrases one after the other" [V: TOL p. 72]. For step agents the chain has to exist before each repeat is varied [I, as in producer-workflow.md] |
| Performance is the main step | **confirmed** | ornaments are "added or taken away from the melodic line"; articulation and ornamentation are what the lessons taught; a player varies "his rendition every time" [V: TOL pp. 64-67, 97] |
| Loop-back X ↔ M | **confirmed** | a repeat develops the strain "with diatonic pre-composed tropes" [V: TOL p. 97]: where that changes pitches and not only ornaments, the changed line is Melody's |
| Detail skipped | **confirmed by inference** | an acoustic band has no risers or sweeps (producer-workflow.md 7, point 9 [R]); the cue, the break and the ending are Form's and the band's |

## Changes against the joc țigănesc row (flagged)

1. **Palette is a full step, not a light one.** In the taraf the band is cast. Here it has to be built: the bank has no brass section and no tenor or baritone horn; its sampled tuba plays, and its trumpet, clarinet and alto sax were not rated for this band's lead (pool `wanted`), so every section is assembled from single-player instruments (number of players, detune, timing spread), and the lead has to be chosen among three horns with different engine limits ([palette.md](palette.md); pool `wanted`). [R: docs/v2/instrument-research.md; I]
2. **Harmony is light.** In the joc genre it is "light to normal". Here the source says outright that harmonisation plays a lesser role, and whole strains sit on one or two chords.
3. **A loop-back [G+A] → P is added**: a section that cannot play its part as written (the horn synth's 79 ms attack against an afterbeat at 180 bpm; a tuba line under D1) is recast, not forced. [I, from MANUAL.md's measured attack times]
4. **X → [G+A]** is kept from the joc row with a different reason: the improvisation section "can go on as long as the soloist wishes, and can also modulate" [V: TOL p. 114], so its length and its groove chords are a request from Performance to the accompaniment and to Form, never an edit.
5. **No shared merge doc exists for Groove + Parts** (as the joc genre reported). The merged agent reads both shared docs, [groove.md](groove.md), [parts.md](parts.md) and the section below.

## The merged step: what the merge adds

- One agent writes the `groove` and `parts` layers together and may change either for the other; the ownership diff allows both and nothing else.
- **The beat is decided once**: the big drum's boom and the tubas on the beats, the cymbal and the tenor and baritone horns on the afterbeats, as one figure per dance type (groove.fanfare.R1, parts.fanfare.R1). The check `groove.duple_pulse` reads both layers.
- Both steps' checks run; the reviewer applies both reviewer docs.
- Tempo and key are already locked by Melody; groove.general.R11 does not apply.

## Who owns the variation

| Kind of variation between repeats | Owner |
|---|---|
| graces, trills, mordents, tonguing, accents, timing, dynamics, which horn plays the strain an octave up | Performance |
| a strain's pitches or rhythm rewritten (a new consequent, a sequence into another key) | Melody, as a declared variant strain; Performance requests it (X → M) |
| a different horn or section carrying the strain | Parts (the doubling plan); Form says which repeat |
| the improvisation | Performance, in the section Form marks as the improvisation |

## Priority between steps (the tie-breaker, V2 7.3)

1. **Melody and Performance** (the lead horns): the complexity of the music is in the line [V: TOL p. 70].
2. **Groove and Parts.** With one exception that outranks the first line: **a conflict about time is settled for the band.** "The duple meter of the accompanying pulse is always clear and fixed" [V: TOL pp. 71-72]. A conflict about notes is settled for the lead.
3. **Harmony.**
4. **Form.**
5. **Mix**, then **Master**.

The order of 3-5 is [I].

## Where the bass lives

**Parts** (V2 2.1): the tubas, written by the merged Groove + Parts agent. The big drum's boom is the other low source and is Groove's.

## Lead modes (V2 section 9)

| Mode | What changes |
|---|---|
| `instrument` (default) | a horn leads: alto saxophone, clarinet or trumpet, alone or in turn. This is the genre as researched: "EMR music is primarily instrumental" [V: TOL p. 70] |
| `vocal_ready` | no lead horn plays the tune; the band plays the dance; `exports/guide_melody.mid` carries the strains. The strains are horn writing (semiquaver runs, a wide range): the Melody step writes a plainer guide line in a voice's range and says so |
| `voice` (experimental, only when the prompt asks) | the sung voice takes the verses and replaces the lead there, as V2 9 has it; the horns answer between its phrases and play the strains between the verses, without the `lead` role. **`voice_keeps_lead` is not set**: the sources read name singers (the trumpet players themselves, and guests) and lyrics "usually in either Romani or Romanian" [V: FCW; BC], and none describes a horn playing the lead under a sung verse. If a later source or the owner's ear says the horns keep the tune beside the voice, set it then (README "Open issues" 5) |

**Wordless voices are instruments** in every mode (owner, 2026-12-01): a shout or a call from the players is a `vox: "instrument"` track and never the lead. The engine has no shouted voice yet (pool `wanted`).

## Model notes

- Performance is where this genre is won or lost, and where a weaker model stops early: many fast notes, each with an articulation. If one step gets a stronger model, it is this one. [I]
- 2/4 in the engine: one pattern bar = two bars of 2/4 (16 steps, a beat = 4 steps). Every count in these docs says which bar it means.

## Sources

[V] TOL, EZ-brass, FCW, BC ([reference.md](reference.md) "Sources"). [R] docs/v2/producer-workflow.md 2.5, 7; docs/V2.md 2.1, 2.2, 9; docs/genres/joc_tiganesc/workflow.md; docs/v2/instrument-research.md; docs/MANUAL.md.
