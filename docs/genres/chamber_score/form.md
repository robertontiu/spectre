# Chamber score: Form (genre config)

Adds to [docs/steps/form.md](../../steps/form.md). Form owns the **tempo map** here, which carries much of the story. Read "The idiom" and "Form, in engine terms" below first. Source ids resolve in the genre's README.

## Targets

| Item | Value | Source |
|---|---|---|
| Model (a) | theme and variations on one motif: A (8 or 16 bars), A', B, periods chained like AABA, with an introduction, a short break and a closing period | [R S1] |
| Model (b), neo-classical | an ostinato that stays, layers joining and leaving every 8 bars, the theme on top, the swell as the moment every layer plays, the close with the ostinato alone; no climax required | [R S3, S4] |
| Rate of change | by phrase and period: something changes every 8-16 bars | [R S1, S3]; the interval hand-tuned |
| Tempo arc | a waltz at about 168-175 falling to about 75 in the closing piano, with sharp ritardandi into the slow passages; section `bpm` ramps; a slow close as its own section at 70-80 | [R S1, S2] |
| The swell | one, prepared by subtraction | [R S1] |
| Ending | looks back: the closing piano, slower, sometimes higher, the theme incomplete or resolved late | [R S1] |
| Dynamics | dynamic complexity 5.2-7.5 in every chamber subdivision against 3.6 for pop rock; a past track measured 3.96 (4.77 on the dynamic master path): too even | [R M2, M5] |
| Grid in 3/4 | a waltz bar is 12 steps; 4 waltz bars are 3 engine bars | docs/MANUAL.md "Other meters" |

## Rules

- **form.chamber_score.R1** [tool] Section lengths are multiples of 4 musical bars (in 3/4: multiples of 3 engine bars), unless marked `irregular` with a reason; the total duration computed from the tempo map lies in the brief's length range. *Check:* `form.bar_counts`, counting musical bars. *Source:* docs/MANUAL.md "Other meters" ("Form, in engine terms" below).
- **form.chamber_score.R2** [tool] The tempo map is complete: every section has a tempo or a ramp with start and end values; every tempo change in the track is in the form layer; values lie inside the brief's pocket or the slow-close range of 70-80 (or carry a reason). *Check:* `form.tempo_map` (new). *Source:* section `bpm` ramps make the ritardandi; a slow close as its own section (docs/MANUAL.md "Tempo changes"; "Form, in engine terms" below); V2 2.1 (Form owns the timeline).
- **form.chamber_score.R3** [tool] The quietest and loudest sections differ by at least 8 LU, and the rendered order follows the declared energy. *Check:* `form.energy_curve`. *Source:* keep the arc: a quiet solo-piano passage several dB under the swell [R S15]; the genre's measured dynamics [R M2] and a past track's shortfall [R M5]; 8 LU is hand-tuned (that track read LRA 8.2 and was too even); warn.
- **form.chamber_score.R4** [judge] The form moves by tempo, density, register or dynamics of the same theme: each section states which theme or variant it carries, and each section that restates the theme differs from the previous statement in at least one of tempo, number of parts, register or declared dynamic. *Source:* "The variation is the story; new material is rare"; the big moves are tempo, density and dynamics [R S1, S3] ("The idiom" below).
- **form.chamber_score.R5** [guide] One swell, earned: a single lift, prepared by thinning, not a constant pad. *Source:* [R S1] ("The idiom" below). Shared form.general.R11 carries the floor (one main peak, something withheld).
- **form.chamber_score.R6** [guide] The theme may stop mid-phrase where the story breaks: declare that seam a `cut`. *Source:* [R S1].
- **form.chamber_score.R7** [guide] A waltz is a dance, not a lullaby: keep the fast waltz felt in one and save the slowness for the memory. *Source:* [R S1, S6, S7] ("The idiom" below).
- **form.chamber_score.R8** [guide] Keep the quiet passages quiet (thin to the piano alone): the master cannot give the arrangement its dynamics. *Source:* [R M2, M5]: the master cannot add dynamics the arrangement lacks.

## Rule room

**Fixed 75% / free 25%.** The shared value ([docs/steps/README.md](../../steps/README.md) "Rule room"); this config gives no reason to fix more.

