# Psytrance: Parts

Genre config for step 7 (Parts). Read the shared doc [docs/steps/parts.md](../../steps/parts.md) first and whole; this file holds only what psytrance adds or changes. Where the two disagree, this file wins.

Evidence: [reference.md](reference.md) is the v1 brief carried whole; sections are cited by title. Labels: [V] [B] [R] [I] and hand-tuned as in [docs/steps/README.md](../../steps/README.md); [M] measured, [S] a named source, [H] hand-tuned are the v1 brief's own labels, kept where a value is carried over.

A light step, after Melody and before Form. **Flagged change to the V2 row** (workflow.md): the row lists Parts as minimal with no place in the order. A psy producer's last writing stage is "pads, atmospheres, and voices", after leads and sequences [V: Waldorf Music, Protonica], and those need an owning layer.

What it writes:
- **Pads and atmospheres**: the breakdown's air, width; gated pads (a pad behind a rhythmic gate) [R: reference.md 3, pad row; 2, FX vocabulary].
- **The breakdown's bed** under the theme.
- **A doubling** of a hook by a bell instrument for one 16-bar block at -10 to -14 dB: felt as sparkle, not heard as a tune [R: reference.md 7].
- **Wordless voice textures** (`vox2` vowels behind a gate), as an instrument; the worded voice lines of v1 were removed with voice work on 2026-12-01 [R: reference.md 5].

It does not write the bass (Groove), the leads (Melody) or FX hits (Detail).

## Shared rules, overridden

- parts.general.R3: on only for the breakdown's section form. Reason: elsewhere the chart is a root and a mode.
- parts.general.R7: off. Reason: pads hold one harmony; there is no chord-to-chord motion to measure outside the breakdown.

## Rules

- **parts.psytrance.R1** [tool] No part written here carries energy below the sub line: each is at least 12 dB down below 150 Hz. *Check:* `clarity.low_end_owner`. *Source:* [R: reference.md 3 (bonedo.de 4: remove unnecessary low end from every sound beside kick and bass)] [S].
- **parts.psytrance.R2** [guide] Atmosphere belongs to the breaks and the breakdown; in a drop it is a gated pad at most. *Source:* [R: reference.md 4] [S, H].
- **parts.psytrance.R3** [guide] Give synths room by short decay tails; a pad that hangs over the roll blurs it. *Source:* [V: bonedo.de Crashkurs 4].

## Rule room

**Fixed 50% / free 50%**, as shared (tested as bounds). Fixed: nothing under 150 Hz. Free: whether there are parts at all outside the breakdown. First value; derivation of the shared values: [control-run1-analysis.md](../../v2/control-run1-analysis.md).

## Checks needed

| Check id | What it measures here | Value, severity | Threshold source | Rules |
|---|---|---|---|---|
| `clarity.low_end_owner` | shared; sub line 150 Hz; the parts written here | 12 dB down; warn | reference.md 3 [S] | R1 |

## Sources

- [V] Waldorf Music, Protonica; bonedo.de Crashkurs 4 (as in loop.md). [R] reference.md sections 2, 3, 4, 5, 7.
