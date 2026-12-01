# Joc țigănesc: workflow

The verified step order for `joc_tiganesc` ([V2.md](../../V2.md) 2.2), written 2026-11-30. Evidence labels as in [docs/steps/README.md](../../steps/README.md). The manifest (`engine/genres/joc_tiganesc/workflow.json`) is written later from this file. The v1 engine key for this genre's master settings is `joc` (engine/genres.json), unchanged.

**Family:** oral tradition, dance band (producer-workflow.md 2.5, 7 [R]). The tune is the thing; the band's accompaniment is a formula laid under it; the life is in how the primaș plays it.

## Order

**B → (P) → M → H → [G+A] → F → X → Mix → Holistic → Master.** Detail is skipped.

| # | Step | What it does here | Weight |
|---|---|---|---|
| 1 | Brief | the dance and its function (who dances, where in the wedding), the tempo plan, the sound world (acoustic taraf or amplified band) | normal |
| 2 | Palette | casting the band | **light** |
| 3 | Melody | **the first musical step.** The strains of the dance tune, plain. Locks key and the dance's base tempo | normal |
| 4 | Harmony | the conventional accompaniment harmony under the strains | light to normal |
| 5 | Groove + Parts (one agent) | the țiitură: drum and afterbeat patterns, the bass, doublings | normal |
| 6 | Form | the chain of rounds, the slow opening if any, the tempo climb, the ending | normal |
| 7 | Performance | **the main step**: ornaments, slides, bowing, vibrato, the violin's freedom against the band, the variation of each round | heavy |
| 8-10 | Mix, Holistic, Master | as shared, with the genre's configs | |

## The V2 row, checked

V2 2.2 row: `B → M → H → [G+A] → F → X`, skipped `D, (P)`, loop-back `X ↔ M`.

| Part of the row | Verdict | Evidence |
|---|---|---|
| Melody before Harmony | **confirmed** | In Romanian village and lăutar music the accompanying harmony is "le produit d'une acculturation tardive" (the product of a late acculturation) laid on a monodic repertoire, and the accompaniment is "subordonné" to a melodic language that "n'est point tributaire de la tonalité ouest-européenne"; "tout accord doit soutenir autant de sons que possible de la mélodie accompagnée" [V: Rădulescu 1993, read 2026-11-30]. Lăutari play "by ear, without notation" [R: reference/tradition.md] |
| Harmony is conventional and light | **confirmed** | chords "ne visant que les points essentiels et stables de la mélodie"; progressions by fifth, mostly descending; the last half of the cadential phrase "obligatoirement" on the tonic chord [V: Rădulescu 1993] |
| Groove and Parts merged | **confirmed** | "Les accords sont exposés à travers une formule mélodique et rythmique d'accompagnement nommée țiitură": the chord, its voicing and its rhythm are one formula; there are about ten basic formulas, and "l'accompagnement d'une certaine pièce recourt à une seule țiitură" [V: Rădulescu 1993]. The bass on the beats and the chords on the afterbeats are one "oom-pa" [R: reference/mix-and-master.md, Configuration, "Meter and feel"]. Splitting drum patterns from the afterbeat and bass would split one craft |
| The bass belongs to Parts | **confirmed** (inside the merged step) | a played part: roots and fifths on the beats, approach notes, glides [R: reference/band-and-patterns.md] |
| Form after the band, before Performance | **confirmed, by inference** | the form is the chain of rounds, "faster each round" [R: Configuration, Form]; the primaș decides it while playing, and the band must "le suivre promptement" [V: Rădulescu 1993]. For step agents the chain must exist before the per-round variation is performed. The position is [I], as in producer-workflow.md |
| Performance is the main step | **confirmed** | "what an expert will listen for" is entirely performance: left hand, bow, ornaments, intonation [R: reference/violin-idiom.md]; lăutari add "an improvisation or a trill" to the melody [R: Configuration, "Rate of change"] |
| Loop-back X ↔ M | **confirmed** | each round is a variation; where a variation changes the pitches of a strain and not only its ornaments, the changed line is Melody's (see "Who owns the variation") |
| Detail skipped | **confirmed** | no effect transitions in the idiom; the rolls into a new round are the drummer's (Groove), the accelerando and the final stop are Form's [I]; producer-workflow.md 7, point 9 [R] |
| (P) light | **confirmed, and given a position** | see change 1 |

## Changes to the V2 row (flagged)

