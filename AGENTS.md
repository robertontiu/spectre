# AGENTS.md: start here

**Spectre** is an experiment, not a product: can an AI make music the way a human producer does, starting from a feeling and shaped by listening, instead of generating audio from a prompt? Agents working as the artist Spectre write musical intentions into the project (v1: one producer and `project.json`; v2: one agent per craft step, one layer file each, reviewed after every step, [docs/V2.md](docs/V2.md)); the engine (`engine/`, Python) performs them with instruments (third-party libraries first, own synthesis as a fallback), renders, and shows the agent its own track as pictures and numbers ("the ears"); the agent makes one decision at a time and journals it. Only sung words use neural models (DiffSinger voicebanks, approved by the owner). More: [docs/agents/project.md](docs/agents/project.md).

This file holds only what every request needs. Read the rules, then the route for your role.

## Always-on rules (every agent, every request)

1. **The artist is called Spectre, everywhere**: persona, prompts, notes, journals, website. Don't reintroduce the earlier persona name.
2. **Never commit** `renders/`, WAVs, `__pycache__`, or voice model files and caches (`~/.cache/spectre/`). Track files go to the bucket, not into git ([docs/agents/git.md](docs/agents/git.md)).
3. **Commit by path only** (`git commit -m "..." -- <paths>`), never `git add -A`: several agents share one working tree. **A push publishes every local commit**, other agents' included, and redeploys the site: check `git log origin/main..HEAD` first.
4. **No personal details in versioned files.** Anything personal the owner shares is context for a brief, never content: not in PROMPT.md, journals, READMEs, LESSONS, commit messages, the website or handoff notes.
5. **Bucket settings come from environment variables, never the repo**: names, endpoints, regions and keys alike, in no file, commit or log. Ask the owner ([docs/agents/track-storage.md](docs/agents/track-storage.md)).
6. **Engine setup before any track work** (a new session, a resume, a remix, a master): run `tools/setup.sh` until `engine_assets.py status` shows no missing required resource ([docs/ORCHESTRATION.md](docs/ORCHESTRATION.md) "Step 0"; [docs/agents/engine-setup.md](docs/agents/engine-setup.md)).
7. **Heavy jobs wait for a slot sized to the machine.** Before every render or listen run `tools/remix/waitfree.sh render`, before a master `waitfree.sh master`, before Whisper `waitfree.sh whisper`. On a machine with 14 GB or more, two renders may run at once and a master may run beside one render; Whisper never beside another Whisper or a master. Smaller machines (the old 8 GB server) get one heavy job at a time. Measured peaks on the 15.7 GB cloud container (2026-11-25, track 013, about 3:30 with vocals): a render 2.6 GB (6.5 GB on its first run, while new sung phrases are synthesised), a master 2.7 GB (up to 5.7 GB measured for long tracks on the old server), Whisper medium about 4 GB. Long electronic projects are heavier: a 6-7 minute techno or psytrance render peaked at 8.2 GB (2026-11-26), and two of them side by side at a 7 GB threshold got renders killed by the kernel; the script now waits for 9 GB free before a render or master and 5 GB before Whisper. Check `df -h /` before heavy work (a session writes about 2.5 GB of WAVs).
8. **Clean up after yourself**: delete your scratch (/tmp, test renders, downloads) when your task ends. Keep it in a folder of your own (named for your task) inside any shared scratch directory, and delete only that folder, never a shared directory's whole contents: other agents work there too ([ORCHESTRATION.md](docs/ORCHESTRATION.md) standing rule 12).
9. **Research decides over hand-picked numbers.** Genre values, mastering targets and voice decisions rest on sources and measurement; unsourced values are marked hand-tuned. Where a brief's or the owner's suggestion contradicts the research, flag it, follow the research and say why (standing rules 7, 10, 11).
10. **It's an experiment**: report misses honestly.
11. **Nothing reaches the site without the owner's approval by ear.** A new track or a new version of a published one is sent to the owner, who listens and approves it in the chat before `upload_track.py ... --owner-approved` or a `tracks.json` change ([ORCHESTRATION.md](docs/ORCHESTRATION.md) standing rule 21).

## Routes by role

**Orchestrator** (the root agent the owner talks to):
- [docs/HANDOFF.md](docs/HANDOFF.md) at the start of a fresh session: current state, open decisions.
- [docs/ORCHESTRATION.md](docs/ORCHESTRATION.md) in full: standing rules, Step 0, starting a session, genre conventions, the queue, keeping sessions alive, delivery, the website.
- [docs/agents/session-workflow.md](docs/agents/session-workflow.md): the short session lifecycle.
- [docs/agents/track-storage.md](docs/agents/track-storage.md) when publishing or restoring a track.
- `prompts/producer.md` or `prompts/remix.md` when writing a brief; [docs/LESSONS.md](docs/LESSONS.md) after every genre switch.
- A v2 session: [ORCHESTRATION.md](docs/ORCHESTRATION.md) "Running a v2 session"; `tools/v2.py next` says which agent runs now and prints its pack.

