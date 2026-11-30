# Hip hop: Detail (genre config)

Adds to [docs/steps/detail.md](../../steps/detail.md). Evidence: [reference.md](reference.md) CRAFT 7; G (transitions).

## The devices of the genre

Drop-out (drums or the 808 cut for the last beat or bar before a section); filter sweep (low-pass the music for the last bars and open on the downbeat); riser, reverse cymbal or reversed note into a downbeat; downlifter or impact on it; a snare or hat roll in the last half-bar; the **808 stop**, then a slide back in on the hook; tape stop (collapse, ending, exhaustion); delay throws at phrase ends; crash-and-cut [R: reference.md CRAFT 5, 7; G].

## Rules

- **detail.hiphop.R1** [tool] Every hook entry is set up: in the last bar before each hook at least one device or drop-out is placed. *Check:* `detail.section_setup`, for sections of kind `hook`. *Source:* [R: reference.md CRAFT 7]; "every hook" is hand-tuned; warn.
- **detail.hiphop.R2** [tool] Drop-outs are real: where a drop-out of the drums or the 808 is declared, the stem's level in that span is at least 30 dB under its level in the bar before, tails included. *Check:* `detail.dropout_depth`. *Source:* "Silence = anticipation; the return = release" [R: reference.md CRAFT 7]; true silence needs tails stopped [R: LESSONS.md session 007]; 30 dB hand-tuned.
- **detail.hiphop.R3** [judge] The devices match the brief's reading: the ledger names the track's main transition gesture and its meaning from the genre's map (build and release, drop-out without return, delayed resolution, abrupt cut, erosion), and it is not one that states a wrong feeling of the brief. *Source:* "Emotional mapping of transitions" [R: reference.md CRAFT 7]; detail.general.R18 is the guide form of it.
- **detail.hiphop.R4** [guide] An aggressive beat cuts hard: silence, then a slam; keep it dry and close. *Source:* [R: reference.md "Aggressive hip hop"].
- **detail.hiphop.R5** [guide] Fewer devices than a dance track: the drop-out and the 808 stop do most of the work; a riser on every 8 bars reads as EDM. *Source:* [I]; [R: reference.md CRAFT 7 order of devices].

## Rule room

**Fixed 25% / free 75%**, as shared (hand-tuned). First value; derivation: [control-run1-analysis.md](../../v2/control-run1-analysis.md).

## Shared rules, configured

| Rule | Value here | Source |
|---|---|---|
| detail.general.R4 | on: highlight drought 32 felt bars, event drought 16 | PRODUCTION.md 4c |
| detail.general.R5 | off (not a DJ genre) | PRODUCTION.md 4c |
| detail.general.R6 | clap and snare rolls no faster than 16ths; hat rolls exempt | shared |

## Checks needed

| Check id | What it measures | Default here | Threshold source | Rules |
|---|---|---|---|---|
| `detail.section_setup` (new) | a device or declared drop-out in the last bar before each `hook` section | present; warn | CRAFT 7; hand-tuned | R1 |
| `detail.dropout_depth` (new) | level of the dropped stem in a declared drop-out against the bar before | at least 30 dB under; warn | LESSONS.md 007; hand-tuned | R2 |
| `seams.unprepared_swap`, `seams.carried_jump`, `events.bare_freeze`, `events.highlight_drought`, `events.drought_bars`, `groove.roll_rate`, `phone.top_end`, `detail.lead_mask_delta`, `detail.in_key` | as shared | shared | shared | detail.general |
| `tension.respiro_rise` | off | | | |
