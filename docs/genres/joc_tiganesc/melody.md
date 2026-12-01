# Joc țigănesc: Melody (genre config)

Adds to [docs/steps/melody.md](../../steps/melody.md). **The first musical step here: it locks the key and the dance's base tempo.** Background: [reference/violin-idiom.md](reference/violin-idiom.md) ("The reference score: what it teaches"), [reference/band-and-patterns.md](reference/band-and-patterns.md) ("Harmony and scales", the violin's cells).

## What the step writes

The **strains** of the dance tune, plain: the notes a lăutar would call "the tune" before he plays it. No graces, trills, slides, bowings or double stops: those are Performance's, and Performance is the main step. If a later round needs a strain's notes rewritten (a new second half, a higher ending), that variant is written here on request ([workflow.md](workflow.md) "Who owns the variation").

**The tune is original.** The reference score was analysed for its grammar only: "the melody is not reproduced here and must not be used in a track" [R: violin-idiom.md].

## The grammar of a strain (from the analysed reference, described)

- **Length:** strains of 8 or 16 bars of 2/4 (the reference tune is 24 bars); strains A B (C D) repeat round after round [R: reference/mix-and-master.md, Configuration, Form]. In the engine one pattern bar is two bars of 2/4.
- **Cells and phrases:** cells of one or two bars combine into four-bar phrases with a cadence to the tonic every two to four bars; the opening two-bar cell returns near the end.
- **Rhythm:** sixteenths and eighths dominate, quarters are rare. The commonest bar shapes are 16-16-8-8-8 and 8-8-8-16-16; phrase ends are a quarter followed by a sixteenth rest and a **three-sixteenth pickup** into the next phrase.
- **Motion:** semitones and whole tones, many repeated notes, minor-third leaps, and octave-displaced leaps back to the low open D (a pedal-like return).
- **Range:** D4 to B♭5 in the reference, mostly on the D and A strings in first position.
- **Mode:** G minor with a raised 7th (F♯) and a raised 4th (C♯): G A B♭ C♯ D E♭ F♯, two augmented seconds. F♯ mostly between E♭ and G (up into the tonic), C♯ mostly between B♭ and D (up into the dominant), F natural in descending lines; B natural and E natural are rare and belong to the last pass. The dominant's own colour (D E♭ F♯ G A B♭ C) is the Phrygian dominant, *hicaz*. The augmented seconds are a colour of this tune family, not of every Romani tune; much lăutar repertoire is plain major and minor [R: band-and-patterns.md].
- **The primaș's habits:** "breathing spaces" and lingering on the dominant [R: violin-idiom.md].

## Shared rules, configured