**Someone running Spectre in their own clone or fork** (not the owner's workspace): your user is the session's owner. [docs/agents/engine-setup.md](docs/agents/engine-setup.md) "Requirements" and the smoke test, then [docs/agents/session-workflow.md](docs/agents/session-workflow.md) "In your own clone" (what to skip: the owner's bucket, site and check-ins), then the orchestrator's "Starting a new session" and "Genre conventions" in [docs/ORCHESTRATION.md](docs/ORCHESTRATION.md).

**Producer** (Spectre, a v1 track session):
- Your `sessions/NNN-name/PROMPT.md` is your whole brief; it names what to read: [docs/MANUAL.md](docs/MANUAL.md), the genre doc, [docs/CRAFT.md](docs/CRAFT.md) for beats, [docs/LESSONS.md](docs/LESSONS.md), [docs/PRODUCTION.md](docs/PRODUCTION.md).
- [docs/agents/project.md](docs/agents/project.md), "Core principles": the loop you work in.
- [docs/voice/](docs/voice/) (VOICES.md, MIXING.md, languages/) when a track uses a voice.

**v2 agents** (one track, one role each; your filled template and its pack are your whole input; read nothing else unless they name it):
- **Step agent** (Spectre, one unit of the genre's workflow): [prompts/v2/step.md](prompts/v2/step.md); the pack lists your docs, `docs/steps/<step>.md` and `docs/genres/<genre>/<step>.md`, read whole; [docs/MANUAL.md](docs/MANUAL.md) "Layered projects".
- **Reviewer:** [prompts/v2/reviewer.md](prompts/v2/reviewer.md); only the `[judge]` goals in `docs/steps/review/<step>.md` and `docs/genres/<genre>/review/<step>.md`, and the output.
- **Resolver:** [prompts/v2/resolver.md](prompts/v2/resolver.md); the full docs of the involved steps only.
- **Holistic pass:** [prompts/v2/holistic.md](prompts/v2/holistic.md); `docs/steps/holistic.md` and the genre's `holistic.md`.
- **Retro** (after every delivery, Fable) and its **creativity check** (Sonnet): [prompts/v2/retro.md](prompts/v2/retro.md) / [prompts/v2/retro-check.md](prompts/v2/retro-check.md); [docs/steps/retro.md](docs/steps/retro.md); the log [docs/v2/retros.md](docs/v2/retros.md).

**Remix agent:** a v2 track (a session with `v2.json`) is remixed as a new pass of its step workflow ([docs/V2.md](docs/V2.md) 7.4: `tools/v2.py reopen`, `prompts/v2/remix.md` on top of the step template); a v1 track: the filled `prompts/remix.md`; [docs/PRODUCTION.md](docs/PRODUCTION.md) "Remixing and remastering"; `tools/remix/README.md`; `upload_track.py --fetch` if the session folder is missing ([track-storage.md](docs/agents/track-storage.md)).

**Genre / voice research agent:**
- [docs/ORCHESTRATION.md](docs/ORCHESTRATION.md) "Starting a new session" (steps 0-1), "Genre conventions" and standing rules 7, 8, 10, 13, 14, 16.
- [docs/PRODUCTION.md](docs/PRODUCTION.md) section 5 (the checklist a new genre must produce); [docs/MASTERING.md](docs/MASTERING.md) "Era targets"; an existing genre doc as the model.
- v2 genres and steps: [docs/steps/README.md](docs/steps/README.md) (rule ids, tags, reviewer docs), `docs/genres/<genre>/` and `engine/genres/<genre>/` with `docs/genres/jazz_swing_combo/` as the model; `tools/docs_lint.py`. Instruments: [docs/v2/instrument-research.md](docs/v2/instrument-research.md), `tools/librarian.py`.
- `tools/refcurve.py`, `tools/catalogue_stats.py`, [data/README.md](data/README.md) for catalogue measurements.
- Voices: [docs/voice/GENERAL.md](docs/voice/GENERAL.md), [VOICES.md](docs/voice/VOICES.md), [MIXING.md](docs/voice/MIXING.md), `docs/voice/languages/<code>.md`.

**Site / engineering agent** (site, engine code, tools):
- Engine: [docs/agents/engine-rules.md](docs/agents/engine-rules.md), [repo-map.md](docs/agents/repo-map.md), [known-limits.md](docs/agents/known-limits.md); keep [docs/MANUAL.md](docs/MANUAL.md) in sync; smoke test in [engine-setup.md](docs/agents/engine-setup.md).
- Site: [site/README.md](site/README.md), [site/AGENTS.md](site/AGENTS.md) (Next.js rules), [ORCHESTRATION.md](docs/ORCHESTRATION.md) "The website" and its design decisions.
- Tools: their docstrings; [track-storage.md](docs/agents/track-storage.md) for `upload_track.py`; [git.md](docs/agents/git.md).

**Setup** (third-party resources, environment): [docs/agents/engine-setup.md](docs/agents/engine-setup.md); [ORCHESTRATION.md](docs/ORCHESTRATION.md) "Step 0"; `engine/third_party.json`; [track-storage.md](docs/agents/track-storage.md) "Environment"; hosts to allow in [HANDOFF.md](docs/HANDOFF.md) section 0.

## Where things are

| Folder | What |
|---|---|
| `engine/` | the studio: instruments, the instrument bank, the hand, the ears, mix, master, genre and voice catalogues; v2: `v2/` (the step workflow), `checks/` (the check registry), `genres/<genre>/` (workflow, checks, pool) |
| `docs/` | manual, genre briefs, production, mastering, lessons, orchestration, handoff; v2: `V2.md` (the spec), `steps/` (shared step docs), `genres/<genre>/` (genre step configs), `v2/` (research) |
| `docs/agents/` | the agent handbook this file routes to |
| `docs/voice/` | voice research: catalogue, mixing, general science, one profile per language |
| `prompts/` | producer and remix brief templates (v1); `v2/` step, reviewer, resolver and holistic templates; `control/` control-test briefs |
| `tools/` | setup, third-party assets, publishing, measurement scripts; `tools/remix/` |
| `site/` | the website (Next.js); `site/data/tracks.json` is the canonical track list |
| `data/` | reference lists behind the catalogue numbers (identifiers only) |
| `examples/` | test projects (`engine-test.json`) and A/B studies |
| `sessions/` | local working area, one folder per track; historical records, published to the bucket |
| `assets/` | badge and README images |

Full map: [docs/agents/repo-map.md](docs/agents/repo-map.md).
