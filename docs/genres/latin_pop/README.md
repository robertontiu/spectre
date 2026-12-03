# Latin pop (`latin_pop`): genre index

The v2 genre configuration for Latin pop. Written 2026-11-30 from the v1 genre brief (researched 2026-11-24 and 2026-11-25 for session 014, "Lo que no supe decir"; extended 2026-12-01); the v1 research was folded into the step docs and deleted 2026-12-01 ("Where the v1 research went", "Sources"). Spec: [docs/V2.md](../../V2.md). Shared craft: [docs/steps/](../../steps/README.md).

Names: the v2 genre id is `latin_pop`. The v1 engine keeps `latinpop` in `engine/genres.json` (master settings and `master_by_strand`), `engine/eqmaps.json` (the EQ map, inheriting the hip hop map for a dembow kit) and `engine/targets.json` (`latinpop_ref`, `_dark`, `_bright`, `_urbano`, `_mexicano`).

Evidence: the step docs cite by tag and id ("Sources" below). [workflow.md](workflow.md) keeps its own labels: **[V]** verified in the 2026-11-30 pass, **[B]** cited from memory, **[R]** sourced in this repository, **[I]** inference, **hand-tuned**.

## Files

| File | What |
|---|---|
| [workflow.md](workflow.md) | the verified step order, merges, loop-backs, priority, where the bass lives |
| [brief.md](brief.md), [groove.md](groove.md), [harmony.md](harmony.md), [melody.md](melody.md), [form.md](form.md), [palette.md](palette.md), [parts.md](parts.md), [performance.md](performance.md), [detail.md](detail.md), [mix.md](mix.md), [holistic.md](holistic.md), [master.md](master.md) | the genre config per step |
| [review/](review/) | reviewer goals per step, from the `[judge]` rules |

## Granularity basis (V2 2.3)

Why this is its own genre: **workflow** (track-and-hook over a genre-defining rhythm cell written per instrument, with the bass in Groove: [workflow.md](workflow.md)) and **measured targets** (its own tonal curves `latinpop_ref`, `_dark`, `_bright`, measured on 24 albums, 301 tracks; tempo, length, loudness and key share per strand [R M1, M3]).

The genre holds several strands. **No split was made here** (the brief for this pass). The recommendation, by the granularity rule, is in [workflow.md](workflow.md) "Strands and the granularity rule":
- **`urbano` (reggaetón, romantic dembow, Latin trap, Dominican dembow): split recommended.** Both tests: its own measured target and a different workflow.
- **Bachata against the bolero family (bolero, balada, acoustic pop): the measured targets differ, the workflow does not.** Kept as strands, with every threshold keyed by strand; the owner decides.
- **Música mexicana and tropical: not researched to step level.** A brief that names one records a deviation ([brief.md](brief.md) R1). Each needs its own research pass before it is a genre.

## Where the v1 research went

The v1 genre brief and its research copy (`reference.md`) were folded into the step docs and deleted on 2026-12-01:
- **Configuration table**: the values as targets in [brief.md](brief.md), [groove.md](groove.md), [form.md](form.md), [mix.md](mix.md) and [master.md](master.md).
- **What Latin pop covers today, the strand table, regions and the timeline**: [brief.md](brief.md) (strands, which feeling each suits, the recommendation for an intimate subject).
- **The shared core, the element table, instruments and roles, engine mapping, the wider strands**: [palette.md](palette.md); the patterns each instrument plays in [groove.md](groove.md) and [parts.md](parts.md).
- **The 2024-2026 checklist (granularity E)**: [palette.md](palette.md) "Current practice (2024-2026)".
- **Rhythm patterns per instrument**: [groove.md](groove.md). **Harmony**: [harmony.md](harmony.md).
- **Nearest wrong feelings**: [brief.md](brief.md); the sounds derived from them in [palette.md](palette.md).
- **Layering and EQ carving**: layer roles in [palette.md](palette.md); EQ map, glue, "Where Spectre stands" and "How to build it" in [mix.md](mix.md).
- **The mastering decision, the era assessment, mastering per subdivision (granularity D)**: [master.md](master.md).
- **Catalogue and strand measurements**: M1-M3 below; the album list, strands and tempo folds stay in `data/catalogue_references.json`.
- **Session 014 and its remix pass**: [form.md](form.md), [detail.md](detail.md), [palette.md](palette.md), [mix.md](mix.md), [master.md](master.md) (M5).

