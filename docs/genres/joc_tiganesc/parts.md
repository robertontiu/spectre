# Joc țigănesc: Parts (genre config)

Adds to [docs/steps/parts.md](../../steps/parts.md). **Runs merged with Groove, as one agent** ([workflow.md](workflow.md) "The merged step"): read [groove.md](groove.md) with this file. This layer holds the bass, the afterbeat chords (the țiitură), and the doublings of the lead. Background: [reference/band-and-patterns.md](reference/band-and-patterns.md), [reference/mix-and-master.md](reference/mix-and-master.md) ("Layer roles", "How to build it").

## The țiitură

The chords reach the listener through "une formule mélodique et rythmique d'accompagnement nommée țiitură". There are about ten basic formulas, and **a piece uses one** [V: Rădulescu 1993]. Session 010 found the same from the other side: "the guitar chop never changed, which let the violin go anywhere" [R: LESSONS.md, 010].

Patterns (one pattern bar = two bars of 2/4 = 16 steps) [R: band-and-patterns.md]:

| Part | Pattern | Notes |
|---|---|---|
| Bass | beats `0` `4` `8` `12`: root, fifth, root, fifth; length 2 steps (short, `legato` 0.6) | approach notes on steps `14`-`15` into a chord change; a chromatic walk up into the climax; in Romani style the double bass "may glide towards the right tone" |
| Guitar (`acguitar`, `chop` 0.7-0.9) | afterbeats `..x...x...x...x.`, `stab_len` 1, `strum` down | lifts: a sixteenth push (`..x..xx...x..xx.`) or up-strums (`strum: alt`); full strums on the downbeat only at cadences |
| Accordion | reinforces the afterbeat | doubles the chop for width and sustain |
| Țambal (own `cimbalom`) | rhythmic in Muntenia (it "sets the rhythm" and "indicates accelerations"); arpeggios in Banat | doubles the afterbeat, or shadows the lead |
| Second violin, viola (contră) | Transylvania: bowed triads, two chords per bow stroke or the off-beats only | the genre `transylvania_strings` (no longer a strand here) |

**Doublings of the lead** [R: mix-and-master.md "Layer roles"]: alone for the tune; at climaxes doubled in thirds, sixths or octaves by a second violin, by the violin's own double stops (Performance), or shadowed by țambal or accordion. Recipe for the shadow: the țambal an octave below the violin, velocity about 0.6, 12 ms late, 6 dB down, only where the tune climbs.

## Shared rules, configured

| Rule | Value here | Source |
|---|---|---|
| parts.general.R4, `bass.follows_chart` | on the first beat of each bar of 2/4 the bass plays the chord's root in at least 90% of bars; on the second beat the root or the fifth | "roots and fifths on the beats" [R]; 90% hand-tuned |
| parts.general.R3, allowed tensions | none in the afterbeat chords; bass approach notes are marked `passing` | [R]; the vocabulary of harmony.joc_tiganesc.R1 |
| parts.general.R5, lead clearance | declared `shadow` doublings exempt | [R] |
| parts.general.R6, low-mid crowd | at most 3 sources within 10 dB at 150-400 Hz (guitar, bass, tobă) | the acoustic taraf is lean at 125-250 Hz (4-5 dB under the borrowed rock curve) [R: mix-and-master.md "Era assessment"]; 3 is hand-tuned |
| parts.general.R7, voice motion | at most 2.5 semitones per voice between consecutive afterbeat chords (shared) | hand-tuned |
| parts.general.R9, parallels | off (shared default): this is not independent part writing | docs/steps/parts.md |
| parts.general.R8 | `vocal_ready`: the violin is absent; the afterbeat and bass leave 300 Hz-3 kHz no fuller than in the lead sections | V2 9 |

## Rules

