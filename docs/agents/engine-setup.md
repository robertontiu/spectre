# Engine setup: environment and third-party resources

Moved from AGENTS.md ("Engine setup: third-party resources" and section 3, "Setup"). Back to the router: [AGENTS.md](../../AGENTS.md). The step-by-step procedure, including what to do when a link fails, is [docs/ORCHESTRATION.md](../ORCHESTRATION.md) "Step 0, before any session: engine setup".

## Third-party resources (owner's rule, 2026-11-25)

Before any work on a track, the orchestrating agent makes sure everything the engine and its measurements need is installed: run `tools/setup.sh` (pip requirements, then `tools/engine_assets.py install` from the official sources, then the optional private mirror if its environment variables are set, then `status`; it exits non-zero while a required resource is missing). Every third-party resource (voicebanks, vocoder, Whisper models, reference recordings and datasets) is listed in **`engine/third_party.json`**: what needs it, required or optional, licence, official page, direct link or manual steps, size, sha256, install location and a `search_hint`. Nothing third-party is ever bundled or committed (several licences forbid redistribution).

**Reading `install`'s output:** `ok` / `have` installed; `skip` fetched on demand or only on request (TIGER); `todo` needs you, with its reason: *download interrupted* (retried with backoff already; the link works, run `install <id>` again later), *no direct link recorded yet* (the official source is the entry's `page`; find the file and record its URL: never report this as having no official link), *link dead* or a size / sha256 mismatch (the source moved; search again). Optional entries get the same treatment. Where the GitHub API answers 403 but git works, list a repository with `git clone --filter=blob:none --no-checkout` and `git ls-tree`, and record raw.githubusercontent.com links pinned to a commit.

