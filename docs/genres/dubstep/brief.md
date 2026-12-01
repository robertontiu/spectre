# Dubstep: Brief (genre config)

Adds to [docs/steps/brief.md](../../steps/brief.md). Evidence: [reference.md](reference.md) "Configuration", "Strands of the modern era", "Catalogue measurements".

## Ranges the brief is checked against

| Field | Genre range | By strand | Source |
|---|---|---|---|
| `tempo_proposed` | **138-150 bpm, felt in half time (69-75)**; default 140 for a deep frame, 145 for a heavy-strand brief | deep / 140: 138-142; riddim: 144-150 (measured middle half), default 145; tearout: 138-150; melodic: 135-150; colour: 140-150; hybrid: about 140; a D&B switch section may go to 170-174 | [R: reference.md "Configuration" (catalogue: median 140 every year 2006-2018, 148 in 2019, 145 in 2020-21; Mixgraph, 10,108 tracks: median 145, middle half 140-150)]; the defaults are hand-tuned inside the measured range |
| `length` | **3:30-4:30, aim 3:50-4:00** (the original mix; no extended-mix habit) | riddim 3:10-4:10 (median 3:39); melodic 3:47-5:09 (median 4:18) | [R: reference.md "Catalogue measurements" (2020-21 median 3:42, middle half 3:15-4:21)] |
| `strand` | one of `deep`, `riddim`, `tearout`, `melodic`, `colour`, `hybrid`, `modern` (no strand named: the producer chooses inside the modern era) | | [R: reference.md "Strands of the modern era"; ORCHESTRATION.md standing rule 20] |
| `key_proposed` | a minor or Phrygian centre whose root gives a sub fundamental of **40-60 Hz** (E1 to B1) | | [R: reference.md "Configuration", Low end (sub guides)]; minor keys [V: SOS "Dubstep basics": "pads and minor keys"]; the note range is arithmetic on 40-60 Hz |
| `lead_mode` | `instrument`: the lead is the mid-bass | see [README.md](README.md) "Lead mode" | [R: reference.md "Configuration", Role of the instrumental] |

Strand master keys in `engine/genres.json` `master_by_strand`: `modern`, `newest`, `riddim` (also tearout, briddim), `melodic` (also colour bass), `deep`, `quiet_section`.

## Rules

- **brief.dubstep.R1** [tool] `strand` is one of the seven values above, and `tempo_proposed` and `length` lie inside that strand's range (or the brief carries a `deviation` entry). *Check:* `brief.fields` (the seven strands); `brief.in_genre_range`, with the strand table (each strand's range in its block in checks.json; `hybrid` 138-142 is hand-tuned from "about 140"). *Source:* [R: reference.md "Configuration", "Catalogue measurements"].
- **brief.dubstep.R2** [tool] `key_proposed` names a root between E1 and B1 for the sub. *Check:* `brief.sub_root_range`. *Source:* sub fundamental 40-60 Hz [R: reference.md "Configuration", Low end]; warn.
- **brief.dubstep.R3** [judge] The brief says what the bass is in this track's story: one voice or two, and what each stands for or does (a call and its answer, one motif that never changes, a voice that is taken away). A brief that names only "heavy bass" fails. *Source:* the bass carries the identity [R: reference.md "The shared core" 3]; the session 017 arc as the worked example [R: reference.md "The strand for this brief"].
- **brief.dubstep.R4** [judge] The brief states the direction of energy across the two drops (drop 2 higher, equal but different, or lower on purpose) and its `wrong_feelings` include at least one of the genre's own neighbours that the feeling could drift into (festival aggression, horror-trailer illustration, boss-fight cliché, sad ambient, shock without feeling, melodic catharsis). *Source:* [R: reference.md "Nearest wrong feelings"; LESSONS.md session 017 (energy falling on purpose carried acceptance)].
- **brief.dubstep.R5** [guide] Choose the strand by the feeling: deep for dread, patience and weight; tearout for struggle; riddim for fixation and cold repetition; melodic for catharsis; colour for brightness with weight. Strands may be combined inside one frame (a deep frame carrying a tearout drop and a riddim drop). *Source:* [R: reference.md "The strand for this brief"] [I as a general rule].
- **brief.dubstep.R6** [guide] A brief that asks for the newest sound reads [reference.md](reference.md) "Bleeding edge (2024-2026)" and names which of its elements it uses. *Source:* PRODUCTION.md section 5, item 10 [R].
- **brief.dubstep.R7** [guide] Propose the key from the sub: pick the root whose fundamental sits where the system and the kick leave room (017 used F♯1, 46 Hz). *Source:* [R: LESSONS.md session 017].

## Rule room

**Fixed 75% / free 25%**, as shared (hand-tuned). Fixed: the strand, the ranges, the bass's role and the energy direction being stated. Free: what they are. First value; derivation of the shared values: [control-run1-analysis.md](../../v2/control-run1-analysis.md).

## Shared rules, configured

| Rule | Value here | Source |
|---|---|---|
| brief.general.R4 | ranges above | measured, reference.md |

## Checks needed

| Check id | What it measures | Default here | Threshold source | Rules |
|---|---|---|---|---|
| `brief.fields` | strand one of the seven | error | reference.md "Strands of the modern era" | R1 |
| `brief.in_genre_range` | tempo and length against the strand table | tempo 138-150 (strand rows above); length 3:30-4:30; error | catalogue and Mixgraph, via reference.md | R1; brief.general.R4 |
| `brief.sub_root_range` (new) | the proposed key's root, placed in octave 1, as a frequency | 40-60 Hz (E1-B1); warn | sub guides via reference.md | R2 |
