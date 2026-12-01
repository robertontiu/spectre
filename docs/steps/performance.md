# Step 8: Performance

*How* it is played: phrasing, articulation, timing feel, ornaments, breath, dynamics, and the tone moving over time. **The lead comes first**, then exposed ensemble lines. Improvised solos are created here. The lead is an instrument by default, a voice only when the prompt asks (V2 section 9).

Conventions: [README.md](README.md).

**Why this step exists.** A score played exactly as written gives a "dull, machine-like performance" [V: KTH performance rules, introduction]. Everything a musician adds to the notes is this step's work, and it is where most of the risk of a correct but lifeless track sits (V2 2.1). The Melody step can be perfect and the track still dead. This doc therefore asks one question of every exposed line: **what would a good player do with these notes that the notes do not say?**

## What the step owns

- **Writes:** the `performance` layer: per exposed line, the timing offsets, note lengths as played (articulation), velocities and dynamics curves, ornaments and inflections (grace notes, slides, bends, scoops, falls, turns), vibrato and tone controls over time, breaths and the gaps they need. The notes of improvised solos. In machine genres: the automation rides that are the track's expression (techno merges this step with Detail).
- **Reads:** everything, above all the melody, the groove's declared feel, the palette (what the instrument can do: its articulation set) and the brief's feeling.
- **Does not:** change a composed pitch or note value of the melody (queue Melody if a phrase is unplayable or leaves no breath); change the rhythm section's feel (Groove); add risers, effect fills and transitions (Detail); set levels (Mix).

## The model: five sources of expression

