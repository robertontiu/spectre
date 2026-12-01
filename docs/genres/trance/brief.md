# Trance: Brief

Genre config for step 1 (Brief). Read the shared doc [docs/steps/brief.md](../../steps/brief.md) first and whole; this file holds only what trance adds or changes. Where the two disagree, this file wins.

Evidence: [reference.md](reference.md) is the v1 brief carried whole; sections are cited by title. Labels: [V] [B] [R] [I] and hand-tuned as in [docs/steps/README.md](../../steps/README.md); [M] measured, [S] a named source, [H] hand-tuned are the v1 brief's own labels, kept where a value is carried over.

## What trance asks of a brief

Trance runs on a straight four-on-the-floor pulse, the bass lives *between* the kicks, and the emotion comes from long-form tension and release instead of a loop [R: reference.md, opening paragraph]. A lead synth carries the melody a vocalist would sing [R: reference.md "Configuration", Role of the instrumental] [S], which is exactly V2's default lead mode. The brief chooses the **strand**, the **cut** (extended or radio) and, where the prompt aims at a period, the **sub-era**.

## Strands (the `strand` field)

Keys are the engine's `master_by_strand` keys (`engine/genres.json`, `trance`). Tempi are [M] Mixgraph medians or [S], as cited in reference.md "E. The strands of modern trance" and "Configuration". The default in brackets is the measured median where one exists (138, 125), the v1 choice for `progressive` (136 [H]) and a seller's centre for `hard` (148 [S, weak]).

| `strand` | What it is (`strand_detail`) | Tempo (default) | Form | Lead |
|---|---|---|---|---|
| `null` or `era_2015` | no strand named, or a 2015-2017 brief | 136-140 (138) | the extended template | supersaw hook |
| `mainfloor` | `uplifting` (138-142), `vocal` (136-140), `tech` (140-145: driving, percussive) | 138 | the classic break routine; tech: longer drops | supersaw hook; tech: less melody |
| `progressive` | progressive / melodic | 128-138 (136) | patient; one breakdown of 16-32 bars; change inside sounds | an arp or pluck ostinato, the supersaw as the wash |
| `hard` | the hard-trance / hard-house revival; `raw` (120-160, about 140: 909 drums, Jupiter and 303 palettes) | 142-158 (148) | 32-64-bar drops, functional breaks | acid, a distorted mid lead (1-3 kHz) over a lower pad |
| `melodic_techno` | the melodic-techno crossover; `deep` (120-128: atmospheric, patient, breakdowns kept) | 124-126 (125) | long builds, few full stops | dark cinematic arps and plucks, grit on one layer |

`hypnotic` trance (repetitive, "heads-down arrangement structures with short or almost no breakdowns"; a chart genre since 2023) has no measured tempo, tonal balance or master. A brief that asks for it sets `strand_detail` to `hypnotic`, and the Master step names the nearest measured strand and why (master.general.R13).

Not this genre: psy-adjacent trance (median 142, a rolling 16th bass as the foundation) is the genre `psytrance`; pop-trance (songs for streaming that borrow gates and arps) takes the pop genre's configuration [R: reference.md E, J].

**Sub-era** (`era` in the brief, optional): 2015-2017 (the festival tail; target `trance_2015`), 2018-2022 and 2023-2026 (back to 138, the melodic crossover, then the Main Floor / Raw split and the hard revival; target `trance_2018`, extrapolated after 2021). Inside 2015-2026 the strand changes the master more than the year does [R: reference.md D, J] [M].

**Cut** (`cut` in the brief): `extended` (default) or `radio`. A radio edit is made only when the prompt asks for it. It is the same track without the DJ tools, with the same master [R: reference.md "Radio edit"] [M]. **Changed from v1:** `trance_radio` was a second engine genre; here it is a cut of this genre, because only the form and the length differ (form.md).

A brief that names no strand aims at the modern era and the Brief step picks the strand that fits the feeling [R: PRODUCTION.md section 5 item 10; ORCHESTRATION.md standing rule 20].

## Lead mode (V2 section 9)

- `instrument` (default): the lead synth is the singer. In the breakdown a piano or the lead states the theme slowly.
- `vocal_ready`: natural for the mainstream end of the genre, which is now mostly vocal (at least 5 of the A State of Trance 2024 top 10 credit a singer; underground uplifting about 96% instrumental) [R: reference.md "Vocals", How common each is]. The brief names the range to keep clear; the sources describe "mezzo-soprano to soprano female soloists" (male singers too), mostly without verse and chorus. The breakdown is the voice's classic home.
- `voice` (experimental, only when the prompt asks): **changed from v1**, where a voice was "the producer's choice for each track". When it is on, reference.md "Vocals", "Vocals in a radio edit" and "Mixing the voice" hold everything v1 learned (three ways to use a voice, where and how much, processing, svs voices in a trance mix), and the voice replaces the lead synth as the carrier of the hook.

## The feeling, and the nearest wrong ones

How trance reaches euphoria (the break routine, expectation met with *more* than expected, the collective moment) is in reference.md "Ecstasy and euphoria". The genre's standing wrong feelings [R: reference.md "Nearest wrong feelings"] [H]:

