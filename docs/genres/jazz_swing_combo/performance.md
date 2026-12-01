# jazz_swing_combo: Performance

Genre config for [docs/steps/performance.md](../../steps/performance.md). Read that doc whole first. In this genre Performance does two things: it **plays the head** (placement, phrasing, articulation) and it **creates the solos**, notes and playing at once (V2 2.1). The lead comes first; then the other soloists; then the exposed lines of bass and comper.

## Where the lead sits: the measured part

Carried from JAZZ.md "The swing feel in numbers" and "The voice" (published measurements) [R]:
- **Soloists swing less than the drums.** Below 2:1 at medium tempi (Friberg & Sundström 2002); mostly under 1.5:1 across 456 solos, rising with tempo to about 160 bpm and falling above it (Nelias et al. 2022).
- **Downbeats late, offbeats on time.** The downbeat delay is about **30 ms at 150 bpm** (about 9% of a quarter), shrinking at faster tempi, in swing, bebop and hard bop alike; the offbeats stay synchronised with the rhythm section. Expert listeners rated versions with the delay as swinging more (about 7.5 times the odds). This is not "laid-back" playing, whose delays are larger and audible as such (Nelias et al.; Friberg & Sundström; Corcoran & Frieler 2021 as cited in JAZZ.md).
- It is under the threshold of conscious detection: participatory discrepancies up to about 30 ms go unnoticed as such (Butterfield 2010).
- **Singers too:** Louis Armstrong's singing close to the beat at about 1.6:1 (Collier & Collier 2002); ballad singers float in rubato against a steady section (Ashley 2002).

| Tempo | Lead ratio | Lead placement (`push_ms`) |
|---|---|---|
| about 120 | 1.3-1.6:1 | +30 to +40 [hand-tuned in JAZZ.md] |
| about 150 | 1.3-1.6:1 | **+25 to +30** [measured] |
| 200 and over | nearly straight | +15 to +20 |
| ballad (60-90) | floats | 40-80 ms on chosen phrases, the nearest the engine can do [hand-tuned] |

**The recipe for a late downbeat with an on-time offbeat** [R: JAZZ.md]. Delay the whole lead by d (`push_ms` = d). Its offbeat then lands at (s_lead · beat + d); the ride's at (s_ride · beat). For the two to meet: **s_lead = s_ride - d / beat**.
- 140 bpm (beat 429 ms), ride 0.69, d 30: 0.69 - 0.07 = **0.62** (1.63:1), which matches the measured soloist ratio, so one rule gives both measured facts.
- 120 bpm (500 ms): 0.69 - 0.06 = 0.63.
- 200 bpm (300 ms), ride 0.59, d 15: 0.54.
- The control: 126 bpm, ride 0.68, d 25 gives 0.63; the brief fixed 0.62 [R: prompts/control/fixed-point.md].

Keep random variation on the lead small (`humanize_ms` 2-4): the late downbeat is a steady offset, not jitter [R: JAZZ.md].

## Playing the head

- **Plain first, bent later.** The first statement stays close to the written tune. The last one may paraphrase: the melody is moved in time (anticipated, delayed, held) more than it is changed in pitch, and the second time through moves further (Berliner) [R: JAZZ.md "The voice"]. Only statements the form marks `paraphrase` may move notes off their written places.
- **Scoops and falls:** an attack from below (up to a semitone or so) and a drop off the end of a phrase (Berliner; pedagogy; the depth is hand-tuned) [R: JAZZ.md].
- **Late vibrato:** notes start straight and the vibrato comes in on held notes, usually in the last third: the sound of the classic singers and of the current generation (pedagogy, not measured) [R: JAZZ.md].
- **The sax can do this** (`sax`: slurs without re-attack, tongued notes, scoops, falls, growl, subtone, late vibrato, breath). It has no altissimo: the tenor stops at E5 sounding [R: LESSONS.md session 021; MANUAL.md].
- **Rare, and placed.** Articulation count did not follow the owner's ranking; placement did. One control run put a fall on most phrase ends (45 falls); the best-ranked one used 20 scoops, 9 subtones, one fall and one growl, and removed a second fall because "an inflection used twice is a habit" [R: control-run1-analysis.md 4].
- **Conviction is in the sound at the top.** A solo's peak played with the same clean tone as its mezzo-forte is "louder, not more"; the growl on the top note was session 027's answer [R: session 027 entry 20].
- **Dynamics are played.** Section loudness comes from note velocities and phrasing here and in Parts and Groove, with level automation as a small correction [R: session 027 state.md].

## Creating a solo

