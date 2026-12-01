# Pop rock: Melody (genre config)

Adds to [docs/steps/melody.md](../../steps/melody.md). Runs inside the Song merge. Source ids resolve in the genre's README.

## The line here

The **sung melody**, whoever plays it. Write it like a singer would: phrases with breaths (rests), a verse in a narrow low range, a chorus that climbs a third to a fifth higher with long notes at phrase ends, and one held peak note in the last chorus. The layer may also hold an instrumental hook (a guitar riff or figure that identifies the song). Lead lines that answer between phrases (melodic hooks between the phrases, octave doubling for size, unisons at phrase ends, harmonies sparingly) are Parts.

## Rules

- **melody.pop_rock.R1** [tool] The verse theme's range is at most 9 semitones and the whole sung melody's at most 16 (a tenth), inside the lead instrument's range and, in `vocal_ready` mode, the brief's voice range. *Check:* `melody.range`. *Source:* a verse in a narrow low range (craft); the numbers are hand-tuned from a singer's comfortable range [I].
- **melody.pop_rock.R2** [tool] Phrases breathe: no stretch of notes longer than 4 bars without a rest of at least a quarter note. *Check:* `melody.phrase_rests`, 4 bars. *Source:* craft; 4 bars hand-tuned.
- **melody.pop_rock.R3** [tool] The highest note of the whole melody occurs in a chorus, and its longest statement (at least 2 beats) is in the last chorus's variant. *Check:* `melody.climax`, configured: section kind `chorus`; held at least 2 beats in the final variant. *Source:* one held peak note in the last chorus (craft); warn.
- **melody.pop_rock.R4** [tool] (retired 2026-12-01: voice work dropped, Spectre makes instrumentals only) Was: In `voice` mode syllables are not too fast for words: no run of more than 4 syllables on 8th notes or shorter at tempos above 120.
- **melody.pop_rock.R5** [judge] The chorus melody has a hook a listener can name: the ledger gives the hook's notes and rhythm; it is stated at least twice inside one chorus; and the verse does not use it. *Source:* melody.general.R10; song.general.R8; the withholding in the verse is [I].
- **melody.pop_rock.R6** [guide] If the song has a rhythmic cell (a 3-cycle against 4), let the hook's rhythm carry it too. *Source:* [M M4].
- **melody.pop_rock.R7** [guide] Verses speak, choruses sing: more notes and shorter values in the verse, fewer and longer in the chorus. *Source:* craft; [B] (the shared melody doc's songwriting source).
- **melody.pop_rock.R8** [guide] Write for the instrument that will sing it: a piano cannot sustain a 2-bar peak; the engine's own `eguitar` synth cannot bend or slide (a bank guitar can, through the pitch wheel: performance.md R7), so on `eguitar` do not write a line that depends on bends. A wordless `vox`-like lead gets buried behind distorted guitars; a lead guitar or piano carries the melody better. *Source:* [M M3].

## Rule room

**Fixed 25% / free 75%**, as shared (tested there).

## Shared rules, configured

| Rule | Value here | Source |
|---|---|---|
| melody.general.R1 | span 16; verse 9 (R1) | hand-tuned |
| melody.general.R5 | 4 bars (R2) | hand-tuned |
| melody.general.R9 | see R3 | craft |
| melody.general.R13 | `vocal_ready`: the guide is the sung melody; a breath rest of at least a quarter note before each phrase | craft; hand-tuned |

## Checks needed

| Check id | What it measures | Default here | Threshold source | Rules |
|---|---|---|---|---|
| `melody.range` | verse theme span; total span | at most 9; at most 16; warn | hand-tuned | R1 |
| `melody.phrase_rests` | longest run without a quarter rest | 4 bars; error | hand-tuned | R2 |
| `melody.climax` | where the highest note sits and how long it is held in the last chorus variant | in a chorus; at least 2 beats; warn | craft | R3 |
| other `melody.*` checks | as shared | shared | shared | melody.general |
