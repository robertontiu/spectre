# Dubstep: Parts (genre config)

Adds to [docs/steps/parts.md](../../steps/parts.md). A **light** step. The bass is not here (it is in Groove). Parts owns what surrounds the bass.

Evidence tags as in [docs/steps/README.md](../../steps/README.md) "Sources": [V] verified, [B] a book, [R] sourced or measured (the source is named), [I] inference, hand-tuned (a starting value that moves with the owner's verdicts). An id after the tag ([R S6]) names the source group in this genre's README "Sources".

## What is written here

- **Atmosphere beds** for intro, breakdown, outro: pads, choir, drones, foley, granular textures, dark and filtered [R S6].
- **Melodic strand:** the supersaw chord stack, cinematic pads, plucky arpeggios. **Colour:** supporting chords under the ringing bass [R S3].
- **Build material that has pitch:** a held chord, an arp that rises.
- A reference arrangement has about 6-8 sources at once in a drop: one bass chop group and its sub, a kick group, a clap group, hats, an atmosphere bed of pad, choir and foley (counted from one published walk-through; no multitrack breakdown of a modern record was found) [R S6].

## Rules

- **parts.dubstep.R1** [tool] In drop sections no accompaniment part has energy in the mid-bass's band: every `parts` stem is at least 12 dB under the mid-bass at 100 Hz-1 kHz in the drop, or is silent there. Strands `melodic` and `colour` are exempt above 300 Hz. *Check:* `parts.drop_clearance`. *Source:* atmosphere must not sit in the drop's mid-bass range [R S6]; 12 dB hand-tuned.
- **parts.dubstep.R2** [tool] Every accompaniment part is high-passed at 200 Hz or above. *Check:* `clarity.low_end_owner` (parts stems). *Source:* pad, choir, strings high-pass 200-300 Hz [R S7, S1].
- **parts.dubstep.R3** [tool] The drop's census stays near the reference: at most 8 sources within 10 dB of the loudest in a drop section. *Check:* `form.simultaneous_roles`, counted on sources. *Source:* 6-8 sources [R S6]; warn.
- **parts.dubstep.R4** [judge] Each bed has a stated job in a stated section (dread in the intro, the room the outro empties into, the lift of a melodic breakdown), and no bed plays through the whole track unchanged. *Source:* reverb and atmosphere as composition in UK strands, short and controlled in heavy ones [R S7]; parts.general.R10 [R].
- **parts.dubstep.R5** [guide] Fewer parts. If the drop needs a pad to feel full, the bass sound is the problem: queue Palette. *Source:* [R S12, S11].
- **parts.dubstep.R6** [guide] An absence is made here as much as in Form: what is left when the bass leaves (a room, a frozen grain cloud of the motif) has to exist as a part. *Source:* [R S10].

## Rule room

**Fixed 50% / free 50%**, as shared, as bounds only: where parts may not sit. What the beds are is free. First value; derivation of the shared values: [control-run1-analysis.md](../../v2/control-run1-analysis.md).

## Shared rules, overridden

- parts.general.R4: off. Reason: the bass is in Groove.
- parts.general.R3: the "defining tones present" clause is off in drop sections on a `drone`. Reason: a drop may be a root and nothing else. Source: [I].
- parts.general.R7: applies in `melodic` and `colour` strands only. Reason: other strands have no sustained chord parts in motion.

## Checks needed

| Check id | What it measures | Default here | Threshold source | Rules |
|---|---|---|---|---|
| `parts.drop_clearance` (new) | each parts stem against the mid-bass stem at 100 Hz-1 kHz in drop sections | at least 12 dB under; warn | [R S6]; value hand-tuned | R1 |
| `clarity.low_end_owner` | parts stems below 200 Hz | 12 dB down; warn | EQ map | R2 |
| `form.simultaneous_roles` | sources within 10 dB of the loudest per drop | at most 8; warn | census (EDMProd) | R3 |
| `parts.range`, `parts.low_interval_limit`, `parts.chart_fidelity`, `parts.lead_clearance`, `clarity.masked_share`, `clarity.role_empty`, `clarity.lowmid_crowd` | as shared | shared | shared | parts.general |
