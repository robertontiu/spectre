# Step 3: Harmony

The changes: the key plan, the progression, the harmonic rhythm, and the chord form of one chorus or section. The output is a **chord chart**, nothing an instrument could play yet. How each instrument voices the chart belongs to Parts (V2 2.1).

Conventions: [README.md](README.md). Written together with a melody, this step runs as the Song merge: read [song.md](song.md) too.

## What the step owns

- **Writes:** the `harmony` layer: key and mode per section, the chords bar by bar (symbol, start beat, length; a bass note only where the chart means an inversion or a pedal), the harmonic rhythm, the chord form of each distinct section.
- **Reads:** the brief; the melody layer where the melody comes first (given tunes, the folk genres, caroling).
- **Does not:** write voicings, registers, doublings or rhythms of accompaniment (Parts); write a bass line (Groove or Parts), **except where the genre's workflow puts the bass in Harmony** (caroling: the bass is a voice of the harmonisation, V2 2.1): then it writes the chart and one bass line, and nothing else that sounds; decide the order and number of sections (Form). It may state the chord form of *one* verse, chorus or loop.
- **Locks** tempo and key if it is the workflow's first musical step.

## How to work

**What harmony does.** It sets up a home, leaves it and comes back, and the listener feels the distance. Tension in tonal music can be modelled as the distance of a chord from the tonic plus its dissonance plus unresolved melodic pull, and that model predicts listeners' tension ratings well [R: PRODUCTION.md 4c, Lerdahl 2001; Lerdahl & Krumhansl 2007]. Harmony is one of the weaker contributors to moment-to-moment tension next to loudness and note density [R: PRODUCTION.md 4c, Farbood 2012], but it is the one that says where "home" is, so the rest of the track's rises and returns hang on it.

1. **Decide which kind of harmony the track has.**
   - *Functional:* chords have roles (tonic, pre-dominant, dominant) and progressions point at cadences. Pop, jazz, chorale writing.
   - *Modal or loop-based:* a short cycle that turns without resolving, or a mode over a centre. Much rock and pop harmony is of this kind: the corpus has many IV and ♭VII chords and far fewer dominant-to-tonic moves than common-practice music [B: de Clercq & Temperley 2011]. "A loop rarely resolves fully; the unresolved loop is the engine" [R: CRAFT.md 4].
   - *Static:* one root, a drone, a pedal. Techno, psytrance, much folk. The harmony layer is then a few lines, and that is correct.
2. **Choose the key from the lead's register** (or accept the brief's proposal) and the mode from the feeling. Mode is among the strongest cues to perceived emotion [R: CRAFT.md 4].
3. **Set the harmonic rhythm before the chords.** How often the harmony changes is felt as much as which chords they are. Chord changes are one of the main cues by which listeners find the bar line: changes are expected on strong beats [B: Lerdahl & Jackendoff 1983; Temperley 2001]. A change off the strong beat is an anticipation or a syncopation and should be meant. Faster harmonic rhythm raises energy; slowing it into a section end prepares the cadence.
4. **Write the form of one section.** In phrase units of 2, 4 or 8 bars. Mark where it cadences and how strongly: a full close ends things, a half close or an unresolved last chord throws the listener forward.
5. **Think in lines even though the chart is vertical.** Good progressions move by small steps between chords: efficient voice leading is a feature shared by nearly all Western tonal styles [B: Tymoczko 2011]. The chart's root motion (fifths, steps, thirds) and its implied bass line can be read off the symbols. If no instrument could connect two chords smoothly, Parts will inherit the problem.
6. **Spend surprise deliberately.** Chords are rated most pleasant when they deviate from expectation in a context where the listener felt sure, or confirm it where the listener was unsure [R: PRODUCTION.md 4, Cheung et al. 2019]. So: build a pattern the ear can predict, then break it once, where it matters. Enjoyment of chord progressions rises with complexity up to a point and then falls [R: PRODUCTION.md 4, trance]. One borrowed chord in a plain loop does more than colour on every bar.
7. **Where a melody is given, harmonise it; do not bend it.** The tune's notes are fixed; find chords whose tones sit under its strong beats, and treat the rest as passing notes. Reharmonising under a fixed melody is a normal craft (chorale harmonisation, jazz reharmonisation) [R: producer-workflow.md 4].

## Rules

