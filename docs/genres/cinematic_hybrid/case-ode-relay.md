# Cinematic hybrid: a worked case ("A Beat Early")

One track's research from the earlier briefs, cited in the step docs as [R M5] (ids resolve in the [README](README.md) "Sources"): the verified melody of Beethoven's "Ode to Joy" with its phrase table, the brief it was researched for (the arc, the wrong feelings) and the folk relay. It is kept because it is sourced and because it is the model for two things the step configs point to: **a given tune** (verified from scores, written as blocks, cut by phrase) and **passing a theme between voices so it reads as one story**.

It is not a rule set.

## What the track taught [R M2]

- **Result:** 4:08, 100 bpm, D minor to D major to F major (one lift), the hybrid strand with a wordless choir for the climax and folk soloists for the relay; master `--strand anthem --lufs -11.5`, -11.7 LUFS, -1.03 dBTP, target `cinematic_2012`, no warnings. Not yet approved by the owner.
- **What worked:** the withheld low A, then the arrival a beat early on Beethoven's own anticipation: one dark beat at -30.7 dB RMS, then everyone (trumpets and timpani for the first time) at -10.3, a step of +13.5 dB over the lead-in; the F major lift on the common tone A, held within 1 dB in level, so it reads as harmony and not as an impact; the relay, one phrase per voice (kokle, accordion, hurdy-gurdy, lăutar violin, cimbalom), each entering on the last note of the one before, over one ostinato that never stops; the cut-off nai finishing the tune's first half in the coda.
- **Measure per-stem levels after the first full render:** the spiccato ostinato never reached -45 dB in Act II; the soloists were the loudest things in the triumph; sustained notes ran 10-15 dB louder than the same section's spiccato; velocity barely moves the level. Balance with gains and section automation.
- **A harmonic surprise lands only if every part turns on that beat:** the lift was smeared until the ostinato, the basses, the sub and the pad moved with the brass and choir.
- **Set the loudness by the climax when the strand's target can't hold both:** -12.5 gave a -9.0 short-term climax; -11.5 gave -11.7 integrated and -8.1, still inside the measured middle half of trailer albums.
- **What didn't:** the struggle's peak was as loud as Act III; Act III rose only about 1 LU; 150-400 Hz stayed crowded in the tutti (9 sources within 10 dB); the folk descant sat 5-8 dB under the orchestra; the top end reached 2.3 dB under the curve at 10 kHz.

"Quote by phrase" below is shared melody.general.R12. Spectre makes instrumentals only: no words and no singer.

