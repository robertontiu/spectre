# Techno: Detail

Genre config for step 9 (Detail). Read the shared doc [docs/steps/detail.md](../../steps/detail.md) first and whole; this file holds only what techno adds or changes. Where the two disagree, this file wins.

Evidence: [reference.md](reference.md) is the v1 brief carried whole; sections are cited by title. Labels: [V] [B] [R] [I] and hand-tuned as in [docs/steps/README.md](../../steps/README.md); [M] measured, [S] a named source, [H] hand-tuned are the v1 brief's own labels, kept where a value is carried over.

Runs merged with Performance as one agent: it writes the `detail` and `performance` layers ([workflow.md](workflow.md)). The shared Detail doc applies whole. In techno the ride is the main transition tool (performance.md); devices are few.

## The genre's devices

Noise sweeps, risers and filtered loops in breakdowns; reverse claps and snare rolls in transitions; delay throws; reverb and delay sends ridden; a kick repeat or tom fill at phrase ends (those two are Groove's); industrial static and drones [R: reference.md "Sound design", FX and noise] [S]. In the engine: `exit` (`riser`, `rise`, `reverse`, `cut`, `lpf`, `tapestop`, `silence`), `enter` (`impact`, `crash`, `downlifter`), `"fx_model": 2` [R: reference.md "Engine mapping", Transitions].

FX must not "replace the groove as the build" [R: reference.md "Layer roles", FX]: a riser, a white-noise sweep and a snare roll into silence on every section is festival EDM (palette.md, nearest wrong sounds).

**Changed from v1.** The worked example's arc ends its breakdown with "a 909 snare roll in the last 2 bars climbing to 16th triplets". The later verdict on the same track (session 019 v041) is that a clap rolled faster than 16ths fused into an 80-100 Hz flutter, and detail.general.R6 forbids noise rolls faster than 16ths. The roll stops at 16ths; a rising pitch or filter carries the rest.

## Shared rules, configured

| Shared rule | Value here | Source |
|---|---|---|
| detail.general.R4 `events.highlight_drought`, `events.drought_bars` | on: 32 bars without a highlight, 16 without any event | [R: PRODUCTION.md 4c, calibrated on sessions 019, 020] |
| detail.general.R5 `tension.respiro_rise` | on; error at this step | [R: PRODUCTION.md 4c (a)] |

## Rules

- **detail.techno.R1** [tool] After this step the track has at least one freeze or kick stop and none is bare. *Check:* `events.no_freeze`, `events.bare_freeze`. *Source:* [R: PRODUCTION.md 4c (b), calibrated on session 019 v030 (owner: "no quick freeze moments and no highlighting elements")].
- **detail.techno.R2** [tool] Full stops are few: at most 3 moments in the track where every track is silent for a beat or more. *Check:* `events.full_stops` (new). *Source:* [R: reference.md "The shared core" 3 ("few full stops")] [S]; the number is hand-tuned.
- **detail.techno.R3** [guide] Ride before device: move the hook's filter or the rumble toward the next section; lay an effect over a join only where no sound can carry it. *Source:* [R: docs/steps/detail.md R14; reference.md "Layer roles", FX].
- **detail.techno.R4** [guide] A stop in a dense mix reads only if more than the kick leaves; the go accelerates inside the breath. *Source:* [R: LESSONS.md session 019 v041, via docs/steps/detail.md R16].
- **detail.techno.R5** [guide] Ear candy comes from the track's own sounds: a throw of the hook, a reversed clap, a shot of the rumble. *Source:* [R: PRODUCTION.md 4c "For the producer"].

## Rule room

**Fixed 25% / free 75%**, as shared (hand-tuned). Fixed: one approached freeze, few full stops, the shared seam and event checks. Free: which devices, where. First value; derivation of the shared values: [control-run1-analysis.md](../../v2/control-run1-analysis.md).

## Checks needed

| Check id | What it measures here | Value, severity | Threshold source | Rules |
|---|---|---|---|---|
| `events.no_freeze` | existing flag | at least 1; error | PRODUCTION.md 4c, calibrated | R1 |
| `events.bare_freeze` | existing flag | none; error | PRODUCTION.md 4c, calibrated | R1 |
| `events.full_stops` | count of spans of a beat or more with every stem under -60 dBFS | at most 3; warn | hand-tuned | R2 |
| `scope.layer_ownership` | configured for the merged step: `detail`, `performance` | error | workflow.md | (merge) |

## Sources

- [R] reference.md "Sound design", "Layer roles", "Engine mapping", "The strand for this brief"; docs/PRODUCTION.md 4b, 4c; docs/LESSONS.md session 019.
