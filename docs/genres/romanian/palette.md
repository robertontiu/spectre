# Romanian folk for trap: Palette (genre config)

Adds to [docs/steps/palette.md](../../steps/palette.md). Runs after Melody: the folk material exists, and this step casts the folk instruments and the trap kit around it. Evidence labels as in [docs/steps/README.md](../../steps/README.md): [V] verified in this research session (2026-11-30), [R] sourced or measured in this repository, [I] inference, hand-tuned. "reference.md" is the v1 research, carried whole: open the section a rule names.

## Layer roles

| Role | What it supplies | Must not | Source |
|---|---|---|---|
| kick, 808 | the low end as one instrument: a short kick, a tuned 808 that carries the bass | share 50-60 Hz at one instant | [R: CRAFT.md 3] |
| snare or clap, hats | the half-time backbeat; the rolls | carry the top end alone as noise | [R: CRAFT.md 2] |
| folk lead (violin; or nai, pipe, clarinet, taragot by region) | the melody, ornamented | be a sample on top of a finished beat | [R: reference.md "The shared core"] |
| afterbeat chord instrument (cobza; țambal; zongoră in Maramureș; contră in Transylvania) | the țiitură: chords chopped on the off-beats; in Transylvania a bowed, sustained afterbeat | sustain like a pad (south) | [R: reference.md "Rhythms", "The two dimensions" (EZ-tam, EZ-vio)] |
| țambal (cimbalom) | rolling tremolo chords and fast runs; rhythmic formulas in Wallachia and Muntenia, harmonic arpeggios in Transylvania and Banat | | [R: reference.md "Instruments"; EZ-tam] |
| folk percussion (tobă, dobă, stomps, claps) | the dance in the room | march on every quarter unless that is meant | [R: reference.md "Instruments"; LESSONS.md 005] |
| drone or pad | the held note under a doina | fill 150-400 Hz | [R: reference.md "Two layers"; LESSONS.md remix pass] |

The pool candidates per role (the librarian's ranking) are in [README.md](README.md) "Instrument roles and pool candidates". The EQ map of the trap side is the `hiphop` map in `engine/eqmaps.json` (core roles: kick; 808 or sub or bass; snare or clap; hats; one of keys, lead, pluck, pad, strings, choir) [R]; for the folk instruments no producer or engineer source was found, so their rows above are derived from the instrumentation [I].

## Nearest wrong sounds

a clean concert-hall orchestra sound for a village or fusion brief (the folk-orchestra scene's "nice and easy" manner blurs regional styles); a dancing, bright fiddle where the brief is work or weight; an augmented-second "oriental" colour for a Transylvanian or Maramureș brief; a drum under a Transylvanian string trio (it has none; that band is the genre `transylvania_strings`: [../transylvania_strings/palette.md](../transylvania_strings/palette.md)); period band-limiting as a master setting (it is sound design: a low-pass on the band, a narrow room) [R: reference.md "Scenes and eras", "Contradictions with the earlier briefs", "Mastering by subdivision"; LESSONS.md session 004].

## Stand-ins and gaps

v1 stand-ins, to be declared when used (rule R5): `oud` (bright, damped) for the cobza; the generic wind model `nai` or `ney` for nai, caval and fluier; `dudas` for the cimpoi; `acguitar` strums for the zongoră; `violin` through drive for an amplified or electric violin; `organ` or `polysynth` for the wedding keyboard [R: reference.md "Instruments", "Current practice", "Missing"]. No acceptable third-party samples exist for cobza, țambal, taragot or tobă: they stay on own synthesis or stand-ins. **The nai has neither an acceptable sample nor a dedicated own synth** (the librarian's finding; the engine's `nai` is a setting of the generic wind model, used in session 004): an open item in [README.md](README.md). Accordion, clarinet and taragot, brass, double bass and the contră were missing in v1; the librarian now ranks third-party candidates for accordion, clarinet, double bass and brass [R: docs/v2/instrument-research.md sections 3-5].

## Rules

- **palette.romanian.R1** [tool] In the audition loop of the fullest texture, none of the core roles is empty: kick, 808, snare or clap, hats, the folk lead (`lead`), and one folk foundation role (`pluck`, `keys` or a drone as `pad`). In `vocal_ready` mode the folk lead is not required. In an acoustic strand the first four are not required. *Check:* `clarity.role_empty`. *Source:* the `hiphop` EQ map's core roles [R: engine/eqmaps.json]; the two folk roles are this genre's addition [I], from "the folk material is the foundation" [R: reference.md].
- **palette.romanian.R2** [tool] Noise-based folk sources stay under the target curve on the phone view: a nai's breath (in session 004 the nai's breath at 0.65 was all of the 4-12 kHz content of one section), bow noise driven hard, an amplified wedding-band violin's distortion. *Check:* `phone.top_end`. *Source:* [R: LESSONS.md "The top end is where synthesized noise gives itself away" (measured culprits of sessions 004-006)].
- **palette.romanian.R3** [tool] Below 150 Hz only the kick and the 808 carry energy; drones, the folk bass register of plucked instruments and folk drums are at least 12 dB down there. *Check:* `clarity.low_end_owner`. *Source:* palette.general.R5 [R]; an engine rumble on D1 (37 Hz) leaked into the sub band and was pumped by the master in session 006, and moved up an octave [R: LESSONS.md session 006]; 12 dB is the shared hand-tuned value.
- **palette.romanian.R4** [judge] The folk instruments hold the lead and at least one foundation role (the afterbeat or rhythm figure, the drone, the hook's answer) in the core loop: the palette's role list shows it. A palette in which every folk instrument is cast as `texture` or as a fill fails. *Source:* "the folk material is treated as the foundation, never as decoration" [R: reference.md, the modern reference section]; LESSONS.md "Folk-fusion genres need three things" [R].
- **palette.romanian.R5** [judge] Every stand-in is declared: where a pool instrument plays a folk instrument it is not, the ledger names both and says what the stand-in cannot do. *Source:* the v1 engine-name tables mark every approximation [R: reference.md "Instruments", "Current practice"]; AGENTS.md rule 10 [R].
- **palette.romanian.R6** [guide] Articulation with the instrument: the violin's lăutar set (glides, grace notes, a gritty edge), a bow dug in for work; the cobza damped and picked on the off-beats; the țambal rolled. Lăutari ask for a plate reverb with a long audible tail on their own recordings: a space choice Mix inherits. *Source:* [R: reference.md "Instruments"; "Mastering by subdivision" (Stoichiță 2024); LESSONS.md session 004].
- **palette.romanian.R7** [guide] Village and archive voices are evoked, not sampled: field and archive recordings are not instruments of the pool. (v1 said "the engine synthesises every sound"; under V2 8.2 third-party *instrument* libraries are allowed, recordings of people and performances are still not: palette.general.R1 and brief.general.R8.) *Source:* [R: reference.md "Current practice", last row where present; V2 8.2].
- **palette.romanian.R8** [guide] Generic synths cannot fake the signature instruments. If the pool's entry for one is weak, say so in the ledger and queue the librarian; do not cover it with reverb. *Source:* [R: LESSONS.md "Folk-fusion genres need three things"].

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

- [R] docs/ROMANIAN.md in [reference.md](reference.md); docs/v2/instrument-research.md; engine/eqmaps.json `hiphop`; docs/CRAFT.md 2, 3, 5; docs/LESSONS.md sessions 004-006 and the remix pass.
