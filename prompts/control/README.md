# Control test prompts

A control test is one fixed brief given word for word to several producer runs, so the runs can be compared and the comparison repeated later. The brief is kept here as it was sent. The only line that differs between runs is the session path, written as a placeholder (`<NNN>-fixed-point-<model>`).

## `fixed-point.md`: "Fixed Point" (jazz, small-combo medium swing)

A fixed specification of a jazz track. About three quarters of the decisions are marked FIXED, and the producer owns the rest (marked YOURS). It works as a control because every run starts from the same musical decisions.

### Run 1 (2026-11, v1 workflow)

The same brief went to four runs, one per model:

| Session | Model | Final master |
|---|---|---|
| 024-fixed-point-haiku | Haiku 5.5 | v027 |
| 025-fixed-point-sonnet | Sonnet 5.5 | v026 |
| 026-fixed-point-opus | Opus 5.5 | v028 |
| 027-fixed-point-fable | Fable 5.2 | v033 |

What the runs measured (the master report, the `listen` checks and the agents' transcripts):

| | Haiku (024) | Sonnet (025) | Opus (026) | Fable (027) |
|---|---|---|---|---|
| Iterations | 27 | 22 | 31 | 37 |
| Loudness / true peak | -14.0 LUFS / -1.1 dBTP | same | same | same |
| Loudness range | 6.8 LU | 5.9 LU | 6.5 LU | 5.2 LU |
| FIXED items | held | held, with two bends (automation past ±3 dB; an added hat stroke) | held, with two bends (walking bass in head A3; automation past ±3 dB) | held |
| Checks still flagged | 41-bar highlight drought (left open); bass thin at 100-250 Hz | "two songs" and the bar-100 freeze, explained in the journal | none | 33-bar drought (norm 32), explained in the journal |
| Stopped a stage early | no | yes (mix 3 iterations, master 2) | no | no |
| Token cost at API list prices | $1.96 | $4.05 | $14.38 | $25.38 |

No run reported a FIXED item as impossible; the bends were found later by measurement. Analysis and the rule-room values derived from this run: [docs/v2/control-run1-analysis.md](../../docs/v2/control-run1-analysis.md).

The sessions are backed up to the private mirror bucket (`tools/backup_sessions.py pull <NNN>`). None of them is published.

The owner's conclusion, by ear: there is a noticeable improvement from each model to the next, from Haiku to Sonnet to Opus to Fable.

### Run 2 (planned): after v2

The owner will rerun the control once v2 ([docs/V2.md](../../docs/V2.md)) is done. The same brief will go through the v2 workflow (genre `jazz_swing_combo`), so the runs can be compared with run 1.
