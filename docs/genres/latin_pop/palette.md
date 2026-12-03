# Latin pop: Palette (genre config)

Adds to [docs/steps/palette.md](../../steps/palette.md). Runs merged with Parts, after Form ([workflow.md](workflow.md)). In the acoustic strands this is casting a small band with fixed jobs. Groove ran on a provisional cast: confirm or replace it here, and queue Groove if the replacement changes the low end or the percussion's top. Source ids resolve in the genre's README.

## The cast by strand

| Role (EQ map vocabulary: `lead`, `acoustic`, `guitar`, `bass`, `perc`, `hats`, `keys`, `strings`, `pad`, `vocal`, `return`) | `bachata` | `bolero`, `ballad`, `acoustic` | `urbano` |
|---|---|---|---|
| lead | requinto (electric steel string since the 1990s, often with a chorus effect; nylon in traditional bachata) | requinto, nylon guitar or piano | acoustic guitar, cuatro or piano over the kit; synth plucks |
| harmony | segunda (rhythm guitar) | guitar or piano arpeggios; piano and strings in the ballad | pads, piano |
| bass | bass guitar | bass guitar; upright in old boleros | 808 or synth bass |
| percussion, middle | bongó | bongó; congas, timbales by arrangement; or none | dembow kit: kick, snare, palito, timbal |
| percussion, top | güira | maracas, claves | hats, shaker; güira and guache with the hats |

Sources: "Instruments and roles" and "Layer roles" below [R S1, S2, S4, S6, S14].

**Core roles** (for `clarity.role_empty`): lead, harmony (`guitar`, `acoustic` or `keys`), bass in every strand; percussion (`perc` or `hats`) in `bachata` and `urbano` only (engine/eqmaps.json `latinpop` core, narrowed by strand: a bolero may have no percussion) [R S4].

**Nearest wrong sounds** (for shared palette.general.R10; derived from the wrong feelings in [brief.md](brief.md), [I] where marked):
- castanets, flamenco flourishes, a Spanish-guitar postcard: none of these strands use castanets;
- in `bachata`, `bolero`, `ballad`, `acoustic`: a full dembow kit with 808 pressure (the club banger);
- sugary, constant strings and a crooner's sob (the wedding band, melodrama);
- a pitched `tom` as bongó (it reads as an 808 "boing") and a plain noise burst as güira [R M5] [I as wrong sounds].

## Rules

- **palette.latin_pop.R1** [tool] The percussion pair does not share a range: the middle voice (bongó, congas) and the top voice (güira, maracas, shaker) are treated as one stack, and neither supplies more than 35% of the other's region. *Check:* `clarity.stack_overlap`, with the pair declared as a stack. *Source:* they share the 8ths, so they must not share a frequency range ("Layer roles" below); the band split is hand-tuned.
- **palette.latin_pop.R2** [tool] Below 90 Hz only the bass (or kick and 808) carries energy; every other source is at least 12 dB down there. *Check:* `clarity.low_end_owner`, sub line 90 Hz. *Source:* the segunda's bass notes sit at A2 (110 Hz) and its body at 100-200 Hz belongs to it ([mix.md](mix.md) EQ map) [R S30]; the shared 150 Hz line would flag the guitars; 90 Hz is hand-tuned.
- **palette.latin_pop.R3** [judge] The lead is an instrument that can carry a sung line and be answered: a plucked or struck lead or a piano from the strand's column above, or the ledger names the instrument and why it fits the strand. *Source:* a plucked or struck lead instrument that answers the voice is shared across the strands as a role, and the instrument varies by strand [R S1, S5, S14, S16, S17].
- **palette.latin_pop.R4** [judge] Where a role is cast on a stand-in the mapping below rates weak or approximate (bongó, güira, congas, timbales, claves, requinto, strings), the ledger says so under open items and names what was checked soloed. *Source:* the güira and bongó stand-ins are the weakest links and are judged soloed [R M5] ("Engine mapping" below).
- **palette.latin_pop.R5** [guide] The requinto's built-in double is its chorus effect, not a second layer. Both guitars share one short room. *Source:* "Layer roles" below; [mix.md](mix.md); the chorus remark is a craft observation, unsourced.
- **palette.latin_pop.R6** [tool] The merged step `[palette, parts]` changes only the `palette` and `parts` layers, and both pass their own checks. *Check:* `scope.layer_ownership`, configured with both layers. *Source:* V2 2.1.
- **palette.latin_pop.R7** [guide] If the brief wants bachata's brightness, the missing layer is the top of the percussion (a real güira or maracas sound) and string noise on the guitars, not EQ. No instrument of the first Latin pop track reached the top octave. *Source:* [R M3, M5] ([mix.md](mix.md) "Where Spectre stands").
- **palette.latin_pop.R8** [guide] `acguitar` leaves a hole at 250-315 Hz (a plate mode): an instrument matter, not a mix fault. *Source:* [R M5].

