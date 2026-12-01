# Joc țigănesc: Performance (genre config)

Adds to [docs/steps/performance.md](../../steps/performance.md). **The main step of this genre.** Background, with every source: [reference/violin-idiom.md](reference/violin-idiom.md); engine articulations: [reference/band-and-patterns.md](reference/band-and-patterns.md) "Engine mapping".

## What the step does

It turns the plain strains into a primaș playing them: ornaments, slides, bowing, vibrato, accents, the placement against the band, double stops; and it varies each round. It also plays the preludes and interludes Form marked. It does not rewrite a strain's notes: a variation that needs new notes is a request to Melody ([workflow.md](workflow.md) "Who owns the variation"). The band's time is not this step's: a place where the band must hold with the violin is a request to Groove + Parts.

## The lăutar violin

**Left hand.** A flat-fingered hold gives "a wide, slow vibrato"; shifts are slow and audible, "often shaped as expressive glissandi". Measured string vibrato elsewhere is 5.5-8 Hz and 0.2-0.35 semitones wide; the lăutar vibrato sits at the slow, wide end.

**Bow.** Often held above the frog "for short, sharp strokes"; the typical stroke has "a pause in the middle", separating an on-beat from an off-beat.

**Ornaments, the *floricele*** and where each belongs:

| Ornament (engine mark) | Where |
|---|---|
| grace note, acciaccatura (`/g-1`, `/g+1`) | on strong beats and on the target notes of phrases, crushed into the note, mostly from a semitone below (the reference: 32 of 35 graces a semitone below, all on the beat) |
| trill (`/tr+1`), "false lăutar trill" (`/ftr+1`: an intense tremolo with brief touches of the upper note) | long notes |
| mordent, upper and lower (`/m+1`) | short accented notes |
| slide into the note (`/sl-3`), sliding appoggiatura, sliding trill, sliding mordent | long notes: "a long note is not simply played but is either approached by an elaborate ornament" or slid into |
| fall, short terminal glissando (`/fall-3`) | phrase endings (the Moldavian school) |
| gruppetto, turn (`/turn`) | between two notes of a slow phrase |
| double stop (`/d=D4`), open-string drone | climaxes; the unison or contrary-motion pair as an event |
| tremolo (`/trem`), pizzicato (`/pz`), spiccato (`/sp`), harmonic (`/h`), accent (`/acc`), staccato (`/s`) | colour and bowing |

**What separates the real thing from a cliché:**
- Ornaments are **placed, not sprayed**.
- **Vibrato only on notes long enough to bloom**, starting after the attack and widening; none on sixteenths; runs clean.
- **Bow attacks speak:** up-bow pickups into a down-bow downbeat, short sharp strokes with a gap in fast passages, a bitten accent at the peak, a slurred run inside one bow. In the reference: up-bows mostly on the sixteenth after beat 2 (the start of the pickup), down-bows on downbeats, staccato eighths on the beats, few slurs (mostly pairs), ties across beats.
- **The 2/4 swings in the violin only:** it plays "just too early, or just too late" against the afterbeat, never stiff on the grid, while bass and chords stay steady.
- **Phrases breathe:** a long note at the phrase end (often with a grace or a fall), a breathing space, then the three-sixteenth pickup.

**Intonation.** "Non-tempered intonation and microchromatic inflections" are part of the style: leading tones pulled up into their resolution, the augmented second played wide, never a sloppy pitch. **Tuning:** scordatura is common in Oltenia and Muntenia (E lowered to D: G-D-A-D).

**The primaș's vocabulary:** chromatic runs, double stops, arpeggios; breathing spaces; lingering on the dominant.

**The "cold" violin.** `cold` 0-1 gives less and later vibrato, a leaner low body, a clearer 2.5-5 kHz; about 0.3-0.6 keeps the wide slow vibrato on long notes (010 used 0.45 with more bow noise).

## Shared rules, configured

