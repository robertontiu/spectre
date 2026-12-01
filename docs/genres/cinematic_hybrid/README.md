# Cinematic hybrid (`cinematic_hybrid`): genre index

The v2 genre configuration for cinematic hybrid / epic music (the orchestral-electronic idiom of film trailers, trailer-house albums, blockbuster and game scores, modern era). Written 2026-11-30 from the v1 genre brief (researched 2026-11-26 for the track "A Beat Early"); the v1 research was folded into the step docs and deleted 2026-12-01 ("Where the v1 research went", "Sources"). Spec: [docs/V2.md](../../V2.md). Shared craft: [docs/steps/](../../steps/README.md).

Names: the v2 genre id is `cinematic_hybrid`. The v1 engine keeps `cinematic` in `engine/genres.json` (master and `master_by_strand`), `engine/eqmaps.json` and the targets `cinematic_2012`, `cinematic_2019`, `cinematic_choir`, `cinematic_film`.

Evidence: the step docs cite by tag and id ("Sources" below). [workflow.md](workflow.md) keeps its own labels: **[V]** verified in the 2026-11-30 pass, **[B]** cited from memory, **[R]** sourced in this repository, **[I]** inference, **hand-tuned**.

## Files

| File | What |
|---|---|
| [workflow.md](workflow.md) | the verified step order, merges, loop-backs, priority, where the bass lives |
| [brief.md](brief.md), [palette.md](palette.md), [song.md](song.md), [harmony.md](harmony.md), [melody.md](melody.md), [form.md](form.md), [parts.md](parts.md), [groove.md](groove.md), [performance.md](performance.md), [detail.md](detail.md), [mix.md](mix.md), [holistic.md](holistic.md), [master.md](master.md) | the genre config per step |
| [review/](review/) | reviewer goals per step, from the `[judge]` rules |
| [case-ode-relay.md](case-ode-relay.md) | a worked case, cited as M5: the verified Ode to Joy melody with its phrase table, that brief's arc and wrong feelings, the folk relay, and what the track taught. Not packed into any step |

## Granularity basis (V2 2.3)

Why this is its own genre: **workflow** (the score model with an electronic front end: the palette is designed first, the piece is written as acts with hard edit points, and percussion is orchestrated with the parts: [workflow.md](workflow.md)) and **measured targets** (`cinematic_2012`, 454 tracks of 21 trailer-house albums: its own curve, no other engine target fits it; whole-track -12.3 LUFS with album DR 4-6; dynamic complexity 6.2: M1 and S19 below).

Strands inside it that the rule could separate (not split here; reported):
- **`score` (hybrid film score, pulse score):** it differs as much as a genre: 3-8.5 dB heavier under 250 Hz, 5-6.5 dB darker above 8 kHz, 3 dB quieter, DR 7-12 against 4-6, and it takes the dynamic master path (M1). It qualifies on measured targets. Kept as a strand with its own master settings.
- **`sounddesign` (sound-design trailer):** the workflow differs (no theme: pulses, hits, drones and silences are most of the cue), but its data are lossy and thin (34 tracks), so it has no targets of its own. Kept as a strand; [workflow.md](workflow.md) says what changes.

## Where the v1 research went

The v1 genre brief and its research copy (`reference.md`) were folded into the step docs and deleted on 2026-12-01:
- **Configuration**: the values as targets in [brief.md](brief.md), [form.md](form.md), [mix.md](mix.md) and [master.md](master.md).
- **The tradition and the timeline, the shared core, the strands, what varies**: [brief.md](brief.md) ("The shared core", "The strands").
- **Act structure**: [form.md](form.md). **Harmony**: [harmony.md](harmony.md). **Ostinati, percussion, brass, choir**: [parts.md](parts.md) (the percussion patterns with [groove.md](groove.md), merged).
- **Synth layers, layer roles, nearest wrong sounds, engine mapping, the 2024-2026 checklist**: [palette.md](palette.md) (the engine mapping shrunk to what exists and the three gaps still open).
- **Mixing, the EQ map, glue, low end and top end**: [mix.md](mix.md). **Characteristic imperfection**: [performance.md](performance.md).
- **Mastering per subdivision**: [master.md](master.md) (the per-album DR readings in S19 below).
- **Catalogue measurements**: M1 below (the set table and the curves; the album lists stay in `data/catalogue_references.json`, the curves in `engine/targets.json`).
- **The verified melody, the brief, the folk relay**: [case-ode-relay.md](case-ode-relay.md); the general parts as rules in [brief.md](brief.md), [melody.md](melody.md), [parts.md](parts.md).
- **What the track "A Beat Early" taught**: M2 below; rules in [parts.md](parts.md), [mix.md](mix.md), [master.md](master.md), [workflow.md](workflow.md).