| Rule | Value here | Source |
|---|---|---|
| melody.general.R1, range | G3 (the violin's lowest note) upward; span at most 24 semitones | the reference spans D4-B♭5 (20 semitones) [R]; 24 is hand-tuned to allow a return to the open G |
| melody.general.R2, intervals | at least 50% of intervals are 0-2 semitones (the shared default); augmented seconds (3 semitones) are counted with the leaps and are expected | "mostly semitones and whole tones, many repeated notes" [R] |
| melody.general.R4, `melody.chord_fit` | at least 50%, `warn` | lăutar accompaniment treats "une bonne partie des notes des mélodies" as dissonant against its chords; the harmony aims only at the melody's stable points [V: Rădulescu 1993]; the value is hand-tuned |
| melody.general.R5, phrase rests | the minimum rest is a sixteenth; no run longer than 4 pattern bars (8 bars of 2/4) without one | phrase ends "a quarter ... followed by a 16th rest" [R]; the limit is one strain, hand-tuned |
| melody.general.R8 | strict: the layer has no grace notes or articulation marks | V2 2.1 [R] |
| melody.general.R13, `vocal_ready` | the guide line is a plainer version inside a voice's range, without sixteenth-note runs | [workflow.md](workflow.md) "Lead modes" |

## Rules

- **melody.joc_tiganesc.R1** [tool] The step's ledger block locks the key and the dance's base tempo (it is the workflow's first musical step). The round-by-round tempo climb is not locked here: it is Form's. *Check:* `ledger.tempo_key_lock`. *Source:* V2 2.1 [R]; [workflow.md](workflow.md).
- **melody.joc_tiganesc.R2** [tool] Each strain is 8 or 16 bars of 2/4 (4 or 8 pattern bars); a strain of another length is marked `irregular` with a reason. *Check:* `melody.strain_bars` (new). *Source:* "strains of 8 or 16 bars of 2/4" [R: Configuration, Form]; the reference's 24 bars is three eights.
- **melody.joc_tiganesc.R3** [tool] The strains stay in their declared mode: at least 90% of the notes belong to the pitch set the layer declares for the strain (for the default: the minor scale with raised 4th and 7th, plus the natural 7th), and notes outside it are marked `chromatic`. *Check:* `melody.scale_membership` (new). *Source:* the accidental counts of the reference (F♯ 30, C♯ 28, F natural 26, B natural 13, E natural 12, most of the last two in the final pass) [R: violin-idiom.md]; 90% is hand-tuned.
- **melody.joc_tiganesc.R4** [judge] The tune is stated to be original and names no source: the ledger says the strains were written for this track, and no existing dance tune, showpiece (Monti's Csárdás, "Hora staccato") or the analysed reference score is named as material. *Source:* [R: violin-idiom.md; reference/tradition.md "The tourist cliché"]. (The reviewer checks the statement; it cannot recognise an unnamed quotation.)
- **melody.joc_tiganesc.R5** [judge] There are at least two strains and they contrast in a way the ledger names (register, the cell's rhythm, the scale degree they turn on), while sharing the mode and at least one cell. A single strain repeated, or strains with nothing in common, fail. *Source:* strains A B C D of the Muntenian dance; "the opening two-bar cell returns near the end" [R: Configuration, Form; violin-idiom.md]; the floor of two is hand-tuned.
- **melody.joc_tiganesc.R6** [guide] Write for the hand: first position on the D and A strings, the open D as a place to fall back to, the leading notes placed so that a finger can slide into them. Choose the key for the open strings (G minor, D minor, A minor). *Source:* [R: violin-idiom.md]; the list of keys is [I].
- **melody.joc_tiganesc.R7** [guide] End phrases on a longer note (it will take a grace, a trill or a fall), breathe a sixteenth, and pick up with three sixteenths. Leave the long notes plain: "a long note is not simply played", and decorating it is Performance's job. *Source:* [R: violin-idiom.md].
- **melody.joc_tiganesc.R8** [guide] Use the augmented second as a place the tune leans on, not as wallpaper: up into the tonic and up into the dominant. *Source:* [R: band-and-patterns.md, violin-idiom.md].
- **melody.joc_tiganesc.R9** [guide] If the brief has a subject, look for it in the voice leading: two motifs approaching one note from opposite sides can later be traded and fused as double stops. *Source:* [R: LESSONS.md, "Across genres", 010].
- **melody.joc_tiganesc.R10** [guide] A strain may linger on the dominant before it comes home; say where, so the band can hold with it. *Source:* [R: violin-idiom.md].

## Rule room

**Fixed 25% / free 75%**, as shared (tested). Fixed: the key and base tempo lock, strain lengths, the declared mode at 90% of the notes, an original tune with no named source, at least two strains that contrast and share a cell. Free: the tune itself, its cells, its contour, which mode is declared. No given-tune case exists here: the tune is always original (R4). First value; derivation of the shared values: [control-run1-analysis.md](../../v2/control-run1-analysis.md).

## Checks needed

| Check id | What it measures | Default here | Threshold source | Rules |
|---|---|---|---|---|
| `ledger.tempo_key_lock` | key and base tempo first locked in this step's block | error | V2 2.1 | R1 |
| `melody.strain_bars` (new) | the length of each strain in bars of 2/4 | 8 or 16; warn | reference | R2 |
| `melody.scale_membership` (new) | share of notes inside the declared pitch set per strain; unmarked outsiders | at least 90%; warn | hand-tuned | R3 |
| `melody.range` | lowest note G3; span | at most 24 semitones; error and warn | hand-tuned | melody.general.R1 |
| `melody.chord_fit` | strong-beat notes against the chart | at least 50%; warn | Rădulescu 1993; hand-tuned | melody.general.R4 |
| `melody.phrase_rests` | runs without a rest | at most 4 pattern bars; rest at least a sixteenth; error | reference; hand-tuned | melody.general.R5 |
| `melody.interval_profile`, `melody.leap_recovery`, `melody.motif_recurrence`, `melody.notes_only`, `melody.climax` | as shared | shared | shared | melody.general |

## Sources

[R] reference/violin-idiom.md, reference/band-and-patterns.md, reference/mix-and-master.md, reference/tradition.md; docs/LESSONS.md (010). [V] S. Rădulescu 1993 (see [workflow.md](workflow.md)).
