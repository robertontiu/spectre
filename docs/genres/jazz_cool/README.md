# `jazz_cool`: cool jazz

The arranged, contrapuntal small group: a quartet to a nonet, a light tone without vibrato, a quiet rhythm section, short solos inside a written arrangement. A flat v2 genre ([V2.md](../../V2.md) 2.3): its own workflow, step configs, reviewer docs and targets. Written 2026-11-30 by the genre research pass; no track has been made with it.

## Index

| File | What |
|---|---|
| [workflow.md](workflow.md) | the step order (drafted here: the genre has no row in V2 2.2), merges, skips, loop-backs, priority, where the bass lives, lead modes |
| [reference.md](reference.md) | this genre's measurements (catalogue, Weimar Jazz Database) and everything carried from docs/JAZZ.md that applies |
| [brief.md](brief.md), [palette.md](palette.md), [harmony.md](harmony.md), [melody.md](melody.md), [form.md](form.md), [groove.md](groove.md), [parts.md](parts.md), [performance.md](performance.md), [mix.md](mix.md), [holistic.md](holistic.md), [master.md](master.md) | the genre config of each step that runs, in workflow order |
| [detail.md](detail.md) | a stub: the step is skipped |
| [review/](review/) | the reviewer doc of each step that runs (two say only that the genre adds no goal) |

Order of work: **B → P → H → M → F → (G) → A → X → Mix → Holistic → Master.**

## Why this is its own genre (granularity basis, V2 2.3)

1. **Workflow** (the basis V2 2.3 names): the arrangement is written before the solos and carries the identity; Palette is a full step; Groove is light; the tie-breaker puts the written parts above the solos. Sourced in [workflow.md](workflow.md). Honest size of the difference: the order of the steps is the swing combo's; the weights, loop-backs and priority differ.
2. **Measured targets** (new, 2026-11-30): V2 2.3 said the genre "needs its own catalogue measurement before it has targets". It now has one ([reference.md](reference.md)):
   - a tonal curve of its own: 3.5-5 dB darker at 6.3-10 kHz than `jazz_combo`;
   - about 2 dB quieter (-15.7 against -13.8 est. LUFS);
   - tracks about a minute longer (5:08 against 4:03);
   - solos sparser than bebop's (3.7 against 5.1 notes per second) and shorter than hard bop's (2 choruses against 3), trumpet solos a third lower.
   - **Not** different: tempo, and the swing ratio as far as it was measured.

So the split now stands on both of V2's tests, with the workflow test the weaker of the two.

## What came from the v1 doc, and where it went

The v1 source is [docs/JAZZ.md](../../JAZZ.md) (a brief for a sung swing cover). Only what applies to cool jazz is carried; the swing-combo and big-band agent owns the rest.

