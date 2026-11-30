# Ukrainian folk for trap: Detail (genre config)

Adds to [docs/steps/detail.md](../../steps/detail.md). A **light** step here: the folk-trap sessions moved with cuts, subtraction and the instruments' own signals, not with risers. Evidence labels as in [docs/steps/README.md](../../steps/README.md): [V] verified in this research session (2026-11-30), [R] sourced or measured in this repository, [I] inference, hand-tuned. "reference.md" is the v1 research, carried whole: open the section a rule names.

## What detail is in this genre

- **Cuts before risers:** a riser read as festival hype and was removed; hard cuts (an eighth of silence before the slam) replaced it; no risers and no major lift kept the hype out [R: LESSONS.md sessions 002, 003].
- **True silence** needs the tails stopped: an exit cut does not stop tails; use section mute automation [R: LESSONS.md session 005, engine fixes].
- **The tradition's own signals** are the transitions: a trembita call on its natural harmonics between sections, a hoekannia-style call, a siren or machine sound that is cut off (session 005) [R: reference.md].
- **Trap ear candy** stays inside the kit: a hat roll into the line, an 808 glide, a reversed tail of a sound already in the track [R: CRAFT.md 2, 3, 7].

## Rules

- **detail.ukrainian.R1** [tool] Noise-based detail (wind, rain, vinyl, breath, sweeps) stays under the target curve on the phone view and is low-passed at or below 6 kHz. *Check:* `phone.top_end`. *Source:* "rain, wind and breath under about 4-6 kHz" [R: LESSONS.md "The top end is where synthesized noise gives itself away"].
- **detail.ukrainian.R2** [judge] Every folk sound Detail adds belongs to an instrument the palette already casts in a musical role: a signal, a roll or a call on a cast instrument passes; a folk instrument that appears only as an effect fails. *Source:* "the folk elements must carry the feeling, not decorate it" [R: LESSONS.md "Folk-fusion genres need three things"]; detail.general.R13 [R].
- **detail.ukrainian.R3** [guide] Prefer the cut, the dropout and the instrument's own signal to a riser or an impact. *Source:* [R: LESSONS.md sessions 002, 003].
- **detail.ukrainian.R4** [guide] A device keeps its meaning: if a call has announced the hook three times, do not use it to announce something else unless that is the surprise. *Source:* detail.general.R11 [R].

## Rule room

**Fixed 25% / free 75%**, as shared (hand-tuned). Fixed: noise under the curve, folk sounds only from cast instruments. Free: every device, and whether there are any. First value; derivation of the shared values: [control-run1-analysis.md](../../v2/control-run1-analysis.md).

## Shared rules, configured

| Shared rule | Value in this genre | Source |
|---|---|---|
| detail.general.R4 | `events.highlight_drought` over 32 bars and `events.drought_bars` over 16 (shared, calibrated) | PRODUCTION.md 4c [R] |
| detail.general.R5 | `tension.respiro_rise` off | shared default (not a DJ genre) |
| detail.general.R6 | applies to clap and snare; hat rolls are exempt | CRAFT.md 2 [R] |

## Checks needed

| Check id | What it measures | Threshold in this genre | Threshold source | Rules |
|---|---|---|---|---|
| `phone.top_end` | existing `listen --phone`, per section, after this step | existing thresholds | LESSONS.md; MANUAL.md | R1 |

## Sources

- [R] docs/UKRAINIAN.md in [reference.md](reference.md); docs/LESSONS.md sessions 002-006; docs/CRAFT.md 7.
