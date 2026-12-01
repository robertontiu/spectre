# Ukrainian folk for trap (genre `ukrainian`)

Ukrainian traditional material as the foundation of a trap beat: a folk tune or a theme in a named regional idiom, folk instruments in the lead and in the band, and a half-time kit with an 808 around them. Converted to v2 on 2026-11-30 from the v1 brief the v1 Ukrainian brief (its session: 005 (140 bpm half-time, E Ukrainian Dorian, 3:01, -10.5 LUFS, `--genre hiphop`)). Conventions: [docs/steps/README.md](../../steps/README.md); spec: [docs/V2.md](../../V2.md).

## Index

| File | What |
|---|---|
| [workflow.md](workflow.md) | the verified step order, loop-backs, where the bass lives, the tie-breaker, the manifest |
| [brief.md](brief.md), [melody.md](melody.md), [palette.md](palette.md), [harmony.md](harmony.md), [groove.md](groove.md), [form.md](form.md), [parts.md](parts.md), [performance.md](performance.md), [detail.md](detail.md), [mix.md](mix.md), [holistic.md](holistic.md), [master.md](master.md) | the genre config of each step, in workflow order |
| [review/](review/) | the reviewer doc of each step (only the `[judge]` rules, as goals) |

## Rules per step

| Step | [tool] | [judge] | [guide] | judge goals with the shared doc |
|---|---|---|---|---|
| brief | 2 | 3 | 4 | 9 |
| melody | 2 | 3 | 4 | 7 |
| palette | 3 | 2 | 3 | 5 |
| harmony | 2 | 1 | 2 | 5 |
| groove | 5 | 1 | 4 | 4 |
| form | 2 | 0 | 4 | 5 |
| parts | 2 | 2 | 2 | 6 |
| performance | 3 | 2 | 4 | 8 |
| detail | 1 | 1 | 2 | 5 |
| mix | 5 | 0 | 3 | 4 |
| holistic | 0 | 0 | 0 | 4 |
| master | 4 | 0 | 2 | 3 |

## Granularity basis

V2 2.3 makes a style its own genre when the research shows a different workflow or different measured targets.
- **Measured targets: thin.** The electro-folk set (n 23, 2014-2022) is within 3.5 dB of `hiphop_2015` in every band, so the default strand has **no** target of its own. The acoustic ethno-fusion set (`ua_dakhabrakha`, 48 tracks of one act) differs by 6-7.4 dB at 6.4-12 kHz, but it is a stop-gap and belongs to a strand whose workflow is not verified.
- **Workflow: partly.** Against hip hop's row the folk material comes first: supported for this scene, less firmly than for the other two ([workflow.md](workflow.md)). Against the Romanian and Latvian rows the order is the same.
- **Idiom.** Modes by region and layer, the textures that close to a unison, the kolomyika and the dumy, the instruments: its own, and they fill the step configs.
- **Honest reading:** by the letter of V2 2.3 this genre's separate standing rests on idiom and on a thin stop-gap target, not on a verified different workflow. It is kept as its own genre because V2 section 11 converts every existing genre and the idiom cannot be shared with another genre (genres are flat). Flagged in "Open issues" 2.

## What came from the v1 doc, and where it is

The v1 Ukrainian brief (with its research section on regions, layers, eras and the current practice) and its later research copy are retired; every musical fact is in a step doc:

| v1 section | Where it is now |
|---|---|
| The modern reference | brief.md (scenes); workflow.md; palette.md |
| Instruments (and their engine names) | palette.md (roles, stand-ins); this file (pool); performance.md (the white voice on instruments) |
| Modes and harmony | melody.md (modes by region and layer); harmony.md (with the correction on open fifths) |
| Rhythms | groove.md; melody.md (kolomyika, hopak); performance.md (dumy, laments) |
| For the anti-war statement (session 005) | brief.md (drifts, neutrality); groove.md, form.md (guides) |
| The dimensions; the shared core | brief.md (the subdivision); palette.md "Regions at a glance" (why the boundaries are where they are, singing by gender); melody.md (cadence, text metre, forms), parts.md, form.md (acceleration) |
| Per region; kobzar and lirnyk tradition | palette.md "Regions at a glance"; parts.md (textures), melody.md, performance.md (ornaments) |
| Timeline and scenes; current practice | brief.md (the scene table and the current-practice table); palette.md (stand-ins, gaps) |
| Mastering per subdivision | master.md; mix.md; the measurement table is below ("Catalogue measurements") |
| v1 mastering notes (Ukrainian sets), v1 lessons (session 005, remix pass) | master.md, mix.md; the guides of the step files |

