# Trance: Brief

Genre config for step 1 (Brief). Read the shared doc [docs/steps/brief.md](../../steps/brief.md) first and whole; this file holds only what trance adds or changes. Where the two disagree, this file wins.

Evidence tags as in [docs/steps/README.md](../../steps/README.md): [R] sourced, [M] measured, [S] a practitioner source, [V] verified, [B] a book, [I] inference, hand-tuned (a starting value that moves with the owner's verdicts). An id after the tag (S6) names the source group; the full citations are in this genre's README.

## What trance asks of a brief

Trance runs on a straight four-on-the-floor pulse, the bass lives *between* the kicks, and the emotion comes from long-form tension and release instead of a loop [R S1]. A lead synth carries the melody a vocalist would sing [S S1], which is exactly V2's default lead mode. The brief chooses the **strand**, the **cut** (extended or radio) and, where the prompt aims at a period, the **sub-era**.

## Strands (the `strand` field)

Keys are the engine's `master_by_strand` keys (`engine/genres.json`, `trance`). Tempi are [M] catalogue medians or [S] practitioner figures [S1, S10]. The default in brackets is the measured median where one exists (138, 125), a hand-tuned choice for `progressive` (136) and a weak practitioner figure for `hard` (148) [S S6].

| `strand` | What it is (`strand_detail`) | Tempo (default) | Form | Lead |
|---|---|---|---|---|
| `null` or `era_2015` | no strand named, or a 2015-2017 brief | 136-140 (138) | the extended template | supersaw hook |
| `mainfloor` | `uplifting` (138-142), `vocal` (136-140), `tech` (140-145: driving, percussive) | 138 | the classic break routine; tech: longer drops | supersaw hook; tech: less melody |
| `progressive` | progressive / melodic | 128-138 (136) | patient; one breakdown of 16-32 bars; change inside sounds | an arp or pluck ostinato, the supersaw as the wash |
| `hard` | the hard-trance / hard-house revival; `raw` (120-160, about 140: 909 drums, Jupiter and 303 palettes) | 142-158 (148) | 32-64-bar drops, functional breaks | acid, a distorted mid lead (1-3 kHz) over a lower pad |
| `melodic_techno` | the melodic-techno crossover; `deep` (120-128: atmospheric, patient, breakdowns kept) | 124-126 (125) | long builds, few full stops | dark cinematic arps and plucks, grit on one layer |

`hypnotic` trance (repetitive, heads-down, with short or almost no breakdowns; a chart genre since 2023) [S S10] has no measured tempo, tonal balance or master. A brief that asks for it sets `strand_detail` to `hypnotic`, and the Master step names the nearest measured strand and why (master.general.R13).

Not this genre: psy-adjacent trance (median 142, a rolling 16th bass as the foundation) is the genre `psytrance`; pop-trance (songs for streaming that borrow gates and arps) takes the pop genre's configuration [R S10, S11].

**Sub-era** (`era` in the brief, optional): 2015-2017 (the festival tail; target `trance_2015`), 2018-2022 and 2023-2026 (back to 138, the melodic crossover, then the Main Floor / Raw split and the hard revival; target `trance_2018`, extrapolated after 2021). Inside 2015-2026 the strand changes the master more than the year does [M S10, S11].

**Cut** (`cut` in the brief): `extended` (default) or `radio`. A radio edit is made only when the prompt asks for it. It is the same track without the DJ tools, with the same master [M S2]. Only the form and the length differ between the cuts (form.md).

A brief that names no strand aims at the modern era and the Brief step picks the strand that fits the feeling [R S11].

## Lead mode (V2 section 9)

- `instrument` (default): the lead synth is the singer. In the breakdown a piano or the lead states the theme slowly.
- `vocal_ready`: natural for the mainstream end of the genre, which is now mostly vocal (at least half of one 2024 year-end top 10 credit a singer; underground uplifting is about 96% instrumental) [M S18]. The brief names the range to keep clear: usually a female mezzo-soprano to soprano soloist (male singers too), mostly without verse and chorus [S S18]. The breakdown is the voice's classic home.
- There is no `voice` mode: Spectre makes instrumentals only, and the lead synth carries the hook.

## The feeling, and the nearest wrong ones

How trance reaches euphoria [S S4]:
- **The break routine** (breakdown, build, drop) is the engine. Listeners in a study of EDM peak experiences described intense, energising, uplifting and bodily responses, attributed mostly to the drop; drops produced higher skin conductance than the rest of the routine.
- **Expectation:** pleasure comes from expectations fulfilled, delayed or violated. The drop comes exactly when the body expects it, but with *more* than expected: the lead an octave up, a sus chord resolving, a new top note, a key change, the kick returning after a beat of silence.
- **The collective moment:** the breakdown's chord change from minor weight to a major lift is the "hands in the air" moment a crowd shares. Ecstasy here is self-dissolving and communal.

The genre's standing wrong feelings [R S10]; hand-tuned:

- **Cheesy:** a stock progression, stock arp, stock riser, everything predictable including the sounds, or "happy" with no shadow. Fix: one unexpected chord colour (sus, add9, a borrowed chord), restraint in the breakdown, a melody with a real shape.
- **Hollow festival EDM:** a big-room drop that is just a kick, a stab and a shout, with no melody or harmony carrying the release; builds that promise and deliver nothing. Ecstasy in trance is melodic and harmonic.
- **Aggressive hard dance:** above 145 bpm, distorted kicks, hammering minor stabs, a rave alarm. That is an attack; ecstasy is open.
- **Chill or ambient:** a breakdown that never returns, no kick release, floating without a body. The rush needs the body back.
- **Melancholy "sad trance":** minor progressions that reach up and never land read as longing (the trap of an early Spectre track) [R S13]. The lift has to arrive.

For a `progressive` brief (infinity, patience, impermanence), the nearest wrong feelings and what separates the brief [R S10]; hand-tuned:
- **A sad ambient piece** (long beatless stretches, minor pads alone, a breakdown that never returns): impermanence is beautiful, not mourned; the kick and the ostinato carry on, and the harmony opens into light (a major or sus colour arriving).
- **A generic festival EDM drop** (riser, snare roll to 32nds, one beat of silence, a big-room stab; everything returns at once): the peak is a widening, not an impact; layers arrive over bars and nothing is "dropped" that was not already present.
- **Cosmic kitsch** (space effects, sci-fi sweeps, a choir "aah" on every downbeat): infinity is shown by structure (an endless pattern, slow change), never illustrated with space sounds.
- **2000s trance nostalgia** (the supersaw as the hook, a gated-pad intro, i-VI-III-VII in A minor, a key change at the end): modern layered sounds, the arp as the lead with the supersaw as the wash, one unexpected harmonic colour, gradual change instead of block drops.
- **Dark melodic-techno brooding** (125 bpm, minor drones, menace without lift): trance's melodic lift at 134-138.
- **Hard-trance aggression** (145+ bpm, distorted kick and lead): openness; the drive comes from the ostinato and the sub.

## Shared rules, configured

| Shared rule | Value here | Source |
|---|---|---|
| brief.general.R4 `length` | `extended`: 6:00-7:30 (aim about 6:30); `radio`: 3:00-4:00 (aim 3:15-3:50) | [M S1, S2] |
| brief.general.R4 `tempo_proposed` | the strand's range in the table; 124-158 overall | [M/S S1, S10]; the hard strand's 142-158 is a weak practitioner figure [S S6] |

## Rules

- **brief.trance.R1** [tool] The brief's `strand` is one of `mainfloor`, `progressive`, `hard`, `melodic_techno`, `era_2015`, or `null`; `cut` is `extended` or `radio`; `strand_detail`, where given, is a detail of the strand (table above). Both are top-level brief keys (workflow.json `brief_keys`). *Check:* `brief.fields` (strand and cut lists from this config); `brief.strand_detail`; `brief.cut_length`. *Source:* [R S11, S10, S2; engine/genres.json `trance.master_by_strand`].
- **brief.trance.R2** [tool] `tempo_proposed` lies in the strand's range (and in the detail's, where a `strand_detail` names one; a detail tempo outside the strand's range, `raw` or `deep`, is a `deviation` entry for `tempo_proposed`) and `length` in the cut's range. *Check:* `brief.in_genre_range` (the strand's range from its block in checks.json); `brief.strand_detail`; `brief.cut_length`. *Source:* [M S1, S2].
- **brief.trance.R3** [judge] `cut` is `radio` only if the prompt asks for a radio edit, a short version or a length under 4:30; otherwise it is `extended`. *Source:* [R S1, S2, S13].
- **brief.trance.R4** [guide] For an ecstasy or euphoria brief, build the release through the arc, not only the drop: the breakdown is holding your breath with everyone, the drop is the exhale; keep the body (kick, pump, rolling bass) and the sky (supersaw, pads, reverb) both present at the peak. *Source:* [S S4].
- **brief.trance.R5** [guide] Choose the strand from the feeling: the hands-in-the-air release is `mainfloor`; patience, infinity, impermanence are `progressive`; force is `hard`; brooding is `melodic_techno`. Say why not the neighbour. *Source:* [R S10]; hand-tuned.
- **brief.trance.R6** [guide] Trance clichés are part of its fabric: predictability lets listeners get lost. Ask for one unexpected thing (a chord colour, a changed note), not for novelty throughout. *Source:* [S S3, S10]; hand-tuned.
- **brief.trance.R7** [guide] A voice changes the genre's centre of gravity (mainstream vocal trance against underground instrumental). In the default `instrument` mode write the brief so the lead can say everything. *Source:* [M S18].

## Rule room

**Fixed 75% / free 25%**, as shared (hand-tuned). Fixed: strand, cut, tempo and length ranges. Free: the feeling, the key, the hook, everything inside the strand. First value; derivation of the shared values: [control-run1-analysis.md](../../v2/control-run1-analysis.md).

## Checks needed

| Check id | What it measures here | Value, severity | Threshold source | Rules |
|---|---|---|---|---|
| `brief.fields` | strand and cut in the lists above | error | engine/genres.json | R1 |
| `brief.in_genre_range` | tempo against the strand's range; length within both cuts (3:00-7:30) | error | [M S1, S2] | R2 |
| `brief.strand_detail` | each detail in its strand (uplifting, vocal, tech: mainfloor; raw: hard; deep: melodic_techno; hypnotic: any), the tempo in the detail's range | error | the strand table above [M, S] | R1, R2 |
| `brief.cut_length` | cut extended or radio; length in the cut's range (6:00-7:30; 3:00-4:00) | error | [M S1, S2] | R1, R2 |
