# The crooner Christmas record (`caroling_crooner`): the v2 genre

One warm, close lead in front of a quiet rhythm section (piano or guitar, upright bass, drums on brushes), an orchestra laid over it (strings, sometimes brass or woodwinds, a wordless chorus), and the season's colours on top (celesta, glockenspiel, chimes, sleigh bells). Christmas standards in the Tin Pan Alley idiom, and carols arranged that way: the records of Crosby, Cole, Sinatra and Como, and of the revival since the 1990s. A flat genre: it inherits from no other ([V2.md](../../V2.md) 2.3). Researched and measured 2026-12-01.

**Split out of `caroling`** by the owner's decision of 2026-12-01 ("Split now"). It was the parent's `crooner` strand, which "may want a rhythm section" and had no Groove config ([docs/genres/caroling/README.md](../caroling/README.md), open issue 4).

**The default has no sung words** (V2 section 9): an instrument takes the singer's place, as on the instrumental Christmas albums of the same sound. Words are sung only when the prompt asks. A wordless chorus ("oohs") is an instrument and is allowed in every mode.

## Index

| Step | Knowledge | Reviewer | Notes |
|---|---|---|---|
| Workflow | [workflow.md](workflow.md) | | the new row, its evidence, loop-backs, priority |
| 1 Brief | [brief.md](brief.md) | [review/brief.md](review/brief.md) | ranges, strands, feel classes, lead modes |
| 2 Palette (light) | [palette.md](palette.md) | [review/palette.md](review/palette.md) | the four layers; the lead instrument; the static guard |
| 3 Song = Harmony + Melody | [song.md](song.md), [harmony.md](harmony.md), [melody.md](melody.md) | [review/song.md](review/song.md), [review/harmony.md](review/harmony.md), [review/melody.md](review/melody.md) | first musical step; original, given carol, or quote |
| 4 Form | [form.md](form.md) | [review/form.md](review/form.md) | the routine: statements, handover, lift, ending |
| 5 Groove | [groove.md](groove.md) | [review/groove.md](review/groove.md) | **the step the parent lacks**: brushes, feel classes, sleigh bells |
| 6 Parts | [parts.md](parts.md) | [review/parts.md](review/parts.md) | **the main step**: bass, comping, the orchestra around the lead |
| 7 Performance | [performance.md](performance.md) | [review/performance.md](review/performance.md) | crooning on an instrument; voice mode |
| Detail | [detail.md](detail.md) (skipped) | [review/detail.md](review/detail.md) | |
| 8 Mix | [mix.md](mix.md) | [review/mix.md](review/mix.md) | from the lead outward |
| 9 Holistic | [holistic.md](holistic.md) | [review/holistic.md](review/holistic.md) | nothing genre-specific |
| 10 Master | [master.md](master.md) | [review/master.md](review/master.md) | two strands, two measured targets |
| Reference | [reference.md](reference.md) | | sources, catalogue measurements, what was carried from `caroling` and from the jazz research |

Machine side: `engine/genres/caroling_crooner/` (`workflow.json`, `checks.json`, `pool.json`); the engine genre `caroling_crooner` in `engine/genres.json` and `engine/eqmaps.json`; the targets `caroling_crooner` and `caroling_crooner_classic` in `engine/targets.json`; the genre's own checks in `engine/checks/genre_caroling_crooner.py` with their base entries in `engine/checks/base.d/caroling_crooner.json` and tests in `tools/test_checks_caroling_crooner.py`.

## Granularity: why this is its own genre, and where the case is weak

V2 2.3: a style becomes its own genre "when the research shows a different workflow or different measured targets".

**Against the parent (`caroling`): both tests hold.**
- **Workflow.** The parent skips Groove, gives the bass to Harmony and writes four parts. This record has a rhythm section (a Groove step), a walking or two-feel bass in Parts, a merged Song step, and an orchestra that answers a lead.
- **Measured targets.** `caroling_crooner` has 4 to 6 dB more at 40-100 Hz and 3.5 to 6.5 dB more at 4-10 kHz than `caroling_ref`; the revival records are 3:31 long against the parent's 2:25-3:15; their dynamic complexity is 5.4 against the parent's pop-dynamic 4.0-4.8 for this strand ([reference.md](reference.md) "Catalogue measurements").

