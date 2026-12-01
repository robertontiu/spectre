# Dubstep: Groove (genre config)

Adds to [docs/steps/groove.md](../../steps/groove.md). Runs inside the Loop merge. The bass lives here: the sub line and the mid-bass riff. Read [reference.md](reference.md) "Drums" and "Configuration" (Meter and groove, Rate of change).

## The pattern

- **Half time.** Written at 138-150, felt at 69-75: kick on beat 1, the snare (or clap and snare) on **beat 3** of the written bar [R: reference.md "Configuration" (Mixgraph; Cymatics; Wikipedia)].
- **By strand** [R: reference.md "Drums", "Strands"]:

| Strand | Drums | Timing |
|---|---|---|
| deep / 140 | minimal half-time, ghosted kicks, shuffled or swung 16th hats, "broken drums", breakbeat chops, garage hats | snares "slightly late", "lazily syncopated" |
| riddim | triplet or tuplet percussion; the kick often layered on the snare ("marching, stomping"); a quieter kick also on 2 and 4 | grid-tight |
| tearout | a sub kick on 1, a metallic pan snare with a long noise tail on 3 | grid-tight, mechanical |
| melodic | the half-time skeleton, not trap | grid-tight |
| colour | kick and clap, swung syncopated hats | swung hats |
| hybrid | 808s, hat rolls, trap snares beside half-time drops | as trap ([CRAFT.md](../../CRAFT.md) 2) |

- **Hats and percussion:** offbeat hats with a second layer, sparse, metallic, under kick and clap [R: reference.md "Drums"].
- **The riff:** one or two mid-bass voices. Each note carries its modulation rate (for example 1/4, then 1/8 triplet, then 1/16); the sequence of rates is part of the rhythm. The sub doubles the riff's notes an octave or more below, follows its envelope, and ducks for kick and snare [R: reference.md "Sound design"; "Mid-bass versus sub"].

## Rules

- **groove.dubstep.R1** [tool] The drop is in half time: in every drop bar not marked as a fill or switch, a kick sounds on beat 1 and the snare or clap on beat 3, and no snare of equal or higher velocity sounds on beats 2 or 4. *Check:* `groove.halftime_backbeat`. *Source:* [R: reference.md "The shared core" 1; "Configuration"]; at least 85% of unmarked drop bars is hand-tuned. A riddim kick on 2 and 4 is allowed (it is a kick, and quieter).
- **groove.dubstep.R2** [tool] Timing by strand: `tearout`, `riddim`, `melodic` and `modern` drums declare placement 0 ms and no humanizing (they are mechanical voices); `deep` and `colour` declare swing on the 16th hats inside 54-62% and may place the snare 5-20 ms late. *Check:* `groove.feel_declared`, with these ranges. *Source:* late snares in UK strands, grid-tight heavy strands [R: reference.md "Drums", Timing (MusicRadar 2008)]; the numeric ranges are hand-tuned (the source gives words, not ms).
- **groove.dubstep.R3** [tool] The sub follows the riff: at least 90% of sub note onsets coincide with a mid-bass note onset of the same pitch class, and the sub is silent where the riff rests for a beat or more, unless the section is marked `sub_only` (deep strand, intros, outros). *Check:* `bass.sub_follows_riff`. *Source:* "a sine sub duplicated from the bass line", following the mid-bass's envelope [R: reference.md "Mid-bass versus sub" (Cymatics; EDMProd)]; 90% hand-tuned.
- **groove.dubstep.R4** [tool] Each riff note's modulation rate is one of the rates its palette sound declares. *Check:* `bass.rate_in_palette`. *Source:* palette.dubstep.R3; [I] as a consistency rule.
- **groove.dubstep.R5** [tool] The riff has gaps: in each 8-bar drop half, the mid-bass rests for at least one eighth-note in at least half of the bars, unless the strand is `riddim` and the section declares `"loop": "long"`. *Check:* `bass.riff_gaps`. *Source:* "the silence between phrases carries as much impact as the phrases" [R: reference.md "The timeline", 2019-2022 (Ticketfairy 2026)]; thresholds hand-tuned; warn.
- **groove.dubstep.R6** [tool] Change inside the drop at the strand's rate: no more than 8 bars pass in a drop without a change of pattern in the drums or riff (4 for `tearout`); `riddim` drops may hold one motif for the whole drop when the section declares `"loop": "long"` and a modulation moves across it. *Check:* `loops.run_bars`, configured per strand. *Source:* [R: reference.md "Configuration", Rate of change (EDMProd; MusicRadar 2008; Futureproof: "Repetition is the point, not a bug")]; bar counts from those sources, the 4 for tearout hand-tuned from "switches every few bars".
- **groove.dubstep.R7** [judge] Drums and bass share the bar: the ledger states where the drums thin for the riff and where they fill its rests, and the patterns show it (hat or percussion density is lower in the beats where the riff is densest). *Source:* "Keep beats sparse when the bass is busy" [R: reference.md "Sound design", Call and response (MusicRadar 2008, tip 12)].
- **groove.dubstep.R8** [judge] A flourish marks the phrase: the last bar of each 4- or 8-bar unit of the drop differs (an octave lift, a fill, a rate change, a gap), and it leads into the next unit. *Source:* "a flourish at the end of each 4- or 8-bar section"; "play the last bar of every four or eight an octave higher" [R: reference.md "Configuration", "Sound design", Pitch movement (MusicRadar 2008)].
- **groove.dubstep.R9** [guide] Let the rate pattern carry the phrase: slower rates on the heavy beats, faster toward the phrase end. Panic is a rise in rate, not in tempo. *Source:* [R: reference.md "The strand for this brief"] [I as a general rule].
- **groove.dubstep.R10** [guide] Pitch movement is vocabulary: dives and rises on bass notes, glides between notes (a source uses 250 ms), sub drops into a section. *Source:* [R: reference.md "Sound design", Pitch movement].
- **groove.dubstep.R11** [guide] Tune before you EQ: choose the riff's root and the kick's sub-layer pitch together. *Source:* [R: LESSONS.md session 017].

