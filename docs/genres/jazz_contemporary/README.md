# `jazz_contemporary`: contemporary small-group jazz composition

Pieces built on a composed rhythmic cycle: odd and layered meters, ostinati for bass and piano, straight eighths, a drum part written against the cell, and improvisation inside that design. Two strands: `acoustic` (default) and `groove`. A flat v2 genre ([V2.md](../../V2.md) 2.3): its own workflow, step configs, reviewer docs and targets. Written 2026-11-30 by the genre research pass; no track has been made with it.

## Index

| File | What |
|---|---|
| [workflow.md](workflow.md) | the step order (drafted here: the genre has no row in V2 2.2), the `cycle` merge, skips, loop-backs, priority, where the bass lives, lead modes |
| [reference.md](reference.md) | this genre's measurements (catalogue, Weimar Jazz Database), its sources, and everything carried from docs/JAZZ.md that applies |
| [brief.md](brief.md), [palette.md](palette.md), [groove.md](groove.md), [harmony.md](harmony.md), [melody.md](melody.md), [form.md](form.md), [parts.md](parts.md), [performance.md](performance.md), [mix.md](mix.md), [holistic.md](holistic.md), [master.md](master.md) | the genre config of each step that runs, in workflow order (Groove and Harmony are one merged step, `cycle`) |
| [detail.md](detail.md) | a stub: the step is skipped |
| [review/](review/) | the reviewer doc of each step that runs (two say only that the genre adds no goal) |

Order of work: **B → (P) → [G+H] ⇄ M → F → A → X → Mix → Holistic → Master.**

## Why this is its own genre (granularity basis, V2 2.3)

1. **Workflow** (the basis V2 2.3 names): the rhythmic design is composed first, with the harmony, in one step; the bass lives in Groove, not in Parts; Melody may start; the form is built from cycles, not from a chorus. This is a different order of work from every other jazz genre here. Sourced in [workflow.md](workflow.md) (two scholarly analyses read in full; where the solos fall and how the chords work are not covered by them and are marked as inference).
2. **Measured targets** (new, 2026-11-30): V2 2.3 said the genre "needs its own catalogue measurement before it has targets". It now has one ([reference.md](reference.md)):
   - two tonal curves of its own: 6-9 dB more at 63-100 Hz than `jazz_combo`; the `groove` strand a further 3-5.5 dB brighter from 2 kHz up and 3-6.5 dB deeper below 50 Hz than the `acoustic` strand;
   - about 2 dB quieter than the vocal swing combo (-15.5 against -13.8 est. LUFS), the same in both strands;
   - tracks 1 to 1.5 minutes longer (5:42 and 5:00 against 4:03);
   - about three fifths of the tracks minor-coloured (36% in the vocal combo set).

Both of V2's tests are met.

## What came from the v1 doc, and where it went

The v1 source is [docs/JAZZ.md](../../JAZZ.md), a brief for a sung swing cover. It names this music only as strand E and sets it aside ("no: the brief says swing"), so little of it is *about* this genre; what applies is carried.

