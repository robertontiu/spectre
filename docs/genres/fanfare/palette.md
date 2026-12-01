# Fanfare: Palette (genre config)

Adds to [docs/steps/palette.md](../../steps/palette.md). **A full step here, not a light one** ([workflow.md](workflow.md), change 1): the band has to be built from single-player instruments. Background: [reference.md](reference.md) section 2; the pool: `engine/genres/fanfare/pool.json`.

## The band

"Clarinets and saxophones, trumpets, tenor and baritone horns, and a tuba or euphonium, as well as a bass drum with a little cymbal" [V: TOL p. 8]. On the records: 3-4 trumpets, 2-3 reeds (clarinet, alto saxophone), a tenor horn, a baritone horn, 2 tubas, the large drum and a second percussionist, 12 in all [V: BC; FCW]; a village party band has eight [V: TOL p. 72].

| Section | Track `role` | What it does | Pool roles (engine/genres/fanfare/pool.json) |
|---|---|---|---|
| lead horn | `lead` | carries the strains; takes the improvisation | `alto_sax`, `clarinet` or `trumpet` |
| other melody horns | `brass` | double the lead in unison or octaves, take a strain in turn, answer between phrases | `trumpet`, `trumpets`, `clarinet`, `alto_sax`, `tenor_sax` |
| afterbeat horns | `brass` | the chord on the afterbeat; a counter-line in the gaps | `tenor_horn`, `baritone_horn` |
| tubas | `bass` | the bass on the beat | `tuba` |
| big drum | `kick` (boom, both), `cymbals` (cinel), `perc` (rim) | the beat and its accent; one player, two hands | `toba` (pieces `boom`, `both`, `cinel`, `rim`) |
| second percussion | `snare` or `perc` | ghost strokes and rolls into a new strain | `percussion` (the kit's `snare`, `rim`, `clap`) |

`clarity.role_empty` core roles: `lead`, `brass`, `bass`, `kick`.

## The pool today, and what it lacks

Two roles are sampled, rated positive by measurement (librarian 2026-12-01; the numbers in each library's `bank.ratings`), with the own `brass` as fallback: `tuba` plays War Tuba (`tuba.wartuba`, CC0) and `tenor_horn` the VSCO 2 CE French horn (`horn.vsco.sus`), still a stand-in. The rest stay own synths, each with its measured reason under `wanted`: the VSCO trumpet measures positive on single notes but its sustains rise in 0.33 s with no tonguing, graces or trills, so the own `brass` keeps the lăutar trumpet; the VSCO clarinet and the MTG alto sax were rated weak; no tenor horn, baritone horn, euphonium or section library exists under an allowed licence. The librarian's ranking for the fanfare's brass is `vsco2ce` > `war_tuba` > `iowa_mis`, for the clarinet `vsco2ce` > `iowa_mis` > `freepats_misc`, with the note "no true section recordings: build from solo samples" [R: docs/v2/instrument-research.md; docs/genres/romanian/README.md].

| Pool role | Definition today | Engine instrument | Known weakness (pool `wanted`) |
|---|---|---|---|
| `alto_sax`, `tenor_sax` | `synth.sax` | `sax` (`voice` alto or tenor) | a jazz saxophone (subtone, late vibrato); graces, slurs and tongued notes exist, trills and mordents do not; no altissimo; alto sounding D♭3-A♭5 |
| `clarinet` | `synth.woodwind` | `woodwind` (`instrument` clarinet) | fitted at one dynamic; no ornament or tonguing marks |
| `trumpet`, `trumpets` | `synth.brass` | `brass` (`section` trumpets, `players` 1 or 3) | a section model fitted to orchestral samples; articulations stab, sfz, swell, rip, fall only; range E3-C6 |
| `tenor_horn` | `horn.vsco.sus` (fallback `synth.brass`) | sampled French horn (`horn.vsco.stac` for afterbeat short notes) | **a stand-in**: no tenor horn, flugelhorn or bugle exists |
| `baritone_horn` | `synth.brass` | `brass` (`section` trombones, `players` 1) | **a stand-in**: no baritone horn or euphonium exists |
| `tuba` | `tuba.wartuba` (fallback `synth.brass`) | War Tuba samples | rated positive; the own `brass` tuba (fallback) is the weakest fit of the brass models (6.3 dB) |
| `toba` | `synth.toba` | `toba` (strokes boom, both, cinel, rim) | an own synth with no recording to fit |
| `percussion` | `synth.kit` | `kitsnare`, `rim`, `clap` | the kit's kick, hats and ride are not band instruments (R1) |

**Which horn leads.** The three lead horns differ in what the engine can perform on them, and Performance needs graces and tonguing (performance.md): the alto saxophone has both; the clarinet and the trumpet have neither as marks, so their ornaments are written out as notes. Default lead: **alto saxophone**; clarinet or trumpet when the brief asks, with that cost stated. [R: docs/MANUAL.md; I]

**Building a section.** A unison of two or three trumpets is the `brass` synth's `players` (each player has his own intonation and timing: `detune_cents`, `spread_ms`), not copies of one track. Sections here are never stacks of different sounds: a doubling at the octave or in thirds is a second part (Parts), not a layer.

## Nearest wrong sounds (palette.general.R10 reads this list)

[I] unless marked:
- an orchestral horn section as a pad (slow attacks, a hall): the afterbeat is short and dry;
- a big band's saxophone section voicing, or a swung brass riff;
- a drum kit: kick, hi-hat and ride. The band's drum is one big drum with a cymbal on top [V: TOL p. 8; R: MANUAL.md `toba`];
- a bass guitar, a synth bass or an 808 under the tubas;
- a keyboard, an accordion or a violin section: the amplified urban band is another sound, measurably brighter and louder [R: reference.md section 4];
- a dark, covered reed: the players choose "a loud, thin bright sound" [V: TOL p. 62].

## Rules

- **palette.fanfare.R1** [tool] The cast is a brass band of 6 to 13 instruments (the drum counts as one): at least one lead horn, one or two tubas as the only bass, the big drum, and no keyboard, guitar, string, pad, 808 or sub role and no kit kick, hi-hat or ride. *Check:* `palette.brass_band_cast`. *Source:* the line-ups of reference.md section 2 [V: TOL; BC; FCW; SL31]; the lower bound of six is hand-tuned (the smallest band in the sources has eight).
- **palette.fanfare.R2** [tool] Below 150 Hz only the tubas and the big drum carry energy. *Check:* `clarity.low_end_owner`. *Source:* the measured curve has its low end at 63-100 Hz and falls steeply under it (reference.md section 4) [R]; the line is the shared default, hand-tuned.
- **palette.fanfare.R3** [judge] For each section (lead, other melody horns, afterbeat horns, tubas) the palette states how many players it stands for and how the section is made: `players` of one instrument, or separate single-player tracks. *Source:* "no true section recordings: build from solo samples" [R: docs/v2/instrument-research.md].
- **palette.fanfare.R4** [judge] The palette names the lead horn and, where it is not the alto saxophone, states how its graces, trills and tongued runs will be performed on an instrument without those marks. *Source:* the engine limits in the table above [R: docs/MANUAL.md]; performance.fanfare.R1, R2.
- **palette.fanfare.R5** [guide] Set the reeds bright and thin, the trumpets forward; do not tame the top to make the band "sit". The records are 3-5.5 dB brighter than a string taraf from 3 kHz up. *Source:* [V: TOL p. 62]; reference.md section 4, finding 3 [R].
- **palette.fanfare.R6** [guide] One dry room for the whole band; no hall. *Source:* [I]; the debut was a studio recording and a village record is described as "rather compressed" [R: docs/genres/romanian/reference.md, FCW, SL31]. No source read gives the room.
- **palette.fanfare.R7** [guide] Check the afterbeat horns and the tubas at the brief's tempo before anything is written for them: at quarter = 180 an afterbeat lasts 167 ms and the horn model's attack takes about half of it. Shorten the attack (`attack_scale`), use `/stab`, or recast. *Source:* measured attack times [R: docs/MANUAL.md]; arithmetic.
- **palette.fanfare.R8** [guide] The drum is one player: cast boom, both, cinel and rim as pieces of one drum, and a second percussionist only if the brief's band is large. *Source:* [V: TOL p. 8; BC].

## Rule room

**Fixed 75% / free 25%.** The shared value. Fixed: the pool, the sections and their roles, the cast's bounds, the low-end owners. Free: which horn leads, the number of players in each section, every tone parameter, the room.

## Shared rules, configured

| Rule | Value here | Source |
|---|---|---|
| palette.general.R3 | core roles `lead`, `brass`, `bass`, `kick` | the table above |
| palette.general.R5 | low roles `bass` and `kick`; sub line 150 Hz (shared) | R2 of this file |
| palette.general.R6 | lead bite: the shared threshold; all three lead horns are bright | shared |
| palette.general.R8 | curve `fanfare_band`; the cymbal is the one noise source to watch | reference.md section 4 |
| palette.general.R11 | `vocal_ready`: no `lead` horn. `voice`: the sung voice is the lead; horns that answer it carry the role `brass` | [workflow.md](workflow.md) "Lead modes" |

## Shared rules, overridden

- palette.general.R4: off. Reason: the only stacks here are unison sections, whose players supply the same band by construction (rule of room 3); `clarity.stack_overlap` is `"off"`.
- palette.general.R9: off. Reason: as above; the players of a unison section have nothing different to state. R3 of this file asks for the section's make-up instead.

## Ledger block, additions

- **Decisions:** the cast by section with player counts; the lead horn and why; the room.
- **Locked:** the cast; the lead horn.
- **Open items:** every stand-in used (tenor horn, baritone horn) and every ornament the lead's instrument cannot mark.

## Checks needed

| Check id | What it measures | Value here | Threshold source | Rules |
|---|---|---|---|---|
| `palette.brass_band_cast` (new) | instruments by role and type: count, a lead horn, the bass count, the big drum, forbidden roles and drum types | 6-13; 1-2 bass; error | line-ups in the sources; lower bound hand-tuned | R1 |
| `clarity.low_end_owner` | energy below the sub line per stem | 150 Hz; low roles `bass`, `kick`; warn | measured curve; line hand-tuned | R2 |
| `clarity.role_empty` | core roles in the audition loop | `lead`, `brass`, `bass`, `kick`; error | this config | palette.general.R3 |
| `clarity.stack_overlap` | n/a | off | this file | (palette.general.R4, off) |
| `palette.in_pool`, `palette.roles_declared`, `palette.lead_bite`, `ring.tone`, `phone.top_end` | as shared | shared | shared | palette.general |

## Sources

[V] TOL, BC, FCW, SL31; [R] docs/v2/instrument-research.md (sections 3-5, the `fanfare_brass` row); docs/MANUAL.md (`brass`, `woodwind`, `sax`, `toba`); reference.md section 4.
