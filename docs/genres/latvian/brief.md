# Latvian folk for trap: Brief (genre config)

Adds to [docs/steps/brief.md](../../steps/brief.md). Evidence labels as in [docs/steps/README.md](../../steps/README.md): [V] verified in this research session (2026-11-30), [R] sourced or measured in this repository, [I] inference, hand-tuned. "reference.md" is the v1 research, carried whole: open the section a rule names.

## What a brief in this genre settles

- **The subdivision.** Latvian folk music is not one sound. It varies by a **region** (south and south-west Kurzeme with the Suiti: drone; north and north-east Latgale: drone plus the high "half part"; Latgale and Augšzeme / Sēlija in the south-east: thirds and homophony; Vidzeme and northern Kurzeme: the later lyrical and choral layer; Zemgale: thin data) and a **style** (recited: text over melody, narrow range, a soloist plus a group repeat and drone; or sung: mostly solo, a range that can exceed an octave) [R: reference.md "The dimensions", "Per region" (Muktupāvels 1998; Boiko 2025; Beitāne 2016)]. A brief that names neither takes the current practice (reference.md "Current practice (2023-2026)"): a regional texture named and kept recognisable in front of pop and electronic production.
- **The strand:** `folk_trap` (default); and, for master settings only, `folkpop_band` ([master.md](master.md)). The strand decides the master target and whether the 808 leads; `folk_trap` is the configuration of session 006 "Līdz rītam" (136 bpm half-time with a triplet sway, G Dorian, 2:52, -10.5 LUFS, `--genre hiphop`).
- **The folk side's own drift.** Next to the feeling's neighbours, a folk-fusion brief names the folk drifts it must stay out of: a triumphal anthem, a pastoral idyll ("blonde maidens dreamily strumming the kokle" is the cliché), a jig, a soldier's two-step, a cosy sing-along. For a revolution subject also rebellion as a hot street fight, rage and war [R: reference.md "Revolution: the Singing Revolution"; LESSONS.md session 006 (a jig, a marching kick and a pastoral kokle arpeggio were caught and fixed)].
- **The lead.** `lead_mode` is `instrument` unless the prompt asks otherwise (V2 section 9). The default lead is the kokle (struck and strummed), the stabule (pipe) or the dūdas (bagpipe); violin or ģīga where the brief asks [R: reference.md "Instruments", "The shared core" (the kokle as the emblem)]. The v1 research of this genre is written around voices; how its vocal forms move onto instruments is in [performance.md](performance.md) "Lead modes".
- **Tempo and length, proposed:** 130-160 bpm written, felt in half time (65-80); 2:30-3:30. Melody, the first musical step of this genre's workflow, locks tempo and key ([workflow.md](workflow.md)).

## Rules

- **brief.latvian.R1** [tool] `tempo_proposed` lies in 130-160 bpm (written; half-time feel) and `length` in 2:30-3:30, or the brief carries a `deviation` entry with the reason (a free-rhythm or acoustic strand, a dance tempo the prompt names). *Check:* `brief.in_genre_range`. *Source:* trap tempo 130-160 with a half-time feel, length 2:30-3:30 [R: engine/genres.json `trap`, `hiphop` (Mixgraph; Billboard; Chartmetric); CRAFT.md 2, 6]; sessions 004-006 ran 136-144 bpm and 2:43-3:01 [R: LESSONS.md]; trap "tempos ranging from 130 to 200 BPM", 140 as the worked example [V: Native Instruments].
- **brief.latvian.R2** [tool] `strand` is one of this genre's strands or `null` (then `folk_trap`). *Check:* `brief.fields`. *Source:* [master.md](master.md) strand table [R].
- **brief.latvian.R3** [judge] The brief names the folk material's place: its region and its style (recited or sung), in `references` or `constraints`; or it states that the prompt names none and that the current-practice default is taken. A brief that only says "Latvian folk" fails. *Source:* "a brief names its region and its scene" [R: reference.md "The dimensions", "Per region" (Muktupāvels 1998; Boiko 2025; Beitāne 2016)]; PRODUCTION.md section 5, item 10 [R].
- **brief.latvian.R4** [judge] `wrong_feelings` contains at least one drift of the folk side (from the list above or one the brief argues for), next to the neighbours of the feeling itself. *Source:* [R: reference.md "Revolution: the Singing Revolution"; LESSONS.md session 006 (a jig, a marching kick and a pastoral kokle arpeggio were caught and fixed)]; "a warning against postcard use: the folk elements must carry the feeling, not decorate it" [R: LESSONS.md "Folk-fusion genres need three things"].
- **brief.latvian.R5** [judge] Political neutrality holds: a "revolution" in Latvian terms is the Singing Revolution's kind (the many against the machine, unarmed voices that refuse to stop, a chain of people that grows); the brief names no enemy nation or party as its target, uses no nationalist triumph, and adds no political stance the prompt did not state. If the track has a political subject, `constraints` records that no Lotte V voice (`hanami*`, `leona*`) may sing words in it. *Source:* [R: reference.md "Revolution: the Singing Revolution", "Missing for this tradition" (the Lotte V voices forbid political use); voice/VOICES.md licence table].
- **brief.latvian.R6** [guide] Name the lead instrument and the direction of its articulation with the feeling: the same instrument tells opposite stories (a fiddle that dances like a wedding band, or with the bow dug in reads as work). *Source:* [R: LESSONS.md "The same instrument can tell opposite stories (004)"].
- **brief.latvian.R7** [guide] Look for the culture's singing form, not only its scales and instruments: the Suiti call, repeat and drone carried session 006's subject on its own, as a chain that grows each hook. Revolution does not have to be an attack: framed as endurance it gave a patient arc with no triumph, and the cold (wind, a dark register) kept the communal sound from turning cosy. *Source:* [R: LESSONS.md "A folk song form can be the hook (006)", "Revolution doesn't have to be an attack (006)"].
- **brief.latvian.R8** [guide] Write the brief so that the folk material is the foundation of the track and never decoration: say which folk element carries the hook. *Source:* [R: reference.md, the modern reference section]; the producers of this field start from the folk material [V: workflow.md sources].
- **brief.latvian.R9** [guide] Decide early whether the rhythm is a crowd or an army: triplets sway, straight eighths and quarters march. *Source:* [R: LESSONS.md "Triplets sway, straight 8ths and quarters march (006)"].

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

- [R] docs/LATVIAN.md, carried whole in [reference.md](reference.md); docs/LESSONS.md "Across genres" and sessions 004-006; engine/genres.json `trap`, `hiphop`; docs/CRAFT.md 2, 6; docs/voice/VOICES.md (licence table).
- [V] Native Instruments, "How to make a trap beat": https://www.native-instruments.com/blogs/blog/how-to-make-a-trap-beat (tempo range; the step order).