| docs/JAZZ.md section | Where it is here | Changed? |
|---|---|---|
| "Strands", row E ("contemporary vocal jazz beyond swing ... straight-eighth and Brazilian feels, chamber jazz ... plus Rhodes, electric bass") | reference.md "The idiom", "Strands"; palette.md (electric piano and electric bass in the `groove` strand) | it becomes the genre; the vocal framing is dropped (V2 section 9: instrument lead by default) |
| "The tradition and the timeline", row 1965-2000 | reference.md "The idiom" | reduced to what applies |
| "Configuration" table: length, tempo, loudness, master | brief.md, master.md, reference.md, **measured for this genre** | yes: none of v1's values (3:15-4:30; 120-160 swing; -14; `jazz_combo`) applies; research decides (AGENTS.md rule 9) |
| "The swing feel in numbers" (all of it) | reference.md, whole; used in swing passages (groove.md R7, performance.md R1) | no |
| "Harmony: keeping the chords and re-voicing them" | reference.md "Harmony", whole; harmony.md R4 (given tunes) | no |
| "Form and arrangement" (the head arrangement) | reference.md "Form": one available plan, not the default | status changed |
| "The voice" | reference.md "Voice mode", kept as history; the voice mode was removed 2026-12-01 with voice work: Spectre makes instrumentals only | no |
| "Layer roles and the EQ map", glue, low and top end, imperfection, nearest wrong sounds, census | reference.md; mix.md | rhythm-section rows carried; the "feathered kick, bass is the only low source" facts are marked as the swing group's and are **not** this genre's (its measured low end is 6-9 dB larger); rows for `lead`, `ep`, `pad`, `perc`, electric bass added, hand-tuned |
| "Mixing" | reference.md "Mixing"; mix.md | carried; the `acoustic` strand adds a sourced close-and-reverb picture, the `groove` strand a sourced produced one |
| "Catalogue measurements" (strands A-D), "Mastering per strand" | not carried (other genres); `jazz_combo` appears only as the comparison | |
| "Bleeding edge and current practice" | reference.md, with what transfers (the jazz-hop line is kept as a nearest wrong sound) | adapted |
| "Engine mapping" and gaps | reference.md "Engine mapping", brought up to MANUAL.md; the note on meters added | updated |
| "Standing-rule conflict" | not carried (one v1 session); covered by brief.general.R8 and V2 section 9 | superseded by V2 |
| "Sources", "Not verified here" | reference.md "Sources" | |

Also carried: LESSONS.md session 021 (a given tune is parsed, never retyped; a solo stays on the song) into melody.md and performance.md.

**v1 knowledge that could not be placed: none.**

## Instruments

Roles, the librarian's ranked candidates and the gaps are in [palette.md](palette.md) "Roles and the pool" (from [instrument-research.md](../../v2/instrument-research.md) section 3, `jazz_contemporary`). The JSON pool is `pool.json` (librarian, 2026-12-01). In short: piano, basses, sticks kit, electric piano, guitars, shaker and cowbell play sampled bank instruments rated positive, with the own synths as fallback; the saxophone lead, the synth pad and the brushes stay on the engine's own synths; trumpet and vibraphone leads are not in the librarian's table for this genre.

## Lead modes (V2 section 9)

- **Instrument lead (default).** Piano, a horn, guitar or vibraphone plays the theme.
- **Vocal-ready.** No lead; `exports/guide_melody.mid`; the vocal window kept open (parts.general.R8). Odd groupings make this harder for a singer: the guide melody rides the grouping and rests before each phrase (melody.md).
- **No voice mode** (removed 2026-12-01 with voice work: Spectre makes instrumentals only).

## New check ids this genre asks for

`palette.cast`, `groove.meter_grouping`, `groove.grouping_cued`, `groove.cycle_alignment`, `harmony.cycle_fit`, `harmony.modal_clean`, `melody.matches_form`, `parts.doubling_exact`, `parts.low_register_clear`, `performance.swing_recipe`, `performance.solo_density`, `mix.bus_dynamics`, `mix.timing_untouched`. Each is specified in the "Checks needed" table of its step config. Six of them have the same id and meaning as in `jazz_cool` (`palette.cast`, `melody.matches_form`, `performance.swing_recipe`, `performance.solo_density`, `mix.bus_dynamics`, `mix.timing_untouched`), with this genre's thresholds.

## Engine wiring (2026-12-01)

