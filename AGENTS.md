# AGENTS.md: start here

**Spectre** is an experiment, not a product: can an AI make music the way a human producer does, starting from a feeling and shaped by listening, instead of generating audio from a prompt? Agents working as the artist Spectre write musical intentions into the project, one agent per craft step, one layer file each, reviewed after every step ([docs/V2.md](docs/V2.md)); the engine (`engine/`, Python) performs them with instruments, renders, and shows the agent its own track as pictures and numbers ("the ears"). Instrumentals only: no singing, no neural audio models (owner decision, 2026-12-01). More: [docs/agents/project.md](docs/agents/project.md).

This file holds only what every request needs: the rules, then the route for your role. Read only what your route names, and only the sections it names.

## Always-on rules (every agent, every request)

1. **The artist is called Spectre, everywhere.** Don't reintroduce the earlier persona name.
2. **Never commit** `renders/`, WAVs, `__pycache__`, or downloaded instrument files and caches (`~/.cache/spectre/`). Track files go to the bucket ([docs/agents/git.md](docs/agents/git.md)).
3. **Commit by path only** (`git commit -m "..." -- <paths>`), never `git add -A`: several agents share one working tree. **A push publishes every local commit** and redeploys the site: check `git log origin/main..HEAD` first.
4. **No personal details in versioned files** (prompts, journals, READMEs, retros, commits, the website, handoff notes).
5. **Bucket settings come from environment variables, never the repo** (names, endpoints, regions, keys). Ask the owner ([docs/agents/track-storage.md](docs/agents/track-storage.md)).
6. **Engine setup before any track work:** `tools/setup.sh` until `engine_assets.py status` shows no missing required resource ([docs/agents/engine-setup.md](docs/agents/engine-setup.md)).
7. **Heavy jobs wait for a slot:** `tools/remix/waitfree.sh render` before every render or listen, `waitfree.sh master` before a master (slot sizes and measured peaks: [engine-setup.md](docs/agents/engine-setup.md) "Memory and heavy-job slots").
8. **Clean up after yourself:** scratch in a folder of your own, deleted when your task ends; never empty a shared directory.
9. **Research decides over hand-picked numbers.** Unsourced values are marked hand-tuned; where a brief or the owner contradicts the research, flag it, follow the research and say why.
10. **It's an experiment:** report misses honestly.
11. **Nothing reaches the site without the owner's approval by ear** (`upload_track.py --owner-approved`, `tracks.json`).

## Routes by role

**Orchestrator** (the root agent the owner talks to): [docs/HANDOFF.md](docs/HANDOFF.md) at a fresh session; [docs/ORCHESTRATION.md](docs/ORCHESTRATION.md) (standing rules, Step 0, starting and running a v2 session, delivery, the website); `tools/v2.py next` says which agent runs now and prints its pack. When needed: [docs/QUEUE.md](docs/QUEUE.md) (choosing the next work), [docs/GENRE-CONVENTIONS.md](docs/GENRE-CONVENTIONS.md) (a session's genre), [track-storage.md](docs/agents/track-storage.md) (publishing, restoring).

**Running Spectre in your own clone or fork:** [engine-setup.md](docs/agents/engine-setup.md) "Requirements" and the smoke test, then [ORCHESTRATION.md](docs/ORCHESTRATION.md) "In your own clone", "Starting a new session" and "Running a v2 session".

**v2 agents** (one track, one role each): your filled template and its pack are your whole input; read nothing else unless they name it.
- Step agent: [prompts/v2/step.md](prompts/v2/step.md), the docs its pack lists, [docs/MANUAL.md](docs/MANUAL.md) "Layered projects" and [project.md](docs/agents/project.md) "Core principles".
- Reviewer: [prompts/v2/reviewer.md](prompts/v2/reviewer.md). Resolver: [prompts/v2/resolver.md](prompts/v2/resolver.md). Holistic pass: [prompts/v2/holistic.md](prompts/v2/holistic.md). Retro and its creativity check: [prompts/v2/retro.md](prompts/v2/retro.md), [prompts/v2/retro-check.md](prompts/v2/retro-check.md).

**Remix agent:** a v2 track is reopened (`tools/v2.py reopen`, `prompts/v2/remix.md` on the step template); a v1 track is ported (`tools/v2.py port`); [docs/V2.md](docs/V2.md) 7.4 and "Porting a v1 track"; `tools/remix/README.md`.

**Genre research agent:** [docs/agents/genre-research.md](docs/agents/genre-research.md); [docs/GENRE-CONVENTIONS.md](docs/GENRE-CONVENTIONS.md); [docs/steps/README.md](docs/steps/README.md) with `docs/genres/jazz_swing_combo/` as the model; `tools/docs_lint.py`; instruments: [docs/v2/instrument-research.md](docs/v2/instrument-research.md), `tools/librarian.py`; measurements: `tools/refcurve.py`, `tools/catalogue_stats.py`, [data/README.md](data/README.md).

**Site / engineering agent:** engine: [engine-rules.md](docs/agents/engine-rules.md), [repo-map.md](docs/agents/repo-map.md) (the full map), [known-limits.md](docs/agents/known-limits.md), [mastering.md](docs/agents/mastering.md); keep [docs/MANUAL.md](docs/MANUAL.md) in sync. Site: [site/README.md](site/README.md), [site/AGENTS.md](site/AGENTS.md). Tools: their docstrings; [git.md](docs/agents/git.md).

**Setup:** [engine-setup.md](docs/agents/engine-setup.md); `engine/third_party.json`; [track-storage.md](docs/agents/track-storage.md) "Environment"; hosts to allow in [HANDOFF.md](docs/HANDOFF.md) section 0.
