# Caroling: Brief (genre config)

Adds to [docs/steps/brief.md](../../steps/brief.md).

## What the brief decides here

- **The place and the reason.** A carol is brought to someone: a door, a street corner, a parlour, a church, a hall. The place sets the room, the ensemble and the strand.
- **The strand** (`strand`), or `null` for current practice. Each strand is an ensemble, a room and a master that change together [R S1].
- **The ensemble**, as instruments (default mode).
- **The tune:** a verified carol, an original tune, or an original tune with one quoted phrase.

## Strands and their instrumental ensembles

| `strand` | Strand | Ensemble in the default (instrumental) mode | Notes |
|---|---|---|---|
| `null` | current practice | a lead instrument over a four-part ensemble, bells | default master |
| `street` | A street and door | a brass quartet, or handbells, outdoors; dry | the sung strand is a vocal quartet; its instrumental side is the kettle quartet and the Beacon Hill handbells [R S2]. The mapping is [I] |
| `choir` | B choir | organ, or strings, or organ with brass, in a long room | the church and concert sound without the choir: [I] |
| `crooner` | C choral pop, crooner | a lead instrument with orchestra, celesta, glockenspiel, harp, sleigh bells | no rhythm section here: a brief that wants one (brushes, bass, piano or guitar under a crooning lead) is the genre `caroling_crooner` |
| `handbells` | E | a handbell choir (chords and melody, ringing on) | already instrumental |
| `brass` | F | brass quartet, quintet, trombone choir or band | already instrumental; the only strand with measured instrumental records |
| `midcentury_era` | the mid-century era | as `crooner`, in mono or narrow stereo | |

## Shared rules, configured

| Rule | Value here | Source |
|---|---|---|
| brief.general.R4, `length` | 2:00-3:30 (typically 2:20-3:15); up to 4:00 for `choir`, `crooner`, `handbells` | strand medians 2:25-3:37; [R S1]|
| brief.general.R4, `tempo_proposed` | 6/8: dotted quarter 50-60 (engine bpm 75-90, counted in quarters); 3/4 and 4/4: quarter 84-112; a slow carol may go lower with a `deviation` entry | [R S1]|
| brief.general.R1, `strand` | one of the table above | [R S3]|
| brief.general.R8 | the tune of a verified carol is the allowed "given material" | [R S4] |

## Rules

- **brief.caroling.R1** [tool] (retired: voice work dropped, Spectre makes instrumentals only) Was: `strand` is `acappella` only when `lead_mode` is `voice`.
- **brief.caroling.R2** [tool] The brief has a `metre` field (`3/4`, `6/8` or `4/4`) and `tempo_proposed` is stated in that metre's beat (dotted quarter for 6/8). *Check:* `brief.fields`. *Source:* the tempo ranges differ by metre [R S1]; the engine counts a 6/8 carol's quarters [R S4].
- **brief.caroling.R3** [judge] In `instrument` and `vocal_ready` mode the `ensemble` names instruments for the four parts (soprano, alto, tenor, bass, or one polyphonic instrument that covers them) and, in `instrument` mode, the lead; it names no worded voice (a wordless voice named as an instrument, never the lead, is allowed). *Source:* [B S5]
- **brief.caroling.R4** [judge] The brief states where the tune comes from: the id of a verified carol, "original", or "original with a quoted phrase of" a verified carol. A carol that is not on the verified list is named only as a candidate to verify first, and nothing first published in 1929 or later is named as material. *Source:* [R S4].
- **brief.caroling.R5** [guide] Name the place and who is being sung to. "The real thing has cold air, breath, a slightly uneven group, and a reason to be singing at this door." Choose one space per moment; a change of space should mean something. *Source:* [R S2, S6].
- **brief.caroling.R6** [guide] Consider the quote as the hinge and not the material: find the one phrase whose shape already is the subject, write everything else, and let the quote appear where the story turns. A whole carol arranged verse by verse "sounded like a rehearsal". *Source:* [R S7].
- **brief.caroling.R7** [guide] Take `wrong_feelings` from the genre's five neighbours: greeting-card kitsch, a shopping-mall jingle, a sad Christmas ballad, a church service, a novelty song. What separates each from the real thing: kitsch puts sugar on everything (sleigh bells on every beat, glockenspiel sparkle, a smile with no shadow, a reverb wash), the real thing has cold air, breath, a slightly uneven group and a reason to be at this door; a jingle loops a famous tune with a bright pad and a beat as background, a carol is brought to someone; the sad ballad (slow minor piano, absence as the subject) makes melancholy the room, here it is a shadow inside the warmth; a church service is an organ prelude, a cathedral reverb and a hymn sung through in order, caroling is outside, at the threshold, among neighbours; a novelty song winks (sound effects, a swing band), humour is not the register. *Source:* [R S2].
- **brief.caroling.R8** [guide] A brief that names no era takes current practice: instruments back in the foreground, retro orchestral colour, a descant or a lift for the last verse, quieter than the year's pop. *Source:* [R S1].

## Rule room

**Fixed 75% / free 25%**, as shared (hand-tuned). Fixed: the strand and its tie to `lead_mode`, the metre and the tempo stated in its beat, an ensemble that covers the four parts, a stated and verified source for the tune. Free: the feeling, the story and its places, which ensemble, the tempo and key proposals inside the ranges.

## Checks needed

| Check id | What it measures | Default here | Threshold source | Rules |
|---|---|---|---|---|
| `brief.fields` | adds: `metre` present and one of three; `strand` from the genre's list (`acappella` retired with voice work) | error | [R S8]; V2 9 | R1, R2 |
| `brief.in_genre_range` | tempo per metre and length per strand, as configured above | error | [R S9]| brief.general.R4 |
