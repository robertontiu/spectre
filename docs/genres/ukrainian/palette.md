# Ukrainian folk for trap: Palette (genre config)

Adds to [docs/steps/palette.md](../../steps/palette.md). Runs after Melody: the folk material exists, and this step casts the folk instruments and the trap kit around it. Evidence labels as in [docs/steps/README.md](../../steps/README.md): [V] verified in this research session (2026-11-30), [R] sourced or measured in this repository, [I] inference, hand-tuned. "reference.md" is the v1 research, carried whole: open the section a rule names.

## Layer roles

| Role | What it supplies | Must not | Source |
|---|---|---|---|
| kick, 808 | the low end as one instrument | share 50-60 Hz at one instant | [R: CRAFT.md 3] |
| snare or clap, hats | the half-time backbeat; the rolls | | [R: CRAFT.md 2] |
| folk lead (sopilka; skrypka) | the hook: a pipe or fiddle line | be decoration: "folk instruments carry the weight in these mixes" | [R: reference.md "The modern reference", "Current practice"] |
| bandura, tsymbaly | rhythm, not ornament: plucked or hammered figures inside the beat | | [R: reference.md "Current practice" (ONUKA)] |
| lira (hurdy-gurdy) | the drone, with the buzzing trompette as a rhythm | fill 150-400 Hz | [R: reference.md "Instruments"] |
| trembita | calls on natural harmonics between sections; a signal | play scales (it has only its harmonics) | [R: reference.md "Instruments", "Current practice"] |
| folk percussion (bubon, taraban, resheto) | the troisti muzyky's drum | stomp every quarter | [R: reference.md "Instruments"; LESSONS.md 005] |
| a second world for the opposing force, where the brief has one | machine sounds dead on the grid | | [R: LESSONS.md 005] |

The pool candidates per role (the librarian's ranking) are in [README.md](README.md) "Instrument roles and pool candidates". The EQ map of the trap side is the `hiphop` map in `engine/eqmaps.json` (core roles: kick; 808 or sub or bass; snare or clap; hats; one of keys, lead, pluck, pad, strings, choir) [R]; for the folk instruments no producer or engineer source was found, so their rows above are derived from the instrumentation [I].

## Nearest wrong sounds

a generic "Slavic" mood with no named source; triumphant brass, battle horns and march snares (they glorify what an anti-war brief opposes); a metal-hat or siren world left without its opposite; choir pads in stacked open fifths and fourths as "the village sound" (not the documented texture); a bright, airy top on the folk lead (the measured folk sets carry less air than hip hop) [R: reference.md "For the anti-war statement", "Instruments" (the correction of 2026-11-25), "Mastering per subdivision"].

## Stand-ins and gaps

v1 stand-ins, to be declared when used (rule R5): `cimbalom` (damp 0.5-0.8), `pluck` or bright `oud` for bandura and kobza; `cimbalom` for tsymbaly (good); the generic wind model `nai` or `ney` for sopilka and floyara (no overblown register, no telenka); `dudas` for the duda; `tom` and `darbuka` for bubon and djembe; `fiddle` for the skrypka (its idiom is the lăutar one) [R: reference.md "Instruments", "Current practice", "Missing"]. No acceptable third-party samples exist for bandura, kobza, tsymbaly, trembita or lira: they stay on own synthesis or stand-ins. Still missing as instruments: a bandura of its own, a sopilka with its overblown register and the telenka, the buben with jingles, a Hutsul-style bowed fiddle. The librarian ranks third-party candidates for sopilka (a recorder), drymba, bayan, duda and the frame drum [R: docs/v2/instrument-research.md sections 3-5].

## Rules

- **palette.ukrainian.R1** [tool] In the audition loop of the fullest texture, none of the core roles is empty: kick, 808, snare or clap, hats, the folk lead (`lead`), and one folk foundation role (`pluck`, `keys` or a drone as `pad`). In `vocal_ready` mode the folk lead is not required. In an acoustic strand the first four are not required. *Check:* `clarity.role_empty`. *Source:* the `hiphop` EQ map's core roles [R: engine/eqmaps.json]; the two folk roles are this genre's addition [I], from "the folk material is the foundation" [R: reference.md].
- **palette.ukrainian.R2** [tool] Noise-based folk sources stay under the target curve on the phone view: a sopilka's chiff and breath, the lira's buzz, the metal hat (in session 005 its energy sat mostly under 6 kHz). *Check:* `phone.top_end`. *Source:* [R: LESSONS.md "The top end is where synthesized noise gives itself away" (measured culprits of sessions 004-006)].
- **palette.ukrainian.R3** [tool] Below 150 Hz only the kick and the 808 carry energy; drones, the folk bass register of plucked instruments and folk drums are at least 12 dB down there. *Check:* `clarity.low_end_owner`. *Source:* palette.general.R5 [R]; an engine rumble on D1 (37 Hz) leaked into the sub band and was pumped by the master in session 006, and moved up an octave [R: LESSONS.md session 006]; 12 dB is the shared hand-tuned value.
- **palette.ukrainian.R4** [judge] The folk instruments hold the lead and at least one foundation role (the afterbeat or rhythm figure, the drone, the hook's answer) in the core loop: the palette's role list shows it. A palette in which every folk instrument is cast as `texture` or as a fill fails. *Source:* "the folk material is treated as the foundation, never as decoration" [R: reference.md, the modern reference section]; LESSONS.md "Folk-fusion genres need three things" [R].
- **palette.ukrainian.R5** [judge] Every stand-in is declared: where a pool instrument plays a folk instrument it is not, the ledger names both and says what the stand-in cannot do. *Source:* the v1 engine-name tables mark every approximation [R: reference.md "Instruments", "Current practice"]; AGENTS.md rule 10 [R].
- **palette.ukrainian.R6** [guide] Articulation with the instrument: the sopilka bright and chiffy; the bandura as a rhythm instrument; the trembita only on its natural harmonics. Give each side of a two-force brief its own sound world. *Source:* [R: reference.md "Instruments", "Current practice"; LESSONS.md 005].
- **palette.ukrainian.R7** [guide] Village and archive voices are evoked, not sampled: field and archive recordings are not instruments of the pool. (v1 said "the engine synthesises every sound"; under V2 8.2 third-party *instrument* libraries are allowed, recordings of people and performances are still not: palette.general.R1 and brief.general.R8.) *Source:* [R: reference.md "Current practice", last row where present; V2 8.2].
- **palette.ukrainian.R8** [guide] Generic synths cannot fake the signature instruments. If the pool's entry for one is weak, say so in the ledger and queue the librarian; do not cover it with reverb. *Source:* [R: LESSONS.md "Folk-fusion genres need three things"].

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

- [R] docs/UKRAINIAN.md in [reference.md](reference.md); docs/v2/instrument-research.md; engine/eqmaps.json `hiphop`; docs/CRAFT.md 2, 3, 5; docs/LESSONS.md sessions 004-006 and the remix pass.
