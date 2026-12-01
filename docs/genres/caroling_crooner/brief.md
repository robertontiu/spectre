# caroling_crooner: Brief

Genre config for [docs/steps/brief.md](../../steps/brief.md). Read that doc whole first; this file holds only what the genre adds. Conventions and evidence labels: [docs/steps/README.md](../../steps/README.md).

## What the genre is, for a brief

The crooner Christmas record: one warm, close lead in front of a quiet rhythm section (piano or guitar, upright bass, drums on brushes), with an orchestra laid over it (strings, sometimes brass or woodwinds, a wordless chorus) and the season's colours on top (celesta, glockenspiel, chimes, sleigh bells). The songs are Christmas standards in the Tin Pan Alley idiom, or carols arranged that way. On the reference records the lead is a singer: "a smooth, intimate style" that the microphone made possible [V: Wikipedia "Crooner"]. **In Spectre's default mode an instrument takes the singer's place** (V2 section 9), as it did on the instrumental Christmas albums of the same sound ([palette.md](palette.md) "The lead instrument").

The feeling is nostalgia, stated plainly in the sources: "it's not just the lyrics of Christmas songs that are nostalgic, but the music itself" [V: Mental Floss]; and its shadow: "Sometimes the music's idealised qualities can even instil melancholy" [V: Hodgers, Trinity College Dublin].

