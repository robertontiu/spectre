# jazz_swing_combo: Performance

Genre config for [docs/steps/performance.md](../../steps/performance.md). Read that doc whole first. In this genre Performance does two things: it **plays the head** (placement, phrasing, articulation) and it **creates the solos**, notes and playing at once (V2 2.1). The lead comes first; then the other soloists; then the exposed lines of bass and comper.

## Where the lead sits: the measured part

The swing feel in numbers (published measurements) [R S28]:
- **Soloists swing less than the drums.** Below 2:1 at medium tempi [B S90]; mostly under 1.5:1 across 456 solos, rising with tempo to about 160 bpm and falling above it [B S92].
- **Downbeats late, offbeats on time.** The downbeat delay is about **30 ms at 150 bpm** (about 9% of a quarter), shrinking at faster tempi, in swing, bebop and hard bop alike; the offbeats stay synchronised with the rhythm section. Expert listeners rated versions with the delay as swinging more (about 7.5 times the odds). This is not "laid-back" playing, whose delays are larger and audible as such [R S82].
- It is under the threshold of conscious detection: participatory discrepancies up to about 30 ms go unnoticed as such [B S94].
- **Singers too:** Louis Armstrong's singing close to the beat at about 1.6:1 [B S101]; ballad singers float in rubato against a steady section [B S102].

| Tempo | Lead ratio | Lead placement (`push_ms`) |
|---|---|---|
| about 120 | 1.3-1.6:1 | +30 to +40 [hand-tuned] |
| about 150 | 1.3-1.6:1 | **+25 to +30** [measured] |
| 200 and over | nearly straight | +15 to +20 |
| ballad (60-90) | floats | 40-80 ms on chosen phrases, the nearest the engine can do [hand-tuned] |

**The recipe for a late downbeat with an on-time offbeat** [R S1]. Delay the whole lead by d (`push_ms` = d). Its offbeat then lands at (s_lead · beat + d); the ride's at (s_ride · beat). For the two to meet: **s_lead = s_ride - d / beat**.
- 140 bpm (beat 429 ms), ride 0.69, d 30: 0.69 - 0.07 = **0.62** (1.63:1), which matches the measured soloist ratio, so one rule gives both measured facts.
- 120 bpm (500 ms): 0.69 - 0.06 = 0.63.
- 200 bpm (300 ms), ride 0.59, d 15: 0.54.
- The control: 126 bpm, ride 0.68, d 25 gives 0.63; the brief fixed 0.62 [R S2].

Keep random variation on the lead small (`humanize_ms` 2-4): the late downbeat is a steady offset, not jitter [R S1].

## Playing the head

- **Plain first, bent later.** The first statement stays close to the written tune. The last one may paraphrase: the melody is moved in time (anticipated, delayed, held) more than it is changed in pitch, and the second time through moves further (Berliner) [R S1]. Only statements the form marks `paraphrase` may move notes off their written places.
- **Scoops and falls:** an attack from below (up to a semitone or so) and a drop off the end of a phrase (Berliner; pedagogy; the depth is hand-tuned) [R S1].
- **Late vibrato:** notes start straight and the vibrato comes in on held notes, usually in the last third: the sound of the classic singers and of the current generation (pedagogy, not measured) [R S1].
- **The sax can do this** (`sax`: slurs without re-attack, tongued notes, scoops, falls, growl, subtone, late vibrato, breath). It has no altissimo: the tenor stops at E5 sounding [R S24, S60].
- **Rare, and placed.** Articulation count did not follow the owner's ranking; placement did. One control run put a fall on most phrase ends (45 falls); the best-ranked one used 20 scoops, 9 subtones, one fall and one growl, and removed a second fall because "an inflection used twice is a habit" [R S13].
- **Conviction is in the sound at the top.** A solo's peak played with the same clean tone as its mezzo-forte is "louder, not more"; the growl on the top note is the answer [R S7].
- **Dynamics are played.** Section loudness comes from note velocities and phrasing here and in Parts and Groove, with level automation as a small correction [R S7].

## Creating a solo

