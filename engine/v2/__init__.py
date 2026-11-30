"""Spectre v2: the step workflow (docs/V2.md sections 2, 4, 5, 10 and 12).

Modules:
  library    the 12-step library (steps.json): steps, the layer each owns, the sanctioned merges Song and Loop,
             the bass homes, each step's checks and views (extension points for the checks registry and views)
  workflow   engine/genres/<genre>/workflow.json: schema, loader, validation, the per-session unit order
  layers     the layered project (sessions/NNN/project/<layer>.json): the layer -> field ownership map, validation,
             the merge into the single project dict studio.py renders, and the v1 -> layers splitter
  ledger     ledger.json: fixed-shape blocks under a size cap, accumulating locks, the lock check
  scorecard  scorecard.json: per step and per model, every check, verdict, round, reopening and ruling
  session    a v2 session on disk (v2.json): init, step-begin snapshots, the ownership diff, step-end

The command line is tools/v2.py. studio.py renders a v2 session through `layers.load_project`.
"""
import os

ENGINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REPO = os.path.dirname(ENGINE)
