# Chamber score: Brief (genre config)

Adds to [docs/steps/brief.md](../../steps/brief.md). Read "The strands" below before choosing a strand. Source ids resolve in the genre's README.

## Targets

| Item | Value | Source |
|---|---|---|
| `strand` | `default` (the blend), `score` (animation or indie-film score of any school; minimalist or game chamber that is not piano-led), `piano` (felt and neo-classical piano) | `engine/genres.json` `chamberscore.master_by_strand` |
| Meter and tempo, pocket 1 | **3/4, a waltz felt in one: quarter 150-180** (dotted half 50-60); a slow close at about 70-80 | analysed cues [R S1, S2] |
| Meter and tempo, pocket 2 | **4/4 or 2/4, piano-led: 72-104** | analysed cues [R S2] |
| Tempo is not constant | rubato and ritardandi at phrase ends; a tempo arc across the form | [R S1] |
| Length | 3:00-4:30, aim 3:15-4:10 (`piano`: 3:00-4:45, median 3:47) | catalogue: cues of 2:00 and longer 2:52; neo-classical 4:17; indie-folk 3:36; the reference cue 4:11 [R M1] |
| Mode | major with borrowed and modal colours; minor is a full option (about 40% of tracks read minor) | catalogue [R M1] |

The catalogue's tempo estimates (medians 108-114) are unreliable on rubato and triple meter and are not used [R M1].

## Rules

- **brief.chamber_score.R1** [tool] `strand` is one of `default`, `score`, `piano`; `null` is read as `default`. *Check:* `brief.fields`. *Source:* `engine/genres.json`. A trailer-hybrid brief belongs to `cinematic_hybrid`.
- **brief.chamber_score.R2** [tool] The brief states the meter, and `tempo_proposed` lies in that meter's pocket (3/4: 150-180; 4/4 or 2/4: 72-104); `length` lies in the strand's range. Otherwise a `deviation` entry. *Check:* `brief.in_genre_range`, with a range per meter. *Source:* the analysed reference cues [R S1, S2]; the pockets' edges are those cues' spread, hand-tuned as limits.
- **brief.chamber_score.R3** [judge] `ensemble` names a small family of acoustic instruments chosen for this piece: the narrator (a piano or a named lead), the colour or colours that will also carry the theme, the accompaniment, and whether strings provide a swell. It names no drum kit and no synth as a lead. *Source:* the instrumentarium comes first [V S23]; one family of instruments chosen for the story [R S23, S25]; acoustic instruments carry the music, no drum kit [R M2, S1] ("The shared core" below).
- **brief.chamber_score.R4** [judge] At least one of the brief's `wrong_feelings` is one of the genre's neighbours below (a lullaby; a toy commercial or twee ad; a sad piano elegy; stock "inspirational" music; the functional mood-playlist piano; the Disney-sugar finale; a period pastiche; a music-box horror). *Source:* [R S6, S8, S9, S10] ("Nearest wrong feelings" below).
- **brief.chamber_score.R5** [guide] Say which musical means will make the feeling move while the theme stays: tempo, density, register, articulation. In this idiom two feelings come from the same notes. *Source:* two feelings from the same notes [R S1]; nostalgia as a mixed emotion [R S5].
- **brief.chamber_score.R6** [guide] Choose `piano` only when the piano alone, close, is most of the record; the blend is the recommendation for a brief that wants both carefree joy and the look back. *Source:* [R S1, S5] ("The strands" below).
- **brief.chamber_score.R7** [guide] Schools are orchestration choices: fewer low instruments for the Japanese bass floor, wood and few instruments for the European sound, a brighter, fuller ensemble for Hollywood. Composers and records are schools, never targets. *Source:* [R M2, S23, S24] ("Schools and idioms" below); standing rule 13.

## Rule room

**Fixed 75% / free 25%.** The shared value ([docs/steps/README.md](../../steps/README.md) "Rule room"); this config gives no reason to fix more.

