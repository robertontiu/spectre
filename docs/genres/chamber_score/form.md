# Chamber score: Form (genre config)

Adds to [docs/steps/form.md](../../steps/form.md). Form owns the **tempo map** here, which carries much of the story. "The idiom" and "Form, in engine terms" below are carried whole from v1; read them first.

## Targets

| Item | Value | Source |
|---|---|---|
| Model (a) | theme and variations on one motif: A (8 or 16 bars), A', B, periods chained like AABA, with an introduction, a short break and a closing period | the AAU thesis [R: below; reference.md "Configuration"] |
| Model (b), neo-classical | an ostinato that stays, layers joining and leaving every 8 bars, the theme on top, the swell as the moment every layer plays, the close with the ostinato alone; no climax required | Pianodao; Demirel 2025 [R] |
| Rate of change | by phrase and period: something changes every 8-16 bars | the AAU thesis; Pianodao; hand-tuned craft [R] |
| Tempo arc | a waltz at about 168-175 falling to about 75 in the closing piano, with sharp ritardandi into the slow passages; section `bpm` ramps; a slow close as its own section at 70-80 | [R: below] |
| The swell | one, prepared by subtraction | [R: below] |
| Ending | looks back: the closing piano, slower, sometimes higher, the theme incomplete or resolved late | [R: below] |
| Dynamics | dynamic complexity 5.2-7.5 in every chamber subdivision against 3.6 for pop rock; session 015 measured 3.96 (4.77 on the dynamic master path): too even | catalogue [R: reference.md B; master.md E] |
| Grid in 3/4 | a waltz bar is 12 steps; 4 waltz bars are 3 engine bars | [R: below] |

## Rules

- **form.chamber_score.R1** [tool] Section lengths are multiples of 4 musical bars (in 3/4: multiples of 3 engine bars), unless marked `irregular` with a reason; the total duration computed from the tempo map lies in the brief's length range. *Check:* `form.bar_counts`, counting musical bars. *Source:* [R: "Form, in engine terms" below].
- **form.chamber_score.R2** [tool] The tempo map is complete: every section has a tempo or a ramp with start and end values; every tempo change in the track is in the form layer; values lie inside the brief's pocket or the slow-close range of 70-80 (or carry a reason). *Check:* `form.tempo_map` (new). *Source:* section `bpm` ramps make the ritardandi; a slow close as its own section [R: below]; V2 2.1 (Form owns the timeline).
- **form.chamber_score.R3** [tool] The quietest and loudest sections differ by at least 8 LU, and the rendered order follows the declared energy. *Check:* `form.energy_curve`. *Source:* "keep the arc: a quiet solo-piano passage several dB under the swell" [R: reference.md "Configuration", Dynamics]; the genre's measured dynamics and session 015's shortfall [R: master.md E]; 8 LU is hand-tuned (015 read LRA 8.2 and was too even); warn.
- **form.chamber_score.R4** [judge] The form moves by tempo, density, register or dynamics of the same theme: each section states which theme or variant it carries, and each section that restates the theme differs from the previous statement in at least one of tempo, number of parts, register or declared dynamic. *Source:* "The variation is the story; new material is rare"; "the big moves are tempo, density and dynamics" [R: below; reference.md "Configuration", Rate of change].
- **form.chamber_score.R5** [guide] One swell, earned: a single lift, prepared by thinning, not a constant pad. *Source:* [R: below]. Shared form.general.R11 carries the floor (one main peak, something withheld).
- **form.chamber_score.R6** [guide] The theme may stop mid-phrase where the story breaks: declare that seam a `cut`. *Source:* the AAU thesis [R: reference.md "Configuration", Form].
- **form.chamber_score.R7** [guide] A waltz is a dance, not a lullaby: keep the fast waltz felt in one and save the slowness for the memory. *Source:* [R: below; Trainor 1996 there].
- **form.chamber_score.R8** [guide] Keep the quiet passages quiet (thin to the piano alone): the master cannot give the arrangement its dynamics. *Source:* [R: master.md E, "Dynamics are the gap"].

## Rule room

**Fixed 75% / free 25%.** The shared value ([docs/steps/README.md](../../steps/README.md) "Rule room"); this config gives no reason to fix more.

## Shared rules, configured

