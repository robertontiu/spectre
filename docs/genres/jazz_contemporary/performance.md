# Contemporary jazz: Performance (genre config)

Adds to [docs/steps/performance.md](../../steps/performance.md). Three jobs: the theme's phrasing; **the solos (their notes are created here)**, over the composition's cycles; the unisons played together.

## The delivery

- **Straight eighths, placed, not swung.** The feel is even; life comes from accent, length and small placement, not from a long-short ratio. Measured on solos in a funk feel: long : short 1.01 (middle half 0.99-1.07) [R: reference.md "Measured on the Weimar Jazz Database"]. No study of microtiming in straight-eighth contemporary jazz was read: the placement values below are hand-tuned.
- **Accent the grouping, or deliberately another one.** Players practise by setting one grouping against another ("can you do this against that?"; ratios such as 5:1, 7:1, 9:1 against a pulse; "displacing things within the context of standard forms") [V: Orco 2025]. In a solo this is the idiom's main device: a figure of three eighths repeated across a bar of seven.
- **A wide dynamic and register range.** Post-bop solos in the Weimar Jazz Database span a median of 32 semitones (36 for those recorded from 1990 on), against 25-28 in older styles, at 4.8-4.9 notes per second (middle half 3.8-6.0) [R: reference.md]. Those are horn solos up to about 2009, mostly in swing feel and 4/4: the nearest measured neighbour of this genre, not a measurement of it.
- **Swing passages** use the measured swing delivery unchanged: downbeats late by 25-30 ms at 150, the lead's ratio about 1.3-1.6:1, the recipe `swing8` = the ride's minus the delay over the beat [R: reference.md "The swing feel in numbers"].
- **Piano leads.** No breath, so phrasing must be made: rests, and the phrase arch of the shared doc. Pedal and note length are the articulation.

## Voice mode

Only when the prompt asks (V2 section 9). [reference.md](reference.md) "Voice mode" holds what v1 learned about the engine's voice; in odd groupings keep syllables on group starts and never give one a note shorter than about 150 ms.

## Shared rules, configured

| Rule | Value here | Source |
|---|---|---|
| performance.general.R1, velocity shape | as shared | shared, hand-tuned |
| performance.general.R2, timing | straight sections: SD 4-15 ms around a declared placement of -5 to +15 ms, maximum 40 ms, autocorrelation as shared. Swing sections: a declared placement of +15 to +40 ms by tempo | straight: hand-tuned (no measurement read). Swing: [R: reference.md] |
| performance.general.R3, articulation | as shared (two classes with 10% each) | shared |
| performance.general.R4, breath | wind and voice leads: 10 s and 250 ms (shared) | shared |
| performance.general.R5, long notes | at least 60% of sustaining-lead notes over 600 ms carry a level curve, delayed vibrato or a tone change; not applied to piano, guitar and vibraphone (decaying sounds) | shared; the exemption is [I] |
| performance.general.R6, ornaments | 0-15% of lead notes; kinds allowed: grace note, ghost note, bend or scoop up to a semitone, fall, a crushed second on piano, a tremolo or repeated-note figure | hand-tuned; no source read |
| performance.general.R7, loudness span | at least 6 LU across the lead's phrases (shared 4) | the wide arc [V: SonicScoop]; hand-tuned |
| performance.general.R8, melody intact | as shared | shared |
| performance.general.R9, solo chord fit | at least 60% of strong-pulse solo notes are chord tones, allowed tensions or, in modal sections, notes of the mode; warn | hand-tuned |

## Rules

