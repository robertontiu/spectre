# Dubstep: Loop (genre config for the merge)

Adds to [docs/steps/loop.md](../../steps/loop.md). In this genre **Loop merges Groove and Melody only**; Palette has already run ([workflow.md](workflow.md)). Read [groove.md](groove.md) and [melody.md](melody.md) in this folder with the shared docs.

## Which layer holds what

| Thing | Layer | Why |
|---|---|---|
| drums; the sub line; **the mid-bass riff** (notes, lengths, gaps, and the modulation rate each note takes) | `groove` | V2 puts the bass in Groove for this genre; kick, snare, sub and riff are written as one unit, and the wobble's rate is rhythm ("the rhythm of the wobble *is* the riff") [R: reference.md "Sound design", Wobble] |
| melodic themes: the intro and breakdown motif, a melodic or colour strand's topline | `melody` | they are lines with pitch contour and are checked as melody |
| the hook | named in the ledger; it is normally the riff in `groove`. The `melody` layer then carries a `hook_ref` to that track and the motif, if any | the bass is the lead instrument [R: reference.md "Configuration"] |

This is a reading of V2's "Loop[G+M]" that keeps one copy of every note. It is flagged in [README.md](README.md) "Open issues".

## How to work (what the merge adds here)

1. **Build the drop first**: 8 bars of drop 1, in the track's loudest state. Everything else is made from it by subtraction and variation [R: steps/loop.md; reference.md "Arrangement"].
2. **Drums and riff answer each other**: thin the drums where the bass is busy and fill where it rests [R: reference.md "Sound design", Call and response (MusicRadar 2008)].
3. **Judge the loop whole**; a sound that does not sit goes back to Palette (the resampling loop-back) and is not processed into place [V: Noisia].
4. **Set the rough balance low end first**: kick against sub, then snare, then the mid-bass against them.
5. **Write a second 8 bars** that could become drop 1B or drop 2: the same riff with one thing switched (voice, drum loop or rhythm). Form decides where it goes.

## Rules

- **loop.dubstep.R1** [tool] The core loop render is 8 bars of the drop (16 where the riff's phrase is 16), and a second 8-bar variant exists. *Check:* `loop.render_and_balance`, configured to 8 or 16 bars and two renders. *Source:* 8-bar drop halves [R: reference.md "Configuration", Form (EDMProd)]; the second render [I], hand-tuned.
- **loop.dubstep.R2** [tool] The rough balance in the ledger lists at least kick, snare, sub and each mid-bass voice, relative to the kick. *Check:* `loop.render_and_balance`. *Source:* steps/loop.md R3 [R].
- **loop.dubstep.R3** [tool] In the loop the sub band is settled: the sub's masked share against the kick is at or below 45%, and the loop's 30-100 Hz region is within ±4 dB of the strand's target curve. *Checks:* `clarity.masked_share`, `spectrum.target_dev`. *Source:* [R: LESSONS.md session 017 (a kick and sub spike at 46-50 Hz); steps/loop.md R4]; values hand-tuned.
- **loop.dubstep.R4** [judge] The hook is the bass: the ledger names the riff (which voice or voices, the bars, the rate pattern) as the hook, or says why this track's hook is something else (a melodic strand's topline). *Source:* [R: reference.md "The shared core" 3].
- **loop.dubstep.R5** [judge] Where the brief has two voices, the loop is a dialogue: the ledger marks which bars or beats are call and which are response, and in the `groove` layer the two voices do not sound together for more than a quarter of the loop, except on a marked unison. *Source:* [R: reference.md "Sound design", Call and response]; the quarter is hand-tuned.
- **loop.dubstep.R6** [guide] Leave the drop's top octave and one bass voice for later if the form needs somewhere to go; or decide that drop 1 is the peak and the form works by removal. *Source:* [R: LESSONS.md session 017 (the peak in the first third)].

## Rule room

The merge adds no room of its own: Groove's and Melody's values below apply to their layers (hand-tuned for the merge). First value; derivation of the shared values: [control-run1-analysis.md](../../v2/control-run1-analysis.md).

## Shared rules, configured

| Rule | Value here | Source |
|---|---|---|
| loop.general.R2 | layers `groove`, `melody` (not `palette`) | workflow.md |
| loop.general.R3 | 8 or 16 bars, two renders | EDMProd via reference.md |
| loop.general.R6 | this step locks tempo and key | V2 2.1 |

## Checks needed

| Check id | What it measures | Default here | Threshold source | Rules |
|---|---|---|---|---|
| `scope.layer_ownership` | configured: `groove`, `melody` | error | workflow.md | loop.general.R2 |
| `loop.render_and_balance` | drop loop of 8 or 16 bars and one variant; balance entries for kick, snare, sub, each mid-bass voice | error | EDMProd; hand-tuned | R1, R2 |
| `clarity.masked_share` | sub against kick in the loop | at most 45%; warn | hand-tuned (shared) | R3 |
| `spectrum.target_dev` | 30-100 Hz of the loop against the strand's target | ±4 dB; warn | hand-tuned (shared) | R3 |
| `loop.internal_motion`, `ledger.tempo_key_lock` | as shared | shared | shared | loop.general.R5, R6 |
| all `groove.*` and `melody.*` checks enabled in [groove.md](groove.md) and [melody.md](melody.md) | | | | loop.general.R1 |
