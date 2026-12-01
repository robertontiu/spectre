# Jazz for Spectre: a working brief

> **Voice work was dropped on 2026-12-01** (owner: "drop voice and voice support entirely, it is not good enough; we focus purely on instrumentals"). Spectre makes instrumentals only: the `singer` instrument, the DiffSinger voicebanks, the Whisper word checks and docs/voice/ no longer exist. Where this document describes singing, a sung lead or mixing a voice, it is kept as research history: the lead is an instrument, and a part the records sing is played by an instrument or, wordless, by `vox2`, `vox2choir` or `choir`.

For sessions that make swing jazz: a combo, a voice that sings the song, and a recording that sounds like a modern jazz record. It is a vocabulary, not a rulebook. Everything Spectre has made so far sits on a grid: hip hop's swung 16ths, techno's straight kick, the carols' even chorale. Jazz is the first genre where **the time itself is the instrument**. The swing ratio changes with the tempo. Each player sits at a different place around the beat. The soloist's downbeats land a few tens of milliseconds late while the offbeats stay locked to the ride cymbal. The harmony is re-voiced every chorus without changing what the song is. Get the time wrong and nothing else will save it. Get it right and three instruments and a voice are a whole record.

Labels as in docs/PRODUCTION.md:
- **[M]** measured: a published measurement, or one made here from open data, with the method stated.
- **[S]** a named source.
- **[H]** hand-tuned, or a judgement of this brief.

**Standing-rule conflict (flagged for the orchestrator and the owner).** The brief for the first jazz session is a cover of a carol, sung in Romanian by `hanami-ro` through the whole song. Two standing rules forbid that as written:
- ORCHESTRATION.md standing rule 13: "never a cover or a re-arrangement of the quoted piece".
- Rule 15: voices are instruments, "never a full sung song with verses carried by a lead vocal".

A vocal-jazz cover is exactly a re-arrangement carried by a lead vocal; it is what the genre is (strand A below). This document describes the genre as it is practised and leaves the decision to the orchestrator and the owner. If the rules stand, the same document serves an instrumental cover where the guitar or piano carries the melody, with the voice as a wordless instrument (`vox2`, or Hanami on "oo").

## Configuration (researched 2026-11-28; engine: `--genre jazz` in engine/genres.json since 2026-11-28, strands in its `master_by_strand`)
| Setting | Value | Source |
|---|---|---|
| Length and cut | **3:15-4:30, aim about 3:30-4:15** for a vocal combo record. A big-band or crooner record runs 3:00-3:45. A Christmas jazz record runs 3:15-4:40. The classic 1960s Christmas records run 2:25-3:15. | [M] catalogue ("Catalogue measurements"): 14 vocal-combo albums of 2013-2021, 181 tracks, median **4:03** (middle half 3:20-5:15; Samara Joy 3:47, Cyrille Aimée 3:16-3:18, Veronica Swift 3:46); big band / crooner median 3:31 (2:59-4:05); jazz Christmas median 3:48 (3:15-4:40) |
| Form | **head arrangement:** intro (4-8 bars, or a rubato verse) / the head (the whole song, sung) / solos (1-2 choruses of guitar or piano; optionally trading fours with the drums) / the last head (sung, with ensemble kicks; optionally a shout chorus) / a tag ending (the last 2-4 bars three times, or a turnaround vamp, then a held chord). Changes happen by chorus: the texture, the drummer's tools (brushes to sticks), the bass (two-feel to walking) | [S] Berliner 1994; Wikipedia "Head arrangement", "Trading (jazz)"; [H] the bar counts |
| Tempo | **medium swing, quarter = 120-160** for a vocal combo. Ballads run 60-90; up-tempo runs 200 and over. Keep the song's own tempo when it falls inside 110-170; outside it, see "Tempo and the song" | [M] catalogue: AcousticBrainz tempo of the combo tracks median **123** (middle half 106-143); the estimates can halve or double on swing, so they are folded to 80-240. [S] the swing studies below |
| Meter and feel | 4/4; **swung eighths**; quarters walked by the bass and played on the ride; hi-hat (foot) on 2 and 4; a "two-feel" (bass on 1 and 3) for the first head, walking from the bridge or the second chorus | [S] Riley 1994; Wikipedia "Walking bass", "Swing (jazz performance style)" |
| Swing ratio (long : short eighth) | **depends on the tempo and the player**. Ride cymbal at 120-160: about **2.2:1** (engine `swing8` 0.69). The voice and the soloist about **1.3-1.6:1** (0.57-0.62), with downbeats about **25-30 ms late** and offbeats on the ride's. At 200 and over: the ride about 1.3-1.5:1 (0.57-0.60), the voice nearly straight. In ballads the ride is 3:1 and over, and the voice floats in rubato | [M] Friberg & Sundström 2002; Honing & de Haas 2008; Nelias et al. 2022; Corcoran & Frieler 2021 ("The swing feel in numbers") |
| Placement around the beat | hi-hat a little early (2-26 ms), the ride on or slightly late, the bass within about 2 ms of the ride; listeners reject bass-drum discrepancies over about 20-30 ms | [M] Hofmann, Wesolowski & Goebl 2017; Butterfield 2010; Kilchenmann & Senn 2015 |
| Harmony | **the song's chords, on the song's bars, re-voiced**: sixths, sevenths and ninths added; a ii-V approach in the last beats before a target chord; a tritone substitute on a dominant; a turnaround (I-vi-ii-V) in held bars and at the tag. The roots and functions of the original stay on their bars | [S] Levine 1995; [H] where the line between "keeping" and "changing" is drawn |
| Role of the instrumental | **the voice carries the song**; the guitar (or piano) comps behind it and answers between phrases (fills), then takes the solo chorus; bass and drums are the time | [S] Berliner 1994; Wikipedia "Comping (jazz)" |
| Loudness of releases | vocal combo whole tracks est. **-13.8 LUFS** median (middle half -17.2 to -11.4; album medians from -18.0 to -9.7); big band / crooner -11.8; jazz Christmas -12.2; dynamics see "Catalogue measurements" | [M] AcousticBrainz ReplayGain (LUFS ≈ -23.7 - RG, ±1-2 dB) |
| How loudness is reached | **barely**: light bus compression (about 1.1-2:1, 2-4 dB on peaks), a limiter that only catches peaks; dynamics are kept | [S] Senior, SOS Mix Rescue jazz trio 2008 (mix bus 1.1:1 plus a slow limiter); White, SOS Mix Rescue 2019 (bus 2:1, "only to catch occasional peaks", about -13 LUFS); iZotope "9 tips for mixing jazz" |
| Master | `studio.py master vNNN --genre jazz` (target **`jazz_combo`**, `--lufs -14`, `--tp -1`, `dynamics keep`, `eq 0.4`, `translate 0.2`, mono below 80 Hz) | target measured here [M]; the level and settings are choices inside the measured range [H] ("Mastering per strand") |

**Unsourced or hand-tuned in this table:** the exact bar counts of intro, solos and tag; the tempo default inside the measured range; the -14 LUFS level (inside the measured middle half, and at the streaming normalisation level); `eq`, `translate` and the mono point, taken from the other acoustic genres (chamberscore, caroling).

