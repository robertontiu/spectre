# jazz_bigband: Palette

Genre config for [docs/steps/palette.md](../../steps/palette.md). A **light** step: the chairs of a big band are conventional. The choices are how each section is built from the pool, the doubles and mutes, and who is featured.

## The band

"A big band usually consists of 10 or more musicians with four sections"; early bands had "two or three trumpets, one or two trombones, three or four saxophones, and a rhythm section of four instruments"; "lead parts (including first trumpet, first trombone, and first alto sax)" [V: Wikipedia "Big band"]. The v1 reference set: "4-5 saxes, 4 trumpets, 4 trombones, rhythm section, sometimes strings" [R: JAZZ.md strand B]. The usual full line-up is five saxes (two altos, two tenors, a baritone), four trumpets, four trombones (the fourth often a bass trombone), piano, guitar, bass and drums [B: common practice; not opened].

| Role | Chairs | Notes |
|---|---|---|
| `sax_section` | alto 1 (lead), alto 2, tenor 1, tenor 2, baritone | one track per chair, so Parts can voice them |
| `trumpet_section` | trumpet 1 (lead) to 4 | mutes are a colour and also lower the level: cup, plunger, harmon, bucket, straight [V: scoredchanges.com] |
| `trombone_section` | trombone 1 (lead) to 3, bass trombone | |
| `lead` | the featured horn (tenor, alto or trumpet), or `sections` | the brief's `feature` line |
| `comp` | piano | sparse fills; lays out under dense ensemble writing |
| `guitar` | archtop | four to the bar (Freddie Green) [R: JAZZ.md timeline] |
| `bass` | upright | the only low source below the baritone and bass trombone |
| drums | `kick`, `snare` / `brush`, `hat`, `ride`, `crash` | the crash catches ensemble figures |
| `strings` (optional) | a section | the crooner orchestra |
| `room` | one shared space | |

`clarity.role_empty` core roles: `bass`, the time (`ride` or `brush`), and in any section the form marks `tutti` or `shout`: `sax_section`, `trumpet_section`, `trombone_section`.

## The pool: ranked candidates (docs/v2/instrument-research.md section 3)

