# Techno (`techno`): genre docs for v2

The v2 conversion of the v1 brief `docs/TECHNO.md` (researched 2026-11-26). Written 2026-11-30. One flat genre: nothing here is inherited from another genre (V2 2.3).

## Index

| File | What |
|---|---|
| [workflow.md](workflow.md) | the verified step order, merges, loop-backs, priority, where the bass lives, the V2 row checked |
| [brief.md](brief.md) | strands, tempo and length ranges, lead mode |
| [loop.md](loop.md) | the merged first musical step (palette, groove, one-line harmony, the hook) |
| [palette.md](palette.md), [groove.md](groove.md), [harmony.md](harmony.md), [melody.md](melody.md) | the configs of the layers the Loop step writes |
| [parts.md](parts.md) | light: atmosphere and second colours |
| [form.md](form.md) | the DJ form |
| [detail.md](detail.md), [performance.md](performance.md) | the merged Detail + Performance step; performance.md **replaces** the shared doc |
| [mix.md](mix.md), [holistic.md](holistic.md), [master.md](master.md) | |
| [review/](review/) | one reviewer doc per step config, derived from its `[judge]` rules |
| [reference.md](reference.md) | the v1 brief, carried whole: every measurement, table and source |

`reference.md` is not a step doc. The docs lint should treat it as an annex (no rule IDs).

## Why techno is its own genre (V2 2.3)

Both tests hold.
- **Workflow:** loop-first with the kick and its low end as the lead, a one-line harmony, no theme, a merged Detail + Performance step. Trance is song-first; psytrance builds a kick-and-bass interlock and a lead conversation.
- **Measured targets:** `techno_2015` holds +15 dB at 63 Hz over 1 kHz, 7.4 dB more at 32-97 Hz than `trance_2015`; tempo by strand from 125 to 155; loud sections from -7.3 to -10.5 LUFS [R: reference.md "Catalogue measurements"; "Tonal balance", reading 1] [M].

**Strands stay strands, not genres.** They share the workflow. Their measured differences (tempo, loud-section loudness, the tonal curves of hard, dub and melodic) are settings in brief.md, palette.md, form.md and master.md. The nearest to a split is `melodic` (a progression, a clean kick and offbeat sub, 4-4.5 dB less at 50-160 Hz, shared Harmony rules back on): its target rests on 51 tracks, so it stays a strand until measured better.

## What came from the v1 brief, and where it went

