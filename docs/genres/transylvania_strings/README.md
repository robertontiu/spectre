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
- **Measured targets.** Its own curve (`transylvania_strings`, 38 tracks) at -16.5 LUFS, against `joc_taraf` at -13 and `ro_fusion` at -11: the scene's records read 2-3.5 dB lighter at 50-183 Hz and 2.5-3.5 dB brighter at 5-10 kHz than the taraf's (the genre's research notes).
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
| Maramureș and Oaș (violin, zongoră, dobă) | a strummed guitar and a drum, no bass | no genre yet (in the `romanian` research) |
| Bihor and Crișana (horn violin, a second violin accompanying) | another lead instrument and accompaniment | no genre yet |
| southern Transylvania and Banat (saxophone, taragot, accordion) | wind leads | no genre yet |
| the Muntenian taraf, the lăutar wedding dance | cobza, guitar or cimbalom afterbeat, percussion, the augmented-second modes | `joc_tiganesc` |
| the brass band | | `fanfare` |
| folk material over a trap beat | | `romanian` |
| the restaurant "Gypsy orchestra", magyar nóta, the concert folk orchestra | an urban manner: cimbalom and clarinet, a chord to every beat, arranged | no genre |
| a revival band's arranged suite with koboz, bagpipe, flute or a studio rhythm section | more than the string band | the brief may ask; it is a deviation here |

## Lead mode (V2 section 9)

Default: the violin. Wordless whoops and calls are instruments. `vocal_ready`: the band without the violin and a guide melody. There is no `voice` mode (removed 2026-12-01 with voice work: Spectre makes instrumentals only); a sung dance is played by the fiddle, more cantabile. Details and sources: [workflow.md](workflow.md) "Lead modes".

## Instrument roles and the pool

`engine/genres/transylvania_strings/pool.json`. The librarian's ranking is in [docs/v2/instrument-research.md](../../v2/instrument-research.md) (section 3, the rows "violin primas lead", "viola contra", "double bass").

| Role | In the pool | Ranked candidates (librarian) | State |
|---|---|---|---|
| `lead`, `second_violin` | own `violin` | `own_synth` > `vsco2ce` > `iowa_mis` | a real model; never compared with a village fiddle; the VSCO solo violin was rated negative (2026-12-01) |
| `comp` (kontra) | own `strings`, a stand-in | "viola contra": `own_synth` > `iowa_mis` (single notes only) | **missing**: nothing plays three bowed strings as a chord with a stroke |
| `bass` | `contrabass.vsco` (VSCO 2 CE bowed solo contrabass, rated positive; fallback own `cello`); `bass_plucked`: own `upright` | `meatbass` > `vsco2ce` > `iowa_mis` | an orchestral bass on steel strings, not a village bass (pool `wanted`); Meatbass bowed rated weak (its bow speaks in 0.58 s) |
| `cimbalom` | own `cimbalom` | `own_synth` > `musescore_general` | only where the brief's village has one |
| `calls` | the wordless voice of engine/vox2.py | none | **missing**: a sung voice, not a shout |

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

## What came from the research notes, and where it is

The genre's research notes (its sources, the findings against the owner's brief, the catalogue measurements and the Transylvanian lines carried from the Romanian research) were folded on 2026-12-01: every fact a step acts on is in a step doc, the provenance is below.

| Research section | Where it is now |
|---|---|
| Sources | "Research source list" and "Sources" below |
| What the research verified, changed or could not find | brief.md (the ensemble, the rhythms, "Not found"); palette.md (bass and gardon); groove.md; harmony.md; the table below |
| Catalogue measurements | master.md (settings, the curve, the village cross-check); mix.md (the measured picture); brief.md (lengths); the table below |
| Carried from the Romanian research | brief.md "What this band is, and what it is not" (ensemble, shared repertoire, the hora, țigănește, the southern învârtita); brief R2 (what the genre does not hold); groove.md (românesc, nemțesc); melody.md (stanzas, modes); the section below |

Dropped in the fold: the dancers' sung words and the strigături as singing (instrumentals only; wordless calls stay in parts.md and performance.md), the interim proxy's settings as a live value (kept below as history), and dates and calibration history in the step docs.

