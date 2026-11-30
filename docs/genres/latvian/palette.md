# Latvian folk for trap: Palette (genre config)

Adds to [docs/steps/palette.md](../../steps/palette.md). Runs after Melody: the folk material exists, and this step casts the folk instruments and the trap kit around it. Evidence labels as in [docs/steps/README.md](../../steps/README.md): [V] verified in this research session (2026-11-30), [R] sourced or measured in this repository, [I] inference, hand-tuned. "reference.md" is the v1 research, carried whole: open the section a rule names.

## Layer roles

| Role | What it supplies | Must not | Source |
|---|---|---|---|
| kick, 808 | the low end as one instrument | share 50-60 Hz at one instant; march on 1 and 3 | [R: CRAFT.md 3; LESSONS.md 006] |
| snare or clap, hats | the half-time backbeat; triplet hats for the sway | | [R: CRAFT.md 2; LESSONS.md 006] |
| folk lead (kokle; stabule; dūdas) | the short repeating melody | arpeggiate into a pastoral postcard (kokle) | [R: reference.md "What session 006 learned"] |
| caller and repeater (two instruments, or the lead and its answer) | the call-and-repeat form of the recited song | start together: the repeat follows the call | [R: reference.md "Per region" (teikšana)] |
| drone (dūdas drone, the kokle's low strings, a held tone) | the held tonic or fifth under the line | crowd 300-400 Hz | [R: reference.md "Modes and rhythm", "What session 006 learned"] |
| trīdeksnis and jingles | the ritual shimmer | sit on the snare: its jingles ring about 0.4 s above 5 kHz | [R: reference.md "What session 006 learned"] |
| taure (birch-bark trumpet) | a call of climbing harmonics between sections | play scales | [R: reference.md "What session 006 learned"] |

The pool candidates per role (the librarian's ranking) are in [README.md](README.md) "Instrument roles and pool candidates". The EQ map of the trap side is the `hiphop` map in `engine/eqmaps.json` (core roles: kick; 808 or sub or bass; snare or clap; hats; one of keys, lead, pluck, pad, strings, choir) [R]; for the folk instruments no producer or engineer source was found, so their rows above are derived from the instrumentation [I].

## Nearest wrong sounds

a kokle arpeggio (pastoral postcard: strike and strum it, with damped strings); a jig; a concert-kokle or stage-ensemble polish (the Soviet stage folklore sound) for a village or folk-trap brief; a folk-metal balance (the set with Skyforger is not a folk target); a folk lead brightened to match a trap hat line (the folk sets are 4-5 dB darker above 6 kHz); augmented seconds [R: reference.md "What session 006 learned", "Timeline and scenes", "Mastering per subdivision", "Modes and rhythm"].

## Stand-ins and gaps

v1 stand-ins, to be declared when used (rule R5): the generic wind model `nai` or `ney` for the stabule; `trembita` (shorter, brighter) for taure and ganurags; `fiddle` or `lira` for the ģīga; `tom` and `toba` for bungas and big drums; one `kokle` for both kokle types (no Kurzeme or Latgale switch) [R: reference.md "Instruments", "Current practice", "Missing"]. No acceptable third-party samples exist for the kokle or the trīdeksnis: they stay on own synthesis (a plucked psaltery or a folk harp is the nearest third-party stand-in). Still missing as instruments: vargans, ģīga, stabule and shepherd's pipes as their own models, a short horn for taure and ganurags, bungas and tree-trunk drums, a second kokle type. The librarian ranks third-party candidates for dūdas, stabule (a recorder), accordion and the frame drum [R: docs/v2/instrument-research.md sections 3-5].

## Rules

- **palette.latvian.R1** [tool] In the audition loop of the fullest texture, none of the core roles is empty: kick, 808, snare or clap, hats, the folk lead (`lead`), and one folk foundation role (`pluck`, `keys` or a drone as `pad`). In `vocal_ready` mode the folk lead is not required. In an acoustic strand the first four are not required. *Check:* `clarity.role_empty`. *Source:* the `hiphop` EQ map's core roles [R: engine/eqmaps.json]; the two folk roles are this genre's addition [I], from "the folk material is the foundation" [R: reference.md].
- **palette.latvian.R2** [tool] Noise-based folk sources stay under the target curve on the phone view: wind and rain textures (in session 006 the wind, a rain texture at +28 dB, was all of the 4-12 kHz content of the intro and one section), the trīdeksnis's jingles, breath on the stabule. *Check:* `phone.top_end`. *Source:* [R: LESSONS.md "The top end is where synthesized noise gives itself away" (measured culprits of sessions 004-006)].
- **palette.latvian.R3** [tool] Below 150 Hz only the kick and the 808 carry energy; drones, the folk bass register of plucked instruments and folk drums are at least 12 dB down there. *Check:* `clarity.low_end_owner`. *Source:* palette.general.R5 [R]; an engine rumble on D1 (37 Hz) leaked into the sub band and was pumped by the master in session 006, and moved up an octave [R: LESSONS.md session 006]; 12 dB is the shared hand-tuned value.
- **palette.latvian.R4** [judge] The folk instruments hold the lead and at least one foundation role (the afterbeat or rhythm figure, the drone, the hook's answer) in the core loop: the palette's role list shows it. A palette in which every folk instrument is cast as `texture` or as a fill fails. *Source:* "the folk material is treated as the foundation, never as decoration" [R: reference.md, the modern reference section]; LESSONS.md "Folk-fusion genres need three things" [R].
- **palette.latvian.R5** [judge] Every stand-in is declared: where a pool instrument plays a folk instrument it is not, the ledger names both and says what the stand-in cannot do. *Source:* the v1 engine-name tables mark every approximation [R: reference.md "Instruments", "Current practice"]; AGENTS.md rule 10 [R].
- **palette.latvian.R6** [guide] Articulation with the instrument: strike the kokle (low damped strings, open-fifth strums; the right index finger strums while the left hand damps); keep the trīdeksnis on beat 1 only. *Source:* [R: reference.md "What session 006 learned", "The shared core"].
- **palette.latvian.R7** [guide] Village and archive voices are evoked, not sampled: field and archive recordings are not instruments of the pool. (v1 said "the engine synthesises every sound"; under V2 8.2 third-party *instrument* libraries are allowed, recordings of people and performances are still not: palette.general.R1 and brief.general.R8.) *Source:* [R: reference.md "Current practice", last row where present; V2 8.2].
- **palette.latvian.R8** [guide] Generic synths cannot fake the signature instruments. If the pool's entry for one is weak, say so in the ledger and queue the librarian; do not cover it with reverb. *Source:* [R: LESSONS.md "Folk-fusion genres need three things"].

## Rule room

**Fixed 75% / free 25%**, as shared (inferred). Fixed: the core roles, the low-end owner, noise under the curve, the folk instruments in a foundation role, declared stand-ins. Free: which instruments, which articulations, how many layers, the whole sound of the trap kit. First value; derivation of the shared values: [control-run1-analysis.md](../../v2/control-run1-analysis.md).

## Shared rules, configured

| Shared rule | Value in this genre | Source |
|---|---|---|
| palette.general.R3 | core roles: kick, 808 (or sub), snare or clap, hats, lead, one of pluck, keys, pad | engine/eqmaps.json `hiphop` [R]; folk roles [I] |
| palette.general.R5 | sub line 150 Hz; low-end roles `kick`, `808`, `sub` | shared default; CRAFT.md 3 [R] |
| palette.general.R6 | applies to the folk lead; no folk lead is brightened to pass it: the folk sets measure darker on top than hip hop, and the lead's energy belongs at 1-5 kHz | reference.md, mastering section [R] |

## Checks needed

| Check id | What it measures | Threshold in this genre | Threshold source | Rules |
|---|---|---|---|---|
| `clarity.role_empty` | a core role with no source in the fullest loop | core roles as above; error | eqmaps.json `hiphop`; folk roles [I] | R1 |
| `phone.top_end` | existing `listen --phone`: top end and hiss per section against the target curve | existing thresholds | LESSONS.md, measured on 004-006 | R2 |
| `clarity.low_end_owner` | energy below 150 Hz of stems whose role is not a low-end role | at least 12 dB down; warn | hand-tuned (shared) | R3 |

## Sources

- [R] docs/LATVIAN.md in [reference.md](reference.md); docs/v2/instrument-research.md; engine/eqmaps.json `hiphop`; docs/CRAFT.md 2, 3, 5; docs/LESSONS.md sessions 004-006 and the remix pass.
