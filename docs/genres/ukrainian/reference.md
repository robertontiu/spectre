# Ukrainian folk for trap: reference (the v1 research, carried whole)

> **Voice work was dropped on 2026-12-01** (owner: "drop voice and voice support entirely, it is not good enough; we focus purely on instrumentals"). Spectre makes instrumentals only: the `singer` instrument, the DiffSinger voicebanks, the Whisper word checks and docs/voice/ no longer exist. Where this document describes singing, a sung lead or mixing a voice, it is kept as research history: the lead is an instrument, and a part the records sing is played by an instrument or, wordless, by `vox2`, `vox2choir` or `choir`.

This file is the body of the v1 genre brief `docs/UKRAINIAN.md`, **copied unchanged** on 2026-11-30 (only relative links were re-pointed) so that nothing sourced or measured is lost in the move to v2. The step configs in this folder distil it into rules and cite its sections by title. A step agent reads its step config and opens the sections of this file the config names. Nobody has to read it whole.

Superseded by v2, marked in the step configs and in [README.md](README.md) "What changed against v1", not edited here:
- **Voices.** The text is written around voices; under V2 section 9 a voice is used only when the prompt asks ([performance.md](performance.md) "Lead modes").
- **Engine names** (`fiddle`, `oud`, `cimbalom` ...) are the v1 engine's. The v2 pool is in [README.md](README.md) "Instrument roles and pool candidates".
- **Session notes** ("For the ...", "What session ... learned") are worked examples of one brief each, not defaults.
- **Master commands** (`--genre hiphop`, `--target ...`) are v1's; the strand table is in [master.md](master.md).
- Corrections the v1 text makes to itself (marked "Correction", "Qualified", "Contradictions") are followed by the step configs.

Labels inside this file are v1's: **[S]** a named source, **[M]** measured, **[H]** hand-tuned. Paths such as `docs/PRODUCTION.md` are relative to the repository root.

---

For sessions that build on Ukrainian traditional music. A vocabulary, not a rulebook.

## The modern reference
Ukraine's electro-folk and ethno-hip-hop scene: Go_A (folktronica, "white voice" vocals with sopilka), ONUKA (electronic drums with bandura, sopilka, trombone and horns), Kalush (folk-rap: ancient folk with hip-hop), DakhaBrakha ("ethno-chaos"). Folk instruments carry the weight in these mixes; they are never decoration.

## Instruments (and their engine names)
- **Trembita**: Hutsul long wooden horn from the Carpathians, 2.5-8 m long; pitch comes from breath and lips (natural harmonics). Historically a signal instrument (calls across mountains, news of a death, gatherings) → `trembita`
- **Lira** (hurdy-gurdy): wheel-bowed drone instrument of the wandering lirnyky, who sang dumy → `lira` (long notes as drones, `buzz` for the trompette)
- **Bandura / kobza**: plucked; the kobzari sang the dumy (epic laments) to them → `cimbalom` with damp 0.5-0.8, `pluck`, or `oud` bright
- **Tsymbaly** (hammered dulcimer) → `cimbalom`
- **Sopilka** (duct flute), **floyara** → `nai` (bright, chiffy) or `ney`
- **Skrypka** (violin), **basolia** (3-string bass) → `fiddle`, `bass`
- **Bubon / taraban** (frame drum), **resheto** (tambourine) → `tom`, `darbuka` doum, shakers, claps
- **White voice (bilyi holos)**: open, chest-register, bright and loud folk singing, often in 3-4 part village harmony → `choir` (vowel "ah" or "ee") with stacked open fifths and fourths. *Correction (2026-11-25): stacked open fifths and fourths are not the documented Ukrainian texture; village part-singing is unison, heterophony (seconds and thirds that close to a unison), a drone in the north, or a group "bass" with a solo upper voice that cadences at the octave. See "Granularity", Polyphony.*

