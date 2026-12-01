# caroling_crooner: Melody

Genre config for [docs/steps/melody.md](../../steps/melody.md). Read that doc whole first. Here Melody is the other half of the merged **Song** step ([song.md](song.md)).

## Three kinds of tune

| `tune` (brief) | What the melody layer holds | Fixed |
|---|---|---|
| `original` (default) | a new song in the idiom: a 32-bar chorus with a title phrase, written with its changes | bounds only |
| `given` | a public-domain carol, parsed from a verified source and never retyped; or a tune the owner supplies | 100% |
| `quote` | an original song with one quoted phrase of a verified carol | the quoted phrase 100% |

**What may be given.** Most of the crooner Christmas standards are in copyright and are not covered: ORCHESTRATION.md standing rule 13 allows a quoted or covered piece only when the owner supplies it. A carol must be public domain as melody and words (published before 1929; later arrangements, harmonizations and translations are not), and only two are verified note for note in this repository [R S58]. Any other carol needs the same verification first (two independent public-domain scores, a third machine-readable source, an engine render pitch-tracked, a phrase table); that is research work, so the step writes an original tune and reports the need [R S58].

**The two verified carols** are blocks in `examples/caroling/check/melodies.py`: parse them, never retype them [R S58].
- **CAROL** ("It Came Upon the Midnight Clear", Willis 1850): B♭ major, 6/8, 16 bars + upbeat (`carol_pickup`, `carol`); form A A' B A'; range D4-D5. Eight lines, each starting on an eighth-note upbeat; a quoted phrase runs from its own upbeat to its last note. Line boundaries in steps of `carol`: 1 = pickup + 0-21, 2 = 22-45, 3 = 46-69, 4 = 70-93, 5 = 94-117, 6 = 118-141, 7 = 142-165, 8 = 166-191.
- **THE FIRST NOWELL** (traditional, Sandys 1833): D major, 3/4, 24 bars + upbeat (`nowell_pickup`, `nowell`); a verse of two identical 8-bar halves and an 8-bar chorus; range D4-D5. Phrases in steps of `nowell`: v1 = pickup + 0-43, v2 44-91, v3 92-139, v4 140-187; the four "Nowell" calls 188-199, 200-211, 212-223, 224-239; the last line 240-287.
- **The grid:** a three-beat carol bar is 12 steps (4 carol bars = 3 engine bars); in 6/8 an eighth is 2 steps and the bpm counts quarters; in 3/4 a quarter is 4 steps. Re-timing a quoted phrase into this genre's 4/4 is an arrangement and is declared in the ledger [I].

## What the idiom asks of a tune

