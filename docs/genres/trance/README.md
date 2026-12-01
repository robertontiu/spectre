# Trance (`trance`): genre docs for v2

The v2 conversion of the v1 brief `docs/TRANCE.md` (researched 2026-11, extended to 2026-11-25). Written 2026-11-30. One flat genre: nothing here is inherited from another genre (V2 2.3).

## Index

| File | What |
|---|---|
| [workflow.md](workflow.md) | the verified step order, merge, loop-backs, priority, where the bass lives, the V2 row checked |
| [brief.md](brief.md) | strands, cut (extended or radio), sub-era, tempo and length, lead mode, wrong feelings |
| [song.md](song.md), [harmony.md](harmony.md), [melody.md](melody.md) | the merged first musical step and its two layers |
| [palette.md](palette.md) | the layer blueprint, stacks, nearest wrong sounds |
| [groove.md](groove.md) | the grid, the bass between the kicks |
| [parts.md](parts.md), [form.md](form.md), [detail.md](detail.md), [performance.md](performance.md) | |
| [mix.md](mix.md), [holistic.md](holistic.md), [master.md](master.md) | |
| [review/](review/) | one reviewer doc per step config, derived from its `[judge]` rules |
| [reference.md](reference.md) | the v1 brief, carried whole: every measurement, table and source |

`reference.md` is not a step doc. The docs lint should treat it as an annex (no rule IDs).

## Why trance is its own genre (V2 2.3)

- **Workflow:** song-first (a theme and its chords before any sound), a heavy Palette of stacks, a form that is the break routine. Techno and psytrance are loop-first with no theme.
- **Measured targets:** `trance_2015` against `techno_2015`: 7.4 dB less at 32-97 Hz; against `psytrance_2015`: 3.5-5 dB less at 40-125 Hz; tempo median 138; extended mixes median 6:34 [R: reference.md C, J; docs/MASTERING.md "Era targets"] [M].

**Strands stay strands.** They share the workflow and differ by settings: loud sections from -7.3 (hard) to -10.5 (melodic-techno crossover), tempo 124-158. **The radio edit is a cut, not a genre** (changed from v1's `trance_radio`): the same workflow, sound and master; only length and form differ. **Split off:** the psy-adjacent strand is the genre `psytrance` (a different workflow and +5.6 dB at 32-97 Hz). **Out of scope:** pop-trance (a pop genre's song form).

A possible later split: the hypnotic and raw strands may be loop-first (workflow.md, last row). No workflow source and no tagged recordings with data exist for them yet, so both tests fail for now.

## What came from the v1 brief, and where it went

