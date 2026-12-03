# v2 librarian: third-party instruments for every genre role

Research for docs/V2.md section 8, 2026-11-30. Nothing was downloaded into the repo; only licence pages, READMEs, file listings and HTTP headers were read. Machine-readable twin: `instrument-research.json` in this folder. Section 9 adds the librarians' measured outcomes (2026-12-01), which supersede the rankings of section 3 where they disagree.

**Rule applied** (V2 8.2 and 12): CC0, public domain, CC BY and permissive licences that allow released music are allowed. NC, ND and unclear terms are rejected. Each licence below is quoted from the source page or from the licence file inside the official repository; where only an index stated it, the library is marked unverified or rejected.

## 1. Findings in short

1. **The clean-licence core is seven sources**: Karoryfer free libraries (CC0), Versilian VSCO 2 CE and VCSL (CC0), FreePats (CC0), Salamander Grand (CC BY 3.0, public domain per its author since 2022), DrumGizmo kits and Naked Drums (CC BY 4.0), University of Iowa MIS (no restrictions), MuseScore General (MIT) as the General MIDI fallback.
2. **Sonatina Symphonic Orchestra: rejected.** CC Sampling Plus 1.0 is not NC for the music (it allows sampling "for commercial or noncommercial purposes"), but it says "You may not use this work to advertise for or promote anything but the work you create from it", lets the library itself be copied only non-commercially, and was retired by Creative Commons in 2011. That is a commercial-use restriction of the kind the no-NC rule exists to avoid. Virtual Playing Orchestra contains it and is rejected too. The owner may overrule; VSCO 2 CE, VCSL and Iowa cover the same roles.
3. **The jazz tenor sax does have clean third-party options**, contrary to the V2 guess: MTG Solo Sax (CC BY 4.0, all four saxes), VCSL Tenor Saxophone (CC0), FreePats Tenor Saxophone (CC0, built from VCSL). They are sustained-note sets with 2 velocity layers and no legato, so the expectation is that the own `sax` stays the lead and the samples serve sections. The A/B decides.
4. **Corrections to the V2 8.2 table**: DrumGizmo kits are CC BY 4.0 as stated, with fixed attribution wording ("Drum samples provided by DrumGizmo.org"). MuseScore General and FluidR3 are MIT as stated. Salamander is CC BY 3.0 on its mirrors and public domain per its author. The sfzinstruments index is wrong on three entries: Etherealwinds Harp II CE is CC BY 4.0 (not CC0), Northern Trumpets is now paid, SM Drums has no licence on its own page.
5. **Roles with nothing acceptable** stay on our own synth: every electronic role and drum machine, cimbalom, kokle, bandura, cobza, taragot, trembita, lira, celesta, taiko ensembles, choir, steel-string guitar, flugelhorn/cornet/euphonium. The nai (pan flute) has neither a good sample nor an own synth: a gap.
6. **Not verified**: OpenAIR (site returned 503 all session) and guitar-cabinet IRs. Release-asset file names for VCSL and VSCO 2 CE could not be read (github.com HTML is blocked from this session); git clone and raw per-file URLs work and are what `refs-chamber-*` already use.

## 2. Libraries

### Accepted

#### Salamander Grand Piano V3 (`salamander_grand`)
- Author: Alexander Holm. Version: V3+2020-06-02 (FreePats build). Format: SFZ + FLAC 48k/24 (also WAV, SF2). Size: 742 MB.
- Licence: **CC-BY-3.0 (author declared public domain 2022-03-04)**. Source: https://freepats.zenvoid.org/Piano/acoustic-grand-piano.html ; https://rytmenpinne.wordpress.com/2022/03/04/good-news-everyone/
- Quote: FreePats: "Creative Commons Attribution 3.0 license." Author blog 2022-03-04: "I've decided to public domain all my sampled instruments! yay! They are all yours now and you may do whatever you wish!" archive.org item metadata still says CC BY 3.0.
- Attribution: Salamander Grand Piano V3 by Alexander Holm (CC BY 3.0; since 2022 public domain per the author). Credit kept as a courtesy and because the mirrors still state CC BY.
- Redistributable (private mirror): yes
- Download: https://freepats.zenvoid.org/Piano/SalamanderGrandPiano/SalamanderGrandPiano-SFZ+FLAC-V3+20200602.tar.gz ; https://archive.org/download/SalamanderGrandPianoV3/SalamanderGrandPianoV3_48khz24bit.tar.bz2
- Content: Yamaha C5; 16 velocity layers, sampled in minor thirds; hammer-noise releases (1 layer, chromatic); string-resonance releases (3 layers); pedal noises. No round robins.
- Quality: The reference free grand; the base of most free piano builds (sfzinstruments remap, Accurate-Salamander retune). Bright, close AB pair; needs EQ/felt preset for ballads. Hilbricht FOSS list: recommended.
- Roles: piano

#### Upright Piano KW (`upright_kw`)
- Author: FreePats (Gonzalo, Roberto). Version: 2022-02-21. Format: SFZ+FLAC / SFZ+WAV / SF2. Size: 32 MB.
- Licence: **CC0-1.0**. Source: https://freepats.zenvoid.org/Piano/acoustic-grand-piano.html
- Quote: "Published under the terms of the Creative Commons CC0 1.0 public domain dedication."
- Attribution: none required
- Redistributable (private mirror): yes
- Download: https://freepats.zenvoid.org/Piano/UprightPianoKW/UprightPianoKW-SFZ+FLAC-20220221.7z
- Content: Kawai upright, 2 velocity layers, stereo, bass notes looped.
- Quality: Recorded with a Zoom H1 in a living room: character/lo-fi upright, not a studio piano. Fits hip hop and folk colour.
- Roles: piano_upright

#### Versilian Community Sample Library (VCSL) (`vcsl`)
- Author: Versilian Studios LLC (Sam Gossner). Version: 1.2.2-RC (tag v1.2.2-RC). Format: WAV 44.1/48k + SFZ. Size: 4000 MB.
- Licence: **CC0-1.0**. Source: https://github.com/sgossner/VCSL
- Quote: README: "This collection is under a Creative Commons 0 license. Essentially it's Public Domain- you can do whatever you want with these sounds (even make commercial software), no royalties, no credit, no special terms." LICENSE file: CC0 1.0 Universal.
- Attribution: none required
- Redistributable (private mirror): yes
- Download: https://github.com/sgossner/VCSL (git clone, or per-file https://raw.githubusercontent.com/sgossner/VCSL/<commit>/<path>, as refs-chamber-vcsl already does) ; https://github.com/sgossner/VCSL/releases (SFZ build; asset name not confirmed: github.com HTML is blocked from this session)
- Content: README: "most articulations only have a single round robin and two to three velocity layers". Verified in the tree: Tenor Saxophone (non-vibrato, vibrato, staccato; 2 layers), Saxello, recorders (S/A/T/B), ocarinas, pipe organ + Renaissance organ, harmonicas, concert harp, folk harp, psaltery (bowed and plucked), Steinway B + Kawai grands, Knight + Yamaha uprights, 5 harpsichords, vibraphone, marimba, xylophone, glockenspiel, tubular bells (3), hand chimes, Nepalese hand bells, sleigh bells, timpani (2), bass drums (3), snares, toms, cymbals, congas, bongos, darbuka, frame drum, cajon, claves, guiro, cabasa, cowbells, shakers, tambourines, triangles, agogo, mark tree, bell tree.
- Quality: Consistent mid-close recordings, thin on layers by design. The widest clean-licence source there is; best for percussion, mallets, harp, keys.
- Roles: tenor_sax, vibraphone, marimba, glockenspiel, tubular_bells, hand_chimes, sleigh_bells, harp, folk_harp, psaltery, organ_pipe, recorder, timpani, orch_bass_drum, latin_percussion, darbuka, frame_drum, aux_percussion, harpsichord, piano

#### VS Chamber Orchestra 2: Community Edition (`vsco2ce`)
- Author: Versilian Studios LLC (Sam Gossner, Simon Dalzell). Version: 1.1.0 (SFZ), samples 2.1.1. Format: WAV 44.1k 16/24-bit; SFZ branch. Size: 2300 MB.
- Licence: **CC0-1.0**. Source: https://versilian-studios.com/vsco-community/ ; https://github.com/sgossner/VSCO-2-CE
- Quote: "The library is under a Creative Commons 0 (i.e. public domain) license." "Licensed under CC0 (Creative Commons Zero) you can do whatever you want with these samples." LICENSE file: CC0 1.0 Universal.
- Attribution: none required
- Redistributable (private mirror): yes
- Download: https://github.com/sgossner/VSCO-2-CE (master = WAV, branch SFZ / tag 1.1.0 = SFZ; git clone or raw per file)
- Content: Verified in the tree. Strings: violin, viola, cello SECTIONS (sus vib, spiccato, pizz, tremolo); SOLO violin (arco vib, spic, pizz, trem); SOLO contrabass (sus vib, sus non-vib, spic, pizz, trem). Brass (solo): trumpet (sus, sus vib, stac, straight mute, harmon mute), horn (sus, stac, mute), tenor trombone (sus, vib, stac), "old" trombone (sustain, short, vibrato, falls, buzz), tuba (sus, stac). Woodwinds (solo): flute (sus NV, sus vib, exp vib, stac), oboe, clarinet, bassoon, piccolo. Harp, organ (loud/quiet), 2 uprights, timpani (hits + rolls), glockenspiel, xylophone, marimba, tubular bells, orchestral and VSCO 1 percussion (snares, bass drums, toms, cymbals, gong, congas, claves, guiro, cowbell, tambourine, triangle, sleigh bells). Mostly 2-3 dynamics, 1-2 round robins, sampled in thirds or wider.
- Quality: The only complete CC0 orchestra (Hilbricht: "the only orchestra library that exists under our conditions"). Dry, small-room; honest but sparse: no legato, no bass section, no section brass. Trumpet falls/mutes are a real asset for jazz.
- Roles: strings_section, solo_violin, solo_contrabass, trumpet, trumpet_muted, horn, trombone, tuba, flute, oboe, clarinet, bassoon, piccolo, harp, organ_pipe, timpani, glockenspiel, xylophone, marimba, tubular_bells, orch_percussion, latin_percussion, sleigh_bells

#### University of Iowa Musical Instrument Samples (MIS) (`iowa_mis`)
- Author: Lawrence Fritts, University of Iowa Electronic Music Studios. Version: 1997-2014 sets. Format: AIFF single notes (16/44.1 mono; 24/96 stereo from 2011), no mapping. Size: varies / not measured.
- Licence: **Custom: free without restrictions**. Source: https://theremin.music.uiowa.edu/MIS.html
- Quote: "Since 1997, these recordings have been freely available on this website and may be downloaded and used for any projects, without restrictions."
- Attribution: none required
- Redistributable (private mirror): yes
- Download: https://theremin.music.uiowa.edu/MIS.html (per-instrument pages; files under https://theremin.music.uiowa.edu/sound%20files/...)
- Content: Every chromatic note at pp / mf / ff; strings arco and pizz per string; winds with and without vibrato. Verified on the index: Bb soprano sax, Eb alto sax, Bb trumpet, tenor and bass trombone; also horn, tuba, flutes, oboe, clarinets, bassoon, violin, viola, cello, double bass, piano, vibraphone, marimba, xylophone, bells, crotales, cymbals. No round robins. Needs our own SFZ mapping.
- Quality: Anechoic chamber (piano excepted): very clean, dead dry, needs a room. Used in 270+ research papers; the engine's jazz and chamber synths are already fitted to it. Three true dynamics per note is more than VSCO/VCSL give.
- Roles: alto_sax, soprano_sax, trumpet, trombone, bass_trombone, horn, tuba, flute, clarinet, oboe, bassoon, solo_violin, solo_viola, solo_cello, solo_contrabass, upright_bass, piano, vibraphone, marimba
- Note: No tenor or baritone sax in MIS.

