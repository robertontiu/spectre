# jazz_swing_combo: Brief

Genre config for [docs/steps/brief.md](../../steps/brief.md). Read that doc whole first; this file holds only what the genre adds. Conventions and evidence labels: [docs/steps/README.md](../../steps/README.md).

## What the genre is, for a brief

Classic swing played straight by a small group, recorded as a modern record: three to five players in one room, a lead that carries the tune, a comping instrument, an upright bass and a drummer on brushes and ride. The time itself is the instrument: the swing ratio changes with the tempo and each player sits at a different place around the beat [R: JAZZ.md, opening].

**Wrong feelings that sit next to it** (use them as candidates for `wrong_feelings`, not as a fixed list):
- lounge wallpaper: polite, no conviction, every note the same weight;
- bebop showing off: too busy, no space [R: prompts/control/fixed-point.md];
- corny: everyone swinging as hard as the ride, the "dotted-eighth bounce" [R: JAZZ.md "Nearest wrong sounds"];
- shuffle or rock: a backbeat on 2 and 4 [R: JAZZ.md].

## Ranges the brief must stay inside

`brief.in_genre_range` reads these. Outside them the brief needs a `deviation` entry (brief.general.R4).

| Field | Range | Source |
|---|---|---|
| `length`, default strand | **3:15-4:30**, aim 3:30-4:15 | catalogue: 14 combo albums 2013-2021, 181 tracks, median 4:03, middle half 3:20-5:15 [R: JAZZ.md, measured]. The records are vocal; an instrumental combo track is assumed to share the range [I] |
| `length`, strand `xmas` | 3:15-4:40 | 6 albums, 83 tracks, median 3:48 [R: JAZZ.md, measured] |
| `length`, strand `classic` | 2:25-3:15 | one album with data (Guaraldi), median 2:58 [R: JAZZ.md, measured; thin] |
| `tempo_proposed`, class `medium` (default) | **quarter = 100-170**, centre 120-160 | catalogue tempo median 123, middle half 106-143 (AcousticBrainz estimates folded to 80-240, unreliable on swing); the swing studies' medium band is 120-160 [R: JAZZ.md]. The 100 and 170 edges are hand-tuned |
| `tempo_proposed`, class `ballad` | 60-90 | [R: JAZZ.md, sourced] |
| `tempo_proposed`, class `up` | 200-300 | "200 and over" [R: JAZZ.md]; Friberg & Sundström measured drummers to about 330; the 300 cap is hand-tuned |
| `meter` | 4/4 | [R: JAZZ.md] |
| `ensemble` | 3-5 instruments: one lead (two for a duet), one comping instrument (two only with a lay-out plan), upright bass, drums | JAZZ.md census and current-practice checklist: "a small group ... at most one horn" [R]; session 021's two-sax duet [R] |

Tempos of 90-100 and 170-200 lie between the classes. Sessions 022 (92) and 023 (96) used them and the producer flagged them as outside the measured bands [R: session 023 journal]. They are allowed with a `deviation` entry that names the class whose swing values the track will use.

## Variants the brief names

The brief's `strand` is one of three values. They change the master only ([master.md](master.md)).

| `strand` | What it is | When |
|---|---|---|
| `null` (default) | a modern recording of the classic idiom (v1 strand A, 2013-2026) | always, unless the prompt asks otherwise (the modern era is the default: ORCHESTRATION.md standing rule 20) |
| `xmas` | a jazz Christmas record (v1 strand C) | the prompt asks for a Christmas record |
| `classic` | the sound of a 1960s record (v1 strand D) | only on request ("sound like 1965") |

Three more choices are not strands. They go into `constraints`, one line each, in these words, so later steps can read them:
- `tempo_class: ballad | medium | up`
- `harmony: functional | modal` (modal is a Harmony variant: [harmony.md](harmony.md))
- `tune: original | given` (a given tune arrives as a parsed file; [melody.md](melody.md))
- optionally `idiom: bebop` (a tempo and repertoire config, not a genre: V2 2.3). It implies `tempo_class: up` unless the prompt says otherwise, a contrafact-style head and a unison head when two horns are cast [B: Wikipedia "Bebop", "Contrafact", via producer-workflow.md 8]. Hard bop adds arranged horn harmonies and blues and gospel grooves [B, same]. No separate targets are measured for it.

## Tempo and the song (a given tune)

Carried from JAZZ.md "Tempo and the song" [R, sourced practice]:
- The tune's own recording sits at quarter = 110-170: keep that tempo and swing it.
- It is a fast 2/4 dance at 180-260: keep the melody's speed and count it in 4/4 at the half note (each 2/4 bar becomes half a 4/4 bar), or slow it to a medium swing at 130-160, which changes the tune's energy.
- It is slow (under 90): a ballad, or a double-time feel with the band at twice the speed under the slow melody.

Which of these fits is the tune's question. The brief proposes; Harmony locks.

## Lead mode in this genre

- `instrument` (default): one instrument takes the role the voice has on the reference records. Sessions 021-027 used the tenor saxophone "in the voice's role" [R: prompts/control/fixed-point.md]. Piano, archtop guitar, trumpet, alto or vibraphone can lead instead.
- `vocal_ready`: the band plays the head arrangement with no lead; the comper's fills sit between the phrases of the guide melody.
- No `voice` mode (removed 2026-12-01 with voice work: Spectre makes instrumentals only): a prompt that asks for a sung jazz lead gets a horn or clarinet in the singer's place.

