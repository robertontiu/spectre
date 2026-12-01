# Romanian folk for trap (genre `romanian`)

Romanian traditional material as the foundation of a trap beat: a folk tune or a theme in a named regional idiom, folk instruments in the lead and in the band, and a half-time kit with an 808 around them. Converted to v2 on 2026-11-30 from the v1 Romanian brief (its session: 004 "Tura" (144 bpm half-time, E "Romanian minor", 2:43, -10.5 LUFS, `--genre hiphop`)); the v1 research was folded into the step docs on 2026-12-01 and retired (in git history). Conventions: [docs/steps/README.md](../../steps/README.md); spec: [docs/V2.md](../../V2.md).

## Index

| File | What |
|---|---|
| [workflow.md](workflow.md) | the verified step order, loop-backs, where the bass lives, the tie-breaker, the manifest |
| [brief.md](brief.md), [melody.md](melody.md), [palette.md](palette.md), [harmony.md](harmony.md), [groove.md](groove.md), [form.md](form.md), [parts.md](parts.md), [performance.md](performance.md), [detail.md](detail.md), [mix.md](mix.md), [holistic.md](holistic.md), [master.md](master.md) | the genre config of each step, in workflow order |
| [review/](review/) | the reviewer doc of each step (only the `[judge]` rules, as goals) |
| [anthem.md](anthem.md) | the national anthem as a given tune: verified melody, engine blocks, law, sources (the v1 section, carried whole) |

## Rules per step

| Step | [tool] | [judge] | [guide] | judge goals with the shared doc |
|---|---|---|---|---|
| brief | 2 | 3 | 5 | 9 |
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
- **Measured targets: yes.** Romanian fusion records have their own measured curve: `ro_fusion` (138 tracks, 6 artists, 1997-2022) matches `hiphop_2015` within 2 dB from 160 Hz up but carries 1.5-8.5 dB less at 31.5-80 Hz, at an estimated -10.9 LUFS; the acoustic scenes measure far apart from it (taraf: [master.md](master.md); the fanfare: the genre `fanfare`; the Transylvanian string band: the genre `transylvania_strings`).
- **Workflow: partly.** Against hip hop's row (`B → Loop[P+H+M] ⇄ G → ...`) the folk material comes first and is found, not invented in the loop: verified for this scene ([workflow.md](workflow.md)). Against the Latvian and Ukrainian rows the order is the same; this genre adds the X → M loop-back.
- **Idiom.** Its modes, aksak cells, band roles and ornament practice are its own and fill the step configs.
- **What does not belong here.** The acoustic Muntenian taraf dance is the genre `joc_tiganesc`. The Moldavian brass band is the genre `fanfare` (split out on 2026-12-01). The Transylvanian village string band (violin, contră, bowed bass) is the genre `transylvania_strings` (split out on 2026-12-01). The scenes that remain as master strands only are listed in "Open issues" 2.

## What came from the v1 doc, and where it is

The v1 Romanian brief (with its research section on regions, scenes and eras) and its later research copy are retired; every musical fact is in a step doc:

