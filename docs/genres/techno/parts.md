# Techno: Parts

Genre config for step 7 (Parts). Read the shared doc [docs/steps/parts.md](../../steps/parts.md) first and whole; this file holds only what techno adds or changes. Where the two disagree, this file wins.

Evidence tags as in [docs/steps/README.md](../../steps/README.md) "Sources": [V] verified, [B] a book, [R] sourced or measured (the source is named), [I] inference, hand-tuned (a starting value that moves with the owner's verdicts). An id after the tag ([R S6]) names the source group in this genre's README "Sources".

A light step, run after the Loop and before Form. **Flagged change to the V2 row** (workflow.md): V2 lists Parts as minimal with no place in the order; the atmosphere and the secondary layers need an owning layer, and producers gather their parts before arranging: arranging begins once the main parts exist [V S5].

What it writes:
- **Atmosphere**: pads, drones, static and noise beds for intros and breakdowns, filtered.
- **A second hook colour** used as a weapon in short calls: a rave stab or hoover hit, a distorted lead-bass riff answering the acid.
- **Dub chord stabs** where they are not the hook itself.
- **Wordless voice fragments** (`vox2`), as an instrument.

It does not write the bass (Groove) or the hook (Loop). A walk-through census counts about 6-9 sources at the peak: kick, rumble, closed hat, open hat or ride, clap, one or two percussion loops, the acid or lead, a texture [R S5] (counted). So this step adds one to three parts, not a band.

## Shared rules, configured

| Shared rule | Value here | Source |
|---|---|---|
| parts.general.R6 `clarity.masked_share`, the hook in the peak section | at most 45% (hand-tuned); any stem over 90% fails as shared | [R S5]; value hand-tuned |

## Shared rules, overridden

- parts.general.R3: off, except in strand `melodic`. Reason: the chart is a root and a mode with no third or seventh to honour; stabs are modal or parallel.
- parts.general.R7: off. Reason: stabs are planed in parallel; there is no voice leading between chords that do not change.

## Rules

- **parts.techno.R1** [tool] Atmosphere parts stay out of the hook's band at the peak: in the peak section no `pad` or texture stem is within 6 dB of the hook at 200 Hz-4 kHz. *Check:* `clarity.masked_share` (the hook, peak section). *Source:* [R S5]; threshold hand-tuned.
- **parts.techno.R2** [tool] Parts add no energy below the sub line: every part written here is at least 12 dB down below 150 Hz. *Check:* `clarity.low_end_owner`. *Source:* [R S5, S6].
- **parts.techno.R3** [guide] Write the breakdown's bed here: what continues when the kick leaves. In the hard strands the rumble and the acid stay; a pad lift is the trance move. *Source:* [R S11, S4]; hand-tuned.
- **parts.techno.R4** [guide] A second colour is short and placed: 8-bar calls, not a bed. *Source:* [R S11]; hand-tuned.

## Rule room

**Fixed 50% / free 50%**, as shared (tested as bounds). Fixed: nothing below 150 Hz, the hook's band kept clear at the peak. Free: whether there are parts at all. First value; derivation of the shared values: [control-run1-analysis.md](../../v2/control-run1-analysis.md).

## Checks needed

| Check id | What it measures here | Value, severity | Threshold source | Rules |
|---|---|---|---|---|
| `clarity.masked_share` | the hook stem in the peak section | at most 45%; warn | hand-tuned | R1 |
| `clarity.low_end_owner` | shared, sub line 150 Hz, on the parts written here | 12 dB down; warn | [R S5, S6] | R2 |