- **performance.jazz_contemporary.R1** [tool] In straight sections the lead's `swing8` is at most 0.54, and in swing sections it follows the recipe (the ride's `swing8` minus the lead's delay over the beat, within ±0.02, never above the ride's). *Check:* `performance.swing_recipe`. *Source:* straight eighths [V: Cruise Ship Drummer 2012; R: reference.md, the measured 1.01]; the swing recipe [R: reference.md]; tolerances hand-tuned.
- **performance.jazz_contemporary.R2** [tool] Each solo as a whole averages between 2.0 and 6.0 notes per second. *Check:* `performance.solo_density`. *Source:* post-bop solos: median 4.8-4.9, middle half 3.8-6.0; funk-feel solos 4.1 (2.9-5.0) [R: reference.md]; the limits are the outer quartiles rounded, a hand-tuned choice on a neighbouring style.
- **performance.jazz_contemporary.R3** [judge] Where a solo states a grouping other than the section's for more than two bars, the ledger names the passage and the grouping (for example "threes across the 7/8, bars 9-12"), and outside the named passages the solo's phrase starts and long notes mostly fall on group starts. *Source:* superimposition is practised and deliberate [V: Orco]; the meter must stay findable [V: Orco]; performance.general.R16.
- **performance.jazz_contemporary.R4** [judge] In passages Parts declared as unisons or doublings of the theme, the doubled lines are performed as one: the same articulation class and phrase dynamics note for note, and no ornament in one that the other lacks. *Source:* the ensemble rules of the KTH system [R: docs/steps/performance.md]; [I] for the floor.
- **performance.jazz_contemporary.R5** [guide] Build a solo in three stages over a vamp: fragments with rests, then lines, then the superimposed figure at the top; hand back with the theme's first cell. *Source:* performance.general.R16; form.jazz_contemporary.R2; [I].
- **performance.jazz_contemporary.R6** [guide] On piano, play the theme's long notes with more weight and the passing notes almost ghosted; the line then sings without sustain. *Source:* performance.general.R1 (no two notes equal); [I].
- **performance.jazz_contemporary.R7** [guide] Place the lead a few milliseconds behind a driving cell to make it float, or exactly on it to make it push; decide per section and say so. *Source:* performance.general.R21; groove.general.R14.
- **performance.jazz_contemporary.R8** [guide] A solo on a given tune stays on the tune: its pitches on the strong pulses, freedom in rhythm, register and density. *Source:* LESSONS.md session 021 [R].

## Rule room

**Fixed 25% / free 75%**, as shared (tested). Fixed: floors only (the lead's swing by the kind of section, the density band of a solo, a named passage for every lasting cross-grouping, unisons and doublings played as one). Free: every note of every solo, every phrase shape, every inflection. First value; derivation of the shared values: [control-run1-analysis.md](../../v2/control-run1-analysis.md).

## Checks needed

| Check id | What it measures | Default here | Threshold source | Rules |
|---|---|---|---|---|
| `performance.swing_recipe` (new; shared with `jazz_cool`) | the lead's `swing8`: at most 0.54 in straight sections; in swing sections the ride's minus the delay over the beat | ±0.02; warn | reference.md; tolerances hand-tuned | R1 |
| `performance.solo_density` (new; shared with `jazz_cool`) | notes per second per solo | 2.0-6.0; warn | Weimar measurement of neighbouring styles; quantile choice hand-tuned | R2 |
| `performance.timing_feel` | placement, SD, maximum | straight: -5 to +15 ms, SD 4-15 ms, maximum 40 ms; swing: +15 to +40 ms; error | hand-tuned; reference.md | performance.general.R2 |
| `performance.long_note_motion` | sustaining leads only | at least 60%; warn | shared | performance.general.R5 |
| `performance.ornament_density` | share | 0-15%; warn | hand-tuned | performance.general.R6 |
| `performance.ornament_kinds` | kinds (note articulations) | allowed kinds as listed; the semitone depth of scoops and bends is not measured; warn | hand-tuned | performance.general.R6 |
| `performance.loudness_span` | lead stem per phrase | at least 6 LU; warn | hand-tuned | performance.general.R7 |
| `melody.chord_fit` | solo notes on strong pulses | at least 60%; warn | hand-tuned | performance.general.R9 |
| `performance.velocity_shape`, `performance.articulation_variety`, `performance.breath`, `performance.melody_intact`, `performance.vocal_ready` | as shared | shared | shared | performance.general |

## Sources

[V] Orco 2025; "A crash course in the ECM feel", Cruise Ship Drummer! 2012; SonicScoop on Nic Hard (URLs in [workflow.md](workflow.md), [groove.md](groove.md), [form.md](form.md)). [R] [reference.md](reference.md); docs/LESSONS.md session 021; docs/steps/performance.md.
