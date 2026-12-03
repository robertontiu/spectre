# Latvian folk for trap: Brief (genre config)

Adds to [docs/steps/brief.md](../../steps/brief.md). Tags: [V] verified, [B] book, [R] sourced or measured, [I] inference, hand-tuned (docs/steps/README.md "Evidence labels"); an id such as S3 names the source in the genre README.

## What a brief in this genre settles

- **The subdivision.** Latvian folk music is not one sound. It varies by a **region** (south and south-west Kurzeme with the Suiti: drone; north and north-east Latgale: drone plus the high "half part"; Latgale and Augšzeme / Sēlija in the south-east: thirds and homophony; Vidzeme and northern Kurzeme: the later lyrical and choral layer; Zemgale: thin data) and a **style** (recited: text over melody, narrow range, a soloist plus a group repeat and drone; or sung: mostly solo, a range that can exceed an octave) [R S1]. A brief that names neither takes the current practice (the table below): a regional texture named and kept recognisable in front of pop and electronic production.
- **The strand:** `folk_trap` (default); and, for master settings only, `folkpop_band` ([master.md](master.md)). The strand decides the master target and whether the 808 leads; `folk_trap` is the tested configuration (136 bpm half-time with a triplet sway, G Dorian, 2:52, -10.5 LUFS on the hip hop master).
- **The folk side's own drift.** Next to the feeling's neighbours, a folk-fusion brief names the folk drifts it must stay out of: a triumphal anthem, a pastoral idyll ("blonde maidens dreamily strumming the kokle" is the cliché), a jig, a soldier's two-step, a cosy sing-along. For a revolution subject also rebellion as a hot street fight, rage and war [R S2, S3].
- **The lead.** `lead_mode` is `instrument` unless the prompt asks otherwise (V2 section 9). The default lead is the kokle (struck and strummed), the stabule (pipe) or the dūdas (bagpipe); violin or ģīga where the brief asks [R S4]. The tradition's forms are vocal; how they move onto instruments is in [performance.md](performance.md) "Lead modes".
- **Tempo and length, proposed:** 130-160 bpm written, felt in half time (65-80); 2:30-3:30. Melody, the first musical step of this genre's workflow, locks tempo and key ([workflow.md](workflow.md)).

**Scenes** (sound schools, never songs to copy; a scene and a region combine) [R S5, S6]:

| Scene | Sound | For this genre |
|---|---|---|
| Village tradition (texts from the 17th century; melodies collected 1894-1926; recordings from the 1930s) | the regional textures (palette.md "Regions at a glance"); a cappella, kokle, dūdas, shepherds' horns and pipes; the trīdeksnis and eglīte played by women at weddings and solstice rites; violin from the 19th century; the accordion dominant in dance music in the second half of the 20th | the folk material of every strand |
| The choir nation (from 1873) | singing societies; four-part (SATB) harmonisations of folk songs; the Song Festival, about 20,000 singers every five years | a choral texture: Vidzeme and northern Kurzeme |
| Soviet stage folklore (1940s-1980s) | modernised kokles, hornpipes and box fiddles in soprano-to-bass sizes; kokle ensembles; a state folk-instrument orchestra (1947-1961); the 25-string chromatic concert kokle (1951); uniform costumes | a wrong sound for a village or folk-trap brief |
| The folklore movement (late 1970s-1991) | archaic and authentic forms on stage, unaccompanied and communal; the dūdas reconstructed; the Singing Revolution | the communal sound; the endurance arc (form.md) |
| Post-folklore (1990s-2000s) | "free interpretation" with rock, minimalism and world music; folk metal; massed bagpipes and drums ("etnotranss"); the kokle in jazz, free improvisation and with electronics | bands built around one folk sound source |
| Folk-pop and electronic (2015-2026) | regional styles in front of pop and electronic production; an ensemble playing violin, drums, percussion, mandolin, clarinet and flute; a club-remix afterlife; an instrumental album in Dolby Atmos | the default |

**Current practice** (what a brief for "the newest Latvian folk sound" can mean) [R S7]:

