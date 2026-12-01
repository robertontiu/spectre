# Transylvanian string band: Brief (genre config)

Adds to [docs/steps/brief.md](../../steps/brief.md).

## What the brief decides here

- **The cycle.** A village dance is a cycle (táncrend, a "pair" of dances) that runs from slow to fast without the band leaving the floor; village bands "often played dance cycles of 20-25 minutes" even in a studio [V S1]. A track is one dance, or a short cycle of two to four. The brief names each dance by its local name, in order. The dance decides the kontra rhythm and the tempo; nothing else in the genre is fixed as firmly.
- **Whose cycle.** The same bands played "for all the ethnicities living in their region" [V S2], and each community has its own cycle. Examples, all from named villages:

| Cycle | Order | Source |
|---|---|---|
| Hungarian, central Mezőség (Palatka, Szovát) | [ritka magyar, the men's dance] → akasztós / lassú cigánytánc → (ritka) csárdás or cigánytánc → szökős ("shaken up", összerázás) → sűrű csárdás | [V S3, S4, S5] |
| Romanian, Mezőség (Nagysármás / Sărmașu) | de-a lungul → purtata → pe doi pași → hărțag; also târnăveana and the men's ponturi | [V S5] |
| Romanian, Mezőség (Mezőörményes / Urmeniș) | joc de început → învârtita → leneșa → învârtita → hărțag | [V S5] |
| Romanian, Maros-Küküllő (Radnót / Iernut) | purtata → ponturi (men) → învârtita → hațegana | [V S6] |
| Romanian, Szovát (Suatu) | de-a lungu (joc românesc) → țigănesc → hârțag | [V S5] |
| Hungarian, Szék (Sic) | lassú → csárdás; magyar (négyes); sűrű tempó (men) | [V S4] (the full Szék order was not read in a source) |

- **The dances and their rhythm.** The table every later step reads. Tempos are the quarter-note values of [V S4]; one pattern bar is four quarters.

| Kontra rhythm (`rhythm`) | What the band does | Dances | Quarter = |
|---|---|---|---|
| `limping_duvo` | four pulses to the bar, short-long-short-long (2-3-2-3 or 4-5-4-5), each bowed alone | akasztós, lassú cigánytánc, the Szék lassú; Romanian purtata, de-a lungul, împiedecata (there short-short-long-long or short-long-long-long) | 40-80 pulses a minute |
| `slow_duvo` | four even quarters, two to a bow | verbunk, lassú csárdás; in the Mezőség ritka csárdás, cigánytánc (țigănește), szásztánc; Romanian pe doi pași | 120-180; the Mezőség forms down to 80 |
| `fast_duvo` | eighths, two to a bow; choppy for the men's dances, smoother for the turning couple dances | slow men's dances (ritka magyar, ritka tempó; Romanian haidău, fecioreşte rar, ponturi): 69-112. Fast men's dances (sűrű magyar, the Szék sűrű tempó, legényes, pontozó; Romanian fecioreasca, bărbunc, ponturi): 109-138. Turning couple dances (forgatós, învârtita; korcsos / târnăveana at 80-84) | 69-138 |
| `esztam` | the bass on the beats, the kontra on the off-beats | szökős, sűrű csárdás, hărțag, hațegana, cingherita, fast bătuta | Mezőség 82-138; elsewhere 160-240 |
| `rubato` | no dance: a listening tune (hallgató, keserves, table song, doină); the kontra bows long chords | an optional opening | free |

- **The harmonisation:** `mixture` (the old manner and the default: major triads on the tune's pillar notes) or `functional` (the manner taken from urban Romani bands, at home "mainly in the Szilágyság and Kalotaszeg regions, and in some villages of the Kis-Szamos valley, the Upper Maros valley, and the Sajó valley" [V S2]). [harmony.md](harmony.md).
- **The strand** (master settings only): `village` (default) or `revival` ([master.md](master.md)).
- **The function:** dancing (tempo and pulse are the brief) or listening (a table song, a lament: `rubato`, and the fiddle is free).

## What this band is, and what it is not

- **The ensemble.** A trio or quartet: the prímás, one kontra (two in the inner Mezőség), the bass bowed with a short bow and at times beaten with the bow or plucked [V S2]; sometimes a cimbalom [R S7]. No plucked chord instrument, no drum, no accordion in the old form: the beat lives in the kontra's bow and the bass's attack [R S7]. The band comes from the Central European string ensemble; the Wallachian and Moldavian bands carry more eastern, Turkish colour [R S7].
- **One band, two villages' repertoires.** The same bands play for Romanian and Hungarian villages and the repertoire is shared [R S7]. In Transylvania the hora is rarely danced: couple dances and men's dances come in suites that accelerate from slow to fast [R S7]; in real use a cycle runs 20-25 minutes [V S8].
- **"Țigănesc" is two different dances.** In Muntenia a joc țigănesc is a fast 2/4 dance; on the Transylvanian Plain *țigănește* (cigánytánc) is the **slow csárdás** [R S7]. A prompt that says "țigănesc" for this band means the slow dance.
- **The southern învârtita.** Across Transylvania the învârtita is a straight 2/4 couple dance; in the south (Mureș, Sălaj, Cluj, the Banat plain) a syncopated învârtita (slow-quick-slow-quick-slow) runs in an asymmetric 10/16 (4+3+3) [R S7]. It was not found again in the dance-music sources; a brief that asks for it declares the metre and takes `limping_duvo`.
- **Lengths.** Village records run 3:18 (middle half 2:07 to 5:33): single dances or short pairs; the revival albums' arranged suites 4:57 (4:09 to 6:49) [R S9]; [R S10].
- **Not found in any source read:** a tempo survey beyond the ranges above; the full order of the Szék cycle; the fiddle's ornament types, vibrato and intonation; the range of the village bass; the measured loudness range, true peak or width of any record of this music. Steps that need them work from [I] and say so.

## Shared rules, configured

| Rule | Value here | Source |
|---|---|---|
| brief.general.R4, tempo | `tempo_proposed` (the first dance's quarter) inside one of the classes 40-80, 80-180, 69-138, 82-240 | [V S4] |
| brief.general.R4, length | 2:00-7:00; a cycle of three or more dances may run longer with a `deviation` entry | [R S9]; [R S10]; the outer bounds are hand-tuned |
| brief.general.R3 | `instrument` (there is no `voice` mode: instrumentals only) | V2 section 9 |

## Rules

- **brief.transylvania_strings.R1** [judge] The brief names the cycle: every dance by a local name, in order, each with its kontra rhythm (from the table above, or stated with a reason where the band plays it otherwise), and whose cycle it is (a Romanian, a Hungarian or a mixed village cycle, and the region or village where the brief knows it). A brief that says only "a Transylvanian dance" or names a tempo without a dance fails. *Source:* the kontra rhythm defines the dance type [V S2]; the cycles above.
- **brief.transylvania_strings.R2** [judge] A prompt that asks for what this genre does not hold is recorded, not absorbed: a drum or a struck gardon (the fiddle and gardon duo of Csík, Gyergyó and Gyimes), a zongoră (Maramureș), a horn violin (Bihor), a saxophone or accordion lead (southern Transylvania, Banat), a cobza or guitar afterbeat (the taraf: `joc_tiganesc`), a trap beat (`romanian`). The brief lists the request under `constraints` with the genre or region it belongs to, and says which reading it takes. *Source:* [V S2] (the gardon "is limited to the relatively small area of the Ciuc, Gheorgheni, and Ghimeș regions"; the bass and the kontra elsewhere); [R S7]. (Read with brief.general.R9.)
- **brief.transylvania_strings.R3** [guide] Name the village style where the prompt allows: the Mezőség (two kontras, limping slow dances, the slowest esztam), Kalotaszeg (functional chords, the legényes), Szék, the Maros-Küküllő country. A named style gives every later step its bounds. *Source:* [V S11, S12].
- **brief.transylvania_strings.R4** [guide] Say whether anyone dances. For dancers the tune stays plain enough to follow and the pulse never wavers; for listening the fiddle may stretch. *Source:* [V S13].
- **brief.transylvania_strings.R5** [guide] Nearest wrong feelings: the restaurant "Gypsy orchestra" (cimbalom, clarinet, a chord on every beat, a virtuoso's rubato); the Muntenian taraf's augmented seconds; a concert folk orchestra; a film score's "Transylvania". Name the one the prompt is closest to under `wrong_feelings`. *Source:* [V S2] (functional harmony "borrowed primarily from urban Romani style"); [R S7].
- **brief.transylvania_strings.R6** [guide] Propose one key for a whole cycle or keys a fourth or fifth apart: a tune reinterpreted in the next dance keeps its key, and interludes fit "several, or nearly all, melodies of the same key" [V S2]. Keys that suit the open strings (G, D, A and their relatives) are a starting point [I].

## Rule room

**Fixed 75% / free 25%.** The shared value. Fixed: the cycle, each dance's rhythm and tempo class, the harmonisation, the ensemble, the lead mode. Free: the feeling, the village colour inside the bounds, the key, the length inside the range.

## Checks needed

| Check id | What it measures | Default here | Threshold source | Rules |
|---|---|---|---|---|
| `brief.in_genre_range` | proposed tempo inside one of the four rhythm classes; length inside 2:00-7:00 | error | [R S11]; catalogue; outer bounds hand-tuned | brief.general.R4 |
| `brief.fields`, `ledger.tempo_key_lock` | as shared | shared | shared | brief.general |