Dropped: the v1 procedure; the voice content (the voicebank licence note, the `singer`, processed and AI-made voices from the 2024-2026 checklist, choir mixing notes from the deleted voice docs: Spectre makes instrumentals only; the wordless synthesised choir stays as an instrument); distorted covers of known songs (a cover is not Spectre's work); the one brief's minimum-engine plan and the history of engine gaps 1-7 (built 2026-11-26: docs/MANUAL.md "Orchestra and trailer"); cross-references to other genres' docs.

## Instrument roles and the librarian's ranked candidates

From [docs/v2/instrument-research.md](../../v2/instrument-research.md) section 3, `cinematic_hybrid` (licences verified there; the ranking from before the measurement).

**What the pool plays** (`engine/genres/cinematic_hybrid/pool.json`, librarian 2026-12-01). Sampled where the candidate was rated positive (V2 8.4, by measurement or by hand with the reason; the numbers are each library's `bank.ratings` in `engine/third_party.json`), with the own synth as the fallback: `strings_high` (`strings.violins.vsco`), `strings_low` (`strings.cellos.vsco`), `horns` (`horn.vsco.sus`), `trombones` (`trombone.vsco.sus`), `tuba` (`tuba.wartuba`), `piano` (`piano.grand.headroom`), `suspended_cymbal` (`cymbal.suspended.vcsl`), `strings_spiccato` (`strings.ensemble.vsco`), `harp` (`harp.vcsl`). Own synths: `trumpets`, `pad`, `pulse`, `bass`, `taiko`, `timpani`. Every weak, unmeasured or missing candidate is under the pool's `wanted` with its measured reason or the search. The `horns` and `trombones` roles play ONE sampled solo instrument (no section recordings under an allowed licence; under `wanted`); the VCSL timpani play but could not be measured (no independent reference); the hall keeps the engine reverb (the Aachen AIR database has no concert hall).

| Role | Ranked candidates | Engine instrument today |
|---|---|---|
| strings, high sections | `vsco2ce` > `own_synth` | `strings_section` (violins, violas) |
| strings, low section | `vsco2ce` > `meatbass` > `bigcat_cello` > `own_synth` | `strings_section` (celli, basses) |
| strings, spiccato ostinato | `vsco2ce` > `own_synth` | `strings_section` `/sp` (fast ostinati measured to work) |
| horns | `vsco2ce` > `iowa_mis` > `own_synth` | `brass` `horns` |
| trombones, tuba | `vsco2ce` > `war_tuba` > `iowa_mis` > `own_synth` | `brass` `trombones`, `bass_trombone`, `tuba` |
| trumpets | `vsco2ce` > `iowa_mis` > `own_synth` | `brass` `trumpets` |
| taiko, ensemble drums | `own_synth` > `vcsl` > `gogodze1` > `vsco2ce` > `musescore_general` | `taiko` (hand-tuned), `bassdrum` |
| timpani | `vcsl` > `vsco2ce` > `freepats_misc` | `timpani` |
| cymbals, gong, tam-tam | `vcsl` > `vsco2ce` | `suscymbal` |
| piano | `salamander_grand` > `headroom_piano` | `piano` |
| harp | `vcsl` > `vsco2ce` > `etherealwinds_harp` | none (a v1 gap) |
| choir | `own_synth` > `musescore_general` | `vox2choir`, `choir` |
| synth bass, pulses, braams, risers | `own_synth` | `sub`, `polysynth`, `fmgrowl`, `braam`, `impact`, `whoosh`, `shepard` |
| hall reverb | `voxengo_ir` > `aachen_air` > `own_synth` | `hall` return |

Not in the librarian's list for this genre: orchestral woodwinds (its `chamber_score` rows give `vsco2ce` > `iowa_mis`; engine `woodwind`) and the folk soloists of [case-ode-relay.md](case-ode-relay.md) (own synths; section 4 of the research finds no third-party cimbalom, kokle, trembita or hurdy-gurdy). No true section recordings of brass exist in the candidates: sections are built from solo samples or stay the own section synth (section 4).

One contradiction to settle: the research's section 4 says no own pan-flute synth exists; the engine has `nai` (engine/instruments.py), and a past track used it.

## Lead modes (V2 section 9)

- **`instrument` (default).** The theme is the lead. It is cast in sizes: one instrument, then a section, then everyone ([palette.md](palette.md) R2). The wordless choir (`vox2choir`, `choir`: the engine's own synthesised voices) is an **instrument role** of this genre, not `voice` mode.
- **`vocal_ready`.** Only the `pop` strand (cinematic pop and rock anthem) has a lead singer. No lead instrument; the guide melody as MIDI; the vocal range kept clear of ostinato and brass.
- There is no `voice` mode (removed 2026-12-01 with voice work: Spectre makes instrumentals only). The wordless choir stays an instrument.

## Open issues

1. **Is a wordless synthesised choir "a voice" under V2 section 9?** Read here as an instrument (it is one of the genre's core roles and uses no voicebank). The owner should confirm.
2. **The `score` strand qualifies as its own genre on measured targets**; the `sounddesign` strand on workflow, with thin data.
3. **No workflow source for trailer music was verified beyond the three-act shape.** The early Palette rests on the tradition's history (sound-design driven; the Dunkirk watch) and on the earlier research; one of its sources could not be re-opened ([workflow.md](workflow.md)).
4. **The loudest-section target is derived from DR, not measured** (about -8 to -6.5 LUFS short-term, ±1.5 dB). No true-peak, PLR or width measurement exists for the genre.
5. **Nothing is measured after 2021**; the 2019-2021 set is thin (58 tracks).
6. **None of the master levels has been validated by the owner's ear**: the one track made in the genre is not yet approved.
7. **`taiko`, the trailer effects and `accordion` are hand-tuned models** (no recordings to fit).
8. **New check ids proposed:** `form.section_types`, `form.leadin_drop`, `parts.register_overlap`, `groove.stack_scatter`, `detail.device_rate`, `master.climax_short_term`.
9. **Song already carries 10 shared `[judge]` goals** (Harmony 4, Melody 4, Song 2). This genre adds 2 in those files. If the cap of V2 3.2 counts the merged step as one step, it is exceeded by the shared docs alone.

## Sources

The step docs cite these in the vocabulary of [docs/steps/README.md](../../steps/README.md) "Sources": `[R <id>]` sourced in this repository (the id resolves below), `[B <id>]` a book or thesis cited from memory, `[I]` inference, `hand-tuned` a number with no source (`craft` marks common practice with no source). The labels on each entry below are research background: [R] published research, [S] a practitioner source (interviews, magazines, producer guides, encyclopaedia articles, press), [M] measured in this repository. The research was read 2026-11-26 to 2026-12-01. Artists and records are named as schools and evidence only, never as tracks to copy.

**Published**

- **S1** [S] Sound On Sound, All about library music, part 7: trailer cues in three acts; editors reassemble sections, so the boundaries are hard. https://www.soundonsound.com/music-business/all-about-library-music-part-7
- **S2** [S] Rare Form Audio, How production music reveals trailer structure (acts, the sparse lead-in before the climax). https://www.rareformaudio.com/blog/how-production-music-reveals-trailer-structure
- **S3** [S] UJAM, The secret of every trailer soundtrack (acts, silence before the hit). https://www.ujam.com/tutorials/secrets-of-trailer-soundtracks/
- **S4** [S] J. Deaville / Trailaurality via Synchtank (2017), A look at trends in trailer music: melody as the trailer composer's main tool, rhythm setting the pace; the eras; pulses and ticks. https://www.synchtank.com/blog/a-look-at-trends-in-trailer-music
- **S5** [S] epicomposer (2026), Trailer music production tips: wide supporting layers, light bus compression, percussion and hybrid buses, horns on the melody, offsetting stacked drums, the 20-80 Hz band. https://epicomposer.com/trailer-music-production-tips/
- **S6** [S] Output, Greg Townley on mixing movie music (saturation to push short strings; ducking). https://shop.output.com/?p=1508599
- **S7** [S] Thinkspace, How to mix cinematic music (search summary only). https://thinkspace.ac.uk/?p=137203
- **S8** [S] Wikipedia, Trailer music ("sound-design driven and hybrid orchestral"; the epic-choir template, Carmina Burana). https://en.wikipedia.org/wiki/Trailer_music
- **S9** [S] The braam: Wikipedia, BRAAAM, https://en.wikipedia.org/wiki/BRAAAM ; Hollywood Reporter, Braaams for beginners, https://www.hollywoodreporter.com/news/braaams-beginners-how-a-horn-793220 ; Smithsonian, How that drone from Inception took over movie trailers, https://www.smithsonianmag.com/smart-news/how-that-annoying-drone-from-inception-took-over-movie-trailers-12874196/
- **S10** [S] Hybrid film scores: CBC Q, Zimmer on Dunkirk (the watch, the Shepard tone), https://www.cbc.ca/radio/q/blog/hans-zimmer-explains-the-audio-trickery-that-made-dunkirk-audiences-nauseous-1.4311684 ; Sound On Sound, Dune, https://www.soundonsound.com/techniques/dune-hans-zimmer-friends ; Yahoo (Variety), Zimmer on Dune's electronic textures and invented instruments, https://news.yahoo.com/hans-zimmer-dune-score-electronic-180325854.html ; Motion Picture Association (2024), Zimmer on Dune: Part Two, https://www.motionpictures.org/2024/03/hans-zimmer-on-unearthing-new-sounds-for-dune-part-two/ ; Motion Picture Association, Holkenborg on Furiosa and Fury Road ("orchestra on speed"), https://www.motionpictures.org/?p=71787 ; Yahoo, Holkenborg on Furiosa, https://ca.news.yahoo.com/furiosa-composer-tom-holkenborg-reveals-215946862.html ; Wikipedia, Mad Max: Fury Road (soundtrack), https://en.wikipedia.org/wiki/Mad_Max:_Fury_Road_(soundtrack)
- **S11** [S] Drum ensembles: Sound On Sound, Orchestral Tools: Tom Holkenborg's percussion, https://www.soundonsound.com/reviews/orchestral-tools-tom-holkenborgs-percussion ; Vice (2014), The secret to successful sound in movie trailers, https://www.vice.com/en/article/the-secret-to-successful-sound-in-movie-trailers/
- **S12** [S] Filmmaker Magazine (2020), How to cut a trailer redux (not opened; search summary only: weak). https://filmmakermagazine.com/?p=110546
- **S13** [S] Universal Production Music (2024), 2025 trends in trailer music, advertising and gaming. https://d1vtsdbnm97sef.cloudfront.net/en-us/news/2025-trends-in-trailer-music-advertising-and-gaming
- **S14** [S] Game scoring and folk instruments: Bear McCreary, God of War, https://bearmccreary.com/?p=14099 ; Revolver, McCreary interview, https://www.revolvermag.com/node/19101 ; PlayStation Blog (2022), Ragnarök, https://blog.playstation.com/?p=373648 ; GameSpot, How The Witcher 3's music was made, https://www.gamespot.com/articles/how-the-witcher-3s-amazing-music-and-sound-effects/1100-6443157/ ; WSHU (2017), Przybyłowicz on Slavic music, https://www.wshu.org/culture/2017-06-27/music-respawn-marcin-przybylowicz-says-slavic-music-is-the-witchers-secret-ingredient
- **S15** [R] F. Lehman (2013), Hollywood cadences: music and the structure of cinematic expectation, Music Theory Online 19.4 (the chromatic-mediant "wonderment" cadence). https://www.mtosmt.org/issues/mto.13.19.4/mto.13.19.4.lehman.php
- **S16** [S] Hooktheory, Cinematic chord progressions. https://www.hooktheory.com/blog/cinematic-chord-progressions/
- **S17** [S] Instrument ranges: Wikipedia, French horn, https://en.wikipedia.org/wiki/French_horn ; Trumpet, https://en.wikipedia.org/wiki/Trumpet ; Trombone, https://en.wikipedia.org/wiki/Trombone ; Tuba, https://en.wikipedia.org/wiki/Tuba
- **S18** [S] Loudness standards: TASA Leq(m) via Canadian Audiologist, Movies too loud? Still?, https://canadianaudiologist.ca/movies-too-loud-still/?output=pdf ; EBU R128, https://tech.ebu.ch/docs/r/r128-2014.pdf ; Spotify, Loudness normalization, https://support.spotify.com/artists/article/loudness-normalization/ ; Sage Audio, Mastering music for film and video, https://www.sageaudio.com/articles/mastering-music-for-film-and-video
- **S19** [M] The Dynamic Range Database (TT DR meter, user submissions), artist pages read 2026-11-26: https://dr.loudness-war.info/?artist=Two+Steps+From+Hell&album= and the same query for the other artists. Album readings: Two Steps From Hell DR 6-7 to about 2012, DR 4-5 since (2012-2023), one album's unlimited release DR 10; Audiomachine DR 4-7; Immediate Music DR 5-7; Thomas Bergersen DR 5-7; E.S. Posthumus DR 6-7; Globus DR 9; film scores: Hans Zimmer DR 8-12, Junkie XL DR 7-9, Ludwig Göransson DR 7-10, Ramin Djawadi DR 7-12; film-score albums of 2023-2025 (Dune: Part Two, Oppenheimer, F1) DR 9-11; Bear McCreary DR 9; Imagine Dragons DR 4-6; Wardruna DR 6-13; Danheim DR 6.
- **S20** [S] Envato Tuts+, Derek Palmer on trailer music structure (the three-act cue, the edit done to the audio); verified 2026-11-30, the source of [workflow.md](workflow.md)'s [V] lines.
- **S21** [R] Beethoven, Symphony No. 9, Op. 125 (1824; public domain): Breitkopf & Härtel, *Beethovens Werke*, Serie 1, Band 3 (1863), IMSLP #516486; CCARH digital edition (MuseData, 2009), IMSLP #28868; both via https://imslp.org/wiki/Symphony_No.9,_Op.125_(Beethoven,_Ludwig_van) ; Wikipedia, Ode to Joy (LilyPond theme, cross-check), https://en.wikipedia.org/wiki/Ode_to_Joy ; European Parliament Research Service (2021), Story of the European Anthem (the anthem "without words"; the 1972 arrangement's rights), https://www.europarl.europa.eu/RegData/etudes/BRIE/2021/690568/EPRS_BRI(2021)690568_EN.pdf ; Wikipedia, Anthem of Europe (tempi), https://en.wikipedia.org/wiki/Anthem_of_Europe ; the EU motto, https://european-union.europa.eu/principles-countries-history/symbols/eu-motto_en
- **S22** [R] [docs/v2/producer-workflow.md](../../v2/producer-workflow.md) sections 2.3 (controller programming as the biggest factor in a mockup), 4 and 6 (harmonically simple writing under ostinati).

**Measured in this repository**

- **M1** [M] Catalogue measurements, 2026-11-26: MusicBrainz releases and AcousticBrainz low-level data (Essentia tempo, key, dynamic complexity, Bark bands; CC0) via `tools/refcurve.py catalogue`; loudness from ReplayGain (LUFS about -23.7 - RG, ±1-2 dB, whole track); tracks of 60 s and more for the curves, 90 s and more for the table; tempo folded into 70-140. The album lists are in `data/catalogue_references.json`, the curves in `engine/targets.json`.

  | Set (albums with data / chosen) | Tracks | Length, median (middle half) | Tempo | Est. LUFS (middle half) | DC (middle half) | Minor | Lossless |
  |---|---|---|---|---|---|---|---|
  | Epic choir 2001-2011 (14/15) | 270 | 2:53 (2:10-3:52) | 91 (80-120) | -12.0 (-13.1 to -11.1) | 4.3 (3.3-5.3) | 61% | 57% |
  | Hybrid trailer albums 2012-2018 (17/20) | 404 | 3:03 (2:32-3:47) | 105 (81-121) | -12.5 (-13.7 to -10.8) | 6.2 (4.7-7.9) | 48% | 94% |
  | Trailer albums 2019-2021 (4/23; thin) | 58 | 3:57 (2:45-5:27) | 120 (85-120) | -11.8 (-12.6 to -10.8) | 6.7 (5.6-8.4) | 53% | 97% |
  | Sound-design library albums 2017-2021 (2/9; thin, lossy) | 32 | 2:22 (2:12-2:38) | 107 | -11.1 (-11.7 to -10.5) | 7.5 | 53% | 0% |
  | Hybrid film scores 2010-2016 (5/6) | 78 | 4:02 (2:57-5:40) | 96 | -15.3 (-19.5 to -13.5) | 6.4 | 58% | 74% |
  | Pulse film scores 2017-2021 (2/4) | 29 | 4:48 (3:23-6:02) | 100 | -14.6 (-16.7 to -13.2) | 6.0 | 66% | 100% |
  | Epic game scores 2007-2018 (6/7) | 163 | 3:20 (2:35-4:03) | 92 | -21.0 (mixed: ambient cues) | 5.9 | 62% | 47% |
  | Cinematic pop / rock (3/9; thin) | 20 | 4:10 | 113 | -10.6 | 6.8 | 45% | 0% |
  | Sports / broadcast contrast (one album, 2012) | 20 | 2:05 | 105 | -12.3 | 5.3 | 30% | 45% |

  The curves: `cinematic_choir` (2001-11, 273 tracks), `cinematic_2012` (2012-21, 454; -12.3 LUFS, -13.5 to -10.8), `cinematic_2019` (2019-21, 58), `cinematic_film` (2010-21, 108; -15.2). The reading: the trailer-house sound is one sound across two decades (`cinematic_choir` and `cinematic_2012` within 1.5 dB everywhere; 2019-21 within 2.3 dB, darker by 1.5-2.3 dB at 8-15.5 kHz); it is its own curve (`rock_2015` within 2.3 dB below 2 kHz but 4-6 dB too bright at 5-15 kHz; `chamberscore_ref` 5-7 dB too dark there and 6.5 dB short at 32-97 Hz); the middle-half widths are narrow (1.4-3.6 dB from 63 Hz to 5 kHz); the film-score strand differs as much as a genre (3-8.5 dB heavier under 250 Hz, 5-6.5 dB darker above 8 kHz, 3 dB quieter); the sound-design and pop sets are lossy and thin, reported, not used. Not measurable from open data: true peak or the loudest section, anything after 2021, a multitrack census of a trailer cue.
- **M2** [M] What the track "A Beat Early" (4:08, 100 bpm; not yet approved) taught: the arrival one dark beat at -30.7 dB RMS, then everyone at -10.3 (+13.5 dB); the F major lift on the common tone A held within 1 dB in level; the spiccato ostinato designed as the motor never reached -45 dB in its second act; sustained notes on a section ran 10-15 dB over its spiccato; `strings_section` level barely follows velocity (also seen on an earlier track): balance with gains and section automation; a harmonic surprise landed only once every part turned on that beat; -12.5 LUFS integrated gave a -9.0 short-term climax, -11.5 gave -11.7 integrated and -8.1 (the strand target and the climax level conflicted); the struggle's peak was as loud as the last act, which rose only about 1 LU; 9 sources within 10 dB at 150-400 Hz in the tutti; the folk descant sat 5-8 dB under the orchestra; an EQ band at its limit at 31.5 Hz; the top end 2.3 dB under the curve at 10 kHz.
- **M3** [M] Lead-level conversion, 2026-12-01: the earlier lead range (-6 to +3 LU, an unweighted stem reading) converted to the current reading, +1.7 LU between the two (median over the sections of the published track, IQR 0.3-3.0); that track reads -16.8 to +3.2.
- **M4** [M] Engine mapping, 2026-11-26: what the genre needs against what the engine has; gaps 1-7 (brass, orchestral and epic percussion, a contrabass section with fast ostinati, the trailer effects, the hall, the wordless choir, woodwinds) and an accordion were built then (docs/MANUAL.md "Orchestra and trailer"; A/B and measurements in `examples/production/cinematic/README.md`); gaps 8-10 (other folk instruments, expression curves, harp) stay open.
- **M5** [M] The worked case [case-ode-relay.md](case-ode-relay.md): the Ode to Joy melody verified from two scores and a cross-check (62/62 notes), its phrase table, the arc in four acts, the nearest wrong feelings and the folk relay.
