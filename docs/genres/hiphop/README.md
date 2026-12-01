# Hip hop (v2 genre config)

Genre id `hiphop`. Beats in the hip hop family: streaming trap (the default), drill, rage and the 2020s underground waves, boom-bap (golden-age and revival), G-funk, lo-fi. Written 2026-11-30 from the v1 briefs `docs/HIPHOP.md` (researched 2026-11-24/25) and `docs/CRAFT.md` for the v2 build ([docs/V2.md](../../V2.md)). A flat genre: nothing is inherited.

## Index

| File | What |
|---|---|
| [workflow.md](workflow.md) | the verified order, the two schools (loop first, drums first) and their visit plans, loop-backs, priority, where the bass lives |
| [brief.md](brief.md), [loop.md](loop.md), [palette.md](palette.md), [harmony.md](harmony.md), [melody.md](melody.md), [groove.md](groove.md), [parts.md](parts.md), [form.md](form.md), [performance.md](performance.md), [detail.md](detail.md), [mix.md](mix.md), [holistic.md](holistic.md), [master.md](master.md) | genre knowledge per step: rules `<step>.hiphop.R<n>`, shared rules configured or overridden, checks needed |
| [review/](review/) | reviewer goals per step, derived from the `[judge]` rules |
| [reference.md](reference.md) | the whole v1 research, unchanged: HIPHOP.md (Part 1) and CRAFT.md (Part 2) |

No `song.md`: the genre does not use the Song merge.

## Granularity: why this is its own genre, and what is a strand

- **Workflow:** loop-first with a three-layer Loop (sounds, chords, motif: the stand-in for a sample) and a Groove step that may start; no other genre has the ⇄ between a melodic loop and the drums in this form ([workflow.md](workflow.md)).
- **Measured targets:** its own curves (`hiphop_2015`, 347 tracks; `trap_2015`, 463), -10.5 LUFS, the narrowest stereo image measured, two tempo pockets (about 90, and 130-150 felt at 70).

**Strands kept inside the genre:** trap, the drill branches, rage, pluggnb, jerk, phonk, cloud rap: one workflow, and their measured targets are within 1-2 dB of `hiphop_2015` or do not exist (reference.md C, D, E).

**A split the evidence would support, not made here:** golden-age boom-bap meets V2 2.3's measured-targets test: about 4 dB quieter (-14.5 against -10.4 LUFS), 3-4.5 dB heavier at 97-183 Hz, 3-6 dB darker above 6.4 kHz, a minute longer, swung where trap is straight; the engine already has separate master configurations (`hiphop_golden`, `boombap`). Its workflow is this genre's (loop first, sample school). It is kept as strands (`golden`, `boombap`), as jazz keeps its 1960s and Christmas strands as mastering variants, because the assignment is one `hiphop` genre and no boom-bap session exists since 001 to pilot a split. **For the owner or orchestrator to decide**: `hiphop_boombap` as its own genre would mostly be a copy of this folder with the `golden`/`boombap` values as defaults.

**Moved out:** the folk-fusion strands (v1 `folkfusion`, `ua_ethno`, `lv_folkpop`, `ro_fusion`) are the Romanian, Latvian and Ukrainian genres in v2. Their trap side is this genre's streaming-trap column; their rows stay in reference.md.

## What came from the v1 docs, and where it is now

