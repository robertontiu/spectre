# Cool jazz: Parts (genre config)

Adds to [docs/steps/parts.md](../../steps/parts.md). **The main step of this genre** ([workflow.md](workflow.md)): what is written around the head is what makes the record cool jazz. The bass is in this layer.

## What is written here

1. **The counter-line.** A second melodic voice against the head: it moves where the head rests or holds, and rests or holds where the head moves (parts.general.R11). In "Move" the trumpet and alto carry the melody while baritone saxophone and tuba provide counterpoint and trombone and French horn supply the harmonies [V: Wikipedia "Birth of the Cool"]. In a pianoless quartet the second horn's line is the whole accompaniment above the bass: "improvised contrapuntal textures free from the rigid confines of a piano-enforced chordal structure" [V: Wikipedia "Gerry Mulligan"]. Here that line is written in Parts and performed in Performance.
2. **Paired and harmonised horns.** Two horns on the head in unison or octaves; or all the horns moving in one rhythm in close harmony under the melody (the Thornhill and Evans sound: horns voiced together instead of sections answering each other; "Jeru" uses a unison horn sound with rich harmony) [V: "Birth of the Cool"].
3. **Guide-tone lines.** A support voice on thirds and sevenths, moving by step, root or fifth under held notes, played soft and without vibrato. Spectre's first jazz track found this for its saxophone duet, about 9 LU under the lead, and the owner called the blend "top notch" [R: LESSONS.md, session 021].
4. **Backgrounds behind solos.** Held guide tones or a soft rhythmic figure for the horns that are not soloing; they enter late in a solo and stay under it.
5. **The bass.** Walking quarters: chord tones on beats 1 and 3, approach notes on 4; or a two-feel (half notes, a skip on the "and" of 2 or 4); dead notes and rakes into the downbeat as grace notes [R: reference.md "Per player", "Ghost notes"]. Placement within a few ms of the ride (Hofmann et al. 2017: about 2 ms) [R].
6. **Comping, if a chordal instrument is cast.** Sparse and soft: three-note shells and rootless voicings, the Charleston (beat 1 and the "and" of 2), anticipations on the "and" of 4, short stabs; it lays out under a written horn passage [R: reference.md "Per player"; Levine 1995 via reference.md].
7. **Ensemble kicks**: the horns, the comper and the drums hit an anticipation together, mostly in the out head [R: reference.md "Fills, kicks and trading"]. Fewer and softer here than in the swing combo [I].

## How to work (genre method)

- Write the counter-line **after** reading the head's rests: mark every hole of two beats or more, and start there.
- Then check the vertical result: on each chord's first beat, do the bass, the head and the counter-line together state the root and the third (or the seventh)? With no piano they must (R9).
- Then the harmonised passages: melody on top, the other voices close under it, inner voices moving by step.
- Bass last, against everything, and then one more pass over the counter-line where the bass has taken its note.

## Shared rules, configured

| Rule | Value here | Source |
|---|---|---|
| parts.general.R2, low interval limits | as shared (a fifth from C3, a minor third from F3); applies to tuba, baritone and trombone pairs | shared, hand-tuned |
| parts.general.R3, chart fidelity | with a chordal instrument: as shared (95% of spans). With `chordal: none`: the third (or suspension) present in at least 70% of chord spans, the seventh not required; foreign pitch classes as shared, with the tension table of [harmony.md](harmony.md) and notes marked `approach` or `passing` exempt | [I]: three pitched voices cannot hold every defining tone; values hand-tuned |
| parts.general.R4, the bass | walking and two-feel styles: root or chart bass note on at least 60% of chord onsets (75% with `chordal: none`), and a chord tone on at least 85% of beats 1 and 3 | chord tones on 1 and 3, approach notes on 4 [R: reference.md "Per player", from Wikipedia "Walking bass"]; the shares are hand-tuned |
| parts.general.R5, lead clearance | 10% as shared; unison and octave pairs are declared doublings | shared |
| parts.general.R6, low-mid crowd | at most 4 sources within 10 dB at 150-400 Hz; a nonet's low brass will touch this: warn | shared, hand-tuned |
| parts.general.R7, voice motion | at most 2.5 semitones per voice (shared) for comping and harmonised horn passages | shared, hand-tuned |
| parts.general.R8 (`vocal_ready`) | as shared | shared |
| parts.general.R9, parallels | off: parallel motion is the sound of a harmonised horn line | [V: "Birth of the Cool" (unison harmonies)] |

