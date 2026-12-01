# Fanfare (`fanfare`): the v2 genre

The Romanian village brass band: the Moldavian *fanfară* of villages such as Zece Prăjini, in the line of the bands recorded as Fanfare Ciocărlia, Fanfara din Zece Prăjini and Fanfare Savale. Trumpets, clarinet and saxophones carry dance tunes at speed over tenor and baritone horns, tubas and one big drum. Researched as a genre on 2026-12-01.

**How it became a genre.** Until that day the fanfare was a mastering strand (`fanfare`, target `ro_fanfare`) of the Romanian folk material: carried in `romanian` and in the v1 engine genre `joc`, with no workflow knowledge. The `romanian` and `joc_tiganesc` conversions both flagged it as a candidate for a genre of its own, and the owner decided to split it ("Split now", 2026-12-01) under the granularity rule of [V2.md](../../V2.md) 2.3. It is a flat genre: it inherits from no other. It was seeded from the joc țigănesc workflow (the nearest relative) and from the fanfare material of [docs/genres/romanian/reference.md](../romanian/reference.md), which is carried into [reference.md](reference.md).

Engine genre for mix and master settings: **`fanfare`** (engine/genres.json), target curve `fanfare_band`.

## Index

| Step | Knowledge | Reviewer | Notes |
|---|---|---|---|
| Workflow | [workflow.md](workflow.md) | | the order, checked against fieldwork; the merged step; priority; lead modes |
| 1 Brief | [brief.md](brief.md) | [review/brief.md](review/brief.md) | the dance and its function, tempo, length, key |
| 2 Palette | [palette.md](palette.md) | [review/palette.md](review/palette.md) | building the band from single-player instruments; a full step |
| 3 Melody | [melody.md](melody.md) | [review/melody.md](review/melody.md) | first musical step; the plain strains (periods), modes |
| 4 Harmony (light) | [harmony.md](harmony.md) | [review/harmony.md](review/harmony.md) | a few chords per strain; the groove under the improvisation |
| 5 Groove (merged with Parts) | [groove.md](groove.md) | [review/groove.md](review/groove.md) | the big drum, the fixed duple pulse |
| 5 Parts (merged with Groove) | [parts.md](parts.md) | [review/parts.md](review/parts.md) | tubas, afterbeat horns, doublings |
| 6 Form | [form.md](form.md) | [review/form.md](review/form.md) | the chain of strains, the cue, the improvisation |
| 7 Performance | [performance.md](performance.md) | [review/performance.md](review/performance.md) | **the main step**: tonguing, ornaments, variation, improvisation |
| Detail | [detail.md](detail.md) (skipped) | | |
| 10 Mix | [mix.md](mix.md) | [review/mix.md](review/mix.md) | measured balance; no mixing source yet |
| 11 Holistic | [holistic.md](holistic.md) | [review/holistic.md](review/holistic.md) | nothing genre-specific |
| 12 Master | [master.md](master.md) | [review/master.md](review/master.md) | one measured target |
| Reference | [reference.md](reference.md) | | the tradition, the workflow evidence, catalogue measurements, sources |

Machine files: `engine/genres/fanfare/workflow.json`, `checks.json`, `pool.json`; the genre's own checks in `engine/checks/genre_fanfare.py` (base entries in `engine/checks/base.d/fanfare.json`, tests in `tools/test_checks_fanfare.py`).

## Granularity: why this is its own genre

Both tests of V2 2.3 hold against its two neighbours.

| Against | Workflow | Measured targets |
|---|---|---|
| `romanian` (folk material in trap) | an acoustic dance band with no beat grid to fold into: Melody → Harmony → the band's accompaniment (Groove and Parts as one) → Form → Performance, Detail skipped. The folk-for-trap genres run Melody → Palette → Groove (trap drums and 808) → Form → Parts → Performance → Detail | its own curve: against `ro_fusion` 3.5-7 dB darker from 5 kHz up and without a low end under 63 Hz; -12 LUFS against -11 |
| `joc_tiganesc` (the string taraf dance) | the same family and nearly the same order, but Palette is a full step (the band is built, not cast), Harmony is light, and every rule about the violin (bowing, double stops, vibrato placement, the *țiitură* on guitar) has no object here: the lead is a wind instrument that tongues and breathes, and the accompaniment is three brass sections | its own curve: 3-5.5 dB brighter than `joc_taraf` from 3 kHz up; -12 LUFS against -13 |

## Strands

