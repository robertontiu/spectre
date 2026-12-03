# Merge: Loop (Palette + Groove + the hook)

One agent builds the core loop: the sounds, the groove and the hook, with a rough balance. Switched on per genre, for loop-first genres (V2 2.1). In electronic music and much hip hop, sound design, composition and rough mixing happen in one act at the start; the form is made later from that material [R S2].

Conventions: [README.md](README.md). **Read first:** [merge.md](merge.md) (how any merged step works), then [palette.md](palette.md) and [groove.md](groove.md) in full, and [melody.md](melody.md) where the genre's workflow puts the hook's notes in the `melody` layer. Every rule of the merged steps applies. This doc holds only what the merge adds.

## What the merged step owns

- **Writes:** the layers the genre's workflow file lists for its Loop step: always `palette` and `groove`; `melody` where the hook is a melodic line written here (hip hop, dubstep); a one-line `harmony` layer (a root, a drone, a short progression) where the workflow merges it in (techno, hip hop). No other layer.
- **Locks** tempo and key if it is the workflow's first musical step. In kick-and-bass genres the key is in effect set by the kick and bass tuning.
- **The rough balance** is not a layer: it is recorded in the ledger, and Mix starts from it.

## How to work

1. **Explore first, then choose.** Electronic musicians describe two modes: an exploring one that gathers sonic material, and a working one that puts it together; control gets finer toward the end [R S2]. Make more than the loop needs: several kicks, bass sounds, hook ideas. The form step later works by taking away [R S2].
2. **Start from the genre's identity.** Whatever defines the genre comes first: kick and bass in psytrance and techno, the bass sound in dubstep, a melodic loop or the drums in hip hop [R S2].
3. **Build a loop of 4, 8 or 16 bars that could run for a minute without tiring.** That is the test of a loop: the groove has a hierarchy and a turn; something small moves (a filter, an accent, a note in bar 8); the sounds have life of their own.
4. **Judge the loop as a whole, never a sound alone.** A good bass can be ruined by a poor drum loop [R S2]. Replace the sound that does not sit before processing it.
5. **The hook is the shortest thing that identifies the track.** A motif of a few notes, a rhythm, or a sound's movement: in some genres the modulation of the sound *is* the line (a filter sweep, a wobble rate, an acid slide) [R S2]. It is stated in the loop and is what the form will withhold and return.
6. **Set a rough balance as you go**: the kick and the bass against each other, then the hook against them. Low end first. It is not the mix; it is enough that every later step hears the loop as it will roughly be.
7. **Leave room.** A loop with every band full has nowhere to go; the form needs things to add at the peak and the lead needs space in the verse.

## Rules

- **loop.general.R1** [tool] Every layer the merged step writes passes its own step's checks: the `palette.*`, `groove.*` and, where written, `melody.*` and `harmony.*` checks enabled for the genre run on the output. *Check:* the check sets of the merged steps (no new check). *Source:* [R S1].
- **loop.general.R2** [tool] The merged step changes only the layers its workflow entry lists. *Check:* `scope.layer_ownership`, configured with those layers. *Source:* [R S1].
- **loop.general.R3** [tool] The core loop exists as a render of 4, 8 or 16 bars (the genre sets which), and the ledger block records the rough balance: the level of each main element relative to the kick or the foundation. *Check:* `loop.render_and_balance`. *Source:* [R S2].
- **loop.general.R4** [tool] The loop's low end is settled: kick and bass (or 808) do not mask each other beyond the genre's limit, and their summed sub band sits within the limit of the genre target. *Checks:* `clarity.masked_share`, `spectrum.target_dev` (sub and bass regions only, on the loop render). *Source:* [R S3, S4]; the default of ±4 dB in those regions is hand-tuned.
- **loop.general.R5** [tool] The loop is not static: across its length at least one bar differs from the others in pattern, and at least one sound has a parameter that moves (a modulation, a ride or drift declared in the palette or groove layer). *Check:* `loop.internal_motion`. *Source:* [R S23, S9]; both conditions are hand-tuned as stated.
- **loop.general.R6** [tool] If this is the workflow's first musical step, its ledger block locks tempo and key. *Check:* `ledger.tempo_key_lock`. *Source:* [R S1].
- **loop.general.R7** [judge] The hook is named and present: the ledger says what the hook is (notes, a rhythm, or a named movement of a sound) and where in the loop it sounds, and the layers contain it as described. *Source:* [R S1].
- **loop.general.R8** [judge] Every element of the loop has a role and none is redundant: each track in the loop has a stated role, and no two tracks state the same role in the same register, unless they are layers of one declared stack. *Source:* [R S9].
- **loop.general.R9** [judge] The loop leaves room for the form: the ledger names at least one element or role held back from the core loop for later sections (a layer for the peak, the top octave, the full hook), or states that the loop is the track's fullest state and the form will work by subtraction only. *Source:* [R S2, S3].
- **loop.general.R10** [guide] Gather more than you use, then choose. *Source:* [R S2].
- **loop.general.R11** [guide] Replace before you process: a sound that does not sit is swapped, not EQ'd into place. *Source:* [R S2].
- **loop.general.R12** [guide] Keep the core bare and articulate; put width and grit in separate layers. *Source:* [R S3].
- **loop.general.R13** [guide] Low-end activity is part of groove: build the 50-100 Hz band in the loop; do not leave it for the master. *Source:* [R S17, S20].

## Rule room

The merge adds no room of its own: Palette's value (fixed 75% / free 25%, inferred), Groove's (fixed 50% / free 50%, inferred) and, for the hook, Melody's (fixed 25% / free 75%, tested) apply to their layers. Evidence for the merge itself: hand-tuned.

The control was not a loop-first genre, so sessions 024-027 say nothing about this step. Derivation and limits: [control-run1-analysis.md](../v2/control-run1-analysis.md), section 7.

## Ledger block

One block, with the contents of the merged steps' blocks, plus: the hook; the rough balance; what is held back for the form. The size cap is one block's (about 300 tokens).

## Views

- From V2 6.1, "Rhythm": onset grid and timing deviation of the loop.
- Proposal (as in [palette.md](palette.md)): the clarity stack view and the loop's spectrum against the genre target, for the low end.
- Where the hook is melodic: the Melody views.

## Checks needed

| Check id | What it measures | Default | Threshold source | Rules |
|---|---|---|---|---|
| (all checks of the merged steps) | as in their step docs | as there | as there | R1 |
| `scope.layer_ownership` | configured with the layers the workflow lists for Loop | error | [R S1] | R2 |
| `loop.render_and_balance` | a loop render of the genre's length exists; the ledger block has a rough-balance entry with a level per main element | 4, 8 or 16 bars; error | [R S2] | R3 |
| `clarity.masked_share` | existing; bass or 808 against the kick in the loop | the genre's limit (shared default 45%); warn | [R S3]; hand-tuned | R4 |
| `spectrum.target_dev` | existing; sub and bass regions of the loop render against the genre target | within ±4 dB; warn | hand-tuned | R4 |
| `loop.internal_motion` | at least one bar of the loop differs in pattern; at least one declared moving parameter | error | hand-tuned | R5 |
| `ledger.tempo_key_lock` | see [brief.md](brief.md) | error | [R S1] | R6 |
