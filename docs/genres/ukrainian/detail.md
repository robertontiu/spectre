# Ukrainian folk for trap: Detail (genre config)

Adds to [docs/steps/detail.md](../../steps/detail.md). A **light** step here: the tested folk-trap tracks moved with cuts, subtraction and the instruments' own signals, not with risers. Tags: [V] verified, [B] book, [R] sourced or measured, [I] inference, hand-tuned (docs/steps/README.md "Evidence labels"); an id such as S3 names the source in the genre README.

## What detail is in this genre

- **Cuts before risers:** a riser read as festival hype and was removed; hard cuts (an eighth of silence before the slam) replaced it; no risers and no major lift kept the hype out [R S94].
- **True silence** needs the tails stopped: an exit cut does not stop tails; use section mute automation [R S118].
- **The tradition's own signals** are the transitions: a trembita call on its natural harmonics between sections, a hoekannia-style call, a siren or machine sound that is cut off (tested) [R S39].
- **Trap ear candy** stays inside the kit: a hat roll into the line, an 808 glide, a reversed tail of a sound already in the track [R S119].

## Rules

- **detail.ukrainian.R1** [tool] Noise-based detail (wind, rain, vinyl, breath, sweeps) stays under the target curve on the phone view and is low-passed at or below 6 kHz. *Check:* `phone.top_end`. *Source:* [R S120].
- **detail.ukrainian.R2** [judge] Every folk sound Detail adds belongs to an instrument the palette already casts in a musical role: a signal, a roll or a call on a cast instrument passes; a folk instrument that appears only as an effect fails. *Source:* [R S14]; detail.general.R13 [R].
- **detail.ukrainian.R3** [guide] Prefer the cut, the dropout and the instrument's own signal to a riser or an impact. *Source:* [R S94].
- **detail.ukrainian.R4** [guide] A device keeps its meaning: if a call has announced the hook three times, do not use it to announce something else unless that is the surprise. *Source:* detail.general.R11 [R].

## Rule room

**Fixed 25% / free 75%**, as shared (hand-tuned). Fixed: noise under the curve, folk sounds only from cast instruments. Free: every device, and whether there are any.

## Shared rules, configured

| Shared rule | Value in this genre | Source |
|---|---|---|
| detail.general.R4 | `events.highlight_drought` over 32 bars and `events.drought_bars` over 16 (shared, calibrated) | [R S84] |
| detail.general.R5 | `tension.respiro_rise` off | shared default (not a DJ genre) |
| detail.general.R6 | applies to clap and snare; hat rolls are exempt | [R S44] |

## Checks needed

| Check id | What it measures | Threshold in this genre | Threshold source | Rules |
|---|---|---|---|---|
| `phone.top_end` | existing `listen --phone`, per section, after this step | existing thresholds | [R S9]; [R S121] | R1 |

