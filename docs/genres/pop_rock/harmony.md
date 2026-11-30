# Pop rock: Harmony (genre config)

Adds to [docs/steps/harmony.md](../../steps/harmony.md). Runs inside the Song merge. Evidence: [reference.md](reference.md) "Song form", "Guitars", "Getting through depression" (Musical tools). The v1 brief is thin on harmony: most of this is the shared doc's craft with the genre's conventions; where no source is named it is marked [I].

## The chart here

Diatonic triads and their guitar-friendly relatives in major or minor; one chord per bar or per two bars; a progression per section form. Power chords (root, fifth, octave) and open chords are **voicings** and belong to Parts; the chart carries the full chord quality even where the guitars will play no third.

## Rules

- **harmony.pop_rock.R1** [tool] Chords change at most twice per bar, on beats 1 or 3, with anticipations (a chord pushed an 8th early) marked `anticipation`. *Check:* `harmony.rhythm`. *Source:* shared default; pushes with the kick [R: reference.md "Tempo and the kit" ("The kick plays 1 and 3 with pushes")]; [I].
- **harmony.pop_rock.R2** [tool] Verse and chorus forms differ in harmony: their chord sequences are not identical, or the ledger declares a one-progression song and says what else carries the contrast. *Check:* `harmony.forms_differ`. *Source:* contrast between sections carries the song [R: reference.md "Song form"]; warn.
- **harmony.pop_rock.R3** [judge] The chorus form arrives: its first chord is a point of arrival the bars before it prepare (the tonic or relative approached from a dominant, subdominant or the pre-chorus's open ending), or the ledger names why the chorus starts off-centre. *Source:* "a chorus whose melody reaches up and lands" [R: reference.md "Getting through depression"]; harmony.general.R10 [R].
- **harmony.pop_rock.R4** [guide] How the song ends is a statement: on I (arrival), on IV (the dark figure kept: session 008), unresolved. Decide it here and tell Form. *Source:* [R: LESSONS.md sessions 008, 009].
- **harmony.pop_rock.R5** [guide] Keep the chords playable on a guitar in the chosen key: open-string keys (E, A, D, G, C and their relative minors) ring; others want a capo or power chords. *Source:* [I] from guitar practice.
- **harmony.pop_rock.R6** [guide] A key change for the last chorus goes up a semitone or a tone and needs a prepared seam. *Source:* [R: reference.md "Song form", Lift tricks]; harmony.general.R11 [R].

## Rule room

**Fixed 50% / free 50%**, as shared (hand-tuned). First value; derivation: [control-run1-analysis.md](../../v2/control-run1-analysis.md).

## Shared rules, configured

| Rule | Value here | Source |
|---|---|---|
| harmony.general.R5 | phrase unit 4 bars (tags of 2 marked `irregular`) | MusicRadar via reference.md |
| harmony.general.R6 | allowed tensions on strong beats: sus2, sus4, add9, 7 on any chord; 6 on major | [I]; hand-tuned |

## Checks needed

| Check id | What it measures | Default here | Threshold source | Rules |
|---|---|---|---|---|
| `harmony.rhythm` | onsets on beats 1 or 3 unless marked; changes per bar | at most 2; as shared | shared | R1 |
| `harmony.forms_differ` (new) | whether verse and chorus chord sequences are identical | not identical, or declared; warn | reference.md; [I] | R2 |
| `harmony.chart_complete`, `harmony.symbols_valid`, `harmony.no_voicings`, `harmony.phrase_grid`, `melody.chord_fit`, `ledger.tempo_key_lock` | as shared (the lock is the Song step's) | shared | shared | harmony.general |
