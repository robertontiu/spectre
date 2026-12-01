# Romanian folk for trap: Performance (genre config)

Adds to [docs/steps/performance.md](../../steps/performance.md). **The heavy step of this genre**: the folk lead's ornaments, slides and time are where the idiom lives (loop-backs: [workflow.md](workflow.md)). The trap kit's feel was set in Groove and is not touched here. Tags: [V] verified, [B] book, [R] sourced or measured, [I] inference, hand-tuned (docs/steps/README.md "Evidence labels"); an id such as S3 names the source in the genre README.

## The idiom's ornaments and inflections

The list performance.general.R13 checks against: mordents, trills, glissandi and slides, grace notes; turns and slides falling to the tonic; the doina cascade (a held note, a cascade of ornaments, a fall); "knots" (noduri: throat sobs, as in the doina cu noduri and hore cu noduri) and the hăulit (the melody broken by vibrating cries high up) as short breaks in the tone; on pipes a sharp tonguing for dance tunes; on the violin glides between notes, a gritty edge, a bow dug in [R S113].

## Free-rhythm forms

The tradition's free forms: doina (every region has one under a local name: hore lungă, cântec lung, de codru), taxîm. A section in one of them is marked `rubato` in this layer (and `free` in the form): it sits over a drone or a held chord, the kit rests or holds, and the grid returns at a marked bar [R S43]. Free timing is written as timing offsets and tempo ramps, not as a different metre.

## Lead modes (V2 section 9)

| Mode | What changes here |
|---|---|
| `instrument` (default) | The violin, nai, pipe or reed plays the tune with the ornaments above. A doina is an instrumental form in its own right (flutes, violin); the "Bride's sorrow" is played on violin or trumpet. Shouted couplets become a rhythmic layer in Parts. |
| `vocal_ready` | No lead. The guide melody leaves the vocal range clear and follows eight-syllable lines where shouts or couplets are meant; each word's stressed syllable on a strong beat or a longer note for the later singer. |

Source: [R S114, S115]. Spectre makes instrumentals only. Vocal styles an instrument may borrow: the mahala style's developed melisma and high expressiveness; the manele's free-rhythm melismatic introduction over a hicaz-type scale; the epic ballad's half-spoken recitative after an instrumental taxîm; the "knots" (throat sobs) of the doina cu noduri and the hăulit's vibrating high cries, played as breaks and sudden leaps [R S114].

## Rules

- **performance.romanian.R1** [tool] Ornament density on the lead lies in the genre's band: 15-50% of lead notes; at most 4 of one kind in a row; no limit inside a section marked `rubato`. *Check:* `performance.ornament_density`. *Source:* [R S113]; ornament is the melody here, so the floor is above zero; the numbers are hand-tuned; warn.
- **performance.romanian.R2** [tool] The folk lead is played, not gridded: its onset deviations have an SD of 4-25 ms or a declared constant placement of 5-30 ms behind the beat, no single unmarked onset beyond 60 ms, and where they vary they are structured (lag-1 autocorrelation at least 0.2). Notes inside a `rubato` section are exempt from the 60 ms limit. Voices the palette puts in a declared machine world are exempt. *Check:* `performance.timing_feel`. *Source:* shared defaults [R S116]; human parts 20-30 ms behind the beat read as alive against a grid [R S117]; the rubato exemption follows the room rule "a given that sets off a check carries its exemption" [R S118].
- **performance.romanian.R3** [tool] Wind leads breathe (at most 10 s of continuous sound, gaps of at least 250 ms), except bag and wheel instruments: the cimpoi (and its stand-in `dudas`) sounds continuously. *Check:* `performance.breath`, with the exemption per instrument. *Source:* shared defaults, hand-tuned; the exemption is from how the instruments work [I].
- **performance.romanian.R4** [judge] A free-rhythm section is marked and bounded: it is marked `rubato`, it sits over a drone or held chord, and the bar where the grid returns is marked; outside marked sections the lead keeps to the locked tempo. *Source:* [R S119]; performance.general.R2 [R].
- **performance.romanian.R5** [judge] (retired: voice work dropped, Spectre makes instrumentals only) Was: In `voice` mode the licence and language limits hold: Romanian words: only `hanami-ro` (or `lang: ro` on a Hanami voice); no words at all on a Lotte V voice if the brief's subject is political or the anthem is quoted; the ledger names the voice and its credit line.
- **performance.romanian.R6** [guide] Decide the story with the bow: dancing and bright reads as a wedding; dug in, sawing, long notes read as work. *Source:* [R S19].
- **performance.romanian.R7** [guide] Let a second instrument play the tune a little differently instead of doubling it exactly. *Source:* [R S120].
- **performance.romanian.R8** [guide] Lăutar timing leans and recovers: micro-rhythmic deviation with a shape, never jitter. *Source:* [R S73]; performance.general.R18 [R].
- **performance.romanian.R9** [guide] Placement and dynamics first, ornaments last; an ornament marks a note that matters (a phrase goal, a long note, a cadence), which is where the tradition puts it too. *Source:* performance.general.R19 [R].

## Rule room

**Fixed 25% / free 75%**, as shared (tested). Fixed: an ornament band, played timing with a rubato exemption, breath for breathing instruments, bounded free sections. Free: which notes are ornamented and how, the phrasing, the dynamics, every timing choice inside the bounds.

## Shared rules, configured

| Shared rule | Value in this genre | Source |
|---|---|---|
| performance.general.R6 | 15-50% of lead notes; at most 4 of one kind in a row; no limit inside a section marked `rubato` | ornament is the melody here, so the floor is above zero; the numbers are hand-tuned |
| performance.general.R8 | 95% in composed sections (lowered from 98%): the tune is re-made in performance and variation is the form; a given tune stays at 100% | [R S121]; hand-tuned |
| performance.general.R5 | vibrato, where used, 4.5-7 Hz with a delayed onset (the own wind and fiddle models use 4.6-5.8 Hz); a straight tone is in the idiom, and a long note may move by level or tone instead | [R S122]; [R S43] |
| performance.general.R13 | the ornament list above is the genre's list | as cited above |
| performance.general.R7 | lead loudness span at least 4 LU (shared default) | hand-tuned (shared) |

## Checks needed

| Check id | What it measures | Threshold in this genre | Threshold source | Rules |
|---|---|---|---|---|
| `performance.ornament_density` | ornamented lead notes over lead notes; longest run of one kind | 15-50% of lead notes; at most 4 of one kind in a row; no limit inside a section marked `rubato`; warn | ornament is the melody here, so the floor is above zero; the numbers are hand-tuned | R1 |
| `performance.timing_feel` | lead onsets minus nominal: SD, maximum, lag-1 autocorrelation; `rubato` notes exempt from the maximum | SD 4-25 ms or placement 5-30 ms late; maximum 60 ms; autocorrelation at least 0.2; error | shared defaults; [R S123] | R2 |
| `performance.breath` | longest continuous sound for wind leads; bag and wheel instruments exempt | at most 10 s; gap at least 250 ms; error | hand-tuned (shared) | R3 |
| `performance.melody_intact` | performed lead, ornaments stripped, against the melody layer | 95% in composed sections (lowered from 98%): the tune is re-made in performance and variation is the form; a given tune stays at 100%; error | V2 section 5; [R S43] | performance.general.R8 |

