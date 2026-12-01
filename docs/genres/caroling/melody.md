# Caroling: Melody (genre config)

Adds to [docs/steps/melody.md](../../steps/melody.md). **The first musical step here: it locks tempo and key.** The verified tunes, their phrase tables and the public-domain list are below.

## Three cases

1. **A given carol.** Only the two verified melodies may be quoted as they stand: CAROL ("It Came Upon the Midnight Clear", Willis 1850) and THE FIRST NOWELL (Sandys 1833, as in Stainer 1871). The notes are **parsed** from `examples/caroling/check/melodies.py`, never retyped, and no later step changes them.
2. **An original tune in the idiom.** The producer writes it.
3. **An original tune with a quoted phrase** of a verified carol, cut at the phrase's own boundaries [R S44].

Any other carol of the public-domain list needs the same verification first (two independent public-domain scores, a third machine-readable source, an engine render pitch-tracked, a phrase table) [R S4]. That is research work, not this step's: the step reports the need as an open item and writes an original tune.

## The verified tunes

Both are in `examples/caroling/check/melodies.py`: read from two independent public-domain scores, compared note by note with a third machine-readable source, rendered by the engine and pitch-tracked [R S4]. Parse the blocks; never retype them.

**The grid.** A carol bar of three beats is **12 steps** (4 carol bars = 3 engine bars). CAROL is in 6/8: an eighth is 2 steps and the engine bpm counts the carol's quarter notes (dotted quarter = bpm / 1.5; 84 bpm = dotted quarter 56). THE FIRST NOWELL is in 3/4: a quarter is 4 steps, bpm = quarter notes. Each tune has a one-bar pickup pattern (the upbeat at the end of that bar) and a body pattern whose step 0 is the first downbeat; carol bar *n* starts at step 12(*n*-1). Carol barlines fall inside engine bars: count phrases in steps. Change key with the track's `transpose`. Drums and chord stabs that follow the carol's bars need the same 12-step thinking (a 3-engine-bar pattern = 4 carol bars) [R S4].

**CAROL** ("It Came Upon the Midnight Clear", R. S. Willis 1850). B♭ major, 6/8, 16 bars + upbeat; blocks `carol_pickup` (`14:F4:2`) and `carol`. Form A (lines 1-2, ending on the dominant), A' (lines 3-4, ending home), B (lines 5-6: the low D4 and the rising chromatic F♯4-G4 line, ending on F), A' (lines 7-8). Range D4-D5. Lines 1, 3 and 7 share their shape; lines 2, 4 and 8 answer it. The one disagreement between sources is line 1's second note: the block keeps **C5** (two sources against one; lines 3 and 7 have A4 in every source) [R S4].

**Quote by phrase, not by bar.** Every CAROL line begins on an eighth-note upbeat (the last eighth of the previous bar). A phrase runs from its own upbeat to its last note; drop the next line's upbeat [R S4]:

| line | steps of `carol` | ends on | drop |
|---|---|---|---|
| 1 | `carol_pickup` + 0-21 | 18:F4 | 22:F4 |
| 2 | 22-45 | 36:C5:10 | 46 |
| 3 | 46-69 | 66:F4 | 70 |
| 4 | 70-93 | 84:B♭4:10 | 94 |
| 5 | 94-117 | 114:B♭4 | 118 |
| 6 | 118-141 | 132:F4:10 | 142 |
| 7 | 142-165 | 162:F4 | 166 |
| 8 | 166-191 | 180:B♭4:12 | (end) |

**THE FIRST NOWELL** (traditional; Sandys 1833, as in Stainer 1871). D major, 3/4, 24 bars + upbeat; blocks `nowell_pickup` (`12:F#4:2 14:E4:2`) and `nowell`. Verse = two identical 8-bar halves (bars 1-16); chorus 8 bars (bars 17-24) that opens like the verse and ends on the last line. The whole tune circles one four-bar descent (D C♯ B A); range D4-D5 [R S4].