#### DRSKit (DrumGizmo) (`drskit`)
- Author: DrumGizmo team (Lars Muldjord, Bent Bisballe Nyeng and others). Version: 2.1 (DrumGizmo format); 1.0 SFZ port. Format: DrumGizmo XML + multichannel WAV (13 ch); SFZ port FLAC. Size: 2803 MB.
- Licence: **CC-BY-4.0**. Source: https://drumgizmo.org/wiki/doku.php?id=kits:drskit
- Quote: "The DRSKit drumkit source files are released under the Creative Commons Attribution 4.0 International License. When the samples are used in a composition, any context in which other credits (e.g. to performers) are presented must include an attribution."
- Attribution: Drum samples provided by DrumGizmo.org (DRSKit, CC BY 4.0).
- Redistributable (private mirror): yes
- Download: https://drumgizmo.org/kits/DRSKit/DRSKit2_1.zip ; https://github.com/sfzinstruments/DrumGizmo.DRSKit (SFZ port, 754 MB, git clone)
- Content: "usable for everything from jazz to rock"; 13 microphones (close, overheads, ambience); many hits per drum with power-ranked velocity selection; SFZ port has Full / No whiskers / Whiskers-only kits ("whiskers" = brushes).
- Quality: Unprocessed multi-mic kit, mixed like a real one. One of the two free kits with brushes. The SFZ port is what sfizz can play; the native format needs DrumGizmo.
- Roles: drum_kit_jazz, drum_kit_brushes, drum_kit_rock

#### MuldjordKit (DrumGizmo) (`muldjordkit`)
- Author: Lars Muldjord / DrumGizmo. Version: 3.0; FreePats stereo SFZ 2020-10-18. Format: DrumGizmo (16 ch); SFZ/SF2 stereo (FreePats). Size: 2537 MB.
- Licence: **CC-BY-4.0**. Source: https://drumgizmo.org/wiki/doku.php?id=kits:muldjordkit
- Quote: "The MuldjordKit drumkit source files are released under the Creative Commons Attribution 4.0 International License. Attribution requirement as per January 2021: When used in compositions, attribution must be made in the album credits (or similar album liner notes) as 'Drum samples provided by DrumGizmo.org'."
- Attribution: Drum samples provided by DrumGizmo.org
- Redistributable (private mirror): yes
- Download: https://drumgizmo.org/kits/MuldjordKit/MuldjordKit3.zip ; https://github.com/freepats/muldjordkit/releases/download/2020-10-18/MuldjordKit-SFZ+WAV-20201018.7z
- Content: Tama Superstar; 2 kicks, toms, snare, hats, 2 rides, crashes, china; velocity layers and randomised hits.
- Quality: "a metal or rock kit" (port README). Hard-hit, good for pop/rock, wrong for jazz.
- Roles: drum_kit_rock

#### Naked Drums (SFZ) (`naked_drums`)
- Author: Wilkinson Audio; SFZ by kinwie. Version: SFZ v2 port. Format: SFZ + FLAC 44.1k. Size: 1300 MB.
- Licence: **CC-BY-4.0**. Source: https://github.com/sfzinstruments/WilkinsonAudio.NakedDrums
- Quote: README: "This work is licensed under a Creative Commons Attribution 4.0 International License." LICENSE: Attribution 4.0 International.
- Attribution: Naked Drums by Wilkinson Audio, SFZ version by kinwie (CC BY 4.0).
- Redistributable (private mirror): yes
- Download: https://github.com/sfzinstruments/WilkinsonAudio.NakedDrums (git clone)
- Content: "10 round-robins, up to 5 velocity layers and several mic layers (Direct, OH, Close room, Far rooms, Mid-side and Wide OH)". Yamaha Recording Custom; 2 snares, 5 toms, 2 crashes, 2 chinas, 2 splashes, ride (bow + bell), variable hi-hat.
- Quality: The deepest round-robin count of any free kit: best pick for pop/rock realism.
- Roles: drum_kit_rock, drum_kit_pop