`engine/genres/jazz_contemporary/` holds `workflow.json`, `checks.json` (every rule's check at the threshold of its step config; `engine_genre: jazz`) and `pool.json` (sampled definitions rated positive with own-synth fallbacks; the rest own synths, the measured reasons under `wanted`). The new check ids live in `engine/checks/genre_jazz.py` (tests: `tools/test_checks_jazz.py`). The master is the `jazz` genre's strands `contemporary` and `contemporary_groove` in `engine/genres.json`.

**Strands and the integration pass (2026-12-01).** The genre-level values in `checks.json` are the `acoustic` strand's (the default); a `strands.groove` block carries the `groove` strand's values for the low-end mono line, width, crest, EQ moves, PLR, the low-end owner and the master's dynamics lock. `feel` and `meter_idea` are workflow.json `brief_keys`. Rules wired to their own checks: `brief.ensemble` (brief R1), `performance.ornament_kinds` (performance.general.R6 kinds), `mix.return_count` (mix.general.R10), `spectrum.strand_target_dev` in place of `spectrum.target_dev`, `master.locked_settings` (master R1) and `holistic.genre_locks` (holistic R1).

**Declarations the checks read.** Where a step config names a field such as `function: comp`, `counter`, `harmonised` or a section `texture`, the producer writes it as a mark of the owning layer, not as a track key (a track key outside the layer's own keys is refused by the layer split):

- Palette: `palette.marks.function` and `palette.marks.chordal` as in `jazz_cool`; the `strand` in the brief.
- Groove: `groove.marks.meter` (`{section, pattern, chart or "*": {"meter": "7/8", "grouping": [2, 2, 3], "layers", "realign", "phrase", "incomplete"}}` or `"7/8 2+2+3"`); pulses are counted from the section's start, since an engine bar is always four beats.
- Harmony and form: `modal: true` on a section form in `harmony.marks.sections` (or on the form section), and `feel` (`straight` or `swing`) per section in `form.marks.sections`.
- Melody: `melody.marks.form` (`{pattern: chart}`) and `melody.marks.pickup`.
- Parts: `parts.marks.doubles` (`{track: source track}`).
The full list, with formats, is the docstring of `engine/checks/genre_jazz.py`.

## Open issues

1. **The workflow is drafted, not run.** The `cycle` merge and the bass in Groove are inferences from sourced facts. Where solos fall and what they run over is not in the sources read.
2. **The engine has no meter.** A pattern bar is four beats; odd meters and layered cycles are written on step grids across bars, and every check that counts bars (`form.bar_counts`, `harmony.phrase_grid`, `events.*`, `loops.run_bars`) counts engine bars today. This genre needs a meter and grouping field in the groove and form layers, and checks that count in pulses. Until then it is the genre most likely to fail mechanically for reasons that are not musical.
3. **The targets are in the engine, untested on a track.** `jazz_contemporary_acoustic` and `jazz_contemporary_groove` are in `engine/targets.json` (2026-12-01) and the masters are the `jazz` genre's strands `contemporary` and `contemporary_groove` in `engine/genres.json` ([master.md](master.md)): `checks.json` keeps `engine_genre: jazz`, so there is no separate `jazz_contemporary` engine genre. No width, PLR, LRA or true-peak measurement exists: those thresholds are hand-tuned. Nothing after 2020 is measured.
4. **EQ-map roles** `lead`, `ep`, `pad`, `perc` and the electric bass have hand-tuned rows; `engine/eqmaps.json` now has a `jazz_contemporary` map (inherits `jazz`; the kick owns 50-80 Hz and its beater; the new rows hand-tuned); `eq: auto` reads it when the mix layer's `genre` is `jazz_contemporary`, but the clarity checks still read the `jazz` map (docs/agents/known-limits.md).
5. **No timing data for the straight feel.** v1's swing numbers rest on published measurements; for straight-eighth jazz time-keeping none was found, so every placement value for straight sections is hand-tuned.
6. **The chord language rests on one book cited from memory** (Levine 1995). A sourced pass on modal and non-functional harmony in this repertoire is owed.
7. **Detail in the `groove` strand.** Produced transitions have no owner (detail.md).
8. **The reference lists are a selection of this research**, and the `groove` strand is a broad church (an electronica-informed acoustic trio, a large fusion band, hip-hop-informed live drumming). If tracks in it come out too different from each other, it wants splitting, with a measurement per part.
9. **Thresholds of the new checks** are hand-tuned and need a calibration run before they are set to `error`.
10. **Sources seen only as search-result text** (the two on GoGo Penguin, the McGill thesis) carry small claims and should be opened; one found analysis (Boyle on Craig Taborn) was not read.
