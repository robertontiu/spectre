# Pop rock: Performance (genre config)

Adds to [docs/steps/performance.md](../../steps/performance.md). The lead **sings** the melody on its instrument; then the exposed band lines. Evidence: [reference.md](reference.md) "The 'vocal' role (instrumental)", "Guitars" (lead lines), "What session 008 learned", "Mixing the voice", I 2. The singing vocabulary below was written in v1 for the wordless `vox`; here it is applied to an instrument lead, which is this config's transfer [I].

## What is performed

- **The lead:** phrases with breaths; the verse close and narrow, the chorus opened up; scoops into notes and glides between them where the instrument can; vibrato that blooms late on held notes; one held peak in the last chorus.
- **A second voice** that doubles or answers the lead in the last chorus (a singing lead guitar, an octave line).
- **Exposed band lines:** the clean guitar figure of the intro or verse, a piano alone, a bass walk-up.
- Not here: the kit's feel (Groove); the band's notes (Parts).

## Rules

- **performance.pop_rock.R1** [tool] The lead breathes like a singer on any instrument: no continuous sound longer than 8 s without a gap of at least 250 ms. *Check:* `performance.breath`, applied to the lead whatever its instrument. *Source:* "phrases with breaths (rests)" [R: reference.md "The 'vocal' role"]; 8 s is hand-tuned under the shared 10 s.
- **performance.pop_rock.R2** [tool] Held notes bloom: on lead notes longer than 600 ms, vibrato (where used) starts after at least a third of the note, and at least 60% of such notes carry a level curve or delayed vibrato. *Check:* `performance.long_note_motion`, with the onset condition. *Source:* "vibrato that blooms late" [R: reference.md "The 'vocal' role"]; vibrato rate 4.5-7 Hz [R: steps/performance.md (Prame)]; the third is hand-tuned.
- **performance.pop_rock.R3** [tool] The chorus is sung out: the lead's loudness in choruses exceeds its loudness in verses by at least 2 LU, and its span across the track is at least 5 LU. *Check:* `performance.loudness_span`, with section pairs. *Source:* the verse low and close, the chorus climbing with long notes [R: reference.md "The 'vocal' role"]; quiet verse, loud chorus [R: "Song form"]; values hand-tuned.
- **performance.pop_rock.R4** [tool] The lead's time feel is declared per section and inside the band's: mean placement -10 to +30 ms, and where a section is declared `behind` it is +20 to +30 ms. *Check:* `performance.timing_feel`. *Source:* "Playing a section 20-30 ms behind the beat reads as weight; playing on top reads as momentum" [R: reference.md "What session 008 learned"; LESSONS.md "Time feel as dramaturgy (008)"]; the outer bounds are hand-tuned.
- **performance.pop_rock.R5** [judge] The last chorus is performed as the peak: the held peak note is the lead's loudest and longest, and the ledger names what the lead does there that it did not do before (the peak held, an octave up, a second voice answering). *Source:* "one held peak note in the last chorus"; "a singing lead guitar that doubles or answers it in the last chorus" [R: reference.md "The 'vocal' role"]; performance.general.R24 [R].
- **performance.pop_rock.R6** [judge] Verse and chorus differ in how they are played, not only in notes: the ledger states the verse's manner and the chorus's (attack, legato, vibrato, placement), and the layer shows at least two dimensions differing. *Source:* "formant 'oo' in verses opening to 'ah' in choruses" (the vowel transfer to tone is [I]) [R: reference.md "The 'vocal' role"].
- **performance.pop_rock.R7** [guide] Scoop into the notes that matter and glide between close ones. A bank guitar (any tonal bank instrument) plays them on its own note through the pitch wheel: write `"art": ["scoop"]` in `articulate` (or `bend`, `fall`, `doit`, `vib`, a grace `g-2`; a note token's `/scoop` in the pattern does the same), and use a `"<pattern>@<section>"` key to play a reused line differently in one section (MANUAL.md "Articulations", the performance layer); no overlay pattern of two picked notes is needed. The wheel is per track, so a chord bends whole, and there is no fret or slide noise; the engine's own `eguitar` synth has no bends (reference.md I 2), so on it use grace notes or a gliding synth lead under the line. *Source:* [R: reference.md "The 'vocal' role"; I 2]; engine since 2026-12-01 (029-clockwork's scoops were written as two-note overlays for want of this text).
- **performance.pop_rock.R8** [guide] Time feel is dramaturgy: put the heavy world behind the beat and the living world on top, and let the lead cross over when the song does. *Source:* [R: LESSONS.md session 008].
- **performance.pop_rock.R9** [guide] The exposed clean guitar wants uneven arpeggio velocities and a strum that is not simultaneous; the bass walk-up leans into the downbeat. *Source:* [I]; steps/performance.md [R].

## Lead modes

- `vocal_ready`: no lead; the guide melody is exported; exposed band lines are performed. performance.general.R10 applies.
- `voice`: the voice replaces the instrument lead; [docs/voice/](../../voice/) plugs in; reference.md "Mixing the voice" holds the chain and the measured levels. Words: keep syllable rates singable ([melody.md](melody.md) R4); expect 50-60% of words on a dense guitar chorus at best.

## Rule room

**Fixed 25% / free 75%**, as shared (tested there). First value; derivation: [control-run1-analysis.md](../../v2/control-run1-analysis.md).

## Shared rules, configured

| Rule | Value here | Source |
|---|---|---|
| performance.general.R4 | applies to every lead (R1), 8 s | reference.md |
| performance.general.R6 | ornaments (scoops, glides, grace notes) on 0-20% of lead notes; at most 2 in a row | hand-tuned |
| performance.general.R7 | see R3 | hand-tuned |
| performance.general.R9, R16 | apply only to a declared guitar solo ("guitar solos are wanted again": reference.md A, G 6); chord fit at least 70% | reference.md; hand-tuned |

## Checks needed

| Check id | What it measures | Default here | Threshold source | Rules |
|---|---|---|---|---|
| `performance.breath` | longest continuous lead sound; gap | at most 8 s; at least 250 ms; error | reference.md; hand-tuned | R1 |
| `performance.long_note_motion` | share of long notes with motion; vibrato onset; rate | at least 60%; onset after a third; 4.5-7 Hz; warn | reference.md; Prame; hand-tuned | R2 |
| `performance.loudness_span` | lead: chorus minus verse; overall span | at least 2 LU; at least 5 LU; warn | hand-tuned | R3 |
| `performance.timing_feel` | lead placement per section | -10 to +30 ms; `behind` sections +20 to +30; SD and structure as shared; warn | LESSONS.md 008; hand-tuned | R4 |
| `performance.velocity_shape`, `performance.articulation_variety`, `performance.ornament_density`, `performance.melody_intact`, `melody.chord_fit` (solo), `performance.vocal_ready` | as shared | shared | shared | performance.general |
