# Latin pop (`latin_pop`): genre index

The v2 genre configuration for Latin pop, converted from the v1 brief [docs/LATIN_POP.md](../../LATIN_POP.md) (researched 2026-11-24 and 2026-11-25 for session 014, "Lo que no supe decir"). Written 2026-11-30. Spec: [docs/V2.md](../../V2.md). Shared craft: [docs/steps/](../../steps/README.md).

Names: the v2 genre id is `latin_pop`. The v1 engine keeps `latinpop` in `engine/genres.json` (master settings and `master_by_strand`), `engine/eqmaps.json` (the EQ map, inheriting the hip hop map for a dembow kit) and `engine/targets.json` (`latinpop_ref`, `_dark`, `_bright`, `_urbano`, `_mexicano`).

Evidence labels as in [docs/steps/README.md](../../steps/README.md): **[V]** verified in this session (2026-11-30), **[B]** cited from memory, **[R]** sourced or measured in this repository (the file is named; the v1 text keeps its own labels [M] measured, [S] a named source, [P] a producer's EQ map, [H] hand-tuned), **[I]** inference, **hand-tuned**.

## Files

| File | What |
|---|---|
| [workflow.md](workflow.md) | the verified step order, merges, loop-backs, priority, where the bass lives |
| [brief.md](brief.md), [groove.md](groove.md), [harmony.md](harmony.md), [melody.md](melody.md), [form.md](form.md), [palette.md](palette.md), [parts.md](parts.md), [performance.md](performance.md), [detail.md](detail.md), [mix.md](mix.md), [holistic.md](holistic.md), [master.md](master.md) | the genre config per step |
| [review/](review/) | reviewer goals per step, from the `[judge]` rules |
| [reference.md](reference.md) | carried whole from v1: the configuration table, the strands and which feeling each suits, granularity (strands, regions, timeline, the shared core, the element table, the 2024-2026 checklist), the catalogue measurements, sources |
| [voice.md](voice.md) | carried whole from v1: what a voice may do here and how to mix it. Read only in `voice` mode (V2 section 9) |

## Granularity basis (V2 2.3)

Why this is its own genre: **workflow** (track-and-hook over a genre-defining rhythm cell written per instrument, with the bass in Groove: [workflow.md](workflow.md)) and **measured targets** (its own tonal curves `latinpop_ref`, `_dark`, `_bright`, measured on 24 albums, 301 tracks; tempo, length, loudness and key share per strand: [reference.md](reference.md) "Catalogue measurements").

The v1 doc holds several strands. **No split was made here** (the brief for this pass). The recommendation, by the granularity rule, is in [workflow.md](workflow.md) "Strands and the granularity rule":
- **`urbano` (reggaetón, romantic dembow, Latin trap, Dominican dembow): split recommended.** Both tests: its own measured target and a different workflow.
- **Bachata against the bolero family (bolero, balada, acoustic pop): the measured targets differ, the workflow does not.** Kept as strands, with every threshold keyed by strand; the owner decides.
- **Música mexicana and tropical: not researched to step level.** A brief that names one records a deviation ([brief.md](brief.md) R1). Each needs its own research pass before it is a genre.

## Where the v1 knowledge went

| v1 section (docs/LATIN_POP.md) | Now in |
|---|---|
| Configuration table | [reference.md](reference.md) (whole); the values as targets in [brief.md](brief.md), [groove.md](groove.md), [form.md](form.md), [mix.md](mix.md), [master.md](master.md) |
| The mastering decision | [master.md](master.md) |
| What Latin pop covers today, the strand table, the recommendation for an intimate subject | [reference.md](reference.md); rules in [brief.md](brief.md) |
| Instruments and roles | [palette.md](palette.md); the patterns each plays in [groove.md](groove.md) and [parts.md](parts.md) |
| Rhythm patterns per instrument | [groove.md](groove.md) (whole) |
| Harmony | [harmony.md](harmony.md) (whole) |
| Voices; Mixing the voice | [voice.md](voice.md) (whole). **Changed:** v1 allowed a sung fragment as an instrument in any track; V2 section 9 makes every voice opt-in by the prompt, and in `voice` mode the voice replaces the lead |
| Nearest wrong feelings | [brief.md](brief.md) (whole); the sounds derived from them in [palette.md](palette.md) |
| Engine mapping; F. Engine mapping for the wider strands | [palette.md](palette.md) (whole). **Changed:** one sentence named the owner; it now says "the owner's instruction" (AGENTS.md rule 4) |
| Catalogue measurements | [reference.md](reference.md) (whole) |
| Layering and EQ carving | layer roles in [palette.md](palette.md); EQ map, glue, "Where Spectre stands", "How to build it" in [mix.md](mix.md) |
| Era assessment of the master target | [master.md](master.md) (whole) |
| Granularity A, B, C, E | [reference.md](reference.md) (whole) |
| Granularity D (mastering per subdivision) | [master.md](master.md) (whole) |
| Sources | [reference.md](reference.md) (whole) |
| LESSONS.md, session 014 and the remix pass | [form.md](form.md), [detail.md](detail.md), [palette.md](palette.md), [mix.md](mix.md), [master.md](master.md), [voice.md](voice.md) |

## Instrument roles and the librarian's ranked candidates

From [docs/v2/instrument-research.md](../../v2/instrument-research.md) section 3, `latin_pop` (licences verified there; the ranking from before the measurement of V2 8.4). `own_synth` marks where today's engine instrument sits.

**What the pool plays** (`engine/genres/latin_pop/pool.json`, librarian 2026-12-01). Sampled where the candidate was rated positive (V2 8.4, by measurement or by hand with the reason; the numbers are each library's `bank.ratings` in `engine/third_party.json`), with the own synth as the fallback: `piano_montuno` (`piano.grand.headroom`), `bass` (`bass.electric.growlybass`), `trombones` (`trombone.vsco.sus`), `flute` (`flute.vsco`), `strings` (`strings.ensemble.vsco`), `cowbell` (`perc.cowbells.vcsl`), `shaker` (`perc.shaker.vcsl`), `nylon_guitar` (`guitar.nylon.freepats`). Own synths: `baby_bass`, `trumpets`, `pad`, `pluck`, `kit`, `accordion`, `congas`, `bongos`. Every weak, unmeasured or missing candidate is under the pool's `wanted` with its measured reason or the search. Against the ranking: the FreePats nylon guitar plays (rated positive, 6.9 dB from the Iowa guitar notes against the own `acguitar`'s 16.2), though the research put the own synth first; Growlybass, not FreePats' electric bass (rated negative: nothing above A2); the VCSL congas and bongos and the Ergo EUB baby bass were rated weak (the blind phrases went to the own synths); the trumpet section stays the own `brass` (one solo trumpet against a section).

| Role | Ranked candidates | Note |
|---|---|---|
| nylon guitar (segunda, lead) | `own_synth` > `freepats_nylon` | `acguitar`: good (sessions 010, 014) |
| requinto (lead) | `own_synth` (no candidate) | **gap**: `acguitar` transposed is a full-size body ([palette.md](palette.md) "Engine mapping") |
| steel-string acoustic (modern bachata, tumbados) | `own_synth` | no clean third-party set (instrument-research.md section 4) |
| congas, bongó, timbales | `vcsl` > `virtuosity_drums` > `freepats_world_perc` > `vsco2ce` | the weakest links in v1 (`tom`, `darbuka` stand-ins) |
| güiro, claves, cowbell, maracas, shaker | `vcsl` > `freepats_world_perc` > `vsco2ce` | the list names a güiro (gourd); bachata's **güira** (metal) is not confirmed in any set: check |
| electric bass | `freepats_ebass` > `growlybass` | |
| baby bass, upright (old boleros) | `ergo_eub` > `meatbass` | |
| bass 808 or synth; drum machine dembow; synth plucks and pads | `own_synth` | `urbano` strand |
| piano (ballad, montuno) | `salamander_grand` > `headroom_piano` > `own_synth` | |
| trumpets | `vsco2ce` > `iowa_mis` > `musescore_general` > `own_synth` | bolero orchestras, tropical |
| trombones | `vsco2ce` > `iowa_mis` > `own_synth` | |
| flute | `vsco2ce` > `iowa_mis` | |
| accordion | `freepats_accordion` > `musescore_general` | |
| strings (ballad, orchestral bolero) | `vsco2ce` > `own_synth` | not in the librarian's `latin_pop` list; taken from its `pop_rock` row [I] |

Not covered by any candidate: requinto, güira, cuatro, charango, tambora, tololoche, tuba as a bass voice in banda (`war_tuba` exists for cinematic), charcheta, timbal rolls.

## Lead modes (V2 section 9)

- **`instrument` (default).** The lead plays "the melody a singer would sing": requinto or nylon guitar, piano, or the strand's own lead ([palette.md](palette.md) R3). No voice at all.
- **`vocal_ready`.** No lead instrument. The guide melody is written as a sung line (Spanish stress and syllables if the prompt names the language: [docs/voice/languages/es.md](../../voice/languages/es.md)); the requinto's answers sit between the phrases, which is the genre's own call and response and V2 section 12's "fills placed between vocal phrases".
- **`voice` (experimental, only if the prompt asks Spectre to sing).** The voice replaces the lead; the requinto answers in the gaps. Everything in [voice.md](voice.md) applies. `hanami-es` and `hanami-es-soft` sing Spanish (96% Whisper word accuracy); female only.

## Open issues

1. **Split `urbano`?** Recommended ([workflow.md](workflow.md)). Until decided, `urbano` is a strand here with its own thresholds.
2. **Bachata against the bolero family** differ in measured targets (tempo 128 against 82, the top end by up to 10 dB, dynamics, loudness). Kept as strands; this needs checks whose thresholds can be keyed by `strand`.
3. **Groove runs before Palette** in this workflow, so the groove is auditioned on a provisional cast ([workflow.md](workflow.md) "Model notes").
4. **No PLR, LRA, true-peak or width measurement exists for any strand** (the open catalogue has none). Those thresholds are hand-tuned ([master.md](master.md)).
5. **Nothing is measured after 2021.** Every 2022-2026 tonal claim is extrapolated.
6. **The swing of the dembow shaker** ("about 50% swing", MusicRadar) is ambiguous between straight and a mid setting ([groove.md](groove.md)).
7. **Harmony vocabulary of bachata and bolero is craft from the repertoire**: v1 found no musicological source. Its rules are `[guide]`.
8. **Workflow sources for bolero and balada** (song written first, then arranged) were not found in this pass.
9. **New check ids proposed:** `groove.cell_match`, `bass.range`, `detail.device_kinds`, `form.section_types`.
10. **The engine has `bongo` and `conga` drum voices since 2026-11-26** (engine/techno.py, built for techno). The v1 mapping in [palette.md](palette.md) predates them; they are drum-machine voices and have not been judged as an acoustic bongó.
