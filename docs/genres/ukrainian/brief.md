# Ukrainian folk for trap: Brief (genre config)

Adds to [docs/steps/brief.md](../../steps/brief.md). Tags: [V] verified, [B] book, [R] sourced or measured, [I] inference, hand-tuned (docs/steps/README.md "Evidence labels"); an id such as S3 names the source in the genre README.

## What a brief in this genre settles

- **The subdivision.** Ukrainian folk music is not one sound. It varies by a **region** (song-dialect zone: Polissia; Middle Dnipro and Poltava; the left bank and Slobozhanshchyna; the steppe south and Cossack song; Podillia; the Carpathians with Hutsuls, Boykos and Lemkos; or the kobzar and lirnyk stratum, which is a guild tradition and not a region) and a **genre layer** (early: calendar and wedding songs, narrow, unison, heterophony or drone; later: lyrical songs, wider, bass plus a solo upper voice) [R S1]. A brief that names neither takes the current practice (the table below): the electro-folk row, a regional source song named and kept recognisable over an electronic frame. "A Polissian spring song and a Polissian lyric song are different sounds": name the layer with the region.
- **The strand:** `folk_trap` (default; electro-folk included); and, for master settings only, `ethno_acoustic` ([master.md](master.md)). The strand decides the master target and whether the 808 leads; `folk_trap` is the tested configuration (140 bpm half-time, E Ukrainian Dorian, 3:01, -10.5 LUFS on the hip hop master).
- **The folk side's own drift.** Next to the feeling's neighbours, a folk-fusion brief names the folk drifts it must stay out of: a battle anthem or martial pride (Cossack and march imagery, hopak leaps at high tempo, battle horns, triumphant brass), triumph, pure sadness or a passive lament, war-film spectacle, tourist folklore (a generic "Slavic" mood) [R S2, S3].
- **The lead.** `lead_mode` is `instrument` unless the prompt asks otherwise (V2 section 9). The default lead is the sopilka (duct flute) or the skrypka (violin); bandura, tsymbaly, lira or trembita by region and stratum [R S4]. The tradition's forms are vocal; how they move onto instruments is in [performance.md](performance.md) "Lead modes".
- **Tempo and length, proposed:** 130-160 bpm written, felt in half time (65-80); 2:30-3:30. Melody, the first musical step of this genre's workflow, locks tempo and key ([workflow.md](workflow.md)).

**Scenes** (sound schools, never songs to copy; a scene and a region combine) [R S5]:

| Scene | Sound | For this genre |
|---|---|---|
| Village tradition (documented 1890s-2010s; recordings of women born in the 1910s-30s, made 1980-2010) | the regional textures (palette.md "Regions at a glance"), a cappella or troisti muzyky; field recordings, mono or few channels, room and outdoor ambience | the folk material of every strand |
| Soviet stage ensembles (late 1930s-1980s) | state choirs and song-and-dance ensembles; chest-voice choirs harmonised for the stage, folk-instrument orchestras, choreography; the kobzari replaced by bandura ensembles | a wrong sound for a village or folk-trap brief |
| Folk-pop bands (late 1960s-1970s) | folk elements in pop and rock bands: an electric band with folk melodies | |
| Authentic-singing revival (from the 1980s) | village style sung as village style, "particularly in Eastern Ukraine"; the kobzar guild revival | unharmonised regional textures, the white voice's character |
| Ethno-fusion (2004-2019) | village songs re-voiced over non-Ukrainian instruments or electronics: "ethno-chaos" with cello, djembe, accordion, tabla, didgeridoo and jaw harp; folktronica with the white voice, sopilka and electronics; electronic drums with bandura, sopilka, trombone and horns | the `ethno_acoustic` strand; the electro-folk side of the default |
| Wartime scene (2022-2026) | folk-rap over hip-hop drums; a spring-game vesnianka set to dark techno; producers working from archives and expeditions, field recordings processed "while preserving their rawness"; village singing itself under threat (archives evacuated; mourning customs that stop singing for a year) | the default; the current practice below |

**Current practice** (what a brief for "the newest Ukrainian folk sound" can mean) [R S6]:

| # | Element | For this genre |
|---|---|---|
| 1 | A regional source song named and kept recognisable (a vesnianka, a kolomyika, a Polissian wedding song), not a generic "Slavic" mood | the default; rule R3 |
| 2 | The white voice in front: chest register, no vibrato, loud, sharp; the head-voice "thin" line an octave up as the second colour | carried by the lead instrument (performance.md "Lead modes"); a wordless `vox2` call or `choir` group as an instrument |
| 3 | The "gu" glissando call at the end of a spring-song stanza; hoekannia-style calls | ornaments and glides on the lead |
| 4 | A pipe hook: the sopilka (and the hole-less overtone flute telenka) | the sopilka; no overblown register, no telenka |
| 5 | Bandura and tsymbaly as rhythm, not ornament | the plucked and hammered roles of palette.md |
| 6 | Trembita calls on natural harmonics between sections | the trembita |
| 7 | A dance-music accelerando (the troisti muzyky habit) built into the form | section tempo ramps (form.md) |
| 8 | Heterophony, not chords: two or three lines that split by seconds and thirds and close to a unison or octave | separate parts with their own lines (parts.md) |
| 9 | An electronic frame chosen per act: dark techno, folk-rap over hip-hop drums, or acoustic ethno-chaos with cello, djembe and accordion | trap drums in the default; the acoustic frame in `ethno_acoustic` |
| 10 | Village and archive voices as material | never: evoke them, do not sample (palette.ukrainian.R7) |

What none of these drops, so a "newest" brief still keeps it: a named regional source, lines that close to one pitch at the cadence, and a folk instrument in a foundation role [I].

## Rules

- **brief.ukrainian.R1** [tool] `tempo_proposed` lies in 130-160 bpm (written; half-time feel) and `length` in 2:30-3:30, or the brief carries a `deviation` entry with the reason (a free-rhythm or acoustic strand, a dance tempo the prompt names). *Check:* `brief.in_genre_range`. *Source:* trap tempo 130-160 with a half-time feel, length 2:30-3:30 [R S7, S8]; [R S9, S10]; trap "tempos ranging from 130 to 200 BPM", 140 as the worked example [V S11].
- **brief.ukrainian.R2** [tool] `strand` is one of this genre's strands or `null` (then `folk_trap`). *Check:* `brief.fields`. *Source:* [R S12].
- **brief.ukrainian.R3** [judge] The brief names the folk material's place: its region and its genre layer, in `references` or `constraints`; or it states that the prompt names none and that the current-practice default is taken. A brief that only says "Ukrainian folk" fails. *Source:* [R S1, S13].
- **brief.ukrainian.R4** [judge] `wrong_feelings` contains at least one drift of the folk side (from the list above or one the brief argues for), next to the neighbours of the feeling itself. *Source:* [R S2, S3, S14].
- **brief.ukrainian.R5** [judge] Political neutrality holds: a statement in the brief is about its subject itself (an anti-war brief: against war as such) and never rage at a named enemy, party or nation; martial and Cossack imagery is not used to glorify war; the brief adds no political stance the prompt did not state. *Source:* [R S15].
- **brief.ukrainian.R6** [guide] Name the lead instrument and the direction of its articulation with the feeling: the same instrument tells opposite stories (a fiddle that dances like a wedding band, or with the bow dug in reads as work). *Source:* [R S16].
- **brief.ukrainian.R7** [guide] A statement needs a dramaturgy, not only a mood: two opposing forces, each with its own sound world and its own time feel (a tested anti-war track: a war machine dead on the grid against the folk lines played late), the hook as the title, and the opposing force defeated by subtraction. *Source:* [R S17].
- **brief.ukrainian.R8** [guide] Write the brief so that the folk material is the foundation of the track and never decoration: say which folk element carries the hook. *Source:* [R S18]; the producers of this field start from the folk material [V S19].
- **brief.ukrainian.R9** [guide] Check what each rhythm means in the culture, not only whether it bangs: an even stomp on every quarter reads as an army. *Source:* [R S20].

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

