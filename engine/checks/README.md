# engine/checks: the check registry

The mechanical checks of a v2 session (docs/V2.md 6 and 12), ESLint-like: every check has an id, the steps it runs at,
default thresholds with their source, and a severity (`error` | `warn` | `off`). The user-facing summary is
docs/MANUAL.md "Checks"; the rules each check serves are in docs/steps/*.md and docs/genres/<genre>/*.md
"Checks needed".

| File | What |
|---|---|
| `registry.py` | `@check(id, needs=...)`, `REGISTRY`, `get`, `ids`; the result contract (value, threshold, fail, soft, items, note, skip, na) |
| `config.py` | `base.json` and the genre configs: settings, resolution order, `effective(id, step, genre)`, `ids_for(steps, genre)` |
| `base.json` | the shared base: per id its steps, severity, params (`primary`), `source`, `rules`, `what` |
| `ctx.py` | the lazy context a check reads: layers, merged project, schedules (perf, nominal, written), chords, render, listen runs, master report, ledger, scorecard; notes what a running check read (`deps`, `ONCE_DEPS`) for the cache |
| `__init__.py` | the runner: `run_one` (measures), `run_cached` (through the cache), `run_many` (a set of checks, the listens and trial master they read prefetched), `run_unit` (= `run`), `run_step`, `summary`, `changed_line` |
| `cache.py` | the result cache (030 retro G10): a result stored with the inputs it read, reused while they are unchanged; `SPECTRE_CHECK_CACHE=0` turns it off |
| `version.py` | check versions (030 retro G11): `version` = code.settings on every result, the clarity `method`, the versions stored at step-begin and the checks changed since |
| `music.py` | checks on the written layers (no audio); the v1 writing rules wrapped |
| `audio.py` | checks on a render of the current layers; the listen modes wrapped |
| `stem_spans.py` | the stems a check reads by section, from one render of only those tracks (`section_bands`; one window: `audio.stem_bands`) |
| `mix_space.py` | depth, shared space and aliasing at the mix: `mix.front_back`, `mix.shared_space`, `mix.aliasing` (docs/steps/mix.md R27-R29) |
| `master_checks.py` | checks on the master report and the master WAV |
| `holistic.py` | the holistic pass: change budget and change causes against the step-begin snapshot |
| `genre.py` | the ids genre docs add (off in base, switched on by the genre's checks.json) |
| `genre_<group>.py` + `base.d/<group>.json` | more genre ids, one module and one base fragment per genre group (imported and merged in name order; a fragment only adds ids) |
| `genre_loopseam.py` + `base.d/loopseam.json` | `master.loop_seam`: the game-loop export's seam, the encoded loops' length and true peak, every stem's length and Ogg (engine/gameloop.py; docs/MANUAL.md "Game loops"), off in the base, any genre may switch it on |
| `views.py` | per-step views: a numeric JSON and a PNG per view |

Tests: `tools/test_checks.py` (synthetic fixtures). Lint of the docs against this registry: `tools/docs_lint.py`.

## Configuration

`engine/genres/<genre>/checks.json` extends the base, never another genre:

```json
{"extends": "base", "engine_genre": "jazz",
 "checks": {"melody.range": ["error", {"lo": 53, "hi": 74}, "tenor writing range (melody.jazz_swing_combo.R2)"]},
 "steps":  {"groove": {"groove.syncopation_index": ["off", null, "groove.general.R5 off in the genre doc"]}},
 "views":  {"harmony": ["chord_chart", "chroma"]}}
```

A setting is `"off"`, `"warn"`, `"error"`, `[severity, value-or-params, reason]` or
`{severity, params, reason, source}`; a bare value sets the check's `primary` parameter. Resolution: base check, then
base per-step, then genre check, then genre per-step, then the brief strand's block. Every genre setting carries its
reason (the doc rule it follows).

**Strands.** A genre with several strands (jazz_contemporary acoustic/groove, hiphop boom_bap/trap/drill, cinematic,
chamber) puts the settings that differ in a `strands` block, picked by `brief.strand` (or `brief.proposed.strand`):

```json
"strands": {"groove": {"checks": {"groove.swing_ratio": ["off", null, "groove strand plays straight (groove.jazz_contemporary.R2)"]},
                       "steps":  {"mix": {"mix.low_end": ["error", {"max_db": 3}, "electric bass forward (mix.jazz_contemporary.R4)"]}}}}
```

A strand block may switch a check on at a step (like the genre's `steps`) and overrides the genre's own settings; a
strand without a block runs the genre's settings. `tools/v2.py check --list --genre G --strand S` prints the result.
Checks that still read `by_strand` params (electronic, hiphop) keep working; new strand differences go in the block.

## Marks: the declarations checks read

Every layer but brief owns a `marks` object (engine/v2/layers.py). Marks are never rendered; they state what the
writing means so a check can measure against it. All are optional: a check whose declaration is missing says so and
skips, or fails where the doc makes the declaration the rule.

| Key | Shape | Read by |
|---|---|---|
| `harmony.marks.sections[chart]` | `{"key", "mode", "bars" (bars of the chart's metre), "metre", "irregular": reason, "drone", "functional": reason}` | harmony.section_forms, section keys, modes, the metre-aware checks |
| `<layer>.marks.metre` (melody, harmony, groove, form) | `"3/4"`, `"6/8"`, `"7/8 (2+2+3)"` or `{"sig", "grouping", "bar16", "offset16"}`: the locked metre (the first musical step writes it; `brief.metre` is the proposal) | every check that counts bars or strong beats (`music.metre_of`) |
| `palette.marks.family` | `{track: "wind" | "voice" | "bowed" | "plucked" | "struck" | "organ" | "bellows" | "drone" | "synth"}` | which performance checks measure a lead (`music.family_of`, `applicable`) |
| `harmony.marks.chords["chart:i"]` | `["tritone_sub", "borrowed", "anticipation"]` | chord-vocabulary checks |
| `harmony.marks.chorus_form` | `{"form": "AABA", "bars": 32}` or `"AABA"` or `{"irregular": reason}` | harmony.chorus_form |
| `harmony.marks.given_chart` | one chord symbol per bar of the parsed source (given tunes) | chart fidelity |
| `melody.marks.mode` | `"D dorian"` or `{"centre": "D", "scale": [0, 2, 3, ...], "mobile": [9]}` | mode_fit, declared mode |
| `melody.marks.on` | `{pattern: chart}`: aligns a melody pattern to a chart before Form | chord fit before Form |
| `melody.marks.theme` | `[pattern, ...]`: the main theme | motif and hook checks |
| `melody.marks.given` | the given tune (or `brief.given`): `{"source", "pattern" (a name or a list), "track", "notes" (names or MIDI numbers, or engine line tokens `start:note:length`, whose note values are then compared too), "transpose", "retiming" (`{"scale": 2, "notes": {"51": [start, length]}}` in the source's sixteenths, notes from 1; words are kept but not measured), "quote": true}`, a list of those, or a source name. `brief.given` without a `pattern` exempts nothing | given-tune checks; melody.phrase_rests and melody.climax leave the given patterns out (not a `quote`) |
| `groove.marks.cell` | `{"accents": [step, ...], "grid": 16}` or `"plain trap"` | groove.cell_present |
| `groove.marks.fills` | `[{"sec": name, "bar": n}]` | fill checks |
| `groove.marks.bombs` | `{"bars": {section: [bar, ...]}}`: bars (from 1 in the section) with a kick above the feathering on purpose; a sentence exempts nothing | groove.feathered_kick |
| `groove.marks.backbeat` | `{"sections": [section, ...]}`: sections with a declared backbeat; a sentence exempts nothing | groove.backbeat |
| `groove.marks.halftime_bars`, `.break_bars` | `[{"sec": name, "bar": n, "bars": k}, ...]` or `["name:n", ...]` (a bar from 1 in the section; a global bar number still works but does not follow Form's renames and reorders) | groove.backbeat_share |
| `form.marks.sections[sec]` | `chorus` (`{"n": 2, "covers": "AABA"}`), `lead` (`none`, `comp`, `bass` or a track), `soloist` (a track or a list: the section's lead voice for `clarity.role_empty` and the jazz solo checks), `drum_tools` (brushes, sticks), `bass_feel` (two, walk, pedal, tacet), `walk_bars` (`[8]`: bars of a two-feel section, from 1, that the bass walks), `statement` (plain, paraphrase), `comp`, `kicks` (bars or true: the and of 4 before the bar; `{"bar": 8, "beat": 1}`: a kick on that beat), `stop_time` (`[first, last]` bar of a stop-time figure, or true: the whole section), `shout`, `valley`, `break`, `stop`, `solo_peak` (letters or `[first, last]`), `role` ("hook"), `drone` (key, note or true), `theme`, `chart` (a chart longer than its section goes on in the next section on the same chart), `charts` (a list, played one after the other), `chart_bar` (the bar of its chart a section starts at), `energy`, `loop`, `seam`, `repeat` (true: a repeat of the section before; or the name of the section it repeats: `form.near_twins` leaves such a pair out) | form and genre checks; a key may also sit on the arrangement entry |
| `form.marks.sections[sec]` (electronic: techno, trance, psytrance, dubstep) | `type` (intro, build, breakdown, drop, drive, main, outro), `widening`, `cut_in`, `sub_only`, `loop` ("long"), `halftime`, `new_block` (a section that starts a new block although the one before has its type), `freeze` (beats), `exit.cut` | genre_electronic.py (its docstring lists them) |
| `form.marks.tempo_plan` | a declared tempo plan (exempts form.tempo_plan from the genre range); the brief's proposal is `brief.tempo_plan` | form.tempo_plan |
| `form.marks.sections[sec].metre`, `.irregular`, `.rubato` | a section in its own metre; a section length off the phrase unit, or (with `departures` on, jazz_swing_combo) off the genre's range for its kind, on purpose (a reason) | form.bar_counts, melody.chord_fit, melody.phrase_rests |
| `form.marks.acts` | `"intended"`: a split between acts is meant | the coherence check |
| `form.marks.sections[sec].dance`, `.rhythm`, `.ending`; `form.marks.cycle_order`; `harmony.marks.harmonisation`; `palette.marks.kontra` | a dance's local name (or `{"name", "rhythm"}`), its kontra rhythm (`rubato`, `limping_duvo`, `slow_duvo`, `fast_duvo`, `esztam`), a closing section that may slow; a reason for a cycle not ordered slow to fast; `mixture` or `functional`; `three_string` or `four_string` | the `transylvania_strings` checks (genre_transylvania_strings.py) |
| `form.marks.game_loop`; `mix.marks.loop_layers` | `{"from": section}`: the section the game loop starts at (those before it are an intro played once); `{layer: [track or bus, ...]}` (`"(fx)"`: the transitions): the stems for vertical layering | tools/game_loop.py, master.loop_seam |
| `parts.marks.passing` | `[{"track", "sec", "bar", "step"}, ...]` (step: the 16th in the bar from 0) or the older `["track:pos16", ...]` (song positions, which break when Form reorders): notes outside the chord on purpose | chart fidelity |
| `performance.marks.solo`, `.paraphrase` | `[section, ...]` | lead fidelity, chord fit |
| `detail.marks.clash` | `["track:bar", ...]`: detail notes outside the chord on purpose | detail pitch fit |
| `mix.marks.level_budget` | `{track: reason}`: named exceptions | mix.level_budget |
| `mix.marks.start_balance` | a render version (`"v014"`) or `{track: dB}` (the track's level: `gain_db` + `level_db` + a trailing `gain` fx): the starting balance the budget counts from (default: the first render since Mix began whose levels differ from the layers before mix) | mix.level_budget; a render made before a sampled instrument was levelled anew (`levels` in its meta) is passed over, here and as the pre-mix reference of `mix.section_contour` |
| `mix.marks.release` | `{"strand": null, "lufs": -16}` (the keys of master.release): the master the mix is made for where it is not the brief strand's; `null` is the genre's own row; master.release replaces it | mix.trial_master, spectrum.target_dev |
| `mix.marks.lead_distance` | the brief's words asking for a distant lead | mix.wet_dry (the range applies even where the lead is no wetter than its band) |
| `master.marks.overrides` | `{setting: reason}`: a release setting that departs from the genre | master.settings_from_genre |
| `<layer>.marks.idiom` | `"bebop"` (or `brief.proposed.idiom`) | eighth-run and idiom checks |
| `<layer>.marks.changes` | `[{"layer", "item", "what", "before", "after", "lock"?}]`: the holistic pass's change records (`layer` = the file the record sits in) | holistic.change_has_cause |

## Metre, roles and families

- **Metre.** The engine's bar is 16 sixteenths; a check that counts bars, phrase lengths or strong positions asks `music.metre_of(ctx, sec=None, chart=None)` and counts in the metre's bars (`bar16`, `strong`, `metre_pos`, `on_strong`). The rules are in docs/steps/README.md "Metre". A new check that counts bars does the same; one that is defined for 4/4 only says so and returns `na` in another metre (`groove.syncopation_index`).
- **Roles.** `tracks.<t>.role` is one word of the shared vocabulary in `engine/eqmaps.json` (`_roles`), one of its other names (`_role_aliases`: `comp` = `keys`, `ride` = `cymbals`, `voice` = `vocal`...), or a row the genre's map adds. `ctx.role(t)` is the declared name, `ctx.canon_role(t)` the role it stands for; `ctx.lead_tracks()`, `bass_tracks()` and `tracks_with()` match either. A pool role (`inst.role`) is an instrument slot, not this.
- **Families.** `music.family_of(ctx, t)` and `music.applicable(ctx, check_id, params)` decide which leads a performance check measures (`APPLIES`; a check's `families`, `exempt_insts` and `unknown` parameters change it).

A change record's `item` is a check id, review item id, ruling id or ledger open-item text that existed before the
holistic pass (an open item in the snapshot's ledger, a check or review that failed or warned before it, or a
ruling). The `marks` key is not counted as a change by the budget.