## Rule room

**Fixed 75% / free 25%.** The shared value ([docs/steps/README.md](../../steps/README.md) "Rule room"); this config gives no reason to fix more.

## Shared rules, configured

| Rule | Value here | Source |
|---|---|---|
| palette.general.R3 (`clarity.role_empty`) | the core roles above, by strand | [R S4] |
| palette.general.R5 (`clarity.low_end_owner`) | sub line 90 Hz (R2) | hand-tuned |
| palette.general.R6 (`palette.lead_bite`) | default; the requinto owns 1.5-2.5 kHz, 2-5 kHz when it leads | [R S30] ([mix.md](mix.md) EQ map) |

## Instruments and roles

- **Requinto (lead guitar)** [R S1, S5, S2]: the lead melodic instrument of a bachata band; it riffs off the vocal melody; a common verse riff is an ascending or descending arpeggiated chord, one note on each 8th, eight notes a bar. A smaller classical guitar (scale 52-54 cm) tuned a fourth higher, A2-D3-G3-C4-E4-A4, born in the Mexican *trío romántico*. Traditional bachata used a nylon-string guitar and maracas; modern bachata since the 1990s an electric steel-string guitar and the güira; the modern requinto is commonly heard with a chorus effect (craft observation, unsourced).
- **Segunda (rhythm guitar)** [R S1]: plays all eight 8ths, with low "bass" notes on downbeats 1, 3 and 4; at its entrance it strums every upbeat and the second downbeat, a syncopated feel against the percussion.
- **Bass guitar** [R S1, S4]: mirrors the segunda's bass notes on beats 1, 3 and 4 but drops the second downbeat, keeping only the pickup into the third: 1, (2)&, 3, 4; in the mambo, slaps and swoops. In the bolero, a half note followed by two quarter notes.
- **Bongó** [R S5, S1]: two drums, the larger hembra and the smaller macho; in Cuban music a continuous eight-stroke pattern, the martillo; integral to bachata. In the derecho all eight 8ths, accenting 1, 3 and 4, highest on 1 and 3 and lowest on 4, sometimes a roll on 4; in the majao just the downbeats, equally; in the mambo, improvised fills.
- **Güira** [R S1]: a metal scraper played with a brush; derecho: all eight 8ths with equal emphasis; majao: the four downbeats with slightly longer scrapes; mambo: a strict 1, 2&, 3, 4&.
- **Maracas, claves, congas, timbales** [R S4]: in the bolero these appear depending on arrangement, region and era; guitar or piano carries the harmony with arpeggios, broken chords or soft syncopated hits; the bass supports the harmonic movement and avoids crowding the lead line.
- **Piano and strings** [R S3, S13]: the Latin pop ballad and the orchestral bolero; filin brought jazz-age crooning and close harmony.
- **Dembow kit (reggaetón-pop)** [R S6]: kick, snare, clap, hats, shaker, timbal rolls (the percussion elements kick, kickdown, palito, snare, timbal, timbal roll, sometimes hi-hat); 808 or synth bass.
- **Wider strands** (for a `deviation` brief): requinto runs over a 12-string strum, tololoche (a sharp, percussive low-end thud) or tuba bass, charchetas chugging, trumpets and trombones pushed hard, in música mexicana [R S16, S17]; piano montuno and horns (salsa), accordion (cumbia, vallenato) [R S17].

## Layer roles

An intimate Latin band is a small acoustic stack with fixed jobs. No mixing guide specific to bachata or bolero was found; guitar and bass ranges apply general guidance, the percussion notes come from a magazine article on Latin percussion [R S29].

