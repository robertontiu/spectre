# Ukrainian folk for trap: Brief (genre config)

Adds to [docs/steps/brief.md](../../steps/brief.md). Evidence labels as in [docs/steps/README.md](../../steps/README.md): [V] verified in this research session (2026-11-30), [R] sourced or measured in this repository, [I] inference, hand-tuned. "reference.md" is the v1 research, carried whole: open the section a rule names.

## What a brief in this genre settles

- **The subdivision.** Ukrainian folk music is not one sound. It varies by a **region** (song-dialect zone: Polissia; Middle Dnipro and Poltava; the left bank and Slobozhanshchyna; the steppe south and Cossack song; Podillia; the Carpathians with Hutsuls, Boykos and Lemkos; or the kobzar and lirnyk stratum, which is a guild tradition and not a region) and a **genre layer** (early: calendar and wedding songs, narrow, unison, heterophony or drone; later: lyrical songs, wider, bass plus a solo upper voice) [R: reference.md "The dimensions", "Per region" (Skazhenyk & Di Virgilio 2024; Grove)]. A brief that names neither takes the current practice (reference.md "Current practice (2023-2026)"): the electro-folk row, a regional source song named and kept recognisable over an electronic frame. "A Polissian spring song and a Polissian lyric song are different sounds": name the layer with the region.
- **The strand:** `folk_trap` (default; electro-folk included); and, for master settings only, `ethno_acoustic` ([master.md](master.md)). The strand decides the master target and whether the 808 leads; `folk_trap` is the configuration of session 005 (140 bpm half-time, E Ukrainian Dorian, 3:01, -10.5 LUFS, `--genre hiphop`).
- **The folk side's own drift.** Next to the feeling's neighbours, a folk-fusion brief names the folk drifts it must stay out of: a battle anthem or martial pride (Cossack and march imagery, hopak leaps at high tempo, battle horns, triumphant brass), triumph, pure sadness or a passive lament, war-film spectacle, tourist folklore (a generic "Slavic" mood) [R: reference.md "For the anti-war statement (session 005)", "Rhythms" (hopak); LESSONS.md "Each genre has its own trap"].
- **The lead.** `lead_mode` is `instrument` unless the prompt asks otherwise (V2 section 9). The default lead is the sopilka (duct flute) or the skrypka (violin); bandura, tsymbaly, lira or trembita by region and stratum [R: reference.md "Instruments", "Current practice" (a pipe hook; bandura and tsymbaly as rhythm)]. The v1 research of this genre is written around voices; how its vocal forms move onto instruments is in [performance.md](performance.md) "Lead modes".
- **Tempo and length, proposed:** 130-160 bpm written, felt in half time (65-80); 2:30-3:30. Melody, the first musical step of this genre's workflow, locks tempo and key ([workflow.md](workflow.md)).

## Rules