| v1 section | Where it is now |
|---|---|
| The reference: Subcarpați | brief.md ("The model of the default scene"); workflow.md (the scene's method) |
| Two layers of Romanian folk | melody.md (the doina shape), harmony.md, performance.md (free forms) |
| Instruments (and their engine names) | palette.md (roles, stand-ins); this file (pool) |
| Rhythms | groove.md (with the geampara correction) |
| Scales and modes | melody.md (with the regional correction) |
| For the hustle (session 004) | brief.md (drifts); groove.md, form.md, performance.md (guides) |
| The two dimensions; the shared core | brief.md (the subdivision, "What every subdivision keeps", the scene table); melody.md, parts.md, performance.md, form.md |
| Regions; scenes and eras | palette.md "Regions at a glance"; brief.md (scenes); harmony.md, parts.md, melody.md, performance.md (borrowed vocal styles) |
| Rhythm cells per subdivision | groove.md (the whole table) |
| Mastering by subdivision | master.md (every setting and finding); mix.md; the full measurement table is below ("Catalogue measurements") |
| Current practice (2023-2026) | brief.md (the current-practice table), palette.md (stand-ins, gaps) |
| Contradictions with the earlier briefs | melody.md (mode rule), groove.md (3-3-2), master.md; "What changed" below |
| Anthem: "Deșteaptă-te, române!" | anthem.md (whole); melody.md, brief.md, harmony.md, form.md (rules) |
| The voice-language profile | removed 2026-12-01 with voice work (in git history) |
| v1 mastering notes (Romanian sets), v1 lessons (sessions 004, 010, 011, 021, remix pass) | master.md, mix.md; the guides of the step files |

Dropped in the fold: v1 engine names and procedure (instrument names of the v1 engine, `--genre` invocations, the melodic-grid engine note), the voice and singing material (a Romanian singing voice, sung words, choirs as a lead; the vocal styles stay as styles an instrument borrows), and session anecdotes that were not a rule's reason.

## What changed against v1, and why

- **Voices to instruments.** The v1 research is written around voices (singers, choirs, shouted couplets). Under V2 section 9 the lead is an instrument unless the prompt asks otherwise, so the vocal forms are carried as forms (call and answer, drone, upper line) and their voices as an opt-in ([performance.md](performance.md) "Lead modes"). Voice work was removed on 2026-12-01: Spectre makes instrumentals only.
- **Engine names to pool roles.** v1 maps each folk instrument to a v1 engine instrument; v2 casts from the genre pool, third-party first where the librarian found something acceptable (V2 8.2). The v1 names are kept in the pool table below.
- **"The engine synthesises every sound"** no longer holds for instruments (V2 8.1); it still holds for recordings of people and performances, which are never material ([palette.md](palette.md)).
- **The trap side is copied in, not referenced.** v1 called the beat side "a separate brief" (the v1 beat-craft notes, the v1 hip-hop brief). Genres are flat in v2 (V2 2.3), so the trap bounds this genre needs (tempo, backbeat, 808, form, EQ map, master) are stated in its own configs, seeded by copy.
- **The master configuration gets strands of its own.** v1 mastered these tracks through `--genre hiphop` (and the Romanian scenes through `--genre joc --strand ...`). The strand table in [master.md](master.md) collects the same settings under this genre; no value is changed. engine/genres.json `romanian` (2026-12-01) carries the table's strand names, each pointing to the genre and strand that masters it, so `studio.py master --genre romanian --strand <name>` and `master.settings_from_genre` read the names of master.md.
- **Dorian #4 is not "the" Romanian scale.** The first v1 brief gave it as such; the granularity research corrected it (a Bihor, southern and lăutar trait). The mode rule in [melody.md](melody.md) follows the research.
- **3-3-2 is not geampara.** Geampara is short-short-long (2+2+3); 3-3-2 is named as a 4/4 approximation of an aksak feel ([groove.md](groove.md)).
- **"Percussion is essential"** holds for Muntenian, Moldavian and Maramureș bands and for wedding bands, not for the Transylvanian string trio ([palette.md](palette.md) "Nearest wrong sounds"; the trio itself is the genre `transylvania_strings`).

## Instrument roles and pool candidates

The ranking is the librarian's ([docs/v2/instrument-research.md](../../v2/instrument-research.md) section 3; licences verified there). `engine/genres/romanian/pool.json` (librarian, 2026-12-01). Folk instruments with no acceptable third-party samples stay on own synthesis or declared stand-ins (the same report, section 4).

**What the pool plays** (`engine/genres/romanian/pool.json`, librarian 2026-12-01). Sampled where the candidate was rated positive (V2 8.4, by measurement or by hand with the reason; the numbers are each library's `bank.ratings` in `engine/third_party.json`), with the own synth as the fallback: `brass` (`trumpet.vsco.open`), `double_bass` (`bass.upright.meatbass.pizz`), `darbuka` (`perc.darbuka.vcsl`). Own synths: `violin_lead`, `cimbalom`, `accordion`, `nai`, `fluier`, `cimpoi`, `cobza`, `clarinet`, `toba`, `kit`, `pluck`, `keys`, `pad`, `808`. Every weak, unmeasured or missing candidate is under the pool's `wanted` with its measured reason or the search. Against the ranking: the brass colour plays the VSCO 2 CE trumpet (`trumpet.vsco.open`, rated positive); the VSCO solo violin and the VCSL recorders (fluier) were rated negative, the button accordion, the VSCO clarinet and the FreePats bagpipe (cimpoi) weak; no clean-licence cimbalom or cobza exists. The table is the librarian's research ranking, from before the measurement.

| Role | Ranked candidates (librarian) | v1 engine name | Note |
|---|---|---|---|
| trap 808 and drums | `own_synth` | `808`, trap kits | no drum-machine sample set with a stated clean licence was found |
| violin lead | `own_synth` > `vsco2ce` > `iowa_mis` | `violin` (lăutar articulations), `fiddle` | keep the synth for leads (the samples have no legato, portamento or ornaments); samples for pizzicato and section work |
| țambal (cimbalom) | `own_synth` > `musescore_general` | `cimbalom` | no clean third-party cimbalom; the GM dulcimer is a weak stand-in |
| accordion | `freepats_accordion` > `musescore_general` | none (missing in v1) | |
| nai (pan flute) | `musescore_general` | `nai` (a setting of the generic wind model) | **gap:** see "Open issues" 1 |
| fluier, caval (pipes) | `vcsl` > `freepats_misc` | `ney` played low, `nai` with more breath | a recorder stands in; no overtone flute (tilincă) |
| cobza | `own_synth` > `freepats_nylon` | `oud`, bright, damped | no cobza exists anywhere: a stand-in, to be declared |
| clarinet, taragot | `vsco2ce` > `iowa_mis` > `freepats_misc` | none | a clarinet stands in for the taragot |
| double bass | `meatbass` > `vsco2ce` | none (`ebass`, `cello` approximate) | a part, where cast |
| fanfare brass | `vsco2ce` > `war_tuba` > `iowa_mis` | none | no true section recordings: build from solo samples. Brass as a colour in a fusion track; the brass band itself is the genre `fanfare` |
| tobă, dobă, darbuka | `own_synth` > `vcsl` > `freepats_world_perc` > `swirly_drums` | `tom`, `darbuka`, claps, stomps | |
| cimpoi (bagpipe) | not ranked for this genre (`freepats_misc` is ranked for the Latvian and Ukrainian bagpipes) | `dudas` as a stand-in | |
| contră, zongoră, bucium, an arranger keyboard | not ranked | `viola`, `acguitar`, none, `organ` / `polysynth` | missing as instruments (v1 list, below) |

## Lead mode (V2 section 9)

Default: an instrument lead, the folk violin first. `vocal_ready`: no lead; a guide melody. There is no `voice` mode (removed 2026-12-01 with voice work: Spectre makes instrumentals only); a song that the records sing is played by the violin, the nai or the clarinet. Details and sources: [performance.md](performance.md) "Lead modes".

## Open issues

1. **The nai has neither an acceptable sample nor an own synth.** The librarian found only the General MIDI pan-flute preset (MIT; `musescore_general`) and an amateur SF2 behind a login; and no dedicated own model exists: the engine's `nai` is a setting of the generic wind model it shares with `ney` (engine/instruments.py), which session 004 used. The nai is one of the tradition's lead instruments (the classic southern taraf, the folk orchestra). To do: build a nai model or find a clean sample set, and A/B it. Until then a nai line is a declared stand-in ([palette.md](palette.md)), and engine/genres/romanian/pool.json lists the nai under `wanted`. The engine's cimbalom synth (`cimbalom`) has never been ear-tested either; it is flagged in the pool, not judged.
2. **Scenes that are probably genres.** `fanfare` is a genre of its own since 2026-12-01 (the owner's decision) and is no longer a strand here. `transylvania_strings` is a genre of its own since 2026-12-01 as well (the owner's decision, "Split now"): its workflow, its kontra rhythms and its own reference list are there, and it is no longer a strand here. The taraf dance is `joc_tiganesc`. The strands `wedding_band`, `acoustic_unmeasured` and `urban_period` are still carried for their master settings only.
3. **`translate` for Romanian fusion: decided 0.3** (2026-12-01, hand-tuned; [master.md](master.md)): the measured curve is lighter below 80 Hz and has no dominant 808. engine/genres.json `hiphop.master_by_strand.ro_fusion` now carries it, as `joc`'s `fusion` strand did. Still unsourced: an A/B on laptop speakers would settle it.
4. **Aksak melodies fit the engine only approximately**: melodic notes sit on sixteenths of a four-beat bar; drum and chord patterns take any grid (v1's gap 10, still open).
5. **The workflow after Melody is inferred** ([workflow.md](workflow.md)).
6. **Missing instruments, ranked by how many subdivisions need them** (v1's list): accordion; clarinet, taragot, saxophone; brass; double bass; contră; zongoră; pipes and bucium; an arranger keyboard; a Romanian singing voice and shouted couplets; aksak melodic grids. The librarian now ranks third-party candidates for accordion, clarinet, double bass and brass (not yet evaluated by A/B); the rest are open.
7. **Nothing measures 2023-2026** (AcousticBrainz ends in 2022); true peak, PLR, LRA and width are unmeasured for every Romanian set.
8. **Hand-tuned bounds to calibrate:** the lead-level range, the ornament band, the mode-fit and cell-presence shares, the PLR and LRA bounds.
9. **Shouts and wordless voices** (strigături as a rhythmic layer; `vox2`): **resolved** by the owner's decision of 2026-12-01 (V2 section 9): wordless shouts and voices are instruments (`vox: "instrument"`), allowed in every mode and never the lead; sung words were removed with voice work the same day.
10. **The manea (kyuchek) pattern** was not found in a source (v1's gap, still open).


## Catalogue measurements

Per scene, the recordings of reference artists in the open catalogue (MusicBrainz artist credits joined to AcousticBrainz low-level data, CC0; `tools/refcurve.py catalogue`; measured 2026-11-25). Loudness is estimated from ReplayGain (LUFS ≈ -23.7 - RG, ±1-2 dB); "dyn. complexity" is Essentia's `dynamic_complexity` (a rough stand-in for loudness range, not LRA); spectra are Bark bands in dB relative to 510 Hz-2 kHz. AcousticBrainz is mono, has no true peak and ends in 2022. Artist sets were checked by hand and passed as MusicBrainz ids. The taraf row reproduces the `joc_taraf` measurement (within 0.8 dB in every band) and the fanfare row the Fanfare Ciocărlia set (within 0.4 dB). Tempo estimates had scene medians of 115-129 bpm with wide middle halves and do not separate the scenes. The findings and settings are in [master.md](master.md).

| Scene (artists) | n | Release years | Est. loudness, median (middle half) | Dyn. complexity | Length, median | 32-97 Hz | 140-183 Hz | 5.3-6.4 kHz | 7.7-9.5 kHz | 12-15.5 kHz |
|---|---|---|---|---|---|---|---|---|---|---|
| Village taraf, Muntenia (Taraf de Haïdouks) | 103 | 1993-2015 | -13.1 (-15.5 to -12.1) | 3.7 | 4:35 | +7.8 | +2.6 | -12.2 | -16.9 | -20.7 |
| Fanfare, Moldavia (Fanfare Ciocărlia) | 105 | 1997-2016 | -11.7 (-13.3 to -10.8) | 3.0 | 3:18 | +7.9 | +2.1 | -8.3 | -10.2 | -16.1 |
| Transylvanian string band, **proxy** (Muzsikás, Kálmán Balogh: Hungarian revival musicians playing Transylvanian village music) | 69 | 1986-2008 | -15.1 (-17.0 to -13.5) | 3.6 | 4:18 | +5.1 | -0.1 | -9.7 | -13.4 | -22.7 |
| Urban lăutărească and folk-orchestra soloists, period recordings (Maria Tănase, Romica Puceanu, Gabi Luncă, Toni Iordache, Fănică Luca, Dona Dumitru Siminică, Gheorghe Zamfir) | 56 | reissues 1980-2009 of mostly earlier recordings | -13.6 (-16.2 to -11.3) | 4.9 | 3:52 | +0.6 | -4.7 | -18.4 | -23.3 | -32.1 |
| Contemporary fusion (Subcarpați 19, Zdob și Zdub 29, Mahala Raï Banda 43, Shukar Collective 14, Balkan Taksim 5, Dirty Shirt 28) | 138 | 1997-2022 | -10.9 (-13.0 to -9.1) | 3.3 | 3:51 | +11.6 | +4.3 | -5.2 | -6.7 | -11.1 |
| Manele (Adrian Copilul Minune, Costi Ioniță, Nicolae Guță, Florin Salam, Sorinel Puștiu, Dan Armeancă) | **14** | 2001-2018 | -11.0 (-12.1 to -9.5) | 3.4 | 4:09 | +10.9 | +3.1 | -6.7 | -7.1 | -9.7 |
| Muzică populară, folk orchestra | **17** (12 of them one singer, Grigore Leșe) | 1997-2008 | -15.5 | 5.5 | 3:09 | not used | | | | |

The taraf row reproduces the existing `joc_taraf` measurement (the v1 joc brief "Era assessment": within 0.8 dB in every band shown; the refitted curve is identical to `joc_taraf`) and the fanfare row the Fanfare Ciocărlia column there (within 0.4 dB). Tempo estimates (AcousticBrainz, octave errors possible) have scene medians of 115-129 bpm with wide middle halves: **they don't separate the scenes**, so no tempo is taken from them.

Current-practice evidence: an INSCOP survey (November 2023, 1,100 respondents) found 47.3% listening to muzică populară (49.7% ten years earlier) and 21.6% to manele (14.2% in 2013); on Spotify, trap and manele were the most-streamed genres in Romania in 2023 [RFE]. Item 1: Subcarpați's *Valea Voltului* (2023), Argatu [RFE; SUB]. Item 2: the most-streamed song of 2023 was a manele-pop crossover [RFE; KAP; ROMM]. Item 3: Balkan Taksim, *Disko Telegraf* (2021), *Acide Balkanique* (recorded 2025) [BI]. Item 4: Zdob și Zdub with the Advahov Brothers, "Trenulețul", Eurovision 2022 [ZSZ; RI]. Item 5: one Moldavian area went from about a dozen brass bands to three since 1989 [SL31]. Item 6: Etno, Favorit TV, Hora TV [RFE; MUZP]. Item 7: "the art of playing the cobza", UNESCO 2025 (Romania and the Republic of Moldova) [RTM]. Item 8: the 2024-25 elections [BI]. Region facts: the accordion players Ilie Udilă, Vasile Pandelescu, Fărâmiță Lambru, Marcel Budală (Muntenia); Dumitru Fărcaș (Maramureș taragot); Petrică Pașca (Arad taragot); Constantin Gherghina (Oltenia trumpet); the mahala singers Romica Puceanu and Gabi Luncă.

## Research source list

The keys behind the v1 research (regions, scenes, current practice, mastering), which the ids below cite through it:

- Subcarpați: https://en.wikipedia.org/wiki/Subcarpa%C8%9Bi ; Europavox profile: https://www.europavox.com/bands/subcarpati
- Romanian traditional music: https://en.wikipedia.org/wiki/Romanian_traditional_music
- Doina: https://en.wikipedia.org/wiki/Doina
- Sârba: https://eliznik.org.uk/?p=1003 ; chain dances: https://eliznik.org.uk/traditions-in-romania/traditional-dance/chain-dances/
- Uneven (aksak) Romanian rhythms: https://folkdancefootnotes.org/dance/dance-information/romanian-dance-rhythms-uneven/
- Geamparale in 7/16 (Theodor Vasilescu): https://sfdh.us/encyclopedia/romanian_dance_and_music.html
- **RTM**: Wikipedia, "Romanian traditional music" (read 2026-11-25), sections "Regional stylistics and dialects" (the dialect table after Bartók and Brăiloiu), "Musical language", "Dance music", "Wedding music", "Folk musical instruments", "Professional tradition", "Contemporary situation": https://en.wikipedia.org/wiki/Romanian_traditional_music . It cites Brăiloiu 1931 (*Esquisse d'une méthode de folklore musical*), Tiberiu Alexandru (1956, 1975/1980), Kahane 2007 and the New Grove "Romania" article.
- **eliznik** (a long-running ethnographic site on Romanian traditions, citing Giurchescu, Marcu and Bartók; read 2026-11-25), all under https://eliznik.org.uk/traditions-in-romania/ : EZ-inst `traditional-music/taraf-ensembles/typical-instrumentation-by-region/`; EZ-taraf `traditional-music/taraf-ensembles/`; EZ-vio `traditional-music/violins/`; EZ-tam `traditional-music/tambal/`; EZ-brass `traditional-music/brass-and-fanfare/`; EZ-orch `traditional-music/folk-orchestras/`; EZ-acc `traditional-music/acordeon-accordion/`; EZ-plucked `traditional-music/plucked-strings/`; EZ-tar `traditional-music/reed-instruments/taragot/`; EZ-pipes `traditional-music/pipes/`; EZ-aksak `traditional-dance/chain-dances/danubian-asymmetric-rhythm-dances/`; EZ-geampara `.../danubian-asymmetric-rhythm-dances/geampara-dance/`; EZ-cadaneasca `.../danubian-asymmetric-rhythm-dances/cadaneasca-9-16-dance/`; EZ-hora `traditional-dance/chain-dances/hora/`; EZ-sarba `traditional-dance/chain-dances/sarba/`; EZ-brau `traditional-dance/chain-dances/braul/`; EZ-banatbrau `traditional-dance/chain-dances/braul/banat-braul/`; EZ-invart `traditional-dance/couple-dances/invartita-turning-dances/`; EZ-ardel `traditional-dance/couple-dances/ardeleana-couple-dance/`; EZ-banatcol `.../ardeleana-couple-dance/banat-plain-column-dances-duba-lenta-desca-etc/`; EZ-fec `traditional-dance/ceata-mens-group-dances/fecioreste-lads-dances/`; EZ-strig `traditional-dance/strigaturi-and-comanda/`.
- **MAR**: S. Rădulescu with J. Bouët, notes to *Romania: Festive Music from the Maramureş Region* (recorded 1992; UNESCO Collection of Traditional Music, Smithsonian Folkways UNES 08310, 2013, with "2012: Twenty Years Later"): https://folkways-media.si.edu/docs/folkways/artwork/UNES08310.pdf
- **ZONG**: Wikipedia, "Zongora": https://en.wikipedia.org/wiki/Zongora
- **MEZ**: Y. Kotansky, "Mezőségi táncok" (Folk Dance Federation of California, South): https://socalfolkdance.org/articles/mezosegi_tancok_kotansky.htm
- **BUZA**: notes to *Buza: Original Village Music from the Transylvanian Plain* (Fonó, New Patria series, 2011): https://fono.hu/en/webshop/termek/buza-eszak-mezosegi-nepzene/
- **MUZP**: Wikipedia, "Muzică populară": https://en.wikipedia.org/wiki/Muzic%C4%83_popular%C4%83
- **MANW**: Wikipedia, "Manele": https://en.wikipedia.org/wiki/Manele ; **ROMM**: RomArchive, "Manele": https://www.romarchive.eu/en/music/balkan/manele/ ; **ROMM-Salam**: RomArchive, "Florin Salam: manele vocal performance": https://www.romarchive.eu/en/music/balkan/florin-salam-manele-vocal-performance/ ; **KAP**: Kaput, "EM Guide: reflections on the past and the present of manele music in Romania": https://kaput-mag.com/stories_en/em-guide_reflections-on-the-past-and-the-present-of-manele-music-in-romania/
- **RFE**: S. Horșia, "Ce ascultă românii", Europa Liberă România, 31 December 2023 (INSCOP survey for News.ro, November 2023, 1,100 respondents; Spotify 2023; quotes from A. Șchiop and V. S. Cosma): https://romania.europalibera.org/a/ce-asculta-romanii-muciza-populara-manele/32725540.html
- **FCW**: Wikipedia, "Fanfare Ciocărlia": https://en.wikipedia.org/wiki/Fanfare_Cioc%C4%83rlia ; **SL31**: Songlines, review of *Peasant Brass Bands from Moldavia* (Ethnophonie, Collection of Traditional Musics 31): https://songlines.co.uk/review/collection-of-traditional-musics-31-peasant-brass-bands-from-moldavia
- **SUB**: Wikipedia, "Subcarpați" (its discography lists *Valea Voltului*, 2023, and a 2026 album not otherwise verified here): https://en.wikipedia.org/wiki/Subcarpa%C8%9Bi ; **ZSZ**: Wikipedia, "Zdob și Zdub": https://en.wikipedia.org/wiki/Zdob_%C8%99i_Zdub ; **RI**: Romania Insider on "Trenulețul": https://www.romania-insider.com/life/romanian-song-zdob-zdub-advahov-brothers-trenuletul-eurovision-2022
- **BI**: Balkan Insight, "Balkan Taksim: Romanian duo defending folk sounds against right-wing hijackers", 23 April 2025: https://balkaninsight.com/2025/04/23/balkan-taksim-romanian-duo-defending-folk-sounds-against-right-wing-hijackers/bi/
- **BEI** M. H. Beissinger, "Romani (Gypsy) Music-Making at Weddings in Post-Communist Romania", *Folklorica* 2007, https://journals.ku.edu/folklorica/article/view/3757
- **STO** V. A. Stoichiță, *Journal of Sonic Studies* (2024), https://researchcatalogue.net/view/2623369/2623376
- Cited by the sources above but not read here (their claims enter only through those sources): Bartók, *Rumanian Folk Music* (1967-75) and *Volksmusik der Rumänen von Maramureş* (1923); Garfias, "Survivals of Turkish characteristics in Romanian musica lautareasca", Yearbook for Traditional Music 13 (1981); Miller, *Instrumental Music in Maramureș, Romania: the Zongora and Violin* (1986); Beissinger, Rădulescu & Giurchescu (eds), *Manele in Romania* (2016).

## Sources

The ids that the step and review docs cite (`[R S3]`: the evidence tag, then the id). Tags as in [docs/steps/README.md](../../steps/README.md) "Evidence labels". The v1 documents named here were retired on 2026-12-01 when their knowledge was folded into this folder; they are in git history.

Where a row below names one of the retired shared v1 docs, its content now lives here: "the v1 lessons" (log, sessions, remix pass) in [docs/steps/SOURCES.md](../../steps/SOURCES.md) S3 ("Lessons across genres", "v1 session lessons") and S4 ("Remix pass"); "the v1 production" guide or notes in [docs/steps/SOURCES.md](../../steps/SOURCES.md) "Production research" (S9, S10, S17, S22, S23; its section 3 and checklist in [docs/agents/genre-research.md](../../agents/genre-research.md)); "the v1 mastering" guide or notes in [docs/agents/mastering.md](../../agents/mastering.md) (era targets in [docs/agents/genre-research.md](../../agents/genre-research.md)). The full v1 texts are in git history.

- **S1** [R] the v1 research "The two dimensions", "Regions", "Scenes and eras". Notes: "a brief names its region and its scene"
- **S2** [R] the v1 research "The shared core"
- **S3** [R] the v1 research, the modern reference section. Notes: "the folk material is the foundation, never decoration"; "the folk material is treated as the foundation, never as decoration"
- **S4** [R] the v1 lessons session 004
- **S5** [R] the v1 research "For the hustle (session 004)"
- **S6** [R] the v1 lessons "Each genre has its own trap", session 004
- **S7** [R] the v1 research "The shared core", Lead over a pulse
- **S8** [R] the v1 research "Current practice". Notes: "a regional source song named and kept recognisable, not a generic mood"
- **S9** [R] engine/genres.json `trap`, `hiphop` (Mixgraph; Billboard; Chartmetric)
- **S10** [R] the v1 beat-craft notes 2, 6
- **S11** [R] the v1 lessons
- **S12** [R] sessions 004-006 ran 136-144 bpm and 2:43-3:01
- **S13** [V] Native Instruments
- **S14** [R] [master.md](master.md) strand table
- **S15** [R] the v1 production notes section 5, item 10
- **S16** [R] the v1 lessons "Folk-fusion genres need three things". Notes: "a warning against postcard use: the folk elements must carry the feeling, not decorate it"; "the folk elements must carry the feeling, not decorate it"
- **S17** [R] the v1 research "Current practice" item 8 (Balkan Insight 2025)
- **S18** [R] anthem.md (Law 75/1994, HG 1157/2001)
- **S19** [R] the v1 lessons "The same instrument can tell opposite stories (004)"
- **S20** [R] the v1 lessons "A folk rhythm can carry the theme (004)"
- **S21** [V] workflow.md sources
- **S22** [R] the v1 lessons session 010
- **S23** [R] engine/genres.json `trap`, `hiphop`
- **S24** [R] the v1 production notes section 3
- **S25** [R] the v1 research "Timeline and scenes": "sound schools, never songs to copy"
- **S26** [R] genres.json `trap`, `hiphop`
- **S27** [R] master.md
- **S28** [R] the v1 research "The shared core", after Brăiloiu
- **S29** [R] the v1 research "Two layers", "Scales and modes"
- **S30** [R] the v1 research "The shared core", "Regions", "Contradictions with the earlier briefs"
- **S31** [V] RouteNote
- **S32** [R] [workflow.md](workflow.md)
- **S33** [R] the v1 research "The shared core", Modes
- **S34** [R] the v1 lessons "Shared modes"
- **S35** [R] the v1 research "Contradictions with the earlier briefs" (the #4 is not *the* Romanian scale), "Regions" dialect table (RTM, after Bartók and Brăiloiu)
- **S36** [R] anthem.md "What this means for a track", "Quote by phrase, not by bar"
- **S37** [R] the v1 lessons session 011
- **S38** [R] the v1 lessons 004. Notes: "a folk rhythm can carry the theme"
- **S39** [R] the v1 research "Rhythm cells per subdivision"
- **S40** [R] the v1 research "Rhythm cells"
- **S41** [R] the v1 lessons session 006 (engine fix: triplet notes as multiples of 4/3)
- **S42** [R] the v1 research, shared core
- **S43** [R] the v1 research. Notes: "folk instruments carry the weight in these mixes"
- **S44** [R] the Romanian language profile (voice/languages/ro.md, removed 2026-12-01 with voice work, in git history)
- **S45** [R] the v1 lessons sessions 011, 021
- **S46** [R] harmony.md of this genre
- **S47** [R] the v1 beat-craft notes 3
- **S48** [R] the v1 beat-craft notes 2
- **S49** [R] the v1 research "Rhythms", "The two dimensions" (EZ-tam, EZ-vio)
- **S50** [R] the v1 research "Instruments"
- **S51** [R] EZ-tam
- **S52** [R] the v1 lessons 005. Notes: "an even stomp on every quarter reads as an army"
- **S53** [R] the v1 research "Two layers"
- **S54** [R] the v1 lessons remix pass. Notes: "leave a folk band's 150-400 Hz crowd to the arrangement"
- **S55** [R] the v1 research "Scenes and eras", "Contradictions with the earlier briefs", "Mastering by subdivision"
- **S56** [R] the v1 research "Instruments", "Current practice", "Missing"
- **S57** [R] docs/v2/instrument-research.md sections 3-5
- **S58** [R] the v1 research "Regions" dialect table
- **S59** [R] engine/eqmaps.json
- **S60** [R] the v1 lessons "The top end is where synthesized noise gives itself away" (measured culprits of sessions 004-006)
- **S61** [R] the v1 lessons session 006
- **S62** [R] an engine rumble on D1 (37 Hz) leaked into the sub band and was pumped by the master in session 006, and moved up an octave
- **S63** [R] the v1 research "Instruments", "Current practice"
- **S64** [R] the v1 engine-name tables mark every approximation
- **S65** [R] AGENTS.md rule 10
- **S66** [R] "Mastering by subdivision" (Stoichiță 2024)
- **S67** [R] the v1 research "Current practice", last row where present
- **S68** [R] V2 8.2
- **S69** [R] engine/eqmaps.json `hiphop`
- **S70** [R] the v1 research, mastering section
- **S71** [R] eqmaps.json `hiphop`
- **S72** [R] the v1 lessons, measured on 004-006
- **S73** [R] the v1 research "Regions", Muntenia
- **S74** [R] the v1 research "Regions", "Scenes and eras"
- **S75** [R] anthem.md "Origin and status"
- **S76** [R] the v1 lessons session 005, Mix
- **S77** [R] the v1 beat-craft notes 6
- **S78** [R] the v1 beat-craft notes 1
- **S79** [R] producer-workflow.md 5
- **S80** [R] the v1 lessons session 002
- **S81** [R] the v1 research "Rhythms", "Regions", "The shared core"
- **S82** [R] the v1 beat-craft notes 1 (trap swing 50-52%; a snare 5-15 ms late reads laid back)
- **S83** [R] the v1 lessons sessions 005, 008 (human parts 20-30 ms behind)
- **S84** [R] engine/genres.json `hiphop` ("backbeat ... on 3 in half-time trap")
- **S85** [R] the v1 lessons session 005
- **S86** [R] the v1 lessons 006
- **S87** [R] the v1 research "Rhythm cells per subdivision" (the correction)
- **S88** [R] "Contradictions with the earlier briefs"
- **S89** [R] the v1 research "Rhythms"
- **S90** [R] the v1 beat-craft notes 1, 3
- **S91** [R] the v1 production notes 4c
- **S92** [R] the v1 beat-craft notes 6: change something every 4-8 bars
- **S93** [R] the v1 lessons 005, 006
- **S94** [R] engine/genres.json `hiphop`
- **S95** [R] brief.md of this genre
- **S96** [R] the v1 lessons sessions 003, 004, 006
- **S97** [R] the v1 lessons sessions 002, 003
- **S98** [R] genres.json `hiphop`
- **S99** [R] the v1 production notes 4b
- **S100** [R] the v1 lessons 002, 003
- **S101** [R] genres.json
- **S102** [R] the v1 research "The two dimensions", "Regions"
- **S103** [R] the v1 research "The shared core", "Scenes and eras"
- **S104** [R] the v1 research "The shared core", "Regions"
- **S105** [R] [harmony.md](harmony.md) of this genre
- **S106** [R] the v1 research, shared core and regional rows as listed above
- **S107** [R] the v1 research, as listed above
- **S108** [V] Native Instruments ("create a counter melody" as the step after the 808)
- **S109** [R] the v1 lessons session 006, remix pass
- **S110** [R] workflow.md
- **S111** [R] the v1 research (heterophony)
- **S112** [R] the v1 production notes section 6 (hand-tuned)
- **S113** [R] the v1 research "The shared core" (ornament is "an integral part of melodic development"), "Scales and modes", "Regions" (Oltenia, Maramureș), "Scenes and eras"
- **S114** [R] the v1 research "Regions", "Current practice"
- **S115** [R] the v1 lessons session 021
- **S116** [R] docs/steps/performance.md
- **S117** [R] the v1 lessons sessions 005, 008
- **S118** [R] docs/steps/README.md
- **S119** [R] the v1 research, the free forms named above
- **S120** [R] the v1 research "The shared core", Heterophony
- **S121** [R] the v1 research (shared core)
- **S122** [R] engine/instruments.py (v1 values)
- **S123** [R] the v1 lessons 005, 008
- **S124** [R] the v1 lessons session 005, engine fixes
- **S125** [R] the v1 beat-craft notes 2, 3, 7
- **S126** [R] the v1 lessons "The top end is where synthesized noise gives itself away". Notes: "rain, wind and breath under about 4-6 kHz"
- **S127** [R] MANUAL.md
- **S128** [R] the v1 lessons session 001
- **S129** [R] the v1 hip-hop brief "Configuration", "Granularity" (iZotope 2024; Soundfly)
- **S130** [R] the v1 research "Mastering by subdivision" (Stoichiță 2024)
- **S131** [R] the v1 research "Mastering by subdivision"
- **S132** [R] the target per strand in [master.md](master.md)
- **S133** [R] the v1 lessons remix pass (the sidechain that listened to `kick` only)
- **S134** [M] no measurement of an instrumental folk lead's level exists: the range is converted from hand-tuned: the old figure, read by the earlier unweighted stem RMS, plus the difference between the two readings measured on the same renders (-8 to -2 LU then; +1.6 LU, median of the published sessions 004, 005 and 006)
- **S135** [R] the published hooks read -6.3 to -4.6 (004's fiddle) and -5.7 to -3.9 (006's choir lead)
- **S136** [R] the v1 mastering notes "Stereo width"
- **S137** [R] the v1 hip-hop brief
- **S138** [R] the v1 lessons remix pass (004 -1.1, 005 -1.4, 006 -0.9 LU)
- **S139** [R] the v1 production notes
- **S140** [R] engine/eqmaps.json `hiphop`, `return`
- **S141** [R] converted from hand-tuned (sessions 004-006)
- **S142** [R] the v1 mastering notes
- **S143** [R] the v1 mastering notes "Era targets"
- **S144** [R] the v1 hip-hop brief "Configuration"
- **S145** [R] the v1 mastering notes (Spotify asks for -1 dBTP)
- **S146** [R] the v1 hip-hop brief "Configuration" (Țînț & Drăgulin 2025; iZotope 2024)
- **S147** [R] sessions 004-006 measured 1.8-2.1 dB of laptop loss
- **S148** [R] width as in [mix.md](mix.md)
- **S149** [R] the v1 lessons remix pass ("make the remaster-only candidate first")
- **S150** [R] sessions 004-006
- **S151** [M] measured 2026-12-01: `listen --clarity` on the published versions of the three folk-trap tracks, peak sections: 004 (Romanian) 7.2-10.5 dB, 005 (Ukrainian) 7.4-13.7, 006 (Latvian) 5.0-6.4; the floor is the lowest approved reading (006 hook2, 5.0), above the 4.5 dB heard as a fault (the v1 lessons, remix pass); one track per genre, so the three genres share one value

Full citations, as the step docs listed them:

*brief.md*

- [R] the v1 Romanian brief, carried whole in the v1 research; the v1 lessons "Across genres" and sessions 004-006; engine/genres.json `trap`, `hiphop`; the v1 beat-craft notes 2, 6.
- [V] Native Instruments, "How to make a trap beat": https://www.native-instruments.com/blogs/blog/how-to-make-a-trap-beat (tempo range; the step order).

*detail.md*

- [R] the v1 Romanian brief in the v1 research; the v1 lessons sessions 002-006; the v1 beat-craft notes 7.

*form.md*

- [R] the v1 Romanian brief in the v1 research; the v1 beat-craft notes 6, 7; the v1 lessons sessions 002-006, 010, the remix pass; engine/genres.json `hiphop`.

*groove.md*

- [R] the v1 Romanian brief in the v1 research; the v1 beat-craft notes 1-3; the v1 lessons sessions 002, 004-006, the remix pass; engine/genres.json `trap`, `hiphop`; docs/v2/producer-workflow.md 5.
- [V] Native Instruments, "How to make a trap beat": https://www.native-instruments.com/blogs/blog/how-to-make-a-trap-beat

*harmony.md*

- [R] the v1 Romanian brief in the v1 research; the v1 lessons sessions 005, 006, 011; docs/steps/harmony.md R17-R19.
- [V] RouteNote and Native Instruments (URLs in [workflow.md](workflow.md)).

*master.md*

- [R] the v1 Romanian brief in the v1 research (its mastering section, measured 2026-11-25); the v1 mastering notes "Era targets" and the target tables; engine/genres.json `trap`, `hiphop`, `joc`; engine/targets.json; the v1 hip-hop brief "Configuration"; the v1 lessons sessions 004-006 and the remix pass.

*melody.md*

- [R] the v1 Romanian brief in the v1 research and [anthem.md](anthem.md); the v1 lessons sessions 004-006, 011, 021 and "Shared modes".
- [V] RouteNote, "How to make trap melodies": https://create.routenote.com/blog/how-to-make-trap-melodies/ (minor scales; simple, repetitive structures).

*mix.md*

- [R] the v1 Romanian brief in the v1 research; engine/eqmaps.json `hiphop`; engine/genres.json `hiphop`; the v1 hip-hop brief "Configuration"; the v1 mastering notes "Stereo width"; the v1 lessons sessions 001, 004-006 and the remix pass.

*palette.md*

- [R] the v1 Romanian brief in the v1 research; docs/v2/instrument-research.md; engine/eqmaps.json `hiphop`; the v1 beat-craft notes 2, 3, 5; the v1 lessons sessions 004-006 and the remix pass.

*parts.md*

- [R] the v1 Romanian brief in the v1 research; the v1 lessons session 006 and the remix pass.
- [V] Native Instruments, "How to make a trap beat" (URL in [workflow.md](workflow.md)).

*performance.md*

- [R] the v1 Romanian brief in the v1 research; the v1 lessons sessions 004-006, 008, 021; engine/instruments.py (vibrato values of the v1 wind and fiddle models).
