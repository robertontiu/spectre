"""Spectre v2: the step workflow (docs/V2.md sections 2-5, 7, 9, 10 and 12).

Modules:
  library    the 12-step library (steps.json): steps, the layer each owns, the sanctioned merges Song and Loop,
             the bass homes, each step's checks and views (extension points for the checks registry and views)
  workflow   engine/genres/<genre>/workflow.json: schema, loader, validation, the per-session unit order
  layers     the layered project (sessions/NNN/project/<layer>.json): the layer -> field ownership map, validation,
             the merge into the single project dict studio.py renders, and the v1 -> layers splitter
  ledger     ledger.json: fixed-shape blocks under a size cap, accumulating locks, the lock check
  scorecard  scorecard.json: per step and per model, every check, verdict, round, reopening and ruling
  session    a v2 session on disk (v2.json): init, step-begin snapshots, the ownership diff, step-end
  queue      the queue (queue.json): requests, the reopen graph and its caps, smart invalidation, review rounds,
             next_action (what the orchestrator runs now)
  resolver   the genre tie-breaker, the resolver's rulings (ledger locks at the ruling's priority), the rulings log
  checkrun   a unit's mechanical checks against the current layers (engine/checks registry, plus built-ins)
  packs      the input packs of the step agent, the reviewer, the resolver and the holistic pass (prompts/v2/)
  leadmode   instrument | vocal_ready | voice: checks, the guide melody MIDI and reference stem, vocal window, fills
  remix      remaster, remix and new versions of a finished track: reopen one unit as a new pass (V2 7.4)

The command line is tools/v2.py. studio.py renders a v2 session through `layers.load_project`.
"""
import os

ENGINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REPO = os.path.dirname(ENGINE)
