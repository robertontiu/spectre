# Cinematic hybrid (`cinematic_hybrid`): genre index

The v2 genre configuration for cinematic hybrid / epic music (the orchestral-electronic idiom of film trailers, trailer-house albums, blockbuster and game scores, modern era), converted from the v1 brief [docs/CINEMATIC_HYBRID.md](../../CINEMATIC_HYBRID.md) (researched 2026-11-26 for session 018, "A Beat Early"). Written 2026-11-30. Spec: [docs/V2.md](../../V2.md). Shared craft: [docs/steps/](../../steps/README.md).

Names: the v2 genre id is `cinematic_hybrid`. The v1 engine keeps `cinematic` in `engine/genres.json` (master and `master_by_strand`), `engine/eqmaps.json` and the targets `cinematic_2012`, `cinematic_2019`, `cinematic_choir`, `cinematic_film`.

Evidence labels as in [docs/steps/README.md](../../steps/README.md): **[V]** verified in this session (2026-11-30), **[B]** from memory, **[R]** sourced or measured in this repository (the carried v1 text keeps its own labels: [M] measured, [S] a named source, [H] hand-tuned, and "derived"), **[I]** inference, **hand-tuned**.

## Files

| File | What |
|---|---|
| [workflow.md](workflow.md) | the verified step order, merges, loop-backs, priority, where the bass lives |
| [brief.md](brief.md), [palette.md](palette.md), [song.md](song.md), [harmony.md](harmony.md), [melody.md](melody.md), [form.md](form.md), [parts.md](parts.md), [groove.md](groove.md), [performance.md](performance.md), [detail.md](detail.md), [mix.md](mix.md), [holistic.md](holistic.md), [master.md](master.md) | the genre config per step |
| [review/](review/) | reviewer goals per step, from the `[judge]` rules |
| [reference.md](reference.md) | carried whole from v1: configuration, the tradition and the timeline, the shared core, strands, the element table, catalogue measurements, the 2024-2026 checklist, sources |
| [case-ode-relay.md](case-ode-relay.md) | carried whole from v1: a worked case (session 018). The verified Ode to Joy melody with its phrase table, that brief's arc and wrong feelings, the folk relay, the voice licence note; plus what the session taught |

## Granularity basis (V2 2.3)

Why this is its own genre: **workflow** (the score model with an electronic front end: the palette is designed first, the piece is written as acts with hard edit points, and percussion is orchestrated with the parts: [workflow.md](workflow.md)) and **measured targets** (`cinematic_2012`, 454 tracks of 21 trailer-house albums: "it is its own curve: no engine target fits it"; whole-track -12.3 LUFS with album DR 4-6; dynamic complexity 6.2: [reference.md](reference.md) "Catalogue measurements").

Strands inside it that the rule could separate (not split here; reported):
- **`score` (hybrid film score, pulse score):** the v1 measurement says it "differs as much as a genre": 3-8.5 dB heavier under 250 Hz, 5-6.5 dB darker above 8 kHz, 3 dB quieter, DR 7-12 against 4-6, and it takes the dynamic master path. It qualifies on measured targets. Kept as a strand with its own master settings.
- **`sounddesign` (sound-design trailer):** the workflow differs (no theme: pulses, hits, drones and silences are most of the cue), but its data are lossy and thin (34 tracks), so it has no targets of its own. Kept as a strand; [workflow.md](workflow.md) says what changes.

## Where the v1 knowledge went

| v1 section (docs/CINEMATIC_HYBRID.md) | Now in |
|---|---|
| Configuration (and its list of unsourced values) | [reference.md](reference.md) (whole); values as targets in [brief.md](brief.md), [form.md](form.md), [mix.md](mix.md), [master.md](master.md) |
| The tradition and the timeline; the shared core | [reference.md](reference.md) (whole); the core as rules in [form.md](form.md), [melody.md](melody.md), [parts.md](parts.md), [palette.md](palette.md) |
| Strands of the modern era; elements, shared or varying | [reference.md](reference.md) (whole) |
| Craft: act structure | [form.md](form.md) |
| Craft: rhythmic ostinati, percussion, brass, choir | [parts.md](parts.md) (percussion patterns: [groove.md](groove.md) points there, the two steps are merged) |
| Craft: synth layers and bass | [palette.md](palette.md) |
| Craft: harmony | [harmony.md](harmony.md) |
| Craft: mixing | [mix.md](mix.md) |
| Layering: layer roles | [palette.md](palette.md) |
| Layering: EQ map, glue, low end and top end, census and remix table | [mix.md](mix.md) |
| Layering: characteristic imperfection | [performance.md](performance.md) |
| Catalogue measurements | [reference.md](reference.md) (whole) |
| Mastering per subdivision | [master.md](master.md) (whole) |
| Bleeding edge (2024-2026) | [reference.md](reference.md) (whole) |
| The verified melody; the brief; the folk relay; voices | [case-ode-relay.md](case-ode-relay.md) (whole); the general parts as rules in [brief.md](brief.md), [melody.md](melody.md), [parts.md](parts.md) |
| Nearest wrong sounds | [palette.md](palette.md) |
| Engine mapping | [palette.md](palette.md) (whole). **Updated:** gaps 1-7 were built on 2026-11-26 (docs/MANUAL.md "Orchestra and trailer") |
| Sources | [reference.md](reference.md) (whole) |
| LESSONS.md, session 018 | [case-ode-relay.md](case-ode-relay.md); rules in [parts.md](parts.md), [mix.md](mix.md), [master.md](master.md) |

## Instrument roles and the librarian's ranked candidates

From [docs/v2/instrument-research.md](../../v2/instrument-research.md) section 3, `cinematic_hybrid` (licences verified there; the ranking from before the measurement).

