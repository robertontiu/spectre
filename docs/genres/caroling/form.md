# Caroling: Form (genre config)

Adds to [docs/steps/form.md](../../steps/form.md). Here Form is **the verse plan**. Background: [reference/tradition.md](reference/tradition.md) "Harmony, rhythm, form", [reference/strands-and-masters.md](reference/strands-and-masters.md) (Configuration; "Each strand's elements", last-verse devices).

## The form of a carol

- **Strophic.** The verse (8 or 16 carol bars, with or without a refrain) is repeated, two to four times. Variation is **by texture, not by new material** [R: tradition.md].
- **An introduction** plays the tune's last phrase, or is a bell peal. **Interludes** between verses come from a phrase of the tune [V: organistsonline.org "Arranging": "the inter-verse interlude is taken from the second phrase of the melody"].
- **The end slows and holds** (*rall.*, *molto rall.* in the carol books) [R: strands-and-masters.md, Configuration, Tempo].
- **Rate of change: by verse and by phrase.** Something changes every verse; inside a verse, dynamics and texture follow the phrases [R: Configuration, "Rate of change"; hand-tuned craft].

**Verse devices** (the vocabulary of the in/out map), from the carol books and the strands [R]:

| Device | What it is |
|---|---|
| unison | every part on the tune, in octaves (one known last-verse opening is the melody "in unison at several octaves" [V: Wikipedia "Last verse harmonisation"]) |
| four parts | the plain harmonisation |
| solo verse | the lead alone, or with one part or a held bass |
| a different instrument on the tune | the tune moves (to the alto instrument, to the bells) |
| descant | a line above the tune, usually in the last verse |
| re-harmonised verse | Harmony's `reharmonised` form, usually last |
| key lift | the last verse a step higher: rare in street and choir carols, the device of choral pop and a cappella [R: "Each strand's elements"] |
| bell or brass interlude | between verses |
| a change of place | the door opens, the group comes inside: one space per moment [R: mixing-and-layering.md] |

## Shared rules, configured

| Rule | Value here | Source |
|---|---|---|
| form.general.R1 | phrase unit 4 carol bars, counted in carol bars; duration from the brief (2:00-3:30 by default) | [R] |
| form.general.R3, energy span | at least 4 LU between the quietest and the fullest verse | LRA 6-8 LU is the genre's target; "a quiet verse, a full last verse" [R: Configuration, Dynamics]; 4 LU is the shared hand-tuned default |
| form.general.R6 | `events.drought_bars`: 16 engine bars; `loops.run_bars`: 12 (one verse of 16 carol bars is 12 engine bars: the repeat of a verse must differ) | "something changes every verse" [R]; values hand-tuned |
| form.general.R7 | off (`tension.respiro_rise` is for DJ genres) | docs/steps/form.md |
| form.general.R8, cap | 5 roles: lead, the three lower parts, bells | hand-tuned (shared default) |
| form.general.R13, endings | by a held, slowed final cadence; no fade | [R: carol books] |

## Rules

