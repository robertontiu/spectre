# Latin pop: Groove (genre config)

Adds to [docs/steps/groove.md](../../steps/groove.md). Runs merged with Harmony ([workflow.md](workflow.md)). **The bass lives here.** The patterns below ("Carried from v1") are the genre's cells, written from the sources; velocities and the exact strokes inside them are Spectre's reading.

## Targets by strand

| `strand` | Grid and feel | The cell | Source |
|---|---|---|---|
| `bachata` | 4/4, straight 8ths (guitars, bongó and güira all run in 8ths) | **derecho** (verses), **majao** (choruses), **mambo** (bridge or interlude); bass "1, (2) and 3, 4" | Ubisoft parts 1-3 [R: below] |
| `bolero`, `ballad`, `acoustic` | 4/4 (2/4 in Cuba), straight 8ths | bass half, quarter, quarter; a low pulse on 1 and 3 with soft chords on the "and" of 2 and of 4; bongó martillo; maracas in 8ths. Colours: cinquillo, son clave 3-2. A ballad or acoustic track may have no percussion | Soundbrenner; PBS; Wikipedia [R: below] |
| `urbano` | 4/4, a 16th grid with moderate swing | dembow: four-on-the-floor kick, snare on steps 4, 7, 12, 15 (3+3+2 over the kick), shaker 16ths in "two quiet, two loud" pairs | MusicRadar; Wikipedia [R: below] |

Swing of the dembow shaker: the source says "moderate swing quantise on 16ths" and v1 wrote "about 50% swing". Whether that 50% is straight (the MPC scale) or a mid setting is **not stated: unverified**. Range used: 50-58%, hand-tuned.

## Rules

