# Caroling: Melody (genre config)

Adds to [docs/steps/melody.md](../../steps/melody.md). **The first musical step here: it locks tempo and key.** The tunes, their notes, phrase tables and verification: [reference/carols.md](reference/carols.md).

## Three cases

1. **A given carol.** Only the two verified melodies may be quoted as they stand: CAROL ("It Came Upon the Midnight Clear", Willis 1850) and THE FIRST NOWELL (Sandys 1833, as in Stainer 1871). The notes are **parsed** from `examples/caroling/check/melodies.py`, never retyped, and no later step changes them.
2. **An original tune in the idiom.** The producer writes it.
3. **An original tune with a quoted phrase** of a verified carol, cut at the phrase's own boundaries (the tables in carols.md say where each phrase starts and ends, pickup included).

Any other carol of the public-domain list needs the same verification first (two independent public-domain scores, a third machine-readable source, an engine render pitch-tracked, a phrase table) [R: carols.md]. That is research work, not this step's: the step reports the need as an open item and writes an original tune.

## The idiom of a carol tune (for cases 2 and 3)

- Diatonic major; a minor-mode carol is the exception. The words' rhythm; triple and compound metres sway; **no syncopation**; phrases start on upbeats and end on long notes [R: tradition.md "Harmony, rhythm, form"].
- The verse is the unit: four or eight phrases of two or four carol bars, often AA'BA' or two equal halves and a refrain [R: carols.md, the two forms].
- Range about an octave: both verified tunes span D4-D5, and the hymnals sit melodies between about D4 and E5 for untrained singers [R: strands-and-masters.md, Configuration, Keys]. On an instrument lead the octave may move, the span stays.
- **The grid:** a carol bar of three beats is 12 steps (four carol bars = three engine bars); in 6/8 an eighth is 2 steps and the engine bpm counts quarters; a tune has a one-bar pickup pattern and a body whose step 0 is the first downbeat. Count phrases in steps [R: carols.md "The grid"].

## Shared rules, configured

| Rule | Value here | Source |
|---|---|---|
| melody.general.R1, span | at most 14 semitones (an octave and a tone) | the verified tunes span 12; hymnal range D4-E5 is 14 [R]; hand-tuned as a limit |
| melody.general.R1, `vocal_ready` and `voice` | the line lies in D4-E5 (untrained singers), or A3-D5 for an svs voice (sweet spot F♯4-B4) | [R: strands-and-masters.md Keys; voice-mode.md "Range"] |
| melody.general.R7 | the source is `examples/caroling/check/melodies.py`; the allowed re-timing is the 12-step grid; transposition by the track's `transpose` | [R: carols.md] |
| melody.general.R12 | phrase boundaries are the rows of the phrase tables in carols.md | [R] |

## Rules

