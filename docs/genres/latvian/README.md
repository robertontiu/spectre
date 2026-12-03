# Latvian folk for trap (genre `latvian`)

Latvian traditional material as the foundation of a trap beat: a folk tune or a theme in a named regional idiom, folk instruments in the lead and in the band, and a half-time kit with an 808 around them. Converted to v2 on 2026-11-30 from the v1 brief the v1 Latvian brief (its session: 006 "Līdz rītam" (136 bpm half-time with a triplet sway, G Dorian, 2:52, -10.5 LUFS, `--genre hiphop`)). Conventions: [docs/steps/README.md](../../steps/README.md); spec: [docs/V2.md](../../V2.md).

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
| harmony | 2 | 1 | 3 | 5 |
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
- **Measured targets: thin.** The default strand masters on `hiphop_2015`. The band-led folk-pop set (`lv_folk_nometal`, 26 tracks of two acts, 4% lossless) is 4-5 dB darker above 6 kHz and 3.4 dB lighter at 32-97 Hz, but it is a stop-gap and belongs to a strand whose workflow is not verified.
- **Workflow: partly.** Against hip hop's row the folk song comes first, then the style, then the multipart texture, and only then the arrangement: verified for this scene from the group's own account ([workflow.md](workflow.md)). Against the Romanian and Ukrainian rows the order is the same; this genre names the texture in Harmony.
- **Idiom.** The daina, the recited style, call, repeat and drone, the half part, the kokle: its own, and they fill the step configs.
- **Honest reading:** by the letter of V2 2.3 this genre's separate standing rests on idiom, on one verified difference in order against hip hop, and on a thin stop-gap target. It is kept as its own genre because V2 section 11 converts every existing genre and the idiom cannot be shared (genres are flat). Flagged in "Open issues" 2.

## What came from the v1 doc, and where it is

The v1 Latvian brief (with its research section on regions, styles, eras and the current practice) and its later research copy are retired; every musical fact is in a step doc:

| v1 section | Where it is now |
|---|---|
| The tradition (dainas, drone singing, choirs) | melody.md (the daina); parts.md (the drone and the roles); brief.md (scenes: the choir nation) |
| Instruments (and their engine names) | palette.md (roles, stand-ins, regions); this file (pool) |
| Modes and rhythm | melody.md; groove.md |
| Revolution: the Singing Revolution | brief.md (drifts, neutrality); form.md (endurance) |
| The modern reference | brief.md (scenes); workflow.md |
| What session 006 learned | groove.md, palette.md, parts.md, mix.md, form.md, detail.md |
| The dimensions; the shared core | brief.md (the subdivision); palette.md "Regions at a glance" (why the boundaries are where they are); melody.md, parts.md, form.md |
| Per region; metre and mode across regions | palette.md "Regions at a glance"; parts.md (textures), harmony.md (drone types), melody.md, groove.md |
| Timeline and scenes; current practice | brief.md (the scene table and the current-practice table); palette.md (wrong sounds, gaps) |
| Mastering per subdivision | master.md; mix.md; the measurement table is below ("Catalogue measurements") |
| v1 mastering notes (Latvian set), v1 lessons (session 006, remix pass) | master.md, mix.md; the guides of the step files |

Dropped in the fold: v1 engine names and procedure (instrument names of the v1 engine, `--genre` invocations), the voice and singing material (a Latvian singing voice, the voice licence limits, a sung lead; the drone and group stay as wordless instruments), and session anecdotes that were not a rule's reason.

## What changed against v1, and why