| Rule | Value here | Source |
|---|---|---|
| form.general.R1 (`form.bar_counts`) | 4 musical bars (R1) | [R] |
| form.general.R3 (`form.energy_curve`) | span 8 LU (R3) | hand-tuned |
| form.general.R6 (`loops.run_bars`, `events.drought_bars`) | 8 and 16 musical bars. In model (b) the ostinato is the form: declare `"loop": "long"` for it, and the loop check then warns only | PRODUCTION.md 4c [R]; rule of room 3 |
| form.general.R7 (`tension.respiro_rise`) | off | not a DJ genre |
| form.general.R8 (`form.simultaneous_roles`) | 5; no cap in the swell | hand-tuned |

## Carried from v1: the idiom

### The idiom: what makes a childhood montage
- **One theme a child could sing**, short and diatonic, heard first small (one instrument), then passed around: piano, glockenspiel, whistle, violin, the full group. The variation is the story; new material is rare ("samme grundlæggende melodiske og harmoniske temamateriale": the same thematic material throughout "Married Life").
- **Joy and ache from the same notes.** Fast, staccato, many colours = the moment; slow, legato, few colours = the memory of it. The turn happens in time: a sharp ritardando, a held chord, the theme stopping mid-phrase, the piano left alone and played *higher* in the sad passages ("the piano plays higher in the sad chapters than in the happy ones", AAU thesis).
- **A waltz is a dance, not a lullaby.** In "Married Life" the waltz at about 174 bpm is felt in one, with staccato piano accents on beats 2 and 3 in the happy passages; slowed to 75 it becomes a memory. A lullaby is slower, smoother and less rhythmic (infant-directed play songs are rated "more rhythmic" than lullabies: [Trainor 1996](https://trainorlab.mcmaster.ca/publications/pdfs/trainor_1996.pdf); lullabies are recognisable "on the basis of their musical features alone": [Bainbridge et al. 2021](https://www.nature.com/articles/s41562-020-00963-z)).
- **One swell, earned.** The cinematic element is one moment where the strings (and, in a full score, the horns) open up, prepared by subtraction. "Uplifting" is a single lift, not a constant pad.
- **The ending looks back.** The closing piano, slower, sometimes in a higher register, the theme incomplete or resolved late.

## Carried from v1: form, in engine terms

### Form, in engine terms
- **The theme:** 8 or 16 bars (A); a variant A' (same harmony and rhythm, new colour or register); a contrasting B; periods chained like AABA, with an introduction, a break and a closing period. In a waltz the bars are short (at quarter = 168, a 3/4 bar is 1.07 s, 16 bars 17 s), so a 3:30 track holds about 190 waltz bars: plenty of room for a tempo arc.
- **The grid for 3/4:** a waltz bar is **12 steps**; 4 waltz bars = 3 engine bars (docs/genres/caroling/melody.md "The verified tunes"; docs/MANUAL.md "Other meters"). Write patterns of 3 engine bars (= 4 waltz bars) and sections in multiples of 3 engine bars; count phrases in steps. Waltz bar *n* starts at step 12(*n*-1). Chord `stabs` rhythms repeat per engine bar, so write the waltz accompaniment as notes (bass on step 0, chords on steps 4 and 8 of each waltz bar) or as `sustain` chords with lengths of 12 steps.
- **Tempo arc:** section `bpm` ramps make the ritardandi (`"bpm": [168, 120]`), a slow close as its own section at 70-80 (see docs/MANUAL.md "Tempo changes"; the shared delay stays on the project bpm).
- **Neo-classical variant (4/4):** an ostinato (arpeggiated piano figure) that stays, with layers joining and leaving every 8 bars; the theme on top; the swell as the moment every layer plays together; the close with the ostinato alone.

## Checks needed

| Check id | What it measures | Value here | Threshold source | Rules |
|---|---|---|---|---|
| `form.bar_counts` | shared; musical bars from the declared meter; duration from the tempo map | multiple of 4; inside the brief's range; error | [R] | R1 |
| `form.tempo_map` (new) | every section has a tempo or ramp; no tempo change outside the form layer; values in the pocket or 70-80 | error | [R] | R2 |
| `form.energy_curve` | shared | span at least 8 LU; rank correlation 0.7; warn | hand-tuned | R3 |