| phrase | steps of `nowell` | ends on | drop |
|---|---|---|---|
| v1 | `nowell_pickup` + 0-43 | 36:A4:8 | 44, 46 |
| v2 | 44-91 | 84:F♯4:8 | 92, 94 |
| v3 | 92-139 | 132:A4:8 | 140, 142 |
| v4 | 140-187 | 180:F♯4:8 | 188, 190 |
| c1 "Nowell" | 188-199 | | |
| c2 "Nowell" | 200-211 | | |
| c3 "Nowell" | 212-223 | | |
| c4 "Nowell" | 224-239 | A4 held, re-struck at 236 | |
| c5 (last line) | 240-287 | 276:F♯4:12 | (end) |

The four "Nowell" calls (c1-c4) each stand alone: a call at the door can be one of them.

## The public-domain list (candidates)

A quoted carol must be public domain as melody **and** words (published before 1929); later arrangements, harmonizations and translations are not (write your own harmony). Candidates, none verified yet [R S4]: Silent Night (Gruber 1818; the sung version differs slightly from Gruber's, verify which), Hark! The Herald Angels Sing (Mendelssohn, adapted), O Come, All Ye Faithful (ADESTE FIDELES), Joy to the World (ANTIOCH), O Little Town of Bethlehem (ST. LOUIS, Redner 1868), We Three Kings (Hopkins 1863), Jingle Bells (Pierpont 1857; the familiar chorus is a later variant, still before 1929), God Rest Ye Merry, Gentlemen (traditional, minor), Good King Wenceslas (TEMPUS ADEST FLORIDUM), Here We Come A-wassailing (the door-to-door song), Deck the Halls (Welsh "Nos Galan"), What Child Is This? ("Greensleeves"), Angels We Have Heard on High (the 1842 tune, **not** a later arrangement), Go Tell It on the Mountain (spiritual, published 1901-1909), Up on the Housetop (Hanby). Dates marked "to confirm" in the sources are confirmed again at verification.

**Not usable:** "We Wish You a Merry Christmas" (its familiar tune is a 1935 arrangement), "Carol of the Bells" (the English words are 1936 and in copyright), and every song from the 1930s on (Rudolph, White Christmas, Winter Wonderland, Let It Snow, The Little Drummer Boy, ...) [R S4].

## The idiom of a carol tune (for cases 2 and 3)

- Diatonic major; a minor-mode carol is the exception. The words' rhythm; triple and compound metres sway; **no syncopation**; phrases start on upbeats and end on long notes [R S2].
- The verse is the unit: four or eight phrases of two or four carol bars, often AA'BA' or two equal halves and a refrain [R S4].
- Range about an octave: both verified tunes span D4-D5, and the hymnals sit melodies between about D4 and E5 for untrained singers [R S1]. On an instrument lead the octave may move, the span stays.
- **The grid:** a carol bar of three beats is 12 steps (four carol bars = three engine bars); in 6/8 an eighth is 2 steps and the engine bpm counts quarters; a tune has a one-bar pickup pattern and a body whose step 0 is the first downbeat. Count phrases in steps [R S4].

## Shared rules, configured

| Rule | Value here | Source |
|---|---|---|
| melody.general.R1, span | at most 14 semitones (an octave and a tone) | the verified tunes span 12; hymnal range D4-E5 is 14 [R]; hand-tuned as a limit |
| melody.general.R1, `vocal_ready` | the line lies in D4-E5 (untrained singers) | [R S45] |
| melody.general.R7 | the source is `examples/caroling/check/melodies.py`; the allowed re-timing is the 12-step grid; transposition by the track's `transpose` | [R S4] |
| melody.general.R12 | phrase boundaries are the rows of the phrase tables above | [R S44] |

## Rules

- **melody.caroling.R1** [tool] The step's ledger block locks tempo and key (it is the workflow's first musical step). *Check:* `ledger.tempo_key_lock`. *Source:* V2 2.1 [R]; [R S26]
- **melody.caroling.R2** [tool] A melody declared `given` (in whole or as a quoted phrase) names a carol on the verified list, and the quoted notes equal the parsed source. *Checks:* `melody.given_source_verified` (new), `melody.given_intact`. *Source:* [R S4]; [R S7]
- **melody.caroling.R3** [tool] An original tune has no syncopation: no note starts off the beat and is held across the next beat (ties inside a melisma written as slurred pairs are exempt). *Check:* `melody.syncopation` (new). *Source:* [R S2]; the exemption is hand-tuned.
- **melody.caroling.R4** [judge] An original tune is a strophic verse: the ledger gives its phrase plan (four or eight phrases of two or four carol bars, with or without a refrain), each phrase starts on an upbeat or a downbeat and ends on a note at least a beat long, and at least one phrase returns (the same or varied) inside the verse. *Source:* [R S2, S4].
- **melody.caroling.R5** [judge] Nothing in the melody layer comes from a carol that is not on the verified list or from a tune first published in 1929 or later: the ledger names the source of every quoted phrase, and an original tune is stated to be original. *Source:* the public-domain rule [R S4]. (The reviewer checks the statement and its consistency with the layer; it cannot recognise an unnamed quotation.)
- **melody.caroling.R6** [guide] Where the two verified sources disagree, the layer follows the block in `melodies.py` (CAROL's second note is C5, two sources against one). *Source:* [R S4].
- **melody.caroling.R7** [guide] Look for the phrase whose shape is the subject. CAROL's line 5 falls an octave onto a note another part can hold; the four "Nowell" calls each stand alone and can be a call at the door. *Source:* [R S7, S4].
- **melody.caroling.R8** [guide] An original tune should be singable by untrained people even when an instrument plays it: steps and thirds, one climb, the top note late. *Source:* [I] from the hymnal range and the two verified tunes.
- **melody.caroling.R9** [guide] Choose the key for the lead instrument's best register and the ensemble's ranges (brass sits well in flat keys: CAROL's hymnal keys are B♭, A♭, A, G), and say so in the ledger. *Source:* hymnal keys [R S45]; the brass remark is [I].

## Rule room

**Fixed 25% / free 75%** for an original tune, as shared (tested). Fixed: the tempo and key lock, no syncopation, a strophic phrase plan, a named source for every quoted phrase. Free: the tune itself, its contour, its rhythm, where its top note falls. **Fixed 100%** for a given carol (and for a quoted phrase, within that phrase). Reason for the higher value: the notes are parsed from the verified source and no step changes them (melody.caroling.R2, melody.general.R7).

## Shared rules, overridden

- melody.general.R5 (phrase rests): off for a given tune; for an original tune the minimum rest is zero and the limit is one verse. Reason: carol lines follow each other without written rests (CAROL runs 16 bars from upbeat to last note); the breath is made in Performance by shortening the phrase-final note. Replaced by performance.caroling.R1. Source: [R S4].
- melody.general.R9 (climax): off for a given tune. Reason: a traditional tune is fixed, and CAROL's highest note falls on its first downbeat and returns in every A line. Source: [R S4].
- melody.general.R6, melody.general.R10 (motif recurrence): for a given tune the motif is the tune's own (the ledger names it); no threshold is applied to it. Reason: the tune cannot be changed to meet one.
- melody.general.R2, melody.general.R3: `warn` only for a given tune, for the same reason.

## Checks needed

| Check id | What it measures | Default here | Threshold source | Rules |
|---|---|---|---|---|
| `ledger.tempo_key_lock` | tempo and key first locked in this step's block | error | V2 2.1 | R1 |
| `melody.given_source_verified` (new) | the declared source id of a given tune or quoted phrase is on the genre's verified list (CAROL, THE FIRST NOWELL) | error | [R S33]| R2 |
| `melody.given_intact` | quoted notes against `melodies.py` after `transpose` and the 12-step grid | 100%; error | [R S7]| R2 |
| `melody.syncopation` (new) | notes starting off the beat and sounding across the next beat, in an original tune | none; warn | hand-tuned | R3 |
| `melody.range` | span; the vocal range in `vocal_ready` | span at most 14; error and warn | hand-tuned; voice docs | melody.general.R1 |
| `melody.phrase_rests`, `melody.climax` | off for a given tune | off | this config | overrides |
| `melody.chord_fit`, `melody.notes_only`, `melody.interval_profile`, `melody.leap_recovery`, `melody.motif_recurrence` | as shared (warn only for a given tune) | shared | shared | melody.general |
