# Dubstep: Detail (genre config)

Adds to [docs/steps/detail.md](../../steps/detail.md). A heavy step here: builds, gaps and bass automation are where the drop gets its size.

Evidence tags as in [docs/steps/README.md](../../steps/README.md) "Sources": [V] verified, [B] a book, [R] sourced or measured (the source is named), [I] inference, hand-tuned (a starting value that moves with the owner's verdicts). An id after the tag ([R S6]) names the source group in this genre's README "Sources".

## The devices of the genre

- **Build:** a clap on every beat; kick rolls that double after 4 bars and again after 2; drum elements removed before the drop for a silence gap; reverse sweeps; a bass tease; a pre-drop call (a voice only when the prompt asks for one: otherwise a bass stab or an FX one-shot) [R S6].
- **False drop:** 2-4 bars that pretend to arrive and withdraw [R S6].
- **Into a drop:** a sub drop, an impact with body (not a bare sine), a downlifter [R S9].
- **Inside a drop:** pitch dives, octave flourishes, glitch stops, section automation of the bass (cutoff, drive, modulation depth and rate) [R S5, S4].
- **Space:** reverb and delay throws are composition in the UK strands, short and controlled in the heavy ones [R S7].

## Rules

- **detail.dubstep.R1** [tool] Before each drop the low end leaves: in the last beat before the drop's downbeat the 30-120 Hz level is at least 12 dB under the drop's first bar, unless the form declares a cut-in. *Check:* `detail.predrop_gap`. *Source:* [R S11, S6]; 12 dB and one beat are hand-tuned.
- **detail.dubstep.R2** [tool] The drop's downbeat lands with body: the first beat of each drop has its 50-500 Hz level at or above the drop's own mean (sub and impact land together). *Check:* `detail.drop_impact`. *Source:* the fitted transitions: the old impact was a bare 40 Hz sine with nothing in 60-500 Hz [R S9]; [R S11]; threshold hand-tuned; warn.
- **detail.dubstep.R3** [tool] Build rolls obey the roll limit and noise devices the phone curve. *Checks:* `groove.roll_rate`, `phone.top_end`. *Source:* shared ([docs/steps/detail.md](../../steps/detail.md)) [R]. Kick rolls that double are exempt from `groove.roll_rate` (it covers clap and snare).
- **detail.dubstep.R4** [tool] A drop declared `"loop": "long"` has a moving parameter: at least one automated bass parameter changes monotonically or cyclically across the drop by a declared amount. *Check:* `detail.long_loop_motion`. *Source:* riddim changes the motif by processing, not by new sections [R S3]; repetition holds when something small keeps moving [R S11].
- **detail.dubstep.R5** [judge] Builds are not all the same build: where the track has two or more builds, they differ in at least one named device or in direction (the second may lose energy), and the stack riser plus snare roll plus shout is not used on every one. *Source:* [R S6, S10]; detail.general.R12 [R].
- **detail.dubstep.R6** [judge] Silences are designed and listed: each gap or stop names what stops (including tails and returns) and its length, and the layer mutes those tails. *Source:* the first track's panic cut sat under -90 dB for two beats on the master [R S11]; detail.general.R15 [R].
- **detail.dubstep.R7** [guide] Size comes from the transition. If a drop does not peak, change what leaves before it before changing its sounds. *Source:* [R S11].
- **detail.dubstep.R8** [guide] Automate the bass across a section toward its meaning: drained harmonics for resignation, rising rate and roughness for panic. *Source:* [R S10].
- **detail.dubstep.R9** [guide] Engine notes: section `auto` ramps of `lpf`/`hpf` crash with a "log" third value; a granular freeze needs `position_ms` set back into the material when the section before it ends in a rest; the `gate` fx and the shared delay stay on the project tempo across a section `bpm` switch. *Source:* [R S11, S9].

## Rule room

**Fixed 25% / free 75%**, as shared (hand-tuned). Fixed: the pre-drop gap, the landing, listed silences. Free: every device. First value; derivation of the shared values: [control-run1-analysis.md](../../v2/control-run1-analysis.md).

## Shared rules, configured

| Rule | Value here | Source |
|---|---|---|
| detail.general.R4 | on: highlight drought 32 bars, event drought 16 | [R S11] |
| detail.general.R5 | on | [R S11] |
| detail.general.R2 | carried-jump limits as shared; glitch stops inside drops are declared cuts | shared; [I] |

## Checks needed

| Check id | What it measures | Default here | Threshold source | Rules |
|---|---|---|---|---|
| `detail.predrop_gap` (new) | 30-120 Hz level in the last beat before each drop against the drop's first bar | at least 12 dB under; error unless cut-in declared | [R S11]; values hand-tuned | R1 |
| `detail.drop_impact` (new) | 50-500 Hz level of the drop's first beat against the drop's mean | at or above; warn | [R S9]; hand-tuned | R2 |
| `detail.long_loop_motion` (new) | an automated bass parameter with a declared change across a `long` drop | present; error | [R S3] | R4 |
| `groove.roll_rate`, `phone.top_end`, `seams.unprepared_swap`, `seams.carried_jump`, `events.bare_freeze`, `events.highlight_drought`, `events.drought_bars`, `tension.respiro_rise`, `detail.lead_mask_delta`, `detail.in_key` | as shared; the lead is the mid-bass | shared | shared | R3; detail.general |
