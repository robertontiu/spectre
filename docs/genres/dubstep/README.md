# Dubstep (v2 genre config)

Genre id `dubstep`. Modern dubstep (2015-2026) and its strands; the bass is the lead instrument. Written 2026-11-30 from the v1 brief `docs/DUBSTEP.md` (researched 2026-11-25) for the v2 build ([docs/V2.md](../../V2.md)). A flat genre: nothing here is inherited from another genre (the v1 EQ map's `"inherit": "hiphop"` is a v1 mechanism; the v2 pool and checks must list every role).

## Index

| File | What |
|---|---|
| [workflow.md](workflow.md) | the verified step order, merges, skips, loop-backs, priority, where the bass lives |
| [brief.md](brief.md), [palette.md](palette.md), [loop.md](loop.md), [groove.md](groove.md), [melody.md](melody.md), [harmony.md](harmony.md), [parts.md](parts.md), [form.md](form.md), [detail.md](detail.md), [mix.md](mix.md), [holistic.md](holistic.md), [master.md](master.md) | genre knowledge per step: rules `<step>.dubstep.R<n>`, shared rules configured or overridden, checks needed |
| [performance.md](performance.md) | not run; says where its content lives |
| [review/](review/) | reviewer goals per step, derived from the `[judge]` rules |
| [reference.md](reference.md) | the whole v1 research, unchanged: timeline, strands, sound design, drums, layering and EQ map, catalogue measurements, mastering per subdivision, bleeding edge, a worked brief, engine mapping, sources |

No `song.md`: the genre does not use the Song merge.

## Granularity: why this is its own genre

Both tests of V2 2.3 are met.
- **Workflow:** sound-design-first, with Palette as a separate step before a Groove+Melody loop, Performance folded into Palette, and a resampling loop-back. No other genre has this order ([workflow.md](workflow.md)).
- **Measured targets:** its own tonal curves from the open catalogue (`dubstep_2015`, 927 tracks, and five era and strand curves), the loudest loud sections of any club genre measured (-6 LUFS previews against trance -7.5, trap -9.2), tempo 140-150 in half time, length 3:30-4:30 ([reference.md](reference.md) "Catalogue measurements").

**Strands are not split into genres.** Their workflow is the same except for one reordering (Harmony before Loop in `melodic` and `colour`), and their differences are measured as master settings and tonal curves (`master_by_strand`), which is what a strand is. If the melodic strand is produced often, its Song-like front end may justify a split later; today there is one dubstep session (017) and no evidence for it.

## What came from the v1 doc, and where it is now

| v1 section (`docs/DUBSTEP.md`) | Now in | Changed? |
|---|---|---|
| Configuration table | brief.md (tempo, length, strand), groove.md (meter), form.md (form, rate of change), mix.md (low end, how loudness is reached), master.md (master) | values unchanged; the -8 LUFS target is no longer "untested" (engine test of 2026-11-26, MANUAL.md) |
| The tradition and the timeline; the shared core | reference.md; the core's hard items are `[tool]` rules (groove.dubstep.R1, palette.dubstep.R1, detail.dubstep.R1, mix.dubstep.R3) | unchanged |
| Sound design: the bass in depth | palette.md rules R1-R15 and reference.md (the full table) | unchanged; the rules add thresholds, each marked hand-tuned |
| Drums | groove.md (patterns, timing by strand), palette.md (snare body, kick), detail.md (build), mix.md (kick and snare EQ) | swing and lateness ranges in ms and percent are new and hand-tuned (v1 gave words) |
| Layering and EQ carving (layer roles, EQ map, glue, low and top end facts, imperfection, census, remix table) | palette.md, parts.md (atmosphere, census), mix.md; the tables whole in reference.md; the map itself stays `engine/eqmaps.json` `dubstep` | unchanged |
| Strands of the modern era; elements shared or varying | brief.md (strand list and ranges), groove.md (drums by strand), harmony.md, parts.md, master.md; whole in reference.md | "wook" bass stays unsourced and out |
| Arrangement, length and versions | form.md | unchanged |
| Vocals (standing rule 15) | "Lead mode" below; reference.md | **changed:** v1 used chopped voices by default; V2 section 9 makes any voice opt-in, so the pre-drop call and chops default to instrumental stand-ins (detail.md) |
| Catalogue measurements | master.md (settings), brief.md (ranges); whole in reference.md | unchanged |
| Mastering per subdivision | master.md; whole in reference.md | master.dubstep.R1 adds a band on the drop's short-term loudness from the engine test |
| Bleeding edge (2024-2026) | brief.dubstep.R6 points to reference.md | unchanged |
| The strand for this brief (session 017) | reference.md as a worked example; its lessons feed brief.dubstep.R3-R5, form.dubstep.R8, R10, palette.dubstep.R13 | no longer a default |
| Nearest wrong feelings, nearest wrong sounds | brief.dubstep.R4, palette.md "Nearest wrong sounds", melody.dubstep.R4 | unchanged |
| Engine mapping | reference.md; the pool table below | the v2 pool (`engine/genres/dubstep/pool.json`) holds the instruments |
| Sources | reference.md | unchanged |

Also carried: [LESSONS.md](../../LESSONS.md) session 017 and its revision (palette R7, R11-R13; detail R1, R6, R7, R9; mix R8, R9; master R7; holistic R2, R3), "Unison and feedback blur rhythm in FM", "Put roughness only in the voice that panics"; [MANUAL.md](../../MANUAL.md) "Mastering a loud drop" and "Bass music, fitted" (palette R4, R5; mix R4, R5; master R1, R3, R4); [MASTERING.md](../../MASTERING.md) genre table and era targets (master.md).

## Instrument roles and pool candidates

From [docs/v2/instrument-research.md](../../v2/instrument-research.md) "dubstep" (rankings by licence and content only, from before the measurement of V2 8.4).

**What the pool plays** (`engine/genres/dubstep/pool.json`, librarian 2026-12-01). Sampled where the candidate was rated positive (V2 8.4, by measurement or by hand with the reason; the numbers are each library's `bank.ratings` in `engine/third_party.json`), with the own synth as the fallback: `piano` (`piano.grand.headroom`), `strings` (`strings.ensemble.vsco`), `acoustic_snare` (`kit.rock.naked`). Own synths: `sub`, `upper-bass`, `midbass`, `kick`, `drum_machine`, `snare`, `hats`, `lead`, `pad`, `fx`, `riser`, `808`. Every weak, unmeasured or missing candidate is under the pool's `wanted` with its measured reason or the search. The intro piano is the Headroom piano, not the Salamander; the acoustic snare layer is Naked Drums' snare (rated positive; the kit as a whole weak).

| Role (EQ-map role) | Ranked candidates | Notes |
|---|---|---|
| sub (`sub`) | `own_synth` | engine `sub` |
| growl and other mid-bass (`upper-bass`, `bass`) | `own_synth` | presets `growl`, `riddim`, `wobble`, `reese`, `screech`; voices `fmgrowl`, `wavetable`, `polysynth`, `sampler` (resampling), `vowel`, `vocoder`, `resonator`; fitted to 118 CC0 and CC BY references |
| drum machine (`kick`, `snare`, `clap`, `hats`) | `own_synth` | presets `kick`, `snare`, `clap`, `hats`; `snare909`, `clap909`, `metalhat`, `ride909` |
| acoustic snare layer (`snare`) | `naked_drums` > `vcsl` > `own_synth` | a layer under the 200 Hz body, never the body itself |
| pads, leads (`pad`, `choir`, `lead`) | `own_synth` | `supersaw` model 2 for the melodic strand; `granular`, `shimmer` for beds |
| intro piano (`keys`) | `salamander_grand` > `upright_kw` > `own_synth` | melodic strand intros |
| intro strings (`strings`) | `vsco2ce` > `own_synth` | |
| fx (`texture`, transitions) | `own_synth` | `"fx_model": 2` |

"All electronic roles: synthesis is the genre" (instrument-research.md section 5). No electronic drum-machine sample set with a clean licence was found.

## Lead mode (V2 section 9)

- **`instrument` (default):** the lead is the mid-bass. Role `lead` in checks means the `upper-bass` voice or voices. No voice is used: v1's chopped vocal phrases, pre-drop calls and choirs are replaced by instrumental stand-ins (a bass stab, an FX one-shot, the wordless `vox` tract counts as a voice and is not used either).
- **`vocal_ready`:** meaningful in the `melodic` strand (and for a hook over intro and breakdown elsewhere). No topline instrument is cast; the guide melody is exported as MIDI; the 300 Hz-3 kHz window is kept open in the sections that carry it (parts.general.R8). **The drop's bass stays**: it is the drop's subject and a voice does not replace it. This is this config's reading of "no lead instruments at all" and is listed under open issues.
- **`voice` (opt-in, experimental):** chopped, pitched phrases of a few words, a pre-drop call, a hook in the `melodic` strand; formant-shifted voices are idiomatic and the engine cannot shift formants independently of pitch (reference.md "Vocals", "Engine mapping" gap 9). The voice docs plug in and the orchestrator adds the Performance step for the voice. In the drops the voice answers the bass; it replaces a topline lead, not the bass.

## Rule counts

| Step | [tool] | [judge] | [guide] | [judge] shared + genre |
|---|---|---|---|---|
| brief | 2 | 2 | 3 | 6 + 2 |
| palette | 7 | 3 | 5 | 3 + 3 |
| loop | 3 | 2 | 1 | 3 + 2 |
| groove | 6 | 2 | 3 | 3 + 2 |
| melody | 2 | 1 | 2 | 4 + 1 |
| harmony | 2 | 1 | 2 | 4 + 1 |
| parts | 3 | 1 | 2 | 4 + 1 |
| form | 4 | 3 | 3 | 5 + 3 |
| detail | 4 | 2 | 3 | 4 + 2 |
| mix | 5 | 2 | 4 | 4 + 2 |
| holistic | 1 | 0 | 2 | 4 + 0 |
| master | 5 | 1 | 2 | 3 + 1 |
| performance | 0 | 0 | 0 | not run |

96 rules. The Loop reviewer applies the loop, groove and (when a theme exists) melody goals together: 3+2, 3+2 and 4+1 across three docs.

## Open issues

1. **Which layer holds the bass riff.** This config puts it in `groove` (V2: "bass in Groove") and keeps `melody` for themes, with a `hook_ref`. V2's "Loop[G+M]" could also be read as "the riff is the melody". One copy of each note is the reason for the choice; the orchestrator should confirm.
2. **Workflow row changes proposed** in [workflow.md](workflow.md): Parts kept as a light step; Harmony before Loop for `melodic` and `colour`; an added loop-back Form → Loop.
3. **`vocal_ready` in a bass-led genre** (above).
4. **The riddim strand's -7 LUFS** in `engine/genres.json` gave a -5.3 LUFS drop in the engine test, above the band of master.dubstep.R1. The research and the test are followed (AGENTS.md rule 9): the master backs off until the drop is at or under -6.0. The JSON value should be revisited.
5. **Unmeasured for the genre:** PLR, LRA, width and true peak of releases by strand; the deep / 140 scene after 2010; everything after 2021 (AcousticBrainz ends in 2022). The checks that need them are `warn` with hand-tuned values.
6. **New checks** proposed here need building and calibration on session 017 before they are set to `error`: `groove.halftime_backbeat`, `bass.sub_fundamental`, `clarity.sub_purity`, `palette.mod_synced`, `palette.timbre_motion`, `palette.snare_body`, `palette.kick_sub_tuning`, `bass.sub_follows_riff`, `bass.rate_in_palette`, `bass.riff_gaps`, `melody.hook_ref`, `parts.drop_clearance`, `form.drops`, `form.second_drop_differs`, `detail.predrop_gap`, `detail.drop_impact`, `detail.long_loop_motion`, `mix.sub_duck`, `mix.premaster_density`, `mix.width_by_band`, `master.loud_section_lufs`, `brief.sub_root_range`.
7. **Swing and lateness numbers** for the UK strands (54-62%, 5-20 ms) are hand-tuned: the source gives "slightly late" and "swung". A measurement of deep dubstep drum timing would replace them.
8. **Still open in the engine:** formant shift on voices; wavetable warp modes; time-stretch in the sampler; a modulated downsampler (reference.md "Engine mapping").
