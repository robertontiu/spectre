# Joc țigănesc: Brief (genre config)

Adds to [docs/steps/brief.md](../../steps/brief.md).

## What the brief decides here

- **The dance and its function.** A joc is music for a room that dances: who dances, at which moment of the wedding, what the room does by the end. Function comes first [R S1].
- **The tempo plan.** Whether there is a slow opening (*rar*), where the dance starts and where it ends. The tempo rises round by round.
- **The sound world** (`strand`): the dry acoustic taraf, or another scene.
- **The ensemble.**

## Strands (engine/genres.json `joc.master_by_strand`)

| `strand` | What it is | Status |
|---|---|---|
| `taraf` (default; `null` means this) | Muntenia: the acoustic string taraf and the southern wedding; violin, guitar or cobza chops, bass, tobă; the dry ("rece") sound | the cell this genre was researched in |
| `wedding_band` | today's amplified wedding band: accordion or clarinet may lead, synthesizer, a long plate reverb | master target is a proxy (no wedding recordings measured) |
| (`fanfare`) | a Moldavian brass fanfare | **not a strand here since 2026-12-01**: the genre `fanfare`. `--genre joc --strand fanfare` stays as a v1 alias that masters as that genre |
| (`transylvania_strings`) | the Transylvanian string band | **not a strand here since 2026-12-01**: the genre `transylvania_strings`. `--genre joc --strand transylvania_strings` stays as a v1 alias that masters as that genre |
| `manele`, `fusion` | manele-flavoured or fusion joc | measured as `ro_fusion`; with a dominant 808 the host genre is hip hop |
| `acoustic_unmeasured`, `urban_period` | other acoustic regions; period colour | no data |

## What a joc țigănesc is

- **The term.** *Joc* is a dance (and a dance tune); *țigănesc* means Romani. Archives use it as a label for Romani dance tunes (a 1972 Transylvanian field recording so titled is played by two violins, a viola and a double bass). In Muntenia the "Dans Țigănesc" is a slow part in 6/8, then a fast part in 2/4, danced solo or in a loose circle: the steps fixed, the arms free, "hands held freely above shoulder height, with fingers snapping", with clapping, thigh slapping, small "chugging hops" and a slow turn with the torso bent forward. Neighbours: the medium and fast *hora lăutărească* (*hora țigănească*) and the *manea*. No source gives a fixed definition: treat it as a performers' label for a Romani dance tune, fast, in 2/4, in minor with augmented seconds, led by the violin [R S2].
- **Who plays it.** Lăutari: professional Romani musicians of weddings, christenings and funerals. The violin is the central instrument; the accordion became key in the 20th century; the cimbalom partly replaced the cobza. They play "by ear, without notation" and improvise: "they play according to banknotes!" [R S2].
- **Listen for** (context, never material): Taraf de Haïdouks (Clejani; violinist Nicolae Neacșu), Grigoraș Dinicu, Alexandru Cercel, Constantin Lupu (the Moldavian glissando style), Fănică Luca (nai). Fanfare Ciocărlia and Fanfara Zece Prăjini are the brass side of the same world, not this sound [R S2].
- **The wedding** (*nunta*), from a documented three-day Romani village wedding: on Saturday evening the groom is shaved to the "Bridegroom's Song"; on Sunday, processions with the lăutari, the "Bride's Hora" and the "Hora of the Fir Tree", the gift ceremony (*dar*) with the ritual wedding dance (*nunească*), then the banquet (*masa mare*), with manele and lăutar horas, music "virtually non-stop" and dancing until about 4 a.m.; near dawn the bride's veil is removed and the *hora mare* is danced; at dawn the guests escort the godparents home, still with music. "You can't have a wedding without muzica lăutărească". The hora, the closed circle, is the dance of community [R S3].

**Nearest wrong feelings** (brief.joc_tiganesc.R4) [R S4]:

| Wrong feeling | What it sounds like | Why not |
|---|---|---|
| the tourist "gypsy" cliché | a csárdás-style showpiece, famous showpieces quoted, wailing vibrato on everything, a sobbing violin, a sudden presto for effect | the real thing is a dance for a room, with steady time and a purpose |
| the kitsch wedding band | a synth keyboard sheen, a drum machine, reverb on everything, a cheerful major-key bounce | the default asks for dry acoustic instruments and real minor-mode tension |
| the mournful doina | free rhythm, a lament, a slow opening that never leaves | the slow part, if any, is a door, not the room |
| chaos | everything fast and ornamented at once | the bass and the afterbeat never waver; the violin's freedom is heard against them |
| generic Balkan brass | trumpets, tuba, Kočani-style čoček, "Balkan party" clichés | this is a string band with a guitar and percussion |
| a battle or a stampede | a pounding four-on-the-floor or a march | the 2/4 lifts and turns (the dancers hop and turn); it does not march |

**Off the default cell.** The default is one cell of the Romanian map: Muntenia (the Clejani taraf and the southern wedding), from the village taraf to today's wedding band. Its violin idiom, 2/4 afterbeat, augmented-second modes, preludes and accelerating rounds are the southern lăutar dialect ("abundant melismatic writing", "chromatic modes with an augmented second", "high virtuosity") [R S5]. A brief that names another region or scene changes these:

