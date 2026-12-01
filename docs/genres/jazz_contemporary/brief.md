# Contemporary jazz: Brief (genre config)

Adds to [docs/steps/brief.md](../../steps/brief.md). All numbers and their provenance: [reference.md](reference.md) "Catalogue measurements".

## Ranges (brief.general.R4 reads these)

| Field | `acoustic` (default) | `groove` | Source |
|---|---|---|---|
| `length` | **4:10-7:20**, aim about 4:30-6:00 | 4:00-6:30, aim about 4:15-5:30 | measured middle half: acoustic 4:13-7:22 (median 5:42, 122 tracks), groove 3:59-6:32 (median 5:00, 99 tracks); the aim is hand-tuned inside it |
| `tempo_proposed` | quarter = **80-200**, stated together with the pulse it counts (the quarter, or the eighth of a 7/8) | the same | the catalogue estimates (123 and 130, middle halves 102-144 and 114-143) are Essentia's beat estimates folded into 80-240 and are unreliable on odd meters: a rough range only. A marking of 200 is documented for one piece [V: Schumann, fn. 25]. The range is hand-tuned around those |
| meter | any; the grouping is named with it (7/8 as 2+2+3) | the same; 4/4 with a backbeat is common | [V: Orco; Schumann] |
| `key_proposed` | any; about three fifths of the measured tracks are in minor | the same | measured: 58% acoustic, 60% groove (Essentia's key estimate; modal pieces read as major or minor) |

## Genre fields

| Field | Values | Note |
|---|---|---|
| `strand` | `acoustic` (default when `null`), `groove` | acoustic: piano trio or acoustic small group. groove: beat-driven, electric or electronica-informed groups. They differ in measured tonal balance ([master.md](master.md)) |
| `ensemble` | 3-6 players: the instruments, which one leads | a proposal; Palette settles it |
| `feel` | `straight` (default), `swing`, `mixed` | straight eighths are the idiom's main feel [V: a drum educator's account of the "ECM feel": "Even 8th notes"; reference.md] |
| `meter_idea` | one line: the meter and grouping the piece is built on, or "4/4" | a proposal; the `cycle` step designs and locks it |
| `lead_mode` | `instrument` (default), `vocal_ready` (no `voice` mode: removed 2026-12-01 with voice work: Spectre makes instrumentals only) | V2 section 9 |
| `given` | a tune the user supplies (parsed, never retyped), or `null` | melody.general.R7 |

## Nearest wrong feelings for this genre

Material for `wrong_feelings` (brief.general.R7):
- **the exercise**: an odd meter shown off, with no reason in the feeling;
- **smooth jazz**: gloss, a soprano saxophone in a long reverb, nothing at risk;
- **lo-fi study beats**: a jazz chord loop under a drum machine;
- **the swing-combo standard**: head, solos, head, as if nothing had been composed;
- **post-rock crescendo**: one build to a wall of sound with no theme in it.

Source: [I]; v1 names the line to "jazz-hop" ("hip-hop drums or a trap hat ... a different genre") [R: reference.md "Bleeding edge"]; LESSONS.md "Each genre has its own trap" [R].

## Rules

- **brief.jazz_contemporary.R1** [tool] The brief has the genre fields above: `strand` is `null`, `acoustic` or `groove`; `ensemble` lists 3 to 6 players; `feel` is one of three values; `meter_idea` is present. *Check:* `brief.fields` (strand, `feel`, `meter_idea`; both are workflow.json `brief_keys`), `brief.ensemble` (3 to 6 players). *Source:* the reference lists are trios to sextets [R: reference.md]; the group size is otherwise hand-tuned.
- **brief.jazz_contemporary.R2** [judge] `meter_idea` is tied to the feeling in one sentence (what the meter or the cell does for this track: a limp, a pull forward, a circle that never closes), or it is "4/4" and the brief says where the track's rhythmic interest lies instead. *Source:* the rhythmic design is the composition [V: Orco; Schumann]; "look for the rhythm that carries the subject" [R: groove.general.R19; LESSONS.md sessions 004, 009]. A floor against an odd meter chosen as decoration; it does not judge the choice.
- **brief.jazz_contemporary.R3** [judge] If the prompt asks for something the genre's research places elsewhere (a standard played head-solos-head in swing, a big band, programmed drums and trap hats as the kit), the brief names the neighbouring genre (`jazz_swing_combo`, `jazz_cool`, `jazz_bigband`, hip hop) and says which side it follows. *Source:* brief.general.R9; V2 2.3 [R]; the jazz-hop line [R: reference.md].
- **brief.jazz_contemporary.R4** [guide] Name the one place where the track leaves its cycle: a bar of 4/4, a silence, a swing passage. The cycle is the certainty; that place is the surprise. *Source:* form.general.R15; cycles disrupted to keep the phrase length [V: Schumann 1.2].
- **brief.jazz_contemporary.R5** [guide] Say what is written and what is improvised, in one line. *Source:* [workflow.md](workflow.md).
- **brief.jazz_contemporary.R6** [guide] Choose the strand by the low end and the drums the feeling needs: a room and an upright (acoustic), or weight below 50 Hz and a backbeat (groove). *Source:* the measured difference between the strands [R: reference.md "Tonal balance"].

## Rule room

**Fixed 75% / free 25%**, as shared (hand-tuned). Fixed: the ranges, the strand, an ensemble of 3 to 6, the `feel`, a `meter_idea` tied to the feeling, the neighbouring genre named where the prompt asks for it. Free: the feeling, what the meter idea is, the players, the tempo and key proposals inside the ranges. First value; derivation of the shared values: [control-run1-analysis.md](../../v2/control-run1-analysis.md).

## Checks needed

| Check id | What it measures | Default here | Threshold source | Rules |
|---|---|---|---|---|
| `brief.fields` | shared fields, plus `strand`, `feel` (one of three), `meter_idea` | error | this config | R1; brief.general.R1, R2 |
| `brief.ensemble` | `ensemble` with 3-6 players | error | this config | R1 |
| `brief.in_genre_range` | `length` 4:10-7:20 (groove 4:00-6:30); `tempo_proposed` 80-200 | error, or a `deviation` entry | measured for length; tempo hand-tuned | brief.general.R4 |
| `ledger.tempo_key_lock` | the brief locks neither; the first of `cycle` and Melody does | error | V2 2.1 | brief.general.R5 |

## Sources

[V] Orco 2025; Schumann (URLs in [workflow.md](workflow.md)); "A crash course in the ECM feel", Cruise Ship Drummer! (a drum educator's blog), 2012. [R] [reference.md](reference.md); docs/LESSONS.md; docs/steps/groove.md.
