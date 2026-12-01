# Psytrance: Brief

Genre config for step 1 (Brief). Read the shared doc [docs/steps/brief.md](../../steps/brief.md) first and whole; this file holds only what psytrance adds or changes. Where the two disagree, this file wins.

Evidence: [reference.md](reference.md) is the v1 brief carried whole; sections are cited by title. Labels: [V] [B] [R] [I] and hand-tuned as in [docs/steps/README.md](../../steps/README.md); [M] measured, [S] a named source, [H] hand-tuned are the v1 brief's own labels, kept where a value is carried over.

## What psytrance asks of a brief

**The short version for a producer.** Psytrance is a kick and a bass. Every other sound is a voice in a conversation above them. The kick is short (no longer than an 8th) and tuned; the bass plays the three 16ths after it (K-B-B-B), each note a 16th with a fast filter envelope, the first one softer so the line rolls. The two never overlap, so the kick needs no sidechain to make room for the bass. The track is 7-9 minutes of 16-bar blocks with two or three drops and one big breakdown about two-thirds of the way in. Each drop comes after a build and a four-beat silence: that silence is the "cliff". There is no singer: a sampled line, or a wordless voice gated in rhythm, is enough.

**Changed from v1:** the last sentence. Under V2 section 9 a voice of any kind is used only when the prompt asks (see "Lead mode").

**Shared core** (every modern strand; stop if a choice breaks one of these) [R: reference.md 1]:

1. 4/4, a kick on every beat, straight 16ths, no swing (machine-tight is the style) [S: bonedo.de 1].
2. Kick and bass interlock: the bass fills the 16ths the kick leaves (rolling KBBB, or offbeat, or triplet in tribal psy) [S: bonedo.de 1; psytranceguide.com].
3. A short kick: "no longer than an eighth note", a sine with a fast pitch drop, with its 200-600 Hz dipped just after the transient [S: bonedo.de 1].
4. Leads, acid lines and FX are sound design that answer each other. Psy has no verse and chorus; the theme lives in the breakdown [S: bonedo.de 2-4].
5. 16- or 32-bar passages; something enters or leaves every 4-8 bars [S: bonedo.de; Wikipedia: "new layers every four to eight bars"].
6. Samples, not singers: "sampled quotes with a clear message", pitched or modulated, and long atmospheric voices behind a rhythmic gate [S: bonedo.de 4].
7. Long DJ tracks: 7-9 minutes [S: bonedo.de 4]; Wikipedia gives 6-10.

## Strands (the `strand` field)

Keys are the engine's `master_by_strand` keys (`engine/genres.json`, `psytrance`) [R: reference.md 2] [S: psytranceguide.com, Wikipedia; M: Mixgraph]. The default tempo in brackets is a choice inside the range (hand-tuned).

| `strand` | What it is | Tempo (default) | Length | Leads |
|---|---|---|---|---|
| `null` or `default` | festival psy (a blend of progressive and full-on) | 138-145 (143) | 7-9 min | acid, FM sweeps, gated stabs, a big theme in the breakdown |
| `fullon` | full-on: melodic, a galloping bass across octaves | 140-148 (145) | 7-9 min | as default, more melody |
| `progressive` | progressive psy: groove over speed | 134-140 (138) | 7-9 min, often longer intros | fewer leads: plucks, filtered stabs, evolving loops; the groove is the hook |
| `night` | night full-on / twilight: darker, more distorted | 145-150 (147) | 7-9 min | twisted FX, lasers, synthetic chatter, less melody |
| `hitech` | hi-tech, **on request only** (not measured) | 170-200 | 6-8 min [H] | fast arpeggios and FX |

Neighbours that are not this genre: dark psy (140-155; cold, spooky FX, horror samples), forest (150-160; nature ambience, few breakdowns), psy-techno (125-137), psychill (90-120), Goa (the 1990s sound: Indian scales, a 909, long acid lines) [R: reference.md 2].

Time: the modern era, 2015-2026, is one target (`psytrance_2015`; 2022-2026 extrapolated). No measurement shows a tonal change inside it; the yearly tempo median moved only from 138 (2008) to 144 (2024) [R: reference.md 1] [M].

## Lead mode (V2 section 9)

