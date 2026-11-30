# Latin pop: Brief (genre config)

Adds to [docs/steps/brief.md](../../steps/brief.md). Read [reference.md](reference.md) "What Latin pop covers today" (the strand table: what each carries, suits and risks) before choosing a strand.

## Targets by strand

Catalogue medians and middle halves [R: reference.md "Configuration", "Catalogue measurements", C]. Tempo estimates are octave-folded (a choice); ballad and acoustic tempos are ambiguous between a slow and a double-time reading.

| `strand` | Tempo range for `tempo_proposed` | Length range | Mode (measured share minor) | Source |
|---|---|---|---|---|
| `bachata` | 120-135 (median 128, middle half 122-133) | 3:30-4:20 (3:59; tag 2013-21: 3:40) | major (15%) | 91 tracks [R] |
| `bolero` | 72-92 (82, 77-92; "roughly around 60 to 90") | 3:15-4:00 (3:35) | major (27%) | 49 tracks; Soundbrenner [R] |
| `ballad` | 68-96 (77, 70-96) | 3:15-4:45 (4:00; 2010s albums 3:18-3:38) | major (17%) | 72 tracks [R] |
| `acoustic` | 68-96 (75) | 3:40-4:20 (4:00) | major (17%) | 29 tracks [R] |
| `urbano` | 88-100 (reggaetón median 95, nine in ten 87-102; romantic dembow albums 96, 91-114) | 2:55-3:45 (3:21; urbano singles 3:13 in 2021) | minor in reggaetón at large (73%), major in the romantic pop strand (23%) | 60 and 317 tracks; Mixgraph; Tainy "88 to 96" [R] |
| `mexicano` | 85-118 folded (banda and norteño 105); tumbados unmeasured | 2:35-3:20 (3:06) | not measured | 75 tracks, thin [R] |
| `tropical` | 99-132 pooled (113) | 3:55-4:25 | not measured | 473 tracks, three styles pooled [R] |
| no strand | not allowed (R1) | 3:00-4:00, typically 3:15-3:50 | | 201 tracks since 2010: median 3:41 [R] |

An intimate bolero-bachata reading (session 014 ran at 84) uses `strand: bolero` with the bachata cell at the bolero's tempo, 72-88 [R: reference.md, the recommendation; hand-tuned there].

## Rules

- **brief.latin_pop.R1** [tool] `strand` is set (never `null`) and is one of `bachata`, `bolero`, `ballad`, `acoustic`, `urbano`. A brief that names `mexicano` or `tropical` carries a `deviation` entry saying that no step-level patterns are researched for it and which strand's configs it borrows. *Check:* `brief.fields`, configured with this list. *Source:* "A brief names its strand first" [R: reference.md A]; the element table for the two wider strands has no patterns per instrument [R: reference.md C].
- **brief.latin_pop.R2** [tool] `tempo_proposed` and `length` lie inside the strand's row above, or the brief carries a `deviation`. *Check:* `brief.in_genre_range`, with the table. *Source:* catalogue measurements [R]; the range edges are the middle halves widened to the source ranges, hand-tuned.
- **brief.latin_pop.R3** [judge] At least one of the brief's `wrong_feelings` is one of the genre's five neighbours below, or a neighbour the strand table lists under "risks" for the chosen strand. *Source:* [R: "Nearest wrong feelings" below; reference.md strand table].
- **brief.latin_pop.R4** [guide] Choose the strand by the feeling, from the strand table: bachata for longing and a bittersweet ache that still moves; bolero for tenderness and confession; the ballad for declaration; acoustic pop for the personal and specific; urbano for warmth with a pulse. For an intimate subject the recommendation is a bolero-bachata reading. *Source:* [R: reference.md "What Latin pop covers today"].
- **brief.latin_pop.R5** [guide] A brief may add an era and a region after the strand. Region notes are sourced only, never measured; nothing after 2021 is measured, so "the newest sound" uses the strand's row and the 2024-2026 checklist. *Source:* [R: reference.md A, E].
- **brief.latin_pop.R6** [guide] State the lead's role as "the melody a singer would sing", and name who answers it. *Source:* [R: reference.md "The shared core" 1, 4].
- **brief.latin_pop.R7** [guide] Artists and records in the reference are schools and evidence, never targets to copy. *Source:* ORCHESTRATION.md standing rule 13 [R]; shared brief.general.R8.

## Rule room

**Fixed 75% / free 25%.** The shared value ([docs/steps/README.md](../../steps/README.md) "Rule room"); this config gives no reason to fix more.

## Shared rules, configured

| Rule | Value here | Source |
|---|---|---|
| brief.general.R1 (`strand`) | required; the list of R1 | [R] |
| brief.general.R4 (ranges) | the table above | [R] |

## Carried from v1: nearest wrong feelings

### Nearest wrong feelings
- **A club reggaetón banger:** full dembow kit, 808 pressure, perreo energy, a drop. The letter has a pulse, not a dancefloor.
- **A cheesy wedding-band ballad:** the standard played to please a room: sugary strings, every cliché fill, a modulation for applause.
- **A tourist "Latin" cliché:** "Latin" as decoration: castanets, flamenco flourishes, a Spanish-guitar postcard, "olé"; flamenco is Spanish, not Caribbean or Mexican, and none of these strands use castanets.
- **Melodrama:** the sob in every phrase, a crescendo that shouts what a whisper would say better, telenovela strings.
- **A generic radio love song:** the four-chord ballad with nothing specific in it, a mood that could be about anyone.

## Checks needed

| Check id | What it measures | Value here | Threshold source | Rules |
|---|---|---|---|---|
| `brief.fields` | shared; `strand` required and in the list | error | reference.md A | R1 |
| `brief.in_genre_range` | shared; tempo and length against the strand's row | error | catalogue [R]; edges hand-tuned | R2 |
