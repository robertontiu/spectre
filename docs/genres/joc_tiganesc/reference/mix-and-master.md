# Joc țigănesc reference: configuration, layering and EQ map, master targets by scene, sources

Used by [../mix.md](../mix.md) and [../master.md](../master.md). The Configuration table's Master row shows the first release settings (`rock`, -11); the current default is `joc_taraf` at -13 ("Era assessment" and "Master settings per scene" below; engine/genres.json).

Carried **verbatim** from `docs/JOC_TIGANESC.md` (v1, lines 5-25, 146-205, 222-246) on 2026-11-30, so that nothing is lost when the v1 doc is retired. Paths such as `docs/...` and `examples/...` are repository paths. Step agents do not read this file whole: the step configs cite the section they need.

---

## Configuration (engine: `--genre joc` in engine/genres.json)
| Setting | Value | Source |
|---|---|---|
| Length | **3:00-5:00**, typically 3:30-4:30 | Seven Taraf de Haïdouks recordings measured by AcousticBrainz run 2:51 ("Leliță cîrciumăreasă"), 3:19 ("Sîrba"), 4:34 ("Azi eram frumoasă jună"), 5:21 ("Turceasca a lu Kalo"), 6:08 ("A la Turk"), 6:09 ("Turceasca"), 7:14 ("Tot taraful", a medley); median 5:21, single dance tunes at the short end ([AcousticBrainz](https://acousticbrainz.org/4ae7b894-a617-44ec-a017-0b1a47325f59), see Sources for all seven). No wider dataset of lăutar track lengths was found; the 3:00-5:00 window is the single-dance end of that sample |
| Form | **rounds of a dance tune**: strains of 8 or 16 bars of 2/4 (the reference tune is 24 bars), each repeated with variation, round after round, faster each round; an optional slow (rar) opening, then the fast (repede) dance; a stop or cadence at the end. Primaș preludes and interludes between rounds | the reference score plays its 24-bar tune four times at quarter = 50, 70, 90, 110 (analysis below); "Dans Țigănesc Rar, Dans Țigănesc Repede" (Muntenia, taught by Theodor Vasilescu): a slow part in 6/8, then a fast part in 2/4 whose strains A B C D repeat three times ([SoCal Folk Dance](https://socalfolkdance.org/dances/D/Dans_Tiganesc_Rar-Dans_Tignanesc_Repede.pdf)); the Romani (Hungarian) order slow, medium, fast and "even faster" ([Wikipedia, Gypsy style](https://en.wikipedia.org/wiki/Gypsy_style)); the primaș "plays preludes and interludes" ([Wikipedia, Romanian folk violin](https://en.wikipedia.org/wiki/Romanian_folk_violin)) |
| Tempo | **dance tempo quarter = 110-140 in 2/4** (the bar passes 55-70 times a minute); quarter = 50 is the reference score's practice tempo, not a dance tempo; a slow rar or listening (de ascultare) section can sit far lower; **tempo rises round by round and accelerates at the end** | the score's tempo ladder 50 → 70 → 90 → 110 over four identical passes (a learning progression ending at 110); AcousticBrainz tempo estimates for the seven Taraf recordings above: 94-172 bpm (algorithmic, octave errors possible); "a clear duple pulse in the accompaniment" in medium and fast horas ([Wikipedia, Lăutărească music](https://en.wikipedia.org/wiki/L%C4%83ut%C4%83reasc%C4%83_music)); the cimbalom "indicates accelerations and de-accelerations" and the fast czardas is followed by "the even faster friss" ([Gypsy style](https://en.wikipedia.org/wiki/Gypsy_style)) |
| Meter and feel | **2/4**, felt in two (one pulse per beat) or, at fast tempos, in one per bar; bass on the beats, chords on the afterbeats ("oom-pa"); melodic 16ths with slurred pairs and fours, three-16th pickups into each phrase; the soloist plays "just too early, or just too late" against the band | afterbeat ("estam") in fast movements ([Gypsy style](https://en.wikipedia.org/wiki/Gypsy_style)); the cobza's off-beat țiitură (docs/ROMANIAN.md); the score's rhythm cells (analysis below). In the engine one pattern bar = two bars of 2/4 (docs/MANUAL.md, "Other meters") |
| Rate of change | **something changes every strain** (8-16 bars of 2/4 = 4-8 pattern bars): a new variation of the tune, an ornament level, an instrument in or out; the tempo steps up each round | derived from the dance form above (strains repeated with variation; lăutari improvise, "an improvisation or a trill" added to the melody, [The Attic](https://theatticmag.com/features/2409/l%C4%83ut%C4%83rie-then-and-now%3A-inside-romania's-romani-musical-heritage.html)); the exact rate is **hand-tuned** craft |
| Role | the **violin leads throughout** (melody, preludes, interludes, improvisation); guitar and bass hold the dance (țiitură); percussion carries the dancers' feet and claps; a voice is optional (shouts to the dancers, strigături) | "In most regions the first violin (primaș) acts as artistic leader" and players hold the violin so their voice is free "for calls to dancers" ([Romanian folk violin](https://en.wikipedia.org/wiki/Romanian_folk_violin)); a wedding band with "a violinist, a guitarist, a string bass player" and a vocalist ([Beissinger 2007, Folklorica](https://journals.ku.edu/folklorica/article/view/3757)) |
| Loudness of releases | folk masters run **-14 to -10 LUFS** integrated (-10 "acceptable" for commercial full arrangements; sparse ones quieter), with a loudness range of **at least 6 LU**, mild compression and limiting; acoustic genres are often left near -16 because they "live on dynamics"; streaming normalizes to -14 (Spotify), -16 (Apple); chart pop averages -8.3 | [Sage Audio, mastering folk](https://www.sageaudio.com/articles/mastering-for-folk-music); [RoEx](https://www.roexaudio.com/blog/what-lufs-should-i-master-at) (advice, not measurement); [iZotope 2024](https://www.izotope.com/en/learn/mastering-trends). No loudness survey of Romanian lăutar or Balkan Romani releases was found |
| True peak | **-1 dBTP** (as every Spectre master; MP3 encoding adds about 0.5 dB) | streaming guidance ([RoEx](https://www.roexaudio.com/blog/what-lufs-should-i-master-at)); docs/MANUAL.md |
| Dynamics | keep the arc: a quieter slow opening, the climax loudest; no dense, heavily compressed sound | "never resorts to a highly compressed and dense sound", LRA at least 6 LU ([Sage Audio](https://www.sageaudio.com/articles/mastering-for-folk-music)) |
| Tonal balance | acoustic records have a "natural top-end decay": in the Pestana et al. 2013 genre averages, folk has the lowest spectral centroid (603 Hz) of the genres measured | [Pestana, Ma, Reiss, Barbosa & Black 2013](https://joshreiss.github.io/documents/2013/Pestana%20Ma%20Reiss%20-%20AES135.pdf) (Table 2 and the text on Fig. 5); docs/MASTERING.md |
| Low end and width | bass and toba in the centre, mono below 120 Hz; avoid "an excessively wide stereo image"; the 2024 chart average is -8.5 LU side minus mid | [Sage Audio](https://www.sageaudio.com/articles/mastering-for-folk-music); [iZotope 2024](https://www.izotope.com/en/learn/mastering-trends) |
| Master | `studio.py master vNNN --genre joc` (= `--target rock --lufs -11 --tp -1 --eq 0.7 --translate 0.3`, mono below 120 Hz) | see "The mastering decision" |

### The mastering decision: `joc`, the measured `rock` curve reused, -11 LUFS
- **Curve: `rock`, reused, until the folk curve is extracted.** Pestana et al. (2013) measured a folk average spectrum in the same Fig. 5 that gave Spectre its hip-hop, trance and rock curves, but the figure couldn't be fetched here (the network blocks the PDF; `tools/pestana_ltas.py` already lists the folk group, so `python3 tools/pestana_ltas.py p5.svg` prints it once the PDF is reachable). Of the three measured curves, `rock` (the mean of pop and rock) has the steepest top (-12.5 dB at 10 kHz, -23 at 16 kHz against -8/-18 for trance and -9.5/-20 for hip hop), which is closest to the paper's "natural top-end decay on more acoustic endeavors", and it asks for 100-400 Hz body, which a guitar body, a bass guitar and a bass drum give. **Status: reused measured curve, not measured on folk; replace it with the folk curve when the figure is reachable.**
- **-11 LUFS:** inside the folk range (-14 to -10) for a full arrangement with drums and bass, the dance end of it; 1.5 LU quieter than Spectre's other genres so the bow attacks and the arc survive. -11 is a choice inside a sourced range, not a measured median.
- **`translate` 0.3 and `eq` 0.7: hand-tuned** (as `rock`): little bass-harmonic enhancement, since the bass guitar already speaks in its 2nd and 3rd harmonics.
- **Where the engine can't match practice:** it can't target a loudness range; keep the dynamics in the arrangement (a quiet opening, the climax loudest) and read the master report's LRA.

## Layering and EQ carving (researched 2026-11-25)
The cross-genre method is in [PRODUCTION.md](../../../PRODUCTION.md). Labels: **[M]** measured, **[S]** a named source, **[P]** carried over from a professional trance producer's EQ map (2026) where it applies, **[H]** hand-tuned. No source specific to mixing lăutar bands was found; the map below applies general acoustic-instrument guidance to this band and is marked accordingly.

**An acoustic band is not carved like a synth mix.** In acoustic ensemble music, giving each instrument its own frequency slot "breaks up the natural blend"; EQ should be "gentle and broad", and what sounds muddy is usually balance or arrangement (Thinkspace) [S]. The lăutar sound the brief chose is the dry, clean, "cold" one ("Chitară rece" above). So: few sources, each whole; high-pass only what has no business in the bass; cuts of 1-3 dB, wide.

**Layer roles.** The stack is the band, and the "layers" of the lead are doublings:
| Part | Layers and their jobs | Label |
|---|---|---|
| **Lead (violin)** | alone for the tune; at climaxes doubled in thirds, sixths or octaves by a second violin, by its own double stops, or shadowed by cimbalom or accordion; the bow noise is its "air", the body modes at 275 and 470-540 Hz its warmth (docs/MANUAL.md) | [H] from this brief's roles |
| **Afterbeat (țiitură)** | guitar chops as the dry, percussive mid layer; accordion or cimbalom can double the afterbeat for width and sustain | [S] this brief ("Instruments and roles") |
| **Bass** | one bass, roots and fifths on the beats: the only low instrument besides the drum | [S] this brief |
| **Drum (tobă)** | one player, two layers by construction: the boom (60 Hz head) and the cymbal on top; the snare drum or claps on the afterbeats add the crack | [S] this brief |
| **Dancers** | claps, snaps, shouts: the room | [S] this brief |

**EQ map** (starting ranges, all [H] applications of the cited general guidance; confirm on the engine's instruments):
| Instrument | High-pass | Cut / control | Emphasise | Source of the range |
|---|---|---|---|---|
| Violin | 180-200 Hz (its lowest note, G3, is 196 Hz) | 200-500 Hz only if boxy with the guitar; harshness somewhere in 1-4 kHz, narrow and small | 2-4 kHz so it leads; air above 10 kHz | iZotope EQ cheat sheet (orchestral strings); Beat Kitchen (violins roll off below about 200 Hz); [P] strings |
| Acoustic guitar (chops) | 100-120 Hz (docs/MANUAL.md) | 200-400 Hz mud | 1.5-2.5 kHz presence; 8-12 kHz air sparingly (the chop is percussion) | iZotope (acoustic guitar) |
| Bass guitar | 30-40 Hz | 300-500 Hz mud | 40-120 Hz low end; 800 Hz-1 kHz definition (the finger) | iZotope (bass guitar) |
| Tobă, boom | 30-40 Hz | 200-500 Hz boxiness | 60-80 Hz, 100-200 Hz knock | iZotope (kick) |
| Tobă, cymbal; hats | 150-500 Hz | about 4 kHz harshness | 8-12 kHz | iZotope (cymbals) |
| Snare drum (tobă mică) | 80-120 Hz | 300-700 Hz boxiness and ring | 150-250 Hz body, 2-3.5 kHz | iZotope (snare) |
| Cimbalom | 100-150 Hz | 200-400 Hz | 2-5 kHz hammer, 8-12 kHz | iZotope (piano, acoustic guitar), applied |
| Accordion | 100-150 Hz | 300-600 Hz; reediness at 1-3 kHz against the violin | 1-3 kHz when it leads | [P] pads and strings, applied |
| Claps, snaps | 200-300 Hz | 400-800 Hz | 1-2 kHz snap, 2-8 kHz | docs/TRANCE.md "Claps" |
| Voice (shouts, a refrain) | this brief, "Mixing the voice" | | | |
| Reverb return (the plate the lăutari ask for) | 200-500 Hz | 300-600 Hz | low-pass at 6-12 kHz | [P]; Houghton, Sound On Sound 2022 |

**Glue** [H]: one shared short room or plate for the whole band, sent from every instrument in different amounts, is what makes five dry sources one band; a gentle mix-bus compressor (2:1, 1-2 dB: Beat Kitchen) at most.

**Where Spectre stands** [M] (session 010's project): violin, guitar, bass, tobă (four strokes), snare, snaps and claps, one track each; the layering is in the writing (double stops, the two motifs fusing). No stem analysis was run on 010 for this brief; run the clarity analysis proposed in PRODUCTION.md before any remix.

**How to build it in Spectre** (engine since 2026-11-25; docs/MANUAL.md "Production"). Set `"genre": "joc"`: the role presets are light (-1.5 dB cuts, no boosts). Stacks are for doublings, not for building sounds:
- *Climax doubling*: the violin line doubled at the octave by a cimbalom shadow, as layers of one stack: `{"layers": [{"name": "violin", "inst": {"type": "violin"}, "role": "lead"}, {"name": "shadow", "inst": {"type": "cimbalom", "hard": 0.5}, "role": "pluck", "octave": -1, "vel": 0.6, "offset_ms": 12, "gain_db": -6}]}`; use it only where the tune climbs (section `auto` on the stack mutes or fades it elsewhere).
- *The band as one*: violin, guitar, bass and tobă on a `band` bus with a gentle `comp` (2:1, 1-2 dB of reduction) and one short `room` return sent from every instrument (no hall).
- *No* `ott`, no `clip`, no air layer: the acoustic band is balanced by playing and orchestration (PRODUCTION.md, "Where not to carve").

## Era assessment of the master target (2026-11-25)
**What the current target is.** `joc` reuses the `rock` curve (Pestana et al. 2013, pop and rock number-one singles 1950-2010) at `eq` 0.7 and -11 LUFS: a stand-in, never measured on lăutar music.

**Measured** [M] (method, validation and limits in docs/TRANCE.md, section C; AcousticBrainz Bark-band data, medians, dB relative to each track's level at 510 Hz-2 kHz). Two yardsticks: the broad MusicBrainz tags `folk`, `balkan`, `romanian folk` (2,084 tracks 1995-2017, mostly not Romanian), and **100 recordings by Taraf de Haïdouks** (releases 1992-2007), the string taraf this brief already uses as its reference. For contrast, 125 recordings by Fanfare Ciocărlia (brass) and 44 by Mahala Raï Banda (a modern amplified band).
| Band (Hz, as analysed) | `folk` tags 2010-14 | Taraf de Haïdouks | Fanfare Ciocărlia | Mahala Raï Banda | `rock` curve | 010 Unison |
|---|---|---|---|---|---|---|
| 32-97 (bass, drum) | +5.6 | +7.9 | +7.9 | +9.7 | +6.2 | +7.6 |
| 97-140 | +4.5 | +5.8 | +4.9 | +6.3 | +9.1 | +8.8 |
| 140-183 | +3.8 | +2.4 | +2.4 | +3.9 | +8.2 | +6.4 |
| 183-291 | +7.5 | +5.2 | +5.6 | +6.0 | +9.2 | +10.0 |
| 5300-6400 | -11.8 | -11.8 | -8.3 | -5.7 | -7.3 | -9.5 |
| 7700-9500 | -11.9 | -17.7 | -10.3 | -6.9 | -9.8 | -13.5 |
| 9500-12000 | -13.8 | -20.3 | -12.6 | -9.1 | -12.3 | -17.6 |
| 12000-15500 | -17.9 | -20.8 | -16.2 | -10.9 | -16.6 | -22.6 |

- Estimated loudness of the Taraf recordings: median -13.2 LUFS (middle half -15.5 to -12.1), a little quieter than the -11 this brief uses.
- **The curve against the taraf:** `rock` asks for 3-6 dB more at 97-291 Hz and 4.5-8 dB more from 5.3 to 12 kHz than Taraf de Haïdouks' records have. An acoustic string band is leaner in the low mids and much darker on top than pop rock. Against a modern amplified band (Mahala Raï Banda) the same curve is 1.5-6 dB too *dark*: the two lăutar worlds are 9-11 dB apart above 7.7 kHz, which is the "cold" acoustic sound against the amplified one, in numbers.
- **010 Unison** follows the curve in the low mids (3-5 dB over the taraf at 97-291 Hz) and sits between the taraf and the folk tag on top: 2-6 dB brighter than Taraf de Haïdouks from 2 to 9.5 kHz, 1.6-4.7 dB darker than the `folk` tags above 7.7 kHz. For the dry acoustic reading the brief chose, its top is in the right place; its low mids are the borrowed curve's.
- **A current target.** *Interim* [M, fitted to the 100 Taraf recordings as in TRANCE.md C; adopted 2026-11-25 as `joc_taraf`, below]: 31.5 Hz -16.5, 40 -12, 50 -6, 63 -0.5, 80 +3, 100 +4, 125 +2, 160 +0.5, 200 0, 250 +1.5, 315 +1.5, 400 +2, 500 +2, 630 +2, 800 +1.5, 1k 0, 1.25k -1, 1.6k -1.5, 2k -3, 2.5k -4, 3.15k -6, 4k -8.5, 5k -11, 6.3k -13.5, 8k -17.5, 10k -20.5, 12.5k -21.5, 16k -28.5 (dB re 1 kHz). One band's records from 1992-2007, and the lăutar recordings as a set spread widely on top (middle half 8-11 dB wide above 6.4 kHz): use it lightly (`eq` 0.3-0.4 [H]) or only as a check. *Definitive:* the owner chooses which lăutar sound is meant (the acoustic taraf or today's wedding bands) and 20-30 recordings of it are measured locally (PRODUCTION.md "Era-appropriate targets").
- **Adopted (2026-11-25): `joc_taraf`**, the default target of `--genre joc` (103 recordings of Taraf de Haïdouks with data, releases 1993-2015), at `eq` 0.4: against the borrowed `rock` curve +2 to +4 dB at 40-80 Hz, -4 to -5 dB at 125-250 Hz, -3 to -7 dB from 4 kHz up. It stands for the acoustic taraf; a brief that means today's amplified wedding band should say so, and its target is still to be measured. It is the same measurement refit by `tools/refcurve.py` (which reproduces the medians above within 0.4 dB; curve, n, spread and validation in docs/MASTERING.md "Era targets", provenance in engine/genres.json); the released tracks keep their masters until the owner approves a remaster (`master --published` reproduces their settings).

Sources for these two sections: iZotope, EQ cheat sheet: https://izotope.com/en/learn/eq-cheat-sheet ; M. Houghton, How to achieve better separation in your mixes, Sound On Sound (2022): https://www.soundonsound.com/techniques/how-achieve-better-separation-your-mixes ; M. Senior, Q. What should I EQ to improve my muddy mixes?, Sound On Sound (2008): https://www.soundonsound.com/sound-advice/q-what-should-eq-improve-my-muddy-mixes ; a professional trance producer's EQ map (2026; docs/TRANCE.md); MusicBrainz search API and AcousticBrainz low-level data (CC0; https://acousticbrainz.org/), measured 2026-11-25; everything else in docs/PRODUCTION.md "Sources". Also: Thinkspace Education, Great mixing advice can ruin your orchestral mix: https://thinkspace.ac.uk/blog/great-mixing-advice-can-ruin-your-orchestral-mix/ ; Beat Kitchen, Orchestral mixing: https://beatkitchen.io/guides/orchestral/11-orchestral-mixing/

**Master settings per scene.** The measurements and the reasoning are in docs/ROMANIAN.md, "Mastering by subdivision". For a joc brief:
- **The acoustic taraf (this brief's default):** `joc_taraf`, `eq` 0.4, as now. **Loudness: a flagged contradiction.** The Configuration above sets -11 LUFS as "a choice inside a sourced range"; the measured taraf records sit at **-13.1** (middle half -15.5 to -12.1, 103 tracks) [M], so -11 is louder than three quarters of them. Research decides: **-13** for an acoustic taraf brief, -12 at most for a dance-floor version; in `engine/genres.json` since 2026-11-26 (the owner's decision; 010 has been remastered at -13).
- **A joc played by today's amplified wedding band, or a manele-flavoured joc:** `--target ro_fusion` (proposed), `eq` 0.5, -11 LUFS: the nearest measured amplified sound, 7-12 dB brighter above 5 kHz than the taraf [M, indirect: no wedding recordings were measured].
- **A joc played by a Moldavian fanfare:** `--target ro_fanfare` (proposed), `eq` 0.5, -12 LUFS [M, 105 tracks of one band].
- **A Transylvanian țigănește (slow csárdás) by a string trio:** `--target ro_transylvania_revival` (proposed, interim proxy), `eq` 0.3, -15 LUFS [M, 69 tracks of revival bands].

## Sources
- Wikipedia, "Romanian folk violin": https://en.wikipedia.org/wiki/Romanian_folk_violin (read via the mirror https://wiki.krisyotam.com/content/wikipedia_en_all_nopic_2026-03/Romanian_folk_violin)
- Wikipedia, "Lăutărească music": https://en.wikipedia.org/wiki/L%C4%83ut%C4%83reasc%C4%83_music (mirror: https://wiki.krisyotam.com/content/wikipedia_en_all_nopic_2026-03/L%C4%83ut%C4%83reasc%C4%83_music)
- Wikipedia, "Gypsy style": https://en.wikipedia.org/wiki/Gypsy_style
- Wikipedia, "Cobza": https://en.wikipedia.org/wiki/Cobza
- M. H. Beissinger, "Romani (Gypsy) Music-Making at Weddings in Post-Communist Romania", Folklorica 2007: https://journals.ku.edu/folklorica/article/view/3757
- Hiebert & Beissinger, lăutari in the 20th century, Musicology Today 50: https://musicologytoday.ro/50/MT50studiesHiebertBeissinger.pdf
- "Lăutărie Then and Now", The Attic: https://theatticmag.com/features/2409/l%C4%83ut%C4%83rie-then-and-now%3A-inside-romania's-romani-musical-heritage.html
- RomArchive, "Manele": https://www.romarchive.eu/en/music/balkan/manele/
- "Dans Țigănesc Rar, Dans Țigănesc Repede" (dance notes, Muntenia): https://socalfolkdance.org/dances/D/Dans_Tiganesc_Rar-Dans_Tignanesc_Repede.pdf
- Hungaricana / ZTI folk music archive, "joc ţigănesc", Ördöngösfüzes 1972: https://zti.hungaricana.hu/en/82189
- BabaYaga Music, Romanian music (primaș, contra, bowing): https://www.babayagamusic.com/Music/romanian-music.htm
- eliznik, Romanian percussion: https://eliznik.org.uk/traditions-in-romania/traditional-music/percussion/
- Types of ornaments in traditional instrumental music (abstract): https://doaj.org/article/dc854ca39618413bb55220b1448e4ba0
- R. Timmers & P. Desain, "Vibrato: questions and answers from musicians and science" (2003): https://www.mcg.uva.nl/mmm-2003/papers/mmm-35/mmm-35.html
- AcousticBrainz (Taraf de Haïdouks, length and estimated tempo): https://acousticbrainz.org/14c059d4-b4ff-4072-b80e-cf2ea445dfcc (A la Turk), https://acousticbrainz.org/784f3c92-fb0f-45ce-a71b-47453ccbb375 (Turceasca a lu Kalo), https://acousticbrainz.org/c2258465-e8f4-450f-89c2-6f0854a07fe2 (Leliță cîrciumăreasă), https://acousticbrainz.org/5054d66c-9bb2-413d-aaf5-9e3877b3f7c8 (Turceasca), https://acousticbrainz.org/4ae7b894-a617-44ec-a017-0b1a47325f59 (Sîrba), https://acousticbrainz.org/5871fb81-9c68-4f38-908c-c22dfc6d9e86 (Tot taraful), https://acousticbrainz.org/05708f12-d794-45f4-9249-564f22a4ff00 (Azi eram frumoasă jună)
- Mastering: Sage Audio, https://www.sageaudio.com/articles/mastering-for-folk-music ; RoEx, https://www.roexaudio.com/blog/what-lufs-should-i-master-at ; iZotope 2024, https://www.izotope.com/en/learn/mastering-trends ; Pestana et al. 2013, https://joshreiss.github.io/documents/2013/Pestana%20Ma%20Reiss%20-%20AES135.pdf
- Violin acoustics (engine): J. Woodhouse, "The acoustics of the violin: a review", Rep. Prog. Phys. 2014: https://core.ac.uk/download/42337723.pdf (Helmholtz motion, the friction-curve bowed-string model, the Schelleng force limits, flattening); C. Gough, violin modes, Acoustics Today: https://acousticstoday.org/supplementary-text-violinacoustics-colin-e-gough/ (A0 below the 300 Hz Helmholtz frequency, the breathing mode B1 at about 430-560 Hz with the sound post); the bridge "typically has strong resonances around 3000 and 6000 Hz": https://caml.music.mcgill.ca/~gary/618/week5/node4.html ; the waveguide follows Smith's bowed string as implemented in the STK `Bowed` class (Cook & Scavone).
- The reference score: "Joc țigănesc - Tutorial", arranged by ViolinSAcademy (MusicXML, supplied for style only; not in the repo, not to be copied).