| Part | Layers and their jobs | Source |
|---|---|---|
| **Lead (requinto)** | the requinto alone, bright and forward; often with a chorus effect, which is a built-in double; answered, not doubled | [R S1]; the chorus remark unsourced |
| **Harmony (segunda)** | all eight 8ths with bass notes on 1, 3 and 4: the body layer under the requinto, an octave lower in feel; in the bolero, arpeggios or soft syncopated hits; piano or strings as a pad layer in the ballad | [R S1, S4] |
| **Bass** | one bass, sparse, out of the lead line's way | [R S4] |
| **Percussion** | one layer made of two bands: **bongó** in the mids (martillo) and **güira or maracas** on top; they share the 8ths, so they must not share a frequency range | [R S1, S5]; the band split hand-tuned |
| **A second line** | a second instrument in thirds (the trío romántico's second voice) | [R S5] |

## Engine mapping

Read against the librarian's candidates in [README.md](README.md): several of these gaps now have third-party candidates.

| role | engine today | quality | gap |
|---|---|---|---|
| requinto | `acguitar` (nylon or steel) with `transpose` 12 or a high `register`, `bright`, `chorus` fx | close: a guitar, but a full-size body | **no requinto** (small body, tuned a fourth up, its bright, nasal attack); no electric-acoustic chorus requinto preset |
| segunda, nylon guitar | `acguitar` (nylon default; `chop` for muted strums, stabs `strum`) | good [R M7] | none essential |
| bass | `ebass` (fingers: `pick` 0.2), or `bass`, `808` for dembow | good | no acoustic upright bass (old boleros) |
| bongó | `tom` tuned high (two tracks), or `darbuka` strokes | approximate: a membrane, but not a bongó's open tone, slap and finger martillo | **no bongó** (macho/hembra, open tone, slap, muffled finger strokes, the martillo) |
| güira | `shaker` (a noise burst) | weak: no scrape of a brush across a metal grater, no long-scrape envelope | **no güira** |
| maracas | `shaker` | acceptable | none essential |
| congas | `tom`/`darbuka` | approximate | **no congas** (tumbadora open, slap, heel-toe) |
| timbales | `tom`, `cowbell` | weak | **no timbales** (paila, cáscara shell pattern, rolls) and **no bongó bell (campana)** distinct from the 808-style `cowbell` |
| claves | `rim` | approximate | **no claves** (two hardwood sticks, a pitched click) |
| piano | `piano` (felt), `ep` | usable | soft additive piano: a grand's attack and body are thin |
| strings | `strings` | weak (low strings read as a synth pad) [R M7] | no real string section |
| dembow kit | `kick`, `snare`, `rim`, `handclap`, `hat`, `shaker`, `808` | good | timbal rolls missing |
| also missing | | | accordion (vallenato, merengue típico), tambora (merengue, merengue-bachata), cuatro and charango (acoustic pop colours), brass (bolero orchestras) |

None of these were built for the first Latin pop track (the owner's instruction: list the gaps, don't build them). Work with the approximations and judge the güira and bongó soloed: they are the weakest links [R M5]. The engine's drum-machine `bongo` and `conga` voices (built for techno) postdate this mapping and have not been judged as an acoustic bongó.

**The wider strands** need, beyond the gaps above:
| Need | Engine today | Gap |
|---|---|---|
| Dembow and Latin trap drums, 808 | `kick`, `snare`, `rim`, `handclap`, `hat`, `metalhat`, `shaker`, `808` with glide, `kicksub`/`kickclick` stacks, `clip` on a bus | **timbal and timbal roll**, palito; the old "Pounder" palette has to be approximated |
| Música mexicana | `acguitar` (steel) for requinto and armonía; `ebass` | **tuba, tololoche** (upright), **charcheta**, trumpet, trombone, saxophone; a **12-string** course doubling (approximate with a second `acguitar` a few cents off and an octave layer, hand-tuned) |
| Tropical | `piano`, `ebass`, `cowbell`, `shaker` | **congas, timbales (paila, cáscara), bongó, güiro, tambora, horn section, accordion** |
| Compound and fast meters | 6/8 and 3/4 on the 12- or 24-step triplet grid; 2/4 as double bars; tempo per section (MANUAL "Drum steps", "Other meters", "SECTION") | none essential |
| Hard-tune as a sound | none | **no pitch correction or hard-tune effect**; a hard-tuned synth lead can stand in |
| Rap, chant, ad-libs | none (instrumentals only) | the chant's rhythm goes to percussion or a short synth stab (hand-tuned) |
| Master targets | `latinpop_ref`, `latinpop_dark`, `latinpop_bright`, `latinpop_urbano`, `latinpop_mexicano` | nothing measured after 2021 for any strand |

## Current practice (2024-2026): a checklist

For a brief that asks for "the newest sound" without naming a strand, or names a strand and wants it current.
| # | Element | Source | Engine |
|---|---|---|---|
| 1 | **Roots played by people beside the beat**: a live-sounding tropical layer (salsa piano montuno and horns, plena and bomba, cumbia's güiro and accordion, bachata guitars) over or instead of a programmed urbano groove; tracks that change genre mid-song (mambo to dembow to merengue) | [R S19] | **partly**: guitars, piano, bass, a dembow kit, strings; congas, bongó, accordion and horns weak or own-synth only ("Engine mapping") |
| 2 | **Reggaetón tempo 95-100** (2024 median 98; 2020 92); Dominican dembow 120-140 | [R S8]; [R S15] | yes |
| 3 | **Classic dembow sounds back**: raw drums, the old-school kick-snare-timbal palette, chanted hooks, "dirty synths"; samples of 2000s perreo | [R S20, S6] | mostly: `kick`, `snare`, `rim`, `handclap`, `polysynth` with `drive`/`sat`; **no** timbal or timbal roll; no chant |
| 4 | **Bachata with R&B, afrobeat and urban beats** under the requinto; tearful string melodies | [R S21] | mostly: `acguitar` (steel) with `chorus`, `ebass`, `strings` (weak), a soft trap or afrobeat kit; **no** electric requinto preset, no real güira |
| 5 | **Bolero-pop**: a bolero's harmony and sway played close, sometimes with a modern low end | [R S22] | yes: `acguitar`, `piano`, `ebass`; the requinto is a transposed `acguitar` |
| 6 | **Corridos tumbados and sierreño**: requinto runs over a 12-string strum in 6/8 or 3/4, tololoche or tuba bass, charchetas; no drum kit | [R S14, S16, S17] | **partly**: `acguitar` (steel) for requinto and 12-string (approximated); **no** tuba, tololoche, charcheta, trombone; compound meter on the triplet grid |
| 7 | **Cumbia crossover**: cumbia norteña under a pop or urbano lead; Argentine cumbia and guaracha | [R S23] | **partly**: güiro as `shaker` (weak); accordion own-synth only |
| 8 | **Hard-tune as an instrument** on urbano, trap and tumbado leads (hard pitch steps, a robotic edge on held notes) | [R S14] | **no** pitch-correction effect |
| 9 | **The lead as the centre of the master**, with a consistent high-frequency texture; masters as loud as other current releases | [R S26] | yes in method (lead level and EQ in the mix); the master cannot single out the lead |
| 10 | **Length about 3:00** for urbano and pop singles; ballads, bachata and tumbados keep 3:30-4:00 | [R S12]; [R M2] | yes |
| 11 | **Mixed-genre form**: a beat switch or a change of rhythm cell at a section boundary (dembow to house, mambo to merengue) | [R S19, S9] | yes: sections with their own patterns, `bpm` per section and tempo ramps |
| 12 | **Tonal target by strand** ([master.md](master.md)): `latinpop_urbano` for anything with a dembow or 808 low end, `latinpop_mexicano` for tumbados, the other three for the rest; every curve is **extrapolated** after 2021 | [R M2, M3] | yes |

## Checks needed

| Check id | What it measures | Value here | Threshold source | Rules |
|---|---|---|---|---|
| `clarity.stack_overlap` | shared; the percussion pair as one stack | at most 35% share of the other's region; warn | hand-tuned | R1 |
| `clarity.low_end_owner` | shared | 12 dB down below 90 Hz; warn | hand-tuned | R2 |
| `clarity.role_empty` | shared | core roles by strand; error | eqmaps.json `latinpop` core [R S4] | shared R3 |
| `scope.layer_ownership` | configured: `palette` and `parts` | error | V2 2.1 | R6 |
