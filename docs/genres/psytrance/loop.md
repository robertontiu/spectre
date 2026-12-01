# Psytrance: Loop (Palette + Groove + a one-line Harmony)

Genre config for step Loop (merge). Read the shared doc [docs/steps/loop.md](../../steps/loop.md) first and whole; this file holds only what psytrance adds or changes. Where the two disagree, this file wins.

Evidence tags as in [docs/steps/README.md](../../steps/README.md): [R] sourced, [M] measured, [S] a practitioner source, [V] verified, [B] a book, [I] inference, hand-tuned (a starting value that moves with the owner's verdicts). An id after the tag (S6) names the source group; the full citations are in this genre's README.

The first musical step: the kick, the bass and the percussion. The basic framework of every psytrance track is the combination of kick and bass [V S1, S12]; a progressive-psy producer starts with drums and bass (refined later), followed by groove elements: percussion, crashes and FX [V S6].

Read [docs/steps/loop.md](../../steps/loop.md), [palette.md](../../steps/palette.md), [groove.md](../../steps/groove.md), then the genre configs [palette.md](palette.md) (the kick, bass and percussion parts of it), [groove.md](groove.md) and [harmony.md](harmony.md).

## What this step writes here

| Layer | Content |
|---|---|
| `palette` | the kick stack, the bass (with its own sub), hats, ride, snare and clap, percussion. **Not** the leads and FX: the Melody step adds those in a second Palette pass |
| `groove` | the kick, the rolling bass (K-B-B-B) and all percussion patterns |
| `harmony` | one line: the root and the mode. **Flagged change to the V2 row** (workflow.md): the row has Loop[P+G]; the bass needs a root to play and the key is locked here by the kick's tuning |

It locks tempo and key.

## Order inside the step

1. **Kick**, short and tuned to the root.
2. **Bass**: the three 16ths after each kick, each with a fast filter envelope, the first softer.
3. **Align them roughly, not finally.** The foundation comes first, but phase alignment need not be finished at the start: detailed tuning too early costs the idea; once the track's basic idea exists, the fine-tuning should be caught up later [V S1]. So this step sets tuning, lengths and the no-overlap; the last trim is a planned loop-back from Melody or Form.
4. **Percussion**: closed 16ths, open offbeat, snare and clap on 2 and 4, a crash at 16-bar lines.
5. **Rough balance:** kick and bass are the loudest elements; set their summed sub against the target now (rule R2).

**The loop's hook** (loop.general.R7): in this step it is the roll itself. Name its pattern (K-B-B-B on one note; galloping across octaves; an offbeat variant) and its character (filter decay, how dark). The lead conversation is added next and is what the form withholds: say so for loop.general.R9.

## Shared rules, configured

| Shared rule | Value here | Source |
|---|---|---|
| loop.general.R3 loop length | 8 bars | hand-tuned inside the genre's 16-bar passages [R S1, S2] |
| loop.general.R4 `clarity.masked_share` (bass against kick) | 35%: the two never overlap, so the share should be low | hand-tuned below the shared 45%; [R S2, S4] |

## Rules

- **loop.psytrance.R1** [tool] The loop render is 8 bars of kick, bass and percussion at the locked tempo. *Check:* `loop.render_and_balance` (8 bars); `clarity.role_empty` (core roles: kick, bass, hats). *Source:* [R S1, S2]; the length is hand-tuned.
- **loop.psytrance.R2** [tool] Kick and bass together sit on the target in the sub: at 40-63 Hz the loop render is within -2 to +3 dB of `psytrance_2015` (or the strand's target). *Check:* `spectrum.target_dev` (40-63 Hz, on the loop render). *Source:* [M S7, S3, S8]; the window is hand-tuned.
- **loop.psytrance.R3** [guide] Kick and bass are judged as one instrument: listen to the roll, not to either sound. *Source:* [R S1; docs/steps/loop.md].
- **loop.psytrance.R4** [guide] Do not polish the phase now. Set tuning, kick length and the bass envelope; come back for the last trim when the leads exist. *Source:* [V S1].

## Rule room

The merge adds no room of its own; the values of the steps it merges apply to their layers, as shared (hand-tuned for the merge): Palette **Fixed 75% / free 25%** (inferred), Groove **Fixed 50% / free 50%** (inferred), the one-line Harmony **Fixed 50% / free 50%** (hand-tuned). Fixed: the 8-bar loop, the sub against the target, the checks of the merged layers. Free: the sounds and the percussion. First value; derivation of the shared values: [control-run1-analysis.md](../../v2/control-run1-analysis.md).

## Checks needed

| Check id | What it measures here | Value, severity | Threshold source | Rules |
|---|---|---|---|---|
| `loop.render_and_balance` | an 8-bar loop render; balance entries for kick, bass, hats | 8 bars; error | hand-tuned | R1 |
| `clarity.role_empty` | core roles kick, bass, hats in the loop | error | [R S1, S10] | R1 |
| `spectrum.target_dev` | existing; 40-63 Hz on the loop render against the strand's target | -2 to +3 dB; error | [M S7, S3]; window hand-tuned | R2 |
| `scope.layer_ownership` | configured: `palette`, `groove`, `harmony` | error | workflow.md | loop.general.R2 |