- **melody.caroling.R1** [tool] The step's ledger block locks tempo and key (it is the workflow's first musical step). *Check:* `ledger.tempo_key_lock`. *Source:* V2 2.1 [R]; [workflow.md](workflow.md).
- **melody.caroling.R2** [tool] A melody declared `given` (in whole or as a quoted phrase) names a carol on the verified list, and the quoted notes equal the parsed source. *Checks:* `melody.given_source_verified` (new), `melody.given_intact`. *Source:* "Only the two carols under 'Verified melodies' may be quoted as they stand" [R: carols.md]; LESSONS.md 021 [R].
- **melody.caroling.R3** [tool] An original tune has no syncopation: no note starts off the beat and is held across the next beat (ties inside a melisma written as slurred pairs are exempt). *Check:* `melody.syncopation` (new). *Source:* "no syncopation" [R: tradition.md]; the exemption is hand-tuned.
- **melody.caroling.R4** [judge] An original tune is a strophic verse: the ledger gives its phrase plan (four or eight phrases of two or four carol bars, with or without a refrain), each phrase starts on an upbeat or a downbeat and ends on a note at least a beat long, and at least one phrase returns (the same or varied) inside the verse. *Source:* [R: tradition.md "Harmony, rhythm, form"; carols.md, the forms of CAROL and THE FIRST NOWELL].
- **melody.caroling.R5** [judge] Nothing in the melody layer comes from a carol that is not on the verified list or from a tune first published in 1929 or later: the ledger names the source of every quoted phrase, and an original tune is stated to be original. *Source:* the public-domain rule [R: carols.md]. (The reviewer checks the statement and its consistency with the layer; it cannot recognise an unnamed quotation.)
- **melody.caroling.R6** [guide] Where the two verified sources disagree, the layer follows the block in `melodies.py` (CAROL's second note is C5, two sources against one). *Source:* [R: carols.md "The one disagreement"].
- **melody.caroling.R7** [guide] Look for the phrase whose shape is the subject. CAROL's line 5 falls an octave onto a note another part can hold; the four "Nowell" calls each stand alone and can be a call at the door. *Source:* [R: LESSONS.md, 012; carols.md].
- **melody.caroling.R8** [guide] An original tune should be singable by untrained people even when an instrument plays it: steps and thirds, one climb, the top note late. *Source:* [I] from the hymnal range and the two verified tunes.
- **melody.caroling.R9** [guide] Choose the key for the lead instrument's best register and the ensemble's ranges (brass sits well in flat keys: CAROL's hymnal keys are B♭, A♭, A, G), and say so in the ledger. *Source:* hymnal keys [R: strands-and-masters.md Keys]; the brass remark is [I].

## Rule room

**Fixed 25% / free 75%** for an original tune, as shared (tested). Fixed: the tempo and key lock, no syncopation, a strophic phrase plan, a named source for every quoted phrase. Free: the tune itself, its contour, its rhythm, where its top note falls. **Fixed 100%** for a given carol (and for a quoted phrase, within that phrase). Reason for the higher value: the notes are parsed from the verified source and no step changes them (melody.caroling.R2, melody.general.R7). First value; derivation of the shared values: [control-run1-analysis.md](../../v2/control-run1-analysis.md).

## Shared rules, overridden

- melody.general.R5 (phrase rests): off for a given tune; for an original tune the minimum rest is zero and the limit is one verse. Reason: carol lines follow each other without written rests (CAROL runs 16 bars from upbeat to last note); the breath is made in Performance by shortening the phrase-final note. Replaced by performance.caroling.R1. Source: [R: carols.md, the note strings].
- melody.general.R9 (climax): off for a given tune. Reason: a traditional tune is fixed, and CAROL's highest note falls on its first downbeat and returns in every A line. Source: [R: carols.md].
- melody.general.R6, melody.general.R10 (motif recurrence): for a given tune the motif is the tune's own (the ledger names it); no threshold is applied to it. Reason: the tune cannot be changed to meet one.
- melody.general.R2, melody.general.R3: `warn` only for a given tune, for the same reason.

## Checks needed

| Check id | What it measures | Default here | Threshold source | Rules |
|---|---|---|---|---|
| `ledger.tempo_key_lock` | tempo and key first locked in this step's block | error | V2 2.1 | R1 |
| `melody.given_source_verified` (new) | the declared source id of a given tune or quoted phrase is on the genre's verified list (CAROL, THE FIRST NOWELL) | error | reference/carols.md | R2 |
| `melody.given_intact` | quoted notes against `melodies.py` after `transpose` and the 12-step grid | 100%; error | LESSONS.md 021 | R2 |
| `melody.syncopation` (new) | notes starting off the beat and sounding across the next beat, in an original tune | none; warn | hand-tuned | R3 |
| `melody.range` | span; the vocal ranges in `vocal_ready` and `voice` | span at most 14; error and warn | hand-tuned; voice docs | melody.general.R1 |
| `melody.phrase_rests`, `melody.climax` | off for a given tune | off | this config | overrides |
| `melody.chord_fit`, `melody.notes_only`, `melody.interval_profile`, `melody.leap_recovery`, `melody.motif_recurrence` | as shared (warn only for a given tune) | shared | shared | melody.general |

## Sources

[R] reference/carols.md; reference/tradition.md; reference/strands-and-masters.md; reference/voice-mode.md; docs/LESSONS.md (012, 021).
