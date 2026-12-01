# Caroling: Performance (genre config)

Adds to [docs/steps/performance.md](../../steps/performance.md). **Rewritten 2026-11-30 for instruments playing the choir parts**; the voiced knowledge is at the end and in [reference/voice-mode.md](reference/voice-mode.md).

## The principle: played as if sung

"The carol is sung, or played as if sung: phrases end with breaths" [R: strands-and-masters.md "The shared core"]. The group is small, close together, "breathing together, slightly uneven" [R: tradition.md]. So the performance of an instrumental carol is a choir's:

- **Breath.** Every phrase of the tune ends with a lift: the last note is shortened so that there is air before the next upbeat. The parts under it lift with it. This holds for bowed strings, organ and bells too, which do not need to breathe.
- **Phrase dynamics.** Each phrase grows to its goal note and falls away; the carol books mark dynamics per stanza (*p* ... *cr* ... *f*) [R: strands-and-masters.md, Configuration].
- **Time.** No swing, no placement ahead of or behind the beat. Rubato at phrase ends and a ritardando into the last chord (the ritardando is in Form's tempo map; the small phrase-end give is here).
- **A group, not a machine.** Entries are close but not identical. For singers, onsets about 50 ms apart are heard as asynchrony and listeners notice 10-38 ms [R: voice/MIXING.md section 3, D'Amario et al. 2019]; for the instrumental ensemble keep the spread of the four parts' onsets inside about 10-25 ms [I, carried from the wordless-choir value of voice-mode.md; hand-tuned].
- **Plain delivery.** No ornaments beyond what Parts wrote as passing notes; no scoops, falls, growls or slides.

**Per instrument** (default mode):
- *Brass:* tongued starts, full-length notes inside a phrase, a taper on the phrase-final note; soft and round [R: tradition.md]. A brass group covers long lines by staggering breaths between players [V, via search: a drum-corps brass manual]; a quartet with one player per part cannot, so it lifts at the phrase ends.
- *Strings:* legato inside the phrase, a new bow or a lift at the phrase end; narrow vibrato starting after the attack (choral tone is narrower in vibrato than solo tone [R: voice-mode.md, Ternström]).
- *Organ:* no dynamics on a held note and no velocity; phrasing is made by note length (the lift) and by registration changes between verses. The phrase-end lift matters most here.
- *Handbells and other bells:* ring on (LV) unless damped; martellato, shake, thumb damp and mallets are the instrument's articulations [R: strands-and-masters.md, strand E]. "LV smears the beat": damp before a chord change that would clash.

## Shared rules, configured

| Rule | Value here | Source |
|---|---|---|
| performance.general.R2, timing | lead: SD 4-15 ms around the beat, no declared placement, maximum 40 ms; swing none | "no backbeat", rubato only [R]; values hand-tuned |
| performance.general.R4, breath | applies to **every** lead here (see R1), at most one phrase of the tune (two or four carol bars) and never over 10 s | shared default; [R: "phrases end with breaths"] |
| performance.general.R5, vibrato | where used, 4.5-7 Hz (shared), delayed; none on brass in a chorale by default | shared; the brass default is [I] |
| performance.general.R6, ornament density | 0-5% of lead notes; a descant up to 10% | "plain"; hand-tuned |
| performance.general.R7, loudness span | at least 4 LU between the lead's quietest and loudest phrase | shared default; LRA 6-8 LU is the master's target [R] |
| performance.general.R8 | 100% for a given tune | LESSONS.md 021 [R] |
| performance.general.R13, ornament kinds | none for the lead; passing notes are Parts'; bell articulations (LV, damp, martellato, shake) for bells | [R] |
| performance.general.R9, R16 | not applicable: there is no improvised solo | [workflow.md](workflow.md) |

## Rules

- **performance.caroling.R1** [tool] Every phrase end of the tune (the melody layer's phrase marks; for a given carol, the rows of its phrase table) has a lift: a gap of at least 150 ms before the next phrase's first note, made by shortening the phrase-final note. Every sustained part sounding under that phrase end has a gap or a level dip of at least 6 dB within 100 ms of it, unless the part is declared a held pedal or a ringing bell. *Check:* `performance.phrase_lift` (new). *Source:* "phrases end with breaths"; "breathing together" [R]; the 150 ms, 6 dB and 100 ms are hand-tuned.
- **performance.caroling.R2** [tool] The four parts start together but not identically: at shared note onsets the spread between the earliest and the latest part has a median of 5-25 ms and no onset pair is more than 40 ms apart. Organ and other single-player polyphonic instruments are exempt. *Check:* `performance.ensemble_spread` (new). *Source:* asynchrony thresholds for singers [R: voice/MIXING.md section 3]; the band is hand-tuned.
- **performance.caroling.R3** [tool] In `voice` mode every voice on a line with words has `push_ms` 0 and `humanize_ms` 0, and each worded line starts after a rest of at least an eighth note (it is not tied to a preceding vowel). *Check:* `performance.voice_word_alignment` (new; voice mode only). *Source:* measured on session 012: four voices starting "Peace" up to 36 ms apart and tied to an "ah" gave 4 words of 8; aligned and after a rest, 8 of 8 [R: voice-mode.md "Diagnosis"].
- **performance.caroling.R4** [judge] The inner parts and the bass are performed under the tune: their phrase dynamics follow the lead's shape in the same phrases, and none of them is louder in velocity or level curve than the lead in a section where the lead plays, except a declared solo of that part. *Source:* "inner parts ... kept softer than the tune"; "lower voices go under the tune, not over it" [R: mixing-and-layering.md; voice-mode.md]; performance.general.R15.
- **performance.caroling.R5** [judge] The verse plan is audible in the playing: for each verse the ledger states its dynamic level (in the carol books' terms, *p* to *f*), the levels differ between at least two verses, and the layer's velocities or level curves agree with the stated levels. *Source:* dynamics per stanza in the carol books [R: strands-and-masters.md, Configuration].
- **performance.caroling.R6** [guide] Shape each phrase toward the word it would carry. The underlay tables give the stressed syllables of the verified carols; an instrument can lean on the same notes. *Source:* "dynamics and texture follow the words" [R]; [R: carols.md].
- **performance.caroling.R7** [guide] Slightly uneven is right, sloppy is not: keep the spread small and the pitch true. A choir's pitch scatter is tolerated up to about 14 cents but none is preferred. *Source:* Ternström [R: voice-mode.md].
- **performance.caroling.R8** [guide] Give the phrase-final note a taper, not a cut, and let the upbeat that follows be lighter than the downbeat it leads to. *Source:* [I] from sung phrasing; performance.general.R11.
- **performance.caroling.R9** [guide] The meeting of two parts on one pitch, the octave fall onto a held note: mark such moments by doing less (softer, straighter, later vibrato). *Source:* [R: LESSONS.md, 012].

## Rule room

**Fixed 25% / free 75%**, as shared (tested). Fixed: a lift at every phrase end, the onset spread band of the four parts, worded voices on the grid in `voice` mode, the parts performed under the tune, a dynamic level per verse with a real difference between verses. Free: every phrase shape, the dynamics inside the verse plan, every timing choice inside the band. First value; derivation of the shared values: [control-run1-analysis.md](../../v2/control-run1-analysis.md).

## Voice mode (opt-in)

The lead is the sung tune ("lead: voice", V2 9). From [reference/voice-mode.md](reference/voice-mode.md):
- `svs_vibrato` 0.3-0.5 on choir voices (choral mode has narrower vibrato); one voice at 0.7-1 only if it is meant as a soloist.
- Timing scatter belongs on wordless textures (`push_ms` spread over ±10-25 ms); worded lines are aligned (R3). Give a worded line its own breath (`inhale`, a rest before the first word).
- Different `seed`s per singer give the pitch scatter; do not add detune.
- Words: only public-domain words or original ones; the terms of the voices' licence apply (credits; no political subject) [R: voice-mode.md "Words"].
- performance.general.R4 (breath) applies as shared to a voice.

## Shared rules, overridden

- performance.general.R1 and performance.general.R5: off for organ, handbell, celesta, glockenspiel and piano leads. Reason: these instruments cannot change a note after its attack, and the organ has no touch dynamics; their phrasing is in note lengths (R1) and, for struck instruments, in velocity (R1 of the shared doc stays on for bells and piano). Source: [I] from the instruments.
- performance.general.R3 (two articulation classes): `warn` only. Reason: a chorale is mostly legato with phrase-end lifts; the lift is checked by performance.caroling.R1.

## Checks needed

| Check id | What it measures | Default here | Threshold source | Rules |
|---|---|---|---|---|
| `performance.phrase_lift` (new) | gap after each phrase-final note of the lead; gap or level dip of each sustained part within a window around it | at least 150 ms; 6 dB within 100 ms; error for the lead, warn for the parts | hand-tuned | R1 |
| `performance.ensemble_spread` (new) | spread of onsets across the four parts at shared note starts | median 5-25 ms; maximum 40 ms; warn | voice research; hand-tuned | R2 |
| `performance.voice_word_alignment` (new, voice mode) | `push_ms`, `humanize_ms` of voices with lyrics; rest before each worded line | 0 and 0; at least an eighth; error | measured, session 012 | R3 |
| `performance.timing_feel` | lead onsets against the grid | SD 4-15 ms; maximum 40 ms | hand-tuned | performance.general.R2 |
| `performance.ornament_density` | ornamented lead notes | 0-5% (descant 10%); warn | hand-tuned | performance.general.R6 |
| `performance.breath` | every lead, not only wind and voice | at most 10 s; gap at least 150 ms | shared; this config | performance.general.R4 |
| `performance.velocity_shape`, `performance.long_note_motion` | off for organ leads; long-note motion off for struck instruments | as configured | this config | overrides |
| `performance.melody_intact`, `performance.loudness_span`, `performance.articulation_variety` (warn), `performance.vocal_ready` | as shared | shared | shared | performance.general |

## Sources

[R] the reference files; docs/voice/MIXING.md section 3; docs/LESSONS.md (012, 021). [V, via search result text only] a brass manual on stagger breathing (scribd.com, "Mandarins Brass Manual"). Statements about how brass, strings and organ phrase a chorale are [I] where no source is named.