| v1 section | Now in | Changed? |
|---|---|---|
| HIPHOP "Configuration" | brief.md (tempo, length, strands), groove.md (meter), form.md (form, rate of change), mix.md (low end, width, lead level), master.md (loudness, dynamics, master) | values unchanged. "Role" (room for a rapper) is now the `vocal_ready` mode; in `instrument` mode a lead plays there |
| "The decision: `hiphop`, unchanged" | master.md (the -1 dBTP ceiling, the open -9 LUFS test); reference.md | unchanged; the default target has been `hiphop_2015` since 2026-11-25, as the section's own revision says |
| "Aggressive hip hop: what changes" | brief.hiphop.R3; palette.hiphop.R4; parts.hiphop.R3; detail.hiphop.R4; mix.hiphop.R6, R9; master.hiphop.R6 | unchanged |
| "Mixing the voice" | mix.hiphop.R3, R11; performance.md "Lead modes"; whole in reference.md (chains, levels, checks) | **changed:** voices are opt-in (V2 section 9); the chains apply only in `voice` mode |
| "Layering and EQ carving" (layer roles, EQ map, glue, where Spectre stands, how to build it) | palette.md (the table, R1-R5), loop.hiphop.R2, groove.hiphop.R6, mix.md; whole in reference.md; the map stays `engine/eqmaps.json` `hiphop` | unchanged; "the engine has no buses yet" is out of date and marked in reference.md |
| "Era assessment of the master target" | master.md, mix.general.R1 configured; whole in reference.md | unchanged |
| "Granularity" A (dimensions), B (shared core) | this README; groove.hiphop.R1, mix.hiphop.R4, form.hiphop.R1; holistic.hiphop.R1 | unchanged |
| C (waves), D (scenes, drill) | brief.md (strand table), groove.md (patterns by strand), palette.md, harmony.md, melody.md; whole in reference.md | unchanged |
| E (mastering per subdivision), H (which brief uses what) | master.md | unchanged |
| F (bleeding edge) | brief.hiphop.R4 points to reference.md; palette.hiphop.R8, R9; form.hiphop.R7 | unchanged |
| G (engine mapping), I, "Unsourced" | reference.md; the pool table below; "unsourced" values are marked craft or hand-tuned in each rule | unchanged |
| CRAFT 1 (groove), 2 (drums), 3 (808) | groove.md | craft values kept and marked as craft (unsourced) |
| CRAFT 4 (harmony, melody) | harmony.md, melody.md, brief.hiphop.R6 | unchanged |
| CRAFT 5 (sound) | palette.md, performance.hiphop.R6 | unchanged |
| CRAFT 6 (arrangement), 7 (transitions) | form.md, detail.md | unchanged |
| CRAFT 8 (mix and master) | mix.hiphop.R2, R5, R10; master.md (lo-fi) | unchanged |

Also carried: [LESSONS.md](../../LESSONS.md) sessions 001-006, 008 and 011 as cited in the rules (tuning before EQ, the culture's rhythm over a trap grid, the phone's static band).

## Instrument roles and pool candidates

From [docs/v2/instrument-research.md](../../v2/instrument-research.md) "hiphop" (rankings by licence and content; the ranking from before the measurement of V2 8.4).

