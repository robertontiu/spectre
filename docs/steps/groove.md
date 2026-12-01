# Step 5: Groove

Drum and percussion patterns and the time feel: swing, placement, accents. Where the genre treats kick and bass as one unit, the bass is written here too (the genre's workflow file says so: V2 2.1).

Conventions: [README.md](README.md). In loop-first genres this step runs inside the Loop merge: read [loop.md](loop.md) too. In any other merge (`[G+H]`, `[A+G]`, `[G+A]`): [merge.md](merge.md) and "When Groove is merged" below. Vocabulary by style (boom-bap, trap, drill and so on) is in [CRAFT.md](../CRAFT.md) 1-3 and the genre configs.

## What the step owns

- **Writes:** the `groove` layer: the patterns of every drum and percussion voice; per instrument the time feel (swing ratio, placement in ms, humanizing model); velocities and accents of those patterns; the planned variations (turns, fills as part of the drummer's playing); the bass line and its relation to the kick where the genre puts the bass here.
- **Reads:** the brief, the palette, the harmony layer (the bass follows the chart), the melody.
- **Does not:** decide which sections the patterns play in (Form); write comping, pads or a walking or written bass (Parts); shape the lead's timing (Performance); add risers and effect fills (Detail). The line with Performance: the rhythm section's feel *is* its part, so it is set here; Performance sets the feel of the lead and exposed lines against it.
- **Locks** tempo (and key, and the metre where it is not 4/4) if it is the workflow's first musical step.

## How to work

**What groove is, as far as research can say.** Groove is the pleasant urge to move to music [B: Janata, Tomic & Haberman 2012]. The findings a producer can use:

- **Medium syncopation moves people most.** Drum breaks with a medium degree of syncopation drew the strongest wish to move and the most pleasure; very plain and very syncopated ones less: an inverted U [V: Witek et al. 2014].
- **A clear beat, enough events, and low end.** Groove ratings relate to beat salience and event density more than to the size of timing deviations [R: PRODUCTION.md 4, Madison et al. via Senn]; filtering the bass out of dance loops lowered groove and liking, and activity at 50-100 Hz tracked the ratings [R: PRODUCTION.md 4, Lustig & Tan 2019].
- **Microtiming is not magic dust.** Fully quantized and original timing of professional players were rated equally high; exaggerated deviations were rated worse, and experts noticed soonest [R: PRODUCTION.md 4, Senn et al. 2016]. Listeners often cannot detect deviations up to about 30 ms [R: same, Butterfield 2010].
- **When timing is loosened, its structure matters.** Listeners preferred deviations with long-range correlation (a player drifting and recovering over a phrase) to independent random jitter [R: PRODUCTION.md 4, Hennig et al. 2011]. Consistent placement (a snare that always sits 20 ms late) is structure too.
- **Swing is a ratio that depends on tempo and on the player**, not one number: [the cool-jazz background](../genres/jazz_cool/README.md) "The swing feel in numbers" [R].

**A working method.**

1. **Find the pulse layer and the accent layer.** Every groove has something that states the beat (a kick on the quarters, a ride, a shaker) and something that answers it (a backbeat, an offbeat, a clave). Decide both before any decoration.
2. **Set the feel as numbers per instrument.** Swing ratio, where each voice sits against the grid (ahead, on, behind), and which voices are locked and which are loose. A snare 5-15 ms late reads laid-back; a kick a little early reads urgent; different voices on different feels at once reads human and unsteady [R: CRAFT.md 1]. Two time feels can carry meaning: machine parts dead on the grid, human parts late [R: LESSONS.md session 005].
3. **Write velocity as a phrase.** No two hits equal. Main hits high, offbeat hats lower, ghost notes far lower (around 0.15-0.45 of full) [R: CRAFT.md 1; docs/genres/jazz_*/README.md]. Shape the velocities as a curve across the bar; do not just randomise them.
4. **Add syncopation until it pulls, then stop.** One or two displaced hits against a clear pulse. If the beat can no longer be found without the click, there is too much.
5. **Leave holes.** What is left out is a decision; a missing kick after a fill hits harder than a kick [R: CRAFT.md 1].
6. **Write the low end as one instrument** where the bass lives here. Kick and bass share the bottom by time (the bass leaves the kick's instant, or ducks under it), by register and by tuning. Tune first: a tuning clash cannot be notched out [R: LESSONS.md session 008]. The bass still serves the chart: roots or the chart's bass notes at the strong points.
7. **Plan the variation with the pattern.** A small change every 4-8 bars, a larger one every 8-16 [R: PRODUCTION.md 4c, Snoman; Butler]. A one-bar turn every 8 bars written into the patterns removed every loop flag in one session without touching the hooks [R: LESSONS.md, session 020 v045].
8. **Check what the rhythm means.** An even stomp on every quarter reads as an army; triplets sway, straight eighths march [R: LESSONS.md sessions 005, 006]. Test the feel against the brief's wrong feelings.

**When Groove is merged.** Groove is the step most often merged outside the two named presets: with Harmony where the rhythmic cycle and the changes are designed as one thing (`[G+H]`: Latin pop, contemporary jazz), with Parts where the band's roles are the rhythm (`[A+G]`, `[G+A]`: cinematic, joc). The general rules of a merge are in [merge.md](merge.md). What changes in this step:

1. **The other member's layer is not a given.** Alone, Groove reads the chart and follows it. In `[G+H]` the harmonic rhythm and the pattern are fitted to each other: a chord may move to where the cell's accent falls, and the cell may bend to where the chord must change. R9 (the bass follows the chart) is then measured on the result, not used as a constraint while writing.
2. **Who owns a figure is decided by its layer, not by who thought of it.** A comping rhythm, a strummed pattern or an ostinato is Parts even when it carries the groove; in `[A+G]` the agent writes it into the parts layer and the drums and percussion into the groove layer. Mixing them in one layer breaks the ownership of every later reopen.
3. **The feel is declared once and holds for both layers.** Swing, placement and the humanizing model are groove-layer declarations (R1). Pitched parts written in the same unit take the same swing; their own placement against it is Performance, as always.
4. **The bass follows its home, not the merge.** A merge with Parts does not move an 808 into the parts layer or a walking bass into the groove layer: the workflow's `bass` line still says where each kind of bass is written.
5. **The audition render carries both layers.** Alone, Groove renders drums (and bass) only. Merged, the loop the unit auditions includes the other member's layer, and the masking and loop checks (R8, R10) run on that.
6. **One ledger block.** State the feel numbers and the locked accents first: they are what every later step reads from this unit.

**Metre.** The syncopation measure of R5 is defined for 4/4 and is not taken in another metre. In a metre with a grouping (7/8 as 2+2+3, a slow hora felt 3+2) the grouping is the groove's first decision: declare it with the metre and make the low voices mark the group starts. A drum or chord pattern may take its own grid (a 7-step string in one pattern bar), which makes one pattern bar one bar of the dance; say so in the metre declaration (`"bar16": 16`), so that bars are counted the same way by every check ([README.md](README.md), "Metre").

## Rules

- **groove.general.R1** [tool] Every rhythm instrument declares its time feel: swing ratio (or straight), placement offset in ms, and humanizing model (none, consistent placement, or structured drift). Each value lies inside the genre's range for that instrument. *Check:* `groove.feel_declared`. *Source:* swing and placement per player [R: docs/genres/jazz_*/README.md; CRAFT.md 1]; ranges per genre.
- **groove.general.R2** [tool] Timing deviations stay inside what listeners tolerate: for every rhythm voice, the measured onset deviation from its own declared position (grid plus swing plus placement) has a standard deviation at or below the genre's maximum, and no single unmarked onset deviates by more than the hard limit. *Check:* `groove.microtiming_range`. *Source:* exaggerated microtiming rated worse [R: Senn et al. 2016]; deviations to about 30 ms often undetected [R: Butterfield 2010]; defaults (SD at most 15 ms, single onset at most 40 ms) are hand-tuned.
- **groove.general.R3** [tool] Where a voice is humanized, its deviations are structured: lag-1 autocorrelation of successive deviations is at or above the threshold, or the voice uses consistent placement only. Independent jitter alone fails. *Check:* `groove.humanize_structure`. *Source:* Hennig et al. 2011 [R]; engine measurement: structured `humanize` +0.66, `humanize_ms` jitter +0.01 [R: PRODUCTION.md section 6, item 7]; the 0.2 threshold is hand-tuned.
- **groove.general.R4** [tool] Velocities are not flat: every played (non-machine) rhythm voice with more than 8 hits per bar uses at least three distinct velocity levels, and ghost notes, where marked, lie in the genre's ghost range. Voices the genre declares mechanical are exempt. *Check:* `groove.velocity_levels`. *Source:* CRAFT.md 1; docs/genres/jazz_cool/README.md "Ghost notes" [R]; the level count is hand-tuned.
- **groove.general.R5** [tool] The pattern's syncopation lies in the genre's band (default: neither zero nor above the upper limit), measured on the combined kick-snare-hat pattern with the Longuet-Higgins and Lee index Witek used. *Check:* `groove.syncopation_index`. *Source:* Witek et al. 2014 [V]; the band is the genre's and starts hand-tuned; warn.
- **groove.general.R6** [tool] A clap is not rolled faster than sixteenth notes. A snare rolled or flammed faster is reported as a warning: check by ear that it has not fused into a tone. *Check:* `groove.roll_rate`. *Source:* LESSONS.md, session 019 v041: a clap at 32nds fused into an 80-100 Hz flutter [R]. Calibrated on sessions 016-027: every clap sits at a sixteenth or slower, and three published tracks roll a snare faster (sixteenth triplets in 019, 64ths in the builds of 020, a ruff in 022), so the snare half of the earlier rule was not what the owner's ear had passed. Hat rolls are exempt (CRAFT.md 2).
- **groove.general.R7** [tool] No rhythm voice produces a persistent ringing tone. *Check:* `ring.tone`. *Source:* PRODUCTION.md 4c (d): a pitched hit repeated at one tuning fuses into a held tone [R].
- **groove.general.R8** [tool] Where the bass is in this layer, kick and bass do not mask each other: the bass stem's masked share against the kick in the loop is at or below the genre's maximum. *Check:* `clarity.masked_share`. *Source:* PRODUCTION.md 2; LESSONS.md remix pass (59% masked was heard as a fault; 31% after the fix) [R]; the 45% default is hand-tuned between those two values.
- **groove.general.R9** [tool] Where the bass is in this layer, its notes on the chart's chord onsets are the chord's root or the chart's stated bass note, in at least the threshold share of cases. *Check:* `bass.follows_chart`. *Source:* the bass as harmonic foundation [R: producer-workflow.md 5]; the 80% default is hand-tuned.
- **groove.general.R10** [tool] The groove's patterns include variation: across any stretch of the genre's loop limit in bars, at least one bar of each main pattern differs from the bar eight earlier. *Check:* `loops.run_bars` on a render of the groove alone (and again at Form on the full track). *Source:* PRODUCTION.md 4c (c), calibrated on sessions 019 and 020 [R].
- **groove.general.R11** [tool] If this is the workflow's first musical step, its ledger block locks tempo and key. *Check:* `ledger.tempo_key_lock`. *Source:* V2 2.1 [R].
- **groove.general.R12** [judge] The groove has a hierarchy a listener can find: one voice or figure states the beat, one answers it (backbeat, offbeat or the genre's own accent pattern), and the accents of the other voices are shaped around those two and not all at one level. The ledger names both. *Source:* beat salience and groove [R: Madison via Senn]; CRAFT.md 1-2 [R].
- **groove.general.R13** [judge] Fills and turns point at something: each sits in the last bar or half-bar before a phrase line the harmony or form marks, or the ledger says what it sets up. A fill in the middle of a phrase with nothing after it fails. *Source:* "rolls point at something" [R: CRAFT.md 2]; set-ups before kicks and phrase ends [R: docs/genres/jazz_*/README.md].
- **groove.general.R14** [judge] The declared feel matches the brief's frame: the ledger states the feel in words (for example "laid back, snare late", "machine-tight", "sway in triplets"), the numbers agree with those words, and the words do not describe one of the brief's wrong feelings. *Source:* LESSONS.md sessions 005, 006 [R].
- **groove.general.R15** [guide] Keep imperfection structural: consistent placement, correlated drift, ghost notes, syncopation. Stay at or below the looseness of a good player. In machine genres keep the grid and let the sounds move. *Source:* PRODUCTION.md 4, point 4 [R].
- **groove.general.R16** [guide] Space is part of the pattern. A rest on a strong beat after a fill, a bar without the kick: subtraction is the strongest tool Spectre has found. *Source:* LESSONS.md "What transfers everywhere" [R].
- **groove.general.R17** [guide] Balance the rhythm section under the music early. When kick and bass are constant they set the loudness line, and the form can no longer shape it. *Source:* LESSONS.md session 016 [R].
- **groove.general.R18** [guide] Layer drums for contrast (a clap a few ms ahead of a snare for attack); never stack two kicks that fight in the low end. *Source:* CRAFT.md 2 [R].
- **groove.general.R19** [guide] Look for the rhythm that carries the subject: an asymmetric folk cell folded into a straight grid, a 3-cycle against 4 living in several instruments. *Source:* LESSONS.md sessions 004, 009 [R].
- **groove.general.R20** [guide] Tempo is found with the groove. If the brief's proposed tempo makes the pattern rush or drag, say so and lock the tempo that works, inside the genre's range. *Source:* producer-workflow.md 7, point 10 [I there].

## Rule room

**Fixed 50% / free 50%.** First value; evidence: inferred.

The fixed share is the feel (swing ratio, placement per player), who keeps time in which section, and caps (fills per phrase, roll rate). Free: the bar-to-bar pattern, the fills, accents and every velocity. A config does not write a pattern "throughout" without leaving velocities and variation free.

The control fixed about 75%, including literal hat and sweep patterns; those are one bar repeated 100 times in all four tracks, against what R10 asks of each main pattern (the full-track loop check stayed silent only because other parts moved). Variety in the free part (ride patterns 4, 2, 8, 17) followed the owner's ranking. Hence the looser value. A genre config states its own value; one above this needs a reason line. Derivation and limits: [control-run1-analysis.md](../v2/control-run1-analysis.md), section 7.

## Common failures

- **Everything at one velocity, dead on the grid, in a genre that is played.**
- **Random jitter called "human feel."** It is the kind listeners liked least.
- **Exaggerated lateness**: beyond what a good player does, it reads as sloppy.
- **Too much syncopation**: the beat disappears.
- **Kick and bass on the same pitch at the same instant.**
- **An unchanged loop for 16 or more bars.**
- **A pitched percussion hit at one tuning, many times per bar** (the whistle of session 019).
- **Fills as decoration**, pointing at nothing.
- **A feel that means the wrong thing** (the march where the brief wanted a crowd).

## Ledger block

- **Decisions:** tempo; the pulse voice and the answering voice; the feel per instrument in numbers and in three words; the variation plan; kick and bass tuning and how they share the low end.
- **Locked:** tempo (if first), swing and placement of the rhythm section, the main patterns, the kick's tuning. Performance places the lead *against* these.
- **Open items:** where Form should let the groove drop out; sounds that did not sit (queue Palette: the normal Groove to Palette loop-back).
- **Render and readout:** the groove loop's version; microtiming SD per voice, autocorrelation, syncopation index, masked share kick against bass, loop runs, ring.

## Views (V2 6.1, "Rhythm")

- **Onset grid:** every voice's onsets on the bar grid for one or two bars (the existing zoom view).
- **Timing deviation from the grid:** per voice, onset minus grid position in ms across the loop (the existing timing roll), with the declared swing and placement drawn in.

## Checks needed

| Check id | What it measures | Default | Threshold source | Rules |
|---|---|---|---|---|
| `groove.feel_declared` | each rhythm track has swing, placement and humanizing fields; values inside the genre's per-instrument ranges | error | genre configs (for jazz: measured, docs/genres/jazz_*/README.md) | R1 |
| `groove.microtiming_range` | per voice, SD and maximum of performed onset minus declared position | SD at most 15 ms; maximum 40 ms; error | sourced direction, hand-tuned values | R2 |
| `groove.humanize_structure` | lag-1 autocorrelation of successive onset deviations per humanized voice | at least 0.2; warn | Hennig et al.; engine measurement; calibrated on sessions 024-027 (the weakest run 0.01-0.09 per voice, the other three 0.27-0.87) | R3 |
| `groove.velocity_levels` | distinct velocity levels (bins of 0.1) per non-mechanical voice with more than 8 hits per bar; ghost notes inside the genre's range | at least 3; ghosts 0.15-0.45; warn | CRAFT.md; hand-tuned | R4 |
| `groove.syncopation_index` | Longuet-Higgins and Lee syncopation of the combined drum pattern per bar; 4/4 only (not measured in another metre) | above 0 and under the genre's upper limit; warn | Witek et al. 2014 (4/4 breaks); band per genre, hand-tuned. On sessions 016-027 five of twelve measure exactly 0 (four-on-the-floor, ride patterns): a genre whose pulse is plain sets its own band or switches it off | R5 |
| `groove.roll_rate` | shortest inter-onset interval of clap voices (error) and snare voices (warn) against a sixteenth note | no shorter than a sixteenth | LESSONS.md session 019; calibrated on sessions 016-027 | R6 |
| `ring.tone` | existing `listen --ring` | existing thresholds | PRODUCTION.md 4c | R7 |
| `clarity.masked_share` | existing `listen --clarity`: a stem's masked share (here: bass or 808 against the kick) | at most 45% for the bass; warn | hand-tuned between two measured cases | R8 |
| `bass.follows_chart` | share of chord onsets where the bass plays the chord's root or the chart's bass note | at least 80%; warn | hand-tuned | R9 |
| `loops.run_bars` | existing `listen --loops`: runs of near-identical bars | over 12 bars (DJ genres), over 8 (song genres) | PRODUCTION.md 4c, calibrated | R10 |
| `ledger.tempo_key_lock` | see [brief.md](brief.md) | error | V2 2.1 | R11 |

## Sources

- [V] M. Witek, E. Clarke, M. Wallentin, M. Kringelbach, P. Vuust (2014), Syncopation, body-movement and pleasure in groove music, *PLoS ONE* 9(4): e94446 (abstract; a 2015 correction fixed stimulus indexing without changing the findings).
- [R] docs/PRODUCTION.md 4 (Senn et al. 2016; Frühauf, Davies et al. 2013; Butterfield 2010; Madison et al. 2011; Hennig et al. 2011; Lustig & Tan 2019), 4c, section 6 item 7; docs/CRAFT.md 1-3; docs/genres/jazz_cool/README.md "The swing feel in numbers" (Friberg & Sundström 2002; Honing & de Haas 2008; Nelias et al. 2022); docs/LESSONS.md sessions 004-009, 016, 019, 020; docs/v2/producer-workflow.md 5, 7.
- [B] P. Janata, S. Tomic, J. Haberman (2012), Sensorimotor coupling in music and the psychology of the groove, *Journal of Experimental Psychology: General* 141(1): 54-75.
- [B] H. C. Longuet-Higgins, C. S. Lee (1984), The rhythmic interpretation of monophonic music, *Music Perception* 1(4): 424-441 (the syncopation measure).
- [B] M. J. Butler (2006), *Unlocking the Groove*; R. Snoman, *Dance Music Manual*; J. Riley, *The Art of Bop Drumming*.
