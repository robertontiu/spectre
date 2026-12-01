# Fanfare (`fanfare`): the v2 genre

The Romanian village brass band: the Moldavian *fanfară* of villages such as Zece Prăjini, in the line of the bands recorded as Fanfare Ciocărlia, Fanfara din Zece Prăjini and Fanfare Savale. Trumpets, clarinet and saxophones carry dance tunes at speed over tenor and baritone horns, tubas and one big drum. Researched as a genre on 2026-12-01.

**How it became a genre.** Until that day the fanfare was a mastering strand (`fanfare`, target `ro_fanfare`) of the Romanian folk material: carried in `romanian` and in the v1 engine genre `joc`, with no workflow knowledge. The `romanian` and `joc_tiganesc` conversions both flagged it as a candidate for a genre of its own, and the owner decided to split it ("Split now", 2026-12-01) under the granularity rule of [V2.md](../../V2.md) 2.3. It is a flat genre: it inherits from no other. It was seeded from the joc țigănesc workflow (the nearest relative) and from the fanfare material of the Romanian research, which is carried below ("Carried from the Romanian research").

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

Machine files: `engine/genres/fanfare/workflow.json`, `checks.json`, `pool.json`; the genre's own checks in `engine/checks/genre_fanfare.py` (base entries in `engine/checks/base.d/fanfare.json`, tests in `tools/test_checks_fanfare.py`).

## Granularity: why this is its own genre

Both tests of V2 2.3 hold against its two neighbours.

| Against | Workflow | Measured targets |
|---|---|---|
| `romanian` (folk material in trap) | an acoustic dance band with no beat grid to fold into: Melody → Harmony → the band's accompaniment (Groove and Parts as one) → Form → Performance, Detail skipped. The folk-for-trap genres run Melody → Palette → Groove (trap drums and 808) → Form → Parts → Performance → Detail | its own curve: against `ro_fusion` 3.5-7 dB darker from 5 kHz up and without a low end under 63 Hz; -12 LUFS against -11 |
| `joc_tiganesc` (the string taraf dance) | the same family and nearly the same order, but Palette is a full step (the band is built, not cast), Harmony is light, and every rule about the violin (bowing, double stops, vibrato placement, the *țiitură* on guitar) has no object here: the lead is a wind instrument that tongues and breathes, and the accompaniment is three brass sections | its own curve: 3-5.5 dB brighter than `joc_taraf` from 3 kHz up; -12 LUFS against -13 |

## Strands

