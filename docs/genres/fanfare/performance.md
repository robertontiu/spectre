# Fanfare: Performance (genre config)

Adds to [docs/steps/performance.md](../../steps/performance.md). **The main step of this genre** ([workflow.md](workflow.md)). The strains arrive plain from Melody; here they are played: tongued, ornamented, varied at each repeat, and improvised on. Background: [reference.md](reference.md) section 3, points 8-10.

## What the playing is made of [V: TOL pp. 64-67, 90-91, 97]

**Articulation.** "One of the virtuosic characteristics of the EMR tradition involves performing phrases at fast tempos with staccato." Pairs of semiquavers are double-tongued ("ta-ca", or the softer and faster "di-gui"), groups of three triple-tongued ("ta-ca-ta", "di-gui-di"). "ta" gives the harder attack.

**Clean.** "They cannot play clean. This is the thing about my playing; I always try to play clean." Speed without smear is the standard a player is judged by.

**Ornaments are added to the line**, and can be taken off again: a player asked to play "straight" plays "without ornaments". Three kinds:

| Ornament | What it is | Engine |
|---|---|---|
| grace note | "a quick appoggiatura a diatonic tone or semitone apart from the original note" | `sax`: `/g-1`, `/g+2`, `/g=C5`. `brass`, `woodwind`: no mark; write a short note before the main one |
| trill | a rapid slur between the note and its upper neighbour (a diatonic tone or semitone), the upper note emphasised, lasting the value of the note | no mark on `sax`, `brass` or `woodwind`: written out, slurred |
| mordent | "a rapid alternation with the diatonic note above" | written out: note, upper neighbour, note |

Where: "whenever there is space in the melodic line, mainly on quavers or notes with longer duration", and "at great speed". They also "create subtle accents within the melodic line".

**Written-out ornaments.** An ornament the instrument has no mark for is written as notes in the `performance` layer, and the pattern's ornament notes are listed in `performance.marks.ornaments` (`["pattern:step", ...]`) so that `performance.melody_intact` compares the strain without them. [I: the layer convention of this genre; the lists are not read by a check yet, see README "Open issues" 6.]

**Variation.** A player "would change his rendition every time we performed this piece together, harmonizing at different points and varying or developing with diatonic pre-composed tropes".

**Improvisation.** Over the band's held groove, "as long as the soloist wishes"; soloists alternate; one improvises "diatonically with pre-composed tropes" while another holds the melody. The material is the tune's own cells and the mode's scale, not new themes.

**Tone and pitch.** A "loud, thin bright sound"; "microtonal inflections" on the reeds [V: TOL pp. 62, 86]. The engine plays tempered semitones; inflections are slides and graces at most.

## Rules

- **performance.fanfare.R1** [tool] Ornaments sit where the line has room: at least 90% of the lead's ornament marks (grace, trill, mordent) are on notes whose slot to the next onset is a quaver or longer. *Check:* `performance.ornament_on_long`. *Source:* "mainly on quavers or notes with longer duration" [V: TOL p. 66]; the share is hand-tuned.
- **performance.fanfare.R2** [tool] Fast runs are tongued: in runs of four or more successive semiquavers on the lead, at least 70% of the notes are detached (marked tongued or staccato, or sounding no more than 85% of their slot), not slurred. *Check:* `performance.detached_runs`. *Source:* "performing phrases at fast tempos with staccato"; double and triple tonguing [V: TOL pp. 64-65]; the values are hand-tuned (warn until calibrated on a track).
- **performance.fanfare.R3** [judge] Every ornament is one of the idiom's three kinds (grace note, trill, mordent) and uses a neighbour a diatonic tone or semitone away; the ledger lists the kinds used and, for written-out ornaments, where they are. *Source:* [V: TOL pp. 66-67].
- **performance.fanfare.R4** [guide] Work in two passes, as the players think of it: the strain straight and clean at tempo first, then the ornaments, where there is room. *Source:* [V: TOL p. 66].
- **performance.fanfare.R5** [guide] Tongue runs in twos and threes: a slight accent on the first of each pair or triplet, the hard attack ("ta") for the loud statement, the soft one ("di") at the highest speeds. On `sax` that is `/t` and `acc`; on `brass`, `/stab` and short lengths. *Source:* [V: TOL pp. 64-65]; [R: docs/MANUAL.md].
- **performance.fanfare.R6** [guide] A trill leans on its upper note and lasts the whole note; a mordent is one quick turn. Put them on the notes the strain's cells lead to. *Source:* [V: TOL p. 67].
- **performance.fanfare.R7** [guide] Change each repeat: other ornaments, another octave for a phrase, a different tonguing; keep the pitches (a changed line is Melody's: X → M). *Source:* [V: TOL p. 97]; [workflow.md](workflow.md) "Who owns the variation".
- **performance.fanfare.R8** [guide] Build the improvisation from the strains' own cells in sequence, inside the mode; mix the minor with its Hicaz relative for colour; hand over to a second horn rather than play one long solo. *Source:* [V: TOL pp. 90-91, 121-122 for the thesis author's own practice].
- **performance.fanfare.R9** [guide] Play loud and forward; shape phrases with accents and length rather than with wide dynamics. The records measure a low dynamic complexity (3.2). *Source:* reference.md section 4 [R]; [V: TOL p. 62].

