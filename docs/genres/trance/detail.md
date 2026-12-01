# Trance: Detail

Genre config for step 9 (Detail). Read the shared doc [docs/steps/detail.md](../../steps/detail.md) first and whole; this file holds only what trance adds or changes. Where the two disagree, this file wins.

Evidence tags as in [docs/steps/README.md](../../steps/README.md): [R] sourced, [M] measured, [S] a practitioner source, [V] verified, [B] a book, [I] inference, hand-tuned (a starting value that moves with the owner's verdicts). An id after the tag (S6) names the source group; the full citations are in this genre's README.

Heavy in this genre: the build is made here.

## The build, as the sources describe it

A snare roll that doubles (quarters for two bars, 8ths for two, then 16ths and 32nds, doubling "every one or two bars"); a riser; a high-pass sweep on the music; a pitch rise; then a gap of one beat to two bars, which need not be total silence (reverb tails, delays, a filtered sweep) [S S2, S6, S1]; the exact doubling is craft, hand-tuned. An analysis of EDM build-ups lists the same means: an uplifter, a filter opening, kick and bass removed, a drum roll that accelerates, rising loudness and density, more reverb, sometimes a short gap [S S4].

What rises in a working breakdown: pitch (a riser, a rising line, a filter opening), noise, density (a roll accelerating, the arpeggio doubling), harmony held unresolved, pads swelling, a voice arriving, the room growing. A dull one is a level drop with the same pad and arpeggio for 16-48 bars and a short riser at the end [R S13].

Engine: snare roll pattern, `"exit": {"riser": 8, "rise": 16}`, an `auto` `hpf` sweep, `"cut": {"tracks": "all", "beats": 1}`; `impact` and `crash` on the drop [R S16].

Other devices: an incidental to introduce a new layer (offbeat snare, reverse crash, filter sweep); delay throws; the granular freeze (it needs level and length: a freeze at defaults died in about 3 s and read as a dropout; +8 dB on its return and a 12 s dissolve made it hang) [R S1, S13].

**Conflict, flagged.** The shared rule detail.general.R6 (no noise instrument rolled faster than 16ths) comes from the owner's verdict on a clap at 32nds in a techno track. The trance sources ask for a snare roll that reaches 32nds. The research is followed for the snare, the verdict for the clap, and the result must be heard by the owner (see "Shared rules, overridden").

## Shared rules, configured

| Shared rule | Value here | Source |
|---|---|---|
| detail.general.R4 `events.highlight_drought`, `events.drought_bars` | on: 32 and 16 bars | [R S13] |
| detail.general.R5 `tension.respiro_rise` | on; error at this step | [R S13] |

## Shared rules, overridden

- detail.general.R6: changed for one voice. A `snare` roll may reach 32nds in the last bar of a section typed `build`; a `clap` stays at 16ths. Reason: the genre's sourced build [S S2, S4] against the owner's verdict on a clap [R S13]; the roll must still pass `ring.tone`. Unverified by the owner's ear.

## Rules

- **detail.trance.R1** [tool] Every build ends in a gap of one beat to two bars, or the form declares the peak a widening with no gap; a gap is approached (never bare). *Check:* `events.bare_freeze`; `detail.build_gap` (new). *Source:* [S S2, S1, S10]; hand-tuned.
- **detail.trance.R2** [tool] A snare roll in a build passes the ring check and exceeds 16ths only in the build's last bar. *Check:* `groove.roll_rate` (configured: snare 32nds in the last bar of a build; clap 16ths); `ring.tone`. *Source:* [S S2]; the clap limit [R S13].
- **detail.trance.R3** [guide] Do not use riser, white-noise sweep and snare roll on every build: that recipe on every seam is festival EDM. Vary the means; let one build be a filter and a held chord. *Source:* [R S10]; hand-tuned.
- **detail.trance.R4** [guide] True silence in the bar before a release works when the tails stop with it. *Source:* [R S13; docs/steps/detail.md R15].
- **detail.trance.R5** [guide] Delay times at 138 bpm: quarter 435 ms, dotted 8th 326 ms, 8th 217 ms. A dotted-8th delay a few ms off the grid keeps a tight track from sounding sterile. *Source:* [S S1, S7, S6].
- **detail.trance.R6** [guide] Build tension with what the track already has (the arp doubling, the pad swelling, the chord held unresolved) before reaching for a sample. *Source:* [R S13].

## Rule room

**Fixed 25% / free 75%**, as shared (hand-tuned). Fixed: approached gaps, rising breakdowns, the roll limits. Free: which means build each seam. First value; derivation of the shared values: [control-run1-analysis.md](../../v2/control-run1-analysis.md).

## Checks needed

| Check id | What it measures here | Value, severity | Threshold source | Rules |
|---|---|---|---|---|
| `detail.build_gap` | for each `build` section: a span of 1 beat to 2 bars at its end where the kick and bass are out, or the form's `peak: widening` declaration | present or declared; warn | [S S2] | R1 |
| `events.bare_freeze` | existing | none; error | [R S13] | R1 |
| `groove.roll_rate` | shared, configured: `snare` down to a 32nd in the last bar of a `build`; `clap` no shorter than a 16th | error | [S S2]; [R S13] | R2 |
| `ring.tone` | existing | existing thresholds | [R S13] | R2 |
