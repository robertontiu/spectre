# Latvian folk for trap: reference (the v1 research, carried whole)

> **Voice work was dropped on 2026-12-01** (owner: "drop voice and voice support entirely, it is not good enough; we focus purely on instrumentals"). Spectre makes instrumentals only: the `singer` instrument, the DiffSinger voicebanks, the Whisper word checks and docs/voice/ no longer exist. Where this document describes singing, a sung lead or mixing a voice, it is kept as research history: the lead is an instrument, and a part the records sing is played by an instrument or, wordless, by `vox2`, `vox2choir` or `choir`.

This file is the body of the v1 genre brief `docs/LATVIAN.md`, **copied unchanged** on 2026-11-30 (only relative links were re-pointed) so that nothing sourced or measured is lost in the move to v2. The step configs in this folder distil it into rules and cite its sections by title. A step agent reads its step config and opens the sections of this file the config names. Nobody has to read it whole.

Superseded by v2, marked in the step configs and in [README.md](README.md) "What changed against v1", not edited here:
- **Voices.** The text is written around voices; under V2 section 9 a voice is used only when the prompt asks ([performance.md](performance.md) "Lead modes").
- **Engine names** (`fiddle`, `oud`, `cimbalom` ...) are the v1 engine's. The v2 pool is in [README.md](README.md) "Instrument roles and pool candidates".
- **Session notes** ("For the ...", "What session ... learned") are worked examples of one brief each, not defaults.
- **Master commands** (`--genre hiphop`, `--target ...`) are v1's; the strand table is in [master.md](master.md).
- Corrections the v1 text makes to itself (marked "Correction", "Qualified", "Contradictions") are followed by the step configs.

Labels inside this file are v1's: **[S]** a named source, **[M]** measured, **[H]** hand-tuned. Paths such as `docs/PRODUCTION.md` are relative to the repository root.

---

For sessions that build on Latvian traditional music. A vocabulary, not a rulebook. The producer may research further on the web.

## The tradition
- **Dainas**: the core of Latvian folk song. Very short texts (usually four lines) in trochaic or dactylic metre, with pre-Christian themes and legends. Krišjānis Barons collected about 300,000 texts and variants (Latvju dainas, 1894-1915). Melodies are short, repetitive, modal, often within a narrow range, and repeated many times.
- **Drone singing**: a lead singer sings a line, others repeat it, and a vocal drone is held underneath. A 16th-century writer described Livonian singing as "howling like wolves": the earliest record of the drone tradition, still practised today.
- **Choirs**: Latvia's choir tradition is very strong. The Song and Dance Festival brings tens of thousands of singers together every five years.