- **Voices to instruments.** The v1 research is written around voices (singers, choirs, shouted couplets). Under V2 section 9 the lead is an instrument unless the prompt asks otherwise, so the vocal forms are carried as forms (call and answer, drone, upper line) and their voices as an opt-in ([performance.md](performance.md) "Lead modes"). Voice work was removed on 2026-12-01: Spectre makes instrumentals only.
- **Engine names to pool roles.** v1 maps each folk instrument to a v1 engine instrument; v2 casts from the genre pool, third-party first where the librarian found something acceptable (V2 8.2). The v1 names are kept in the pool table below.
- **"The engine synthesises every sound"** no longer holds for instruments (V2 8.1); it still holds for recordings of people and performances, which are never material ([palette.md](palette.md)).
- **The trap side is copied in, not referenced.** v1 called the beat side "a separate brief" (the v1 beat-craft notes, the v1 hip-hop brief). Genres are flat in v2 (V2 2.3), so the trap bounds this genre needs (tempo, backbeat, 808, form, EQ map, master) are stated in its own configs, seeded by copy.
- **The master configuration gets strands of its own.** v1 mastered these tracks through `--genre hiphop` (and the Romanian scenes through `--genre joc --strand ...`). The strand table in [master.md](master.md) collects the same settings under this genre; no value is changed. engine/genres.json `latvian` (2026-12-01) carries the table's strand names, each pointing to the genre and strand that masters it, so `studio.py master --genre latvian --strand <name>` and `master.settings_from_genre` read the names of master.md.
- **"Even metres only"** was qualified in v1 itself (free and shifting metres are documented): [melody.md](melody.md) and [groove.md](groove.md) carry the qualification.
- **The triplet sway** is a device of session 006, not a documented folk rhythm; [groove.md](groove.md) says so.
- **Harmony names the texture.** The scene builds the vocal harmonies before the arrangement, so the light Harmony step also names the drone type and texture for Parts ([workflow.md](workflow.md)).

## Instrument roles and pool candidates

The ranking is the librarian's ([docs/v2/instrument-research.md](../../v2/instrument-research.md) section 3; licences verified there). `engine/genres/latvian/pool.json` (librarian, 2026-12-01). Folk instruments with no acceptable third-party samples stay on own synthesis or declared stand-ins (the same report, section 4).