## Modes and harmony
- **Ukrainian Dorian / Dorian #4 ("duma mode")**: 1 2 b3 #4 5 6 b7, e.g. D E F G# A B C. The mode of the dumy, the epic laments sung with bandura, kobza or lira. Often modulates with Phrygian dominant.
- **Minor modes with augmented seconds** are the most striking feature of authentic Ukrainian folk music. *Qualified (2026-11-25): Grove (Hrytsa) finds most ritual songs narrow-range and diatonic and traditional music "greatly influenced by the Western major-minor system"; the augmented second belongs to the Hutsul mode (Grove) and the duma mode (above), not to every region or genre. See "Granularity".* Mixolydian and Dorian are used more than plain major and minor; anhemitonic pentatonic appears in spring songs (vesnianky).
- Village polyphony: drones, parallel open fifths, heterophony, a high voice cutting above the rest. *("Parallel open fifths" is not supported by the polyphony sources read on 2026-11-25; the rest is, region by region: see "Granularity".)*

## Rhythms
- **Kolomyika** (Hutsul/Carpathian): fast 2/4 with a short driving melody phrase, 4+4+6 syllable lines. *(Also slow: Hutsul protyazhni songs use the same 4+4+6 couplet; Grove.)*
- **Hopak**: energetic, leaping 2/4. Beware: at high tempo it reads as celebration or as martial pride.
- **Dumy**: free, recitative, rubato over a drone. The emotional core of Ukrainian lament.
- Laments (holosinnia) at wakes: solo, keening, falling lines.

## For the anti-war statement (session 005)
The statement: war is wrong, said plainly and loudly. The risk: Ukrainian martial and Cossack imagery (marches, hopak leaps, battle horns, triumphant brass) can glorify war, which is the opposite of the brief. The statement lives in the arc and in the sound: grief and fury at the cost, folk life and voices that refuse to be erased, war sounds that get confronted and drowned out.
Nearest wrong feelings: a battle anthem or martial pride, triumph, pure sadness or a passive lament, rage at a specific enemy (the statement is against war itself), war-film spectacle.

## Sources
- Music of Ukraine: https://en.wikipedia.org/wiki/Music_of_Ukraine
- Ukrainian Dorian scale: https://en.wikipedia.org/wiki/Ukrainian_Dorian_scale
- White voice: https://en.wikipedia.org/wiki/White_voice ; Ukrainian folk music (KU CREES): https://crees.ku.edu/ukrainefolksongs
- The sources of "Granularity" below are listed at its end.
- Folk instruments (Encyclopedia of Ukraine): https://www.encyclopediaofukraine.com/pages%5CF%5CO%5CFolkmusicalinstruments.htm
- Trembita and bandura (UkraineWorld): https://ukraineworld.org/articles/basics/ukraines-musical-heritage
- How Ukraine turned folk instruments into the future of music (Europavox): https://campus.europavox.com/en/news/how-ukraine-turned-folk-instruments-into-the-future-of-music/
- ONUKA: https://en.wikipedia.org/wiki/Onuka_(band) ; Go_A (WOMEX): https://www.womex.com/virtual/dark_independent/goa_1

## Granularity: regions, layers, eras and the current practice (researched 2026-11-25; docs/PRODUCTION.md section 5, item 10)
The folk side of this brief, split along the dimensions in which Ukrainian traditional music really varies. Source keys in [brackets] are listed at the end of this section; [H] marks a hand-tuned value with no source. The trap side (beat, 808, master target of a trap record) is a separate brief.

