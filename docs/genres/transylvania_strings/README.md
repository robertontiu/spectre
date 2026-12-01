# Transylvanian string band (`transylvania_strings`): the v2 genre

Village dance music of Transylvania for a string band: a lead violin (prímás, primaş), a three-string **kontra** (contră, braci) that bows chords, and a bowed bass, playing the dance cycles of Romanian and Hungarian villages (de-a lungul, purtata, învârtita, hațegana, ponturi; akasztós, csárdás, szökős, legényes). Researched 2026-12-01 as a flat genre ([V2.md](../../V2.md) 2.3): it inherits from no other. Conventions: [docs/steps/README.md](../../steps/README.md).

The owner decided on 2026-12-01 ("Split now") that this scene, until then a mastering strand of `romanian` and `joc_tiganesc` with an interim proxy target, becomes a genre of its own. The engine key is `transylvania_strings` (engine/genres.json, engine/genres/transylvania_strings/).

## Index

| Step | Knowledge | Reviewer | Notes |
|---|---|---|---|
| Workflow | [workflow.md](workflow.md) | | the order, what it rests on, loop-backs, priority, lead modes |
| 1 Brief | [brief.md](brief.md) | [review/brief.md](review/brief.md) | the cycle, the dances and their kontra rhythm and tempo |
| 2 Palette (light) | [palette.md](palette.md) | [review/palette.md](review/palette.md) | the band; the kontra and the bass are stand-ins |
| 3 Melody | [melody.md](melody.md) | [review/melody.md](review/melody.md) | first musical step; a stock of tunes per dance |
| 4 Form | [form.md](form.md) | [review/form.md](review/form.md) | the cycle, the chain of tunes, the tempo climb |
| 5 Harmony (light) | [harmony.md](harmony.md) | [review/harmony.md](review/harmony.md) | major chords on the tune's pillar notes |
| 6 Groove (merged with Parts) | [groove.md](groove.md) | [review/groove.md](review/groove.md) | the kontra rhythm: slow dűvő, fast dűvő, esztam; no drum |
| 6 Parts (merged with Groove) | [parts.md](parts.md) | [review/parts.md](review/parts.md) | the kontra's chords, the bass |
| 7 Performance | [performance.md](performance.md) | [review/performance.md](review/performance.md) | **the main step** |
| Detail | [detail.md](detail.md) (skipped) | | |
| 10 Mix | [mix.md](mix.md) | [review/mix.md](review/mix.md) | one room |
| 11 Holistic | [holistic.md](holistic.md) | [review/holistic.md](review/holistic.md) | nothing genre-specific |
| 12 Master | [master.md](master.md) | [review/master.md](review/master.md) | target `transylvania_strings`, -16.5 LUFS |
| Reference | [reference.md](reference.md) | | sources, catalogue measurements, the Romanian research carried over |

## Rules per step

| Step | [tool] | [judge] | [guide] | judge goals with the shared doc |
|---|---|---|---|---|
| brief | 0 | 2 | 4 | 8 |
| palette | 1 | 1 | 3 | 4 |
| melody | 1 | 2 | 4 | 6 |
| form | 2 | 1 | 4 | 6 |
| harmony | 2 | 1 | 3 | 5 |
| groove | 1 | 1 | 4 | 4 |
| parts | 1 | 2 | 4 | 6 |
| performance | 0 | 2 | 6 | 8 |
| mix | 2 | 0 | 4 | 4 |
| holistic | 0 | 0 | 3 | 4 |
| master | 1 | 0 | 2 | 3 |

## Granularity: why this is its own genre

Both tests of V2 2.3 hold against its two nearest neighbours.
- **Workflow.** Against `joc_tiganesc` (`B → (P) → M → H → [G+A] → F → X`): here Form comes before Harmony and before the band, because every dance of the cycle has its own accompaniment rhythm and tempo and the chords thin as the tempo rises; the accompaniment has three sourced rhythms fixed by the dance, not one țiitură for the piece; there is no drum, no plucked afterbeat. Against `romanian` (folk material in a trap beat): no beat grid, no kit, no 808, no Detail step.
- **Measured targets.** Its own curve (`transylvania_strings`, 38 tracks) at -16.5 LUFS, against `joc_taraf` at -13 and `ro_fusion` at -11: the scene's records read 2-3.5 dB lighter at 50-183 Hz and 2.5-3.5 dB brighter at 5-10 kHz than the taraf's ([reference.md](reference.md)).
- **Idiom.** The kontra's major-chord mixtures under modal tunes, the limping slow dances and the three kontra rhythms exist in no other genre of the repo.

## Strands

There are no strands of workflow. Two axes are declared in the brief instead:
- **the harmonisation**: `mixture` (default) or `functional` ([harmony.md](harmony.md));
- **the cycle**: Romanian, Hungarian or a mixed village cycle, with the village style where the brief knows it ([brief.md](brief.md)).

For the master only: `village` (default) and `revival`, which share one set of settings ([master.md](master.md)).

## What does not belong here