- **form.caroling.R1** [tool] The form states the verse form two to four times (a fifth is allowed for strands `choir` and `crooner`), and every statement references a section form of the harmony layer. *Check:* `form.strophic` (new). *Source:* "two to four verses" [R: Configuration, Form].
- **form.caroling.R2** [tool] The tempo map slows into the last cadence: the tempo of the final carol bar is below the verse tempo, and the last chord lasts at least two carol bars (or carries a fermata). *Check:* `form.final_rit` (new). *Source:* "a held, often slowed final cadence"; *rall.* in the carol books [R]; the two bars are hand-tuned.
- **form.caroling.R3** [judge] Every verse after the first differs from the one before it by at least one named device from the table above, and the form names it. Two consecutive verses with the same in/out map and no named device fail. *Source:* "verses vary by texture" [R: Configuration, Form].
- **form.caroling.R4** [judge] The introduction and every interlude are drawn from the tune (the form names the phrase) or are a bell peal; they introduce no other melodic material. *Source:* [R: tradition.md]; [V: organistsonline.org].
- **form.caroling.R5** [judge] The fullest texture and the highest declared energy are in the last verse (or the ledger says why the track ends small), and a descant, a re-harmonised form or a key lift, if used, is in the last verse. *Source:* the last-verse devices [R: "Each strand's elements"]; "the descant and the last-verse lift stay the carol's climax device" [R: "Current practice" item 5].
- **form.caroling.R6** [judge] The form names the place of every section (door, street, parlour, church, hall), and the place changes at most where the form says the story changes place. *Source:* "choose one space per moment and let a change of space mean something" [R: mixing-and-layering.md].
- **form.caroling.R7** [guide] Start plainer than feels necessary: unison or the lead alone, then four parts, so that the last verse has somewhere to go. *Source:* producer-workflow.md 7 ("plainer first verses") [R].
- **form.caroling.R8** [guide] A key change can be a door: the lift placed where the story turns, prepared by a pivot (form.general and harmony.general.R11 apply). In session 012 the change from A♭ to B♭ was the reunion. *Source:* [R: LESSONS.md, 012].
- **form.caroling.R9** [guide] A meeting can be small: two parts on one pitch, early and quiet. The peak does not have to be the loudest bar. *Source:* [R: LESSONS.md, 012].
- **form.caroling.R10** [guide] Do not arrange the whole carol verse by verse just because it is strophic; with a quote as the hinge, the verses are the track's own tune and the quoted phrase arrives once. *Source:* [R: LESSONS.md, 012].
- **form.caroling.R11** [guide] Singers slow down as the room grows (84, 79.5 and 71.7 bpm in three simulated rooms): a church section may sit a few bpm under a doorstep section. *Source:* Fischinger, Frieler & Louhivuori 2015 [R: the former reference/voice-mode.md "What the research says", removed 2026-12-01, in git history]; applying it to instruments is [I].

## Rule room

**Fixed 75% / free 25%**, as shared (tested and inferred). Fixed: two to four statements of the verse form on the harmony layer's section forms, the slowing into a held last chord, a named device for every verse after the first, an introduction and interludes drawn from the tune or a bell peal, the fullest texture in the last verse, a named place per section. Free: which devices, the in and out map, how many verses inside the range, where the story changes place. First value; derivation of the shared values: [control-run1-analysis.md](../../v2/control-run1-analysis.md).

## Ledger additions

- **Locked:** the verse plan (the device of each verse), the tempo map with the final ritardando, the place of each section.
- **Open items for Parts:** which instrument takes the tune in each verse; where the descant enters.

## Checks needed

| Check id | What it measures | Default here | Threshold source | Rules |
|---|---|---|---|---|
| `form.strophic` (new) | number of statements of the verse form; each resolves to a harmony section form | 2-4 (5 for `choir`, `crooner`); error | reference | R1 |
| `form.final_rit` (new) | tempo of the last carol bar against the verse tempo; length of the last chord | slower; at least 2 carol bars; warn | hand-tuned | R2 |
| `form.bar_counts` | sections modulo 4 **carol** bars; duration | error | reference | form.general.R1 |
| `loops.run_bars` | runs of near-identical bars | over 12 engine bars | hand-tuned | form.general.R6 |
| `events.drought_bars` | bars without an event | over 16 | calibrated (shared) | form.general.R6 |
| `tension.respiro_rise` | | off | shared default | form.general.R7 |
| `form.energy_curve`, `form.references_resolve`, `seams.unprepared_swap`, `coherence.two_songs`, `form.simultaneous_roles` | as shared | shared | shared | form.general |

## Sources

[R] reference/tradition.md, reference/strands-and-masters.md, reference/mixing-and-layering.md; docs/LESSONS.md (012); docs/v2/producer-workflow.md 7. [V] organistsonline.org "Arranging"; Wikipedia "Last verse harmonisation" (search summary).
