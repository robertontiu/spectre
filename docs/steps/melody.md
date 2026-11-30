# Step 4: Melody

*What* notes: the composed line (theme, head, hook, topline), its contour, its rhythm, and how it sits on the chords. *How* the line is played is a different craft and a different step (Performance): a good line played stiffly sounds dead, and a stiff line cannot be rescued by phrasing (V2 2.1).

Conventions: [README.md](README.md). Written together with the chords, this step runs as the Song merge: read [song.md](song.md) too.

## What the step owns

- **Writes:** the `melody` layer: pitches and note values of the composed line or lines (the main theme, a second theme, a hook), phrase marks, and which section form each belongs to.
- **Reads:** the brief, the harmony layer, the palette (the lead's range), anything else written.
- **Does not:** write articulation, dynamics, timing offsets, ornaments, vibrato or bends (Performance); counter-melodies and accompaniment figures (Parts); improvised solos (created in Performance); the sound of the lead (Palette).
- **Given tunes:** where the brief records a `given` melody, this step parses it from the supplied source and locks it. It composes nothing over it.

## How to work

**What makes a line a melody.** Listeners carry strong, measurable expectations about how melodies move, learned from the music they know [B: Huron 2006]. A line that satisfies most of them and breaks one or two is heard as a tune; a line that satisfies none is heard as notes. The main regularities:

- **Small intervals dominate.** In melodies of many cultures most successive intervals are steps or repeated notes, and large leaps are rare [B: Vos & Troost 1989; Huron 2006].
- **Leaps turn back toward the middle.** After a large leap the line tends to reverse. The cause is range: a leap usually lands near the edge of the line's range, and the next note regresses toward its centre. A leap that lands *in the middle* of the range does not need to reverse [V: von Hippel & Huron 2000, as summarised in sources found this session].
- **Phrases arch.** Phrases tend to rise and then fall, or simply descend [B: Huron 1996]. The contour is what listeners keep when they forget the exact pitches.
- **Repetition makes it a theme.** Repeating a figure, exactly or varied, is what makes material sound intended and is how listeners track a piece [R: PRODUCTION.md 4b, Margulis 2014; Schoenberg's "developing variation"].
- **Catchy tunes are ordinary in outline and unusual in detail.** Tunes that get stuck in people's heads had more common overall contours and less common interval patterns between turning points than matched tunes [V: Jakubowski et al. 2017].

**A working method.**

1. **Find a motif: two to five notes with a rhythm.** The rhythm matters as much as the pitches; a motif is recognised by its rhythm even when the pitches change. "A 2-bar motif that repeats with small changes. Simple beats complex" [R: CRAFT.md 4].
2. **Make a phrase from it** by repeating, answering and varying: state, restate (perhaps a step higher, or with a changed ending), then go somewhere, then close. Statement and answer in 2+2 or 4+4 bars is the commonest shape [B: Caplin 1998 on sentence and period; Perricone 2000].
3. **Place it on the chords.** Strong beats mostly carry chord tones; notes between them pass or neighbour by step. A non-chord tone on a strong beat is a deliberate lean and wants a resolution by step. Starting phrases off the downbeat (a pickup, or after a rest) keeps the line from marching [B: Perricone 2000].
4. **Give it one high point.** The highest note of a phrase or section, once, late rather than early, reached by a build and left by a fall. A peak repeated many times is no peak.
5. **Leave room to breathe.** Phrases end; rests are part of the line. A line a wind player or singer could not get through has no phrase structure, whatever instrument plays it. In `vocal_ready` mode this is a hard need.
6. **Fit the instrument.** Know the lead's range and its good register from the palette. The lead sound changes the line: a slow-attack pad cannot play a fast figure, a plucked sound cannot hold a long note (trance's Palette-to-Melody loop-back: producer-workflow.md 6).
7. **Plan the surprise.** One changed note can be the release a whole track turns on (a suspended or minor note becoming the major third: LESSONS.md session 007). Set up the expectation by repetition first.

## Rules

- **melody.general.R1** [tool] Every melody note lies inside the lead instrument's playable range (from the pool definition), and the line's total range does not exceed the genre's limit. *Check:* `melody.range`. *Source:* instrument ranges [B: Adler]; the default limit of 19 semitones (an octave and a fifth) is hand-tuned; `vocal_ready` uses the brief's voice range.
- **melody.general.R2** [tool] Steps and repeated notes (intervals of 0-2 semitones) make up at least the threshold share of successive intervals, and intervals larger than an octave at most the threshold share. *Check:* `melody.interval_profile`. *Source:* the dominance of small intervals [B: Vos & Troost 1989; Huron 2006]; the 50% and 3% defaults are hand-tuned. Arpeggio-built genres override it.
- **melody.general.R3** [tool] A leap of a fifth or more (7 semitones) that lands in the outer third of the line's range is followed, within two notes, by motion back toward the range's middle, in at least the threshold share of cases. *Check:* `melody.leap_recovery`. *Source:* regression to the mean after skips [V: von Hippel & Huron 2000]; the 70% default is hand-tuned.
- **melody.general.R4** [tool] Notes on strong beats are chord tones or tensions the genre allows, in at least the threshold share of cases. *Check:* `melody.chord_fit`. *Source:* [B: Perricone 2000; Levine 1995]; the 70% default is hand-tuned.
- **melody.general.R5** [tool] The line has phrase gaps: no stretch of continuous notes runs longer than the genre's limit without a rest of at least the minimum length. *Check:* `melody.phrase_rests`. *Source:* phrase and breath [B: Perricone 2000]; defaults of 8 bars and a quarter-note rest are hand-tuned. (This is the "runs of notes" writing check v1 sessions carried in `check.py`.)
- **melody.general.R6** [tool] The main theme's cells recur: of the theme's 4-note cells (transposition- and rhythm-free, as `listen --coherence` counts them), at least the threshold share occur more than once within the theme's own section forms. *Check:* `melody.motif_recurrence`. *Source:* repetition with variation [R: PRODUCTION.md 4b]; the 40% default is hand-tuned.
- **melody.general.R7** [tool] A given melody is intact: every pitch and note value equals the parsed source after the stated transposition and re-timing. *Check:* `melody.given_intact`. *Source:* LESSONS.md session 021, "parsed, never retyped" [R].
- **melody.general.R8** [tool] The melody layer holds only pitches, note values, rests and phrase marks: no velocities other than a default, no timing offsets, no articulation or ornament marks. *Check:* `melody.notes_only`. *Source:* V2 2.1, Melody and Performance are separate crafts [R].
- **melody.general.R9** [tool] The highest pitch of the main theme occurs at most the threshold number of times per statement and not in the first quarter of it. *Check:* `melody.climax`. *Source:* the single climax is arranging and songwriting convention [B: Perricone 2000]; the defaults (at most 2 times; after the first 25%) are hand-tuned; warn only.
- **melody.general.R10** [judge] The line is built from an identifiable motif: a short figure stated in the first phrase returns at least twice, the same or varied (transposed, re-ended, augmented, inverted), and the ledger names it. A line in which each bar brings unrelated material fails. *Source:* PRODUCTION.md 4b (Schoenberg; Réti; Margulis) [R].
- **melody.general.R11** [judge] The line is in phrases with ends: each marked phrase closes on a longer note or a rest, and phrase ends fall where the harmony layer marks a phrase or section end (or the ledger says why not). *Source:* [B: Caplin 1998; Perricone 2000].
- **melody.general.R12** [judge] A quoted or given tune is cut only at its own phrase boundaries, including the pickup notes that belong to a phrase. *Source:* LESSONS.md session 011, "Quote melodies by phrase, not by bar" [R].
- **melody.general.R13** [judge] In `vocal_ready` mode the guide melody is singable as written: inside the brief's voice range, with a rest before each phrase long enough for a breath, and without runs faster than the genre config allows for a voice. In `instrument` mode this goal does not apply. *Source:* V2 sections 9 and 12 [R]; voice/GENERAL.md [R].
- **melody.general.R14** [guide] Simple beats complex. If the motif cannot be remembered after two hearings of the block render, it is too long. *Source:* CRAFT.md 4 [R].
- **melody.general.R15** [guide] Contour first: draw the phrase's shape (arch, descent, climb), then choose the notes. Keep the overall contour ordinary and put the unusual thing in one interval or one rhythm. *Source:* Huron 1996 [B]; Jakubowski et al. 2017 [V].
- **melody.general.R16** [guide] Rhythm is half of a melody. Vary note lengths; let long notes land on the notes that matter; start some phrases off the downbeat. *Source:* [B: Perricone 2000].
- **melody.general.R17** [guide] Teach the listener the motif, then change one note where the track turns. An unanswered gesture only lands if it has been answered before. *Source:* LESSONS.md sessions 007, 015 [R]; Cheung et al. 2019 via PRODUCTION.md 4 [R].
- **melody.general.R18** [guide] A subject can live in the line itself: two motifs approaching one note from opposite sides, a hook that loses notes each pass. Look for the shape that already is the brief's subject. *Source:* LESSONS.md sessions 010, 012, 013 [R].
- **melody.general.R19** [guide] Leave the lead's register to the lead: write the theme where the palette says the instrument speaks best, and tell Parts which octave to keep clear. *Source:* [I]; PRODUCTION.md 2, "arrangement first" [R].

## Rule room

**Fixed 25% / free 75%.** First value; evidence: tested.

The fixed share is bounds only: range, run and phrase-gap limits (R1, R5), the peak's placement (R9), a repetition scheme where the genre has one. The line itself (pitches, rhythm, motif, where it rests) is never fixed, except a given tune (R7), which a genre or brief states as 100%.

In the control all four runs held every melodic bound at no visible cost, and the free line carried the largest measured differences between them: the lead sounded 95% of the time in the weakest run and 68-77% in the others. R5 is the floor that case needs. A genre config states its own value; one above this needs a reason line. Derivation and limits: [control-run1-analysis.md](../v2/control-run1-analysis.md), section 7.

## Common failures

- **A run of notes with no phrase**: no rests, no cadence notes, nothing a listener can sing back.
- **New material every bar.** Variety mistaken for invention; no motif survives to become a theme.
- **Scale exercises**: stepwise motion with no rhythm of its own and no leap.
- **The peak used up**: the top note on every phrase.
- **A given tune retyped by hand** and wrong (session 021), or quoted by bar and cut mid-word (session 011).
- **Performance written into the melody**: timing offsets and velocities in this layer, which the Performance step then cannot own.
- **A line outside the instrument's range** or in its weak register.

## Ledger block

- **Decisions:** the motif, in note names with its rhythm; the phrase plan; the high point and where it is; the planned surprise, if any.
- **Locked:** the theme's pitches and note values; a given tune, absolutely. Performance may ornament around these notes and move them in time inside its own layer; it may not replace them. A line that proves unplayable or leaves no breath is queued back here (Performance to Melody: producer-workflow.md 4).
- **Open items:** the octave Parts should keep clear; phrases where Performance is expected to add a pickup, a bend or a breath.
- **Render and readout:** a plain render of the line over block chords; range, interval profile, chord fit, motif recurrence.

## Views (V2 6.1)

- **Piano roll over the chords:** the line against the chart, chord tones marked.
- **Contour:** pitch against time per phrase, phrases overlaid.
- **Range:** the line's range inside the instrument's playable and best ranges.

## Checks needed

| Check id | What it measures | Default | Threshold source | Rules |
|---|---|---|---|---|
| `melody.range` | lowest and highest note against the lead's pool range; total span in semitones | inside the range; span at most 19; error and warn | pool definitions; span hand-tuned | R1 |
| `melody.interval_profile` | histogram of successive intervals: share of 0-2 semitones; share above 12 | at least 50%; at most 3%; warn | sourced tendency, hand-tuned values | R2 |
| `melody.leap_recovery` | of leaps of 7 semitones or more landing in the outer third of the range, the share followed within two notes by motion toward the median pitch | at least 70%; warn | von Hippel & Huron; value hand-tuned | R3 |
| `melody.chord_fit` | share of strong-beat notes that are chord tones or allowed tensions | at least 70%; warn | hand-tuned | R4 |
| `melody.phrase_rests` | longest run of notes without a rest of the minimum length, in bars | at most 8 bars; rest at least one quarter note; error | hand-tuned (the v1 "runs of notes" check) | R5 |
| `melody.motif_recurrence` | share of the theme's 4-note cells that occur at least twice (the `coherence` cell measure, applied inside the theme) | at least 40%; warn | hand-tuned | R6 |
| `melody.given_intact` | note-for-note equality with the parsed source after declared transposition and re-timing | 100%; error | LESSONS.md session 021 | R7 |
| `melody.notes_only` | the layer has no non-default velocities, offsets, articulation or ornament fields | error | V2 2.1 | R8 |
| `melody.climax` | count and position of the highest pitch per theme statement | at most 2; after the first 25%; warn | hand-tuned | R9 |

## Sources

- [V] P. von Hippel, D. Huron (2000), Why do skips precede reversals? The effect of tessitura on melodic structure, *Music Perception* 18(1): 59-85 (finding confirmed through summaries found this session, including von Hippel's "Expectations as learned heuristics" and course notes by D. Shanahan; the paper itself was not opened).
- [V] K. Jakubowski, S. Finkel, L. Stewart, D. Müllensiefen (2017), Dissecting an earworm: melodic features and song popularity predict involuntary musical imagery, *Psychology of Aesthetics, Creativity, and the Arts* 11(2): 122-135 (abstract).
- [B] D. Huron (2006), *Sweet Anticipation*, MIT Press (melodic expectations: pitch proximity, post-skip reversal, step declination, the arch); D. Huron (1996), The melodic arch in Western folksongs, *Computing in Musicology* 10: 3-23.
- [B] P. Vos, J. Troost (1989), Ascending and descending melodic intervals: statistical findings and their perceptual relevance, *Music Perception* 6(4): 383-396.
- [B] J. Perricone (2000), *Melody in Songwriting*, Berklee Press; W. Caplin (1998), *Classical Form* (sentence and period); M. Levine (1995), *The Jazz Theory Book*; S. Adler, *The Study of Orchestration* (ranges).
- [R] docs/CRAFT.md 4; docs/PRODUCTION.md 4, 4b; docs/LESSONS.md sessions 007, 010, 011, 012, 013, 015, 021; docs/v2/producer-workflow.md 4-6; docs/V2.md 2.1, 9, 12.