History: JAZZ.md opened with a flagged conflict between a sung carol cover and ORCHESTRATION.md standing rules 13 and 15. V2 section 9 settles the lead question (instrument by default, voice on request). Rule 13 (no cover of a quoted piece unless the owner supplies it) is unchanged and is covered by brief.general.R8.

## Current practice (2024-2026): a checklist for briefs that ask for the newest sound

Carried from JAZZ.md "Bleeding edge and current practice" [R; sources there]. Each item names the step that realises it.
- Recorded live in one room, edits only between takes, nothing audibly tuned or quantised (Mix, Groove).
- A small group: a guitar trio or a piano trio, at most one horn (Palette).
- The repertoire re-arranged, not modernised: classic swing, bop and ballad idioms, the harmony kept and re-voiced; no hip-hop drums, no trap hat (Harmony, Groove).
- Swing by player: ride about 2.2:1 at medium tempo, the lead about 1.5:1 with downbeats 25-30 ms late, the hi-hat early (Groove, Performance).
- Brushes for the first head, sticks for the solos (Form, Groove).
- Bass in two, then walking (Form, Parts).
- A solo over one chorus with the lead out or changed; optionally trading fours (Form, Performance).
- A tag ending and a held final chord (Form).
- Mastered for dynamics at about -14 LUFS, -1 dBTP, no clipper (Master).
- A natural, close, modern top: brighter and closer than 1960s records, no pop "air" shelf (Mix, Master).

## Rules

- **brief.jazz_swing_combo.R1** [tool] `tempo_proposed` lies in the range of the brief's tempo class and `length` in the range of its strand (table above), or the brief carries a `deviation`. *Check:* `brief.in_genre_range`. *Source:* JAZZ.md "Configuration", catalogue measurements [R]; the class edges are hand-tuned.
- **brief.jazz_swing_combo.R2** [tool] `strand` is `null`, `xmas` or `classic`; `constraints` holds a `tempo_class`, a `harmony` and a `tune` line with one of the listed values each. *Check:* `brief.fields` (the strand), `brief.ensemble` (the constraints lines). *Source:* V2 2.3 (variants, not genres) [R]; the line format is a proposal.
- **brief.jazz_swing_combo.R3** [tool] `ensemble` lists 3 to 5 instruments, with exactly one bass and one drummer. *Check:* `brief.ensemble`. *Source:* JAZZ.md census [R]; the bounds are hand-tuned.
- **brief.jazz_swing_combo.R4** [judge] `strand` is `classic` or `xmas` only if the user's prompt asks for that sound or that repertoire; otherwise it is `null`. *Source:* JAZZ.md "Strands" (D "only on request"); ORCHESTRATION.md standing rule 20 [R].
- **brief.jazz_swing_combo.R5** [judge] For a given tune, the brief says which of the three tempo treatments above it proposes and gives the tune's own tempo as the reason. *Source:* JAZZ.md "Tempo and the song" [R].
- **brief.jazz_swing_combo.R6** [guide] Describe the feeling in terms of time and room: how far behind the beat the lead sits, how hard the drummer plays, how big the room is. Those are the dials this genre has. *Source:* JAZZ.md, opening [R]; [I].
- **brief.jazz_swing_combo.R7** [guide] Name the one thing the band holds back and where it is given (brushes until the solo, the walk until the bridge, the horn's top note until the last chorus). *Source:* JAZZ.md "Form and arrangement"; sessions 022, 027 [R].
- **brief.jazz_swing_combo.R8** [guide] A quieter master (-16 to -18) or a slower tempo than the centre is as idiomatic as the default; propose it when the feeling asks, as a deviation with its reason. *Source:* JAZZ.md "Mastering per strand" [R].

## Rule room

**Fixed 75% / free 25%.** The shared value. Fixed: the ranges, the strand and variant vocabulary, the ensemble bounds. Free: the wording of the feeling, the wrong feelings, the references, and the tempo and key proposals inside the ranges.

## Shared rules, configured

| Rule | This genre's value | Source |
|---|---|---|
| brief.general.R1 | `strand` values: `null`, `xmas`, `classic` | above |
| brief.general.R4 | ranges per tempo class and strand, table above | JAZZ.md [R] |

## Checks needed

| Check id | What it measures | Value here | Threshold source | Rules |
|---|---|---|---|---|
| `brief.in_genre_range` | tempo against the class range; length against the strand range | ballad 60-90, medium 100-170, up 200-300; length 3:15-4:30 (default), 3:15-4:40 (`xmas`), 2:25-3:15 (`classic`); error | measured and sourced; class edges hand-tuned | R1 |
| `brief.fields` | strand value | error | V2 2.3; JAZZ.md | R2 |
| `brief.ensemble` | the three `constraints` lines; ensemble size 3-5 with one bass and one drummer | warn while this genre is the pilot (error once it has read real briefs) | V2 2.3; JAZZ.md | R2, R3 |

## Sources

- [R] docs/JAZZ.md "Configuration", "Strands", "Tempo and the song", "Bleeding edge and current practice", "Catalogue measurements"; prompts/control/fixed-point.md; sessions 022, 023 (journals); docs/v2/producer-workflow.md 8; docs/V2.md 2.3, 9.
