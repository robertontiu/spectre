# Trance: Detail

Genre config for step 9 (Detail). Read the shared doc [docs/steps/detail.md](../../steps/detail.md) first and whole; this file holds only what trance adds or changes. Where the two disagree, this file wins.

Evidence: [reference.md](reference.md) is the v1 brief carried whole; sections are cited by title. Labels: [V] [B] [R] [I] and hand-tuned as in [docs/steps/README.md](../../steps/README.md); [M] measured, [S] a named source, [H] hand-tuned are the v1 brief's own labels, kept where a value is carried over.

Heavy in this genre: the build is made here.

## The build, as the sources describe it

A snare roll that doubles (quarters for two bars, 8ths for two, then 16ths and 32nds, doubling "every one or two bars"); a riser; a high-pass sweep on the music; a pitch rise; then a gap of one beat to two bars, which need not be total silence (reverb tails, delays, a filtered sweep) [R: reference.md "Radio edit", Builds (MusicRadar, 8 recipes for a drop); "Arrangement" (Spectre's extended shape: craft, unsourced)] [S, H]. Solberg's analysis of build-ups lists the same means: an uplifter, a filter opening, kick and bass removed, a drum roll that accelerates, rising loudness and density, more reverb, sometimes a short gap [R: PRODUCTION.md 4c (a)] [S].

What rises in a working breakdown: pitch (a riser, a rising line, a filter opening), noise, density (a roll accelerating, the arpeggio doubling), harmony held unresolved, pads swelling, a voice arriving, the room growing. A dull one is a level drop with the same pad and arpeggio for 16-48 bars and a short riser at the end [R: PRODUCTION.md 4c (a)].

Engine: snare roll pattern, `"exit": {"riser": 8, "rise": 16}`, an `auto` `hpf` sweep, `"cut": {"tracks": "all", "beats": 1}`; `impact` and `crash` on the drop [R: reference.md "Engine mapping", Build].

Other devices: an incidental to introduce a new layer (offbeat snare, reverse crash, filter sweep); delay throws; the granular freeze (it needs level and length: a freeze at defaults died in about 3 s and read as a dropout; +8 dB on its return and a 12 s dissolve made it hang) [R: reference.md "Arrangement"; LESSONS.md session 016].

**Conflict, flagged.** The shared rule detail.general.R6 (no noise instrument rolled faster than 16ths) comes from the owner's verdict on a clap at 32nds in a techno track. The trance sources ask for a snare roll that reaches 32nds. The research is followed for the snare, the verdict for the clap, and the result must be heard by the owner (see "Shared rules, overridden").

## Shared rules, configured

| Shared rule | Value here | Source |
|---|---|---|
| detail.general.R4 `events.highlight_drought`, `events.drought_bars` | on: 32 and 16 bars | [R: PRODUCTION.md 4c, calibrated] |
| detail.general.R5 `tension.respiro_rise` | on; error at this step | [R: PRODUCTION.md 4c (a)] |

## Shared rules, overridden

- detail.general.R6: changed for one voice. A `snare` roll may reach 32nds in the last bar of a section typed `build`; a `clap` stays at 16ths. Reason: the genre's sourced build (MusicRadar "8 classic recipes for a perfect drop"; Solberg 2014) against a verdict on a clap; the roll must still pass `ring.tone`. Source: reference.md "Radio edit", Builds. Unverified by the owner's ear.

## Rules

- **detail.trance.R1** [tool] Every build ends in a gap of one beat to two bars, or the form declares the peak a widening with no gap; a gap is approached (never bare). *Check:* `events.bare_freeze`; `detail.build_gap` (new). *Source:* [R: reference.md "Radio edit", Builds (the gap before the drop is one beat to two bars); "Arrangement" (one beat of silence); H (peaks made by widening: no roll, no riser, no silence)] [S, H].
- **detail.trance.R2** [tool] A snare roll in a build passes the ring check and exceeds 16ths only in the build's last bar. *Check:* `groove.roll_rate` (configured: snare 32nds in the last bar of a build; clap 16ths); `ring.tone`. *Source:* [R: reference.md "Radio edit", Builds] [S]; LESSONS.md session 019 v041 for the clap.
- **detail.trance.R3** [guide] Do not use riser, white-noise sweep and snare roll on every build: that recipe on every seam is festival EDM. Vary the means; let one build be a filter and a held chord. *Source:* [R: reference.md H, "Nearest wrong sounds"] [H].
- **detail.trance.R4** [guide] True silence in the bar before a release works when the tails stop with it. *Source:* [R: reference.md "What session 007 learned"; docs/steps/detail.md R15].
- **detail.trance.R5** [guide] Delay times at 138 bpm: quarter 435 ms, dotted 8th 326 ms, 8th 217 ms. A dotted-8th delay a few ms off the grid keeps a tight track from sounding sterile. *Source:* [R: reference.md "Mixing and loudness"; A, "What a current lead patch adds" 4 (Corsten)] [S].
- **detail.trance.R6** [guide] Build tension with what the track already has (the arp doubling, the pad swelling, the chord held unresolved) before reaching for a sample. *Source:* [R: PRODUCTION.md 4c (a)].

## Rule room

**Fixed 25% / free 75%**, as shared (hand-tuned). Fixed: approached gaps, rising breakdowns, the roll limits. Free: which means build each seam. First value; derivation of the shared values: [control-run1-analysis.md](../../v2/control-run1-analysis.md).

## Checks needed

| Check id | What it measures here | Value, severity | Threshold source | Rules |
|---|---|---|---|---|
| `detail.build_gap` | for each `build` section: a span of 1 beat to 2 bars at its end where the kick and bass are out, or the form's `peak: widening` declaration | present or declared; warn | reference.md "Radio edit" [S] | R1 |
| `events.bare_freeze` | existing | none; error | PRODUCTION.md 4c | R1 |
| `groove.roll_rate` | shared, configured: `snare` down to a 32nd in the last bar of a `build`; `clap` no shorter than a 16th | error | reference.md "Radio edit"; LESSONS.md session 019 | R2 |
| `ring.tone` | existing | existing thresholds | PRODUCTION.md 4c | R2 |

## Sources

- [R] reference.md "Arrangement and the radio edit", "Radio edit", "Mixing and loudness", "Engine mapping", H; docs/PRODUCTION.md 4c; docs/LESSONS.md sessions 007, 016, 019.