### The dimensions, and why the boundaries are where they are
1. **Region (song-dialect zone).** Ukrainian ethnomusicology maps polyphony types onto ethnographic zones, from expedition recordings of 1980-2010 [Skaz]: *monophony* in the south-west (the Carpathians and adjacent lands, western and Transnistrian Podillia), *drone diaphony and archaic heterophony* in the north (Polissia, the Ukrainian-Belarusian border), *two-register heterophony* and *functional two-part singing* in the Middle Dnipro region and the left bank, *developed heterophony* in the Polissia-Dnipro transition zone, Central and Eastern Ukraine (the steppe included). The boundaries follow geography and settlement history, not oblast borders: the forest-and-marsh north and the mountains were remote and kept archaic singing; the forest-steppe Podillia sits between them and has transitional forms; the Middle Dnipro and the left bank border the steppe, were settled later and reshaped the style [Skaz, Conclusions]. Grove names the same split: north/north-west (Polissia, Volyn), the left bank, the Carpathians (Boykos, Hutsuls, Lemkos as three distinct musics) [Grove §2-3]. Slobozhanshchyna and Bukovina are listed below as sub-zones with thin data.
2. **Genre layer (inside every region).** The same singers keep an *early* layer (calendar and wedding songs: narrow range, unison, heterophony, drone) and a *later* layer (lyrical songs: wider range, two-part bass plus solo upper voice) side by side: "song genres of different times of formation have different types of polyphony" [Skaz]. A brief that names a region should also name the layer (a Polissian spring song and a Polissian lyric song are different sounds).
3. **Kobzar and lirnyk tradition.** Not a region but a professional stratum (blind itinerant singers in guilds, mainly central and eastern Ukraine [Grove §4]): its own forms (dumy, psalms, historical songs) and instruments.
4. **Timeline and scene.** Village tradition; the Soviet stage ensembles (from the late 1930s); the authentic-singing revival (from the 1980s); ethno-fusion (2004-2019); the wartime scene (2022-2026). Boundaries are where the sound and the institutions changed (below).

### The shared core (holds in every region and era)
- **Group singing a cappella, by gender:** most genres are ensemble songs without instruments; women sing the spring-summer and wedding cycles, young men the winter rounds (carols, Malanka) and may add a violin doubling the tune [Skaz §2]. **shared**
- **The cadence closes to one pitch:** whatever the texture (heterophony, drone, bass plus upper voice), the stanza ends in unison or at the octave [Skaz]. **shared** (this is the most portable rule for a producer: open intervals during the line, a unison at its end).
- **Chest register, unvibrated, open throat** (the "white" sound) for the group; head voice only for special solo parts [Grove §2(ii); Skaz; CREES]. **shared; varies** in how high and how loud.
- **Strophic forms with refrains and line repetition:** two- or three-line stanzas (AB, AAB, ABB) and a reprise in lyric songs; calendar songs of one or two lines with refrains; the line of the previous stanza repeated to start the next one in left-bank long songs [Grove §1, §2]. **shared**
- **Text drives rhythm:** syllable counts per line (5+5 carols, 4+4+6 kolomyika, 5+3 to 7+3 wedding ladkannia), accents of the text set against the metre in dance songs [Grove]. **shared**
- **Dance music accelerates during the piece** [Grove §1]. **shared** (instrumental and dance-song genres)
- **Endings held, last unstressed syllable cut:** long pause on the last stressed syllable, the last unstressed one shortened (documented for Polissia [Grove §2(ii)]; heard widely, but only sourced there). **varies**

### Per region: checkable elements
Each row: the element, the value, **shared** or **varies** (how much), source. Tempi are not given by any source read; where a row says "slow" or "fast" that is the source's word.