## The tradition and the timeline
Jazz grew from New Orleans brass bands, ragtime and blues in the 1910s, and swing became its dance music in the 1930s: Basie, Ellington and Goodman big bands; Ella Fitzgerald, Billie Holiday and Frank Sinatra singing in front of them. The rhythm section's "four" (Freddie Green's quarter-note guitar, Walter Page's walking bass, Jo Jones moving the time from the snare to the hi-hat) is still the grammar of swing. Bebop (1940s) moved the time to the ride cymbal, the comping to the piano's left hand and the snare, and the bass drum to accents ("dropping bombs", Kenny Clarke). The small combo became the norm. Vocal jazz kept the standards (the Great American Songbook) as its repertoire. Re-arranging a known song is jazz's normal mode: a "standard" is a song every player re-harmonises and re-times.

| Period | Why the boundary is here | What defines it | Label |
|---|---|---|---|
| **1930-1945, the swing era** | big bands are dance music; the recording is one or two microphones | section riffs, shout choruses, a rhythm section in four; singers in front of the band | [S] Wikipedia "Swing music" |
| **1945-1965, bebop to hard bop; the classic vocal records** | the small combo, the LP, magnetic tape; Ella, Sarah Vaughan, Sinatra with Nelson Riddle | the ride-cymbal time, comping, solos over the changes; studio jazz of Rudy Van Gelder and Capitol; *Ella Wishes You a Swinging Christmas* (1960), *A Charlie Brown Christmas* (1965) | [S] Wikipedia "Bebop", "Hard bop" |
| **1965-2000, fusion, the "neo-classical" return, the CD** | electric jazz and its reaction (Wynton Marsalis, the Lincoln Center repertory); vocal jazz becomes a niche with a few stars (Diana Krall, Harry Connick Jr., Cassandra Wilson) | acoustic swing as a heritage idiom; the CD-era sound: close, clean, wide | [S] Wikipedia "Neotraditionalist jazz" |
| **2000-2012, the crooner revival** | Michael Bublé (2003-), Jamie Cullum, Norah Jones: jazz singing sold as pop | big-band or combo arrangements mastered near pop levels (-9 to -10 LUFS on *Christmas* 2011) | [M] catalogue; CAROLING.md |
| **2013-2026, the young vocal-jazz generation** | Cécile McLorin Salvant (*WomanChild* 2013), Gregory Porter, Jazzmeia Horn, Veronica Swift, Samara Joy (2021, Grammy Best New Artist 2023), Cyrille Aimée | the classic idioms played straight, recorded live in one room with little editing, mastered for dynamics (est. -14 LUFS median); small groups: piano trio or guitar trio | [M] catalogue; [S] the records' credits |

Jazz has always re-arranged folk and sacred songs. Jan Johansson's *Jazz på svenska* (1964) set Swedish folk tunes for piano and bass. Guaraldi set "O Tannenbaum" for piano trio. In Romania, Johnny Răducanu led jazz trios for decades, and a jazz-carol tradition exists (Maria Răducanu's *Colinde*, 2002; Elena Mîndru's carol album with a jazz trio, 2022). These are named from secondary sources and were not measured here.

