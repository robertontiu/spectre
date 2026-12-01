# Dubstep: Harmony (genre config)

Adds to [docs/steps/harmony.md](../../steps/harmony.md). A **light** step, after Loop (before Loop and full in the `melodic` and `colour` strands: [workflow.md](workflow.md)). Tempo and key are already locked by Loop; this step writes the chart inside them.

Evidence tags as in [docs/steps/README.md](../../steps/README.md) "Sources": [V] verified, [B] a book, [R] sourced or measured (the source is named), [I] inference, hand-tuned (a starting value that moves with the owner's verdicts). An id after the tag ([R S6]) names the source group in this genre's README "Sources".

## What the chart is here

- **Drops:** one root or a drone per drop, or a slow root movement (one change every 2-8 bars) that the sub follows. Marked `drone` where nothing changes.
- **Intro, breakdown, mid-section:** a short progression where the strand has one. Minor keys and Phrygian colour are the idiom (pads and minor keys build tension [V S13]; the first dubstep track was in F♯ Phrygian [R S11]).
- **Colour bass:** major-leaning, extended chords (add9, maj7) that the bass itself rings [R S5]. **Melodic:** a full chord progression under supersaws and a hook [R S3].

## Rules

- **harmony.dubstep.R1** [tool] Every drop section has an explicit root (a chord, or `drone` with its root), and that root is the pitch class of the sub in at least 80% of the drop's bars. *Check:* `bass.follows_chart`, applied to the sub. *Source:* the sub as foundation [R S6]; 80% is the shared hand-tuned default.
- **harmony.dubstep.R2** [tool] Harmonic rhythm in drops is slow: at most one change per bar (strands other than `colour`, `melodic`: at most one per 2 bars). *Check:* `harmony.rhythm`. *Source:* [I] from the strand descriptions (one motif, one root); hand-tuned; warn.
- **harmony.dubstep.R3** [judge] The chart serves the bass: where the riff uses notes outside the drop's stated root and mode, the chart or the ledger accounts for them (a chromatic neighbour, a tritone, a stated clash). The chart is not required to have a progression. *Source:* [I]; harmony.general.R9 (a home is stated) [R].
- **harmony.dubstep.R4** [guide] Keep the drops harmonically bare and put the chords where the bass is absent. A progression under a growl is the `melodic` or `colour` strand; elsewhere it softens the drop. *Source:* [R S3, S10].
- **harmony.dubstep.R5** [guide] Dark modes by default (Aeolian, Phrygian, the flat second and the tritone as colour); major-leaning only when the brief asks for brightness. *Source:* [V S13]; [R S5]; [I].

## Rule room

**Fixed 50% / free 50%**, as shared (hand-tuned). Fixed: a stated root per drop that the sub follows, slow harmonic rhythm. Free: mode, any progression outside the drops. First value; derivation of the shared values: [control-run1-analysis.md](../../v2/control-run1-analysis.md).

## Shared rules, overridden

- harmony.general.R7: off. Reason: Loop is the first musical step and locks tempo and key; in the `melodic` and `colour` variant Harmony runs first and the rule is on.
- harmony.general.R10 (cadences at phrase ends): applies to intro and breakdown progressions only. Reason: a drop on a drone has no cadence. Source: [I].
- harmony.general.R5: phrase unit 8 bars. Reason: drops, riffs and sections are built in 8-bar units (form.dubstep.R1). Source: [R S6].

## Checks needed

| Check id | What it measures | Default here | Threshold source | Rules |
|---|---|---|---|---|
| `bass.follows_chart` | the sub's pitch class against the drop's root | at least 80% of drop bars; warn | hand-tuned (shared) | R1 |
| `harmony.rhythm` | changes per bar in drops | at most 1 per 2 bars (colour, melodic: 1 per bar); warn | hand-tuned | R2 |
| `harmony.phrase_grid` | section forms modulo 8 bars | multiple of 8; warn | [R S6] | harmony.general.R5 |
| `harmony.chart_complete`, `harmony.symbols_valid`, `harmony.no_voicings`, `melody.chord_fit` (themes only) | as shared | shared | shared | harmony.general |