1. **Palette gets a fixed position: right after Brief.** The V2 row lists `(P)` as light without placing it. Casting comes first because the key is chosen for the violin's open strings (the reference tune sits on the D and A strings with a pedal-like return to the open D [R: reference/violin-idiom.md]) and because the strand (taraf, wedding band; the fanfare is now its own genre) decides which instruments hold the țiitură. [I].
2. **A second loop-back, X → [G+A], is added.** Where the primaș takes a breathing space or lingers on the dominant, the band has to hold with it: "imposent à leurs subordonnés de les suivre promptement et de synchroniser leurs changements harmoniques" [V: Rădulescu 1993]. In v2 that is a request from Performance to the merged step (a held bar, a stop), never an edit.
3. **No merge doc exists for Groove + Parts.** The shared library has merge docs only for Song and Loop. Until one exists, the merged agent reads both shared docs, both genre configs ([groove.md](groove.md), [parts.md](parts.md)) and the section below. Reported as a needed shared-doc change.

## The merged step: what the merge adds

- One agent writes the `groove` and `parts` layers together and may change either for the other; the ownership diff allows both and nothing else.
- **The țiitură is decided once**: which instrument chops, what the drum does under it, where the bass sits. It is one formula for the piece (parts.joc_tiganesc.R2), with named lifts.
- Both steps' checks run; the reviewer applies both reviewer docs.
- Tempo and key are already locked by Melody; groove.general.R11 does not apply.

## Who owns the variation

| Kind of variation between rounds | Owner |
|---|---|
| ornaments, graces, slides, trills, bowing, accents, timing, double stops added to the same notes, octave displacement of single notes | Performance |
| a strain's pitches or rhythm rewritten (a new second half, a new ending "high, on G5") | Melody, as a declared variant strain; Performance requests it (X → M) |
| an improvised prelude or interlude of the primaș between rounds | Performance, in a section Form marks `paraphrase` or `prelude` |

## Priority between steps (the tie-breaker, V2 7.3)

1. **Melody and Performance** (the violin). The accompaniment is subordinate to the tune [V: Rădulescu 1993]; "the violin leads throughout" [R].
2. **Groove and Parts.** With one exception that outranks the first line: **in the dance sections the band's time wins.** "The bass and the afterbeat never waver; the violin's freedom is heard against them" [R: reference/tradition.md "Chaos"]; the accompaniment is the metric anchor and soloists are expected to compensate their rubato [V: Rădulescu 1993]. A conflict about *time* is settled for Groove; a conflict about *notes* for the violin.
3. **Harmony.**
4. **Form.**
5. **Mix**, then **Master**.

The order of 3-5 is [I].

## Where the bass lives

**Parts** (V2 2.1), written by the merged Groove + Parts agent.

## Lead modes (V2 section 9)

| Mode | What changes |
|---|---|
| `instrument` (default) | the violin leads, as the genre has always been written |
| `vocal_ready` | the violin's tune is not played; the band plays the dance; `exports/guide_melody.mid` carries the strains. **Caveat:** the strains are violin writing (16th-note runs to B♭5) and are not singable as they stand; the Melody step writes a plainer guide line inside a voice's range and says so. A dance tune with a sung lead is a song genre of the same world, not a joc [R: reference/voice-mode.md] |
| `voice` (experimental, only when the prompt asks) | sung **words** (worded *strigături*, eight syllables a line on the dance's rhythm; a *comandă*). The research says the voice over a dance is "never the lead: the violin leads" [R: reference/voice-mode.md], so this genre sets `voice_keeps_lead` in engine/genres/joc_tiganesc/workflow.json: **the violin keeps the dance; worded calls and shouts sit in its gaps, and a voice may carry the slow opening** ("the one place a voice may carry a phrase"). Romanian words only through `hanami-ro` ([../romanian/performance.md](../romanian/performance.md) "Lead modes") |

**Wordless calls and shouts are instruments** (owner decision 2026-12-01, V2 section 9): an open-vowel shout ("ah", "hey"), a clap-along cry or a wordless slow opening line is a `singer`/`vox2` track with `vox: "instrument"`, allowed in every mode and never the lead. They belong to the dancers' layer (Groove + Parts) and follow the rules of parts.md and performance.md "Calls and shouts".

## Model notes

- Creative model: the track's default; reviewer Sonnet; resolver Opus or Fable (V2 section 10).
- Performance is where this genre is won or lost and where a weaker model will stop early (many notes, each with an articulation). If one step gets a stronger model, it is this one. [I]
- 2/4 in the engine: one pattern bar = two bars of 2/4 (16 steps). Every count in these docs says which bar it means.

## Sources

- [V] S. Rădulescu (1993), "L'accompagnement harmonique dans la musique paysanne roumaine", *Cahiers d'ethnomusicologie* 6: http://journals.openedition.org/ethnomusicologie/1388 (read through a summarising fetch with quotations, 2026-11-30; the page numbers were not captured).
- [R] docs/v2/producer-workflow.md 2.5, 7; docs/V2.md 2.1, 2.2, 9; the reference files of this folder; docs/LESSONS.md (010).