| v1 section | Now in |
|---|---|
| Configuration | brief.md (length, tempo, strands), groove.md (meter, swing), form.md (form, rate of change), mix.md and master.md (low end, loudness); whole in reference.md |
| The tradition and the timeline; the shared core | brief.md (the shared core); reference.md |
| Sound design: kick, rumble, groove, bass, stabs | palette.md (rules and pointers), groove.md (patterns), detail.md (FX); the full table in reference.md |
| Layering and EQ carving: layer roles | palette.md (table verbatim) |
| EQ map, Glue, Low end and top end facts | mix.md (verbatim) |
| Characteristic imperfection | palette.md, groove.md, performance.md |
| Census of a reference arrangement; remix table | parts.md; reference.md |
| Strands of the modern era; Shared and varying | brief.md, palette.md, groove.md, form.md (per-step extracts); whole in reference.md |
| Catalogue measurements (eras, strands, versions, tonal balance, album dynamics) | master.md and mix.md cite them; whole in reference.md |
| Mastering per subdivision; Settings per kind of brief | master.md (settings verbatim) |
| Bleeding edge (2024-2026) | brief.md (`newest`, tempo), groove.md (rule on syncopation); whole in reference.md |
| The strand for this brief: "Fast & Furious" (arc, wrong feelings, wrong sounds, settings) | a worked example in reference.md; its reasoning feeds the `[guide]` rules of brief.md, form.md, parts.md, performance.md; wrong sounds in palette.md |
| Engine mapping; what is missing; Built 2026-11-26 | palette.md (instruments by role, the 909 caveat), groove.md (free loops), performance.md (section-split rides); whole in reference.md |
| Sources; Not used | reference.md |
| docs/CRAFT.md | nothing techno-specific: its transition and groove vocabulary is in the shared step docs |
| docs/MASTERING.md "Genre configurations" (techno row), "Era targets" (techno curves) | master.md |
| docs/LESSONS.md, PRODUCTION.md 4b-4c (sessions 019: the owner's verdicts on Redline) | groove.md, palette.md (ring), harmony.md (the semitone turn), form.md, detail.md, performance.md (the forced seam) |

Could not place: nothing.

**Changed from v1, and why:**
1. Voices were allowed by default (standing rule 15); now only in `voice` mode (V2 section 9). brief.md.
2. The worked example's snare roll to 16th triplets is overruled by the later owner verdict on the same track (no noise roll faster than 16ths). detail.md, groove.md.
3. The v1 brief set "150 for this brief" as a default tempo; that was one brief's choice. The defaults per strand are in brief.md.

## Instrument roles and pool candidates

From [docs/v2/instrument-research.md](../../v2/instrument-research.md) section 3 (techno) and section 4.

**What the pool plays** (`engine/genres/techno/pool.json`, librarian 2026-12-01). Sampled where the candidate was rated positive (V2 8.4, by measurement or by hand with the reason; the numbers are each library's `bank.ratings` in `engine/third_party.json`), with the own synth as the fallback: . Own synths: `kick`, `drum_machine`, `sub`, `bass`, `acid`, `lead`, `hats`, `pad`, `fx`, `impact`, `congas`, `bongos`. Every weak, unmeasured or missing candidate is under the pool's `wanted` with its measured reason or the search. The reverb stays the engine's own (the research ranking; the Aachen AIR rooms are bank `ir` definitions, not A/B'd); the VCSL congas and bongos were rated weak, so the hard-groove percussion stays own.

| Role | Ranked candidates | Note |
|---|---|---|
| kick 909 and drum machine | `own_synth` | no drum-machine sample set with a stated clean licence was found (the TR-909 kit in third_party.json has none stated) |
| bass synth (rumble, offbeat sub, rolling, acid) | `own_synth` | |
| stabs, pads, leads | `own_synth` | |
| fx, risers | `own_synth` | |
| reverb | `own_synth` > `voxengo_ir` > `aachen_air` | the rumble needs the engine's own `rumble` return |

Engine instruments by role are listed in palette.md. All electronic roles stay on Spectre's own synths.

## Lead mode (V2 section 9)

- **`instrument` (default):** the "lead" is the hook sound; the kick and its low end are the centre. No lead melody.
- **`vocal_ready`:** unusual; if asked, no hook sound in the fragment's band, and the brief says what the voice will be (fragments).
- **`voice` (opt-in, experimental):** fragments only (a shouted or spoken loop, a chopped phrase, a pitched-down command), written in Parts, never a sung song. It does not replace a lead, because there is none; it takes the second-colour slot.

## Open issues

1. **Two changes to the V2 row** need the owner's or the orchestrator's yes: the hook's notes in `melody` inside Loop, and Parts as a light step (workflow.md).
2. **Sixteen new check ids** are proposed (list in the report and in each "Checks needed" table); every threshold marked hand-tuned needs a calibration run. Only the events, loops, tension, seams and ring thresholds are calibrated on the owner's ear (session 019).
3. **No techno track is approved yet in v1** beyond session 019's revisions; the loud-section bands in master.md are tested in the engine for `default` and `hard` only.
4. **No measurement of true peak, PLR, LRA or width** exists for techno; master.md and mix.md report instead of enforcing.
5. **Tonal data ends in 2021**; 2022-2026 is extrapolated (`techno_2018`).
6. **The merged Loop step's reviewer** applies four reviewer docs plus the merge's: 16 goals in all, above the 8-10 of V2 3.2 if the cap is read per agent and not per library step.
7. **`melodic` strand:** several overrides are conditional on it ("off, except in strand `melodic`"). The lint's override syntax has no condition; either the syntax gains one or `melodic` becomes a variant manifest.