## Shared rules, configured

| Rule | Value here | Source |
|---|---|---|
| brief.general.R1 (`strand`) | the list of R1; plus `metre` (the shared `brief.metre`: 3/4, 4/4 or 2/4) | genres.json; [R S1, S2] |
| brief.general.R4 (ranges) | R2's pockets | [R S1, S2] |

## The strands

The target feeling of the idiom is nostalgia, which the research describes as a mixed emotion: bittersweet, sadness and wistful joy at once, with mixed emotions reported more than twice as often for nostalgic songs (14.21% against 6.01%) [R S5]. The style has to hold both in one theme.

| Strand | What it is | Carries | Suits | Risks |
|---|---|---|---|---|
| **Whimsical cinematic chamber score** (the childhood-montage idiom) | the small acoustic scores of animation and indie film (the Ghibli, Pixar, Wes Anderson and Jeunet schools); its native subject is childhood, memory and a life passing in a few minutes | **joy and sorrow from the same theme** (tempo, density, the piano left alone); waltz time; small struck and plucked colours; one swell | the montage: little moments, a life speeding past, the ache of the return | the Disney-sugar finale; the toy box as decoration; stock "whimsical" library music |
| **Neo-classical piano with strings** | a close, often felted piano, repeating patterns with shifting layers, strings that swell slowly | intimacy; the present-tense listener remembering; the room and the felt | the adult looking back | the sad piano elegy; the meditative bed that never moves; no carefree joy |
| **Indie-folk / chamber instrumental** | handmade small-instrument music (ukulele, cuatro, harmonium, toy instruments) with a minimalist aesthetic | handmade sound, play, a living room | the carefree, a child's world | the twee advertising sound; the toy commercial |

**The blend is the recommendation** (`strand` `default`): the score as the frame, a neo-classical piano at its centre, indie-folk colours inside it. The score idiom is the only one whose craft is built to turn joy into ache inside one theme (the reference cue carries the wedding and the loss with the same 16-bar theme, in a major key, by tempo, dynamics and texture [R S1]); its whimsical colours are the theme's instruments, not decoration, which keeps it from the toy commercial; the close piano gives the looking back a body in the present; indie-folk alone drifts to the twee ad and has no swell, neo-classical alone drifts to the elegy and has no carefree joy [I]. A brief may lean one way (a waltz montage; a piano piece with whimsical guests).

## The shared core

Every subdivision of the idiom shares these [R M2]:
1. Acoustic instruments, or samples standing in for them, carry the music; synths are colour or sketch, never the lead [R S25].
2. A theme that is passed around and recoloured [R S1].
3. Dynamics are kept: dynamic complexity 5.2-7.5 in every chamber subdivision against 3.6 for pop rock [R M2, S21].
4. The top falls away steeply above 2 kHz: at 4.4-5.3 kHz every chamber set is 12-29 dB under its mids, pop rock 6.4 dB [R M2].
5. Release loudness well under pop: -15 to -20 LUFS medians [R M1], masters made with little limiting [R S15].
6. No drum kit, no backbeat; the pulse lives in bass, chords and plucks [R S1].
7. Space is part of the sound: a real room or a chosen one [R S18].

What changes between subdivisions is the proportion of piano to ensemble, the distance of the microphones and the top end that follows from both [R M2].

## Schools and idioms

