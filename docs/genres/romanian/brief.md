# Romanian folk for trap: Brief (genre config)

Adds to [docs/steps/brief.md](../../steps/brief.md). Evidence labels as in [docs/steps/README.md](../../steps/README.md): [V] verified in this research session (2026-11-30), [R] sourced or measured in this repository, [I] inference, hand-tuned. "reference.md" is the v1 research, carried whole: open the section a rule names.

## What a brief in this genre settles

- **The subdivision.** Romanian folk music is not one sound. It varies by a **region** (nine: central Transylvania, southern Transylvania, Maramureș and Oaș, Crișana and Bihor, Banat, Moldavia and Bukovina, Muntenia, Oltenia, Dobrogea) and a **scene** (eight: peasant / pastoral, village taraf, urban lăutărească, folk orchestra and muzică populară, fanfare, today's wedding band, manele, contemporary fusion) [R: reference.md "The two dimensions", "Regions", "Scenes and eras"]. A brief that names neither takes the current practice, item 1 of reference.md "Current practice (2023-2026)": folk material over a current beat, with traditional instruments as the foundation. "Contemporary Romanian folk" can mean four different things (items 1-4 there: folk over hip hop, trapmanele, folklore electronica, folk-punk with brass); the brief says which.
- **The strand:** `folk_trap` (default), `fusion`, `trapmanele`; and, for master settings only, the band and acoustic scenes `wedding_band`, `taraf`, `acoustic_unmeasured`, `urban_period` ([master.md](master.md)). A brief for a Moldavian brass band belongs to the genre `fanfare` ([../fanfare/README.md](../fanfare/README.md)), and one for a Transylvanian village string band (violin, contră, bass) to the genre `transylvania_strings` ([../transylvania_strings/README.md](../transylvania_strings/README.md)), not to a strand here. The strand decides the master target and whether the 808 leads; `folk_trap` is the configuration of session 004 "Tura" (144 bpm half-time, E "Romanian minor", 2:43, -10.5 LUFS, `--genre hiphop`).
- **The folk side's own drift.** Next to the feeling's neighbours, a folk-fusion brief names the folk drifts it must stay out of: celebration and dance (the sârba's joy, a wedding band), nostalgia or pastoral longing (the doina's sorrow without the drive), tourist folklore (the postcard). For a hard subject also rage (too hot) and menace (too cold) [R: reference.md "For the hustle (session 004)"; LESSONS.md "Each genre has its own trap", session 004].
- **The lead.** `lead_mode` is `instrument` unless the prompt asks otherwise (V2 section 9). The default lead is the folk violin (the lead voice of Romanian music almost everywhere); pipe, nai, clarinet, taragot, saxophone or trumpet by region and scene [R: reference.md "The shared core", Lead over a pulse]. The v1 research of this genre is written around voices; how its vocal forms move onto instruments is in [performance.md](performance.md) "Lead modes".
- **Tempo and length, proposed:** 130-160 bpm written, felt in half time (65-80); 2:30-3:30. Melody, the first musical step of this genre's workflow, locks tempo and key ([workflow.md](workflow.md)).

## Rules

- **brief.romanian.R1** [tool] `tempo_proposed` lies in 130-160 bpm (written; half-time feel) and `length` in 2:30-3:30, or the brief carries a `deviation` entry with the reason (a free-rhythm or acoustic strand, a dance tempo the prompt names). *Check:* `brief.in_genre_range`. *Source:* trap tempo 130-160 with a half-time feel, length 2:30-3:30 [R: engine/genres.json `trap`, `hiphop` (Mixgraph; Billboard; Chartmetric); CRAFT.md 2, 6]; sessions 004-006 ran 136-144 bpm and 2:43-3:01 [R: LESSONS.md]; trap "tempos ranging from 130 to 200 BPM", 140 as the worked example [V: Native Instruments].
- **brief.romanian.R2** [tool] `strand` is one of this genre's strands or `null` (then `folk_trap`). *Check:* `brief.fields`. *Source:* [master.md](master.md) strand table [R].
- **brief.romanian.R3** [judge] The brief names the folk material's place: its region and its scene, in `references` or `constraints`; or it states that the prompt names none and that the current-practice default is taken. A brief that only says "Romanian folk" fails. *Source:* "a brief names its region and its scene" [R: reference.md "The two dimensions", "Regions", "Scenes and eras"]; PRODUCTION.md section 5, item 10 [R].
- **brief.romanian.R4** [judge] `wrong_feelings` contains at least one drift of the folk side (from the list above or one the brief argues for), next to the neighbours of the feeling itself. *Source:* [R: reference.md "For the hustle (session 004)"; LESSONS.md "Each genre has its own trap", session 004]; "a warning against postcard use: the folk elements must carry the feeling, not decorate it" [R: LESSONS.md "Folk-fusion genres need three things"].
- **brief.romanian.R5** [judge] Political and symbolic neutrality holds: the brief says what the folk material stands for in this track and uses no nationalist imagery (folk dress and instruments as party symbols, as in the 2024-25 elections) unless that is the prompt's stated subject. If the national anthem is quoted, `constraints` carries the rules of [anthem.md](anthem.md) "What this means for a track": fragments only, no new words on its melody, the damage reads as done *to* the country and never as mockery, the melody credited to Anton Pann, and no Lotte V voice. *Source:* [R: reference.md "Current practice" item 8 (Balkan Insight 2025); anthem.md (Law 75/1994, HG 1157/2001); voice/VOICES.md licence table].
- **brief.romanian.R6** [guide] Name the lead instrument and the direction of its articulation with the feeling: the same instrument tells opposite stories (a fiddle that dances like a wedding band, or with the bow dug in reads as work). *Source:* [R: LESSONS.md "The same instrument can tell opposite stories (004)"].
- **brief.romanian.R7** [guide] Look for the culture's own rhythm before the melody: the hustle's "carrying weight" came from an asymmetric folk metre folded into the trap grid as a limp in hats, cobza and drum. *Source:* [R: LESSONS.md "A folk rhythm can carry the theme (004)"].
- **brief.romanian.R8** [guide] Write the brief so that the folk material is the foundation of the track and never decoration: say which folk element carries the hook. *Source:* [R: reference.md, the modern reference section]; the producers of this field start from the folk material [V: workflow.md sources].
- **brief.romanian.R9** [guide] An ending that returns to where the track began can say more than a victory lap (session 004 ended "five in the morning again"). *Source:* [R: LESSONS.md session 004].
- **brief.romanian.R10** [guide] A word in the prompt with no established Romanian musical meaning ("rece", cold, in session 010) is recorded as an interpretation, not as a sourced term. *Source:* [R: LESSONS.md session 010].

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

- [R] docs/ROMANIAN.md, carried whole in [reference.md](reference.md); docs/LESSONS.md "Across genres" and sessions 004-006; engine/genres.json `trap`, `hiphop`; docs/CRAFT.md 2, 6; docs/voice/VOICES.md (licence table).
- [V] Native Instruments, "How to make a trap beat": https://www.native-instruments.com/blogs/blog/how-to-make-a-trap-beat (tempo range; the step order).
