# tools/remix: job slots and remix delivery

Two cross-track helpers. `waitfree.sh` guards every heavy job (AGENTS.md rule 7); `deliver.py` makes the delivery
files of a remix or remaster pass of a v2 track (`tools/v2.py reopen`, prompts/v2/remix.md, docs/V2.md 7.4). A v1
track (no `v2.json`) is not remixed in place: it is ported into a new v2 session (`tools/v2.py port`, docs/V2.md
"Porting a v1 track"). Run them from anywhere; they find the repo from their own path.

| File | What it does |
|---|---|
| `waitfree.sh [render\|master\|whisper]` | Waits for a slot sized to the machine (AGENTS.md rule 7): `render` while fewer than `MAX_RENDERS` renders run (2 on 14 GB or more, else 1) and no master; `master` beside at most one render on a 14 GB machine (none on a smaller one), never beside another master or Whisper; `whisper` when no other Whisper and no master runs. Memory: 9000 MB free before a render or master, 5000 before Whisper (`RENDER_MB`, `MASTER_MB`, `WHISPER_MB` override). No argument: the old rule, nothing heavy running. Matches real python processes by name, so waiting shell wrappers never count. Polls every second. |
| `deliver.py <session> <pub mp3> <vNNN> <section[,section]> [--contour-only]` | The section loudness contour (each section relative to the whole track, remix against published; flags changes over 1 LU). Without `--contour-only` it also writes the loudness-matched `ab-published.mp3` / `ab-remix.mp3` of the peak section(s) and `remix-candidate.mp3`. |

Typical end of a remix pass, once the master step has rendered and mastered the candidate:

```bash
python3 tools/remix/deliver.py sessions/NNN-name <title-slug>-mastered.mp3 vNNN <peak section> --contour-only
# the chosen version, for the owner's A/B by ear (nothing is published before their approval, AGENTS.md rule 11):
python3 tools/remix/deliver.py sessions/NNN-name <title-slug>-mastered.mp3 vNNN <section>,<section>
```

The lessons of the 2026-11-25 remix pass of the first 15 tracks (undo old-curve carving in steps, separate kick and
808 with a keyed `dyneq`, check the section contour after every master) are in docs/LESSONS.md "Remix pass
(2026-11-25)".
