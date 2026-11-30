# Pop rock: Song (genre config for the merge)

Adds to [docs/steps/song.md](../../steps/song.md). The first musical step and the one the track stands on. Read [harmony.md](harmony.md) and [melody.md](melody.md) in this folder with the shared docs. Evidence: [reference.md](reference.md) "Song form, and dynamics as the main tool", "The 'vocal' role", "Configuration" (Form).

## What the merged step makes

- The **section forms**: verse, pre-chorus (optional: a modern habit; about 6% of classic rock songs have one, 38% of 2024 number ones), chorus, bridge (the middle 8), and where used a tag, each with chords and its theme [R: reference.md "Configuration", Form (de Clercq 2017; Hit Songs Deconstructed)].
- The **sung melody**, written for a voice even when an instrument will play it.
- A **form sketch** in the ledger: the order and lengths of sections the song has in mind. It is a proposal; Form locks it ([workflow.md](workflow.md)).
- Tempo and key, locked. Tempo may differ by a little between sections if the song asks (a verse 1 bpm slower) [V: Sound On Sound, Nigro].

## Rules

- **song.pop_rock.R1** [tool] The song has at least a verse form and a chorus form, each 4, 8 or 16 bars (a tag 2-4, a pre-chorus 4 or 8), and the ledger holds a form sketch whose bars and tempo give a length inside the brief's range. *Check:* `song.forms_and_sketch`. *Source:* [R: reference.md "Configuration", Section lengths (MusicRadar)]; the sketch is this config's proposal.
- **song.pop_rock.R2** [tool] The chorus lifts: its theme's mean pitch is at least 3 semitones above the verse's, and its phrase-final notes are longer than the verse's (median phrase-final length at least 1.5 times). *Check:* `song.section_contrast`, with these values. *Source:* "a verse in a narrow low range, a chorus that climbs a third to a fifth higher with long notes at phrase ends" [R: reference.md "The 'vocal' role"] (craft in v1; the shared rule cites Perricone [B]); 1.5 times is hand-tuned.
- **song.pop_rock.R3** [tool] In the sketch the first chorus starts by 1:00. *Check:* `song.first_chorus_time`. *Source:* 2024 number ones reach the first chorus at 0:45 on average; Spectre's shape lands at 0:54 [R: reference.md "Configuration", "Song form"]; the 1:00 ceiling is hand-tuned; warn. Off for `ballad`.
- **song.pop_rock.R4** [judge] The pre-chorus, where there is one, differs from both neighbours and prepares the chorus: the ledger says how (a build, or a hush that steps down), and its harmony or melody ends open (not on the tonic) so the chorus arrives. *Source:* "The pre-chorus builds the energy the chorus releases" [R: reference.md "Song form"]; "The pre-chorus as a hush, not an announcement" [R: LESSONS.md session 009].
- **song.pop_rock.R5** [judge] The bridge changes something the verse and chorus share: its chords start away from the tonic or its melody moves to another register or rhythm, and the ledger names what. *Source:* "The middle 8 drops main elements out and changes pace before the final chorus" [R: reference.md "Song form"].
- **song.pop_rock.R6** [guide] Write the chorus first, with its chords; then what leads to it. *Source:* steps/song.md 2 [R]; [V: Nigro: "a seed, like a chorus"].
- **song.pop_rock.R7** [guide] Lift tricks, to use sparingly and with a reason: a key change up a semitone or tone for the last chorus; a half-time bridge; one bar of silence or of the lead alone before the last chorus; a new layer or a doubled last chorus. A key change for its own sake reads as a motivational anthem. *Source:* [R: reference.md "Song form" (unsourced craft there); "Nearest wrong feelings"].
- **song.pop_rock.R8** [guide] A major lift can keep its weight: a minor vi or iv in the chorus, a sus chord that takes time to resolve, the verse motif returning in the last chorus. *Source:* [R: reference.md "Getting through depression", Musical tools].

## Rule room

The merge adds no room of its own: Harmony's and Melody's values apply to their layers (hand-tuned for the merge).

## Shared rules, configured

| Rule | Value here | Source |
|---|---|---|
| song.general.R3 | chorus at least 3 semitones higher **and** longer phrase ends (R2); error for the pitch, warn for the lengths | reference.md "The 'vocal' role" |

## Checks needed

| Check id | What it measures | Default here | Threshold source | Rules |
|---|---|---|---|---|
| `song.forms_and_sketch` (new) | verse and chorus forms exist with allowed lengths; a form sketch in the ledger; its duration against the brief | error | MusicRadar via reference.md | R1 |
| `song.section_contrast` | chorus against verse: mean pitch; median phrase-final note length | at least +3 semitones (error); at least 1.5 times (warn) | reference.md; hand-tuned | R2 |
| `song.first_chorus_time` (new) | start time of the first chorus in the sketch | at most 1:00; warn; off for `ballad` | Hit Songs Deconstructed; hand-tuned | R3 |
| `scope.layer_ownership` | `harmony`, `melody` | error | V2 2.1 | song.general.R2 |
| all `harmony.*` and `melody.*` checks | as in this folder's configs | | | song.general.R1 |
