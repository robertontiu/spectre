# Pop rock: Brief (genre config)

Adds to [docs/steps/brief.md](../../steps/brief.md). Source ids ([S3], [M1]) resolve in the genre's README; tags as in docs/steps/README.md.

## Ranges the brief is checked against

| Strand (`strand`) | Tempo | Length | Master `--strand` | Source |
|---|---|---|---|---|
| `arena` (arena / radio pop rock; the default when none is named) | **95-135**, typically 115-130; catalogue median 115-122 in every period 1995-2021 | **3:00-4:00**, typically 3:15-3:30; medians 3:25-3:41 (2010-2025) | `current` | [R M1]; [R S4] |
| `punk` (pop-punk, emo; 2000s post-grunge) | **123-185**: catalogue median about 150 (123-173); the double-time "skate" beat about 165-185 | 2:35-3:55; median 3:08 in 2024-25 | `punk` | [R M1]; [R S36] |
| `indie` | not measured separately; use `arena`'s | median 3:20 in 2024-25 (2:56-4:01) | `current` | [R M1] |
| `altpop` (alt-pop / bedroom crossover) | song tempos; not measured | short; not measured | `altpop` | [R S37] |
| `folkpop` ("stomp clap hey") | builds from slow and sparse to an upbeat rhythm; not measured | as `arena` | `current` | [R S35] |
| `ballad` (soft rock, the builder) | far slower: one example at 68 bpm; use 60-100 | longer intros allowed; as `arena` | `current` | hand-tuned |

Western popular music clusters at 115-127 bpm [R S4]; a quarter of pop rock songs sit under about 96 bpm [R M1]. A wider 100-150 range has no source and is not used.

`period` (optional): `1990s`, `2000s`, `2010s`, `2020s`, `newest`. The period sets production and loudness, not the tonal target ([master.md](master.md)): the measured differences are between strands, not periods [R M1].

**The strands as craft schools** (named to learn how songs move, never as tracks to match, brief.general.R8): `arena`: Kelly Clarkson's rock singles, The Killers, Snow Patrol, Coldplay, Imagine Dragons, Paramore's big singles, Foo Fighters, Jimmy Eat World; `punk`: Blink-182, Green Day, Fall Out Boy, Paramore, My Chemical Romance, the 2020s revival; `indie`: The Strokes, Arctic Monkeys, The 1975, Wolf Alice, Fontaines D.C. (UK-led; in 2024-26 analogue and band-in-a-room); `altpop`: Clairo, Phoebe Bridgers, Gracie Abrams, Billie Eilish's guitar songs, Hozier (solo artists on the rock charts, very dense masters); `folkpop`: Mumford & Sons, The Lumineers, Noah Kahan; `ballad`: the piano or acoustic ballad side of every strand ("Fix You", "Everybody Hurts") [R S34, S35, S36, S37].

**Key:** free. The lead's best register decides; the bass's low notes should not fall on a band border with the kick (A1 and B1 at 55 and 62 Hz against a kick head at 56-63 Hz made a spike no notch could fix) [R M3].

## Rules

- **brief.pop_rock.R1** [tool] `strand` is one of the six values; `tempo_proposed` and `length` lie in its row or the brief carries a `deviation` entry. *Check:* `brief.in_genre_range`. *Source:* table above.
- **brief.pop_rock.R2** [judge] The brief says how the song moves: where it starts (how small), where the lift is, and whether the lift holds or falls back; not only what it feels. *Source:* dynamics between sections are the genre's main tool [R S1].
- **brief.pop_rock.R3** [judge] The brief names what carries the sung melody: in `instrument` mode the lead instrument (and whether a second one answers it late in the song); in `vocal_ready` mode the voice range the guide is written for. *Source:* a pop rock song without a singer still needs the sung melody [I]; V2 section 9.
- **brief.pop_rock.R4** [guide] (retired 2026-12-01: anti-repetition paused by the owner, ORCHESTRATION.md standing rule 22) Name one habit this track leaves: the previous pop rock tracks were 122 and 136 bpm, E and A major; the second differed from the first on purpose (faster, major, on top of the beat, ends on I). *Source:* [R M3, M4].
- **brief.pop_rock.R5** [guide] For a subject with several feelings, look for one constant mechanism (a rhythmic cell, a figure) that every section can colour, and place each feeling in time (where it sits against the beat, how long it lasts), not only in timbre. *Source:* [R M4].
- **brief.pop_rock.R6** [guide] "Getting through" subjects (one worked example, not a default): the arc starts inside the weight (a slow, close opening: "Fix You" opens on an organ drone at 68 bpm, the drums enter like a heartbeat returning, then a guitar breaks through into a communal sound); the relapse belongs in the arc (the second verse goes back down); company is the cure, not victory (the lift is people around you); keep one trace of the dark to the end (the verse figure returning with the band behind it). Its nearest wrong feelings: **toxic positivity** (relentless major, stomp-clap and gang chants, a key change for its own sake, full energy from bar 1); **wallowing** (no lift, or a lift that collapses every time); **teen-angst rage** (fast palm-muted fury, everything distorted); **a clean victory** (a final chorus that resolves everything to I with a big rock ending and no trace of the struggle). *Source:* [R S44]; [R M3].
- **brief.pop_rock.R7** [guide] A brief for the newest sound (2024-26) names its strand first, then aims at: programmed drums with a played feel on top, or a played room kit; short form (about 3:00-3:35, intro 5-14 s, first chorus by about 0:45); tempo allowed to move between sections; grit as texture (saturation on drums and lead); warm, lightly processed guitars; a guitar solo or hook as the break; tape and vintage colour; for `punk`, the double-time skate beat at 165-185 bpm; a dense master that still moves between sections. "Streaming era" does not mean a quiet master: on normalised playback a -8 master plays at -14 like a -12 one, so loudness now buys density, not level. *Source:* [R S30, S31, S32, S33, S7, S9]; [R M1].

## Rule room

**Fixed 75% / free 25%**, as shared (hand-tuned).

## Checks needed

| Check id | What it measures | Default here | Threshold source | Rules |
|---|---|---|---|---|
| `brief.in_genre_range` | tempo and length against the strand's row | table above; error | [R M1]; ballad row hand-tuned | R1; brief.general.R4 |
