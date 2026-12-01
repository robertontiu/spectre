# Cool jazz: Mix (genre config)

Adds to [docs/steps/mix.md](../../steps/mix.md). The mix is a small group in one room, heard at moderate level, with the dynamics the players made. All sourced mixing practice here is carried from the v1 jazz research ([reference.md](reference.md) "EQ map", "Mixing"), which was made for a vocal swing combo: the rhythm-section rows apply unchanged; the horn rows are new and are marked.

## The picture

- **Space.** One shared room: every instrument sends a little to one room reverb whose return is high-passed at 200 Hz (Senior used one "empty club" convolution of about 3 s as a mono send). The lead may have its own plate (White: 2.8 s decay, 50 ms pre-delay, lows rolled off under 200 Hz, used there on a voice). Never a big hall. Width comes from the room, not from doubling [R: reference.md "Mixing"].
- **Placement** (audience view) [R: reference.md, from Senior 2008; guitar and piano positions hand-tuned there]: drums centre with the overheads narrowed to about 50%; bass centre or slightly off; a comper to one side at about 30-40%; the lead centre. Horns of a pair sit next to each other, not hard left and right, so that they fuse [I]. A nonet spreads across the stage in its pairs.
- **Levels.** The lead about 0 to +3 dB over the sum of the rest by the earlier unweighted stem reading, +1.7 to +4.7 LU as `mix.lead_level` reads it (K-weighted, gated; converted from hand-tuned: the old figure, read by the earlier unweighted stem RMS, plus the difference between the two readings measured on the same renders, +1.7 LU on the combo's sessions 022-028 [M, 2026-12-01]; v1 measured +1 to +3 dB for a lead *voice* from records, Gerdes & Siedenburg 2023). The counter-line 2-4 dB under the lead when the two are equals, about 9 LU under when it is a subtone guide-tone line [R: LESSONS.md 021]. A comper 6-10 dB under the lead, up 3-6 dB for its own solo (White automated the guitar up for the solo). The ride clearly audible; the kick barely there [R: reference.md "Mixing"; the numbers hand-tuned there except the voice].
- **Glue.** No sidechain and no pumping. Light bus compression only: 1.1:1 (Senior) to 2:1 with 3-4 dB on the loudest passages (White). Parallel compression on the drums at most [R: reference.md "Glue"].
- **Compression per source** [R: reference.md, Senior and White]: bass 2:1-4:1 with about 3 dB; drums light, about 2 dB; piano parallel 1.7:1; a lead voice 3:1-4:1 with up to 4 dB. Horn leads: at most what the voice gets, and less is normal (hand-tuned).
- **Low end and top end.** The bass is the only low source: body resonance about 60-70 Hz with little energy below. Mono below 80 Hz (hand-tuned in v1). The top is cymbals and brushes; no "air" shelf [R: reference.md "Low end and top end"].
- **The `classic` strand** (1949-1964 sound, only when the brief asks): narrower, midrange-heavy, often mono; the 1960s records "were often mono or hard-panned" [R: reference.md "Mastering per strand", strand D; iZotope via reference.md].

## EQ map

The rhythm-section rows are the v1 `jazz` map (engine/eqmaps.json, tolerance 9 dB) [R: reference.md "EQ map", with its sources per row]. `lead` and `horn` are new roles for this genre; their rows are hand-tuned and need a sourced pass (README open issue 4). The map is `jazz_cool` in engine/eqmaps.json: set the mix layer's `genre` to `jazz_cool` for `eq: auto` to use it.

| Role | High-pass | Cut or control | Owns | Source |
|---|---|---|---|---|
| `bass` (upright) | 35-40 Hz | -1 to -2 dB at 300-400 Hz, a dip near 2 kHz | 60-200 Hz, 800 Hz-1.5 kHz (finger and string) | Senior 2008; White 2019 [R] |
| `kick` (jazz 18") | 40 Hz | a notch near 100 Hz if it booms against the bass | 60-80 Hz (soft), the beater 2-4 kHz quietly | Senior 2008 [R]; bands hand-tuned in v1 |
| `snare` (brushes, sticks) | 100 Hz | 300-500 Hz | 150-250 Hz body, 2-5 kHz the brush | Senior 2008; hand-tuned in v1 |
| `ride` (ride, hi-hat, overheads) | 150-200 Hz | around 175 Hz; a gentle shelf of -2.5 dB from 2.5 kHz if harsh | 3-12 kHz | Senior 2008 [R] |
| `guitar` (archtop) | 75-100 Hz | rolled off above 2.6 kHz; 200-300 Hz if boomy | 200 Hz-2 kHz | White 2019 [R] |
| `piano` | 60-80 Hz | 200-400 Hz under the lead | 500 Hz-4 kHz | iZotope; hand-tuned in v1 |
| `lead` (horn, vibraphone) | 100-150 Hz (baritone 60 Hz) | 200-400 Hz if boxy; 2-4 kHz if a muted trumpet is hard | 400 Hz-3 kHz | **hand-tuned**: no source read for horn rows |
| `horn` (supporting winds) | as `lead` (tuba 40 Hz, trombone and French horn 70 Hz) | 200-400 Hz when three or more play | 300 Hz-2 kHz, under the lead | **hand-tuned** |
| reverb return | 200 Hz | -2 dB at 4.8 kHz | | Senior 2008; White 2019 [R] |

Cross-check carried from v1: the three sources agree on a dark guitar, a high-passed reverb return and a bass whose weight is 50-110 Hz; the kick notch at 100 Hz and the bass shelf at 81 Hz are one engineer's moves on one recording [R].

## Shared rules, configured

| Rule | Value here | Source |
|---|---|---|
| mix.general.R1, target | the strand's curve ([master.md](master.md)); within ±4 dB per region | measured, see master.md |
| mix.general.R2, lead masked share | at most 35% (shared); the counter-line at most 50% while the head plays | shared; the second value hand-tuned |
| mix.general.R4, mono point | 80 Hz | v1, hand-tuned [R] |
| mix.general.R7, lead level | +1.7 to +4.7 LU against the rest in head sections | Gerdes & Siedenburg via reference.md (a sung lead: +1 to +3 dB); instrument range converted from hand-tuned (sessions 022-028) |
| mix.general.R10, returns | high-pass at least 200 Hz | Senior; White [R] |
| mix.general.R11, width | not measured (the catalogue data is mono); warn outside -16 to -8 LU side minus mid; `classic`: no lower limit | hand-tuned; [R: MASTERING.md "Stereo width" for the scale] |
| mix.general.R12, crest | per-region crest in the peak section at least 10 dB in the mids; warn | dynamics are kept [R: reference.md]; the value is hand-tuned, not measured |
| mix.general.R13, EQ extreme | at most 4 dB per band on acoustic sources (shared 6) | "how light the moves are": the v1 sources' moves are 1-3 dB except two notches [R]; hand-tuned |
| mix.general.R17 | compression may not reduce the lead's phrase span below 3 LU ([performance.md](performance.md)) | this config |

## Rules

- **mix.jazz_cool.R1** [tool] The mix has no sidechain compression or ducking keyed from the drums, and the mix bus compressor, if any, has a ratio of at most 2:1 and at most 4 dB of gain reduction. *Check:* `mix.bus_dynamics`. *Source:* Senior 2008 (1.1:1 plus a slow limiter); White 2019 (2:1, "only to catch occasional peaks") [R: reference.md "How loudness is reached", "Glue"].
- **mix.jazz_cool.R2** [tool] At most two reverb returns exist (the room, and a plate for the lead), and every pitched instrument and the drums send to the room. *Check:* `mix.returns_filtered`, configured with a return count and the shared-send requirement. *Source:* one shared room [R: reference.md "Mixing"]; microphone bleed makes a room group one sound [R: reference.md "Characteristic imperfection"].
- **mix.jazz_cool.R3** [tool] Below 120 Hz the kick stem is at least 6 dB under the bass stem in every section where both play. *Check:* `clarity.low_end_owner`, configured with `bass` as the only low-end role and the kick margin. *Source:* "the kick is a feathered pulse, not a low-end source"; "the kick is barely there" [R: reference.md]; the 6 dB margin is hand-tuned.
- **mix.jazz_cool.R4** [tool] The timing offsets of Groove, Parts and Performance are intact: no track is time-aligned or delayed in the mix by more than 1 ms against its layer's placement. *Check:* `mix.timing_untouched`. *Source:* "do not 'fix' the hi-hat's early placement" [R: reference.md "Mixing", time alignment]; the players "are not quantised and not aligned" [R: "Characteristic imperfection"].
- **mix.jazz_cool.R5** [guide] Balance a horn pair by level, not by EQ: within about 2 dB of each other when they are equals, and if they do not fuse, send it back to Parts for a register change (mix.general.R14). *Source:* PRODUCTION.md 2, point 7 [R]; [I].
- **mix.jazz_cool.R6** [guide] Ride the soloist up 2-4 dB for the solo and back for the ensemble; that is the only automation the idiom needs. *Source:* White 2019 [R: reference.md].
- **mix.jazz_cool.R7** [guide] (retired 2026-12-01: voice work dropped, Spectre makes instrumentals only) Was: Keep early reflections off a sung lead in `voice` mode: they smeared the words in the engine's test; send the voice to the reverb only.
- **mix.jazz_cool.R8** [guide] Brushes are noise: check them on the phone view between the hits, and lower or low-pass them in the mix, never in the master. *Source:* mix.general.R24; LESSONS.md [R].

## Rule room

**Fixed 50% / free 50%**, as shared (tested). Fixed: no ducking from the drums and a light bus compressor, at most two reverb returns with everyone in the room, the kick under the bass below 120 Hz, the played timing left intact. Free: the balance, the pans, the EQ, the room's size and level. First value; derivation of the shared values: [control-run1-analysis.md](../../v2/control-run1-analysis.md).

## Checks needed

| Check id | What it measures | Default here | Threshold source | Rules |
|---|---|---|---|---|
| `mix.bus_dynamics` (new) | presence of sidechain or ducking keyed from a drum track; mix-bus compressor ratio and largest gain reduction | none; at most 2:1; at most 4 dB; error | Senior, White via reference.md | R1 |
| `mix.returns_filtered` | high-pass per return | at least 200 Hz; warn | Senior, White via reference.md | R2, mix.general.R10 |
| `mix.space_count` | number of returns; every instrument has a send to the room | at most 2 returns; warn | Senior, White via reference.md | R2, mix.general.R10 |
| `clarity.kick_under_bass` | kick stem against bass stem below 120 Hz, every section | at least 6 dB under; warn | hand-tuned | R3 |
| `mix.timing_untouched` (new) | per track: mix-layer delay or alignment offset | at most 1 ms; error | reference.md | R4 |
| `spectrum.strand_target_dev` (`spectrum.target_dev` off) | premaster against the strand's curve (`jazz_cool_modern`, or `jazz_cool_classic`) | ±4 dB per region; warn | shared | mix.general.R1 |
| `clarity.masked_share` | lead; counter-line during the head; any stem | 35%; 50%; 90% | shared; hand-tuned | mix.general.R2 |
| `mix.low_end_mono` | below 80 Hz | at least 0.9; error | v1, hand-tuned | mix.general.R4 |
| `mix.lead_level` | lead against the rest in head sections | +1.7 to +4.7 LU; warn | converted from hand-tuned (sessions 022-028) | mix.general.R7 |
| `mix.width` | side minus mid | -16 to -8 LU; warn | hand-tuned, unmeasured | mix.general.R11 |
| `clarity.crest` | mid-region crest in the peak section | at least 10 dB; warn | hand-tuned | mix.general.R12 |
| `mix.eq_extreme` | largest static EQ move per band | at most 4 dB; warn | hand-tuned | mix.general.R13 |
| `clarity.lowmid_crowd`, `clarity.role_empty`, `mix.mono_fold`, `mix.headroom`, `phone.top_end`, `ring.tone`, `mix.section_contour`, `performance.loudness_span` | as shared | shared | shared | mix.general |

## Sources

[R] [reference.md](reference.md) "EQ map", "Glue", "Low end and top end", "Characteristic imperfection", "Mixing" (Senior, SOS Mix Rescue 2008; White, SOS Mix Rescue 2019; iZotope "9 tips for mixing jazz"; Gerdes & Siedenburg 2023); docs/LESSONS.md session 021; docs/PRODUCTION.md 2; docs/MASTERING.md "Stereo width".