| docs/JAZZ.md section | Where it is here | Changed? |
|---|---|---|
| Opening paragraph ("the time itself is the instrument") | reference.md "The swing feel in numbers"; groove.md; performance.md | no |
| "Standing-rule conflict" (a sung cover against rules 13 and 15) | not carried: it concerns one v1 session. Its substance is covered by brief.general.R8, harmony.jazz_cool.R4 and V2 section 9 (voice opt-in) | superseded by V2 |
| "Configuration" table: length, tempo, loudness, master | brief.md, master.md, reference.md, **re-measured for this genre** | yes: length 4:00-6:40 (v1 3:15-4:30), -16 LUFS (v1 -14), target `jazz_cool_modern` (v1 `jazz_combo`): research decides (AGENTS.md rule 9) |
| "Configuration": form, meter and feel, swing ratio, placement, harmony, role of the instrumental, how loudness is reached | form.md, groove.md, performance.md, harmony.md, parts.md, mix.md; reference.md | the voice's role is the lead instrument's (V2 section 9) |
| "The tradition and the timeline" | reference.md "The idiom" (the 1945-1965 row); the other periods belong to the swing combo and big band | reduced to what applies |
| "Strands" A-D and "Why A, and which A" | not carried (other genres), except "two compers clash": reference.md "Why one comper", palette.jazz_cool.R1 | |
| "Strands", row E (contemporary beyond swing) | `jazz_contemporary` | |
| "The swing feel in numbers" (all of it) | reference.md, whole; groove.md; performance.md | no |
| "Harmony: keeping the chords and re-voicing them" | harmony.md, whole | no |
| "Form and arrangement" | reference.md (v1's table); form.md | adapted: written sections, shorter solos, no shout |
| "The voice" | reference.md "Voice mode", whole; used only in `voice` mode | no |
| "Layer roles and the EQ map", glue, low and top end, imperfection, nearest wrong sounds, census | reference.md; mix.md; palette.md | the rhythm-section rows unchanged; `lead` and `horn` rows added, hand-tuned |
| "Mixing" | reference.md "Mixing"; mix.md | no |
| "Catalogue measurements" (strands A-D) | not carried: the other genres' data. `jazz_combo` appears only as the comparison | |
| "Mastering per strand" | reference.md, master.md, re-measured | yes, as above |
| "Bleeding edge and current practice" | reference.md, with what holds here | adapted |
| "Engine mapping" and gaps | reference.md "Engine mapping", brought up to MANUAL.md | updated: the instruments v1 lists as "in progress" exist |
| "Sources", "Not verified here" | reference.md "Sources" | |

Also carried: LESSONS.md session 021 (the guide-tone support line; a solo stays on the song; a given tune is parsed, never retyped) into parts.md, performance.md and brief.md.

**v1 knowledge that could not be placed: none.** Two items are deliberately left to the owning genres (the catalogue of strands A-D; the Romanian jazz-carol note in "The tradition").

## Instruments

Roles, the librarian's ranked candidates and the gaps are in [palette.md](palette.md) "Roles and the pool" (from [instrument-research.md](../../v2/instrument-research.md) section 3, `jazz_cool`). The JSON pool is `pool.json` (librarian, 2026-12-01). In short: piano, upright bass, sticks kit, archtop, open trumpet, French horn, tuba, flute and baritone sax play sampled bank instruments rated positive, with the own synths as fallback; the lead saxophones, trombone, vibraphone and brushes stay on the engine's own synths (brushes and vibraphone rated weak); the flugelhorn has no library.

## Lead modes (V2 section 9)

- **Instrument lead (default).** A horn, the vibraphone, piano or guitar plays the head; a second voice plays the counter-line.
- **Vocal-ready.** No lead; `exports/guide_melody.mid`; the counter-line and backgrounds keep 300 Hz-3 kHz open (parts.general.R8); fills between the guide melody's phrases.
- **Voice (opt-in, experimental).** The voice replaces the instrument lead; the horns keep the counter-line and answer between phrases; reference.md "Voice mode". Unproven on swing material (session 021 went instrumental).

## New check ids this genre asks for

`palette.cast`, `harmony.chorus_form`, `melody.tessitura`, `melody.matches_form`, `groove.swing_kit_roles`, `groove.accent_density`, `form.section_share`, `parts.bass_style`, `parts.counter_independence`, `parts.block_voicing`, `performance.swing_recipe`, `performance.solo_density`, `mix.bus_dynamics`, `mix.timing_untouched`. Each is specified in the "Checks needed" table of its step config. All other checks are shared ids with genre thresholds.

## Engine wiring (2026-12-01)

`engine/genres/jazz_cool/` holds `workflow.json`, `checks.json` (every rule's check at the threshold of its step config; `engine_genre: jazz`) and `pool.json` (sampled definitions rated positive with own-synth fallbacks; the rest own synths, the measured reasons under `wanted`). The new check ids live in `engine/checks/genre_jazz.py` (tests: `tools/test_checks_jazz.py`). The master is the `jazz` genre's strands `cool` and `cool_classic` in `engine/genres.json`.

**Rules the integration pass (2026-12-01) wired to their own checks**, where the shared check named first did not measure them: `brief.ensemble` (brief R1), `harmony.tension_limit` (harmony R3), `form.head_statements` (form R2), `parts.chart_fidelity_by_chordal` and `bass.chart_by_chordal` in place of `parts.chart_fidelity` and `bass.follows_chart` (the 70% and 75% shares with `chordal: none`), `performance.ornament_kinds` (performance.general.R6 kinds), `mix.space_count` (mix R2), `clarity.kick_under_bass` (mix R3), `spectrum.strand_target_dev` in place of `spectrum.target_dev` (the strand's own curve), `master.locked_settings` (master R1) and `holistic.genre_locks` (holistic R1).

**Declarations the checks read.** Where a step config names a field such as `function: comp`, `counter`, `harmonised` or a section `texture`, the producer writes it as a mark of the owning layer, not as a track key (a track key outside the layer's own keys is refused by the layer split):

- Palette: `palette.marks.function` (`{track: "comp" | "line"}`), `palette.marks.chordal` (`piano`, `guitar`, `vibraphone` or `none`), optionally `palette.marks.instrument` (`{track: "alto_sax" | "trumpet" | ...}`) for the tessitura bands.
- Form: per section in `form.marks.sections`, the shared `type`/`chorus` fields plus `bass_feel` (`walking` or `two_feel`) and `feel`.
- Melody: `melody.marks.head` (the head's patterns) and `melody.marks.pickup`.
- Parts: `parts.marks.counter` and `parts.marks.harmonised` (`[{"sec", "tracks", "crossing"}]`).
The full list, with formats, is the docstring of `engine/checks/genre_jazz.py`.

## Open issues

1. **The workflow is drafted, not run.** The row is this research's; the middle of the priority order is inference. For a quartet with one horn, most of this genre reduces to a config of the swing combo (the research's own caveat).
2. **The modern reference list is a selection of this research** (reference.md "Limits"). A second opinion on which records count as modern cool jazz would move the default curve by 1-1.5 dB at most, by the sensitivity run made.
3. **The targets are in the engine, untested on a track.** `jazz_cool_modern` and `jazz_cool_classic` are in `engine/targets.json` (2026-12-01) and the masters are the `jazz` genre's strands `cool` and `cool_classic` in `engine/genres.json` ([master.md](master.md)): `checks.json` keeps `engine_genre: jazz` like the swing combo, so there is no separate `jazz_cool` engine genre. No width, PLR, LRA or true-peak measurement exists (the catalogue data has none): those thresholds are hand-tuned.
4. **New EQ-map roles `lead` and `horn`** have hand-tuned rows; no engineer's source for horn EQ in a small group was read. `engine/eqmaps.json` now has a `jazz_cool` map (inherits `jazz`; these two rows hand-tuned); `eq: auto` reads it when the mix layer's `genre` is `jazz_cool`, but the clarity checks still read the `jazz` map (docs/agents/known-limits.md).
5. **Tempo.** Sources call the style relaxed in tempo; neither measurement shows it. The brief's range is the swing combo's.
6. **Thresholds of the new note-level checks** (counter-line independence, block voicing, solo density as a limit, kit roles) are hand-tuned and need a calibration run before they are set to `error`.
7. **Odd meters** are written on step grids across 4/4 engine bars (reference.md "Engine mapping"); the ears count engine bars. Until the layered project has a meter field, bar counts in 3/4 or 5/4 are error-prone.
8. **Current practice (2023-2026)** in this idiom was not researched; AcousticBrainz ends in 2022.
9. **The Columbia glossary page** was read through a summarising fetch that would not return the full text; the quoted phrase is the only part relied on.