| # | Element | For this genre |
|---|---|---|
| 1 | A regional style named and kept recognisable: Suiti teikšana with its drone, Latgalian thirds with the high half part, the Auleja bolsi | the textures of parts.md, on instruments |
| 2 | An ensemble with distinct roles (caller, repeater, drone, high half part) as the lead | one part per role; the high half part goes to a high, penetrating instrument |
| 3 | The drone as a held vowel ("ē", "ē-o") rather than a synth pad | a wordless `vox2` (vowel changes) or `choir`, as an instrument |
| 4 | The kokle strummed and damped, in Kurzeme (few strings, on the lap) or Latgale (larger) colour | `kokle` (strums with damping; one type only) |
| 5 | Massed bagpipes and big drums ("etnotranss") | the dūdas (one drone); big drums by a declared stand-in; no tree-trunk drum |
| 6 | Violin, mandolin, clarinet and flute colour in a pop band | violin and flute: yes; mandolin and clarinet: missing |
| 7 | Pop production with a club-remix afterlife | the default strand |
| 8 | The trīdeksnis and shaken jingles in the ritual role | the trīdeksnis |
| 9 | Shifting or free metre in the solo sections | free timing as offsets and tempo ramps (performance.md); a 5/8 or 7/8 bar as its own step grid (groove.md) |

What none of these drops, so a "newest" brief still keeps it: a short, repeating modal tune underneath, a named texture of the tradition, and a folk instrument in a foundation role [I].

## Rules

- **brief.latvian.R1** [tool] `tempo_proposed` lies in 130-160 bpm (written; half-time feel) and `length` in 2:30-3:30, or the brief carries a `deviation` entry with the reason (a free-rhythm or acoustic strand, a dance tempo the prompt names). *Check:* `brief.in_genre_range`. *Source:* trap tempo 130-160 with a half-time feel, length 2:30-3:30 [R S8, S9]; [R S10, S11]; trap "tempos ranging from 130 to 200 BPM", 140 as the worked example [V S12].
- **brief.latvian.R2** [tool] `strand` is one of this genre's strands or `null` (then `folk_trap`). *Check:* `brief.fields`. *Source:* [R S13].
- **brief.latvian.R3** [judge] The brief names the folk material's place: its region and its style (recited or sung), in `references` or `constraints`; or it states that the prompt names none and that the current-practice default is taken. A brief that only says "Latvian folk" fails. *Source:* [R S1, S14].
- **brief.latvian.R4** [judge] `wrong_feelings` contains at least one drift of the folk side (from the list above or one the brief argues for), next to the neighbours of the feeling itself. *Source:* [R S2, S3, S15].
- **brief.latvian.R5** [judge] Political neutrality holds: a "revolution" in Latvian terms is the Singing Revolution's kind (the many against the machine, unarmed voices that refuse to stop, a chain of people that grows); the brief names no enemy nation or party as its target, uses no nationalist triumph, and adds no political stance the prompt did not state. *Source:* [R S2].
- **brief.latvian.R6** [guide] Name the lead instrument and the direction of its articulation with the feeling: the same instrument tells opposite stories (a fiddle that dances like a wedding band, or with the bow dug in reads as work). *Source:* [R S16].
- **brief.latvian.R7** [guide] Look for the culture's singing form, not only its scales and instruments: the Suiti call, repeat and drone carried a tested track's subject on its own, as a chain that grows each hook. Revolution does not have to be an attack: framed as endurance it gave a patient arc with no triumph, and the cold (wind, a dark register) kept the communal sound from turning cosy. *Source:* [R S17].
- **brief.latvian.R8** [guide] Write the brief so that the folk material is the foundation of the track and never decoration: say which folk element carries the hook. *Source:* [R S18]; the producers of this field start from the folk material [V S19].
- **brief.latvian.R9** [guide] Decide early whether the rhythm is a crowd or an army: triplets sway, straight eighths and quarters march. *Source:* [R S20].

## Rule room

**Fixed 75% / free 25%**, as shared (hand-tuned). Fixed: the two ranges, the strand, the named subdivision, one folk drift, neutrality. Free: everything about the feeling, the subject, the dramaturgy and the choice of region. No percentage is set (docs/steps/README.md "Open issues" 1).

## Shared rules, configured

| Shared rule | Value in this genre | Source |
|---|---|---|
| brief.general.R4 | tempo 130-160 bpm; length 2:30-3:30; per strand in [master.md](master.md) (acoustic strands: no tempo range is sourced; a `deviation` entry is expected) | [R S21] |
| brief.general.R8 | a named source song or dance type ("a vesnianka", "a geampara", "a Suiti recited song") is a description of a kind and passes; a named recording or a living artist's arrangement as the target fails; a traditional tune handed over by the user is `given` | [R S22]; [R S5] |

## Checks needed

| Check id | What it measures | Threshold in this genre | Threshold source | Rules |
|---|---|---|---|---|
| `brief.in_genre_range` | `tempo_proposed` and `length` against the genre's ranges; passes with a matching `deviation` | 130-160 bpm; 2:30-3:30; error | [R S23] | R1 |
| `brief.fields` | `strand` is one of the genre's or `null` | the strand list of master.md; error | [R S24] | R2 |

