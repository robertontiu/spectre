# Joc țigănesc: Brief (genre config)

Adds to [docs/steps/brief.md](../../steps/brief.md). Background: [reference/tradition.md](reference/tradition.md) (the term, the players, the wedding, the map of regions, nearest wrong feelings).

## What the brief decides here

- **The dance and its function.** A joc is music for a room that dances: who dances, at which moment of the wedding, what the room does by the end. Function comes first (producer-workflow.md 7 [R]).
- **The tempo plan.** Whether there is a slow opening (*rar*), where the dance starts and where it ends. The tempo rises round by round.
- **The sound world** (`strand`): the dry acoustic taraf, or another scene.
- **The ensemble.**

## Strands (engine/genres.json `joc.master_by_strand`)

| `strand` | What it is | Status |
|---|---|---|
| `taraf` (default; `null` means this) | Muntenia: the acoustic string taraf and the southern wedding; violin, guitar or cobza chops, bass, tobă; the dry ("rece") sound | the cell this genre was researched in |
| `wedding_band` | today's amplified wedding band: accordion or clarinet may lead, synthesizer, a long plate reverb | master target is a proxy (no wedding recordings measured) |
| (`fanfare`) | a Moldavian brass fanfare | **not a strand here since 2026-12-01**: the genre [`fanfare`](../fanfare/README.md). `--genre joc --strand fanfare` stays as a v1 alias that masters as that genre |
| (`transylvania_strings`) | the Transylvanian string band | **not a strand here since 2026-12-01**: the genre [`transylvania_strings`](../transylvania_strings/README.md). `--genre joc --strand transylvania_strings` stays as a v1 alias that masters as that genre |
| `manele`, `fusion` | manele-flavoured or fusion joc | measured as `ro_fusion`; with a dominant 808 the host genre is hip hop |
| `acoustic_unmeasured`, `urban_period` | other acoustic regions; period colour | no data |

What moves when a brief leaves the default cell (accompaniment, percussion, lead, metre, shouts, sound) is the table "Where the joc sits" in reference/tradition.md.

## Shared rules, configured

| Rule | Value here | Source |
|---|---|---|
| brief.general.R4, `tempo_proposed` | the dance: quarter = 110-140 in 2/4 (the bar passes 55-70 times a minute). A slow opening or a listening section may sit far lower and is entered as a `deviation` with its role | the reference score's ladder ends at 110; AcousticBrainz estimates 94-172 for seven Taraf de Haïdouks recordings (algorithmic) [R: reference/mix-and-master.md, Configuration] |
| brief.general.R4, `length` | 3:00-5:00 (typically 3:30-4:30) | the single-dance end of a seven-recording sample; no wider dataset [R: same] |
| brief.general.R1, `strand` | one of the table above | genres.json [R] |
| brief.general.R8 | no existing dance tune is material: not the reference score's melody, not a showpiece | [R: reference/violin-idiom.md; tradition.md "the tourist cliché"] |

## Rules

- **brief.joc_tiganesc.R1** [tool] The brief has a `tempo_plan`: `opening` (`none`, or a slow tempo with its metre), `dance_start` and `dance_end`, with `dance_end` at or above `dance_start` and both inside 110-140 (or covered by a `deviation`). *Check:* `brief.fields`, `brief.in_genre_range`. *Source:* "tempo rises round by round and accelerates at the end" [R: Configuration, Tempo]; session 010 ran 100 → 140 after a door at 50 [R: LESSONS.md, 010].
- **brief.joc_tiganesc.R2** [judge] The brief says what the dance is for: who dances and at which moment (of the wedding or another occasion), in one or two lines, and the feeling is stated as something that happens in that room. A brief that describes only a mood, with no dancers and no occasion, fails. *Source:* function first (producer-workflow.md 7) [R]; the wedding as the subject's context [R: tradition.md "The wedding"].
- **brief.joc_tiganesc.R3** [judge] A number or word in the prompt that contradicts the genre's ranges or has no established meaning is read, not obeyed or dropped: the brief states the reading and marks it as an interpretation. Known cases: a tempo of 50 (a practice tempo or a slow-dance door, not the dance); "rece" (no established musical term; read as dry, close, unprocessed acoustic sound). *Source:* "brief numbers are readings, not orders" [R: LESSONS.md, 010]; "Chitară rece" [R: reference/band-and-patterns.md]. (This sharpens brief.general.R9 for the genre's two known cases.)
- **brief.joc_tiganesc.R4** [guide] Take `wrong_feelings` from the genre's six neighbours: the tourist "gypsy" cliché, the kitsch wedding band, the mournful doina, chaos, generic Balkan brass, a battle or a stampede. *Source:* [R: tradition.md "Nearest wrong feelings"].
- **brief.joc_tiganesc.R5** [guide] The peak of the night is the band and the room lifting each other: faster rounds, the violin taking more risks, guests shouting and clapping. Let the climb be the dramaturgy. *Source:* [R: tradition.md "The wedding"; LESSONS.md, 010].
- **brief.joc_tiganesc.R6** [guide] A subject can live inside the violin: two motifs that reach one note from opposite sides, kept apart, traded, then fused in double stops. *Source:* [R: LESSONS.md, "Across genres", 010].
- **brief.joc_tiganesc.R7** [guide] Name the region if the prompt names one; a region or scene other than Muntenia changes the accompaniment, the percussion, the lead and sometimes the metre. *Source:* [R: tradition.md "Where the joc sits"].

## Rule room

**Fixed 75% / free 25%**, as shared (hand-tuned). Fixed: the tempo plan (an opening or none, a dance that starts and ends inside 110-140 and does not slow), what the dance is for, a stated reading of a number or word that contradicts the ranges. Free: the feeling, the occasion and the room, the sound world, whether there is a slow opening. First value; derivation of the shared values: [control-run1-analysis.md](../../v2/control-run1-analysis.md).

## Checks needed

| Check id | What it measures | Default here | Threshold source | Rules |
|---|---|---|---|---|
| `brief.fields` | adds `tempo_plan` with its three fields; `strand` from the genre's list | error | this config | R1 |
| `brief.in_genre_range` | `dance_start` and `dance_end` in 110-140, non-decreasing; length 3:00-5:00 | error | reference/mix-and-master.md | R1; brief.general.R4 |

## Sources

[R] reference/tradition.md, reference/mix-and-master.md, reference/band-and-patterns.md, reference/violin-idiom.md; docs/LESSONS.md (010); engine/genres.json; docs/v2/producer-workflow.md 7.
