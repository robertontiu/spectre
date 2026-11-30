# jazz_bigband: Parts

Genre config for [docs/steps/parts.md](../../steps/parts.md). Read that doc whole first. This is the genre's **main step**: the written arrangement. Parts writes every horn chair, the bass, the piano and the guitar, section by section along the form's plan. It runs **before Groove**: the drums set up what is written here. The solos and all phrasing are Performance's.

## How an arranger writes it

In Mossman's order [V]:
1. **The first chorus first.** "I almost always write the setting of the theme first ... The greatest identity you can have in your chart is how you treat the melody itself." Score the tune simply and clearly, perhaps in unison or octaves, with one section or a colourful pair; add a simple accompaniment in the second A; make the bridge "a real contrast in rhythm or orchestration or both".
2. **Reuse the material.** Backgrounds, intros, interludes and codas come from "the most characteristic motives of the melody", transformed (inversion, diminution, augmentation, retrograde), audibly but not academically.
3. **Backgrounds** under a solo: "simpler is better": "snippets of melody in unison, chordal pads with the lead line having some motivic relevance, rhythmic hits or some call and response between sections (with plenty of space for the soloist in between!)". "Longer notes are better" and "don't overdo it or you will drown out the soloist" [V: scoredchanges.com].
4. **A soli** can be a clean unison line over the blowing changes; harmonise it if the skill and time are there.
5. **The shout and other tuttis** take the most time: a rhythmic line, "not too notey", with the simplest voicing technique that works, or even octaves throughout the band.

## Voicing a section

[V: Rogers, "Voicings (Part 1)", "The Shout Chorus"; scoredchanges.com]:
- **Lead line first.** Write the top line (usually the lead trumpet, or the lead alto for a sax passage) "in a good range", then harmonise the target notes, then the approach notes, "keeping the lead line clear". "In block writing, write downwards once you have written the lead part, so trumpets and then trombones and then add the saxes."
- **Four-way close:** a four-note chord inside an octave under the lead. **Drop-2:** the second voice from the top an octave lower: in the saxes it "creates a big, open sound". **Drop-2/4:** second and fourth voices dropped: "a very open, powerful sound", clearer in the trombones. Drop-3 is rare.
- **Five saxes:** most commonly the top of a four-way close voicing doubled an octave down.
- **Chord tones may be replaced:** the root by a 9th (or b9, #9), the fifth by 11, #11, 13 or b13, the seventh by a 6th, the third by a 4th. The bass has the root.
- **Outer voices stay consonant**; avoid a minor ninth between them.
- **Brass over saxes:** "Alto 1 can double the Lead Trumpet an octave down", best when the lead trumpet is high; "the lead alto can play the same as the lead trumpet if it is not too high (up to F an octave and a fourth above middle C)"; "double the lower trumpet parts with the other saxes as low trumpets can be pretty weak". Do not "blindly copy-and-paste the trumpet parts onto the saxes". The lead trombone "should stay near the top of the bass clef". "If the saxes sound good alone, the brass will be fine."
- **Unison is a voicing.** A unison trumpet line or the whole band in octaves is strong and quick; do not overuse the octaves [V: Mossman].
- **Trumpets down, saxes up:** when trumpets join a sax passage "keep their volume and range down to avoid drowning the saxes" [V: scoredchanges.com].
- **Rest.** "Horn players can get very tired playing non-stop and they do need time to breath. Don't neglect certain instruments" [V: scoredchanges.com]. A mute change needs a few bars of rest.

## The rhythm section's parts

- **Bass:** walking quarters (chord tones on beats 1 and 3, the root on beat 1 at each chord change, approach notes on beat 4) or a two-feel, by the form's `bass_feel`; range E1-G2 [R: the combo's control brief; JAZZ.md]. "Specify the bass octave" under a low voicing so the bass stays the bottom note [V: Rogers]. A custom bass figure gives a chart more identity than generic time [V: Mossman].
- **Guitar:** four short chords to the bar, 2 and 4 a little heavier, 3-note shells (Freddie Green) [R: JAZZ.md per-player table].
- **Piano:** sparse fills in the gaps; it lays out under a dense tutti [B: Basie practice; not opened]. Piano or guitar may be omitted from a section, or double a horn line in unison [V: scoredchanges.com].
- Guitar four-to-the-bar plus a sparse piano is the one two-comper texture that works; two busy compers clash [R: JAZZ.md, Levine].

## Layer roles (registers)