- **brief.ukrainian.R1** [tool] `tempo_proposed` lies in 130-160 bpm (written; half-time feel) and `length` in 2:30-3:30, or the brief carries a `deviation` entry with the reason (a free-rhythm or acoustic strand, a dance tempo the prompt names). *Check:* `brief.in_genre_range`. *Source:* trap tempo 130-160 with a half-time feel, length 2:30-3:30 [R: engine/genres.json `trap`, `hiphop` (Mixgraph; Billboard; Chartmetric); CRAFT.md 2, 6]; sessions 004-006 ran 136-144 bpm and 2:43-3:01 [R: LESSONS.md]; trap "tempos ranging from 130 to 200 BPM", 140 as the worked example [V: Native Instruments].
- **brief.ukrainian.R2** [tool] `strand` is one of this genre's strands or `null` (then `folk_trap`). *Check:* `brief.fields`. *Source:* [master.md](master.md) strand table [R].
- **brief.ukrainian.R3** [judge] The brief names the folk material's place: its region and its genre layer, in `references` or `constraints`; or it states that the prompt names none and that the current-practice default is taken. A brief that only says "Ukrainian folk" fails. *Source:* "a brief names its region and its scene" [R: reference.md "The dimensions", "Per region" (Skazhenyk & Di Virgilio 2024; Grove)]; PRODUCTION.md section 5, item 10 [R].
- **brief.ukrainian.R4** [judge] `wrong_feelings` contains at least one drift of the folk side (from the list above or one the brief argues for), next to the neighbours of the feeling itself. *Source:* [R: reference.md "For the anti-war statement (session 005)", "Rhythms" (hopak); LESSONS.md "Each genre has its own trap"]; "a warning against postcard use: the folk elements must carry the feeling, not decorate it" [R: LESSONS.md "Folk-fusion genres need three things"].
- **brief.ukrainian.R5** [judge] Political neutrality holds: a statement in the brief is about its subject itself (session 005: against war as such) and never rage at a named enemy, party or nation; martial and Cossack imagery is not used to glorify war; the brief adds no political stance the prompt did not state. If the track has a political subject, `constraints` records that no Lotte V voice (`hanami*`, `leona*`) may sing words in it. *Source:* [R: reference.md "For the anti-war statement (session 005)", "Steppe south and Cossack song" (caution row), "Missing for this tradition" (licence flag); voice/VOICES.md licence table].
- **brief.ukrainian.R6** [guide] Name the lead instrument and the direction of its articulation with the feeling: the same instrument tells opposite stories (a fiddle that dances like a wedding band, or with the bow dug in reads as work). *Source:* [R: LESSONS.md "The same instrument can tell opposite stories (004)"].
- **brief.ukrainian.R7** [guide] A statement needs a dramaturgy, not only a mood: two opposing forces, each with its own sound world and its own time feel (session 005: a war machine dead on the grid against people's voices played late), the hook as the title, and the opposing force defeated by subtraction. *Source:* [R: LESSONS.md "A statement needs a dramaturgy (005)", "Two time feels as meaning (005)"].
- **brief.ukrainian.R8** [guide] Write the brief so that the folk material is the foundation of the track and never decoration: say which folk element carries the hook. *Source:* [R: reference.md, the modern reference section]; the producers of this field start from the folk material [V: workflow.md sources].
- **brief.ukrainian.R9** [guide] Check what each rhythm means in the culture, not only whether it bangs: an even stomp on every quarter reads as an army. *Source:* [R: LESSONS.md "Watch for groove that means the wrong thing (005)"].

## Rule room

**Fixed 75% / free 25%**, as shared (hand-tuned). Fixed: the two ranges, the strand, the named subdivision, one folk drift, neutrality. Free: everything about the feeling, the subject, the dramaturgy and the choice of region. No percentage is set (docs/steps/README.md "Open issues" 1). First value; derivation of the shared values: [control-run1-analysis.md](../../v2/control-run1-analysis.md).

## Shared rules, configured

| Shared rule | Value in this genre | Source |
|---|---|---|
| brief.general.R4 | tempo 130-160 bpm; length 2:30-3:30; per strand in [master.md](master.md) (acoustic strands: no tempo range is sourced; a `deviation` entry is expected) | engine/genres.json `trap`, `hiphop` [R] |
| brief.general.R8 | a named source song or dance type ("a vesnianka", "a geampara", "a Suiti recited song") is a description of a kind and passes; a named recording or a living artist's arrangement as the target fails; a traditional tune handed over by the user is `given` | PRODUCTION.md section 3 [R]; reference.md "Timeline and scenes": "sound schools, never songs to copy" [R] |

## Checks needed

| Check id | What it measures | Threshold in this genre | Threshold source | Rules |
|---|---|---|---|---|
| `brief.in_genre_range` | `tempo_proposed` and `length` against the genre's ranges; passes with a matching `deviation` | 130-160 bpm; 2:30-3:30; error | genres.json `trap`, `hiphop` [R] | R1 |
| `brief.fields` | `strand` is one of the genre's or `null` | the strand list of master.md; error | master.md | R2 |

## Sources

- [R] docs/UKRAINIAN.md, carried whole in [reference.md](reference.md); docs/LESSONS.md "Across genres" and sessions 004-006; engine/genres.json `trap`, `hiphop`; docs/CRAFT.md 2, 6; docs/voice/VOICES.md (licence table).
- [V] Native Instruments, "How to make a trap beat": https://www.native-instruments.com/blogs/blog/how-to-make-a-trap-beat (tempo range; the step order).