Dropped: the v1 procedure; the voice chapters ("Voices", "Mixing the voice") and the voice-mode notes (Spectre makes instrumentals only: the requinto, nylon guitar or piano plays the sung line; the delay-throw habit of the "Despacito" remix mix survives as a lead-instrument idea, S39); the history of the borrowed rock mastering decision (kept only as the reason the strand targets exist, [master.md](master.md)); one sentence that named the owner, which now says "the owner's instruction".

## Instrument roles and the librarian's ranked candidates

From [docs/v2/instrument-research.md](../../v2/instrument-research.md) section 3, `latin_pop` (licences verified there; the ranking from before the measurement of V2 8.4). `own_synth` marks where today's engine instrument sits.

**What the pool plays** (`engine/genres/latin_pop/pool.json`, librarian 2026-12-01). Sampled where the candidate was rated positive (V2 8.4, by measurement or by hand with the reason; the numbers are each library's `bank.ratings` in `engine/third_party.json`), with the own synth as the fallback: `piano_montuno` (`piano.grand.headroom`), `bass` (`bass.electric.growlybass`), `trombones` (`trombone.vsco.sus`), `flute` (`flute.vsco`), `strings` (`strings.ensemble.vsco`), `cowbell` (`perc.cowbells.vcsl`), `shaker` (`perc.shaker.vcsl`), `nylon_guitar` (`guitar.nylon.freepats`). Own synths: `baby_bass`, `trumpets`, `pad`, `pluck`, `kit`, `accordion`, `congas`, `bongos`. Every weak, unmeasured or missing candidate is under the pool's `wanted` with its measured reason or the search. Against the ranking: the FreePats nylon guitar plays (rated positive, 6.9 dB from the Iowa guitar notes against the own `acguitar`'s 16.2), though the research put the own synth first; Growlybass, not FreePats' electric bass (rated negative: nothing above A2); the VCSL congas and bongos and the Ergo EUB baby bass were rated weak (the blind phrases went to the own synths); the trumpet section stays the own `brass` (one solo trumpet against a section).

| Role | Ranked candidates | Note |
|---|---|---|
| nylon guitar (segunda, lead) | `own_synth` > `freepats_nylon` | `acguitar`: good (sessions 010, 014) |
| requinto (lead) | `own_synth` (no candidate) | **gap**: `acguitar` transposed is a full-size body ([palette.md](palette.md) "Engine mapping") |
| steel-string acoustic (modern bachata, tumbados) | `own_synth` | no clean third-party set (instrument-research.md section 4) |
| congas, bongó, timbales | `vcsl` > `virtuosity_drums` > `freepats_world_perc` > `vsco2ce` | the weakest links in v1 (`tom`, `darbuka` stand-ins) |
| güiro, claves, cowbell, maracas, shaker | `vcsl` > `freepats_world_perc` > `vsco2ce` | the list names a güiro (gourd); bachata's **güira** (metal) is not confirmed in any set: check |
| electric bass | `freepats_ebass` > `growlybass` | |
| baby bass, upright (old boleros) | `ergo_eub` > `meatbass` | |
| bass 808 or synth; drum machine dembow; synth plucks and pads | `own_synth` | `urbano` strand |
| piano (ballad, montuno) | `salamander_grand` > `headroom_piano` > `own_synth` | |
| trumpets | `vsco2ce` > `iowa_mis` > `musescore_general` > `own_synth` | bolero orchestras, tropical |
| trombones | `vsco2ce` > `iowa_mis` > `own_synth` | |
| flute | `vsco2ce` > `iowa_mis` | |
| accordion | `freepats_accordion` > `musescore_general` | |
| strings (ballad, orchestral bolero) | `vsco2ce` > `own_synth` | not in the librarian's `latin_pop` list; taken from its `pop_rock` row [I] |

Not covered by any candidate: requinto, güira, cuatro, charango, tambora, tololoche, tuba as a bass voice in banda (`war_tuba` exists for cinematic), charcheta, timbal rolls.

## Lead modes (V2 section 9)

- **`instrument` (default).** The lead plays "the melody a singer would sing": requinto or nylon guitar, piano, or the strand's own lead ([palette.md](palette.md) R3). No voice at all.
- **`vocal_ready`.** No lead instrument. The guide melody is written as a sung line (Spanish stress and syllables if the prompt names the language: [melody.md](melody.md) R5); the requinto's answers sit between the phrases, which is the genre's own call and response and V2 section 12's "fills placed between vocal phrases".
- There is no `voice` mode (removed 2026-12-01 with voice work: Spectre makes instrumentals only).

## Open issues

1. **Split `urbano`?** Recommended ([workflow.md](workflow.md)). Until decided, `urbano` is a strand here with its own thresholds.
2. **Bachata against the bolero family** differ in measured targets (tempo 128 against 82, the top end by up to 10 dB, dynamics, loudness). Kept as strands; this needs checks whose thresholds can be keyed by `strand`.
3. **Groove runs before Palette** in this workflow, so the groove is auditioned on a provisional cast ([workflow.md](workflow.md) "Model notes").
4. **No PLR, LRA, true-peak or width measurement exists for any strand** (the open catalogue has none). Those thresholds are hand-tuned ([master.md](master.md)).
5. **Nothing is measured after 2021.** Every 2022-2026 tonal claim is extrapolated.
6. **The swing of the dembow shaker** ("about 50% swing", MusicRadar) is ambiguous between straight and a mid setting ([groove.md](groove.md)).
7. **Harmony vocabulary of bachata and bolero is craft from the repertoire**: v1 found no musicological source. Its rules are `[guide]`.
8. **Workflow sources for bolero and balada** (song written first, then arranged) were not found in this pass.
9. **New check ids proposed:** `groove.cell_match`, `bass.range`, `detail.device_kinds`, `form.section_types`.
10. **The engine has `bongo` and `conga` drum voices since 2026-11-26** (engine/techno.py, built for techno). The v1 mapping in [palette.md](palette.md) predates them; they are drum-machine voices and have not been judged as an acoustic bongó.

## Sources

The step docs cite these in the vocabulary of [docs/steps/README.md](../../steps/README.md) "Sources": `[R <id>]` sourced in this repository (the id resolves below), `[B <id>]` a book or thesis cited from memory, `[I]` inference, `hand-tuned` a number with no source (`craft` marks common practice with no source). The labels on each entry below are research background: [R] published research or measurement, [S] a practitioner source (interviews, magazines, producer guides, encyclopaedia articles, press), [B] a book or thesis, [M] measured in this repository. The research was read 2026-11-24 to 2026-12-01. Artists and records are named as schools and evidence only, never as tracks to copy.

**Published**
- **S1** [S] Ubisoft Rocksmith+, "Breaking Down Bachata" (2021): part 1, overview (derecho in verses, majao in choruses, mambo in bridges and interludes, where instruments improvise): https://ubisoft.com/en-au/game/rocksmith/plus/news-updates/4JGuRsatSHe2lZ4XuGxuUF/breaking-down-bachata-part-1-overview ; part 2, percussion (bongó and güira patterns): https://ubisoft.com/en-au/game/rocksmith/plus/news-updates/3DgS3IltlNGQk5RL2CvHgZ/breaking-down-bachata-part-2-percussion ; part 3, guitars (the requinto "the lead melodic instrument" that "riffs off the vocal melody"; the segunda; bass "1, (2) and 3, 4"): https://ubisoft.com/en-gb/game/rocksmith/plus/news-updates/42YP2fih1AY3wVyZhWhLrZ/breaking-down-bachata-part-3-guitars
- **S2** [S] Wikipedia, Bachata (music) (amargue; the electric guitar from 1987 with "faster tempi, and multitrack recording"; the güira replacing maracas): https://en.wikipedia.org/wiki/Bachata_(music)
- **S3** [S] Wikipedia, Bolero (2/4 in Cuba, 4/4 elsewhere; forms vary): https://en.wikipedia.org/wiki/Bolero ; Filin: https://en.wikipedia.org/wiki/Filin_(music)
- **S4** [S] Soundbrenner, "Bolero rhythm" (roughly 60-90 bpm; the basic pattern; a bass that avoids crowding the line): https://www.soundbrenner.com/blogs/articles/bolero-rhythm ; PBS, "A bolero" (bass half, quarter, quarter): https://www.pbs.org/buenavista/music/a_bolero.html
- **S5** [S] Wikipedia, Clave (rhythm): https://en.wikipedia.org/wiki/Clave_(rhythm) ; Bongo drum (hembra, macho, the martillo): https://en.wikipedia.org/wiki/Bongo_drum ; Requinto guitar (scale 52-54 cm, tuned A2-D3-G3-C4-E4-A4): https://en.wikipedia.org/wiki/Requinto_guitar
- **S6** [S] Wikipedia, Reggaeton (the 3+3+2 over a four-on-the-floor kick; "a sharper minimalist dembow" from 2018): https://en.wikipedia.org/wiki/Reggaeton ; Dembow beat: https://en.wikipedia.org/wiki/Dembow_beat ; Dominican dembow: https://en.wikipedia.org/wiki/Dominican_dembow
- **S7** [S] MusicRadar, "Beat building: how to make a reggaeton beat" (85-100 bpm; "moderate swing quantise on 16ths"; shaker velocity pairs): https://www.musicradar.com/news/beat-building-how-to-produce-a-reggaeton-beat
- **S8** [R] Mixgraph, reggaetón BPM (317-318 tracks, read 2026-11-22 and 2026-11-24: median 95, middle half 90-98, nine in ten 87-102, rising from 92 in 2020 to 98 in 2024; 73% minor; sidechain attack 20-40 ms, release 80-120 ms; cut 200-400 Hz): https://www.mixgraph.io/bpm-for/reggaeton
- **S9** [S] Rolling Stone, Tainy interview (reggaetón at 88-96 bpm): https://www.rollingstone.com/music/music-latin/tainy-interview-901560/ ; "Dakiti and beyond" (reggaetón with house, 2020): https://www.rollingstone.com/music/music-features/reggaeton-house-bad-bunny-rauw-alejandro-dakiti-1104855/
- **S10** [S] Sage Audio, "Mastering for Latin music" (-14 to -8 LUFS, about -12 to stay dynamic, -16 to -12 for traditional styles; a centred image, a mono low end): https://sageaudio.com/articles/mastering-for-latin-music
- **S11** [S] iZotope, mastering trends 2024 (top 10 at -8.3 LUFS average; LRA middle half 3.7-6.8 LU; width): https://www.izotope.com/en/learn/mastering-trends
- **S12** [R] Chartmetric, shorter songs (charting songs about 3:00 in 2024): https://hmc.chartmetric.com/shorter-songs-trend-streaming-history/
- **S13** [S] Wikipedia, Latin pop: https://en.wikipedia.org/wiki/Latin_pop ; Latin ballad: https://en.wikipedia.org/wiki/Latin_ballad ; Billboard, Latin urban artists singing love ballads: https://www.billboard.com/index.php/articles/columns/latin/8514655/latin-urban-artists-singing-love-ballads
- **S14** [S] Wikipedia, Latin trap: https://en.wikipedia.org/wiki/Latin_trap ; Corridos tumbados: https://en.wikipedia.org/wiki/Corridos_tumbados ; Despacito (89 bpm; cuatro, güira, guache, timbales over sequenced drums; side-chaining to lift the chorus): https://en.wikipedia.org/wiki/Despacito ; Guaracha (Colombia): https://en.wikipedia.org/wiki/Guaracha_(Colombia)
- **S15** [S] Berklee, "Dembow explained" (B. Parys, 2024-03-18): https://college.berklee.edu/news/what-is-dembow-tracing-the-roots-of-a-global-phenomenon ; TIDAL, "The Rise of Dominican Dembow" (in the 120s, often up to 140): https://tidal.com/magazine/article/the-rise-of-dominican-dembow/1-56634 ; Orphiq, "What is dembow" (115-130): https://orphiq.com/resources/what-is-dembow
- **S16** [S] Soundtrap, "Corridos Tumbados: The Sound, History & How To Make It" (a "fast, driving 6/8"; requinto, 12-string armonía, tololoche, charchetas; almost no digital drum kits): https://blog.soundtrap.com/what-is-corridos-tumbados/
- **S17** [S] C. Davies, "Get to know the instruments behind música Mexicana", Los Angeles Times (2024-09-19, via AOL): https://www.aol.com/news/know-instruments-behind-m-sica-150007541.html
- **S18** [S] Remezcla, "6 Medellín producers defining reggaeton's new pop wave": https://remezcla.com/lists/music/medellin-reggaeton-pop-producers/
- **S19** [S] The 2024-2026 roots turn: NPR, album of the year 2026 (2026-02-02): https://www.npr.org/2026/02/02/nx-s1-5693043/grammys-2026-bad-bunny-album ; Hollywood Reporter, salsa's new wave: https://www.hollywoodreporter.com/music/music-features/bad-bunny-salsa-new-wave-1236388279/ ; Spotify newsroom, salsa resurgence (2025): https://newsroom.spotify.com/tag/salsa-resurgence ; NPR, *Tropicoqueta* review (2025-06-30): https://www.kuow.org/2025-06-30/tropicoqueta-review ; Grammy.com, *Tropicoqueta* takeaways: https://grammy.com/news/karol-g-tropicoqueta-new-album-review-takeaways
- **S20** [S] The classic reggaetón revival: La Tercera, "La gasolina de la nueva generación" (D. Cañete, 2026-09-21): https://www.latercera.com/culto/noticia/la-gasolina-de-la-nueva-generacion-por-que-los-jovenes-estan-prefiriendo-el-reggaeton-clasico/ ; Miami New Times, El Perreo and Boiler Room: https://miaminewtimes.com/music/el-perreo-links-with-boiler-room-for-massive-reggaeton-rave-17867478 ; SoundCloud (2025) on 2000s perreo samples
- **S21** [S] Bachata now: *Better Late Than Never* (2025-11-28): https://www.metro.pr/entretenimiento/2025/11/28/romeo-santos-y-prince-royce-sorprenden-con-su-primer-album-conjunto-better-late-than-never/ ; Rolling Stone en Español: https://es.rollingstone.com/better-late-than-ever-una-leccion-de-bachata-por-romeo-santos-y-prince-royce/ ; Billboard Español on "La Bachata" (via Yahoo): https://www.yahoo.com/entertainment/connected-fans-manuel-turizo-breaks-155057360.html ; The Source, bachata's crossover moment: https://thesource.com/?p=767006
- **S22** [S] Bolero-pop: Latin Recording Academy, 25th Latin Grammy nominees (2024): https://latingrammy.com/en/news/the-latin-recording-academy-announces-25th-annual-latin-grammy-awards-nominees
- **S23** [S] Música mexicana and cumbia: Billboard, "un x100to" chart report (2023): https://www.billboard.com/music/chart-beat/grupo-frontera-bad-bunny-un-x100to-hot-latin-songs-chart-1235315339 ; Billboard, narcocorridos bans timeline: https://www.billboard.com/lists/narcocorridos-bans-mexico-timeline/ ; Spotify newsroom, Argentina's songs of summer 2025: https://newsroom.spotify.com/2025-02-28/argentina-songs-of-summer-2025 ; Interspace, Argentina's most-streamed genre (2025): https://interspacemusic.com/blog/argentinas-most-streamed-genre-is-now-cumbia-the-export-money-still-runs-through-trap/
- **S24** [S] Spain: NPR, *Lux* (2025-11-03): https://www.npr.org/2025/11/03/nx-s1-5593155/rosalia-lux-interview ; Grammy.com, *Motomami* takeaways: https://www.grammy.com/news/5-takeaways-rosalia-experimental-new-album-motomami
- **S25** [R] RIAA, 2024 year-end US Latin music revenue report: https://riaa.com/wp-content/uploads/2025/03/RIAA-2024-Year-End-US-Market-Latin-Music-Revenue-Report.pdf
- **S26** [S] AJC, the mastering engineer of *DTMF*, Colin Leonard (2026-02; mastering around the lead, a consistent top-end texture, masters "as loud as other projects that are out"): https://www.ajc.com/arts-entertainment/2026/02/meet-the-atlanta-mastering-engineer-behind-bad-bunnys-biggest-songs
- **S27** [S] Spotify for Artists, loudness normalization (-14 LUFS): https://artists.spotify.com/help/article/loudness-normalization
- **S28** [R] Pestana, Ma, Reiss, Barbosa & Black (2013), "Spectral characteristics of popular commercial recordings 1950-2010", AES 135th Convention (the pop and rock spectra behind the old borrowed `rock` curve)
- **S29** [S] D. Daley, "Recording Latin percussion", Sound On Sound (2006): https://www.soundonsound.com/techniques/recording-latin-percussion
- **S30** [S] iZotope, EQ cheat sheet: https://izotope.com/en/learn/eq-cheat-sheet
- **S31** [S] M. Houghton, "How to achieve better separation in your mixes", Sound On Sound (2022): https://www.soundonsound.com/techniques/how-achieve-better-separation-your-mixes
- **S32** [S] M. Senior, "Q. What should I EQ to improve my muddy mixes?", Sound On Sound (2008): https://www.soundonsound.com/sound-advice/q-what-should-eq-improve-my-muddy-mixes
- **S33** [S] A professional trance producer's EQ map (2026), carried over where the instrument is shared (plucks, hats, pads, returns). One producer's practice, not a measurement: the step docs treat its values as hand-tuned.
- **S34** [R] Ward et al. (2017), "Estimating the loudness balance of musical mixtures using audio source separation", 3rd Workshop on Intelligent Music Production (62 pop and rock multitracks): https://hagenw.github.io/pubs/ward_et_al-2017-estimating_loudness_balance_of_music_mixtures_using_source_separation.pdf
- **S35** [R] K. Gerdes & K. Siedenburg (2023), "Lead-vocal level in recordings of popular music 1946-2020", JASA Express Letters 3(4), doi:10.1121/10.0017773
- **S36** [S] Sound On Sound interview with a ballad and bolero mix engineer (Humberto Gatica): the lead first, compressed "a little bit", ridden by hand
- **S37** [S] Workflow evidence: Splice, "Beyond reggaeton" and a Tainy Q&A; Complex (2017) on Romeo Santos' writing ([workflow.md](workflow.md))
- **S38** [B] J. Perricone (2000), *Melody in Songwriting*, Berklee Press (contrast between verse and chorus)
- **S39** [S] The mix of the "Despacito" remix (Josh Gudwin), as the v1 brief recorded it: quarter- and 8th-note delay throws on single words, a quarter-note delay on phrase ends, a widened copy about 20 dB down
- Not used: a production guide giving bachata at 130-150 bpm contradicts the measured catalogue (median 128, middle half 122-133) and cites nothing.

**Measured in this repository**
- **M1** Catalogue of reference albums (MusicBrainz + AcousticBrainz, CC0, 2026-11-24): 25 albums, 301 tracks with data. Lengths from MusicBrainz; tempo, key and ReplayGain from AcousticBrainz (Essentia low-level data); loudness as **LUFS ≈ -23.7 - RG** (fitted on Spectre's own masters, about ±1-2 dB). Tempos octave-folded into each strand's range (bachata 100-200, bolero/ballad/acoustic 56-112, reggaetón-pop 80-160), a choice. Albums: bachata (Juan Luis Guerra 4.40 *Bachata Rosa*; Aventura *We Broke the Rules*, *God's Project*; Romeo Santos *Formula* 1 and 2; Prince Royce *Prince Royce*, *Phase II*); bolero (Luis Miguel's *Romance* trilogy; Natalia Lafourcade *Musas*); ballad (Alejandro Sanz *Más*, *El alma al aire*; Sin Bandera; Reik; Camila *Todo cambió*; Jesse & Joy *¿Con quién se queda el perro?*); acoustic (Morat *Sobre el amor y sus efectos secundarios*; Natalia Lafourcade *Hasta la raíz*; Jesse & Joy *Electricidad*, no data); reggaetón-pop (Camilo *Por primera vez*; Sebastián Yatra *Fantasía*; Luis Fonsi *Vida*; Karol G *Ocean*; Reik *Ahora*). Strand summaries (all years): bachata 99 tracks, length 3:59 (3:34-4:20), tempo 128 (122-133), est. -10.9 LUFS (since 2010: -9.7); bolero 49, 3:35 (3:18-4:00), 82 (77-92), -12.7; ballad 77, 4:00 (3:18-4:47), 77 (70-96), -10.2; acoustic 43, 4:00 (3:44-4:19), 75 (68-96), -11.0; reggaetón-pop 62, 3:21 (2:58-3:44), 96 (91-114), -10.6. Since 2010: median length 3:41, middle half 3:12-3:59 (201 tracks). Release ids, strands and tempo folds in data/catalogue_references.json; reproduce with `python3 tools/catalogue_stats.py albums latinpop`.
- **M2** Strand measurements (2026-11-25; `tools/refcurve.py catalogue` and `tools/catalogue_stats.py tag`): the M1 albums by strand plus the tag `reggaeton` 2004-2014 (257 tracks) and 2015-2021 (262); Latin trap by artist (100 tracks, mostly 2016-2021); the tags `salsa`, `cumbia`, `merengue` 2005-2021 (473, pooled as "tropical"); the tag `bachata` 1995-2021 (90); regional Mexican by artist (75 tracks, mostly 2000-2019, 8% lossless). Corridos tumbados have no open data (AcousticBrainz stopped in 2022). Dynamic complexity is Essentia's average absolute deviation of the loudness from the track's global level, in dB (`lowlevel.dynamic_complexity`). No true peak, PLR, LRA or width, and nothing after 2021-2022.
- **M3** Era assessment of the master target (2026-11-25): AcousticBrainz Bark bands, medians relative to each track's 510 Hz-2 kHz level, for the tags `latin pop`, `bachata`, `bolero`, `latin` (1,932 tracks 1995-2021) and the M1 albums; the fits `latinpop_ref` (24 albums), `latinpop_dark`, `latinpop_bright`, `latinpop_urbano` and `latinpop_mexicano`, made with `tools/refcurve.py`; curve, n, spread and validation in engine/targets.json and engine/genres.json.
- **M4** The engine's master test (`examples/latinpop-test.json`, 2026-11-24): 8 bars of bachata, mastered on the old borrowed curve: -11.0 LUFS, -1.07 dBTP, PLR 10.0, EQ at its limits at 100-200 Hz and 31-40 Hz; a bass down to E1/F1 put 40 Hz 7.8 dB over the curve.
- **M5** The first Latin pop track (session 014, "Lo que no supe decir", a bolero-bachata reading at 84 bpm) and its remix pass: a phrase crossed out with two dead strokes as the motif; the smallest last chorus had to be the clearest; instruments moved off soft-consonant beats; a pitched `tom` as bongó read as an 808 "boing" and a `shaker` as a block of 4-11 kHz noise; `acguitar`'s hole at 250-315 Hz, deepened by carving; the master 5.5-6 dB under the album median at 5.3-12 kHz, `latinpop_dark` 5-7 dB closer on top than the other targets; the key detector read D major as G♭ minor.
- **M6** Lead level, measured 2026-12-01 on the published first Latin pop track: the requinto at -1.3 LU against the rest, -0.8 in the mambos it leads alone; the old hand-tuned +1 to +3 read +4.2 LU higher K-weighted.
- **M7** Instrument observations from other sessions: `acguitar` as a nylon guitar good (session 010); low `strings` read as a synth pad (session 012); sampled and modelled acoustic instruments barely follow velocity (sessions 015, 018).
- **M8** Dynamic complexity against loudness range on Spectre's own masters: r 0.44, a loose proxy.
