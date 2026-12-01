# Psytrance (`psytrance`): genre docs for v2

The v2 conversion of the v1 brief `docs/PSYTRANCE.md` (researched 2026-11-26). Written 2026-11-30. One flat genre: nothing here is inherited from another genre (V2 2.3). The v1 brief named trance as its parent; what it shared is now copied into this folder.

## Index

| File | What |
|---|---|
| [workflow.md](workflow.md) | the verified step order, merges, loop-backs, priority, where the bass lives, the V2 row checked |
| [brief.md](brief.md) | the short version, the shared core, strands, tempo and length, lead mode |
| [loop.md](loop.md) | the merged first musical step (kick, bass, percussion, a one-line harmony) |
| [palette.md](palette.md), [groove.md](groove.md), [harmony.md](harmony.md) | the configs of the layers the Loop step writes (palette.md also covers the second pass) |
| [melody.md](melody.md) | the conversation and the theme, merged with the second Palette pass |
| [parts.md](parts.md) | light: pads, atmospheres |
| [form.md](form.md) | the build and the cliff |
| [detail.md](detail.md), [performance.md](performance.md) | the merged Detail + Performance step; performance.md **replaces** the shared doc |
| [mix.md](mix.md), [holistic.md](holistic.md), [master.md](master.md) | |
| [review/](review/) | one reviewer doc per step config, derived from its `[judge]` rules |
| [reference.md](reference.md) | the v1 brief, carried whole, plus the trance sections it relied on ("Seeded from trance") |

`reference.md` is not a step doc. The docs lint should treat it as an annex (no rule IDs).

## Why psytrance is its own genre (V2 2.3)

Both tests hold.
- **Workflow:** loop-first and foundation-first: a kick-and-bass interlock, then a conversation of designed sounds, a near-empty harmony, expression inside Detail. Trance is song-first. Techno is loop-first too, but its low end is a kick and a rumble or offbeat sub, its hook one sound, and it has no theme and no cliff.
- **Measured targets:** against `trance_2015`, psytrance has +3.5 to +5 dB at 40-125 Hz and the same top; tempo median 142 (trance 138); length 7-9 minutes; loud sections -7.9 LUFS [R: reference.md 1, 6] [M].

**Strands stay strands** (`default`, `fullon`, `progressive`, `night`, `hitech`): one workflow; only `progressive` has a measured target of its own (`psytrance_prog`, 165 tracks by 7 artists). Dark psy, forest, psy-techno, psychill and Goa are neighbours outside this genre; none has been researched.

## What came from the v1 brief, and where it went

