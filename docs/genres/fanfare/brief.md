# Fanfare: Brief (genre config)

Adds to [docs/steps/brief.md](../../steps/brief.md). Background: [reference.md](reference.md) sections 1-3; the order of steps: [workflow.md](workflow.md).

## What a fanfare brief settles

A village brass band agrees on two things before it plays: "the dance style (Hora, Manea, Sirba, Batuta, etc.), and the starting tonality" [V: TOL p. 57]. The brief settles the same two, and what the music is for.

| Field | Values | Source |
|---|---|---|
| `dance` (in `constraints` or `proposed`) | `hora`, `sarba`, `batuta`, `manea`, `march` (a guest's march), or `tune` (a borrowed tune played the band's way) | [V: TOL pp. 56-57; SL31; FCW] |
| function | a wedding dance, a guest's march, a funeral or farewell march, a concert piece | [V: TOL p. 56; SL31; NG] |
| `tempo_proposed` | quarter = **100-200** in 2/4 (one pattern bar = two bars of 2/4) | **hand-tuned**: the tempo estimates of the records cluster at 100-120 and 140-180 and are prone to half-time readings; listings claim "up to 200 beats per minute" [reference.md section 4, finding 7; V: A38] |
| `length` | **2:00-4:00**, aim near 3:00 | measured: median 3:00, middle half 2:12-3:54, 90 album tracks [R: reference.md section 4] |
| key (a proposal) | a flat concert key: G minor, F major, D minor, B♭ major, F minor | measured key estimates, 77 tracks [R: reference.md section 4, finding 6]; players name keys in concert pitch [V: TOL p. 86] |
| `strand` | `null`. The genre has one strand and one master target | [master.md](master.md) |
| `lead_mode` | `instrument` unless the prompt asks otherwise ([workflow.md](workflow.md) "Lead modes") | V2 9 [R] |

**Tempo by dance.** No source read gives a measured tempo per dance. As starting points only (hand-tuned, from the two clusters of the estimates [I]): a hora or a manea in the lower half of the range, a sârba or a bătută in the upper half. The sârba's melody runs in triplets over the duple beat [R: docs/genres/romanian/reference.md].

**The band's size** is a brief decision when the prompt says anything about it: the records use 12-13 players, a village party eight [V: FCW; SL31; TOL p. 72]. Palette may not cast fewer than six instruments (palette.fanfare.R1).

## Nearest wrong feelings (for `wrong_feelings`)

Sourced where marked; the rest are this doc's inference from what the sources set the music against [I]:
- **A military or concert march played straight**: the bands come from military brass [V: OSU] but play dances "fiery" and fast [V: SL31]. A stiff, even march is the nearest wrong feeling for everything but a guest's march.
- **Serbian trubači and the čoček**: another brass tradition with its own rhythm; the joc genre lists "a fanfare (trumpets, tuba, Kočani-style čoček), 'Balkan party' clichés" as a wrong sound of its own [R: docs/genres/joc_tiganesc/reference/tradition.md]. A fanfare brief that asks for čoček is a different genre.
- **Manele with a keyboard and a drum machine**: the sound that replaced these bands [V: TOL p. 8].
- **A New Orleans second line, ska or circus brass**: swung or backbeat brass. The fanfare's beat is a straight duple pulse [V: TOL pp. 71-72].

## Rules

- **brief.fanfare.R1** [tool] `tempo_proposed` lies in 100-200 and `length` in 2:00-4:00, or the brief carries a `deviation` naming the field and the reason. *Check:* `brief.in_genre_range`. *Source:* reference.md section 4 (length measured; tempo range hand-tuned).
- **brief.fanfare.R2** [judge] The brief names the dance type (hora, sârba, bătută, manea, march, or a borrowed tune) and what the music is for. *Source:* "all it takes is indicating the dance style ... and the starting tonality" [V: TOL p. 57]; repertories by occasion [V: TOL p. 56].
- **brief.fanfare.R3** [guide] Propose a flat concert key and say which horn it is chosen for. *Source:* measured key estimates [R: reference.md]; hand-tuned as a preference.
- **brief.fanfare.R4** [guide] A prompt that asks for a drum kit, an electric bass, a keyboard, violins or an 808 under the brass is asking for another genre (the amplified urban band measures 3.5-8 dB brighter above 5 kHz and 2.3 dB louder): name the conflict under brief.general.R9 and say which side the brief follows. *Source:* reference.md section 4, finding 2 [R].
- **brief.fanfare.R5** [guide] Write the feeling as the occasion would have it: who is dancing, at what hour of the wedding, or whom the march greets. *Source:* [V: SL31; TOL p. 56].
- **brief.fanfare.R6** [guide] A borrowed tune (a film theme, a pop song) is in the idiom: the bands "borrow freely" from radio, film and neighbouring styles. Treat it as a given melody (melody.general.R7) played with the band's articulation and ornaments. *Source:* [V: TOL p. 56; FCW].

## Rule room

**Fixed 75% / free 25%.** The shared value. Fixed: the ranges, the dance type, the function, the single strand. Free: the feeling, the key, the band's size inside the bounds, the dance's character.

## Shared rules, configured

| Rule | Value here | Source |
|---|---|---|
| brief.general.R1 | `strand` is `null` | one measured target |
| brief.general.R4 | tempo 100-200; length 2:00-4:00 | above |
| brief.general.R9 | conflicts to name: instruments outside the band; a čoček or manele brief; a tempo outside the range | R4 of this file |

## Ledger block, additions

- **Decisions:** the dance type; the function; the proposed key and the horn it suits; the band's size.
- **Open items:** anything in the prompt that pulls towards a neighbouring genre.

## Checks needed

| Check id | What it measures | Value here | Threshold source | Rules |
|---|---|---|---|---|
| `brief.in_genre_range` | proposed tempo and length against the genre's ranges | tempo 100-200; length 2:00-4:00; error | length measured; tempo hand-tuned | R1; brief.general.R4 |
| `brief.fields`, `ledger.tempo_key_lock` | as shared | shared | shared | brief.general |

## Sources

[V] TOL, FCW, SL31, NG, A38, OSU; [R] reference.md section 4; docs/genres/romanian/reference.md; docs/genres/joc_tiganesc/reference/tradition.md.