- **harmony.general.R1** [tool] The chart is complete: every bar of every section form it declares has a chord (or an explicit `N.C.` or drone), each section states its key and mode, and chord lengths sum to the section's bars. *Check:* `harmony.chart_complete`. *Source:* V2 2.1 (the layer is a chord chart) [R].
- **harmony.general.R2** [tool] Every chord symbol parses to a root and a quality the engine knows. *Check:* `harmony.symbols_valid`. *Source:* engine chord notation, MANUAL.md [R].
- **harmony.general.R3** [tool] The harmony layer holds no voicings: no octaves, no per-instrument notes, no rhythms shorter than the chord's own length. The one exception is the bass voice of a genre whose bass home is Harmony: a single monophonic line on a bass track (octave-specific, since it is a line and not a voicing). No second voice, no chords in it, no other instrument. *Check:* `harmony.no_voicings`. *Source:* V2 2.1, "Voicings moved from Harmony to Parts" and "Where the bass belongs" [R]; the bass is written with the chords in chorale harmonisation [R: docs/genres/caroling/workflow.md].
- **harmony.general.R4** [tool] Chord changes start on a strong metric position (the downbeat or the half-bar in 4/4, where the genre sets the list; in any other metre the start of each of the metre's groups: the downbeat in 3/4, the two dotted quarters of 6/8, the 2+2+3 of a 7/8), unless the chord is marked `anticipation`. The number of changes per bar stays inside the genre's range. *Check:* `harmony.rhythm`. *Source:* harmonic change as a cue to metre [B: Lerdahl & Jackendoff 1983; Temperley 2001]; the default positions and range are hand-tuned.
- **harmony.general.R5** [tool] Each section form's length is a multiple of the genre's phrase unit (default 4 bars, counted in bars of the chart's metre), unless the section is marked `irregular` with a reason. *Check:* `harmony.phrase_grid`. *Source:* phrase structure in 4- and 8-bar units across the genre docs [R: CRAFT.md 6; PRODUCTION.md 4c]; a default, hand-tuned.
- **harmony.general.R6** [tool] Where a melody layer exists, its notes on strong beats are tones of the chord under them, or tensions the genre config allows on that chord quality, in at least the threshold share of cases. *Check:* `melody.chord_fit` (shared with Melody). *Source:* chord-tone placement on strong beats [B: Perricone 2000; Levine 1995]; the 70% default is hand-tuned.
- **harmony.general.R7** [tool] If this is the workflow's first musical step, its ledger block locks tempo and key. *Check:* `ledger.tempo_key_lock`. *Source:* V2 2.1 [R].
- **harmony.general.R8** [tool] A given melody is unchanged: the melody layer's pitches and rhythm are identical before and after this step. *Check:* `scope.layer_ownership` (the ownership diff). *Source:* V2 section 5; LESSONS.md session 021 [R].
- **harmony.general.R9** [judge] The chart has a home and uses it: a tonic or modal centre is stated, is heard at the start or end of the main section form, and the form's last chord either returns to it or is named in the ledger as a deliberate non-resolution. *Source:* tension as distance from the tonic [R: PRODUCTION.md 4c, Lerdahl]; "the unresolved loop is the engine" [R: CRAFT.md].
- **harmony.general.R10** [judge] Cadences and phrase ends coincide: where the chart marks a section or phrase end, the harmony arrives somewhere (a close, a half close, a held chord, a turnaround) and does not simply stop mid-pattern; where the brief's form has a hierarchy, the strongest close is at the end of the largest unit. *Source:* [B: Caplin 1998; Schoenberg 1967].
- **harmony.general.R11** [judge] Every change of key or mode between or inside sections is either prepared in the chart (a pivot chord shared by both keys, a common tone, a dominant of the new key, a sequence) or named in the ledger as a deliberate cut. *Source:* PRODUCTION.md 4b recalibration 2026-11-27; LESSONS.md "A device keeps the meaning the track taught it" [R].
- **harmony.general.R12** [judge] If the ledger names a harmonic surprise, the chart contains it, and the bars around it repeat a pattern stated at least twice before it. A chart with a new chord colour in most bars and a named "surprise" among them fails. *Source:* Cheung et al. 2019 via PRODUCTION.md 4 [R].
- **harmony.general.R13** [guide] Prefer root motion the ear can follow: fifths, steps, thirds. Let the implied bass line be a melody of its own; use inversions to make it step. *Source:* [B: Piston, *Harmony*; Tymoczko 2011].
- **harmony.general.R14** [guide] Complexity serves the feeling. Sevenths and ninths give warmth or "subtle sadness" without melodrama; a triad can be the strongest chord in the track. *Source:* CRAFT.md 4 [R].
- **harmony.general.R15** [guide] Use harmonic rhythm as a dynamic: hold a chord to make room, speed up the changes to push, slow them into a close. *Source:* [B: Piston]; [I].
- **harmony.general.R16** [guide] A harmonic surprise lands only if every part turns on that beat. Note it for Parts as an open item, so no pedal or ostinato is left on the old chord by accident. *Source:* LESSONS.md session 018 [R].
- **harmony.general.R17** [guide] Give damage or colour one cause: one foreign note that travels (a drone, then the bass, then the harmony, then the melody) means more than several unrelated alterations. *Source:* LESSONS.md session 011 [R].
- **harmony.general.R18** [guide] In modal and static harmony, keep out the chords that would turn the mode into a key (a strong dominant drags a Dorian vamp to minor). Movement then comes from the bass, the upper structure and the texture, not from the changes. *Source:* [B: Levine 1995, modal harmony]; [I].
- **harmony.general.R19** [guide] Where the tune is given, harmonise under its strong beats, keep the roots and functions the tradition expects on their bars, and colour inside that. *Source:* docs/genres/jazz_cool/README.md "Harmony" [R].

## Rule room

**Fixed 50% / free 50%.** First value; evidence: hand-tuned.

The fixed share is the genre's harmonic frame (chord vocabulary, harmonic rhythm band, the section form's length) and the chart's formal validity. Free: the progression itself, the key plan and where the one surprise falls.

The control gave the whole chart, so 024-027 say nothing about writing one. They do show that a given chart is held exactly (4 of 4), so locking this layer for later steps is safe. A genre config states its own value; one above this needs a reason line. Derivation and limits: [control-run1-analysis.md](../v2/control-run1-analysis.md), section 7.

## Common failures

- **A chord per bar, all root position, forever**: nothing for the form to work with.
- **Colour everywhere**: every chord extended or borrowed, so nothing is a surprise.
- **A progression that never touches home**, by accident and not by design.
- **A key change with nothing leading to it** (a lift before the last chorus that is only a habit: LESSONS.md session 012).
- **A chart that fights the given melody** on strong beats.
- **Voicings smuggled into the chart**, so Parts has nothing to decide and the ownership diff fails later.
- **Harmony over-written for a genre that wants one chord.**

## Ledger block

- **Decisions:** key and mode; the kind of harmony (functional, modal, static); the progression of each section form in symbols; harmonic rhythm; the surprise, if any, and where.
- **Locked:** key (and tempo, if first); the chord forms; the placement of the named surprise. Melody, Parts and Performance build on these. A melody that wants a different chord queues Harmony (the commonest loop-back in song writing: producer-workflow.md 4).
- **Open items:** chords Parts must turn on together; alternatives the melody may choose between, if any.
- **Render and readout:** a plain block-chord render of the chart on a neutral instrument, if rendered; check results.

## Views (V2 6.1)

- **Chord chart:** the symbols on the bar grid, section by section.
- **Chroma over time:** of the block-chord render (or of the notes), to confirm the chart sounds as written and to see key areas.

## Checks needed

| Check id | What it measures | Default | Threshold source | Rules |
|---|---|---|---|---|
| `harmony.chart_complete` | every bar of each declared section form covered (whole bars of the chart's metre: [README.md](README.md) "Metre"); key and mode present per section; lengths sum | error | V2 2.1 | R1 |
| `harmony.symbols_valid` | every symbol parses with the engine's chord parser | error | MANUAL.md | R2 |
| `harmony.no_voicings` | the layer has no octave-specific chords, no per-instrument fields, no notes; where the workflow's bass home is Harmony (or `bass_voice` is set), one monophonic line on one bass track is allowed | error | V2 2.1 | R3 |
| `harmony.rhythm` | share of chord onsets on the strong positions (unmarked ones); changes per bar of the metre | 100% of unmarked onsets on beats 1 or 3 in 4/4, on the group starts in another metre (`strong_by_metre` sets a genre's own); at most 2 changes per bar; error and warn | sourced tendency, hand-tuned values | R4 |
| `harmony.phrase_grid` | each section form's bar count, in bars of its metre, modulo the phrase unit | multiple of 4; warn | hand-tuned | R5 |
| `melody.chord_fit` | share of melody notes on strong beats that are chord tones or allowed tensions of the chord sounding there | at least 70%; warn | hand-tuned | R6 |
| `ledger.tempo_key_lock` | see [brief.md](brief.md) | error | V2 2.1 | R7 |

## Sources

- [R] docs/PRODUCTION.md 4 (Cheung et al. 2019), 4b (key changes and preparation), 4c (Farbood 2012; Lerdahl 2001; Lerdahl & Krumhansl 2007); docs/CRAFT.md 4; docs/genres/jazz_cool/README.md "Harmony"; docs/LESSONS.md sessions 011, 012, 018, 019, 021; docs/v2/producer-workflow.md 3-5.
- [B] F. Lerdahl, R. Jackendoff (1983), *A Generative Theory of Tonal Music* (harmonic rhythm among the metrical preference rules); D. Temperley (2001), *The Cognition of Basic Musical Structures*, MIT Press.
- [B] D. Tymoczko (2011), *A Geometry of Music*, Oxford UP (efficient voice leading among five features shared by tonal styles).
- [B] T. de Clercq, D. Temperley (2011), A corpus analysis of rock harmony, *Popular Music* 30(1): 47-70.
- [B] W. Piston, *Harmony*; A. Schoenberg (1967), *Fundamentals of Musical Composition*; W. Caplin (1998), *Classical Form*, Oxford UP (cadence and phrase function); M. Levine (1995), *The Jazz Theory Book*; J. Perricone (2000), *Melody in Songwriting*, Berklee Press.
