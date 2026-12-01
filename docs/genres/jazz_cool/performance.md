# Cool jazz: Performance (genre config)

Adds to [docs/steps/performance.md](../../steps/performance.md). Three jobs here, in this order: the head's phrasing; **the solos (their notes are created in this step)**; the written ensemble passages played as one section.

## The cool delivery

- **Tone and attack.** Soft, light, "underblown"; attacks underplayed; little or no vibrato [V: Wikipedia "Cool jazz" (Konitz; Benny Carter "underplayed his attacks"), "Birth of the Cool" (Mulligan on "the art of underblowing"); Carnegie Hall; Columbia Jazz Glossary]. Where vibrato is used it comes late on a held note and stays shallow [R: reference.md "Voice mode", late vibrato: pedagogy, not measured].
- **Behind the beat.** Lester Young, the style's model, tended to play behind the beat rather than drive it [V: Wikipedia "Cool jazz"]. In numbers this is the measured soloist's feel, carried from v1 [R: reference.md "The swing feel in numbers"]:
  - downbeats late by about **25-30 ms at quarter = 150**, about 30-40 ms at 120 (hand-tuned there), 15-20 ms at 200 and over; offbeats on the ride's (Friberg & Sundström 2002; Nelias et al. 2022);
  - swung eighths at about **1.3-1.6:1**, much less than the ride (Friberg & Sundström; Nelias et al.; Corcoran & Frieler 2021). A lead as swung as the ride is the "dotted-eighth bounce", a nearest wrong sound;
  - **the engine recipe**: delay the whole line by d (`push_ms` = d) and set its `swing8` to the ride's minus d divided by the beat length. At 140 (beat 429 ms), ride 0.69, d 30 ms: 0.62 (1.63:1). At 120: 0.63. At 200 with the ride at 0.59 and d 15 ms: 0.54. Keep `humanize_ms` small (2-4 ms): the delay is a steady offset, not jitter.
- **Ballads** (under 100): the lead floats in rubato against a steady section (Ashley 2002); the engine approximates it with delays of 40-80 ms on chosen phrases (hand-tuned) [R: reference.md "Ballads"].
- **Dynamics.** A narrow range, shaped inside it. The phrase arch of the shared doc applies; the top of the arch is mezzo-forte.

## The solos

Created here. What the measurements say about cool solos, against bebop and hard bop solos in the same database [R: reference.md "Measured on the Weimar Jazz Database"; method and limits there]:

| Measure (median; middle half) | cool (54 solos) | bebop (56) | hard bop (76) |
|---|---|---|---|
| notes per second | **3.7** (3.1-5.0) | 5.1 (4.2-5.7) | 4.3 (3.5-5.6) |
| length | **67 s** (51-144), 2 choruses (1-3) | 53 s, 2 | 101 s, 3 (2-5) |
| pitch span of a whole solo | 25 semitones (23-30) | 26 | 28 |
| trumpet, central 80% of notes | **D4-D5** | F4-G5 | D#4-E5 |
| median note length | 0.14 s | 0.12 s | 0.12 s |