## Shared rules, configured

| Rule | Value here | Source |
|---|---|---|
| form.general.R1 (`form.bar_counts`) | 4 musical bars (R1) | [R S1] |
| form.general.R3 (`form.energy_curve`) | span 8 LU (R3) | hand-tuned |
| form.general.R6 (`loops.run_bars`, `events.drought_bars`) | 8 and 16 musical bars. In model (b) the ostinato is the form: declare `"loop": "long"` for it, and the loop check then warns only | the shared values; rule of room 3 |
| form.general.R7 (`tension.respiro_rise`) | off | not a DJ genre |
| form.general.R8 (`form.simultaneous_roles`) | 5; no cap in the swell | hand-tuned |

## The idiom

What makes a childhood montage [R S1] unless marked:
- **One theme a child could sing**, short and diatonic, heard first small (one instrument), then passed around: piano, glockenspiel, whistle, violin, the full group. The variation is the story; new material is rare (the reference cue uses the same thematic material throughout).
- **Joy and ache from the same notes.** Fast, staccato, many colours = the moment; slow, legato, few colours = the memory of it. The turn happens in time: a sharp ritardando, a held chord, the theme stopping mid-phrase, the piano left alone and played *higher* in the sad passages than in the happy ones.
- **A waltz is a dance, not a lullaby.** The reference waltz at about 174 is felt in one, with staccato piano accents on beats 2 and 3 in the happy passages; slowed to 75 it becomes a memory. A lullaby is slower, smoother and less rhythmic: play songs for infants are rated more rhythmic than lullabies [R S6], and lullabies are recognisable by their musical features alone [R S7].
- **One swell, earned.** The cinematic element is one moment where the strings (and, in a full score, the horns) open up, prepared by subtraction. "Uplifting" is a single lift, not a constant pad.
- **The ending looks back.** The closing piano, slower, sometimes in a higher register, the theme incomplete or resolved late.
- **The neo-classical model** builds by repeating patterns and steadily shifting layers over simple popular-music progressions, without heading for a climax [R S3]; minimalist repetition layers figure on figure and moves dynamics in gradual transitions [R S4].

## Form, in engine terms

- **The theme:** 8 or 16 bars (A); a variant A' (same harmony and rhythm, new colour or register); a contrasting B; periods chained like AABA, with an introduction, a break and a closing period [R S1]. In a waltz the bars are short (at quarter = 168, a 3/4 bar is 1.07 s, 16 bars 17 s), so a 3:30 track holds about 190 waltz bars: plenty of room for a tempo arc.
- **The grid for 3/4:** a waltz bar is **12 steps**; 4 waltz bars = 3 engine bars (docs/MANUAL.md "Other meters"). Write patterns of 3 engine bars (= 4 waltz bars) and sections in multiples of 3 engine bars; count phrases in steps. Waltz bar *n* starts at step 12(*n*-1). Chord `stabs` rhythms repeat per engine bar, so write the waltz accompaniment as notes (bass on step 0, chords on steps 4 and 8 of each waltz bar) or as `sustain` chords with lengths of 12 steps.
- **Tempo arc:** section `bpm` ramps make the ritardandi (`"bpm": [168, 120]`), a slow close as its own section at 70-80 (docs/MANUAL.md "Tempo changes"; the shared delay stays on the project bpm).
- **Neo-classical variant (4/4):** an ostinato (arpeggiated piano figure) that stays, with layers joining and leaving every 8 bars; the theme on top; the swell as the moment every layer plays together; the close with the ostinato alone [R S3, S4].

## Checks needed

| Check id | What it measures | Value here | Threshold source | Rules |
|---|---|---|---|---|
| `form.bar_counts` | shared; musical bars from the declared meter; duration from the tempo map | multiple of 4; inside the brief's range; error | [R S1] | R1 |
| `form.tempo_map` (new) | every section has a tempo or ramp; no tempo change outside the form layer; values in the pocket or 70-80 | error | [R S1, S2] | R2 |
| `form.energy_curve` | shared | span at least 8 LU; rank correlation 0.7; warn | hand-tuned | R3 |
