# Latin pop: Palette (genre config)

Adds to [docs/steps/palette.md](../../steps/palette.md). Runs merged with Parts, after Form ([workflow.md](workflow.md)). In the acoustic strands this is casting a small band with fixed jobs. Groove ran on a provisional cast: confirm or replace it here, and queue Groove if the replacement changes the low end or the percussion's top.

## The cast by strand

| Role (EQ map vocabulary: `lead`, `acoustic`, `guitar`, `bass`, `perc`, `hats`, `keys`, `strings`, `pad`, `vocal`, `return`) | `bachata` | `bolero`, `ballad`, `acoustic` | `urbano` |
|---|---|---|---|
| lead | requinto (electric steel string since the 1990s, often with a chorus effect; nylon in traditional bachata) | requinto, nylon guitar or piano | acoustic guitar, cuatro or piano over the kit; synth plucks |
| harmony | segunda (rhythm guitar) | guitar or piano arpeggios; piano and strings in the ballad | pads, piano |
| bass | bass guitar | bass guitar; upright in old boleros | 808 or synth bass |
| percussion, middle | bongó | bongó; congas, timbales by arrangement; or none | dembow kit: kick, snare, palito, timbal |
| percussion, top | güira | maracas, claves | hats, shaker; güira and guache with the hats |

Sources: [R: "Instruments and roles" and the layer roles below; reference.md C].

**Core roles** (for `clarity.role_empty`): lead, harmony (`guitar`, `acoustic` or `keys`), bass in every strand; percussion (`perc` or `hats`) in `bachata` and `urbano` only [R: engine/eqmaps.json `latinpop` core, narrowed by strand: a bolero may have no percussion].

**Nearest wrong sounds** (for shared palette.general.R10; derived from the wrong feelings in [brief.md](brief.md), [I] where marked):
- castanets, flamenco flourishes, a Spanish-guitar postcard: "none of these strands use castanets" [R];
- in `bachata`, `bolero`, `ballad`, `acoustic`: a full dembow kit with 808 pressure (the club banger) [R];
- sugary, constant strings and a crooner's sob (the wedding band, melodrama) [R];
- a pitched `tom` as bongó (it reads as an 808 "boing") and a plain noise burst as güira [R: LESSONS.md session 014] [I as wrong sounds].

## Rules

- **palette.latin_pop.R1** [tool] The percussion pair does not share a range: the middle voice (bongó, congas) and the top voice (güira, maracas, shaker) are treated as one stack, and neither supplies more than 35% of the other's region. *Check:* `clarity.stack_overlap`, with the pair declared as a stack. *Source:* "they share the 8ths, so they must not share a frequency range" [R: layer roles below; the band split is hand-tuned there].
- **palette.latin_pop.R2** [tool] Below 90 Hz only the bass (or kick and 808) carries energy; every other source is at least 12 dB down there. *Check:* `clarity.low_end_owner`, sub line 90 Hz. *Source:* the segunda's bass notes sit at A2 (110 Hz) and its body at 100-200 Hz belongs to it [R: mix.md EQ map]; the shared 150 Hz line would flag the guitars; 90 Hz is hand-tuned.
- **palette.latin_pop.R3** [judge] The lead is an instrument that can carry a sung line and be answered: a plucked or struck lead or a piano from the strand's column above, or the ledger names the instrument and why it fits the strand. *Source:* "a plucked or struck lead instrument that answers the voice (shared as a role; the instrument varies by strand)" [R: reference.md "The shared core" 4].
- **palette.latin_pop.R4** [judge] Where a role is cast on a stand-in the mapping below rates weak or approximate (bongó, güira, congas, timbales, claves, requinto, strings), the ledger says so under open items and names what was checked soloed. *Source:* "the producer works with the approximations and should judge the güira and bongó soloed: they are the weakest links" [R: "Engine mapping" below].
- **palette.latin_pop.R5** [guide] The requinto's built-in double is its chorus effect, not a second layer. Both guitars share one short room. *Source:* [R: layer roles below; mix.md]; the chorus remark is a craft observation, unsourced in v1.
- **palette.latin_pop.R6** [tool] The merged step `[palette, parts]` changes only the `palette` and `parts` layers, and both pass their own checks. *Check:* `scope.layer_ownership`, configured with both layers. *Source:* V2 2.1 [R].
- **palette.latin_pop.R7** [guide] If the brief wants bachata's brightness, the missing layer is the top of the percussion (a real güira or maracas sound) and string noise on the guitars, not EQ. No instrument of session 014 reached the top octave. *Source:* measured [R: mix.md "Where Spectre stands"].
- **palette.latin_pop.R8** [guide] `acguitar` leaves a hole at 250-315 Hz (a plate mode): an instrument matter, not a mix fault. *Source:* LESSONS.md session 014 and remix pass [R].