| Rule | Value here | Source |
|---|---|---|
| performance.general.R2, lead timing | SD 8-25 ms against the grid, maximum 60 ms, structured (lag-1 autocorrelation at least 0.2); written anticipations count | "just too early, or just too late" [R]; listeners' tolerance (shared); the lower bound is hand-tuned |
| performance.general.R4, breath | not a wind lead: off. The phrase-end gap is checked by `melody.phrase_rests` surviving in the performed line | pool marking |
| performance.general.R5, vibrato | rate 5-7 Hz, extent 0.2-0.4 semitones, onset delayed | measured string vibrato 5.5-8 Hz, 0.2-0.35 semitones (Timmers & Desain 2003) [R]; "wide, slow" places the lăutar at the slow, wide end [R]; the shifted band is hand-tuned |
| performance.general.R6, ornament density | 8-35% of lead notes over the track; at most 2 of the same kind in a row | lower bound: 35 graces on 445 notes (7.9%) in a *simplified* teaching score [R: violin-idiom.md]; upper bound hand-tuned ("placed, not sprayed") |
| performance.general.R7, loudness span | at least 6 LU between the lead's quietest and loudest phrase | "LRA at least 6 LU"; "a quieter slow opening, the climax loudest" [R]; hand-tuned as a lead-stem value |
| performance.general.R8 | 98% in composed sections; sections Form marks `prelude` or `paraphrase` exempt | shared |
| performance.general.R9, R16 | apply to `prelude` and `paraphrase` sections (the primaș's free playing); chord fit at least 50% | [V: Rădulescu 1993] for the low share |
| performance.general.R13, ornament kinds | the table above | [R] |

## Rules

- **performance.joc_tiganesc.R1** [tool] Vibrato is on long notes only: no lead note of a sixteenth or shorter carries vibrato (at slow tempos sixteenths are marked `nv`), and where a note has vibrato its onset is delayed after the attack. *Check:* `performance.vibrato_placement` (new). *Source:* "vibrato only on notes long enough to bloom ... none on 16ths" [R: violin-idiom.md]; "at slow tempos 16ths pick up vibrato (mark `nv`)" [R: LESSONS.md, 010].
- **performance.joc_tiganesc.R2** [tool] Grace notes are placed: at least 70% of them fall on a beat of the 2/4 (sixteenth positions 0 and 4 of the bar) or on a phrase's last long note, and at least 70% approach their main note by a semitone or a tone. *Check:* `performance.grace_placement` (new). *Source:* the reference: 35 graces, all on the beat, 32 a semitone below [R: violin-idiom.md]; 70% is hand-tuned (the reference is one simplified part).
- **performance.joc_tiganesc.R3** [tool] Double stops are playable: the two notes lie on adjacent strings within a hand's reach in one position, or one of them is an open string; a same-pitch unison (a stopped note against the open string) is allowed. *Check:* `performance.double_stop_playable` (new). *Source:* "`d=` double stops accept pairs no violin can play (hand-check playability; a same-pitch unison renders well)" [R: LESSONS.md, 010]; violin fingering limits [B: Adler, *The Study of Orchestration*].
- **performance.joc_tiganesc.R4** [tool] The engine's note syntax is respected on the lead: velocity comes after the articulations (`step:note:len/art:vel`). *Check:* `performance.violin_syntax` (new; a parse check on the layer). *Source:* [R: LESSONS.md, 010].
- **performance.joc_tiganesc.R5** [judge] The ornament level rises with the rounds: the ledger gives a level for each round, the first statement of each strain is the plainest, no later round has fewer ornamented notes than the first, and the last round has the most (or the ledger says which round is the peak and why). *Source:* "something changes every strain: a new variation of the tune, an ornament level"; "the violin taking more risks" [R: reference/mix-and-master.md, Configuration; reference/tradition.md "The wedding"]. (Read with performance.general.R14.)
- **performance.joc_tiganesc.R6** [judge] Ornament kinds sit on the notes they belong to: trills and false trills on notes of an eighth or longer, mordents on short accented notes, slides into long notes or out of phrase ends, graces on beats and target notes. A trill on every other sixteenth, slides on most notes, or one ornament kind making up most of the ornaments, fails. *Source:* the table above [R: violin-idiom.md]; "wailing vibrato on everything ... a sobbing violin" is the tourist cliché [R: tradition.md]. (This is performance.general.R13 made specific; the two are judged as one goal.)
- **performance.joc_tiganesc.R7** [judge] Pickups and downbeats are bowed differently: the three-sixteenth pickups are lighter (lower velocity, detached or up-bow) than the downbeat they lead to, which carries an accent or a longer bow; fast runs are either slurred in groups or detached with gaps, as marked, not uniform. *Source:* the bowing of the reference and "bow attacks speak" [R: violin-idiom.md].
- **performance.joc_tiganesc.R8** [guide] Decide the bow before the ornaments. A line with the right strokes and no ornaments already dances; ornaments on a stiff line make a decorated stiff line. *Source:* performance.general.R19; [R: violin-idiom.md].
- **performance.joc_tiganesc.R9** [guide] Pull the leading tones up and play the augmented second wide where the engine allows a pitch offset; never loosen the pitch elsewhere. *Source:* [R: violin-idiom.md "Intonation"]. Engine support for per-note cents on `violin` is not documented: an open item if it is missing.
- **performance.joc_tiganesc.R10** [guide] Let the violin be early or late against a band that does not move; do not ask the band to follow in the dance. In a prelude the violin is free and the band waits. *Source:* [R]; [V: Rădulescu 1993].
- **performance.joc_tiganesc.R11** [guide] A fused double stop, a unison reached from both sides, the held dominant: play the track's one event plainly, with the band thin. *Source:* [R: LESSONS.md, "Across genres", 010].
- **performance.joc_tiganesc.R12** [guide] Also perform the exposed band lines lightly: the bass's glide into a note, a ghosted sixteenth before the afterbeat. Never more detail than the violin has. *Source:* [R: band-and-patterns.md]; performance.general.R15.
- **performance.joc_tiganesc.R13** [guide] Avoid the showpiece: no sudden presto for effect, no vibrato on everything, no quotation of a famous csárdás. The real thing is a dance for a room, with steady time and a purpose. *Source:* [R: tradition.md].

## Rule room

**Fixed 25% / free 75%**, as shared (tested). Fixed: floors and placements only (vibrato on long notes with a delayed onset, the placement and approach of grace notes, playable double stops, the note syntax, an ornament level that rises with the rounds, ornament kinds on the notes they belong to, pickups lighter than their downbeats). Free: which notes are ornamented and with what, the bowing, the dynamics, every timing choice. First value; derivation of the shared values: [control-run1-analysis.md](../../v2/control-run1-analysis.md).

## Calls and shouts

Wordless shouts are instruments (owner decision 2026-12-01); worded shouts went with the voice mode (removed 2026-12-01 with voice work: Spectre makes instrumentals only). Shouts (*strigături*) follow "the cadence of the steps", usually eight syllables a line, by one person, a group in unison, or two groups in dialogue; a *comandă* is one short word from the dance leader, here an open-vowel cry. Short notes, short fades, `push_ms` 0 when several shout together. A wordless slow line for the opening takes natural vibrato. Open vowels ("ah", "hey") only. [R: the former reference/voice-mode.md, in git history]

## Shared rules, overridden

- performance.general.R4: off. Reason: the lead is a bowed string. Source: the pool's instrument marking.

## Checks needed

| Check id | What it measures | Default here | Threshold source | Rules |
|---|---|---|---|---|
| `performance.vibrato_placement` (new) | vibrato on lead notes by note length; vibrato onset delay | none on notes of a sixteenth or shorter; delayed; error | reference; LESSONS.md 010 | R1 |
| `performance.grace_placement` (new) | share of graces on beats or phrase-final long notes; share approaching by 1-2 semitones | at least 70% each; warn | reference score; hand-tuned | R2 |
| `performance.double_stop_playable` (new) | each double stop against violin string and hand-span limits | all playable; error | Adler [B]; LESSONS.md 010 | R3 |
| `performance.violin_syntax` (new) | order of articulation and velocity fields on lead notes | valid; error | LESSONS.md 010 | R4 |
| `performance.timing_feel` | lead onsets against the grid | SD 8-25 ms; maximum 60 ms; autocorrelation at least 0.2; error | hand-tuned | performance.general.R2 |
| `performance.long_note_motion` | vibrato rate and extent on long notes | 5-7 Hz; 0.2-0.4 semitones; warn | Timmers & Desain via reference; hand-tuned | performance.general.R5 |
| `performance.ornament_density` | ornamented notes over lead notes; runs of one kind | 8-35%; at most 2; warn | reference; hand-tuned | performance.general.R6 |
| `performance.loudness_span` | lead stem, loudest minus quietest phrase | at least 6 LU; warn | hand-tuned | performance.general.R7 |
| `performance.breath` | | off | pool marking | performance.general.R4 |
| `performance.velocity_shape`, `performance.articulation_variety`, `performance.melody_intact`, `melody.chord_fit` (free sections, 50%), `performance.vocal_ready` | as shared | shared | shared | performance.general |

## Sources

[R] reference/violin-idiom.md (Wikipedia "Romanian folk violin", BabaYaga Music, the ornament study, "Gypsy style", Timmers & Desain 2003, the analysed reference score); reference/band-and-patterns.md; reference/tradition.md; docs/LESSONS.md (010). [V] S. Rădulescu 1993. [B] S. Adler, *The Study of Orchestration* (violin double stops).
