# Step 7: Parts

Arranging and orchestration: comping, pads, counter-melodies, doublings, and how each instrument voices the chart. The bass is written here where it is a written or walking part (the genre's workflow file says so: V2 2.1). This is the most clearly separate craft in the literature, a profession of its own in film and big-band music ([producer-workflow.md](../v2/producer-workflow.md) 3).

Conventions: [README.md](README.md). Layer roles and carving by genre: [PRODUCTION.md](../PRODUCTION.md) 1-2 and the genre configs.

## What the step owns

- **Writes:** the `parts` layer: the notes of every accompaniment part (voicings, comping rhythms, pads, arpeggios, ostinati, counter-melodies, doublings of the lead or of each other), their registers, and the bass line where the genre puts it here.
- **Reads:** everything written: the chart, the melody, the groove, the form's in/out map, the palette (ranges, roles).
- **Does not:** change the chart (queue Harmony), the melody (queue Melody) or the section list (queue Form); set timing feel, dynamics curves or articulation beyond note lengths (Performance); set levels and EQ (Mix).

## How to work

**Arranging is deciding who plays what, where, so that everything can be heard.** Most mix problems are arrangement problems: masking is fixed by changing the notes, the octave or the sound, or by making another part less busy, before any EQ [R: PRODUCTION.md 2, Houghton; Senior]. In acoustic and orchestral music orchestration *is* the mix: spacing and balance do the job, and carving EQ breaks the blend [R: PRODUCTION.md 2, point 7].

1. **Give every part a function.** A working set: **foundation** (bass and drums), **pad** (sustained harmony), **rhythm** (a part that moves against the foundation), **lead**, **fills** (what answers the lead in its gaps) [B: Owsinski]. Two parts with the same function in the same register is a part too many.
2. **Keep the lead's register clear.** Listeners hear a line as separate when it is apart in pitch and does not move in parallel with its neighbours [V: Huron 2001, abstract: the principles include pitch proximity, minimum masking and pitch co-modulation]. So: accompaniment below or above the lead, not on it; and not shadowing its rhythm unless a doubling is meant.
3. **Voice the chart for each instrument.** The same changes are voiced differently by a guitar, a piano and a string section [R: producer-workflow.md 5]. Principles that hold across them:
   - **Wide at the bottom, closer higher up.** Small intervals low down sound muddy: the ear's critical band is wide in the low register, so two low notes a third apart beat against each other [B: Plomp & Levelt 1965; Huron 2001]. Arranging textbooks give this as "low interval limits" [B: Pease & Pullig 2001].
   - **State what defines the chord.** The third and the seventh (or the third alone, for a triad) say what the chord is; roots can be left to the bass; fifths are the first to go [B: Levine 1995].
   - **Move each voice as little as possible.** Hold common tones, move the rest by step. Efficient voice leading keeps a pad or a comping part heard as lines rather than as a row of blocks [B: Tymoczko 2011; Huron 2001].
4. **Write counter-melodies into the lead's gaps.** They move when the lead holds and hold when the lead moves, and they are written after the lead exists [R: producer-workflow.md 5, Nestico; Dobbins]. A support line can be as plain as guide tones moving by step under a tune [R: LESSONS.md session 021].
5. **Double for colour and weight, not out of habit.** A line on two timbres in unison or at the octave is one sound with a new colour [R: PRODUCTION.md 1, chamber row]. Doublings are also how acoustic genres build a climax.
6. **Follow the form's map.** Thin when the lead enters, add at the peaks the form names, and change something with each section (density, register, voicing, who comps). A harmonic turn must be made by every part on that beat, or it smears [R: LESSONS.md session 018].
7. **The bass, where it lives here.** It gives the harmonic foundation and locks to the drums: chord tones on strong beats, approach notes into the next chord, a line with its own contour [R: producer-workflow.md 5; docs/genres/jazz_*/README.md].
8. **Check occupancy, both ways.** Spectre's v1 arrangements were thin, not muddy (1-2.5 sources per band), with one fault region: seven sources at 150-400 Hz in one chamber tutti [R: PRODUCTION.md 1]. Look for the empty role and for the low-mid crowd.

## Rules

- **parts.general.R1** [tool] Every note of every part lies inside its instrument's playable range (from the pool definition). *Check:* `parts.range`. *Source:* instrument ranges [B: Adler]; pool data.
- **parts.general.R2** [tool] Low interval limits hold: within one part and across sustained parts sounding together, no interval smaller than a perfect fifth has its lower note below the first limit, and none smaller than a minor third has its lower note below the second limit. Octaves, unisons and fifths are free. *Check:* `parts.low_interval_limit`. *Source:* critical bandwidth and consonance [B: Plomp & Levelt 1965]; arranging practice [B: Pease & Pullig 2001]; the defaults (thirds and fourths from C3, 131 Hz; seconds from F3, 175 Hz) are a hand-tuned simplification of the published tables. Drums and unpitched percussion are exempt; genres with drones or clusters override it.
- **parts.general.R3** [tool] The chart is honoured: over each chord of the harmony layer, the pitched parts sounding together include the chord's third (or its stated suspension) and, for seventh chords, its seventh, and contain no pitch class outside the chord's tones and the tensions the genre allows, except notes marked `passing`. *Check:* `parts.chart_fidelity`. *Source:* V2 2.1 (Harmony owns the chart, Parts voices it) [R]; defining tones [B: Levine 1995]. Share threshold: 95% of chord spans, hand-tuned. This check, R2's and R9's read only the notes of the patterns the parts layer defines: a part written on the lead's own track (an octave double) brings none of the melody's notes with it. A declared doubling of the lead (a pattern or track named `doubling` in `parts.marks.functions`, or a parts pattern on a lead track) is exempt where its note starts with a melody note at the unison or an octave: it follows the melody, passing notes included.
- **parts.general.R4** [tool] Where the bass is in this layer, its notes on the chart's chord onsets are the chord's root or the chart's stated bass note in at least the threshold share of cases. *Check:* `bass.follows_chart`. *Source:* producer-workflow.md 5 [R]; the 80% default is hand-tuned; walking and melodic bass styles set their own value.
- **parts.general.R5** [tool] No accompaniment part sits on the lead: sustained accompaniment notes within two semitones of the lead's sounding pitch, in the same octave, cover at most the threshold share of the lead's sounding time. Declared doublings are exempt. *Check:* `parts.lead_clearance`. *Source:* pitch proximity and masking [V: Huron 2001, abstract]; the 20% default is hand-tuned above what the control measured (the two best-ranked runs of sessions 024-027 sit at 13% and 15%, so the first value of 10% failed them).
- **parts.general.R6** [tool] In the peak section, no stem is more than 90% masked, no core role of the genre is empty, and no more than the genre's limit of sources lie within 10 dB of each other at 150-400 Hz. *Checks:* `clarity.masked_share`, `clarity.role_empty`, `clarity.lowmid_crowd`. Parts answers for the stems its own patterns play (`own_only`): another step's stem over the limit is a note for its owner, a role left empty where a later step still owes a pattern (a pending play) waits for it, and a section Form declares without a lead (`lead: none`) has no lead role to fill [R: pilot 028]. A chord tone tied over a change from the last beat is a push, judged against the chord it ties into; bars where only the bass plays are judged for strays only. *Source:* PRODUCTION.md 2 and section 6 item 2: Aichinger et al. 2011 (instruments at 10% or less of their solo loudness were not identified); the limit of four in the low-mid is hand-tuned there [R].
- **parts.general.R7** [tool] Sustained harmony parts (pads, comping, section voicings) move efficiently: from chord to chord, the mean motion per voice is at or below the threshold, with voices matched by nearest pitch. *Check:* `parts.voice_motion`. *Source:* efficient voice leading [B: Tymoczko 2011; Huron 2001]; the default of 3.5 semitones is hand-tuned above what the control measured (the best-ranked run of sessions 024-027 moves 3.1 semitones per voice, so the first value of 2.5 failed it); warn. Parts the genre voices in parallel blocks (power chords, planing) are exempt by config.
- **parts.general.R8** [tool] In `vocal_ready` mode the vocal window stays open: in sections carrying the guide melody, the mean number of stems within 6 dB of the loudest in the 300 Hz-3 kHz region is at or below the threshold. *Check:* `parts.vocal_window`. *Source:* "leave room for a vocal in the 300 Hz-3 kHz zone" [R: CRAFT.md 4]; V2 section 9 [R]; the occupancy threshold of 1.5 is hand-tuned.
- **parts.general.R9** [tool] Parallel perfect fifths and octaves between the outer voices of independent part writing are absent. Off by default; enabled by genres written in independent parts (chorale and chamber writing). *Check:* `parts.parallels`. *Source:* the traditional rule, explained by tonal fusion [V: Huron 2001, abstract].
- **parts.general.R10** [judge] Every part has a stated function (foundation, pad, rhythm, lead support, fill, doubling, counter-melody), and no two parts have the same function in the same register in the same section, unless one is declared a doubling of the other. *Source:* [B: Owsinski]; "contrast, not copies" [R: PRODUCTION.md 1].
- **parts.general.R11** [judge] Counter-melodies and fills complement the lead: where the ledger names a part as a counter-melody or fill, its notes fall mainly in the lead's rests and held notes, and it rests or holds where the lead is active. *Source:* producer-workflow.md 5 [R]; docs/genres/jazz_*/README.md (comping answers phrase by phrase) [R].
- **parts.general.R12** [judge] The parts follow the form: between adjacent sections whose declared energy differs, at least one accompaniment part changes in density, register or voicing in the same direction; and where the form's map thins a section for the lead, the parts written for that section are in fact thinner. *Source:* form.general.R12; producer-workflow.md 4 [R].
- **parts.general.R13** [judge] Every harmonic turn the harmony ledger marks as a surprise or a key change is taken by all pitched parts on its beat; a part that stays on the old harmony is named in the ledger as a deliberate pedal. *Source:* LESSONS.md session 018 [R].
- **parts.general.R14** [guide] Arrangement before EQ. If two parts fight, change an octave, a rhythm or a voicing, or take one out. *Source:* PRODUCTION.md 2, point 1 [R].
- **parts.general.R15** [guide] Leave space in comping: short, placed chords say more than a held pad under everything; let the accompaniment answer the lead phrase by phrase. *Source:* docs/genres/jazz_*/README.md [R].
- **parts.general.R16** [guide] Spread a chord as the overtone series does: octaves and fifths low, thirds and sevenths in the middle, tensions on top. *Source:* [B: Adler; Rimsky-Korsakov, *Principles of Orchestration*].
- **parts.general.R17** [guide] In acoustic and orchestral genres balance by orchestration (who plays, how many, in which register), not by level or EQ. *Source:* PRODUCTION.md 2, point 7 [R].
- **parts.general.R18** [guide] Conservation keeps a subtraction from reading as a fade: when a part drops notes, let another sound pick them up. *Source:* LESSONS.md session 013 [R].
- **parts.general.R19** [guide] A layer that fills no empty region comes out again. *Source:* PRODUCTION.md section 6, process item 3 [R].

## Rule room

**Fixed 50% / free 50%.** First value; evidence: tested as bounds.

The fixed share is bounds: ranges (R1), the chart honoured (R3, R4), nothing on the lead (R5), the genre's rules for a role (a bass that states the root on the change, comping that never fills every beat). Free: the notes, the rhythms and the voicings inside those bounds.

The control fixed about 70% of this step, almost all as bounds; all four runs held them. What stayed free rose with the owner's ranking: distinct comping rhythms 15, 19, 39, 48 and bass articulation. A genre config states its own value; one above this needs a reason line. Derivation and limits: [control-run1-analysis.md](../v2/control-run1-analysis.md), section 7.

## Common failures

- **A pad under everything**, the same voicing in every section.
- **Block chords jumping in root position**: no voice leading, heard as a row of blocks.
- **Thirds in the bass register**: mud that no EQ fixes.
- **A part on top of the lead** in the same octave, or shadowing its rhythm.
- **Counter-melody over the lead's busiest bars.**
- **A harmonic turn that half the band misses** (session 018).
- **One source per role everywhere** and nothing above 6 kHz: thin.
- **The low-mid crowd**: every instrument with body at 150-400 Hz in the tutti.

## Ledger block

- **Decisions:** each part's function and register; the voicing approach per instrument; doublings; where counter-lines answer the lead; the bass approach (if here).
- **Locked:** the parts' notes and registers; declared doublings. Mix fixes masking by queuing Parts (Mix to Parts is the commonest real loop-back, and it must be cheap: producer-workflow.md 4).
- **Open items:** lines Performance should treat as exposed; masks left for Mix; turns that depend on Detail.
- **Render and readout:** the full-arrangement render's version; clarity census of the peak section; voice motion; chart fidelity.

## Views (V2 6.1, "Arrangement")

- **Instrument map:** which parts play where, against the form.
- **Energy curve per section**, to confirm the parts deliver the declared curve.
- Proposal beyond V2's table: a **stacked piano roll** of all pitched parts over the chart for one section, with the lead highlighted (the Melody view, extended), to read registers, spacing and crossings.

## Checks needed

| Check id | What it measures | Default | Threshold source | Rules |
|---|---|---|---|---|
| `parts.range` | every note against its instrument's pool range | error | pool definitions | R1 |
| `parts.low_interval_limit` | for simultaneous sustained pitched notes: interval size against the lower note's pitch | under a fifth only from C3 up; under a minor third only from F3 up; warn | Plomp & Levelt; Pease & Pullig; values hand-tuned | R2 |
| `parts.chart_fidelity` | per chord span: defining tones present; no undeclared pitch class outside chord tones and allowed tensions | 95% of spans; error | Levine; share hand-tuned | R3 |
| `bass.follows_chart` | share of chord onsets where the bass plays the root or the chart's bass note | at least 80%; warn | hand-tuned | R4 |
| `parts.lead_clearance` | share of the lead's sounding time with a sustained accompaniment note within 2 semitones in the same octave | at most 20%; warn | sessions 024-027 (the best runs 13-15%); hand-tuned above that | R5 |
| `clarity.masked_share` | existing `listen --clarity`: masked share per stem in the peak section | over 90% fails | PRODUCTION.md 2 (Aichinger et al.) | R6 |
| `clarity.role_empty` | existing clarity warning | a core role empty in a peak section (the sections at the form's highest declared energy where three or more declare one; else within 3 dB of the loudest); a section the form gives to a soloist (`soloist`, or `lead` naming `comp`, `bass` or a track) has the soloist as its lead | PRODUCTION.md 2; core roles per genre | R6 |
| `clarity.lowmid_crowd` | existing clarity warning: sources within 10 dB at 150-400 Hz | more than 4; warn | PRODUCTION.md section 6 (hand-tuned there) | R6 |
| `parts.voice_motion` | mean semitones moved per voice between consecutive chords in sustained harmony parts | at most 3.5; warn | sessions 016-027 (the best control run 3.1); hand-tuned above that | R7 |
| `parts.vocal_window` | clarity occupancy at 300 Hz-3 kHz in guide-melody sections (`vocal_ready` only) | at most 1.5; warn | hand-tuned | R8 |
| `parts.parallels` | consecutive perfect fifths or octaves between the top and bottom voices of one declared texture | none; off by default | traditional rule; Huron 2001 | R9 |

## Sources

- [V] D. Huron (2001), Tone and voice: a derivation of the rules of voice-leading from perceptual principles, *Music Perception* 19(1): 1-64 (abstract and secondary summaries: six principles, toneness, temporal continuity, minimum masking, tonal fusion, pitch proximity, pitch co-modulation; the article itself was not opened).
- [R] docs/PRODUCTION.md 1, 2, 6 (Houghton 2022; Senior 2008; Aichinger et al. 2011; Thinkspace; Native Instruments); docs/LESSONS.md sessions 013, 018, 021; docs/genres/jazz_*/README.md; docs/CRAFT.md 4; docs/v2/producer-workflow.md 3-5.
- [B] R. Plomp, W. Levelt (1965), Tonal consonance and critical bandwidth, *JASA* 38: 548-560.
- [B] T. Pease, K. Pullig (2001), *Modern Jazz Voicings*, Berklee Press (low interval limits); S. Nestico, *The Complete Arranger*; B. Dobbins, *Jazz Arranging and Composing: A Linear Approach*; M. Levine (1995), *The Jazz Theory Book*.
- [B] S. Adler, *The Study of Orchestration*; N. Rimsky-Korsakov, *Principles of Orchestration* (public domain: https://gutenberg.org/files/33900/33900-h/33900-h.htm ; its harmony chapter was located, not read).
- [B] B. Owsinski, *The Mixing Engineer's Handbook* (arrangement elements); D. Tymoczko (2011), *A Geometry of Music*.