**If a link fails:** follow ORCHESTRATION.md "Step 0", items 2-3: the official source first (the entry's `search_hint`), licence and files checked, the manifest's link updated; the optional private mirror (`engine_assets.py pull`, configured only through environment variables) is a fail-safe after that, never the first choice.

## Requirements

Python 3.11+ (developed on 3.13), ffmpeg on PATH, about 8 GB of RAM (16 GB is comfortable) and 8-10 GB of disk: 2.1 GB of required models (5 GB with the optional ones), about 1 GB of Python packages, and about 35 MB of WAVs per render per minute of track (every render is kept until the session's clean-up: a full 3-minute session writes 2.5-4 GB). The agent must be able to look at PNG images: they are its ears. Tested on Linux; macOS (setup.sh installs ffmpeg with Homebrew if it is there) and Windows (through WSL) are untested.

In a fresh clone, from the repo root:

```bash
python3 -m venv .venv && . .venv/bin/activate   # recommended: keeps the packages out of the system Python
tools/setup.sh --required                        # the required models only (about 2.1 GB); without the flag, everything (about 5 GB)
```

Measured on a clean cloud container (2026-11-26; fresh HOME, no `SPECTRE_*` variables): `tools/setup.sh --required` 2.7 minutes in all (the pip requirements 0.9 GB in the venv, the models 2.1 GB in `~/.cache/spectre`); the full `tools/setup.sh` 14.6 minutes and 5.1 GB, of which about 8 minutes was Wikimedia rate-limiting the optional `refs-anthem`. Download speed sets the time on a home connection. `pyworld` (measurement scripts in `examples/vocals/svs/` only) is installed separately and may compile from source; a failure there does not stop setup. The private mirror is skipped without its variables.

**Optional entries in your own clone.** An optional resource that ends as `todo` (for example `refs-anthem` after a rate limit, or a flaky host) does not affect producing tracks: it serves research and measurement scripts only. The Step 0 duty to resolve every `todo` is the owner's workspace rule; elsewhere, report it and carry on.

Without setup.sh: `pip install -r requirements.txt`, then `python3 tools/engine_assets.py install --required` (see "Third-party resources" above and `engine/third_party.json`).

## Voices: voicebanks, vocoder, Whisper

Sung words (`singer`) use DiffSinger voicebanks, neural models trained on singers (approved by the owner; every other sound is an instrument: a third-party sampled library first, own synthesis as a fallback, no neural model). Their files are not in the repo (the voicebank terms forbid redistributing them): banks go in `~/.cache/spectre/svs/<bank>/bank/` and the Potluck vocoder in `~/.cache/spectre/svs/potluck/` (links and licences in engine/third_party.json; `SPECTRE_SVS_DIR` moves them). The Whisper models for word checks go in the Hugging Face cache at `~/.cache/spectre/svs/hf` (the scripts set `HF_HOME` to it). Rendered phrases are cached in `~/.cache/spectre/svs/phrases/`: safe to delete, they regenerate bit for bit. Only projects with a `singer` track need any of this.

## Instrument bank: sampled libraries, players, storage (since 2026-11-30)

The instrument bank (docs/V2.md section 8; how a project plays it: docs/MANUAL.md "Bank instruments") plays third-party sampled instruments. Libraries are listed in `engine/third_party.json` like every other resource (`root: "bank"`, sha256 pinned per file in `engine/bank_files/<id>.json`; read it through `engine/manifest.py`, never `json.load` directly), definitions in `engine/bank.json`, genre pools in `engine/genres/<genre>/pool.json`. Commands: `python3 tools/engine_assets.py bank <command>` (the list is in `tools/bank_assets.py`'s docstring).

**Players.** Both are third-party resources in `engine/third_party.json` (`system`), loaded through ctypes:

- **FluidSynth** (SF2/SF3), LGPL-2.1-or-later, used unmodified as a shared library: `apt-get install -y libfluidsynth3` (Ubuntu universe; 2.3.4 on 24.04) or `brew install fluid-synth`. `SPECTRE_FLUIDSYNTH_LIB` points at another build.
- **sfizz** (SFZ), BSD-2-Clause: not packaged on Ubuntu 24.04, so `bank players` downloads the pinned 1.2.3 release tarball (github.com release asset, size and sha256 checked), builds it with cmake (needs cmake and a C++ compiler; ninja if present; about a minute on 4 cores) and installs it into `~/.cache/spectre/tools/sfizz/`. `SPECTRE_SFIZZ_LIB` points at another build. sfizz loads each SFZ with every sample in RAM (`hint_ram_based`): streaming from disk was not reproducible run to run, so a big library costs its decoded size in memory during a render (count it in AGENTS.md rule 7's headroom).

`tools/setup.sh` installs FluidSynth (and cmake/g++/ninja) through the package manager, then runs `bank players --needed` (builds sfizz only when an active pool uses SFZ) and `bank install`.

**Storage** (docs/V2.md section 12). The bank lives in `$SPECTRE_BANK` (default `~/.cache/spectre/bank`), never in git.

- **Active genres:** the orchestrator sets them before a session, `bank activate <genre>... [--add]`; on a machine where that was never run they are `default_active` in `engine/bank.json` (the pilot `jazz_swing_combo`, whose pool plays sampled piano, bass, guitar and stick kit: about 1.2 GB, counted as required by `engine_assets.py status`, and sfizz is built); setup and `bank install` install only what their pools use (`--genre`, `--def`, a library id or `--all` install more).
- **Checksums:** every file is checked against its pinned sha256; a mismatch fails the install and keeps nothing.
- **Dead link or changed file:** the private mirror is tried (objects `bank/<file path>`, configured only through the mirror's environment variables like `engine_assets.py pull`), and only for a library whose licence allows redistribution (`bank.json` licences, `licence.redistribute`); otherwise the library is flagged for the librarian (`bank flags`), who finds the official source again. `bank push` fills the mirror with redistributable libraries only.
- **Trim and budget:** `bank trim` deletes every bank file no active pool uses. It runs on its own when new work starts: `bank activate <genre>...` without `--add` replaces the active list and trims the old genres' libraries (V2 8.6; `--add` for work running side by side trims nothing), and `tools/setup.sh` trims after installing. The budget, `SPECTRE_BANK_BUDGET_GB` (default 20), is enforced after every install: least recently used libraries outside the active pools go first (a library's `.last_used` marker is touched by every render that plays it); `bank budget` runs it by hand and exits 1 when the active pools alone exceed it.
- **On demand:** a render that needs a missing or trimmed instrument installs it first (`SPECTRE_BANK_OFFLINE=1` makes it fail instead).
- **Other variables:** `SPECTRE_GENRES_DIR` (another pools folder; the tests use `examples/bank-test/genres`), `SPECTRE_BANK_STAGING` (the librarian's staging area, default `~/.cache/spectre/bank-staging`).

**Check and test.** `bank status [--verify]` (active genres, each pooled library, the size against the budget, the players, flags), `bank check` (validates licences, definitions and pools: run it after editing any of the three files). `python3 tools/test_bank.py` (after `tools/remix/waitfree.sh render`; about 15 s; `--offline` skips the download from raw.githubusercontent.com) runs the bank's tests in temporary folders: licences, MIDI messages, both players, the CC0 test ocarina end to end (installed, verified, played by role from the test pool and by definition, rendered twice in fresh processes, bit-identical), trim and re-download, the LRU budget, a checksum failure and a dead link (mirror or flag).

## Smoke test

Smoke test (about 20 s to render, 20 s to listen, 1-2 minutes to master). In a scratch folder of your own (AGENTS.md rule 8); `<repo>` is the absolute path of the clone:

```bash
SMOKE=$(mktemp -d) && cp <repo>/examples/engine-test.json $SMOKE/project.json
cd $SMOKE && export BEAT_DIR=$PWD
python3 <repo>/engine/studio.py render && python3 <repo>/engine/studio.py listen
python3 <repo>/engine/studio.py master --genre trap   # writes renders/v001.master.{wav,mp3,png,report.json}
```
Open `ear.png` and `renders/v001.master.png` to check that the pipeline works, then delete the folder. After a change to the instrument bank (engine/bank.py, the players, the bank's tools), run `python3 tools/test_bank.py`. After a change to the modern-strand tools (`acid`, the 909 drums, `shimmer`, `granular`, `suppress`, section automation of sounds), also render `examples/trance-modern-test.json` (about 10 s; it exercises all of them) and, for engine changes in general, check that an earlier project's premaster stays bit-identical. After a change to `engine/v2/`, `tools/v2.py` or the project loader in `studio.py`, run `python3 tools/v2_smoke.py` (about 3 minutes; it renders engine-test before and after v2, and jazz-test and trance-modern-test as layered projects, and checks the ownership diff, locks and the ledger cap; `--no-render` for the checks alone).
