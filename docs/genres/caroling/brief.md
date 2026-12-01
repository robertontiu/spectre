# Caroling: Brief (genre config)

Adds to [docs/steps/brief.md](../../steps/brief.md). Background: [reference/tradition.md](reference/tradition.md), [reference/strands-and-masters.md](reference/strands-and-masters.md).

## What the brief decides here

- **The place and the reason.** A carol is brought to someone: a door, a street corner, a parlour, a church, a hall. The place sets the room, the ensemble and the strand.
- **The strand** (`strand`), or `null` for current practice. Each strand is an ensemble, a room and a master that change together [R: strands-and-masters.md "The dimensions"].
- **The ensemble**, as instruments (default mode).
- **The tune:** a verified carol, an original tune, or an original tune with one quoted phrase.

## Strands and their instrumental ensembles

| `strand` | v1 strand | Ensemble in the default (instrumental) mode | Notes |
|---|---|---|---|
| `null` | current practice | a lead instrument over a four-part ensemble, bells | default master |
| `street` | A street and door | a brass quartet, or handbells, outdoors; dry | v1's strand A is a vocal quartet; its instrumental side is the kettle quartet and the Beacon Hill handbells [R: tradition.md]. The mapping is [I] |
| `choir` | B choir | organ, or strings, or organ with brass, in a long room | the church and concert sound without the choir: [I] |
| `crooner` | C choral pop, crooner | a lead instrument with orchestra, celesta, glockenspiel, harp, sleigh bells | no rhythm section here: a brief that wants one (brushes, bass, piano or guitar under a crooning lead) is the genre [`caroling_crooner`](../caroling_crooner/README.md), split out 2026-12-01 |
| `handbells` | E | a handbell choir (chords and melody, ringing on) | already instrumental |
| `brass` | F | brass quartet, quintet, trombone choir or band | already instrumental; the only strand with measured instrumental records |
| `midcentury_era` | the mid-century era | as `crooner`, in mono or narrow stereo | |
| `acappella` | D | **voice mode only** | the strand's identity is "no instruments" [R] |

## Shared rules, configured

| Rule | Value here | Source |
|---|---|---|
| brief.general.R4, `length` | 2:00-3:30 (typically 2:20-3:15); up to 4:00 for `choir`, `crooner`, `handbells` | strand medians 2:25-3:37; "two or three minutes" [R: strands-and-masters.md, Configuration, "The shared core"] |
| brief.general.R4, `tempo_proposed` | 6/8: dotted quarter 50-60 (engine bpm 75-90, counted in quarters); 3/4 and 4/4: quarter 84-112; a slow carol may go lower with a `deviation` entry | Mutopia tempo marks and catalogue estimates [R: strands-and-masters.md, Configuration] |
| brief.general.R1, `strand` | one of the table above | genres.json `caroling.master_by_strand` [R] |
| brief.general.R8 | the tune of a verified carol is the allowed "given material" | [R: carols.md] |

## Rules

- **brief.caroling.R1** [tool] `strand` is `acappella` only when `lead_mode` is `voice`. *Check:* `brief.fields` (the genre's strand list depends on `lead_mode`). *Source:* the a cappella strand has no instruments by identity [R: strands-and-masters.md, strand D]; V2 section 9.
- **brief.caroling.R2** [tool] The brief has a `metre` field (`3/4`, `6/8` or `4/4`) and `tempo_proposed` is stated in that metre's beat (dotted quarter for 6/8). *Check:* `brief.fields`. *Source:* the tempo ranges differ by metre [R: strands-and-masters.md, Configuration]; the engine counts a 6/8 carol's quarters [R: carols.md "The grid"].
- **brief.caroling.R3** [judge] In `instrument` and `vocal_ready` mode the `ensemble` names instruments for the four parts (soprano, alto, tenor, bass, or one polyphonic instrument that covers them) and, in `instrument` mode, the lead; it names no worded voice (a wordless voice named as an instrument, never the lead, is allowed). *Source:* owner decisions 2026-11-30 and 2026-12-01 (V2 2.2, section 9).
- **brief.caroling.R4** [judge] The brief states where the tune comes from: the id of a verified carol, "original", or "original with a quoted phrase of" a verified carol. A carol that is not on the verified list is named only as a candidate to verify first, and nothing first published in 1929 or later is named as material. *Source:* [R: carols.md, the rule above the table].
- **brief.caroling.R5** [guide] Name the place and who is being sung to. "The real thing has cold air, breath, a slightly uneven group, and a reason to be singing at this door." Choose one space per moment; a change of space should mean something. *Source:* [R: tradition.md "Nearest wrong feelings"; mixing-and-layering.md].
- **brief.caroling.R6** [guide] Consider the quote as the hinge and not the material: find the one phrase whose shape already is the subject, write everything else, and let the quote appear where the story turns. A whole carol arranged verse by verse "sounded like a rehearsal". *Source:* [R: LESSONS.md, 012].
- **brief.caroling.R7** [guide] Take `wrong_feelings` from the genre's five neighbours: greeting-card kitsch, a shopping-mall jingle, a sad Christmas ballad, a church service, a novelty song. What separates each from the real thing is in tradition.md. *Source:* [R: tradition.md "Nearest wrong feelings"].
- **brief.caroling.R8** [guide] A brief that names no era takes current practice: instruments back in the foreground, retro orchestral colour, a descant or a lift for the last verse, quieter than the year's pop. *Source:* [R: strands-and-masters.md "Current practice (2023-2026)"].

## Rule room

**Fixed 75% / free 25%**, as shared (hand-tuned). Fixed: the strand and its tie to `lead_mode`, the metre and the tempo stated in its beat, an ensemble that covers the four parts, a stated and verified source for the tune. Free: the feeling, the story and its places, which ensemble, the tempo and key proposals inside the ranges. First value; derivation of the shared values: [control-run1-analysis.md](../../v2/control-run1-analysis.md).

## Checks needed

| Check id | What it measures | Default here | Threshold source | Rules |
|---|---|---|---|---|
| `brief.fields` | adds: `metre` present and one of three; `strand` from the genre's list, with `acappella` allowed only for `lead_mode: voice` | error | genres.json; V2 9 | R1, R2 |
| `brief.in_genre_range` | tempo per metre and length per strand, as configured above | error | reference/strands-and-masters.md | brief.general.R4 |

## Sources

[R] reference/tradition.md, reference/strands-and-masters.md, reference/carols.md; docs/LESSONS.md (012); docs/V2.md 2.2, 9; engine/genres.json. Strand-to-ensemble mappings marked [I] are this doc's inference.