**What the pool plays** (`engine/genres/hiphop/pool.json`, librarian 2026-12-01). Sampled where the candidate was rated positive (V2 8.4, by measurement or by hand with the reason; the numbers are each library's `bank.ratings` in `engine/third_party.json`), with the own synth as the fallback: `piano` (`piano.upright.kw`), `electric_piano` (`ep.rhodes.jrhodes3d`), `bass` (`bass.electric.growlybass`), `upright_bass` (`bass.upright.meatbass.pizz`), `strings` (`strings.ensemble.vsco`). Own synths: `kit`, `pad`, `brass_stabs`, `vibraphone`, `pluck`, `808`. Every weak, unmeasured or missing candidate is under the pool's `wanted` with its measured reason or the search. Against the ranking: Growlybass, not FreePats' electric bass (rated negative: nothing above A2); the VSCO staccato trumpet was rated weak for the brass stabs; Naked Drums is rated weak as a kit and `gogodze2` was not tried, so the kit stays own.

| Role (EQ-map role) | Ranked candidates | Notes |
|---|---|---|
| 808 bass and drum machine (`808`, `kick`, `snare`, `clap`, `hats`) | `own_synth` | no clean-licence drum-machine set was found; engine `808`, `kicksub`, `kickclick`, `snare`, `handclap`, `metalhat` |
| acoustic drum breaks, boom-bap (`kick`, `snare`, `hats`) | `gogodze2` > `naked_drums` > `big_rusty` > `own_synth` | through record colour (`srr`, `bitcrush`, `lofi`) for `golden` |
| piano (`keys`) | `upright_kw` > `salamander_grand` > `headroom_piano` > `own_synth` | |
| electric piano (`keys`) | `jrhodes3d` > `greg_sullivan_ep` > `own_synth` | |
| electric bass (`bass`) | `freepats_ebass` > `growlybass` > `own_synth` | boom-bap, G-funk |
| upright bass (`bass`) | `meatbass` > `own_synth` | jazz-sample strands |
| strings (`strings`, `pad`) | `vsco2ce` > `own_synth` | |
| brass stabs (`lead`, `pad`) | `vsco2ce` > `musescore_general` > `own_synth` | the engine has no brass model (reference.md G 6) |
| vibraphone, bells (`pluck`, `lead`) | `vcsl` > `own_synth` | |
| vinyl, tape noise (`texture`) | `own_synth` | |
| synth leads, pads (`lead`, `pad`) | `own_synth` | `supersaw` model 2, `polysynth`, `bell`, `lead` |

## Lead mode (V2 section 9)

- **`instrument` (default):** a lead instrument carries the hook, and usually the verses in a thinner form. This is the largest change from v1, whose beats left the verses empty for a rapper. Performance is a full step.
- **`vocal_ready`:** the genre's classic product, a beat for a rapper or singer. No lead instrument; the 300 Hz-3 kHz window open in verses (parts.hiphop.R1); a guide melody exported as MIDI for a sung hook (for rap there may be none: the brief says so, and `performance.vocal_ready` then checks only that no lead sounds); fills between where phrases would be.
- **`voice` (opt-in, experimental):** the voice replaces the instrument lead in the hook: a sung or chanted fragment, ad-libs, chops, a choir pad (reference.md "Mixing the voice"). The engine does not rap and has no Auto-Tune effect (reference.md G 2, 3). The svs voices may not be used on a political subject (session 011).

## Rule counts

| Step | [tool] | [judge] | [guide] | [judge] shared + genre |
|---|---|---|---|---|
| brief | 1 | 2 | 3 | 6 + 2 |
| loop | 2 | 2 | 1 | 3 + 2 |
| palette | 5 | 1 | 4 | 3 + 1 |
| harmony | 2 | 1 | 2 | 4 + 1 |
| melody | 3 | 1 | 2 | 4 + 1 |
| groove | 7 | 2 | 5 | 3 + 2 |
| parts | 2 | 1 | 2 | 4 + 1 |
| form | 3 | 2 | 2 | 5 + 2 |
| performance | 3 | 1 | 3 | 6 + 1 |
| detail | 2 | 1 | 2 | 4 + 1 |
| mix | 5 | 1 | 5 | 4 + 1 |
| holistic | 1 | 0 | 1 | 4 + 0 |
| master | 5 | 1 | 3 | 3 + 1 |

92 rules. The Loop reviewer applies loop, palette, harmony and melody goals together (5 + 4 + 5 + 5 across four docs); each doc stays at or under 8.

## Open issues

1. **The ⇄ needs planned visits in the manifest.** The drums-first school runs Loop and Groove twice each ([workflow.md](workflow.md)); the queue should not count those as reopenings. `either_order` alone does not express it.
2. **Workflow row change proposed:** Parts kept as a light step.
3. **Boom-bap as its own genre** (above).
4. **Craft values without a source**, kept and marked: the swing percentages, placement in ms, velocity bands (CRAFT 1), the 85-100 boom-bap window, the rate of change, "drums on top". A measurement of swing and placement on reference beats would replace them.
5. **Not sourced or measured:** tempos for rage, plugg, Chicago drill, phonk; drill's tonal balance and loudness; everything tonal after 2021; loudest-section loudness and true peaks per subdivision.
6. **Open from v1:** the louder `hiphop` master (about -9 LUFS) untested; no Auto-Tune effect, no rapped voice, a fixed master clipper, no tunable cowbell, no brass model (reference.md G).
7. **New checks** to build and calibrate on sessions 001-006 and 011: `groove.backbeat_share`, `groove.roll_target`, `bass.in_key`, `bass.glides`, `palette.bass_harmonics`, `palette.kick_tail`, `palette.texture_lpf`, `harmony.loop_form`, `melody.motif_length`, `melody.small_changes`, `performance.repeat_variation`, `performance.glide_range`, `detail.section_setup`, `detail.dropout_depth`, `mix.drums_on_top`; shared with dubstep: `bass.sub_fundamental`, `palette.kick_sub_tuning`, `master.loud_section_lufs`.
8. **Felt bars (built 2026-12-01):** `form.bar_counts` counts felt bars with `felt_bar` {"halftime": 2} from the pocket (`brief.pocket`, a genre brief key, or `groove.marks.pocket`; a section may set its own), so a verse of 16 felt bars is 32 written bars at 140. `loops.run_bars` and `events.drought_bars` still count engine bars (their limits are calibrated as durations).
