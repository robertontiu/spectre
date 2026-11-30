# Ukrainian folk for trap: Harmony (genre config)

Adds to [docs/steps/harmony.md](../../steps/harmony.md). A **light** step in this genre, after Melody and Palette: the tune is given to it and stays unchanged (harmony.general.R8). Tempo and key are already locked by Melody. Evidence labels as in [docs/steps/README.md](../../steps/README.md): [V] verified in this research session (2026-11-30), [R] sourced or measured in this repository, [I] inference, hand-tuned. "reference.md" is the v1 research, carried whole: open the section a rule names.

## What the chart is here

- **Folk-trap default:** a drone on the modal centre (session 005: one centre, E), or a loop of at most four chords. Dumy are recitative "over a drone" [R: reference.md "Rhythms"].
- **The village textures are lines, not chords:** unison, heterophony (seconds and thirds that close to a unison), a drone in the north, a group "bass" with a solo upper voice that cadences at the octave. They are written in Parts; the chart only states the centre they close to. **Stacked or parallel open fifths and fourths are not the documented texture** (the v1 text was corrected on 2026-11-25) [R: reference.md "Instruments" (correction), "Modes and harmony", "Per region"].
- **Later layer:** chant and dance melodies "come close to Western diatonic and functional-harmonic models"; the later historical songs have "march rhythms that reflect underlying harmonic progressions": the functional, march-like chart is the one an anti-war brief avoids [R: reference.md "Mode note across regions", "Steppe south and Cossack song"].

## Rules

- **harmony.ukrainian.R1** [tool] Each section form is a drone (marked `drone`, with its pitch class) or uses at most four distinct chords, with at most one change per bar. A section marked `functional` with a reason (lăutar, later-layer or choral material) is exempt from the count. *Checks:* `harmony.chord_count`, `harmony.rhythm`. *Source:* the free song over one held drone or chord [R: reference.md]; trap loops are harmonically plain [V: RouteNote; Native Instruments]; the numbers are hand-tuned; warn.
- **harmony.ukrainian.R2** [tool] The chart stays inside the melody's declared mode: at least 95% of the chord tones are tones of the mode, unless the chord is marked `borrowed` with a reason. *Check:* `harmony.mode_fit`. *Source:* "keep out the chords that would turn the mode into a key" (harmony.general.R18) [R]; the idiom's modes [R: reference.md]; 95% is hand-tuned; warn.
- **harmony.ukrainian.R3** [judge] The chart's home is the tune's: the drone or the tonic chord is on the pitch the stanzas close to (the unison or octave of the cadence). A chart centred elsewhere names the reason. *Source:* [R: reference.md "The shared core"]; harmony.general.R9 [R].
- **harmony.ukrainian.R4** [guide] With a drone or a one-chord loop, movement comes from the 808's notes, the upper lines and the texture, not from changes. A one-note 808 leaves gaps in the low spectrum that the master then fills with lifts: let the chart give the 808 at least a second bass note (the fifth, the seventh below). *Source:* harmony.general.R18 [R]; [R: LESSONS.md session 005, Mix].
- **harmony.ukrainian.R5** [guide] Open intervals during the line, a unison at its end: let the chart leave room for seconds and thirds in the parts and state only where they meet. *Source:* [R: reference.md "The shared core"].

## Rule room

**Fixed 50% / free 50%**, as shared (hand-tuned). Fixed: a small chart or a drone, inside the mode, centred where the tune closes. Free: drone or chords, which chords, where the one change sits. First value; derivation of the shared values: [control-run1-analysis.md](../../v2/control-run1-analysis.md).

## Shared rules, configured

| Shared rule | Value in this genre | Source |
|---|---|---|
| harmony.general.R4 | changes on beat 1 or 3 of the written bar (the half-time feel puts the backbeat on 3); at most 1 change per bar | CRAFT.md 2 [R]; hand-tuned |
| harmony.general.R5 | phrase unit 4 bars; a free-rhythm section (doina, duma, solo recitative) is marked `irregular` | CRAFT.md 6 [R]; reference.md |
| harmony.general.R6 | over a `drone` every tone of the declared mode counts as allowed; `melody.chord_fit` at 70% otherwise | shared default; [I] |

## Shared rules, overridden

- harmony.general.R7 (tempo and key lock): off. Reason: Melody is the first musical step of this workflow and locks both.
- harmony.general.R10 (cadences at phrase ends): on a `drone` section a held centre counts as the arrival. Reason: a drone has no cadence of its own; the tune closes over it.

## Checks needed

| Check id | What it measures | Threshold in this genre | Threshold source | Rules |
|---|---|---|---|---|
| `harmony.chord_count` | **new.** Distinct chords per section form (a `drone` counts as one) | at most 4, unless `functional`; warn | hand-tuned | R1 |
| `harmony.rhythm` | changes per bar; onsets on the strong positions | at most 1 per bar; beats 1 or 3; warn | hand-tuned | R1 |
| `harmony.mode_fit` | **new.** Share of chord tones inside the melody's declared mode | at least 95%; warn | hand-tuned | R2 |

## Sources

- [R] docs/UKRAINIAN.md in [reference.md](reference.md); docs/LESSONS.md sessions 005, 006, 011; docs/steps/harmony.md R17-R19.
- [V] RouteNote and Native Instruments (URLs in [workflow.md](workflow.md)).