- Over the chorus form's changes, one or two choruses, in the section the form names.
- **Anchored on the head.** Session 021's first solo drifted from the tune (only 22-33% of beat onsets sounded the tune's pitch); rewritten onto the tune and its harmony it came back, and the coherence measure agreed (pitch similarity to the head .97 in every chorus) [R: LESSONS.md session 021]. In the control, runs opened solo choruses on the head's cells [R: session 024 entry 9].
- **But not the tune again.** A solo chorus that is the head read in quarters clears a meter and says nothing; session 024 named that risk itself [R: session 024 entry 15]. Paraphrase belongs to the heads; the solo develops a cell.
- **Space.** The lead's sounding share in the solo, by 8 bars: 0.95 in the weakest control run, 0.82-0.94, 0.77-0.88, and 0.62-0.79 in the best. A solo with no rests for 16 bars was "the busy side of wrong"; do not fill the gaps back in [R: control-run1-analysis.md 4; session 027 state.md].
- **The peak where the form says** (`solo_peak`): the control put the solo's loudest, highest point in the bridge, and the stronger runs made it stand out (the solo's bridge over its next loudest 8 bars: 0.1, 0.6, 1.2, 1.0 LU) [R: control-run1-analysis.md 2].
- **Runs:** no more than 8 consecutive eighths at medium tempo (16 with `idiom: bebop`) [R: the control brief; hand-tuned].
- **A pickup into the solo** over a break is the soloist's, alone.
- **Trading fours:** the soloist's 4-bar phrases answer the drums' and pick up their rhythm [R: JAZZ.md "Trading"].
- **A crowd-raising solo** (on request): built like Gonsalves's and Jacquet's: double time, honks, growls, the band joining by stages [R: LESSONS.md session 021].
- **Any soloist**, not only the lead: a piano solo is single-note right-hand lines over left-hand shells. The weakest control run's piano solo was 64 quarter notes, one on every beat for 16 bars, at two velocities; the strongest shaped 15-19 velocities per phrase [R: control-run1-analysis.md 4].

After the solo exists, check the comping against it and queue Parts if it talks over the soloist or leaves every gap empty (X ↔ A).

## Other exposed lines

The bass's walking line (accents, dead notes) and the comper's stabs (velocity shape across a phrase) are performed after the lead. They never carry more expression than the lead (performance.general.R15).

## Vocal-ready mode

No lead sounds. The guide melody is exported as written (`exports/guide_melody.mid`); a reference stem plays it on a simple instrument. Do not apply the lead's delay to the guide: the singer brings their own.

## Voice mode (experimental; only when the prompt asks Spectre to sing)

Everything v1 established for a sung jazz lead, carried from JAZZ.md "The voice" and "Engine mapping" [R]. The vocal docs (docs/voice/) plug in here.