**What the pool plays** (`engine/genres/cinematic_hybrid/pool.json`, librarian 2026-12-01). Sampled where the candidate was rated positive (V2 8.4, by measurement or by hand with the reason; the numbers are each library's `bank.ratings` in `engine/third_party.json`), with the own synth as the fallback: `strings_high` (`strings.violins.vsco`), `strings_low` (`strings.cellos.vsco`), `horns` (`horn.vsco.sus`), `trombones` (`trombone.vsco.sus`), `tuba` (`tuba.wartuba`), `piano` (`piano.grand.headroom`), `suspended_cymbal` (`cymbal.suspended.vcsl`), `strings_spiccato` (`strings.ensemble.vsco`), `harp` (`harp.vcsl`). Own synths: `trumpets`, `pad`, `pulse`, `bass`, `taiko`, `timpani`. Every weak, unmeasured or missing candidate is under the pool's `wanted` with its measured reason or the search. The `horns` and `trombones` roles play ONE sampled solo instrument (no section recordings under an allowed licence; under `wanted`); the VCSL timpani play but could not be measured (no independent reference); the hall keeps the engine reverb (the Aachen AIR database has no concert hall).

| Role | Ranked candidates | Engine instrument today |
|---|---|---|
| strings, high sections | `vsco2ce` > `own_synth` | `strings_section` (violins, violas) |
| strings, low section | `vsco2ce` > `meatbass` > `bigcat_cello` > `own_synth` | `strings_section` (celli, basses) |
| strings, spiccato ostinato | `vsco2ce` > `own_synth` | `strings_section` `/sp` (fast ostinati measured to work) |
| horns | `vsco2ce` > `iowa_mis` > `own_synth` | `brass` `horns` |
| trombones, tuba | `vsco2ce` > `war_tuba` > `iowa_mis` > `own_synth` | `brass` `trombones`, `bass_trombone`, `tuba` |
| trumpets | `vsco2ce` > `iowa_mis` > `own_synth` | `brass` `trumpets` |
| taiko, ensemble drums | `own_synth` > `vcsl` > `gogodze1` > `vsco2ce` > `musescore_general` | `taiko` (hand-tuned), `bassdrum` |
| timpani | `vcsl` > `vsco2ce` > `freepats_misc` | `timpani` |
| cymbals, gong, tam-tam | `vcsl` > `vsco2ce` | `suscymbal` |
| piano | `salamander_grand` > `headroom_piano` | `piano` |
| harp | `vcsl` > `vsco2ce` > `etherealwinds_harp` | none (a v1 gap) |
| choir | `own_synth` > `musescore_general` | `vox2choir`, `choir` |
| synth bass, pulses, braams, risers | `own_synth` | `sub`, `polysynth`, `fmgrowl`, `braam`, `impact`, `whoosh`, `shepard` |
| hall reverb | `voxengo_ir` > `aachen_air` > `own_synth` | `hall` return |

Not in the librarian's list for this genre: orchestral woodwinds (its `chamber_score` rows give `vsco2ce` > `iowa_mis`; engine `woodwind`) and the folk soloists of [case-ode-relay.md](case-ode-relay.md) (own synths; section 4 of the research finds no third-party cimbalom, kokle, trembita or hurdy-gurdy). No true section recordings of brass exist in the candidates: sections are built from solo samples or stay the own section synth (section 4).

One contradiction to settle: the research's section 4 says no own pan-flute synth exists; the engine has `nai` (engine/instruments.py), and session 018 used it.

## Lead modes (V2 section 9)

- **`instrument` (default).** The theme is the lead. It is cast in sizes: one instrument, then a section, then everyone ([palette.md](palette.md) R2). The wordless choir (`vox2choir`, `choir`: the engine's own synthesised voices) is an **instrument role** of this genre, not `voice` mode.
- **`vocal_ready`.** Only the `pop` strand (cinematic pop and rock anthem) has a lead singer. No lead instrument; the guide melody as MIDI; the vocal range kept clear of ostinato and brass.
- **`voice` (experimental, only if the prompt asks Spectre to sing).** The voice replaces the theme's lead. **A political subject rules out every `singer` voicebank** (Lotte V's terms: [brief.md](brief.md) R5); then only the engine's own wordless voices remain.

## Open issues

1. **Is a wordless synthesised choir "a voice" under V2 section 9?** Read here as an instrument (it is one of the genre's core roles and uses no voicebank). The owner should confirm.
2. **The `score` strand qualifies as its own genre on measured targets**; the `sounddesign` strand on workflow, with thin data.
3. **No workflow source for trailer music was verified beyond the three-act shape.** The early Palette rests on the tradition's history (sound-design driven; the Dunkirk watch) and on the earlier research; one of its sources could not be re-opened ([workflow.md](workflow.md)).
4. **The loudest-section target is derived from DR, not measured** (about -8 to -6.5 LUFS short-term, ±1.5 dB). No true-peak, PLR or width measurement exists for the genre.
5. **Nothing is measured after 2021**; the 2019-2021 set is thin (58 tracks).
6. **None of the master levels has been validated by the owner's ear beyond session 018**, which is not yet approved.
7. **`taiko`, the trailer effects and `accordion` are hand-tuned models** (no recordings to fit).
8. **New check ids proposed:** `form.section_types`, `form.leadin_drop`, `parts.register_overlap`, `groove.stack_scatter`, `detail.device_rate`, `master.climax_short_term`.
9. **Song already carries 10 shared `[judge]` goals** (Harmony 4, Melody 4, Song 2). This genre adds 2 in those files. If the cap of V2 3.2 counts the merged step as one step, it is exceeded by the shared docs alone.
