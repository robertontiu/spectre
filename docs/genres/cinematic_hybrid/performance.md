# Cinematic hybrid: Performance (genre config)

Adds to [docs/steps/performance.md](../../steps/performance.md). The mockup craft: dynamics curves, articulations and ensemble scatter make sampled and modelled sections read as players. The lead is the theme, on whichever voice carries it in each act.

## Targets

| Item | Value | Source |
|---|---|---|
| Dynamics | written as level and expression curves (swells, sfz-crescendo, `bow_env`, `/swell`, `/cresc`, timpani `/roll,cresc`), not as velocity alone | controller programming as the biggest factor [R: producer-workflow.md 2.3]; `strings_section` level barely follows velocity [R: LESSONS.md sessions 015, 018] |
| Ostinato | short bows with an accent; the "short strings" pushed forward | [R: parts.md] |
| Brass | tone brightens with level; stopped or cuivré for menace; stabs, swells, rips, falls | [R: parts.md; MANUAL.md] |
| Solo and folk voices | the tradition lives in ornaments (grace notes, slides, drones, tremolo); the theme's pitches and rhythm stay as written | [R: case-ode-relay.md "The folk relay" 6] |
| Lead loudness span | at least 8 LU between the theme's quietest and loudest statement (6 in `choir`, 5 in `pop`) | hand-tuned, as [form.md](form.md) R2 |

## Rules

- **performance.cinematic_hybrid.R1** [tool] The theme's quietest and loudest statements differ by at least 8 LU (6 in `choir`, 5 in `pop`). *Check:* `performance.loudness_span`, measured on the summed stems that carry the theme. *Source:* the theme "small" then "everyone" [R: reference.md]; values hand-tuned.
- **performance.cinematic_hybrid.R2** [tool] An exposed ostinato is not a machine gun: its notes use at least three velocity or level steps per bar pattern (an accent shape), and its section declares player scatter. *Checks:* `groove.velocity_levels` and `groove.feel_declared`, applied to parts with the function `ostinato`. *Source:* wrong: "machine-gun repeated samples on the ostinato" [R: "Characteristic imperfection" below]; three levels is the shared hand-tuned value; warn.
- **performance.cinematic_hybrid.R3** [tool] Long notes of brass, strings and choir move: at least 70% of notes longer than 600 ms in the theme-carrying parts have a level curve or an articulation that changes over the note. *Check:* `performance.long_note_motion`, 70%. *Source:* the swell as "a basic orchestral gesture" [R: palette.md "Engine mapping", gap 9]; wrong: "a choir pad with no articulation" [R: palette.md]; 70% is hand-tuned; warn.
- **performance.cinematic_hybrid.R4** [judge] Where a solo or folk instrument states the theme, its ornaments are of that instrument's tradition as the ledger names them, and they sit on the theme's long notes, phrase ends and repeats; the same ornament is not laid on every note. *Source:* "idiom in ornaments, identity in the notes" [R: case-ode-relay.md]. This gives shared performance.general.R13 its list for this genre: the ledger supplies the kinds per instrument, from the instrument's own genre or culture doc.
- **performance.cinematic_hybrid.R5** [guide] Ensemble scatter is the characteristic imperfection: players a few ms apart, a section's intonation spread, the room's length. *Source:* [R: below].
- **performance.cinematic_hybrid.R6** [guide] Spend the full dynamic once, at the arrival; one dark beat before it makes the step. Session 018: one beat at -30.7 dB RMS, then everyone at -10.3. *Source:* LESSONS.md session 018 [R].
- **performance.cinematic_hybrid.R7** [guide] After the first full render, read per-stem levels per act before shaping anything else. *Source:* LESSONS.md session 018 [R].

## Rule room

**Fixed 25% / free 75%.** The shared value ([docs/steps/README.md](../../steps/README.md) "Rule room"); this config gives no reason to fix more.

## Shared rules, configured

| Rule | Value here | Source |
|---|---|---|
| performance.general.R2 (`performance.timing_feel`) | solo leads: default. Section leads: the section's declared scatter counts as the placement | [I] |
| performance.general.R5 (`performance.long_note_motion`) | 70% (R3) | hand-tuned |
| performance.general.R7 (`performance.loudness_span`) | R1 | hand-tuned |
| performance.general.R8 (`performance.melody_intact`) | 100% for a given tune, in every statement and on every instrument | shared |

## Carried from v1: characteristic imperfection

**Characteristic imperfection** (item 6) [H]: ensemble scatter (players a few ms apart, a section's intonation spread: `strings_section` does this), the room's length, drum ensembles that are not quantised to one sample. Wrong: machine-gun repeated samples on the ostinato, a choir that is one voice copied, a quantised drum hit stack, a brassy synth pad pretending to be a horn section.

## Checks needed

| Check id | What it measures | Value here | Threshold source | Rules |
|---|---|---|---|---|
| `performance.loudness_span` | shared; on the theme-carrying stems | 8 LU (6 `choir`, 5 `pop`); warn | hand-tuned | R1 |
| `groove.velocity_levels`, `groove.feel_declared` | shared; on `ostinato` parts | at least 3 levels; scatter declared; warn | hand-tuned | R2 |
| `performance.long_note_motion` | shared | 70%; warn | hand-tuned | R3 |
