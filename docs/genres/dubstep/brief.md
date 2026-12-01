# Dubstep: Brief (genre config)

Adds to [docs/steps/brief.md](../../steps/brief.md).

Evidence tags as in [docs/steps/README.md](../../steps/README.md) "Sources": [V] verified, [B] a book, [R] sourced or measured (the source is named), [I] inference, hand-tuned (a starting value that moves with the owner's verdicts). An id after the tag ([R S6]) names the source group in this genre's README "Sources".

## The shared core

Holds in every strand; lose it and the track stops being dubstep [R S3, S6]:
1. Written at 138-150, felt at half time: kick on 1, the snare's weight on 3.
2. A sub-bass that is felt, mono, clean, separate from everything above it.
3. The bass (or bass voices) carries the identity of the track; the drop is where it speaks.
4. Build-and-drop dramaturgy with space: silence and gaps before and inside drops are part of the impact.
5. Loud, dense masters reached by clipping in stages.

## Ranges the brief is checked against

| Field | Genre range | By strand | Source |
|---|---|---|---|
| `tempo_proposed` | **138-150 bpm, felt in half time (69-75)**; default 140 for a deep frame, 145 for a heavy-strand brief | deep / 140: 138-142; riddim: 144-150 (measured middle half), default 145; tearout: 138-150; melodic: 135-150; colour: 140-150; hybrid: about 140; a D&B switch section may go to 170-174 | [R S1, S2]: the catalogue median is 140 every year 2006-2018, 148 in 2019, 145 in 2020-21; Mixgraph's median 145, middle half 140-150; the defaults are hand-tuned inside the measured range |
| `length` | **3:30-4:30, aim 3:50-4:00** (the original mix; no extended-mix habit) | riddim 3:10-4:10 (median 3:39); melodic 3:47-5:09 (median 4:18) | [R S2]: 2020-21 median 3:42 (middle half 3:15-4:21), against 4:33-4:36 in 2008-13 |
| `strand` | one of `deep`, `riddim`, `tearout`, `melodic`, `colour`, `hybrid`, `modern` (no strand named: the producer chooses inside the modern era) | | [R S3, S4] |
| `key_proposed` | a minor or Phrygian centre whose root gives a sub fundamental of **40-60 Hz** (E1 to B1) | | [R S7]; minor keys [V S13]; the note range is arithmetic on 40-60 Hz |
| `lead_mode` | `instrument`: the lead is the mid-bass | see "Lead mode" below | [R S3, S6] |

Strand master keys in `engine/genres.json` `master_by_strand`: `modern`, `newest`, `riddim` (also tearout, briddim), `melodic` (also colour bass), `deep`, `quiet_section`.

**Lead mode.** `instrument` (default): the mid-bass is the lead; a melody, if any, lives in the intro and breakdown. `vocal_ready` is unusual here: if asked, the drop keeps a gap for a later voice. Spectre makes instrumentals only: a wordless `vox2` chop may be an instrument colour, never a sung line.

## The strands

| Strand | Tempo | Drums | Bass | Form | Source |
|---|---|---|---|---|---|
| **deep / 140** (UK roots, revived 2023-26) | 140 (138-142) | minimal half-time, swing, broken drums, breakbeat chops, garage hats | a cavernous sub as the whole conversation, soft wobbles, almost no mid-range distortion | DJ-led, patient, dread-heavy space, reverb and delay as composition | [R S3, S4] |
| **riddim** (and briddim) | 140-150 | triplet percussion, the kick on the snare, a quieter kick on 2 and 4 | one looping metallic motif, square LFOs, wide delays, flanger and chorus | 8-bar drop halves, false drops; the motif changes by processing, not new sections | [R S3, S6] |
| **tearout / deathstep** (metal and deathcore crossover 2025-26) | 138-150 | a sub kick on 1, a metallic pan snare with a long noise tail on 3 | FM and wavetable cores, serial resampling, heavy multiband distortion, machine-gun stabs, comb-filtered screeches, multiband OTT | hard, mechanical drops, switches every few bars | [R S3, S4] |
| **melodic** | 135-150 | a half-time skeleton, not trap | heavy sub and mid-range FM growls under supersaw stacks, cinematic pads, plucky arpeggios | chords and a hook set up beauty and brutality in one drop | [R S3, S4] |
| **colour** (colour bass, melodic riddim) | 140-150 | kick and clap, swung syncopated hats | growls that ring as chords (vocoders, resonators, pitch-mapping), bright, detuned | riddim-like drops with harmony | [R S3] |
| **hybrid** (trap crossover) | about 140 | 808s, hat rolls, trap snares beside half-time drops | an 808 sub plus dubstep mid-bass | drops alternating trap and dubstep | [R S3, S4] |
| D&B-switch hybrids (2023-) | 140-150 switching to 170-174 | half-time to D&B breaks inside a track | neuro and reese | tempo-switch drops | [R S4] |

Shared across strands: the half-time feel, a clean mono sub at 40-60 Hz, 8-bar drop halves, a second drop that differs from the first. Varying: the sub's share (dominant in deep, under the mid-bass in heavy strands), the mid-bass (absent or soft in deep, one motif in riddim, many switching voices in tearout, chords in colour, under supersaws in melodic), loudness (master.md) [R S2, S3, S6]. Experimental ("wook") bass has no defining source and is not a strand here.

**The newest sound (2024-2026)** [R S1, S2, S4]: 145-150 bpm for the US strands, 140 for the UK revival; 3:30-4:00; drops whose character keeps changing (layered resampling, complex modulation, glitch-like switches inside a drop); precision and silence (clean metallic textures, the silence between phrases carrying as much as the phrases); control and minimalism in the UK revival; metal and deathcore fusion in tearout (distorted bass between punishing drums, tension before the drops); hyper-clean, wide melodic records; warping bass stabs, abstract percussion and textures panning across the field instead of one screech; tempo switches to 170-174; loud masters by clipping; the tonal target `dubstep_2018`.

## A worked example: a feeling of captivity

The first dubstep track had the feeling of being taken and held captive against one's will: the fight, the panic, then cold acceptance and finally absence [R S10]. Its brief shows how one feeling picks and combines strands:
- **Frame:** a deep / 140 frame (tempo, space, the sub as the subject) carrying two heavy strands inside it, tearout for the fight and riddim for the acceptance, with the absence returning to the deep strand's emptiness; 140 bpm.
- **The fight** needs two forces: call and response between two bass voices (the captor and the captive) in drop 1, tearout's switching voices and machine-gun stabs, the answers cut off before they finish.
- **The panic** is a rise in rate, not in tempo: the subdivision climbs (the wobble from 1/4 to 1/8 triplet to 1/16, stabs to 1/16 triplets, hats doubling), and the bass's modulation is pushed into the roughness range, 30-150 Hz amplitude modulation, the acoustic niche screams occupy and that listeners rate as most alarming [R S8]. A brief switch to 170-174 for 4-8 bars is the alternative device [R S4].
- **Cold acceptance** is riddim's principle: one motif that loops and changes only by modulation. In drop 2 there is one voice, no response, the same phrase, narrower, the roughness drained, a darker filter, a steady sub.
- **Absence** is the deep strand's space taken to its end: the mid-bass leaves first, then the drums, then the sub; what is left is the reverb and a frozen grain cloud of the motif, then silence.

**Its arc** (128-144 bars = 3:39-4:07 at 140; counts hand-tuned inside the sourced form): intro 16 (a sparse beat or none, a pad fragment, the motif once, clean) · build 1, 8 (the captor's voice under the pad, a false drop of 2-4 bars) · drop 1, 24 (call and response; at the second half the response shortens; at the third it is cut off mid-phrase) · switch, 8 (the panic; a hard cut to silence) · breakdown 16 (the motif in slow motion, alone with the sub) · build 2, 8 (loses energy: no riser, no roll, a filter closing, one beat of silence) · drop 2, 24-32 (one motif, mono, darker, kick and snare only, slowly losing harmonics) · outro 24-32 (mid-bass, drums, then the sub stop; a frozen grain cloud; near-silence).

**Its nearest wrong feelings** (editorial, hand-tuned):

| Wrong feeling | What it sounds like | What separates the brief |
|---|---|---|
| a horror trailer | braams, shrieks, jump-scare hits, a grooveless drone, a final stinger | the struggle has a body: a half-time groove and riffs that fight back; no stingers |
| generic festival brostep aggression | every drop at maximum, shouts and air horns, triumphant riffs, drop 2 a louder copy | energy falls across the track: drop 2 colder and simpler, the build into it losing energy |
| a video-game boss fight | orchestral hits and choir stabs, a heroic minor-key lead, 8-bit bleeps, a phase two that ends in victory | no hero and no victory; the second phase is surrender |
| sad ambient | beatless, warm minor pads, piano | acceptance is cold, not sad: the beat and the motif carry on mechanically |
| shock without feeling | gore samples, random violence, distortion everywhere all the time | every harsh sound has a place in the arc and is taken away later; the roughness peaks once |
| melodic-dubstep catharsis | supersaw chords and a hook lifting into release | the brief ends in absence, not hope |

What the owner's verdict on it taught is in form.md and detail.md (the drop's arrival comes from subtraction) [R S11].

## Rules

- **brief.dubstep.R1** [tool] `strand` is one of the seven values above, and `tempo_proposed` and `length` lie inside that strand's range (or the brief carries a `deviation` entry). *Check:* `brief.fields` (the seven strands); `brief.in_genre_range`, with the strand table (each strand's range in its block in checks.json; `hybrid` 138-142 is hand-tuned from "about 140"). *Source:* [R S6, S2].
- **brief.dubstep.R2** [tool] `key_proposed` names a root between E1 and B1 for the sub. *Check:* `brief.sub_root_range`. *Source:* sub fundamental 40-60 Hz [R S7]; warn.
- **brief.dubstep.R3** [judge] The brief says what the bass is in this track's story: one voice or two, and what each stands for or does (a call and its answer, one motif that never changes, a voice that is taken away). A brief that names only "heavy bass" fails. *Source:* the bass carries the identity [R S3]; the worked example above [R S10].
- **brief.dubstep.R4** [judge] The brief states the direction of energy across the two drops (drop 2 higher, equal but different, or lower on purpose) and its `wrong_feelings` include at least one of the genre's own neighbours that the feeling could drift into (festival aggression, horror-trailer illustration, boss-fight cliché, sad ambient, shock without feeling, melodic catharsis). *Source:* [R S10, S11].
- **brief.dubstep.R5** [guide] Choose the strand by the feeling: deep for dread, patience and weight; tearout for struggle; riddim for fixation and cold repetition; melodic for catharsis; colour for brightness with weight. Strands may be combined inside one frame (a deep frame carrying a tearout drop and a riddim drop). *Source:* [R S10]; [I] as a general rule.
- **brief.dubstep.R6** [guide] A brief that asks for the newest sound names which elements of "The newest sound" above it uses. *Source:* [R S4].
- **brief.dubstep.R7** [guide] Propose the key from the sub: pick the root whose fundamental sits where the system and the kick leave room (the first dubstep track used F♯1, 46 Hz). *Source:* [R S11].

## Rule room

**Fixed 75% / free 25%**, as shared (hand-tuned). Fixed: the strand, the ranges, the bass's role and the energy direction being stated. Free: what they are. First value; derivation of the shared values: [control-run1-analysis.md](../../v2/control-run1-analysis.md).

## Shared rules, configured

| Rule | Value here | Source |
|---|---|---|
| brief.general.R4 | ranges above | [R S1, S2] |

## Checks needed

| Check id | What it measures | Default here | Threshold source | Rules |
|---|---|---|---|---|
| `brief.fields` | strand one of the seven | error | [R S3] | R1 |
| `brief.in_genre_range` | tempo and length against the strand table | tempo 138-150 (strand rows above); length 3:30-4:30; error | [R S1, S2] | R1; brief.general.R4 |
| `brief.sub_root_range` (new) | the proposed key's root, placed in octave 1, as a frequency | 40-60 Hz (E1-B1); warn | [R S7] | R2 |
