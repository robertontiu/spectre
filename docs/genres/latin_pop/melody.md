# Latin pop: Melody (genre config)

Adds to [docs/steps/melody.md](../../steps/melody.md). May run before or after `[G+H]` ([workflow.md](workflow.md)). If it runs first it locks tempo and key.

The line is the centre of the record: in the sung genre it is the voice, and the lead instrument "riffs off the vocal melody" [R: palette.md "Instruments and roles", Ubisoft part 3]. In `instrument` mode the lead instrument plays "the melody a singer would sing" [R: reference.md "Configuration", Role]. Write a sung line, then let the instrument carry it. The requinto's arpeggio riffs and phrase-end runs are accompaniment and answer: they belong to Parts and Performance, not to this layer.

## Rules

- **melody.latin_pop.R1** [tool] The line breathes like a singer: no stretch of continuous notes runs longer than 4 bars without a rest of at least a quarter note. *Check:* `melody.phrase_rests`, limit 4 bars. *Source:* "the melody a singer would sing" [R: reference.md]; 4 bars is hand-tuned (at 82 bpm it is 11.7 s, near the shared breath limit of 10 s).
- **melody.latin_pop.R2** [tool] Verse and chorus themes differ: the chorus theme's mean pitch is at least 2 semitones above the verse's, or their median note lengths differ by 25%. *Check:* `song.section_contrast`, applied here although the step is not the Song merge. *Source:* contrast between verse and chorus [B: Perricone 2000]; song form in verse and chorus [R: reference.md "Configuration", Form]; values hand-tuned (the shared defaults); warn.
- **melody.latin_pop.R3** [judge] The line leaves room for the answer: in every 8-bar section that carries the theme, at least one phrase ends with a rest or held note of a half bar or more, and the ledger marks those gaps for the answering instrument. *Source:* a lead that answers the voice is shared across the strands as a role; "answers, in the gaps" is Spectre's reading of the call and response the sources describe [R: reference.md "The shared core" 4]; the half bar is hand-tuned.
- **melody.latin_pop.R4** [guide] Keep the range a voice could sing: about a tenth to a twelfth. *Source:* [I]; hand-tuned. The shared limit of 19 semitones stays the check.
- **melody.latin_pop.R5** [guide] In `vocal_ready` mode, when the guide is meant for Spanish words, set stressed syllables on strong beats and count syllables with sinalefa. *Source:* the Spanish language profile (voice/languages/es.md, removed 2026-12-01 with voice work, in git history) [R].
- **melody.latin_pop.R6** [guide] One detail can be the motif and the story: a phrase that breaks off, taught in the first ten seconds and counted down across the form. *Source:* LESSONS.md, "A mistake can be the motif (014)" [R].

## Rule room

**Fixed 25% / free 75%.** The shared value ([docs/steps/README.md](../../steps/README.md) "Rule room"); this config gives no reason to fix more.

## Shared rules, configured

| Rule | Value here | Source |
|---|---|---|
| melody.general.R4 (`melody.chord_fit`) | tensions of [harmony.md](harmony.md) "Targets" | hand-tuned |
| melody.general.R5 (`melody.phrase_rests`) | 4 bars (R1) | hand-tuned |

## Checks needed

| Check id | What it measures | Value here | Threshold source | Rules |
|---|---|---|---|---|
| `melody.phrase_rests` | shared | at most 4 bars; rest at least a quarter note; error | hand-tuned | R1 |
| `song.section_contrast` | shared (from song.md), run on the verse and chorus themes | 2 semitones or 25%; warn | Perricone [B]; hand-tuned | R2 |
