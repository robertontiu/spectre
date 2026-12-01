# Psytrance: Form

Genre config for step 6 (Form). Read the shared doc [docs/steps/form.md](../../steps/form.md) first and whole; this file holds only what psytrance adds or changes. Where the two disagree, this file wins.

Evidence tags as in [docs/steps/README.md](../../steps/README.md): [R] sourced, [M] measured, [S] a practitioner source, [V] verified, [B] a book, [I] inference, hand-tuned (a starting value that moves with the owner's verdicts). An id after the tag (S6) names the source group; the full citations are in this genre's README.

## The build and the cliff

Psytrance tracks are built like a film with a tension arc, not in verses and choruses; the main part has two or three drops; each drop is built from 16-bar sections separated by short pauses of about four beats; the breakdown comes about two-thirds in and can last up to 64 bars; simple breaks rarely exceed 16 bars and leave kick and bass off; intro and outro are sparse so DJs can mix [V S1]. A study of 28 tracks reports the same at the macro level: 8-32-bar sections, not a lot of variation [S S1, S5].

A festival or full-on extended mix at 143-145 bpm (16 bars ≈ 26.5 s); bar counts per section are hand-tuned inside the sources' ranges:

| Section | Bars | What happens |
|---|---|---|
| DJ intro | 32 | kick alone 16, then kick + bass; hats join; one FX every 8 bars |
| Drive 1 | 32-48 | the acid or lead conversation enters in 8-bar answers; a filter opens across the section |
| Break 1 | 8-16 | kick and bass rest (simple breaks of at most 16 bars); an atmosphere, a spoken line |
| Build 1 | 8-16 | snare or noise rise, filter up, then **4 beats of silence or a fill** |
| Drop 1 | 32-48 | in 16-bar blocks; a 4-beat gap between blocks re-arms the energy |
| The big breakdown | 32-64 (about two-thirds in) | the theme, pads, the most melody of the track; no kick |
| Build 2 | 16-32 | the longest build: riser, pitched `rise`, snare roll, the theme's last bars filtered up; **the cliff: 4 beats of silence** |
| Main drop | 32-64 | everything; the lead answers the theme; a second 4-beat gap halfway |
| DJ outro | 32 | elements leave until kick and bass remain (only kick and bass) |

Total about 7:30-8:30. Two or three drops [S S1]. The cliff is a cut of everything (`"exit": {"cut": {"tracks": "all", "beats": 4}}`, or `"silence"`), followed by an `impact` and a crash on the drop's first beat.

By strand: `progressive` longer evolutions, smaller breaks, the drop as a return of the bass more than an explosion; `night` short breaks; `hitech` short sections [R S2, S4].

## What the owner's ear taught [R S9]

- Two acts that do not hold together (melody.md): the coherence check is an error here, and the form may not declare `"acts": "intended"` to pass it unless the brief asks for two acts.
- On a later version: the freeze moments were quick but needed more pace and a transition, and there was a lot of repetition: seven loop runs of 16-21 bars, 59 bars without a highlight, a bare kick stop.
- Its respiros did rise (1.3-1.75); the breakdown as a tension machine is the part that worked.

## Shared rules, configured

| Shared rule | Value here | Source |
|---|---|---|
| form.general.R1 phrase unit and length | 8 bars (sections of 8, 16, 32, 48, 64); a cliff adds no bars (it is the last 4 beats of the build); total 7:00-9:00 (`hitech` 6:00-8:00) | [S S1, S2, S5] |
| form.general.R3 `form.energy_curve` | span at least 4 LU (whole tracks sit 4 dB under their loud sections) | [M S7, S3]; floor hand-tuned |
| form.general.R5 `coherence.two_songs` | error; under 58% shared cells and best-match motif under 0.45 | [R S9] |
| form.general.R6 `events.drought_bars`, `events.highlight_drought`, `loops.run_bars` | 16; 32; 12 bars. DJ intro and outro reported, not flagged | [R S9] |
| form.general.R7 `tension.respiro_rise` | on | [R S9] |

## Rules

- **form.psytrance.R1** [tool] DJ ends: an intro of 16-32 bars that begins with the kick alone or kick and bass, and an outro of 16-32 bars that ends with only kick and bass. *Check:* `form.dj_ends`. *Source:* [S S1, S5].
- **form.psytrance.R2** [tool] The shape: two or three sections typed `drop`; one section typed `breakdown` of 32-64 bars without kick and bass, starting between 50% and 75% of the track; other breaks at most 16 bars. `progressive` and `night`: the big breakdown may be 16-32 bars. *Check:* `form.break_routine` (configured for this genre). *Source:* [V S1]; [S S1, S5]; the 50-75% window around "about two-thirds" is hand-tuned.
- **form.psytrance.R3** [tool] A cliff before each drop: the build before every `drop` ends in 4 beats in which every track is cut or a fill plays alone (2 to 8 beats allowed). *Check:* `detail.build_gap` (declared here, built and checked at Detail). *Source:* [S S1, S5].
- **form.psytrance.R4** [tool] The track is one piece: the coherence check passes at this step on the full arrangement. *Check:* `coherence.two_songs`. *Source:* [R S9].
- **form.psytrance.R5** [tool] One tempo: the form declares no tempo change. *Check:* `groove.tempo_constant`. *Source:* [R S1, S2]; [I].
- **form.psytrance.R6** [guide] Work in 16-bar blocks inside the drops, with a 4-beat gap between blocks to re-arm the energy. *Source:* [S S1, S5].
- **form.psytrance.R7** [guide] Place the pre-echo: a fragment of the breakdown's theme in the first half (filtered, in another voice, in the bass), so the breakdown is a return. *Source:* [R S9].
- **form.psytrance.R8** [guide] The longest build goes before the main drop (16-32 bars): riser, pitched rise, snare roll, the theme's last bars filtered up. *Source:* [S S1, S5]; hand-tuned.
- **form.psytrance.R9** [guide] A seasoning appears in two or three places: the big breakdown (the quote), one shake in the intro, one block of the main drop, a single note in the cliff. *Source:* [R S11]; hand-tuned.

## Rule room

**Fixed 75% / free 25%**, as shared (tested and inferred). Fixed: DJ ends, the shape, a cliff before each drop, one piece, one tempo. Free: section counts and lengths inside the ranges; what each drop adds. First value; derivation of the shared values: [control-run1-analysis.md](../../v2/control-run1-analysis.md).

## Checks needed

| Check id | What it measures here | Value, severity | Threshold source | Rules |
|---|---|---|---|---|
| `form.dj_ends` | first and last section length; roles sounding in the first and last 16 bars | 16-32 bars; kick and bass (hats allowed); error | [S S1, S5] | R1 |
| `form.break_routine` | count of `drop` sections; length, kick-and-bass absence and position of the `breakdown`; length of other breaks | 2-3 drops; breakdown 32-64 bars (16-32 in `progressive`, `night`) at 50-75%; other breaks at most 16 bars; error | [V S1]; window hand-tuned | R2 |
| `detail.build_gap` | declared per drop in the form; measured after Detail | 2-8 beats, aim 4; warn at Form, error after Detail | [S S1, S5] | R3; detail.psytrance.R1 |
| `coherence.two_songs` | existing | existing thresholds; error | [R S9], calibrated | R4 |
| `groove.tempo_constant` | see groove.md | error | [I] | R5 |