- **Singable, even when an instrument plays it.** Christmas songs share "a major key, an accessible pitch range and a moderate tempo", "making them both easier to sing and easier on the ear" [V S3]. The line moves mostly by step, in quarter and half notes, with the title phrase on long notes.
- **It leaves room.** The orchestra answers in the tune's rests ([parts.md](parts.md)): a tune with no rests leaves the arranger nothing to do. One rest of a beat or more in every four bars, and the lead sounding for at most 85% of a statement.
- **The bridge is other material**: another rhythm or register, usually where the highest note is [R S59].
- **Range.** For an instrument lead, the pool or engine range of the instrument less a major second at the top, and a span of at most 17 semitones (an octave and a fourth) [hand-tuned; "accessible pitch range" is the source's phrase, the number is not sourced]. For `vocal_ready` the brief names the voice: a baritone guide lies in A2-E4, a female guide in A3-D5 [R S60].

## Rules

- **melody.caroling_crooner.R1** [tool] The tune lies inside the lead's writing range (the instrument's range less a major second at the top; the brief's voice range in `vocal_ready`), with a span of at most 17 semitones. *Check:* `melody.range`. *Source:* [V S3]; the margin and the span are hand-tuned.
- **melody.caroling_crooner.R2** [tool] The tune has a rest of at least one beat in every 4-bar phrase. A given tune is exempt. *Check:* `melody.phrase_rests`. *Source:* breath; the fills need the rests ([parts.md](parts.md)) [I]; the length is hand-tuned.
- **melody.caroling_crooner.R3** [tool] The tune leaves space: over each section of the chorus the lead sounds for at most 85% of the time. A given tune is exempt. *Check:* `melody.sounding_share`. *Source:* [R S59]; untested here, so the check warns.
- **melody.caroling_crooner.R4** [tool] No run of more than 8 consecutive eighth notes. *Check:* `melody.eighth_run`. *Source:* seeded from the swing combo [R]; hand-tuned.
- **melody.caroling_crooner.R5** [tool] In a chorus form with repeated sections, each repeat shares the first statement's onset rhythm over at least three quarters of its bars. *Check:* `melody.section_rhythm_match`. *Source:* [V S20]; the share is hand-tuned, so the check warns.
- **melody.caroling_crooner.R6** [judge] The tune's sections map onto the chorus form of the harmony layer: every section of the form has its melody, repeats restate the same material (a changed ending is allowed), and the bridge is other material. *Source:* [V S20]
- **melody.caroling_crooner.R7** [judge] The tune is the session's own unless the brief says `tune: given` or `quote`; a given or quoted tune is a carol verified in the repository or a file the owner supplied, and the ledger names which. *Source:* [R S13]; [R S14]
- **melody.caroling_crooner.R8** [guide] Put the title phrase on the longest notes and on the first or the last bars of the A section; everything else leads to it. *Source:* song.general.R4; [I].
- **melody.caroling_crooner.R9** [guide] Call and answer inside the tune: a phrase, then a shorter one, then a rest the orchestra can use. *Source:* [R S61]
- **melody.caroling_crooner.R10** [guide] Let a held note say more than a run. *Source:* [R S62]

## Rule room

**Fixed 25% / free 75%** for an original tune (the shared value). Fixed: bounds only (range, span, rests and sounding share, run length, the repetition scheme). Free: the line.

**Fixed 100%** for a given tune. Reason: the notes are the parsed file's (melody.general.R7).

## Shared rules, configured

| Rule | This genre's value | Source |
|---|---|---|
| melody.general.R1 | the writing range of R1; span at most 17 semitones | above |
| melody.general.R5 | longest run without a rest: 4 bars; the rest at least one beat | R2 above |
| melody.general.R9 | highest pitch at most 2 times per chorus, in the bridge or the last third | seeded from the swing combo; hand-tuned |
| melody.general.R13 | the guide's range in `vocal_ready`: the voice the brief names (default a baritone, A2-E4) | [R S60]|

## Ledger block, additions

- **Decisions:** the kind of tune and, if given or quoted, its source file; the title phrase and its bars; where the top note is; the rests left for the orchestra.
- **Locked:** the tune's pitches and rhythm. Performance may bend it only in statements the form marks `paraphrase`.
- **Open items:** the octave Parts must keep clear; phrases a singer could not breathe (`vocal_ready`).

## Checks needed

| Check id | What it measures | Value here | Threshold source | Rules |
|---|---|---|---|---|
| `melody.range` | the tune against the lead's writing range; its span | the instrument's or the voice's range; span 17; error | hand-tuned | R1 |
| `melody.phrase_rests` | the longest stretch without a rest of one beat | at most 4 bars; error | hand-tuned | R2 |
| `melody.sounding_share` | the lead's sounding time over section time | at most 0.85; warn | [R S63]| R3 |
| `melody.eighth_run` | the longest run of consecutive eighth notes | at most 8; error | hand-tuned | R4 |
| `melody.section_rhythm_match` | per repeated section, bars whose onset pattern equals the first statement's | at least 75%; warn | hand-tuned | R5 |
| `melody.chord_fit`, `melody.interval_profile`, `melody.leap_recovery`, `melody.motif_recurrence`, `melody.given_intact`, `melody.notes_only`, `melody.climax` | as shared | shared defaults | shared | shared R2-R4, R6-R9 |