**Against `jazz_bigband`: only the workflow test holds, and narrowly.** The step research files "big band / crooner orchestra" as one genre (docs/v2/producer-workflow.md 8), and the measurement agrees on the sound: the modern curve measured here is within 1.5 dB of `jazz_bigband` at every band, the lengths are equal (3:31) and so is the loudness (-12.1 against -11.8 to -12.2). What differs is the arrangement and therefore the order of work: no sax, trumpet and trombone sections trading solis and a shout chorus, but a rhythm section first and strings, pads and fills around one lead (Groove before Parts; [workflow.md](workflow.md) "The weak spot"), plus the seasonal colours, a second strand (`classic`) with its own measured curve, and a quieter default master. A crooner chart for a full big band with a shout chorus is still `jazz_bigband` with strand `xmas`. **This overlap is flagged for the owner**: if the first tracks show the two workflows producing the same record, the genres could share more than a curve.

**Not split further.** The `classic` strand has its own curve (7 to 11 dB less below 100 Hz, 5.5 to 11.5 dB less from 10 kHz up) and length, but the same workflow: it stays a strand. An instrumental target is not split off either: the instrumental set is thin and spread over sixty years.

## What came from where

| Source | What was taken | Where it went |
|---|---|---|
| docs/CAROLING.md and docs/genres/caroling/, strand C "choral pop, crooner" | the strand's description, its seven releases and their measurements, its curve, its master row, the mid-century notes, the mono gap | [reference.md](reference.md) "Carried from the parent genre"; [master.md](master.md); strand `classic` |
| docs/genres/caroling/ (the rest) | the verified carols and the rule for quoting them; voice-mode research for carol words | cited from [melody.md](melody.md) and [performance.md](performance.md), not copied |
| docs/JAZZ.md and docs/genres/jazz_swing_combo/ | the swing feel in numbers, the players' vocabulary, the static guard, the EQ rows of the rhythm section, the control runs' floors (space, variety, comping bounds) | copied into [groove.md](groove.md), [palette.md](palette.md), [parts.md](parts.md), [performance.md](performance.md), [mix.md](mix.md) with their sources; seeded values are marked as such |
| new research, 2026-12-01 | the idiom, the instrumental record, the routine, the orchestra against the lead, the session and mix of a revival record; 40 albums measured | every step config; [reference.md](reference.md) |

**What was not carried from the swing combo:** the head arrangement, improvised solos and every rule about them, the level budget of the control brief, the bebop idiom.

## Instrument roles and the librarian's candidates

