# Cool jazz: Brief (genre config)

Adds to [docs/steps/brief.md](../../steps/brief.md). All numbers and their provenance: [reference.md](reference.md) "Catalogue measurements".

## Ranges (brief.general.R4 reads these)

| Field | Default strand (modern) | `classic` | Source |
|---|---|---|---|
| `length` | **4:00-6:40**, aim about 4:15-5:30 | 3:05-5:20 | measured middle half: modern 4:04-6:41 (median 5:08, 134 tracks), classic 3:06-5:18 (median 4:08); the aim is hand-tuned inside it (a programmed track needs fewer solo choruses than a band's record) |
| `tempo_proposed` | quarter = **60-240**; medium swing 110-170 by default; ballad 60-90; up-tempo 200 and over | the same | catalogue estimates 126-129 (middle half 108-153, unreliable on swing); 54 cool solos in the Weimar Jazz Database: median 174, middle half 139-226, five under 100. The default band is hand-tuned inside both |
| meter | 4/4; 3/4, 5/4 and others on request or by the track's idea, with the grouping named | the same | [V: Carnegie Hall "Cool Jazz"] |
| `key_proposed` | any; about two fifths of the measured tracks are in minor | the same | measured: 39% modern, 44% classic |

A tempo is not a mark of this genre: neither measurement shows cool jazz slower than the swing combo [R: reference.md, "Reading"]. A brief that makes the track "cool" by slowing it is following the label, not the research.

## Genre fields

| Field | Values | Note |
|---|---|---|
| `strand` | `null` (modern), `classic` | no era named means modern (ORCHESTRATION.md standing rule 20) |
| `ensemble` | 3-9 players: the list of instruments, which are line instruments, and `chordal`: `piano`, `guitar`, `vibraphone` or `none` | a proposal; Palette settles it |
| `lead_mode` | `instrument` (default), `vocal_ready` (no `voice` mode: removed 2026-12-01 with voice work: Spectre makes instrumentals only) | V2 section 9 |
| `given` | a tune the user supplies (parsed, never retyped), or `null` | melody.general.R7; [R: LESSONS.md 021] |

## Nearest wrong feelings for this genre

Material for `wrong_feelings` (brief.general.R7); choose the ones that neighbour the track's feeling:
- **background lounge**: pleasant, nothing at stake (the restraint with nothing under it);
- **cold or academic**: the counterpoint as an exercise;
- **film-noir pastiche**: a muted trumpet over brushes used as a costume;
- **sleepy**: quiet mistaken for slow;
- **hot**: the track turning into a blowing session with a loud last chorus.

Source: [I], from the sources' own descriptions ("subdued", "rhythmic restraint", "concert hall") and LESSONS.md "Each genre has its own trap" [R].

## Rules

- **brief.jazz_cool.R1** [tool] The brief has the genre fields above: `strand` is `null` or `classic`; `ensemble` lists 3 to 9 players, marks the line instruments and gives `chordal`. *Check:* `brief.fields` (the strand), `brief.ensemble` (the size, the line marks, `chordal`). *Source:* three to eight players [V: Carnegie Hall]; the nonet [V: Wikipedia "Birth of the Cool"]; the pianoless group [V: Wikipedia "West Coast jazz"].
- **brief.jazz_cool.R2** [judge] The proposed ensemble can carry two lines over time: at least two line instruments, or one line instrument plus a chordal instrument, besides bass and drums; or the brief says in one sentence why this track has a single voice (a ballad for one horn and rhythm). *Source:* arrangement and counterpoint are the genre's identity [V: the sources in [workflow.md](workflow.md)]; the single-horn quartet "through feel alone" is the caveat [R: producer-workflow.md 8].
- **brief.jazz_cool.R3** [judge] If the prompt asks for something the genre's research places elsewhere (a shout chorus, a fast and loud blowing session, electric instruments, straight eighths and odd-meter ostinati as the whole piece), the brief names the neighbouring genre (`jazz_bigband`, `jazz_swing_combo`, `jazz_contemporary`) and says which side it follows. *Source:* brief.general.R9; V2 2.3 (the split) [R].
- **brief.jazz_cool.R4** [guide] Say what is written and what is improvised in this track, in one line ("a canon for two horns as the intro, one chorus each for alto and trumpet"). It is the decision every later step leans on. *Source:* [workflow.md](workflow.md).
- **brief.jazz_cool.R5** [guide] Describe the dynamic as a ceiling ("never above mezzo-forte until the last eight bars"), not as "quiet". *Source:* "moderate volume" [V: Columbia Jazz Glossary]; [I].
- **brief.jazz_cool.R6** [guide] The length comes from the roadmap: head, the solos, one written section, out head. Do not stretch solos to reach a number. *Source:* [form.md](form.md) R1.

## Rule room

**Fixed 75% / free 25%**, as shared (hand-tuned). Fixed: the ranges, the strand, the ensemble's size, line marks and `chordal`, an ensemble that can carry two lines, the neighbouring genre named where the prompt asks for it. Free: the feeling, the players, the tempo and key proposals inside the ranges. First value; derivation of the shared values: [control-run1-analysis.md](../../v2/control-run1-analysis.md).

## Checks needed

| Check id | What it measures | Default here | Threshold source | Rules |
|---|---|---|---|---|
| `brief.fields` | shared fields, plus `strand` in (`null`, `classic`) | error | this config | R1; brief.general.R1, R2 |
| `brief.ensemble` | `ensemble` with 3-9 players, line instruments marked, `chordal` one of four values | error | this config | R1 |
| `brief.in_genre_range` | `length` 4:00-6:40 (classic 3:05-5:20); `tempo_proposed` 60-240 | error, or a `deviation` entry | measured (reference.md) | brief.general.R4 |
| `ledger.tempo_key_lock` | the brief locks neither; Harmony does | error | V2 2.1 | brief.general.R5 |

## Sources

[V] Carnegie Hall "Cool Jazz"; Columbia Jazz Glossary; Wikipedia "Birth of the Cool", "West Coast jazz". [R] [reference.md](reference.md); docs/v2/producer-workflow.md 8; docs/LESSONS.md; docs/ORCHESTRATION.md standing rule 20.