- `instrument` (default): the leads, acid lines and FX are voices in a conversation above the kick and bass; the theme lives in the breakdown. There is no single lead instrument: `ensemble` names the two or three conversing voices or leaves them to the Melody step.
- `vocal_ready`: unusual. If asked, the conversation leaves 300 Hz-3 kHz open in the big breakdown, where a voice would sit.
- `voice` (experimental, only when the prompt asks): **changed from v1**, which let every track use a voice as an instrument. Psy uses samples, not singers; Spectre does not sample films or other recordings, so the voice is an svs voice used as an instrument: a short spoken-style phrase (few syllables, low, monotone), pitched down or through a vocoder, comb or gate, or wordless vowels behind a rhythmic gate in the breakdown. Original words; one line, repeated; never an imitation of a film quote [R: reference.md 5].

## A worked example

reference.md 7, "Seasoning a club track with Christmas cues", is one complete v1 brief (session 020): how a second subject is added as a seasoning, where it sits, and its wrong feelings. That track also drew the owner's verdict "the second part seems like a different song", which shaped melody.md and form.md.

## Shared rules, configured

| Shared rule | Value here | Source |
|---|---|---|
| brief.general.R4 `length` | 7:00-9:00; `hitech` 6:00-8:00 | [R: reference.md 1 (bonedo.de 4: 7-9 minutes; Wikipedia 6-10); 2] [S]; the hi-tech value is [H] |
| brief.general.R4 `tempo_proposed` | the strand's range in the table; 134-150 outside `hitech` | [R: reference.md 1 (Mixgraph, 13,035 tracks: median 142, middle half 138-145, 10th-90th percentile 135-148)] [M] |

## Rules

- **brief.psytrance.R1** [tool] The brief's `strand` is one of `default`, `fullon`, `progressive`, `night`, `hitech`, or `null`. *Check:* `brief.fields` (strand list from this config). *Source:* [R: engine/genres.json `psytrance.master_by_strand`; reference.md 2].
- **brief.psytrance.R2** [tool] `tempo_proposed` and `length` lie inside the strand's ranges. *Check:* `brief.in_genre_range`. *Source:* [R: reference.md 1, 2] [M, S].
- **brief.psytrance.R3** [judge] `strand` is `hitech` only if the prompt asks for hi-tech or for a tempo of 170 bpm or more. *Source:* [R: reference.md 2 ("Hi-tech (on request)"; not measured)].
- **brief.psytrance.R4** [judge] A second subject (a season, a place, a quote) is framed as a seasoning: the brief says in which two or three places it may appear and names the wrong feeling in which it takes over. *Source:* [R: reference.md 7 ("if a listener's first word is 'Christmas', it has gone too far"; "let the season appear in two or three places")] [H].
- **brief.psytrance.R5** [guide] Propose the key from the kick: its fundamental at 45-60 Hz on the root gives F♯1 (46.2 Hz), G1 (49.0), A1 (55.0); psy keys commonly sit there. Minor, or modal (Dorian, Phrygian). *Source:* [R: reference.md 3, Low end and top end facts; 7] [M for the frequencies, H for the habit].
- **brief.psytrance.R6** [guide] Any quoted tune is public domain, verified (two independent scores and an engine check) and recorded as `given`; quote 4-8 notes, never a whole verse. *Source:* [R: reference.md 7, A carol quote; docs/CAROLING.md "Public-domain carols"].
- **brief.psytrance.R7** [guide] Name the nearest wrong strand as a wrong feeling: uplifting trance (a 138 offbeat bass under sidechained supersaws), festival EDM (a snare build to a one-note drop), dark or forest psy, a techno rumble. *Source:* [R: reference.md 2, 3 "Nearest wrong sounds"].

## Rule room

**Fixed 75% / free 25%**, as shared (hand-tuned). Fixed: strand, tempo and length ranges, hi-tech only on request. Free: the feeling, the key, the voices of the conversation. First value; derivation of the shared values: [control-run1-analysis.md](../../v2/control-run1-analysis.md).

## Checks needed

| Check id | What it measures here | Value, severity | Threshold source | Rules |
|---|---|---|---|---|
| `brief.fields` | strand in the list above | error | engine/genres.json | R1 |
| `brief.in_genre_range` | tempo and length against the strand's ranges | error | reference.md 1, 2 [M, S] | R2 |

## Sources

- [R] reference.md sections 1, 2, 5, 7; engine/genres.json `psytrance`; docs/V2.md section 9.