- **groove.latin_pop.R1** [tool] Each named pattern set matches its strand's cell: the onsets of every cell instrument (bongó high and low, güira or maracas, bass; kick and snare in `urbano`) agree with the template of that cell in at least 80% of steps, except bars marked `fill`, `roll` or `variant`. The template fixes where the strokes fall, not their velocities, their stroke types or the fills (those stay free). *Check:* `groove.cell_match` (new). *Source:* the templates in "Carried from v1" [R: Ubisoft; Soundbrenner; PBS; MusicRadar; Wikipedia]; 80% is hand-tuned; warn.
- **groove.latin_pop.R2** [tool] Feel by strand: `bachata`, `bolero`, `ballad`, `acoustic` declare straight 8ths (swing 50%); `urbano` declares swing on the 16th shaker and hats inside 50-58%. Hand percussion (bongó, güira, maracas, congas) declares structured drift, not jitter, with a spread of 2-6 ms; a drum-machine dembow kit declares no humanizing. *Check:* `groove.feel_declared`, with these ranges. *Source:* straight 8ths, 16th grid with moderate swing [R: reference.md "Configuration", Meter and feel]; the güira with a player's drift (`ms` 3, `beta` 1.0) [R: mix.md "How to build it", hand-tuned there]; ranges hand-tuned.
- **groove.latin_pop.R3** [tool] In the band strands (`bachata`, `bolero`, `ballad`, `acoustic`) no bass note lies below A1 (55 Hz). `urbano` is exempt (an 808 goes lower). *Check:* `bass.range` (new; floor A1). *Source:* measured in the v1 master test: a bass down to E1/F1 put 40 Hz 7.8 dB over the curve; "keep bass lines on A1 and above" [R: master.md "The mastering decision"].
- **groove.latin_pop.R4** [tool] The bass follows the chart on chord onsets in at least 80% of cases. *Check:* `bass.follows_chart` (shared default). *Source:* shared groove.general.R9.
- **groove.latin_pop.R5** [tool] In `urbano`, the 808 or synth bass is at most 45% masked by the kick. *Check:* `clarity.masked_share` (shared default). *Source:* shared groove.general.R8; a sidechained low end is the strand's practice [R: master.md D].
- **groove.latin_pop.R6** [judge] The groove holds the section variants the strand maps onto the form, each named: in `bachata` at least derecho and majao (and mambo if the brief or melody plans a bridge or instrumental break); in the other strands at least two named levels of the cell (for example the full cell and a thinned one), or the ledger says the track runs on one. *Source:* "the derecho rhythm appears in a song's verses, while the majao usually shows up in the choruses"; "the mambo, featured in the bridges or interludes" [R: reference.md "Configuration", Form: Ubisoft]; rate of change by section [R: reference.md, hand-tuned there].
- **groove.latin_pop.R7** [judge] The ledger records the segunda's strum rhythm as a template for Parts (in `bachata`: all eight 8ths with bass notes on 1, 3 and 4, or the entrance pattern of upbeats and beat 2), and states which percussion voice is the pulse and which the accent. *Source:* [R: palette.md "Instruments and roles"; workflow.md "Where the bass lives"]; shared groove.general.R12 asks for the pulse and the answer.
- **groove.latin_pop.R8** [tool] The merged step `[groove, harmony]` changes only the `groove` and `harmony` layers, and both layers pass their own checks. *Check:* `scope.layer_ownership`, configured with both layers. *Source:* V2 2.1 (any merge in a genre's row is allowed) [R].
- **groove.latin_pop.R9** [guide] The güira plays "with equal emphasis" in the derecho: give it accents (`dyn` [1, .6, .9, .6]) only if it sounds mechanical. The bongó accents 1 and 3 (highest) and 4 (lowest), sometimes with a roll on 4. *Source:* Ubisoft part 2 [R: below].
- **groove.latin_pop.R10** [guide] For a romantic verse keep a dembow light: rim or a soft snare, no 808 pressure, the guitar on top. *Source:* [R: below].
- **groove.latin_pop.R11** [guide] Judge the bongó and the güira soloed: they are the weakest sounds, and a groove render on stand-ins misleads. *Source:* [R: palette.md "Engine mapping"; LESSONS.md session 014].

## Rule room

**Fixed 50% / free 50%.** The shared value ([docs/steps/README.md](../../steps/README.md) "Rule room"); this config gives no reason to fix more.

## Shared rules, configured

| Rule | Value here | Source |
|---|---|---|
| groove.general.R1 (`groove.feel_declared`) | R2's ranges | [R]; hand-tuned |
| groove.general.R4 (`groove.velocity_levels`) | the güira in the derecho and the majao is exempt ("equal emphasis"); bongó at least 3 levels | Ubisoft part 2 [R] |
| groove.general.R10 (`loops.run_bars`) | over 8 bars (a song genre). A roll or fill in the bongó counts as the changed bar | PRODUCTION.md 4c [R] |

## Carried from v1

### Rhythm patterns per instrument (engine notation, 16 steps = one 4/4 bar)
Every pattern below is written from the sources above; velocities and the exact strokes inside them are Spectre's reading (craft). One track per drum stroke type (as with the darbuka).

**Bachata, derecho (verses; 120-135 bpm):**
```
"bongo_high": "X.x.X.x.X.x.x.x."      // all 8ths, accents on 1 and 3 (highest pitch)
"bongo_low":  "............X..."      // the lowest hit on beat 4 (sometimes a roll: "............R...")
"guira":      "x.x.x.x.x.x.x.x."      // all 8ths, equal; give it dyn [1, .6, .9, .6] only if it sounds mechanical
"segunda_bass": "x.......x...x..."    // low notes on 1, 3, 4 (voicing root, register A2)
"segunda":    "..x.x.x...x...x."      // strums on every upbeat and on beat 2 (chop 0.8-0.9)
"bass":       "0:A1:5 6:A1:2 8:D2:4 12:E2:4"   // 1, (2)&, 3, 4: the pickup into 3
"requinto":   {"style": "arp", "rate": 2}      // one note per 8th, up or down the chord
```
**Bachata, majao (choruses):** `bongo_high` `"x...x...x......."`, `bongo_low` `"............x..."` (four downbeats equal, 4 lowest); `guira` `"X...X...X...X..."` (downbeats, longer scrapes: a longer decay). Guitars and bass as in the derecho.
**Bachata, mambo (bridge or interlude):** `guira` `"x.....x.x.....x."` (1, 2&, 3, 4&); bongó fills, the bass slaps and swoops, the requinto solos; the singer stops.
**Bolero (72-90 bpm, 4/4):** bass `"0:A1:8 8:E2:4 12:A2:4"` (half, quarter, quarter); low pulse on 1 and 3 with soft chords on the and of 2 and the and of 4: `"x.......x......."` plus chords `"......x.......x."` (Soundbrenner's basic pattern); bongó martillo `"x.x.x.x.x.x.x.x."` (eight strokes, the accents Spectre's choice); maracas in 8ths; guitar or piano arpeggios. The **cinquillo** (2/4: "eighth, sixteenth, eighth, sixteenth, eighth"): `"x.xx.xx."` per half bar.
**Son clave (3-2), for bolero-son colours:** `"x..x..x...x.x..."` ("strokes on 1, 1a, 2&, 3&, 4"; the first three strokes are the tresillo: [Wikipedia, Clave (rhythm)](https://en.wikipedia.org/wiki/Clave_(rhythm))).
**Dembow (soft reggaetón-pop, 90-100 bpm):** kick `"x...x...x...x..."` (four on the floor), snare `"...x..x....x..x."` (steps 4, 7, 12, 15 counted from 1; an optional extra hit on step 10: `"...x..x..x.x..x."`), clap doubling the first snare, closed hat on quarters, shaker in 16ths with "two quiet, two loud" velocity pairs and about 50% swing (MusicRadar); "the 3+3+2 (tresillo) rhythm, complemented by a bass drum in 4/4 time" (Wikipedia, Reggaeton; [Dembow beat](https://en.wikipedia.org/wiki/Dembow_beat): "boom-ch-boom-chick", from Steely & Clevie's "Fish Market" / "Poco Man Jam" riddim, named after Shabba Ranks' "Dem Bow"). For a romantic verse keep it light: rim or a soft snare, no 808 pressure, the guitar on top.

## Checks needed

| Check id | What it measures | Value here | Threshold source | Rules |
|---|---|---|---|---|
| `groove.cell_match` (new) | per named pattern set: share of steps where each cell instrument's onsets equal the strand's template; marked bars excluded | at least 80%; warn | templates [R]; value hand-tuned | R1 |
| `groove.feel_declared` | shared | swing 50% (band strands), 50-58% (`urbano` 16ths); hand percussion drift 2-6 ms; error | [R]; hand-tuned | R2 |
| `bass.range` (new) | lowest bass note in the groove layer against the strand's floor | A1 in band strands; none in `urbano`; error | measured [R] | R3 |
| `bass.follows_chart` | shared | 80%; warn | hand-tuned | R4 |
| `clarity.masked_share` | shared; bass or 808 against the kick | 45% (`urbano` only); warn | hand-tuned | R5 |
| `groove.velocity_levels` | shared | güira exempt in derecho and majao | [R] | shared R4 |
| `scope.layer_ownership` | configured: `groove` and `harmony` | error | V2 2.1 | R8 |
