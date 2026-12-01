# Caroling (`caroling`): the v2 genre

American Christmas caroling: the carol at the door and in the street, close four-part harmony, handbells, a brass quartet on the corner, an organ behind the door. Converted to v2 on 2026-11-30 from the v1 caroling brief (v1, researched 2026-11-24/25 for session 012), which stays in place until v2 is merged. A flat genre: it inherits from no other ([V2.md](../../V2.md) 2.3).

**No sung words** (owner, 2026-11-30 and 2026-12-01; V2 2.2, section 9): instruments play the four choir parts and the melody is an instrument lead. A wordless synthesized voice is an instrument (`vox: "instrument"`), allowed in either mode and never the lead. The voice mode of the first v2 version was removed on 2026-12-01 with all voice work (Spectre makes instrumentals only), and with it the `acappella` strand.

## Index

| Step | Knowledge | Reviewer | Notes |
|---|---|---|---|
| Workflow | [workflow.md](workflow.md) | | order, verification of the V2 row, priority, bass, lead modes |
| 1 Brief | [brief.md](brief.md) | [review/brief.md](review/brief.md) | strands and their instrumental ensembles; ranges |
| 2 Palette (light) | [palette.md](palette.md) | [review/palette.md](review/palette.md) | casting the four parts on instruments |
| 3 Melody | [melody.md](melody.md) | [review/melody.md](review/melody.md) | first musical step; given, original, or original with a quote |
| 4 Harmony | [harmony.md](harmony.md) | [review/harmony.md](review/harmony.md) | the chart **and the bass voice** |
| 5 Form | [form.md](form.md) | [review/form.md](review/form.md) | the verse plan |
| 6 Parts | [parts.md](parts.md) | [review/parts.md](review/parts.md) | the instrumental choir |
| 7 Performance | [performance.md](performance.md) | [review/performance.md](review/performance.md) | played as if sung |
| Groove | [groove.md](groove.md) (skipped) | | |
| Detail | [detail.md](detail.md) (skipped) | | |
| 10 Mix | [mix.md](mix.md) | [review/mix.md](review/mix.md) | |
| 11 Holistic | [holistic.md](holistic.md) | [review/holistic.md](review/holistic.md) | nothing genre-specific |
| 12 Master | [master.md](master.md) | [review/master.md](review/master.md) | settings per strand |

Reference files (the v1 knowledge, carried verbatim; evidence and long tables, not read whole by step agents):

| File | Holds |
|---|---|

## Granularity: why this is its own genre

Both tests of V2 2.3 hold.
- **Workflow:** the only genre where a melody comes first and is usually fixed, Harmony owns the bass, and Groove is skipped while Parts is four-part vocal-style writing. Chamber score is the nearest (score-first, no Groove) but writes its own themes with harmony in one Song step.
- **Measured targets:** its own curves (`caroling_ref`, `caroling_choir`; `caroling_acappella` stays in the targets as data of the retired strand), loudness from -12 to -18 by strand (the default at -18, measured on instrumental records), LRA 6-8 LU, and the darkest top of any Spectre genre in its church strands (27-30 dB under 1 kHz at 6-10 kHz) [R: the background in the README].

