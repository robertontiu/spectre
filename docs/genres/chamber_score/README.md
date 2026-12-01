# Chamber score (`chamber_score`): genre index

The v2 genre configuration for the cinematic chamber score, whimsical and nostalgic (the small acoustic scores of animation and indie film, blended with the close, repeating piano of neo-classical music), converted from the v1 brief [docs/CHAMBER_SCORE.md](../../CHAMBER_SCORE.md) (researched 2026-11-24 and 2026-11-25 for session 015, "Again, Again"). Written 2026-11-30. Spec: [docs/V2.md](../../V2.md). Shared craft: [docs/steps/](../../steps/README.md).

Names: the v2 genre id is `chamber_score`. The v1 engine keeps `chamberscore` in `engine/genres.json` (master, `master_by_strand`), `engine/eqmaps.json` and the targets `chamberscore_ref` and `chamberscore_piano`.

Evidence labels as in [docs/steps/README.md](../../steps/README.md): **[V]** verified in this session (2026-11-30), **[B]** from memory, **[R]** sourced or measured in this repository (the carried v1 text keeps its own labels: [M] measured, [S] a named source, [P] a producer's EQ map, [H] hand-tuned), **[I]** inference, **hand-tuned**.

## Files

| File | What |
|---|---|
| [workflow.md](workflow.md) | the verified step order, the merge, the two skipped steps and where their content goes, loop-backs, priority, where the bass lives |
| [brief.md](brief.md), [song.md](song.md), [harmony.md](harmony.md), [melody.md](melody.md), [form.md](form.md), [parts.md](parts.md), [palette.md](palette.md), [performance.md](performance.md), [mix.md](mix.md), [holistic.md](holistic.md), [master.md](master.md) | the genre config per step |
| [groove.md](groove.md), [detail.md](detail.md) | short files: the step is skipped; they say where its knowledge lives |
| [review/](review/) | reviewer goals per step, from the `[judge]` rules |
| [reference.md](reference.md) | carried whole from v1: configuration, the choice of style, granularity (idioms, timeline, schools, the shared core, the element table, what changed over time), current practice 2024-2026 with the engine gaps, catalogue measurements, sources |
| [voice.md](voice.md) | carried from v1: what a voice may do here. Read only in `voice` mode |

## Granularity basis (V2 2.3)

Why this is its own genre: **workflow** (score first: themes, then form, then orchestration as the main step, with Groove and Detail skipped: [workflow.md](workflow.md)) and **measured targets** (`chamberscore_ref`, 30 albums, 544 tracks; release loudness -15 to -20 LUFS; dynamic complexity 5.2-7.5 against 3.6 for pop rock; a top that falls away steeply above 2 kHz; the dynamic master path: [reference.md](reference.md)).

Strands inside it that the rule could separate (not split here; reported):
- **`piano` (felt and neo-classical piano):** its measured target differs by more than any other strand in the repository (12-13.5 dB darker at 4-12.5 kHz, 4-5.5 dB heavier at 125-400 Hz, its own curve on 150 tracks), and its form differs (repeating patterns, no climax required). Its workflow probably differs too (the sound of one piano and its room comes first) but that is [I]. It qualifies on measured targets. Kept as a strand with its own master settings.
- **The trailer hybrid** that v1 measured as a contrast is now its own genre, [cinematic_hybrid](../cinematic_hybrid/README.md).
- Schools (Hollywood, European, Japanese) and the game and minimalist idioms differ inside the data's spread: orchestration choices and a loudness nudge, not genres.

## Where the v1 knowledge went

| v1 section (docs/CHAMBER_SCORE.md) | Now in |
|---|---|
| Configuration | [reference.md](reference.md) (whole); values as targets in [brief.md](brief.md), [form.md](form.md), [mix.md](mix.md), [master.md](master.md) |
| The mastering decision | [master.md](master.md) |
| Which style, and why | [reference.md](reference.md) (whole); [brief.md](brief.md) |
| The idiom: what makes a childhood montage | [form.md](form.md) (whole); rules in [melody.md](melody.md), [form.md](form.md), [performance.md](performance.md) |
| Instruments and roles | [parts.md](parts.md) (whole) |
| Harmony | [harmony.md](harmony.md) (whole) |
| Form, in engine terms | [form.md](form.md) (whole) |
| Mixing and recording practice | [mix.md](mix.md) (whole) |
| Voices | [voice.md](voice.md) (whole). **Changed:** every voice is opt-in by the prompt (V2 section 9) |
| Nearest wrong feelings | [brief.md](brief.md) (whole); the sounds derived from them in [palette.md](palette.md) |
| Engine mapping | [palette.md](palette.md) (whole) |
| Layering: "orchestration is the mix", layer roles | [parts.md](parts.md) (whole) |
| Layering: EQ map, glue, where Spectre stands, how to build it | [mix.md](mix.md) (whole) |
| Era assessment of the master target | [master.md](master.md) (whole) |
| Granularity A-D | [reference.md](reference.md) (whole) |
| Granularity E (mastering by subdivision), F (master targets) | [master.md](master.md) (whole) |
| Granularity G (current practice, engine gaps, what could not be sourced) | [reference.md](reference.md) (whole) |
| Catalogue measurements; Sources | [reference.md](reference.md) (whole) |
| LESSONS.md, session 015 and the remix pass | [melody.md](melody.md), [palette.md](palette.md), [performance.md](performance.md), [mix.md](mix.md), [master.md](master.md), [voice.md](voice.md) |

## Instrument roles and the librarian's ranked candidates

From [docs/v2/instrument-research.md](../../v2/instrument-research.md) section 3, `chamber_score` (licences verified there; the ranking from before the measurement).

**What the pool plays** (`engine/genres/chamber_score/pool.json`, librarian 2026-12-01). Sampled where the candidate was rated positive (V2 8.4, by measurement or by hand with the reason; the numbers are each library's `bank.ratings` in `engine/third_party.json`), with the own synth as the fallback: `piano` (`piano.grand.headroom`), `strings_section` (`strings.ensemble.vsco`), `flute` (`flute.vsco`), `oboe` (`oboe.vsco`), `horn` (`horn.vsco.sus`), `contrabass` (`contrabass.vsco`), `solo_cello` (`cello.solo.bigcat`), `glockenspiel` (`glockenspiel.vcsl`), `harp` (`harp.vcsl`). Own synths: `clarinet`, `bassoon`, `vibraphone`, `solo_violin`, `solo_viola`, `celesta`. Every weak, unmeasured or missing candidate is under the pool's `wanted` with its measured reason or the search. Against the ranking: the VSCO contrabass plays, not Meatbass (its bowed bass rated weak: the bow speaks in 0.58 s); the VSCO solo violin was rated negative (the own `violin` keeps the solo), the VSCO clarinet weak and the bassoon weak (the blind phrase went to the own synth), the VCSL vibraphone weak (its soft-mallet attack); the hall keeps the engine reverb (the Aachen AIR database has no concert hall).

| Role | Ranked candidates | Engine instrument today |
|---|---|---|
| piano, felt | `headroom_piano` > `salamander_grand` > `vcsl` > `own_synth` | `piano` (`felt`): usable, weak in close-up: the genre's first engine gap |
| solo violin | `own_synth` > `vsco2ce` > `iowa_mis` | `violin` (the samples have no legato or ornaments: keep the synth for leads) |
| solo viola | `own_synth` > `iowa_mis` | `viola` |
| solo cello | `bigcat_cello` > `own_synth` > `iowa_mis` | `cello` |
| contrabass | `meatbass` > `vsco2ce` > `iowa_mis` | none solo (`strings_section` `basses` since 2026-11-26) |
| strings section | `vsco2ce` > `own_synth` | `strings_section` |
| harp | `vcsl` > `vsco2ce` > `etherealwinds_harp` | none (stand-ins) |
| celesta | `own_synth` > `musescore_general` | `celesta` |
| glockenspiel | `vcsl` > `vsco2ce` > `own_synth` | `glockenspiel` |
| vibraphone | `vcsl` > `iowa_mis` > `own_synth` | `vibraphone` |
| flute | `vsco2ce` > `iowa_mis` | `woodwind` (since 2026-11-26) |
| clarinet | `vsco2ce` > `iowa_mis` > `freepats_misc` > `philharmonia` | `woodwind` |
| oboe, bassoon | `vsco2ce` > `iowa_mis` | `woodwind` |
| horn | `vsco2ce` > `iowa_mis` | `brass` `horns` (since 2026-11-26) |
| hall reverb | `voxengo_ir` > `aachen_air` > `own_synth` | `hall` return (since 2026-11-26) |

Roles of the idiom the librarian did not rank for this genre: acoustic guitar (own `acguitar`; no clean steel-string set), music box (own `musicbox`), muted trumpet, marimba, harpsichord, timpani and recorder (present in the role lists of `vsco2ce` and `vcsl`), accordion (`freepats_accordion` in other genres' rows; own `accordion`), brushes. No candidate at all: ukulele, toy piano, whistle, melodica, harmonium.

The v1 engine mapping in [palette.md](palette.md) predates the orchestra build of 2026-11-26: woodwinds, brass, a contrabass section, timpani, a cymbal swell and the hall now exist.

## Lead modes (V2 section 9)

- **`instrument` (default).** A piano or a whimsical lead (glockenspiel, celesta, vibraphone, violin, clarinet or flute, a whistle stand-in) carries the theme, and the theme is passed around. No voice at all.
- **`vocal_ready`.** Unusual here (the idiom is instrumental). If asked: no theme instrument in the sections the voice will take; the guide melody in a child-singable range; the struck colours kept out of 300 Hz-3 kHz there.
- **`voice` (experimental, only if the prompt asks).** [voice.md](voice.md). Session 015 tried a soft hum over slow piano in 3 and dropped it: it read as a lullaby.

## Open issues

1. **Bar counting in triple meter.** A waltz bar is 12 engine steps, so 4 waltz bars are 3 engine bars ([form.md](form.md)). Every check that counts bars (`form.bar_counts`, `harmony.phrase_grid`, `loops.run_bars`, `events.drought_bars`, `melody.phrase_rests`) must count musical bars from the declared meter, or it misreads this genre. **Status (2026-12-01):** `form.bar_counts`, `harmony.phrase_grid` and `melody.phrase_rests` count bars of the declared metre (`brief.metre`, then the locked `marks.metre`: engine/checks/music.py `metre_of`), and `form.bar_counts` takes the total from the tempo map; `loops.run_bars` and `events.drought_bars` count engine bars on purpose (their limits are durations) and say so in their note.
2. **Who owns light percussion when Groove is skipped?** Brushes, a shaker or a few claps are written in Parts here ([workflow.md](workflow.md)); the ownership diff must allow that, or the `groove` layer needs an owner.
3. **Palette runs after Parts**, so `melody.range` and `parts.range` need instrument ranges before any palette layer exists. Proposed: the pool carries ranges per role; Parts assigns roles; Palette then chooses the source and articulation set for each role ([palette.md](palette.md)).
4. **The instrument family is chosen before the theme** in at least one school [V: [workflow.md](workflow.md)]. Placed in the Brief's `ensemble` field, not as a row change.
5. **The `piano` strand qualifies as its own genre on measured targets.**
6. **`master.dynamic_complexity` is proposed as a new check** on the one dynamics measure the genre has data for; it needs Essentia's algorithm or an equivalent.
7. **No PLR, LRA or true-peak data exist for commercial score and piano albums; no tempo census; nothing measured after 2022.**
8. **Engine gaps that matter, in v1's order:** the piano's top end and close-up detail; a dynamic master path (built: `dynamics` keep); harp, toy piano, marimba, harmonium; piano mechanism noise; stereo only.
9. **New check ids proposed:** `melody.diatonic_share`, `form.tempo_map`, `parts.kit_absent`, `mix.bus_compression`, `mix.fx_allowed`, `master.dynamic_complexity`.
10. **Song already carries 10 shared `[judge]` goals** (Harmony 4, Melody 4, Song 2); this genre adds 2 in those files.
