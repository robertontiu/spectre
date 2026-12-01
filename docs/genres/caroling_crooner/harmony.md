# caroling_crooner: Harmony

Genre config for [docs/steps/harmony.md](../../steps/harmony.md). Read that doc whole first. Here Harmony is one half of the merged **Song** step ([song.md](song.md)): the same agent writes the changes and the tune as a lead sheet, and this step locks tempo and key.

## The song's form

The repertoire is of two kinds, and the chart declares which it is (`harmony.marks.chorus_form`):

| Kind | Form | Notes |
|---|---|---|
| a Christmas standard in the Tin Pan Alley idiom (the default: an original song) | **32 bars, AABA or ABAC**: "an eight-bar A section; a second eight-bar A section", a bridge ("the B section of a 32-bar form", the "middle eight"), a last A [V: Wikipedia "Thirty-two-bar form"] | the whole 32 bars is the "refrain" or "chorus" in the period's usage; an optional **sectional verse** before it, "usually 16 bars long", which "establishes the background and mood of the number" and has no letter [V: same] |
| a carol arranged in this idiom (a given tune) | the carol's own strophe, usually 8 or 16 bars, sometimes with a refrain | declared with its real length; a length other than 16 or 32 is `irregular` with the reason `carol` |

## The vocabulary

- **Major, with shadows.** Of the 78 most-streamed Christmas tracks one analysis counted, "95 percent of the tunes are in a major key" [V: Mental Floss, reporting Joe Bennett]. The colour comes from "sprinkling minor and diminished chords through a song or piece that's otherwise in a major key" [V: Classic FM].
- **ii-V-I.** "Many of the Christmas classics from the '40s, '50s, and '60s feature this sequence of chords" [V: Mental Floss].
- **The minor subdominant and the half-diminished ii.** The chord most often named as "the Christmas chord" is a half-diminished chord on the second degree (a iv6 with the sixth in the bass): "a scrunchy half diminished chord", D minor 7 flat 5 in the song the source analyses [V: Classic FM]. In a major key: iiø7 or iv6 before V7 or before I.
- **Sixths and major sevenths on the tonic; secondary dominants into ii, IV and V; a passing diminished chord between I and ii** (#I°7) and between ii and iii. Turnarounds where the tonic would hold: I - vi - ii - V, or I - #I° - ii - V [B: Levine 1995, via docs/JAZZ.md "Harmony"; not re-opened].
- **Re-voice, never replace** (for a given carol): keep the carol's roots on the strong beats and add the colour above them: a sixth or seventh, a ii-V into a target chord, a passing diminished chord on a weak beat [R: docs/JAZZ.md "Harmony", carried in reference.md].
- **Harmonic rhythm:** one or two chords a bar; up to four in a ballad's turnaround [R: docs/genres/jazz_swing_combo/harmony.md; hand-tuned there].

## The key

- **The lead's range sets it**, as a singer's does: the arranger starts from the singer ("I sit down for a week and listen carefully to what the singer's previously done" [V: Marty Paich]). Place the tune so that its highest note is at least a minor third under the lead instrument's ceiling, plus the size of any key lift the form may want ([form.md](form.md)).
- In `vocal_ready` and `voice` mode the tune sits in the voice's range instead ([melody.md](melody.md)).
- **The key lift.** A late step up is a stock device of popular arranging: "When phrase modulation comes at or near the end of a musical piece, it is referred to as a truck driver's gear change", with a rise of a whole step as the page's example [V: Wikipedia "Modulation (music)"]. The lifted statement gets its own chart (the same changes a semitone or a tone higher, with its key in `harmony.marks.sections`), and the bar before it carries the new key's dominant (harmony.general.R11).

## Rules

- **harmony.caroling_crooner.R1** [tool] The chart declares one chorus form of 16 or 32 bars with its section letters, or `irregular` with a reason (a given carol's own strophe). A sectional verse, an introduction and an ending are separate charts. *Check:* `harmony.chorus_form`. *Source:* Wikipedia "Thirty-two-bar form" [V].
- **harmony.caroling_crooner.R2** [tool] For a given tune, the root of the chord on each bar's first beat equals the source's, or is its tritone substitute on a dominant, in at least 90% of bars. *Check:* `harmony.given_roots`. *Source:* "re-voice, never replace" [R: docs/JAZZ.md "Harmony"]; the 90% is hand-tuned (seeded from the swing combo).
- **harmony.caroling_crooner.R3** [tool] The chart speaks in sixths and sevenths: at least 60% of its chords carry a 6th, a 7th or an extension. *Check:* `harmony.colour_share`. *Source:* the idiom's vocabulary above [V, B]; the share is hand-tuned (lower than the swing combo's 80%, because a carol's plain triads are part of the sound), so the check warns.
- **harmony.caroling_crooner.R4** [tool] Tempo and key are locked in this step's ledger block, with the feel class. *Check:* `ledger.tempo_key_lock`. *Source:* V2 2.1; [workflow.md](workflow.md) [R].
- **harmony.caroling_crooner.R5** [judge] The home key is major, unless the brief asks for a minor song or the given carol is minor. *Source:* Mental Floss on Bennett's count (95% major) [V].
- **harmony.caroling_crooner.R6** [judge] A given tune's harmony is kept: no section is in a new key except a declared lift, the tonic keeps its function, and every strong-beat note of the given melody fits the chord under it. *Source:* docs/JAZZ.md "Not keeping" [R].
- **harmony.caroling_crooner.R7** [judge] The introduction and the ending are built from the song's own harmony (the last phrase's chords, a turnaround of the key, a held tonic sixth or major seventh), or the ledger names another choice with its reason. *Source:* docs/JAZZ.md "Form and arrangement" [R]; an arranger's introduction is part of the song's identity ("Nelson Riddle put an introductory riff on to the song and it became a hit" [V: The Irish Times]).
- **harmony.caroling_crooner.R8** [guide] Give the song its one shadow: the minor subdominant or the half-diminished ii, once per A section at most, on the word that would carry the ache. *Source:* Classic FM [V]; the "once" is taste.
- **harmony.caroling_crooner.R9** [guide] Let the bridge leave home (the subdominant side, or the relative minor) and come back through a ii-V; that return is the song's warmest moment. *Source:* [B: Levine 1995].
- **harmony.caroling_crooner.R10** [guide] Keep one colour back for the last statement: a substitute turnaround, a late tonic, the lift. *Source:* session 022 of the swing combo [R].

## Rule room

**Fixed 50% / free 50%** for an original song (the shared value). Fixed: the form's kinds and lengths, the harmonic rhythm band, the vocabulary floor, the major home. Free: the progression, the key, the bridge's destination, the shadow.

**Fixed 75% / free 25%** for a given carol. Reason for the higher value: the roots and functions are the tune's and stay on their bars (R2, R6); only colour, approaches and substitutes are free.

## Shared rules, configured

| Rule | This genre's value | Source |
|---|---|---|
| harmony.general.R4 | strong positions: beats 1 and 3; at most 2 changes per bar (4 in the `ballad` feel) | docs/genres/jazz_swing_combo/harmony.md [R]; hand-tuned |
| harmony.general.R5 | phrase unit 4 bars; the chorus form's length as R1 | above |
| harmony.general.R6 | at least 70% of strong-beat melody notes fit (the shared default) | shared |
| harmony.general.R11 | a key lift is a change of key between sections: the bar before it holds the new key's dominant | Wikipedia "Modulation (music)" [V] |

## Ledger block, additions

- **Decisions:** tempo and feel class; key and why (the lead's range, the tune's top note); the chorus form with its letters; the shadow chord and where; for a given carol, each bar where the chart differs from the source and the device used.
- **Locked:** tempo, key, the chorus form and its chords. Parts and Performance read the chart; a line that wants another chord queues Song.
- **Open items:** whether the form may lift the key, and by how much the lead's range allows.

## Checks needed

| Check id | What it measures | Value here | Threshold source | Rules |
|---|---|---|---|---|
| `harmony.chorus_form` | a declared chorus form with section letters; its bar count | 16 or 32 bars, or `irregular` with a reason; error | Wikipedia [V] | R1 |
| `harmony.given_roots` (given tunes) | per bar, the root on beat 1 against the parsed source | at least 90% of bars; error | docs/JAZZ.md; hand-tuned | R2 |
| `harmony.colour_share` | share of chords with a 6th, 7th or extension | at least 60%; warn | hand-tuned | R3 |
| `ledger.tempo_key_lock` | the lock is in this block | error | V2 2.1 | R4 |
| `harmony.rhythm`, `harmony.phrase_grid`, `melody.chord_fit`, `harmony.chart_complete`, `harmony.symbols_valid`, `harmony.no_voicings` | as shared | shared defaults | shared | shared R1-R6 |

## Sources

- [V] Wikipedia, "Thirty-two-bar form", "Modulation (music)"; Mental Floss, "Why Christmas Music Sounds So Christmassy"; Classic FM, "What makes Christmas music so Christmassy?"; "Marty Paich: Arranging for Vocalists"; The Irish Times, "Adding a swing to the stars" (URLs and dates in [reference.md](reference.md) "Sources").
- [R] docs/JAZZ.md "Harmony", "Form and arrangement"; docs/genres/jazz_swing_combo/harmony.md; docs/V2.md 2.1.
- [B] M. Levine (1995), *The Jazz Theory Book*. Not re-opened.