**What the engine's voice can do** (`hanami-ro`; docs/voice/languages/ro.md, VOICES.md, MANUAL.md "singer"):
- The singer track's notes go through the same timing as every track: per-track `push_ms`, `swing` and `swing8` apply. The recipe above works for the voice. The model places each vowel on its note with onset consonants just before (docs/voice/GENERAL.md "Timing"), which is right for a singer against a band. Keep `humanize_ms` at 2-4.
- **Scoops:** there is no scoop parameter for `svs`. A written grace note (a 16th or 32nd below, slurred) is too fast for the model. Approximate a scoop only on long notes, as a short slur from below on a note of an eighth or longer, and listen. Untested.
- **Late vibrato:** `svs_vibrato` scales the model's vibrato over the whole track and cannot delay it inside a note. A lower value (0.6-0.8) on the head gives a straighter tone, nearer the jazz habit than the model's pop vibrato. Untested on jazz.
- **Swung eighths and syllables:** 1-3 syllables a second, never sixteenths. At 150 bpm the short swung eighth is about 150 ms (at 1.6:1), the shortest note to give a syllable.
- **Range:** A3-D5 (F#4-B4 the sweet spot). Female only: no male Romanian voice exists in the catalogue.
- **Accent:** `hanami-ro` has a foreign accent and approximates ă and î (0.90 character accuracy, 48% word accuracy by Whisper on five lines). Long notes on a, o, e, ă; î/â short and low; no note for the final non-syllabic i; stress on strong beats or long notes.
- **No breathiness or tension control.** Colour changes between soft and full come from the voice choice per section (`hanami` or `hanami-soft` with `"lang": "ro"`) and the mix.
- **Scat:** could be written as syllables through the same mapping; untested, probably stiff. Leave scat to an instrument's solo.
- **Ballads:** the engine cannot float a voice against the band (a gap); delays of 40-80 ms on chosen phrases, a section with its own `bpm`, or per-phrase offsets are the nearest approximations.
- **Terms:** the voicebank's terms allow religious works unless they proselytise; a jazz cover of a carol does not. No political subject.
- **Honest history:** session 021 was briefed as a sung cover. A male Romanian voice with the owner's underlay, trilled r and sung reference timing still did not convince the owner, and the track was released instrumental [R: LESSONS.md session 021]. Voice mode in this genre has not yet produced an approved track.

In voice mode the voice replaces the instrument lead in the heads (V2 section 9); instruments answer between phrases and take the solos.

## Rules

- **performance.jazz_swing_combo.R1** [tool] The lead sits behind the beat by a steady amount: `push_ms` is in the band for the tempo (+20 to +40 at 100-170; +10 to +20 at 200 and over), and its swung offbeats land within 12 ms of the ride's. In a `ballad` only the offbeat part is checked, on phrases not marked `float`. *Check:* `performance.offbeat_lock`. *Source:* Nelias et al. 2022; Friberg & Sundström 2002, via JAZZ.md [R]; the band edges and the 12 ms are hand-tuned.
- **performance.jazz_swing_combo.R2** [tool] The lead's swing is lighter than the ride's: its `swing8` is at least 0.04 under the ride's and not above 0.64 at medium tempo. *Check:* `groove.swing_spread`. *Source:* soloists mostly under 1.5:1 to 1.6:1 (Nelias et al.; Friberg & Sundström), via JAZZ.md [R]; values hand-tuned.
- **performance.jazz_swing_combo.R3** [tool] A soloist leaves space: the sounding share of the soloing instrument is at most 0.90 over any 8 bars of a solo and at most 0.85 over a head statement. *Check:* `melody.sounding_share`. *Source:* measured on the control runs (control-run1-analysis.md 4) [R]; the lines are hand-tuned between the weakest run and the others.
- **performance.jazz_swing_combo.R4** [tool] No run of more than 8 consecutive eighth notes in a solo (16 with `idiom: bebop`), counted on the nominal grid. *Check:* `melody.eighth_run`. *Source:* the control brief [R]; hand-tuned.
- **performance.jazz_swing_combo.R5** [tool] The solo's highest note and its loudest phrase both fall in the part of the chorus the form marks `solo_peak`, and no note exceeds the instrument's range. *Check:* `performance.solo_peak`. *Source:* the control brief; LESSONS.md session 021 (no altissimo) [R].
- **performance.jazz_swing_combo.R6** [tool] The solo stays on the tune: the share of the solo's melodic cells that also occur in the head, counted on the lead alone, is at or above the threshold. *Check:* `coherence.lead_on_head`. *Source:* LESSONS.md session 021 [R]; the threshold is uncalibrated: `warn` until measured on sessions 021-027.
- **performance.jazz_swing_combo.R7** [tool] No one inflection is a habit: falls end at most a quarter of the lead's phrases, and a growl or a honk occurs in at most two phrases outside a section the form marks as crowd-raising (`crowd: true` in form.marks.sections). *Check:* `performance.ornament_kinds`; the shared band: `performance.ornament_density`. *Source:* control-run1-analysis.md 4 (45 falls against one) [R]; the limits are hand-tuned.
- **performance.jazz_swing_combo.R8** [judge] The first head is plain and the last may be bent: in a statement marked `plain` the performed onsets stay at their written places apart from the steady placement, and ornaments are few; any moved note is in a statement the form marks `paraphrase`, where pitches and their order still hold. *Source:* Berliner via JAZZ.md "Paraphrase" [R]; the control brief ("stated plainly first, then bent") [R].
- **performance.jazz_swing_combo.R9** [judge] Each solo chorus is anchored on the head and is not the head: it begins from, or returns to, at least one cell of the head that the ledger names, and no solo chorus restates a whole section of the head note for note or in even note values. *Source:* LESSONS.md session 021 [R]; session 024 entry 15 [R].
- **performance.jazz_swing_combo.R10** [judge] Every soloist is performed, not only the lead: each solo section's instrument has phrase dynamics (more than two velocity levels per phrase), rests, and a line that is not one note value on every beat. *Source:* control-run1-analysis.md 4 (the piano solo of the weakest run) [R].
- **performance.jazz_swing_combo.R11** [guide] Sing on the horn: breath, a note held with a late vibrato, a phrase that ends before the bar does. Let a held note say more than a run. *Source:* prompts/control/fixed-point.md, "Your hand" [R].
- **performance.jazz_swing_combo.R12** [guide] Use subtone and breath at the soft end and save the growl for the one top note. *Source:* session 027 [R].
- **performance.jazz_swing_combo.R13** [guide] Start phrases off beat 1 more often than on it; leave the downbeat to the band. *Source:* control-run1-analysis.md 4 (bars starting on beat 1: 16, 10, 8, 4 of 16) [R].
- **performance.jazz_swing_combo.R14** [guide] Bring a solo down before it ends, so the next section can enter under it. *Source:* session 027 state.md ("comes down to subtone") [R].
- **performance.jazz_swing_combo.R15** [guide] Lay back further on a ballad and less at speed; if the delay can be heard as lateness, it is too big. *Source:* Nelias et al. via JAZZ.md [R].

## Rule room

**Fixed 25% / free 75%.** The shared value. Fixed: floors only (the placement band, the lighter swing, space, the run cap, the peak's place, no habit, plain before bent). Free: every note of every solo, every phrase shape, every inflection. Tested: the measured differences between the control runs are largest in this step, and the weakest run fails exactly these floors (control-run1-analysis.md 4, 7) [R].

## Shared rules, configured

| Rule | This genre's value | Source |
|---|---|---|
| performance.general.R2 | a declared constant placement (R1 above); SD around it at most 6 ms; maximum 60 ms (a `float` phrase in a ballad up to 80) | JAZZ.md (`humanize_ms` 2-4; ballad 40-80 hand-tuned) [R] |
| performance.general.R4 | wind and voice leads: at most 10 s without a gap; gap at least 250 ms (default) | shared |
| performance.general.R5 | vibrato with a delayed onset on long notes (the last third); default shares | JAZZ.md "Late vibrato" [R] |
| performance.general.R6 | ornament band 0-25% (default) with R7 above | shared |
| performance.general.R7 | lead loudness span at least 4 LU (default) | shared; the control's section span 4-8 LU [R] |
| performance.general.R8 | 100% for a given tune and for `plain` statements; in `paraphrase` statements pitch order 100%, onsets may move by up to one beat | Berliner via JAZZ.md [R]; the beat is hand-tuned |
| performance.general.R9 | solo notes on beats 1 and 3 fit in at least 70% of cases, with the tension table of [harmony.md](harmony.md); blue notes allowed where the brief names the blues | Levine [B]; hand-tuned |

## Ledger block, additions

- **Decisions:** the lead's `push_ms` and `swing8` with the recipe's arithmetic; which head statements are plain and which paraphrase; per solo chorus, the head cell it starts from and where it peaks; the inflections used and where.
- **Locked:** the lead's placement; the solos.
- **Open items:** a comping pass asked of Parts (X ↔ A); anything the instrument could not do (a note above its range, a float).

## Views

Piano roll of the lead over the chords with the ride's offbeats marked; timing deviation of the lead against the ride; contour and range of each solo chorus (V2 6.1).

## Checks needed

| Check id | What it measures | Value here | Threshold source | Rules |
|---|---|---|---|---|
| `performance.offbeat_lock` (new) | the lead's declared `push_ms` against the tempo band; performed lead offbeat eighths against the ride's offbeat positions | +20 to +40 ms (100-170 bpm), +10 to +20 (200 and over); within 12 ms; error | published measurements via JAZZ.md; edges hand-tuned | R1 |
| `groove.swing_spread` | ride `swing8` minus lead `swing8`; the lead's value | at least 0.04; at most 0.64 at medium tempo; error | sourced direction; hand-tuned | R2 |
| `melody.sounding_share` | sounding time over section time for the soloing instrument, per 8 bars and per head statement | at most 0.90; at most 0.85; warn until calibrated | control runs, measured | R3 |
| `melody.eighth_run` | the longest run of consecutive eighths in solos | at most 8 (16 bebop); error | the control brief | R4 |
| `performance.solo_peak` (new) | position of the solo's highest note and loudest phrase against the form's `solo_peak`; notes against the pool range | inside; error | the control brief | R5 |
| `coherence.lead_on_head` (new) | the `coherence` cell measure on the lead track alone: share of each solo chorus's cells that occur in the head | uncalibrated; warn | LESSONS.md session 021 | R6 |
| `performance.ornament_kinds` | share of phrases ending in a fall; count of growl or honk phrases outside `crowd` sections | at most 25%; at most 2; warn | control runs; hand-tuned | R7 |
| `performance.ornament_density` | the shared band | 0-25%; warn | control runs; hand-tuned | R7 |
| `performance.timing_feel`, `performance.velocity_shape`, `performance.articulation_variety`, `performance.breath`, `performance.long_note_motion`, `performance.loudness_span`, `performance.melody_intact`, `melody.chord_fit`, `performance.vocal_ready` | as shared, with the values in "Shared rules, configured" | see above | shared; JAZZ.md | shared R1-R10 |

## Sources

- [R] docs/JAZZ.md "The swing feel in numbers", "The voice", "Engine mapping"; docs/LESSONS.md session 021; prompts/control/fixed-point.md; docs/v2/control-run1-analysis.md 2, 4, 7; sessions 024, 027; docs/voice/. Studies as cited in JAZZ.md "Sources": Friberg & Sundström 2002; Nelias et al. 2022; Corcoran & Frieler 2021 (findings not opened); Butterfield 2010; Collier & Collier 2002; Ashley 2002.
- [B] P. Berliner (1994), *Thinking in Jazz*; M. Levine (1995), *The Jazz Theory Book*. Not re-opened.