Dropped in the fold: v1 engine names and procedure (instrument names of the v1 engine, `--genre` invocations), the voice and singing material (a Ukrainian singing voice, the voice licence limits, a male bass for Cossack songs, a sung lead; the white voice's character stays on the lead instrument), and session anecdotes that were not a rule's reason.

## What changed against v1, and why

- **Voices to instruments.** The v1 research is written around voices (singers, choirs, shouted couplets). Under V2 section 9 the lead is an instrument unless the prompt asks otherwise, so the vocal forms are carried as forms (call and answer, drone, upper line) and their voices as an opt-in ([performance.md](performance.md) "Lead modes"). Voice work was removed on 2026-12-01: Spectre makes instrumentals only.
- **Engine names to pool roles.** v1 maps each folk instrument to a v1 engine instrument; v2 casts from the genre pool, third-party first where the librarian found something acceptable (V2 8.2). The v1 names are kept in the pool table below.
- **"The engine synthesises every sound"** no longer holds for instruments (V2 8.1); it still holds for recordings of people and performances, which are never material ([palette.md](palette.md)).
- **The trap side is copied in, not referenced.** v1 called the beat side "a separate brief" (the v1 beat-craft notes, the v1 hip-hop brief). Genres are flat in v2 (V2 2.3), so the trap bounds this genre needs (tempo, backbeat, 808, form, EQ map, master) are stated in its own configs, seeded by copy.
- **The master configuration gets strands of its own.** v1 mastered these tracks through `--genre hiphop` (and the Romanian scenes through `--genre joc --strand ...`). The strand table in [master.md](master.md) collects the same settings under this genre; no value is changed. engine/genres.json `ukrainian` (2026-12-01) carries the table's strand names, each pointing to the genre and strand that masters it, so `studio.py master --genre ukrainian --strand <name>` and `master.settings_from_genre` read the names of master.md.
- **Stacked or parallel open fifths and fourths** are not the documented village texture (v1's own correction of 2026-11-25). [parts.md](parts.md) and [harmony.md](harmony.md) follow the correction.
- **The augmented second is regional** (Carpathian and duma colour), not "the most striking feature" of all Ukrainian folk music (v1's own qualification). The mode rule in [melody.md](melody.md) follows it.
- **The kolomyika as a drum grouping** (4+4+6 accents) is this config's application of a syllable count; the sources give no drum pattern. Marked [I] in [groove.md](groove.md).

## Instrument roles and pool candidates

The ranking is the librarian's ([docs/v2/instrument-research.md](../../v2/instrument-research.md) section 3; licences verified there). `engine/genres/ukrainian/pool.json` (librarian, 2026-12-01). Folk instruments with no acceptable third-party samples stay on own synthesis or declared stand-ins (the same report, section 4).

**What the pool plays** (`engine/genres/ukrainian/pool.json`, librarian 2026-12-01). Sampled where the candidate was rated positive (V2 8.4, by measurement or by hand with the reason; the numbers are each library's `bank.ratings` in `engine/third_party.json`), with the own synth as the fallback: . Own synths: `sopilka`, `violin`, `tsymbaly`, `bandura`, `kobza`, `trembita`, `lira`, `duda`, `accordion`, `kit`, `pluck`, `keys`, `pad`, `808`. Every weak, unmeasured or missing candidate is under the pool's `wanted` with its measured reason or the search. No role is sampled: the VCSL soprano recorder (sopilka), the button accordion, the FreePats bagpipe (duda) and jaw harp (drymba) and the VCSL frame drums were rated weak or could not be measured, and the VSCO solo violin negative; no clean-licence tsymbaly, bandura, trembita or lira exists. The table is the librarian's research ranking, from before the measurement.

| Role | Ranked candidates (librarian) | v1 engine name | Note |
|---|---|---|---|
| trap 808 and drums | `own_synth` | `808`, trap kits | |
| bandura, kobza | `own_synth` > `vcsl` > `etherealwinds_harp` | `cimbalom` (damp 0.5-0.8), `pluck`, bright `oud` | no bandura exists anywhere; a plucked psaltery or a folk harp is the nearest third-party stand-in |
| tsymbaly | `own_synth` > `musescore_general` | `cimbalom` (good) | |
| sopilka, floyara | `vcsl` > `freepats_misc` | `nai` (bright, chiffy) or `ney` | a recorder stands in; no overblown register, no telenka |
| trembita | `own_synth` | `trembita` | natural harmonics only |
| lira (hurdy-gurdy) | `own_synth` | `lira` (long notes as drones, `buzz` for the trompette) | |
| drymba (jew's harp) | `freepats_misc` | none (missing in v1) | |
| violin (skrypka) | `own_synth` > `vsco2ce` > `iowa_mis` | `fiddle`, `violin` | the synth's idiom is the lăutar one; a Hutsul-style bowing is missing |
| bayan, accordion | `freepats_accordion` > `musescore_general` | none (missing in v1) | |
| duda, koza (bagpipe) | `freepats_misc` | `dudas` approximates | |
| bubon (frame drum) | `vcsl` | `tom`, `darbuka` doum, shakers, claps | a buben with jingles is missing |
| basolia (three-string bass) | not ranked | `bass` | a part, where cast |

## Lead mode (V2 section 9)

Default: an instrument lead (sopilka or violin) that carries the white voice's character: straight, open, forward. `vocal_ready`: no lead; a guide melody in the documented upper-voice register. There is no `voice` mode (removed 2026-12-01 with voice work: Spectre makes instrumentals only). Details and sources: [performance.md](performance.md) "Lead modes".

## Open issues

1. **Closed 2026-12-01: no `voice` mode.** Voice work was dropped (Spectre makes instrumentals only); the white voice's character is carried by the sopilka or violin lead.
2. **Granularity:** the genre's separate standing is thin by V2 2.3 ("Granularity basis"). The `ethno_acoustic` strand has a stop-gap target and an unverified workflow. Decision for the owner.
3. **The workflow after Melody is inferred**, and Melody-first rests on descriptions of the scene, not on a producer's account ([workflow.md](workflow.md)).
4. **Missing instruments** (v1's list): a bandura of its own, a sopilka with its overblown register and the telenka, drymba, buben with jingles, accordion or bayan, duda, a Hutsul-style bowed fiddle; no hard, shouting or "white" voice, no male bass. The librarian ranks third-party candidates for sopilka (a recorder), drymba, bayan, duda and the frame drum (not yet evaluated by A/B).
5. **Thin regions:** Slobozhanshchyna, Boyko and Bukovina specifics; no tempo is given by any source read.
6. **Nothing measures 2023-2026**; the electro-folk and ethno sets are small and dominated by one or two acts; true peak, PLR, LRA and width are unmeasured.
7. **Hand-tuned bounds to calibrate:** the lead-level range, the ornament band, the mode-fit and cell-presence shares, the ritual-layer span, the PLR and LRA bounds.
8. **Wordless voices** (`vox2`, `choir`) as sound: **resolved** by the owner's decision of 2026-12-01 (V2 section 9): instruments (`vox: "instrument"`), allowed in every mode, never the lead. Sung words stay voice mode (opt-in).
9. **Sources the v1 doc cites that could not be reopened** are listed in [workflow.md](workflow.md) "Sources".

## Catalogue measurements

Per subdivision, the recordings of reference artists in the open catalogue (MusicBrainz artists joined to AcousticBrainz; `tools/refcurve.py catalogue`; measured 2026-11-25). Bark bands relative to 510 Hz-2 kHz; loudness estimated from ReplayGain (±1-2 dB). `ua_dakhabrakha` is in `engine/targets.json` since 2026-11-26 (a stop-gap); the other set is not a target. **The data is thin:** AcousticBrainz stops in 2022, few files are lossless (15-17%), and each set is dominated by one or two acts. The findings and settings are in [master.md](master.md).

| Subdivision (playback) | Set | n, years | Est. loudness (middle half) | Tonal balance against `hiphop_2015` | Use |
|---|---|---|---|---|---|
| Electro-folk and folk-pop for streaming and radio (Go_A, ONUKA, Alina Pash; Kalush has no data) | `ua_electrofolk` | 23, 2014-2022 | -9.9 LUFS (-10.3 to -8.8) | within 3.5 dB in every band, mean 1.3 dB; 2.7 dB less at 32-97 Hz, 2-3 dB less above 6 kHz | the default strand on `hiphop_2015` (the difference is within the spreads) |
| Acoustic ethno-fusion for stage and album (DakhaBrakha) | `ua_dakhabrakha` | 48, 2007-2021 | -11.8 LUFS (-13.2 to -10.3) | 2.4 dB less at 2-2.3 kHz, 6-7.4 dB less at 6.4-12 kHz, 3.7 dB less at 32-97 Hz; much brighter than `joc_taraf` above 9 kHz (+6 dB) | strand `ethno_acoustic` (stop-gap; -12 rounds the measured value, hand-tuned) |
| Village and archive recordings (expedition tapes, field recordings, the Bervy and Polyphony Project releases) | none measured | | | | no data: documents recorded for archives, often mono or few-channel; a "field recording" frame belongs to the arrangement |
| Soviet stage ensembles and their reissues | none measured | | | | no data |

Not measured by any source found: true peak (the house -1 dBTP; Spotify asks for -1, or -2 above -14 LUFS), PLR, LRA, stereo width and the low-end mono point (the catalogue has no stereo data).

## Research source list

The keys behind the v1 research (regions, layers, scenes, current practice, mastering), which the ids below cite through it:

- Music of Ukraine: https://en.wikipedia.org/wiki/Music_of_Ukraine
- Ukrainian Dorian scale: https://en.wikipedia.org/wiki/Ukrainian_Dorian_scale
- White voice: https://en.wikipedia.org/wiki/White_voice ; Ukrainian folk music (KU CREES): https://crees.ku.edu/ukrainefolksongs
- Folk instruments (Encyclopedia of Ukraine): https://www.encyclopediaofukraine.com/pages%5CF%5CO%5CFolkmusicalinstruments.htm
- Trembita and bandura (UkraineWorld): https://ukraineworld.org/articles/basics/ukraines-musical-heritage
- How Ukraine turned folk instruments into the future of music (Europavox): https://campus.europavox.com/en/news/how-ukraine-turned-folk-instruments-into-the-future-of-music/
- ONUKA: https://en.wikipedia.org/wiki/Onuka_(band) ; Go_A (WOMEX): https://www.womex.com/virtual/dark_independent/goa_1
- **Grove** Virko Baley and Sofia Hrytsa, "Ukraine", Grove Music Online, doi:10.1093/gmo/9781561592630.article.40470; part II "Traditional music" by Hrytsa (read from https://musc102.blogs.wesleyan.edu/files/2022/03/Virko-Baley-and-Sofia-Hrytsa_Ukraine_Grove-Music-Online.pdf)
- **Skaz** Marharyta Skazhenyk and Domenico Di Virgilio, "Types of folk polyphony in Ukrainian singing folklore", Philomusica on-line 23/1 (2024), 277-298, http://riviste.paviauniversitypress.it/index.php/phi/article/download/2333/2482 (after Murzyna 2016, Shevchuk 2019, Yefremov; expedition recordings of 1980-2010)
- **PodCorpus** "A Corpus of Ukrainian Folk Songs from Podillia" (1,310 songs, Vinnytsia and Khmelnytskyi regions, collected 1914-2018), https://journals.uio.no/dhnbpub/article/view/12305
- **UNESCO-C** "Cossack's songs of Dnipropetrovsk Region", UNESCO Urgent Safeguarding List, 2016 (bearers mostly in their 70s and 80s), https://ich.unesco.org/en/USL/cossack-s-songs-of-dnipropetrovsk-region-01194
- **Kobzar** https://en.wikipedia.org/wiki/Kobzar ("kobza and wheel lyre tradition" on UNESCO's Register of Good Safeguarding Practices, 2024)
- **WikiUFM** https://en.wikipedia.org/wiki/Ukrainian_folk_music (stage ensembles: Veryovka choir 1943, Podolianka 1938, Transcarpathian choir 1945, Bukovyna 1944, Verkhovyna 1946, Slavutych, Volyn; folk-pop bands Kobza, Smerichka; the revival's Dyke Pole, Bozhychi, Nina Matviyenko, Raisa Kyrychenko)
- **CREES** https://crees.ku.edu/ukrainefolksongs
- **EncUkr-Kol** Encyclopedia of Ukraine, "Kolomyika", https://www.encyclopediaofukraine.com/pages%5CK%5CO%5CKolomyikaIT.htm ; **Hutsulka** https://en.wikipedia.org/wiki/Hutsulka ; **Hutsuls** https://en.wikipedia.org/wiki/Hutsuls ; **Lemko** https://www.sciencegate.app/document/10.17223/18572685/65/15 (Lemko wedding song, Polish and Slovak neighbours)
- **Dakha** https://en.wikipedia.org/wiki/DakhaBrakha (2004; *Ptakh* 2025, the *Porcelain War* score 2024) ; **GoA** https://en.wikipedia.org/wiki/Go_A (2012) ; **Shum** https://en.wikipedia.org/wiki/Shum_(song) (2021) ; **ONUKA** https://en.wikipedia.org/wiki/Onuka_(band) ; **Kalush** https://en.wikipedia.org/wiki/Kalush_Orchestra ("Stefania", Eurovision 2022)
- **Europavox** https://campus.europavox.com/en/news/how-ukraine-turned-folk-instruments-into-the-future-of-music/ ; **ACL** A Closer Listen, "Ukrainian Field Notes LII" (2026-02-15; a broadcast built on Filaret Kolessa's expedition recordings), https://acloserlisten.com/2026/02/15/ukrainian-field-notes-lii/

## Sources

The ids that the step and review docs cite (`[R S3]`: the evidence tag, then the id). Tags as in [docs/steps/README.md](../../steps/README.md) "Evidence labels". The v1 documents named here were retired on 2026-12-01 when their knowledge was folded into this folder; they are in git history.

Where a row below names one of the retired shared v1 docs, its content now lives here: "the v1 lessons" (log, sessions, remix pass) in [docs/steps/SOURCES.md](../../steps/SOURCES.md) S3 ("Lessons across genres", "v1 session lessons") and S4 ("Remix pass"); "the v1 production" guide or notes in [docs/steps/SOURCES.md](../../steps/SOURCES.md) "Production research" (S9, S10, S17, S22, S23; its section 3 and checklist in [docs/agents/genre-research.md](../../agents/genre-research.md)); "the v1 mastering" guide or notes in [docs/agents/mastering.md](../../agents/mastering.md) (era targets in [docs/agents/genre-research.md](../../agents/genre-research.md)). The full v1 texts are in git history.

- **S1** [R] the v1 research "The dimensions", "Per region" (Skazhenyk & Di Virgilio 2024; Grove). Notes: "a brief names its region and its scene"
- **S2** [R] the v1 research "For the anti-war statement (session 005)", "Rhythms" (hopak)
- **S3** [R] the v1 lessons "Each genre has its own trap"
- **S4** [R] the v1 research "Instruments", "Current practice" (a pipe hook; bandura and tsymbaly as rhythm)
- **S5** [R] the v1 research "Timeline and scenes": "sound schools, never songs to copy"
- **S6** [R] the v1 research "Current practice". Notes: "a regional source song named and kept recognisable, not a generic mood"
- **S7** [R] engine/genres.json `trap`, `hiphop` (Mixgraph; Billboard; Chartmetric)
- **S8** [R] the v1 beat-craft notes 2, 6
- **S9** [R] the v1 lessons
- **S10** [R] sessions 004-006 ran 136-144 bpm and 2:43-3:01
- **S11** [V] Native Instruments
- **S12** [R] [master.md](master.md) strand table
- **S13** [R] the v1 production notes section 5, item 10
- **S14** [R] the v1 lessons "Folk-fusion genres need three things". Notes: "a warning against postcard use: the folk elements must carry the feeling, not decorate it"; "the folk elements must carry the feeling, not decorate it"
- **S15** [R] the v1 research "For the anti-war statement (session 005)", "Steppe south and Cossack song" (caution row), "Missing for this tradition" (licence flag)
- **S16** [R] the v1 lessons "The same instrument can tell opposite stories (004)"
- **S17** [R] the v1 lessons "A statement needs a dramaturgy (005)", "Two time feels as meaning (005)"
- **S18** [R] the v1 research, the modern reference section. Notes: "the folk material is the foundation, never decoration"; "the folk material is treated as the foundation, never as decoration"
- **S19** [V] workflow.md sources
- **S20** [R] the v1 lessons "Watch for groove that means the wrong thing (005)"
- **S21** [R] engine/genres.json `trap`, `hiphop`
- **S22** [R] the v1 production notes section 3
- **S23** [R] genres.json `trap`, `hiphop`
- **S24** [R] master.md
- **S25** [R] the v1 research "The shared core" (Grove)
- **S26** [R] the v1 research "The shared core"
- **S27** [R] the v1 research "The shared core" (Skazhenyk & Di Virgilio)
- **S28** [R] the v1 research "Modes and harmony", "Mode note across regions"
- **S29** [R] the v1 research "Per region", "Rhythms"
- **S30** [R] the v1 research "Rhythms"
- **S31** [V] RouteNote
- **S32** [R] [workflow.md](workflow.md)
- **S33** [R] the v1 research "Modes and harmony"
- **S34** [R] the v1 lessons "Shared modes"
- **S35** [R] the v1 research "Modes and harmony" (the qualification of 2026-11-25), "Mode note across regions" (Grove)
- **S36** [R] the v1 research "The shared core" (Skazhenyk & Di Virgilio 2024). Notes: "the cadence closes to one pitch"
- **S37** [V] Euromaidan Press
- **S38** [R] the v1 research, shared core
- **S39** [R] the v1 research. Notes: "folk instruments carry the weight in these mixes"
- **S40** [R] the v1 lessons sessions 011, 021
- **S41** [R] harmony.md of this genre
- **S42** [R] the v1 research "Per region", Polissia
- **S43** [R] the v1 beat-craft notes 3
- **S44** [R] the v1 beat-craft notes 2
- **S45** [R] the v1 research "The modern reference", "Current practice"
- **S46** [R] the v1 research "Current practice" (ONUKA)
- **S47** [R] the v1 research "Instruments"
- **S48** [R] the v1 research "Instruments", "Current practice"
- **S49** [R] the v1 lessons 005. Notes: "an even stomp on every quarter reads as an army"
- **S50** [R] the v1 research "For the anti-war statement", "Instruments" (the correction of 2026-11-25), "Mastering per subdivision"
- **S51** [R] the v1 research "Instruments", "Current practice", "Missing"
- **S52** [R] docs/v2/instrument-research.md sections 3-5
- **S53** [R] engine/eqmaps.json
- **S54** [R] the v1 lessons "The top end is where synthesized noise gives itself away" (measured culprits of sessions 004-006)
- **S55** [R] the v1 lessons session 006
- **S56** [R] an engine rumble on D1 (37 Hz) leaked into the sub band and was pumped by the master in session 006, and moved up an octave
- **S57** [R] the v1 engine-name tables mark every approximation
- **S58** [R] AGENTS.md rule 10
- **S59** [R] the v1 research "Current practice", last row where present
- **S60** [R] V2 8.2
- **S61** [R] engine/eqmaps.json `hiphop`
- **S62** [R] the v1 research, mastering section
- **S63** [R] eqmaps.json `hiphop`
- **S64** [R] the v1 lessons, measured on 004-006
- **S65** [R] the v1 research "Instruments" (correction), "Modes and harmony", "Per region"
- **S66** [R] the v1 research "Mode note across regions", "Steppe south and Cossack song"
- **S67** [R] the v1 lessons session 005, Mix
- **S68** [R] the v1 beat-craft notes 6
- **S69** [R] the v1 beat-craft notes 1
- **S70** [R] producer-workflow.md 5
- **S71** [R] the v1 lessons session 002
- **S72** [R] the v1 lessons remix pass. Notes: "leave a folk band's 150-400 Hz crowd to the arrangement"
- **S73** [R] the v1 research "Rhythms", "The shared core", "Per region"
- **S74** [R] the v1 beat-craft notes 1 (trap swing 50-52%; a snare 5-15 ms late reads laid back)
- **S75** [R] the v1 lessons sessions 005, 008 (human parts 20-30 ms behind)
- **S76** [R] engine/genres.json `hiphop` ("backbeat ... on 3 in half-time trap")
- **S77** [R] the v1 lessons 004. Notes: "a folk rhythm can carry the theme"
- **S78** [R] the v1 lessons session 005
- **S79** [R] the v1 lessons 006
- **S80** [R] the v1 research "Rhythms" (the hopak's reading)
- **S81** [R] the v1 lessons "Two time feels as meaning (005)"
- **S82** [R] the v1 beat-craft notes 1, 3
- **S83** [R] the v1 lessons session 004
- **S84** [R] the v1 production notes 4c
- **S85** [R] the v1 beat-craft notes 6: change something every 4-8 bars
- **S86** [R] the v1 lessons 005, 006
- **S87** [R] engine/genres.json `hiphop`
- **S88** [R] the v1 research "Per region", Carpathians
- **S89** [R] the v1 research "Rhythms", "Mastering per subdivision"
- **S90** [R] brief.md of this genre
- **S91** [R] the v1 lessons "A statement needs a dramaturgy (005)"
- **S92** [R] the v1 research "The shared core", "Rhythms" (hopak)
- **S93** [R] the v1 lessons sessions 003, 004, 006
- **S94** [R] the v1 lessons sessions 002, 003
- **S95** [R] genres.json `hiphop`
- **S96** [R] the v1 production notes 4b
- **S97** [R] the v1 lessons 002, 003
- **S98** [R] genres.json
- **S99** [R] the v1 research "Current practice", "Instruments"
- **S100** [R] the v1 research "Per region" (Skazhenyk & Di Virgilio 2024; Grove)
- **S101** [R] [harmony.md](harmony.md) of this genre
- **S102** [R] the v1 research, shared core and regional rows as listed above
- **S103** [R] the v1 research, as listed above
- **S104** [V] Native Instruments ("create a counter melody" as the step after the 808)
- **S105** [R] the v1 lessons session 006, remix pass
- **S106** [R] workflow.md
- **S107** [R] the v1 research (heterophony)
- **S108** [R] the v1 production notes section 6 (hand-tuned)
- **S109** [R] the v1 research "Per region" (Polissia, Podillia, Carpathians), "Kobzar and lirnyk tradition", "The shared core" (endings held: sourced for Polissia only)
- **S110** [R] the v1 research "Instruments" (white voice), "The shared core", "Per region" (Middle Dnipro), "Current practice", "Missing for this tradition"
- **S111** [R] docs/steps/performance.md
- **S112** [R] the v1 lessons sessions 005, 008
- **S113** [R] docs/steps/README.md
- **S114** [R] the v1 research, the free forms named above
- **S115** [R] the v1 research "The shared core", "Mastering per subdivision" (top end)
- **S116** [R] engine/instruments.py (v1 values)
- **S117** [R] the v1 lessons 005, 008
- **S118** [R] the v1 lessons session 005, engine fixes
- **S119** [R] the v1 beat-craft notes 2, 3, 7
- **S120** [R] the v1 lessons "The top end is where synthesized noise gives itself away". Notes: "rain, wind and breath under about 4-6 kHz"
- **S121** [R] MANUAL.md
- **S122** [R] engine/eqmaps.json `hiphop`, `return`
- **S123** [R] the v1 lessons session 001
- **S124** [R] the v1 hip-hop brief "Configuration", "Granularity" (iZotope 2024; Soundfly)
- **S125** [R] the v1 research "Mastering per subdivision"
- **S126** [R] hand-tuned reading there
- **S127** [R] the target per strand in [master.md](master.md)
- **S128** [R] the v1 lessons remix pass (the sidechain that listened to `kick` only)
- **S129** [M] no measurement of an instrumental folk lead's level exists: the range is converted from hand-tuned: the old figure, read by the earlier unweighted stem RMS, plus the difference between the two readings measured on the same renders (-8 to -2 LU then; +1.6 LU, median of the published sessions 004, 005 and 006)
- **S130** [R] the published hooks read -6.3 to -4.6 (004's fiddle) and -5.7 to -3.9 (006's choir lead)
- **S131** [R] the v1 mastering notes "Stereo width"
- **S132** [R] the v1 hip-hop brief
- **S133** [R] the v1 lessons remix pass (004 -1.1, 005 -1.4, 006 -0.9 LU)
- **S134** [R] the v1 production notes
- **S135** [R] converted from hand-tuned (sessions 004-006)
- **S136** [R] the v1 mastering notes
- **S137** [R] genres.json `hiphop`, strand `folkfusion`: the electro-folk set (n 23, 2014-2022, est. -9.9 LUFS) is within 3.5 dB of `hiphop_2015` in every band, so no separate target
- **S138** [R] the v1 mastering notes "Era targets"
- **S139** [R] the v1 hip-hop brief "Configuration"
- **S140** [R] the v1 mastering notes (Spotify asks for -1 dBTP)
- **S141** [R] the v1 hip-hop brief "Configuration" (Țînț & Drăgulin 2025; iZotope 2024)
- **S142** [R] sessions 004-006 measured 1.8-2.1 dB of laptop loss
- **S143** [R] width as in [mix.md](mix.md)
- **S144** [R] the v1 lessons remix pass ("make the remaster-only candidate first")
- **S145** [R] sessions 004-006
- **S146** [M] measured 2026-12-01: `listen --clarity` on the published versions of the three folk-trap tracks, peak sections: 004 (Romanian) 7.2-10.5 dB, 005 (Ukrainian) 7.4-13.7, 006 (Latvian) 5.0-6.4; the floor is the lowest approved reading (006 hook2, 5.0), above the 4.5 dB heard as a fault (the v1 lessons, remix pass); one track per genre, so the three genres share one value

Full citations, as the step docs listed them:

*brief.md*

- [R] the v1 Ukrainian brief, carried whole in the v1 research; the v1 lessons "Across genres" and sessions 004-006; engine/genres.json `trap`, `hiphop`; the v1 beat-craft notes 2, 6.
- [V] Native Instruments, "How to make a trap beat": https://www.native-instruments.com/blogs/blog/how-to-make-a-trap-beat (tempo range; the step order).

*detail.md*

- [R] the v1 Ukrainian brief in the v1 research; the v1 lessons sessions 002-006; the v1 beat-craft notes 7.

*form.md*

- [R] the v1 Ukrainian brief in the v1 research; the v1 beat-craft notes 6, 7; the v1 lessons sessions 002-006, 010, the remix pass; engine/genres.json `hiphop`.

*groove.md*

- [R] the v1 Ukrainian brief in the v1 research; the v1 beat-craft notes 1-3; the v1 lessons sessions 002, 004-006, the remix pass; engine/genres.json `trap`, `hiphop`; docs/v2/producer-workflow.md 5.
- [V] Native Instruments, "How to make a trap beat": https://www.native-instruments.com/blogs/blog/how-to-make-a-trap-beat

*harmony.md*

- [R] the v1 Ukrainian brief in the v1 research; the v1 lessons sessions 005, 006, 011; docs/steps/harmony.md R17-R19.
- [V] RouteNote and Native Instruments (URLs in [workflow.md](workflow.md)).

*master.md*

- [R] the v1 Ukrainian brief in the v1 research (its mastering section, measured 2026-11-25); the v1 mastering notes "Era targets" and the target tables; engine/genres.json `trap`, `hiphop`, `joc`; engine/targets.json; the v1 hip-hop brief "Configuration"; the v1 lessons sessions 004-006 and the remix pass.

*melody.md*

- [R] the v1 Ukrainian brief in the v1 research; the v1 lessons sessions 004-006, 011, 021 and "Shared modes".
- [V] RouteNote, "How to make trap melodies": https://create.routenote.com/blog/how-to-make-trap-melodies/ (minor scales; simple, repetitive structures).
- [V] Euromaidan Press, "Beyond Go_A: a playlist and guide to modern Ukrainian folk music" (2021-07-08): https://euromaidanpress.com/2021/07/08/beyond-go_a-a-playlist-and-guide-to-modern-ukrainian-folk-music/

*mix.md*

- [R] the v1 Ukrainian brief in the v1 research; engine/eqmaps.json `hiphop`; engine/genres.json `hiphop`; the v1 hip-hop brief "Configuration"; the v1 mastering notes "Stereo width"; the v1 lessons sessions 001, 004-006 and the remix pass.

*palette.md*

- [R] the v1 Ukrainian brief in the v1 research; docs/v2/instrument-research.md; engine/eqmaps.json `hiphop`; the v1 beat-craft notes 2, 3, 5; the v1 lessons sessions 004-006 and the remix pass.

*parts.md*

- [R] the v1 Ukrainian brief in the v1 research; the v1 lessons session 006 and the remix pass.
- [V] Native Instruments, "How to make a trap beat" (URL in [workflow.md](workflow.md)).

*performance.md*

- [R] the v1 Ukrainian brief in the v1 research; the v1 lessons sessions 004-006, 008, 021; engine/instruments.py (vibrato values of the v1 wind and fiddle models).
