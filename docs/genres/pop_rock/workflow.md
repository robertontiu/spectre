# Pop rock: workflow

Genre id `pop_rock` (the v1 master configuration is `--genre rock` in `engine/genres.json`; the EQ map is `rock` in `engine/eqmaps.json`). Family: record production, song first ([producer-workflow.md](../../v2/producer-workflow.md) 2.1, 6): a band playing in a room, the song's shape made by dynamics between sections. Evidence labels as in [docs/steps/README.md](../../steps/README.md).

## The verified order

`B → Song[H+M] → (P) → G → A → F → X → D → Mix → Holistic → Master`

| # | Step | Weight | Layers written | What it does here | Its counterpart in a studio |
|---|---|---|---|---|---|
| 1 | brief | full | `brief` | feeling, strand, period, lead mode, length; proposes tempo and key | the first conversation |
| 2 | song (merge: harmony + melody) | full, the genre's first craft | `harmony`, `melody` | chords, the sung melody (played by the lead), the section forms; a **form sketch** in the ledger. Locks tempo and key | writing: "just her and me with a guitar or a piano" |
| 3 | palette | light | `palette` | casting the band: kit, bass, the guitar pair and their tones, keys, the lead | choosing players, amps and the room |
| 4 | groove | full | `groove` | the kit: backbeat, hats and ride, crashes, fills, half-time, the time feel | basics: the drum take |
| 5 | parts | full | `parts` | bass (locked to the kick), the double-tracked rhythm guitars, keys, counter-lines, doubles | basics and overdubs |
| 6 | form | full | `form` | confirms the timeline and the dynamics: who is in where, the lift into each chorus | arranging in pre-production; here it locks what the sketch proposed |
| 7 | performance | full | `performance` | the lead "sung" on its instrument: phrasing, breaths, the held peak | the lead take |
| 8 | detail | light to medium | `detail` | fills as effects, the drop-out before the last chorus, sweetening | sweetening |
| 9 | mix | full | `mix` | the lead inside the band, guitars wide, kick and bass locked | the mix |
| 10 | holistic | rare | any but `master` | | |
| 11 | master | full | `master` | by strand; keep the verse-to-chorus contrast | mastering |

**Merge:** Song. **Light:** Palette. **Skipped:** none.

## Loop-backs

| From | To | Why | Source |
|---|---|---|---|
| mix | parts | masking is an arrangement problem: change a voicing or an octave, thin a part, take one out (in session 009 the organ was 98% masked and five sources sat within 10 dB at 150-400 Hz) | [R: reference.md "Where Spectre stands"; producer-workflow.md 4 (Senior; Owsinski)] |
| performance | song (melody) | a phrase leaves no breath, sits badly on the lead instrument, or its words (in `voice` mode) cannot be understood at that syllable rate | [R: reference.md "Mixing the voice" ("a writing and note-length problem ... not a mix problem")]; [R: producer-workflow.md 4] [I there] |
| form | parts | the chorus does not lift: something must leave the verse or join the chorus | [R: reference.md "Guitars" ("Drop guitars out of the verse so the chorus hits harder")] |
| any musical step | song (tempo) | a section wants another tempo; tempos may differ by section | [V: Sound On Sound, "Inside Track: Olivia Rodrigo 'Vampire'": the tempo was debated and re-recorded; "I had to slow down the first verse by 1bpm"] |
| mix | palette | replace a sound that does not sit (a kick head tuned on a band border) | [R: LESSONS.md sessions 008, 009] |

## Where the bass lives

**Parts** (V2 2.1): the bass guitar is a written rhythm-section part, "roots in 8ths that lock with the kick in choruses, longer notes and space in verses, walking up into chorus changes" [R: reference.md "Bass and keys"]. It is written after the kick pattern exists and is checked against it ([parts.md](parts.md) R2). In tracking the bass goes down with the drums as a scratch part and is perfected afterwards [V: Sound On Sound, "Inside Track: Wolf Alice"].

## Priority between steps (the tie-breaker, V2 7.3)

1. **song**: "The song is the most important part" [V: Sound On Sound, Nigro].
2. **performance** (the lead): everything is carved around the lead [R: reference.md "Mixing and loudness"].
3. **form**: dynamics between sections are the main tool [R: reference.md "Song form, and dynamics as the main tool"].
4. **groove**, then **parts**.
5. **mix**: it queues Parts before it carves.
6. **palette**, **detail**.

## Does the V2 row hold?

V2 2.2 row: `B → Song[H+M] → (P) → G → A → F → X → D`, nothing skipped, loop-backs Mix → A and X → M.

| Point | Finding | Evidence |
|---|---|---|
| Song first | **Holds**, verified | [V] Nigro (Sound On Sound 2024): the artist brings "a seed, like a chorus or something", worked out "with a guitar or a piano"; "The song is the most important part"; production is not thought about at first. [V] Kurstin on Wolf Alice (Sound On Sound 2025): "Most of the songs were finished before the band arrived" |
| (P), then G, then A | **Holds**: the rhythm section is recorded first, the bass and guitars at first as scratch parts to get the drum take, then perfected; overdubs (keys, strings, guitar effects) after | [V] Kurstin; [R: producer-workflow.md 2.1 (Burgess; Owsinski)] [B there] |
| F after A | **Holds with a precision.** In the band model the order of sections is settled in writing and pre-production, before tracking (the band and producer spent two weeks arranging the songs in the live room). So the Song step writes a **form sketch** (the section order and lengths it has in mind) as a ledger proposal; Groove and Parts write per section form against it; Form then locks the timeline and the in/out map. Without the sketch, Groove cannot place a fill into a chorus | [V] Kurstin; [R: producer-workflow.md 6 ("Song: chords, melody and the verse/chorus form together")]. The sketch-then-lock split is [I], modelled on the jazz row (chorus form in Harmony, roadmap in Form) |
| X after F | **Holds**: the lead vocal is redone "after the tracks were laid down" | [V] Kurstin |
| D last | **Holds** (sweetening) | [R: producer-workflow.md 2.1] |
| Mix → A; X → M | **Hold**; three more added (table above) | as cited |
| Strand variant | **Added, not as a row change:** in the alt-pop / bedroom crossover and some arena records the track comes first (a programmed kick and snare, a loop) and drums are programmed before a drummer plays over them. That is the track-and-hook family; a brief in the `altpop` strand may run `G` before `Song` | [R: reference.md A (Billboard on a kick-and-snare start; MusicRadar 2024 and 2025)]; [V] Nigro: "With most songs I program the drums first, and then a drummer enhances this by pulling and pushing" |

**Proposed row:** unchanged: `B → Song[H+M] → (P) → G → A → F → X → D`, with the form sketch in Song's ledger; loop-backs Mix → A, X → M, F → A, any → Song (tempo), Mix → P.

## Model notes

- Song and Performance carry the track; give them the creative model at full effort. Palette is a casting decision and can run light.
- Groove here writes a **played kit**: the feel is structured humanizing and placement, not a grid.
- `vocal_ready` is a natural mode for this genre (a song for a singer): Performance then exports the guide and performs only exposed band lines.

## Manifest (for `engine/genres/pop_rock/workflow.json`, written later)

```
steps: brief, song, palette, groove, parts, form, performance, detail, mix, holistic, master
merge: song = [harmony, melody]
light: palette
skip: []
either_order: []   (strand altpop: [[song, groove]])
loops_back: mix->parts; performance->song; form->parts; *->song (tempo); mix->palette
priority: [[song], [performance], [form], [groove], [parts], [mix], [palette, detail]]
bass: parts
master config: rock
```
