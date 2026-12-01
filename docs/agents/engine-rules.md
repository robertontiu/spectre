# Engine conventions

Moved from AGENTS.md (section 5). Back to the router: [AGENTS.md](../../AGENTS.md). Where each module lives: [repo-map.md](repo-map.md). Smoke-test every engine change with `examples/engine-test.json` ([engine-setup.md](engine-setup.md), "Smoke test"). Engine edits while a session renders must be additive and written atomically (write a temp file, then rename), so a running render never imports a half-written module; sessions run in parallel.

- Sample rate 44.1 kHz, float32 internally, stereo `(2, n)` arrays.
- Rendering is **deterministic** for a given `project.json` (the seed is in the project). Re-rendering an old project reproduces it bit-for-bit; that's how `renders/` can stay out of git. New projects set `"seeds": "per-track"` (each track its own random streams, so adding a track leaves the others sample-identical); without it (every project before 2026-11-25) tracks share one stream in order.
- `DEFAULT_GAIN` in `studio.py` sets per-instrument starting levels; a track's `gain_db` is relative to that.
- Every render writes `vNNN.wav` (quick master, for listening while working), `vNNN.premaster.wav` (the raw mix bus, float), `vNNN.meta.json` (sections, events, per-track level envelopes) and `vNNN.project.json`.
- `master.py` only ever reads a premaster. It never touches the mix.
- New instruments go in `instruments.py`: register them in `DRUMS`, `TONAL`, `MONO` or `TEXTURES`, add a default gain in `studio.py`, document them in `docs/MANUAL.md`, and check them with `engine/gallery.py`.
- New effects go in `apply_fx` in `studio.py`; document them in `docs/MANUAL.md`.
- A new project key (top level, track or section) needs an owning layer in `engine/v2/layers.py` (`TOP`, `TRACK`, `SECTION`, `LAYER_KEYS`), or a layered v2 project cannot use it; `tools/v2_smoke.py` checks every example splits and merges back.
- A new check goes in `engine/checks/` under `@check("<family>.<name>")`, with an entry in `base.json` (steps, severity, params, `source`: hand-tuned values say so, the rules it serves); a genre switches it on or overrides it in `engine/genres/<genre>/checks.json`, each setting with its reason. A check that needs a declaration reads it from the owning layer's `marks` (schema in `engine/checks/README.md`). Run `tools/test_checks.py` and `tools/docs_lint.py` after.
- Keep `docs/MANUAL.md` in sync with the code. It's the engine interface the step agents see (with the step docs their packs name).
