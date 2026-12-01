# Ukrainian folk for trap: Palette (genre config)

Adds to [docs/steps/palette.md](../../steps/palette.md). Runs after Melody: the folk material exists, and this step casts the folk instruments and the trap kit around it. Tags: [V] verified, [B] book, [R] sourced or measured, [I] inference, hand-tuned (docs/steps/README.md "Evidence labels"); an id such as S3 names the source in the genre README.

## Layer roles

| Role | What it supplies | Must not | Source |
|---|---|---|---|
| kick, 808 | the low end as one instrument | share 50-60 Hz at one instant | [R S43] |
| snare or clap, hats | the half-time backbeat; the rolls | | [R S44] |
| folk lead (sopilka; skrypka) | the hook: a pipe or fiddle line | be decoration: "folk instruments carry the weight in these mixes" | [R S45] |
| bandura, tsymbaly | rhythm, not ornament: plucked or hammered figures inside the beat | | [R S46] |
| lira (hurdy-gurdy) | the drone, with the buzzing trompette as a rhythm | fill 150-400 Hz | [R S47] |
| trembita | calls on natural harmonics between sections; a signal | play scales (it has only its harmonics) | [R S48] |
| folk percussion (bubon, taraban, resheto) | the troisti muzyky's drum | stomp every quarter | [R S47, S49] |
| a second world for the opposing force, where the brief has one | machine sounds dead on the grid | | [R S49] |

