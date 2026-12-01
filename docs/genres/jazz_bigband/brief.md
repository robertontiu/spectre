# jazz_bigband: Brief

Genre config for [docs/steps/brief.md](../../steps/brief.md). Read that doc whole first. Conventions: [docs/steps/README.md](../../steps/README.md).

## What the genre is, for a brief

A written chart for a big band or a crooner's studio orchestra: sax, trumpet and trombone sections over a rhythm section, a tune stated by a lead (a featured horn, or the sections themselves), backgrounds behind short solos, and a shout chorus as the high point. The v1 reference records are singers in front of such bands (2011-2017) [R: JAZZ.md strand B]. In Spectre's default lead mode an instrument or the sections carry the tune.

**Wrong feelings next to it:** a wall of brass with no dynamics; a small combo with horn pads (the sections never take the tune); a marching or concert band (no swing in the sections); a pop track with a horn sample; lounge backing for a singer who is not there.

**The arranger's first questions** (Mossman's first step, turned into brief content) [V: Mossman]: what is the chart for and what mood must it leave; who is featured; where is the high point; how does it end (big, quiet, a vamp).

## Ranges

| Field | Range | Source |
|---|---|---|
| `length`, default | **3:00-3:45** | 5 albums, 67 tracks: median 3:31, middle half 2:59-4:05 [R: JAZZ.md, measured] |
| `length`, strand `xmas` | 3:15-4:40 | 6 albums, 83 tracks, median 3:48 [R: JAZZ.md, measured; the set mixes big-band and combo records] |
| `tempo_proposed`, class `medium` (default) | quarter = 100-170, centre 110-140 | catalogue tempo median 123, middle half 111-136 (folded estimates, unreliable on swing) [R: JAZZ.md]; class edges hand-tuned |
| `tempo_proposed`, class `ballad` | 60-90 | [R: JAZZ.md] |
| `tempo_proposed`, class `up` | 200-300 | [R: JAZZ.md]; the cap is hand-tuned |
| `meter` | 4/4 | [R: JAZZ.md] |
| `ensemble` | 10-18 players in four sections: saxes, trumpets, trombones, rhythm; optionally strings | "10 or more musicians with four sections" [V: Wikipedia "Big band"]; "4-5 saxes, 4 trumpets, 4 trombones, rhythm section, sometimes strings" [R: JAZZ.md strand B] |

Minor keys are rare in the measured set (17% of tracks, against 36% in the combo set) [R: JAZZ.md, measured].

`strand` is `null` (default: the modern big-band or crooner record) or `xmas`. In `constraints`, one line each: `tempo_class: ballad | medium | up`; `tune: original | given`; `feature: <instrument> | sections` (who carries the tune).

**Tempo and a given tune** [R: JAZZ.md "Tempo and the song"]: a tune at quarter = 110-170 keeps its tempo and is swung; a fast 2/4 dance at 180-260 is counted in 4/4 at the half note or slowed to medium swing at 130-160; a slow tune (under 90) is a ballad, or a double-time feel under the slow melody.

## Lead mode

- `instrument` (default): a featured horn carries the tune with the band behind it, or the sections carry it in turn (`feature: sections`).
- `vocal_ready`: the crooner chart as it is written for a singer: the band plays introductions, fills between the vocal phrases, backgrounds and the shout; no lead sounds.
- No `voice` mode (removed 2026-12-01 with voice work: Spectre makes instrumentals only): a prompt that asks for a sung jazz lead gets the featured horn in the singer's place.

## Rules

- **brief.jazz_bigband.R1** [tool] `tempo_proposed` lies in the range of the brief's tempo class and `length` in the range of its strand, or the brief carries a `deviation`. *Check:* `brief.in_genre_range`. *Source:* JAZZ.md catalogue measurements [R]; class edges hand-tuned.
- **brief.jazz_bigband.R2** [tool] `strand` is `null` or `xmas`; `constraints` holds a `tempo_class`, a `tune` and a `feature` line; `ensemble` names a sax, a trumpet and a trombone section and a rhythm section, 10 to 18 players in all. *Check:* `brief.fields` (the strand), `brief.ensemble` (the constraints lines, the sections, the size). *Source:* Wikipedia "Big band" [V]; JAZZ.md strand B [R]; the bounds are hand-tuned.
- **brief.jazz_bigband.R3** [judge] The brief says what the chart is for and where its high point is meant to be (a shout chorus, a last chorus, an ending), in one line each. *Source:* Mossman, steps 1 and 2 [V].
- **brief.jazz_bigband.R4** [judge] `strand` is `xmas` only if the prompt asks for a Christmas record or repertoire. *Source:* JAZZ.md "Strands" [R].
- **brief.jazz_bigband.R5** [guide] Write a mission statement for the chart, as an arranger does: one sentence that names the feature, the mood and the surprise. *Source:* Mossman, step 2 [V].
- **brief.jazz_bigband.R6** [guide] Name the chart's "thing": one catchy bass line, counter-melody or accompaniment figure that gives it identity. *Source:* Mossman, step 4 [V].
- **brief.jazz_bigband.R7** [guide] A quieter, more dynamic record (-16, like *Nat King Cole & Me*) is as much in the measured set as a pop-loud one (-9); propose a level only when the feeling asks for it. *Source:* JAZZ.md album table [R].

## Rule room

**Fixed 75% / free 25%.** The shared value. Fixed: ranges, strands, the ensemble's four sections. Free: the wording, the mission, the tempo and key proposals.

## Shared rules, configured

| Rule | This genre's value | Source |
|---|---|---|
| brief.general.R1 | `strand` values `null`, `xmas` | above |
| brief.general.R4 | the ranges above | JAZZ.md [R] |

## Checks needed

| Check id | What it measures | Value here | Threshold source | Rules |
|---|---|---|---|---|
| `brief.in_genre_range` | tempo by class; length by strand | ballad 60-90, medium 100-170, up 200-300; 3:00-3:45 (default), 3:15-4:40 (`xmas`); error | measured; edges hand-tuned | R1 |
| `brief.fields` | strand | error | Wikipedia [V]; JAZZ.md | R2 |
| `brief.ensemble` | the three `constraints` lines; the four sections; 10-18 players | error | Wikipedia [V]; JAZZ.md | R2 |

## Sources

- [V] Mossman, "Arranging for Big Band 1-2-3"; Wikipedia "Big band" (URLs in [workflow.md](workflow.md)).
- [R] docs/JAZZ.md "Configuration", "Strands", "Tempo and the song", "Catalogue measurements"; docs/V2.md 9.