So a cool solo is **sparser and lower**, not slower in tempo (the database's cool solos have the same tempo spread as its bebop solos: median 174, middle half 139-226). The shared rule for an improvised solo holds (performance.general.R16: opens sparsely, one peak, an idea developed, anchored on the tune) and LESSONS.md session 021 adds the proof: a solo that drifted from the tune was heard as another piece until its beats sounded the tune's pitches [R].

## Voice mode

Only when the prompt asks (V2 section 9). Everything v1 learned about the engine's voice in swing is kept in [reference.md](reference.md) "Voice mode": the timing recipe applies to the singer track unchanged; no scoop parameter; `svs_vibrato` 0.6-0.8 for a straighter tone; never sixteenth-note syllables; range A3-D5.

## Shared rules, configured

| Rule | Value here | Source |
|---|---|---|
| performance.general.R1, velocity shape | as shared (range at least 0.15 in 70% of phrases) | shared, hand-tuned |
| performance.general.R2, timing | a declared constant placement of +15 to +40 ms by tempo (table above), SD around it at most 8 ms, maximum deviation 60 ms; ballad phrases marked `rubato` are exempt up to 80 ms | measured tendency [R]; limits hand-tuned |
| performance.general.R3, articulation | at least two classes with 10% each; legato is expected to be the largest class for winds | shared; [I] |
| performance.general.R4, breath | 10 s and 250 ms (shared) | hand-tuned (shared) |
| performance.general.R5, long notes | at least 60% of lead notes over 600 ms carry a level curve or a delayed vibrato; where vibrato is used its onset lies after the first half of the note and its depth is at most ±25 cents | little vibrato, late [V; R]; the two values are hand-tuned |
| performance.general.R6, ornaments | 0-10% of lead notes; kinds allowed: scoop (up to a semitone), fall, grace note, ghost note, bend up to a semitone. Not allowed: growl, flutter, honk, altissimo squeal, shake | soft tonal colours [V: Carnegie Hall]; nearest wrong sounds [palette.md]; the band is hand-tuned |
| performance.general.R7, loudness span | at least 3 LU across the lead's phrases (shared 4) | "moderate volume" [V]; hand-tuned |
| performance.general.R8, melody intact | 100% for a given tune; 98% otherwise; the out head may be marked `paraphrase` | shared; paraphrase moves the tune in time more than in pitch (Berliner) [R: reference.md "Voice mode"] |
| performance.general.R9, solo chord fit | at least 70% of strong-beat notes are chord tones or the tensions of [harmony.md](harmony.md); warn | hand-tuned |

## Rules

- **performance.jazz_cool.R1** [tool] The lead's swing is the soloist's, not the ride's: its declared `swing8` equals the ride's minus its placement delay over the beat length, within ±0.02, and never exceeds the ride's. *Check:* `performance.swing_recipe`. *Source:* soloists under about 1.5-1.6:1 with late downbeats and on-time offbeats (Friberg & Sundström 2002; Nelias et al. 2022; Corcoran & Frieler 2021) [R: reference.md, the recipe]; the tolerance is hand-tuned.
- **performance.jazz_cool.R2** [tool] Each solo chorus averages at most 5.0 notes per second, and each solo as a whole lies between 2.0 and 5.0. *Check:* `performance.solo_density`. *Source:* measured on 54 cool solos: median 3.7, middle half 3.1-5.0, lowest tenth about 2.5 [R: reference.md]; taking the upper quartile as the limit and 2.0 as the floor is a hand-tuned choice.
- **performance.jazz_cool.R3** [tool] With a wind soloist, at least 75% of each solo's notes lie in the instrument's middle band ([melody.md](melody.md) R1). *Check:* `melody.tessitura`, applied to solo sections. *Source:* measured central 80% per instrument [R: reference.md]; middle registers [V: Carnegie Hall]; the share is hand-tuned.
- **performance.jazz_cool.R4** [judge] In passages Parts declared `harmonised` or `counter`, the voices are performed as one section: each voice has phrase dynamics, the voices of a harmonised line share the lead voice's phrase shape and articulation class note for note, and no supporting voice carries an ornament the lead voice lacks. *Source:* horn voices blended "like a choir" [V: Wikipedia "Birth of the Cool"]; the ensemble rules of the KTH system [R: docs/steps/performance.md].
- **performance.jazz_cool.R5** [judge] The ledger describes each solo's plan in one or two lines (where it starts from: a phrase of the head, of the counter-line or of the previous soloist; where its peak is; how it hands over), and the solo's notes agree with the plan: the named source phrase is recognisable in its first four bars, and the peak lies where stated. *Source:* performance.general.R16; "a solo on a song stays on the song" [R: LESSONS.md 021]; lyrical, linear improvisation [V: Wikipedia "Cool jazz"].
- **performance.jazz_cool.R6** [guide] Leave bars empty in a solo. Two bars of rest after an idea is this idiom's commonest gesture and lets the bass be heard. *Source:* the low measured density [R: reference.md]; performance.general.R22.
- **performance.jazz_cool.R7** [guide] Prefer eighth-note lines that keep going through the bar line and end off the beat, and long notes that are held without vibrato until the last third. *Source:* [V: Wikipedia "Cool jazz" (linear improvisation; Konitz)]; [R: reference.md].
- **performance.jazz_cool.R8** [guide] Paraphrase the out head by time, not by pitch: anticipate, delay, hold. *Source:* Berliner 1994 [R: reference.md "Voice mode"].
- **performance.jazz_cool.R9** [guide] Subtone in the low register of the saxophones, a harmon mute close to the microphone for the trumpet: both make the soft dynamic audible as a colour. *Source:* [R: LESSONS.md 021 (subtone)]; [B].
- **performance.jazz_cool.R10** [guide] Do not perform the walking bass and the ride as leads. Their life is the declared placement and small velocity shapes; ornaments on them compete with the lines. *Source:* performance.general.R15; [I].

## Rule room

**Fixed 25% / free 75%**, as shared (tested). Fixed: floors only (the lead's swing derived from the ride's, the density band of a solo, the soloist's middle band, harmonised and counter passages played as one section, a stated plan per solo). Free: every note of every solo, every phrase shape, every inflection. First value; derivation of the shared values: [control-run1-analysis.md](../../v2/control-run1-analysis.md).

## Checks needed

| Check id | What it measures | Default here | Threshold source | Rules |
|---|---|---|---|---|
| `performance.swing_recipe` (new) | the lead's `swing8` against the ride's `swing8` minus the lead's `push_ms` over the beat length | within ±0.02; never above the ride's; warn | Friberg & Sundström; Nelias et al. via reference.md; tolerance hand-tuned | R1 |
| `performance.solo_density` (new) | notes per second per solo chorus and per solo | at most 5.0 per chorus; 2.0-5.0 per solo; warn | Weimar measurement; quantile choice hand-tuned | R2 |
| `melody.tessitura` | wind solo notes against the middle band | at least 75%; warn | Weimar measurement | R3 |
| `performance.timing_feel` | declared placement per tempo; SD; maximum | +15 to +40 ms; SD at most 8 ms; maximum 60 ms (80 ms in `rubato` phrases); error | reference.md; limits hand-tuned | performance.general.R2 |
| `performance.long_note_motion` | as shared, plus vibrato onset position and depth | at least 60%; onset after 50% of the note; at most ±25 cents; warn | hand-tuned | performance.general.R5 |
| `performance.ornament_density` | share | 0-10%; warn | hand-tuned | performance.general.R6 |
| `performance.ornament_kinds` | kinds (note articulations) | allowed and not-allowed kinds as listed; the semitone depth of scoops and bends is not measured; warn | hand-tuned | performance.general.R6 |
| `performance.loudness_span` | lead stem, per phrase | at least 3 LU; warn | hand-tuned | performance.general.R7 |
| `melody.chord_fit` | solo notes | at least 70%; warn | hand-tuned | performance.general.R9 |
| `performance.velocity_shape`, `performance.articulation_variety`, `performance.breath`, `performance.melody_intact`, `performance.vocal_ready` | as shared | shared | shared | performance.general |

## Sources

[V] Wikipedia "Cool jazz", "Birth of the Cool"; Carnegie Hall "Cool Jazz"; Columbia Jazz Glossary. [R] [reference.md](reference.md) (the swing studies; the Weimar measurement; the voice); docs/LESSONS.md session 021; docs/steps/performance.md.