- Over the chorus form's changes, one or two choruses, in the section the form names.
- **Anchored on the head.** Session 021's first solo drifted from the tune (only 22-33% of beat onsets sounded the tune's pitch); rewritten onto the tune and its harmony it came back, and the coherence measure agreed (pitch similarity to the head .97 in every chorus) [R S24]. In the control, runs opened solo choruses on the head's cells [R S7].
- **But not the tune again.** A solo chorus that is the head read in quarters clears a meter and says nothing; the risk is a known one [R S7]. Paraphrase belongs to the heads; the solo develops a cell.
- **Space.** The lead's sounding share in the solo, by 8 bars: 0.95 in the weakest control run, 0.82-0.94, 0.77-0.88, and 0.62-0.79 in the best. A solo with no rests for 16 bars was "the busy side of wrong"; do not fill the gaps back in [R S13, S7].
- **The peak where the form says** (`solo_peak`): the control put the solo's loudest, highest point in the bridge, and the stronger runs made it stand out (the solo's bridge over its next loudest 8 bars: 0.1, 0.6, 1.2, 1.0 LU) [R S13].
- **Runs:** no more than 8 consecutive eighths at medium tempo (16 with `idiom: bebop`) [R S21; hand-tuned].
- **A pickup into the solo** over a break is the soloist's, alone.
- **Trading fours:** the soloist's 4-bar phrases answer the drums' and pick up their rhythm [R S1].
- **A crowd-raising solo** (on request): built like Gonsalves's and Jacquet's: double time, honks, growls, the band joining by stages [R S24].
- **Any soloist**, not only the lead: a piano solo is single-note right-hand lines over left-hand shells. The weakest control run's piano solo was 64 quarter notes, one on every beat for 16 bars, at two velocities; the strongest shaped 15-19 velocities per phrase [R S13].

After the solo exists, check the comping against it and queue Parts if it talks over the soloist or leaves every gap empty (X ↔ A).

## Other exposed lines

The bass's walking line (accents, dead notes) and the comper's stabs (velocity shape across a phrase) are performed after the lead. They never carry more expression than the lead (performance.general.R15).

## Vocal-ready mode

No lead sounds. The guide melody is exported as written (`exports/guide_melody.mid`); a reference stem plays it on a simple instrument. Do not apply the lead's delay to the guide: the singer brings their own.

## Rules

- **performance.jazz_swing_combo.R1** [tool] The lead sits behind the beat by a steady amount: `push_ms` is in the band for the tempo (+20 to +40 at 100-170; +10 to +20 at 200 and over), and its swung offbeats land within 12 ms of the ride's. In a `ballad` only the offbeat part is checked, on phrases not marked `float`. *Check:* `performance.offbeat_lock`. *Source:* [B S82]; [R S31]; the band edges and the 12 ms are hand-tuned.
- **performance.jazz_swing_combo.R2** [tool] The lead's swing is lighter than the ride's: its `swing8` is at least 0.04 under the ride's and not above 0.64 at medium tempo. *Check:* `groove.swing_spread`. *Source:* [R S83]; values hand-tuned.
- **performance.jazz_swing_combo.R3** [tool] A soloist leaves space: the sounding share of the soloing instrument is at most 0.90 over any 8 bars of a solo and at most 0.85 over a head statement. *Check:* `melody.sounding_share`. *Source:* [R S56]; the lines are hand-tuned between the weakest run and the others.
- **performance.jazz_swing_combo.R4** [tool] No run of more than 8 consecutive eighth notes in a solo (16 with `idiom: bebop`), counted on the written grid (swing does not break a run), whoever solos. *Check:* `melody.eighth_run`. *Source:* the control brief [R]; hand-tuned.
- **performance.jazz_swing_combo.R5** [tool] The solo's highest note and its loudest phrase both fall in the part of the chorus the form marks `solo_peak`, and no note exceeds the instrument's range. *Check:* `performance.solo_peak`. *Source:* the control brief; [R S24]
- **performance.jazz_swing_combo.R6** [tool] The solo stays on the tune: the share of the solo's melodic cells that also occur in the head, counted on the lead alone, is at or above the threshold. *Check:* `coherence.lead_on_head`. *Source:* [R S24]; [R S84]
- **performance.jazz_swing_combo.R7** [tool] No one inflection is a habit: falls end at most a quarter of the lead's phrases, and a growl or a honk occurs in at most two phrases outside a section the form marks as crowd-raising (`crowd: true` in form.marks.sections). *Check:* `performance.ornament_kinds`; the shared band: `performance.ornament_density`. *Source:* [R S13]; the limits are hand-tuned.
- **performance.jazz_swing_combo.R8** [judge] The first head is plain and the last may be bent: in a statement marked `plain` the performed onsets stay at their written places apart from the steady placement, and ornaments are few; any moved note is in a statement the form marks `paraphrase`, where pitches and their order still hold. *Source:* [R S85]; [R S21]
- **performance.jazz_swing_combo.R9** [judge] Each solo chorus is anchored on the head and is not the head: it begins from, or returns to, at least one cell of the head that the ledger names, and no solo chorus restates a whole section of the head note for note or in even note values. *Source:* [R S24]; [R S7]
- **performance.jazz_swing_combo.R10** [judge] Every soloist is performed, not only the lead: each solo section's instrument has phrase dynamics (more than two velocity levels per phrase), rests, and a line that is not one note value on every beat. *Source:* [R S13]
- **performance.jazz_swing_combo.R11** [guide] Sing on the horn: breath, a note held with a late vibrato, a phrase that ends before the bar does. Let a held note say more than a run. *Source:* [R S2]
- **performance.jazz_swing_combo.R12** [guide] Use subtone and breath at the soft end and save the growl for the one top note. *Source:* [R S7]
- **performance.jazz_swing_combo.R13** [guide] Start phrases off beat 1 more often than on it; leave the downbeat to the band. *Source:* [R S13]
- **performance.jazz_swing_combo.R14** [guide] Bring a solo down before it ends, so the next section can enter under it. *Source:* [R S7]
- **performance.jazz_swing_combo.R15** [guide] Lay back further on a ballad and less at speed; if the delay can be heard as lateness, it is too big. *Source:* [R S86]

