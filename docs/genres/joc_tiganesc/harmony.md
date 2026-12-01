# Joc țigănesc: Harmony (genre config)

Adds to [docs/steps/harmony.md](../../steps/harmony.md). The melody exists and is not changed here (harmony.general.R8). Background: [reference/band-and-patterns.md](reference/band-and-patterns.md) "Harmony and scales"; [reference/violin-idiom.md](reference/violin-idiom.md) (implied harmony of the reference).

## What harmony is in this music

Accompanying harmony is a late addition to a monodic repertoire, and it serves the tune [V: Rădulescu 1993]:

- **Chords aim at the stable points** of the melody only, and support as many of its notes as they can. Many melody notes are left dissonant against the chord; that is the style, not an error.
- **Function over colour:** "la fonction tonale est toujours plus importante que l'aspect modal des accords". A **major chord under a minor melody** is normal ("sans que le frottement des tierces soit ressenti comme une aspérité"); a minor chord under a major-sounding passage is almost excluded.
- **Root motion by fifth**, rising and above all falling, is the commonest.
- **The cadence is fixed:** the last half of the cadential phrase is on the tonic chord.

The vocabulary of the tune family, in G minor [R: band-and-patterns.md]: i (Gm); the **major** V and V7 (D, D7); the diminished seventh on the raised 4th (C♯dim7, resolving to D or to Gm); iv (Cm); III (B♭); V/V (A7). One chord per bar of 2/4, i and V alternating. The implied harmony of the 24-bar reference: Gm 8 bars, D7 5, C♯dim7 3, A7 2, B♭ 2, D 2, Cm 2 (a crude fit). Romani style prefers diminished chords, adds "transitional chords at the ends of melodies" and lingers on the dominant. V7-i at phrase ends; a final G major (B natural) is possible at the end of the last round. The flat II (A♭, the Neapolitan) is a possible colour from the Phrygian side: **craft, unsourced**; rare.

## Shared rules, configured

| Rule | Value here | Source |
|---|---|---|
| harmony.general.R4, strong positions | the first beat of each bar of 2/4 (steps 0 and 8 of a pattern bar); at most 2 changes per pattern bar; a `transitional` chord on the last beat of a strain is allowed and marked | "one chord per 2/4 bar"; transitional chords [R] |
| harmony.general.R5, phrase unit | 2 pattern bars (4 bars of 2/4); section forms are the strains (4 or 8 pattern bars) | [R: Configuration, Form] |
| harmony.general.R6, `melody.chord_fit` | at least 50%, `warn` | [V: Rădulescu 1993]; hand-tuned |
| harmony.general.R7 | does not apply: Melody locked the key | [workflow.md](workflow.md) |
| harmony.general.R9, home | the tonic minor; a final tonic major is a declared ending, not a change of home | [R] |

## Rules

- **harmony.joc_tiganesc.R1** [tool] The chord vocabulary is triads (major, minor, diminished), dominant sevenths and diminished sevenths; no major or minor sevenths on other degrees, no ninths or further extensions. *Check:* `harmony.vocabulary` (new). *Source:* typical chords are fifths, major, minor and diminished triads, "later with sevenths" [V: Rădulescu 1993]; the tune family's chords [R: band-and-patterns.md]; the closed list is hand-tuned from both.
- **harmony.joc_tiganesc.R2** [tool] In a minor key the dominant is major: no minor v chord stands before a tonic at a phrase end. *Check:* `harmony.vocabulary` (a per-degree rule: degree V quality major or dominant seventh at cadences). *Source:* "the **major** V and V7" [R]; the leading tone F♯ of the mode [R: violin-idiom.md].
- **harmony.joc_tiganesc.R3** [judge] Every strain's last bar of 2/4 (at least) is on the tonic chord, approached from the major dominant, its seventh, or the diminished seventh on the raised 4th; a strain that ends elsewhere is marked as leading into the next strain and the next strain starts on the chord it leads to. *Source:* "la dernière moitié de la phrase cadentielle est obligatoirement harmonisée par l'accord de la tonique" [V: Rădulescu 1993]; V7-i at phrase ends [R].
- **harmony.joc_tiganesc.R4** [judge] The chart is one harmonisation per strain, used in every round: differences between rounds are limited to those the ledger lists (a transitional chord added, the final tonic major, a held dominant where the primaș lingers). A different progression under the same strain in each round fails. *Source:* conventional accompaniment harmony (producer-workflow.md 7) [R]; one accompaniment formula per piece [V: Rădulescu 1993]; [I] for the list of allowed differences.
- **harmony.joc_tiganesc.R5** [guide] Harmonise the stable notes and let the rest rub: do not chase every sixteenth with a chord. *Source:* [V: Rădulescu 1993].
- **harmony.joc_tiganesc.R6** [guide] When in doubt, the tonic and the dominant alternate; move by falling fifths (A7 → D7 → Gm) into a cadence; put the diminished seventh under the raised 4th where the tune leans on it. *Source:* [V: Rădulescu 1993]; [R: band-and-patterns.md].
- **harmony.joc_tiganesc.R7** [guide] A major chord under a minor turn of the tune is in style; do not "correct" it. *Source:* [V: Rădulescu 1993].
- **harmony.joc_tiganesc.R8** [guide] Keep the flat II for one place, if any; keep the major tonic for the very end. *Source:* [R: band-and-patterns.md] (craft, unsourced there).
- **harmony.joc_tiganesc.R9** [guide] Mark where the tune lingers on the dominant, so the band holds the D chord with it. *Source:* [R: violin-idiom.md].

## Rule room

**Fixed 50% / free 50%**, as shared (hand-tuned). Fixed: the chord vocabulary, the major dominant in minor, the tonic cadence that closes each strain, one harmonisation per strain with listed differences between rounds. Free: the chords inside the vocabulary, how fast they change, which of the listed differences a round takes. First value; derivation of the shared values: [control-run1-analysis.md](../../v2/control-run1-analysis.md).

## Shared rules, overridden

- harmony.general.R12 (a named harmonic surprise): not expected. Reason: the harmony is conventional; the surprises of a joc are the violin's. A chart with no surprise passes. Source: [V: Rădulescu 1993]; [I].

## Ledger additions

- **Locked:** the chart of each strain; the bars where the dominant is held; whether the last round ends major.
- **Open items for Groove + Parts:** approach notes the bass needs into each change; chords where the afterbeat must turn with the violin.

## Checks needed

| Check id | What it measures | Default here | Threshold source | Rules |
|---|---|---|---|---|
| `harmony.vocabulary` (new) | chord qualities against the allowed list; degree V major or dominant seventh before a phrase-final tonic | error | Rădulescu 1993; reference; list hand-tuned | R1, R2 |
| `harmony.rhythm` | onsets on bar starts of the 2/4; at most 2 changes per pattern bar; `transitional` chords exempt | error and warn | reference | harmony.general.R4 |
| `harmony.phrase_grid` | section forms modulo 2 pattern bars | warn | reference | harmony.general.R5 |
| `melody.chord_fit` | at least 50% | warn | hand-tuned | harmony.general.R6 |
| `harmony.chart_complete`, `harmony.symbols_valid`, `harmony.no_voicings` | as shared | shared | shared | harmony.general |

## Sources

[V] S. Rădulescu (1993), "L'accompagnement harmonique dans la musique paysanne roumaine", *Cahiers d'ethnomusicologie* 6: http://journals.openedition.org/ethnomusicologie/1388 . [R] reference/band-and-patterns.md, reference/violin-idiom.md, reference/mix-and-master.md; docs/v2/producer-workflow.md 7.
