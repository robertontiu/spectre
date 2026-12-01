# Romanian folk for trap: Brief (genre config)

Adds to [docs/steps/brief.md](../../steps/brief.md). Tags: [V] verified, [B] book, [R] sourced or measured, [I] inference, hand-tuned (docs/steps/README.md "Evidence labels"); an id such as S3 names the source in the genre README.

## What a brief in this genre settles

- **The subdivision.** Romanian folk music is not one sound. It varies by a **region** (nine: central Transylvania, southern Transylvania, Maramureș and Oaș, Crișana and Bihor, Banat, Moldavia and Bukovina, Muntenia, Oltenia, Dobrogea) and a **scene** (eight: peasant / pastoral, village taraf, urban lăutărească, folk orchestra and muzică populară, fanfare, today's wedding band, manele, contemporary fusion) [R S1]. Regions and scenes combine: a Moldavian fanfare, a Transylvanian village string band, a Bucharest mahala song. What each region sounds like is in [palette.md](palette.md) "Regions at a glance". A brief that names neither takes the current practice, item 1 of the table below: folk material over a current beat, with traditional instruments as the foundation. "Contemporary Romanian folk" can mean four different things (items 1-4: folk over hip hop, trapmanele, folklore electronica, folk-punk with brass); the brief says which.
- **What every subdivision keeps** [R S2]: the tune is re-made in performance (variation, not repetition, is the form); music for dancing and for rites (weddings above all), rarely for listening alone; a duple dance metre with 2- or 4-bar phrases, asymmetric metres as regional additions; one melody instrument leading over an afterbeat chord instrument and a bass on the beats; ornament as part of the melody; heterophony; shouted couplets in the dance (except Banat); a long free song of the doina family; dance cycles that accelerate. Losing the first two (one fixed loop played as written, no dance or rite behind it) is the nearest wrong approach in every subdivision [I].
- **The model of the default scene:** melancholy folk songs and traditional instruments against dark, heavy beats, familiar and strange at once, folk warmth against sharp electronic edges; the folk material is the foundation, never decoration [R S3].
- **The strand:** `folk_trap` (default), `fusion`, `trapmanele`; and, for master settings only, the band and acoustic scenes `wedding_band`, `taraf`, `acoustic_unmeasured`, `urban_period` ([master.md](master.md)). A brief for a Moldavian brass band belongs to the genre `fanfare`, and one for a Transylvanian village string band (violin, contră, bass) to the genre `transylvania_strings`, not to a strand here. The strand decides the master target and whether the 808 leads; `folk_trap` is a tested configuration (144 bpm half-time, E "Romanian minor", 2:43, -10.5 LUFS) [R S4].
- **The folk side's own drift.** Next to the feeling's neighbours, a folk-fusion brief names the folk drifts it must stay out of: celebration and dance (the sârba's joy, a wedding band), nostalgia or pastoral longing (the doina's sorrow without the drive), tourist folklore (the postcard). For a hard subject also rage (too hot) and menace (too cold) [R S5, S6].
- **The lead.** `lead_mode` is `instrument` unless the prompt asks otherwise (V2 section 9). The default lead is the folk violin (the lead voice of Romanian music almost everywhere); pipe, nai, clarinet, taragot, saxophone or trumpet by region and scene [R S7]. The tradition's vocal forms (doina, shouted couplets, ballads) move onto instruments as described in [performance.md](performance.md) "Lead modes".
- **Tempo and length, proposed:** 130-160 bpm written, felt in half time (65-80); 2:30-3:30. Melody, the first musical step of this genre's workflow, locks tempo and key ([workflow.md](workflow.md)).

**Scenes** (a scene and a region combine) [R S1]:

| Scene | Band and sound | Rhythm and form |
|---|---|---|
| Peasant / pastoral (archaic) | solo pipes (fluier, caval, tilincă), cimpoi, bucium / tulnic (signals, funerals), drâmbă; monody to rudimentary heterophony; older pipe players hum gutturally into the pipe and tongue sharply for dancing | free rhythm (doina); giusto syllabic (colinde, durations in 2:1) |
| Village taraf (mid-19th century on) | the regional bands of palette.md; acoustic, for dancers; some villages harmonise in thirds, others keep a roughness | dance cycles, rounds, accelerations |
| Urban lăutărească, mahala (18th century to the 1970s) | violin, țambal mare, accordion (from the 1930s), double bass, nai; virtuoso soloists | music for listening and dancing: romances, ballads with taxîm, horas and sârbe; a melismatic, expressive lead |
| Folk orchestra and muzică populară (1949 on, now on folk TV) | 40-100 players with a conductor; nai and cobza revived; rural melodies arranged for the concert hall | short simple structures, no improvisation, a "nice and easy" manner; regional styles blurred |
| Fanfare (Moldavian villages from the 1930s) | trumpets, tenor and baritone horns, tubas, clarinets, saxophones, bass drum: the genre `fanfare` | hora, sârba, bătută played fast |
| Today's wedding band (after 1989) | accordions, violin, guitar, bass, cimbalom, synthesizer, amplified very loud; keyboards replacing brass bands; an amplified, distorted violin; a long plate reverb on records | the night-long wedding cycle, manele beside lăutar horas |
| Manele (1970s-80s underground; the name from the early 2000s; trap fusion after 2015) | synthesizer (much of the "oriental" sound), electric violin, accordion, clarinet, saxophone, drums; one lead over a backing | the čoček / kyuchek rhythm in 2/4 and 4/4; hicaz-type scales with microtones; a free-rhythm melismatic introduction |
| Contemporary fusion (1994 on, now) | folk melodies and traditional instruments over hip hop, dub, trip hop, dubstep, dancehall, punk, electronica; cobza and saz with electronics | the folk material as the foundation; the host genre's song form |

**Current practice** (what a brief for "the newest Romanian folk sound" can mean) [R S8]:

| # | Element | For this genre |
|---|---|---|
| 1 | Folk material over hip hop and electronic beats, with traditional instruments as the foundation, not a sample on top; folk carries "a touch of cool" with the young | the default (`folk_trap`, `fusion`) |
| 2 | Trapmanele: manele melodies (hicaz, melisma) over trap production, "more polished, more pop" | strand `trapmanele`; the melismatic intro goes to an instrument |
| 3 | Folklore electronica, downtempo: cobza and electric saz over electronics, elegiac and atmospheric, built on collected village material | strand `fusion` |
| 4 | Folk-punk and a brass party with a folk duo | strand `fusion` or the genre `fanfare` |
| 5 | The wedding and party band as it sounds now: an amplified, distorted violin with synthesizers; keyboards replacing brass bands and the accordion | strand `wedding_band` |
| 6 | Muzică populară on folk television, kept alive in the folk-orchestra style | strand `urban_period` |
| 7 | The cobza in the spotlight (a recognised heritage instrument since 2025) | a cobza in the foundation role |
| 8 | Folk dress and instruments taken up as political symbols; musicians push back | a meaning risk, not a sound: rule R5 |

What none of these drops, so a "newest" brief still keeps it: a real folk melody or dance rhythm underneath, ornamented lead lines, the afterbeat or the dance metre, a shout or a human sound in the room [I].

## Rules

- **brief.romanian.R1** [tool] `tempo_proposed` lies in 130-160 bpm (written; half-time feel) and `length` in 2:30-3:30, or the brief carries a `deviation` entry with the reason (a free-rhythm or acoustic strand, a dance tempo the prompt names). *Check:* `brief.in_genre_range`. *Source:* trap tempo 130-160 with a half-time feel, length 2:30-3:30 [R S9, S10]; [R S11, S12]; trap "tempos ranging from 130 to 200 BPM", 140 as the worked example [V S13].
- **brief.romanian.R2** [tool] `strand` is one of this genre's strands or `null` (then `folk_trap`). *Check:* `brief.fields`. *Source:* [R S14].
- **brief.romanian.R3** [judge] The brief names the folk material's place: its region and its scene, in `references` or `constraints`; or it states that the prompt names none and that the current-practice default is taken. A brief that only says "Romanian folk" fails. *Source:* [R S1, S15].
- **brief.romanian.R4** [judge] `wrong_feelings` contains at least one drift of the folk side (from the list above or one the brief argues for), next to the neighbours of the feeling itself. *Source:* [R S5, S6, S16].
- **brief.romanian.R5** [judge] Political and symbolic neutrality holds: the brief says what the folk material stands for in this track and uses no nationalist imagery (folk dress and instruments as party symbols, as in the 2024-25 elections) unless that is the prompt's stated subject. If the national anthem is quoted, `constraints` carries the rules of [anthem.md](anthem.md) "What this means for a track": fragments only, no new words on its melody, the damage reads as done *to* the country and never as mockery, the melody credited to Anton Pann. *Source:* [R S17, S18].
- **brief.romanian.R6** [guide] Name the lead instrument and the direction of its articulation with the feeling: the same instrument tells opposite stories (a fiddle that dances like a wedding band, or with the bow dug in reads as work). *Source:* [R S19].
- **brief.romanian.R7** [guide] Look for the culture's own rhythm before the melody: the hustle's "carrying weight" came from an asymmetric folk metre folded into the trap grid as a limp in hats, cobza and drum. *Source:* [R S20].
- **brief.romanian.R8** [guide] Write the brief so that the folk material is the foundation of the track and never decoration: say which folk element carries the hook. *Source:* [R S3]; the producers of this field start from the folk material [V S21].
- **brief.romanian.R9** [guide] An ending that returns to where the track began can say more than a victory lap (a track that ends "five in the morning again"). *Source:* [R S4].
- **brief.romanian.R10** [guide] A word in the prompt with no established Romanian musical meaning (for example "rece", cold) is recorded as an interpretation, not as a sourced term. *Source:* [R S22].

## Rule room

**Fixed 75% / free 25%**, as shared (hand-tuned). Fixed: the two ranges, the strand, the named subdivision, one folk drift, neutrality. Free: everything about the feeling, the subject, the dramaturgy and the choice of region.

## Shared rules, configured

| Shared rule | Value in this genre | Source |
|---|---|---|
| brief.general.R4 | tempo 130-160 bpm; length 2:30-3:30; per strand in [master.md](master.md) (acoustic strands: no tempo range is sourced; a `deviation` entry is expected) | [R S23] |
| brief.general.R8 | a named source song or dance type ("a vesnianka", "a geampara", "a Suiti recited song") is a description of a kind and passes; a named recording or a living artist's arrangement as the target fails; a traditional tune handed over by the user is `given` | [R S24]; [R S25] |

## Checks needed

| Check id | What it measures | Threshold in this genre | Threshold source | Rules |
|---|---|---|---|---|
| `brief.in_genre_range` | `tempo_proposed` and `length` against the genre's ranges; passes with a matching `deviation` | 130-160 bpm; 2:30-3:30; error | [R S26] | R1 |
| `brief.fields` | `strand` is one of the genre's or `null` | the strand list of master.md; error | [R S27] | R2 |