**Polissia (north: Volyn, Rivne, Zhytomyr, northern Kyiv and Chernihiv regions; the Desna and Pripyat basins)**
| element | value | shared/varies | source |
|---|---|---|---|
| texture, oldest | **drone diaphony**: one singer ornaments a melody within a third (or fourth) while the group chants an equirhythmic drone on the 1st degree, "very high"; only in women's spring-summer and wedding songs; the Desna basin and the mouth of the Pripyat | varies strongly (only here) | [Skaz] |
| texture, archaic | **dissonant heterophony**: three-step scales, each singer may take any step, seconds and clusters (two seconds, or third plus second) until all converge in unison at the cadence; the singers hear the dissonance as natural | varies (north border only; now rare) | [Skaz] |
| texture, common | consonant and **ornamental heterophony**: voices split mostly in thirds; one holds a tone while another ornaments the syllable; range widens southward from a third-fourth to a fifth-sixth | varies | [Skaz] |
| voice | falsetto singing with glissandi over a tonic drone, top line ambitus a 4th-5th | varies | [Grove §2(ii)] |
| line ends | long pause on the last stressed syllable, last unstressed syllable shortened | varies | [Grove §2(ii)] |
| genres | vesnianky (spring, with the "gu" glissando call at the stanza end), Trinity, reaping, wedding, kupalski and petrivky songs; early lyric songs slower and calmer than ritual ones | varies | [Grove §2(i)], [Skaz] |
| mode | narrow scales (3 steps in the oldest), no leading tone | varies | [Skaz] |
| instruments | the oldest layer is a cappella; shepherd's pipes (e.g. the dudka of Rivne Polissia) | varies | [Skaz], [WikiUFM] |

**Middle Dnipro and Poltava (Naddniprianshchyna; the Ros and Sula basins)**
| element | value | shared/varies | source |
|---|---|---|---|
| texture | **two-register heterophony**: the group in chest voice, one woman in head voice an octave above ("thin voice", sharp, no vibrato); in the three-voice form a group low voice ("bas"), a solo middle ("hora", "vyvid") and the solo upper voice doubling the bass line an octave up; 5-8 singers | varies (centre only; strongest on the left bank, Sula basin) | [Skaz] |
| texture, later | **functional two-part singing**: a heterophonic group "bas" plus a solo upper voice ("vyvid", "pidholosok") with its own line, cadencing at the octave; the upper voice at the top of the chest register (a4-b4 for women); formed here in the 18th century and spread to become a national marker | varies in origin, now **shared** nationally | [Skaz] |
| tempo | "extended (cantus) singing at very slow tempos" in ceremonial songs | varies | [Skaz, Conclusions] |
| genres | lyric, historical, recruit, chumak (salt-carter) songs on the cantilena style | varies | [Skaz] |

**Left bank and Slobozhanshchyna (east)**
| element | value | shared/varies | source |
|---|---|---|---|
| texture | polyphonic "street" long songs (protyazhni): the leader sets the pitch, the chorus takes it, an upper voice stands out; the supporting second part in a white chest sound, low to middle register | varies | [Grove §2(ii)] |
| metre | frequent changes of metre in long songs | varies | [Grove §2(ii)] |
| form | the previous musical line repeated for the first line of the next stanza | varies | [Grove §2(ii)] |
| texture | functional two-part singing "most developed" here, with a solo middle voice forming a three-part texture in some traditions | varies | [Skaz] |
| Slobozhanshchyna specifics | **thin**: the region has a digital archive (Kharkiv, with Poltava) but no source read describes a style distinct from the left bank; treat as left bank | | [Skaz fn. 4] |

**Steppe south and Cossack song (Dnipropetrovsk, Zaporizhzhia, Kherson, Donetsk regions)**
| element | value | shared/varies | source |
|---|---|---|---|
| texture, ritual | developed heterophony: the low voice by the group, the upper always solo, unison cadence every stanza (wedding song, Donetsk region) | varies | [Skaz] |
| Cossack songs | the lead singer starts, a second singer enters in a higher voice, the group joins in middle and lower voices; women take the men's parts with deepened voices when men are absent; sung for pleasure, no audience; themes of war and of comradeship | varies | [UNESCO-C] |
| status | on UNESCO's Urgent Safeguarding list since 2016; bearers mostly in their 70s and 80s | | [UNESCO-C] |
| caution for anti-war briefs | the repertoire's subject is war; the *texture* (lead, high second voice, low group) carries no martial meaning by itself, the march rhythms of later historical songs do (Grove: "march rhythms that reflect underlying harmonic progressions") | | [Grove §4(ii)] |

