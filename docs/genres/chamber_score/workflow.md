# Chamber score: workflow

Genre id `chamber_score`. Family: the score model ([producer-workflow.md](../../v2/producer-workflow.md) 2.3, 6). Evidence labels: [README.md](README.md).

## The verified order

`B → Song[H+M] → F → A → (P) → X → Mix → Holistic → Master`

This is the V2 2.2 row, unchanged. **Groove and Detail are skipped.**

| # | Step | Weight | Layers written | What it does here |
|---|---|---|---|---|
| 1 | brief | full | `brief` | the scene and feeling; the strand; **the ensemble as a small family of instruments**; meter and tempo pocket (proposed) |
| 2 | song (merge: harmony + melody) | full | `harmony`, `melody` | one theme a child could sing, with its chart: A, the variant A', a contrasting B. A short score. Locks tempo, key and meter |
| 3 | form | full | `form` | theme and variations (or an ostinato with shifting layers); the tempo map with its ritardandi; the one swell; the ending |
| 4 | parts | full, **the main step** | `parts` | orchestration: who carries the theme in each section, doublings, the waltz bass and chords, pizzicato, guitar, the string layers of the swell, the bass, any light percussion |
| 5 | palette | light | `palette` | the source, articulation set and preset for each role Parts assigned |
| 6 | performance | full, heavy | `performance` | phrasing, dynamics, rubato at phrase ends, articulation (staccato for the moment, legato for the memory) |
| 7-9 | mix, holistic, master | full | `mix`, any, `master` | |

**Merge:** `song` = `[harmony, melody]` ([docs/steps/song.md](../../steps/song.md)). **Skipped:** `groove`, `detail`. **Light:** `palette`.

## Where the skipped steps' content goes

| Content | Owner here | Why |
|---|---|---|
| The pulse: waltz bass and chords, pizzicato, guitar strums | Parts | "No drum kit, no backbeat; the pulse lives in bass, chords and plucks" [R: reference.md "The shared core" 6] |
| Light percussion, if any (brushes on a swing passage, a shaker, claps from a few hands, feet) | Parts, in the `parts` layer | [R: mix.md "No drum kit"]; ownership to be confirmed ([README.md](README.md) open issue 2) |
| Time feel of the accompaniment (staccato accents on beats 2 and 3) | Parts (the notes) and Performance (the articulation) | [R: parts.md "Instruments and roles"] |
| Transitions | Form (tempo ramps, a theme cut mid-phrase), Parts (a harp glissando, a cymbal swell, a layer entering), Performance (the swelling bow) | "In jazz, folk and chamber [detail] is not separate: ... transitions are the orchestration" [R: producer-workflow.md 3; inferred there] |
| A change of room between sections | Mix | [R: mix.md "One room, chosen"] |

## Evidence for the row

- **The score model:** sketch, then orchestration ("his sketch is turned over to an orchestrator, who fills out the parts"), then the mockup performance [R: producer-workflow.md 2.3: Karlin & Wright; Film Independent; Sound On Sound]. *Flow* (2024) began as looping sketches that were orchestrated later [R: reference.md G, row 4].
- **Theme before orchestration.** The reference cue is three 16-bar variants of one theme with one harmony, recoloured section by section [R: reference.md "Configuration", Form: the AAU thesis on "Married Life"].
- **Form with the tempo map, before the parts.** The story is told by tempo, density and dynamics of the same theme ("the sorrow comes from slow tempo, low dynamics and a thinner texture, not from minor chords") [R: reference.md]. Density is then written by Parts into a plan that exists.
- **Orchestration is the main step, and it is the mix.** "Here orchestration is the mix": doublings and register spacing do what EQ does elsewhere [R: [parts.md](parts.md)].
- **Palette light and late: partly confirmed, with one shift.** Which sample and articulation plays a part is decided after the part is written [R: producer-workflow.md 6]. But the **family of instruments is chosen before the theme** in the European school: Desplat and his director "try and create first an instrumentarium", and only "then we decide together if it's a dark melody, a happy melody, no melody" [V: Reuters, 2014-02-05, via Yahoo]; a score built on "solely the wood instruments" [R: reference.md A]. In v2 that early choice is the Brief's `ensemble` field ([brief.md](brief.md) R3). The row does not change.
- **Not verified:** a Variety article (2009) on the composer and orchestrator of the reference cue describes orchestration as "very much a refining process"; the page could not be opened (paywall redirect), so the quote rests on a search summary.
- **Groove skipped:** the shared core, item 6 [R]. **Detail skipped:** inferred in the workflow research; consistent with a genre whose masters use no effects and whose transitions are played.

## Loop-backs

| From | To | Why | Evidence |
|---|---|---|---|
| parts | harmony | voice leading: an inner line wants a different chord tone or inversion | V2 2.2 [R] |
| performance | parts | a phrase needs a different articulation set, a doubling removed, a line re-registered | V2 2.2 [R] |
| mix | parts | a crowded 150-400 Hz or an empty top octave is fixed by orchestration (thin the doublings, move one up an octave, cast a brighter colour), not EQ | [R: mix.md "Where Spectre stands"; LESSONS.md session 015] |
| performance | form | a ritardando or a held chord needs the tempo map changed; Form owns tempo | [I]; **proposed addition to the V2 row** |
| palette | parts | the chosen instrument cannot play the part as written (a 6 s note ceiling, no legato) | [R: LESSONS.md session 015, engine quirks]; [I] as a loop-back |

## Priority between steps (the tie-breaker, V2 7.3)

1. **melody** (one theme carries the whole piece [R: form.md "The idiom"]);
2. **form** (tempo, density and dynamics are the story [R]);
3. **parts** ("orchestration is the mix": Parts beats Mix by the genre's own sources [R: parts.md]);
4. **performance**;
5. **harmony**;
6. **palette**;
7. **mix**;
8. **master**.

The places of 4-6 are [I].

## Where the bass lives

**Parts** (V2 2.1). The bass is a voice of the ensemble: celli (pizzicato or bowed), the piano's bottom octave, a pizzicato double bass "only where the waltz needs a floor" [R: parts.md]. There is no sub and no 808: "Don't chase the sub with an 808-like bass" [R: master.md].

## Strands and what changes

| `strand` | What changes |
|---|---|
| `default` (the blend: a score frame with a neo-classical piano at its centre) and `score` (any school) | the row as written |
| `piano` (felt and neo-classical piano) | the piano's sound and room are most of the record, so Palette is not light: choose the piano, felt and distance right after the Brief [I]. Form may be an ostinato with shifting layers and no climax. Its own master target |

## Model notes

- **Count musical bars.** In 3/4 a waltz bar is 12 steps; write patterns of 3 engine bars (4 waltz bars) ([form.md](form.md)).
- **Dynamics are automation.** `strings_section` level barely follows velocity; section `auto` `gain_db` applies over the section's span, so the previous section's tails get the new gain [R: LESSONS.md session 015].
- **The piano's notes are capped at 6 s** and click on a long final chord: release it earlier [R: LESSONS.md session 015].
- **The key detector and the tempo estimate are unreliable** on this genre (rubato, triple meter, borrowed chords) [R: reference.md]: trust the layers.