## Rule room

**Fixed 25% / free 75%.** The shared value. Fixed: floors only (the placement band, the lighter swing, space, the run cap, the peak's place, no habit, plain before bent). Free: every note of every solo, every phrase shape, every inflection. Tested: the measured differences between the control runs are largest in this step, and the weakest run fails exactly these floors [R S13].

## Shared rules, configured

| Rule | This genre's value | Source |
|---|---|---|
| performance.general.R2 | a declared constant placement (R1 above); SD around it at most 6 ms; maximum 60 ms (a `float` phrase in a ballad up to 80) | [R S1; ballad 40-80 hand-tuned)]|
| performance.general.R4 | wind and voice leads: at most 10 s without a gap; gap at least 250 ms (default) | shared |
| performance.general.R5 | vibrato with a delayed onset on long notes (the last third); default shares | [R S1]|
| performance.general.R6 | ornament band 0-25% (default) with R7 above | shared |
| performance.general.R7 | lead loudness span at least 4 LU (default) | shared; the control's section span 4-8 LU [R] |
| performance.general.R8 | 100% for a given tune and for `plain` statements; in `paraphrase` statements pitch order 100%, onsets may move by up to one beat | [R S85]; the beat is hand-tuned |
| performance.general.R9 | solo notes on beats 1 and 3 fit in at least 70% of cases, with the tension table of [harmony.md](harmony.md); blue notes allowed where the brief names the blues | [B S46]; hand-tuned |

## Ledger block, additions

- **Decisions:** the lead's `push_ms` and `swing8` with the recipe's arithmetic; which head statements are plain and which paraphrase; per solo chorus, the head cell it starts from and where it peaks; the inflections used and where.
- **Locked:** the lead's placement; the solos.
- **Open items:** a comping pass asked of Parts (X ↔ A); anything the instrument could not do (a note above its range, a float).

## Views

Piano roll of the lead over the chords with the ride's offbeats marked; timing deviation of the lead against the ride; contour and range of each solo chorus (V2 6.1).

## Checks needed

| Check id | What it measures | Value here | Threshold source | Rules |
|---|---|---|---|---|
| `performance.offbeat_lock` (new) | the lead's declared `push_ms` against the tempo band; performed lead offbeat eighths against the ride's offbeat positions | +20 to +40 ms (100-170 bpm), +10 to +20 (200 and over); within 12 ms; error | [R S42]; edges hand-tuned | R1 |
| `groove.swing_spread` | ride `swing8` minus lead `swing8`; the lead's value | at least 0.04; at most 0.64 at medium tempo; error | sourced direction; hand-tuned | R2 |
| `melody.sounding_share` | sounding time over section time for the soloing instrument, per 8 bars and per head statement | at most 0.90; at most 0.85; warn until calibrated | [R S27]| R3 |
| `melody.eighth_run` | the longest run of consecutive eighths in solos | at most 8 (16 bebop); error | the control brief | R4 |
| `performance.solo_peak` (new) | position of the solo's highest note and loudest phrase against the form's `solo_peak`; notes against the pool range | inside; error | the control brief | R5 |
| `coherence.lead_on_head` (new) | the `coherence` cell measure on the lead track alone: share of each solo chorus's cells that occur in the head | uncalibrated; warn | [R S24]| R6 |
| `performance.ornament_kinds` | share of phrases ending in a fall; count of growl or honk phrases outside `crowd` sections | at most 25%; at most 2; warn | [R S27]; hand-tuned | R7 |
| `performance.ornament_density` | the shared band | 0-25%; warn | [R S27]; hand-tuned | R7 |
| `performance.timing_feel`, `performance.velocity_shape`, `performance.articulation_variety`, `performance.breath`, `performance.long_note_motion`, `performance.loudness_span`, `performance.melody_intact`, `melody.chord_fit`, `performance.vocal_ready` | as shared, with the values in "Shared rules, configured" | see above | shared; [R S1]| shared R1-R10 |