## Rule room

**Fixed 25% / free 75%.** The shared value. Fixed: where ornaments may sit, that fast runs are tongued, the three ornament kinds, the timing bounds. Free: every ornament, accent and length, each repeat's variation, the whole improvisation.

## Shared rules, configured

| Rule | Value here | Source |
|---|---|---|
| performance.general.R2, timing | lead onset deviation SD 2-12 ms, maximum 40 ms | "I always try to play clean" [V: TOL p. 66]; values hand-tuned |
| performance.general.R3, articulation | the shared floor (more than one articulation); R2 of this file adds the tongued runs | shared |
| performance.general.R4, breath | every lead is a wind instrument: no continuous stretch over 10 s without a gap of 250 ms (shared) | shared |
| performance.general.R6, ornament density | 8-40% of the lead's notes carry an ornament; the same kind on at most 3 notes in a row | "whenever there is space" [V: TOL p. 66]; the band is hand-tuned |
| performance.general.R7, loudness span | the shared floor; the genre is loud throughout, so a `warn` here is information | reference.md section 4 |
| performance.general.R8, melody intact | compared with the strain after removing marked ornaments and the notes listed in `performance.marks.ornaments` | this file |
| performance.general.R9, R16 | the improvisation section is the solo (`performance.marks.solo`) | [form.md](form.md) |

## Voice mode

The vocal docs plug in (docs/voice/). The sung verse replaces the lead; horns answer between phrases without the `lead` role (parts.fanfare.R8). The ornament and tonguing rules of this file apply to the horns' strains, not to the voice.

## Ledger block, additions

- **Decisions:** the lead's articulation per strain; the ornament kinds used; what changes at each repeat; the shape of the improvisation and who plays it.
- **Open items:** variant strains requested from Melody; more bars requested for the improvisation.

## Checks needed

| Check id | What it measures | Value here | Threshold source | Rules |
|---|---|---|---|---|
| `performance.ornament_on_long` (new) | share of ornamented lead notes whose slot to the next onset is at least 2 steps | at least 90%; error | reference; share hand-tuned | R1 |
| `performance.detached_runs` (new) | in runs of 4 or more semiquavers: share of notes marked tongued or staccato, or sounding at most 85% of their slot | at least 70%; warn | reference; hand-tuned | R2 |
| `performance.timing_feel` | SD and maximum of the lead's onset deviations | SD 2-12 ms; maximum 40 ms; error | hand-tuned | performance.general.R2 |
| `performance.ornament_density` | ornamented notes over lead notes; longest run of one kind | 8-40%; run at most 3; warn | hand-tuned | performance.general.R6 |
| `performance.velocity_shape`, `performance.articulation_variety`, `performance.breath`, `performance.long_note_motion`, `performance.loudness_span`, `performance.melody_intact`, `melody.chord_fit`, `performance.vocal_ready` | as shared | shared | shared | performance.general |

## Sources

[V] TOL; [R] docs/MANUAL.md (`sax`, `brass`, `woodwind` articulations); reference.md section 4.
