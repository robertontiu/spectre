# Pop rock: Brief (genre config)

Adds to [docs/steps/brief.md](../../steps/brief.md). Evidence: [reference.md](reference.md) "Configuration", "Eras, strands and the bleeding edge" A-E, G, H.

## Ranges the brief is checked against

| Strand (`strand`) | Tempo | Length | Master `--strand` | Source |
|---|---|---|---|---|
| `arena` (arena / radio pop rock; the default when none is named) | **95-135**, typically 115-130; catalogue median 115-122 in every period 1995-2021 | **3:00-4:00**, typically 3:15-3:30; medians 3:25-3:41 (2010-2025) | `current` | catalogue, reference.md B; Moelants via Dahl et al. |
| `punk` (pop-punk, emo; 2000s post-grunge) | **123-185**: catalogue median about 150 (123-173); the double-time "skate" beat about 165-185 | 2:35-3:55; median 3:08 in 2024-25 | `punk` | reference.md B, E |
| `indie` | not measured separately; use `arena`'s | median 3:20 in 2024-25 (2:56-4:01) | `current` | reference.md B |
| `altpop` (alt-pop / bedroom crossover) | song tempos; not measured | short; not measured | `altpop` | reference.md E |
| `folkpop` ("stomp clap hey") | builds from slow and sparse to an upbeat rhythm; not measured | as `arena` | `current` | reference.md E |
| `ballad` (soft rock, the builder) | far slower: one example at 68 bpm; use 60-100 and mark it hand-tuned | longer intros allowed; as `arena` | `current` | reference.md E |

`period` (optional): `1990s`, `2000s`, `2010s`, `2020s`, `newest`. The period sets production and loudness, not the tonal target ([master.md](master.md)). The wider 100-150 tempo range of the v1 brief is unsourced; the table above uses the measured middle half instead.

**Key:** free. The lead's best register decides; the bass's low notes should not fall on a band border with the kick (session 008: A1 and B1 at 55 and 62 Hz against the kick) [R: reference.md "What session 008 learned"].

## Rules

- **brief.pop_rock.R1** [tool] `strand` is one of the six values; `tempo_proposed` and `length` lie in its row or the brief carries a `deviation` entry. *Check:* `brief.in_genre_range`. *Source:* table above [R].
- **brief.pop_rock.R2** [judge] The brief says how the song moves: where it starts (how small), where the lift is, and whether the lift holds or falls back; not only what it feels. *Source:* "Listen to how they *move*"; dynamics as the main tool [R: reference.md "The references", "Song form, and dynamics as the main tool"].
- **brief.pop_rock.R3** [judge] The brief names what carries the sung melody: in `instrument` mode the lead instrument (and whether a second one answers it late in the song); in `vocal_ready` mode the voice range the guide is written for; in `voice` mode the voice and the words' language. *Source:* "A pop rock song without a singer still needs the sung melody" [R: reference.md "The 'vocal' role"]; V2 section 9.
- **brief.pop_rock.R4** [guide] (retired 2026-12-01: anti-repetition paused by the owner, ORCHESTRATION.md standing rule 22) Name one habit this track leaves: the previous pop rock tracks were 122 and 136 bpm, E and A major; the second differed from the first on purpose (faster, major, on top of the beat, ends on I). *Source:* [R: LESSONS.md sessions 008, 009].
- **brief.pop_rock.R5** [guide] For a subject with several feelings, look for one constant mechanism (a rhythmic cell, a figure) that every section can colour, and place each feeling in time, not only in timbre. *Source:* [R: LESSONS.md "Many feelings need one constant mechanism (009)", "Put each feeling in time (009)"].
- **brief.pop_rock.R6** [guide] "Getting through" subjects: company, not victory; keep one trace of the dark to the end. The worked example and its nearest wrong feelings (toxic positivity, wallowing, teen-angst rage, a clean victory) are in reference.md "Getting through depression". *Source:* [R: reference.md; LESSONS.md "Company, not victory (008)"].
- **brief.pop_rock.R7** [guide] A brief for the newest sound reads reference.md G and names its strand first; "streaming era" does not mean a quiet master. *Source:* [R: reference.md F, G].

## Rule room

**Fixed 75% / free 25%**, as shared (hand-tuned). First value; derivation of the shared values: [control-run1-analysis.md](../../v2/control-run1-analysis.md).

## Checks needed

| Check id | What it measures | Default here | Threshold source | Rules |
|---|---|---|---|---|
| `brief.in_genre_range` | tempo and length against the strand's row | table above; error | catalogue via reference.md; ballad row hand-tuned | R1; brief.general.R4 |
