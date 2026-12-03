# Romanian folk for trap: Palette (genre config)

Adds to [docs/steps/palette.md](../../steps/palette.md). Runs after Melody: the folk material exists, and this step casts the folk instruments and the trap kit around it. Tags: [V] verified, [B] book, [R] sourced or measured, [I] inference, hand-tuned (docs/steps/README.md "Evidence labels"); an id such as S3 names the source in the genre README.

## Layer roles

| Role | What it supplies | Must not | Source |
|---|---|---|---|
| kick, 808 | the low end as one instrument: a short kick, a tuned 808 that carries the bass | share 50-60 Hz at one instant | [R S47] |
| snare or clap, hats | the half-time backbeat; the rolls | carry the top end alone as noise | [R S48] |
| folk lead (violin; or nai, pipe, clarinet, taragot by region) | the melody, ornamented | be a sample on top of a finished beat | [R S2] |
| afterbeat chord instrument (cobza; țambal; zongoră in Maramureș; contră in Transylvania) | the țiitură: chords chopped on the off-beats; in Transylvania a bowed, sustained afterbeat | sustain like a pad (south) | [R S49] |
| țambal (cimbalom) | rolling tremolo chords and fast runs; rhythmic formulas in Wallachia and Muntenia, harmonic arpeggios in Transylvania and Banat | | [R S50, S51] |
| folk percussion (tobă, dobă, stomps, claps) | the dance in the room | march on every quarter unless that is meant | [R S50, S52] |
| drone or pad | the held note under a doina | fill 150-400 Hz | [R S53, S54] |