## Rules

- **parts.jazz_cool.R1** [tool] The bass uses the placement Groove declared for the ride, within ±5 ms, and plays four quarters (walking) or two half notes (two-feel) per 4/4 bar as its basic rhythm in the sections the form marks that way, with at most the threshold share of other bars (fills, pedal points, written figures). *Check:* `groove.feel_declared` (applied to the bass track at Parts) and `parts.bass_style`. *Source:* the bass within about 2 ms of the ride (Hofmann et al. 2017) [R: reference.md "Placement around the beat"]; walking and two-feel [R]; ±5 ms and the 25% share are hand-tuned.
- **parts.jazz_cool.R2** [tool] A part declared `counter` is independent of the lead: at most 50% of its onsets coincide with a lead onset, and where both move at the same instant they move in contrary or oblique motion at least half the time. *Check:* `parts.counter_independence`. *Source:* counterpoint as independent lines [B: Dobbins, *A Linear Approach*; species practice]; counter-melodies fall in the lead's gaps [R: producer-workflow.md 5]; both shares are hand-tuned.
- **parts.jazz_cool.R3** [tool] In a passage declared `harmonised`, the voices share the melody's rhythm (at least 90% of onsets together), the melody is the top voice unless a crossing is declared, and no two adjacent voices are more than an octave apart. *Check:* `parts.block_voicing`. *Source:* horns voiced together, moving as one [V: "Birth of the Cool"]; close spacing [B: Rayburn Wright 1982; Nestico]; values hand-tuned.
- **parts.jazz_cool.R4** [tool] Wind parts other than the lead stay in their middle bands (the bands of [melody.md](melody.md) R1; for trombone E3-F4, French horn C3-C5, tuba as a line voice F2-F3, flute C5-C6: hand-tuned) in at least 80% of their notes. *Check:* `melody.tessitura`, applied to wind parts. *Source:* middle registers [V: Carnegie Hall]; the saxophone and trumpet bands measured [R: reference.md]; the others hand-tuned from instrument ranges [B: Adler].
- **parts.jazz_cool.R5** [judge] Under every head statement at least one pitched part besides the bass has a stated function among counter-melody, harmonised line, guide-tone line, or answer and fill, and it plays in that statement. A head accompanied only by bass, drums and comping fails unless the palette has a single line instrument. *Source:* [V: the sources in [workflow.md](workflow.md), "Parts is written counterpoint"].
- **parts.jazz_cool.R6** [judge] Backgrounds behind a solo are subordinate: they enter after the solo has begun, they are simpler than the head's counter-line (longer notes or a repeated figure), and the ledger marks them for Performance as non-exposed. *Source:* backgrounds [B: Nestico; Rayburn Wright 1982 via reference.md]; [I] for the floor.
- **parts.jazz_cool.R7** [judge] With a chordal instrument cast, it rests or thins in every passage declared `harmonised` or `counter` for three or more horns, or the ledger says why it stays. *Source:* two harmonic layers at once clash [R: reference.md "Why one comper"]; [I] for extending it to the horn choir.
- **parts.jazz_cool.R8** [guide] Guide tones by step: thirds and sevenths are the shortest path between chords, and a line made of them harmonises anything. *Source:* [B: Levine 1995]; [R: LESSONS.md 021].
- **parts.jazz_cool.R9** [judge] With `chordal: none`, the ledger names, per section, which voice carries the guide tones (the thirds and sevenths), and the `parts.chart_fidelity_by_chordal` result for that section is not below the configured share. *Source:* the pianoless texture [V: Wikipedia "Gerry Mulligan"]; [I] for the floor.
- **parts.jazz_cool.R10** [guide] Pair by register and trade the pairs: trumpet with alto, trombone with horn, baritone with tuba; then, for one chorus, trumpet with baritone two octaves apart. *Source:* [V: "Birth of the Cool"]; the trade is [I].
- **parts.jazz_cool.R11** [guide] Comping answers the lead phrase by phrase and says less than it could: one or two placed chords a bar under the head (parts.general.R15). *Source:* [R: reference.md]; "quiet rhythm sections" [V: Columbia Jazz Glossary].
- **parts.jazz_cool.R12** [guide] Let the bass leave the walk once: a pedal under the bridge, a written unison with the baritone, two bars out. *Source:* [I]; form.general.R14.
- **parts.jazz_cool.R13** [guide] Write for the soft dynamic: close position in the middle register blends at piano; open voicings and high leads need force to balance. *Source:* [B: Adler; Rayburn Wright 1982]; parts.general.R17.