| v1 section | Now in |
|---|---|
| Configuration | brief.md (length, tempo, cut), groove.md (meter), form.md (form, rate of change), master.md (loudness, master); whole in reference.md |
| The tradition and the references | reference.md (history; artists as craft schools) |
| Tempo and groove; Bass: offbeat and rolling | groove.md; the sidechain also in mix.md |
| Leads, chords, plucks, gates, pads | palette.md (supersaw, pluck, pad numbers), parts.md (arps, gates, piano), performance.md (gate, glide) |
| Harmony | harmony.md (verbatim in substance) |
| Arrangement and the radio edit; Radio edit | form.md (both shapes; the radio table verbatim), brief.md (`cut`), master.md (same master); measurements in reference.md |
| Mixing and loudness; Claps in trance | mix.md (rules and moves), palette.md (the clap as a sound); the clap measurements in reference.md |
| Vocals; Vocals in a radio edit; Mixing the voice | reference.md whole, as research; used for `vocal_ready` (the voice mode was removed 2026-12-01 with voice work: Spectre makes instrumentals only) |
| Ecstasy and euphoria; Nearest wrong feelings | brief.md (wrong feelings verbatim), harmony.md (the lift), form.md (the second wave) |
| Modern trance production A (sound design by era) | palette.md (what a current patch adds; the supersaw); whole in reference.md |
| B (layering, blueprint, EQ map, glue, how to build it) | palette.md (blueprint verbatim), mix.md (EQ map: the map's four columns verbatim; glue verbatim), parts.md |
| C (era measurement), D (sub-eras) | brief.md (sub-era), mix.md and master.md (targets); tables in reference.md |
| E (strands), F, G (bleeding edge) | brief.md, palette.md, form.md (per-step extracts); whole in reference.md |
| H (the strand for one brief; wrong feelings; wrong sounds) | a worked example in reference.md; wrong sounds in palette.md; its reasoning in `[guide]` rules |
| I (engine mapping for the modern strands); Engine mapping | palette.md (instruments by role); whole in reference.md |
| J (mastering by sub-era and strand); Mastering (industry practice) | master.md (settings and the chain test verbatim); whole in reference.md |
| What session 007 learned | song.md, form.md, mix.md, palette.md |
| docs/CRAFT.md | nothing trance-specific: its vocabulary is in the shared step docs |
| docs/MASTERING.md "Genre configurations" (trance row), "Era targets" (`trance_2015`, `trance_2018`) | master.md, mix.md |
| docs/LESSONS.md sessions 007, 013, 016; PRODUCTION.md 4c (the owner on dull breakdowns and long loops) | melody.md, groove.md, parts.md, form.md, detail.md, mix.md |

Could not place: nothing.

**Changed from v1, and why:**
1. A voice was the producer's choice per track; the worded voice is gone (voice work removed 2026-12-01); a wordless `vox2` chop or pad stays an instrument.
2. `trance_radio` was a second genre configuration; now a `cut` (same workflow and master; V2 2.3's granularity rule).
3. The v1 text "low-pass the bass (about 500 Hz)" and "boost pads at 200 Hz-1 kHz" was already marked there as 2007-era advice superseded by section B; the step configs carry only the current practice. The old advice stays readable in reference.md.
4. A snare roll to 32nds in builds conflicts with the shared rule against noise rolls faster than 16ths; resolved per voice in detail.md and flagged for the owner's ear.

## Instrument roles and pool candidates

From [docs/v2/instrument-research.md](../../v2/instrument-research.md) section 3 (trance).

**What the pool plays** (`engine/genres/trance/pool.json`, librarian 2026-12-01). Sampled where the candidate was rated positive (V2 8.4, by measurement or by hand with the reason; the numbers are each library's `bank.ratings` in `engine/third_party.json`), with the own synth as the fallback: `piano` (`piano.grand.headroom`), `strings` (`strings.ensemble.vsco`). Own synths: `kick`, `sub`, `bass`, `upper-bass`, `lead`, `support`, `pluck`, `arp`, `pad`, `air`, `clap`, `hats`, `drum_machine`, `fx`. Every weak, unmeasured or missing candidate is under the pool's `wanted` with its measured reason or the search. The breakdown piano is the Headroom piano, not the research's first choice, the Salamander: both were rated positive against the own `piano`, the Headroom closer to the Iowa MIS references (4.72 dB against 6.04).

| Role | Ranked candidates | Note |
|---|---|---|
| kick and drum machine | `own_synth` | no clean-licence drum-machine set was found |
| bass synth | `own_synth` | |
| supersaw lead, pluck, pad | `own_synth` | `supersaw` model 2 follows the published analysis of the original oscillator |
| breakdown piano | `salamander_grand` > `headroom_piano` > `own_synth` | the one place a sampled instrument is first choice |
| breakdown strings | `vsco2ce` > `own_synth` | |
| fx, risers | `own_synth` | |
| reverb | `own_synth` > `voxengo_ir` | |

All electronic roles stay on Spectre's own synths. Engine instruments by role: palette.md.

## Lead mode (V2 section 9)

- **`instrument` (default):** the lead synth carries the melody a vocalist would sing. This is the genre's own instrumental tradition (underground uplifting about 96% instrumental).
- **`vocal_ready`:** fits the mainstream, mostly vocal end of the genre. No lead synth; a guide melody exported as MIDI; the range kept clear is the brief's (the sources describe mezzo-soprano to soprano, male voices too); the breakdown is the voice's home, so its 300 Hz-3 kHz window stays open there.
- There is no `voice` mode (removed 2026-12-01 with voice work: Spectre makes instrumentals only). The `vocal` strand keeps its tempo and master as a style; its hook is carried by the lead synth.

## Open issues

1. **The snare roll to 32nds** (detail.md) stands against an owner verdict on a clap. It needs the owner's ear on a trance build.
2. **New check ids** proposed here: `melody.theme_length`, `palette.motion_declared`, `form.break_routine`, `form.radio_shape`, `detail.build_gap`, `performance.statement_contrast`, `mix.clap_level`, `mix.sidechain_present`; shared with the other electronic genres: `palette.kick_tuning`, `groove.four_on_floor`, `groove.kick_slot_clear`, `groove.tempo_constant`, `form.dj_ends`, `performance.grid_locked`, `master.loud_section`. Hand-tuned thresholds need a calibration run.
3. **The offbeat and rolling bass patterns are unsourced** craft knowledge in v1 and remain so (groove.trance.R2 is labelled [H]).
4. **No tonal or whole-track measurement after 2021**; `trance_2018` is extrapolated to 2026. No true-peak or width measurement per strand.
5. **The `cut` field** is new in the brief; the engine's `trance_radio` entry still exists and equals `trance`. The JSON pass must decide whether to keep both keys.
6. **Hypnotic and raw strands:** a possible loop-first variant, unsourced.
7. **The merged Song step's reviewer** applies the Harmony, Melody and Song reviewer docs: 13 goals in all, above 8-10 if the cap of V2 3.2 is read per agent.
