# Caroling: Parts (genre config)

Adds to [docs/steps/parts.md](../../steps/parts.md). One of the two main steps. **Instruments play the choir parts** (V2 2.2).

## What the step writes

- **Alto and tenor**: two real lines between the tune and Harmony's bass, for every verse.
- **Who plays what, verse by verse**: the tune's instrument, the doublings, the unison verse, the solo verse.
- **The descant**, the **bells**, the **introduction and interludes** (from the phrases Form named).
- Not the bass (Harmony's; this step may double it) and not the tune.

## The instrumental choir

The four-part texture is the genre's sound: "four-part hymn harmony (soprano tune, alto, tenor, bass, mostly one chord per beat)"; "four voices in close position, the tune on top; inner voices often move in thirds and sixths" [R S2]. An instrumental ensemble plays those same four lines:

- **Each part is one line on one instrument (or one section).** A part that is a block of chord notes is a keyboard reduction, not a choir.
- **The stack.** A choir is already a stack: the parts are the registers, several players on a part are the unison layers, bells and organ are the doublings above and below [R S6]. On instruments: the four parts are the registers; a doubling at the octave (a contrabass or organ pedal under the bass, bells an octave above the tune) is a declared layer.
- **Layer roles** [R S6]:

| Part | Job |
|---|---|
| The tune (lead, soprano) | on top; one instrument nearer than the rest; in the last verse a descant above it |
| Inner parts (alto, tenor) | fill the 250 Hz-1 kHz body under the tune; softer than the tune |
| Bass | the organ pedal ("the only real bass"), a tuba, a cello |
| Bells | double the tune at the octave or ring the harmony: "the 'air' and the transient of the choir" |
| Sustaining family | brass, or organ manuals, or strings: one of them at a time is enough |

- **Brass:** soprano on cornet or trumpet, alto on horn or second cornet, tenor on trombone or baritone, bass on tuba; further instruments double, decorate or colour [V S71]. **Organ:** the tune soloed in the right hand, alto and tenor in the left, the bass in the pedal [V S65]. **Strings:** two violins, viola, cello.
- **The exchange is historical.** A mid-century studio chorus was written like a band: "the women written where a big band's trumpets would be and the men on the saxophone lines" [R S1]. Writing a band where a choir would be is the same move in the other direction [I].
- **Arranging moves** [V S12]: add one part at a time under the tune; give the tune to the alto and write a descant above; double the tune in the lower octave ("men ... in their own octave"); thicken a bare two-part passage with a third above the bass.

## Shared rules, configured

| Rule | Value here | Source |
|---|---|---|
| parts.general.R9 | **on**: no consecutive perfect fifths or octaves between any two of the four parts (outer voices `error`, pairs with an inner voice `warn`) | chorale writing; [V S30, S23] |
| parts.general.R3, allowed tensions | passing notes, neighbour notes and suspensions marked `passing`; nothing else outside the chord | [R S2]; [V S23] |
| parts.general.R4 | not applied here (the bass is checked in Harmony); a doubling of the bass must equal it at the unison or octave | [R S26]|
| parts.general.R5, lead clearance | a soprano instrument that doubles the lead is a declared doubling; alto and tenor stay under the tune | [R] |
| parts.general.R7, voice motion | at most 2.5 semitones per voice (shared default) | hand-tuned |
| parts.general.R6, low-mid crowd | at most 4 sources within 10 dB at 150-400 Hz (shared) | [R S72] |
| parts.general.R8, vocal window | `vocal_ready`: the soprano line is absent and no part sustains in the tune's octave | V2 9 |

## Rules

- **parts.caroling.R1** [tool] In every section the form marks `four parts`, soprano (or lead), alto, tenor and bass are four monophonic lines; adjacent upper parts are at most an octave apart (soprano-alto, alto-tenor); and the parts do not cross. *Check:* `parts.satb_texture` (new). *Source:* close position, four voices [R S2]; the spacing and crossing rules are standard chorale practice [B S28]; [V S23].
- **parts.caroling.R2** [tool] The tune is the highest sounding part, except under a part declared `descant`. *Check:* `parts.melody_on_top` (new). *Source:* [R S2]
- **parts.caroling.R3** [tool] Every part lies in a comfortable range of its instrument **and** in its voice's register: alto G3-D5, tenor C3-G4 (the bass is checked in Harmony). *Check:* `parts.range`, with these limits besides the pool's. *Source:* choral ranges [B S28, S73]; the limits are hand-tuned. Reason for keeping voice registers on instruments: the spacing of the texture depends on them [I].
- **parts.caroling.R4** [judge] A descant, if there is one, sounds only in the verse the form names, lies above the tune, moves when the tune holds or moves in contrary or similar motion a third or more away, and is played by one instrument. A "descant" that doubles the tune at the octave is a doubling and must be declared as one. *Source:* the descant over the last verse [R S1, S74]; [V S12].
- **parts.caroling.R5** [judge] Bells and other colour instruments double the tune, ring notes of the chord, or play a peal or interlude the form names; they carry no independent new melody. Sleigh bells sound only in sections the form names for them and not on every beat of the track. *Source:* [R S6, S2].
- **parts.caroling.R6** [judge] (retired: voice work dropped, Spectre makes instrumentals only) Was: In `voice` mode a line with words has the words on every voice that sings it, or the other voices are silent: no voice sings "ah" under a single worded voice at a comparable level.
- **parts.caroling.R7** [guide] Let alto and tenor move in thirds and sixths with the tune or with each other, by step where they can, and hold common tones. *Source:* [R S2]; parts.general.R7.
- **parts.caroling.R8** [guide] One sustaining family at a time carries the inner parts; change the family between verses for variety (strings for verse 2, brass for the last) instead of piling them. *Source:* [R S6; hand-tuned].
- **parts.caroling.R9** [guide] Give the bass weight by doubling, not by level: a pedal or contrabass an octave below in the full verses only. Nothing goes below about 40 Hz. *Source:* [R S1].
- **parts.caroling.R10** [guide] Bells ring on unless damped: write them where a ringing chord is wanted and thin them where the harmony moves fast. A peal is an event; a bell on every beat is wallpaper. *Source:* [R S2, S1].
- **parts.caroling.R11** [guide] Mud in an acoustic ensemble is usually balance or voicing: fix a crowded low mid by moving the tenor or thinning a doubling before any EQ. *Source:* Thinkspace [R S6].
- **parts.caroling.R12** [guide] For the unison verse, put every instrument on the tune in its own octave; for the solo verse, leave the lead alone or over a held bass. *Source:* [V S14, S12].

## Rule room

**Fixed 50% / free 50%**, as shared (tested as bounds). Fixed as bounds: four monophonic lines with their spacing and no crossing, the tune on top except under a declared descant, the ranges of alto and tenor, where a descant and the colour instruments may sound. Free: every note of the inner parts, the voicing, whether there is a descant or bells at all.

## Shared rules, overridden

- parts.general.R15 (short placed comping chords): not used. Reason: the accompaniment is sustained part writing, phrase-long. Source: [R S2].

## Checks needed

| Check id | What it measures | Default here | Threshold source | Rules |
|---|---|---|---|---|
| `parts.satb_texture` (new) | in `four parts` sections: four monophonic lines present; soprano-alto and alto-tenor intervals; crossings | at most an octave; no crossing; error | chorale practice [B] | R1 |
| `parts.melody_on_top` (new) | the highest sounding pitch against the tune, outside declared descants | the tune on top at least 95% of its sounding time; warn | reference; share hand-tuned | R2 |
| `parts.range` | adds voice-register limits per part | alto G3-D5; tenor C3-G4; error | hand-tuned | R3 |
| `parts.voice_parallels` (new), `parts.parallels` | all voice pairs on separate tracks (the bass from the harmony layer); inside one track's chords | none; outer `error`, inner `warn` | traditional rule | parts.general.R9 |
| `parts.chart_fidelity` | third present; passing and neighbour notes and suspensions marked | 95% of spans; error | shared | parts.general.R3 |
| `bass.follows_chart` | off in Parts; a bass doubling equals the harmony layer's bass at 0 or 12 semitones | 100%; error | this config | parts.general.R4 |
| `parts.low_interval_limit`, `parts.lead_clearance`, `parts.voice_motion`, `clarity.masked_share`, `clarity.role_empty`, `clarity.lowmid_crowd`, `parts.vocal_window` | as shared | shared | shared | parts.general |