Trumpets on top (the lead trumpet is the top of the tutti); trombones in the middle and upper bass clef, the bass trombone and baritone sax at the bottom of the horns; saxes across the middle, doubling and filling; the bass alone under about 100 Hz; guitar and piano in 200 Hz-2 kHz; cymbals above. The catalogue curve shows the horns as 1 dB more at 400-800 Hz and 2-3.5 dB more at 3-6 kHz than a combo [R: JAZZ.md "Tonal balance"].

## Rules

- **parts.jazz_bigband.R1** [tool] In `tutti`, `shout` and harmonised `soli` sections the voices of each section move in the lead chair's rhythm (concerted writing): at least 90% of the lower chairs' onsets coincide with a lead-chair onset. *Check:* `parts.concerted`. *Source:* Wikipedia "Shout chorus" ("tutti or concerted writing") [V]; Rogers [V]; the share is hand-tuned.
- **parts.jazz_bigband.R2** [tool] In a concerted passage the lead chair is on top: no lower chair of the section sounds above its lead, and the lead trumpet is the highest pitch of a tutti. *Check:* `parts.lead_on_top`. *Source:* Rogers; scoredchanges.com ("write downwards") [V].
- **parts.jazz_bigband.R3** [tool] Every horn chair rests: no chair plays for more than 16 bars without a rest of at least 2 beats, and every chair is tacet for at least 8 bars of the chart. *Check:* `parts.horn_rest`. *Source:* scoredchanges.com [V]; the numbers are hand-tuned.
- **parts.jazz_bigband.R4** [tool] Backgrounds leave the soloist room: in a solo section the horns' combined sounding share is at most 60%, their notes are on average at least a quarter note long, and none starts in the solo's first 4 bars unless the form marks a send-off. *Check:* `parts.background_density`. *Source:* Mossman; scoredchanges.com [V]; the numbers are hand-tuned.
- **parts.jazz_bigband.R5** [tool] The bass follows the walking or two-feel rules of the form's `bass_feel` (chord tones on 1 and 3 in 90% of cases, the root on beat 1 at 95% of chord changes, an approach on beat 4 in 60% of bars), stays between E1 and G2, and is the lowest sounding pitch in at least 95% of chord onsets. *Checks:* `bass.walking`, `bass.follows_chart`, `parts.range`. *Source:* the combo's control brief; JAZZ.md [R]; Rogers (bass octave) [V]; shares hand-tuned.
- **parts.jazz_bigband.R6** [tool] No chair is written outside its practical range: the pool range, less a major third at the top for every chair except the section leads. *Check:* `parts.range`. *Source:* Rogers ("in a good range"); scoredchanges.com (the lead alto's upper limit) [V]; the margin is hand-tuned.
- **parts.jazz_bigband.R7** [tool] The piano does not comp through a tutti: in `tutti` and `shout` sections its onsets per bar are at most 2, and where a guitar plays four to the bar the piano is not also on all four beats. *Check:* `parts.comp_density`. *Source:* JAZZ.md (two compers clash) [R]; hand-tuned.
- **parts.jazz_bigband.R8** [judge] The arrangement is made from the tune: for each background, soli, interlude and shout line the ledger names the motif of the tune it uses, and that motif (or a stated transformation of it) is in the part. One section may be declared new material. *Source:* Mossman, step 6 [V].
- **parts.jazz_bigband.R9** [judge] The tune is carried by someone in every theme and recap section, and its colour changes as the form's `texture` says: the part that has the tune is named per section, plays the melody layer's notes at some octave, and differs between successive sections where the form declares a change. *Source:* scoredchanges.com [V].
- **parts.jazz_bigband.R10** [judge] The shout is a full-band statement: all three horn sections play, the writing is concerted or a call and response between brass and saxes (or band and drums), and its lead line reaches the chart's highest written note. *Source:* Wikipedia "Shout chorus" [V]; scoredchanges.com ("keep the really high notes and fast lines to the end of this chorus") [V].
- **parts.jazz_bigband.R11** [guide] If the saxes sound good alone, the brass will be fine: check each section's voicing by itself. *Source:* Rogers [V].
- **parts.jazz_bigband.R12** [guide] Use the simplest technique that carries the passage: unison, then octaves, then four-way close, then drops. *Source:* Mossman, step 3 [V].
- **parts.jazz_bigband.R13** [guide] Put extra tensions in the inner parts, especially on dominant chords. *Source:* Rogers [V].
- **parts.jazz_bigband.R14** [guide] Give the chart its "thing" in an accompaniment: a bass figure, a counter-line, a comping rhythm that returns. *Source:* Mossman, step 4 [V].
- **parts.jazz_bigband.R15** [guide] Mark the figures the drums should catch, and leave a beat before each for the set-up. *Source:* Yamaha SupportED 2019 [V].
- **parts.jazz_bigband.R16** [guide] Under a low trumpet voicing, double the lower trumpets with saxes. *Source:* scoredchanges.com [V].

## Rule room

**Fixed 50% / free 50%.** The shared value. Fixed as bounds: concerted rhythm in tuttis, the lead on top, rests, light backgrounds, the bass's rules, ranges. Free: every voicing, line, background figure and doubling. Untested: no track of ours exists in this genre.

## Shared rules, configured

| Rule | This genre's value | Source |
|---|---|---|
| parts.general.R2 | low interval limits as the default (fifths from C3, thirds from F3); they matter in the trombones and the baritone | Rogers ("drop-2 and drop-2/4 are often clearer" in the trombones) [V]; shared defaults |
| parts.general.R3 | defining tones third and seventh (or sixth) across the band; substitutions allowed as listed above | Rogers, "Voicings (Part 1)" [V] |
| parts.general.R5 | lead clearance at most 10% (default) for accompaniment under a solo horn or the tune; chairs of the lead's own section in a concerted passage are not accompaniment | [I] |
| parts.general.R6 | low-mid crowd limit raised to 8 in `tutti` and `shout` sections (13 horns cannot be 4 sources); 4 elsewhere | [I]; hand-tuned, untested |
| parts.general.R7 | voice motion at most 3 semitones per voice between successive voicings in concerted passages | parallel motion under a lead line moves more than a pad does [I]; hand-tuned |
| parts.general.R9 | stays off: section writing under a lead moves in parallel by design | Rogers [V] |
| parts.general.R10 | functions: tune, counter-line, pad, riff, hit, time (bass, guitar), fill (piano) | above |

## Ledger block, additions

- **Decisions:** per section, who has the tune and in what voicing type; the backgrounds; the soli and shout lines and their source motifs; figures marked for the drums.
- **Locked:** the lead lines; the marked figures.
- **Open items:** reharmonisations asked of Harmony; form changes asked of Form.

## Checks needed

| Check id | What it measures | Value here | Threshold source | Rules |
|---|---|---|---|---|
| `parts.concerted` (new) | in marked sections: share of lower-chair onsets coinciding with their lead chair's | at least 90%; warn | Wikipedia; Rogers [V]; hand-tuned | R1 |
| `parts.lead_on_top` (new) | chairs sounding above their section lead; the highest pitch of a tutti | none; the lead trumpet; error | Rogers [V] | R2 |
| `parts.horn_rest` (new) | per chair: longest stretch without a 2-beat rest; total tacet bars | at most 16 bars; at least 8 bars; warn | scoredchanges.com [V]; hand-tuned | R3 |
| `parts.background_density` (new) | in solo sections: horns' sounding share, mean note length, first onset | at most 60%; at least a quarter note; after bar 4; warn | Mossman [V]; hand-tuned | R4 |
| `bass.walking`, `bass.follows_chart` | as in the rule | 90%; 60%; 95%; warn and error | combo control brief [R] | R5 |
| `parts.range` | every chair against its practical range; bass E1-G2; the bass as lowest pitch | error | pool; hand-tuned margin | R5, R6 |
| `parts.comp_density` | piano onsets per bar in tuttis; piano and guitar both on four beats | at most 2; never; warn | JAZZ.md; hand-tuned | R7 |
| `parts.chart_fidelity`, `parts.low_interval_limit`, `parts.lead_clearance`, `clarity.masked_share`, `clarity.role_empty`, `clarity.lowmid_crowd`, `parts.voice_motion`, `parts.vocal_window` | as shared, with the values above | see above | shared | shared R2, R3, R5-R8 |

## Sources

- [V] Mossman; scoredchanges.com; Rogers, "Voicings (Part 1)", "The Shout Chorus", and (search summary only) "Soli Writing"; Wikipedia "Shout chorus"; Yamaha SupportED 2019 (URLs in [workflow.md](workflow.md)).
- [R] docs/JAZZ.md per-player table, "Strands", "Tonal balance"; prompts/control/fixed-point.md (the bass rules, tested on a combo).
- [B] S. Nestico, *The Complete Arranger*; R. Wright (1982), *Inside the Score*; D. Lowell and K. Pullig, *Arranging for Large Jazz Ensemble*. Not opened; check before the voicing rules are tightened.
