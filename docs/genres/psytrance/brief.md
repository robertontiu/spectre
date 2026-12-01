# Psytrance: Brief

Genre config for step 1 (Brief). Read the shared doc [docs/steps/brief.md](../../steps/brief.md) first and whole; this file holds only what psytrance adds or changes. Where the two disagree, this file wins.

Evidence tags as in [docs/steps/README.md](../../steps/README.md): [R] sourced, [M] measured, [S] a practitioner source, [V] verified, [B] a book, [I] inference, hand-tuned (a starting value that moves with the owner's verdicts). An id after the tag (S6) names the source group; the full citations are in this genre's README.

## What psytrance asks of a brief

**The short version for a producer.** Psytrance is a kick and a bass. Every other sound is a voice in a conversation above them. The kick is short (no longer than an 8th) and tuned; the bass plays the three 16ths after it (K-B-B-B), each note a 16th with a fast filter envelope, the first one softer so the line rolls. The two never overlap, so the kick needs no sidechain to make room for the bass. The track is 7-9 minutes of 16-bar blocks with two or three drops and one big breakdown about two-thirds of the way in. Each drop comes after a build and a four-beat silence: that silence is the "cliff". There is no singer; a wordless voice texture gated in rhythm is used only when the prompt asks (see "Lead mode").

**Shared core** (every modern strand; stop if a choice breaks one of these) [R S1, S2]:

1. 4/4, a kick on every beat, straight 16ths, no swing (machine-tight is the style) [S S1].
2. Kick and bass interlock: the bass fills the 16ths the kick leaves (rolling KBBB, or offbeat, or triplet in tribal psy) [S S1, S2].
3. A short kick: no longer than an eighth note, a sine with a fast pitch drop, with its 200-600 Hz dipped just after the transient [S S1].
4. Leads, acid lines and FX are sound design that answer each other. Psy has no verse and chorus; the theme lives in the breakdown [S S1].
5. 16- or 32-bar passages; something enters or leaves every 4-8 bars [S S1, S2].
6. Samples, not singers: the genre uses short sampled phrases and long atmospheric voices behind a rhythmic gate [S S1]. Spectre samples no recordings and makes instrumentals only, so this becomes a wordless texture at most.
7. Long DJ tracks: 7-9 minutes [S S1]; another source gives 6-10 [S S2].

## Strands (the `strand` field)

Keys are the engine's `master_by_strand` keys (`engine/genres.json`, `psytrance`). Ranges [S S2], [M S3]. The default tempo in brackets is a choice inside the range (hand-tuned).

| `strand` | What it is | Tempo (default) | Length | Leads |
|---|---|---|---|---|
| `null` or `default` | festival psy (a blend of progressive and full-on) | 138-145 (143) | 7-9 min | acid, FM sweeps, gated stabs, a big theme in the breakdown |
| `fullon` | full-on: melodic, a galloping bass across octaves | 140-148 (145) | 7-9 min | as default, more melody |
| `progressive` | progressive psy: groove over speed | 134-140 (138) | 7-9 min, often longer intros | fewer leads: plucks, filtered stabs, evolving loops; the groove is the hook |
| `night` | night full-on / twilight: darker, more distorted | 145-150 (147) | 7-9 min | twisted FX, lasers, synthetic chatter, less melody |
| `hitech` | hi-tech, **on request only** (not measured) | 170-200 | 6-8 min (hand-tuned) | fast arpeggios and FX |

Neighbours that are not this genre: dark psy (140-155; cold, spooky FX, horror samples), forest (150-160; nature ambience, few breakdowns), psy-techno (125-137), psychill (90-120), Goa (the 1990s sound: Indian scales, a 909, long acid lines) [S S2].

Time: the modern era, 2015-2026, is one target (`psytrance_2015`; 2022-2026 extrapolated). No measurement shows a tonal change inside it; the yearly tempo median moved only from 138 (2008) to 144 (2024) [M S3].

## Lead mode (V2 section 9)

- `instrument` (default): the leads, acid lines and FX are voices in a conversation above the kick and bass; the theme lives in the breakdown. There is no single lead instrument: `ensemble` names the two or three conversing voices or leaves them to the Melody step.
- `vocal_ready`: unusual. If asked, the conversation leaves 300 Hz-3 kHz open in the big breakdown, where a voice would sit.
- No `voice` mode (Spectre makes instrumentals only). Only the wordless `vox2` remains (gated vowels in the breakdown, pitched down or through a vocoder, comb or gate) [R S1].

## A second subject as a seasoning

A brief may add a second subject to the drive (a season, a place, a quote) [R S11]:
- It is a seasoning: if a listener's first word names the subject, it has gone too far; the right reaction is a half-recognition in the breakdown.
- It appears in two or three places (form.md R9): the big breakdown for a quoted tune, one sound in the intro as the bass enters, one 16-bar block of the main drop at -10 to -14 dB, a single note in the cliff.
- Keep the key minor (or modal: Dorian, Phrygian) and the bass rolling.
- Nearest wrong feelings: a novelty remix (a famous tune over a beat, the subject's sound on every 16th); office-party cheese (major-key bounce, a jingle as the hook); generic festival EDM (a snare build to a one-note drop with the quote as topline); dark forest psy (the subject turned eerie).
- A quoted tune: public domain only, 4-8 notes, never a whole verse, recast to the 16th grid and harmonised anew (later arrangements are not public domain). Verified so far (two independent scores and an engine check): *The First Nowell* (traditional, printed 1833; a clean 6-8 note opening) and *It Came Upon the Midnight Clear* (Willis 1850; 6/8, re-bar to 4/4). Not yet verified: *God Rest Ye Merry, Gentlemen* (its minor key suits psy best), *Jingle Bells* (1857), *Carol of the Bells* (the melody only, before 1916; its four-note ostinato is close to a psy riff). Never a tune first documented in the 1930s or later (*We Wish You a Merry Christmas* as commonly sung).

A seasoned track is where the owner heard the second half as a different song (melody.md, form.md).

## Shared rules, configured

| Shared rule | Value here | Source |
|---|---|---|
| brief.general.R4 `length` | 7:00-9:00; `hitech` 6:00-8:00 | [S S1, S2]; the hi-tech value is hand-tuned |
| brief.general.R4 `tempo_proposed` | the strand's range in the table; 134-150 outside `hitech` | [S S2]; [M S3] |

## Rules

- **brief.psytrance.R1** [tool] The brief's `strand` is one of `default`, `fullon`, `progressive`, `night`, `hitech`, or `null`. *Check:* `brief.fields` (strand list from this config). *Source:* [R S2; engine/genres.json `psytrance.master_by_strand`].
- **brief.psytrance.R2** [tool] `tempo_proposed` and `length` lie inside the strand's ranges. *Check:* `brief.in_genre_range`. *Source:* [S S1, S2]; [M S3].
- **brief.psytrance.R3** [judge] `strand` is `hitech` only if the prompt asks for hi-tech or for a tempo of 170 bpm or more. *Source:* [S S2].
- **brief.psytrance.R4** [judge] A second subject (a season, a place, a quote) is framed as a seasoning: the brief says in which two or three places it may appear and names the wrong feeling in which it takes over. *Source:* [R S11]; hand-tuned.
- **brief.psytrance.R5** [guide] Propose the key from the kick: its fundamental at 45-60 Hz on the root gives F♯1 (46.2 Hz), G1 (49.0), A1 (55.0); psy keys commonly sit there. Minor, or modal (Dorian, Phrygian). *Source:* [S S1]; the frequencies are pitch arithmetic, the habit hand-tuned.
- **brief.psytrance.R6** [guide] Any quoted tune is public domain, verified (two independent scores and an engine check) and recorded as `given`; quote 4-8 notes, never a whole verse. *Source:* [R S11].
- **brief.psytrance.R7** [guide] Name the nearest wrong strand as a wrong feeling: uplifting trance (a 138 offbeat bass under sidechained supersaws), festival EDM (a snare build to a one-note drop), dark or forest psy, a techno rumble. *Source:* [S S2, S1, S10].

## Rule room

**Fixed 75% / free 25%**, as shared (hand-tuned). Fixed: strand, tempo and length ranges, hi-tech only on request. Free: the feeling, the key, the voices of the conversation. First value; derivation of the shared values: [control-run1-analysis.md](../../v2/control-run1-analysis.md).

## Checks needed

| Check id | What it measures here | Value, severity | Threshold source | Rules |
|---|---|---|---|---|
| `brief.fields` | strand in the list above | error | engine/genres.json | R1 |
| `brief.in_genre_range` | tempo and length against the strand's ranges | error | [S S1, S2]; [M S3] | R2 |