The pool candidates per role (the librarian's ranking) are in [README.md](README.md) "Instrument roles and pool candidates". The EQ map of the trap side is the `hiphop` map in `engine/eqmaps.json` (core roles: kick; 808 or sub or bass; snare or clap; hats; one of keys, lead, pluck, pad, strings, choir) [R]; for the folk instruments no producer or engineer source was found, so their rows above are derived from the instrumentation [I].

## Nearest wrong sounds

a clean concert-hall orchestra sound for a village or fusion brief (the folk-orchestra scene's "nice and easy" manner blurs regional styles); a dancing, bright fiddle where the brief is work or weight; an augmented-second "oriental" colour for a Transylvanian or Maramureș brief; a drum under a Transylvanian string trio (it has none; that band is the genre `transylvania_strings`); period band-limiting as a master setting (it is sound design: a low-pass on the band, a narrow room) [R S55, S4].

## Stand-ins and gaps

Stand-ins, to be declared when used (rule R5): `oud` (bright, damped) for the cobza; the generic wind model `nai` or `ney` for nai, caval and fluier; `dudas` for the cimpoi; `acguitar` strums for the zongoră; `violin` through drive for an amplified or electric violin; `organ` or `polysynth` for the wedding keyboard [R S56]. No acceptable third-party samples exist for cobza, țambal, taragot or tobă: they stay on own synthesis or stand-ins. **The nai has neither an acceptable sample nor a dedicated own synth** (the engine's `nai` is a setting of the generic wind model): an open item. The pool now has third-party candidates for accordion, clarinet, double bass and brass [R S57]. Still missing: an overtone flute (tilincă) and an alphorn (bucium, tulnic); a strummed zongoră (`acguitar` strums stand in); an arranger keyboard ("orgă"; `organ`, `polysynth` stand in); the contră's bowed triads (two pulses per stroke) [R S56].

## Regions at a glance

What a brief's region changes [R S1, S58]. Where the region's band has no drum, the trap kit is the track's addition and the ledger says so.

| Region | Band | Afterbeat | Drum | Dance metres | Mode and melody |
|---|---|---|---|---|---|
| Central Transylvania, the Transylvanian Plain | violin (prímás), contră or braci (three strings, flat bridge, bowing triads), double bass with a short bow; sometimes a cimbalom | bowed: two chords per bow stroke with a wrist pulse; off-beat chords only is the "German" manner | none: the beat lives in the contră's bow and the bass's attack | couple and men's dance suites slow to fast; straight 2/4 învârtita; the very slow, quick-slow akasztós ("5/8 or 6/8"); țigănește is the slow csárdás | syllabic; pentatonic substrate or plain diatonic; four-line stanzas; little augmented-second chromaticism |
| Southern Transylvania (Sibiu, Hunedoara, Hațeg, Făgăraș) | saxophone backed by accordion; fluier in remote areas | accordion | | feciorește, învârtita in 10/16 (4+3+3), hațegana; hodoroaga in 2+2+2+4 | |
| Maramureș and Oaș | ceteră (fiddle), zongoră (a vertical guitar strummed fast, major chords only), dobă (drum with a cymbal); taragot, saxophone, accordion later; in Oaș a shrill violin with the bridge moved up | strummed zongoră | dobă | bărbătește (men's circle, duple, strict phrases); de învârtit (couples, consecutive triplets in duple metre, phrases that stray from 2+2) | archaic pentatonic; short couplets; shouts make a polyrhythm with the tune; at weddings now the fiddle with synthesizers, distorted by amplification |
| Crișana and Bihor (with Arad) | violin; a second violin as accompaniment; the horn violin (vioară cu goarnă) in Bihor; taragot in Arad | second violin | dobă | ardeleana in three tempos: slow, syncopated, fast | richly ornamented, parlando rubato; the Lydian raised fourth; three-line stanzas; cadence on the low seventh degree |
| Banat | violin, taragot, alto and soprano saxophones; many violins in towns; accordion in the Serbian style; brass bands | țambal arpeggios | | brâu in 2/4 or 7/8 (3+2+2); column dances (ardeleana, de doi; lența, duba, desca on the plain) | mostly diatonic, a strong major-minor pull; refrains longer than the stanza; no shouted couplets |
| Moldavia and Bukovina | violin and țambal; cobza rare; brass fanfares from the 1930s; taragot, accordion, keyboard from the 1980s; Bukovina keeps the tilincă (overtone flute) and fluier mare | țambal | a bass drum with cymbals ("jaz"), sometimes a snare | hora mare, sârba, bătuta, arcanul; syncopated stamps on the weak beat; ostropăț 2+2+3; hora mare bucovineasca between 5/16 and 3/8; șchioapa 2+2+2+4 | restrained; giusto syllabic; half cadences on the second degree; recto tono recitation; klezmer exchange |
| Muntenia and the Bucharest lăutari | violin lead, cobza (later țambal), double bass, often nai; now clarinet or accordion leads, a very fast, smooth, crisp accordion | țambal rhythmic formulas; cobza țiitură | tobă | hora (2- or 4-bar phrases), sârba (triplets, a 6/8 feel), brâu (fast, 120-160 beats per minute), geamparale 7/16 | abundant melisma, parlando rubato, augmented-second modes; Western chords joined to maqam-like modes, non-tempered intonation |
| Oltenia | pipes (fluier, caval; flutes and piccolos near the Olt) and violins lead; a guitar tuned like a cobza; țambal; folk trumpet | cobza-guitar, țambal | frame drum (dairea) in the Olt valley | Danubian brâuleț in 2/4 with fast footwork; compound-rhythm dances in Dolj; ciuleandra | the doina with knots (throat sobs) and with hăulit (vibrating high cries); a one-note pipe alternating with the melody |
| Dobrogea | as Muntenia, beside Tatar, Turkish and Bulgarian bands; cimpoi, kaval, a seven-hole fluier | | | aksak dominates: geampara 7/16 (2+2+3), cadâneasca 9/16 (2+2+2+3, last beat 1+1+1, all nine pulses played), rustem 5/16 (2+3) | chromatic and diatonic Balkan modes |

## Rules

- **palette.romanian.R1** [tool] In the audition loop of the fullest texture, none of the core roles is empty: kick, 808, snare or clap, hats, the folk lead (`lead`), and one folk foundation role (`pluck`, `keys` or a drone as `pad`). In `vocal_ready` mode the folk lead is not required. In an acoustic strand the first four are not required. *Check:* `clarity.role_empty`. *Source:* the `hiphop` EQ map's core roles [R S59]; the two folk roles are this genre's addition [I], from "the folk material is the foundation" [R S43].
- **palette.romanian.R2** [tool] Noise-based folk sources stay under the target curve on the phone view: a nai's breath (a breath level of 0.65 once made all of the 4-12 kHz content of a section), bow noise driven hard, an amplified wedding-band violin's distortion. *Check:* `phone.top_end`. *Source:* [R S60].
- **palette.romanian.R3** [tool] Below 150 Hz only the kick and the 808 carry energy; drones, the folk bass register of plucked instruments and folk drums are at least 12 dB down there. *Check:* `clarity.low_end_owner`. *Source:* palette.general.R5 [R]; [R S61, S62]; 12 dB is the shared hand-tuned value.
- **palette.romanian.R4** [judge] The folk instruments hold the lead and at least one foundation role (the afterbeat or rhythm figure, the drone, the hook's answer) in the core loop: the palette's role list shows it. A palette in which every folk instrument is cast as `texture` or as a fill fails. *Source:* [R S3, S16].
- **palette.romanian.R5** [judge] Every stand-in is declared: where a pool instrument plays a folk instrument it is not, the ledger names both and says what the stand-in cannot do. *Source:* [R S63, S64, S65].
- **palette.romanian.R6** [guide] Articulation with the instrument: the violin's lăutar set (glides, grace notes, a gritty edge), a bow dug in for work; the cobza damped and picked on the off-beats; the țambal rolled. Lăutari ask for a plate reverb with a long audible tail on their own recordings: a space choice Mix inherits. *Source:* [R S50, S66, S4].
- **palette.romanian.R7** [guide] Village and archive voices are evoked, not sampled: field and archive recordings are not instruments of the pool. Third-party *instrument* libraries are allowed; recordings of people and performances are not (palette.general.R1 and brief.general.R8). *Source:* [R S67, S68].
- **palette.romanian.R8** [guide] Generic synths cannot fake the signature instruments. If the pool's entry for one is weak, say so in the ledger and queue the librarian; do not cover it with reverb. *Source:* [R S16].

## Rule room

**Fixed 75% / free 25%**, as shared (inferred). Fixed: the core roles, the low-end owner, noise under the curve, the folk instruments in a foundation role, declared stand-ins. Free: which instruments, which articulations, how many layers, the whole sound of the trap kit.

## Shared rules, configured

| Shared rule | Value in this genre | Source |
|---|---|---|
| palette.general.R3 | core roles: kick, 808 (or sub), snare or clap, hats, lead, one of pluck, keys, pad | [R S69]; folk roles [I] |
| palette.general.R5 | sub line 150 Hz; low-end roles `kick`, `808`, `sub` | shared default; [R S47] |
| palette.general.R6 | applies to the folk lead; no folk lead is brightened to pass it: the folk sets measure darker on top than hip hop, and the lead's energy belongs at 1-5 kHz | [R S70] |

## Checks needed

| Check id | What it measures | Threshold in this genre | Threshold source | Rules |
|---|---|---|---|---|
| `clarity.role_empty` | a core role with no source in the fullest loop | core roles as above; error | [R S71]; folk roles [I] | R1 |
| `phone.top_end` | existing `listen --phone`: top end and hiss per section against the target curve | existing thresholds | [R S72] | R2 |
| `clarity.low_end_owner` | energy below 150 Hz of stems whose role is not a low-end role | at least 12 dB down; warn | hand-tuned (shared) | R3 |