#### Virtuosity Drums (`virtuosity_drums`)
- Author: Karoryfer Samples (D. Smolken and collaborators). Version: 0.925. Format: SFZ + WAV. Size: 1227 MB.
- Licence: **CC0-1.0**. Source: https://shop.karoryfer.com/pages/free-samples
- Quote: "All our free sample libraries are under a Creative Commons Zero license. Older downloads may include a less permissive license, but we changed that and now they are all CC0." (https://shop.karoryfer.com/pages/free-samples); repo LICENSE = CC0 1.0 Universal
- Attribution: none required
- Redistributable (private mirror): yes
- Download: https://github.com/sfzinstruments/virtuosity_drums/releases/download/v0.925/Virtuosity_Drums_v0.925.zip
- Content: Jazz kit played with sticks. Kick (snares on/off); snare: centre, off-centre, rimshot, stickshot, cross-stick, hand-muted, flam, buzz, continuous roll; 2 toms; hi-hat closed / half / 3/4 / open / pedal / splash; ride normal + bell, flat ride, crash, sizzle crash; aux percussion (cowbell, vibraslap, bongos, congas, tumba, timbales). "Up to 36 Dynamic Layers" on drums (wave technique, no round robins); cymbals: discrete layers x 4 round robins; 6 mixable mic positions.
- Quality: Source page: "open source (Creative Commons 0) contemporary Jazz drum kit library, performed with sticks ... recorded in the style of a live recording". The best-fitting free kit for the jazz genres. No brushes.
- Roles: drum_kit_jazz, latin_percussion
- Note: Published by Versilian Studios with Karoryfer; source page https://versilian-studios.com/virtuosity-drums/ states CC0.

#### Swirly Drums (`swirly_drums`)
- Author: Karoryfer Samples (D. Smolken and collaborators). Version: 1.104. Format: SFZ + WAV. Size: 869 MB.
- Licence: **CC0-1.0**. Source: https://shop.karoryfer.com/pages/free-samples
- Quote: "All our free sample libraries are under a Creative Commons Zero license. Older downloads may include a less permissive license, but we changed that and now they are all CC0." (https://shop.karoryfer.com/pages/free-samples); repo LICENSE = CC0 1.0 Universal (no LICENSE file found at the repo root; the vendor statement covers it)
- Attribution: none required
- Redistributable (private mirror): yes
- Download: https://github.com/sfzinstruments/karoryfer.swirly-drums/releases/download/v1.104/Swirly.Drums_1104.zip
- Content: Brushes only ("No, nothing here is played with sticks"): snare centre, edge, dig, long and short stir, long and short flutter; hi-hat at 6 openness degrees, chick, splash; ride, crashes, splash, china; 5 toms; 20" marching kick and cajon kick; cowbell, djembe, darbuka, bongos. 4,700+ samples.
- Quality: A punk/indie kit by design, not a jazz kit, but the only free library with real brush stirs (the sustained swish a jazz ballad needs).
- Roles: drum_kit_brushes, darbuka

#### Big Rusty Drums (`big_rusty`)
- Author: Karoryfer Samples (D. Smolken and collaborators). Version: 1.100. Format: SFZ + WAV. Size: 620 MB.
- Licence: **CC0-1.0**. Source: https://shop.karoryfer.com/pages/free-samples
- Quote: "All our free sample libraries are under a Creative Commons Zero license. Older downloads may include a less permissive license, but we changed that and now they are all CC0." (https://shop.karoryfer.com/pages/free-samples); repo LICENSE = CC0 1.0 Universal
- Attribution: none required
- Redistributable (private mirror): yes
- Download: https://github.com/sfzinstruments/karoryfer.big-rusty-drums/releases/download/v1.100/Big_Rusty_Drums_1100.zip
- Content: Oversized 1980s Polish kit; multi-mic; sticks.
- Quality: Big, roomy rock character.
- Roles: drum_kit_rock

#### Gogodze Phu Vol II (`gogodze2`)
- Author: Karoryfer Samples (D. Smolken and collaborators). Version: 1.001. Format: SFZ + WAV. Size: 140 MB.
- Licence: **CC0-1.0**. Source: https://shop.karoryfer.com/pages/free-samples
- Quote: "All our free sample libraries are under a Creative Commons Zero license. Older downloads may include a less permissive license, but we changed that and now they are all CC0." (https://shop.karoryfer.com/pages/free-samples); repo LICENSE = CC0 1.0 Universal
- Attribution: none required
- Redistributable (private mirror): yes
- Download: https://github.com/sfzinstruments/karoryfer.gogodze-phu-vol-ii/releases/download/v1.001/Karoryfer_Gogodze_Phu_vol_II.v1.001.zip
- Content: Variable-fidelity kit (lo-fi to hi-fi control).
- Quality: Suits boom-bap / lo-fi hip hop drums.
- Roles: drum_kit_lofi

#### Gogodze Phu Vol I (`gogodze1`)
- Author: Karoryfer Samples (D. Smolken and collaborators). Version: 1.001. Format: SFZ + WAV. Size: 31 MB.
- Licence: **CC0-1.0**. Source: https://shop.karoryfer.com/pages/free-samples
- Quote: "All our free sample libraries are under a Creative Commons Zero license. Older downloads may include a less permissive license, but we changed that and now they are all CC0." (https://shop.karoryfer.com/pages/free-samples); repo LICENSE = CC0 1.0 Universal
- Attribution: none required
- Redistributable (private mirror): yes
- Download: https://github.com/sfzinstruments/karoryfer.gogodze-phu-vol-i/releases/download/v1.001/Karoryfer.Gogodze_Phu_vol_I.v1.001.zip
- Content: Five Ghanaian bobobo drums (2 articulations each, finger rolls with dynamics control) and a cajon; tune +-1 octave.
- Quality: Low hand drums; tuned down they stand in for cinematic ensemble drums.
- Roles: cinematic_drums, hand_drums

#### Meatbass (`meatbass`)
- Author: Karoryfer Samples (D. Smolken and collaborators). Version: 1.001. Format: SFZ + WAV. Size: 255 MB.
- Licence: **CC0-1.0**. Source: https://shop.karoryfer.com/pages/free-samples
- Quote: "All our free sample libraries are under a Creative Commons Zero license. Older downloads may include a less permissive license, but we changed that and now they are all CC0." (https://shop.karoryfer.com/pages/free-samples); repo LICENSE = CC0 1.0 Universal
- Attribution: none required
- Redistributable (private mirror): yes
- Download: https://github.com/sfzinstruments/karoryfer.meatbass/releases/download/v1.001/Karoryfer.Meatbass.v1.001.zip
- Content: 1958 Otto Rubner double bass. Pizzicato: 4 velocity layers x 4 round robins, plus percussive noises; arco: mod-wheel dynamics, or 3 or 5 velocity layers, 2 round robins; looped and unlooped sustains.
- Quality: Bedroom Producers Blog: "more consistent, cleaner and warmer sounding" than the earlier D. Smolken bass. The standard free jazz upright.
- Roles: upright_bass, solo_contrabass

#### Sneakybass (`sneakybass`)
- Author: Karoryfer Samples (D. Smolken and collaborators). Version: 1.000. Format: SFZ + WAV. Size: 341 MB.
- Licence: **CC0-1.0**. Source: https://shop.karoryfer.com/pages/free-samples
- Quote: "All our free sample libraries are under a Creative Commons Zero license. Older downloads may include a less permissive license, but we changed that and now they are all CC0." (https://shop.karoryfer.com/pages/free-samples); repo LICENSE = CC0 1.0 Universal
- Attribution: none required
- Redistributable (private mirror): yes
- Download: https://github.com/sfzinstruments/karoryfer.sneakybass/releases/download/v1.000/Sneakybass_v1.000.zip
- Content: Same bass as Meatbass, pizzicato at very quiet dynamics.
- Quality: A soft layer under Meatbass for ballads.
- Roles: upright_bass

#### Ergo electric upright bass (`ergo_eub`)
- Author: Karoryfer Samples (D. Smolken and collaborators). Version: 1.001. Format: SFZ + WAV. Size: 201 MB.
- Licence: **CC0-1.0**. Source: https://shop.karoryfer.com/pages/free-samples
- Quote: "All our free sample libraries are under a Creative Commons Zero license. Older downloads may include a less permissive license, but we changed that and now they are all CC0." (https://shop.karoryfer.com/pages/free-samples); repo LICENSE = CC0 1.0 Universal
- Attribution: none required
- Redistributable (private mirror): yes
- Download: https://github.com/sfzinstruments/karoryfer.ergo/releases/download/v1.001/Karoryfer.Ergo_EUB.v1.001.zip
- Content: Electric upright (piezo): pizzicato and arco, round robins.
- Quality: Close to the "baby bass" of salsa and Latin pop.
- Roles: baby_bass, upright_bass

#### Shinyguitar (`shinyguitar`)
- Author: Karoryfer Samples (D. Smolken and collaborators). Version: 1.002. Format: SFZ + WAV. Size: 368 MB.
- Licence: **CC0-1.0**. Source: https://shop.karoryfer.com/pages/free-samples
- Quote: "All our free sample libraries are under a Creative Commons Zero license. Older downloads may include a less permissive license, but we changed that and now they are all CC0." (https://shop.karoryfer.com/pages/free-samples); repo LICENSE = CC0 1.0 Universal
- Attribution: none required
- Redistributable (private mirror): yes
- Download: https://github.com/sfzinstruments/karoryfer.shinyguitar/releases/download/v1.002/Karoryfer.Shinyguitar.v1.002.zip
- Content: Archtop guitar played by D. Smolken; sustained notes with velocity layers and round robins, release noises.
- Quality: README: "It contains samples of an archtop guitar". The only free archtop: the jazz comping guitar.
- Roles: archtop_guitar

#### Black And Green Guitars (`black_green_guitars`)
- Author: Karoryfer Samples (D. Smolken and collaborators). Version: 1.000. Format: SFZ + WAV. Size: 482 MB.
- Licence: **CC0-1.0**. Source: https://shop.karoryfer.com/pages/free-samples
- Quote: "All our free sample libraries are under a Creative Commons Zero license. Older downloads may include a less permissive license, but we changed that and now they are all CC0." (https://shop.karoryfer.com/pages/free-samples); repo LICENSE = CC0 1.0 Universal
- Attribution: none required
- Redistributable (private mirror): yes
- Download: https://github.com/sfzinstruments/karoryfer.black-and-green-guitars/releases/download/v1.000/Karoryfer_Black_And_Green_Guitars_1000.zip
- Content: Two hollowbody electrics (Gretsch Anniversary, Hofner Club), recorded direct.
- Quality: Clean hollowbody tone for pop/rock and jazz-adjacent parts; needs our amp/cab stage.
- Roles: electric_guitar_clean, archtop_guitar

#### Emilyguitar (`emilyguitar`)
- Author: Karoryfer Samples (D. Smolken and collaborators). Version: 1.001. Format: SFZ + WAV. Size: 104 MB.
- Licence: **CC0-1.0**. Source: https://shop.karoryfer.com/pages/free-samples
- Quote: "All our free sample libraries are under a Creative Commons Zero license. Older downloads may include a less permissive license, but we changed that and now they are all CC0." (https://shop.karoryfer.com/pages/free-samples); repo LICENSE = CC0 1.0 Universal
- Attribution: none required
- Redistributable (private mirror): yes
- Download: https://github.com/sfzinstruments/karoryfer.emilyguitar/releases/download/v1.001/Karoryfer.Emilyguitar.v1.001.zip
- Content: Electric guitar recorded direct: 4 velocity layers x 3 round robins, release samples (4 RR), noises (5 RR); muted notes; power/minor/major barre chords by keyswitch.
- Quality: General-purpose DI guitar; feed it to the engine amp.
- Roles: electric_guitar_clean, electric_guitar_dist

#### Growlybass (`growlybass`)
- Author: Karoryfer Samples (D. Smolken and collaborators). Version: 1.002. Format: SFZ + WAV. Size: 168 MB.
- Licence: **CC0-1.0**. Source: https://shop.karoryfer.com/pages/free-samples
- Quote: "All our free sample libraries are under a Creative Commons Zero license. Older downloads may include a less permissive license, but we changed that and now they are all CC0." (https://shop.karoryfer.com/pages/free-samples); repo LICENSE = CC0 1.0 Universal
- Attribution: none required
- Redistributable (private mirror): yes
- Download: https://github.com/sfzinstruments/karoryfer.growlybass/releases/download/v1.002/Karoryfer.Growlybass.v1.002.zip
- Content: Squier Jazz bass, picked, DI: sustains 4 velocity layers x 4 round robins; staccato and releases 5 RR; pick scrapes.
- Quality: Solid rock/pop electric bass.
- Roles: electric_bass

#### Black And Blue Basses (`black_blue_basses`)
- Author: Karoryfer Samples (D. Smolken and collaborators). Version: 1.002. Format: SFZ + WAV. Size: 1009 MB.
- Licence: **CC0-1.0**. Source: https://shop.karoryfer.com/pages/free-samples
- Quote: "All our free sample libraries are under a Creative Commons Zero license. Older downloads may include a less permissive license, but we changed that and now they are all CC0." (https://shop.karoryfer.com/pages/free-samples); repo LICENSE = CC0 1.0 Universal (no LICENSE file found at the repo root; the vendor statement covers it)
- Attribution: none required
- Redistributable (private mirror): yes
- Download: https://github.com/sfzinstruments/karoryfer.black-and-blue-basses/releases/download/v1.002/Black_And_Blue_Basses_1002.zip
- Content: Two 5-string bass guitars.
- Quality: Largest free electric bass set; low B for modern pop.
- Roles: electric_bass

#### Weresax (`weresax`)
- Author: Karoryfer Samples (D. Smolken and collaborators). Version: 1.003. Format: SFZ + WAV. Size: 198 MB.
- Licence: **CC0-1.0**. Source: https://shop.karoryfer.com/pages/free-samples
- Quote: "All our free sample libraries are under a Creative Commons Zero license. Older downloads may include a less permissive license, but we changed that and now they are all CC0." (https://shop.karoryfer.com/pages/free-samples); repo LICENSE = CC0 1.0 Universal
- Attribution: none required
- Redistributable (private mirror): yes
- Download: https://github.com/sfzinstruments/karoryfer.weresax/releases/download/v1.003/Karoryfer.Weresax.v.1.003.zip
- Content: Alto saxophone, chromatic, 256 samples; vibrato engine with nine parameters, breath-noise and mic-blend controls.
- Quality: Scripted vibrato rather than recorded phrasing; section use and A/B candidate.
- Roles: alto_sax

#### Bear Sax (`bear_sax`)
- Author: Karoryfer Samples (D. Smolken and collaborators). Version: 1.004. Format: SFZ + WAV. Size: 131 MB.
- Licence: **CC0-1.0**. Source: https://shop.karoryfer.com/pages/free-samples
- Quote: "All our free sample libraries are under a Creative Commons Zero license. Older downloads may include a less permissive license, but we changed that and now they are all CC0." (https://shop.karoryfer.com/pages/free-samples); repo LICENSE = CC0 1.0 Universal
- Attribution: none required
- Redistributable (private mirror): yes
- Download: https://github.com/sfzinstruments/karoryfer.bear-sax/releases/download/v1.004/Karoryfer.Bear_Sax.v1.004.zip
- Content: 1926 Conn baritone sax: sustain, marcato, staccato, subtone, growl (keyswitched); CC1 dynamics on sustains; fingering and breath noises.
- Quality: The only free sax with subtone and growl; anchors a big-band sax section.
- Roles: baritone_sax

#### War Tuba (`war_tuba`)
- Author: Karoryfer Samples (D. Smolken and collaborators). Version: 1.002. Format: SFZ + WAV. Size: 109 MB.
- Licence: **CC0-1.0**. Source: https://shop.karoryfer.com/pages/free-samples
- Quote: "All our free sample libraries are under a Creative Commons Zero license. Older downloads may include a less permissive license, but we changed that and now they are all CC0." (https://shop.karoryfer.com/pages/free-samples); repo LICENSE = CC0 1.0 Universal
- Attribution: none required
- Redistributable (private mirror): yes
- Download: https://github.com/sfzinstruments/karoryfer.war-tuba/releases/download/v1.002/Karoryfer_War_Tuba_v1002.zip
- Content: Tuba: staccatissimo, staccato, sustain (CC dynamics), valve and breath noises.
- Quality: Folk-punk player; good for fanfare (Romanian brass) and carol bass.
- Roles: tuba

#### Karoryfer x bigcat Cello (`bigcat_cello`)
- Author: Karoryfer Samples (D. Smolken and collaborators). Version: 1.001. Format: SFZ + WAV. Size: 133 MB.
- Licence: **CC0-1.0**. Source: https://shop.karoryfer.com/pages/free-samples
- Quote: "All our free sample libraries are under a Creative Commons Zero license. Older downloads may include a less permissive license, but we changed that and now they are all CC0." (https://shop.karoryfer.com/pages/free-samples); repo LICENSE = CC0 1.0 Universal
- Attribution: none required
- Redistributable (private mirror): yes
- Download: https://github.com/sfzinstruments/karoryfer-bigcat.cello/releases/download/v1.001/Karoryfer_Bigcat_cello.v1.001.zip
- Content: Solo cello: sustain, staccato, scripted marcato, pizzicato; velocity or mod-wheel dynamics.
- Quality: Fills the solo cello gap VSCO 2 CE leaves (it has only a cello section).
- Roles: solo_cello

#### FreePats Tenor Saxophone (`freepats_tenor_sax`)
- Author: FreePats (from VCSL samples). Version: 2020-07-17. Format: SFZ+WAV / SF2. Size: 40 MB.
- Licence: **CC0-1.0**. Source: https://freepats.zenvoid.org/Reed/saxophone.html
- Quote: "Made with samples of the Versilian Community Sample Library ... Published under the terms of the Creative Commons CC0 1.0 public domain dedication."
- Attribution: none required
- Redistributable (private mirror): yes
- Download: https://freepats.zenvoid.org/Reed/TenorSaxophone/TenorSaxophone-SFZ-20200717.tar.xz
- Content: VCSL tenor, edited, with infinite sustain loops.
- Quality: Ready-made mapping of the VCSL tenor.
- Roles: tenor_sax

#### MTG Solo Sax (`mtg_solo_sax`)
- Author: Music Technology Group, Universitat Pompeu Fabra (Good-sounds recordings); SFZ on sfzinstruments. Version: SFZ port. Format: SFZ + FLAC 48k. Size: 110 MB.
- Licence: **CC-BY-4.0**. Source: https://github.com/sfzinstruments/MTG.SoloSax
- Quote: README: "This work is licensed under a Creative Commons Attribution 4.0 International License." LICENSE: Attribution 4.0 International.
- Attribution: MTG Solo Sax: saxophone recordings by the Music Technology Group, Universitat Pompeu Fabra (CC BY 4.0).
- Redistributable (private mirror): yes
- Download: https://github.com/sfzinstruments/MTG.SoloSax (git clone)
- Content: Soprano, alto, tenor, baritone. "The notes range has 3 round-robins using neighbour keys ... Mapped to 2 velocity layers, except the Baritone has 3"; breath and key-click noises; looped and non-looped presets.
- Quality: Same MTG recordings the engine `sax` was fitted to (refs-sax). Classical-style sustained notes: all four saxes in one consistent set, which is what a section needs.
- Roles: tenor_sax, alto_sax, soprano_sax, baritone_sax, sax_section

#### jRhodes3d (`jrhodes3d`)
- Author: Jeff Learman. Version: 3d. Format: SFZ + FLAC/WAV. Size: varies / not measured.
- Licence: **CC-BY (samples) / CC0 for music use**. Source: https://github.com/sfzinstruments/jlearman.jRhodes3d
- Quote: LICENSE: "License for samples: CC BY. License for everything else: CC0. License for musicians using this to make music: CC0 ... You can use the sounds in any way in your works as an artist, just as you could with a real instrument."
- Attribution: None for music (CC0). If the samples are redistributed: jRhodes3 samples by Jeff Learman (CC BY).
- Redistributable (private mirror): yes
- Download: https://github.com/sfzinstruments/jlearman.jRhodes3d (git clone)
- Content: 1977 Rhodes Mark I Stage 73: 5 velocity layers, 67 samples; mono, stereo and stereo-vibrato mappings, with or without velocity crossfade.
- Quality: The standard free Rhodes.
- Roles: electric_piano

#### Greg Sullivan E-Pianos (`greg_sullivan_ep`)
- Author: Greg Sullivan. Version: SFZ v2 port. Format: SFZ + FLAC. Size: 21.5 MB.
- Licence: **CC-BY-3.0**. Source: https://github.com/sfzinstruments/GregSullivan.E-Pianos
- Quote: README: "This work is licensed under a Creative Commons Attribution 3.0 Unported License."
- Attribution: E-Pianos by Greg Sullivan (CC BY 3.0).
- Redistributable (private mirror): yes
- Download: https://github.com/sfzinstruments/GregSullivan.E-Pianos (git clone)
- Content: Three electric pianos.
- Quality: Small; second choice after jRhodes3d.
- Roles: electric_piano

#### Headroom Piano (`headroom_piano`)
- Author: Bengt Nilsson; SFZ by kinwie. Version: SFZ v2 port. Format: SFZ + FLAC. Size: 156 MB.
- Licence: **CC-BY-4.0**. Source: https://github.com/sfzinstruments/BengtNilsson.HeadroomPiano
- Quote: LICENSE: Attribution 4.0 International.
- Attribution: Headroom Piano by Bengt Nilsson (CC BY 4.0); the name must be kept.
- Redistributable (private mirror): yes
- Download: https://github.com/sfzinstruments/BengtNilsson.HeadroomPiano (git clone)
- Content: Yamaha C3, two mic positions, 5 velocity layers, 300 samples; an "Intimate Piano" preset from the softest layer.
- Quality: Softer alternative to Salamander; the intimate preset suits chamber/felt briefs.
- Roles: piano, piano_soft

#### Button Accordion HN (`freepats_accordion`)
- Author: FreePats (Jeff Stauffer, michael02022). Version: 2024-03-29. Format: SFZ+WAV / SFZ+FLAC. Size: 7 MB.
- Licence: **CC0-1.0**. Source: https://freepats.zenvoid.org/Organ/accordion.html
- Quote: "Published under the terms of the Creative Commons CC0 1.0 public domain dedication."
- Attribution: none required
- Redistributable (private mirror): yes
- Download: https://github.com/freepats/button-accordion-HN/releases/download/2024-03-29/ButtonAccordionHN-SFZ+WAV-20240329.7z
- Content: Hohner button accordion; single dynamic, looped sustains.
- Quality: Tiny (7 MB) and static, but a real accordion with a clean licence; the only one found.
- Roles: accordion

#### Spanish Classical Guitar (`freepats_nylon`)
- Author: FreePats (Roberto). Version: 2019-06-18. Format: SFZ / SF2. Size: 7 MB.
- Licence: **CC0-1.0**. Source: https://freepats.zenvoid.org/Guitar/acoustic-guitar.html
- Quote: "Published under the terms of the Creative Commons CC0 1.0 public domain dedication."
- Attribution: none required
- Redistributable (private mirror): yes
- Download: https://freepats.zenvoid.org/Guitar/SpanishClassicalGuitar/SpanishClassicalGuitar-SFZ+FLAC-20190618.7z
- Content: Nylon-string guitar, single layer.
- Quality: Source page admits "The recording conditions were far from ideal, so several filters have been applied to reduce noise". Weak.
- Roles: nylon_guitar

#### FSBS electric guitar (clean, dist1, dist2) (`freepats_eguitar`)
- Author: FreePats. Version: 2026-08-07 (clean); 2022-09-11 (dist). Format: SFZ+WAV. Size: varies / not measured.
- Licence: **CC0-1.0**. Source: https://freepats.zenvoid.org/ElectricGuitar/clean-electric-guitar.html
- Quote: "Published under the terms of the Creative Commons CC0 1.0 public domain dedication."
- Attribution: none required
- Redistributable (private mirror): yes
- Download: https://github.com/freepats/electric-guitar-FSBS-clean/releases/download/2026-08-07/EGuitarFSBS-clean-SFZ+WAV-20260807.7z ; https://github.com/freepats/electric-guitar-FSBS-dist1/releases/download/2022-09-11/EGuitarFSBS-dist1-SFZ+WAV-20220911.7z
- Content: Clean and two pre-distorted electric guitars.
- Quality: Maintained (clean build updated 2026).
- Roles: electric_guitar_clean, electric_guitar_dist

#### Electric Bass YR (picked, finger) (`freepats_ebass`)
- Author: FreePats (Andrea Biasior). Version: 2019-09-30. Format: SFZ+WAV. Size: varies / not measured.
- Licence: **CC0-1.0**. Source: https://freepats.zenvoid.org/ElectricGuitar/clean-electric-bass.html
- Quote: "...under the terms of the Creative Commons CC0 1.0 public domain dedication."
- Attribution: none required
- Redistributable (private mirror): yes
- Download: https://github.com/freepats/electric-bass-YR/releases/download/2019-09-30/FingerBassYR-SFZ+WAV-20190930.7z ; https://github.com/freepats/electric-bass-YR/releases/download/2019-09-30/PickedBassYR-SFZ+WAV-20190930.7z
- Content: Yamaha RBX, finger and pick.
- Quality: The only free FINGER-style electric bass found (Karoryfer basses are picked).
- Roles: electric_bass

#### World Percussion (`freepats_world_perc`)
- Author: FreePats (Xavimart, Gonzalo, Roberto). Version: 2020-09-05. Format: SFZ / SF2 / Hydrogen. Size: 13 MB.
- Licence: **CC0-1.0**. Source: https://freepats.zenvoid.org/Percussion/world-and-rare-percussion.html
- Quote: "Published under the terms of the Creative Commons CC0 1.0 public domain dedication."
- Attribution: none required
- Redistributable (private mirror): yes
- Download: https://github.com/freepats/world-percussion/releases/download/2020-09-05/WorldPercussion-SFZ+WAV-20200905.7z
- Content: Cajon, bongos, egg shaker, tambourine, hand clap, claves, castanets, conga, maracas, darbuka; round-robin and randomised layers.
- Quality: Small but real, with round robins.
- Roles: latin_percussion, darbuka, aux_percussion

#### FreePats small banks (clarinet, recorder, bagpipe, jaw harp, timpani, tubular bells, xylophone, concert harp) (`freepats_misc`)
- Author: FreePats contributors. Version: 2019-2026. Format: SFZ / SF2. Size: varies / not measured.
- Licence: **CC0-1.0**. Source: https://freepats.zenvoid.org/
- Quote: Each page: "Published under the terms of the Creative Commons CC0 1.0 public domain dedication."
- Attribution: none required
- Redistributable (private mirror): yes
- Download: https://freepats.zenvoid.org/Reed/clarinet.html ; https://freepats.zenvoid.org/Wind/recorder.html ; https://freepats.zenvoid.org/Ethnic/bagpipe.html ; https://freepats.zenvoid.org/Ethnic/jaw-harp.html ; https://freepats.zenvoid.org/Percussion/orchestral-percussion.html
- Content: Clarinet (real, 1 layer); wooden recorder; bagpipe with chanter F4-G6 and 2 drones (2026-08-06); jaw harp; timpani with round robins (2024); tubular bells (2024).
- Quality: Small single-layer banks, honest provenance. The bagpipe and jaw harp are the only clean ones of their kind.
- Roles: clarinet, recorder, bagpipe, jaw_harp, timpani, tubular_bells

#### Etherealwinds Harp II: Community Edition (`etherealwinds_harp`)
- Author: Versilian Studios / Etherealwinds. Version: II CE. Format: SFZ + WAV. Size: 200 MB.
- Licence: **CC-BY-4.0**. Source: https://versilian-studios.com/etherealwinds-harp/
- Quote: "we put together this reduced version of the new library under a Creative Commons Attribution 4.0 International license. You are more than welcome to use this library both commercially and non-commercially in your work"
- Attribution: Etherealwinds Harp II CE by Versilian Studios and Etherealwinds (CC BY 4.0).
- Redistributable (private mirror): yes
- Download: https://versilian-studios.com/etherealwinds-harp/
- Content: Folk lever harp.
- Quality: NOTE: the sfzinstruments index lists it as CC0; the source page says CC BY 4.0. The source page wins.
- Roles: folk_harp, harp

#### Voxengo free impulse responses (`voxengo_ir`)
- Author: Aleksey Vaneev (Voxengo). Version: n/a. Format: WAV IRs. Size: varies / not measured.
- Licence: **Custom: royalty-free incl. commercial; redistribution only complete, unaltered, free**. Source: https://www.voxengo.com/impulses/
- Quote: "Permission is granted to anyone to use these impulse files royalty-free for any purpose, including commercial usage. You may not sell these impulse files ... You may not copy and distribute these impulse files in whole or in part unless: a) the copyright notice and this list of conditions appear on all copies; b) copies are complete and unaltered ...; c) no charge is associated ..."
- Attribution: none required
- Redistributable (private mirror): yes
- Download: https://www.voxengo.com/impulses/
- Content: Halls, rooms, plates, chambers.
- Quality: Synthetic/modelled spaces, long in use. Mirror only as the complete unaltered archive with its notice.
- Roles: reverb_ir

#### Aachen Impulse Response (AIR) database (`aachen_air`)
- Author: IKS, RWTH Aachen University. Version: 1.4. Format: MAT + WAV. Size: varies / not measured.
- Licence: **MIT**. Source: https://www.iks.rwth-aachen.de/en/research/tools-downloads/databases/aachen-impulse-response-database/
- Quote: "For license information see the included MIT license file."
- Attribution: MIT notice kept with the files.
- Redistributable (private mirror): yes
- Download: https://www.iks.rwth-aachen.de/en/research/tools-downloads/databases/aachen-impulse-response-database/
- Content: Measured rooms: studio booth, office, meeting room, lecture room, stairway, Aula Carolina (a church-like hall).
- Quality: Measured for speech research (binaural and mono): small rooms are right for a jazz "one room" sound; fewer music halls.
- Roles: reverb_ir

### Accepted, low rank (fallbacks)

#### Philharmonia Orchestra sound samples (`philharmonia`)
- Author: Philharmonia Orchestra. Version: 2020 archive. Format: MP3 single notes and phrases, zip per family. Size: varies / not measured.
- Licence: **Custom: free in music, no redistribution as samples**. Source: https://philharmonia.co.uk/resources/sound-samples/
- Quote: "You are free to use these samples as you wish, including releasing them as part of a commercial work. The only restriction is that they must not be sold or made available 'as is' (i.e. as samples or as a sampler instrument)."
- Attribution: none required
- Redistributable (private mirror): NO
- Download: https://philharmonia.co.uk/resources/sound-samples/ (zips on philharmonia-assets.s3-eu-west-1.amazonaws.com)
- Content: Many lengths (0.25 s to long), dynamics pp-ff, articulations (normal, staccato, legato phrases, tongued slur, crescendo, subtone on sax). Alto saxophone, clarinet, bass clarinet, oboe, cor anglais, bassoon, flute, trumpet, trombone, horn, tuba, strings, guitar, mandolin, banjo, percussion.
- Quality: Fine players, but MP3 only and short notes: a measurement reference and last-resort layer, not a main instrument. NEVER mirror (already the rule for refs-sax-phil).
- Roles: alto_sax, clarinet, cor_anglais, mandolin

#### MuseScore General SoundFont (`musescore_general`)
- Author: S. Christian Collins (from FluidR3 by Frank Wen; FluidR3Mono by Michael Cowgill). Version: 0.2 (2020-07-10). Format: SF2 (216 MB) / SF3 (40 MB). Size: 216 MB.
- Licence: **MIT**. Source: https://ftp.osuosl.org/pub/musescore/soundfont/MuseScore_General/MuseScore_General_License.md
- Quote: "MuseScore_General.sf2 is shared under the MIT license as described in COPYING, as was FluidR3Mono and FluidR3 before it. The acknowledgements and copyright notices above must be included in any derivative work." Frank Wen: "I hereby release Fluid under the MIT license, as described in COPYING."
- Attribution: Needed only when the SoundFont itself is redistributed or modified (keep the MIT notice and the copyright lines: Frank Wen 2000-02, Michael Cowgill 2014-17, S. Christian Collins 2018-19, Ethan Winer 2002, Michael Schorsch 2016). Not needed for music; a credits-page line is a courtesy.
- Redistributable (private mirror): yes
- Download: https://ftp.osuosl.org/pub/musescore/soundfont/MuseScore_General/MuseScore_General.sf2 ; https://ftp.osuosl.org/pub/musescore/soundfont/MuseScore_General/MuseScore_General.sf3
- Content: Full General MIDI set + drum kits; 1-4 velocity layers; no round robins. Covers what nothing else does: celesta, accordion, dulcimer, pan flute, shakuhachi, bagpipe, fiddle, choir aahs, taiko, steel drums, orchestra hit.
- Quality: A GM bank: usable filler, never a lead. It supersedes FluidR3 (same MIT lineage, improved programming), so FluidR3 is not listed separately.
- Roles: gm_fallback, celesta, accordion, pan_flute, dulcimer, choir, taiko, trumpet_section, sax_section, euphonium
- Note: FluidR3_GM itself: same MIT grant by Frank Wen, quoted inside this licence file. The original author page (member.keymusician.com) was unreachable (502), so MuseScore General is the build to use.

#### FreePats organ emulations (church, drawbar, percussive, rock) (`freepats_organs`)
- Author: FreePats. Version: 2019. Format: SFZ. Size: varies / not measured.
- Licence: **CC0-1.0**. Source: https://freepats.zenvoid.org/Organ/electric-organ.html
- Quote: "Published under the terms of the Creative Commons CC0 1.0 public domain dedication."
- Attribution: none required
- Redistributable (private mirror): yes
- Download: https://freepats.zenvoid.org/Organ/DrawbarOrganEmulation/DrawbarOrganEmulation-SFZ-20190712.tar.xz ; https://freepats.zenvoid.org/Organ/RockOrganEmulation/RockOrganEmulation-SFZ-20190715.tar.xz ; https://freepats.zenvoid.org/Organ/ChurchOrganEmulation/ChurchOrganEmulation-SFZ-20190924.tar.xz
- Content: Sampled emulations (synthesised sources), looped.
- Quality: Emulations, so no gain over the engine's own `organ`; listed for completeness.
- Roles: organ_hammond, organ_pipe

#### Salamander Drumkit (`salamander_drumkit`)
- Author: Alexander Holm. Version: 1. Format: SFZ + WAV. Size: 388 MB.
- Licence: **Public domain per the author (2022-03-04); archive.org metadata still CC-BY-SA-3.0**. Source: https://rytmenpinne.wordpress.com/2022/03/04/good-news-everyone/ ; https://archive.org/details/SalamanderDrumkit
- Quote: Author blog: "I've decided to public domain all my sampled instruments!" archive.org item: licenseurl creativecommons.org/licenses/by-sa/3.0/.
- Attribution: None required (public domain per the author); credit Alexander Holm as a courtesy.
- Redistributable (private mirror): yes
- Download: https://archive.org/download/SalamanderDrumkit/salamanderDrumkit.tar.bz2
- Content: Garage-recorded acoustic kit with nine cymbals; velocity layers and round robins.
- Quality: Usable only on the strength of the author's 2022 statement; the archive still carries the old ShareAlike tag. Lower priority than the CC0 kits.
- Roles: drum_kit_rock

### Needs an owner decision

#### AVL Drumkits (Black Pearl, Red Zeppelin, Blonde Bop) (`avl_drumkits`)
- Author: Glen MacArthur (AV Linux). Version: 1.1. Format: SFZ / SF2 / Hydrogen / LV2. Size: varies / not measured.
- Licence: **CC-BY-SA-3.0 with an exception for music**. Source: http://www.bandshed.net/avldrumkits/
- Quote: "AVL Drumkits are free to download and use and are licensed CC-BY-SA 3.0"; per Hilbricht: "CC-By-Sa with exception: non-sample-library works can be licensed freely".
- Note: ShareAlike is outside the allowed list as written. The licence PDF carves music out, but I could not open the PDF this session. Not needed: Virtuosity and DRSKit cover jazz.

#### Pan Flute (Polyphone #825) (`polyphone_panflute`)
- Author: Polyphone user "Samster752birdies". Version: n/a. Format: SF2 (9 MB). Size: 9 MB.
- Licence: **Public domain (uploader-declared)**. Source: https://www.polyphone.io/en/soundfonts/flutes/825-pan-flute
- Quote: Page: "License: public domain". Download: "Members only. Sign in or register to download this file."
- Note: Licence is clear but the download needs an account (no pinned URL, manual fetch) and the quality is low. Not worth it unless the nai role must be sampled.

### Unverified

#### OpenAIR (University of York) (`openair`)
- Author: AudioLab, University of York, and contributors. Version: n/a. Format: WAV IRs. Size: varies / not measured.
- Licence: **Per-IR (mostly CC BY 4.0 by report)**. Source: https://www.openair.hosted.york.ac.uk/
- Quote: NOT VERIFIED: the site returned HTTP 503 on every attempt this session. Search snippets report per-IR pages stating "licensed under a Creative Commons Attribution 4.0 International License" with attribution to "www.openairlib.net, Audiolab, University of York" plus the measurement team.
- Note: Re-check each IR page when the site is up; licences differ per IR and some may be NC or SA.

### Rejected

#### Sonatina Symphonic Orchestra (`sonatina`)
- Author: Mattias Westlund; Peter Eastman (v2-4). Version: 4.0. Format: SFZ + WAV/FLAC. Size: 1390 MB.
- Licence: **CC Sampling Plus 1.0**. Source: https://github.com/peastman/sso ; https://creativecommons.org/licenses/sampling+/1.0/
- Quote: LICENSE: "It may be used and distributed under the terms of the Creative Commons Sampling Plus 1.0 license". Deed: "To sample, mash-up, or otherwise creatively transform this work for commercial or noncommercial purposes. To perform, display, and distribute copies of this whole work for noncommercial purposes ... You may not use this work to advertise for or promote anything but the work you create from it." "Notice 2011-09-12: Creative Commons has retired this legal tool and does not recommend that it be applied to works."
- Note: Not NC for the music itself, but (1) it bans use in advertising or promotion of anything but the track, a commercial-use restriction of exactly the kind the no-NC rule exists to avoid (sync, ads, trailers); (2) the library may only be copied non-commercially, so mirroring is restricted; (3) the licence is retired. Rejected; owner may overrule.

#### Virtual Playing Orchestra (`vpo`)
- Author: Paul Battersby. Version: 3.2. Format: SFZ + WAV. Size: 618 MB.
- Licence: **Mixed: CC Sampling Plus 1.0, CC-BY-SA 3.0/4.0, CC0, others**. Source: http://virtualplaying.com/virtual-playing-orchestra/
- Quote: "licensing is a little complicated since different licenses apply to different parts of the library"
- Note: Contains Sonatina (Sampling Plus) and ShareAlike material; mixed terms count as unclear.

#### GeneralUser GS (`generaluser_gs`)
- Author: S. Christian Collins. Version: 2.0.3. Format: SF2. Size: 31 MB.
- Licence: **Custom (GeneralUser GS License v2.0)**. Source: https://github.com/mrbumpy409/GeneralUser-GS (documentation/LICENSE.txt)
- Quote: "You may use GeneralUser GS without restriction for your own music creation, private or commercial." but: "I cannot be 100% sure where all of the samples originated ... many 'free' SoundFonts available on the web may indeed contain samples of questionable origin."
- Note: The author himself cannot vouch for sample provenance: unclear, so not allowed. MuseScore General (same author, MIT, documented sources) replaces it.

#### SM Drums (`sm_drums`)
- Author: Scott McLean, Tod Stillwell, Suleiman Ali. Version: 1.2. Format: WAV + Kontakt / SFZ. Size: 3300 MB.
- Licence: **Unstated on the source page (index says "Public Domain")**. Source: https://smmdrums.wordpress.com/
- Quote: No licence statement on https://smmdrums.wordpress.com/ ; "Public Domain" appears only on the sfzinstruments index.
- Note: Licence not stated at the source; downloads on Google Drive. Re-check inside the manuals if ever needed.

#### Northern Trumpets (VGTrumpet) (`northern_trumpets`)
- Author: Vladimir Galaktionov. Version: n/a. Format: SFZ. Size: 887 MB.
- Licence: **Commercial now**. Source: https://vgtrumpet.com/product/northern-trumpets-sfz/
- Quote: Listed "Free" on the sfzinstruments index, but the product page shows a price (EUR 16.87) and no licence text.
- Note: No longer free.

#### EchoThief Impulse Response Library (`echothief`)
- Author: Chris Warren. Version: n/a. Format: WAV. Size: varies / not measured.
- Licence: **Unclear**. Source: http://www.echothief.com/
- Quote: "Copyright 2013-2026 Dr. Chris Warren ... For commercial licensing, please contact innovation@sdsu.edu."
- Note: Commercial use needs a separate licence.

#### MIT Acoustical Reverberation Scene Statistics Survey (`mit_ir_survey`)
- Author: McDermott Lab. Version: n/a. Format: WAV (271 IRs). Size: varies / not measured.
- Licence: **Unstated**. Source: https://mcdermottlab.mit.edu/Reverb/IR_Survey.html
- Quote: No licence on the page.
- Note: No licence stated: unclear.

#### Pianobook packs (e.g. The Wildmother's Dulcimer, Kantele) (`pianobook`)
- Author: various uploaders. Version: n/a. Format: Kontakt / Decent Sampler / some SFZ. Size: varies / not measured.
- Licence: **Pianobook EULA; per-pack rights unverified**. Source: https://www.pianobook.co.uk/faq/
- Quote: FAQ: "all sample packs uploaded to the Pianobook website should* be copyright free ... It is forbidden to sell or redistribute the sample libraries that you do not own the copyright to".
- Note: "should be" copyright free, no redistribution, account needed: unclear, so not allowed. Also covers LABS-style plugin-only libraries (not SFZ/SF2, cannot be played by sfizz).

## 3. Ranked pools per genre and role

First entry = first choice to evaluate. `own_synth` marks where today's engine instrument sits in the ranking; first place means "expected to stay". Rankings are from licence, content and reviews only, written before the measurement and blind A/B of V2 8.4. Those have since been run for the staged libraries: section 9 has the outcomes and the libraries the pools now play, which overrule these rankings where they differ.

### jazz_swing_combo

| Role | Ranked candidates |
|---|---|
| piano | `salamander_grand` > `headroom_piano` > `vcsl` > `iowa_mis` > `own_synth` |
| upright bass | `meatbass` > `sneakybass` > `vsco2ce` > `iowa_mis` > `own_synth` |
| drum kit sticks | `virtuosity_drums` > `drskit` > `naked_drums` > `own_synth` |
| drum kit brushes | `swirly_drums` > `drskit` > `own_synth` |
| archtop guitar | `shinyguitar` > `black_green_guitars` > `own_synth` |
| room reverb | `aachen_air` > `voxengo_ir` > `own_synth` |
| lead tenor sax | `own_synth` > `mtg_solo_sax` > `vcsl` > `freepats_tenor_sax` |
| lead trumpet | `vsco2ce` > `iowa_mis` > `own_synth` |
| vibraphone | `vcsl` > `iowa_mis` > `own_synth` |

### jazz_bigband

| Role | Ranked candidates |
|---|---|
| piano | `salamander_grand` > `headroom_piano` > `vcsl` > `iowa_mis` > `own_synth` |
| upright bass | `meatbass` > `sneakybass` > `vsco2ce` > `iowa_mis` > `own_synth` |
| drum kit sticks | `virtuosity_drums` > `drskit` > `naked_drums` > `own_synth` |
| drum kit brushes | `swirly_drums` > `drskit` > `own_synth` |
| archtop guitar | `shinyguitar` > `black_green_guitars` > `own_synth` |
| room reverb | `aachen_air` > `voxengo_ir` > `own_synth` |
| sax section alto | `mtg_solo_sax` > `weresax` > `iowa_mis` > `philharmonia` > `musescore_general` |
| sax section tenor | `mtg_solo_sax` > `vcsl` > `freepats_tenor_sax` > `musescore_general` |
| sax section baritone | `bear_sax` > `mtg_solo_sax` |
| trumpet section | `vsco2ce` > `iowa_mis` > `musescore_general` > `own_synth` |
| trumpet muted | `vsco2ce` > `own_synth` |
| trombone section | `vsco2ce` > `iowa_mis` > `musescore_general` > `own_synth` |
| bass trombone | `iowa_mis` |
| lead solo horn | `own_synth` > `mtg_solo_sax` > `vsco2ce` |
| strings section | `vsco2ce` > `own_synth` |

### jazz_cool

| Role | Ranked candidates |
|---|---|
| piano | `salamander_grand` > `headroom_piano` > `vcsl` > `iowa_mis` > `own_synth` |
| upright bass | `meatbass` > `sneakybass` > `vsco2ce` > `iowa_mis` > `own_synth` |
| drum kit sticks | `virtuosity_drums` > `drskit` > `naked_drums` > `own_synth` |
| drum kit brushes | `swirly_drums` > `drskit` > `own_synth` |
| archtop guitar | `shinyguitar` > `black_green_guitars` > `own_synth` |
| room reverb | `aachen_air` > `voxengo_ir` > `own_synth` |
| trumpet harmon mute | `vsco2ce` > `own_synth` |
| lead alto sax | `own_synth` > `mtg_solo_sax` > `weresax` > `iowa_mis` |
| lead tenor sax | `own_synth` > `mtg_solo_sax` > `vcsl` |
| baritone sax | `bear_sax` > `mtg_solo_sax` |
| french horn | `vsco2ce` > `iowa_mis` |
| tuba | `war_tuba` > `vsco2ce` > `iowa_mis` |
| trombone | `vsco2ce` > `iowa_mis` |
| vibraphone | `vcsl` > `iowa_mis` > `own_synth` |
| flute | `vsco2ce` > `iowa_mis` |
| flugelhorn | `own_synth` |

### jazz_contemporary

| Role | Ranked candidates |
|---|---|
| piano | `salamander_grand` > `headroom_piano` > `vcsl` > `iowa_mis` > `own_synth` |
| upright bass | `meatbass` > `sneakybass` > `vsco2ce` > `iowa_mis` > `own_synth` |
| drum kit sticks | `virtuosity_drums` > `drskit` > `naked_drums` > `own_synth` |
| drum kit brushes | `swirly_drums` > `drskit` > `own_synth` |
| archtop guitar | `shinyguitar` > `black_green_guitars` > `own_synth` |
| room reverb | `aachen_air` > `voxengo_ir` > `own_synth` |
| electric piano | `jrhodes3d` > `greg_sullivan_ep` > `own_synth` |
| electric bass | `freepats_ebass` > `growlybass` > `black_blue_basses` > `own_synth` |
| lead sax | `own_synth` > `mtg_solo_sax` > `weresax` > `vcsl` |
| electric guitar clean | `black_green_guitars` > `freepats_eguitar` > `emilyguitar` > `own_synth` |
| synth pad | `own_synth` |
| aux percussion | `vcsl` > `freepats_world_perc` |

### techno

| Role | Ranked candidates |
|---|---|
| kick 909 and drum machine | `own_synth` |
| bass synth | `own_synth` |
| stabs pads leads | `own_synth` |
| fx risers | `own_synth` |
| reverb | `own_synth` > `voxengo_ir` > `aachen_air` |

### trance

| Role | Ranked candidates |
|---|---|
| kick and drum machine | `own_synth` |
| bass synth | `own_synth` |
| supersaw lead pluck pad | `own_synth` |
| breakdown piano | `salamander_grand` > `headroom_piano` > `own_synth` |
| breakdown strings | `vsco2ce` > `own_synth` |
| fx risers | `own_synth` |
| reverb | `own_synth` > `voxengo_ir` |

### psytrance

| Role | Ranked candidates |
|---|---|
| kick and bass | `own_synth` |
| leads fm acid | `own_synth` |
| fx atmospheres | `own_synth` |
| ethnic percussion accents | `vcsl` > `freepats_world_perc` > `gogodze1` > `own_synth` |
| jaw harp | `freepats_misc` |

### dubstep

| Role | Ranked candidates |
|---|---|
| sub and growl bass | `own_synth` |
| drum machine | `own_synth` |
| acoustic snare layer | `naked_drums` > `vcsl` > `own_synth` |
| pads leads | `own_synth` |
| intro piano | `salamander_grand` > `upright_kw` > `own_synth` |
| intro strings | `vsco2ce` > `own_synth` |
| fx | `own_synth` |

### hiphop

| Role | Ranked candidates |
|---|---|
| 808 bass and drum machine | `own_synth` |
| acoustic drum breaks boombap | `gogodze2` > `naked_drums` > `big_rusty` > `own_synth` |
| piano | `upright_kw` > `salamander_grand` > `headroom_piano` > `own_synth` |
| electric piano | `jrhodes3d` > `greg_sullivan_ep` > `own_synth` |
| bass electric | `freepats_ebass` > `growlybass` > `own_synth` |
| bass upright | `meatbass` > `own_synth` |
| strings | `vsco2ce` > `own_synth` |
| brass stabs | `vsco2ce` > `musescore_general` > `own_synth` |
| vibraphone bells | `vcsl` > `own_synth` |
| vinyl tape noise | `own_synth` |

### pop_rock

| Role | Ranked candidates |
|---|---|
| drum kit | `naked_drums` > `drskit` > `muldjordkit` > `big_rusty` > `salamander_drumkit` > `own_synth` |
| electric bass | `growlybass` > `freepats_ebass` > `black_blue_basses` > `own_synth` |
| electric guitar clean | `freepats_eguitar` > `black_green_guitars` > `emilyguitar` > `own_synth` |
| electric guitar distorted | `emilyguitar` > `freepats_eguitar` > `own_synth` |
| acoustic guitar steel | `own_synth` |
| piano | `salamander_grand` > `headroom_piano` > `own_synth` |
| organ hammond | `own_synth` > `freepats_organs` |
| tambourine shaker | `vcsl` > `freepats_world_perc` > `own_synth` |
| strings pad | `vsco2ce` > `own_synth` |
| guitar cab ir | `own_synth` |

### latin_pop

| Role | Ranked candidates |
|---|---|
| drum machine dembow | `own_synth` |
| congas bongos timbales | `vcsl` > `virtuosity_drums` > `freepats_world_perc` > `vsco2ce` |
| guiro claves cowbell maracas shaker | `vcsl` > `freepats_world_perc` > `vsco2ce` |
| nylon guitar | `own_synth` > `freepats_nylon` |
| bass 808 or synth | `own_synth` |
| baby bass | `ergo_eub` > `meatbass` |
| electric bass | `freepats_ebass` > `growlybass` |
| piano montuno | `salamander_grand` > `headroom_piano` > `own_synth` |
| trumpets | `vsco2ce` > `iowa_mis` > `musescore_general` > `own_synth` |
| trombones | `vsco2ce` > `iowa_mis` > `own_synth` |
| flute | `vsco2ce` > `iowa_mis` |
| accordion | `freepats_accordion` > `musescore_general` |
| synth plucks pads | `own_synth` |

### cinematic_hybrid

| Role | Ranked candidates |
|---|---|
| strings high sections | `vsco2ce` > `own_synth` |
| strings low section | `vsco2ce` > `meatbass` > `bigcat_cello` > `own_synth` |
| strings spiccato ostinato | `vsco2ce` > `own_synth` |
| horns | `vsco2ce` > `iowa_mis` > `own_synth` |
| trombones tuba | `vsco2ce` > `war_tuba` > `iowa_mis` > `own_synth` |
| trumpets | `vsco2ce` > `iowa_mis` > `own_synth` |
| taiko ensemble drums | `own_synth` > `vcsl` > `gogodze1` > `vsco2ce` > `musescore_general` |
| timpani | `vcsl` > `vsco2ce` > `freepats_misc` |
| cymbals gong tam | `vcsl` > `vsco2ce` |
| piano | `salamander_grand` > `headroom_piano` |
| harp | `vcsl` > `vsco2ce` > `etherealwinds_harp` |
| choir | `own_synth` > `musescore_general` |
| synth bass pulses braams risers | `own_synth` |
| hall reverb | `voxengo_ir` > `aachen_air` > `own_synth` |

### chamber_score

| Role | Ranked candidates |
|---|---|
| piano felt | `headroom_piano` > `salamander_grand` > `vcsl` > `own_synth` |
| solo violin | `own_synth` > `vsco2ce` > `iowa_mis` |
| solo viola | `own_synth` > `iowa_mis` |
| solo cello | `bigcat_cello` > `own_synth` > `iowa_mis` |
| contrabass | `meatbass` > `vsco2ce` > `iowa_mis` |
| strings section | `vsco2ce` > `own_synth` |
| harp | `vcsl` > `vsco2ce` > `etherealwinds_harp` |
| celesta | `own_synth` > `musescore_general` |
| glockenspiel | `vcsl` > `vsco2ce` > `own_synth` |
| vibraphone | `vcsl` > `iowa_mis` > `own_synth` |
| flute | `vsco2ce` > `iowa_mis` |
| clarinet | `vsco2ce` > `iowa_mis` > `freepats_misc` > `philharmonia` |
| oboe | `vsco2ce` > `iowa_mis` |
| bassoon | `vsco2ce` > `iowa_mis` |
| horn | `vsco2ce` > `iowa_mis` |
| hall reverb | `voxengo_ir` > `aachen_air` > `own_synth` |

### caroling

| Role | Ranked candidates |
|---|---|
| brass choir trumpets cornets | `vsco2ce` > `iowa_mis` > `musescore_general` > `own_synth` |
| brass choir horn | `vsco2ce` > `iowa_mis` > `own_synth` |
| brass choir trombones | `vsco2ce` > `iowa_mis` > `own_synth` |
| brass choir euphonium | `vsco2ce` > `iowa_mis` > `musescore_general` |
| brass choir tuba | `war_tuba` > `vsco2ce` > `iowa_mis` |
| strings satb | `vsco2ce` > `own_synth` |
| organ pipe | `vcsl` > `vsco2ce` > `own_synth` > `freepats_organs` |
| handbells handchimes | `vcsl` > `own_synth` |
| tubular bells | `vcsl` > `freepats_misc` > `vsco2ce` |
| harp | `vcsl` > `vsco2ce` > `etherealwinds_harp` |
| celesta | `own_synth` > `musescore_general` |
| glockenspiel | `vcsl` > `vsco2ce` > `own_synth` |
| sleigh bells | `vcsl` > `vsco2ce` |
| piano | `salamander_grand` > `headroom_piano` |
| lead melody instrument | `vsco2ce` > `own_synth` |
| church reverb | `voxengo_ir` > `aachen_air` > `own_synth` |

### romanian

| Role | Ranked candidates |
|---|---|
| trap 808 and drums | `own_synth` |
| violin lead | `own_synth` > `vsco2ce` > `iowa_mis` |
| tambal cimbalom | `own_synth` > `musescore_general` |
| accordion | `freepats_accordion` > `musescore_general` |
| nai pan flute | `musescore_general` |
| fluier whistle | `vcsl` > `freepats_misc` |
| cobza | `own_synth` > `freepats_nylon` |
| clarinet taragot | `vsco2ce` > `iowa_mis` > `freepats_misc` |
| double bass | `meatbass` > `vsco2ce` |
| fanfare brass | `vsco2ce` > `war_tuba` > `iowa_mis` |
| toba darbuka | `own_synth` > `vcsl` > `freepats_world_perc` > `swirly_drums` |

### latvian

| Role | Ranked candidates |
|---|---|
| trap 808 and drums | `own_synth` |
| kokle | `own_synth` > `vcsl` > `etherealwinds_harp` |
| dudas bagpipe | `freepats_misc` > `musescore_general` |
| stabule recorder | `vcsl` > `freepats_misc` |
| violin | `own_synth` > `vsco2ce` > `iowa_mis` |
| accordion garmoska | `freepats_accordion` > `musescore_general` |
| trideksnis percussion | `own_synth` > `vcsl` |
| frame drum | `vcsl` |

### ukrainian

| Role | Ranked candidates |
|---|---|
| trap 808 and drums | `own_synth` |
| bandura | `own_synth` > `vcsl` > `etherealwinds_harp` |
| tsymbaly | `own_synth` > `musescore_general` |
| sopilka | `vcsl` > `freepats_misc` |
| trembita | `own_synth` |
| lira hurdy gurdy | `own_synth` |
| drymba jaw harp | `freepats_misc` |
| violin | `own_synth` > `vsco2ce` > `iowa_mis` |
| accordion bayan | `freepats_accordion` > `musescore_general` |
| duda bagpipe | `freepats_misc` |
| frame drum bubon | `vcsl` |

### joc_tiganesc

| Role | Ranked candidates |
|---|---|
| violin primas lead | `own_synth` > `vsco2ce` > `iowa_mis` |
| accordion | `freepats_accordion` > `musescore_general` |
| tambal cimbalom | `own_synth` > `musescore_general` |
| double bass | `meatbass` > `vsco2ce` > `iowa_mis` |
| guitar afterbeat | `own_synth` > `freepats_nylon` > `shinyguitar` |
| clarinet | `vsco2ce` > `iowa_mis` > `freepats_misc` |
| viola contra | `own_synth` > `iowa_mis` |
| toba darbuka | `own_synth` > `vcsl` > `freepats_world_perc` |

## 4. Roles with no acceptable third-party option

- **techno/trance/psytrance/dubstep (all synth roles) and every 808/909 drum machine**: No drum-machine sample set with a stated clean licence was found (the TR-909 Detroit kit in third_party.json has none stated); these genres are synthesis by nature. Own synth.
- **cimbalom / tambal / tsymbaly**: None free with a clean licence (only paid Detunized/Spitfire, or Pianobook). GM "Dulcimer" as a weak stand-in. Own `cimbalom`.
- **nai (pan flute)**: Only the GM preset (MIT) or an amateur SF2 behind a login. No own synth exists: a gap to build.
- **kokle, bandura**: None. VCSL psaltery (plucked) or a folk harp is the nearest stand-in. Own `kokle`.
- **cobza, taragot, trembita, lira (hurdy-gurdy), trideksnis, toba**: None. Own synths or stand-ins (nylon guitar, clarinet).
- **celesta**: No directly downloadable clean set (Freesound pjcohen is CC BY 4.0 but needs a login for originals). GM preset only. Own `celesta`.
- **taiko / trailer drum ensembles**: None with a clean licence. Stand-ins: VCSL bass drums and timpani, Gogodze Phu I pitched down, Virtuosity "Epic". Own synth likely stays the body.
- **flugelhorn, cornet, euphonium**: None; trumpet and trombone/tuba stand in.
- **choir**: Only Sonatina (rejected) and the GM preset. Own `choir`.
- **steel-string acoustic guitar**: FreePats FSS guitar is GPL with a FreePats exception (not on the allowed list); nothing else. Own `acguitar`.
- **section brass, section saxes, bass string section**: No true section recordings; build from solo samples (unison layering with detune and timing spread) or keep the own section synth.
- **guitar cabinet IRs**: Not researched to a verified licence; the engine's `_cab` stays.

## 5. Roles where the existing synth is likely better

- **jazz lead tenor/alto sax** (measured since, section 9: MTG alto weak, the blind A/B picked the own `sax`; MTG tenor positive, a tie): Samples exist and are clean (MTG Solo Sax CC BY 4.0, VCSL tenor CC0, Weresax CC0) but have 2 velocity layers, no legato, no scoops/falls/subtone/growl at tenor. `sax` is fitted to the same MTG and Iowa recordings and models slurs and subtone. Keep the synth for leads; A/B the samples for sections.
- **folk and chamber lead violin (primas, solo)** (measured since, section 9: VSCO solo violin negative, as expected): VSCO 2 CE solo violin has one vibrato sustain, spiccato, pizz, tremolo: no legato, portamento or ornaments. `violin` is controllable. Keep the synth for leads; samples for pizz and section work.
- **nylon guitar**: The only free one admits poor recording conditions. Measured since (section 9): the FreePats nylon guitar was rated positive and latin_pop plays it, against this expectation.
- **Hammond organ**: Free banks are sampled emulations; additive synthesis is the instrument.
- **all electronic roles**: Synthesis is the genre.

## 6. Attribution lines for the credits page (CC BY and similar)

- `salamander_grand`: Salamander Grand Piano V3 by Alexander Holm (CC BY 3.0; since 2022 public domain per the author). Credit kept as a courtesy and because the mirrors still state CC BY.
- `musescore_general`: Needed only when the SoundFont itself is redistributed or modified (keep the MIT notice and the copyright lines: Frank Wen 2000-02, Michael Cowgill 2014-17, S. Christian Collins 2018-19, Ethan Winer 2002, Michael Schorsch 2016). Not needed for music; a credits-page line is a courtesy.
- `drskit`: Drum samples provided by DrumGizmo.org (DRSKit, CC BY 4.0).
- `muldjordkit`: Drum samples provided by DrumGizmo.org
- `naked_drums`: Naked Drums by Wilkinson Audio, SFZ version by kinwie (CC BY 4.0).
- `mtg_solo_sax`: MTG Solo Sax: saxophone recordings by the Music Technology Group, Universitat Pompeu Fabra (CC BY 4.0).
- `jrhodes3d`: None for music (CC0). If the samples are redistributed: jRhodes3 samples by Jeff Learman (CC BY).
- `greg_sullivan_ep`: E-Pianos by Greg Sullivan (CC BY 3.0).
- `headroom_piano`: Headroom Piano by Bengt Nilsson (CC BY 4.0); the name must be kept.
- `etherealwinds_harp`: Etherealwinds Harp II CE by Versilian Studios and Etherealwinds (CC BY 4.0).
- `salamander_drumkit`: None required (public domain per the author); credit Alexander Holm as a courtesy.
- `aachen_air`: MIT notice kept with the files.

## 7. Hosts for the environment allowlist

| Host | Used for |
|---|---|
| github.com | release assets and git clone (Karoryfer, FreePats, Versilian, sfzinstruments). NOTE: from this session github.com HTML pages and codeload archive zips return 403 for repositories not attached to the session; git clone and /releases/download/ work. |
| release-assets.githubusercontent.com | where /releases/download/ redirects |
| objects.githubusercontent.com | older release-asset redirect target |
| raw.githubusercontent.com | per-file fetches (VCSL, VSCO 2 CE, licence files) |
| codeload.github.com | archive zips, if the proxy ever allows them |
| freepats.zenvoid.org | FreePats banks and Salamander builds |
| drumgizmo.org | DRSKit, MuldjordKit (flaky: answered "empty reply" to a custom User-Agent) |
| archive.org | Salamander originals |
| *.us.archive.org (e.g. dn601307.us.archive.org, ia*.us.archive.org) | archive.org download nodes |
| theremin.music.uiowa.edu | Iowa MIS |
| ftp.osuosl.org | MuseScore General |
| philharmonia.co.uk and philharmonia-assets.s3-eu-west-1.amazonaws.com | Philharmonia (low rank) |
| versilian-studios.com | Etherealwinds Harp, Versilian pages |
| www.voxengo.com | IRs |
| www.iks.rwth-aachen.de | Aachen AIR |
| www.openair.hosted.york.ac.uk | OpenAIR, only after verification (503 this session) |
| shop.karoryfer.com, rytmenpinne.wordpress.com, creativecommons.org | licence pages only (shop.karoryfer.com refuses curl; readable through WebFetch) |

## 8. Limits of this research

- Quality notes come from the libraries' own pages, the Hilbricht FOSS list and Bedroom Producers Blog; no formal reviews exist for most free libraries, and nothing was listened to or measured.
- Sizes marked in MB were read from HTTP Content-Length of the official download, or from the source page; "varies" means not measured.
- Karoryfer product pages carry no licence text; the licence is the vendor's blanket statement on its free-samples page plus the CC0 LICENSE file in each GitHub repository (three repositories had no LICENSE file at the root: Swirly Drums, Frankensnare, Black And Blue Basses).
- Iowa MIS and VCSL/VSCO 2 CE raw trees need our own SFZ mapping (or the SFZ branch/release); DrumGizmo native kits need conversion or the sfzinstruments ports.
- Jeux d'orgues, MSLP Vibes, Terkelsen marimba and the Discord SFZ GM bank were seen but their licence could not be read at the source, so they are left out.
- Content details that are not in quotation marks were not all read at the source this session. From memory and to be checked when the library is staged: the full Iowa MIS and Philharmonia instrument lists beyond the instruments named on the pages read, the jRhodes3d instrument model, the Aachen AIR and Voxengo room lists, and the layer counts of Shinyguitar, Ergo, Big Rusty Drums and Black And Blue Basses.
- The AVL Drumkits music exception is reported by the Hilbricht list; the licence PDF itself was not opened.

## 9. Measured outcomes (librarian, 2026-12-01)

The staged libraries were rated per role by the rule of V2 8.4 (`tools/librarian.py`: a 1/3-octave measure against reference recordings, then a blind A/B by measurement against the own synth). Verdicts and notes live in `engine/third_party.json` (`bank.ratings`); this table summarises them. Only positive definitions are pooled, each with an own-synth `fallback` (`engine/genres/<genre>/pool.json`); a weak or negative role stays on the own synth, and the pool's `wanted` entry says why. Roles written `role/piece` are kit pieces or variants rated separately. Some verdicts were not reached by the tool's rule: "set by hand" (VSCO strings ensemble roles, MuseScore choir), "not measured" (FreePats bagpipe and jaw harp, VCSL timpani, frame drum and hand chimes, the muted trumpets, the FreePats electric bass), and the Aachen rooms, measured from the responses with no A/B (a measured room has no own-synth counterpart). The per-role method is in `measured[].how` of the JSON twin.

| Library (resource) | Positive | Weak | Negative | Pooled definitions (genres) |
|---|---|---|---|---|
| `meatbass` (meatbass) | upright_bass, double_bass, bass | - | - | `bass.upright.meatbass.pizz` (caroling_crooner, hiphop, jazz_bigband, jazz_contemporary, jazz_cool, jazz_swing_combo, joc_tiganesc, romanian) |
| `shinyguitar` (shinyguitar) | archtop_guitar | - | - | `guitar.archtop.shinyguitar` (caroling_crooner, jazz_bigband, jazz_contemporary, jazz_cool, jazz_swing_combo) |
| `salamander_grand` (salamander-grand) | piano/against_own_piano | piano | - | none |
| `headroom_piano` (headroom-piano) | piano, piano/against_own_piano, piano_montuno | - | - | `piano.grand.headroom` (caroling, caroling_crooner, chamber_score, cinematic_hybrid, dubstep, jazz_bigband, jazz_contemporary, jazz_cool, jazz_swing_combo, latin_pop, pop_rock, trance) |
| `swirly_drums` (swirly-drums) | kit_brushes/tap | kit_brushes/sweep, kit_brushes/sweep.fast, kit_brushes | - | none |
| `virtuosity_drums` (virtuosity-drums) | kit/ride, kit/hat, kit/hatstick, kit | - | - | `kit.jazz.virtuosity` (caroling_crooner, jazz_bigband, jazz_contemporary, jazz_cool, jazz_swing_combo) |
| `vcsl` (vcsl-vibraphone) | - | vibraphone | - | none |
| `vsco2ce` (vsco2ce-trumpet) | trumpet, brass | lead_trumpet, trumpets, brass_stabs, trumpet_muted, trumpet_harmon_mute | - | `trumpet.vsco.open` (caroling, jazz_bigband, jazz_cool, romanian) |
| `vcsl` (vcsl-harp) | harp | - | - | `harp.vcsl` (caroling, caroling_crooner, chamber_score, cinematic_hybrid) |
| `vcsl` (vcsl-glockenspiel) | glockenspiel | - | - | `glockenspiel.vcsl` (caroling, caroling_crooner, chamber_score) |
| `vcsl` (vcsl-hand-chimes) | - | handbells | - | none |
| `vcsl` (vcsl-tubular-bells) | chimes | - | - | `chimes.vcsl` (caroling_crooner) |
| `vcsl` (vcsl-pipe-organ) | organ | - | - | `organ.pipe.vcsl` (caroling) |
| `vsco2ce` (vsco2ce-strings) | strings_high, strings, strings_low, contrabass, bass, strings_section, strings_pad, strings_spiccato | - | solo_violin, violin, lead, violin_lead, lead_violin | `contrabass.vsco` (chamber_score, transylvania_strings); `strings.cellos.vsco` (cinematic_hybrid); `strings.ensemble.vsco` (caroling, caroling_crooner, chamber_score, cinematic_hybrid, dubstep, hiphop, jazz_bigband, latin_pop, pop_rock, trance); `strings.violins.vsco` (cinematic_hybrid) |
| `vsco2ce` (vsco2ce-horn) | horn, french_horn, tenor_horn, horns | - | - | `horn.vsco.sus` (caroling, chamber_score, cinematic_hybrid, fanfare, jazz_cool) |
| `vsco2ce` (vsco2ce-trombone) | trombones, bass_trombone | trombone, baritone_horn | - | `trombone.vsco.sus` (caroling_crooner, cinematic_hybrid, jazz_bigband, latin_pop) |
| `vsco2ce` (vsco2ce-tuba) | - | tuba | - | none |
| `vsco2ce` (vsco2ce-flute) | flute, lead_flute | - | - | `flute.vsco` (caroling, caroling_crooner, chamber_score, jazz_cool, latin_pop) |
| `vsco2ce` (vsco2ce-clarinet) | - | clarinet | - | none |
| `vsco2ce` (vsco2ce-oboe) | oboe, lead_oboe | - | - | `oboe.vsco` (caroling, chamber_score) |
| `vsco2ce` (vsco2ce-bassoon) | - | bassoon | - | none |
| `aachen_air` (aachen-air) | church_reverb | hall_reverb, room_reverb, reverb | - | `ir.church.air.aula` (caroling) |
| `vcsl` (vcsl-percussion) | bass_drum, sleigh_bells, shaker, cowbell, suspended_cymbal, darbuka, darbuka/tek | congas, bongos, concert_snare, tambourine, claves, guiro, cabasa, clash_cymbals, gong, timpani, frame_drum | - | `cymbal.suspended.vcsl` (cinematic_hybrid); `perc.cowbells.vcsl` (jazz_contemporary, latin_pop); `perc.darbuka.vcsl` (joc_tiganesc, psytrance, romanian); `perc.shaker.vcsl` (jazz_contemporary, latin_pop, pop_rock); `perc.sleighbells.vcsl` (caroling, caroling_crooner) |
| `bigcat_cello` (bigcat-cello) | solo_cello | - | - | `cello.solo.bigcat` (chamber_score) |
| `meatbass` (meatbass-arco) | - | double_bass | - | none |
| `war_tuba` (war-tuba) | tuba | - | - | `tuba.wartuba` (caroling, cinematic_hybrid, fanfare, jazz_cool) |
| `bear_sax` (bear-sax) | baritone_sax | - | - | `sax.baritone.bear` (jazz_bigband, jazz_cool) |
| `mtg_solo_sax` (mtg-solo-sax) | tenor_sax, baritone_sax | alto_sax | - | `sax.tenor.mtg` (jazz_bigband) |
| `freepats_misc` (freepats-bagpipe) | - | dudas, duda, cimpoi | - | none |
| `vcsl` (vcsl-recorder) | - | sopilka | fluier, stabule | none |
| `upright_kw` (upright-piano-kw) | piano | - | - | `piano.upright.kw` (hiphop) |
| `freepats_accordion` (button-accordion-hn) | - | accordion | - | none |
| `freepats_nylon` (freepats-nylon-guitar) | nylon_guitar | - | - | `guitar.nylon.freepats` (latin_pop) |
| `freepats_eguitar` (freepats-eguitar-clean) | - | - | guitar_clean | none |
| `jrhodes3d` (jrhodes3d) | electric_piano | - | - | `ep.rhodes.jrhodes3d` (hiphop, jazz_contemporary) |
| `emilyguitar` (emilyguitar) | guitar_clean, electric_guitar_clean | - | - | `guitar.electric.emily` (jazz_contemporary, pop_rock) |
| `musescore_general` (musescore-general) | - | choir, wordless_chorus | - | none |
| `growlybass` (growlybass) | bass, electric_bass | - | - | `bass.electric.growlybass` (hiphop, jazz_contemporary, latin_pop, pop_rock) |
| `ergo_eub` (ergo-eub) | - | baby_bass | - | none |
| `freepats_ebass` (freepats-electric-bass) | - | - | bass | none |
| `freepats_eguitar` (freepats-eguitar-dist1) | - | - | guitar_distorted | none |
| `naked_drums` (naked-drums) | kit/snare, kit/ride, kit/crash, acoustic_snare | kit/kick, kit/hat, kit | - | `kit.rock.naked` (dubstep) |
| `freepats_misc` (freepats-jaw-harp) | - | jaw_harp, drymba, vargans | - | none |

Where the measurement went against the ranking of section 3:

- **Piano**: Salamander was ranked first, but against the jazz synth `jazzpiano` it was weak (measure pass, the blind A/B picked the own synth); the Headroom piano was positive (a tie in the A/B, and the closer of the two to the own `piano` references, 4.72 dB against 6.04). Every pooled grand is `piano.grand.headroom`; Salamander is not pooled.
- **Nylon guitar**: ranked `own_synth` > `freepats_nylon` (and section 5 expected the synth to be better); the FreePats guitar was positive (6.9 dB against the own `acguitar`'s 16.2, blind A/B picked the sample). latin_pop plays it.
- **Electric bass**: `freepats_ebass` was ranked first (jazz_contemporary, latin_pop) but is negative (nothing above A2); `growlybass` is positive and pooled.
- **Clean electric guitar**: `freepats_eguitar` was ranked first for pop_rock and negative by measurement; `emilyguitar` (ranked third) is positive and pooled. The FreePats distorted guitar is negative as well; distorted guitar stays on the own synth.
- **Contrabass / double bass**: `meatbass` was ranked first; its pizzicato is positive (the pooled upright bass), but its arco is weak (the bow speaks in about 0.58 s). The bowed contrabass is VSCO 2 CE (`contrabass.vsco`, chamber_score and transylvania_strings).
- **String sections**: VSCO 2 CE matched its rank, but the ensemble role was set positive by hand over the tool's "weak" (closer to the Iowa references, 2.76 dB against the own strings' 7.84; the fail is in the tool's rule, see the rating note).
- **Brushes, vibraphone, accordion, baby bass, clarinet, bassoon, recorders**: the first-ranked library (`swirly_drums`, `vcsl`, `freepats_accordion`, `ergo_eub`, `vsco2ce`, `vcsl`) was weak or negative; these roles stay on the own synth.
- **Rock kit**: `naked_drums` (ranked first for pop_rock) is weak as a kit (kick and hi-hat fail; snare, ride and crash positive) and costs about 2.4 GB of RAM and 20-30 s per kit track; only its snare is pooled (dubstep `acoustic_snare`).
- **Reverb**: Aachen AIR fills the church only (`ir.church.air.aula`, T20 3.37 s, the caroling `church_reverb` return). It has no concert hall, and its small rooms (0.24-0.84 s) are not the rooms the genre docs describe, so hall and room roles keep the engine reverb.
