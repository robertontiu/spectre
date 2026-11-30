# Joc țigănesc reference: the violin, and what the reference score teaches

Used by [../melody.md](../melody.md) and [../performance.md](../performance.md). **The reference score's melody is not reproduced and must not be used in a track.**

Carried **verbatim** from `docs/JOC_TIGANESC.md` (v1, lines 32-46, 76-86) on 2026-11-30, so that nothing is lost when the v1 doc is retired. Paths such as `docs/...` and `examples/...` are repository paths. Step agents do not read this file whole: the step configs cite the section they need.

---

## The violin: what an expert will listen for
**Technique of the lăutar violin** ([Wikipedia, Romanian folk violin](https://en.wikipedia.org/wiki/Romanian_folk_violin) unless noted):
- **Left hand:** the neck rests deep in the palm and the strings are stopped "with flatter finger pads rather than fingertips", which gives "a wide, slow vibrato"; shifts are slower and audible, "often shaped as expressive glissandi". Measured string vibrato elsewhere: 5.5-8 Hz, 0.2-0.35 semitones extent ([Timmers & Desain 2003](https://www.mcg.uva.nl/mmm-2003/papers/mmm-35/mmm-35.html), citing Seashore, Sundberg and Meyer): the lăutar vibrato sits at the slow, wide end.
- **Bow:** often gripped higher than the frog "for short, sharp strokes"; the typical stroke has "a pause in the middle", separating an on-beat from an off-beat ([BabaYaga Music](https://www.babayagamusic.com/Music/romanian-music.htm)).
- **Ornaments, the *floricele* ("little flowers"):** mordents, trills and grace notes; "false lăutar trills" are "intense tremolos with brief touches of the upper note"; glissando and portamento everywhere; in the Moldavian school (Constantin Lupu) "short terminal glissandi at phrase endings". Romanian ornament studies list simple, double and triple appoggiaturas (from above and below), the trill, the upper and lower mordent, the gruppetto and the glissando, plus folk forms: the sliding appoggiatura, the sliding trill and the sliding mordent ([Types of ornaments in traditional instrumental music](https://doaj.org/article/dc854ca39618413bb55220b1448e4ba0)). "A long note is not simply played but is either approached by an elaborate ornament", or slides into the pitch ([Gypsy style](https://en.wikipedia.org/wiki/Gypsy_style)).
- **The primaș's vocabulary:** "chromatic runs, double stops, arpeggios" ([BabaYaga Music](https://www.babayagamusic.com/Music/romanian-music.htm)); in Romani style the soloist takes "breathing spaces" (Luftpausen) and "lingers on the dominant" ([Gypsy style](https://en.wikipedia.org/wiki/Gypsy_style)).
- **Intonation:** "non-tempered intonation and microchromatic inflections" are part of the style: leading tones pulled up into their resolution, the augmented second played wide, never a sloppy pitch.
- **Tuning:** pitch is not fixed; scordatura ("stricarea drăsurii") is common in Oltenia and Muntenia; a common one lowers the E string to D (G-D-A-D).

**What separates the real thing from a cliché (for the producer; partly craft):**
- Ornaments are placed, not sprayed: graces on strong beats and on the target notes of phrases, crushed into the note from a semitone below (the reference score: 32 of 35 graces); trills and false trills on long notes; mordents on short accented notes; runs clean, without vibrato.
- Vibrato only on notes long enough to bloom, starting after the attack and widening; none on 16ths.
- Bow attacks speak: up-bow pickups into a down-bow downbeat (the score's bowing marks), short sharp strokes with a gap in fast passages, a bitten accent at the peak, a slurred run inside one bow.
- The 2/4 swings: the violin plays a little early or late against the afterbeat, never stiff on the grid (the hand's `humanize_ms` plus written anticipations), while the bass and chords stay steady.
- Phrases breathe: a long note at the phrase end (often with a grace or a fall), then a three-16th pickup.

## The reference score: what it teaches (described, never to be copied)
A simplified violin part of a "Joc țigănesc" (arranged by ViolinSAcademy; MusicXML, G minor, 2/4), parsed and analysed with a script; **the melody is not reproduced here and must not be used in a track**.
- **Form and tempo:** one 24-bar tune (after a bar of rest) played four times, at quarter = 50, 70, 90 and 110; the first three passes are identical, the fourth varies its second half and ends high, on G5. It is a practice ladder towards a dance tempo of at least 110, which is how the request's "50" should be read.
- **Range:** D4 (the open D string) to Bb5, mostly on the D and A strings in first position; most frequent pitches D5, Bb4, C5, A4, G4.
- **Accidentals:** F# (leading tone, 30 times) mostly between Eb and G (an augmented second up into the tonic); C# (28) mostly between Bb and D (an augmented second up into the dominant); F natural (26) in descending lines; B natural (13) and E natural (12) rare, mostly in the last pass. So: G harmonic minor plus the raised 4th.
- **Melodic motion:** mostly semitones and whole tones, many repeated notes, minor-third leaps, and octave-displaced leaps back to the low D (a pedal-like return to the open string).
- **Rhythm:** 16ths (256) and 8ths (168) dominate, quarters are rare (21); the commonest bar shapes are 16-16-8-8-8 and 8-8-8-16-16 (with a grace before the third 8th); phrase ends are a quarter (often with a grace) followed by a 16th rest and a **three-16th pickup**.
- **Ornaments:** 35 grace notes, all slashed acciaccaturas, 32 of them a semitone below their main note, all on the beat (16th positions 0 and 4 of the bar).
- **Bowing and articulation:** up-bow marks (37) mostly on the 16th after beat 2 (the start of the pickup), down-bows on downbeats, staccato 8ths on the beats, few slurs (14, mostly pairs), ties across beats.
- **Implied harmony (one chord per bar, a crude fit):** Gm 8 bars, D7 5, C#dim7 3, A7 2, Bb 2, D 2, Cm 2.
- **Phrase:** short cells of 1-2 bars combined into 4-bar phrases with a cadence to Gm every 2-4 bars; the opening two-bar cell returns near the end.
