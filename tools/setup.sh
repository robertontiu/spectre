#!/usr/bin/env bash
# Engine setup: everything the engine, the producer and the measurement tools need, before any work on a track.
# Every third-party resource is listed in engine/third_party.json (official link or manual steps, licence,
# size, sha256, install location, search hint) and installed from its official source; nothing is bundled.
#   1. system tools and the pip requirements
#   2. tools/engine_assets.py install       (official sources)
#   3. tools/engine_assets.py pull          (an optional private mirror, only if its environment variables are
#                                            set: SPECTRE_MIRROR_BUCKET and SPECTRE_S3_*; fills in what is still missing)
#   4. the instrument bank (docs/MANUAL.md "Bank instruments"): FluidSynth from the package manager, sfizz built
#      from its pinned source tarball when an active pool uses SFZ (`engine_assets.py bank players --needed`), then
#      the active genres' pools only (`engine_assets.py bank install`; the orchestrator sets the active genres with
#      `engine_assets.py bank activate <genre>...`), trimmed to the bank budget (SPECTRE_BANK_BUDGET_GB, 20 GB)
#   5. tools/engine_assets.py status        (exits non-zero while a required resource is missing)
# `tools/setup.sh --required` installs only the required resources (about 2.1 GB: the voicebanks, the vocoder and
# Whisper small; enough to produce tracks). Without it every resource is installed, the optional references and
# Whisper medium included (about 5 GB).
# Python: run it inside a virtual environment (python3 -m venv .venv && . .venv/bin/activate) unless this machine's
# own Python is meant to carry the packages; outside one, pip installs into the system Python.
# In a Claude Code cloud environment the variables are only set once the session runs (not in the
# environment's setup script), so run this at the start of the session; it skips what is already there.
# If a required resource is still missing at the end: search for its official source (search_hint in the
# manifest), verify licence, size and sha256, install it (`engine_assets.py import <zip>` for a zip) and
# update the manifest's link (docs/agents/engine-setup.md; docs/ORCHESTRATION.md, "Step 0").
set -euo pipefail
cd "$(dirname "$0")/.."

ONLY=""
if [ "${1:-}" = "--required" ]; then ONLY="--required"; fi

if ! command -v ffmpeg >/dev/null; then
  if command -v brew >/dev/null; then brew install ffmpeg || true
  elif command -v apt-get >/dev/null; then (apt-get update -qq && apt-get install -y -qq ffmpeg) || true; fi
  command -v ffmpeg >/dev/null || echo "setup: install ffmpeg by hand (mp3 export)"
fi

PIPFLAGS="-q"
if [ -z "${VIRTUAL_ENV:-}" ]; then PIPFLAGS="-q --break-system-packages"; fi
python3 -m pip install $PIPFLAGS -r requirements.txt
# pyworld is for measurement scripts only (examples/vocals/svs/) and builds from source where no wheel exists
# (it needs a C++ compiler); a failure here never blocks the engine.
python3 -m pip install $PIPFLAGS "pyworld>=0.3.4" \
  || echo "setup: pyworld did not install (needs a C++ compiler); only examples/vocals/svs/ measurements use it"

python3 tools/engine_assets.py install $ONLY

if [ -n "${SPECTRE_MIRROR_BUCKET:-}" ] && [ -n "${SPECTRE_S3_ACCESS_KEY_ID:-}" ]; then
  python3 tools/engine_assets.py pull || echo "setup: the mirror did not answer"
fi

# Instrument bank players. FluidSynth (LGPL-2.1-or-later) is packaged (Ubuntu universe: libfluidsynth3; Homebrew:
# fluid-synth). sfizz (BSD-2-Clause) is not packaged on Ubuntu 24.04: it is built from source, which needs cmake and
# a C++ compiler, only when an active pool uses an SFZ instrument.
if ! python3 -c "import ctypes.util, sys; sys.exit(0 if ctypes.util.find_library('fluidsynth') else 1)"; then
  if command -v brew >/dev/null; then brew install fluid-synth || true
  elif command -v apt-get >/dev/null; then (apt-get update -qq && apt-get install -y -qq libfluidsynth3) || true; fi
fi
if ! command -v cmake >/dev/null || ! command -v c++ >/dev/null; then
  if command -v brew >/dev/null; then brew install cmake ninja || true
  elif command -v apt-get >/dev/null; then (apt-get update -qq && apt-get install -y -qq cmake g++ ninja-build) || true; fi
fi
BANK_OK=1
python3 tools/engine_assets.py bank players --needed || BANK_OK=0
python3 tools/engine_assets.py bank install || BANK_OK=0
# keep only what the genres in work use (V2 8.6): libraries of genres no longer active go
python3 tools/engine_assets.py bank trim || true

if ! python3 tools/engine_assets.py status; then
  echo
  echo "setup: FAILED: a required third-party resource is still missing (see above)." >&2
  echo "setup: find its official source (search_hint in engine/third_party.json), verify it, install it, update the manifest." >&2
  exit 1
fi
if [ "$BANK_OK" = 0 ]; then
  echo "setup: the instrument bank is incomplete (see above); a render installs a missing instrument on demand," >&2
  echo "setup: and a dead link is flagged for the librarian (engine_assets.py bank flags)." >&2
  exit 1
fi
echo "setup: ok, every required resource is installed"
