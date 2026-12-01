# Step 1: Brief

The brief turns the user's prompt into the few decisions every later step needs: the feeling, the frame it is told in, and the limits. It is pre-production: the stage every producer handbook puts first, and the cheapest place to settle what the record is [B: Burgess; Owsinski, via [producer-workflow.md](../v2/producer-workflow.md) 2.1].

Conventions (rule IDs, tags, evidence labels): [README.md](README.md).

## What the step owns

- **Writes:** the `brief` layer only.
- **Reads:** the user's prompt, the genre's configs, [LESSONS.md](../LESSONS.md) "Across genres".
- **Does not:** write notes, chords, patterns, sounds or a section list. It *proposes* tempo and key, and the metre and a tempo plan where the track has them; the first musical step (Song, Loop, Harmony, Melody or Groove, by the genre's workflow) locks them (V2 2.1).

The brief travels to every later step together with the original prompt (V2 2.4). Intent is lost at handoffs, so the brief must be short enough to be read by everyone and concrete enough to be checked against.

## How to work

1. **Read the prompt for three kinds of content.** (a) The feeling or subject. (b) Explicit constraints: genre, length, instruments, tempo, "with a voice", "for a singer to add later", an era, a region. (c) Context that is not content: anything personal the owner mentions informs the brief and never appears in it (AGENTS.md rule 4).
2. **State the feeling in one sentence, as a feeling.** Not a genre ("dark techno"), not a scene only ("rain on a window"), not a list of adjectives. A sentence a listener could agree or disagree with after hearing the track: "holding on through a cold night, without triumph".
3. **Name the nearest wrong feelings.** Each feeling has neighbours it drifts into: rage toward hype, rebellion toward triumph, the hustle toward celebration, anti-war toward a battle anthem [R: LESSONS.md]. Two or three, specific to this track. They are the most useful line in the brief: later steps test their choices against them.
4. **Translate the feeling into cue directions, as proposals.** Mode and tempo are the two strongest cues to perceived emotion, followed by register, dynamics, articulation and timbre [R: CRAFT.md 4, citing Eerola et al. 2013]. Write the directions ("slow, low, soft attacks, minor but not despairing"), not the values.
5. **Choose the frame.** Genre and, where the genre is split, its strand, era or region. A brief that names none aims at the modern era (ORCHESTRATION.md standing rule 20). The lead mode (V2 section 9). The ensemble in words. The length range.
6. **Give it a dramaturgy if it has a subject.** A statement needs an arc, not a mood: two opposing forces, each with its own sound world; how one gives way [R: LESSONS.md, sessions 005, 008, 011]. One or two lines. The Form step builds it; the brief only names it.
7. **State the metre and the tempo plan where they are not the default.** A track is in 4/4 at one tempo unless the brief says otherwise. Where the genre or the prompt asks for another metre (a waltz, a 6/8 carol, a 7/8 dance), write `metre`: beats over unit, with the grouping where the bar is uneven (`"3/4"`, `"6/8"`, `"7/8 (2+2+3)"`). Say which pulse `tempo_proposed` counts when it is not the quarter note (the dotted quarter of a 6/8; the engine's `bpm` always counts quarters, and the locking step converts). Where the tempo changes by design (a slow opening before a dance, a dance that climbs, a free-rhythm introduction), write `tempo_plan`: the named parts and the tempo of each (`{"opening": {"free": true}, "dance_start": 120, "dance_end": 132}`). Both are proposals, like tempo and key.
8. **Where the prompt contradicts the genre's research, say so.** A number in a prompt is a reading, not an order: a tempo of 50 for a dance whose range is 100-140 was used as a slow door into the dance [R: LESSONS.md, session 010]. Flag the conflict, follow the research, give the reason (AGENTS.md rule 9).

## Rules

- **brief.general.R1** [tool] The brief layer has every field: `feeling` (one sentence), `wrong_feelings` (at least two), `genre` (a registered genre), `strand` (or `null` where the genre has none), `lead_mode`, `ensemble`, `length` (a range), `tempo_proposed`, `key_proposed`, `references` (descriptions, may be empty), `constraints` (the prompt's explicit asks, may be empty). *Check:* `brief.fields`. *Source:* V2 2.1 [R]; the field names are a proposal.
- **brief.general.R2** [tool] `lead_mode` is one of `instrument`, `vocal_ready`, `voice`. *Check:* `brief.fields`. *Source:* V2 section 9 [R].
- **brief.general.R3** [judge] `lead_mode` is `instrument` unless the user's prompt asks for a voice (`voice`) or for a track a voice will be added to elsewhere (`vocal_ready`). *Source:* V2 section 9 [R].
- **brief.general.R4** [tool] `tempo_proposed` and `length` lie inside the genre's (or strand's) configured ranges, or the brief carries a `deviation` entry naming the field and the reason. *Check:* `brief.in_genre_range`. *Source:* AGENTS.md rule 9; LESSONS.md session 010 [R].
- **brief.general.R5** [tool] Tempo and key are marked as proposals; the brief's ledger block locks neither. *Check:* `ledger.tempo_key_lock` (it requires the lock to appear in the first musical step's block and in no earlier one). *Source:* V2 2.1 [R].
- **brief.general.R6** [judge] Every explicit constraint in the user's prompt appears in `constraints` or in the field it belongs to, unchanged in meaning; none is dropped and none is invented. *Source:* V2 2.4 (intent is lost at handoffs) [R].
- **brief.general.R7** [judge] `feeling` states a feeling or a subject with a stance, in one sentence, and `wrong_feelings` are neighbours of that feeling (states the track could plausibly drift into), not generic opposites. *Source:* LESSONS.md "Each genre has its own trap" [R].
- **brief.general.R8** [judge] References are descriptions of qualities ("a dry, close drum sound"; "a hook that halves each pass"). No named recording, artist or tune is set as a target to match, and no melodic, harmonic or arrangement material is taken from one. A tune the user hands over as the given material is the exception and is recorded as `given`. *Source:* PRODUCTION.md section 3, "Lines not to cross"; ORCHESTRATION.md standing rule 13 [R].
- **brief.general.R9** [judge] Where a constraint in the prompt contradicts the genre's researched ranges or practice, the brief names the conflict, says which side it follows, and gives the reason. *Source:* AGENTS.md rule 9 [R].
- **brief.general.R10** [judge] The brief holds no personal details about the owner or anyone the owner mentioned. *Source:* AGENTS.md rule 4 [R].
- **brief.general.R11** [guide] Translate the feeling into cue directions (mode, tempo, register, loudness, articulation, timbre), as directions and not values. *Source:* CRAFT.md 4 [R]; Juslin & Laukka 2003 [B].
- **brief.general.R12** [guide] If the track has a subject, name its dramaturgy: the opposing forces and how one yields. Subtraction (a force removed) reads more strongly than addition. *Source:* LESSONS.md sessions 005, 010, 011 [R].
- **brief.general.R13** [guide] (retired 2026-12-01: anti-repetition paused by the owner, ORCHESTRATION.md standing rule 22) Name one habit of earlier tracks that this one departs from.
- **brief.general.R14** [guide] Keep it to what a later step will use. If a line would change nobody's decision, cut it. A brief of about 150-250 words is enough. *Source:* [I]; the size is hand-tuned.
- **brief.general.R15** [guide] Propose the tempo from the feeling and the genre's centre, and the key from the lead's best register (or, in kick-and-bass genres, from where the kick and bass tune well). Say which reasoning was used, so the locking step can overrule it with cause. *Source:* producer-workflow.md 7, point 10 [I there].
- **brief.general.R16** [tool] A `metre`, where the brief states one, is written as beats over unit with a grouping that sums to the bar (`3/4`, `6/8`, `7/8 (2+2+3)`), and a `tempo_plan`, where the brief states one, names at least one part with a tempo (a number or a range) or marks it `free`. Both fields are optional in the shared brief (absent means 4/4 at one tempo); a genre config makes either required or limits the metres. *Check:* `brief.fields`. *Source:* the genres that need them (caroling: 3/4, 6/8 or 4/4 with a tempo range per metre; joc: a slow opening and a climbing dance; the Romanian and Balkan asymmetric dances) [R: docs/genres/caroling/brief.md, joc_tiganesc/brief.md, romanian/groove.md]; the field shapes are a proposal.
- **brief.general.R17** [tool] A ported brief (one with a `port` block, written by `tools/v2.py port`, V2 7.6) keeps the port as the record: `port.source` (the source track's id, session and title) and `port.mode` stay as the port wrote them (the port's ledger block locks both), and in an essence port `port.keeps` names at least one recognisable element the new track keeps (the hook, the chord loop, the form, an image or a line of the theme), one short line each. *Check:* `brief.fields` (keeps); the ledger's lock check (source, mode). *Source:* the owner's port decision, 2026-12-01 (v1 retired; songs ported to v2 by essence or by composition, each as a new track, the old version untouched) [R].
- **brief.general.R18** [guide] In an essence port the feeling carries the source track's theme (from `port/essence.md` and the v1 prompt), and the rest of the brief is written fresh for the new genre; the v1 brief is read, not copied. *Source:* as R17 [R].

## Lead modes (V2 section 9)

| Mode | What the brief must add |
|---|---|
| `instrument` (default) | the lead instrument in words, or "the Palette step casts it" |
| `vocal_ready` | the intended voice range to keep clear (for example "alto, A3-D5"), and that the deliverables include a guide melody (`exports/guide_melody.mid`) and stems |
| `voice` (experimental) | the language, the voice character, and whether words are given; the vocal docs ([docs/voice/](../voice/)) then plug into Performance and Mix |

## Rule room

**Fixed 75% / free 25%.** First value; evidence: hand-tuned.

The fixed share is the prompt's own constraints and the genre's ranges, copied without loss (R1-R6, R9, R10). The free quarter is the wording of the feeling and the wrong feelings, the references, and the tempo and key proposals inside the range.

The control brief fixed this step completely, so sessions 024-027 say nothing about a free Brief. A genre config states its own value; one above this needs a reason line. Derivation and limits: [control-run1-analysis.md](../v2/control-run1-analysis.md), section 7.

## Common failures

- **A genre in place of a feeling.** "Uplifting trance" tells the Melody step nothing it can test.
- **The wrong feelings left out**, so nobody notices the drift until the owner hears it.
- **Over-specification.** A brief that fixes the chord loop, the form and the sounds has done five steps' work badly and left them no room.
- **A reference by name.** It invites imitation and breaks standing rule 13.
- **The prompt's number obeyed against the genre**, silently.
- **A constraint lost**: the prompt said "no drums until halfway" and the brief doesn't.

## Ledger block

- **Decisions:** the feeling; the wrong feelings; genre and strand; lead mode; ensemble; length; the dramaturgy in one line.
- **Locked:** feeling, wrong feelings, genre, strand, lead mode, the prompt's explicit constraints.
- **Not locked:** tempo, key, metre and the tempo plan (proposals).
- **Open items:** conflicts between the prompt and the research; anything the prompt left open that a later step must decide.
- **Render and readout:** none (no audio yet); the results of `brief.fields` and `brief.in_genre_range`.

## Views

None. V2 6.1 lists no view for the brief, and there is nothing to draw.

## Checks needed

| Check id | What it measures | Default | Threshold source | Rules |
|---|---|---|---|---|
| `brief.fields` | every required field is present and well-formed; `genre` is registered; `strand` is one of the genre's; `lead_mode` is one of three values; `wrong_feelings` has at least 2 entries; `feeling` is one sentence; a stated `metre` parses (and is one of the genre's `metres`, where it lists them) and a stated `tempo_plan` has a tempo per part | error | V2 2.1 and section 9; "at least 2" is hand-tuned | R1, R2, R16 |
| `brief.in_genre_range` | `tempo_proposed` and `length` against the genre's (strand's) ranges in its config; passes with a matching `deviation` entry | error | each genre's measured ranges (genres.json, genre configs) | R4 |
| `ledger.tempo_key_lock` | tempo and key appear under "Locked" first in the block of the workflow's first musical step (Harmony, Melody, Groove, or the Song or Loop merge), and not before; a proposed metre other than 4/4 is locked there too | error (the metre: warn) | V2 2.1 | R5 |

## Sources

- [R] docs/V2.md sections 2.1, 2.4, 9; docs/LESSONS.md "Across genres"; docs/CRAFT.md 4; docs/PRODUCTION.md 3; docs/ORCHESTRATION.md standing rules 11, 13, 20; AGENTS.md rules 4, 9.
- [R] docs/v2/producer-workflow.md 2.1 and 7 (pre-production comes first in every workflow family; tempo and key are found with the first musical material).
- [B] R. J. Burgess, *The Art of Music Production* (Oxford UP); B. Owsinski, *The Music Producer's Handbook*: pre-production fixes song, key, tempo and form before recording.
- [B] P. N. Juslin, P. Laukka (2003), Communication of emotions in vocal expression and music performance: different channels, same code?, *Psychological Bulletin* 129(5): 770-814 (existence and scope verified this session; the cue table was not re-opened).
- [R, via CRAFT.md] T. Eerola, A. Friberg, R. Bresin (2013), Emotional expression in music: contribution, linearity, and additivity of primary musical cues, *Frontiers in Psychology* 4:487.