**Calibration history.** The master target was the interim proxy `ro_transylvania_revival` (-15 LUFS) while this scene was a strand of `romanian` and `joc_tiganesc`; the new curve replaced it when the genre was split, at -15 LUFS kept from the v1 strand; on 2026-12-01 the owner set -16.5 LUFS, the measured median of the revival albums.

## What the research verified, changed or could not find

| Brief's assumption | Finding |
|---|---|
| a trio or quartet of violin, contra and bass | **confirmed**: "the most common band" [Szalay 2021]; two kontras in the Inner Mezőség [Pávai 1993 p. 94] |
| "gordon / double bass (struck)" | **two instruments, kept apart.** The band's bass (bőgő; Romanian gordună, contrabas) is bowed, with a short bow; it "is used as a percussion instrument: it is beaten with the bow or a stick, or it is plucked" [Szalay 2021]. The **gardon** (ütőgardon), a cello-shaped instrument struck with a stick, is the partner of the fiddle in Csík, Gyergyó and Gyimes only and replaces the bass there; that duo is a different ensemble and is outside this genre |
| "the contra's off-beat chords" | **one of three rhythms.** Off-beat chords are esztam, the rhythm of the fast couple dances. The slow dances and the men's dances are bowed on the pulse, two pulses to a stroke (dűvő) [Pávai 1993; Árendás 2018]. The Romanian research's "românesc" (two chords a stroke) and "nemțesc" (off-beats only) name the same pair [R: "Carried from the Romanian research"] |
| "asymmetric rhythms" | **confirmed, and specific**: a limping slow dűvő, 2-3-2-3 or 4-5-4-5 in the Hungarian slow dances, short-short-long-long in the Romanian ones; Pávai argues against writing it as 10/8 [Pávai 1993 pp. 87-88]. The 10/16 (4+3+3) învârtita of the south is carried from the Romanian research and was not found again |
| "dance cycles / suites" | **confirmed**: cycles by village, from slow to fast ([brief.md](brief.md)); 20-25 minutes in real use [Árendás 2018 ch. 7.4] |
| the contra plays triads | **confirmed, and sharper**: major triads only in the old manner, following the tune's pillar notes; functional harmony in some regions [Szalay 2021; Árendás 2018 ch. 4] |
| Not found | a tempo survey beyond Pávai's ranges; the full order of the Szék cycle; the fiddle's ornament types, vibrato and intonation; the range of the village bass; measured loudness range, true peak or width of any record of this music |

## Catalogue measurements

