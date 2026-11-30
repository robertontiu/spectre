# jazz_bigband: Harmony

Genre config for [docs/steps/harmony.md](../../steps/harmony.md), run inside the Song merge ([song.md](song.md)). The step writes the **tune's own changes**: one chorus, plain enough to be a lead sheet. The reharmonisation a shout or a soli wants comes later, as a request from Parts (A → H).

## The chorus

Swing-era arrangements "were written in strophic form with the same phrase and chord structure repeated several times"; each chorus "commonly follows twelve bar blues form or thirty-two-bar (AABA) song form" [V: Wikipedia "Big band"]. Rogers's melody section is "about 64 bars long with 16 bars per section" in his counting (double-length bars), "AABA (most common)", with ABAC and the 12-bar blues as alternatives [V: Rogers, "Form & Structure"].

| Chorus form | Bars |
|---|---|
| AABA | 32 |
| ABAC | 32 |
| blues | 12 |
| a given tune's own form | as given (`irregular` with the reason if not in fours) |

## The language

The same swing harmony as the small combo (carried from JAZZ.md "Harmony", Levine 1995) [R]:
- **Colour:** a major triad becomes 6, maj7 or 6/9; a minor triad m7, m6, m9 or m(maj7); a dominant 7, 9 or 13, and 7b9 or 7b13 on the way to a minor chord. Engine qualities: `6/9`, `maj7`, `m7`, `mmaj7`, `13`, `7b9`, `7b13`, `m7b5`, `dim7`.
- **Approaches:** a ii-V in the last half-bar or bar before a target; a secondary dominant on the last beats.
- **Tritone substitutes** on dominants, once or twice a chorus.
- **Passing chords:** a diminished seventh between two diatonic chords, or a chord a half step above the target.
- **Turnarounds** where the tonic holds for two bars and at the end: I-vi-ii-V or its substitute form.
- **A given tune keeps its roots and functions on their bars.** A new key for a section, a modal reharmonisation of the tonic, or a melody note that no longer fits is a new arrangement, not the tune's chords.

**What is different in a big band:**
- **Keys are chosen for the band.** "Write the lead line first, usually on trumpets, in a good range and a key that suits the whole band" [V: Rogers, "The Shout Chorus"]. Flat keys suit the horns [B: common practice].
- **Modulation is part of the plan.** A bridge or a solo section is often in another key ("this modulation up a fourth is very common"), and interludes exist "for modulation reasons" [V: Rogers, "Form & Structure"]. A key change belongs to the form's plan and is prepared in the chart (harmony.general.R11).
- **The shout is reharmonised.** Tutti sections "traditionally involve massive reharmonization"; the quick solution is "the unaltered chord progression of the song" [V: Mossman]. The chart may therefore hold a second section form for the shout chorus (`shout`), over the same roots or with passing chords on each melody note, written when Parts asks.
- **Solos go over "blowing changes"**: the plain chorus, sometimes simplified [V: Mossman, "Solis"].

**Tensions allowed on strong beats** (for `melody.chord_fit`) [B: Levine 1995; not re-opened]: maj7, 6, 6/9: 9, 6, #11. m7: 9, 11. m6, m(maj7): 9, 6, maj7. Dominants resolving to major: 9, 13, #11; to minor or altered: b9, #9, b13, #11. m7b5: 11, b13. dim7: a whole step above any chord tone.

## Rules