- **Cheesy:** a stock progression, stock arp, stock riser, everything predictable including the sounds, or "happy" with no shadow. Fix: one unexpected chord colour (sus, add9, a borrowed chord), restraint in the breakdown, a melody with a real shape.
- **Hollow festival EDM:** a big-room drop that is just a kick, a stab and a shout, with no melody or harmony carrying the release; builds that promise and deliver nothing. Ecstasy in trance is melodic and harmonic.
- **Aggressive hard dance:** above 145 bpm, distorted kicks, hammering minor stabs, a rave alarm. That is an attack; ecstasy is open.
- **Chill or ambient:** a breakdown that never returns, no kick release, floating without a body. The rush needs the body back.
- **Melancholy "sad trance":** minor progressions that reach up and never land read as longing (the same trap as session 001). The lift has to arrive.

A second worked set, for a progressive brief (sad ambient, festival EDM drop, cosmic kitsch, 2000s nostalgia), is in reference.md H.

## Shared rules, configured

| Shared rule | Value here | Source |
|---|---|---|
| brief.general.R4 `length` | `extended`: 6:00-7:30 (aim about 6:30); `radio`: 3:00-4:00 (aim 3:15-3:50) | [R: reference.md "Configuration" (414 extended mixes 2015-2025: median 6:34, middle half 6:00-7:09); "Radio edit" (1,072 radio edits: median 3:33, middle half 3:15-3:49)] [M] |
| brief.general.R4 `tempo_proposed` | the strand's range in the table; 124-158 overall | [R: reference.md "Configuration" Tempo (Mixgraph, 25,494 tracks: median 138, middle half 131-140; by year 138 since 2018, 140 in 2026); E] [M, S]; the hard strand's 142-158 is a sample-pack seller's figure [S, weak] |

## Rules

- **brief.trance.R1** [tool] The brief's `strand` is one of `mainfloor`, `progressive`, `hard`, `melodic_techno`, `era_2015`, or `null`; `cut` is `extended` or `radio`; `strand_detail`, where given, is a detail of the strand (table above). Both are top-level brief keys (workflow.json `brief_keys`). *Check:* `brief.fields` (strand and cut lists from this config); `brief.strand_detail`; `brief.cut_length`. *Source:* [R: engine/genres.json `trance.master_by_strand`; reference.md E, "Radio edit"].
- **brief.trance.R2** [tool] `tempo_proposed` lies in the strand's range (and in the detail's, where a `strand_detail` names one; a detail tempo outside the strand's range, `raw` or `deep`, is a `deviation` entry for `tempo_proposed`) and `length` in the cut's range. *Check:* `brief.in_genre_range` (the strand's range from its block in checks.json); `brief.strand_detail`; `brief.cut_length`. *Source:* [R: reference.md "Configuration"; "Radio edit"] [M].
- **brief.trance.R3** [judge] `cut` is `radio` only if the prompt asks for a radio edit, a short version or a length under 4:30; otherwise it is `extended`. *Source:* [R: reference.md "Configuration" ("a radio edit ... only when the owner asks"); "Radio edit"].
- **brief.trance.R4** [guide] For an ecstasy or euphoria brief, build the release through the arc, not only the drop: the breakdown is holding your breath with everyone, the drop is the exhale; keep the body (kick, pump, rolling bass) and the sky (supersaw, pads, reverb) both present at the peak. *Source:* [R: reference.md "Ecstasy and euphoria" (Solberg & Dibben 2019; DJ Mag)] [S].
- **brief.trance.R5** [guide] Choose the strand from the feeling: the hands-in-the-air release is `mainfloor`; patience, infinity, impermanence are `progressive`; force is `hard`; brooding is `melodic_techno`. Say why not the neighbour. *Source:* [R: reference.md H ("Why not the others")] [H].
- **brief.trance.R6** [guide] Trance clichés are part of its fabric: predictability lets listeners get lost. Ask for one unexpected thing (a chord colour, a changed note), not for novelty throughout. *Source:* [R: reference.md "Harmony", Complexity sweet spot; "Nearest wrong feelings", Cheesy] [S, H].
- **brief.trance.R7** [guide] A voice changes the genre's centre of gravity (mainstream vocal trance against underground instrumental). In the default `instrument` mode write the brief so the lead can say everything. *Source:* [R: reference.md "Vocals"].

## Rule room

**Fixed 75% / free 25%**, as shared (hand-tuned). Fixed: strand, cut, tempo and length ranges. Free: the feeling, the key, the hook, everything inside the strand. First value; derivation of the shared values: [control-run1-analysis.md](../../v2/control-run1-analysis.md).

## Checks needed

| Check id | What it measures here | Value, severity | Threshold source | Rules |
|---|---|---|---|---|
| `brief.fields` | strand and cut in the lists above | error | engine/genres.json | R1 |
| `brief.in_genre_range` | tempo against the strand's range; length within both cuts (3:00-7:30) | error | reference.md "Configuration", "Radio edit" [M] | R2 |
| `brief.strand_detail` | each detail in its strand (uplifting, vocal, tech: mainfloor; raw: hard; deep: melodic_techno; hypnotic: any), the tempo in the detail's range | error | the strand table above [M, S] | R1, R2 |
| `brief.cut_length` | cut extended or radio; length in the cut's range (6:00-7:30; 3:00-4:00) | error | reference.md "Configuration", "Radio edit" [M] | R1, R2 |

## Sources

- [R] reference.md "Configuration", "The tradition and the references", "Radio edit", "Vocals", "Ecstasy and euphoria", "Modern trance production" D, E, H, J; engine/genres.json `trance`, `trance_radio`; docs/V2.md section 9.