**What the pool plays** (`engine/genres/jazz_bigband/pool.json`, librarian 2026-12-01). Sampled where the candidate was rated positive (V2 8.4, by measurement or by hand with the reason; the numbers are each library's `bank.ratings` in `engine/third_party.json`), with the own synth as the fallback: `piano` (`piano.grand.headroom`), `upright_bass` (`bass.upright.meatbass.pizz`), `kit` (`kit.jazz.virtuosity`), `archtop_guitar` (`guitar.archtop.shinyguitar`), `tenor_sax` (`sax.tenor.mtg`), `trumpet` (`trumpet.vsco.open`), `bass_trombone` (`trombone.vsco.sus`), `strings` (`strings.ensemble.vsco`), `baritone_sax` (`sax.baritone.bear`). Own synths: `alto_sax`, `trombone`, `lead_horn`, `kit_brushes`. Every weak, unmeasured or missing candidate is under the pool's `wanted` with its measured reason or the search. Against the ranking below: the Headroom piano plays, not the Salamander. The alto chairs stay the own `sax` (MTG alto rated weak: the blind phrase went to the own synth); the trombone chairs stay the own `brass` (VSCO trombone rated weak as a solo trombone); `bass_trombone` plays the sampled tenor trombone, which stops at A♯1 (a lower line takes the own synth). Each chair is one solo instrument on its own track: no section recordings exist. The room keeps the engine reverb: the Aachen AIR rooms (T20 0.24-0.84 s) are in the bank as `ir` definitions and play through a return of type `ir` (docs/MANUAL.md "Bank instruments"), but none is the room of about 3 s the jazz mix describes, so `room_reverb` is rated weak. The rankings in the table rest on licence, content and reviews, from before the measurement.

| Role | Ranked candidates |
|---|---|
| piano | `salamander_grand` > `headroom_piano` > `vcsl` > `iowa_mis` > `own_synth` |
| upright bass | `meatbass` > `sneakybass` > `vsco2ce` > `iowa_mis` > `own_synth` |
| drum kit, sticks | `virtuosity_drums` > `drskit` > `naked_drums` > `own_synth` |
| drum kit, brushes | `swirly_drums` > `drskit` > `own_synth` |
| archtop guitar | `shinyguitar` > `black_green_guitars` > `own_synth` |
| room reverb | `aachen_air` > `voxengo_ir` > `own_synth` |
| sax section, alto | `mtg_solo_sax` > `weresax` > `iowa_mis` > `philharmonia` > `musescore_general` |
| sax section, tenor | `mtg_solo_sax` > `vcsl` > `freepats_tenor_sax` > `musescore_general` |
| sax section, baritone | `bear_sax` > `mtg_solo_sax` |
| trumpet section | `vsco2ce` > `iowa_mis` > `musescore_general` > `own_synth` |
| trumpet, muted | `vsco2ce` > `own_synth` |
| trombone section | `vsco2ce` > `iowa_mis` > `musescore_general` > `own_synth` |
| bass trombone | `iowa_mis` |
| lead solo horn | `own_synth` > `mtg_solo_sax` > `vsco2ce` |
| strings section | `vsco2ce` > `own_synth` |

**The section problem** [R: instrument-research.md sections 4 and 5]: no free library holds true section recordings of saxes or brass. A section is built from solo samples, one player per chair, with detune and timing spread between the chairs, or the engine's own section synth is kept. Flugelhorn, cornet and euphonium do not exist in the pool; trumpet and trombone stand in. The featured horn stays the own `sax` synth for now (the sampled saxes have two velocity layers and no legato, scoops, falls or growl), and the samples are A/B'd for section chairs.

**Engine today** [R: JAZZ.md "Engine mapping"; MANUAL.md]: `brass` plays whole sections (`trumpets` 3 players, `trombones` 3, `bass_trombone` 1, `horns` 4, `tuba` 1) as one polyphonic stereo instrument; `sax` is one monophonic horn (tenor A♭2-E5, alto D♭3-A♭5 sounding, no altissimo); there is **no sax section**. JAZZ.md ruled the strand out for that reason. A sax section of five `sax` tracks is untested.

## Nearest wrong sounds (palette.general.R10 reads this list)

- one "brass" pad standing for three sections (no chairs, so no voicings);
- synth brass or a horn stab sample;
- a sax section that is one sax copied five times with no spread (phasing, a single giant horn);
- an electric bass or a pop kick; a snare backbeat outside a declared shout [R: JAZZ.md "Nearest wrong sounds"];
- a big hall: a big band is a large room, not a cathedral [I from JAZZ.md "a jazz combo is a room"].

## The static guard

Brushes, hi-hat and ride made of noise read as "static" when they sit over the band's quiet passages (sessions 022, 023, cured in 024-027) [R]. The guard of `jazz_swing_combo` is copied here for the own-synth instruments: brush sweep low-pass 2800 Hz at 24 dB/oct, high-pass 300 Hz, `tone` -1; brush tap high-pass 350 Hz, low-pass 6000 Hz; hat foot high-pass 600 Hz, low-pass 6500 Hz; ride low-pass 9000 Hz (hand-tuned on two combo tracks). In a big band the horns mask more of it, and the brighter `jazz_bigband` curve (2-3.5 dB more at 3-6 kHz) may want the ride more open: the measured check decides, and the filter values are a starting point here [I].

## Rules

- **palette.jazz_bigband.R1** [tool] The cast has a sax, a trumpet and a trombone section of at least 3 chairs each, each chair its own track, plus bass and drums; 10 to 18 players in all. *Check:* `palette.section_chairs` (the chairs), `palette.ensemble_size` (the size). *Source:* Wikipedia "Big band" [V]; JAZZ.md strand B [R]; the bounds are hand-tuned.
- **palette.jazz_bigband.R2** [tool] The chairs of one section are not copies: each chair differs from its neighbours in tuning offset or sample set, and the section declares a timing spread. *Check:* `palette.section_spread`. *Source:* instrument-research.md section 4 ("unison layering with detune and timing spread") [R]; values hand-tuned.
- **palette.jazz_bigband.R3** [tool] The noise bed stays under the band in the audition loop: the brush sweep at least 12 dB under the lead or the loudest section, and no noise source the loudest stem above 3 kHz in more than 30% of frames. *Check:* `clarity.noise_bed`. *Source:* sessions 022, 023 (measured on a combo) [R]; untested on a big band.
- **palette.jazz_bigband.R4** [tool] Below 100 Hz only the bass and the kick have energy, and the kick is at least 6 dB under the bass. *Check:* `clarity.low_end_owner` (the other stems), `clarity.kick_under_bass` (the kick margin). *Source:* JAZZ.md "Low end and top end" [R]; hand-tuned.
- **palette.jazz_bigband.R5** [judge] Each section names its lead chair, and the palette says who is featured (an instrument or `sections`), matching the brief. *Source:* Wikipedia "Big band" (lead parts) [V]; Mossman, step 1 [V].
- **palette.jazz_bigband.R6** [judge] Every mute or double the palette casts has a stated place in the chart's plan (a section, a colour), and none is cast that the brief's mission does not need. *Source:* scoredchanges.com (colour choices; a mute takes time to put in) [V].
- **palette.jazz_bigband.R7** [guide] Think of colour as combinations: a muted trumpet with an alto, trombones under a tenor, saxes in unison against brass in harmony. *Source:* scoredchanges.com; Mossman [V].
- **palette.jazz_bigband.R8** [guide] Hold one colour back for the last chorus. *Source:* scoredchanges.com ("keep something in reserve") [V].
- **palette.jazz_bigband.R9** [guide] If the sampled section sounds like one instrument multiplied, keep the own section synth and say so. *Source:* instrument-research.md section 5 [R].

## Rule room

**Fixed 75% / free 25%.** The shared value. Fixed: the four sections, the chairs, the pool. Free: how each section is built, the mutes and doubles, the featured horn, every tone parameter.

## Shared rules, configured

| Rule | This genre's value | Source |
|---|---|---|
| palette.general.R3 | core roles as above | above |
| palette.general.R4, R9 | a section is treated as a stack of chairs: each chair states its voice (lead, 2nd, ...), and only the lead chair is the reference for the transient | [I] |
| palette.general.R5 | low-end roles `bass`, `kick`; sub line 100 Hz (the baritone sax and bass trombone reach down to about 65-70 Hz in notes, which is why the line is not higher) | [B: instrument ranges]; hand-tuned |
| palette.general.R8 | curve `jazz_bigband` | JAZZ.md [R] |

## Checks needed

| Check id | What it measures | Value here | Threshold source | Rules |
|---|---|---|---|---|
| `palette.section_chairs` | chairs per horn section (palette.marks.sections), each chair a one-voice track | at least 3 per horn section; error | Wikipedia [V]; hand-tuned | R1 |
| `palette.ensemble_size` | players in all | 10-18; error | Wikipedia [V]; hand-tuned | R1 |
| `palette.section_spread` (new) | per section: distinct tuning offsets or sample sets across chairs; a declared timing spread | every chair distinct; spread 5-20 ms; warn | instrument-research.md; hand-tuned | R2 |
| `clarity.noise_bed` | sweep against the loudest pitched stem; noise stems above 3 kHz | at least 12 dB under; at most 30%; warn (untested here) | combo sessions 022, 023 | R3 |
| `clarity.low_end_owner` | energy below 100 Hz per stem | bass and kick only; warn | JAZZ.md; hand-tuned | R4 |
| `clarity.kick_under_bass` | kick stem against bass stem below 100 Hz, peak section | at least 6 dB under; warn | JAZZ.md; hand-tuned | R4 |
| `palette.in_pool`, `palette.roles_declared`, `clarity.role_empty`, `clarity.stack_overlap`, `palette.lead_bite`, `ring.tone`, `phone.top_end` | as shared | shared defaults | shared | shared R1-R8 |

## Sources

- [V] Wikipedia "Big band"; scoredchanges.com "Planning an arrangement"; Mossman (URLs in [workflow.md](workflow.md)).
- [R] docs/JAZZ.md "Strands", "Engine mapping", "Layer roles and the EQ map"; docs/v2/instrument-research.md sections 3-5; docs/MANUAL.md (`brass`, `sax`); sessions 022, 023.