**The strands are not split into genres.** Their masters differ strongly (choir against a cappella: 9-10 dB in loudness, 20-25 dB at 50-100 Hz), which passes the "measured targets" test, but the workflow is the same in all of them, v1 handled them as `master_by_strand`, and four of the six have thin or no data. They stay strands of one genre. A strand that gets its own workflow is the moment to split, and that has happened once: **the crooner record with a rhythm section is its own genre since 2026-12-01, `caroling_crooner`** (owner decision: a Groove step, the bass in Parts, an orchestra around one lead, and its own measured targets). What stays here as strand `crooner` is the mid-century studio-chorus and orchestra record without a rhythm section (v1's "choral pop").

## Instrument roles and the librarian's candidates

From [docs/v2/instrument-research.md](../../v2/instrument-research.md) section 3 ("caroling").

**What the pool plays** (`engine/genres/caroling/pool.json`, librarian 2026-12-01). Sampled where the candidate was rated positive (V2 8.4, by measurement or by hand with the reason; the numbers are each library's `bank.ratings` in `engine/third_party.json`), with the own synth as the fallback: `trumpet` (`trumpet.vsco.open`), `horn` (`horn.vsco.sus`), `tuba` (`tuba.wartuba`), `strings` (`strings.ensemble.vsco`), `organ` (`organ.pipe.vcsl`), `glockenspiel` (`glockenspiel.vcsl`), `sleigh_bells` (`perc.sleighbells.vcsl`), `piano` (`piano.grand.headroom`), `lead_flute` (`flute.vsco`), `lead_oboe` (`oboe.vsco`), `harp` (`harp.vcsl`). Measured response: `church_reverb` (`ir.church.air.aula`). Own synths: `trombone`, `violin`, `viola`, `cello`, `handbells`, `tubular_bells`, `celesta`, `guitar`. Every weak, unmeasured or missing candidate is under the pool's `wanted` with its measured reason or the search. The church is the measured Aula Carolina response (`church_reverb`, Aachen AIR, T20 3.37 s): mix.md. The VSCO solo violin was rated negative and the solo trombone and VCSL hand chimes weak, so those parts stay own synths; cornet and euphonium have no library.

| Role | Ranked candidates | Note |
|---|---|---|
| brass choir: trumpets, cornets | `vsco2ce` > `iowa_mis` > `musescore_general` > `own_synth` | no cornet sample: trumpet stands in |
| brass choir: horn | `vsco2ce` > `iowa_mis` > `own_synth` | |
| brass choir: trombones | `vsco2ce` > `iowa_mis` > `own_synth` | |
| brass choir: euphonium | `vsco2ce` > `iowa_mis` > `musescore_general` | no euphonium sample: trombone or tuba stands in |
| brass choir: tuba | `war_tuba` > `vsco2ce` > `iowa_mis` | "good for ... carol bass" |
| strings, four parts | `vsco2ce` > `own_synth` | no sampled bass section |
| organ, pipe | `vcsl` > `vsco2ce` > `own_synth` > `freepats_organs` | the own `organ` is Hammond-like |
| handbells, hand chimes | `vcsl` > `own_synth` | own `bell` is an FM approximation (`ratio` 3) |
| tubular bells | `vcsl` > `freepats_misc` > `vsco2ce` | |
| harp | `vcsl` > `vsco2ce` > `etherealwinds_harp` | the last is CC BY 4.0 (credit) |
| celesta | `own_synth` > `musescore_general` | |
| glockenspiel | `vcsl` > `vsco2ce` > `own_synth` | |
| sleigh bells | `vcsl` > `vsco2ce` | missing in v1 |
| piano | `salamander_grand` > `headroom_piano` | |
| lead melody instrument | `vsco2ce` > `own_synth` | no legato samples: for an exposed slow lead the own synths (`violin`, `brass`) may phrase better; to be A/B-tested |
| church reverb | `voxengo_ir` > `aachen_air` > `own_synth` | |
| wordless choir pad (colour only) | `own_synth` (`choir`, `vox2choir`) | no acceptable third-party choir |

## Lead modes (V2 section 9)

- **`instrument` (default):** the tune on a lead instrument over the four parts. No sung words; a wordless voice only as an instrument (palette.caroling.R1).
- **`vocal_ready`:** no soprano line is played; alto, tenor and bass leave the tune's octave open; the guide melody is exported in D4-E5 with its phrase breaks. A carol is an unusually good fit for this mode: the lower three parts are a complete accompaniment.
- There is no `voice` mode (removed 2026-12-01: Spectre makes instrumentals only).

## Open issues

1. **No instrumental-carol curve is adopted as a target.** Loudness is measured since 2026-12-01 (49 instrumental Christmas records, 622 tracks: issue 3). The same tracks give a curve (fit residual at most 0.9 dB) that `caroling_ref` matches within 5.7 dB (mean 2.0; the instrumental records have 2-4.5 dB more at 100-400 Hz and 5-6 dB less at 6.4-12 kHz); it was not added to engine/targets.json, so the default still masters toward a curve of mostly sung albums at `eq` 0.3. Still unmeasured: handbell Christmas records (none has open data), anything brass or organ after 2003, and per-ensemble curves (the organ set is four albums of one organist and two others). Measuring 20-30 files per ensemble with `tools/refcurve.py measure` would replace the strand mapping of brief.md, which is inference.
2. **The strand-to-ensemble mapping** (`street` as kettle quartet or handbells, `choir` as organ or strings) is inference; the owner may want it differently.
3. **Closed 2026-12-01: the loudness of the default is -18, measured** (owner's decision "measure first"; it was -14, a choice, with "-19" as the other candidate). 49 instrumental Christmas records (brass, organ, piano, small ensembles, three orchestral), 622 tracks with data: median -18.3 LUFS (middle half -21.1 to -15.6); brass -19.3, organ -21.1, piano -18.9, small ensembles -16.9. The set contradicts -14 and does not land on -19 either (that is the level of the records until 2008: -19.2). **Left for the owner:** the nine albums of 2009-2019 measure -11.6, but eight of them are solo or duo guitar, cello and harp releases and none is a brass, organ or mixed-ensemble record, so the default did not follow them; a strand for that close-miked contemporary record (about -12) does not exist. The strands `street` and `handbells` stay hand-tuned at -16, now 2 dB over the default, with no data. The dynamics path of the default stays normal (the set's dynamic complexity, 5.3, lies between the normal and the `keep` strands). the background in the README "Instrumental carol records"; released track 012 keeps its -14 master (`master --published`).
4. **A rhythm section for the `crooner` strand:** resolved 2026-12-01 by the split. A brief that wants a lead in front of a rhythm section (brushes, upright bass, piano or guitar) belongs to `caroling_crooner`, which has the Groove config; this genre keeps no drum kit.
5. **Only two carols are verified.** Every other public-domain carol needs the verification procedure before it may be quoted.
6. **Closed 2026-12-01: the grid for triple and compound metres.** The shared checks read each section's metre (`music.parse_metre` / `metre_of`: form or harmony `marks.sections[...].metre`, the locked metre, `brief.metre`): `form.bar_counts`, `harmony.phrase_grid`, `harmony.rhythm` (its `strong_by_metre`: 3/4 on every beat, 6/8 on the dotted beats) and `melody.chord_fit` count in the metre's bars, and this genre's `melody.syncopation` and `form.final_rit` take the beat and the bar from the same reading. A carol bar in 3/4 or 6/8 is 12 steps.
7. **Instrument gaps:** cornet, euphonium; a handbell model with LV, damping, martellato and shake; legato samples for the lead; no outdoor ambience.
8. **Closed 2026-12-01: voice mode** was removed with all voice work; released track 012 keeps its sung master, which can no longer be re-rendered with its voices.
9. **Thresholds new here are hand-tuned** (phrase lift 150 ms, ensemble spread 5-25 ms, the part ranges). None has been run on a track: session 012 is voiced and predates the layers.
10. **Sources read only as search-result summaries** (not opened): the *New Christmas Praise* layout, the BYU organ pages, the brass manual on stagger breathing, Wikipedia "Last verse harmonisation". They support guides and casting, not thresholds.

## Background (research behind the step configs)

Not read by step agents: each step config carries the rules and numbers it needs. Labels inside carried text are the research labels: **[M]** measured, **[S]** a named source, **[H]** hand-tuned.

### What American caroling is
- **The English roots.** Carols were "industrious servant-maid and humble labourer" songs in 1823 (William Hone listed 89 still in circulation); Davies Gilbert printed eight with their tunes in 1822, William Sandys's *Christmas Carols, Ancient and Modern* (1833) gave the earliest known tunes of "The First Nowell" and "I Saw Three Ships"; from 1850 the church took the carol over: Novello's church carols, Neale and Helmore's *Carols for Christmas-tide* (1853) in four parts, the Truro Nine Lessons and Carols (1880) ([Gresham College](https://www.gresham.ac.uk/node/13042)). The *waits*, bands that played the streets at Christmas for money, survive in the Salvation Army's band practice ([Caring](https://caringmagazine.org/what-is-the-short-story-of-salvation-army-music-and-salvation-army-musical-practice-at-christmas/)).
- **The American revival (about 1900-1930).** Hymnals with many Christmas songs spread caroling among ordinary people in the early 1800s; in the early 1900s caroling was revived in cities and towns (Washington, New York, Philadelphia), Detroit caroled for children's charities in 1919, and newspapers printed carols for readers to sing: the *Midland Journal* (1925, "The Christmas Carol: Pleasing Revival of an Old-Time Custom": "Silent Night", "God Rest You Merry Gentlemen"), the *Evening Star* booklet (1926: "Hark! The Herald Angels Sing", "O Come, All Ye Faithful") ([Library of Congress](https://blogs.loc.gov/headlinesandheroes/2018/12/the-merry-tradition-of-christmas-caroling/)). A Philadelphia department store printed *Christmas Carols together with Certain Familiar Hymns and Songs* (John Wanamaker, 1925) ([hymnary.org](https://www.hymnary.org/hymnal/CCCF1925?page=0)); Boston's *Carols Old and Carols New* (Hutchins, 1916) holds several hundred carols ([archive.org](https://archive.org/details/carolsoldcarolsn00hutc)).
- **Beacon Hill, Boston: door to door with handbells.** On Christmas Eve 1924 Margaret Nichols Shurcliff and her children rang handbells at her parents' house on Mount Vernon Street and walked the neighborhood; the crowd grew and followed them for about two hours; the Beacon Hill Bell Ringers drew people from across the US and Canada, streets were closed and the ringing went out on the radio, with one pause in the wartime blackouts; it now happens in front of a house on Louisburg Square, about 500 people, warm drinks and cookies after ([Nichols House Museum](https://nicholshousemuseum.org/?p=2606)).
- **Moravian brass.** The Moravian trombone choir (Posaunenchor, from 1733) came with the first settlers: trombones in soprano, alto, tenor and bass, still kept in Bethlehem (PA) and Winston-Salem (NC); brass "to announce special events and to accompany singing at outdoor services" ([Moravian Music Festival](https://moravianmusicfestival.org/festival-music/trombone-choir)).
- **Salvation Army brass at the kettle.** The kettles began in San Francisco in 1893 without a band; carols for brass groups from 1886; a brass quartet at the kettle "brings in a great deal more money" than a bell ringer; *Carolers' Favorites* (1953, arranged by Erik Leidzén); the New York Staff Band's Stock Exchange Carol Sing since 1948 ([Caring](https://caringmagazine.org/what-is-the-short-story-of-salvation-army-music-and-salvation-army-musical-practice-at-christmas/)).
- **The Dickensian carolers.** Today's hired caroling quartets dress Victorian ("hoop skirts, top hats and bonnets"), are often classically trained, sing "four-part harmony" (one Wisconsin troupe has about 20 singers and a book of just under 70 pieces, from "Silent Night" to pop songs) and aim at a few minutes of respite for passers-by ([Milwaukee Magazine](https://www.milwaukeemag.com/meet-wisconsins-traveling-troupe-of-dickens-carolers/)). This costume tradition sits next to the kitsch (see "Nearest wrong feelings").

### Instruments and roles
- **The carolers' choir (the tune):** four-part hymn harmony (soprano tune, alto, tenor, bass, mostly one chord per beat) or unison on refrains; a small group, close together, breathing together, slightly uneven. In the engine: female upper voices only (see "Voices"); lower parts on instruments.
- **Handbells:** the Beacon Hill sound. A tuned handbell radiates its fundamental and a strong third harmonic (its (3,0) mode is tuned to three times the fundamental), plus a sixth harmonic ([Rossing et al., ASA 1993](https://auditory.org/asamtgs/asa93ott/4pMU/4pMU10.html)): a near-harmonic bell, sweeter than a church bell. Bells ring a melody, a peal or chords; they ring on unless damped.
- **Brass quartet or trombone choir:** chorale voicing in four parts, the Salvation Army corner, the Moravian announcement; soft and round in the street, never a fanfare.
- **Organ:** behind the door or in the church: sustains the harmony, the pedal gives the only real bass.
- **Sleigh bells:** the secular side ("Jingle Bells", the sleigh ride); a jingle on beats, used sparingly.
- **Also:** piano or reed organ in the parlour, strings (orchestral recordings, Conniff), acoustic guitar (folk carolers; Gruber wrote "Stille Nacht" for two voices, choir and guitar, [hymnary.org](https://hymnary.org/tune/stille_nacht_gruber)).

### Harmony, rhythm, form
- **Harmony:** diatonic major, I-IV-V with secondary dominants at cadences (CAROL's V/V on "Peace on the earth", the F#4 leading into G), half cadences at the middle of a verse, plagal and perfect cadences at its end; a minor-mode carol ("God Rest Ye Merry, Gentlemen") is the exception. Four voices in close position, the tune on top; inner voices often move in thirds and sixths.
- **Rhythm:** the words' rhythm; triple and compound meters sway (6/8: two beats a bar); phrases start on upbeats and end on long notes; no syncopation.
- **Form:** the verse is the unit (8 or 16 bars), repeated with new words; a refrain or chorus at the end of each verse; variation by texture, not by new material. An introduction plays the last phrase; the end slows and holds.

### Nearest wrong feelings (and what separates them)
- **Greeting-card kitsch:** sugar on everything: sleigh bells on every beat, glockenspiel sparkle, a major-key smile with no shadow, reverb wash. The real thing has cold air, breath, a slightly uneven group, and a reason to be singing at this door.
- **A shopping-mall jingle:** a loop of a famous tune with a bright pad and a beat, built to be heard and not listened to; the quote as a brand. The carol must be a song people bring to someone, not background.
- **A sad Christmas ballad:** a slow minor piano, a lonely voice, absence as the subject. Melancholy can be a shadow inside the warmth, not the room.
- **A church service:** an organ prelude, a cathedral reverb, a hymn sung through in four parts in order, reverence as the subject. Caroling is outside, at the threshold, among neighbours; sacred words, street manners.
- **A novelty song:** jingle-bell comedy, a swing band, sound effects (sleigh, reindeer, ho-ho-ho), a wink. Humour is not the register.

### Configuration (engine: `--genre caroling` in engine/genres.json)
| Setting | Value | Source |
|---|---|---|
| Length | **2:00-3:30**, typically 2:20-3:15 (one carol, two to four verses; medleys and concert anthems run longer) | MusicBrainz track lengths of five Christmas choral albums (catalogue below): Ray Conniff Singers, *Here We Come A-Caroling* (1965; 12 tracks): median **2:25**, middle half 2:11-2:48; Pentatonix, *That's Christmas to Me* (2014, a cappella): 3:05; Straight No Chaser, *Holiday Spirits* (2008, a cappella): 3:13; Chanticleer, *A Chanticleer Christmas* (2010): 2:39; King's College Choir, *Christmas Carols from King's College* (1986): 3:10. A caroling group aims at "two or three minutes, a moment of respite" for passers-by ([Milwaukee Magazine](https://www.milwaukeemag.com/meet-wisconsins-traveling-troupe-of-dickens-carolers/)) |
| Form | **strophic**: verses of four or eight phrases (two or four bars each) with a refrain or chorus ("Nowell, Nowell", "Gloria"); two to four verses; verses vary by texture (unison, four parts, a descant, a solo verse, a key lift, a bell or brass interlude); an introduction of the last phrase or a bell peal; a held, often slowed final cadence | the hymnal and carol-book settings below (Hutchins 1916; Bramley & Stainer 1871): every carol is printed as one verse of music with further stanzas below it, refrains marked "Chorus" or "Refrain", dynamics per stanza (*p* ... *cr* ... *f*), some carols marked "Unison"; Neale and Helmore's *Carols for Christmas-tide* (1853) "harmonized in four parts" ([Gresham College](https://www.gresham.ac.uk/node/13042)) |
| Tempo | **6/8 carols: dotted quarter about 50-60; 3/4 and 4/4 carols: quarter about 84-112**; slow carols ("Silent Night") lower; rubato at phrase ends and a ritardando into the last chord (*rall.*, *molto rall.* in the carol books) | Mutopia's MIDI tempo marks: CAROL (6/8) quarter = 85, i.e. dotted quarter about 57; THE FIRST NOWELL (3/4) quarter = 107 ([Mutopia](https://www.mutopiaproject.org/)); AcousticBrainz tempo estimates of the recordings below (Conniff: "Joy to the World" 86, "Away in a Manger" 112, "O Little Town" 122, "Here We Come A-Caroling" 100; algorithmic, unreliable on unaccompanied rubato choirs, octave errors likely); the hymn tempo follows the text: "reverent", "meditative" slower, "jubilant", "triumphant" faster ([BYU Organ Tutor](https://organ.byu.edu/organtutor/hymn_playing/tempo/influence_tempo/page1.htm)) |
| Meter and feel | **3/4, 6/8 or 4/4**, no backbeat, no drum kit; the pulse lives in the harmony changes and the bells; a 3-beat carol bar = **12 steps** in the engine (4 carol bars = 3 engine bars) | the carol books above; engine notation docs/MANUAL.md |
| Keys | the hymnal keys sit the melody between about D4 and E5 for untrained singers: CAROL ("It Came Upon the Midnight Clear") mostly B-flat (also A-flat, A, G); THE FIRST NOWELL D (Stainer) or E-flat (Hutchins); STILLE NACHT ("Silent Night") B-flat; ANTIOCH ("Joy to the World") D | hymnary.org tune pages: [CAROL](https://hymnary.org/tune/carol_willis), [STILLE NACHT](https://hymnary.org/tune/stille_nacht_gruber), [ANTIOCH](https://hymnary.org/tune/antioch_handel); the scans below |
| Rate of change | **by verse and by phrase**: something changes every verse (4-8 carol bars); inside a verse, dynamics and texture follow the words | the per-stanza dynamics in the carol books; **hand-tuned** craft |
| Role | the carolers carry the tune as a **choir texture** (voices as instruments), bells and brass answer and fill, an organ or piano may hold the harmony; no lead vocal carrying verses | standing rule "voices are instruments" (docs/ORCHESTRATION.md); the traditions below |
| Loudness of releases | **Billboard Holiday 100** (week of 6 Dec 2025, 10 songs): **average -12.9 LUFS** integrated (range -8.8 to -23.3), short-term max average -9.2, **LRA average 7.0 LU** (against 5.5 for 2025 releases in general); "the most popular Christmas music tends not to be pushed as loud". Choral and caroling albums are far quieter: estimated **-19 to -23 LUFS** (Conniff -19.4, Chanticleer -20.1, King's -22.8, medians); a cappella pop **-12 to -14** (Pentatonix -12.4, Straight No Chaser -13.6) | [iZotope 2025, holiday songs](https://www.izotope.com/community/blog/holiday-songs-lufs-2025); the catalogue below (AcousticBrainz ReplayGain, calibrated on Spectre's own masters; about ±1-2 dB) |
| True peak | **-1 dBTP** (every Spectre master; MP3 adds about 0.5 dB) | docs/MANUAL.md |
| Dynamics | keep the verse-to-verse arc (a quiet verse, a full last verse), LRA 6-8 LU; no dense limiting | iZotope 2025 (LRA 7.0 average); the carol books' per-stanza dynamics |
| Tonal balance | acoustic records have a "natural top-end decay"; choirs and bells carry little below 100 Hz; no measured choral curve exists in the engine | Pestana et al. 2013 (the v1 mastering guide); "The Mastering decision" below |
| Low end and width | mono below 120 Hz (an organ pedal, a tuba or bass only); a wide but natural stereo picture (a spaced pair across the choir) | Sound On Sound (Mixing and recording, below) |
| Master | `studio.py master vNNN --genre caroling` (since 2026-11-25 = `--target caroling_ref --lufs -14 --tp -1 --eq 0.3 --translate 0.2`, no low-end boosts, mono below 120 Hz; the released 012 used `--target rock --eq 0.5`, reproduced by `--published`) | "The mastering decision" (history), "Era assessment" (the change) |
| Strand and era | a brief names its strand (street, choir, crooner, a cappella, handbells, brass) and era, or takes the current practice; the master settings per strand (`caroling_choir` at -18, `caroling_acappella` at -12, the default otherwise) are in engine/targets.json and genres.json `caroling.master_by_strand` since 2026-11-26 | "Granularity" below (2026-11-25) |

#### The mastering decision: `caroling`, the `rock` curve reused, -14 LUFS
- **Loudness -14 LUFS.** Between the Holiday 100 average (-12.9) and the estimated choral albums (-19 to -23), at the level streaming services normalize to (Spotify -14). A caroling track at -10 would be louder than all but the two loudest songs of the Holiday 100 and would flatten the verse-to-verse arc. -14 is a choice inside a sourced range, not a measured median.
- **Curve: `rock`, reused** (as `joc` does), because it has the steepest top of the three measured curves, closest to an acoustic record's natural top-end decay. It was measured on pop and rock, not on choirs: it asks for 100-400 Hz body that a choir and bells don't have. So the EQ is lighter (`eq` 0.5, hand-tuned) and the master report will show boosts at the low end when the arrangement has no low instrument. If `eq_at_limit` lists 31-250 Hz, that is the curve, not a fault: add body in the mix only where the arrangement wants it (organ pedal, tuba or bass trombone, low strings), and don't chase the curve with sub. **Status: reused measured curve, hand-tuned EQ strength; replace with a measured choral or folk curve when one exists** (Pestana et al.'s folk average, Fig. 5, can be extracted with tools/pestana_ltas.py once the PDF is reachable).
- `translate` 0.2: little bass-harmonic enhancement, nothing leads in the bass.
- Test (examples/caroling/, two bare piano melodies): `master --genre caroling` runs and reaches -14.0 LUFS, -2.0 dBTP; the EQ sits at its limits because a lone piano line is nothing like the curve: a full arrangement is the real test.

### Catalogue measurements (AcousticBrainz, 2026-11-24)
Track lengths from MusicBrainz; tempo, key and ReplayGain from AcousticBrainz (Essentia 2.1-beta2 low-level data, submitted by users for any edition of each recording). ReplayGain was converted to loudness with **LUFS ≈ -23.7 - RG**, fitted on Spectre's own eleven masters (Essentia ReplayGain against pyloudnorm, spread ±0.7 dB on those; choral spectra may shift it by another dB or two). Tempo estimates on unaccompanied choirs are unreliable (rubato, no drums, octave errors). Reproduce the table with `python3 tools/catalogue_stats.py albums caroling` (album list in `data/catalogue_references.json`) and the calibration with `python3 tools/catalogue_stats.py calibrate` (needs `pip install essentia`).

| album (MusicBrainz release) | tracks | median length (middle half) | est. LUFS median (range) |
|---|---|---|---|
| Ray Conniff Singers, *Here We Come A-Caroling* (1965; CD 2004, [e42549b1](https://musicbrainz.org/release/e42549b1-d584-32f5-9c05-371da9bc15b0)) | 12 | 2:25 (2:11-2:48) | -19.4 (-20.6 to -15.6) |
| Pentatonix, *That's Christmas to Me* (2014, [d4a03a1d](https://musicbrainz.org/release/d4a03a1d-3d19-4868-acfe-5c3c890393b3)) | 11 | 3:05 (2:42-3:23) | -12.4 (-18.9 to -9.5) |
| Straight No Chaser, *Holiday Spirits* (2008, [ff026852](https://musicbrainz.org/release/ff026852-5125-4a27-8f8e-8ad2e4beec90)) | 14 | 3:13 (2:30-3:36) | -13.6 (-15.4 to -11.9) |
| Chanticleer, *A Chanticleer Christmas* (2010, [5f65ba72](https://musicbrainz.org/release/5f65ba72-196c-46b0-85fa-c7a12a45bbc5)) | 15 | 2:39 (2:22-4:32) | -20.1 (-24.0 to -18.7) |
| King's College Choir, *Christmas Carols from King's College* (1986, [690d994c](https://musicbrainz.org/release/690d994c-6f78-4e2c-ac76-28ff831564c6)) | 22 (15 with data) | 3:10 (2:32-3:42) | -22.8 (-29.2 to -12.8) |

Carols on the caroling album (Conniff), length / tempo estimate / key estimate / est. LUFS: "Here We Come A-Caroling" 2:28 / 100 / -20.2; "Silent Night" 2:48 / 148 (eighths: dotted quarter about 49) / F / -20.6; "God Rest Ye Merry, Gentlemen" 2:43 / 148 / -17.9; "Away in a Manger" 2:13 / 112 / A / -19.2; "Joy to the World" 2:14 / 86 / A-flat / -19.2; "It Came Upon the Midnight Clear" 2:46 / 130 / A-flat / -20.4; "O Little Town of Bethlehem" 2:48 / 122 / G / -19.2. Robert Shaw Chorale and Mormon Tabernacle Choir albums were looked up too but have (almost) no AcousticBrainz data.

### Era assessment of the master target (2026-11-25)
**What the current target is.** `caroling` reuses the `rock` curve (Pestana et al. 2013, pop and rock number-one singles 1950-2010) at `eq` 0.5 and -14 LUFS; this brief already notes that "a choir-and-bells arrangement without low instruments will show low-end boosts at the EQ limit, which is the borrowed curve, not a mix fault".

**Measured** [M] (method, validation and limits in docs/genres/trance/README.md (S9); AcousticBrainz Bark-band data, medians, dB relative to each track's level at 510 Hz-2 kHz). Two yardsticks: the MusicBrainz tags `christmas`, `carol`, `choral` (1,195 tracks 1995-2021: cathedral choirs and pop Christmas mixed), and the **five albums of "Catalogue measurements" above** (Ray Conniff Singers, Pentatonix, Straight No Chaser, Chanticleer, King's College; 67 tracks).
| Band (Hz, as analysed) | tags, 2015-21 | the five albums (middle-half width) | `rock` curve | 012 The Note She Kept |
|---|---|---|---|---|
| 32-97 | -0.9 | +1.4 (18 dB) | +6.2 | +3.6 |
| 97-140 | +0.2 | -0.1 (15 dB) | **+9.1** | **+9.7** |
| 140-183 | -1.0 | -3.1 (9 dB) | **+8.2** | **+7.6** |
| 183-291 | +2.8 | +3.9 | +9.2 | +8.9 |
| 510-630 | +3.4 | +6.1 | +2.4 | +3.6 |
| 3700-4400 | -12.6 | -13.3 | -4.9 | -3.7 |
| 5300-6400 | -17.7 | -17.4 (12 dB) | -7.3 | -11.4 |
| 7700-9500 | -20.3 | -16.7 (15 dB) | -9.8 | -14.1 |
| 9500-12000 | -23.2 | -19.5 (17 dB) | -12.3 | -18.8 |
| 12000-15500 | -27.5 | -28.4 (18 dB) | -16.6 | -22.7 |

- **The curve against carol records:** `rock` asks for 9-11 dB more at 97-183 Hz, 5 dB more at 32-97 and 183-291 Hz, and 7-12 dB more from 3.7 kHz up than the five albums have at their median. A choir's energy sits at 300 Hz-1.5 kHz; it has neither a rock band's low mids nor its cymbals.
- **012 The Note She Kept** was pulled toward that curve: about 10 dB more at 97-183 Hz than the reference albums (the organ pedal and cello in the mix; the master's EQ also sat at its boost limit at 31.5-63 Hz), 5-10 dB more at 3.7-7.7 kHz. Estimated loudness of the albums: median -19.1 LUFS (middle half -20.6 to -13.6); 012 was mastered to the genre setting, -14.
- **The spread is the second finding:** between these albums the low end differs by 15-18 dB and the top by 12-18 dB (an a cappella pop group, a 1965 studio chorus and a chapel choir share little but the repertoire). No single curve describes "caroling". A tonal target can only be a loose guard here.
- **A current target.** *Interim* [M, fitted to the five albums as in docs/genres/trance/README.md (S9); residual up to 1.8 dB; adopted 2026-11-25 as `caroling_ref`, below]: 31.5 Hz -20.5, 40 -16.5, 50 -11.5, 63 -7, 80 -4, 100 -2.5, 125 -4, 160 -4.5, 200 -3.5, 250 0, 315 +1, 400 +2.5, 500 +3.5, 630 +4, 800 +2.5, 1k 0, 1.25k -2, 1.6k -3, 2k -5.5, 2.5k -7, 3.15k -9.5, 4k -12, 5k -15.5, 6.3k -19, 8k -17, 10k -20, 12.5k -27.5, 16k -34.5 (dB re 1 kHz). Recommended use [H]: `eq` 0.2-0.3, no low-end boosts at all (clean-up and a ceiling only), and the loudness decision revisited (-16 to -18 LUFS would sit inside the references). *Definitive:* the owner names the carol sound meant (street carolers and bells, or a chapel choir) and 20-30 such recordings are measured locally (the v1 production guide "Era-appropriate targets").
- **Adopted (2026-11-25): `caroling_ref`**, the default target of `--genre caroling` (the five albums, 67 tracks), with the recommended use: `eq` 0.3 and no low-end boosts (`max_low_boost_db` 0). Against the borrowed `rock` curve -8 to -11 dB at 100-200 Hz, +2.5 dB at 500-630 Hz, -4 to -12 dB from 2 kHz up. The loudness (-14 LUFS) is unchanged: whether to move toward the albums' -19 is the owner's decision. It is the same measurement refit by `tools/refcurve.py` (which reproduces the medians above within 0.4 dB; curve, n, spread and validation in the v1 mastering guide "Era targets", provenance in engine/genres.json); the released tracks keep their masters until the owner approves a remaster (`master --published` reproduces their settings).

Sources for these two sections: iZotope, EQ cheat sheet: https://izotope.com/en/learn/eq-cheat-sheet ; M. Houghton, How to achieve better separation in your mixes, Sound On Sound (2022): https://www.soundonsound.com/techniques/how-achieve-better-separation-your-mixes ; M. Senior, Q. What should I EQ to improve my muddy mixes?, Sound On Sound (2008): https://www.soundonsound.com/sound-advice/q-what-should-eq-improve-my-muddy-mixes ; a professional trance producer's EQ map (2026; docs/genres/trance/); MusicBrainz search API and AcousticBrainz low-level data (CC0; https://acousticbrainz.org/), measured 2026-11-25; everything else in the v1 production guide "Sources". Also: Thinkspace Education, Great mixing advice can ruin your orchestral mix: https://thinkspace.ac.uk/blog/great-mixing-advice-can-ruin-your-orchestral-mix/

### Granularity: strands, eras and the current carol (researched 2026-11-25)
Item 10 of the v1 production guide section 5. Labels: **[M]** measured here, **[S]** a named source, **[H]** hand-tuned. Catalogue numbers are AcousticBrainz (Essentia 2.1-beta2) data for MusicBrainz releases, measured 2026-11-25 with `tools/refcurve.py catalogue` and a per-album script (method under "How the strands were measured"); like every catalogue number in this repo they end in 2022 and come from users' files of any edition (CD reissues of the mid-century records).

**What a brief names.** A caroling brief names its **strand** (below) and, if it wants one, its **era**. A brief that names neither takes the **current practice** (the checklist at the end of this section) and the default `--genre caroling` master. Spectre makes instrumentals: in every strand the carolers are a choir texture, never a lead singing verses.

#### The dimensions, and why each boundary is there
1. **Strand (tradition and setting): the dimension that changes the sound most.** Six strands, split where the ensemble, the room and the master change together, and the catalogue shows it: between the choir records and the a cappella records the tonal balance differs by up to 25 dB at 63-80 Hz and 16-20 dB at 6.3-10 kHz, the loudness by 9-10 dB and the dynamics (Essentia dynamic complexity) by a factor of two ("Mastering by strand" below) [M]. The strands:
   - **A. Street and door carolers** (Dickens quartets, neighbourhood caroling, Beacon Hill's handbells): a quartet to a dozen singers, SATB, unaccompanied or with handbells, outdoors. Its boundary is the setting (outdoors, walking, no microphones): it has almost no commercial recordings, so it has no measured master and borrows from A's nearest recorded neighbours (choir for the voicing, the default for the master) [S, see table].
   - **B. Choir carols** (the English cathedral and collegiate tradition of King's College and St John's, and the American concert choir: Robert Shaw, Chanticleer, the Tabernacle Choir): 12-360 voices, organ or orchestra, a long room, a classical master. **The UK and US halves measured the same** (within 3.5 dB in every band, about 1 dB typical; loudness -22.5 against -21.6 LUFS, dynamics 8.3 against 7.7) [M], so region is an influence on repertoire and arrangement here, not a separate sound: one strand, one target.
   - **C. Choral pop and the crooner standards** (Tin Pan Alley and mid-century: Bing Crosby, Nat King Cole, Andy Williams, Perry Como; the studio choruses of Ray Conniff, Harry Simeone, Mitch Miller, Norman Luboff): a soloist or a studio chorus of about 25 with orchestra, celesta and bells; mono or early stereo. It separates from B by its studio sound and loudness (reissues at -14 to -18.5 LUFS, half B's dynamics) and from D by its dark top [M].
   - **D. The a cappella school** (collegiate a cappella, Take 6, Straight No Chaser, Pentatonix, Home Free): five to sixteen close-miked voices, vocal bass (often with a digital octave below) and vocal percussion, a pop master. The brightest and loudest strand and the only one with a pop low end [M].
   - **E. Handbell choirs**: 8-15 ringers on two to five octaves, or 32 in the Tabernacle concerts; the instrument of strand A's Beacon Hill and of American churches. Measured data are too thin for a target (below).
   - **F. Brass carols**: the Salvation Army band or quartet at the kettle, the Moravian trombone choir, the brass quintet (Canadian Brass, Empire Brass) and the English brass ensemble (Philip Jones). A classical master, darker and leaner than B's choir at the bottom, a little less dynamic [M].
2. **Timeline: four periods**, split where a recording or arranging practice arrived, not on decades [S]:
   - **Mid-century records, about 1945-1966** (the first and last releases of the mid-century sets in MusicBrainz: Crosby's *Merry Christmas* 1945, Simeone's *Little Drummer Boy* album 1966). From the crooners' albums to the studio choruses: Conniff's Singers (1959: 12 women and 13 men, the women written where a big band's trumpets would be and the men on the saxophone lines, "wordless vocals that backed the melody" at first: [Space Age Pop](https://www.spaceagepop.com/conniff.htm)); *Carols for Choirs* (OUP, 1961: Willcocks's descants "have become standard", over a million copies: [Wikipedia, Carols for Choirs](https://en.wikipedia.org/wiki/Carols_for_Choirs)). Mono mixes on the early-1960s classics ("Jingle Bell Rock", the Ronettes' "Sleigh Ride"), hard-panned early stereo on Brenda Lee's ([iZotope 2025](https://www.izotope.com/community/blog/holiday-songs-lufs-2025)).
   - **The CD era, about 1980-2005.** The choir and brass catalogues of this repo are mostly from here: King's and St John's carol CDs (1986-1997), Rutter's Cambridge Singers (1993-1997), Canadian Brass Christmas albums (1985-2007), Take 6's *He Is Christmas* (1991), the Contemporary A Cappella Society (1991; [Wikipedia, Collegiate a cappella](https://en.wikipedia.org/wiki/Collegiate_a_cappella)). Masters of this period in the classical strands are quiet and dynamic (B -21 to -23, F -18 LUFS) [M].
   - **The a cappella and streaming era, 2008-2021.** Straight No Chaser's *Holiday Spirits* (2008), Pentatonix's four Christmas albums (2014-2021); the holiday canon becomes a yearly streaming playlist dominated by old recordings: "All I Want for Christmas Is You" (1994) is the most-streamed holiday song in almost every country Spotify surveyed, the 1950s and 1960s are represented by "Jingle Bell Rock" and "Rockin' Around the Christmas Tree" ([Spotify, via CBS News](https://www.cbsnews.com/news/mariah-carey-spotify-reveals-most-streamed-holiday-songs); [Just Jared on Spotify's 2024 decade list](https://www.justjared.com/2024/12/22/the-most-popular-holiday-songs-by-decade-spotify-reveals-streaming-data/)). Reissues of the mid-century records are mastered up for this: Nat King Cole's "The Christmas Song" measures -23.3 LUFS in its original transfer and -14.1 in the 1999 remaster (iZotope 2025). Inside this period the a cappella masters got louder: Take 6 1991 -14.6 LUFS, Straight No Chaser and Pentatonix 2016-2018 -9 to -10, with unchanged dynamics; the choir masters did not (per-album table below) [M].
   - **Current practice, 2022-2026** (the checklist at the end): no catalogue data (AcousticBrainz ends in 2022); sources only.
3. **Region: an influence, not a split.** The English cathedral tradition reached American choirs through *Carols for Choirs* and the King's broadcast (BBC every year since 1931: [King's College](https://www.kings.cam.ac.uk/history-festival-nine-lessons-and-carols)); the US added its own strands (the a cappella scene, about 1,200 US collegiate groups: Wikipedia, Collegiate a cappella; the handbell choir; the Salvation Army kettle quartet; the Moravian trombone choir; the Dickens caroler) [S]. Where measured, UK and US choirs sound the same (strand B) [M]; the British brass band (cornets, tenor horns, euphoniums, as at the Salvation Army) and the American brass quintet (two trumpets, horn, trombone, tuba) differ in instruments, not measurably in master (both in F; thin data).

#### The shared core (holds in every strand and era)
| element | the core | source |
|---|---|---|
| repertoire | the public-domain carols (above) and the Christmas standards; the tune is known and must be recognisable | this brief; [S] the catalogues' track lists |
| harmony | diatonic major, I-IV-V with secondary dominants at cadences, voices in close position with the tune on top | "Harmony, rhythm, form" above |
| form | strophic, two to four verses, variation by texture between verses, a held or slowed final cadence | the carol books above |
| meter | 3/4, 6/8 or 4/4, no backbeat in A, B, E, F; D and C may swing or add a beat (vocal percussion, a rhythm section) | [S] the strands below |
| voices | the carol is sung, or played as if sung: phrases end with breaths | this brief |
| length | 2:00-4:00 per carol (strand medians 2:25-3:37, below) | [M] |
| no sub | nothing below about 40 Hz in any strand; the lowest instrument is a vocal bass, an organ pedal, a tuba or an upright bass | [M] the curves below |
| loudness | quieter than the pop of its year: the Holiday 100 averages -12.9 LUFS against -8.3 for 2025 releases (iZotope 2025); every caroling strand measured is at or under -12.5 | [S], [M] |

#### Each strand's elements (checkable; "shared" or "varies")
| element | A street / door | B choir (cathedral, concert) | C choral pop, crooner | D a cappella | E handbells | F brass |
|---|---|---|---|---|---|---|
| ensemble size | 4 (SATB, two men two women) to about 12; troupes of 20-50 split into quartets ([KCUR](https://www.kcur.org/post/dickens-carolers-reveal-what-it-takes-keep-bringing-holiday-cheer-busy-kansas-citians); [Milwaukee Magazine](https://www.milwaukeemag.com/meet-wisconsins-traveling-troupe-of-dickens-carolers/)) | King's: 16 boy choristers, 14 choral scholars (ATB) ([King's College](https://www.kings.cam.ac.uk/choir/about-choir)); Chanticleer 12 men; the Tabernacle Choir 360 voices, 150-200 players and 32 handbell ringers ([Church News](https://thechurchnews.com/living-faith/2026/11/02/tabernacle-choir-orchestra-2026-christmas-concert-ticket-registration/)) | a crooner and orchestra; Conniff's 25 singers (Space Age Pop) | 5 (Pentatonix: bass, baritone, countertenor, soprano, beatboxer) ([Sound On Sound](https://www.soundonsound.com/techniques/inside-track-pentatonix)); collegiate groups 8-16 (Wikipedia) | 8 ringers for two octaves, 11 for three, 15 for four ([UMC Discipleship](https://umcdiscipleship.org/resources/all-about-handbells)) | 4 (the first Salvation Army band was a brass quartet: [Wikipedia](https://en.wikipedia.org/wiki/Salvation_Army_brass_band)); quintet 5; brass band about 25 | **varies** (4 to 360) |
| voicing | SATB, tune in soprano | SATB or SATB divisi, trebles on top (King's), a descant over the last verse | unison or block harmony, wordless "oo" and "ah" pads behind a soloist (C) | close harmony in 5-6 parts, lead plus backing, vocal bass, vocal percussion | bells in chords and melody, ringing on (LV) | four-part chorale | **varies** |
| last-verse devices | a key lift rare; a held last chord | **descant and reharmonised last verse** (Willcocks; *Carols for Choirs*), organ full | modulation up a step (Dalla Riva: a quarter of No. 1 hits 1958-1990 had a key change, almost none after 1990: [NPR 2022](https://www.npr.org/2022/11/30/1139707179/where-did-all-the-key-changes-go)) | key lifts and big final chords (Pentatonix; no measured count) | a peal; martellato accents | a descant on a trumpet or cornet | **varies** |
| instruments | voices, handbells, sometimes a lantern-and-songbook look only | organ; orchestra (Rutter, the Tabernacle Choir); handbells | orchestra, celesta, glockenspiel, sleigh bells, harp | none (strand's identity); since 2025 Pentatonix adds brass, woodwinds, strings and harp (below) | handbells, handchimes; techniques LV, martellato, shake, thumb damp, mallets ([Handbell Musicians of America notation guide](https://handbellmusicians.org/wp-content/uploads/2022/11/NotationGuide.pdf)) | trumpets or cornets, horn or tenor horns, trombones, euphonium, tuba | **varies** |
| low end (measured) | not measured | **none below 100 Hz**: -17 to -25 dB re 1 kHz at 50-100 Hz | lean: -4.5 to -15 at 50-100 Hz (crooner); Bublé's 2011 retro album full (+2.5 to +3.5 at 63-100) | **full**: +3 to +3.5 at 80-100 Hz (vocal bass, "a digital lower octave": Wikipedia, Collegiate a cappella) | not usable (thin) | very lean: -12.5 to -25.5 at 50-100 Hz | **varies, up to 28 dB** |
| top end (measured, 6.3-10 kHz re 1 kHz) | not measured | darkest: -26.5 to -30 | dark: -14.5 to -23 | brightest: -10 to -11 | not usable | dark: -26 to -29.5 | **varies, up to 20 dB** |
| room | dry and close, short reflections, snow absorbs (this brief: Acentech) | long: a chapel or hall, the choir recorded at a distance (this brief: Sound On Sound) | a studio with echo chamber; the iZotope article praises the Ronettes' depth | dry close voices; church-preset reverb on the backing only, delays on the lead (Sound On Sound, Pentatonix) | a church; bells ring on | outdoors (kettle) or a church (Canadian Brass with the St Patrick's Cathedral organ, 1981) | **varies** |
| tempo and feel | walking pace, free; rubato | rubato, a ritardando, slow carols slower | swing or a light two-beat on the secular songs | a groove from vocal percussion on the secular songs, rubato on the carols | rubato; LV smears the beat | march or chorale | **varies** |
| length (median) | "two or three minutes" (Milwaukee Magazine) | 3:12 UK, 3:15 US [M] | 2:25 (1965 Conniff) to 2:49 crooners, 3:37 Bublé [M] | 3:01 [M] | 4:00 (Raleigh Ringers, not Christmas; thin) | 3:04 [M] | **varies** (2:25-3:40) |
| tuning | uneven, a group | pure intervals, straight tone, narrow vibrato (Ternström, above) | equal tempered with the orchestra | every voice tuned (Melodyne) before the mix (Sound On Sound) | fixed (the bells) | equal tempered | **varies** |

#### Mastering by strand (measured 2026-11-25)
AcousticBrainz has no true peak, LRA or stereo data. Loudness is estimated from ReplayGain (LUFS ≈ -23.7 - RG, ±1-2 dB; "Catalogue measurements" above). **Dynamics are Essentia's dynamic complexity** (the mean deviation of the loudness from its average, in dB; higher = more dynamic), a relative index: on Spectre's 15 published masters it correlates only loosely with LRA (r 0.44; slope about 1.4 LU per unit), and those masters span 2.9-5.4. 012 *The Note She Kept* measures **2.9** (-14.0 LUFS, LRA 5.2 LU, PLR 12.9 dB, pyloudnorm) [M, 2026-11-25].

| strand (set) | albums, years, tracks with data | est. LUFS median (middle half) | dynamic complexity | 32-140 Hz | 6.4-15.5 kHz | length |
|---|---|---|---|---|---|---|
| B choir, UK (King's, St John's, Cambridge Singers, Tenebrae, VOCES8, Tallis Scholars) | 13, 1986-2012, 43 | **-22.5** (-24.5 to -19.8) | **8.3** (6.6-10.1) | -13.9 | -29.2 | 3:12 |
| B choir, US (Chanticleer, Robert Shaw Chorale, Tabernacle Choir) | 10, 1987-2010, 63 | **-21.6** (-23.9 to -19.7) | **7.7** (6.4-8.7) | -10.8 | -27.5 | 3:15 |
| F brass (Canadian Brass ×6, Empire Brass, Philip Jones) | 8, 1982-2013, 44 | **-18.1** (-20.8 to -16.2) | 5.6 (4.7-6.6) | -8.1 | -28.0 | 3:04 |
| C mid-century choral pop (Conniff, Mitch Miller, Robert Shaw; reissues) | 11 listed, 20 tracks with data (thin) | -18.5 (-19.6 to -14.2) | 3.3 (3.1-4.2) | +1.9 | -19.5 | 2:25 |
| C crooner standards (Crosby, Cole, Williams, Como; CD reissues 1986-2019) | 7, 55 | **-14.1** (-16.1 to -12.5) | 4.8 (4.3-5.4) | -0.2 | -19.5 | 2:49 |
| C current retro (Michael Bublé, *Christmas*, 2011) | 1 album, 15 | -9.9 (-10.9 to -9.1) | 4.6 (4.0-5.2) | +7.4 | -14.2 | 3:37 |
| D a cappella (Pentatonix 2014-2018, Straight No Chaser 2008-2016, Take 6 1991; Home Free 2010 has no data) | 8, 87 | **-12.5** (-14.4 to -10.2) | **4.0** (3.4-5.1) | +7.9 | **-10.6** | 3:01 |
| E handbells (Raleigh Ringers, Sonos) | 18 tracks, mostly not Christmas, no lossless file | -28.7 (?) | 7.2 | -2.7 | -15.4 | 4:00 |
| the five albums (`caroling_ref`) | 5, 1965-2014, 67 | -19.1 (-20.6 to -13.6) | | | | |
| Billboard Holiday 100, 10 songs (iZotope 2025) | 1957-2014 | average -12.9 (-8.8 to -23.3); LRA 7.0 (3.5-13.5); true peaks -7.8 to +1.3 dBTP | | | | |

("32-140 Hz" and "6.4-15.5 kHz": the medians of the tracks' mean Bark-band levels in those ranges, dB re 510 Hz-2 kHz.)

**Per-album loudness and dynamics** (est. LUFS / dynamic complexity / tracks with data): B UK: King's College 1986 -22.6 / 7.0 / 14, 1997 -21.7 / 6.9 / 12, *Noël* 1995 -21.6 / 7.3 / 7; VOCES8 2012 -23.8 / 10.6 / 18. B US: Chanticleer 1995 -23.0 / 6.6 / 17, 2001 -21.4 / 8.0 / 18, 2010 -20.1 / 8.1 / 15; Robert Shaw Chorale 1987 -23.7 / 8.4 / 10. C: Crosby *Merry Christmas* (1995 CD) -15.3 / 4.7 / 10, (2019 digital) -13.8 / 4.6 / 9; Cole *The Christmas Song* (1986 CD) -14.0 / 5.3 / 11, (1999) -13.9 / 5.2 / 14; Andy Williams (2004 CD) -15.6 / 4.2 / 11; Como (2001) -13.4 / 5.0 / 18; Conniff (2004 CD of the 1965 album) -19.4 / 3.2 / 12; Mitch Miller (1999 digital) -14.1 / 3.3 / 7; Bublé 2011 -9.9 / 4.6 / 15. D: Take 6 1991 -14.6 / 4.7 / 10; Straight No Chaser 2008 -13.6 / 4.5 / 14, 2009 -12.9 / 4.0 / 15, 2016 **-9.1** / 4.2 / 15; Pentatonix 2014 -12.4 / 4.0 / 11, 2016 -18.5 / 3.3 / 11 (an outlier: the users' files of this album are quiet; its dynamics are not), 2018 **-10.0** / 3.2 / 11. F: Canadian Brass 1994 -20.8 / 5.9 / 18, 1997 -16.2 / 5.1 / 20 (the other brass albums have 1-3 tracks with data). **What it shows over time:** the choir records do not get louder (King's 1986 -22.6, VOCES8 2012 -23.8); the a cappella records do, by about 4 dB in 25 years (Take 6 1991 -14.6, both groups' 2016-2018 albums -9 to -10) with the same dynamics. Albums with no AcousticBrainz data: Simeone, Luboff, Shaw 1950s, the Tabernacle Choir, St John's, Tenebrae, Home Free, Philip Jones.

**Tonal curves** (dB re 1 kHz, `tools/refcurve.py` fits; the existing `caroling_ref` for comparison):
| Hz | `caroling_ref` | choir UK | choir US | **`caroling_choir`** (UK + US) | **`caroling_acappella`** | crooner | brass | mid-century (thin) |
|---|---|---|---|---|---|---|---|---|
| 31.5 | -18.5 | -23 | -22.5 | **-22.5** (19.9) | **-14** (9.9) | -28 | -32.5 | -20.5 |
| 40 | -14 | -24 | -24 | **-24** (12.4) | **-8.5** (7.4) | -21 | -29 | -15 |
| 50 | -9.5 | -24.5 | -25 | **-25** (12.4) | **-3.5** (7.4) | -15 | -25.5 | -10 |
| 63 | -6.5 | -23.5 | -24.5 | **-24.5** (12.4) | **+0.5** (7.4) | -9.5 | -22 | -5.5 |
| 80 | -4.5 | -21 | -22.5 | **-22** (12.4) | **+3** (7.4) | -6.5 | -17.5 | -3 |
| 100 | -4 | -17 | -18.5 | **-17.5** (8.2) | **+3.5** (4.1) | -4.5 | -12.5 | -2 |
| 125 | -4.5 | -12.5 | -13.5 | **-13** (8.2) | **+2** (4.1) | -3.5 | -9 | -3 |
| 160 | -5 | -10 | -9.5 | **-9.5** (6.8) | **+0.5** (5) | -1.5 | -7.5 | -3.5 |
| 200 | -3.5 | -8.5 | -6 | **-7** (6.1) | **0** (4.9) | +0.5 | -6.5 | -2 |
| 250 | -1 | -6.5 | -3 | **-4.5** (6.1) | **+0.5** (4.9) | +1 | -4.5 | 0 |
| 315 | 0 | -3.5 | 0 | **-1.5** (5.1) | **+1** (5.1) | +1 | -2 | +1 |
| 400 | +2 | 0 | +2 | **+1.5** (5) | **+1** (4.1) | +2 | -0.5 | +1.5 |
| 500 | +4 | +3.5 | +3.5 | **+4** (5) | **+1.5** (4.1) | +2.5 | +0.5 | +3 |
| 630 | +4 | +4.5 | +3.5 | **+4** (2.9) | **+2** (2.4) | +2 | +0.5 | +3 |
| 800 | +1.5 | +1.5 | +1.5 | **+1.5** (2.7) | **+1.5** (2.1) | +1 | 0 | +1.5 |
| 1000 | 0 | 0 | 0 | **0** (3.5) | **0** (1.5) | 0 | 0 | 0 |
| 1250 | -1.5 | -1 | -3.5 | **-2** (3.3) | **-1.5** (1.9) | -1 | -0.5 | -0.5 |
| 1600 | -4 | -5.5 | -7.5 | **-6.5** (4.1) | **-2.5** (2.1) | -3.5 | -2 | -1.5 |
| 2000 | -6.5 | -9.5 | -10 | **-10** (5) | **-4.5** (4.1) | -5.5 | -5 | -3.5 |
| 2500 | -7 | -10 | -9.5 | **-10** (4.8) | **-6.5** (4.7) | -6 | -8 | -4.5 |
| 3150 | -8.5 | -13.5 | -11 | **-12** (4.9) | **-7.5** (4.2) | -7 | -12.5 | -6 |
| 4000 | -13 | -22 | -19.5 | **-20** (5) | **-10** (6.2) | -9.5 | -17.5 | -10.5 |
| 5000 | -17 | -28 | -26.5 | **-26.5** (3.6) | **-11.5** (5.8) | -12.5 | -22.5 | -14 |
| 6300 | -18 | -28 | -26.5 | **-27** (4.5) | **-11** (3.8) | -14.5 | -26 | -15 |
| 8000 | -18 | -27.5 | -27 | **-27** (4.5) | **-10** (5.1) | -17 | -28 | -16 |
| 10000 | -20.5 | -30 | -30 | **-30** (5.2) | **-10.5** (4.5) | -23 | -29.5 | -19.5 |
| 12500 | -28 | -35.5 | -35 | **-35** (5.8) | **-15** (4.3) | -30.5 | -33 | -26.5 |
| 16000 | -36 | -41.5 | -41 | **-41** (5.9) | **-22.5** (5.3) | -37.5 | -37.5 | -34 |

Fits: choir UK n 43, residual ≤2.5 dB; US n 63, ≤2.7; **`caroling_choir` n 106 (23 albums, 1986-2012, 64% lossless), est. -22.3 LUFS (-24.3 to -19.7), residual ≤2.5 dB (mean 0.62)**; **`caroling_acappella` n 87 (8 albums, 1991-2018, 29% lossless), est. -12.5 LUFS (-14.4 to -10.2), residual ≤1.9 dB (mean 0.39)**; crooner n 55, ≤1.1; brass n 44, ≤5.7 (thin at the bottom); mid-century n 20, ≤6.8 (thin). In brackets: the middle-half width per band (dB) of the two proposed targets. The curve files (with track lists) are `caroling_choir.json` and `caroling_acappella.json` in the proposal folder.

What it says:
1. **Two masters, not one.** The choir (B) and the a cappella (D) records sit at the two ends of every measure: 9-10 dB apart in loudness, about twice as dynamic (8 against 4), 20-25 dB apart at 50-100 Hz and 16-20 dB apart at 6.3-10 kHz. `caroling_ref` was fitted to a mix of both (two a cappella albums, two choirs, Conniff), which is why its spread was 15-18 dB at the low end and on top (Era assessment above): it describes neither.
2. **The choir master is a classical master.** -21.6 to -22.5 LUFS, no low end, the top falling 27-30 dB under 1 kHz by 6-10 kHz: distance and the room supply the top, not air EQ. Classical mastering practice agrees: -16 to -20 LUFS for full ensembles and lower for chamber pieces, "little limiting" or none, volume riding instead of a limiter ([Sage Audio](https://www.sageaudio.com/articles/how-to-master-dynamic-classical-music); [Violet Recording](https://violetrecording.com/how-to-master-classical-music/); [Sound On Sound Q&A](https://www.soundonsound.com/sound-advice/q-how-should-compress-classical-recording); an AES panel's mastering engineer: "around -20 LUFS or even lower", [AES](https://aes2.org/?p=59290)).
3. **The a cappella master is a pop master.** -12.5 LUFS, the dynamics of Spectre's own pop masters, a full 80-100 Hz from the vocal bass and the brightest top of any strand (two de-essers on the lead, Melodyne on every voice before the mix, compression on every part: Sound On Sound's Inside Track on a 2015 Pentatonix session, not a Christmas one; *That's Christmas to Me* was mixed by Ed Boyer and mastered by Bill Hare: [Wikipedia](https://en.wikipedia.org/wiki/That%27s_Christmas_to_Me)).
4. **Brass carols** sit between (-18 LUFS, dynamic complexity 5.6), leaner at the bottom than any strand (-12.5 dB at 100 Hz, -22 at 63 Hz) and as dark on top as the choir. One ensemble dominates the set (Canadian Brass, 6 of 8 albums): no target proposed.
5. **The crooner standards** measure as CD and streaming reissues (-14.1), not as originals (Cole's original transfer -23.3, iZotope). Their curve is within 4.5 dB of `caroling_ref` from 125 Hz to 8 kHz: no separate target needed.
6. **012 was mastered like a pop carol** (dynamic complexity 2.9, with 004 the lowest of Spectre's fifteen masters, and lower than every caroling set) toward a curve that mixed choirs and a cappella. For a choir carol that is the wrong end; for a pop carol it is the right loudness.

**Low end, width and top, by strand** (sources; AcousticBrainz is mono, so width is not measured):
- *B choir:* a spaced pair or ORTF across the choir, outriggers for a large one, the organ on a spot mic (Sound On Sound, above): a natural, wide image; the low end is the organ pedal alone; no de-essing or air boosts in the sources; true peak: classical masters are peak-normalised with "little limiting" (Sage Audio), so their PLR is high (about 18-22 dB if peaks reach -1 dBTP at -20 to -23 LUFS) [H: inferred, not measured].
- *D a cappella:* stacks of doubled backing voices on their own buses, a choir widened with a stereo imager (Waves S1), the bass vocal through a channel strip with multiband compression (Sound On Sound): a wide, dense pop image; the vocal bass and vocal percussion in the centre [H: standard pop practice, no a cappella source].
- *C mid-century:* mono (early 1960s) or hard-panned early stereo (Brenda Lee: backing vocals hard left, band hard right; iZotope 2025); reissues are brighter, louder and wider than the originals and can sound "flat and distorted" (iZotope on Cole's 1999 remaster).
- *Playback:* the Holiday 100 is the streaming-and-radio canon (Billboard); choir carols are released on CD and broadcast (the King's service on BBC radio since 1931) and heard in churches; Pentatonix's 2025 album was also mixed for immersive audio (Josh Bowman: [Wikipedia](https://en.wikipedia.org/wiki/Christmas_in_the_City_(Pentatonix_album))). **On streaming a quiet choir master stays quiet:** Spotify normalises each track of a playlist to -14 LUFS but raises a quiet track only as far as its true peak allows, keeping 1 dB of headroom ("a track at -20 dB LUFS with a -5 dB FS true peak is raised only to -16"; [Spotify](https://support.spotify.com/us/artists/article/loudness-normalization/)); Apple Music's Sound Check aims at about -16 LUFS ([iZotope](https://www.izotope.com/en/learn/mastering-for-streaming-platforms), secondary source). A choir carol at -22 LUFS with peaks at -1 dBTP plays 8 dB under the pop carol before and after it in a holiday playlist.

#### Instrumental carol records (measured 2026-12-01)
The owner's decision "measure first": the default's loudness was open between -14 (the streaming norm, a choice) and -19 (the five mostly sung albums of `caroling_ref`), because no instrumental set had been measured. This is that set [M]. List: data/catalogue_references.json `albums.caroling_instrumental` (MusicBrainz releases; `tools/catalogue_stats.py albums caroling_instrumental` reproduces the ensemble medians); loudness is AcousticBrainz ReplayGain as everywhere here (LUFS = -23.7 - RG, about 1-2 dB), tracks of at least 60 s, each recording once.

**Selection.** Instrumental Christmas records of the ensembles this genre casts in its default mode: brass, organ, solo piano, small ensembles (solo and small groups of guitar, harp, strings, hammered dulcimer, mandolin, cello), and three mid-century orchestral carol records as a comparison set for the `crooner` strand. Left out: records with a sung lead or a choir, with a drum kit or a rhythm section (those are `caroling_crooner`), synthesizer records, and records that are not Christmas records. One edition per album (the one with most tracks with data). About 130 album queries and 33 artist discographies were searched; most Christmas records of brass bands, organists and handbell choirs have no AcousticBrainz data.

**Coverage.** 49 albums, 680 tracks, 626 with data, **622 counted**. Uneven: no handbell Christmas record has data (seven handbell ensembles and three title searches: none), four of the six organ albums are one organist's budget series, three of the nine brass albums are one quintet, and nothing brass or organ is newer than 2003. Year labels are the first release or recording as far as the release shows it, a few entered by hand.

| ensemble | albums, years | tracks | est. LUFS median (middle half) | dynamic complexity (middle half) |
|---|---|---|---|---|
| brass (quintets, ensembles, one brass-band collection) | 9, 1981-2003 | 120 | **-19.3** (-21.1 to -17.5) | 5.7 (4.8-6.6) |
| organ | 6, 1991-1993 | 70 | **-21.1** (-23.9 to -19.0) | 4.3 (3.4-5.0) |
| piano | 10, 1982-2019 | 131 | **-18.9** (-21.6 to -16.5) | 7.2 (5.9-9.0) |
| small ensemble | 21, 1967-2018 | 261 | **-16.9** (-20.5 to -12.4) | 5.0 (4.2-5.9) |
| orchestra (comparison, thin) | 3, 1958-1959 in reissues | 40 | -15.0 (-17.4 to -11.9) | 5.1 (4.1-5.6) |
| **all** | **49, 1958-2019** | **622** | **-18.3** (-21.1 to -15.6); album medians -18.1 (-20.8 to -15.6) | 5.3 (4.3-6.7) |
| all without the orchestras | 46 | 582 | -18.7 (-21.3 to -15.8) | 5.4 (4.3-6.8) |

By period of the record: until 1989, 15 albums, 216 tracks, -19.8 (-22.9 to -17.3); 1990-1999, 19 albums, 239 tracks, -19.3 (-21.7 to -17.0); 2000-2008, 6 albums, 69 tracks, -17.2 (-18.9 to -15.7); **2009-2019, 9 albums, 98 tracks, -11.6 (-13.1 to -10.7)**. Everything until 2008 together: 524 tracks, -19.2 (-21.6 to -16.9).

**Per album** (est. LUFS median / tracks counted): *brass:* Canadian Brass, *Christmas With the Canadian Brass and the Great Organ of St. Patrick's Cathedral* (1981, ed. 1991) -23.3 / 15; Canadian Brass, *Noël* (1994) -20.8 / 18; Canadian Brass, *A Christmas Experiment* (1997) -16.2 / 20; Empire Brass, *Joy to the World* (1988) -19.3 / 17; Dallas Brass, *Christmas Brass* (1994) -19.6 / 12; Solid Brass, *Solid Brass: Christmas With Solid Brass* (1988) -21.1 / 13; Various Artists, *A Brass Band Christmas* (2002) -17.9 / 16; The Cathedral Brass, *Christmas Brass* (2003) -18.4 / 5; London Brass, *Christmas with London Brass* (1990) -15.1 / 4. *organ:* Kenneth Abbott, *The Christmas Organ Vol 1* (1993) -21.3 / 13; Kenneth Abbott, *The Christmas Organ Vol 2* (1993) -21.0 / 12; Kenneth Abbott, *The Christmas Organ, Vol. 3* (1993) -20.6 / 13; Kenneth Abbott, *The Christmas Organ Vol 4* (1993, ed. 2002) -23.0 / 12; Herbert M. Hoffmann, *Christmas Carols for the Organ* (1991) -21.7 / 15; Kevin R. Blandford, *The Pipes of Christmas* (1991) -18.6 / 5. *piano:* George Winston, *December* (1982, ed. 2001) -23.8 / 14; David Lanz, *Christmas Eve (Piano Solos)* (1994) -21.6 / 14; Liz Story, *The Gift* (1994) -19.0 / 14; David Nevue, *O Come Emmanuel* (2003) -14.8 / 14; Jon Schmidt, *Jon Schmidt Christmas* (1997) -20.9 / 14; Danny Wright, *An Intimate Christmas* (2004) -18.4 / 12; Michael Allen Harrison, *Enchanted Christmas* (1993) -21.9 / 13; Brian Crain, *A Traditional Christmas* (1998) -15.8 / 7; John Tesh, *A Romantic Christmas* (1992) -16.8 / 15; Rick Wakeman, *Christmas Portraits* (2019) -16.1 / 14. *ensemble:* John Fahey, *The New Possibility* (1968, ed. 1993) -17.6 / 19; John Fahey, *Christmas Guitar* (1982, ed. 1986) -24.9 / 26; Various Artists, *A Winter’s Solstice* (1985) -20.6 / 10; Liona Boyd, *A Guitar for Christmas* (1981) -22.4 / 12; Charlie Byrd, *Christmas Carols for Solo Guitar* (1967) -15.5 / 13; Charlie Byrd, *The Charlie Byrd Christmas Album* (1982) -20.4 / 18; Tommy Emmanuel, *All I Want for Christmas* (2011) -11.0 / 12; Bonnie Rideout, *A Scottish Christmas* (1996) -17.2 / 16; Paul Winter Consort, *Wintersong* (1986) -18.0 / 9; David Grisman, *David Grisman's Acoustic Christmas* (1983, ed. 1986) -20.8 / 10; Maggie Sansone, *Ancient Noëls* (1993) -16.1 / 13; Tingstad & Rumbel, *Star of Wonder* (1994) -17.3 / 9; The Saint James Harp Quartet, *Christmas With the Saint James Harp Quartet* (2005) -20.7 / 10; Boccherini Guitar Quartet, *Christmas Guitar* (2001) -15.9 / 12; Michelle Beauchesne, *Cello Christmas* (2009) -12.5 / 16; Steven Sharp Nelson, *Christmas Cello* (2011) -10.7 / 11; Luke Brindley, *Christmas Guitar* (2017) -10.1 / 10; Cherry Pill, *Gloria Volume II Christmas Carols for Violin and Guitar* (2018) -12.1 / 10; Adragante, *Christmas Celtic Harp* (2013) -12.9 / 6; Little Kitty Williams, *Little Kitty's Christmas Harp* (2018) -10.9 / 7; The Piano Guys, *A Family Christmas* (2013) -10.6 / 12. *orchestra:* Mantovani, *Favorite Christmas Carols* (1958, ed. 1996) -18.1 / 13; Leroy Anderson, *A Leroy Anderson Christmas* (1959, ed. 2004) -12.0 / 21; 101 Strings, *The Glory of Christmas* (1958) -15.6 / 6.

**What it says.**
1. **The set contradicts -14.** No ensemble's median is within 2 dB of it except the thin orchestral reissues (-15.0); 14 of the 49 albums have a median at or above -15, 30 at or below -17.
2. **Until 2008 the instrumental carol record is a classical-level master whatever the ensemble**: brass -19.3, organ -21.1, piano -19.4 (9 albums until 2004), small ensembles -18.7 (12 albums until 2001). That is the v1 note's "-19", measured now on the right kind of record.
3. **The records of 2009-2019 are 7-8 dB louder (-11.6)**, at the level of the a cappella pop strand (-12.5). They are nine albums: eight solo or duo guitar, cello and harp releases (most of them small or self-released) and one solo-piano album (-16.1). No brass, organ, handbell or mixed-ensemble record of this period has data, so the split by period is also a split by kind of record: it does not show that a brass or organ carol is mastered louder today.
4. **The data split by period, not by ensemble.** Within a period the ensembles lie 1-2 dB apart, inside the estimate's error.
5. **Dynamics:** the set's dynamic complexity (5.3) lies between the pop-dynamic strands (3.3-4.8) and the `keep` strands (brass 5.6, handbells 7.2, choirs 7.7-8.3); solo piano moves most (7.2). The loud records of 2009-2019 are not flatter by much (4.9).
6. **Tonal balance** (the same 622 tracks through `refcurve.py catalogue`, fit residual at most 0.9 dB; not added to engine/targets.json): `caroling_ref` lies within 5.7 dB of the instrumental median from 32 Hz to 15.5 kHz (mean 2.0 dB); the instrumental records carry 2-4.5 dB more at 100-400 Hz and are 5-6 dB darker at 6.4-12 kHz. `caroling_choir` is up to 12 dB off (mean 3.8 dB). The default keeps `caroling_ref` at `eq` 0.3; an own instrumental target is possible from this list and has not been adopted.

**The decision (2026-12-01): the default masters at -18 LUFS** (genres.json `caroling.master.lufs`, -14 until then). It is the set's median (-18.3; album medians -18.1), rounded because the estimate is good to 1-2 dB, and the level of the `choir` and `brass` strands. It follows neither proposal exactly: -14 is contradicted, and -19 is the median of the records until 2008 (-19.2), not of the whole set. The median of the whole set was taken, and not the newest period's -11.6, because that period holds only one kind of record (point 3), while the ensembles the default casts (a lead over four parts on brass, organ, strings, piano, with bells) sit at -19 to -21 wherever they have data. A brief for the close-miked solo guitar, cello or harp record of today has measured grounds for about -12; no strand exists for it (README, open issues). Per strand nothing moves: `brass` stays at -18 (measured again on 120 tracks of seven ensembles: -19.3, the old set -18.1); organ and strings map to `choir` (-18; organ measured -21.1, treated like the choirs' -22.3: inside the classical guidance, 4 dB over the median for streaming); `crooner` stays at -14 (the orchestral reissues -15.0, thin); `street` and `handbells` stay hand-tuned at -16 with no data, now 2 dB over the default.

#### Which master each brief uses (merged into the engine 2026-11-26: genres.json `caroling.master_by_strand`)
| brief names | `--target` | `--lufs` | `--tp` | `--eq` | low-end boosts | why |
|---|---|---|---|---|---|---|
| nothing, or "current" | `caroling_ref` (the default, unchanged) | **-18** since 2026-12-01 [M] (-14 until then [H]) | -1 | 0.3 | none | the median of 49 instrumental carol records, 622 tracks: -18.3 ("Instrumental carol records" above). Until then -14: a loudness between the strands (Holiday 100 average -12.9, choirs -22), at the level Spotify plays everything |
| strand A (street, door) or E (handbells) | `caroling_ref` | -16 [H] | -1 | 0.3 | none | no measured masters for either; the outdoor quartet and the handbell choir are acoustic and unamplified, so the master leans toward the classical strands; -16 is Apple's playback level and leaves the dynamics of an outdoor group |
| strand B (choir, cathedral, church, concert choir) | **`caroling_choir`** (new, measured) | **-18** [H] | -1 | 0.3 | none | measured median -22; classical guidance -16 to -20; -18 keeps the choir dynamic (the limiter barely works) while costing 4 dB, not 8, against pop neighbours in a playlist |
| strand C (crooner, mid-century choral pop) | `caroling_ref` | -14 | -1 | 0.3 | none | the reissues' median -14.1; the curve is within 4.5 dB of the crooner curve; mono for the early-1960s sound is a mix decision (engine gap) |
| strand D (a cappella, pop carol, Pentatonix) | **`caroling_acappella`** (new, measured) | **-12** | -1 | 0.5 | allowed (as other genres) | measured median -12.5, Holiday 100 average -12.9; the curve is tight enough for a firmer `eq` (spread below); the vocal bass is the low end |
| strand F (brass) | `caroling_choir` [H] | -18 | -1 | 0.3 | none | measured -18.1 and as dark as the choirs; the brass set is too one-ensemble for its own curve. Loudness measured again on nine albums of seven ensembles (120 tracks, 2026-12-01): -19.3 (-21.1 to -17.5); -18 stays |
| an era: mid-century | as C | -16 [H] | -1 | 0.3 | none | the mid-century recordings as streamed today span -10.5 to -23.3 LUFS (Andy Williams -10.5, the Ronettes -11.5, Brenda Lee -15.9, Cole's original -23.3: iZotope 2025); the choral-pop reissues measure -18.5 (thin) and the crooner reissues -14.1; -16 is between |

`translate`: 0.2 everywhere, 0.3 for D (a vocal bass leads) [H]. `mono_below` 120 stays.

#### Current practice (2023-2026): the checklist
For a brief that asks for a contemporary carol. Sources only: no catalogue data after 2022.
| # | element (newest first) | source | engine |
|---|---|---|---|
| 1 | **Voices first, instruments back**: the leading a cappella group added brass, woodwinds, strings and harp to its 2025 album, aiming at "the old classic Christmas sound — the Nat King Cole, Bing Crosby with the orchestra" and a "big band orchestral sound" | [Wikipedia, Christmas in the City](https://en.wikipedia.org/wiki/Christmas_in_the_City_(Pentatonix_album)); [iHeartRadio](https://ripcityradio.iheart.com/featured/iheartradio-live/content/2025-11-10-pentatonix-opens-up-about-posthumous-frank-sinatra-holiday-song-collab/) | strings (`strings_section`, `cello`, `viola`), `celesta`, `glockenspiel`, `vibraphone` exist; **brass and harp missing** |
| 2 | **Retro orchestral pop** remains the canon's sound: Bublé's 2011 album was reissued in 2021, 2024 and 2025 editions; Kelly Clarkson's "Underneath the Tree" (2013) is the loudest of iZotope's ten Holiday 100 songs (-8.8 LUFS) | MusicBrainz releases; iZotope 2025 | as 1 |
| 3 | **A new carol every year** in the cathedral tradition: King's commissions (Cheryl Frances-Hoad, *The Cradle*, 2023; Bill Ives, *Three Points of Light*, 2024); *Carols for Choirs 6* (2023, Chilcott and Hill) | [Wise Music](https://www.wisemusicclassical.com/news/4668/A-new-carol-for-Kings-by-Cheryl-Frances-Hoad/); [Magdalen College](https://www.magd.ox.ac.uk/news/bill-ives-commissioned-to-write-a-new-carol/); Wikipedia, Carols for Choirs | an original melody in the idiom: the producer writes it (this brief, "Public-domain carols") |
| 4 | **Choir with orchestra and bells** as the big American Christmas concert: 360 voices, 150-200 players, 32 handbell ringers (the Tabernacle Choir, 2022-2026); VOCES8 Foundation Choir and Orchestra, *A Choral Christmas* (2023) | Church News; MusicBrainz | svs choir (female voices plus `hanami-male`; SATB not yet tried), `strings_section`, `bell` `"clean"`; organ weak; brass, handbell missing |
| 5 | **The descant and the last-verse lift** stay the carol's climax device in choirs (Willcocks standard), while pop key changes have nearly vanished since 1990 (NPR 2022) | as above | writing; a key lift is notes in the new key (or a new track with `transpose`) |
| 6 | **Dry, tuned, close voices**: each voice tuned, de-essed twice, the backing voices alone into a church reverb, the lead on a quarter-note and a slap delay; the vocal bass with a digital octave below | Sound On Sound, Pentatonix; Wikipedia, Collegiate a cappella | svs voices, `push_ms` 0, reverb and `delay` sends exist; **no de-esser**; a sub octave under a vocal bass needs a `sine` layer (`notes: "lowest"`); **no vocal percussion** (kit drums are not a mouth) |
| 7 | **Immersive mixes** of holiday albums (Atmos credit on the 2025 album) | Wikipedia | stereo only (not needed for Spectre's releases) |
| 8 | **Quieter than the year's pop**: the holiday canon averages -12.9 LUFS and LRA 7.0 LU against -8.3 and 5.5 for 2025 releases | iZotope 2025 | the master does this (`--lufs`) |

#### Engine gaps for the strands (in order of what a listener would hear)
1. **Brass** (strands C, F, current item 1): no brass instrument at all; the brass quartet, trombone choir and big-band brass of a retro arrangement cannot be played (already "missing" in "Engine mapping").
2. **Handbell model** (A, E): `bell` with `ratio` 3 is an FM approximation; real handbells ring LV, are damped, martellato'd and shaken; English handbells tune the twelfth (3 × f0) ([Wikipedia, Handbell](https://en.wikipedia.org/wiki/Handbell); Rossing et al., above). A modal handbell measured like `glockenspiel` (engine/chamber.py) would close it.
3. **Pipe organ** (B): `organ` is additive drawbars (Hammond-like), no chiff, mixtures or reeds.
4. **An SATB svs choir** (A, B, D): `hanami-male` exists for tenor and bass but has not been tried as a choir, and no voice reaches a vocal bass's E2-G2 (`hanami-male` B2-E4).
5. **De-esser** (D, and every worded choir): already flagged in "Mixing the voice".
6. **Vocal percussion** (D): missing.
7. **Harp** (C, current item 1): missing.
8. **A mono master** (C, mid-century): the master has `mono_below` only; a mono mix is possible by panning every track centre.

#### How the strands were measured
`tools/refcurve.py catalogue --release <mbid> ...` per strand, under `flock /tmp/spectre-musicbrainz.lock`; a per-album script read the same AcousticBrainz records for ReplayGain, `dynamic_complexity` and the Bark bands (the scripts are not kept; the curve files of the two proposed targets are in the orchestrator's proposal folder). Album lists, by MusicBrainz release: C mid-century: e42549b1, 6f212aa7, fa259608, c700bf20, 964df524, 8ca8d11f, e82b88d8, eba3511a, 5ef1b185, 084d8c1e, 8e7df632; C crooner: 7bf4f9a8, 4711abca, 2910ed7b, 26ee61fd, 1ce6af91, be161b56, 1aebbbf0; C retro: 16fec7a7, a8e3dc79; B UK: 690d994c, 089a1b66, 7431d24f, 601c195e, 8f43912e, 0e532324, c0b3980c, eee830ad, 79086ce7, e0ab6509, 519ef1f3, dd9e24f1, ed65197e; B US: 5f65ba72, 076af14a, 3cde4bc4, 9339f4a7, 2804712e, 27dbdb87, 9d152d00, 05c6a6ba, 836c22c6, 618ee7fb; D: d4a03a1d, f89ac131, 15c12c37, ff026852, 3ee3fad8, 36463ba3, 38900b22, 873bf1ce; F: 4a6f5861, 6f9aa4ae, 5c95c951, 23efafc8, 53351655, 31ffc42a, 38eab328, 4f07c878; E: release 5fa7db65 and the MusicBrainz artists Raleigh Ringers and Sonos Handbell Ensemble (100 recordings each) (first 8 characters of each MBID; the full lists are in the proposal for data/catalogue_references.json).

#### What could not be sourced or measured
- **Strand A (street carolers)** has no measured recording: its master settings are hand-tuned [H].
- **Handbells**: the only handbell data are 18 mostly secular tracks without a lossless file (-28.7 LUFS is likely the quiet CD releases of a church ensemble, but unverified): no target. Searched again on 2026-12-01 for Christmas records (seven handbell ensembles, three title searches): none has AcousticBrainz data.
- **True peak, LRA, PLR and width per strand**: AcousticBrainz has none; dynamic complexity is a loose proxy (r 0.44 with LRA on Spectre's masters). The definitive numbers need 20-30 reference files per strand measured with `refcurve.py measure`.
- **2022-2026**: no catalogue data; current practice is from sources only.
- **The mid-century set** is thin (20 tracks, mostly Mitch Miller and Conniff reissues; fit residual up to 6.8 dB); the crooner set measures reissues.
- **Key lifts in a cappella carols**: no count found.
- **Choir-versus-accompaniment level** (already noted in "Mixing the voice"): still unsourced.

### Mixing and recording practice
- **A choir is recorded as a group, at a distance:** a stereo pair (ORTF, or spaced cardioids about half the choir's width apart), one to two metres in front of the front row and a metre or more above it; the distance sets the balance of direct and reverberant sound; a spot mic for piano or organ, not too prominent; outriggers for a large choir; or close and "too dry", with reverb added in the mix ([Sound On Sound, Q&A](https://www.soundonsound.com/sound-advice/q-how-do-you-record-choir)). A live choral recording got convolution reverb on its close mics "to impose the acoustics of a real concert hall" and about 6 dB of compression on the vocal subgroup's peaks ([Sound On Sound, live choral](https://www.soundonsound.com/techniques/recording-live-choral-performance)).
- **Outdoors in winter the room is the street:** fresh snow is a strong absorber (a 4-inch layer has an NRC of 0.89, like acoustic panels); compacted snow and ice reflect far more ([Acentech](https://www.acentech.com/resources/the-quiet-snow/)). A carol at the door is dry and close, with short early reflections off the house fronts and no long tail; a church or hall carol (King's College) has a long reverb. Choose one space per moment and let a change of space mean something (the door opening, coming inside).
- **Tonal shape of holiday records:** sparkly top ends on modern productions, roll-off below about 80 Hz on Mariah Carey's single, mono mixes on the early-1960s classics ([iZotope 2025](https://www.izotope.com/community/blog/holiday-songs-lufs-2025)).

### Layering and EQ carving (researched 2026-11-25)
The cross-genre method is in the v1 production guide. Labels: **[M]** measured, **[S]** a named source, **[P]** carried over from a professional trance producer's EQ map (2026) where it applies, **[H]** hand-tuned.

**A choir is already a stack.** Several voices on each part are the unison layers; the parts are the registers; bells and organ are the doublings above and below. The mixing sources for acoustic ensembles are plain that this blend must not be carved apart: slot-by-slot EQ "breaks up the natural blend of sections", EQ should be "gentle and broad", and mud is usually balance or voicing (Thinkspace) [S]. A choir is recorded as one group at a distance and compressed, if at all, as a group ("Mixing and recording practice" above) [S].

**Layer roles:**
| Part | Layers and their jobs | Label |
|---|---|---|
| **The tune (sopranos)** | 2-4 voices in unison, slightly apart in time and pitch (the group), one of them nearer; at the last verse a descant above | [S] this brief; "Mixing the voice" |
| **Inner parts (alto; tenor on an instrument)** | fill the 250 Hz-1 kHz body under the tune; kept softer than the tune | [S] this brief |
| **Bass** | organ pedal (the "only real bass"), or cello | [S] this brief |
| **Bells** | double the tune at the octave or ring the harmony: fundamental plus a strong third harmonic; they are the "air" and the transient of the choir | [S] Rossing et al., this brief |
| **Brass, organ manuals, strings** | sustain the harmony in the middle; one of them at a time is enough | [H] |

**EQ map** (starting ranges; gentle, broad moves of 1-3 dB):
| Instrument | High-pass | Cut / control | Emphasise | Source |
|---|---|---|---|---|
| Choir, upper voices (svs voices: follow "Mixing the voice") | 100-250 Hz by voice | 200-400 Hz on the group if the organ is under it; nasal 500 Hz-1.2 kHz; 5-8 kHz harshness and sibilance | 2-5 kHz for words; air from 10 kHz for the *group* only (a shelf that suits five voices is hiss on one: the v1 lessons log, 012) | iZotope EQ cheat sheet (vocals); [P]; [M] this repo |
| Handbells, glockenspiel | 300-500 Hz [H] | harsh partials at 3-5 kHz | the fundamental and third harmonic; 8-12 kHz shimmer | [P] air layer; Rossing |
| Brass (chorale) | 150 Hz | 500-800 Hz boxiness; 1-5 kHz harshness | 5 kHz up only if it must speak | iZotope (brass) |
| Organ manuals | 100-150 Hz [H] | 200-500 Hz under the choir | reeds at 1-3 kHz to fill a presence gap (the v1 lessons log, 012: [docs/steps/SOURCES.md](../../steps/SOURCES.md) S3) | [P] pads; [M] this repo |
| Organ pedal, cello bass | 30-40 Hz | 200-400 Hz | 60-200 Hz body | iZotope (piano low end, strings) |
| Piano | 60 Hz | 200-500 Hz mud | 60-200 Hz body; 2-5 kHz only if masked | iZotope |
| Sleigh bells | 1-2 kHz [H] | 5-8 kHz | 8-12 kHz, quiet | [P] hats |
| Reverb return (the church or the street) | 200-500 Hz | 300-600 Hz | low-pass at 6-12 kHz | [P]; Houghton, Sound On Sound 2022 |

**Glue** [S]: one space for everything (a street's short reflections or a church's long tail, chosen per moment: this brief); the vocal group compressed together, about 6 dB on peaks in the Sound On Sound live recording; nothing on single voices that the others don't get.

**Where Spectre stands** [M] (session 012's project): eleven `singer` tracks as the choir, three organ tracks (door, manuals, pedal), strings as cello, piano, three bell tracks: the richest stack of any Spectre track, built from voices. Its known weak point is the low end against the borrowed curve (next section), not layering. No stem analysis was run on 012 for this brief.

**How to build it in Spectre** (engine since 2026-11-25; docs/MANUAL.md "Production"). Set `"genre": "caroling"`: light presets (-1.5 dB cuts, no boosts).
- *A section as a stack*: one choir part as several `singer` layers on the same notes, each its own voice, `seed` and a few ms apart: `{"layers": [{"name": "a", "inst": {"type": "singer", "voice": "hanami", "seed": 1, "svs_vibrato": 0.4}, "role": "choir"}, {"name": "b", "inst": {"type": "singer", "voice": "hanami-soft", "seed": 2, "svs_vibrato": 0.4}, "role": "choir", "offset_ms": 14, "pan": -0.4, "gain_db": -2}, {"name": "c", "inst": {"type": "singer", "voice": "leona-soft", "seed": 3, "svs_vibrato": 0.4}, "role": "choir", "offset_ms": -9, "pan": 0.4, "gain_db": -3}], "fx": [{"type": "comp", "threshold_db": -24, "ratio": 2}]}` (each layer sings its own take: render time grows with the layers).
- *Bells over the choir*: a `bell` (`"clean": true`) or `glockenspiel` layer an octave up on the tune's stack, `vel` 0.5-0.7: the choir's transient and air.
- *Spaces*: one church `hall` return (`mix.returns`, `predelay_ms` 20-30, `hpf` 250, `lpf` 7000); organ pedal and cello on a `low` bus.

### The verified melodies: sources and checks

The tunes, phrase tables and the public-domain list are in melody.md. How they were verified:

**Sources and checks (CAROL).**
- *Carols Old and Carols New* (C. L. Hutchins, Boston: Parish Choir, 1916), carol 607, p. 491, B-flat, 6/8, SATB, stanzas 1-4 ([archive.org scan, leaf 523](https://archive.org/details/carolsoldcarolsn00hutc/page/n523)): read bar by bar for pitches, rhythm, ties and the stanza 1 underlay.
- hymnary.org, tune CAROL: incipit **5 3 2 2 1 6 5 6 5 5 6 7 1 1 2**, one hymnal (LDS 1985) **5 3 7 2 1** ([hymnary.org](https://hymnary.org/tune/carol_willis)).
- Mutopia Project, "Carol (hymntune)", typeset from cyberhymnal.org, public domain ([carol.mid / carol.ly](https://www.mutopiaproject.org/ftp/WillisRS/carol/), MD5 of carol.mid a779e06106657fbec961e67f475b4534, kept outside the repo in ~/.cache/spectre/refs/carols/).
- **The one disagreement:** the second note of line 1 ("up-") is C5 in Hutchins and in hymnary's standard incipit, A4 in Mutopia (and the LDS hymnal). Lines 3 and 7 have A4 in every source. The block keeps **C5** (two sources against one).
- `examples/caroling/check/check_midi.py`: the block against Mutopia's soprano: 65/66 notes at the same pitch and onset, the miss being that note; Mutopia's slurs on one pitch (re-struck in its MIDI) are tied in the scores and merged.
- `examples/caroling/check/check_render.py`: the engine's piano render pitch-tracked (pYIN): **66/66** notes at the written pitch.

**Sources and checks (THE FIRST NOWELL).**
- *Christmas Carols New and Old*, first series (H. R. Bramley and J. Stainer, London: Novello, about 1871), no. VI, pp. 12-13, D major, 3/4 ([archive.org](https://archive.org/details/christmascarolsn00staiiala)): read bar by bar, all 24 bars and the stanza 1 underlay.
- Hutchins 1916, carol 266, E-flat major ([archive.org, leaf 262](https://archive.org/details/carolsoldcarolsn00hutc/page/n262)): the verse agrees with Stainer bar for bar (transposed); the chorus differs in two bars: bar 17 (E-flat half note and two eighths, not the verse's dotted rhythm) and bar 20 (a dotted half instead of a half slurred to a quarter). The block follows Stainer and Mutopia (two against one).
- Mutopia Project, "The First Noel (hymntune)", public domain ([first_noel.mid / .ly](https://www.mutopiaproject.org/ftp/Traditional/first_noel/), MD5 of first_noel.mid bfded4cef3167f399a4fbcec8725536e, outside the repo): **73/73** notes at the same pitch and onset as the block (`check_midi.py`).
- Engine render pitch-tracked: **73/73** (`check_render.py`).

**The public-domain list with its references:**

| carol | words | melody | status |
|---|---|---|---|
| **It Came Upon the Midnight Clear** | Edmund H. Sears, 1849 (Massachusetts) | CAROL, Richard Storrs Willis, 1850 (*Church Chorals and Choir Studies*) | **verified below**; American text and tune ([hymnary.org](https://hymnary.org/tune/carol_willis)) |
| **The First Nowell** | traditional (Gilbert 1823; Sandys 1833) | traditional (Sandys 1833) | **verified below** ([Gresham](https://www.gresham.ac.uk/node/13042); [Wikipedia list](https://en.wikipedia.org/wiki/List_of_Christmas_carols)) |
| Silent Night | Joseph Mohr 1818; English John Freeman Young 1859 | Franz Xaver Gruber 1818, published 1833; the sung version differs "slightly (particularly in the final strain)" from Gruber's | candidate; verify which version ([Wikipedia](https://en.wikipedia.org/wiki/Silent_Night); [hymnary.org](https://hymnary.org/tune/stille_nacht_gruber)) |
| Hark! The Herald Angels Sing | Charles Wesley 1739 (altered by Whitefield, Madan) | Felix Mendelssohn (adapted; dates of the adaptation to confirm) | candidate ([list](https://en.wikipedia.org/wiki/List_of_Christmas_carols)) |
| O Come, All Ye Faithful | J. F. Wade c. 1743; English Frederick Oakeley 1841 | ADESTE FIDELES, Wade c. 1743-51 | candidate |
| Joy to the World | Isaac Watts 1719 | ANTIOCH, adapted by Lowell Mason from Handel (19th century; date to confirm) | candidate ([hymnary.org](https://hymnary.org/tune/antioch_handel)) |
| O Little Town of Bethlehem | Phillips Brooks 1867-68 | ST. LOUIS, Lewis H. Redner 1868 (published by 1894) | candidate; American ([hymnary.org](https://hymnary.org/tune/st_louis_redner)) |
| We Three Kings | John Henry Hopkins (published 1863) | Hopkins | candidate; American |
| Jingle Bells | James Lord Pierpont, "The One Horse Open Sleigh", Boston 1857 | Pierpont 1857; the familiar chorus is a later variant (recorded by 1898, still before 1929) | candidate; secular ([Wikipedia](https://en.wikipedia.org/wiki/Jingle_Bells)) |
| God Rest Ye Merry, Gentlemen | traditional (Sandys 1833; Rimbault 1847) | traditional (minor) | candidate; Hutchins 1916 prints it twice (carols 509, 722) |
| Good King Wenceslas | J. M. Neale 1853 | TEMPUS ADEST FLORIDUM (Piae Cantiones 1582) | candidate; Mutopia has Hutchins's 1916 setting |
| Here We Come A-wassailing | traditional (Yorkshire), Bramley & Stainer 1871 | traditional | candidate; the door-to-door song ("we are not daily beggars that beg from door to door, but we are neighbours' children whom you have seen before"); Hutchins carol 670 |
| Deck the Halls | English words Thomas Oliphant 1862 | Welsh "Nos Galan" (traditional; date to confirm) | candidate |
| What Child Is This? | William Chatterton Dix 1865 | "Greensleeves" (16th century) | candidate |
| Angels We Have Heard on High | French 1842; English James Chadwick 1862 | "Les Anges dans nos campagnes" (1842 publication) | candidate; **not** Edward Shippen Barnes's later arrangement ([Wikipedia](https://en.wikipedia.org/wiki/Angels_We_Have_Heard_on_High)) |
| Go Tell It on the Mountain | African American spiritual, published 1901-1909 (Work; Fenner 1909) | spiritual | candidate ([Wikipedia](https://en.wikipedia.org/wiki/Go_Tell_It_on_the_Mountain_(song))) |
| Up on the Housetop | Benjamin Hanby (1860s; date to confirm) | Hanby | candidate |
| **Not usable as sung** | | | "We Wish You a Merry Christmas": the familiar West Country tune was unknown before Arthur Warrell's 1935 arrangement (Oxford University Press) ([Wikipedia](https://en.wikipedia.org/wiki/We_Wish_You_a_Merry_Christmas)); "Carol of the Bells": Wilhousky's English words (1936) are copyrighted, Leontovych's melody (before 1916, published in Ukraine) is older ([Wikipedia](https://en.wikipedia.org/wiki/Carol_of_the_Bells)); everything from the 1930s on (Rudolph, White Christmas, Winter Wonderland, Let It Snow, The Little Drummer Boy, ...) |

## Sources

The step configs and reviewer docs cite sources by evidence label and id (for example `[V S3]`); this table resolves the ids for this genre. Labels as in docs/steps/README.md.

Where a row below names one of the retired shared v1 docs, its content now lives here: "the v1 lessons" (log, sessions, remix pass) in [docs/steps/SOURCES.md](../../steps/SOURCES.md) S3 ("Lessons across genres", "v1 session lessons") and S4 ("Remix pass"); "the v1 production" guide or notes in [docs/steps/SOURCES.md](../../steps/SOURCES.md) "Production research" (S9, S10, S17, S22, S23; its section 3 and checklist in [docs/agents/genre-research.md](../../agents/genre-research.md)); "the v1 mastering" guide or notes in [docs/agents/mastering.md](../../agents/mastering.md) (era targets in [docs/agents/genre-research.md](../../agents/genre-research.md)). The full v1 texts are in git history.

| Id | Label | What it stands for (as cited in the step configs) |
|---|---|---|
| S1 | R | the v1 strands-and-masters notes "The dimensions" / the v1 strands-and-masters notes, Configuration, "The shared core" / "two or three minutes" / the v1 strands-and-masters notes, Configuration / Mutopia tempo marks and catalogue estimates / the v1 strands-and-masters notes "Current practice (2023-2026)" / the v1 strands-and-masters notes, Configuration, Tempo / the v1 strands-and-masters notes, Configuration, Keys / the v1 strands-and-masters notes, room row / the v1 strands-and-masters notes "The mastering decision" / the v1 strands-and-masters notes "Era assessment" / the v1 strands-and-masters notes "Era assessment", adopted 2026-11-25 / the v1 strands-and-masters notes, strand E / "mono below 120 Hz (an organ pedal, a tuba or bass only)" / the v1 strands-and-masters notes, Configuration and "The shared core" / "no sub: nothing below about 40 Hz in any strand" / the v1 strands-and-masters notes, Timeline / the v1 strands-and-masters notes, strand B / the v1 strands-and-masters notes "The shared core", "no sub" / the v1 strands-and-masters notes, strand E techniques (LV, martellato, shake, thumb damp, mallets) / the v1 strands-and-masters notes "The shared core" |
| S2 | R | the v1 tradition notes / the v1 tradition notes "Nearest wrong feelings" / the v1 tradition notes "The carolers' choir" / the v1 tradition notes "Harmony" / the v1 tradition notes "Harmony, rhythm, form" / "no syncopation" / the v1 tradition notes "Also" / Rossing et al / "the tune on top" / the v1 tradition notes, "sleigh bells ... used sparingly", "greeting-card kitsch: sleigh bells on every beat" / the v1 tradition notes "Handbells" |
| S3 | R | genres.json `caroling.master_by_strand` |
| S4 | R | the v1 carol notes / the v1 carol notes "The grid" / the v1 carol notes, the rule above the table / "later arrangements, harmonizations and translations are not [public domain] (write your own harmony)" / the v1 carol notes, the two forms / "Only the two carols under 'Verified melodies' may be quoted as they stand" / the v1 carol notes, the forms of CAROL and THE FIRST NOWELL / the v1 carol notes "The one disagreement" / the v1 carol notes, the note strings |
| S5 | B | owner decisions 2026-11-30 and 2026-12-01 (V2 2.2, section 9) |
| S6 | R | the v1 mixing notes / "choose one space per moment and let a change of space mean something" / the v1 mixing notes "Layer roles" / the v1 mixing notes "A choir is already a stack" / the v1 mixing notes "Layer roles", read for instruments / "lower voices go under the tune, not over it" |
| S7 | R | the v1 lessons log, 012 / the v1 lessons log 021 ("A solo on a song stays on the song"); both in [docs/steps/SOURCES.md](../../steps/SOURCES.md) S3 |
| S8 | R | genres.json |
| S9 | R | the v1 strands-and-masters notes / the v1 strands-and-masters notes, Configuration, "Meter and feel" |
| S10 | R | producer-workflow.md 7, point 9 [R, inference there] / producer-workflow.md 7 ("plainer first verses") |
| S11 | R | the v1 engine-mapping notes, "street and room": partial |
| S12 | V | organistsonline.org "Arranging": "the inter-verse interlude is taken from the second phrase of the melody" / organistsonline.org / organistsonline.org "Arranging" |
| S13 | R | Configuration, "Rate of change" / Configuration, Dynamics / "a quiet verse, a full last verse" / Configuration, Form / "two to four verses" / "verses vary by texture" / Configuration / no dense limiting" . 012 measured LRA 5.2, PLR 12.9, dynamic complexity 2.9: "mastered like a pop carol" |
| S14 | V | Wikipedia "Last verse harmonisation" / Wikipedia "Last verse harmonisation", search summary / Wikipedia "Last verse harmonisation" (unison at several octaves) |
| S15 | R | "Each strand's elements" |
| S16 | R | "something changes every verse" |
| S17 | R | docs/steps/form.md |
| S18 | R | carol books |
| S19 | B | "a held, often slowed final cadence" |
| S20 | R | "Current practice" item 5 / "the descant and the last-verse lift stay the carol's climax device" |
| S21 | R | the former the background in the README "What the research says", removed 2026-12-01, in git history / Fischinger, Frieler & Louhivuori 2015 |
| S22 | R | "The shared core", meter row / "The shared core" |
| S23 | V | Oxford, "Harmonising a chorale melody in four voice parts" / Oxford, step three / Oxford, step one / Oxford / Oxford, step two / Oxford, "passing notes" / Oxford: "each voice part works as a line by itself" |
| S24 | V | R: the v1 strands-and-masters notes, strand B, "descant and reharmonised last verse" |
| S25 | R | "mostly one chord per beat" |
| S26 | R | [workflow.md](workflow.md) / [workflow.md](workflow.md), priority order |
| S27 | R | V2 2.1 ("Harmony: caroling") |
| S28 | B | Aldwell & Schachter, *Harmony and Voice Leading* / Aldwell & Schachter |
| S29 | B | the Oxford guide prints the four ranges as notation, not read as numbers here |
| S30 | V | Huron 2001, via docs/steps/parts.md / Huron 2001 / Huron 2001 via docs/steps/parts.md |
| S31 | V | Wikipedia |
| S32 | R | the v1 tradition notes |
| S33 | R | the v1 carol notes |
| S34 | R | "Instrumental carol records" |
| S35 | R | "accept a top-end note" |
| S36 | R | "Low end, width and top, by strand" / "Low end, width and top", Playback |
| S37 | R | the v1 mastering guide "dynamics" / the v1 mastering guide |
| S38 | R | "Era assessment" / "no low-end boosts at all (clean-up and a ceiling only)" |
| S39 | R | "Mastering by strand", items 1 and 6 / "for a choir carol that is the wrong end" |
| S40 | B | "two masters, not one" |
| S41 | R | "The mastering decision" |
| S42 | R | "Which master each brief uses" |
| S43 | V | iZotope via reference |
| S44 | R | the tables in the v1 carol notes say where each phrase starts and ends, pickup included |
| S45 | R | the v1 strands-and-masters notes Keys |
| S46 | R | Sound On Sound / "no compressor on a carol voice, or 2:1 at most" / Sound On Sound via reference |
| S47 | R | Acentech |
| S48 | R | Fischinger et al. |
| S49 | R | an `ir` return has no filters by default; docs/MANUAL.md "Bank instruments" |
| S50 | R | voice-mode.md / voice-mode.md "Width", carried to instruments: I / voice-mode.md "Mastering" / voice-mode.md "Level" / "no published choir figure" / voice-mode.md "Mastering", "Diagnosis" item 7 / session 012's +11 dB shelves did not help / voice-mode.md "Diagnosis" item 4, the door-bar filter / voice-mode.md, Ternström |
| S51 | R | voice/MIXING.md "No soloist by accident" / voice/MIXING.md section 3 |
| S52 | M | 2026-12-01 / read by the earlier unweighted stem RMS, plus the difference between the two readings measured on the same renders (+1.2 LU, median over the sections of the published session 012 where its tune sounds through, 0.6-3.7) |
| S53 | R | v1's value for the worded line (0-3 LU), kept for the instrument lead |
| S54 | R | EQ map, reverb return |
| S55 | R | "gentle, broad moves of 1-3 dB" |
| S56 | B | "no low-end boosts" |
| S57 | R | Glue / "nothing on single voices that the others don't get" |
| S58 | B | "about 6 dB of compression on the vocal subgroup's peaks" |
| S59 | B | "one space for everything" |
| S60 | R | "one reverb send for all carolers" |
| S61 | B | "do not make up the difference with shelves ... accept a top-end note in the master report" |
| S62 | R | session 012 |
| S63 | V | 4barsrest.com on *New Christmas Praise* (via search) |
| S64 | B | Adler, *The Study of Orchestration* |
| S65 | V | BYU Organ Tutor (via search) / "soloing out" the melody: right hand a reed or solo combination for the soprano, left hand the alto and tenor, pedal balancing . The pedal is "the only real bass" |
| S66 | V | organ training course, "Creative hymn playing" (via search) |
| S67 | R | "Brass ... soft and round in the street, never a fanfare" |
| S68 | B | "no backbeat, no drum kit" |
| S69 | R | docs/v2/instrument-research.md 3, 4 |
| S70 | R | the v1 engine-mapping notes |
| S71 | V | the *New Christmas Praise* layout (via search) |
| S72 | R | the v1 production guide |
| S73 | B | V: organistsonline.org gives altos "G below middle C up to a 9th higher" |
| S74 | R | "a descant on a trumpet or cornet", strand F |
| S75 | R | the former voice/MIXING.md section 3, D'Amario et al. 2019 |
| S76 | V | a drum-corps brass manual (via search) |
| S77 | R | "no backbeat", rubato only |
| S78 | R | "phrases end with breaths" |
| S79 | B | "plain" |
| S80 | R | "breathing together" |
| S81 | B | "inner parts ... kept softer than the tune" |
| S82 | R | "dynamics and texture follow the words" |

### Per step config

**brief.md**: [R] the v1 tradition notes, the v1 strands-and-masters notes, the v1 carol notes; the v1 lessons log (012); docs/V2.md 2.2, 9; engine/genres.json. Strand-to-ensemble mappings marked [I] are this doc's inference.

**form.md**: [R] the v1 tradition notes, the v1 strands-and-masters notes, the v1 mixing notes; the v1 lessons log (012); docs/v2/producer-workflow.md 7. [V] organistsonline.org "Arranging"; Wikipedia "Last verse harmonisation" (search summary).

**harmony.md**: [V] University of Oxford, Faculty of Music, "Harmonising a chorale melody in four voice parts": https://music.web.ox.ac.uk/files/choraleharmonisationinstructions-2pdf ; Wikipedia, "Last verse harmonisation" (search summary). [B] E. Aldwell, C. Schachter, *Harmony and Voice Leading*. [R] the v1 tradition notes, the v1 carol notes, the v1 strands-and-masters notes; docs/steps/parts.md (Huron 2001).

**master.md**: [R] the v1 strands-and-masters notes (all sections); the v1 mastering guide "Era targets", "dynamics", "Quiet masters on streaming"; engine/genres.json.

**melody.md**: [R] the v1 carol notes; the v1 tradition notes; the v1 strands-and-masters notes; the v1 lessons log (012, 021).

**mix.md**: [R] the v1 mixing notes; the v1 strands-and-masters notes; the former voice-mode notes and docs/voice/MIXING.md (removed 2026-12-01, in git history).

**palette.md**: [R] the reference files named above; docs/v2/instrument-research.md; the v1 lessons log (012). [V, via search results only, pages not opened] 4barsrest.com (New Christmas Praise layout); organ.byu.edu Organ Tutor "To inspire more singing"; sites.google.com/view/organtrainingcourse lesson 10. [B] S. Adler, *The Study of Orchestration*.

**parts.md**: [R] the reference files; the former docs/voice/MIXING.md section 3 (in git history); docs/steps/parts.md. [V] organistsonline.org "Arranging"; University of Oxford chorale guide; search-result text for *New Christmas Praise* (4barsrest.com) and the BYU Organ Tutor. [B] E. Aldwell, C. Schachter, *Harmony and Voice Leading*.

**performance.md**: [R] the reference files; the former docs/voice/MIXING.md section 3 (in git history); the v1 lessons log (012, 021). [V, via search result text only] a brass manual on stagger breathing (scribd.com, "Mandarins Brass Manual"). Statements about how brass, strings and organ phrase a chorale are [I] where no source is named.

### Provenance

Converted on 2026-11-30 from the v1 caroling brief (researched 2026-11-24 to 2026-12-01). The brief was first copied verbatim into five reference files; on 2026-12-01 their knowledge was folded into the step configs and the background above, and the v1 brief and the reference files were deleted (in git history). Dropped in that fold: the voice mode and the sung-word research (voice work was removed on 2026-12-01) and the v1 engine-mapping table (superseded by the pool and the librarian's candidates above).