| Scene | Why not | Where it is |
|---|---|---|
| the fiddle and gardon duo of Csík, Gyergyó and Gyimes | another ensemble: a struck gardon in place of kontra and bass | no genre yet |
| Maramureș and Oaș (violin, zongoră, dobă) | a strummed guitar and a drum, no bass | no genre yet (`romanian` reference) |
| Bihor and Crișana (horn violin, a second violin accompanying) | another lead instrument and accompaniment | no genre yet |
| southern Transylvania and Banat (saxophone, taragot, accordion) | wind leads | no genre yet |
| the Muntenian taraf, the lăutar wedding dance | cobza, guitar or cimbalom afterbeat, percussion, the augmented-second modes | `joc_tiganesc` |
| the brass band | | `fanfare` |
| folk material over a trap beat | | `romanian` |
| the restaurant "Gypsy orchestra", magyar nóta, the concert folk orchestra | an urban manner: cimbalom and clarinet, a chord to every beat, arranged | no genre |
| a revival band's arranged suite with koboz, bagpipe, flute or a studio rhythm section | more than the string band | the brief may ask; it is a deviation here |

## Lead mode (V2 section 9)

Default: the violin. Wordless whoops and calls are instruments in every mode. `vocal_ready`: the band without the violin and a guide melody. `voice` (opt-in): **the fiddle keeps the lead beside the voice** (`voice_keeps_lead` in workflow.json): dancers sing over the playing band, and the fiddle must go on. Details and sources: [workflow.md](workflow.md) "Lead modes".

## Instrument roles and the pool

`engine/genres/transylvania_strings/pool.json`. The librarian's ranking is in [docs/v2/instrument-research.md](../../v2/instrument-research.md) (section 3, the rows "violin primas lead", "viola contra", "double bass").

| Role | In the pool | Ranked candidates (librarian) | State |
|---|---|---|---|
| `lead`, `second_violin` | own `violin` | `own_synth` > `vsco2ce` > `iowa_mis` | a real model; never compared with a village fiddle; the VSCO solo violin was rated negative (2026-12-01) |
| `comp` (kontra) | own `strings`, a stand-in | "viola contra": `own_synth` > `iowa_mis` (single notes only) | **missing**: nothing plays three bowed strings as a chord with a stroke |
| `bass` | `contrabass.vsco` (VSCO 2 CE bowed solo contrabass, rated positive; fallback own `cello`); `bass_plucked`: own `upright` | `meatbass` > `vsco2ce` > `iowa_mis` | an orchestral bass on steel strings, not a village bass (pool `wanted`); Meatbass bowed rated weak (its bow speaks in 0.58 s) |
| `cimbalom` | own `cimbalom` | `own_synth` > `musescore_general` | only where the brief's village has one |
| `calls` | the wordless voice of engine/singer.py | none | **missing**: a sung voice, not a shout |

## Open issues

1. **The kontra and the bowed village bass do not exist as instruments.** The kontra is a declared stand-in; the bass plays an orchestral contrabass (sampled, rated positive as a bass, not as a village bass). This is the largest gap: the kontra is the genre's signature sound. A track made before a kontra model exists is a test of the workflow more than of the sound.
2. **The target is a proxy in kind.** No village-band recording has open data; the curve stands on four albums of two revival bands (38 tracks, 1986-1997, no lossless file). Four village tracks point darker and fuller in the low mids. A real target needs bought village records measured locally (`tools/refcurve.py measure`), for example the Fonó "Új Pátria" series or the Ethnophonie records.
3. **Loudness: decided.** -16.5 LUFS, the revival albums' median (owner, 2026-12-01; it was -15 from v1). The four village tracks measure -13.3. True peak, loudness range, PLR and width are unmeasured for this music; their thresholds are hand-tuned.
4. **The limping pulse** is written through a section `metre` or a ten-step chord grid; melodic notes still sit on sixteenths of an even bar (the engine's known limit for asymmetric metres). No track has tried it. Pávai's point that the limp is not a ten-eighth metre is recorded in [groove.md](groove.md).
5. **Form before Harmony is inferred** from two sourced facts ([workflow.md](workflow.md)); no source describes a "workflow" for an oral dance band.
6. **No Groove + Parts merge doc** in the shared library (as `joc_tiganesc` reports).
7. **The fiddle's idiom is thinly sourced.** Figuration, the drone string, the plainer playing under song and the lead at seams are sourced; ornament types, vibrato, intonation and bowing patterns of the prímás are not (the book that holds them, Pávai 2020, was read only through a review). The performance guides marked [I] are the weakest part of these docs.
8. **Sources read in part.** Pávai 1993 and Árendás 2018 were read as extracted text of selected chapters, in Hungarian, translated here; the music examples were not read. Martin, Avasi, Halmos and Bartók enter only through them. eliznik.org.uk refused access on the day, so the Romanian research's Transylvanian lines are carried unchecked.
9. **The Romanian side is thinner than the Hungarian.** The rhythm and tempo data come from Hungarian dance-music research (which covers the Romanian dances of the same villages and bands); no Romanian-language source was opened. The 10/16 învârtita of the south and the Romanian cycles' tempos rest on the carried research and on Árendás's village notes.
10. **No Hungarian singing voice** is approved; sung Hungarian words cannot be made. Shouted verses and whoops have no shout model.
11. **All new thresholds are uncalibrated**: the 80% rhythm share, the 60% pillar-root share, the ornament band, the bass's 70%, the event warnings. No session exists to run them on.
12. **The v1 strand is an alias (2026-12-01).** `joc --strand transylvania_strings` (engine/genres.json) now masters as this genre (target `transylvania_strings`, -16.5 LUFS since the owner's decision, -15 before, and `eq` 0.3; until then the interim proxy `ro_transylvania_revival`); `joc_tiganesc` and `romanian` no longer list the strand and point here. Removing the alias altogether is left to the owner; no session used it.

## Sources

[reference.md](reference.md) "Sources".