| Element | Default (Muntenia, taraf or wedding) | Moves to |
|---|---|---|
| "Joc țigănesc" itself | a fast 2/4 Romani dance, a slow *rar* part in 6/8 first | **Transylvanian Plain:** *țigănește* is the **slow csárdás** of a string trio (violin, three-string contră, double bass); this genre's tempo does not apply |
| Accompaniment | guitar or cobza chops on the afterbeat; țambal rhythmic | **Transylvania:** bowed contră triads, two chords per bow stroke ("românesc") or the off-beats only ("nemțesc"); **Maramureș:** strummed zongoră with dobă; **Banat:** țambal arpeggios |
| Percussion | tobă, snare, claps | **Transylvanian string band:** none; **Moldavian fanfare:** big drum with cymbal, or the "jaz" kit |
| Lead | violin | **Moldavia:** violin with țambal, or the fanfare's trumpet, clarinet and saxophone; **Banat, south Transylvania:** taragot and saxophone; **Muntenia today:** clarinet or accordion often lead |
| Metre | 2/4 | **Dobrogea and the Danube plain:** geampara 7/16, cadâneasca 9/16; **Banat:** brâu in 7/8; **south Transylvania:** învârtita in 10/16 |
| Shouts | strigături and comandă | **Banat:** none; **Maramureș:** shouted couplets as a second, deliberately discordant rhythmic layer |
| Sound | the dry ("rece") acoustic taraf | **today's wedding band:** amplified, synthesizer, a long plate reverb; **manele:** synth-led, one singer (here the lead stays an instrument) |

## Shared rules, configured

| Rule | Value here | Source |
|---|---|---|
| brief.general.R4, `tempo_proposed` | the dance: quarter = 110-140 in 2/4 (the bar passes 55-70 times a minute). A slow opening or a listening section may sit far lower and is entered as a `deviation` with its role | the reference score's ladder ends at 110; [R S6, S7] |
| brief.general.R4, `length` | 3:00-5:00 (typically 3:30-4:30) | seven Taraf de Haïdouks recordings run 2:51, 3:19, 4:34, 5:21, 6:08, 6:09 and 7:14 (a medley), median 5:21, single dance tunes at the short end; 3:00-5:00 is that single-dance end; no wider dataset [R S8] |
| brief.general.R1, `strand` | one of the table above | [R S9] |
| brief.general.R8 | no existing dance tune is material: not the reference score's melody, not a showpiece | [R S10, S11] |

## Rules

- **brief.joc_tiganesc.R1** [tool] The brief has a `tempo_plan`: `opening` (`none`, or a slow tempo with its metre), `dance_start` and `dance_end`, with `dance_end` at or above `dance_start` and both inside 110-140 (or covered by a `deviation`). *Check:* `brief.fields`, `brief.in_genre_range`. *Source:* [R S12, S13, S14].
- **brief.joc_tiganesc.R2** [judge] The brief says what the dance is for: who dances and at which moment (of the wedding or another occasion), in one or two lines, and the feeling is stated as something that happens in that room. A brief that describes only a mood, with no dancers and no occasion, fails. *Source:* [R S1]; the wedding as the subject's context [R S3].
- **brief.joc_tiganesc.R3** [judge] A number or word in the prompt that contradicts the genre's ranges or has no established meaning is read, not obeyed or dropped: the brief states the reading and marks it as an interpretation. Known cases: a tempo of 50 (a practice tempo or a slow-dance door, not the dance); "rece" (no established musical term; read as dry, close, unprocessed acoustic sound). *Source:* [R S13, S15]
- **brief.joc_tiganesc.R4** [guide] Take `wrong_feelings` from the genre's six neighbours: the tourist "gypsy" cliché, the kitsch wedding band, the mournful doina, chaos, generic Balkan brass, a battle or a stampede. *Source:* [R S4].
- **brief.joc_tiganesc.R5** [guide] The peak of the night is the band and the room lifting each other: faster rounds, the violin taking more risks, guests shouting and clapping. Let the climb be the dramaturgy. *Source:* [R S3, S13].
- **brief.joc_tiganesc.R6** [guide] A subject can live inside the violin: two motifs that reach one note from opposite sides, kept apart, traded, then fused in double stops. *Source:* [R S16].
- **brief.joc_tiganesc.R7** [guide] Name the region if the prompt names one; a region or scene other than Muntenia changes the accompaniment, the percussion, the lead and sometimes the metre. *Source:* [R S5].

## Rule room

**Fixed 75% / free 25%**, as shared (hand-tuned). Fixed: the tempo plan (an opening or none, a dance that starts and ends inside 110-140 and does not slow), what the dance is for, a stated reading of a number or word that contradicts the ranges. Free: the feeling, the occasion and the room, the sound world, whether there is a slow opening.

## Checks needed

| Check id | What it measures | Default here | Threshold source | Rules |
|---|---|---|---|---|
| `brief.fields` | adds `tempo_plan` with its three fields; `strand` from the genre's list | error | this config | R1 |
| `brief.in_genre_range` | `dance_start` and `dance_end` in 110-140, non-decreasing; length 3:00-5:00 | error | [R S17] | R1; brief.general.R4 |