| v1 section | Now in |
|---|---|
| The short version for a producer | brief.md (verbatim) |
| 1. Dimensions and where the boundaries are (time, shared core) | brief.md (shared core verbatim; the modern era); history in reference.md |
| 2. The modern strands (table; neighbours) | brief.md (strands, neighbours), palette.md (kick, bass, leads by strand), groove.md (bass variants, sidechain), detail.md (FX vocabulary), form.md (form by strand); whole in reference.md |
| 3. Layer roles and EQ map; glue; low end and top end facts; characteristic imperfection; nearest wrong sounds | palette.md (table, imperfection and wrong sounds verbatim), mix.md (EQ map, glue and facts verbatim) |
| 4. Arrangement: the build and the cliff | form.md (table verbatim), detail.md (the cliff) |
| 5. Voice | brief.md and README "Lead mode" (now opt-in); parts.md |
| 6. Mastering by strand (measurements, table, first engine check) | master.md (all three verbatim), loop.md and mix.md (the sub against the target) |
| 7. Seasoning a club track with Christmas cues | a worked example in reference.md; its method in `[guide]` rules of brief.md, palette.md, melody.md, form.md; the "seasoning" floor as brief.psytrance.R4 |
| 8. Engine mapping; measured; deferred | palette.md (instruments by role, deferred items), detail.md (FX instruments); whole in reference.md |
| 9. Current practice (2023-2026) | brief.md (tempo), palette.md (6 and 12 dB filters); whole in reference.md |
| Sources | reference.md |
| docs/TRANCE.md sections the v1 brief leaned on (B layering and glue; J mastering by strand; "Mastering (industry practice)") | copied into reference.md, "Seeded from trance"; the upper rows of the trance EQ map copied into mix.md |
| docs/CRAFT.md | nothing psytrance-specific: its vocabulary is in the shared step docs |
| docs/MASTERING.md "Era targets"; engine/genres.json `psytrance` | master.md |
| docs/LESSONS.md "When the bass carries the sub"; PRODUCTION.md 4b-4c (session 020: the owner's verdicts on All Hands) | palette.md, loop.md, mix.md; melody.md, form.md, detail.md, groove.md |

Could not place: nothing.

**Changed from v1, and why:**
1. No parent genre: shared material is copied (V2 2.3).
2. A voice as an instrument was available to every track; now only in `voice` mode (V2 section 9).
3. The foreshadowing of the breakdown's theme is now a rule at the Melody step (melody.psytrance.R2, R4), not only a check after arranging: the owner's two verdicts on session 020 were about material, and material is written there.

## Instrument roles and pool candidates

From [docs/v2/instrument-research.md](../../v2/instrument-research.md) section 3 (psytrance).

**What the pool plays** (`engine/genres/psytrance/pool.json`, librarian 2026-12-01). Sampled where the candidate was rated positive (V2 8.4, by measurement or by hand with the reason; the numbers are each library's `bank.ratings` in `engine/third_party.json`), with the own synth as the fallback: `darbuka` (`perc.darbuka.vcsl`). Own synths: `kick`, `bass`, `lead`, `acid`, `fm`, `stab`, `pad`, `hats`, `drum_machine`, `fx`, `riser`, `seasoning`. Every weak, unmeasured or missing candidate is under the pool's `wanted` with its measured reason or the search. The jaw harp (FreePats, CC0) plays but could not be measured (no legal reference, no own instrument), so it stays under `wanted`; the VCSL congas and bongos were rated weak.

| Role | Ranked candidates | Note |
|---|---|---|
| kick and bass | `own_synth` | `kicksub` stack; `trancebass` played as notes |
| leads, FM, acid | `own_synth` | `acid`, `fmgrowl`, `polysynth`, `supersaw` model 2 |
| fx, atmospheres | `own_synth` | `zap`, risers, `whoosh`, filtered noise |
| ethnic percussion accents | `vcsl` > `freepats_world_perc` > `gogodze1` > `own_synth` | accents only; the v1 brief names tribal elements for tribal psy, not for the default strands |
| jaw harp | `freepats_misc` | an accent colour; not in the v1 brief |

All electronic roles stay on Spectre's own synths. Seasoning instruments used in v1 (`sleighbells`, fitted to VSCO-2 CE and measured only; `celesta`, `glockenspiel`, `bell`) are own synthesis.

## Lead mode (V2 section 9)

- **`instrument` (default):** the leads, acid lines and FX converse above the kick and bass; the theme lives in the breakdown. There is no single lead instrument.
- **`vocal_ready`:** unusual; the big breakdown's 300 Hz-3 kHz window is kept open and a guide melody (the theme) is exported.
- **`voice` (opt-in, experimental):** an svs voice as an instrument (a short spoken-style phrase, pitched down, vocoded or gated; or gated wordless vowels in the breakdown), written in Parts. Original words; no film quotes; no samples of recordings. It takes one voice's place in the conversation.

## Open issues

1. **Three changes to the V2 row** need a yes: the one-line harmony inside Loop, Parts as a light step, and `palette` written by two steps (the ownership diff needs an "additions only" mode for the second pass).
2. **New check ids** proposed here: `palette.kick_length`, `palette.bass_decay`, `groove.bass_roll_accent`, and `detail.build_gap` (shared with trance); shared with the other electronic genres: `palette.kick_tuning`, `palette.sub_sources`, `groove.four_on_floor`, `groove.kick_slot_clear`, `groove.tempo_constant`, `melody.hook_length`, `form.dj_ends`, `form.break_routine`, `performance.ride_coverage`, `performance.grid_locked`, `mix.foundation_leads`, `mix.sidechain_present`, `master.loud_section`. `coherence.two_songs` gains a second place of use (the `melody` layer, before any arrangement exists). Hand-tuned thresholds need a calibration run.
3. **No psytrance track is approved by the owner yet** (session 020 was rejected twice for its two acts); every loudness value is untested on a finished track.
4. **The [P+M] merge is an inference** of the workflow research; no producer source describes sound and line as one act in so many words.
5. **Hi-tech is not measured** and is on request only. Dark, forest, psy-techno, psychill and Goa are unresearched neighbours.
6. **`engine/eqmaps.json` "psytrance" inherits the trance map**: under the flat rule the JSON pass should make it a full copy.
7. **Tonal data ends in 2021**; no psy-specific true-peak, width or PLR data exist.
8. **The merged Loop step's reviewer** applies the Palette, Groove, Harmony and Loop reviewer docs: 12 goals in all, above 8-10 if the cap of V2 3.2 is read per agent.