## The verified melody: Beethoven, "Ode to Joy" (Symphony No. 9, Op. 125, 4th movement)
**Only Beethoven's melody is used here.** The European anthem is Herbert von Karajan's 1972 arrangement (orchestra, wind band, piano; published by Schott), and "Herbert von Karajan kept all the copyrights to the recording and distribution of his arrangement" ([European Parliament Research Service, Story of the European Anthem, 2021](https://www.europarl.europa.eu/RegData/etudes/BRIE/2021/690568/EPRS_BRI(2021)690568_EN.pdf)) [S]. Nothing of that arrangement (its orchestration, its harmonisation, its tempo of quarter = 120, its introduction) is described or used; Beethoven's score (1824; Beethoven died in 1827) is in the public domain everywhere.

**Scores used** (both from IMSLP, public domain):
- **Breitkopf & Härtel, *Beethovens Werke*, Serie 1, Band 3, No. 9** (the 1863 complete edition; IMSLP #516486, "Beethoven Breitkopf Serie 1 Band 3 B 9", https://imslp.org/wiki/Symphony_No.9,_Op.125_(Beethoven,_Ludwig_van); PDF 47,612,465 bytes, pages 181-182 and 199). The authority for pitches, rhythm, key, meter and the tempo mark.
- **CCARH digital edition, 2009** (MuseData, encoded from the Breitkopf edition with bar numbers; IMSLP #28868, "beethoven-sym-9-ccarh", 50,573,721 bytes, page 195-198; http://www.musedata.org/beethoven/sym-9). Used for the bar numbers and as a second reading.
- Cross-check: the theme as LilyPond source in [Wikipedia, "Ode to Joy"](https://en.wikipedia.org/wiki/Ode_to_Joy) (G major), parsed and transposed: 62/62 notes match the blocks below in pitch, onset and length (script check, 2026-11-26).

**Facts verified in the score** [S: Breitkopf p. 181-182, 199; CCARH p. 195-198]:
- **Key D major, common time (C), "Allegro assai, half note = 80"** (printed in Breitkopf and CCARH) = quarter note 160.
- **The instrumental theme starts at bar 92** (CCARH numbering: the Allegro assai begins after bar 91), *piano*, in the **celli and basses alone**, and runs **24 bars (92-115)**: a (92-95), a' (96-99), b (100-103), a'' (104-107), then b and a'' **repeated** (108-115).
- **The theme passes between instrument groups** (Beethoven's own relay): celli and basses (92) → violas and celli with a bassoon counterpoint (116) → first violins *dolce* with the lower strings and bassoon (140) → the **full orchestra *forte* with trumpets and timpani** at bar 164 (CCARH p. 196-198). Each statement keeps the theme and adds counterpoint and weight. This is the model for the brief's relay (below).
- **Instrumental vs sung rhythm**: in the celli-and-basses statement Beethoven ties the repeated notes of the head into half notes (bar 92: F#3 half, G3, A3; the same in bars 94, 96, 98, 100, 106, 108, 114): the sung statement (the baritone's entry, bar 241 in the usual numbering, not checked against CCARH: "Freude, schöner Götterfunken", and the choir) has repeated quarter notes, one per syllable (Breitkopf p. 199: "wir be-tre-ten feu-er-trun-ken, Himm-li-sche, dein Hei-lig-thum! Dei-ne Zau-ber bin-den wie-der, was die Mo-de streng ge-theilt; al-le Men-schen"). The blocks use the sung (quarter-note) form; the instrumental form is given as a variant.
- **The famous syncopated anticipation**: at the end of b (bar 103, and its repeat 111) the melody drops a fifth to A3 on beat 3, and the **F# of the next phrase enters a beat early, on beat 4, tied over the bar line** (Breitkopf p. 182, CCARH p. 195, both with an explicit tie; in the sung text it is "al-" of "al-le Men-schen" held across the bar). It is the theme's only syncopation and its emotional turn: the return of a arrives early, as if it cannot wait.
- **Range one octave, A3-A4** (in D, sung octave written here; the celli sound an octave lower); almost entirely stepwise: scale degrees 3-3-4-5-5-4-3-2-1-1-2-3; the only leaps are in b (the drop of a fifth to the low 5 and the sixth back up into the anticipation).
- **Phrase endings**: a ends on the 2nd degree (E, "a half cadence": 3-2-2), a' and a'' end on the tonic (2-1-1: "E. D D").

**Engine notation** (`step:note:len` in 16ths from the pattern start; 16 steps = one bar of 4/4; D major, the sung octave: F#4 = the 3rd degree). Tempo-neutral; transpose with the track's `"transpose"` (semitones), never by rewriting notes from memory. `ode_a` is a + a' (8 bars), `ode_ba` is b + a'' with the anticipation inside it (8 bars). Beethoven's full theme is `ode_a` + `ode_ba` + `ode_ba` (24 bars).
```json
"ode_a":  {"bars": 8, "<track>": "0:F#4:4 4:F#4:4 8:G4:4 12:A4:4 16:A4:4 20:G4:4 24:F#4:4 28:E4:4 32:D4:4 36:D4:4 40:E4:4 44:F#4:4 48:F#4:6 54:E4:2 56:E4:8 64:F#4:4 68:F#4:4 72:G4:4 76:A4:4 80:A4:4 84:G4:4 88:F#4:4 92:E4:4 96:D4:4 100:D4:4 104:E4:4 108:F#4:4 112:E4:6 118:D4:2 120:D4:8"},
"ode_ba": {"bars": 8, "<track>": "0:E4:4 4:E4:4 8:F#4:4 12:D4:4 16:E4:4 20:F#4:2 22:G4:2 24:F#4:4 28:D4:4 32:E4:4 36:F#4:2 38:G4:2 40:F#4:4 44:E4:4 48:D4:4 52:E4:4 56:A3:4 60:F#4:8 68:F#4:4 72:G4:4 76:A4:4 80:A4:4 84:G4:4 88:F#4:4 92:E4:4 96:D4:4 100:D4:4 104:E4:4 108:F#4:4 112:E4:6 118:D4:2 120:D4:8"}
```
Instrumental variant (Beethoven's celli and basses, bar 92: repeated head notes tied into half notes): in `ode_a` replace `0:F#4:4 4:F#4:4` by `0:F#4:8`, `32:D4:4 36:D4:4` by `32:D4:8`, `64:F#4:4 68:F#4:4` by `64:F#4:8`, `96:D4:4 100:D4:4` by `96:D4:8`; in `ode_ba` replace `0:E4:4 4:E4:4` by `0:E4:8` and `96:D4:4 100:D4:4` by `96:D4:8` (bars 13-14 keep `60:F#4:8 68:F#4:4`: the tied anticipation and the repeated F# after it, as in the score). In D minor (the struggle colour, [H]) lower every F# to F (and nothing else: the theme has no C#, so the minor version needs no leading-tone choice).

**Quote by phrase, not by bar** (shared melody.general.R12). Each phrase runs from its own first note to its last; only a'' has an upbeat (the anticipation), which sits in the *previous* bar:
| phrase | bars (theme / score) | text (Schiller, sung form; for orientation only, no words are sung) | notes |
|---|---|---|---|
| a | 1-4 / 92-95 | Freude, schöner Götterfunken, Tochter aus Elysium | `ode_a` steps 0-63 (ends on the held E4, 56-63: an open, half-cadence ending) |
| a' | 5-8 / 96-99 | wir betreten feuertrunken, Himmlische, dein Heiligtum! | `ode_a` steps 64-127 (ends on the tonic, 120:D4) |
| b | 9-12 / 100-103 | Deine Zauber binden wieder, was die Mode streng geteilt; | `ode_ba` steps 0-59 (ends on 56:A3, the low 5th; **drop 60:F#4**, the next phrase's anticipation) |
| a'' | (12)-16 / (103)-107 | alle Menschen werden Brüder, wo dein sanfter Flügel weilt. | `ode_ba` steps 60-127: the anticipation 60:F#4:8 (beat 4 of the previous bar, tied into bar 13) then 68-127; ends on the tonic |
| b, a'' again | 17-24 / 108-115 | the same | `ode_ba` once more |

**Which phrases are most identifiable** [H, reasoned; no listening study was found]: (1) **the head of a**, bars 1-2 (3-3-4-5 | 5-4-3-2: the rising and falling stepwise line on repeated notes) is the hook: two bars are enough to name the tune; (2) **the whole of a or a'** (four bars) states it unmistakably, a' adding the closing cadence "E. D D"; (3) **the anticipation into a''** (A3 then the early F#) is the theme's signature turn and the strongest *emotional* moment, but only after the theme has been heard; (4) **b alone** (the 8th-note neighbour figures) is the least recognisable and is the phrase that can be varied, fragmented or developed without losing the identity. For a quote that must be recognised at once, use a (or the head of a) first, in a clear register and an exposed instrument.

## The brief: "united we stand, divided we fall"
The brief: triumph, encouragement and overcoming struggles together, to lift the spirit of Europeans; a cinematic hybrid where Beethoven's Ode to Joy theme is passed between the folk colours of several European traditions before the full ensemble takes it; identifiable elements of Ode to Joy; modern and powerful. Subject context: the anthem idea and the EU motto "United in diversity" (in use since 2000: [europa.eu](https://european-union.europa.eu/principles-countries-history/symbols/eu-motto_en)); the anthem "without words" because of the many languages (EPRS 2021) [S].

**Recommendation: the hybrid orchestral-electronic strand (modern, 2012-2026) as the frame, with the epic-choir strand's wordless choir for the climax and the game-scoring habit of folk soloists over the orchestra for the relay; master as the trailer-house albums (`cinematic_2012`).** [H, reasoned from the strands] The hybrid strand gives "modern and powerful" (pulse, hits, sub, braams for the struggle); the choir strand gives the communal voice (a crowd without words: no language is privileged, as with the anthem itself); game scoring is the one strand where European folk instruments as soloists over an orchestra are established practice (God of War, The Witcher 3). Not the sound-design strand (no room for a theme), not cinematic pop (a lead singer and words; Spectre makes instrumentals), and the sports-broadcast strand only as a wrong feeling.

**Key, tempo, length** [H inside the measured ranges]: D major / D minor (Beethoven's key; the struggle in D minor, the triumph in D major: the 9th's own minor-to-major path), with one lift for the final statement (a chromatic-mediant or whole-step shift into the last tutti, Lehman's "wonderment" cadence; e.g. D → F or D → E). **96-104 bpm, aim 100**, the theme in quarters (broad, hymn-like, a third slower than Beethoven's quarter = 160, and deliberately not the anthem arrangement's quarter = 120), ostinati in 8ths and 16ths, drums half-time in the struggle and full-time in the triumph. **3:50-4:20 at 100 bpm = 96-108 bars.**

**The arc** (four acts; bars at 100 bpm; counts [H] inside the sourced three-act form):
| Act | Bars | Feeling | What happens |
|---|---|---|---|
| I. Struggle (divided) | 16-20 | apart, under pressure | D minor; a low pulse (a heartbeat or tick on the sub and a low drum), a braam or two, low strings in a broken ostinato that keeps stopping; the **head of a in minor** heard once, alone, on one folk voice far away, cut off before its end (a fragment, not a phrase: say so in the journal) |
| II. Encouragement (the relay) | 32-40 | one voice answers another | the theme in **major** passed between 4-5 folk soloists, **one phrase each** (a, a', b, a''): each enters on the previous one's last note, over one continuous ostinato that adds a layer at each hand-off (the strings first, then percussion, then low brass); the a'' soloist's **anticipation** is the moment two traditions overlap (the new voice takes the early F# while the previous one is still sounding) |
| III. Togetherness (the build) | 16 | everyone gathering | the soloists together in counterpoint (b fragments in canon, the head of a in imitation), the drums move from half-time to full time, a riser; then the sparse lead-in: one bar with almost no bass, one beat of silence |
| IV. Triumph | 24-32 | united | the **full theme (a, a', b, a'') in the full ensemble**: horns and strings in octaves, choir on "ah/oh", trumpets and timpani added only here (Beethoven's own order), the folk instruments on top as a descant layer, the anticipation hit by the whole ensemble; a key lift for the last a''; a final held tonic, no stinger |
| Coda | 4-8 | afterwards | the head of a once more on the first folk voice, alone, in major: the voice that was cut off in Act I now finishes the phrase |

**Nearest wrong feelings** (editorial [H]; what separates each from the brief):
| Wrong feeling | What it sounds like | What separates the brief |
|---|---|---|
| **An official ceremony** | the anthem played straight: the whole tune once, brass and strings in block chords, a stately tempo, no struggle, no change of colour; a flag-raising | the theme is *earned*: it is broken and in minor first, then carried by individual voices, and the tutti arrives only after the struggle; never the full anthem form as a stand-alone statement at the start |
| **A sports-broadcast intro** | a 30-second fanfare in bright major, snare rolls, trumpets in thirds, timpani hits, a choir hymn, then a logo sting; 70% of the measured sports-library cues are in major | the minor first act; time (4 minutes, not 30 seconds); folk soloists, not fanfare trumpets, carry the theme; no sting at the end |
| **A Eurovision cliché** | a pop beat under a folk instrument as a gimmick, a key change by a whole step before the last chorus ("truck driver's modulation"), a wind machine, a costume-folk medley | the folk instruments are voices in one story (one theme, one pulse, one room), not costume; any key lift is a harmonic event with a pivot (Lehman's cadence), not a gear change before a repeated chorus; no pop song form |
| **Pomp without struggle** | everything at maximum from bar one, braams on every downbeat, the theme in brass over full drums from the start, choir throughout | the arc: quiet and divided first, the climax prepared by thinning and silence; loudness is the destination (the measured DR 4-6 applies to the climax, not to the first half) |
| **A war-film march** | a snare-drum march at 110-120, minor brass in unison, military dotted rhythms, a funeral close | the subject is togetherness, not victory over an enemy: no military snare ostinato, no march meter in the triumph; drums are taiko and toms (a crowd), the ending is a held major chord, not a salute |
| also: **a medley** | the theme played complete by each folk instrument in turn, with a gap between, each in its own tempo and room | one phrase per voice, overlapping hand-offs, one pulse, one hall (below) |
| also: **a hymn singalong** | a choir singing the words | wordless choir only (instrumentals: no text) |

## The folk relay: "united in diversity"
**How to make passing the theme sound like one story, not a medley** [S where cited, else H]:
1. **Beethoven's own model**: the theme passes celli/basses → violas → violins → full orchestra (bars 92-164), each statement adding counterpoint and weight, never stopping the pulse (score, above). Do the same: each hand-off adds a layer to a continuous accompaniment.
2. **One phrase per voice, overlapping**: a voice takes a phrase (a, a', b or a''), the next enters on the previous one's last note; the anticipation into a'' is the natural overlap point (two instruments sound the same F# at once).
3. **One pulse, one key, one room**: the ostinato (strings or a pulse) never stops during the relay; every soloist is in the same key (each tradition's modal colour goes in ornaments, not in changed pitches of the theme), on the same hall return, in a stage position of its own (pan), so the listener hears one place filled by different people.
4. **One continuous countermelody** (Beethoven's bassoon line from bar 116 is the model): a second line, on strings or a horn, runs through all the hand-offs and becomes the descant of the climax.
5. **Each colour returns at the climax**: the soloists do not disappear when the orchestra arrives; they double the theme or play the descant on top. Diversity is audible inside the unity.
6. **Idiom in ornaments, identity in the notes**: grace notes, slides, drones and tremolo by tradition; the theme's pitches and rhythm stay Beethoven's (whole phrases), so the tune is recognised every time.

**Candidate voices, one per tradition** (choose 4-5; a geographic sweep is one possibility, e.g. west to east or north to south [H]):
| Tradition | Instrument | Idiom to carry the theme | Engine today | Source |
|---|---|---|---|---|
| Romania / Moldova | **nai** (pan flute) or lăutar **violin** | breathy chiff, slides, doina-style ornaments; violin grace notes and slides | **yes**: `nai`, `violin` (articulations) | the Romanian folk and lăutar traditions |
| Hungary / Romania / Ukraine | **cimbalom / țambal / tsymbaly** | tremolo rolls on long notes, arpeggiated chords under the theme | **yes**: `cimbalom` | the Romanian and Ukrainian folk traditions |
| Baltic (Latvia, Lithuania, Estonia, Finland) | **kokle / kanklės / kannel / kantele** (box zither) | plucked, ringing, drones on low strings | **yes**: `kokle` | the Latvian folk tradition |
| Baltic / Central Europe | **dūdas / bagpipe** | constant pressure, drone under the chanter, grace-note articulation | **yes**: `dudas` (a Latvian bagpipe; a Highland or Galician pipe is a different chanter) | the Latvian folk tradition |
| Carpathians (Ukraine; also the Alps: alphorn) | **trembita** (long wooden horn) | natural harmonics: only roots and fifths, so it cannot play the theme: a call before the relay or the drone of the climax | **yes**: `trembita` | the Ukrainian folk tradition |
| France (also Hungary, Spain) | **hurdy-gurdy** (vielle à roue, tekerőlant, zanfona) | nasal melody string over drones, the trompette buzz on the beat | **yes**: `lira` (hurdy-gurdy, buzz) | docs/MANUAL.md; [R S14] |
| Spain / Portugal | **guitar** (nylon, flamenco rasgueado under the theme) | rasgueado strums, tremolo picking on the tune | **yes** partly: `acguitar` (nylon; rasgueado as fast strums [H]); Portuguese guitarra missing | MANUAL |
| Balkans / Greece / Bulgaria | **kaval** (end-blown rim flute) or **bouzouki** | kaval: breathy, wide vibrato; bouzouki: tremolo-picked melody | **partly**: `ney` is an end-blown rim flute like the kaval [H]; bouzouki missing (`oud` tremolo as a stand-in) | MANUAL |
| Sweden / Norway | **nyckelharpa** / **hardanger fiddle** | bowed melody with sympathetic resonance, drone double stops | **partly**: `violin` with `d=` drones; no sympathetic strings | [R S14] |
| Ireland / Scotland | **uilleann or Highland pipes**, **tin whistle**, **bodhrán** | pipes' cuts and rolls; whistle ornaments; frame-drum pulse | **missing** (dudas and `nai`/`ney` as stand-ins; no frame drum) | |
| Italy | **mandolin** (tremolo) | tremolo-picked melody | **missing** (`oud` tremolo stand-in) | |
| Pan-European (France, Italy, Germany, Balkans) | **accordion** | bellows swell, chords and melody, musette detune | **yes**: `accordion` (built 2026-11-26) | |
| Ukraine | **bandura** | plucked, harp-like | **missing** (`kokle`/`cimbalom` near) | the Ukrainian folk tradition |
| Poland / Central Europe | village **fiddle** band | violin with drones and grace notes | **yes**: `violin` | |

A relay of five that the engine can play today [H]: **nai** (a), **kokle** (a'), **hurdy-gurdy / `lira`** (b), **lăutar violin** (a'', taking the anticipation), with **cimbalom** tremolo under the build and **trembita** calls opening Act I and sounding the tonic in the triumph; dūdas drones optional. Missing instruments that would widen the map (west and south): Irish/Scottish pipes or whistle, mandolin or bouzouki, a frame drum. Equal representation is not claimed: the choice is a musical one, said as such in the journal.

**The choir** is wordless (the anthem itself is "without words" because of the many languages [R S21]): a `choir` pad for sustained chords under the climax and `vox2choir` (or several `vox2` tracks) for chant-like syllables on the theme's rhythm.