- **harmony.jazz_bigband.R1** [tool] The chart declares one chorus form (12 or 32 bars, or the given tune's own, marked) with its section letters, and any further section form (an intro, an interlude, a `shout` reharmonisation, a coda) names the chorus section whose roots it follows or is marked `new`. *Check:* `harmony.chorus_form`. *Source:* Wikipedia "Big band" [V]; Mossman [V].
- **harmony.jazz_bigband.R2** [tool] For a given tune, the root on each bar's first beat equals the source's, or its tritone substitute on a dominant, in at least 90% of the bars of the plain chorus. *Check:* `harmony.given_roots`. *Source:* JAZZ.md "Harmony" (Levine) [R]; the share is hand-tuned.
- **harmony.jazz_bigband.R3** [tool] At least 80% of the chords carry a 6th, a 7th or an extension. *Check:* `harmony.colour_share`. *Source:* JAZZ.md "Colour the chords" [R]; hand-tuned.
- **harmony.jazz_bigband.R4** [tool] Tempo and key are locked in the Song step's ledger block, with the tempo class. *Check:* `ledger.tempo_key_lock`. *Source:* V2 2.1 [R].
- **harmony.jazz_bigband.R5** [judge] A `shout` or soli reharmonisation is still the tune: its section form has the chorus section's length, arrives on the same chords at the phrase ends, and the melody notes it was written for fit their chords. *Source:* Mossman ("massive reharmonization" of the song's own chorus) [V]; JAZZ.md "Not keeping" [R].
- **harmony.jazz_bigband.R6** [guide] Choose the key for the lead trumpet's and lead alto's good registers at the chart's high point, then check the tune's low end against the featured horn. *Source:* Rogers [V].
- **harmony.jazz_bigband.R7** [guide] Plan one modulation at most, and put it where the form wants a lift: up a fourth for the bridge or the solos, or a half step or whole step for the last chorus. *Source:* Rogers, "Form & Structure" [V]; [I].
- **harmony.jazz_bigband.R8** [guide] Keep the plain chorus plain. The colour that a 13-piece voicing adds is Parts' to spend. *Source:* [I] from Mossman's "lead sheet harmony".

## Rule room

**Fixed 50% / free 50%** for an original tune (the shared value); **75% / 25%** for a given tune. Reason for the higher value: the roots and functions are the tune's (R2).

## Shared rules, configured

| Rule | This genre's value | Source |
|---|---|---|
| harmony.general.R4 | changes on beats 1 and 3; at most 2 per bar in the plain chorus; a `shout` form may change on every beat (a chord per melody note) | Rogers ("harmonise the target notes, then the approach notes") [V]; hand-tuned |
| harmony.general.R5 | phrase unit 4 bars | shared |
| harmony.general.R6 | at least 70%, with the tension list above | Levine [B]; hand-tuned |
| harmony.general.R11 | a modulation is prepared by an interlude, a pivot or a dominant of the new key | Rogers [V] |

## Ledger block, additions

- **Decisions:** tempo, class and key; the chorus form; where a modulation is planned.
- **Locked:** tempo, key, the plain chorus.
- **Open items:** section forms Parts may ask for (shout, soli, interlude).

## Checks needed

| Check id | What it measures | Value here | Threshold source | Rules |
|---|---|---|---|---|
| `harmony.chorus_form` | a declared chorus form; each further section form linked to a chorus section or marked `new` | error | Wikipedia [V] | R1 |
| `harmony.given_roots` | roots on beat 1 against the parsed source | at least 90%; error | JAZZ.md; hand-tuned | R2 |
| `harmony.colour_share` | chords with a 6th, 7th or extension | at least 80%; warn | JAZZ.md; hand-tuned | R3 |
| `ledger.tempo_key_lock` | the lock is in the Song block | error | V2 2.1 | R4 |
| `harmony.chart_complete`, `harmony.symbols_valid`, `harmony.no_voicings`, `harmony.rhythm`, `harmony.phrase_grid`, `melody.chord_fit` | as shared, with the values above | see above | shared | shared R1-R6 |

## Sources

- [V] Wikipedia "Big band"; Rogers, "Form & Structure", "The Shout Chorus"; Mossman (URLs in [workflow.md](workflow.md)).
- [R] docs/JAZZ.md "Harmony: keeping the chords and re-voicing them".
- [B] M. Levine (1995), *The Jazz Theory Book*. Not re-opened.