Research on performance describes expression as several components at once, summarised in the GERM model and its extension [V: Juslin, Friberg & Bresin 2002; Juslin's later five-part version, through secondary summaries]:

| Component | What it is | What to do about it |
|---|---|---|
| **G**enerative rules | variation that makes the *structure* clear: phrase shape, grouping, accents on important notes | the main work: sections 1-3 below |
| **E**motion | cue patterns that carry a specific feeling: tempo, level, articulation, timbre, attack | section 4: check the cues against the brief |
| **R**andom variability | the small unevenness of human motor control | a little, structured, never the main source (section 3) |
| **M**otion | timing shapes that resemble physical movement: a ritardando like a runner slowing | phrase and track endings |
| **S**tylistic unexpectedness | a deliberate local departure from what the style predicts | one or two, on purpose (section 7) |

The KTH rule system, built by analysis-by-synthesis with musicians, shows that such rules can be written down: **differentiation rules** enlarge the differences between scale tones and between note values; **grouping rules** show which notes belong together and mark phrase boundaries with micropauses and lengthened notes; **ensemble rules** keep parts together. Each rule has a quantity; medium quantities sounded best, and exaggerated or inverted ones sounded wrong [V: KTH, introduction]. That is the stance of this step: **every deviation from the written note has a reason in the structure or the feeling, and stays moderate.**

## How to work: the lead, in seven passes

Work on the lead first. Render and read after each pass.

### 1. Phrasing: find each phrase's goal

- Mark each phrase's **goal note**: usually its highest, longest or most harmonically charged note, often late in the phrase.
- **Shape toward it and away from it.** Players get louder and slightly faster toward the middle of a phrase and softer and slower at its end; tempo and loudness tend to move together ("the faster, the louder") [B: Todd 1992; the KTH phrase-arch rule; Palmer 1997]. In a track with a fixed grid the tempo arch becomes placement: the line leans forward into the goal and relaxes back after it, while the rhythm section holds.
- **Mark the boundary.** The last note of a phrase is a little softer and is followed by a micropause; the more important the boundary, the larger the mark [B: KTH punctuation rule; Palmer 1997].
- **Endings slow like something coming to rest.** A final ritardando follows the curve of a runner stopping [B: Friberg & Sundberg 1999]. Use it at real endings only.

### 2. Dynamics: no two notes equal, and not at random

- A phrase has a dynamic shape (pass 1). Inside it, **important notes are louder**: notes far from the chord or the key ("charged" notes), higher notes, and notes on strong beats [B: KTH melodic-charge, harmonic-charge and high-loud rules].
- **Short notes between long ones are lighter** as well as shorter (duration contrast) [B: KTH].
- **Track level:** the lead's loudest phrase and its softest should differ clearly, and the loudest belongs where the form's peak is.
- Shape velocity as a curve across the phrase; do not randomise it [R: CRAFT.md 1].

### 3. Timing feel: where the line sits against the band

- **A lead rarely sits on the grid, and its offsets have a pattern.** Measured jazz soloists play their downbeats about 30 ms late at 150 bpm and their offbeats on time with the rhythm section, and swing less (mostly under 1.5:1) than the ride cymbal; listeners rated versions with the delay as swinging more [R: JAZZ.md "The swing feel in numbers", Nelias et al. 2022; Friberg & Sundström 2002]. Each genre config gives its own numbers; the principle is general: **consistent placement, not scatter.**
- **Melody leads or lags on purpose.** In ensemble playing the melody voice is commonly offset from the accompaniment by some tens of milliseconds [B: Rasch 1979; Goebl 2001]. Playing behind reads relaxed, ahead reads urgent [R: CRAFT.md 1; LESSONS.md session 008].
- **Stay moderate.** Exaggerated microtiming is rated worse than none, and experts notice first [R: PRODUCTION.md 4, Senn et al. 2016].
- **Random variability is small and correlated.** If any is added, use drift that wanders and recovers over a phrase, never independent jitter [R: PRODUCTION.md 4, Hennig et al. 2011].
- **Rubato and floating** (ballads, chamber music, unmetered folk): phrases start and end freely around a steady band, or the whole ensemble breathes through a tempo map [R: JAZZ.md "Ballads"].

### 4. Articulation and attack: how notes begin, end and connect

- Decide for every phrase: **legato, detached, or mixed**, and why. Articulation is one of the clearest emotional cues: staccato and fast attacks read happy or angry by level, legato and slow attacks read sad or tender [B: Juslin & Laukka 2003].
- **Leaps and repeated notes get air.** A leap is commonly detached and a repeated note re-articulated with a small gap [B: KTH leap-articulation and repetition-articulation rules].
- Use the instrument's own articulation set (from the palette): slur and tongue on a wind instrument, bow changes on a string, pick and hammer on a guitar. A slur has no new attack; a tongued or bowed note does [R: MANUAL.md, sax and violin].
- **Check the cues against the brief** (the E of GERM):

  | Feeling | Tempo feel | Level | Articulation | Attack and timbre |
  |---|---|---|---|---|
  | tender | slow, relaxed | soft | legato | slow attacks, soft timbre |
  | sad | slow, late, slowing at ends | soft | legato | slow attacks, dull timbre, slow vibrato |
  | happy | forward, even | medium-loud | detached, light | fast attacks, bright |
  | angry | fast, pushed | loud | sharp, accented | abrupt attacks, harsh, bright |
  | fearful | uneven | soft, sudden changes | short | irregular; fast, shallow vibrato |

  [B: Juslin & Laukka 2003; Juslin 2001; the table is this doc's condensation and was not checked against the paper's table this session.] These are directions for the lead's playing, read with the brief's wrong feelings.

### 5. Ornaments and inflections

- An ornament **marks a note that already matters**: a phrase's goal, a long note, a cadence, a repeat that needs to differ. It is not sprinkled evenly.
- Use the idiom's ornaments and no others (the genre config lists them): grace notes, mordents, turns and trills; slides, bends, scoops, falls; ghosted and dead notes. The engine's instruments write many as articulations after the note [R: MANUAL.md, violin, sax].
- **Vary repeats.** The second statement of a phrase is the place for an added pickup, a changed ending, an ornament the first did not have.
- **Density is a dial with a genre setting**: nearly none in a trance lead, dense and essential on a lăutar violin (JOC_TIGANESC.md).

### 6. Tone over time

- **Long notes change while they last.** They swell or fade; vibrato arrives after the note has started and may widen; brightness follows loudness, since on most acoustic instruments playing louder strengthens the upper partials [B: instrument acoustics, for example Benade 1976; Sundberg 1987]. A long note with a fixed level and a fixed spectrum is the most audible sign of a machine.
- **Vibrato is a choice per note**, not a setting per track: on longer notes, delayed, at a rate near what singers and players use, about 5-7 per second [B: Prame 1994, mean near 6 Hz in ten singers; Sundberg 1987].
- On synthesized leads the same job is done by filter, pulse width, detune and glide moved by the phrase: the cutoff opening toward the goal note, glide into the notes that would be slurred [R: PRODUCTION.md section 6, item 4].
- **Colour is expressive range**: subtone at the bottom of the dynamic, edge or growl at the top, used at the form's extremes and not throughout [R: LESSONS.md sessions 017, 021].

### 7. Breath and silence

- A wind player or singer must breathe, and listeners hear phrases in breath lengths even on instruments that do not need air. **Leave the gap**, and where the instrument has one, let the breath sound be heard before exposed entries.
- **Rests are expression.** Starting a phrase late, leaving a beat empty after a strong statement, stopping short: each says something a note cannot.
- If the melody leaves no place to breathe, queue Melody. Do not shorten notes until the phrase is unrecognisable.

### Then: exposed ensemble lines

After the lead, every line a listener can follow by itself gets passes 1-4 at least: a counter-melody, a bass line in a sparse texture, a solo intro, a featured fill. Ensemble parts that play *together* share their phrasing: the same swell, the same release, entries a little spread, as real sections do (correlated, not identical) [R: PRODUCTION.md section 6, item 7].

### Improvised solos

A solo's notes are composed and performed in one act, so they are written here (V2 2.1).
- **Stay on the song.** A solo that drifted from the tune was heard as another piece until its beats sounded the tune's pitches again; "the freedom lives in the off-beats, rhythm, register and density; the peak is the song played louder" [R: LESSONS.md session 021].
- **Develop, do not string.** State an idea, repeat it, vary it, leave it; start sparse; one climb in density and register to one peak; then come down.
- **Breathe**, and let the rhythm section be heard in the gaps.
- **Fit the changes**: chord tones at the strong points, approach notes into them.

### Machine genres

Where the genre is grid-tight by nature (techno, most trance and psytrance), do not humanise the timing. The performance is in the **rides**: filter, resonance, decay, send and level moved by hand over 8-32 bars, accents, slides, and sounds that never repeat exactly (free-running phases, drift). "When a track is too tight, it can sound a little sterile and lifeless": offset the delay times, do not over-tighten [R: PRODUCTION.md 4, Corsten]. The genre config says which of the rules below it switches off.

### Lead modes

| Mode | This step |
|---|---|
| `instrument` | everything above, on the lead instrument |
| `vocal_ready` | no lead sounds in the mix. Export the guide melody (`exports/guide_melody.mid`) and a reference stem on a simple instrument; perform the exposed ensemble lines; keep fills between the vocal phrases (V2 section 12) |
| `voice` | "lead: voice": the voice replaces the instrument lead and the vocal docs plug in ([docs/voice/](../voice/)); instruments may answer between phrases |

## Which checks apply to which instrument

What an instrument can do decides what can be asked of it. The mechanical checks of this step read each lead's **family** and measure only the families a rule is about; a lead of another family is reported as not measured, never as a fail.

| Family | Examples | Breath (R4) | Long notes move (R5) | Shaped velocities (R1) | Articulation kinds (R3) |
|---|---|---|---|---|---|
| wind | sax, clarinet, flute, nai, brass | yes | yes | yes | yes: slur and tongue |
| voice | a sung lead, a wordless voice | yes | yes | yes | yes |
| bowed | violin, viola, cello, string section | no: a bow does not run out of air | yes | yes | yes: bow strokes, slurs, pizzicato |
| plucked | guitar, kokle, cobza, harp, plucked bass | no | no: nothing can change after the attack | yes | yes: note lengths, damping |
| struck | piano, cimbalom, bells, mallets | no | no | yes | yes: note lengths |
| organ | pipe and reed organs | no | no (the engine's organ has no swell) | no: no touch dynamics | yes: note lengths are its phrasing |
| bellows | accordion | no | yes: the bellows shape the note | yes | yes |
| drone | bagpipe, hurdy-gurdy | no: the bag or wheel does not stop | no | no | no |
| synth | synthesized leads | no | yes | yes | yes |

- **Where the family comes from:** the instrument type; for a bank instrument, the pool entry's or the definition's `family`, else a keyword in its name; or `palette.marks.family` (`{"lead": "wind"}`), which wins. An instrument the table cannot place is measured by every check except breath.
- **A rule that says "leave the gap" still holds as craft on every instrument** (pass 6 below): listeners hear phrases in breath lengths. Only the mechanical floor is limited to instruments that need air. Phrase gaps on the others are Melody's R5.
- **A genre changes the lists** in its `checks.json` (`families`, `exempt_insts`), with the reason in its config, like any other setting: a genre that wants a violin phrased in breaths adds `bowed` to the breath check.
- **Per instrument, not per track list:** two leads are measured as two lines (one lead's vibrato does not move the other's long notes; phrases are cut inside one instrument's line).
- The `[judge]` goals (R11-R16) apply to every lead; a goal about something the instrument cannot do (dynamics on an organ) is judged on what stands in for it, as the genre config says.

## Rules

- **performance.general.R1** [tool] The lead's dynamics are shaped: in at least the threshold share of its phrases the velocity (or level-curve) range inside the phrase is at or above the minimum, and velocities are not random: the correlation between a note's velocity and the next note's is positive. Leads without touch dynamics (organ, drone instruments) are not measured. *Check:* `performance.velocity_shape`. *Source:* phrase-level dynamics [B: Todd 1992; KTH phrase arch]; "shape velocity as a phrase, don't just randomize it" [R: CRAFT.md 1]. Calibrated on sessions 022-027: the first value of the range (0.15 on a 0-1 scale) was reached in only 18-25% of the phrases of the three best-ranked control runs, whose phrases are 5-7 notes long; at 0.05 the shaped leads reach 83-100%. The correlation is taken over the whole line (control runs 0.70-0.86; one flat published lead -0.12), since inside a phrase of a few notes it is noise. The 70% share and the 0.1 stay hand-tuned.
- **performance.general.R2** [tool] The lead's timing is neither dead nor loose: its performed onsets differ from the nominal grid positions (SD at or above the minimum, or a declared constant placement other than zero), stay at or below the genre's maximum, and where they vary they are structured (lag-1 autocorrelation at or above the threshold). *Check:* `performance.timing_feel`. *Source:* consistent placement and moderate size [R: JAZZ.md, Nelias et al. 2022; Senn et al. 2016]; structured variation [R: Hennig et al. 2011]; defaults (SD 4-25 ms or a declared placement; no onset beyond 60 ms unless marked rubato) are hand-tuned; the autocorrelation of 0.2 separates the weakest control run (0.08) from the other three (0.60-0.81) on sessions 024-027, two of which have an SD under 4 ms and pass by their declared placement. Grid-tight genres switch it off.
- **performance.general.R3** [tool] The lead uses more than one articulation: the ratio of sounding length to nominal length varies across its notes (at least two of the classes legato, normal, detached each hold at least the minimum share), or the instrument's articulation marks show at least two kinds. *Check:* `performance.articulation_variety`. *Source:* articulation as a structural and emotional cue [B: KTH; Juslin & Laukka 2003]; the 10% minimum share is hand-tuned.
- **performance.general.R4** [tool] Breath-limited leads breathe: for wind and voice leads (the family table above), no stretch of continuous sound exceeds the maximum without a gap of at least the minimum. Bowed, plucked, struck and keyboard leads are not measured. *Check:* `performance.breath`. *Source:* [I] from wind and vocal practice. The 10 s maximum is calibrated on the owner-ranked control runs (sessions 024-027): the longest unbroken stretch is 121.9 s and 16.8 s in the two weakest and 6.6 s and 4.6 s in the two best. The 250 ms gap is hand-tuned.
- **performance.general.R5** [tool] Long notes of a sustaining lead are not static: of notes longer than the threshold, at least the threshold share carry a change over their length (a level curve, vibrato with a delayed onset, or a tone control that moves). Where vibrato is used its rate lies in the genre's range. *Check:* `performance.long_note_motion`. *Source:* vibrato rate [B: Prame 1994]; brightness and level [B: Benade 1976]; defaults (notes over 600 ms; 60% of them; rate 4.5-7 Hz) are hand-tuned; on sessions 024-027 the weakest run measures 15% and the other three 100%. Plucked, struck, organ and drone leads are not measured (the family table above).
- **performance.general.R6** [tool] Ornament density lies in the genre's band, and no ornament of the same kind sits on more than the limit of consecutive notes. *Check:* `performance.ornament_density`. *Source:* genre configs; the shared default (0-25% of lead notes; at most 2 consecutive) is hand-tuned.
- **performance.general.R7** [tool] The lead's loudness moves across the track: the span between its quietest and loudest phrase (short-term loudness of the lead stem) is at or above the genre's minimum. *Check:* `performance.loudness_span`. *Source:* dynamics as a primary expressive cue [B: Juslin & Laukka 2003]; the 4 LU default is hand-tuned. (The v1 "loudness span" writing check, applied to the lead.)
- **performance.general.R8** [tool] The composed melody survives: in composed sections the performed lead, with ornaments removed and onsets snapped to the nearest nominal position, equals the melody layer's pitches and note order. Solos and sections marked `paraphrase` are exempt; a given tune is never exempt. *Check:* `performance.melody_intact`, per section: the melody's pitches must be a subsequence of the performed line (a true longest common subsequence), so added notes (a grace, a scoop, an octave double) cost nothing; a performed note belongs to the section its onset, snapped to the nearest 16th, falls in; the value is the share of melody notes kept in order, and each section under 100% is listed. *Source:* V2 section 5 (locks); LESSONS.md session 021 [R].
- **performance.general.R9** [tool] An improvised solo fits the changes: its notes on strong beats are chord tones or allowed tensions at or above the genre's share. *Check:* `melody.chord_fit`, applied to the solo. *Source:* JAZZ.md; LESSONS.md session 021 [R]; threshold per genre.
- **performance.general.R10** [tool] In `vocal_ready` mode no track with the role `lead` sounds in the render, and `exports/guide_melody.mid` exists and equals the melody layer. *Check:* `performance.vocal_ready`. *Source:* V2 sections 9, 12 [R].
- **performance.general.R11** [judge] Phrasing follows the structure: for the lead's phrases, the dynamic high point lies at or next to the phrase's goal note (its highest, longest or most charged note, or the one the ledger names), and phrase-final notes are not the loudest of their phrase unless the ledger says why. A lead whose velocities rise and fall with no relation to its phrases fails. *Source:* [B: KTH phrase arch; Todd 1992; Palmer 1997].
- **performance.general.R12** [judge] The expressive cues point the way the brief does: the ledger states the lead's character in the cue terms of section 4 (placement, level, articulation, attack and tone), those terms agree with the layer's numbers, and they do not describe one of the brief's wrong feelings. *Source:* [B: Juslin & Laukka 2003]; LESSONS.md session 004 (articulation decided the feeling) [R].
- **performance.general.R13** [judge] Ornaments and inflections mark notes that matter: most sit on phrase goals, long notes, cadence notes or repeats, and are of kinds the genre config lists. Ornaments spread evenly over the line, or of kinds foreign to the idiom, fail. *Source:* [I] from ornamentation practice; genre configs.
- **performance.general.R14** [judge] Repeats are not copies: where a phrase or theme statement returns, at least one performance dimension differs from the earlier statement (dynamics shape, articulation, ornament, placement, tone), unless the ledger names the exact repeat as intended. *Source:* repetition with variation [R: PRODUCTION.md 4b, 4c]; imperfection by structure [R: PRODUCTION.md 4].
- **performance.general.R15** [judge] Every exposed line is performed, the lead most of all: the ledger lists the exposed lines; each has at least phrase dynamics and a decided articulation; and no accompaniment line carries more expressive detail than the lead. *Source:* V2 2.1 ("the lead comes first, then exposed ensemble lines") [R].
- **performance.general.R16** [judge] An improvised solo has a shape and stays on the song: it opens more sparsely than it peaks, has one identifiable peak in density or register, develops at least one idea by repeating and varying it, and its relation to the tune or the changes is stated in the ledger and visible in the notes. If there is no solo, this goal does not apply. *Source:* LESSONS.md session 021 [R]; [B: Berliner 1994].
- **performance.general.R17** [guide] Ask of every phrase what a good player would do that the notes do not say. If the answer is "nothing", the phrase may be the wrong phrase. *Source:* [I].
- **performance.general.R18** [guide] Moderate beats exaggerated. If a deviation can be heard as a deviation, it is probably too big. *Source:* KTH [V]; Senn et al. 2016 [R].
- **performance.general.R19** [guide] Put the life in placement and dynamics first, ornaments last. Ornaments on a stiff line make a decorated stiff line. *Source:* [I].
- **performance.general.R20** [guide] One "ugly" thing, taught early and brought back, reads as character: a dead stroke, a bent note, a filter that opens too far once. Alone it reads as an error. *Source:* PRODUCTION.md 4, point 5; LESSONS.md session 014 [R].
- **performance.general.R21** [guide] Put each feeling in time, not only in timbre: a line that drags, a breath held a beat too long, a phrase that enters early. *Source:* LESSONS.md sessions 008, 009 [R].
- **performance.general.R22** [guide] Say less. A solo or a lead that rests lets the band be heard and makes its next entry an event. *Source:* [I]; PRODUCTION.md 4 (the entry of a voice as a trigger) [R].
- **performance.general.R23** [guide] In machine genres keep the grid and perform the sound: long rides, accents, slides, drift. *Source:* PRODUCTION.md 4, point 4 [R].
- **performance.general.R24** [guide] Use the instrument's whole dynamic and colour range once in the track, at the form's extremes. *Source:* LESSONS.md session 021 [R].

## Rule room

**Fixed 25% / free 75%.** First value; evidence: tested.

The fixed share is floors only: shaped dynamics (R1), breath and rests (R4), repeats that are not copies (R14), a solo's shape (R16). How a phrase is played is never fixed.

The control fixed about 30% here. The measured differences between the four runs are largest in this step, and the weakest run fails exactly these floors (one written velocity per section, a solo line on every beat) while the other three pass them. Calibrate R1 and R4 on sessions 024-027 before setting them to `error`. A genre config states its own value; one above this needs a reason line. Derivation and limits: [control-run1-analysis.md](../v2/control-run1-analysis.md), section 7.

## Common failures

- **Deadpan:** every note at one velocity, on the grid, the same length, the same tone. The default output, and the reason for this step.
- **Random "humanize" as the only expression**: unevenness with no shape.
- **Exaggeration**: lateness, swing or vibrato beyond what a player does.
- **Vibrato on everything, from the first millisecond.**
- **Ornaments everywhere**, or none where the idiom lives on them.
- **Static long notes.**
- **No breath**: a wind line that runs 20 seconds.
- **Identical repeats**: the second chorus played exactly as the first.
- **The accompaniment more alive than the lead.**
- **A solo that leaves the song**, or that is all peak.
- **The melody rewritten** under the name of interpretation.

## Ledger block

- **Decisions:** the lead's character in cue terms (placement, level, articulation, attack and tone); the phrase goals where not obvious; the ornaments used; the exposed lines; for a solo, its plan and its relation to the tune.
- **Locked:** the lead's placement and swing against the band; the solo's notes; the performed phrasing of the head or theme. Mix and Detail must not flatten or cover these.
- **Open items:** phrases that need a note or a rest changed (queued to Melody); accompaniment that should answer the solo (Parts: the normal loop-back in jazz); places where Mix must keep the dynamics.
- **Render and readout:** version; velocity shape, timing SD and autocorrelation, articulation classes, breath, long-note motion, loudness span, melody-intact result.

## Views

From V2 6.1, "Melody and lead" and "Rhythm":
- **Piano roll over the chords**, now of the *performed* lead: real onsets and lengths, with ornaments.
- **Contour and range** (for solos).
- **Timing deviation from the grid**: the lead's onsets against the nominal positions and against the rhythm section's declared feel.

Proposal beyond V2's table:
- **Dynamics curve**: velocity or level of the lead per note across each phrase, phrases overlaid, the goal notes marked. This is the view the reviewer needs for R11.

## Checks needed

All read the performed events (`studio.performed`) against the nominal notes of the melody and parts layers.

| Check id | What it measures | Default | Threshold source | Rules |
|---|---|---|---|---|
| `performance.velocity_shape` | per lead phrase: velocity (or level) range; share of phrases at or over the minimum; lag-1 autocorrelation of velocities over the whole line; leads with touch dynamics only | range at least 0.05 in 70% of phrases; autocorrelation above 0.1; error | calibrated on sessions 022-027 (range); share and autocorrelation hand-tuned | R1 |
| `performance.timing_feel` | lead onsets minus nominal positions: SD, maximum, lag-1 autocorrelation; a declared constant placement (`push_ms` of 1 ms or more) waives the SD floor | SD 4-25 ms or declared placement; maximum 60 ms; autocorrelation at least 0.2; error (off in grid-tight genres) | sourced direction; autocorrelation checked on sessions 024-027; the rest hand-tuned | R2 |
| `performance.articulation_variety` | per lead instrument: distribution of sounding/nominal length over its notes in three classes (over 0.95, 0.6-0.95, under 0.6), or kinds of articulation marks (slur, tongue, bow strokes, pizzicato; unmarked notes count as one kind) | two classes or two kinds with at least 10% each; warn | hand-tuned; 10 of 12 sessions pass (the two that fail are a trance arp and a techno stab) | R3 |
| `performance.breath` | longest continuous sound without a gap, per wind or voice lead (`families`, `exempt_insts`) | at most 10 s; gap at least 250 ms; error | 10 s calibrated on sessions 024-027; the gap hand-tuned | R4 |
| `performance.long_note_motion` | per sustaining lead (wind, voice, bowed, bellows, synth): share of its notes over 600 ms with a level curve, delayed vibrato or moving tone control; vibrato rate | at least 60%; 4.5-7 Hz; warn | Prame 1994 for the rate; rest hand-tuned (sessions 024-027: 15% against 100%) | R5 |
| `performance.ornament_density` | ornamented notes over lead notes; longest run of one ornament kind | inside the genre's band (shared default 0-25%); at most 2 in a row; warn | genre configs; hand-tuned | R6 |
| `performance.loudness_span` | short-term loudness of the lead stem per phrase: loudest minus quietest | at least 4 LU; warn | hand-tuned | R7 |
| `performance.melody_intact` | performed lead, ornaments stripped and snapped, against the melody layer's pitch sequence per composed section (the melody as a subsequence of the performed line; added notes free) | 100% for a given tune; 98% otherwise; error | V2 section 5; LESSONS.md session 021 | R8 |
| `melody.chord_fit` | applied to solo notes | the genre's share; warn | genre configs | R9 |
| `performance.vocal_ready` | no sounding `lead` track; guide MIDI exists and matches the melody layer | error (`vocal_ready` only) | V2 9, 12 | R10 |

## Sources

- [V] KTH Royal Institute of Technology, Speech, Music and Hearing: "Rules for music performance", introduction and rule list (https://www.speech.kth.se/music/performance/performance_intro.html ; https://www.speech.kth.se/music/performance/performance_rules.html): the deadpan performance; differentiation, grouping and ensemble rules; quantities, with medium preferred to exaggerated and inverted. The individual rule descriptions cited as "KTH ... rule" are [B], from A. Friberg, R. Bresin, J. Sundberg (2006), Overview of the KTH rule system for musical performance, *Advances in Cognitive Psychology* 2(2-3): 145-161 (its page could not be opened this session).
- [V, secondary summaries] P. Juslin, A. Friberg, R. Bresin (2002), Toward a computational model of expression in music performance: the GERM model, *Musicae Scientiae*, special issue 2001-2002: 63-122; P. Juslin (2003), Five facets of musical expression, *Psychology of Music* 31(3): 273-302 (adds stylistic unexpectedness).
- [B] P. Juslin, P. Laukka (2003), Communication of emotions in vocal expression and music performance, *Psychological Bulletin* 129(5): 770-814 (existence and scope verified; cue patterns from prior knowledge).
- [B] N. Todd (1992), The dynamics of dynamics: a model of musical expression, *JASA* 91(6): 3540-3550; C. Palmer (1997), Music performance, *Annual Review of Psychology* 48: 115-138; A. Friberg, J. Sundberg (1999), Does music performance allude to locomotion?, *JASA* 105(3): 1469-1484.
- [B] R. Rasch (1979), Synchronization in performed ensemble music, *Acustica* 43: 121-131; W. Goebl (2001), Melody lead in piano performance, *JASA* 110(1): 563-572.
- [B] E. Prame (1994), Measurements of the vibrato rate of ten singers, *JASA* 96(4): 1979-1984; J. Sundberg (1987), *The Science of the Singing Voice*; A. Benade (1976), *Fundamentals of Musical Acoustics*.
- [B] P. Berliner (1994), *Thinking in Jazz*, University of Chicago Press.
- [R] docs/JAZZ.md "The swing feel in numbers"; docs/PRODUCTION.md 4, 4b, section 6 items 4 and 7; docs/CRAFT.md 1; docs/LESSONS.md sessions 004, 008, 009, 014, 017, 021; docs/MANUAL.md (violin and sax articulations); docs/V2.md 2.1, 5, 9, 12.