Method: `tools/catalogue_stats.py albums transylvania_strings` (lengths, tempo and loudness estimates) and `tools/refcurve.py catalogue` (the target curve), on the reference list `albums.transylvania_strings` in data/catalogue_references.json (identifiers only). Data: MusicBrainz (track lists, lengths) joined to AcousticBrainz (CC0; Essentia features of users' own files, collected until 2022; mono; no true peak, no loudness range). Est. LUFS = -23.7 - ReplayGain (±1-2 dB). Measured 2026-12-01. No audio was downloaded.

**The list** was made by searching MusicBrainz for the bands, villages, regions and series the sources name (about 120 release queries, 830 candidate releases), then checking each kept release for AcousticBrainz data.

| Strand | Release | Tracks (with data) | Median length (middle half) | Tempo est. median (range) | Est. LUFS median (range) |
|---|---|---|---|---|---|
| revival | Muzsikás, *The Prisoner's Song* (*Nem arról hajnallik, amerről hajnallott*) (1986; 6b8acd15) | 10 (10) | 4:15 (3:57 to 4:32) | 130 (83 to 163) | -16.5 (-24.0 to -13.6) |
| revival | Muzsikás, *Blues for Transylvania* (*Ősz az idő*) (1990; ac1c0ed2) | 11 (11) | 4:47 (3:42 to 5:02) | 140 (110 to 178) | -16.5 (-21.9 to -12.8) |
| revival | Muzsikás & Márta Sebestyén, *Morning Star* (1997; fb7e7fb3) | 9 (9) | 6:06 (4:30 to 7:17) | 118 (80 to 178) | -14.7 (-17.4 to -12.1) |
| revival | Ökrös Band, *Koszorú* (1994; f973a077) | 9 (8) | 7:38 (5:19 to 9:01) | 127 (92 to 165) | -18.2 (-25.1 to -16.7) |
| compilation | *Romania: Wild Sounds from Transylvania, Wallachia & Moldavia* (1997; e24d9dcc) | 23 (22) | 2:58 (1:44 to 3:36) | 123 (73 to 178) | -14.0 (-20.3 to -9.3) |
| village | Szászcsávás Band, *Transylvanian Folk Music* (0f309f03) and *3* (1998; 52b5002d) | 31 (0) | 3:38 and 3:31 | no data | no data |
| village | A Mácsingók (Magyarpalatka), *Új Pátria 03: Mezőségi népzene* (e13be7d1) | 12 (0) | 4:37 | no data | no data |
| village | Csiszár Aladár and others, *Új Pátria 12: Felső-Marosmenti népzene* (2000; 62821335) | 13 (0) | 3:53 | no data | no data |
| village | Utolsó Óra, *Szilágysági népzene* (1999; 7abd01e6) | 19 (0) | 2:39 | no data | no data |
| village | Taraf de Soporul de Cîmpie, *Roumanie: Quatuor à cordes de Transylvanie* (1993; a097d5ae) | 10 (0) | 3:37 | no data | no data |
| village | *Musiques de Transylvanie* (1989; 2f2d66f7), *Musiques hongroises de Transylvanie* (2001; fce0324a), *Roumanie: La vraie tradition de Transylvanie* (1981; 4a366830) | 43 (0) | 3:45, 10:04, 2:01 | no data | no data |
| village | the village band of Lőrincréve, *Maros menti táncmuzsika* (1986; b4ecdcfc) | 14 (0) | 2:20 | no data | no data |

Strand summaries (median, middle half): **revival** 39 tracks, length 4:57 (4:09 to 6:49), tempo estimate 131 (110 to 152), est. LUFS -16.5 (-17.7 to -15.2), dynamic complexity 3.5 (3.0 to 4.6), minor keys 8 of 38, no lossless file. **village** 142 tracks, length 3:18 (2:07 to 5:33), no other data.

**What it shows**
- **The catalogue holds no village band.** None of the 142 tracks on the ten village and field releases has AcousticBrainz data, and the service took no new data after 2022. The only measurable records of this music are those of dance-house revival bands from Hungary. A real village target needs local measurement of bought records (`tools/refcurve.py measure`).
- **The old proxy mixed two ensembles.** `ro_transylvania_revival` (the whole catalogues of Muzsikás and Kálmán Balogh, 69 tracks with data) was 46 string-band tracks and 23 of a cimbalom band; the latter read 2.4 to 4.4 dB heavier at 32-97 Hz. The album list above drops it and is named in identifiers that reproduce.
- **The new curve is close to the old.** Bark-band medians of the 38 tracks lie within 2.2 dB of the old set's from 32 Hz to 15.5 kHz (largest: -2.2 dB at 2.0-2.3 kHz, +1.8 dB at 400-500 Hz). The target `transylvania_strings`, dB re 1 kHz: 50 Hz -9.5, 63 -3.5, 80 +0.5, 100 +2, 125 +1, 160 -0.5, 250 +1, 400 +3, 500 +3, 800 +1, 1.6 kHz -2, 2.5 k -4, 4 k -6, 5 k -9, 6.3 k -12, 8 k -14.5, 10 k -17.5, 12.5 k -23 (fit residual at most 1.2 dB; 31.5-40 Hz and 16 kHz rest on the smoothness term).
- **A cross-check on four village tracks.** The compilation holds two tracks each by the bands of Hodac (upper Mureș) and Mociu (the Transylvanian Plain) (`village_recordings` in the data file). Against the revival set they are 2 to 5 dB darker from 3.7 kHz up, 3.5 to 4 dB fuller at 183-398 Hz, 4.5 dB leaner at 140-183 Hz, louder (est. LUFS -13.3, range -14.6 to -12.1), shorter (2:42 to 3:15) and steadier (dynamic complexity 2.8 to 3.0). Four tracks from one mastering are a direction, not a target.
- **Lengths.** Village records run shorter than the revival albums (3:18 against 4:57): single dances or short pairs against arranged suites. The brief's range (2:00 to 7:00) covers both middle halves; the bounds are hand-tuned.
- **Tempo estimates** (median 131, middle half 110 to 152) sit inside Pávai's ranges and cannot tell a dance from its double-time reading; they are not used for any threshold.
- **Loudness.** The revival albums (first released 1986-1997) estimate at -16.5 LUFS, the old proxy at -15.1, the four village tracks at -13.3. The master took -15 at first and -16.5 after the owner's decision ([master.md](master.md)).

Reproduce: `python3 tools/catalogue_stats.py albums transylvania_strings`; `python3 tools/catalogue_stats.py targets | grep "name transylvania_strings"` prints the curve's command.

## Carried from the Romanian research

From the Romanian research ("Regions: the checkable elements", "The two dimensions", "Mastering by subdivision", "Missing instruments", "Contradictions with the earlier briefs"; researched 2026-11-25), copied here so this genre stands alone (V2 2.3: seeding is a copy). Source keys as there: EZ-* are pages of eliznik.org.uk, RTM is Wikipedia "Romanian traditional music", MEZ is Kotansky, BUZA the notes to Fonó's *Buza* album.

**Central Transylvania, the Transylvanian Plain (Mezőség) and the string bands**
- *Band:* a trio: lead violin (prímás), contră or braci (a violin or viola with three strings on a flat bridge, tuned G-D-A, bowing **triads**), double bass played with a short rustic bow to "dig" into the dance beat; sometimes a cimbalom [S: EZ-inst; EZ-vio; RTM "Chordophones"; MEZ; BUZA]. **Varies strongly** from the south: no plucked chord instrument, no drum, no accordion in the old form.
- *Accompaniment rhythm:* the contră bows **two chords per bow stroke** with a pulse of the wrist ("românesc"); playing only the off-beat chords is "nemțesc" (German) [S: EZ-vio]; contră and bass give "a characteristic hard rhythmic pulse" [S: RTM]. **Varies**: a bowed, sustained afterbeat, not a plucked chop.
- *Dance cycle:* couple dances and men's dances in suites from slow to fast: Romanian de-a lungul, purtata, învârtita, bătuta, feciorește and ponturi; Hungarian (Mezőség) akasztós, ritka (slow) csárdás, szökős, sűrű (fast) csárdás [S: RTM; MEZ; BUZA]. The Mezőség *akasztós* is "very slow" and asymmetric, quick-slow, "often in 5/8 or 6/8", turning regular as it speeds up [S: MEZ]. In Buza, *țigănește* (cigánytánc) is the **slow csárdás** [S: BUZA].
- *Meter:* the straight 2/4 învârtita across Transylvania; a syncopated învârtita (slow-quick-slow-quick-slow) to an asymmetric **10/16 (4+3+3)** in the south (Mureș, Sălaj, Cluj, the Banat plain) [S: EZ-invart].
- *Melody and mode:* syllabic songs (one syllable, one note); a pentatonic substrate or plain diatonic modes; four-line stanzas (AABB, AAcBB) [S: RTM dialect table]. **Varies** from the south: little augmented-second chromaticism.
- *Voice:* strigături shouted by dancers and wedding guests; wedding songs sung by the women of the community [S: RTM].
- *Sound:* three bowed strings and no drum: the beat lives in the contră's bow and the bass's attack [S: EZ-inst; EZ-vio]. The same bands play for Romanian and Hungarian villages, and the repertoire is shared [S: EZ-taraf; EZ-vio].

**Further lines of that research that concern this band**
- Transylvanian bands come from the Central European string ensemble; Wallachian and Moldavian ones carry "more eastern/Turkish influences in the instrumentation" [S: EZ-taraf].
- In Transylvania and Maramureș the hora is rarely danced; couple dances and men's solo dances come in suites that accelerate from slow to fast [S: EZ-hora; RTM "Dance music"].
- "Percussion (essential)" is right for Muntenian, Moldavian and Maramureș bands and for today's wedding band; wrong for the Transylvanian string trio, which has no drum [S: EZ-inst; MEZ].
- "Joc țigănesc" means different dances in different regions: a fast 2/4 dance in Muntenia, but *țigănește* is the slow csárdás of the Transylvanian Plain [S: BUZA]; a 1972 field recording from Ördöngösfüzes titled "joc ţigănesc" is a Transylvanian string band (two violins, a viola, a double bass; Hungaricana / ZTI, cited in the joc țigănesc research).
- Elsewhere in Transylvania, outside this genre: southern Transylvania's "most popular sound is now a saxophone backed by accordion" [S: EZ-inst]; in Crișana and Bihor a second violin accompanies in some areas ("older than the Transylvanian contră") and the horn violin leads [S: EZ-vio; RTM]; Maramureș has the zongoră and the dobă.
- Missing instruments named there: the double bass ("plucked; bowed with a short bow; the struck gordon") and the contră / braci ("a three-string viola bowing triads, two pulses per stroke"; the engine's `viola` "plays single lines and two-note `d=` stops") [R]. Both are this genre's pool gaps ([palette.md](palette.md)).
- The interim master setting: `ro_transylvania_revival`, `eq` 0.3, -15 LUFS, -1 dBTP: "69 tracks of revival bands; replace with village recordings measured locally" [R]. Its measured row: 69 tracks, releases 1986-2008, est. LUFS -15.1 (-17.0 to -13.5), dynamic complexity 3.6, median length 4:18; against the taraf curve 2-3.5 dB lighter at 50-183 Hz, 2.5-3.5 dB brighter at 5-10 kHz, 2 dB darker above 12 kHz. Superseded for this genre by "Catalogue measurements" above.

**One correction to that research.** It lists "the struck gordon" as a way of playing the string band's double bass. The struck instrument is the gardon of Csík, Gyergyó and Gyimes, a different instrument in a different ensemble; the string band's bass is bowed, and at times beaten with the bow or plucked ("What the research verified", above).

## Research source list

Read on 2026-12-01 unless marked. Short names as [workflow.md](workflow.md) and the ids below use them. Translations from Hungarian and French are this doc's.

- **[Szalay 2021]** Z. Szalay, review of I. Pávai, *Hungarian Folk Dance Music of Transylvania* (Hungarian Heritage House & MMA Kiadó, 2020, 430 pp.), *Bulletin of the Transilvania University of Brașov*, Series VIII: Performing Arts, 14 (63), special issue, 2021, pp. 195 ff., doi 10.31926/but.pa.2021.14.63.3.19: https://webbut.unitbv.ro/index.php/Series_VIII/article/download/997/913/1740 . Read in full as text (English). A chapter-by-chapter summary of Pávai's book with quotations; every "[V: Szalay 2021]" is the reviewer's summary of Pávai, or Pávai quoted by him. **The book itself was not opened.**
- **[Pávai 1993]** I. Pávai, *Az erdélyi és a moldvai magyarság népi tánczenéje* (Budapest, 1993), the earlier book the 2020 volume builds on: https://kisebbsegkutato.tk.hu/uploads/files/olvasoszoba/magyarsagkutataskonyvtara/Az_erdelyi_es_a_moldvai_magyarsag_nepi_tanczeneje.pdf . Read as extracted text (a scanned book: the text layer has recognition errors): pp. 87-95 (the three kontra rhythms, their dances and tempos), pp. 176-178 (dancers and musicians, singing, shouts). Page numbers are the printed ones and may be off by one at page breaks. "pt" numbers in the book refer to its music examples, which were not read.
- **[Árendás 2018]** P. Árendás, *A kontra mint kísérőhangszer a 20. századi erdélyi vonós népzenében* ("The kontra as an accompanying instrument in 20th-century Transylvanian string folk music"), DLA dissertation, Liszt Academy of Music, Budapest, 2018, doi 10.18132/LFZE.2018.17: https://real-phd.mtak.hu/2267/1/AP.pdf . Read as extracted text: chapters 2.3 (the three-string viola), 3.1 (accompaniment types, after Martin 1965), 3.2 (bowing), 4 (harmonisation, after Avasi 1954 and Pávai 2012), parts of 7.4, 7.7 and 8 (the bands and their dance cycles), 9. It summarises: G. Martin, "A néptánc és a népi tánczene kapcsolatai", *Tánctudományi Tanulmányok* 1965-66; B. Avasi, "A széki banda harmonizálása", *Néprajzi értesítő* 36 (1954); B. Halmos, "Tizenkét széki csárdás" (1982); B. Bartók, *Népzenénk és a szomszéd népek népzenéje* (1934). **None of those was opened**; their claims enter only through Árendás.
- **[Kotansky]** Y. Kotansky, "Mezőségi táncok" (Folk Dance Federation of California, South): https://socalfolkdance.org/articles/mezosegi_tancok_kotansky.htm (the Mezőség cycle, the akasztós, singing and shouts; cites Martin and Kallós).
- **[Wikipedia, "Kontra"]** https://en.wikipedia.org/wiki/Kontra (construction, tuning G3-D4-A4, "frequently, the A string is replaced with a second G string tuned to A3"; the article carries a "needs more citations" tag; it cites Árendás).
- **[Wikipedia, "Ütőgardon"]** https://en.wikipedia.org/wiki/%C3%9Ct%C5%91gardon (the struck gardon of the Székely and the Gyimes Csángó; "instead of using a bow, the player plucks and beats the strings with a stick").
- **[Wikipedia, "Legényes"]** https://en.wikipedia.org/wiki/Leg%C3%A9nyes (a stub: the men's solo dance and its regional names; points of four parts of four counts).
- **[hu.wikipedia, "Esztam"]** https://hu.wikipedia.org/wiki/Esztam (the bass on the "one", the viola answering; the fresh csárdás rhythm in notation).
- **[Rădulescu 1993]** S. Rădulescu, "L'accompagnement harmonique dans la musique paysanne roumaine", *Cahiers d'ethnomusicologie* 6: http://journals.openedition.org/ethnomusicologie/1388 (re-read for Transylvania through a summarising fetch: it says little on Transylvania; used for the major chord under a minor melody, §24).
- **Not reachable:** eliznik.org.uk (HTTP 403 on 2026-12-01). Its pages were read on 2026-11-25 for the Romanian research; what they said is in "Carried from the Romanian research" above and could not be checked again. Fonó's notes to *Buza* and the Romanian Wikipedia were not re-opened.

## Sources

The ids that the step and review docs cite (`[R S3]`: the evidence tag, then the id). Tags as in [docs/steps/README.md](../../steps/README.md) "Evidence labels". The v1 documents named here were retired on 2026-12-01 when their knowledge was folded into this folder; they are in git history.

Where a row below names one of the retired shared v1 docs, its content now lives here: "the v1 lessons" (log, sessions, remix pass) in [docs/steps/SOURCES.md](../../steps/SOURCES.md) S3 ("Lessons across genres", "v1 session lessons") and S4 ("Remix pass"); "the v1 production" guide or notes in [docs/steps/SOURCES.md](../../steps/SOURCES.md) "Production research" (S9, S10, S17, S22, S23; its section 3 and checklist in [docs/agents/genre-research.md](../../agents/genre-research.md)); "the v1 mastering" guide or notes in [docs/agents/mastering.md](../../agents/mastering.md) (era targets in [docs/agents/genre-research.md](../../agents/genre-research.md)). The full v1 texts are in git history.

- **S1** [V] Árendás 2018 ch. 7.4, my translation
- **S2** [VR] Szalay 2021. Notes: "at random"; "rich figurations"
- **S3** [VR] Kotansky
- **S4** [VR] Pávai 1993 pp. 87-95
- **S5** [V] Árendás 2018 ch. 8
- **S6** [V] Árendás 2018 ch. 7.7
- **S7** [R] the Romanian research's Transylvanian lines (eliznik.org.uk and Wikipedia "Romanian traditional music", read 2026-11-25; eliznik could not be re-checked on 2026-12-01); carried in "Carried from the Romanian research" above
- **S8** [V] Árendás 2018 ch. 7.4
- **S9** [R] catalogue (MusicBrainz track lengths): village-band records median 3:18, middle half 2:07 to 5:33 (142 tracks, 10 releases)
- **S10** [R] catalogue (MusicBrainz track lengths): revival albums median 4:57, middle half 4:09 to 6:49 (39 tracks)
- **S11** [VR] Pávai 1993
- **S12** [V] Árendás 2018 ch. 7
- **S13** [V] Pávai 1993 pp. 176-177, my translation. Notes: "if no dancers are present at the collecting, the tempo is usually faster or slower"
- **S14** [R] [workflow.md](workflow.md)
- **S15** [V] Szalay 2021, on the melodic rhythm of the dance tunes
- **S16** [R] the Romanian research's dialect table (Wikipedia "Romanian traditional music", after Bartók and Brăiloiu)
- **S17** [V] Árendás 2018 ch. 4
- **S18** [V] Árendás 2018 ch. 2.3, my translation
- **S19** [V] Wikipedia, "Kontra"
- **S20** [V] Pávai 1993 p. 94, my translation
- **S21** [R] [pool.json]
- **S22** [V] Pávai 1993 p. 94
- **S23** [R] the joc țigănesc parts research, tested in session 010 (the body in the sources, not in added layers)
- **S24** [V] Árendás 2018 ch. 2.3, after Halmos 1982
- **S25** [V] Árendás 2018 ch. 4, my translation
- **S26** [V] Rădulescu 1993
- **S27** [R] as [form.md](form.md)
- **S28** [RV] Árendás 2018
- **S29** [V] Árendás 2018 ch. 3.1
- **S30** [V] Pávai 1993 p. 88, my translation
- **S31** [V] Pávai 1993 p. 88
- **S32** [V] Árendás 2018 ch. 3.2, my translation
- **S33** [V] Pávai 1993 p. 91
- **S34** [V] Pávai 1993 pp. 90-91
- **S35** [V] Árendás 2018 ch. 3.2
- **S36** [V] Pávai 1993 pp. 91-92
- **S37** [V] Pávai 1993 pp. 88-90
- **S38** [V] Pávai 1993 p. 90, my translation
- **S39** [V] Árendás 2018 ch. 8, my translation
- **S40** [V] Árendás 2018 chs 7.7, 8
- **S41** [V] Pávai 1993 p. 90
- **S42** [V] Szalay 2021 on melody-playing instruments
- **S43** [V] Árendás 2018 ch. 2.3
- **S44** [R] [form.md](form.md)
- **S45** [V] Pávai 1993 p. 178, my translation
- **S46** [V] Pávai 1993 pp. 87-88
- **S47** [V] Pávai 1993 p. 177
- **S48** [R] [workflow.md](workflow.md) "Loop-backs"
- **S49** [V] Pávai 1993 pp. 90-92
- **S50** [R] [brief.md](brief.md) R5
- **S51** [R] the curve's 31.5-40 Hz rest on one Bark band and the smoothness term (engine/targets.json `fit.note`)
- **S52** [R] unmeasured (AcousticBrainz is mono)
- **S53** [R] converted from hand-tuned: 0 to 6 dB by the earlier unweighted stem reading, plus the 2.2 LU between the two readings on the nearest measured band (joc țigănesc session 010, violin over accompaniment and bass)
- **S54** [R] Sage Audio, "Mastering for folk music", https://www.sageaudio.com/articles/mastering-for-folk-music (acoustic folk "never resorts to a highly compressed and dense sound")
- **S55** [R] the catalogue measurements ("Catalogue measurements" above)
- **S56** [R] targets.json
- **S57** [R] converted from hand-tuned (joc țigănesc session 010)
- **S58** [I] from [parts.md](parts.md) and [form.md](form.md)
- **S59** [R] genres.json
- **S60** [R] unmeasured (AcousticBrainz has no LRA)
- **S61** [R] [form.md](form.md) R7
- **S62** [R] targets.json note

Full citations, as the step docs listed them:

*brief.md*

the genre's research notes "Sources".

*form.md*

the genre's research notes "Sources".

*groove.md*

the genre's research notes "Sources".

*harmony.md*

the genre's research notes "Sources".

*master.md*

the genre's research notes "Catalogue measurements"; engine/targets.json; engine/genres.json; the v1 mastering notes "Era targets" (method).

*melody.md*

the genre's research notes "Sources".

*mix.md*

the genre's research notes "Catalogue measurements", "Sources".

*palette.md*

the genre's research notes "Sources".

*parts.md*

the genre's research notes "Sources".

*performance.md*

the genre's research notes "Sources".