Composers and records name craft schools only, never pieces to copy. Measured on the score albums [R M2] (medians over 7-11 albums, middle halves 6-15 dB wide: real, but smaller than the gap between the scores and the piano strand):
- **Hollywood:** the brightest top (1.5-4 dB over the pooled curve at 4-12.5 kHz), a full low end, the loudest (about -15 LUFS); large rooms and the Decca tree with outriggers and spots [R S18]; full live orchestras on the large features [R S25].
- **French and European:** 3-7 dB darker than Hollywood at 6.4-15.5 kHz, about -16 LUFS, the lowest dynamic complexity of the schools (5.9). Transparent writing with few, unusual acoustic instruments, each with room to be heard: harp, flute, clarinet, celesta, vibraphone; a score of wood instruments only (harp, guitars, mandolins, accordions, recorders) for an intimate sound; toy piano, melodica, accordion, harpsichord, mandolin; a single processed harmonium motif [R S23].
- **Japanese, Ghibli-adjacent** (one composer, a school by proxy): about 6 dB less at 32-97 Hz and 1-3 dB less at 97-183 Hz (a lighter bass floor), a top like the European school, the quietest (about -17 LUFS). A minimal mode distinct from the symphonic one; TV anime scored from a "music menu" of self-contained cues written away from picture [R S24].
- **Minimalist-influenced score:** cues built from repeating figures; dark and heavy in the low mids like the piano strand, and quiet (4 albums: thin data) [R M2, S24].
- **Video-game chamber score:** written per level as loops and layers, rebuilt into album tracks afterwards; a heavier sub (+11 dB at 32-97 Hz), the quietest albums (about -19 LUFS); a solo instrument as the game's voice [R M2, S25].
- **Indie-folk / chamber instrumental:** about -20 LUFS, a heavy 32-291 Hz and a top as bright as the scores [R M2].

Timeline [R M2, S26]: score albums grew about 3-4 dB louder in 2005-2010 without losing dynamic complexity (louder by level, not by squashing), as sampled orchestras became finals in TV and games; the felt piano (2011-2019) brought a closer, bottom-heavier, slightly more compressed neo-classical sound (+6 dB at 32-97 Hz, 3.5-4 dB darker at 4-12 kHz, dynamic complexity 6.9 to 6.0) [R S22]; since 2020 hybrid by default (samples for the body, a few live soloists; electronic sketches orchestrated later) [R S25]. Nothing after 2022 is measured.

## Nearest wrong feelings

- **A lullaby:** slow, smooth, rocking, low, made to send someone to sleep; less rhythmic than a play song [R S6]. The target is awake: a waltz felt in one at dance tempo, staccato and playful, the slowness saved for the memory.
- **A toy commercial, the twee ad:** ukulele, whistling, glockenspiel, handclaps and arpeggiated acoustic guitar as the cheerful sound of advertising, cheer for its own sake [R S8]. What separates the target: the whimsical instruments carry the theme and its losses; nothing is cute for its own sake; the colours go quiet when the memory hurts.
- **A sad piano elegy:** solo piano, minor, slow from the first bar, nothing carefree. The target has the joy first and for real; the ache comes from losing pace, not from minor chords (the reference cue is sad in a purely major passage [R S1]).
- **Generic stock "inspirational" music:** four chords, a piano ostinato, strings and a build that could sit under any corporate video, as stock libraries sell it [R S9]. What separates the target: one specific theme, one specific memory (a sound, a game, a place), a swell that arrives once and is earned, a form with a story.
- **The functional mood-playlist piano:** an anonymous slow felt piano made to fill mood playlists, much of it supplied by production-music libraries [R S10]. It has the piano strand's sound without a theme or a story; what separates the target is the same as for the stock bed.
- **Also near:** the Disney-sugar finale (a key lift and a tutti for applause); nostalgia for an era instead of for a person (a period pastiche); a music-box horror (a detuned music box over minor chords reads as creepy, not tender).

## Checks needed

| Check id | What it measures | Value here | Threshold source | Rules |
|---|---|---|---|---|
| `brief.fields` | shared | strand list; `metre` required, one of 3/4, 4/4, 2/4; error | genres.json | R1, R2 |
| `brief.in_genre_range` | shared, with a tempo range per meter | 3/4: 150-180; 4/4, 2/4: 72-104; length 3:00-4:30 (`piano` to 4:45); error | [R S1, S2, M1]; hand-tuned as limits | R2 |
