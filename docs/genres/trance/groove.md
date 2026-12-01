# Trance: Groove

Genre config for step 5 (Groove). Read the shared doc [docs/steps/groove.md](../../steps/groove.md) first and whole; this file holds only what trance adds or changes. Where the two disagree, this file wins.

Evidence: [reference.md](reference.md) is the v1 brief carried whole; sections are cited by title. Labels: [V] [B] [R] [I] and hand-tuned as in [docs/steps/README.md](../../steps/README.md); [M] measured, [S] a named source, [H] hand-tuned are the v1 brief's own labels, kept where a value is carried over.

**The bass lives here** (V2 2.1): it is written between the kicks, as one unit with them, and it follows the chart's roots.

## The grid

| Voice | Pattern | Feel |
|---|---|---|
| kick | every beat, short and punchy | straight |
| clap or snare | 2 and 4, with a 0.5-1.5 s reverb tail (Mix) | straight |
| open hat | the offbeat 8ths (`..x...x...x...x.`) | straight |
| closed hat, shaker | 16ths for drive; added in builds | straight |
| offbeat bass | one note on the "and" between kicks (`..x...x...x...x.`): the classic progressive and uplifting pulse | straight |
| rolling bass | three 16ths between kicks (`.xxx.xxx.xxx.xxx`, kick-bass-bass-bass): drives harder; drops and tech-leaning tracks | straight |

[R: reference.md "Configuration", Meter and groove; "Tempo and groove"; "Bass: offbeat and rolling"] [S for the drums; the two bass patterns are craft knowledge, unsourced in v1: H].

Straight 16ths: swing 0.5, `humanize_ms` 0-1 on the drums. In the `progressive` strand: correlated humanizing and a light 16th swing only on hats, percussion and keys ("progressive trance rewards groove over metronomic precision") [R: reference.md "Tempo and groove"; H, Settings] [S]. Keep percussion simple; strip the beat back where bass and lead are busy. `hard` and `raw`: techno-leaning drums, constant 16th hats, layered claps and a snare on 2 and 4, 909 colours [R: reference.md G rows 7, 8].

**The sidechain is part of the groove:** bass, chords and pads duck to the kick, attack about 1 ms, release 80-120 ms. "The pump is part of the sound, not just a mix fix." The offbeat placement is the first carve; the sidechain is the second [R: reference.md "Bass"; "Mixing and loudness"] [S]. The pattern is declared here; the routing is Mix's.

## Shared rules, configured

| Shared rule | Value here | Source |
|---|---|---|
| groove.general.R1 feel ranges | kick, clap, bass: swing 0.5, placement 0, humanize 0-1 ms. Hats, percussion: swing 0.5 (`progressive`: up to 0.54, structured drift allowed) | [R: reference.md "Tempo and groove"; H] [S]; 0.54 is hand-tuned |
| groove.general.R2 microtiming | drums and bass: SD at most 1 ms; hats and percussion in `progressive`: at most 8 ms | hand-tuned from `humanize_ms` 0-1 |
| groove.general.R4 velocity levels | kick, clap and bass declared mechanical; hats need 3 levels | hand-tuned |
| groove.general.R5 syncopation band | reported only: the four-on-the-floor grid with an offbeat answer is the genre | hand-tuned |
| groove.general.R9 `bass.follows_chart` | 90%: the bass plays the chart's roots | [R: reference.md "Bass" (`"voicing": "root"`)]; value hand-tuned |
| groove.general.R10 `loops.run_bars` | 12 bars (DJ genre) | [R: PRODUCTION.md 4c; the owner on the earlier trance tracks: loops "go way too long before breaking or releasing the tension"] |

## Rules

- **groove.trance.R1** [tool] The kick plays on every beat of every bar in which it plays at all. *Check:* `groove.four_on_floor`. *Source:* [R: reference.md "Configuration", Meter (Wikipedia: a kick on every downbeat)] [S].
- **groove.trance.R2** [tool] The bass has no onset on the kick's beat: it is an offbeat or a rolling pattern. *Check:* `groove.kick_slot_clear`. *Source:* [R: reference.md "Bass: offbeat and rolling"; "Mixing and loudness" (the offbeat placement is the first carve)] [H: craft knowledge, unsourced in v1].
- **groove.trance.R3** [tool] One tempo for the whole track. *Check:* `groove.tempo_constant`. *Source:* [R: reference.md "Configuration" (intro and outro must let a DJ blend)] [S]; the rule itself is [I].
- **groove.trance.R4** [tool] Kick and bass do not sit on the same pitch at the same instant, and the bass's masked share against the kick is at most 45%. *Check:* `clarity.masked_share`. *Source:* [R: LESSONS.md sessions 008, 013 (a bass on F♯1/G1 spills into the 40 Hz band), 016; reference.md B ("when the bass line sits on the kick's own note")]; 45% is the shared hand-tuned default.
- **groove.trance.R5** [guide] The pulse voice is the kick; the answering voice is the offbeat (open hat and bass). The clap on 2 and 4 is the backbeat. *Source:* [R: reference.md "Configuration", Meter and groove].
- **groove.trance.R6** [guide] Balance the rhythm section under the music early: with kick and bass constant, adding or removing hats moved section loudness by about 0.1 LU, and the arc was a flat ruler. *Source:* [R: LESSONS.md session 016].
- **groove.trance.R7** [guide] Offbeat for patience, rolling for drive; a track may change between them at the main drop. *Source:* [R: reference.md "Bass: offbeat and rolling"] [H].
- **groove.trance.R8** [guide] Check 31 and 40 Hz in the kick and bass stems before anything is built on them: a kick with nothing under 50 Hz or a bass spilling into 40 Hz shows up later as the master's EQ at its limit. *Source:* [R: LESSONS.md session 013].

## Rule room

**Fixed 50% / free 50%**, as shared (inferred). Fixed: four on the floor, the bass between the kicks and on the roots, one tempo. Free: offbeat or rolling, the hats, the percussion. First value; derivation of the shared values: [control-run1-analysis.md](../../v2/control-run1-analysis.md).

## Checks needed

| Check id | What it measures here | Value, severity | Threshold source | Rules |
|---|---|---|---|---|
| `groove.four_on_floor` | as in the techno config: onsets on all four quarters in every bar with a kick | error | reference.md "Configuration" [S] | R1 |
| `groove.kick_slot_clear` | bass onsets coinciding with kick onsets | none; error | reference.md "Bass" [H] | R2 |
| `groove.tempo_constant` | distinct tempo values in the groove and form layers | 1; error | [I] | R3; form.trance.R5 |
| `clarity.masked_share` | shared; bass against kick in a groove loop | 45%; warn | hand-tuned | R4 |
| `bass.follows_chart` | shared | 90%; warn | hand-tuned | groove.general.R9 |

## Sources

- [R] reference.md "Configuration", "Tempo and groove", "Bass: offbeat and rolling", "Mixing and loudness", G, H; docs/LESSONS.md sessions 008, 013, 016; docs/PRODUCTION.md 4c.
