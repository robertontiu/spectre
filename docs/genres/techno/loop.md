# Techno: Loop (Palette + Groove + the hook + a one-line Harmony)

Genre config for step Loop (merge). Read the shared doc [docs/steps/loop.md](../../steps/loop.md) first and whole; this file holds only what techno adds or changes. Where the two disagree, this file wins.

Evidence: [reference.md](reference.md) is the v1 brief carried whole; sections are cited by title. Labels: [V] [B] [R] [I] and hand-tuned as in [docs/steps/README.md](../../steps/README.md); [M] measured, [S] a named source, [H] hand-tuned are the v1 brief's own labels, kept where a value is carried over.

The first musical step. One agent builds the 8-bar loop the whole track is cut from. Read [docs/steps/loop.md](../../steps/loop.md), [palette.md](../../steps/palette.md), [groove.md](../../steps/groove.md) and the short parts of [harmony.md](../../steps/harmony.md) and [melody.md](../../steps/melody.md) the genre keeps, then the genre configs [palette.md](palette.md), [groove.md](groove.md), [harmony.md](harmony.md), [melody.md](melody.md).

## What this step writes here

| Layer | Content |
|---|---|
| `palette` | kick stack, sub source (rumble, offbeat sub, or rolling bass), hats and ride, clap or snare, percussion, the hook sound; every role declared |
| `groove` | the patterns and feel of all drums and percussion, and the bass (the bass lives in Groove: V2 2.1) |
| `harmony` | one line: root and mode, the same for every section (a progression only in the `melodic` and `dub` strands) |
| `melody` | the hook's notes where the hook is pitched: a riff of one or two notes, an 8- or 16-step acid line, a stab pattern. **Flagged change to the V2 row** (workflow.md): V2 lists Loop[P+G+(H)]; the hook's notes need an owning layer, and the shared merge doc allows `melody` in Loop |

It locks tempo and key. The key is in effect set by the kick's tuning [R: docs/steps/loop.md].

## Order inside the step

1. **The kick first, then its low end.** "It's best to start production with the kick drum and build the rest of your track around the kick" [V: MusicRadar 2023]. Tune it, then build the one sub source against it (palette.md).
2. **Hats, clap, percussion**: the groove's answer to the kick (groove.md).
3. **The hook sound and its pattern.** Some producers start here instead: one track began as "one idea played on a keyboard, just a simple pentatonic riff", with layers added after [V: Ableton 2013, Ambivalent]. Either order is fine inside the merge; the kick and low end are still judged first.
4. **A rough balance**, kick as the reference: rumble about 6-10 dB under the kick (measured half-way through the beat), the hook and hats under both [R: reference.md "Sound design", The rumble: Bonedo, 8 dB under; "Built 2026-11-26": recorded loops -6.1 dB at mid-beat, the fitted return 9.5 dB under the kick] [M, S].

"Once you've created a strong eight-bar loop, you can turn it into a full track by sculpting the different parts" [V: MusicRadar 2023]. So the loop is the fullest state or close to it: the form works mostly by subtraction, and the peak adds only what the ledger holds back.

## Shared rules, configured

| Shared rule | Value here | Source |
|---|---|---|
| loop.general.R3 loop length | 8 bars | [V: MusicRadar 2023, "a strong eight-bar loop"]; [R: reference.md "Configuration" Form] |
| loop.general.R4 `clarity.masked_share` (sub source against the kick) | 45% (the shared default) | hand-tuned; the rumble ducks on every hit, so it should read far lower |
| loop.general.R4 `spectrum.target_dev`, sub and bass regions | within ±4 dB of the strand's target (`techno_2015` by default); a deficit over 2 dB at 50-80 Hz is the usual miss, because the master may add only +2 dB there | [R: reference.md "Settings per kind of brief" (`max_low_boost_db` 2); "Tonal balance" reading 1] [M, H] |

## Rules

- **loop.techno.R1** [tool] The loop render is 8 bars at the locked tempo, with kick, sub source, hats and the hook sounding. *Check:* `loop.render_and_balance` (8 bars); `clarity.role_empty` (core roles: kick, sub, hats, lead). *Source:* [V: MusicRadar 2023]; core roles from reference.md "Layer roles" [S].
- **loop.techno.R2** [tool] The rough balance in the ledger has the kick as its reference and the kick is the loudest element. *Check:* `loop.render_and_balance` (kick level is 0 dB; every other entry negative). *Source:* [R: reference.md "Configuration" Role ("the kick and its low end are the lead"); "Sound design" (kick about -5 to -6 dB relative to the mix)] [S].
- **loop.techno.R3** [guide] Start from the kick and its low end; if a riff came first, still settle kick and sub before the hook is judged. *Source:* [V: MusicRadar 2023; Ableton 2013 (Ambivalent)].
- **loop.techno.R4** [guide] Make the loop able to run a minute without tiring by movement inside the sounds (a filter, a decay, an accent), not by adding parts. *Source:* [R: reference.md "The shared core" 3; "Configuration" Rate of change] [S].
- **loop.techno.R5** [guide] Hold little back. Name what the peak will add (a ride on 16ths, a polymetric tom loop, the hook fully open) and what the breakdown will keep. *Source:* [R: reference.md "The strand for this brief", Arc] [H].

## Rule room

The merge adds no room of its own; the values of the steps it merges apply to their layers, as shared (hand-tuned for the merge): Palette **Fixed 75% / free 25%** (inferred), Groove **Fixed 50% / free 50%** (inferred), the one-line Harmony **Fixed 50% / free 50%** (hand-tuned), and for the hook Melody **Fixed 25% / free 75%** (tested). Fixed: the loop's length, the kick as centre, the checks of the merged layers. Free: every sound and pattern inside the strand. First value; derivation of the shared values: [control-run1-analysis.md](../../v2/control-run1-analysis.md).

## Checks needed

| Check id | What it measures here | Value, severity | Threshold source | Rules |
|---|---|---|---|---|
| `loop.render_and_balance` | an 8-bar loop render; balance entries relative to the kick, kick loudest | 8 bars; error | MusicRadar 2023 [V] | R1, R2 |
| `clarity.role_empty` | core roles kick, sub, hats, lead in the loop | error | reference.md "Layer roles" | R1 |
| `scope.layer_ownership` | configured: `palette`, `groove`, `harmony`, `melody` | error | workflow.md | loop.general.R2 |

## Sources

- [V] MusicRadar (2023), The definitive guide to producing techno in 2023: https://musicradar.com/news/techno-guide-2023 (opened 2026-11-30: kick first; eight-bar loop; a change every 16 bars; arrange once the parts exist; automation for movement).
- [V] Ableton blog (2013-12-11), Ambivalent deconstructs "Hexen": https://www.ableton.com/en/blog/ambivalent-deconstructs-hexen-free-live-set-and-interview/ (a riff first; live takes of hi-hat decay and filter).
- [R] reference.md "Sound design", "Layer roles", "Built 2026-11-26"; docs/steps/loop.md.