**What the pool plays** (`engine/genres/latvian/pool.json`, librarian 2026-12-01). Sampled where the candidate was rated positive (V2 8.4, by measurement or by hand with the reason; the numbers are each library's `bank.ratings` in `engine/third_party.json`), with the own synth as the fallback: . Own synths: `kokle`, `dudas`, `drone`, `stabule`, `violin`, `giga`, `taure`, `accordion`, `toba`, `kit`, `pluck`, `keys`, `pad`, `808`, `tridekšnis`. Every weak, unmeasured or missing candidate is under the pool's `wanted` with its measured reason or the search. No role is sampled: the FreePats bagpipe (dūdas), the button accordion, the FreePats jaw harp (vargans) and the VCSL frame drums were rated weak or could not be measured, and the VCSL recorders (stabule) negative; no clean-licence kokle exists. The table is the librarian's research ranking, from before the measurement.

| Role | Ranked candidates (librarian) | v1 engine name | Note |
|---|---|---|---|
| trap 808 and drums | `own_synth` | `808`, trap kits | |
| kokle | `own_synth` > `vcsl` > `etherealwinds_harp` | `kokle` (strums with `damped`; one type only) | no kokle sample exists; a plucked psaltery or folk harp is the nearest stand-in |
| dūdas (bagpipe) | `freepats_misc` > `musescore_general` | `dudas` (with `drone`) | |
| stabule (pipe) | `vcsl` > `freepats_misc` | `nai` or `ney` | a recorder stands in |
| violin | `own_synth` > `vsco2ce` > `iowa_mis` | `violin`, `fiddle` | |
| accordion (garmoška) | `freepats_accordion` > `musescore_general` | none (missing in v1) | |
| trīdeksnis | `own_synth` > `vcsl` | `tridksnis` | |
| frame drum (sietiņš, bubins), bungas | `vcsl` | `tom`, `toba` | tree-trunk drums are missing |
| taure, ganurags (horns) | not ranked | `trembita` (shorter, brighter) | a stand-in, to be declared |
| ģīga (bowed zither), vargans (jew's harp) | not ranked (`freepats_misc` is ranked for the Ukrainian jew's harp) | `fiddle` or `lira`; none | missing |
| drone and group as sound | not ranked (the choir role is `own_synth` elsewhere) | `choir`, `vox2` | wordless voices: see "Lead mode" and "Open issues" |

## Lead mode (V2 section 9)

Default: an instrument lead (kokle, stabule, dūdas), with the call, repeat and drone given to instruments. `vocal_ready`: no lead; the caller's line as the guide. There is no `voice` mode (removed 2026-12-01 with voice work: Spectre makes instrumentals only). Details and sources: [performance.md](performance.md) "Lead modes".

## Open issues

1. **Closed 2026-12-01: no `voice` mode.** Voice work was dropped (Spectre makes instrumentals only); the call, repeat and drone stay on instruments (and a wordless `vox2` or `choir` drone).
2. **Granularity:** the genre's separate standing is thin by V2 2.3 ("Granularity basis"). The `folkpop_band` strand has a stop-gap target and an unverified workflow. Decision for the owner.
3. **Wordless `choir` and `vox2` for the drone and the group:** v1 used them as the heart of session 006. **Resolved** by the owner's decision of 2026-12-01 (V2 section 9): a wordless synthesized voice is an instrument (`vox: "instrument"`), allowed in every mode and never the lead. The drone and the group may use them by default ([performance.md](performance.md) "Lead modes"; engine/genres/latvian/pool.json).
4. **The workflow after the texture is inferred** ([workflow.md](workflow.md)).
5. **Missing instruments** (v1's list): vargans, ģīga, stabule and shepherd's pipes as their own models, a short horn for taure and ganurags, bungas and tree-trunk drums, a second kokle type, accordion, mandolin, clarinet; no hard, penetrating high folk voice. The librarian ranks third-party candidates for dūdas, stabule (a recorder), accordion and the frame drum (not yet evaluated by A/B).
6. **Thin data:** Zemgale; the catalogue set (26 tracks, two acts, to 2020); shifting metres rest on liner notes. 5/8 and 7/8 bars are not native to the pattern bar.
7. **Nothing measures 2022-2026**; true peak, PLR, LRA and width are unmeasured.
8. **Hand-tuned bounds to calibrate:** the lead-level range, the ornament band, the melody span per style, the 315 Hz limit, the PLR and LRA bounds.

## Catalogue measurements

Per subdivision, the recordings of reference artists in the open catalogue (MusicBrainz artists joined to AcousticBrainz; `tools/refcurve.py catalogue`; measured 2026-11-25). Bark bands relative to 510 Hz-2 kHz; loudness estimated from ReplayGain (±1-2 dB). `lv_folk_nometal` is in `engine/targets.json` since 2026-11-26 (a stop-gap); the other set is not a target. **The data is thin:** AcousticBrainz stops in 2022 (the 2022-2026 folk-pop albums are not in it), 4-6% of the files are lossless, and two acts make the set. The findings and settings are in [master.md](master.md).

| Subdivision (playback) | Set | n, years | Est. loudness (middle half) | Tonal balance against `hiphop_2015` | Use |
|---|---|---|---|---|---|
| Folk-pop and ethno-trance bands for streaming and stage (Tautumeitas, Auļi; Iļģi, Saucējas, Laimas muzykanti, Raxtu Raxti, Suitu sievas and Laima Jansone were queried and have no data) | `lv_folk_nometal` | 26, 2005-2020 | -11.8 LUFS (-12.9 to -10.6) | 3.4 dB less at 32-97 Hz, about 2 dB less at 183-400 Hz, 4-5 dB less at 6-15 kHz; mid and presence within 0.6 dB at 0.7-5 kHz | strand `folkpop_band` (stop-gap) |
| The same with Skyforger (folk metal) | `lv_folkfusion_with_metal` | 80, 1998-2020 (54 Skyforger) | -10.1 LUFS (-11.6 to -9.1) | a metal balance (flat presence), not a folk one | never for a folk brief |
| Village recordings, choir and festival releases | none measured | | | | no data; choir releases are closer to caroling or chamber practice by kind, not by measurement (hand-tuned) |

Not measured: true peak, PLR, LRA, width, the low-end mono point. Auļi released an instrumental album in Dolby Atmos (2021): an immersive playback the engine does not make.

## Research source list

The keys behind the v1 research (regions, styles, scenes, current practice, mastering), which the ids below cite through it:

- Music of Latvia: https://en.wikipedia.org/wiki/Music_of_Latvia ; Kokle: https://en.wikipedia.org/wiki/Kokle ; Daina: https://www.wikiwand.com/en/Daina_(Latvia)
- Smithsonian Folklife 1998 (dainas, drone singing): https://folklife-media.si.edu/docs/festival/program-book-articles/FESTBK1998_21.pdf
- Latvian instruments overview: https://latviansonline.com/?p=1909 ; kokle and the folklore movement: https://kulturaskanons.lv/en/archive/kokles-un-koklesana/
- Singing Revolution: https://en.wikipedia.org/wiki/Singing_Revolution ; FPRI: https://www.fpri.org/article/2016/10/singing-revolution-past-present/ and https://www.fpri.org/article/2019/08/30-years-later-the-human-chain-that-unshackled-the-baltic-nations-still-matters/ ; UW (Šmidchens, The Power of Song): https://www.washington.edu/news/2014/01/30/when-songs-trumped-rifles-new-book-by-guntis-smidchens/ ; Baltic Peripeties: https://peripeties.uni-greifswald.de/?p=5056
- Skyforger: https://tvtropes.org/pmwiki/pmwiki.php/Music/Skyforger ; Tautumeitas: https://esns.nl/en/festival/artists/tautumeitas
- **Muk98** Valdis Muktupāvels, "Latvian Traditional Culture and Music", Smithsonian Folklife Festival 1998 program book, 66-71, https://folklife-media.si.edu/docs/festival/program-book-articles/FESTBK1998_21.pdf
- **Boiko25** Martin Boiko, "Techniques of melody formation and improvisation in Latvian recitatives", Journal of Ethnology and Folkloristics 19(1) (2025), 125-156, doi:10.2478/jef-2025-0007
- **Beitāne** Anda Beitāne, "The question of 'harmony' in a local multipart music practice: eastern Latvia as a field for terminological experimentation", Res Musica 8 (2016), 87-99, https://resmusica.ee/wp-content/uploads/2017/04/rm8_2016_87-99_Beitane.pdf (quotes Boiko 2000 and Boiko in New Grove 2001, Muktupāvels 2000)
- **Kanons-teik** Latvian Culture Canon, "Multipart Latvian singing" (Daina Gross), https://kulturaskanons.lv/en/archive/dziesmu-teiksana-vilceju-daudzbalsiba/
- **Kanons-drone** drone geography after the Culture Canon, as quoted in https://www.assoalchimie.it/varie/thelivingheritage/pages/traditions_in_latvia.htm (secondary; its footnote credits kulturaskanons.lv)
- **Kanons-rot** rotāšana, Culture Canon via the same page; **UNESCO-S** "Suiti cultural space", UNESCO Urgent Safeguarding List, 2009, https://ich.unesco.org/en/USL/suiti-cultural-space-00314 (a burdon festival every four years)
- **MFS495** Liner notes, *The Latvian Folk Ensemble of New York, Vol. 2* (Monitor MFS 495; notes by Ilze Šipsna-Rothrock), https://folkways-media.si.edu/docs/folkways/artwork/MON00495.pdf (an arranging ensemble, so weaker evidence for the metres)
- **Kokle** https://en.wikipedia.org/wiki/Kokle (types after Muktupāvels) ; **Dudas** https://en.wikipedia.org/wiki/D%C5%ABdas (Pēteris Šeflers recorded the Alsunga dūdas in the 1930s; reconstructed by Stalts, Muktupāvels, Jansons) ; **MusLV** https://en.wikipedia.org/wiki/Music_of_Latvia ; **Daina** https://en.wikipedia.org/wiki/Daina_(Latvia)
- **Tautumeitas** https://en.wikipedia.org/wiki/Tautumeitas ; **BurMan** https://en.wikipedia.org/wiki/Bur_man_laimi ; **Eurovoix** https://eurovoix.com/2025/05/02/latvia-tautumeitas-under-the-solar-spell/ and https://thateurovisionsite.com/2025/05/01/tautumeitas-zem-saules/ (producers Reinis Sējāns and Elvis Lintiņš; Eurovision 2025, 13th) ; **Auleja** https://lauska.lv/veikals/products/dziesmas-no-aulejas-cd/?lang=en and https://songlines.co.uk/review/songs-from-aulejas (Aulejas sievas, founded 1940) ; **Auli** https://en.wikipedia.org/wiki/Au%C4%BCi ; **Qobuz** https://www.qobuz.com/gb-en/interpreter/tautumeitas/3230251 (the "Kas dimd" club remix, 2024)
- Scenes named in the research: Skandinieki (the first folklore-movement group), Baltica '88, Iļģi, Rasa, Skyforger, Auļi (2003), Laima Jansone, Biruta Ozoliņa with DJ Monsta, Tautumeitas (2015; *Skrejceļš* 2022, *Zem saules* 2025).

## Sources

The ids that the step and review docs cite (`[R S3]`: the evidence tag, then the id). Tags as in [docs/steps/README.md](../../steps/README.md) "Evidence labels". The v1 documents named here were retired on 2026-12-01 when their knowledge was folded into this folder; they are in git history.

Where a row below names one of the retired shared v1 docs, its content now lives here: "the v1 lessons" (log, sessions, remix pass) in [docs/steps/SOURCES.md](../../steps/SOURCES.md) S3 ("Lessons across genres", "v1 session lessons") and S4 ("Remix pass"); "the v1 production" guide or notes in [docs/steps/SOURCES.md](../../steps/SOURCES.md) "Production research" (S9, S10, S17, S22, S23; its section 3 and checklist in [docs/agents/genre-research.md](../../agents/genre-research.md)); "the v1 mastering" guide or notes in [docs/agents/mastering.md](../../agents/mastering.md) (era targets in [docs/agents/genre-research.md](../../agents/genre-research.md)). The full v1 texts are in git history.

- **S1** [R] the v1 research "The dimensions", "Per region" (Muktupāvels 1998; Boiko 2025; Beitāne 2016). Notes: "a brief names its region and its scene"
- **S2** [R] the v1 research "Revolution: the Singing Revolution"
- **S3** [R] the v1 lessons session 006 (a jig, a marching kick and a pastoral kokle arpeggio were caught and fixed)
- **S4** [R] the v1 research "Instruments", "The shared core" (the kokle as the emblem)
- **S5** [R] the v1 research "Timeline and scenes": "sound schools, never songs to copy"
- **S6** [R] the v1 research "Per region", "Timeline and scenes"
- **S7** [R] the v1 research "Current practice". Notes: "a regional source song named and kept recognisable, not a generic mood"
- **S8** [R] engine/genres.json `trap`, `hiphop` (Mixgraph; Billboard; Chartmetric)
- **S9** [R] the v1 beat-craft notes 2, 6
- **S10** [R] the v1 lessons
- **S11** [R] sessions 004-006 ran 136-144 bpm and 2:43-3:01
- **S12** [V] Native Instruments
- **S13** [R] [master.md](master.md) strand table
- **S14** [R] the v1 production notes section 5, item 10
- **S15** [R] the v1 lessons "Folk-fusion genres need three things". Notes: "a warning against postcard use: the folk elements must carry the feeling, not decorate it"; "the folk elements must carry the feeling, not decorate it"
- **S16** [R] the v1 lessons "The same instrument can tell opposite stories (004)"
- **S17** [R] the v1 lessons "A folk song form can be the hook (006)", "Revolution doesn't have to be an attack (006)"
- **S18** [R] the v1 research, the modern reference section. Notes: "the folk material is the foundation, never decoration"; "the folk material is treated as the foundation, never as decoration"
- **S19** [V] workflow.md sources
- **S20** [R] the v1 lessons "Triplets sway, straight 8ths and quarters march (006)"
- **S21** [R] engine/genres.json `trap`, `hiphop`
- **S22** [R] the v1 production notes section 3
- **S23** [R] genres.json `trap`, `hiphop`
- **S24** [R] master.md
- **S25** [R] the v1 research "The shared core" (Muktupāvels; Boiko)
- **S26** [R] the v1 research "Modes and rhythm", "The shared core"
- **S27** [R] the v1 research "The dimensions"
- **S28** [R] the v1 research "Modes and rhythm"
- **S29** [R] the v1 research "Modes and rhythm", "Metre and mode across regions"
- **S30** [R] the v1 research "The shared core"
- **S31** [V] RouteNote
- **S32** [R] [workflow.md](workflow.md)
- **S33** [R] the v1 lessons "Shared modes"
- **S34** [R] the v1 research "Modes and rhythm" (MFS495; Beitāne 2016)
- **S35** [R] the v1 lessons session 006
- **S36** [R] the v1 research "Per region" (teikšana)
- **S37** [R] the v1 lessons 006
- **S38** [R] the v1 research, shared core
- **S39** [R] the v1 research. Notes: "folk instruments carry the weight in these mixes"
- **S40** [R] the v1 lessons sessions 011, 021
- **S41** [R] harmony.md of this genre
- **S42** [R] the v1 beat-craft notes 3
- **S43** [R] the v1 beat-craft notes 2
- **S44** [R] the v1 research "What session 006 learned"
- **S45** [R] the v1 research "Modes and rhythm", "What session 006 learned"
- **S46** [R] the v1 research "Per region"
- **S47** [R] the v1 research "What session 006 learned", "Timeline and scenes", "Mastering per subdivision", "Modes and rhythm"
- **S48** [R] the v1 research "Instruments", "Current practice", "Missing"
- **S49** [R] docs/v2/instrument-research.md sections 3-5
- **S50** [R] engine/eqmaps.json
- **S51** [R] the v1 lessons "The top end is where synthesized noise gives itself away" (measured culprits of sessions 004-006)
- **S52** [R] an engine rumble on D1 (37 Hz) leaked into the sub band and was pumped by the master in session 006, and moved up an octave
- **S53** [R] the v1 research "Instruments", "Current practice"
- **S54** [R] the v1 engine-name tables mark every approximation
- **S55** [R] AGENTS.md rule 10
- **S56** [R] the v1 research "What session 006 learned", "The shared core"
- **S57** [R] the v1 research "Current practice", last row where present
- **S58** [R] V2 8.2
- **S59** [R] engine/eqmaps.json `hiphop`
- **S60** [R] the v1 research, mastering section
- **S61** [R] eqmaps.json `hiphop`
- **S62** [R] the v1 lessons, measured on 004-006
- **S63** [R] the v1 research "Per region" (drone types)
- **S64** [R] the v1 lessons session 005, Mix
- **S65** [V] latvia.eu, "Tautumeitas: Latvia's Modern Folk Icons"
- **S66** [R] the v1 beat-craft notes 6
- **S67** [R] the v1 beat-craft notes 1
- **S68** [R] producer-workflow.md 5
- **S69** [R] the v1 lessons session 002
- **S70** [R] the v1 lessons remix pass. Notes: "leave a folk band's 150-400 Hz crowd to the arrangement"
- **S71** [R] the v1 research "Modes and rhythm", "What session 006 learned", "Metre and mode across regions"
- **S72** [R] the v1 beat-craft notes 1 (trap swing 50-52%; a snare 5-15 ms late reads laid back)
- **S73** [R] the v1 lessons sessions 005, 008 (human parts 20-30 ms behind)
- **S74** [R] engine/genres.json `hiphop` ("backbeat ... on 3 in half-time trap")
- **S75** [R] the v1 lessons 004. Notes: "a folk rhythm can carry the theme"
- **S76** [R] the v1 lessons session 005
- **S77** [R] the v1 lessons 005. Notes: "an even stomp on every quarter reads as an army"
- **S78** [R] the v1 beat-craft notes 1, 3
- **S79** [R] the v1 lessons session 004
- **S80** [R] the v1 production notes 4c
- **S81** [R] the v1 beat-craft notes 6: change something every 4-8 bars
- **S82** [R] the v1 lessons 005, 006
- **S83** [R] engine/genres.json `hiphop`
- **S84** [R] brief.md of this genre
- **S85** [R] the v1 lessons "Revolution doesn't have to be an attack (006)"
- **S86** [R] the v1 lessons sessions 003, 004, 006
- **S87** [R] the v1 lessons sessions 002, 003
- **S88** [R] genres.json `hiphop`
- **S89** [R] the v1 production notes 4b
- **S90** [R] the v1 lessons 002, 003
- **S91** [R] genres.json
- **S92** [R] the v1 research "Per region", "The shared core"
- **S93** [R] the v1 research "What session 006 learned", "Per region"
- **S94** [R] [harmony.md](harmony.md) of this genre
- **S95** [R] the v1 research, shared core and regional rows as listed above
- **S96** [R] the v1 research, as listed above
- **S97** [V] Native Instruments ("create a counter melody" as the step after the 808)
- **S98** [R] the v1 lessons session 006, remix pass
- **S99** [R] workflow.md
- **S100** [R] the v1 research (heterophony)
- **S101** [R] the v1 production notes section 6 (hand-tuned)
- **S102** [R] the v1 research "Per region" (drone vowel and timbre; the half part), "What session 006 learned", "The shared core" (kokle technique)
- **S103** [R] the v1 research "Per region", "Current practice", "Missing for this tradition"
- **S104** [R] docs/steps/performance.md
- **S105** [R] the v1 lessons sessions 005, 008
- **S106** [R] docs/steps/README.md
- **S107** [R] the v1 research, the free forms named above
- **S108** [R] the v1 research "Per region", Latgale
- **S109** [R] engine/instruments.py (v1 values)
- **S110** [R] the v1 lessons 005, 008
- **S111** [R] the v1 lessons session 005, engine fixes
- **S112** [R] the v1 beat-craft notes 2, 3, 7
- **S113** [R] the v1 lessons "The top end is where synthesized noise gives itself away". Notes: "rain, wind and breath under about 4-6 kHz"
- **S114** [R] MANUAL.md
- **S115** [R] engine/eqmaps.json `hiphop`, `return`
- **S116** [R] the v1 lessons session 001
- **S117** [R] the v1 hip-hop brief "Configuration", "Granularity" (iZotope 2024; Soundfly)
- **S118** [R] the v1 research "Mastering per subdivision"
- **S119** [R] the target per strand in [master.md](master.md)
- **S120** [R] the v1 lessons remix pass (the sidechain that listened to `kick` only)
- **S121** [M] no measurement of an instrumental folk lead's level exists: the range is converted from hand-tuned: the old figure, read by the earlier unweighted stem RMS, plus the difference between the two readings measured on the same renders (-8 to -2 LU then; +1.6 LU, median of the published sessions 004, 005 and 006)
- **S122** [R] the published hooks read -6.3 to -4.6 (004's fiddle) and -5.7 to -3.9 (006's choir lead)
- **S123** [R] the v1 mastering notes "Stereo width"
- **S124** [R] the v1 hip-hop brief
- **S125** [R] the v1 lessons remix pass (004 -1.1, 005 -1.4, 006 -0.9 LU)
- **S126** [R] the v1 production notes
- **S127** [R] converted from hand-tuned (sessions 004-006)
- **S128** [R] the v1 mastering notes
- **S129** [R] genres.json `hiphop`, strand `folkfusion`
- **S130** [R] the v1 mastering notes "Era targets"
- **S131** [R] the v1 hip-hop brief "Configuration"
- **S132** [R] the v1 mastering notes (Spotify asks for -1 dBTP)
- **S133** [R] the v1 hip-hop brief "Configuration" (Țînț & Drăgulin 2025; iZotope 2024)
- **S134** [R] sessions 004-006 measured 1.8-2.1 dB of laptop loss
- **S135** [R] width as in [mix.md](mix.md)
- **S136** [R] the v1 lessons remix pass ("make the remaster-only candidate first")
- **S137** [R] sessions 004-006
- **S138** [M] measured 2026-12-01: `listen --clarity` on the published versions of the three folk-trap tracks, peak sections: 004 (Romanian) 7.2-10.5 dB, 005 (Ukrainian) 7.4-13.7, 006 (Latvian) 5.0-6.4; the floor is the lowest approved reading (006 hook2, 5.0), above the 4.5 dB heard as a fault (the v1 lessons, remix pass); one track per genre, so the three genres share one value

Full citations, as the step docs listed them:

*brief.md*

- [R] the v1 Latvian brief, carried whole in the v1 research; the v1 lessons "Across genres" and sessions 004-006; engine/genres.json `trap`, `hiphop`; the v1 beat-craft notes 2, 6.
- [V] Native Instruments, "How to make a trap beat": https://www.native-instruments.com/blogs/blog/how-to-make-a-trap-beat (tempo range; the step order).

*detail.md*

- [R] the v1 Latvian brief in the v1 research; the v1 lessons sessions 002-006; the v1 beat-craft notes 7.

*form.md*

- [R] the v1 Latvian brief in the v1 research; the v1 beat-craft notes 6, 7; the v1 lessons sessions 002-006, 010, the remix pass; engine/genres.json `hiphop`.

*groove.md*

- [R] the v1 Latvian brief in the v1 research; the v1 beat-craft notes 1-3; the v1 lessons sessions 002, 004-006, the remix pass; engine/genres.json `trap`, `hiphop`; docs/v2/producer-workflow.md 5.
- [V] Native Instruments, "How to make a trap beat": https://www.native-instruments.com/blogs/blog/how-to-make-a-trap-beat

*harmony.md*

- [R] the v1 Latvian brief in the v1 research; the v1 lessons sessions 005, 006, 011; docs/steps/harmony.md R17-R19.
- [V] RouteNote and Native Instruments (URLs in [workflow.md](workflow.md)).

*master.md*

- [R] the v1 Latvian brief in the v1 research (its mastering section, measured 2026-11-25); the v1 mastering notes "Era targets" and the target tables; engine/genres.json `trap`, `hiphop`, `joc`; engine/targets.json; the v1 hip-hop brief "Configuration"; the v1 lessons sessions 004-006 and the remix pass.

*melody.md*

- [R] the v1 Latvian brief in the v1 research; the v1 lessons sessions 004-006, 011, 021 and "Shared modes".
- [V] RouteNote, "How to make trap melodies": https://create.routenote.com/blog/how-to-make-trap-melodies/ (minor scales; simple, repetitive structures).

*mix.md*

- [R] the v1 Latvian brief in the v1 research; engine/eqmaps.json `hiphop`; engine/genres.json `hiphop`; the v1 hip-hop brief "Configuration"; the v1 mastering notes "Stereo width"; the v1 lessons sessions 001, 004-006 and the remix pass.

*palette.md*

- [R] the v1 Latvian brief in the v1 research; docs/v2/instrument-research.md; engine/eqmaps.json `hiphop`; the v1 beat-craft notes 2, 3, 5; the v1 lessons sessions 004-006 and the remix pass.

*parts.md*

- [R] the v1 Latvian brief in the v1 research; the v1 lessons session 006 and the remix pass.
- [V] Native Instruments, "How to make a trap beat" (URL in [workflow.md](workflow.md)).

*performance.md*

- [R] the v1 Latvian brief in the v1 research; the v1 lessons sessions 004-006, 008, 021; engine/instruments.py (vibrato values of the v1 wind and fiddle models).
