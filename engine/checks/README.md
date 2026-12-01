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
| `ctx.py` | the lazy context a check reads: layers, merged project, schedules (perf, nominal, written), chords, render, listen runs, master report, ledger, scorecard |
| `__init__.py` | the runner: `run_one`, `run_unit` (= `run`), `run_step`, `summary` |
| `music.py` | checks on the written layers (no audio); the v1 writing rules wrapped |
| `audio.py` | checks on a render of the current layers; the listen modes wrapped |
| `master_checks.py` | checks on the master report and the master WAV |
| `holistic.py` | the holistic pass: change budget and change causes against the step-begin snapshot |
| `genre.py` | the ids genre docs add (off in base, switched on by the genre's checks.json) |
| `genre_<group>.py` + `base.d/<group>.json` | more genre ids, one module and one base fragment per genre group (imported and merged in name order; a fragment only adds ids) |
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
base per-step, then genre check, then genre per-step. Every genre setting carries its reason (the doc rule it follows).

## Marks: the declarations checks read

Every layer but brief owns a `marks` object (engine/v2/layers.py). Marks are never rendered; they state what the
writing means so a check can measure against it. All are optional: a check whose declaration is missing says so and
skips, or fails where the doc makes the declaration the rule.

| Key | Shape | Read by |
|---|---|---|
| `harmony.marks.sections[chart]` | `{"key", "mode", "bars", "irregular": reason, "drone", "functional": reason}` | harmony.section_forms, section keys, modes |
| `harmony.marks.chords["chart:i"]` | `["tritone_sub", "borrowed", "anticipation"]` | chord-vocabulary checks |
| `harmony.marks.chorus_form` | `{"form": "AABA", "bars": 32}` or `"AABA"` or `{"irregular": reason}` | harmony.chorus_form |
| `harmony.marks.given_chart` | one chord symbol per bar of the parsed source (given tunes) | chart fidelity |
| `melody.marks.mode` | `"D dorian"` or `{"centre": "D", "scale": [0, 2, 3, ...], "mobile": [9]}` | mode_fit, declared mode |
| `melody.marks.on` | `{pattern: chart}`: aligns a melody pattern to a chart before Form | chord fit before Form |
| `melody.marks.theme` | `[pattern, ...]`: the main theme | motif and hook checks |
| `melody.marks.given` | the given tune (or `brief.given`) | given-tune checks |
| `groove.marks.cell` | `{"accents": [step, ...], "grid": 16}` or `"plain trap"` | groove.cell_present |
| `groove.marks.fills` | `[{"sec": name, "bar": n}]` | fill checks |
| `form.marks.sections[sec]` | `chorus` (`{"n": 2, "covers": "AABA"}`), `lead`, `drum_tools` (brushes, sticks), `bass_feel` (two, walk, pedal, tacet), `statement` (plain, paraphrase), `comp`, `kicks` (bars or true), `shout`, `valley`, `break`, `stop`, `solo_peak` (letters or `[first, last]`), `role` ("hook"), `drone` (key, note or true), `theme`, `chart`, `energy`, `loop`, `seam` | form and genre checks; a key may also sit on the arrangement entry |
| `form.marks.tempo_plan` | a declared tempo plan (exempts form.tempo_plan from the genre range) | form.tempo_plan |
| `form.marks.acts` | `"intended"`: a split between acts is meant | the coherence check |
| `parts.marks.passing` | `["track:pos16", ...]`: notes outside the chord on purpose | chart fidelity |
| `performance.marks.solo`, `.paraphrase` | `[section, ...]` | lead fidelity, chord fit |
| `detail.marks.clash` | `["track:bar", ...]`: detail notes outside the chord on purpose | detail pitch fit |
| `mix.marks.level_budget` | `{track: reason}`: named exceptions | mix.level_budget |
| `master.marks.overrides` | `{setting: reason}`: a release setting that departs from the genre | master.settings_from_genre |
| `<layer>.marks.idiom` | `"bebop"` (or `brief.proposed.idiom`) | eighth-run and idiom checks |
| `<layer>.marks.changes` | `[{"item", "what", "before", "after", "lock"?}]`: the holistic pass's change records | holistic.change_has_cause |

A change record's `item` is a check id, review item id, ruling id or ledger open-item text that existed before the
holistic pass (an open item in the snapshot's ledger, a check or review that failed or warned before it, or a
ruling). The `marks` key is not counted as a change by the budget.
