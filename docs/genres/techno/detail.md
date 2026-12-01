# Techno: Detail

Genre config for step 9 (Detail). Read the shared doc [docs/steps/detail.md](../../steps/detail.md) first and whole; this file holds only what techno adds or changes. Where the two disagree, this file wins.

Evidence tags as in [docs/steps/README.md](../../steps/README.md) "Sources": [V] verified, [B] a book, [R] sourced or measured (the source is named), [I] inference, hand-tuned (a starting value that moves with the owner's verdicts). An id after the tag ([R S6]) names the source group in this genre's README "Sources".

Runs merged with Performance as one agent: it writes the `detail` and `performance` layers ([workflow.md](workflow.md)). The shared Detail doc applies whole. In techno the ride is the main transition tool (performance.md); devices are few.

## The genre's devices

Noise sweeps, risers and filtered loops in breakdowns; reverse claps and snare rolls in transitions; delay throws; reverb and delay sends ridden; a kick repeat or tom fill at phrase ends (those two are Groove's); industrial static and drones [R S5]. In the engine: `exit` (`riser`, `rise`, `reverse`, `cut`, `lpf`, `tapestop`, `silence`), `enter` (`impact`, `crash`, `downlifter`), `"fx_model": 2` [R S10].

FX must not replace the groove as the build [R S5]: a riser, a white-noise sweep and a snare roll into silence on every section is festival EDM (palette.md, nearest wrong sounds).

**Rolls stop at 16ths.** A clap or snare rolled faster than 16ths fused into an 80-100 Hz flutter and was heard as a fault [R S12], and detail.general.R6 forbids noise rolls faster than 16ths. A rising pitch or filter carries the rest of the climb.

## Shared rules, configured

| Shared rule | Value here | Source |
|---|---|---|
| detail.general.R4 `events.highlight_drought`, `events.drought_bars` | on: 32 bars without a highlight, 16 without any event | [R S12] |
| detail.general.R5 `tension.respiro_rise` | on; error at this step | [R S12] |

## Rules

- **detail.techno.R1** [tool] After this step the track has at least one freeze or kick stop and none is bare. *Check:* `events.no_freeze`, `events.bare_freeze`. *Source:* [R S12].
- **detail.techno.R2** [tool] Full stops are few: at most 3 moments in the track where every track is silent for a beat or more. *Check:* `events.full_stops` (new). *Source:* [R S3, S5]; the number is hand-tuned.
- **detail.techno.R3** [guide] Ride before device: move the hook's filter or the rumble toward the next section; lay an effect over a join only where no sound can carry it. *Source:* [R S5; docs/steps/detail.md R14].
- **detail.techno.R4** [guide] A stop in a dense mix reads only if more than the kick leaves; the go accelerates inside the breath. *Source:* [R S12; docs/steps/detail.md R16].
- **detail.techno.R5** [guide] Ear candy comes from the track's own sounds: a throw of the hook, a reversed clap, a shot of the rumble. *Source:* [R S12].

## Rule room

**Fixed 25% / free 75%**, as shared (hand-tuned). Fixed: one approached freeze, few full stops, the shared seam and event checks. Free: which devices, where. First value; derivation of the shared values: [control-run1-analysis.md](../../v2/control-run1-analysis.md).

## Checks needed

| Check id | What it measures here | Value, severity | Threshold source | Rules |
|---|---|---|---|---|
| `events.no_freeze` | existing flag | at least 1; error | [R S12], calibrated | R1 |
| `events.bare_freeze` | existing flag | none; error | [R S12], calibrated | R1 |
| `events.full_stops` | count of spans of a beat or more with every stem under -60 dBFS | at most 3; warn | hand-tuned | R2 |
| `scope.layer_ownership` | configured for the merged step: `detail`, `performance` | error | workflow.md | (merge) |