## Rule room

**Fixed 50% / free 50%**, as shared (inferred there; hand-tuned for this genre: the control run was not loop-first). Fixed: half time, timing by strand, the sub following the riff, the rate of change. Free: the riff, its rates, the fills, every pattern. First value; derivation of the shared values: [control-run1-analysis.md](../../v2/control-run1-analysis.md).

## Shared rules, configured

| Rule | Value here | Source |
|---|---|---|
| groove.general.R1 | ranges of R2 | reference.md "Drums" |
| groove.general.R5 | syncopation band: above 0, upper limit hand-tuned at the base default | Witek et al.; no genre measurement |
| groove.general.R8 | sub against kick, at most 45% | shared, hand-tuned |
| groove.general.R9 | the **sub** follows the chart's root at 80% of chord onsets; the mid-bass is exempt (it is the lead) | [I] |
| groove.general.R10 | see R6 | reference.md |

## Shared rules, overridden

- groove.general.R3: off for strands `tearout`, `riddim`, `melodic`, `modern` (and with no strand or `hybrid`); on in `deep` and `colour` (their strand blocks in checks.json). Reason: the drums are declared mechanical (grid-tight heavy strands). Source: reference.md "Drums", Timing.
- groove.general.R4: the hats only, in every strand (`groove.velocity_levels` reads voices with 8 or more hits a bar, so the half-time kick and snare are never read). Reason: machine drums at one velocity are the idiom; hats still need levels. Source: reference.md "Drums" [I for the split].

## Checks needed

| Check id | What it measures | Default here | Threshold source | Rules |
|---|---|---|---|---|
| `groove.halftime_backbeat` (new) | share of unmarked drop bars with kick on 1 and snare or clap on 3 and no equal snare on 2 or 4 | at least 85%; error | shared core, value hand-tuned | R1 |
| `groove.feel_declared` | per-strand ranges: heavy strands 0 ms, no swing; deep and colour hats 54-62% swing, snare 0 to +20 ms | error | words sourced, numbers hand-tuned | R2 |
| `bass.sub_follows_riff` (new) | share of sub onsets on a riff onset of the same pitch class; sub silent in riff rests of a beat or more | at least 90%; warn | Cymatics, EDMProd; value hand-tuned | R3 |
| `bass.rate_in_palette` (new) | each riff note's rate token against the sound's declared rate set | 100%; error | consistency | R4 |
| `bass.riff_gaps` (new) | bars per 8-bar drop half in which the mid-bass rests at least an eighth-note | at least 4 of 8; warn | hand-tuned | R5 |
| `loops.run_bars` | runs of near-identical bars in drops | over 8 (tearout: over 4); off where `"loop": "long"` | sources via reference.md; tearout value hand-tuned | R6 |
| `groove.microtiming_range`, `groove.syncopation_index`, `groove.roll_rate`, `ring.tone`, `clarity.masked_share`, `bass.follows_chart` | as shared | shared defaults (see configured table) | shared | groove.general |