**None.** The genre has one measured target (the band's own albums) and one workflow. The **dance type** (hora, sârba, bătută, manea, march, a borrowed tune) is a brief field, not a strand: it changes tempo and rhythm, not the workflow or the master ([brief.md](brief.md)).

Two measured sets were looked at and **not** made strands ("Catalogue measurements" below): the band's records with guests (3-3.5 dB brighter from 5 kHz up) and the amplified urban band with violins, accordion and a drum kit (3.5-8 dB brighter, 2.3 dB louder). The first is the same music with other production; the second is another genre.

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
- There is no `voice` mode (removed 2026-12-01 with voice work: Spectre makes instrumentals only). A sung verse of the records is played by a lead horn.
- Wordless voices (shouts, calls) are instruments in every mode.

## Instrument roles and the pool

`engine/genres/fanfare/pool.json`; ranking and gaps in [palette.md](palette.md). In short: tuba (War Tuba) and tenor horn (the VSCO French horn, a stand-in) are sampled, rated positive; every other role is an own synth (`sax`, `woodwind`, `brass`, `toba`), the baritone horn is a stand-in, the brass section is built from single players, and nine roles are recorded as `wanted` (weak or missing).

## Open issues

1. **One band stands for the genre.** The target, the loudness, the lengths and the keys are measured on Fanfare Ciocărlia's five own albums. The other village bands in the open catalogue have no AcousticBrainz data, and nothing is measured after 2016. Bought lossless records of two or three other bands, measured with `tools/refcurve.py measure`, would close this and would also give true peak, LRA, PLR and width, which are hand-tuned here.
2. **Tempo is hand-tuned.** The estimates are unreliable and no source gives a tempo per dance. The range 100-200 and the "lower half / upper half" hint per dance are starting values.
3. **The accompaniment is under-sourced.** The fixed duple pulse and the held groove under an improvisation are verified; the afterbeat figure of the tenor and baritone horns and the tuba's root-and-fifth line are carried over from the lăutar dance band by inference. The booklets of the Ethnophonie records (S. Rădulescu) are the likely source; they were not available.
4. **No mixing source; a hand-tuned EQ map.** engine/eqmaps.json `fanfare` (2026-12-01) borrows the `joc` map for the lead, the tuba and the big drum and the `caroling` brass row for the afterbeat horns, every row hand-tuned [H]: no source on mixing a village brass band was read. [mix.md](mix.md) fixes only what the measurements support.
5. **Closed 2026-12-01: voice mode** was removed with all voice work; a sung verse of the records goes to a lead horn.
6. **The engine cannot mark trills and mordents on winds**, and has no grace or tonguing marks on `brass` and `woodwind`. Ornaments there are written out as notes and listed in `performance.marks.ornaments`; **no check reads that list yet**, so `performance.melody_intact` may count written-out ornaments as changes to the melody, and `performance.ornament_on_long` sees only marked ornaments. Either the wind synths get the marks, or the checks learn the list.
7. **The brass section is built from single-player synths**; tenor horn, baritone horn, euphonium, flugelhorn and a village tuba do not exist as samples or models (pool `wanted`). The measurement and blind A/B of V2 8.4 ran on 2026-12-01 (librarian): the numbers are in the pool's `wanted` and each library's `bank.ratings`.
8. **New thresholds have not been run on a track**: the 15% leap share, the 90% and 60% pulse shares, the ornament and tonguing shares, the chord counts. `melody.wide_leaps` and `performance.detached_runs` are `warn` until a track calibrates them.
9. **Asymmetric dances** of the region (the *ostropăț* in 2+2+3, the *șchioapa*) and the Banat and Transylvanian fanfares are outside what was researched.
10. **No Groove + Parts merge doc** exists in the shared library (also reported by `joc_tiganesc`); the merge is described in [workflow.md](workflow.md).
11. **Toledo's thesis is about the saxophone line** and was read from its text layer; its transcriptions (figures) are images and were not read. The scale forms in [melody.md](melody.md) are the standard forms of the modes it names.

## What came from the research notes, and where it is

The genre's research notes (the tradition, the band, the workflow evidence, the catalogue measurements, the sources) were folded on 2026-12-01: every fact a step acts on is in a step doc; the research text and provenance are below.

| Research section | Where it is now |
|---|---|
| What the tradition is (and the Romanian research carried over) | brief.md "What a fanfare is", "Nearest wrong feelings"; groove.md (the drum); palette.md (the percussion) |
| The band | palette.md (line-ups, roles, the reeds' sound); parts.md (roles); groove.md |
| How the tunes are built and played | workflow.md; brief.md; melody.md (periods, tropes, modes); harmony.md; form.md (chain, cue, improvisation); performance.md (ornaments, tonguing, variation) |
| Catalogue measurements | mix.md "What the records measure"; master.md (settings, the curve, the left-out strands); brief.md (length, keys, tempo) |
| Sources | "Research source list" and "Sources" below |

Dropped in the fold: the singing on the records (instrumentals only: a sung verse goes to a lead horn), and dates and calibration history in the step docs.

**Calibration history.** Until 2026-12-01 a fanfare brief was mastered as `--genre joc --strand fanfare` (target `ro_fanfare`, -12 LUFS, `eq` 0.5; measured 2026-11-25 on 105 recordings credited to the band, collaborations included). That entry stays in engine/genres.json for v1 as an alias that masters as this genre (target `fanfare_band` since 2026-12-01).

## The tradition (research notes)

- **Where and since when.** "The Romanian brass band probably began under Habsburg rule"; village taraf musicians of Banat, Transylvania and Moldavia took their local repertoire over to brass instruments, many after military service; "in Moldavia, brass bands dominated village music from around the 1930s"; the musicians of northern Moldavia are mostly Romanian, those of central and southern Moldavia mostly Roma [V: EZ-brass, read through a summarising fetch]. The village of Zece Prăjini (Iași county) has a brass tradition "dating to the 1860s" and four bands that compete [V: NG].
- **Who plays.** "Professional EMR [East Moldavian Roma] musicians have historically worked in an oral and hereditary tradition, passed along the male kinship line within families" [V: TOL p. 57, citing Cosma 1996]. Older players learned "with the ears, from my father and grandfather"; the young now attend music schools and read [V: NG]. The members of Fanfare Ciocărlia have "a background in military brass bands" [V: OSU, citing Szeman 2009].
- **What for.** Weddings, baptisms and funerals [V: FCW; A38]; a party where players from Zece Prăjini "performed continuously for approximately eleven hours" [V: TOL p. 72]; a regional custom that the band learns each wedding guest's favourite march and plays it as the guest arrives [V: SL31]. "There tends to be a repertory (in continuous development) for weddings, for funerals, for baptisms", and another for the Western stage [V: TOL p. 56].
- **The decline.** Since 1989 and the electric keyboard the local bands of one area fell "from about a dozen to three" [V: SL31]; "Roma ensembles across Romania are being replaced by a new generation of smaller ensembles of two to five (usually young) musicians playing with synthesizers ..., drum machines, and a melody instrument" [V: TOL p. 8, footnote 3]. That newer sound is manele and is **not this genre**.

### Carried from the Romanian research

From the `romanian` genre's research ("Regions, scenes and eras", 2026-11-25), copied so this genre stands alone [R]:
- "**Brass fanfares** (trumpets, tenor and baritone horns, tubas, clarinets, saxophones, bass drum) dominated village music from the 1930s, mostly in central and northern Moldavia; taragot, accordion and electronic keyboard joined in the 1980s [S: EZ-brass; FCW; RTM]. The Moldavian drum kit 'jaz': a bass drum with cymbals, sometimes a snare [S: RTM 'Membranophones']."
- The scene row: "**Fanfare** | Moldavian villages from the 1930s; also Banat and Transylvania | trumpets, tenor and baritone horns, tubas, trombone, clarinets, saxophones, bass drum; 12-13 players; 'fiery', fast | hora, sârba, bătută played fast; a march for each guest; bagpipe imitations; tunes from radio and film | [S: EZ-brass; FCW; SL31]".
- Eras: "the brass fanfare dominates Moldavian villages 'from around the 1930s'"; "tarafs and fanfares reach the world-music market (Taraf de Haïdouks; Fanfare Ciocărlia from 1996)".
- Lead instruments by scene: "Clarinet, taragot, saxophone (single-reed leads): ... the fanfares"; "Brass (trumpet, tenor and baritone horns, tuba, trombone): the fanfare".
- Recording: "world-music CDs of the 1990s-2010s (Fanfare Ciocărlia's debut was recorded in Electrecord's Bucharest studio for a Berlin label) [S: FCW]"; a Moldavian village brass record is described as "rather compressed" [S: SL31].
- The percussion: "medium sized drums with two skins and a cymbal mounted on the top", struck "with a wooden mallet on one skin and with a thinner stick on the rim or cymbal" [R: the joc țigănesc research, from eliznik]; the engine's `toba` models it [R: the engine manual].

## The band

| Source | Line-up |
|---|---|
| TOL p. 8 (fn 3) [V] | "clarinets and saxophones, trumpets, tenor and baritone horns, and a tuba or euphonium, as well as a bass drum with a little cymbal" |
| Fanfare Ciocărlia, *Gili Garabdi* credits [V: BC] | 3 trumpets (all three also sing), 2 clarinets (one doubling alto saxophone), 1 alto saxophone, 2 tubas, 1 tenor horn, 1 baritone horn, 1 large drum, 1 percussion: 12 |
| Fanfare Ciocărlia today [V: FCW] | 4 trumpets, 2 saxophones (one also clarinet), 2 tubas, tenor horn, baritone horn, bass drum, percussion: 12 |
| Valea Mare (Vaslui), Ethnophonie 31 [V: SL31] | 13 players |
| A party band from Zece Prăjini [V: TOL p. 72] | "the eight-piece ensemble", guided by two saxophonists |
| Fanfara Shavale [V: A38] | 3 trumpets, clarinet, 2 saxophones, 2 tubas, euphonium, drums: 12 with singers |

**Roles.** "Melody is led by clarinet, trumpet, and bugles. Tubas, trombone, and big drum provide the accompaniment" [V: EZ-brass, as summarised by the fetch]. At a farewell march "tubas, baritone horns, trumpets, and a clarinet took their places in sections" [V: NG]. A reviewer hears "tubas and baritone horns puff at different tempos to create a polyrhythmic pistonlike underpinning that all but relegates the drums to ornamental status" (Miami New Times, as quoted in a search result: the page itself refused the fetch, so this is **not** verified). No source read in this session describes the tenor and baritone horns' afterbeat figure note by note: that part of the accompaniment is taken from the lăutar dance band ("bass on the beats, chords on the afterbeats", the *estam*) [R: the joc țigănesc groove research] and is marked [I] wherever a rule rests on it.

**The sound of the reeds.** Players use "thin reeds, bright-sounding mouth-pieces" and an embouchure with the mouthpiece simply between the lips; one respected saxophonist played "an old student model Conn saxophone" with a metal mouthpiece and "size 1 reeds, which projected a loud, thin bright sound through the horn" [V: TOL pp. 60-62].

## How the tunes are built and played (the workflow evidence)

All from Toledo's fieldwork in Zece Prăjini in 2006, with lessons from the saxophonists of Fanfare Ciocărlia and Fanfare Shukar [V: TOL, read from the PDF's text layer; page numbers are the thesis's].

1. **The dance and the key are the agreement.** Asked how a band plays for hours without naming pieces, a player answered "that all musicians are quite familiar with the traditional repertoire, and that all it takes is indicating the dance style (Hora, Manea, Sirba, Batuta, etc.), and the starting tonality" (p. 57). Players name tonalities in concert pitch, whatever their instrument's transposition (p. 86, fn 102).
2. **The tune comes first and is a given.** "Most traditional pieces, particularly in the Hora style, are often made up of pre-composed melodies, which are arranged and developed to performer's taste and ability" (p. 57). Tunes are learned by imitation: "Daniel would play passages from pieces, and, as was a customary learning process in Zece Prăjini, I imitated"; when that failed "he would sing the melody to me" (p. 60).
3. **The harmony is light.** "The musical complexities in these dance styles lie mostly in the melodic line, while harmonizations tend to play a less prominent role than in Western common practice (particularly on the Manea)" (p. 70). "The use of non-chord tones is minimal"; the melody "often emphasizes the third, fifth, or tonic of the harmonic progression" (pp. 71, 74).
4. **The pulse is the band's.** "In both the Roma ... and ethnic Romanian Hora, the duple meter of the accompanying pulse is always clear and fixed" (pp. 71-72).
5. **The form is a chain of periods.** Players "alternated in assembling together four-beat and eight-beat melodic phrases one after the other" (p. 72). A period is an antecedent and a consequent; in one transcription "the antecedent and consequent are made up of two-bar each, forming eight-bar periods"; in another "periods made up of 4 and 6 bars", with "the antecedent closing on the third or fifth degree of the harmonic progression, and the consequent concluding on the tonic, making each period pronounced" (p. 74). Periods are "often symmetrical" (p. 73). Roma ensembles "may often assemble several musical periods into one long piece" and "play a number of tunes in sequence without a break" (p. 73, citing Pettan 1992).
6. **Strains move by key.** The transcribed hora from the band's repertoire sits in A major and restates its periods in E major, F♯ minor, D major, B minor and G major; its Western analysis: "I – V – vi – IV – I – ii – VII – IV – V – (Improvisation: v – i – IV – v) v – IV – V – III – I – III – I" (pp. 74-77).
7. **A cue leads to the improvisation, over a held groove.** "A two-bar 'cue' over E-major harmony that repeats four times. This phrase serves to guide the ensemble to an improvisation section" (p. 76); the section "moves between E-minor and A-minor harmony ... i – iv – i – iv – i – VII – i" (p. 76). "The improvisation section allows soloists to improvise, while the accompanying instruments continue performing the piece's rhythmic and harmonic groove ... This section can go on as long as the soloist wishes, and can also modulate to other tonal centres" (p. 114, on an arrangement in the style). Two soloists "alternate improvisations" and one improvises "diatonically with pre-composed tropes" while the other holds the melody (pp. 90-91).
8. **Ornaments are added to a plain line.** A player "conceptualized ornaments as something that could be added or taken away from the melodic line"; asked to play "straight", he played "without ornaments" (p. 66). The kinds: "grace-notes, trills, and mordents" (p. 66); a grace is "a quick appoggiatura a diatonic tone or semitone apart"; a trill slurs between neighbours with the upper note emphasised and lasts the value of the note it sits on; a mordent is "a rapid alternation with the diatonic note above" (p. 67). They "seem to be employed whenever there is space in the melodic line, mainly on quavers or notes with longer duration" and are "performed at great speed" (p. 66).
9. **Fast playing is tongued.** "One of the virtuosic characteristics of the EMR tradition involves performing phrases at fast tempos with staccato", by double tonguing (pairs of semiquavers, "ta-ca" or "di-gui") and triple tonguing (groups of three, "ta-ca-ta" or "di-gui-di") (pp. 64-65). And it is clean: "they cannot play clean. This is the thing about my playing; I always try to play clean" (p. 66).
10. **Each repeat differs.** A player "would change his rendition every time we performed this piece together, harmonizing at different points and varying or developing with diatonic pre-composed tropes" (p. 97, fn 107).

**Melody facts** [V: TOL pp. 71-86]: "Intervals larger than a 3rd are not common in either the Hora or Manea (unless to emphasize tonic-dominant movement)"; passing tones, neighbour tones and appoggiaturas are the usual non-chord tones; recurring tropes of three and four notes (four semiquavers, three descending by step and one ascending; a quaver and two semiquavers; two semiquavers rising by step and a quaver with a mordent).

**Modes** [V: TOL pp. 71, 83-86]: the "ethnic Romanian" hora "mainly using major and minor modes"; the Roma hora (*hora țigănească*, *hora lăutărească*) "often using Turkish-type modes". The Hicaz mode (an augmented second between the flat second and the natural third) as these players use it has a tempered flat second, a lowered sixth, and a seventh they "at times sharpen ... mainly when used as a leading tone"; the raised-fourth mode, which "lends itself less well to harmonization" and is "frequently accompanied only by tonic drones" (quoting Manuel 1989); a mixture of Hicaz and Phrygian on one centre. A manea was harmonised "I – II – I" in its first part and by a circle-of-fifths sequence "i – iv – VII – III – VI – ii° – V – i" in its second (p. 86).

**Dance types** [V: TOL pp. 56-57, 82-83; R: the Romanian research]: hora, sârba, bătută, manea; local names for borrowed styles (*bulgărească*, *rusască*, *rumba*); the manea "usually begin[s] with accompanying instruments announcing a syncopated Arab- or Turkish-related" rhythm (the *çiftetelli*, after Garfias 1984). From the repo's Romanian research [R]: the sârba is a fast 2/4 with triplet melodies; Moldavian dancing has "syncopated stamps on the weak beat"; asymmetric dances of the region (the *ostropăț* in 2+2+3, the *șchioapa*) exist and are **not** researched here.

**Repertoire beyond the village.** "The EMR repertory consists of contrasting styles influenced by Romanian and Western pop tunes, Romanian and Romanian Roma traditional music, jazz, Latin, and what they refer to as Manea" (p. 56); the band's records carry "Born to Be Wild", the "James Bond Theme", "Caravan" and "Summertime" [V: FCW]. "EMR music is primarily instrumental" (TOL p. 70, fn 87); lyrics, where there are any, are "usually in either Romani or Romanian", sung by the trumpet players or by guests [V: FCW; BC].

**Speed.** "Fast, high-energy music with complex rhythms", with "high-speed staccato clarinet, saxophone, and trumpet solos" [V: FCW]; concert listings claim "up to 200 beats per minute" [V: A38]; a concert review: "dizzyingly uptempo horn riffs", tunes "uptempo, minor-key, and thoroughly danceable", endings on "a long, slightly dissonant, unresolved chord" [V: PULP]. No source gives a measured tempo per dance.

## Catalogue measurements

Measured 2026-12-01 the way the other genres were ([data/README.md](../../../data/README.md); `tools/catalogue_stats.py albums fanfare`, `tools/refcurve.py catalogue`): MusicBrainz releases joined to AcousticBrainz low-level data (CC0, Essentia analysis of users' files, collection ended in 2022; no audio is downloaded). Loudness is estimated from ReplayGain (LUFS ≈ -23.7 - RG, ±1-2 dB); tempo and key are Essentia's estimates; "dyn. complexity" is Essentia's `dynamic_complexity`. The reference list is `albums.fanfare` in data/catalogue_references.json, the target entry `fanfare_band`.

**What was reused.** The `romanian` research measured a fanfare proxy on 2026-11-25: every recording credited to the artist Fanfare Ciocărlia (105 with data, releases 1997-2016), which became the curve `ro_fanfare` (-11.7 est. LUFS, dynamic complexity 3.0, median length 3:18). **What was added:** the same band by album, in three strands, so that the band's own records can be told from its collaborations; per-album length, tempo, loudness and key; dynamic complexity per strand; and a second band as a comparison.

| Strand | Album (MusicBrainz release) | Tracks (with data) | Median length (middle half) | Under 2:00 | Tempo estimate, median (range) | Est. LUFS median (range) | Minor keys |
|---|---|---|---|---|---|---|---|
| band | Fanfare Ciocărlia, *Radio Pașcani* (1998, 0e95e544) | 23 (23) | 2:09 (1:24 to 3:04) | 11/23 | 109 (92 to 178) | -12.0 (-23.8 to -10.5) | 14/23 |
| band | *Baro Biao: World Wide Wedding* (1999, f136031e) | 18 (18) | 2:51 (2:05 to 3:55) | 5/18 | 114 (92 to 178) | -13.2 (-14.3 to -12.2) | 12/18 |
| band | *Iag Bari* (2001, c31fc81f) | 18 (14) | 2:48 (2:21 to 3:39) | 4/18 | 120 (92 to 172) | -10.8 (-28.3 to -9.8) | 9/14 |
| band | *Gili Garabdi* (2005, 9919908d) | 17 (8) | 3:57 (3:27 to 4:22) | 1/17 | 115 (110 to 140) | -14.2 (-16.0 to -10.3) | 5/8 |
| band | *Onwards to Mars!* (2016, 05403e29) | 14 (14) | 3:04 (2:24 to 3:42) | 0/14 | 130 (90 to 178) | -11.2 (-12.3 to -8.1) | 11/14 |
| guests | *Queens and Kings* (2007, 5e80ba68; guest singers) | 14 (13) | 3:35 (3:01 to 4:04) | 1/14 | 113 (96 to 165) | -10.2 (-12.3 to -9.0) | 13/13 |
| guests | *Balkan Brass Battle* (2011, 7873b54e; with a Serbian brass band) | 13 (13) | 3:34 (3:12 to 4:10) | 1/13 | 120 (105 to 150) | -18.6 (-34.6 to -17.3) | 8/13 |
| guests | *Devil's Tale* (2014, 436beef6; with a guitarist) | 12 (12) | 3:14 (2:53 to 3:52) | 0/12 | 130 (100 to 160) | -11.6 (-12.3 to -9.6) | 11/12 |
| urban_hybrid | Mahala Raï Banda, *Mahala Raï Banda* (2004, 30a99b15) | 12 (12) | 4:16 (4:06 to 4:43) | 0/12 | 124 (94 to 166) | -11.2 (-13.7 to -9.8) | 7/12 |
| urban_hybrid | Mahala Raï Banda, *Ghetto Blasters* (2009, a8e6e433) | 13 (13) | 3:26 (3:18 to 3:43) | 0/13 | 126 (95 to 178) | -8.5 (-15.6 to -7.4) | 10/13 |

Tempo estimates are folded into 90-180.

| Strand | Tracks (with data) | Length, median (middle half) | Est. LUFS, median (middle half) | Dyn. complexity, median (middle half) | Raw tempo estimate, median (middle half) | Minor keys |
|---|---|---|---|---|---|---|
| **band** (the target) | 90 (77) | **3:00** (2:12 to 3:54) | **-12.2** (-13.7 to -11.2) | **3.2** (2.7 to 4.0) | 115 (109 to 137) | 51/77 |
| guests | 39 (38) | 3:26 (3:02 to 4:07) | -11.8 (-17.6 to -10.4) | 3.2 (2.4 to 4.0) | 119 (109 to 141) | 32/38 |
| urban_hybrid | 25 (25) | 3:56 (3:24 to 4:18) | -9.9 (-11.7 to -8.5) | 2.8 (2.6 to 3.4) | 124 (111 to 148) | 17/25 |

**The curve `fanfare_band`** (engine/targets.json; 77 tracks, 5 releases, 1998-2016; 12% of the files lossless; fit residual mean 0.65 dB), dB re 1 kHz: 31.5 Hz -25.5, 40 -17, 50 -8.5, 63 -1.5, 80 +2, 100 +2, 125 +0.5, 160 -0.5, 200 -0.5, 250 0, 315 0, 400 0, 500 0, 630 -1, 800 -0.5, 1k 0, 1.25k 0, 1.6k -1, 2k -1.5, 2.5k -2, 3.15k -3, 4k -5, 5k -8, 6.3k -10, 8k -11.5, 10k -14.5, 12.5k -18.5, 16k -22.5. The 31.5-40 Hz values rest on one Bark band and the smoothness term (about ±3 dB), 16 kHz on nine lossless files (not fitted to them: fewer than 20). Interquartile spread per band: 2-3 dB at 400 Hz-2 kHz, 4-6 dB at 40-250 Hz, **5-8 dB from 3 kHz up**.

**Findings.**
1. **The old proxy holds.** `ro_fanfare`, read through the same Bark analysis, lies within **1.5 dB** of the band strand's medians in every band from 32 Hz to 15.5 kHz (mean 0.6 dB). The new curve is the same sound with a cleaner definition (the band's own albums). It is 3-5 dB lower at 31.5-50 Hz than `ro_fanfare`, inside the stated ±3 dB uncertainty of that region.
2. **The collaborations are brighter.** Against the band strand the guests strand is 3-3.5 dB higher from 5 kHz up and 1.5-2 dB higher at 100-250 Hz; the urban hybrid (brass with violins, accordion and a drum kit) is 3.5-8 dB higher from 5 kHz up and 2.3 dB louder. They are left out of the target, and the hybrid is outside the genre ("What does not belong here" above).
3. **Against the neighbours** (curves in engine/targets.json): the fanfare is 3-5.5 dB brighter than `joc_taraf` from 3 kHz up and 0.5-3 dB lighter at 100-630 Hz; against `ro_fusion` it is 3.5-7 dB darker from 5 kHz up and 6.5-11.5 dB lighter at 50-63 Hz (more below, where both curves are uncertain). A brass band with a big drum and tubas has a low end at 63-100 Hz and nothing under it.
4. **Loudness -12.2 est. LUFS**, between the taraf (-13.1) and fusion (-10.9); dynamic complexity 3.2, as steady as pop masters: the normal dynamics path, not `keep`.
5. **Length 3:00** (middle half 2:12 to 3:54); 21 of 90 album tracks run under 2:00 (interludes and short dances).
6. **Keys** (Essentia estimates, band strand): G minor 15, F major 15, D minor 8, B♭ major 7, F minor 7, F♯ minor 6 of 77; 51 of 77 minor. Flat concert keys dominate, as B♭ and E♭ instruments would have it [I].
7. **Tempo is not settled by this data.** The raw estimates cluster at 100-120 (37 of 77 tracks) and again at 140-180 (17 of 77). Essentia often reports half or double time, the romanian research already found that the estimates "don't separate the scenes", and the sources speak of extreme speed. The genre's tempo range (quarter = 100-200 in 2/4) is therefore **hand-tuned**: wide enough to hold both clusters and the listings' claim.

**What could not be measured.**
- **Other village bands.** MusicBrainz lists Fanfare Savale (*Speed Brass of the Gypsies*), Fanfara Zece Prăjini (the Ethnophonie and Buda records of the peasant band, 1994-2004), Fanfare Vagabontu and Fanfara din Cozmești; **none of the recordings checked has AcousticBrainz data** (0 of 107 tracks on the six releases of the first three; no release of the fourth was checked). The target stands on one band. This is a gap in the open data, not a network block.
- **2017 onwards.** AcousticBrainz ended in 2022 and has nothing for the band's 2021 and 2025 albums.
- **True peak, LRA, PLR, stereo width.** AcousticBrainz has none of them. A measurement on bought lossless files (`tools/refcurve.py measure`) would give them; none were available.

## Research source list

- **TOL** [V]: A. Toledo, *World Music, Creative Reinterpretation, and the East Moldavian Roma Tradition*, PhD thesis, Goldsmiths, University of London, 2013. https://research.gold.ac.uk/id/eprint/9691/ (the PDF's text layer was read 2026-12-01; the transcriptions are images and were not read; fieldwork in Zece Prăjini in 2006, lessons with saxophonists of Fanfare Ciocărlia and Fanfare Shukar). The thesis focuses on the saxophone line: it says little about the accompaniment.
- **EZ-brass** [V, through a summarising fetch that would not quote at length]: eliznik, "Brass and 'fanfare'": https://eliznik.org.uk/traditions-in-romania/traditional-music/brass-and-fanfare/
- **FCW** [V]: Wikipedia, "Fanfare Ciocărlia": https://en.wikipedia.org/wiki/Fanfare_Cioc%C4%83rlia
- **SL31** [V]: Songlines, review of *Peasant Brass Bands from Moldavia* (Ethnophonie, Collection of Traditional Musics 31): https://songlines.co.uk/review/collection-of-traditional-musics-31-peasant-brass-bands-from-moldavia
- **BC** [V]: the band's own page for *Gili Garabdi* (credits, "There is no sheet music"): https://fanfareciocarlia.bandcamp.com/album/gili-garabdi-2
- **NG** [V]: National Geographic, "Roma Rhapsody": https://www.nationalgeographic.com/travel/article/great-read-roma-rhapsody
- **A38** [V]: a venue's page for Fanfara Shavale (promotional text; the tempo claim is not a measurement): https://www.a38.hu/en/artist/fanfara-shavale
- **OSU** [V]: a university course blog citing Szeman 2009 and the label's page: https://u.osu.edu/musicoftheworld/2023/12/17/brass-from-the-past-how-romani-traditions-shape-modern-balkan-brass
- **PULP** [V]: concert review, Ann Arbor District Library "Pulp": https://pulp.aadl.org/node/344265 ; album review of *Onwards to Mars!*: https://www.allaboutjazz.com/onwards-to-mars-fanfare-ciocarlia-asphalt-tango-review-by-bruce-lindsay.php
- **CREM** [V]: the archive record of *Peasant Brass Bands From Moldavia / Fanfares paysannes de Moldavie* (Ethnophonie CD-002; recorded in Zece Prăjini, August 1997; booklet by S. Rădulescu, 40 pages): https://archives.crem-cnrs.fr/archives/collections/CNRSMH_E_2001_001_002/ . The booklet itself was not available.
- [R] the Romanian research (regions and scenes, the first fanfare measurement, its sources RTM = Wikipedia "Romanian traditional music" and EZ-* = eliznik.org.uk pages); the joc țigănesc research (the lăutar dance band's accompaniment, Rădulescu 1993); the v1 mastering notes "Era targets" (method and limits); docs/v2/instrument-research.md; docs/MANUAL.md (`brass`, `woodwind`, `sax`, `toba`).
- **Not read, would settle open points:** S. Rădulescu's booklets to Ethnophonie CD-002 and CD-031 (the accompaniment formulas of the brass band); R. Garfias, "Survivals of Turkish Characteristics in Romanian Musica Lautareasca" (1981) and "Dance among the urban Gypsies of Romania" (1984); M. Beissinger 2001, 2007 (the manea); S. Pettan 1992. Pages that refused the fetch: Miami New Times (403), the Kennedy Center (403), NPR (503), Japan Times (paywall).

## Sources

The ids that the step and review docs cite (`[R S3]`: the evidence tag, then the id). Tags as in [docs/steps/README.md](../../steps/README.md) "Evidence labels". The v1 documents named here were retired on 2026-12-01 when their knowledge was folded into this folder; they are in git history.

Where a row below names one of the retired shared v1 docs, its content now lives here: "the v1 lessons" (log, sessions, remix pass) in [docs/steps/SOURCES.md](../../steps/SOURCES.md) S3 ("Lessons across genres", "v1 session lessons") and S4 ("Remix pass"); "the v1 production" guide or notes in [docs/steps/SOURCES.md](../../steps/SOURCES.md) "Production research" (S9, S10, S17, S22, S23; its section 3 and checklist in [docs/agents/genre-research.md](../../agents/genre-research.md)); "the v1 mastering" guide or notes in [docs/agents/mastering.md](../../agents/mastering.md) (era targets in [docs/agents/genre-research.md](../../agents/genre-research.md)). The full v1 texts are in git history.

- **S1** [V] EZ-brass
- **S2** [V] NG
- **S3** [R] the Romanian research (eliznik, Wikipedia "Romanian traditional music", FCW, SL31; 2026-11-25), as carried in "Carried from the Romanian research" above
- **S4** [V] TOL p. 57. Notes: "all it takes is indicating the dance style ... and the starting tonality"
- **S5** [V] FCW
- **S6** [V] TOL p. 72
- **S7** [V] SL31
- **S8** [V] TOL p. 56
- **S9** [V] TOL p. 82
- **S10** [V] PULP
- **S11** [V] TOL p. 8
- **S12** [V] TOL pp. 56-57
- **S13** [R] listings claim "up to 200 beats per minute" (A38; the catalogue measurements ("Catalogue measurements" above), finding 7)
- **S14** [R] the catalogue measurements ("Catalogue measurements" above)
- **S15** [R] the catalogue measurements ("Catalogue measurements" above), finding 6 (keys)
- **S16** [V] TOL p. 86
- **S17** [R] [master.md](master.md)
- **S18** [V] OSU
- **S19** [R] the joc țigănesc research's list of wrong sounds ("a fanfare (trumpets, tuba, Kočani-style čoček), 'Balkan party' clichés")
- **S20** [V] TOL pp. 71-72. Notes: "the duple meter of the accompanying pulse is always clear and fixed"
- **S21** [R] the catalogue measurements ("Catalogue measurements" above) (length measured; tempo range hand-tuned)
- **S22** [R] the catalogue measurements ("Catalogue measurements" above), finding 6 (keys)
- **S23** [R] the catalogue measurements ("Catalogue measurements" above), finding 2
- **S24** [V] TOL p. 66. Notes: "mainly on quavers or notes with longer duration"; "I always try to play clean"; "whenever there is space"
- **S25** [V] TOL pp. 72-74
- **S26** [V] TOL p. 74. Notes: "the consequent concluding on the tonic"; "the consequent concluding on the tonic, making each period pronounced"
- **S27** [V] TOL p. 73
- **S28** [V] TOL pp. 71-77
- **S29** [V] TOL pp. 71, 83-86
- **S30** [V] TOL p. 84
- **S31** [V] TOL p. 71. Notes: "the use of non-chord tones is minimal"; "Intervals larger than a 3rd are not common ... (unless to emphasize tonic-dominant movement)"
- **S32** [V] TOL. Notes: "clear and fixed"
- **S33** [V] TOL pp. 74-77, 86
- **S34** [V] TOL pp. 75-77
- **S35** [R] the Romanian research's rhythm cells (the sârba's triplets over the duple beat)
- **S36** [V] TOL pp. 64-65
- **S37** [R] palette.md
- **S38** [R] docs/MANUAL.md
- **S39** [R] [workflow.md](workflow.md)
- **S40** [V] BC
- **S41** [R] docs/v2/instrument-research.md. Notes: "no true section recordings: build from solo samples"
- **S42** [R] the Romanian research's instrument ranking for the fanfare (librarian)
- **S43** [I] inference
- **S44** [R] MANUAL.md `toba`
- **S45** [V] TOL p. 62
- **S46** [V] the line-ups ("The band" above)
- **S47** [R] the measured curve has its low end at 63-100 Hz and falls steeply under it (the catalogue measurements ("Catalogue measurements" above))
- **S48** [R] the catalogue measurements ("Catalogue measurements" above), finding 3
- **S49** [R] the Romanian research (FCW: the debut recorded in a Bucharest studio; SL31: a village record "rather compressed")
- **S50** [R] [workflow.md](workflow.md) "Lead modes"
- **S51** [V] TOL p. 70. Notes: "harmonizations tend to play a less prominent role"
- **S52** [V] TOL pp. 71, 74
- **S53** [V] TOL pp. 74-77
- **S54** [V] TOL pp. 76, 91
- **S55** [V] TOL p. 85, quoting Manuel 1989
- **S56** [V] TOL p. 114. Notes: "the accompanying instruments continue performing the piece's rhythmic and harmonic groove"; "the accompanying instruments continue performing the piece's rhythmic and harmonic groove"
- **S57** [V] TOL p. 76. Notes: "i – iv – i – iv – i – VII – i"; "a two-bar 'cue' over E-major harmony that repeats four times"
- **S58** [V] TOL pp. 85-86
- **S59** [R] the lăutar dance band's afterbeat (the *estam*), as the joc țigănesc research describes it
- **S60** [R] docs/MANUAL.md `toba`
- **S61** [R] docs/steps/README.md
- **S62** [R] the v1 lessons 019
- **S63** [V] TOL p. 77
- **S64** [V] TOL pp. 76, 90-91, 114
- **S65** [R] brief.md
- **S66** [R] hand-tuned there
- **S67** [V] TOL pp. 72-77
- **S68** [V] TOL pp. 76, 114
- **S69** [V] TOL pp. 72, 97
- **S70** [R] the lăutar dance band's bass figure, as the joc țigănesc research describes it
- **S71** [V] TOL p. 97. Notes: "harmonizing at different points"
- **S72** [V] TOL pp. 90-91
- **S73** [R] engine/genres.json `fanfare`
- **S74** [R] [palette.md](palette.md)
- **S75** [V] TOL pp. 64-67, 90-91, 97
- **S76** [I] the layer convention of this genre
- **S77** [I] the lists are not read by a check yet, see README "Open issues" 6
- **S78** [V] TOL pp. 62, 86
- **S79** [V] TOL pp. 66-67
- **S80** [V] TOL p. 67
- **S81** [R] [workflow.md](workflow.md) "Who owns the variation"
- **S82** [V] TOL pp. 90-91, 121-122 for the thesis author's own practice
- **S83** [R] [form.md](form.md)
- **S84** [R] the engine limits in [palette.md](palette.md)
- **S85** [R] measured: 77 tracks of Fanfare Ciocărlia's five own albums, 1998-2016 (data/catalogue_references.json `albums.fanfare`, strand `band`)
- **S86** [R] genres.json

Full citations, as the step docs listed them:

*brief.md*

[V] TOL, FCW, SL31, NG, A38, OSU; [R] the genre's research notes section 4; the genre's research notes; the genre's research notes (tradition).

*form.md*

[V] TOL; PULP (a concert review and a record review).

*groove.md*

[V] TOL, EZ-brass; [R] docs/genres/joc_tiganesc/groove.md; docs/MANUAL.md (`toba`); the v1 lessons (019).

*harmony.md*

[V] TOL (Toledo 2013; it quotes Manuel 1989 on modal harmonisation, which was not read).

*master.md*

[R] the genre's research notes section 4; engine/genres.json (`fanfare`; `joc.master_by_strand.fanfare` for the history); engine/targets.json (`fanfare_band`, `ro_fanfare`); the v1 mastering notes "Era targets" (method).

*melody.md*

[V] TOL; [R] the genre's research notes; docs/MANUAL.md.

*mix.md*

[R] the genre's research notes section 4 (catalogue measurements); engine/targets.json (`fanfare_band`, `joc_taraf`, `ro_fusion`); engine/genres.json (`fanfare`). [V] SL31.

*palette.md*

[V] TOL, BC, FCW, SL31; [R] docs/v2/instrument-research.md (sections 3-5, the `fanfare_brass` row); docs/MANUAL.md (`brass`, `woodwind`, `sax`, `toba`); the genre's research notes section 4.

*parts.md*

[V] TOL, EZ-brass, NG, BC; [R] docs/genres/joc_tiganesc/groove.md, parts.md; docs/MANUAL.md.

*performance.md*

[V] TOL; [R] docs/MANUAL.md (`sax`, `brass`, `woodwind` articulations); the genre's research notes section 4.
