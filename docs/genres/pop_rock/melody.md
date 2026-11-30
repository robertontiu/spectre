# Pop rock: Melody (genre config)

Adds to [docs/steps/melody.md](../../steps/melody.md). Runs inside the Song merge. Evidence: [reference.md](reference.md) "The 'vocal' role (instrumental)", "Guitars" (lead lines), "Mixing the voice" (syllables).

## The line here

The **sung melody**, whoever plays it. "Write it like a singer would: phrases with breaths (rests), a verse in a narrow low range, a chorus that climbs a third to a fifth higher with long notes at phrase ends, and one held peak note in the last chorus" [R: reference.md "The 'vocal' role"]. The layer may also hold an instrumental hook (a guitar riff or figure that identifies the song). Lead lines that answer between phrases are Parts.

## Rules

- **melody.pop_rock.R1** [tool] The verse theme's range is at most 9 semitones and the whole sung melody's at most 16 (a tenth), inside the lead instrument's range and, in `vocal_ready` and `voice` modes, the brief's voice range. *Check:* `melody.range`. *Source:* "a verse in a narrow low range" [R: reference.md]; the numbers are hand-tuned from a singer's comfortable range [I].
- **melody.pop_rock.R2** [tool] Phrases breathe: no stretch of notes longer than 4 bars without a rest of at least a quarter note. *Check:* `melody.phrase_rests`, 4 bars. *Source:* "phrases with breaths (rests)" [R: reference.md]; 4 bars hand-tuned.
- **melody.pop_rock.R3** [tool] The highest note of the whole melody occurs in a chorus, and its longest statement (at least 2 beats) is in the last chorus's variant. *Check:* `melody.climax`, configured: section kind `chorus`; held at least 2 beats in the final variant. *Source:* "one held peak note in the last chorus" [R: reference.md]; warn.
- **melody.pop_rock.R4** [tool] In `voice` mode syllables are not too fast for words: no run of more than 4 syllables on 8th notes or shorter at tempos above 120. *Check:* `melody.syllable_rate`. *Source:* words lost in session 009 were "short syllables on 8th notes with soft consonants: that is a writing and note-length problem" [R: reference.md "Mixing the voice"]; the count is hand-tuned; warn.
- **melody.pop_rock.R5** [judge] The chorus melody has a hook a listener can name: the ledger gives the hook's notes and rhythm; it is stated at least twice inside one chorus; and the verse does not use it. *Source:* melody.general.R10 [R]; song.general.R8 [R]; the withholding in the verse is [I].
- **melody.pop_rock.R6** [guide] If the song has a rhythmic cell (a 3-cycle against 4), let the hook's rhythm carry it too. *Source:* [R: LESSONS.md session 009].
- **melody.pop_rock.R7** [guide] Verses speak, choruses sing: more notes and shorter values in the verse, fewer and longer in the chorus. *Source:* [R: reference.md "The 'vocal' role"]; [B: Perricone].
- **melody.pop_rock.R8** [guide] Write for the instrument that will sing it: a guitar lead cannot bend or slide in the engine today, so do not write a line that depends on bends; a piano cannot sustain a 2-bar peak. *Source:* [R: reference.md I 2; "What session 008 learned"].

## Rule room

**Fixed 25% / free 75%**, as shared (tested there). First value; derivation: [control-run1-analysis.md](../../v2/control-run1-analysis.md).

## Shared rules, configured

| Rule | Value here | Source |
|---|---|---|
| melody.general.R1 | span 16; verse 9 (R1) | hand-tuned |
| melody.general.R5 | 4 bars (R2) | hand-tuned |
| melody.general.R9 | see R3 | reference.md |
| melody.general.R13 | `vocal_ready`: the guide is the sung melody; a breath rest of at least a quarter note before each phrase | reference.md; voice/GENERAL.md |

## Checks needed

| Check id | What it measures | Default here | Threshold source | Rules |
|---|---|---|---|---|
| `melody.range` | verse theme span; total span | at most 9; at most 16; warn | hand-tuned | R1 |
| `melody.phrase_rests` | longest run without a quarter rest | 4 bars; error | hand-tuned | R2 |
| `melody.climax` | where the highest note sits and how long it is held in the last chorus variant | in a chorus; at least 2 beats; warn | reference.md | R3 |
| `melody.syllable_rate` (new; `voice` mode) | longest run of syllables on 8ths or shorter above 120 bpm | at most 4; warn | session 009 via reference.md; hand-tuned | R4 |
| other `melody.*` checks | as shared | shared | shared | melody.general |