## Instruments (and their engine names)
- **Kokle**: box zither, "the singing tree", diatonic, with low strings used as drones. The best-known Latvian instrument; reborn in the folklore movement of the 1970s-80s → `kokle`
- **Dūdas**: bagpipe, played since about the 16th century, mostly in Kurzeme → `dudas` (with `drone`)
- **Trīdeksnis**: a staff hung with metal plates and rings, struck or shaken → `tridksnis`
- **Taure / ganurags**: birch-bark trumpet and shepherd's horn → `trembita` (shorter, brighter)
- **Stabule**: pipe → `nai` or `ney`
- **Ģīga** (bowed zither), fiddle → `fiddle` or `lira`
- **Bungas** (drum), **sietiņš / bubins** (tambourine), **vargans** (Jew's harp)
- Voices: `choir` for drone and group singing, open fifths, unison lines

## Modes and rhythm
- Mostly diatonic and modal: Dorian, Aeolian, Mixolydian and Ionian, often in a narrow range (a fourth or fifth), with a drone on the tonic or fifth. Archaic songs use 3-4 note cells. No augmented seconds (unlike the Balkan and Ukrainian material). *(Mostly right; archaic songs with a diminished fourth and later ones with an augmented fourth are documented [MFS495], and Latgale's homophonic singing "majorizes" modal tunes [Beitāne 2016].)*
- Short repeating phrases (two-bar melodies repeated many times) suit trap loops directly.
- Even metres (2/4, 3/4, 6/8). The trochaic text metre gives strong-weak downbeat accents. *Qualified (2026-11-25): the group (choir) sections of the old recited songs run in a loose 2/4 under the trochee, but the soloist's sections were sung in strict, loose or free metre (senza metro) [Boiko 2025], and sung songs with shifting metres (5/8, 5/4, 7/8, 2/4+3/4) are documented [MFS495]. See "Granularity".*

## Revolution: the Singing Revolution
The Baltic independence movement of 1987-1991 is known as the **Singing Revolution**: songs were the unifying symbol and the nonviolent weapon. Choirs at Soviet-era song festivals would add a familiar folk song after the official programme that became a song of resistance. On 23 August 1989 about two million people formed the **Baltic Way**, a human chain from Tallinn to Vilnius, singing. Folk ensembles took part in the mass rallies and the January 1991 barricades in Riga.
A revolution in Latvian terms can mean: the many against the machine, unarmed voices that refuse to stop singing, a chain of people that grows. It doesn't have to be violent. Nearest wrong feelings: rebellion (session 003: the hot street fight), rage (002), war (005), triumphal anthem, pastoral idyll ("blonde maidens dreamily strumming the kokle" is the cliché).

## The modern reference
Skyforger (Latvian folk/pagan metal: kokle, dūdas, birch trumpet and folk singing ensembles with heavy metal), Tautumeitas (six singers: Latvian folk melodies and lyrics with powerful harmonies over modern beats and production).

## What session 006 learned
- Suiti drone singing (caller, a "bender" repeating the same words, drone singers holding one tone) works as a trap hook as it is: let the chain grow each hook.
- 8th-note triplets in the hats and the trīdeksnis give the crowd's sway; the trīdeksnis jingles ring about 0.4 s above 5 kHz, so keep it off the snare (beat 1 only) or it glitters into a crash.
- Strike the kokle (low damped strings, open-fifth strums); arpeggios turn it into a pastoral postcard.
- Drone, voices and kokle all crowd 300-400 Hz; cut that band per source before mastering.
- The taure's climbing harmonics make a good call between sections.

## Sources
- Music of Latvia: https://en.wikipedia.org/wiki/Music_of_Latvia ; Kokle: https://en.wikipedia.org/wiki/Kokle ; Daina: https://www.wikiwand.com/en/Daina_(Latvia)
- Smithsonian Folklife 1998 (dainas, drone singing): https://folklife-media.si.edu/docs/festival/program-book-articles/FESTBK1998_21.pdf
- Latvian instruments overview: https://latviansonline.com/?p=1909 ; kokle and the folklore movement: https://kulturaskanons.lv/en/archive/kokles-un-koklesana/
- Singing Revolution: https://en.wikipedia.org/wiki/Singing_Revolution ; FPRI: https://www.fpri.org/article/2016/10/singing-revolution-past-present/ and https://www.fpri.org/article/2019/08/30-years-later-the-human-chain-that-unshackled-the-baltic-nations-still-matters/ ; UW (Šmidchens, The Power of Song): https://www.washington.edu/news/2014/01/30/when-songs-trumped-rifles-new-book-by-guntis-smidchens/ ; Baltic Peripeties: https://peripeties.uni-greifswald.de/?p=5056
- Skyforger: https://tvtropes.org/pmwiki/pmwiki.php/Music/Skyforger ; Tautumeitas: https://esns.nl/en/festival/artists/tautumeitas
- The sources of "Granularity" below are listed at its end.

## Granularity: regions, styles, eras and the current practice (researched 2026-11-25; docs/PRODUCTION.md section 5, item 10)
The folk side of this brief, split along the dimensions in which Latvian traditional music really varies. Source keys in [brackets] are listed at the end of this section; [H] marks a hand-tuned value. The trap side is a separate brief.

### The dimensions, and why the boundaries are where they are
1. **Region.** Latvia's historical lands developed apart after 1561: Kurzeme (Duchy of Courland), Vidzeme (Swedish, then Russian Livland) and Latgale (Polish-Lithuanian), mostly Lutheran except Catholic Latgale and a western Kurzeme enclave (the Suiti) [Muk98]. The musical boundary follows confession and isolation more than the map: "major differences in musical style and repertoire exist between Protestant Vidzeme and Kurzeme on the one hand and Catholic Latgale on the other"; traditional singing survived far better in Latgale and western Kurzeme, while Vidzeme and most of Kurzeme moved to "modern lyrical and other popular styles" [Muk98]. Drone singing is documented across Latvia "but mostly in the south", "almost never around the Gulf of Riga and the northern part of Kurzeme and Vidzeme" [Kanons-drone]. Functional-harmonic homophony lives "chiefly ... in the Catholic south-east, with a small 'island' ... in the south-west" (Boiko in New Grove, quoted in [Beitāne]). So the useful zones are: **south and south-west Kurzeme with the Suiti** (drone), **Latgale, north and north-east** (drone plus the high "half part"), **Latgale and Augšzeme/Sēlija in the south-east** (thirds, homophony), **Vidzeme and northern Kurzeme** (the later, lyrical and choral layer), **Zemgale** (thin data: recited songs are documented; nothing distinctive found).
2. **Style (inside every region): recited versus sung.** Jurjāns (1894) divided Latvian folk song into speech-like and song-like melodies; the recited style (text over melody, narrow range, a soloist plus a group repeat and drone) is "the dominant style of the older layer", the sung style is mostly solo with a range that can exceed an octave [Boiko25], [Muk98]. A brief that names a region should also name the style.
3. **Timeline and scene.** Village tradition; the song-festival choir nation (from 1873); the Soviet stage folklore (1940s-1980s); the folklore movement (late 1970s) and the Singing Revolution; post-folklore (1990s-2000s); the 2015-2026 folk-pop and electronic scene (below).

### The shared core
- **The daina:** a self-contained quatrain of two unrhymed couplets; each couplet or line usually repeated when sung; quatrains chained freely by the soloist, so singing can last for hours [Muk98]. **shared**
- **Text metre:** the dipodic trochee, with the dactylic tetrameter as the second standard metre [Boiko25]; trochee in most dainas [Daina]. Strong-weak pairs land on the musical beats in the group sections. **shared**
- **A soloist leads, a group answers:** at least one recognised soloist starts; the group repeats and/or drones [Muk98]. **shared** (texture varies)
- **Refrain songs and the calendar:** līgotnes with the "līgo" refrain for midsummer (Jāņi), rotāšana songs ending in "rotā", wedding antiphony (apdziedāšanās: two groups teasing each other in turn, improvising the words) [Muk98], [Kanons-rot]. **shared**
- **Narrow, modal, repetitive melodies** in the old layer (3-4 tones in the most archaic songs) [MFS495], [Boiko25]. **shared** in the old layer; the sung and later layers vary.
- **The kokle as the emblem**, diatonic with drone strings; strummed with the right index finger while the left hand damps strings [Kokle], [Muk98]. **shared** (the type varies by region)

### Per region: checkable elements
**South and south-west Kurzeme, the Suiti (Alsunga; Nīca and Bārta parishes)**
| element | value | shared/varies | source |
|---|---|---|---|
| texture | **teikšana**: the *teicēja* (leader) calls the verse; the *locītāja* repeats the same text, often lower; the *vilcējas* ("pullers") hold the drone | varies (the south-west and north Latgale) | [Kanons-teik], [MFS495] |
| entry of the repeat | after half of the quatrain the counter-singer repeats it while the drone sounds | varies | [Muk98] |
| drone vowel and timbre | "e" (as in "there") with a "sharp, intense voice" [Muk98]; "ē" then "ā", or "ī" then "o" [Kanons-teik]; the Suiti's **variable drone** on "ē-o" | varies | [Muk98], [Kanons-teik], [Kanons-drone] |
| drone types | the **bagpipe-type drone** (one held vowel, south-west and middle Kurzeme, south and north Latgale) and the **syllabic drone** (the drone singers say the words on one pitch; southern Vidzeme, Sēlija, Latgale) | varies | [Kanons-drone] |
| status | Suiti cultural space on UNESCO's Urgent Safeguarding list (2009); a burdon festival every four years | | [UNESCO-S], [Kanons-teik] |
| harmony | two- or three-part singing like western Lithuanian homophony is characteristic of south-west Kurzeme | varies | [Beitāne], after Muktupāvels 2000 |
| instruments | dūdas (one drone; played in Alsunga into the 20th century; Pēteris Šeflers recorded in the 1930s); small **Kurzeme kokle**: no "wing", ornate, 5-6 strings on the west coast and in Selonia, 7-9 in the Suiti area, held horizontally on the lap or laid on a table | varies | [Dudas], [Kokle] |
| ritual | in south-west Kurzeme a christening was followed by the ritual rocking of the baby with special songs | varies | [Muk98] |

**Latgale (the Catholic east; north, north-east and south-east)**
| element | value | shared/varies | source |
|---|---|---|---|
| preservation | traditional singing "preserved much better" than elsewhere; the funeral vigil singing (vakēšana) survives only here | varies | [Muk98] |
| texture, north | drone singing and the **"half part" (pusbolss)**: a single woman with a "particularly high, penetrating voice" takes a solo upper part that enters after the half-cadence or just before the cadence, never at the start; in thirds to the main part or an octave above the lower part; 3-4 parts; "performed powerfully, at a slow tempo and often in the open air" | varies (north and north-east Latgale) | [Beitāne], quoting Boiko 2000 |
| texture, whole region | singing in **thirds with the melody on top**, influenced by liturgical singing; homophony that "majorizes" modal tunes; free harmonisation that can make three separate melodies | varies | [Beitāne], [MFS495] |
| village style | the Auleja women's **bolsi** style, unique to Auleja and different from the rest of Latgale (Aulejas sievas, founded 1940) | varies | [Auleja] |
| instruments | **Latgale kokle**: larger and heavier, with a "wing", up to 12 strings, held upright against the stomach; some players put fingers between the strings | varies | [Kokle] |

**Augšzeme and Sēlija (the south-east, along the Daugava)**
| element | value | shared/varies | source |
|---|---|---|---|
| texture | homophonic multipart singing as in Latgale ("Latgale and Augšzeme") | varies | [Beitāne] |
| recited songs | a recited melody with a *rudimentary* drone (Dignāja): first singer, second singer, and an older woman who "only holds [the drone] along" | varies | [Boiko25] |
| drone | earliest records of the bagpipe drone include southern Zemgale and Sēlija; the syllabic drone is frequent in Sēlija | varies | [Kanons-drone] |
| revival | the group Saucējas revived Sēlija's singing | | [Kanons-teik] |

**Vidzeme and northern Kurzeme (the Lutheran centre and north)**
| element | value | shared/varies | source |
|---|---|---|---|
| texture | drone "almost never"; the later lyrical and popular styles and choir harmonisation dominate | varies | [Kanons-drone], [Muk98] |
| recited songs | documented in eastern and south-eastern Vidzeme (Tirza, Sarkaņi, Lejasciems), so the old layer existed here too | varies | [Boiko25] |
| dance | ziga, a ring dance of Vidzeme and Latgale (late 19th century), usually with the violin | varies | [MFS495] |
| bagpipe | the dūdas tradition was destroyed mostly in Vidzeme (the Moravian Brethren); playing banned from 1753 | varies | [Dudas] |

**Zemgale:** recited lullabies and a flax-harvest recitative are documented (Skaistkalne) [Boiko25]; nothing region-specific beyond that was found: **thin**.

**Metre and mode across regions (old layer):** group sections in a loose 2/4 under the trochee; solo sections strict, loose or free, free metre becoming rarer in younger singers and newer recordings [Boiko25]. Sung songs with shifting metres (5/4, 5/8, 7/8, 2/4+3/4, 4/8+5/8) are reported, and straight 2/4 or 4/4 in the minority, with 3/4 a little more common (liner notes of the Latvian Folk Ensemble of New York, an arranging ensemble, so weaker evidence) [MFS495]. Archaic tunes of four tones; one with a diminished fourth, one with an augmented fourth; later songs triadic with parallel thirds [MFS495].

### Timeline and scenes (sound schools, never songs to copy)
| era | what changed (the boundary) | sound | source |
|---|---|---|---|
| village tradition (texts from the 17th century; melodies collected 1894-1926 by Jurjāns; recordings from the 1930s) | the base | regional textures above; a cappella, kokle, dūdas, horns and pipes of shepherds, the trīdeksnis and eglīte played by women at weddings and solstice rites; violin from the 19th century; accordion dominant for dance music in the second half of the 20th | [Muk98], [MusLV], [Dudas] |
| choir nation (from 1873) | singing societies, four-part harmonisations of folk songs, the Song Festival (about 20,000 singers every five years) | SATB choir arrangements | [Muk98], [MusLV] |
| Soviet stage folklore (1940s-1980s) | modernised kokles, hornpipes and box fiddles in soprano-to-bass sizes; kokle ensembles; a state folk-instrument orchestra (1947-1961); the 25-string concert kokle (1951); uniform costumes | ensemble arrangements, the concert kokle as a chromatic solo instrument | [Muk98], [Kokle] |
| folklore movement (late 1970s-1991) | Skandinieki first; archaic and authentic forms; dūdas reconstructed (Stalts, Muktupāvels, Jansons); Baltica '88; the Singing Revolution | village textures on stage, unaccompanied, communal | [Muk98], [Dudas] |
| post-folklore (1990s-2000s) | "free interpretation" with rock, minimalism and world music: Iļģi, Rasa; Skyforger (folk metal); Auļi (2003: massed bagpipes and drums, "etnotranss"); kokle in jazz and free improvisation (Laima Jansone), with electronics (Biruta Ozoliņa and DJ Monsta) | bands built around one folk sound source | [Muk98], [Kokle], [Auli] |
| folk-pop and electronic (2015-2026) | Tautumeitas (2015): six women singing and playing violin, drums, percussion, mandolin, clarinet, flute; an a cappella album of Auleja bolsi (2020); *Skrejceļš* (2022); *Zem saules* (2025, "a musical journey through the Latvian seasonal celebrations") written with the producers Reinis Sējāns (of the indie band Instrumenti) and Elvis Lintiņš; Eurovision 2025, 13th, with a newly written song in folk style; a club remix of a 2024 single ("Kas dimd", Rey&Kjavik remix) [Qobuz]; Auļi's instrumental album in Dolby Atmos (2021) | regional vocal styles in front of pop and electronic production | [Tautumeitas], [Eurovoix], [BurMan], [Auleja], [Auli] |

### Current practice (2023-2026): a checklist for briefs that ask for the newest sound
| element | where it comes from | engine today |
|---|---|---|
| a regional vocal style named and kept recognisable: Suiti teikšana with its drone, Latgalian thirds with the high half part, Auleja bolsi | Tautumeitas; [Beitāne], [Kanons-teik] | **partly**: `choir` and `vox2` for the drone and the parts; no Latvian-language singer |
| a female vocal ensemble as the lead instrument, several voices with distinct roles (caller, repeater, drone, high half part) | Tautumeitas | **by hand**: one track per role; the high penetrating solo voice is missing (no hard or bright folk voice) |
| drone as a sung vowel ("ē", "ē-o") rather than a synth pad | [Muk98], [Kanons-drone] | yes: `vox2` with vowel changes, `choir` |
| kokle strummed and damped, Kurzeme (few strings, on the lap) or Latgale (larger) colour | [Kokle] | yes: `kokle` (strums with `damped`; no type switch) |
| massed bagpipes and big drums ("etnotranss") | Auļi | **partly**: `dudas` (one drone); big drums via `tom`/`toba`; no tree-trunk drum |
| violin, mandolin, clarinet and flute colour in a pop band | Tautumeitas | violin (`violin`, `fiddle`) and flute (`ney`, `nai`): yes; mandolin and clarinet: **missing** |
| pop production with a club-remix afterlife | Tautumeitas 2024-2025 | yes: the engine's pop and trance tools |
| the trīdeksnis and shaken jingles in the ritual role | [Muk98] | yes: `tridksnis` |
| shifting or free metre in the solo sections | [Boiko25], [MFS495] | **partly**: free timing via fractional steps and tempo ramps; a pattern bar is always four beats, so 5/8 or 7/8 bars are not native (docs/MANUAL.md "Other meters") |

**Missing for this tradition:** vargans (jew's harp; also wanted for Ukraine), ģīga (bowed zither), stabule and other shepherd's pipes as their own models (`nai`/`ney` approximate), goat-horn and birch-bark taure as a short horn (`trembita` approximates), bungas and tree-trunk drums, a second kokle type, accordion. **Voices:** no DiffSinger bank sings Latvian; no hard, penetrating high folk voice (docs/voice/VOICES.md (removed 2026-12-01, in git history) "What is missing"); the Lotte V voices forbid political use, which a "revolution" brief may touch (VOICES.md licence table).

### Mastering per subdivision
Measured 2026-11-25 with `tools/refcurve.py catalogue` (MusicBrainz artists joined to AcousticBrainz; Bark bands re 510 Hz-2 kHz; loudness estimated from ReplayGain, ±1-2 dB). `lv_folk_nometal` is in `engine/targets.json` since 2026-11-26 (a stop-gap); the other sets named below are not targets. **The data is thin:** AcousticBrainz stops in 2022 (Tautumeitas' 2022-2026 albums are not in it), 4-6% lossless files, two acts make the set.

| subdivision (playback) | set | n, years | est. loudness (middle half) | tonal balance against `hiphop_2015` | target for a brief |
|---|---|---|---|---|---|
| folk-pop and ethno-trance bands for streaming and stage (Tautumeitas, Auļi; Iļģi, Saucējas, Laimas muzykanti, Raxtu Raxti, Suitu sievas and Laima Jansone were queried and have no data) | `lv_folk_nometal` | 26, 2005-2020 | -11.8 LUFS (-12.9 to -10.6) | 3.4 dB less at 32-97 Hz, about 2 dB less at 183-400 Hz, **4-5 dB less at 6-15 kHz**; mid and presence the same (within 0.6 dB at 0.7-5 kHz) | **folk-fusion trap: keep `--genre hiphop`**; a band-led folk-pop brief without an 808: `--target lv_folk_nometal --lufs -12` once added (stop-gap, thin) |
| the same with Skyforger (folk metal) | `lv_folkfusion_with_metal` | 80, 1998-2020 (54 Skyforger) | -10.1 LUFS (-11.6 to -9.1) | a metal balance (flat presence), not a folk one | not a folk target: **do not use** for folk briefs |
| village recordings, choir and festival releases | none measured | | | | **no data**; choir releases are closer to `caroling`/`chamberscore` practice by kind, not by measurement [H] |

Not measured: true peak (house -1 dBTP), PLR/LRA, width, low-end mono point (keep `mono_below` 120). Auļi released an instrumental album in Dolby Atmos (2021) [Auli]: an immersive playback the engine does not make (stereo only). **Which settings a brief uses:** a folk-trap brief (the 006 case) masters with `hiphop` as before; a band-led folk-pop brief with `lv_folk_nometal` once added; a brief that names no subdivision takes `hiphop` (the current practice of a trap brief), noting that the folk sets are 4-5 dB darker above 6 kHz, so a Latvian folk lead should not be brightened to match a trap hat line [H].

### Sources of this section
- [Muk98] Valdis Muktupāvels, "Latvian Traditional Culture and Music", Smithsonian Folklife Festival 1998 program book, 66-71, https://folklife-media.si.edu/docs/festival/program-book-articles/FESTBK1998_21.pdf
- [Boiko25] Martin Boiko, "Techniques of melody formation and improvisation in Latvian recitatives", Journal of Ethnology and Folkloristics 19(1) (2025), 125-156, doi:10.2478/jef-2025-0007
- [Beitāne] Anda Beitāne, "The question of 'harmony' in a local multipart music practice: eastern Latvia as a field for terminological experimentation", Res Musica 8 (2016), 87-99, https://resmusica.ee/wp-content/uploads/2017/04/rm8_2016_87-99_Beitane.pdf (quotes Boiko 2000 and Boiko in New Grove 2001, Muktupāvels 2000)
- [Kanons-teik] Latvian Culture Canon, "Multipart Latvian singing" (Daina Gross), https://kulturaskanons.lv/en/archive/dziesmu-teiksana-vilceju-daudzbalsiba/
- [Kanons-drone] drone geography after the Culture Canon, as quoted in https://www.assoalchimie.it/varie/thelivingheritage/pages/traditions_in_latvia.htm (secondary; its footnote credits kulturaskanons.lv)
- [Kanons-rot] rotāšana, Culture Canon via the same page; [UNESCO-S] "Suiti cultural space", UNESCO Urgent Safeguarding List, 2009, https://ich.unesco.org/en/USL/suiti-cultural-space-00314
- [MFS495] Liner notes, *The Latvian Folk Ensemble of New York, Vol. 2* (Monitor MFS 495; notes by Ilze Šipsna-Rothrock), https://folkways-media.si.edu/docs/folkways/artwork/MON00495.pdf
- [Kokle] https://en.wikipedia.org/wiki/Kokle (types after Muktupāvels) ; [Dudas] https://en.wikipedia.org/wiki/D%C5%ABdas ; [MusLV] https://en.wikipedia.org/wiki/Music_of_Latvia ; [Daina] https://en.wikipedia.org/wiki/Daina_(Latvia)
- [Tautumeitas] https://en.wikipedia.org/wiki/Tautumeitas ; [BurMan] https://en.wikipedia.org/wiki/Bur_man_laimi ; [Eurovoix] https://eurovoix.com/2025/05/02/latvia-tautumeitas-under-the-solar-spell/ and https://thateurovisionsite.com/2025/05/01/tautumeitas-zem-saules/ (producers) ; [Auleja] https://lauska.lv/veikals/products/dziesmas-no-aulejas-cd/?lang=en and https://songlines.co.uk/review/songs-from-aulejas ; [Auli] https://en.wikipedia.org/wiki/Au%C4%BCi ; [Qobuz] https://www.qobuz.com/gb-en/interpreter/tautumeitas/3230251