The pool candidates per role (the librarian's ranking) are in [README.md](README.md) "Instrument roles and pool candidates". The EQ map of the trap side is the `hiphop` map in `engine/eqmaps.json` (core roles: kick; 808 or sub or bass; snare or clap; hats; one of keys, lead, pluck, pad, strings, choir) [R]; for the folk instruments no producer or engineer source was found, so their rows above are derived from the instrumentation [I].

## Regions at a glance

The boundaries follow geography and settlement history, not oblast borders: the forest-and-marsh north and the mountains were remote and kept archaic singing; forest-steppe Podillia sits between them with transitional forms; the Middle Dnipro and the left bank border the steppe, were settled later and reshaped the style. Most genres are group songs without instruments, by gender: women sing the spring-summer and wedding cycles, young men the winter rounds (carols, Malanka) and may add a violin doubling the tune [R S1, S26].

| Region | Texture and line | Genres, instruments, tempo |
|---|---|---|
| Polissia (the north: Volyn, Rivne, Zhytomyr, northern Kyiv and Chernihiv; the Desna and Pripyat basins) | drone diaphony; dissonant heterophony at the north border; consonant and ornamental heterophony (range widening southward from a third-fourth to a fifth-sixth); falsetto lines with glissandi over a tonic drone, top line within a 4th-5th; a long pause on the last stressed syllable, the last unstressed one cut; narrow scales, no leading tone | vesnianky (with the "gu" call), Trinity, reaping, wedding, kupalski and petrivky songs; early lyric songs slower and calmer than ritual ones; the oldest layer a cappella; shepherds' pipes (the dudka) |
| Middle Dnipro and Poltava (the Ros and Sula basins) | two-register heterophony with 5-8 singers (in the three-line form a group low line, a solo middle line and the solo upper line doubling the low line an octave up); functional two-part singing, formed here in the 18th century | ceremonial songs in extended (cantus) style "at very slow tempos"; lyric, historical, recruit and chumak (salt-carter) songs |
| Left bank and Slobozhanshchyna (the east) | "street" long songs (protyazhni): the leader sets the pitch, the chorus takes it, an upper line stands out, the second part low to middle; functional two-part singing "most developed" here, sometimes with a solo middle line; Slobozhanshchyna has no distinct style in the sources: treat it as the left bank | frequent metre changes in long songs; the previous line repeated to open the next stanza |
| Steppe south and Cossack song (Dnipropetrovsk, Zaporizhzhia, Kherson, Donetsk) | developed heterophony: the low line by the group, the upper always solo, a unison cadence every stanza; Cossack song: the lead starts, a second enters higher, the group joins in middle and low registers; women take the men's parts with deepened voices when men are absent | sung for pleasure, with no audience; themes of war and comradeship: the texture carries no martial meaning, the march rhythms of later historical songs do |
| Podillia (west-central forest-steppe) | transitional forms between heterophony and monophony; richly ornamented unison in the Dniester basin, each player's figures slightly different under one outline ("monolithic sound"); a current drift: younger singers add a third above the melody | songs "generally long, polyphonic" |
| Carpathians: Hutsuls, Boykos, Lemkos (with Bukovina and Transcarpathia) | monophony: solo songs in parlando rubato, group songs in unison; microtonal descending lines with a glissando at the stanza end; hoekannia calls; the holosinnia lament; the Hutsul mode and pentatonic | the kolomyika (slow and rapid), the faster hutsulka closing a dance; troisti muzyky; trembita, sopilka varieties, drymba, duda, tsymbaly; Lemko tunes in "characteristically swift tempos" based on dance rhythms; Boyko and Bukovina data thin (a Bukovina carol in unison with small third splits) |
| Kobzar and lirnyk stratum (central and eastern Ukraine; a guild, not a region) | dumy: declamatory, non-strophic, lines of 6 to 18 syllables in irregular groups (ustupy), an ornamented cadence at the end of each, up to 300 lines and more; the zaplachka opening | kobza, bandura, lira, the singer accompanying himself; begging songs, psalms, historical and satirical songs; guilds with 3-6 years of apprenticeship, ended in the mid-1930s; the revival recovers oral practice |

## Nearest wrong sounds

a generic "Slavic" mood with no named source; triumphant brass, battle horns and march snares (they glorify what an anti-war brief opposes); a metal-hat or siren world left without its opposite; choir pads in stacked open fifths and fourths as "the village sound" (not the documented texture); a bright, airy top on the folk lead (the measured folk sets carry less air than hip hop) [R S50].

## Stand-ins and gaps

Stand-ins, to be declared when used (rule R5): the pool's own `bandura` and `kobza` are damped plucked models, not instruments with many treble strings plucked with the nails; the `sopilka` plays sopilka and floyara without an overblown register, and there is no telenka; the `duda` is a generic bagpipe; a tom or a goblet-drum model for bubon and djembe; the `violin` for the skrypka (its idiom is the lăutar one) [R S51]. No acceptable third-party samples exist for bandura, kobza, tsymbaly, trembita or lira: they stay on own synthesis or stand-ins. Still missing as instruments: a bandura of its own, a sopilka with its overblown register and the telenka, the buben with jingles, a Hutsul-style bowed fiddle. The librarian ranks third-party candidates for sopilka (a recorder), drymba, bayan, duda and the frame drum [R S52].

## Rules

- **palette.ukrainian.R1** [tool] In the audition loop of the fullest texture, none of the core roles is empty: kick, 808, snare or clap, hats, the folk lead (`lead`), and one folk foundation role (`pluck`, `keys` or a drone as `pad`). In `vocal_ready` mode the folk lead is not required. In an acoustic strand the first four are not required. *Check:* `clarity.role_empty`. *Source:* the `hiphop` EQ map's core roles [R S53]; the two folk roles are this genre's addition [I], from "the folk material is the foundation" [R S39].
- **palette.ukrainian.R2** [tool] Noise-based folk sources stay under the target curve on the phone view: a sopilka's chiff and breath, the lira's buzz, the metal hat (in a tested track its energy sat mostly under 6 kHz). *Check:* `phone.top_end`. *Source:* [R S54].
- **palette.ukrainian.R3** [tool] Below 150 Hz only the kick and the 808 carry energy; drones, the folk bass register of plucked instruments and folk drums are at least 12 dB down there. *Check:* `clarity.low_end_owner`. *Source:* palette.general.R5 [R]; [R S55, S56]; 12 dB is the shared hand-tuned value.
- **palette.ukrainian.R4** [judge] The folk instruments hold the lead and at least one foundation role (the afterbeat or rhythm figure, the drone, the hook's answer) in the core loop: the palette's role list shows it. A palette in which every folk instrument is cast as `texture` or as a fill fails. *Source:* [R S18, S14].
- **palette.ukrainian.R5** [judge] Every stand-in is declared: where a pool instrument plays a folk instrument it is not, the ledger names both and says what the stand-in cannot do. *Source:* [R S48, S57, S58].
- **palette.ukrainian.R6** [guide] Articulation with the instrument: the sopilka bright and chiffy; the bandura as a rhythm instrument; the trembita only on its natural harmonics. Give each side of a two-force brief its own sound world. *Source:* [R S48, S49].
- **palette.ukrainian.R7** [guide] Village and archive voices are evoked, not sampled: field and archive recordings are not instruments of the pool. (Under V2 8.2 third-party *instrument* libraries are allowed; recordings of people and performances are not: palette.general.R1 and brief.general.R8.) *Source:* [R S59, S60].
- **palette.ukrainian.R8** [guide] Generic synths cannot fake the signature instruments. If the pool's entry for one is weak, say so in the ledger and queue the librarian; do not cover it with reverb. *Source:* [R S14].

## Rule room

**Fixed 75% / free 25%**, as shared (inferred). Fixed: the core roles, the low-end owner, noise under the curve, the folk instruments in a foundation role, declared stand-ins. Free: which instruments, which articulations, how many layers, the whole sound of the trap kit.

## Shared rules, configured

| Shared rule | Value in this genre | Source |
|---|---|---|
| palette.general.R3 | core roles: kick, 808 (or sub), snare or clap, hats, lead, one of pluck, keys, pad | [R S61]; folk roles [I] |
| palette.general.R5 | sub line 150 Hz; low-end roles `kick`, `808`, `sub` | shared default; [R S43] |
| palette.general.R6 | applies to the folk lead; no folk lead is brightened to pass it: the folk sets measure darker on top than hip hop, and the lead's energy belongs at 1-5 kHz | [R S62] |

## Checks needed

| Check id | What it measures | Threshold in this genre | Threshold source | Rules |
|---|---|---|---|---|
| `clarity.role_empty` | a core role with no source in the fullest loop | core roles as above; error | [R S63]; folk roles [I] | R1 |
| `phone.top_end` | existing `listen --phone`: top end and hiss per section against the target curve | existing thresholds | [R S64] | R2 |
| `clarity.low_end_owner` | energy below 150 Hz of stems whose role is not a low-end role | at least 12 dB down; warn | hand-tuned (shared) | R3 |

