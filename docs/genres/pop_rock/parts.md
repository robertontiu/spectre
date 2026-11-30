# Pop rock: Parts (genre config)

Adds to [docs/steps/parts.md](../../steps/parts.md). A full step: the band's playing. **The bass lives here.** Evidence: [reference.md](reference.md) "Guitars", "Bass and keys", "Layering and EQ carving" (layer roles; where Spectre stands), D and E (guitar layering, bass, keys by period and strand).

## What each player does

| Part | Verse | Pre-chorus | Chorus | Source |
|---|---|---|---|---|
| Rhythm guitars | clean, chorused arpeggios, or no guitar | palm-muted 8ths on power chords, building | distorted power chords (root, fifth, octave) and open chords strummed | reference.md "Guitars" |
| The pair | complement each other: one anchors the low register, the other plays higher voicings or inversions; one palm-mutes while the other rings (the ringing one quieter); one drives 8ths while the other hits accents | | | reference.md "Guitars" |
| Bass | longer notes and space | walking up into the change | roots in 8ths locked with the kick | reference.md "Bass and keys" |
| Keys | organ or pad underneath for warmth | piano quarter-note chords or stabs | piano on top, organ floor | reference.md "Bass and keys" |
| Lead lines | melodic hooks **between** the sung phrases; octave doubling for size; unisons at phrase ends; harmonies sparingly | | a second instrument doubling or answering in the last chorus | reference.md "Guitars", "The 'vocal' role" |

## Rules

- **parts.pop_rock.R1** [tool] The guitar pair is not two copies: in sections where both rhythm guitars play, their voicings differ in register or inversion, or their rhythms differ, in at least half of the bars. *Check:* `parts.pair_differs`. *Source:* "Make them complement" [R: reference.md "Guitars"]; contrast, not copies [R: PRODUCTION.md 1]; half is hand-tuned. A declared unison double (one track, two layers with an offset) is exempt.
- **parts.pop_rock.R2** [tool] The bass locks with the kick in choruses: at least 80% of kick onsets in chorus sections coincide with a bass onset (within a 16th), and the bass plays the chord's root at chord onsets in at least 80% of cases. *Checks:* `parts.bass_kick_lock`, `bass.follows_chart`. *Source:* "roots in 8ths that lock with the kick in choruses"; "Kick and bass lock in time" [R: reference.md "Bass and keys", "Mixing and loudness"]; both 80% values hand-tuned.
- **parts.pop_rock.R3** [tool] The bass stays off the kick's fundamental: no sustained bass note within a semitone of the kick's tune sounds in verses, and the bass's masked share against the kick is at most 45%. *Checks:* `palette.kick_sub_tuning` (re-run on the notes), `clarity.masked_share`. *Source:* "keep the bass off A1/B1 in verses" [R: reference.md "What session 008 learned"]; in session 009 the bass and kick were 44-66% masked [R: reference.md "Where Spectre stands"]; 45% hand-tuned.
- **parts.pop_rock.R4** [tool] The low mids are not a crowd: at most 4 sources within 10 dB at 150-400 Hz in a chorus, and no stem more than 90% masked. *Checks:* `clarity.lowmid_crowd`, `clarity.masked_share`. *Source:* session 009's last chorus had five there and an organ 98% masked [R: reference.md "Where Spectre stands"]; shared thresholds.
- **parts.pop_rock.R5** [tool] Guitars leave the lead's band: in sections where the lead plays, rhythm-guitar voicings hold no sustained note within 2 semitones of the lead in its octave for more than 10% of the lead's sounding time. *Check:* `parts.lead_clearance`. *Source:* "give the bass the bottom and the guitars the 300 Hz-3 kHz band", carved around the lead [R: reference.md "Mixing and loudness"]; shared threshold.
- **parts.pop_rock.R6** [judge] The band's texture follows the song's dynamics: for each section form the ledger gives each player's state (out, clean arpeggio, muted 8ths, full chords; bass long or driving; keys out, pad, piano), and the chorus state is fuller than the verse's in at least two players. *Source:* "quiet verse, loud chorus"; "Drop guitars out of the verse so the chorus hits harder" [R: reference.md "Song form", "Guitars"].
- **parts.pop_rock.R7** [judge] The last chorus gets something new that is written here: an octave lead, a third guitar, a second instrument answering the lead, a harmony line; the ledger names it and the notes exist. Or the ledger says the last chorus is deliberately the same or smaller. *Source:* "a new layer in the last chorus (octave lead, gang 'oh's, ride on the bell)"; "the verse motif returning in the last chorus" [R: reference.md "Song form", "Getting through depression"].
- **parts.pop_rock.R8** [guide] Arrangement before EQ: each player gets a slot (register, rhythm, pan). What sits under the lead needs slots of its own. *Source:* [R: reference.md "Where Spectre stands" ("what is under it has no slots of its own")].
- **parts.pop_rock.R9** [guide] Forward motion from 8th-note drive in bass and guitars, not from volume. *Source:* [R: reference.md "Getting through depression", Musical tools].
- **parts.pop_rock.R10** [guide] Period and strand: 2000s stacks (three stereo pairs); 2010s textures; `punk` palm mutes and octave hooks with picked bass 8ths; `folkpop` strummed steel-string, simple roots; a synth bass under the bass guitar from the 2010s. *Source:* [R: reference.md D, E].
- **parts.pop_rock.R11** [guide] A rhythmic cell living in the guitar figure, the hook and the kick lets every section change colour without the song falling apart; the peak can be the whole band adopting it. *Source:* [R: LESSONS.md session 009].

## Rule room

**Fixed 50% / free 50%**, as shared (tested as bounds there). Fixed: the pair differs, the bass locks and stays clear, the texture follows the form. Free: every voicing, figure and line. First value; derivation: [control-run1-analysis.md](../../v2/control-run1-analysis.md).

## Shared rules, configured

| Rule | Value here | Source |
|---|---|---|
| parts.general.R3 | power-chord voicings (no third) are allowed where the chart's third sounds in another part or the lead; allowed tensions as [harmony.md](harmony.md) | reference.md "Guitars"; [I] |
| parts.general.R4 | see R2 | reference.md |
| parts.general.R6 | low-mid limit 4; masked share as R3, R4 | reference.md "Where Spectre stands" |
| parts.general.R8 | `vocal_ready`: window at most 1.5 in sections with the guide | shared |

## Checks needed

| Check id | What it measures | Default here | Threshold source | Rules |
|---|---|---|---|---|
| `parts.pair_differs` (new) | per bar where both rhythm guitars play: same voicing and same rhythm, or not | differ in at least 50% of bars; warn | reference.md; hand-tuned | R1 |
| `parts.bass_kick_lock` (new) | share of chorus kick onsets with a bass onset within a 16th | at least 80%; warn | reference.md; hand-tuned | R2 |
| `bass.follows_chart` | bass at chord onsets | at least 80%; warn | shared | R2 |
| `palette.kick_sub_tuning` | sustained bass notes against the kick's tune, in verses | more than 1 semitone; warn | LESSONS.md 008 | R3 |
| `clarity.masked_share` | bass against kick; any stem | at most 45%; over 90% fails | reference.md; shared | R3, R4 |
| `clarity.lowmid_crowd` | sources within 10 dB at 150-400 Hz in choruses | at most 4; warn | shared | R4 |
| `parts.lead_clearance` | as shared | at most 10%; warn | shared | R5 |
| `parts.range`, `parts.low_interval_limit`, `parts.chart_fidelity`, `clarity.role_empty`, `parts.voice_motion`, `parts.vocal_window` | as shared | shared | shared | parts.general |