**Podillia (west-central forest-steppe)**
| element | value | shared/varies | source |
|---|---|---|---|
| texture | transitional forms between heterophony and monophony in ancient genres | varies | [Skaz, Conclusions] |
| ornament | richly ornamented unison in the Dniester basin: each singer's ornament figures differ slightly, all under one melodic outline ("monolithic sound") | varies | [Skaz] |
| songs | "generally long, polyphonic" (a corpus of 1,310 songs, Vinnytsia and Khmelnytskyi regions, collected 1914-2018) | varies | [PodCorpus] |
| current drift | younger singers in unison traditions now add a third above the melody (taste for "harmonic" singing) | varies | [Skaz fn. 24] |

**Carpathians: Hutsuls, Boykos, Lemkos (with Bukovina and Transcarpathia)**
| element | value | shared/varies | source |
|---|---|---|---|
| texture | **monophony**: solo songs in parlando rubato; group songs in unison | varies (the south-west only) | [Grove §3], [Skaz] |
| melody | microtonal descending lines with a glissando at the stanza end, like shepherds' tunes on sopilka or drymba | varies | [Grove §3] |
| calls | **hoekannia**: solo shepherds' message songs, yodel-like, in the foothills | varies | [Grove §3] |
| lament | **holosinnia**, recitative-like, once found throughout Ukraine, kept here | shared in origin, now varies | [Grove §3] |
| verse and metre | **kolomyika** couplet, lines 4+4+6 syllables, both slow (protyazhni) and rapid; thousands of short epigrammatic texts on one tune; kolomyika dance in duple time; the hutsulka is faster and later and often closes a dance after the kolomyika's climax; a slow introduction in 3/4 or 6/8 can precede the kolomyika | varies | [Grove §1, §3], [EncUkr-Kol], [Hutsulka] |
| mode | **"Hutsul mode"**: lowered 3rd, raised 4th and 7th (1 2 b3 #4 5 6 7, e.g. D E F G# A B C#); also pentatonic | varies (Hutsul) | [Grove §3] |
| ensemble | **troisti muzyky** ("three musicians"): violin + sopilka + buben, violin + tsymbaly + buben, or violin + accordion + buben, improvising on dance tunes; solo singing with the band at weddings | shared nationally, strongest here | [Grove §1, §3] |
| instruments | trembita (signals), sopilka varieties, drymba (jew's harp), duda (bagpipe), tsymbaly | varies | [Hutsuls], [Grove §1] |
| Lemko | "characteristically swift tempos ... based on dance rhythms"; Slovak and Polish neighbours shaped the wedding repertoire | varies | [Grove §3], [Lemko] |
| Boyko | shares the rapid kolomyika-type tunes with the Hutsuls; nothing more specific found: **thin** | | [Grove §3] |
| Bukovina | Hutsul territory extends into Bukovina [Hutsuls]; a Chernivtsi-region carol is sung in unison with small third splits, once sung by young men [Skaz ex. 1]; otherwise **thin** (and shared with Romanian Bukovina: docs/ROMANIAN.md) | | |

**Kobzar and lirnyk tradition (central and eastern Ukraine; a guild stratum, not a region)**
| element | value | shared/varies | source |
|---|---|---|---|
| form | **dumy**: declamatory, non-strophic; lines of 6 to 18 syllables in irregular groups (*ustupy*); can exceed 300 lines | varies | [Grove §4] |
| opening | an exclamation "oy" or "hey" on a descending phrase, the **zaplachka** ("weeping"), which holds the motif the kobza or lira then varies through the piece | varies | [Grove §4] |
| cadences | an ornamented cadence at the end of each ustup | varies | [Grove §4] |
| instruments | kobza, bandura, lira (hurdy-gurdy); the singer accompanies himself | varies | [Grove §4], [Kobzar] |
| other repertoire | begging songs, psalms, historical songs, satirical songs | varies | [Kobzar] |
| institution | guilds with 3-6 years of apprenticeship and an exam; ended in the mid-1930s under Stalin (reports of a congress in Kharkiv whose attendees were executed are not documented in the Soviet press); Soviet bandurists worked in ensembles from approved texts; the Kobzar Guild revival recovers oral practice; "kobza and wheel lyre tradition" on UNESCO's Register of Good Safeguarding Practices, 2024 | | [Kobzar] |

**Mode note across regions:** the "Ukrainian Dorian" (1 2 b3 #4 5 6 b7) above is the duma mode; the Hutsul mode has a raised 7th as well [Grove §3]; calendar songs are narrow, diatonic, "major or minor" [Grove §2(i)]; chant and dance melodies "come close to Western diatonic and functional-harmonic models" [Grove §1]. So: augmented second = Carpathian or duma colour; narrow diatonic = ritual; major-minor with a leading tone = later lyric, romance and march songs.

### Timeline and scenes (sound schools, never songs to copy)
| era | what changed (the boundary) | sound | source |
|---|---|---|---|
| village tradition (documented 1890s-2010s) | the base; recordings of women born in the 1910s-30s, 1980-2010 | the regional textures above, a cappella or troisti muzyky; field recordings, mono or few channels, room and outdoor ambience | [Grove §5], [Skaz] |
| Soviet stage ensembles (late 1930s-1980s) | state choirs and song-and-dance ensembles: the Veryovka choir (1943), Podolianka (1938), Transcarpathian choir (1945), Bukovyna (1944), Verkhovyna (1946), later Slavutych, Volyn and others; kobzari replaced by bandura ensembles | chest-voice choirs harmonised for the stage, folk-instrument orchestras, choreography | [WikiUFM], [Kobzar] |
| folk-pop VIA (late 1960s-1970s) | folk elements in pop and rock bands (Kobza, Smerichka) | electric band with folk melodies | [WikiUFM] |
| authentic-singing revival (from the 1980s) | ensembles singing village style as village style, "particularly in Eastern Ukraine" (Dyke Pole and Bozhychi named; Nina Matviyenko and Raisa Kyrychenko as singers); kobzar guild revival | unharmonised regional textures, the white voice | [WikiUFM], [Kobzar] |
| ethno-fusion (2004-2019) | DakhaBrakha (2004, from the Dakh theatre: "ethno-chaos" with cello, djembe, accordion, tabla, didgeridoo, jaw harp); Go_A (2012, folktronica: white voice, sopilka, electronics); ONUKA (electronic drums with bandura, sopilka, trombone and horns) | village songs re-voiced over non-Ukrainian instruments or electronics | [Dakha], [GoA], [ONUKA] |
| wartime scene (2022-2026) | Kalush Orchestra's folk-rap ("Stefania", Eurovision 2022); Go_A "Shum" (2021; a Shum spring-game vesnianka from northern Ukraine set to dark techno) and later singles (2023-2024); DakhaBrakha's *Ptakh* (2025) and the *Porcelain War* score (2024); producers working from archives and expeditions (field recordings processed "while preserving their rawness"; a 2026 broadcast built on Filaret Kolessa's expedition recordings, used "as voices"); village singing itself under threat (archives evacuated; mourning customs that stop singing for a year) | see the current-practice list | [Kalush], [Shum], [GoA], [Dakha], [Europavox], [ACL], [Skaz fn. 3, 12] |

### Current practice (2023-2026): a checklist for briefs that ask for the newest sound
| element | where it comes from | engine today |
|---|---|---|
| a regional source song named and kept recognisable (a vesnianka, a kolomyika, a Polissian wedding song), not a generic "Slavic" mood | Go_A "Shum", DakhaBrakha | yes: notes and modes are free |
| the white voice in front: chest register, no vibrato, loud, sharp; with the head-voice "thin" solo an octave up as the second colour | Go_A; [Skaz] | **partly**: no Ukrainian-language singer; `vox2` with `rd` near 0.3 (pressed), vibrato 0 and `ee`/`ah` vowels can carry wordless calls; `choir` for the group |
| the "gu" glissando call at the end of a spring-song stanza; hoekannia-style calls | [Grove §2(i), §3] | yes: `vox2` with `~` glides |
| a pipe hook: sopilka (and the hole-less overtone flute telenka) | Go_A, Kalush | **approximate**: `nai` or `ney`; no duct-flute overblowing model, no telenka |
| bandura and tsymbaly as rhythm, not ornament | ONUKA | **approximate**: `cimbalom` (tsymbaly: good), bandura via `cimbalom`/`pluck`/`oud` |
| trembita calls on natural harmonics between sections | ONUKA | yes: `trembita` |
| a dance-music accelerando (the troisti muzyky habit) built into the form | [Grove §1]; Go_A | yes: section `bpm` ramps (docs/MANUAL.md "Tempo changes") |
| heterophony, not chords: two or three sung lines that split by seconds and thirds and close to a unison or octave | [Skaz] | **by hand**: write separate `vox2`/`choir` tracks with their own lines; no heterophony generator |
| an electronic frame chosen per act: dark techno (Go_A), folk-rap over hip-hop drums (Kalush), acoustic ethno-chaos with cello, djembe and accordion (DakhaBrakha) | as named | techno and trap drums, cello (`violin`/`strings` family): yes; **accordion: missing**; djembe: approximate (`tom`, `darbuka`) |
| village and archive voices as material | [Europavox], [ACL] | **no, by design**: the engine synthesises every sound (docs/agents/project.md); evoke, don't sample |

**Missing for this tradition (to build or to find):** bandura (many treble strings plucked with the nails), sopilka with overblown register and telenka, drymba (jew's harp; also wanted for Latvia), buben (frame drum with jingles), accordion or bayan, duda/koza (bagpipe: `dudas` approximates), a properly bowed folk fiddle in Hutsul style (`violin` exists, its idiom is the lăutar one). **Voices:** no DiffSinger bank sings Ukrainian; no hard, shouting or "white" voice of either sex; no male bass for Cossack songs (docs/voice/VOICES.md (removed 2026-12-01, in git history) "What is missing"). **Licence flag:** the Lotte V voices (`hanami*`, `leona*`) forbid "political" use; an anti-war statement like session 005 should not use them for words without the owner's decision (VOICES.md, licence table).

### Mastering per subdivision
Measured 2026-11-25 with `tools/refcurve.py catalogue` (MusicBrainz artists joined to AcousticBrainz; Bark bands re 510 Hz-2 kHz; loudness estimated from ReplayGain, ±1-2 dB). `ua_dakhabrakha` is in `engine/targets.json` since 2026-11-26 (a stop-gap); the other sets named below are not targets. **The data is thin:** AcousticBrainz stops in 2022, few lossless files (15-17%), and each set is dominated by one or two acts.

| subdivision (playback) | set | n, years | est. loudness (middle half) | tonal balance against `hiphop_2015` (the configuration of sessions 001-006) | target for a brief |
|---|---|---|---|---|---|
| electro-folk and folk-pop for streaming and radio (Go_A, ONUKA, Alina Pash; Kalush has no data) | `ua_electrofolk` | 23, 2014-2022 | -9.9 LUFS (-10.3 to -8.8) | within 3.5 dB in every band, mean 1.3 dB; 2.7 dB less at 32-97 Hz, 2-3 dB less above 6 kHz | **folk-fusion trap and electro-folk: keep `--genre hiphop`** (no separate target: the measured difference is within the spreads) |
| acoustic ethno-fusion for stage and album (DakhaBrakha) | `ua_dakhabrakha` | 48, 2007-2021 | -11.8 LUFS (-13.2 to -10.3) | 2.4 dB less at 2-2.3 kHz, **6-7.4 dB less at 6.4-12 kHz**, 3.7 dB less at 32-97 Hz; much brighter than `joc_taraf` above 9 kHz (+6 dB) | a brief for acoustic, band-led ethno-fusion (no 808): `--target ua_dakhabrakha --lufs -12` if the orchestrator adds the curve (stop-gap, thin) [H for the loudness rounding] |
| village and archive recordings (expedition tapes, field recordings, the Bervy and Polyphony Project releases) | none measured | | | | **no data**: these are documents, recorded for archives and listening, often mono or few-channel ([Skaz] notes multichannel recording only recently); no loudness target is sourced. A brief that wants a "field recording" frame keeps it in the arrangement (room, distance, a quieter intro), not in the master |
| Soviet stage ensembles and their reissues | none measured | | | | **no data** |

Not measured by any source found: true peak (keep the house -1 dBTP; Spotify asks for -1, or -2 above -14 LUFS: docs/MASTERING.md), PLR/LRA, stereo width and the low-end mono point for these sets (the catalogue has no stereo data; keep `mono_below` 120). **Top end:** the measured folk sets carry less air than hip hop; the white voice's energy sits in the presence band, so let the voice carry 2-5 kHz rather than lifting 8-12 kHz [H, read from the curves above]. **Which settings a brief uses:** a folk-trap brief (the 005 case) masters with `hiphop` as before; an acoustic ethno-fusion brief with the DakhaBrakha curve once it is added; a brief that names no subdivision takes the current practice, which is the electro-folk row (`hiphop`).

### Sources of this section
- [Grove] Virko Baley and Sofia Hrytsa, "Ukraine", Grove Music Online, doi:10.1093/gmo/9781561592630.article.40470; part II "Traditional music" by Hrytsa (read from https://musc102.blogs.wesleyan.edu/files/2022/03/Virko-Baley-and-Sofia-Hrytsa_Ukraine_Grove-Music-Online.pdf)
- [Skaz] Marharyta Skazhenyk and Domenico Di Virgilio, "Types of folk polyphony in Ukrainian singing folklore", Philomusica on-line 23/1 (2024), 277-298, http://riviste.paviauniversitypress.it/index.php/phi/article/download/2333/2482 (after Murzyna 2016, Shevchuk 2019, Yefremov)
- [PodCorpus] "A Corpus of Ukrainian Folk Songs from Podillia", https://journals.uio.no/dhnbpub/article/view/12305
- [UNESCO-C] "Cossack's songs of Dnipropetrovsk Region", UNESCO Urgent Safeguarding List, 2016, https://ich.unesco.org/en/USL/cossack-s-songs-of-dnipropetrovsk-region-01194
- [Kobzar] https://en.wikipedia.org/wiki/Kobzar
- [WikiUFM] https://en.wikipedia.org/wiki/Ukrainian_folk_music
- [CREES] https://crees.ku.edu/ukrainefolksongs
- [EncUkr-Kol] Encyclopedia of Ukraine, "Kolomyika", https://www.encyclopediaofukraine.com/pages%5CK%5CO%5CKolomyikaIT.htm ; [Hutsulka] https://en.wikipedia.org/wiki/Hutsulka ; [Hutsuls] https://en.wikipedia.org/wiki/Hutsuls ; [Lemko] https://www.sciencegate.app/document/10.17223/18572685/65/15 (Lemko wedding song, Polish and Slovak neighbours)
- [Dakha] https://en.wikipedia.org/wiki/DakhaBrakha ; [GoA] https://en.wikipedia.org/wiki/Go_A ; [Shum] https://en.wikipedia.org/wiki/Shum_(song) ; [ONUKA] https://en.wikipedia.org/wiki/Onuka_(band) ; [Kalush] https://en.wikipedia.org/wiki/Kalush_Orchestra
- [Europavox] https://campus.europavox.com/en/news/how-ukraine-turned-folk-instruments-into-the-future-of-music/ ; [ACL] A Closer Listen, "Ukrainian Field Notes LII" (2026-02-15), https://acloserlisten.com/2026/02/15/ukrainian-field-notes-lii/
