# Latvian folk for trap: Palette (genre config)

Adds to [docs/steps/palette.md](../../steps/palette.md). Runs after Melody: the folk material exists, and this step casts the folk instruments and the trap kit around it. Tags: [V] verified, [B] book, [R] sourced or measured, [I] inference, hand-tuned (docs/steps/README.md "Evidence labels"); an id such as S3 names the source in the genre README.

## Layer roles

| Role | What it supplies | Must not | Source |
|---|---|---|---|
| kick, 808 | the low end as one instrument | share 50-60 Hz at one instant; march on 1 and 3 | [R S42, S37] |
| snare or clap, hats | the half-time backbeat; triplet hats for the sway | | [R S43, S37] |
| folk lead (kokle; stabule; dūdas) | the short repeating melody | arpeggiate into a pastoral postcard (kokle) | [R S44] |
| caller and repeater (two instruments, or the lead and its answer) | the call-and-repeat form of the recited song | start together: the repeat follows the call | [R S36] |
| drone (dūdas drone, the kokle's low strings, a held tone) | the held tonic or fifth under the line | crowd 300-400 Hz | [R S45] |
| trīdeksnis and jingles | the ritual shimmer | sit on the snare: its jingles ring about 0.4 s above 5 kHz | [R S44] |
| taure (birch-bark trumpet) | a call of climbing harmonics between sections | play scales | [R S44] |

The pool candidates per role (the librarian's ranking) are in [README.md](README.md) "Instrument roles and pool candidates". The EQ map of the trap side is the `hiphop` map in `engine/eqmaps.json` (core roles: kick; 808 or sub or bass; snare or clap; hats; one of keys, lead, pluck, pad, strings, choir) [R]; for the folk instruments no producer or engineer source was found, so their rows above are derived from the instrumentation [I].

## Regions at a glance

The musical boundary follows confession and isolation more than the map: traditional singing survived far better in Catholic Latgale and western Kurzeme, while Vidzeme and most of Kurzeme moved to lyrical and popular styles; drone singing lives mostly in the south [R S1, S46].

| Region | Texture | Instruments, dance and ritual |
|---|---|---|
| South and south-west Kurzeme, the Suiti (Alsunga; Nīca and Bārta) | teikšana: call, repeat and drone; the Suiti's variable drone; two- or three-part singing like western Lithuanian homophony | the dūdas with one drone (played in Alsunga into the 20th century); the small Kurzeme kokle: no "wing", ornate, 5-6 strings on the west coast and in Selonia, 7-9 in the Suiti area, held horizontally on the lap or laid on a table; a christening followed by the ritual rocking of the baby with its own songs |
| North and north-east Latgale | drone singing plus the half part; 3-4 parts; "performed powerfully, at a slow tempo and often in the open air" | the Latgale kokle: larger and heavier, with a "wing", up to 12 strings, held upright against the stomach; the funeral vigil singing (vakēšana) survives only in Latgale |
| Latgale and Augšzeme / Sēlija (the south-east, along the Daugava) | thirds with the melody on top (influenced by liturgical singing); a homophony that "majorizes" modal tunes; free harmonisation that can make three separate melodies; the Auleja women's bolsi style, unique to that village; in Sēlija a recited melody with a rudimentary drone held by one older singer, and the syllabic drone | the ziga, a ring dance of Vidzeme and Latgale (late 19th century), usually with the violin |
| Vidzeme and northern Kurzeme | drone almost never; the later lyrical and popular styles and four-part choir harmonisation; recited songs survive in eastern and south-eastern Vidzeme | the ziga with the violin; the dūdas tradition destroyed here (playing banned from 1753) |
| Zemgale | thin data: recited lullabies and a flax-harvest recitative | nothing distinctive found |

## Nearest wrong sounds

a kokle arpeggio (pastoral postcard: strike and strum it, with damped strings); a jig; a concert-kokle or stage-ensemble polish (the Soviet stage folklore sound) for a village or folk-trap brief; a folk-metal balance (the set with Skyforger is not a folk target); a folk lead brightened to match a trap hat line (the folk sets are 4-5 dB darker above 6 kHz); augmented seconds [R S47].

## Stand-ins and gaps

Stand-ins, to be declared when used (rule R5): the pool's `stabule`, `taure` and `giga` are generic wind, horn and bowed models, not models of those instruments (a longer horn played shorter and brighter for taure and ganurags; a fiddle for the ģīga); `toba` and toms for bungas and big drums; one `kokle` for both kokle types (no Kurzeme or Latgale switch) [R S48]. No acceptable third-party samples exist for the kokle or the trīdeksnis: they stay on own synthesis (a plucked psaltery or a folk harp is the nearest third-party stand-in). Still missing as instruments: vargans, ģīga, stabule and shepherd's pipes as their own models, a short horn for taure and ganurags, bungas and tree-trunk drums, a second kokle type, mandolin, clarinet. The librarian ranks third-party candidates for dūdas, stabule (a recorder), accordion and the frame drum [R S49].

## Rules

- **palette.latvian.R1** [tool] In the audition loop of the fullest texture, none of the core roles is empty: kick, 808, snare or clap, hats, the folk lead (`lead`), and one folk foundation role (`pluck`, `keys` or a drone as `pad`). In `vocal_ready` mode the folk lead is not required. In an acoustic strand the first four are not required. *Check:* `clarity.role_empty`. *Source:* the `hiphop` EQ map's core roles [R S50]; the two folk roles are this genre's addition [I], from "the folk material is the foundation" [R S39].
- **palette.latvian.R2** [tool] Noise-based folk sources stay under the target curve on the phone view: wind and rain textures (in a tested track the wind, a rain texture at +28 dB, was all of the 4-12 kHz content of the intro and one section), the trīdeksnis's jingles, breath on the stabule. *Check:* `phone.top_end`. *Source:* [R S51].
- **palette.latvian.R3** [tool] Below 150 Hz only the kick and the 808 carry energy; drones, the folk bass register of plucked instruments and folk drums are at least 12 dB down there. *Check:* `clarity.low_end_owner`. *Source:* palette.general.R5 [R]; [R S35, S52]; 12 dB is the shared hand-tuned value.
- **palette.latvian.R4** [judge] The folk instruments hold the lead and at least one foundation role (the afterbeat or rhythm figure, the drone, the hook's answer) in the core loop: the palette's role list shows it. A palette in which every folk instrument is cast as `texture` or as a fill fails. *Source:* [R S18, S15].
- **palette.latvian.R5** [judge] Every stand-in is declared: where a pool instrument plays a folk instrument it is not, the ledger names both and says what the stand-in cannot do. *Source:* [R S53, S54, S55].
- **palette.latvian.R6** [guide] Articulation with the instrument: strike the kokle (low damped strings, open-fifth strums; the right index finger strums while the left hand damps); keep the trīdeksnis on beat 1 only. *Source:* [R S56].
- **palette.latvian.R7** [guide] Village and archive voices are evoked, not sampled: field and archive recordings are not instruments of the pool. (Under V2 8.2 third-party *instrument* libraries are allowed; recordings of people and performances are not: palette.general.R1 and brief.general.R8.) *Source:* [R S57, S58].
- **palette.latvian.R8** [guide] Generic synths cannot fake the signature instruments. If the pool's entry for one is weak, say so in the ledger and queue the librarian; do not cover it with reverb. *Source:* [R S15].

## Rule room

**Fixed 75% / free 25%**, as shared (inferred). Fixed: the core roles, the low-end owner, noise under the curve, the folk instruments in a foundation role, declared stand-ins. Free: which instruments, which articulations, how many layers, the whole sound of the trap kit.

## Shared rules, configured

| Shared rule | Value in this genre | Source |
|---|---|---|
| palette.general.R3 | core roles: kick, 808 (or sub), snare or clap, hats, lead, one of pluck, keys, pad | [R S59]; folk roles [I] |
| palette.general.R5 | sub line 150 Hz; low-end roles `kick`, `808`, `sub` | shared default; [R S42] |
| palette.general.R6 | applies to the folk lead; no folk lead is brightened to pass it: the folk sets measure darker on top than hip hop, and the lead's energy belongs at 1-5 kHz | [R S60] |

## Checks needed

| Check id | What it measures | Threshold in this genre | Threshold source | Rules |
|---|---|---|---|---|
| `clarity.role_empty` | a core role with no source in the fullest loop | core roles as above; error | [R S61]; folk roles [I] | R1 |
| `phone.top_end` | existing `listen --phone`: top end and hiss per section against the target curve | existing thresholds | [R S62] | R2 |
| `clarity.low_end_owner` | energy below 150 Hz of stems whose role is not a low-end role | at least 12 dB down; warn | hand-tuned (shared) | R3 |