`engine/genres/caroling_crooner/pool.json`. The librarian has no row for this genre yet; the candidates below are from its caroling, swing-combo and big-band rows ([docs/v2/instrument-research.md](../../v2/instrument-research.md) section 3). Sampled roles were rated positive by measurement (librarian 2026-12-01, the numbers in each library's `bank.ratings`), with the own synth as fallback; the rest stay own synths, the measured reasons under the pool's `wanted`.

| Role | Pool definition today | Librarian's ranked candidates (wanted) | Note |
|---|---|---|---|
| lead: tenor sax | `synth.sax` (tenor) | `own_synth` > `mtg_solo_sax` > `vcsl` | the working default lead |
| lead: trumpet | `synth.brass` (trumpets, 1 player) | `vsco2ce` > `iowa_mis` > `own_synth` | an orchestral trumpet; no jazz inflections |
| lead: muted trumpet | none (`trumpet.vsco.straight`, `.harmon` exist, unmeasured: no legal reference) | `vsco2ce` > `own_synth` | **the idiom's first choice; missing** |
| lead: vibraphone, violin | `synth.vibraphone`, `synth.violin` | `vcsl` > `iowa_mis` > `own_synth`; `own_synth` for a solo violin | |
| piano | `piano.grand.headroom` (fallback `synth.jazzpiano`; the Salamander rated weak) | `salamander_grand` > `headroom_piano` | |
| archtop guitar | `guitar.archtop.shinyguitar` (fallback `synth.archtop`) | `shinyguitar` > `black_green_guitars` | |
| upright bass | `bass.upright.meatbass.pizz` (fallback `synth.upright`) | `meatbass` > `sneakybass` > `vsco2ce` | `sneakybass` is "a soft layer ... for ballads" |
| drum kit, brushes and sticks | sticks `kit.jazz.virtuosity`; brushes `synth.jazzkit` (Swirly Drums rated weak) | brushes `swirly_drums` > `drskit`; sticks `virtuosity_drums` > `drskit` | the own sweep is synthesized noise: static guard |
| string section | `strings.ensemble.vsco` (fallback `synth.strings`) | `vsco2ce` > `own_synth` | no legato samples; the A/B that matters most here |
| trombones, trumpets | trombones `trombone.vsco.sus` (one solo trombone); trumpets `synth.brass` | `vsco2ce` > `iowa_mis` > `own_synth` | section sounds built from solo samples |
| flute, clarinet | flute `flute.vsco`; clarinet `synth.woodwind` (VSCO clarinet rated weak) | `vsco2ce` > `iowa_mis` | |
| celesta | `synth.celesta` | `own_synth` > `musescore_general` | the own synth is the librarian's first choice |
| glockenspiel | `glockenspiel.vcsl` (fallback `synth.glockenspiel`) | `vcsl` > `vsco2ce` > `own_synth` | |
| chimes (tubular bells) | `chimes.vcsl` (fallback `synth.bell`) | `vcsl` > `freepats_misc` > `vsco2ce` | the own `bell` is an FM approximation |
| sleigh bells | `perc.sleighbells.vcsl` (fallback `synth.sleighbellskit`) | `vcsl` > `vsco2ce` | |
| harp | `harp.vcsl` (fallback `synth.pluck`) | `vcsl` > `vsco2ce` > `etherealwinds_harp` (CC BY 4.0, credit) | rated positive |
| wordless chorus | none (the engine's `choir`, `vox2choir`, or a singer track with `vox: "instrument"`, named directly) | no acceptable third-party choir (MuseScore General's choir rated weak; epic-choir cannot be installed by the bank yet) | **no positive bank definition** |
| room and chamber | the engine's reverb | `aachen_air` > `voxengo_ir` | a mix return; the Aachen rooms (0.24-0.84 s) are bank `ir` definitions, rated weak for this room |

## Lead modes (V2 section 9)

| Mode | What the record is |
|---|---|
| `instrument` (default) | one instrument croons the tune (the tenor saxophone in subtone today; a muted trumpet when the bank has one; vibraphone, violin, piano or the strings on request). The wordless chorus, the celesta and the rest are part of the instrumental sound. The instrumental records of this sound are 2-3 dB darker at 2.5-10 kHz and about 4 dB quieter than the sung ones; the mix and the master allow for that |
| `vocal_ready` | the record without its singer: introduction, pads, the fills between the guide's phrases, the handover, the ending; the guide exported as MIDI in the named voice's range (default a baritone, A2-E4), stems exported. The natural fit: the reference records are sung |
| `voice` (experimental, opt-in) | the sung vocal **replaces** the instrument lead (no `voice_keeps_lead` in the workflow). `hanami-male` (B2-E4) or `hanami` (A3-D5). The instrument that would have led may be the answering voice. [performance.md](performance.md) "Voice mode" |

## Open issues

1. **No track has been made.** Every threshold is unverified here; the hand-tuned ones are marked in each config.
2. **The overlap with `jazz_bigband`** ("Granularity" above): one measured curve under two names, and a workflow that differs in one position.
3. **Groove before Parts** rests on thin evidence ([workflow.md](workflow.md) "The weak spot").
4. **The lead.** The idiom's first-choice lead (a muted, vocal trumpet or cornet) does not exist in the engine or the bank; the tenor saxophone stands in. No blind A/B of leads has been run.
5. **No measurement of a crooner's phrasing** (how far behind the beat, how the return is bent) was found; the placement bands are the jazz soloists', widened by hand.
6. **The swing numbers are jazz drummers'**, carried from docs/JAZZ.md; `bounce` and `waltz` have no measured pattern, and a 3/4 track has never been made in this genre.
7. **The default master level (-14)** is a choice between the sung records (-12.1) and the instrumental ones (-15.8). The owner may want it differently.
8. **PLR, LRA and width** cannot be measured from the catalogue (no true peak, loudness range or stereo data) and are seeded from the swing combo's masters.
9. **The instrumental set is thin** (11 albums, 1956-2015, 125 tracks with data): the "2-3 dB darker" reading is a direction, not a target. Fourteen albums looked up had no usable data, among them the two most often named instrumental models (Kaempfert, Al Hirt).
10. **A mono or period mix** for strand `classic` is done by narrowing pans (the engine has `mono_below` only); the amount is hand-tuned.
11. **Sources read only as search summaries** (not opened): Teachout on arrangers' interludes; Discover Magazine on Bennett's sleigh-bell and swing counts. They support guides and one table row, not thresholds.
12. **Only two carols are verified** for `tune: given` (the parent's open issue 5); copyrighted standards need the owner to supply them.
13. **docs/MASTERING.md "Era targets"** has no rows for the two new targets yet (not edited in this pass).