**Wrong feelings that sit next to it** (candidates for `wrong_feelings`, not a fixed list):
- musical wallpaper: strings and chorus laid on thick, nothing said (a reviewer's phrase for a mood-music Christmas record) [V: hipchristmas.com];
- the shouting big band: brass that overpowers the lead [V: Marty Paich];
- the church carol: an organ, a cathedral, four-part harmony with no rhythm section (that is `caroling`) [R];
- the jazz combo blowing: solos, a head arrangement, a room (that is `jazz_swing_combo`, strand `xmas`) [R];
- the pop Christmas single: a backbeat, a wall of sound, a drum machine [I];
- forced jollity: sleigh bells and bounce on a song that wanted to be wistful [I].

## Ranges the brief must stay inside

`brief.in_genre_range` reads these. Outside them the brief needs a `deviation` entry (brief.general.R4).

| Field | Range | Source |
|---|---|---|
| `length`, default strand | **2:45-4:15**, aim 3:00-4:00 | catalogue: 15 revival albums of 1992-2020, 202 tracks, median **3:31**, middle half 3:00-4:02; the instrumental records of the same sound 3:21 (2:48-4:04) [R: reference.md "Catalogue measurements"] |
| `length`, strand `classic` | **2:10-3:15**, aim 2:25-3:10 | 14 albums recorded 1942-1968, 179 tracks, median **2:46**, middle half 2:22-3:09 [R: same] |
| `tempo_proposed`, feel `ballad` | quarter = 60-90 | the jazz research's ballad band [R: docs/JAZZ.md]; about a third of the catalogue's tracks fold under 90 [R: reference.md] |
| `tempo_proposed`, feel `swing` | 100-150 | catalogue tempo median 104-106 with the estimates folded into 70-140, middle half 83-124 (Essentia's estimate, unreliable on swing) [R: reference.md]; the medium band of the swing studies is 120-160 [R: docs/JAZZ.md]. The edges are hand-tuned |
| `tempo_proposed`, feel `bounce` | 110-170 | hand-tuned (no pattern measured) |
| `tempo_proposed`, feel `waltz` | 80-140, `metre` 3/4 | hand-tuned |
| `metre` | 4/4; 3/4 with feel `waltz` | [groove.md](groove.md) |
| `ensemble` | the four layers of [palette.md](palette.md): a lead, a rhythm section, at least one orchestral family, one to three seasonal colours | Wikipedia "The Christmas Song"; Sound On Sound [V] |

Christmas songs share "a major key, an accessible pitch range and a moderate tempo" [V: Hodgers]: the brief proposes a major key unless the prompt or the carol says otherwise.

## Variants the brief names

`strand` is one of two values. It changes the length range, the master and the mix's width ([master.md](master.md), [mix.md](mix.md)); the workflow is the same.

| `strand` | What it is | When |
|---|---|---|
| `null` (default) | a modern recording of the idiom: the revival's sound (1992 to today), full low end, an open top, recorded close | always, unless the prompt asks otherwise (no era named means the modern era: ORCHESTRATION.md standing rule 20) |
| `classic` | the mid-century record as it is heard today: short, a lean low end, a rolled-off top, narrow or mono | only on request ("like a 1957 record") |

Three more choices go into `constraints`, one line each, in these words:
- `feel: ballad | swing | bounce | waltz` ([groove.md](groove.md))
- `tune: original | given | quote` ([melody.md](melody.md))
- optionally `voice: baritone | female` in `vocal_ready` and `voice` mode (the guide's or the singer's range)

## Lead mode in this genre

- `instrument` (default): one instrument croons the tune. The palette chooses it ([palette.md](palette.md)); a prompt that names an instrument ("a muted trumpet", "vibes") is a constraint.
- `vocal_ready`: the record without its singer: the introduction, the pads, the fills between the guide's phrases, the handover, the ending; the guide exported in the named voice's range. The natural fit of this genre, since its reference records are sung.
- `voice`: only when the prompt asks Spectre to sing words (V2 section 9). The sung vocal replaces the instrument lead. [performance.md](performance.md) "Voice mode".
- A wordless chorus ("oohs", "aahs") is an instrument and needs no mode.

## Rules

- **brief.caroling_crooner.R1** [tool] `tempo_proposed` lies in the range of one of the feel classes and `length` in the range of the brief's strand (table above), or the brief carries a `deviation`. *Check:* `brief.in_genre_range`. *Source:* catalogue measurements [R: reference.md]; docs/JAZZ.md [R]; the class edges are hand-tuned.
- **brief.caroling_crooner.R2** [tool] `strand` is `null` or `classic`, and a stated `metre` is 4/4 or 3/4. *Check:* `brief.fields`. *Source:* the two measured strands [R: reference.md]; [groove.md](groove.md).
- **brief.caroling_crooner.R3** [judge] The variants are stated and warranted: `strand` is `classic` only if the user's prompt asks for an older or mid-century sound; `constraints` holds a `feel` line and a `tune` line with one of the listed values each; and `tempo_proposed` lies in the class the `feel` line names. *Source:* ORCHESTRATION.md standing rule 20 [R]; [groove.md](groove.md), [melody.md](melody.md); the line format is a proposal.
- **brief.caroling_crooner.R4** [judge] A `tune: given` or `tune: quote` brief names the tune and where it comes from: a carol verified in the repository, or a file the owner supplied. A copyrighted standard is not named as the tune unless the owner supplied it. *Source:* ORCHESTRATION.md standing rule 13; docs/genres/caroling/reference/carols.md [R].
- **brief.caroling_crooner.R5** [guide] Describe the feeling in terms of closeness and time: how near the lead is, how slow the song lets itself be, how much of the orchestra is allowed in. Those are the dials this genre has. *Source:* Wikipedia "Crooner" [V]; [I].
- **brief.caroling_crooner.R6** [guide] Say which shadow the warmth carries (absence, distance, the year ending). The sources agree that the idiom's sweetness works because of it. *Source:* Hodgers [V].
- **brief.caroling_crooner.R7** [guide] Name the one thing held back and where it is given: the full strings until the return, the swing until the second statement, the sleigh bells until the last eight bars. *Source:* [form.md](form.md); docs/LESSONS.md [R].

## Rule room

**Fixed 75% / free 25%.** The shared value. Fixed: the ranges, the strand and feel vocabulary, the four layers. Free: the wording of the feeling, the wrong feelings, the references, and the tempo and key proposals inside the ranges.

## Shared rules, configured

| Rule | This genre's value | Source |
|---|---|---|
| brief.general.R1 | `strand` values: `null`, `classic` | above |
| brief.general.R4 | ranges per feel class and strand, table above | reference.md [R] |
| brief.general.R8 | a reference to a named recording is rewritten as qualities; "a carol the owner supplied" is the one named thing a brief may hold | ORCHESTRATION.md standing rule 13 [R] |

## Checks needed

| Check id | What it measures | Value here | Threshold source | Rules |
|---|---|---|---|---|
| `brief.in_genre_range` | tempo against the feel classes; length against the strand range | 60-90, 100-150, 110-170, 80-140; length 2:45-4:15 (default), 2:10-3:15 (`classic`); error | measured lengths; class edges hand-tuned | R1 |
| `brief.fields` | every field; the strand value; the metre | `null` or `classic`; 4/4 or 3/4; error | reference.md | R2 |

## Sources

- [V] Wikipedia, "Crooner", "The Christmas Song"; Mental Floss; J. Hodgers, Trinity College Dublin; hipchristmas.com; "Marty Paich: Arranging for Vocalists"; Sound On Sound (URLs and dates in [reference.md](reference.md) "Sources").
- [R] reference.md "Catalogue measurements"; docs/JAZZ.md "Configuration"; docs/ORCHESTRATION.md standing rules 13, 20; docs/genres/caroling/; docs/V2.md section 9.
