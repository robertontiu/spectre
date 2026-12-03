# Techno: Loop (Palette + Groove + the hook + a one-line Harmony)

Genre config for step Loop (merge). Read the shared doc [docs/steps/loop.md](../../steps/loop.md) first and whole; this file holds only what techno adds or changes. Where the two disagree, this file wins.

Evidence tags as in [docs/steps/README.md](../../steps/README.md) "Sources": [V] verified, [B] a book, [R] sourced or measured (the source is named), [I] inference, hand-tuned (a starting value that moves with the owner's verdicts). An id after the tag ([R S6]) names the source group in this genre's README "Sources".

The first musical step. One agent builds the 8-bar loop the whole track is cut from. Read [docs/steps/loop.md](../../steps/loop.md), [palette.md](../../steps/palette.md), [groove.md](../../steps/groove.md) and the short parts of [harmony.md](../../steps/harmony.md) and [melody.md](../../steps/melody.md) the genre keeps, then the genre configs [palette.md](palette.md), [groove.md](groove.md), [harmony.md](harmony.md), [melody.md](melody.md).

## What this step writes here

| Layer | Content |
|---|---|
| `palette` | kick stack, sub source (rumble, offbeat sub, or rolling bass), hats and ride, clap or snare, percussion, the hook sound; every role declared |
| `groove` | the patterns and feel of all drums and percussion, and the bass (the bass lives in Groove: V2 2.1) |
| `harmony` | one line: root and mode, the same for every section (a progression only in the `melodic` and `dub` strands) |
| `melody` | the hook's notes where the hook is pitched: a riff of one or two notes, an 8- or 16-step acid line, a stab pattern. **Flagged change to the V2 row** (workflow.md): V2 lists Loop[P+G+(H)]; the hook's notes need an owning layer, and the shared merge doc allows `melody` in Loop |

It locks tempo and key. The key is in effect set by the kick's tuning [R docs/steps/loop.md].

## Order inside the step

1. **The kick first, then its low end.** Production starts with the kick drum and the rest of the track is built around it [V S5]. Tune it, then build the one sub source against it (palette.md).
2. **Hats, clap, percussion**: the groove's answer to the kick (groove.md).
3. **The hook sound and its pattern.** Some producers start here instead: one producer began a track with a simple pentatonic riff played on a keyboard and added the layers after [V S14]. Either order is fine inside the merge; the kick and low end are still judged first.
4. **A rough balance**, kick as the reference: rumble about 6-10 dB under the kick (measured half-way through the beat), the hook and hats under both [R S6, S10].

A strong eight-bar loop is turned into a full track by sculpting its parts [V S5]. So the loop is the fullest state or close to it: the form works mostly by subtraction, and the peak adds only what the ledger holds back.

## Shared rules, configured

| Shared rule | Value here | Source |
|---|---|---|
| loop.general.R3 loop length | 8 bars | [V S5]; [R S5] |
| loop.general.R4 `clarity.masked_share` (sub source against the kick) | 45% (the shared default) | hand-tuned; the rumble ducks on every hit, so it should read far lower |
| loop.general.R4 `spectrum.target_dev`, sub and bass regions | within ±4 dB of the strand's target (`techno_2015` by default); a deficit over 2 dB at 50-80 Hz is the usual miss, because the master may add only +2 dB there | [R S2, S8]; the 2 dB is hand-tuned |

## Rules

- **loop.techno.R1** [tool] The loop render is 8 bars at the locked tempo, with kick, sub source, hats and the hook sounding. *Check:* `loop.render_and_balance` (8 bars); `clarity.role_empty` (core roles: kick, sub, hats, lead). *Source:* [V S5]; core roles [R S5].
- **loop.techno.R2** [tool] The rough balance in the ledger has the kick as its reference and the kick is the loudest element. *Check:* `loop.render_and_balance` (kick level is 0 dB; every other entry negative). *Source:* [R S5, S6].
- **loop.techno.R3** [guide] Start from the kick and its low end; if a riff came first, still settle kick and sub before the hook is judged. *Source:* [V S5, S14].
- **loop.techno.R4** [guide] Make the loop able to run a minute without tiring by movement inside the sounds (a filter, a decay, an accent), not by adding parts. *Source:* [R S3, S5, S6].
- **loop.techno.R5** [guide] Hold little back. Name what the peak will add (a ride on 16ths, a polymetric tom loop, the hook fully open) and what the breakdown will keep. *Source:* [R S11]; hand-tuned.

## Rule room

The merge adds no room of its own; the values of the steps it merges apply to their layers, as shared (hand-tuned for the merge): Palette **Fixed 75% / free 25%** (inferred), Groove **Fixed 50% / free 50%** (inferred), the one-line Harmony **Fixed 50% / free 50%** (hand-tuned), and for the hook Melody **Fixed 25% / free 75%** (tested). Fixed: the loop's length, the kick as centre, the checks of the merged layers. Free: every sound and pattern inside the strand. First value; derivation of the shared values: [control-run1-analysis.md](../../v2/control-run1-analysis.md).

## Checks needed

| Check id | What it measures here | Value, severity | Threshold source | Rules |
|---|---|---|---|---|
| `loop.render_and_balance` | an 8-bar loop render; balance entries relative to the kick, kick loudest | 8 bars; error | [V S5] | R1, R2 |
| `clarity.role_empty` | core roles kick, sub, hats, lead in the loop | error | [R S5] | R1 |
| `scope.layer_ownership` | configured: `palette`, `groove`, `harmony`, `melody` | error | workflow.md | loop.general.R2 |