## Rule room

**Fixed 50% / free 50%**, as shared (tested as bounds). Fixed as bounds: the bass's placement and basic rhythm, the independence of a declared counter-line, the shared rhythm and spacing of a harmonised passage, the middle bands of the winds, a stated function for a part under every head statement, backgrounds subordinate to the solo, a chordal instrument that thins under three or more horns, a named guide-tone voice with `chordal: none`. Free: every note of every line, which function goes where, the voicings. First value; derivation of the shared values: [control-run1-analysis.md](../../v2/control-run1-analysis.md).

## Checks needed

| Check id | What it measures | Default here | Threshold source | Rules |
|---|---|---|---|---|
| `groove.feel_declared` | the bass track's placement against the ride's declared placement | within ±5 ms; error | Hofmann et al. via reference.md; tolerance hand-tuned | R1 |
| `parts.bass_style` (new) | share of bars in `walking` sections with four quarter-note onsets, and in `two_feel` sections with onsets on 1 and 3 | at least 75% of bars; warn | hand-tuned | R1 |
| `bass.chart_by_chordal` (`bass.follows_chart` off) | root or chart bass note on chord onsets; chord tone on beats 1 and 3 | at least 60% (75% with `chordal: none`); at least 85%; warn | hand-tuned | parts.general.R4 |
| `parts.counter_independence` (new) | for parts declared `counter`: share of onsets coinciding with lead onsets; share of contrary or oblique motion among simultaneous moves | at most 50%; at least 50%; warn | hand-tuned | R2 |
| `parts.block_voicing` (new) | for passages declared `harmonised`: share of onsets in rhythmic unison; the melody as top voice; largest gap between adjacent voices | at least 90%; top unless declared; at most 12 semitones; warn | hand-tuned | R3 |
| `melody.tessitura` | wind parts against their middle bands | at least 80%; warn | measured for saxophones and trumpet; others hand-tuned | R4 |
| `parts.chart_fidelity_by_chordal` (`parts.chart_fidelity` off) | as configured above | 95% of spans, or 70% for the third (or suspension) with `chordal: none`; error | hand-tuned | parts.general.R3 |
| `parts.range`, `parts.low_interval_limit`, `parts.lead_clearance`, `parts.voice_motion`, `clarity.masked_share`, `clarity.role_empty`, `clarity.lowmid_crowd`, `parts.vocal_window` | as shared | shared | shared | parts.general |
| `parts.parallels` | | off | config above | parts.general.R9 |

## Sources

[V] Wikipedia "Birth of the Cool", "Gerry Mulligan"; Carnegie Hall "Cool Jazz"; Columbia Jazz Glossary. [B] Dobbins, *Jazz Arranging and Composing: A Linear Approach*; Nestico, *The Complete Arranger*; Rayburn Wright, *Inside the Score* (1982); Levine 1995; Adler. [R] [reference.md](reference.md); docs/LESSONS.md session 021; docs/v2/producer-workflow.md 5.
