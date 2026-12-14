# game_loop: Brief

Genre config for [docs/steps/brief.md](../../steps/brief.md). Read that doc whole first; this file holds only what the genre adds. Source ids resolve in [README.md](README.md).

## What the genre is, for a brief

Background music that plays in a loop under a game: a match, a map, exploration. It is heard many times, under sound effects, and it is one member of a family of cues that share its tempo, key and material. The configured strand, `folk_orchestral`, is the sound of fantasy strategy and role-playing games: plucked and hammered strings in an ostinato, a sparse wooden flute, frame drums and a soft low drum, low strings, a wordless choir pad.

**Wrong feelings that sit next to it** (candidates for `wrong_feelings`):
- a trailer: building to a climax, announcing itself;
- wallpaper: so static that the loop is felt as a loop;
- a pub tune: a melody that never stops and is charming exactly once;
- a battle cue: urgency the game has not asked for;
- a lullaby: no pulse, so a turn feels like waiting.

## Ranges the brief must stay inside

`brief.in_genre_range` reads these. Outside them the brief needs a `deviation` entry (brief.general.R4).

| Field | Range | Source |
|---|---|---|
| `length` (one cycle of the loop) | **4:00-6:00**, aim 4:40-5:20 | a loop heard more than 3-5 times in a session repels, and contrast is hard in a short one [V S4]; rotation tracks of strategy games run 3:34-4:07 [R M2]; the bounds are hand-tuned |
| `tempo_proposed` | **76-112**, centre about 92 | 282 strategy soundtrack tracks: median 92, middle half 78-112 [R M2]; the 76 edge is hand-tuned |
| `metre` | 4/4 (6/8 or 3/4 with a deviation) | [R M2 reference list; I] |
| `key_proposed` | a mode on one tonic for the whole loop | 66% of the strategy set is minor [R M2]; one tonic so other cues can share it (README "Adaptive music") [I] |
| `ensemble` | four layers: pulse, bed, drums, melody ([palette.md](palette.md)) | README "Adaptive music"; hand-tuned |

**Tempo and the bar line.** The loop is cut on bar lines and other cues join it on them. At 80, 90, 96 and 100 bpm a 4/4 bar is a whole number of samples at 44.1 and at 48 kHz (96 bpm: a bar is 2.5 s); at 92 it is not, and the tool rounds each bar line by up to half a sample [R M5]. The rounding is inaudible and does not drift, so this is a preference, not a range.

**Length in bars.** State the length as bars at the proposed tempo, on a multiple of 8: 112 bars are 4:40 at 96 bpm, 4:52 at 92, 4:59 at 90; 120 bars are 5:00 at 96.

## The strand

`strand` is `folk_orchestral`, or `null`, which reads as it. `ambient`, `electronic` and `retro` are outlined in the README and are not configured: a prompt that needs one goes back to the orchestrator for research first.

## What the brief writes into `constraints`

One line each, in these words, so later steps can read them:
- `loop: seamless` (always).
- `intro: none | one_shot` (a one-shot intro is a separate section before the loop point; default `none`).
- `layers: pulse, bed, drums, melody` (or the subset the prompt asks for).
- `family: tempo <bpm>, tonic <note>, motif shared` (what later cues will share).
- `sfx_room: yes` (the music plays under effects; Mix and Master read it).

## Lead mode

`instrument`. The lead is a sparse wooden flute, and it is a layer the game can drop. There is no `vocal_ready` use for a loop.

## Rules

- **brief.game_loop.R1** [tool] `strand` is `folk_orchestral` or `null`. *Check:* `brief.fields`. *Source:* README "Strands": one strand is configured.
- **brief.game_loop.R2** [tool] `tempo_proposed` lies in 76-112 and `length` in 4:00-6:00, or the brief carries a `deviation`. *Check:* `brief.in_genre_range`. *Source:* [R M2]; [V S4]; the bounds are hand-tuned.
- **brief.game_loop.R3** [judge] `constraints` holds the `loop`, `intro`, `layers`, `family` and `sfx_room` lines, and `length` is also stated in bars at the proposed tempo, a multiple of 8. *Source:* README "Adaptive music", "Loop craft"; the line format is a proposal.
- **brief.game_loop.R4** [guide] Where the prompt gives a tempo, key, length or instrument list, say for each whether it lies inside this file's ranges and what the brief proposes; keep a prompt value that is inside the range unless the README gives a reason to move it (shared brief.general.R9 is the floor for a real conflict). *Source:* AGENTS.md rule 9.
- **brief.game_loop.R5** [judge] The brief names no climax and no ending: `feeling` and the references describe a state that can last, and nothing in the brief asks for a build, a peak or a final cadence. *Source:* the shared core 1 and 2 [B S2; V S4].
- **brief.game_loop.R6** [guide] Describe the feeling as a place and a pace: what the player is doing (thinking, waiting, moving), how fast the game's own rhythm is, what the world sounds like. *Source:* [I].
- **brief.game_loop.R7** [guide] Prefer 80, 90, 96 or 100 bpm when the feeling allows it; say so as a proposal, with the prompt's own tempo named. *Source:* [R M5]; a preference.
- **brief.game_loop.R8** [guide] Name what the fight cue would change (the mode over the same tonic, the drums layer, the motif's rhythm), in one line, so the material is written with room for it. *Source:* README "Adaptive music" [I].

## Rule room

**Fixed 75% / free 25%.** The shared value. Fixed: the ranges, the strand, the constraint lines, no climax. Free: the feeling, the wrong feelings, the tempo and key inside the ranges, the bar count.

## Shared rules, configured

| Rule | This genre's value | Source |
|---|---|---|
| brief.general.R1 | `strand` values: `folk_orchestral`, `null` | above |
| brief.general.R4 | tempo 76-112; length 4:00-6:00 | [R M2]; [V S4]; bounds hand-tuned |

## Checks needed

| Check id | What it measures | Value here | Threshold source | Rules |
|---|---|---|---|---|
| `brief.fields` | strand value | error | README "Strands" | R1 |
| `brief.in_genre_range` | tempo and length | 76-112; 4:00-6:00; error | measured and sourced; bounds hand-tuned | R2 |