## Strands
| Strand | What it is | Instruments | Measured | Fits this brief? |
|---|---|---|---|---|
| **A. Vocal swing small combo (2013-2026): the default** | a singer with a guitar trio (Samara Joy with the Pasquale Grasso trio, 2021) or a piano trio (Salvant with Aaron Diehl; Krall; Aimée with guitar); standards and re-arranged songs; recorded together in one room | voice, archtop guitar or piano, upright bass, drums (brushes and ride); sometimes one horn | 14 albums, 181 tracks: median 4:03, est. -13.8 LUFS | **yes**: the modern era (standing rule 20), a sung song, the instruments being built |
| B. Big band and crooner orchestra (2011-2017) | a singer in front of a big band or a studio orchestra (Bublé, Bennett & Gaga, MacFarlane, Porter's *Nat King Cole & Me*) | voice, 4-5 saxes, 4 trumpets, 4 trombones, rhythm section, sometimes strings | 5 albums, 67 tracks: 3:31, -11.8 | no: the engine has only section brass, no sax section and no shout-chorus writing |
| C. Jazz Christmas records (2003-2020) | strands A and B applied to Christmas songs (Krall 2005, Connick 2003, Bublé 2011, the Jazz at Lincoln Center Orchestra 2015, Elling 2016, Cullum 2020) | as A or B | 6 albums, 83 tracks: 3:48, -12.2 | the repertoire matches (a carol), the sound is A or B |
| D. Classic jazz Christmas (1960-1965) | Ella with Frank De Vol's orchestra, the Guaraldi trio | piano trio, or a big band | 2 albums (only Guaraldi has data): 2:58, -15.2 | only on request ("sound like 1965") |
| E. Contemporary vocal jazz beyond swing | neo-soul and R&B-coloured (Porter, José James), straight-eighth and Brazilian feels, chamber jazz | as A, plus Rhodes, electric bass | in A (Porter) | no: the brief says swing |

**Why A, and which A.** No era is named, so the brief takes the modern era (standing rule 20): a modern recording of swing, which is strand A. Its guitar-trio form is the closest match to the instruments being built (upright bass, jazz kit with brushes and ride, archtop comping guitar). It also leaves the most room for one voice: a guitar trio has no left-hand piano under the voice's register. Samara Joy's debut is the reference for the sound: voice, guitar, bass and drums, in one room. Add a piano (the engine's `piano`) only if the guitar's comping is too thin, and then let one of them lay out in each chorus. Two compers at once clash (Levine; a common rule of combo practice).

## The swing feel in numbers
**The swing ratio** (Benadon 2006's beat-upbeat ratio, BUR) is the long eighth over the short one. In engine terms the off-beat eighth falls at `swing8` = r/(1+r) of the beat:

| r | 1.0 | 1.3 | 1.5 | 1.6 | 2.0 (triplet) | 2.2 | 2.5 | 3.0 | 3.5 |
|---|---|---|---|---|---|---|---|---|---|
| `swing8` | 0.50 | 0.565 | 0.60 | 0.615 | 0.667 | 0.69 | 0.714 | 0.75 | 0.78 |

What the studies measured:
- **The ride cymbal's ratio falls as the tempo rises.** Friberg & Sundström (2002) measured drummers on records at about 110-330 bpm. Their ratios run from about 3.5:1 at slow tempi to about 1:1 at the fastest. The short note stays near **100 ms** at medium and fast tempi. The "triplet" 2:1 is crossed at only one tempo. [M]
- **It does not keep rising at slow tempi.** Honing & de Haas (2008) measured three drummers at beat durations of 250-580 ms (about 100-240 bpm). The ratio follows the tempo linearly only between 250 and 350 ms beats (170-240 bpm). At slower tempi it levels off at about **2.2:1**. Drummers control it to the millisecond. [M]
- **Soloists swing less than the drums.** Friberg & Sundström found soloists below 2:1 at medium tempi. Nelias et al. (2022) measured 456 solos from the Weimar Jazz Database: soloists' ratios were mostly **under 1.5:1**, rising with tempo up to about 160 bpm and falling above it. [M]
- **The soloist's downbeats are late; the offbeats are on time.** Friberg & Sundström found this first. Nelias et al. measured the downbeat delay at about **30 ms at 150 bpm** (about 9% of a quarter), shrinking at faster tempi, in swing, bebop and hard bop alike. The offbeats stayed synchronised with the rhythm section. Expert listeners rated versions with the delay as swinging more (about 7.5 times the odds). They say this is not "laid-back" playing, whose delays are larger and audible as such. Corcoran & Frieler (2021) found the same pattern. [M]
- **Singers too.** Collier & Collier (2002) measured Louis Armstrong's singing close to the beat at about 1.6:1. Ashley (2002) shows ballad singers floating in rubato against a steady section. [M]

**Per player, at a medium swing (quarter = 120-160).** The `swing8` values are from the studies above; the ms values are from Hofmann et al. (2017, 168 and 208 bpm), whose ratios were larger at 168 than at 208. [M]; the rounding is [H].

| Player | Ratio | `swing8` | Placement (`push_ms`) | Pattern |
|---|---|---|---|---|
| ride cymbal | 2.0-2.3:1 (2.2 default) | 0.67-0.70 | 0 to +5 | "ding, ding-a ding, ding-a": quarters with the swung eighth before 2 and 4; the bell for accents |
| hi-hat (foot) | n/a | n/a | **-10** (2-26 ms early) | closed with the foot on **2 and 4** |
| bass drum | n/a | n/a | 0 | **feathered**: all four quarters very soft (felt more than heard; Riley), plus accents ("bombs") that set up ensemble kicks |
| snare | 1.6-2.2:1 | 0.62-0.69 | 0 | comping: sparse swung accents and ghost notes, a rim click on 4 in a ballad or two-feel |
| brushes | as the ride | 0.67-0.70 | 0 | a sweep (a continuous circle, one per beat or per two beats) in one hand, swung taps on 2 and 4 in the other (Thigpen) |
| upright bass | quarters (walking) | n/a | -2 (with the ride) | walking quarters, chord tones on 1 and 3, approach notes on 4; a two-feel (half notes, a skip on the and of 2 or 4) in the first head |
| guitar comping | as the ride | 0.67-0.69 | 0 | Freddie Green: four short chords to the bar, 2 and 4 a little heavier, 3-note shells. Bop comping: the Charleston (1 and the and of 2), anticipations on the and of 4, short stabs |
| voice (and the solo) | **1.3-1.6:1** | swing8 of the ride minus the delay over the beat (below) | **+25 to +30** at 150; +30 to +40 at 120 [H]; +15 to +20 at 200 and over | the melody, phrased late on the downbeats, on time on the offbeats |

**The engine recipe for a late downbeat with an on-time offbeat.** Delay the whole voice by d (`push_ms` = d). The voice's offbeat then lands at (s_v · beat + d). The ride's offbeat lands at (s_d · beat). For the two to meet, set **s_v = s_d - d / beat**. At 140 bpm (beat 429 ms), with s_d 0.69 and d 30 ms: s_v = 0.69 - 0.07 = **0.62**, which is 1.63:1. That matches the measured soloist ratio, so one rule gives both measured facts. At 120 bpm (500 ms): 0.69 - 0.06 = 0.63. At 200 bpm (300 ms), with s_d 0.59 and d 15 ms: 0.54.

**Ballads (quarter 60-90).** The ride plays at 2.5-3:1, or brushes sweep in a slow "two" or a 12/8 feel. The voice floats (Ashley 2002): phrases start and end freely around the beat, and the band holds the time. The engine cannot float a voice yet (a gap); delays of 40-80 ms on chosen phrases are the nearest approximation [H].

**Up-tempo (200 and over).** The ride is nearly even (1.3-1.5:1), the short note about 100 ms (Friberg & Sundström). The voice is close to straight. The bass is a two-feel or walks very evenly.

**Fills, kicks and trading.**
- **Set-ups:** the drummer marks the band's accents ("kicks") with a short fill or a snare and bass-drum hit just before them. This happens at the ends of 4- and 8-bar phrases and before each new chorus (Riley; Rayburn Wright 1982).
- **Ensemble kicks:** the comper and the drums hit the anticipation together (the and of 4 into the next bar), mostly in the last head and the shout.
- **Trading fours:** the soloist and the drums alternate 4-bar phrases over the form, usually for one chorus after the solos (Wikipedia "Trading (jazz)").

**Ghost notes.** The snare keeps a soft swung chatter under the ride, the left-hand "comping" (Riley). In the engine this is velocity 0.15-0.3 (`g` in step strings, vel 0.3) [H]. The bass gets dead notes and rakes on the and of 4 (a muted grace into the next downbeat).

**Tempo and the song.**
- If the song's recording sits at quarter = 110-170, keep that tempo and swing it.
- If it is a fast 2/4 dance at quarter 180-260, the usual jazz move is to keep the melody's speed and count it in 4/4 at the half note (each 2/4 bar becomes half a 4/4 bar; the tempo is unchanged). Alternatively, slow it to a medium swing at 130-160, which changes the song's energy.
- If it is a slow song (under 90), it is a ballad, or the "double-time feel" with the band at twice the speed under the slow melody.

Which of these fits is the song's question; the song-facts research holds its tempo.

## Harmony: keeping the chords and re-voicing them
"Keeping the harmony" in jazz means the **roots and functions on their bars**: the same tonic, subdominant and dominant arrive where the song puts them. Everything else is the arranger's [S] (Levine 1995, chapters on chord voicing and reharmonisation) [H] (the line drawn here):
- **Colour the chords (always allowed).** A major triad becomes a 6, maj7 or 6/9. A minor triad becomes m7, m6, m9 or m(maj7); m6 is the classic minor tonic in swing. A dominant becomes 7, 9 or 13; on the way to a minor chord, 7b9 or 7b13. Engine qualities exist for all of these: `6/9`, `maj7`, `m7`, `mmaj7`, `13`, `7b9`, `7b13`, `m7b5`, `dim7`.
- **Approaches (allowed, short).** Precede a target chord with its own ii-V in the last half-bar or bar before it. In major that is ii-V-I (Dm7-G7-C). In minor it is iiø-V7b9-i (Eø7-A7b9-Dm6). A secondary dominant (V7 of the next chord) on the last beats works the same way.
- **The tritone substitute (allowed on dominants).** Replace V7 with the dominant a tritone away (G7 → Db7). The bass then moves down by a half step into the target. Use it once or twice a chorus, not everywhere.
- **Passing chords.** A diminished seventh between two diatonic chords (C - C#dim7 - Dm7), or a chromatic chord a half step above the target.
- **Turnarounds.** In a bar that holds the tonic for two bars, and at the tag: I-vi-ii-V (C6 Am7 Dm7 G7), or its substitute form (C Eb7 Ab7 Db7).
- **Not "keeping".** A new key for a section, a modal re-harmonisation that changes the tonic's function, or a melody note that no longer fits the chord under it. Each of those is a new arrangement, not the song's chords.

Minor-key folk songs and carols often sit on i, iv and V (sometimes on VII and III). In swing, i becomes m6 or m(maj7), iv becomes m7 or m6, and V becomes 7b9. A ii-V into the relative major (III) is the most idiomatic single colour [S] (Levine).

## Form and arrangement
| Section | Length | What happens | Source |
|---|---|---|---|
| Intro | 4-8 bars, or a rubato verse | the guitar alone (or guitar and bass) plays the last 4 bars of the song or a ii-V vamp; or the voice sings the first lines rubato with the guitar, then the band counts off | [S] Berliner; [H] the bar count |
| Head (first time) | the whole song once (for a strophic carol: 2-3 verses) | the voice sings the melody close to the written one; drums on brushes, bass in two, guitar comping softly; from the 2nd verse the bass walks and the brushes swing harder | [S] Riley; Wikipedia "Walking bass" |
| Solo choruses | 1-2 choruses (over one verse's form each) | the guitar (or piano) solos over the changes; the drums go to sticks on the ride, the bass walks; the voice rests | [S] Berliner |
| Trading fours (optional) | one chorus | the guitar and the drums alternate 4-bar phrases | [S] Wikipedia "Trading (jazz)" |
| Last head ("out chorus") | the song's last 1-2 verses | the voice returns with more freedom (paraphrase, held notes, a key change only if the song bears it); ensemble kicks; optionally a shout section for the band (the loudest point) | [S] Rayburn Wright 1982 (the shout as the climax) |
| Tag ending | the last 2-4 bars three times (the "three-times tag"), or a turnaround vamp, then a held final chord (6/9 or maj7, the drums on a soft cymbal roll) | [S] Berliner; [H] |

Rate of change: something changes **every chorus** (texture, drummer's tools, the bass feel, who leads). Inside a chorus, the comping answers the voice phrase by phrase. A vocal combo record is 3:15-4:30 ([M]); at 140 bpm a 16-bar verse lasts 27 s, so a song of three such verses plus one solo chorus, the tag and an intro comes to about 2:50-3:10 [H arithmetic]. Use a second solo chorus or trading fours for a longer track; there is no need to stretch the song.

## The voice

*Voice work was dropped on 2026-12-01: this section is research history, not an instruction (instrumentals only).*
**Jazz phrasing, measured and sourced:**
- **Downbeats about 25-30 ms late at 150, offbeats on the ride's** (above). This is the swing itself, and it is under the threshold of conscious detection (Butterfield 2010: participatory discrepancies up to about 30 ms go unnoticed as such). [M]
- **Swung eighths at about 1.3-1.6:1**, much less than the ride. [M]
- **Scoops and falls:** a jazz singer often attacks from below (a scoop of up to a semitone or so into the note) and drops off the end of a phrase [S] (Berliner; general vocal pedagogy); the depth is [H].
- **Late vibrato:** notes start straight and the vibrato comes in late on held notes, usually in the last third. This is a sound of the classic singers (Ella, Sarah Vaughan) and of Samara Joy [S] (general vocal-jazz pedagogy; not measured here).
- **Paraphrase:** the melody is moved in time (anticipated, delayed, held) more than it is changed in pitch; the second time through moves further [S] (Berliner).

**What the engine's voice can do** (`hanami-ro`; docs/voice/languages/ro.md, VOICES.md, MANUAL.md "singer"):
- The singer track's notes go through the same timing as every track (engine/hand.py `note_events`): **per-track `push_ms` and `swing` (and the in-progress `swing8`) apply to the voice**. The recipe above works for the voice. The model then places each vowel on its note, with onset consonants just before (docs/voice/GENERAL.md "Timing"). That is already right for a singer heard against a band. Keep `humanize_ms` small (2-4 ms): the late downbeat is a steady offset, not jitter.
- **Scoops:** there is no scoop parameter for `svs`. The model makes its own transitions between notes. A written grace note (a 16th or a 32nd below, slurred `_`) is too fast for the model (MANUAL: "never 16ths"). Approximate a scoop only on long notes, as a short slur from below (`_` melisma) on a note of an 8th or longer, and listen. Untested [H].
- **Late vibrato:** `svs_vibrato` scales the model's vibrato over the whole track; it cannot delay it inside a note. A lower `svs_vibrato` (0.6-0.8) on the head gives a straighter, more instrumental tone, nearer to the jazz habit than the model's pop vibrato. Untested on jazz [H].
- **Swung eighths and syllables:** the voice needs 1-3 syllables a second, never 16ths. Swung eighths at medium tempo are fine for light syllables. At 150 bpm the short swung eighth is about 150 ms (at 1.6:1), the shortest note to give a syllable.
- **Range:** write A3-D5 (F#4-B4 the sweet spot). Female only: no male Romanian voice exists.
- **Accent:** `hanami-ro` has a foreign accent and approximates ă and î (0.90 character accuracy, 48% word accuracy by Whisper on five lines). Put long notes on a, o, e and ă. Keep î/â short and low. Do not give the final non-syllabic i a note. Stress goes on strong beats or long notes (ro.md "Writing Romanian lines for Spectre").
- **No breathiness or tension control** (gender, velocity and mode mixes only). The jazz singer's colour changes between soft and full have to come from the voice choice per section (`hanami` vs `hanami-soft` with `"lang": "ro"`) and the mix.
- **Scat:** the voice could sing scat syllables written as Romanian lyrics ("du-ba-du-ba"), through the same mapping. Untested; probably stiff. Leave scat to the guitar solo.
- **Terms:** Lotte V's terms allow religious works unless they proselytise. A carol is a religious folk song, and a jazz cover of one does not proselytise. No political subject, as always.

## Layer roles and the EQ map (PRODUCTION.md section 5, items 1-3, 5)
**Layer roles** (strand A): the voice owns the melody and 1-4 kHz. The guitar comps in the mids (200 Hz-2 kHz) under the voice and fills between phrases. The bass owns 40-250 Hz and the time with the ride. The ride and the brushes own the top (3-12 kHz) and the time. The kick is a feathered pulse, not a low-end source.

| Role | High-pass | Cut | Owns | Source |
|---|---|---|---|---|
| voice | 100-140 Hz | 200-400 Hz (box), a small dip at 800 Hz on the engine voice | 1-4 kHz (a broad +3 dB at 1 kHz for projection in a live recording), air at 8 kHz | White, SOS 2019 (HPF 140, +3 dB at 1 kHz); MANUAL blend-d chain (HPF 100, -2.5 dB 800 Hz, +3 dB shelf 8 kHz) [S] |
| upright bass | 35-40 Hz | -1 to -2 dB at 300-400 Hz (mud), a dip near 2 kHz | 60-200 Hz (the body resonance about 60-70 Hz; little below it), 800 Hz-1.5 kHz (the finger and string) | Senior, SOS 2008 (+1 dB shelf 81 Hz, -2 dB at 105 Hz, -1 dB at 360 Hz); White 2019 (boost about 50 Hz, a dip near 2 kHz, highs rolled back over 7 kHz); SOS on double bass [S] |
| kick (jazz 18") | 40 Hz | a notch around 100 Hz if it booms against the bass | 60-80 Hz (soft), the beater 2-4 kHz quietly | Senior 2008 (kick notch -8 dB at 100 Hz) [S]; the bands [H] |
| snare (brushes / sticks) | 100 Hz | 300-500 Hz | 150-250 Hz body, 2-5 kHz the brush | Senior 2008; [H] |
| ride, hi-hat (overheads) | 150-200 Hz | around 175 Hz (overheads), a gentle shelf -2.5 dB from 2.5 kHz if harsh | 3-12 kHz, the ride's "ping" 3-5 kHz and its wash | Senior 2008 (notch 175 Hz, high shelf -2.5 dB at 2.5 kHz) [S] |
| archtop guitar | 75-100 Hz | over 2.6 kHz rolled off (a dark jazz tone), 200-300 Hz if boomy | 200 Hz-2 kHz | White 2019 (low cut below 75 Hz, roll-off above 2.6 kHz) [S] |
| piano (if any) | 60-80 Hz | 200-400 Hz under the voice | 500 Hz-4 kHz | iZotope "9 tips"; [H] |
| reverb return | 200 Hz | -2 dB at 4.8 kHz | n/a | Senior 2008; White 2019 (lows rolled off below 200 Hz) [S] |

`engine/eqmaps.json` carries this as the `jazz` map (tolerance 9 dB, the acoustic-genre value) for `clarity.py` and `"eq": "auto"`. Cross-check (PRODUCTION.md item 2): the three sources agree on a dark guitar, a high-passed reverb return and a bass whose weight is 50-110 Hz. The kick notch at 100 Hz and the bass shelf at 81 Hz are one engineer's moves on one recording.

**Glue** (item 3): no sidechain and no pumping. Light bus compression only: 1.1:1 on the mix (Senior), or 2:1 with 3-4 dB on the loud sections (White). Parallel compression (an 1176-style unit) on the drums, if anything, for density (iZotope).

**Low end and top end** (item 5): the bass is the only low source. Its body resonance is about 60-70 Hz with little energy below (SOS); the kick stays soft and above or under it, never a sub. Mono below about 80 Hz (the acoustic genres' value [H]). The top is cymbals and brushes: modern records sound brighter and closer than vintage ones, which are midrange-heavy and often mono (iZotope "9 tips").

**Characteristic imperfection** (item 6): the players are not quantised and not aligned. The hi-hat is early and the ride late. The bass drifts within a few ms of the ride. The voice is late on downbeats. Ghost notes and dead notes vary in level. Microphone bleed between the instruments in one room makes them one sound; a little shared room reverb on everything stands in for it.

**Nearest wrong sounds** (item 7):
- Straight eighths, or the engine's 16th swing on 8th-note material (it swings nothing in jazz: see "Engine mapping").
- One swing ratio for everyone (the voice as swung as the ride sounds corny, the "dotted-eighth" bounce).
- A loud, pop-compressed kick, or a snare backbeat on 2 and 4 (that is rock or shuffle, not swing: in swing 2 and 4 are the hi-hat).
- A bright modern pop vocal chain with a clipped master.
- An electric bass sound, or a sustained bass synth.
- Reverb as a big hall: a jazz combo is a room.

**Census of a reference arrangement** (item 8), strand A at medium swing (a typical Samara Joy / guitar-trio track; the count is from the sound and the credits, not a transcription [H]):
- 4 instruments: voice, archtop guitar, upright bass, drums (kit: 18-20" kick, snare with brushes, hi-hat, a 20-22" ride, sometimes a second ride or a crash).
- No overdubs, no doubles on the voice, no backing vocals.
- One reverb (a room or a plate).

## Mixing (acoustic space, stereo, levels)
- **Space:**
  - Strand A is recorded live in one room. The mix keeps that: one shared room reverb, with every instrument sending a little to it. The return is high-passed at 200 Hz (Senior used one "empty club" convolution of about 3 s, as a mono send).
  - The voice has its own plate: 2.8 s decay, 50 ms pre-delay, lows rolled off under 200 Hz (White 2019). That is close to the engine's standing voice chain (pre-delay 60 ms).
  - Early reflections (`room`) on the voice smeared the words in the engine's test (MANUAL), so keep the voice dry of `room` and send it only to the reverb.
- **Stereo placement** (audience view):
  - drums centre, overheads narrowed to about 50% L/R (Senior);
  - bass centre or slightly off (about 20% right in Senior's mix);
  - guitar to one side, about 30-40% [H];
  - piano, if any, the other side or spread narrow;
  - the voice centre.
  - Width comes from the room and the reverb, not from doubling.
- **Time alignment:** iZotope suggests delaying the drum bus about 10 ms when the bass sat about 10 ft closer to its microphone. In the engine that is the hi-hat's and ride's `push_ms` above. Do not "fix" the hi-hat's early placement.
- **Levels:** the voice about +1 to +3 dB over the accompaniment (records: Gerdes & Siedenburg 2023, docs/voice/GENERAL.md). A combo that hears its voice "in the band" sits nearer to +1. The guitar comping sits 6-10 dB under the voice, and comes up 3-6 dB for its solo (White automated the guitar up for the solo). The bass is felt as loud as the guitar in the low mids. The ride is clearly audible, because it is the time. The kick is barely there. [H] for the numbers except the voice.
- **Compression:**
  - the voice 3:1-4:1 with up to about 4 dB of gain reduction (White: 1176 at 4:1);
  - the bass 2:1-4:1, about 3 dB (Senior: 2:1 with a 65 ms release; White: 4:1, 3 dB);
  - the drums light, about 2 dB (White);
  - piano parallel 1.7:1 (Senior).
  - [S]

## Catalogue measurements
Method: album lists by strand in `data/catalogue_references.json` (`albums.jazz`), MusicBrainz releases, AcousticBrainz low-level data (Bark bands, ReplayGain, tempo, key, dynamic complexity), `tools/catalogue_stats.py albums jazz` and `tools/refcurve.py catalogue` (`targets.jazz_combo`, `targets.jazz_bigband`), 2026-11-28. AcousticBrainz stopped taking submissions in 2022, so nothing after 2021 is in it. Its tempo estimates are unreliable on swing (half or double time), so they are folded to 80-240 and read as a rough range only. Est. LUFS = -23.7 - ReplayGain (±1-2 dB).

| strand | album (MusicBrainz release) | tracks (with AcousticBrainz data) | median length (middle half) | tempo median (range) | est. LUFS median (range) | minor keys |
|---|---|---|---|---|---|---|
| A combo | Cécile McLorin Salvant, *WomanChild* (2013, 3b59681a) | 12 (12) | 5:13 (3:24 to 6:08) | 118 (94 to 155) | -12.5 (-16.8 to -11.1) | 4/12 |
| A combo | Cécile McLorin Salvant, *For One to Love* (2015, ce65435f) | 12 (12) | 4:05 (2:50 to 4:44) | 119 (91 to 185) | -16.1 (-19.5 to -14.4) | 6/12 |
| A combo | Cécile McLorin Salvant, *Dreams and Daggers* (2017, 291a793e) | 23 (23) | 5:15 (2:58 to 6:52) | 123 (90 to 172) | -14.5 (-20.1 to -10.5) | 14/23 |
| A combo | Samara Joy, *Samara Joy* (2021, 5865256a) | 12 (12) | 3:47 (2:44 to 3:55) | 130 (103 to 178) | -11.0 (-11.8 to -8.8) | 3/12 |
| A combo | Veronica Swift, *Confessions* (2019, aaedc7b6) | 12 (12) | 3:46 (3:33 to 5:02) | 106 (101 to 148) | -10.0 (-14.0 to -9.2) | 1/12 |
| A combo | Jazzmeia Horn, *A Social Call* (2017, fcfda1a0) | 10 (10) | 5:41 (3:11 to 6:44) | 135 (83 to 172) | -12.7 (-16.9 to -10.8) | 5/10 |
| A combo | Gregory Porter, *Liquid Spirit* (2013, 4a4bdf52) | 16 (16) | 3:50 (3:31 to 4:45) | 113 (81 to 163) | -17.4 (-18.7 to -13.3) | 5/16 |
| A combo | Gregory Porter, *Take Me to the Alley* (2016, c11978ea) | 12 (12) | 4:15 (3:42 to 4:42) | 117 (92 to 172) | -18.0 (-18.6 to -17.3) | 2/12 |
| A combo | Kurt Elling, *The Questions* (2018, f587d9a7) | 10 (1) | 6:21 (6:08 to 7:47) | 100 (one track) | -13.2 (one track) | 0/1 |
| A combo | Diana Krall, *Turn Up the Quiet* (2017, 76508aaf) | 11 (11) | 4:21 (3:58 to 4:38) | 136 (95 to 172) | -17.8 (-19.1 to -17.3) | 3/11 |
| A combo | Catherine Russell, *Harlem on My Mind* (2016, d3200948) | 12 (12) | 4:14 (3:46 to 4:51) | 121 (83 to 149) | -9.7 (-15.2 to -8.3) | 2/12 |
| A combo | Cyrille Aimée, *It's a Good Day* (2014, 8b9d6d2d) | 13 (13) | 3:16 (2:47 to 3:32) | 132 (95 to 166) | -11.3 (-14.4 to -10.4) | 7/13 |
| A combo | Cyrille Aimée, *Let's Get Lost* (2016, 9e9a22bd) | 13 (13) | 3:18 (2:36 to 3:41) | 127 (95 to 164) | -13.6 (-16.2 to -10.5) | 5/13 |
| A combo | Stacey Kent, *The Changing Lights* (2013, 2cceddaa) | 13 (13) | 4:10 (3:39 to 5:34) | 118 (97 to 178) | -13.7 (-18.0 to -12.4) | 5/13 |
| B bigband | Michael Bublé, *To Be Loved* (2013, ad584957) | 17 (17) | 3:26 (2:58 to 3:37) | 131 (91 to 151) | -8.8 (-18.3 to -6.6) | 1/17 |
| B bigband | Tony Bennett & Lady Gaga, *Cheek to Cheek* (2014, 765f7222) | 11 (11) | 3:13 (2:15 to 4:00) | 117 (91 to 155) | -10.2 (-13.0 to -9.2) | 2/11 |
| B bigband | Seth MacFarlane, *Music Is Better Than Words* (2011, 7c58beff) | 14 (13) | 3:34 (2:59 to 4:14) | 126 (88 to 155) | -11.8 (-15.8 to -9.9) | 4/13 |
| B bigband | Gregory Porter, *Nat King Cole & Me* (2017, dede8a53) | 15 (15) | 4:18 (3:40 to 4:31) | 126 (90 to 162) | -16.1 (-20.1 to -14.2) | 4/15 |
| B bigband | Michael Bublé, *Nobody but Me* (2016, a48249e9) | 10 (10) | 3:24 (3:17 to 3:39) | 117 (94 to 164) | -17.9 (-18.7 to -9.9) | 0/10 |
| C xmas | Michael Bublé, *Christmas* (2011, a8e3dc79) | 16 (16) | 3:32 (2:52 to 3:51) | 133 (83 to 166) | -10.1 (-20.2 to -7.4) | 0/16 |
| C xmas | Diana Krall, *Christmas Songs* (2005, 5fad0797) | 12 (12) | 3:38 (3:23 to 4:12) | 128 (84 to 163) | -12.2 (-15.1 to -9.4) | 0/12 |
| C xmas | Harry Connick, Jr., *Harry for the Holidays* (2003, a8bbfcd5) | 17 (16) | 3:49 (3:27 to 4:42) | 115 (85 to 164) | -11.4 (-14.2 to -9.7) | 3/16 |
| C xmas | Jazz at Lincoln Center Orchestra, *Big Band Holidays* (2015, 640da0ec) | 12 (12) | 5:26 (4:52 to 6:16) | 120 (89 to 158) | -13.4 (-15.2 to -11.2) | 1/12 |
| C xmas | Kurt Elling, *The Beautiful Day* (2016, 3d477bca) | 14 (14) | 3:48 (2:10 to 5:53) | 100 (90 to 172) | -14.6 (-23.0 to -11.9) | 4/14 |
| C xmas | Jamie Cullum, *The Pianoman at Christmas* (2020, 0fb0a90c) | 12 (10) | 3:29 (3:17 to 4:36) | 117 (101 to 152) | -11.5 (-15.0 to -9.0) | 2/10 |
| D classic | Vince Guaraldi Trio, *A Charlie Brown Christmas* (2014 reissue, 5a60b0fe) | 11 (11) | 3:07 (2:26 to 3:21) | 149 (123 to 172) | -15.2 (-19.0 to -13.2) | 2/11 |
| D classic | Ella Fitzgerald, *Ella Wishes You a Swinging Christmas* (1960, ff5a27cf) | 12 (0) | 2:56 (2:24 to 3:01) | no data | no data | 0/0 |

**By strand** (median, middle half):
| strand | tracks | length | tempo (folded) | est. LUFS | minor | dynamic complexity |
|---|---|---|---|---|---|---|
| A combo | 181 | 4:03 (3:20 to 5:15) | 123 (106 to 143) | **-13.8** (-17.2 to -11.4) | 36% | **6.1** (5.2 to 7.9) |
| B big band / crooner | 67 | 3:31 (2:59 to 4:05) | 123 (111 to 136) | -11.8 (-16.2 to -9.9) | 17% | 5.2 (4.1 to 6.0) |
| C jazz Christmas | 83 | 3:48 (3:15 to 4:40) | 121 (101 to 139) | -12.2 (-13.8 to -10.7) | 13% | 5.5 (4.7 to 6.6) |
| D classic (Guaraldi only) | 23 (11 with data) | 2:58 (2:25 to 3:15) | 149 (130 to 164) | -15.2 (-17.6 to -14.6) | 2/11 | 5.7 (4.4 to 6.7) |

Reading:
- **The loudness spread inside strand A is wide**, from Porter and Krall at -17 to -18 to Russell and Swift at -10. Jazz records are mastered by taste, not by a genre norm. The median -13.8 sits at the streaming normalisation level; that is where Spectre's -14 comes from.
- The Christmas and crooner records are 1.5-2 dB louder than the combo records.
- Minor keys are about a third of the combo tracks: the young singers favour ballads and blues in minor.

**Dynamics** (Essentia dynamic complexity per track, AcousticBrainz; higher = more dynamic; a loose proxy for LRA, r 0.44 on Spectre's masters, docs/CAROLING.md). By album, the combo records run from 5.1 (Samara Joy, Russell, Porter 2016) to 9.0 (Swift) and 8.2-8.3 (Salvant 2015, 2017). Bublé's records are the least dynamic (4.1-4.7). Every strand's median is above the 3.3-4.8 of the pop-dynamic strands of other genres, and the combo median (6.1) is inside the chamber-score range (5.6-6.8). That is why every jazz strand takes `dynamics: keep`.

**Tonal balance** (`tools/refcurve.py catalogue`, dB re 1 kHz, Bark bands fitted to 1/3 octaves; fit residual at most 1.1 dB):
| band (Hz) | 31.5 | 50 | 63 | 80 | 100 | 125 | 200 | 315 | 500 | 800 | 1k | 1.6k | 2.5k | 4k | 6.3k | 10k | 16k |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `jazz_combo` (14 albums, 172 tracks, 2013-2021) | -21 | -7 | -1 | +2 | +2.5 | +1 | -0.5 | +1.5 | +1.5 | +1 | 0 | -3.5 | -7 | -12.5 | -15.5 | -16.5 | -24.5 |
| `jazz_bigband` (11 albums, 145 tracks, 2003-2020) | -15.5 | -4.5 | -1 | +0.5 | 0 | -1 | 0 | +1.5 | +2.5 | +1.5 | 0 | -2 | -5.5 | -9.5 | -12 | -15.5 | -23.5 |

- **The combo curve** has a bass hump at 80-100 Hz (the upright bass), a plain midrange, and a top that falls steeply from 1.6 kHz. At 4 kHz it is as dark as the acoustic targets (`chamberscore_ref` -12, `caroling_ref` -13), while it keeps 6-8 dB more cymbal air at 8-16 kHz than `chamberscore_ref`.
- **Big band and Christmas** have 2 dB less at 80-100 Hz, 1 dB more at 400-800 Hz (the horns), and are 2-3.5 dB brighter at 3-6 kHz.
- **No existing target fits.** Against `chamberscore_ref`, `jazz_combo` has 2-3 dB more at 63-100 Hz, 2-3 dB less at 160-500 Hz and 6.5-8 dB more at 8-16 kHz (the cymbals). Against `rock_2015` it is 3-8.5 dB darker from 2 kHz up. Against `caroling_ref` it has 5.5-6.5 dB more at 63-125 Hz. Both curves were added to engine/targets.json.

## Mastering per strand (PRODUCTION.md section 5, item 10)
AcousticBrainz has no true peak, LRA or stereo data. The values below are the measured loudness and tonal balance plus sourced practice.

| Strand | Target | LUFS | TP | Dynamics | How loudness is reached | Mono point / width / top | Label |
|---|---|---|---|---|---|---|---|
| **A combo (default)** | **`jazz_combo`** | **-14** | -1 | `keep` (no multiband, light glue, no clipper; a true-peak limiter only) | barely: 1.1-2:1 bus glue, a limiter catching peaks | mono below 80 Hz; the width of a room; a natural top (cymbals), no air boost | [M] curve and loudness; [S] Senior, White; [H] -14 inside the middle half, `eq` 0.4, `translate` 0.2 |
| B big band / crooner | `jazz_bigband` | -12 | -1 | `keep` | more bus compression and a limiter (Bublé at -9 to -10) | as A | [M]; [H] |
| C jazz Christmas | `jazz_bigband` (B and C were measured together) | -12 | -1 | `keep` | as B | as A | [M]; [H] |
| D classic (1960s) | `jazz_combo` with `--lufs -15` | -15 | -1 | `keep` | none | narrower: the 1960s records were often mono or hard-panned | [M] Guaraldi only; [H] |

Why these choices:
- **The target is the curve of the strand**, measured.
- **-14 LUFS** is the combo median rounded, and the streaming level. A quieter master (-16 to -18, like Porter's or Krall's records) is just as idiomatic, and costs nothing on platforms that normalise. A louder one (-10, like Swift's or Russell's) would need the normal dynamic path, which the measured dynamics argue against.
- **`dynamics: keep`** for every strand, as for the chamber score and the choir carols.
- None of these levels has been tested in the engine.

Other references: guidance on the web puts jazz masters at -14 to -20 LUFS; iZotope notes some jazz CDs reach -9 LU. Streaming normalises to -14 (Spotify, YouTube), -16 (Apple) and -15 (Deezer). A -14 master is therefore played back at its own level everywhere except Apple, which turns it down 2 dB.

## Bleeding edge and current practice (2024-2026): a checklist
- [ ] **Recorded live in one room**, edits only between takes; no tuning or quantising audible. The young singers' records (Samara Joy, Salvant, Swift) are sold on this. [S] the records' notes and press
- [ ] **A small group**: a guitar trio or a piano trio; at most one horn.
- [ ] **The repertoire re-arranged, not modernised**: classic swing, bop and ballad idioms, the song's harmony kept and re-voiced. Not hip-hop drums or a trap hat (that is strand E or "jazz-hop", a different genre).
- [ ] **Swing by player**: ride about 2.2:1 at medium tempo, the voice about 1.5:1 with downbeats 25-30 ms late, the hi-hat early.
- [ ] **Brushes for the first head, sticks for the solos**: the drummer's dynamics are the arrangement's dynamics.
- [ ] **Bass in two, then walking.**
- [ ] **A guitar solo** over one chorus, with the voice out; optionally trading fours.
- [ ] **A tag ending** and a held final chord.
- [ ] **Mastered for dynamics** at about -14 LUFS, -1 dBTP; no clipper.
- [ ] **A natural, close, modern top**: brighter and closer than 1960s records (iZotope), but with no pop "air" shelf.

## Engine mapping
What the engine has (2026-11-28; MANUAL.md, engine/hand.py):
- **Voice:** `singer` with `hanami-ro`; per-track `push_ms`, `swing` and `humanize` apply to its notes; `svs_vibrato`; `voice_defaults: 2` for the standing chain.
- **Keys:** `piano`, `ep`, `organ`, `vibraphone`.
- **Guitar:** `cleanguitar` (neck pickup, chorus: set chorus 0 for jazz), `acguitar`.
- **Bass:** `ebass`, `bass`.
- **Acoustic kit:** `kitkick`, `kitsnare` (ghost notes by velocity), `kithat` (pedal), `kitride` (decay, bell), `kitcrash`.
- **Horns:** `brass` (sections), `woodwind`.
- **Chords:** the jazz chord qualities (`6/9`, `13`, `7b9`, `m7b5`, `mmaj7`, `7b13`, `dim7`, ...); chord styles `sustain`, `strum`, `stabs`, `arp`.
- **Tempo:** section `bpm` ramps (a ritardando for the tag).

**In progress by the instrument agent** (not committed when this was written; check MANUAL.md before use):
- an upright bass (`upright`), a jazz ride (`jazzride`, bow and bell) and hi-hat (`jazzhat`), fitted to University of Iowa samples (engine/third_party.json `refs-jazz-iowa`, engine/jazz_data.json);
- a per-track **`swing8`** in engine/hand.py: the off-beat eighth's place in the beat, warping time inside each beat. It works for step strings on 8- or 16-step grids and for notes.

**The engine's own swing does not swing jazz.** `swing` moves only the odd 16ths (engine/hand.py `step_time`), so eighth-note offbeats are never moved. Use `swing8` per track once it lands. Without it, the workaround is to write the jazz eighth as the engine's 16th at half the tempo (engine bpm = jazz bpm / 2; one engine bar = two jazz bars, like hip hop's half time). Then `swing` 0.60-0.69 swings the eighths, but grids of 32 steps get no swing.

**Gaps, in priority order for this brief:**
1. **Per-track eighth-note swing** (`swing8`, in progress). Without it nothing swings; with only one global value the voice swings like the ride (a "nearest wrong sound").
2. **Upright bass**, pizzicato, with walking articulation: dead notes, slides and rakes into the downbeat, the thump of the string against the fingerboard (in progress).
3. **Jazz ride and hi-hat** (in progress): the bow and the bell, a long wash that builds under fast quarters; the foot "chick" on 2 and 4.
4. **Brushes:** a continuous sweep (noise shaped by the circle, one per beat or two) and swung taps and accents. Without them the first head must use sticks or the ride alone.
5. **Archtop comping guitar:** a dry, dark, short chord (Freddie Green), shell and drop-2 voicings, the comping rhythms (Charleston, anticipations) as a chord style. `cleanguitar` with chorus 0, a dark amp and `stabs` is the stop-gap.
6. **Tempo-dependent swing:** `swing8` is fixed per track. A tempo ramp (a ritardando tag) should lower the ratio slightly as the tempo falls. Hand-set per section until then.
7. **Downbeat-only delay for the voice:** possible today as `push_ms` plus a lower `swing8`, by the recipe above. A per-track "downbeat delay" key would be clearer, and would let the delay shrink with tempo by itself.
8. **Rubato voice in ballads and intros:** no way to float a phrase against the band except a section with its own `bpm` or per-phrase offsets.
9. **Voice expression:** no scoop, fall, late vibrato or breath control in `svs`.
10. **Walking-bass and comping generators** (from chord symbols): the producer writes every note by hand today, which is how Spectre works and is acceptable.

**Minimum for this brief:** 1 and 2 are needed; 3 and 5 can be stood in for by `kitride`/`kithat` and `cleanguitar`; 4 can be avoided by starting on sticks.

## Sources
**Timing and swing**
- Friberg, A. & Sundström, A. (2002). Swing ratios and ensemble timing in jazz performance: evidence for a common rhythmic pattern. *Music Perception* 19(3), 333-349. doi:10.1525/mp.2002.19.3.333. Summary: KTH "ensemble swing" page; ASA press release: https://acoustics.org/pressroom/httpdocs/137th/friberg.html
- Honing, H. & de Haas, W. B. (2008). Swing once more: relating timing and tempo in expert jazz drumming. *Music Perception* 25(5), 471-476. doi:10.1525/mp.2008.25.5.471
- Nelias, C., Sturm, E. M., Albrecht, T., Hagmayer, Y. & Geisel, T. (2022). Downbeat delays are a key component of swing in jazz. *Communications Physics* 5, 237. doi:10.1038/s42005-022-00995-z
- Corcoran, C. & Frieler, K. (2021). Playing it straight: analyzing jazz soloists' swing eighth-note distributions with the Weimar Jazz Database. *Music Perception* 38(4), 372-385. doi:10.1525/mp.2021.38.4.372
- Hofmann, A., Wesolowski, B. C. & Goebl, W. (2017). The tight-interlocked rhythm section: production and perception of synchronisation in jazz trio performance. *Journal of New Music Research* 46(4), 329-341. doi:10.1080/09298215.2017.1355394 (PMC5706983)
- Butterfield, M. (2010). Participatory discrepancies and the perception of beats in jazz. *Music Perception* 27(3), 157-176.
- Kilchenmann, L. & Senn, O. (2015). Microtiming in swing and funk affects the body movement behavior of music expert listeners. *Frontiers in Psychology* 6, 1232.
- Collier, G. L. & Collier, J. L. (1996). The swing rhythm in jazz. *Proceedings of the 4th ICMPC*; and (2002), A study of timing in two Louis Armstrong solos, *Music Perception* 19(3), 463-483.
- Benadon, F. (2006). Slicing the beat: jazz eighth-notes as expressive microrhythm. *Ethnomusicology* 50(1), 73-98.
- Ashley, R. (2002). Do[n't] change a hair for me: the art of jazz rubato. *Music Perception* 19(3), 311-332.

**Practice**
- Riley, J. (1994). *The Art of Bop Drumming*. Manhattan Music: ride pattern, feathering, comping, set-ups.
- Thigpen, E. (1981). *The Sound of Brushes*. Ed Thigpen Music.
- Levine, M. (1995). *The Jazz Theory Book*. Sher Music: voicings, ii-V, tritone substitution, reharmonisation.
- Berliner, P. F. (1994). *Thinking in Jazz: The Infinite Art of Improvisation*. University of Chicago Press: forms, head arrangements, comping, paraphrase.
- Wright, R. (1982). *Inside the Score*. Kendor Music: big-band arrangements, the shout chorus.
- Wikipedia: "Swing (jazz performance style)", "Walking bass", "Comping (jazz)", "Trading (jazz)", "Head arrangement", "Freddie Green", "Swing music", "Bebop", "Hard bop".

**Mixing and mastering**
- Senior, M. (2008). Mix Rescue: jazz trio. *Sound On Sound*.
- White, P. (2019). Mix Rescue: The Yavuz Akyazici Project. *Sound On Sound*, May 2019: a vocal jazz mix at about -13 LUFS.
- iZotope, "9 tips for mixing jazz".
- Gerdes, M. & Siedenburg, K. (2023), lead-vocal levels in records, via docs/voice/GENERAL.md.
- Streaming normalisation: Spotify, YouTube, Apple, Deezer (as in docs/MASTERING.md).

**Catalogue:** MusicBrainz (CC0 metadata) and AcousticBrainz (CC0 low-level data), via `tools/catalogue_stats.py` and `tools/refcurve.py`; album list in `data/catalogue_references.json` `albums.jazz`.

**Not verified here:** the Romanian jazz-carol records named in "The tradition" (from secondary sources); the late-vibrato and scoop descriptions (pedagogy, not measured).