## Rule room

**Fixed 75% / free 25%.** The shared value ([docs/steps/README.md](../../steps/README.md) "Rule room"); this config gives no reason to fix more.

## Shared rules, configured

| Rule | Value here | Source |
|---|---|---|
| palette.general.R3 (`clarity.role_empty`) | the core roles above, by strand | [R] |
| palette.general.R5 (`clarity.low_end_owner`) | sub line 90 Hz (R2) | hand-tuned |
| palette.general.R6 (`palette.lead_bite`) | default; the requinto owns 1.5-2.5 kHz, 2-5 kHz when it leads | [R: mix.md EQ map] |

## Carried from v1: instruments and roles

### Instruments and roles
- **Requinto (lead guitar):** "the lead melodic instrument in a bachata band"; it "riffs off the vocal melody"; a common verse riff is an "ascending or descending arpeggiated chord", one note on each 8th, eight notes a bar (Ubisoft part 3). The requinto is "a smaller version of a classical guitar, with a scale length between 52-54cm", "tuned a fourth higher than a standard classical guitar, to A2-D3-G3-C4-E4-A4", created by Alfredo Bojalil Gil, "the third voice and requintist" of Los Panchos, and used in Mexico's *trío romántico* groups ([Wikipedia, Requinto guitar](https://en.wikipedia.org/wiki/Requinto_guitar)). Traditional bachata used "a nylon-string Spanish guitar and maracas"; modern bachata from the 1990s an "electric steel string" guitar and the güira (Wikipedia, Bachata (music)); the modern bachata requinto is commonly heard with a chorus effect (craft observation, unsourced).
- **Segunda (rhythm guitar):** plays all eight 8ths, "with low 'bass' notes on downbeats one, three, and four"; at its entrance it "strums every upbeat and the second downbeat", "a syncopated feel against the percussion" (Ubisoft part 3).
- **Bass guitar:** mirrors the segunda's bass notes on beats 1, 3 and 4 but "drops the second downbeat, keeping only the pickup into the third downbeat": "1, (2) and 3, 4" (Ubisoft part 3); in the mambo, slaps and swoops. In the bolero, "half note followed by two quarter notes" ([PBS, a bolero](https://www.pbs.org/buenavista/music/a_bolero.html)).
- **Bongó:** two drums, "the larger hembra" and "the smaller macho"; in Cuban music the bongosero "often plays a continuous eight-stroke pattern called martillo", an ostinato of 8ths; "the bongo became integral to bachata" ([Wikipedia, Bongo drum](https://en.wikipedia.org/wiki/Bongo_drum)). In bachata's derecho the bongó plays all eight 8ths, accenting 1, 3 and 4, highest on 1 and 3 and lowest on 4, sometimes a roll on 4; in the majao "just the downbeats", equally; in the mambo, improvised fills (Ubisoft part 2).
- **Güira:** a metal scraper played with a brush; derecho: all eight 8ths "with equal emphasis"; majao: "all four downbeats here with slightly longer scrapes"; mambo: a strict "1, 2-and 3, 4-and 1" (Ubisoft part 2).
- **Maracas, claves, congas, timbales:** in the bolero "Bongos, maracas, claves, congas, or timbales may appear depending on the arrangement, region, and era"; "guitar or piano often carries the harmony with arpeggios, broken chords, or soft syncopated hits"; "Bass supports the harmonic movement and usually avoids overcrowding the vocal line" (Soundbrenner).
- **Piano and strings:** the Latin pop ballad and the orchestral bolero (Luis Miguel's *Romance* era); filin brought jazz-age crooning and close harmony (Wikipedia, Filin).
- **Dembow kit (reggaetón-pop):** kick, snare, clap, hats, shaker, timbal rolls, with "kick, kickdown, palito, snare, timbal, timballroll, and sometimes hi-hat" as the percussion elements (Wikipedia, Reggaeton); 808 or synth bass.

## Carried from v1: layer roles

### Layering and EQ carving (researched 2026-11-25)
The cross-genre method is in [PRODUCTION.md](../../PRODUCTION.md). Labels: **[M]** measured, **[S]** a named source, **[P]** carried over from a professional trance producer's EQ map (2026) where it applies, **[H]** hand-tuned. No mixing guide specific to bachata or bolero was found; guitar and bass ranges apply general guidance, the percussion notes come from Sound On Sound's Latin percussion article.

**Layer roles.** An intimate Latin band is a small acoustic stack with fixed jobs ("Instruments and roles" above):
| Part | Layers and their jobs | Label |
|---|---|---|
| **Lead (requinto, or the voice)** | the requinto alone, bright and forward; often with a chorus effect, which is a built-in double; answered, not doubled, by the voice | [S] this brief; the chorus remark is unsourced there |
| **Harmony (segunda)** | all eight 8ths with bass notes on 1, 3 and 4: the body layer under the requinto, an octave lower in feel; in the bolero, arpeggios or soft syncopated hits; piano or strings as a pad layer in the ballad | [S] this brief |
| **Bass** | one bass, sparse, "avoids overcrowding the vocal line" | [S] this brief |
| **Percussion** | one layer made of two bands: **bongó** in the mids (martillo) and **güira or maracas** on top; they share the 8ths, so they must not share a frequency range | [S] this brief; the band split [H] |
| **Voice** | lead with a soft double; a second voice in thirds (the trío romántico) | [S] this brief |

## Carried from v1: engine mapping

Read against the librarian's candidates in [README.md](README.md): several of these gaps now have third-party candidates.

### Engine mapping (what exists, what's missing)
| role | engine today | quality | gap |
|---|---|---|---|
| requinto | `acguitar` (nylon or steel) with `transpose` 12 or a high `register`, `bright`, `chorus` fx | close: a guitar, but a full-size body | **no requinto** (small body, tuned a fourth up, its bright, nasal attack); no electric-acoustic chorus requinto preset |
| segunda, nylon guitar | `acguitar` (nylon default; `chop` for muted strums, stabs `strum`) | good (session 010) | none essential |
| bass | `ebass` (fingers: `pick` 0.2), or `bass`, `808` for dembow | good | no acoustic upright bass (old boleros) |
| bongó | `tom` tuned high (two tracks), or `darbuka` strokes | approximate: a membrane, but not a bongó's open tone, slap and finger martillo | **no bongó** (macho/hembra, open tone, slap, muffled finger strokes, the martillo) |
| güira | `shaker` (a noise burst) | weak: no scrape of a brush across a metal grater, no long-scrape envelope | **no güira** |
| maracas | `shaker` | acceptable | none essential |
| congas | `tom`/`darbuka` | approximate | **no congas** (tumbadora open, slap, heel-toe) |
| timbales | `tom`, `cowbell` | weak | **no timbales** (paila, cáscara shell pattern, rolls) and **no bongó bell (campana)** distinct from the 808-style `cowbell` |
| claves | `rim` | approximate | **no claves** (two hardwood sticks, a pitched click) |
| piano | `piano` (felt), `ep` | usable | soft additive piano: a grand's attack and body are thin |
| strings | `strings` | weak (session 012: low strings read as a synth pad) | no real string section |
| dembow kit | `kick`, `snare`, `rim`, `handclap`, `hat`, `shaker`, `808` | good (beat sessions) | timbal rolls missing |
| voice | `singer` svs `hanami-es`, `hanami-es-soft` | Spanish 96% by Whisper; the accent unjudged by ear | no trained male singer: the male voice `hanami-male-es` is dark and soft (docs/voice/VOICES.md "Male voices") |
| also missing | | | accordion (vallenato, merengue típico), tambora (merengue, merengue-bachata), cuatro and charango (acoustic pop colours), brass (bolero orchestras) |

None of these were built for session 014 (the owner's instruction: list the gaps, don't build them). The producer works with the approximations and should judge the güira and bongó soloed: they are the weakest links.

#### F. Engine mapping for the wider strands: what exists, what is missing
Beyond the gaps already listed in "Engine mapping" above (requinto, bongó, güira, congas, timbales, claves, accordion, tambora, cuatro, brass), the strands in A-E need:
| Need | Engine today | Gap |
|---|---|---|
| Dembow and Latin trap drums, 808 | `kick`, `snare`, `rim`, `handclap`, `hat`, `metalhat`, `shaker`, `808` with glide, `kicksub`/`kickclick` stacks, `clip` on a bus (MANUAL; docs/HIPHOP.md) | **timbal and timbal roll**, palito; the old "Pounder" palette has to be approximated |
| Música mexicana | `acguitar` (steel) for requinto and armonía; `ebass` | **tuba, tololoche** (upright), **charcheta**, trumpet, trombone, saxophone; a **12-string** course doubling (approximate with a second `acguitar` a few cents off and an octave layer, [H]) |
| Tropical | `piano`, `ebass`, `cowbell`, `shaker` | **congas, timbales (paila, cáscara), bongó, güiro, tambora, horn section, accordion** |
| Compound and fast meters | 6/8 and 3/4 on the 12- or 24-step triplet grid; 2/4 as double bars; tempo per section (MANUAL "Drum steps", "Other meters", "SECTION") | none essential |
| Auto-Tune as a sound | `singer` `svs` with `svs_vibrato` 0 (no vibrato) | **no pitch correction or hard-tune effect** (stepped pitch, robotic held notes); proposal: a `tune` fx that snaps the svs pitch curve to the scale with a retune speed |
| Rap, chant, ad-libs | none: `singer` sings notes | **no rhythmic speech voice** for chanteo, rap verses or dembow call-and-response; the svs voice can chant on one pitch with short notes, unmeasured [H] |
| Spanish varieties | Latin American Spanish (seseo, yeísmo) in `engine/lang_es.py`, which fits Mexican, Colombian and most Caribbean pop singing | **Caribbean features** (s-aspiration and final-s loss, Puerto Rican l for r, velar n) and **Castilian distinción** (`th`, in the bank, unused) not modelled (docs/voice/languages/es.md "Still open"); for a Spain brief, write it in Latin American Spanish or flag the gap |
| Voices | `hanami-es`, `hanami-es-soft` (female), `hanami-male-es` (male, dark, soft); Spanish 96% by Whisper (docs/voice/VOICES.md) | no bright male tenor for bachata or reggaetón leads; no baritone with grit for tumbados [H: by the strands' descriptions] |
| Master targets | `latinpop_ref`, `latinpop_dark`, `latinpop_bright` | `latinpop_urbano`, `latinpop_mexicano` (D; in engine/targets.json since 2026-11-26); nothing measured after 2021 for any strand |

## Checks needed

| Check id | What it measures | Value here | Threshold source | Rules |
|---|---|---|---|---|
| `clarity.stack_overlap` | shared; the percussion pair as one stack | at most 35% share of the other's region; warn | hand-tuned | R1 |
| `clarity.low_end_owner` | shared | 12 dB down below 90 Hz; warn | hand-tuned | R2 |
| `clarity.role_empty` | shared | core roles by strand; error | eqmaps.json [R] | shared R3 |
| `scope.layer_ownership` | configured: `palette` and `parts` | error | V2 2.1 | R6 |
