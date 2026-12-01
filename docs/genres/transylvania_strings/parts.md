# Transylvanian string band: Parts (genre config)

Adds to [docs/steps/parts.md](../../steps/parts.md). **Runs merged with Groove, as one agent**: read [groove.md](groove.md) with this file. This layer holds the kontra's chords, the bass, and a second violin where one is cast.

## The parts

**Kontra.** Chords only, on three strings that sound together. The tuning is g-d1-a; "the chords are played in first or second position", and "almost never" hold a note more than a fifth above an open string, so "the whole compass of the chords used in practice is g-a1, only a ninth" [V: Árendás 2018 ch. 2.3, my translation]. Consequences: some chords exist in one inversion only ("D major only as a six-four"), some in two ("G major in root position and as a sixth chord"); a seventh chord is incomplete, and when its root is left out "a diminished triad" sounds on the kontra while "with the bass the seventh chord usually does sound" [the same]. In the engine: a chord part in `stabs` style on the pattern of the dance ([groove.md](groove.md)), `voicing` close, `register` C4 or D4 (which keeps the triads of the common keys inside G3-A4; a lower register drops a note under the G string), `stab_len` short for the dances.

**Bass.** Single notes on the dance's pulse scheme: it "attempts to follow the skeletal notes of the tune" [V: Szalay 2021]. It is not a second half of the kontra's chord: the kontrás and the bassist "never intend to produce full triads or tetrads by complementing each other's parts" [V: Szalay 2021]. On a bass with one usable string, a note below the range goes up an octave; bassists "usually omit large interval leaps. Instead, they may keep the preceding note, or intone any other easily produced note at random, even if it does not fit the chord of the kontra" [V: Szalay 2021].

**At a new tune.** The prímás "always begins a tune alone, whereupon the others join in after a few beats or bars"; in the bars of transition the accompanists "either hold the previous chord ... or sound another one at random"; a fiddler's short passage "at the end of the previous bar" tells them the next chord [V: Szalay 2021].

**Second violin** (optional): the tune with the first, in unison or at the octave, each with its own figuration (heterophony) [V: Szalay 2021 on melody-playing instruments]. Not a harmony part in thirds [I].

## Shared rules, configured

| Rule | Value here | Source |
|---|---|---|
| parts.general.R1, `parts.range` | kontra: R1 below; bass: E1-G3 as written for the stand-in, played in the lower octave | the three-string bass's range was not found in a source; hand-tuned |
| parts.general.R3, `parts.chart_fidelity` | the kontra plays the chart's triad; the bass is exempt from "no undeclared pitch class" where the layer marks a kept note `passing` | the bassist keeps the preceding note [V: Szalay 2021] |
| parts.general.R4, `bass.follows_chart` | the bass plays the chord's root (the tune's skeletal note) on at least 70% of chord onsets; warn | "attempts to follow"; "at random" [V: Szalay 2021]; 70% hand-tuned |
| parts.general.R5, lead clearance | as shared; the second violin's doubling of the tune is exempt | heterophony [V: Szalay 2021] |
| parts.general.R6, low-mid crowd | at most 3 sources within 10 dB at 150-400 Hz | three or four players; hand-tuned |
| parts.general.R7, `parts.voice_motion` | as shared: inside a ninth the kontra's chords move by small steps of the hand | [V: Árendás 2018 ch. 2.3] |
| parts.general.R9, parallels | off (shared default): chord mixtures move in parallel by nature | [V: Szalay 2021] |
| parts.general.R12 | between dances the parts change by the dance's rhythm and tempo, not by adding instruments | [form.md](form.md) |

## Rules

- **parts.transylvania_strings.R1** [tool] The kontra's chords fit the instrument: every note lies inside G3-A4 (MIDI 55-69), and at least 90% of its chords have two or three notes. Where the palette declares a four-string viola (`palette.marks.kontra: "four_string"`) the compass is C3-D5 (48-74). *Check:* `parts.kontra_voicing`. *Source:* [V: Árendás 2018 ch. 2.3]; the four-string compass and the 90% are hand-tuned.
- **parts.transylvania_strings.R2** [judge] The bass states the dance's pulse and nothing else: single notes on the scheme of the dance's rhythm ([groove.md](groove.md), the table), with no walking line, no fill and no counter-melody. Notes that are not the chord's root are few and are either marked `passing` or explained in the ledger (a kept note, an octave shift). *Source:* [V: Szalay 2021; Pávai 1993 pp. 87-95].
- **parts.transylvania_strings.R3** [judge] The band follows the prímás at every new tune: for each tune start the form lists, the ledger says whether the accompaniment rests while the fiddle begins, holds the previous chord through the transition, or enters with it, and the layer matches. If every tune of a dance starts with the whole band on the downbeat, the ledger gives the reason. *Source:* [V: Szalay 2021].
- **parts.transylvania_strings.R4** [guide] Voice the kontra as the hand finds it: the inversion that lies under the fingers, common tones kept, open strings where the key gives them. Do not spread the chord or add a fourth note. *Source:* [V: Árendás 2018 ch. 2.3].
- **parts.transylvania_strings.R5** [guide] Do not complete the chord with the bass. Let it go its own way on the tune's main notes; a bass note that clashes with the kontra for a pulse is the band, not a mistake. *Source:* [V: Szalay 2021].
- **parts.transylvania_strings.R6** [guide] With two kontras give each its own stroke: one the staccato fast dűvő, the other the long off-beats. *Source:* [V: Pávai 1993 p. 94].
- **parts.transylvania_strings.R7** [guide] Bow the bass. Pluck it only to mark the tempo of a fast couple dance, and say so. *Source:* [V: Szalay 2021].

## Voices

Wordless calls and whoops (`vox: "instrument"`) are parts of this layer: short, on the dance's pulse, in the gaps and at the tempo steps, never under the whole tune. Sung words are voice mode ([workflow.md](workflow.md) "Lead modes"): the voice sings the tune of a slow dance with the fiddle, often only one half of the strophe.

## Rule room

**Fixed 50% / free 50%.** The shared value. Fixed: the kontra's compass and chord size, the bass's role, the entry at a new tune as a declared choice. Free: every inversion, the bass's notes between the pillar notes, where the band rests.

## Checks needed

| Check id | What it measures | Default here | Threshold source | Rules |
|---|---|---|---|---|
| `parts.kontra_voicing` (new) | kontra notes inside MIDI 55-69 (48-74 for a declared four-string viola); share of chords that do not have 2-3 notes | none outside; at most 10%; error | Árendás 2018; tolerance hand-tuned | R1 |
| `bass.follows_chart` | chord onsets where the bass plays the root | at least 70%; warn | Szalay 2021; hand-tuned | parts.general.R4 |
| `clarity.lowmid_crowd` | sources within 10 dB at 150-400 Hz | more than 3; warn | hand-tuned | parts.general.R6 |
| `parts.parallels` | | off | shared default | parts.general.R9 |
| `parts.range`, `parts.low_interval_limit`, `parts.chart_fidelity`, `parts.lead_clearance`, `parts.voice_motion`, `clarity.masked_share`, `clarity.role_empty`, `parts.vocal_window` | as shared | shared | shared | parts.general |

## Sources

[reference.md](reference.md) "Sources".
