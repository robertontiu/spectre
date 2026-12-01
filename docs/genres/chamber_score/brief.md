# Chamber score: Brief (genre config)

Adds to [docs/steps/brief.md](../../steps/brief.md). Read [reference.md](reference.md) "Which style, and why" before choosing a strand.

## Targets

| Item | Value | Source |
|---|---|---|
| `strand` | `default` (the blend), `score` (animation or indie-film score of any school; minimalist or game chamber that is not piano-led), `piano` (felt and neo-classical piano) | `engine/genres.json` `chamberscore.master_by_strand` [R] |
| Meter and tempo, pocket 1 | **3/4, a waltz felt in one: quarter 150-180** (dotted half 50-60); a slow close at about 70-80 | analysed cues (Hooktheory; the AAU thesis) [R: reference.md "Configuration"] |
| Meter and tempo, pocket 2 | **4/4 or 2/4, piano-led: 72-104** | analysed cues [R] |
| Tempo is not constant | rubato and ritardandi at phrase ends; a tempo arc across the form | [R] |
| Length | 3:00-4:30, aim 3:15-4:10 (`piano`: 3:00-4:45, median 3:47) | catalogue: cues of 2:00 and longer 2:52; neo-classical 4:17; indie-folk 3:36; "Married Life" 4:11 [R] |
| Mode | major with borrowed and modal colours; minor is a full option (about 40% of tracks read minor) | catalogue [R] |

The catalogue's tempo estimates (medians 108-114) are unreliable on rubato and triple meter and are not used [R].

## Rules

- **brief.chamber_score.R1** [tool] `strand` is one of `default`, `score`, `piano`; `null` is read as `default`. *Check:* `brief.fields`. *Source:* genres.json [R]. A trailer-hybrid brief belongs to `cinematic_hybrid`.
- **brief.chamber_score.R2** [tool] The brief states the meter, and `tempo_proposed` lies in that meter's pocket (3/4: 150-180; 4/4 or 2/4: 72-104); `length` lies in the strand's range. Otherwise a `deviation` entry. *Check:* `brief.in_genre_range`, with a range per meter. *Source:* analysed reference cues [R: reference.md "Configuration"]; the pockets' edges are those cues' spread, hand-tuned as limits.
- **brief.chamber_score.R3** [judge] `ensemble` names a small family of acoustic instruments chosen for this piece: the narrator (a piano or a named lead), the colour or colours that will also carry the theme, the accompaniment, and whether strings provide a swell. It names no drum kit and no synth as a lead. *Source:* the instrumentarium comes first [V: Reuters 2014, Desplat]; "one family of instruments chosen for the story" [R: reference.md G, row 5]; acoustic instruments carry the music; no drum kit [R: reference.md "The shared core" 1, 6].
- **brief.chamber_score.R4** [judge] At least one of the brief's `wrong_feelings` is one of the genre's neighbours below (a lullaby; a toy commercial or twee ad; a sad piano elegy; stock "inspirational" music; the functional mood-playlist piano; the Disney-sugar finale; a period pastiche; a music-box horror). *Source:* [R: "Nearest wrong feelings" below].
- **brief.chamber_score.R5** [guide] Say which musical means will make the feeling move while the theme stays: tempo, density, register, articulation. In this idiom two feelings come from the same notes. *Source:* [R: form.md "The idiom"]; nostalgia as a mixed emotion (Barrett et al. 2010) [R: reference.md].
- **brief.chamber_score.R6** [guide] Choose `piano` only when the piano alone, close, is most of the record; the blend is the recommendation for a brief that wants both carefree joy and the look back. *Source:* [R: reference.md "Which style, and why"].
- **brief.chamber_score.R7** [guide] Schools are orchestration choices: fewer low instruments for the Japanese bass floor, wood and few instruments for the European sound, a brighter, fuller ensemble for Hollywood. Composers and records are schools, never targets. *Source:* [R: reference.md A, F]; standing rule 13.

## Rule room

**Fixed 75% / free 25%.** The shared value ([docs/steps/README.md](../../steps/README.md) "Rule room"); this config gives no reason to fix more.

## Shared rules, configured

| Rule | Value here | Source |
|---|---|---|
| brief.general.R1 (`strand`) | the list of R1; plus `metre` (the shared `brief.metre`: 3/4, 4/4 or 2/4) | [R] |
| brief.general.R4 (ranges) | R2's pockets | [R] |

## Carried from v1: nearest wrong feelings

### Nearest wrong feelings (and what separates them)
- **A lullaby:** slow, smooth, rocking, low and soothing, made to send someone to sleep. A lullaby is less rhythmic than a play song (Trainor 1996). The target is awake: a waltz felt in one at dance tempo, staccato, playful, with the slowness saved for the memory.
- **A toy commercial / the twee ad:** ukulele, whistling, glockenspiel, handclaps, "arpeggiated acoustic guitar" and "whimsical vocals" as "prerequisites in advertising's obsession with the sound of twee" ([Creative Review, The rise of the twee](https://www.creativereview.co.uk/crblog/the-rise-of-the-twee/)); music that wants us "to be cheerful. But not for cheerfulness's sake", "the worst arranging trend of the 21st century" ([Lawrence Lanahan, Ukuleles and glockenspiels, 2025](https://rearranged.substack.com/p/ukeleles-and-glockenspiels)). What separates it: the whimsical instruments carry the THEME and its losses; nothing is cute for its own sake; the colours go quiet when the memory hurts.
- **A sad piano elegy:** solo piano, minor, slow from the first bar, nothing carefree; the neo-classical bed of grief. The target has the joy first and for real; the ache comes from losing pace, not from minor chords (AAU thesis: sad in a purely major passage).
- **Generic stock "inspirational" music:** four chords, a piano ostinato, strings and a build that could sit under any corporate video; stock libraries sell exactly this ("joyful ukulele, funny whistle", "fun quirky comedy cinematic": [MotionElements](https://www.motionelements.com/stock-music-11002047-my-happy-ukulele), [Shockwave-Sound, happy playful light-hearted](https://Shockwave-Sound.com/browse/genre/happy-playful-light-hearted)). What separates it: one specific theme, one specific memory (a sound, a game, a place), a swell that arrives once and is earned, and a form with a story.
- **The functional mood-playlist piano** (2026-11-25): an anonymous, slow, close felt piano made to fill "Peaceful Piano"-type playlists, much of it supplied by production-music libraries under pseudonyms ([MBW 2017](https://www.musicbusinessworldwide.com/why-spotifys-fake-artists-problem-is-an-epidemic-literally/)). It has the felt strand's sound without a theme or a story; what separates the target is the same as for the stock bed: one theme, one memory, a form that goes somewhere.
- **Also near:** the Disney-sugar finale (a key lift and a tutti for applause); nostalgia for an era instead of for a person (a pastiche of a period style); a music-box horror (a detuned music box and minor chords read as creepy, not tender).

## Checks needed

| Check id | What it measures | Value here | Threshold source | Rules |
|---|---|---|---|---|
| `brief.fields` | shared | strand list; `metre` required, one of 3/4, 4/4, 2/4; error | [R] | R1, R2 |
| `brief.in_genre_range` | shared, with a tempo range per meter | 3/4: 150-180; 4/4, 2/4: 72-104; length 3:00-4:30 (`piano` to 4:45); error | analysed cues [R]; hand-tuned as limits | R2 |
