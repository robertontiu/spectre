# Transylvanian string band: Performance (genre config)

Adds to [docs/steps/performance.md](../../steps/performance.md). **The main step of this genre.** The tunes are plain in the melody layer; here the prímás plays them: figuration, ornaments, bowing, the open-string drone, the drawn-out note the band waits for, and a different way through every repeat. Then the exposed strokes of the kontra and the bass.

## What the sources say about the playing

- **Figuration.** "In regions with advanced instrumental tradition, an instrumental performance usually wraps the tune in rich figurations", more so in dances that are not sung; dance tunes "may partly or wholly progress in sixteenth notes" on the fiddle [V: Szalay 2021].
- **Under singing, plainer.** "When the dancers sing, the musician will, in turn, play in a more cantabile manner, with smooth ornamentation, and mostly omitting figurations. However, it is mandatory to go on with the melody as long as the dancers still sing it" [V: Szalay 2021]. The Szék magyar shows "the alternation of song-like and instrumentally figured playing" [V: Pávai 1993 p. 178, my translation].
- **The drone string.** "The widely used fiddle technique of sounding a neighboring open string beside the melody string" [V: Szalay 2021].
- **The low string.** The fiddler plays a passage "on the thick string" (the G string), an octave below; the kontra shortens its stroke there [V: Pávai 1993 p. 94].
- **Leading.** The prímás "always begins a tune alone", and prepares "the opening note of the new melodic section with short passages at the end of the previous bar" as a hint to the band [V: Szalay 2021].
- **Time.** In the slowest dances the fiddle draws out "a note with a more complicated ornamental formula, which the accompaniment waits for" [V: Pávai 1993 pp. 87-88]. In the dances proper the pulse does not bend to the fiddle: the musician watches the dancer's feet [V: Pávai 1993 p. 177].
- **Dancers' voices.** Shouted dance words "usually only affect the tempo and possibly the rhythm of the music and dance" [V: Szalay 2021]; in the Mezőség they come "as the music speeds up" [V: Kotansky].
- **Not sourced here:** the fiddle's vibrato, its intonation of the neutral third and its exact ornament types were not found in a source that was opened ([README.md](README.md) "Open issues"). The engine's violin articulations (slurs, graces, trills, slides, double stops `d=`, accents; docs/MANUAL.md) are the means; what follows about them is [I] unless marked.

## Shared rules, configured

| Rule | Value here | Source |
|---|---|---|
| performance.general.R2, `performance.timing_feel` | as shared in the dances; `rubato` sections exempt (shared) | shared |
| performance.general.R4, breath | does not apply: the lead is a bowed string (the shared check covers wind and voice leads only) | shared |
| performance.general.R6, `performance.ornament_density` | ornamented lead notes 5% to 50% of lead notes; warn | "rich figurations" [V: Szalay 2021]; the band is hand-tuned and uncalibrated |
| performance.general.R8, `performance.melody_intact` | as shared: figuration keeps the tune's notes at their places; a repeat that changes them is a declared variant (Melody) | [workflow.md](workflow.md) "Loop-backs" |
| performance.general.R14 | every repeat of a tune differs in figuration, register or bowing (the shared rule; here it is the form of the music) | [V: Szalay 2021] |

## Rules

- **performance.transylvania_strings.R1** [judge] Where a section is sung (voice mode) or marked as a sung dance, the fiddle keeps playing the tune and plays it plainer than in the unsung repeats of the same tune: fewer ornaments and no running figuration there. A sung section in which the fiddle rests, or figures as densely as elsewhere, fails. *Source:* [V: Szalay 2021].
- **performance.transylvania_strings.R2** [judge] The prímás leads every seam: for each new tune and each new dance the ledger says how the fiddle brings it in (alone for the first beats or bars, or with a pick-up passage in the last bar of the tune before), and the performed lead shows it. *Source:* [V: Szalay 2021].
- **performance.transylvania_strings.R3** [guide] Build each tune's repeats as a rise: first plain, then figured, then with the drone string or in the low octave, the most figured last. *Source:* [V: Szalay 2021]; the order is [I].
- **performance.transylvania_strings.R4** [guide] Use the open string as a drone under the tune where the key gives one (G, D, A, E), in the engine `d=` on the neighbouring string. *Source:* [V: Szalay 2021].
- **performance.transylvania_strings.R5** [guide] In a limping dance hold one note of a line longer than written and let the band wait (a request to Groove + Parts); do it at a line's peak, not in every bar. *Source:* [V: Pávai 1993 pp. 87-88].
- **performance.transylvania_strings.R6** [guide] Bow in short, separate strokes for the men's dances and slur in pairs for the turning dances; accent with bow speed, not with vibrato. *Source:* [I], from the kontra's strokes [V: Árendás 2018 ch. 3.2].
- **performance.transylvania_strings.R7** [guide] The exposed lines after the lead are the kontra's accents and the bass's attacks: perform them (velocity per pulse, a shorter note before the accent) before adding anything to the fiddle. *Source:* [V: Pávai 1993 pp. 90-92].
- **performance.transylvania_strings.R8** [guide] No concert rubato in a dance, no wide continuous vibrato, no portamento on every interval: those are the restaurant orchestra. *Source:* [I]; [brief.md](brief.md) R5.

## Voice mode (opt-in) and wordless voices

Sung words: the dancers' song over a slow dance or a csárdás, with the fiddle (R1); one strophe or half a strophe at a time. Shouted verses: on the dance's pulse, at the tempo steps. Wordless whoops are instruments and may sound in any mode. The vocal docs (docs/voice/) apply to the sung voice; a Hungarian text cannot be sung by the engine today ([README.md](README.md) "Open issues").

## Rule room

**Fixed 25% / free 75%.** The shared value. Fixed: the tune survives its figuration, the fiddle under singing, the fiddle at the seams, the ornament band (a warning). Free: every ornament, every bowing, every repeat's shape.

## Checks needed

| Check id | What it measures | Default here | Threshold source | Rules |
|---|---|---|---|---|
| `performance.ornament_density` | ornamented lead notes over lead notes | 5% to 50%; warn | hand-tuned | performance.general.R6 |
| `performance.velocity_shape`, `performance.timing_feel`, `performance.articulation_variety`, `performance.long_note_motion`, `performance.loudness_span`, `performance.melody_intact`, `melody.chord_fit`, `performance.vocal_ready` | as shared | shared | shared | performance.general |

## Sources

[reference.md](reference.md) "Sources".