**None.** The genre has one measured target (the band's own albums) and one workflow. The **dance type** (hora, sârba, bătută, manea, march, a borrowed tune) is a brief field, not a strand: it changes tempo and rhythm, not the workflow or the master ([brief.md](brief.md)).

Two measured sets were looked at and **not** made strands ([reference.md](reference.md) section 4): the band's records with guests (3-3.5 dB brighter from 5 kHz up) and the amplified urban band with violins, accordion and a drum kit (3.5-8 dB brighter, 2.3 dB louder). The first is the same music with other production; the second is another genre.

## What does not belong here

- **A string taraf**, with or without a cimbalom: `joc_tiganesc`.
- **Folk material over a trap or pop production**, and the amplified wedding or "mahala" band with a kit, a bass guitar, keyboards and violins beside the brass: `romanian` (its `fusion` and `wedding_band` settings).
- **Manele** with synthesizer and drum machine: the sound that replaced these bands in the villages [V: TOL p. 8]. Not researched as a genre.
- **Serbian trubači, the čoček and "Balkan brass" in general**: a related tradition with its own rhythm and repertoire; not researched here. A brief that asks for it gets a note under brief.general.R9.
- **Brass bands of Banat and Transylvania** (with taragot and accordion since the 1980s [V: EZ-brass]): mentioned by the sources, not researched, no measurements.
- **Military, concert and marching bands, New Orleans brass, ska horns**: other idioms; a guest's march played by a village band is in, a concert march is not.

## Lead modes (V2 section 9)

- **`instrument` (default):** a horn leads (alto saxophone by default; clarinet or trumpet).
- **`vocal_ready`:** the band without a lead horn, and a guide melody in a voice's range.
- **`voice` (experimental, opt-in):** the sung voice takes the verses; horns answer and play the strains between verses without the `lead` role. `voice_keeps_lead` is **not** set ([workflow.md](workflow.md) "Lead modes"; open issue 5).
- Wordless voices (shouts, calls) are instruments in every mode.

## Instrument roles and the pool

`engine/genres/fanfare/pool.json`; ranking and gaps in [palette.md](palette.md). In short: tuba (War Tuba) and tenor horn (the VSCO French horn, a stand-in) are sampled, rated positive; every other role is an own synth (`sax`, `woodwind`, `brass`, `toba`), the baritone horn is a stand-in, the brass section is built from single players, and nine roles are recorded as `wanted` (weak or missing).

## Open issues

1. **One band stands for the genre.** The target, the loudness, the lengths and the keys are measured on Fanfare Ciocărlia's five own albums. The other village bands in the open catalogue have no AcousticBrainz data, and nothing is measured after 2016. Bought lossless records of two or three other bands, measured with `tools/refcurve.py measure`, would close this and would also give true peak, LRA, PLR and width, which are hand-tuned here.
2. **Tempo is hand-tuned.** The estimates are unreliable and no source gives a tempo per dance. The range 100-200 and the "lower half / upper half" hint per dance are starting values.
3. **The accompaniment is under-sourced.** The fixed duple pulse and the held groove under an improvisation are verified; the afterbeat figure of the tenor and baritone horns and the tuba's root-and-fifth line are carried over from the lăutar dance band by inference. The booklets of the Ethnophonie records (S. Rădulescu) are the likely source; they were not available.
4. **No mixing source; a hand-tuned EQ map.** engine/eqmaps.json `fanfare` (2026-12-01) borrows the `joc` map for the lead, the tuba and the big drum and the `caroling` brass row for the afterbeat horns, every row hand-tuned [H]: no source on mixing a village brass band was read. [mix.md](mix.md) fixes only what the measurements support.
5. **Voice mode is thinly sourced.** Singers exist in the tradition's records; whether a horn keeps the tune under a sung verse is not described in anything read. `voice_keeps_lead` is unset; the owner's ear or a source should confirm.
6. **The engine cannot mark trills and mordents on winds**, and has no grace or tonguing marks on `brass` and `woodwind`. Ornaments there are written out as notes and listed in `performance.marks.ornaments`; **no check reads that list yet**, so `performance.melody_intact` may count written-out ornaments as changes to the melody, and `performance.ornament_on_long` sees only marked ornaments. Either the wind synths get the marks, or the checks learn the list.
7. **The brass section is built from single-player synths**; tenor horn, baritone horn, euphonium, flugelhorn and a village tuba do not exist as samples or models (pool `wanted`). The measurement and blind A/B of V2 8.4 ran on 2026-12-01 (librarian): the numbers are in the pool's `wanted` and each library's `bank.ratings`.
8. **New thresholds have not been run on a track**: the 15% leap share, the 90% and 60% pulse shares, the ornament and tonguing shares, the chord counts. `melody.wide_leaps` and `performance.detached_runs` are `warn` until a track calibrates them.
9. **Asymmetric dances** of the region (the *ostropăț* in 2+2+3, the *șchioapa*) and the Banat and Transylvanian fanfares are outside what was researched.
10. **No Groove + Parts merge doc** exists in the shared library (also reported by `joc_tiganesc`); the merge is described in [workflow.md](workflow.md).
11. **Toledo's thesis is about the saxophone line** and was read from its text layer; its transcriptions (figures) are images and were not read. The scale forms in [melody.md](melody.md) are the standard forms of the modes it names.