- **parts.joc_tiganesc.R1** [tool] The bass plays on the beats: in dance sections it has an onset on each beat of the 2/4 in at least 90% of bars, its notes there are the root or fifth of the chart's chord, and notes off the beat occur only in the last two sixteenths before a chord change or in a walk the layer marks. *Check:* `bass.follows_chart` (configured as above) and `parts.bass_on_beats` (new). *Source:* [R: band-and-patterns.md]; shares hand-tuned.
- **parts.joc_tiganesc.R2** [tool] One țiitură: the afterbeat instrument's rhythm has one base pattern that covers at least 70% of the dance bars, and at most three named variants (lifts) beside it. *Check:* `parts.tiitura_constant` (new). *Source:* "l'accompagnement d'une certaine pièce recourt à une seule țiitură" [V: Rădulescu 1993]; [R: LESSONS.md, 010]; 70% and three are hand-tuned.
- **parts.joc_tiganesc.R3** [tool] Afterbeat chords are short: their sounding length is at most one sixteenth step (a damped chop), except strums the layer marks `cadence` on a downbeat. *Check:* `parts.tiitura_constant` (it reads lengths too). *Source:* "chords on the afterbeats, short and damped"; `stab_len` 1 [R: band-and-patterns.md].
- **parts.joc_tiganesc.R4** [judge] A doubling of the lead is an event of the climb: every `shadow` or second-violin doubling is limited to sections the ledger names (a climax, the last rounds), and the lead plays alone on its first statement of each strain. A doubling that runs through the whole track fails. *Source:* "alone for the tune; at climaxes doubled"; "use it only where the tune climbs" [R: mix-and-master.md].
- **parts.joc_tiganesc.R5** [judge] The accompaniment's changes are named per strain: for each round the ledger says what, if anything, changes in the band (a lift pattern, an instrument in or out, the bass walking), and the layer matches it. Rounds that all carry the identical accompaniment, with nothing named, fail; so do changes in every bar. *Source:* "something changes every strain: ... an ornament level, an instrument in or out" [R: Configuration, "Rate of change"]; one formula per piece [V: Rădulescu 1993]. (Read with parts.general.R12.)
- **parts.joc_tiganesc.R6** [guide] The chop never needs to be interesting. Its sameness is what the violin is free against. *Source:* [R: LESSONS.md, 010].
- **parts.joc_tiganesc.R7** [guide] Give the bass an approach into every chord change and a chromatic walk up into the climax; a glide into the note is in style. Keep it short between: the note is two steps long. *Source:* [R: band-and-patterns.md].
- **parts.joc_tiganesc.R8** [guide] Turn with the violin: where the chart holds the dominant or adds a transitional chord, every afterbeat instrument and the bass take it on that beat (parts.general.R13). *Source:* [V: Rădulescu 1993: the band must "synchroniser leurs changements harmoniques"].
- **parts.joc_tiganesc.R9** [guide] Put body into the sources: the guitar's body, the bass's harmonics. The acoustic band has few sources and each is whole. *Source:* [R: band-and-patterns.md "What session 010 learned"; mix-and-master.md].
- **parts.joc_tiganesc.R10** [guide] The țambal doubles or shadows; it does not become a second lead in a `taraf` brief. Write it as arpeggios only for a Banat brief. *Source:* [R: reference/tradition.md "Where the joc sits"].

## Rule room

**Fixed 50% / free 50%**, as shared (tested as bounds). Fixed as bounds: the bass on the beats on the root or fifth, one țiitură with at most three named lifts, short afterbeat chords, doublings of the lead limited to named sections, the band's changes named per round. Free: the base pattern, the lifts, the voicings, which sections get a doubling. The step runs merged with Groove; each layer keeps its own value (hand-tuned for the merge). First value; derivation of the shared values: [control-run1-analysis.md](../../v2/control-run1-analysis.md).

## Calls and shouts

Wordless calls and shouts are instruments (owner decision 2026-12-01; `vox: "instrument"` on the track), allowed in every mode; worded ones are voice mode (opt-in), with the violin keeping the lead (`voice_keeps_lead`). Either way they are parts of this layer: short notes on the dance's rhythm, one pitch or a narrow chant, placed in the gaps of the violin's phrases; several shouters are several tracks. A wordless slow line may carry the *rar* opening. No doubles, delay throws or chops. Details and limits (Romanian words only through `hanami-ro`): [reference/voice-mode.md](reference/voice-mode.md); [workflow.md](workflow.md) "Lead modes".

## Checks needed

| Check id | What it measures | Default here | Threshold source | Rules |
|---|---|---|---|---|
| `bass.follows_chart` | root on beat 1 of each bar of 2/4; root or fifth on beat 2 | at least 90%; error | reference; hand-tuned | R1; parts.general.R4 |
| `parts.bass_on_beats` (new) | share of dance bars with a bass onset on both beats; off-beat bass notes outside the last two sixteenths before a change or a marked walk | at least 90%; none unmarked; warn | hand-tuned | R1 |
| `parts.tiitura_constant` (new) | the afterbeat part's rhythm patterns per bar: share of the base pattern, number of variants; chord lengths | at least 70%; at most 3 variants; length at most 1 step; warn | Rădulescu 1993; LESSONS.md 010; values hand-tuned | R2, R3 |
| `clarity.lowmid_crowd` | sources within 10 dB at 150-400 Hz | more than 3; warn | hand-tuned | parts.general.R6 |
| `clarity.masked_share` | the bass against the tobă's boom, and every stem in the peak section | bass at most 45% (shared); any stem over 90% fails | shared | parts.general.R6; groove.general.R8 |
| `parts.parallels` | | off | shared default | parts.general.R9 |
| `parts.range`, `parts.low_interval_limit`, `parts.chart_fidelity`, `parts.lead_clearance`, `parts.voice_motion`, `clarity.role_empty`, `parts.vocal_window` | as shared | shared | shared | parts.general |

## Sources

[V] S. Rădulescu 1993 (see [workflow.md](workflow.md)). [R] reference/band-and-patterns.md, reference/mix-and-master.md, reference/tradition.md, reference/voice-mode.md; docs/LESSONS.md (010).
