# caroling_crooner: workflow

The order of work for a crooner Christmas record with a rhythm section. V2 2.2 had **no row** for this genre: it was a strand of `caroling`, whose workflow has no Groove step. This file proposes the row and gives its evidence. Machine form: `engine/genres/caroling_crooner/workflow.json`. Evidence labels as in [docs/steps/README.md](../../steps/README.md).

## The row (new)

Codes: B Brief, P Palette, H Harmony, M Melody, F Form, G Groove, A Parts, X Performance, D Detail.

| | |
|---|---|
| **Order** | B → (P) → Song[H+M] → F → G → A → X → Mix → Holistic → Master |
| **Light** | Palette (casting; placed before Song because the lead's range sets the key) |
| **Merged** | Song = Harmony + Melody (the song is a lead sheet: a tune with its changes, written or given) |
| **Skipped** | Detail (its content is redistributed: [detail.md](detail.md)) |
| **Loop-backs** | A → Song (reharmonisation under a line, or for the key lift); X ↔ A (the orchestra answers the lead); A → F (the routine changes while scoring); Mix → A (balance by orchestration) |
| **Bass** | Parts (a two-feel or walking upright line, written from the changes) |
| **First musical step** | Song: it locks tempo and key (the tempo layer is `harmony`) |
| **Family** | record production with a written arrangement (producer-workflow.md 2.1 and 2.3): a song, a routine, a rhythm section, an orchestra around a lead |

## Evidence for each position

| Position | Why it is here | Evidence |
|---|---|---|
| B first | the feeling and the frame come first in every workflow family | producer-workflow.md 4 [R] |
| (P) light, before Song | the instruments are conventional, so this is casting; but the arrangement starts from the lead, whose range decides the key: "I sit down for a week and listen carefully to what the singer's previously done" | Marty Paich [V]; the parent genre places Palette first for the same reason (instruments' ranges decide the key) [R: docs/genres/caroling/workflow.md] |
| Song[H+M] | the material is a song with its changes: a 32-bar chorus is "the main 32-bar AABA section, in its entirety"; arrangers "take songs originally written and published for voice and piano" and score them. A given carol arrives as a tune and gets its changes in the same step | Wikipedia "Thirty-two-bar form" [V]; Teachout [search summary only]; V2 2.1 (Song is for song-first genres) [R] |
| F before the band is written | the routine (introduction, statements, the band's passage, the return, the ending) is the arranger's plan and comes before the score: "Before you start writing, spend a little time planning the shape of your arrangement" | scoredchanges.com and Mossman, as opened for `jazz_bigband` [R: docs/genres/jazz_bigband/workflow.md]; the records' routine [V: Wikipedia "White Christmas (song)"; the background in the README "The routine of the records"] |
| **G before A** | the rhythm section and the lead are a complete record before the orchestra exists: the King Cole Trio recorded "The Christmas Song" alone in 1946, then with a drummer and a small string group, and in 1953 and 1961 "using the same arrangement with a full orchestra"; a modern engineer builds the mix in that order (the vocal, then the rhythm, then horns and strings) | Wikipedia "The Christmas Song" [V]; Sound On Sound, "Inside Track" [V] |
| A after G, the main step | the orchestra is written against what is already there: "The horns fill in the gaps ... in between vocal entries"; under a vocal "long-note or pad-based material" | Sound On Sound, "Top Brass" part 4 [V] |
| X last | the lead's phrasing is a performance over the finished arrangement; the session records everything live around the singer ("Everything was recorded live, there were no overdubs"; "There was no click") | Sound On Sound, "Inside Track" [V] |
| D skipped | fills are the drummer's and the orchestra's, there are no risers, and the ear candy is the seasonal colour, which is orchestration | [detail.md](detail.md) [I] |
| Mix, Master | built from the lead outward; dynamics kept | [mix.md](mix.md), [master.md](master.md) |

**The weak spot.** G before A is the one position where this row differs from `jazz_bigband` (B → (P) → Song → F → A → G → X), and it rests on one song's recording history and one engineer's mix order. A studio drummer on such a date reads a part that marks the orchestra's entrances; in step terms that would put Groove after Parts. The row keeps G first because the rhythm section here keeps time and does little else (no kicks with horn sections, no shout chorus), and it lets Groove set up the entrances the **form** marks ([groove.md](groove.md) R9). If the first track shows the drums need the orchestra's figures, the order changes to the big band's [I].

## How this differs from its neighbours

| Genre | Row | The difference |
|---|---|---|
| `caroling` (the parent) | B → (P) → M → H → F → A → X; no G, no D | no rhythm section; the bass is Harmony's; four-part writing |
| `jazz_swing_combo` | B → (P) → H → M → F → G → A → X | a head arrangement with improvised solos; Parts is comping and a walking line, not an orchestra; no merge |
| `jazz_bigband` | B → (P) → Song → F → A → G → X | Parts before Groove; sections, solis and a shout chorus; solos in slots |
| `pop_rock` | B → Song → (P) → G → A → F → X → D | the form comes after the parts; a backbeat; Detail runs |

## Loop-backs

| From | To | When | Evidence |
|---|---|---|---|
| Parts | Song (the harmony layer) | a string line or a pad wants a passing chord; the form's key lift needs its dominant in the bar before; an introduction wants a chord the chart does not have | "Nelson Riddle changed the harmony" of a song he arranged [V: The Irish Times]; harmony.general.R11 [R] |
| Performance | Parts (and back) | the lead's delayed entry in the return lands on a fill, or a phrase the lead now holds needs the pad to move later | "Don't step on the singer" [V: Sound On Sound, "Top Brass" part 4]; the fills are written before the phrasing exists [I] |
| Parts | Form | the routine changes while scoring: a longer handover, a second ending | "the music will take over" (scoredchanges.com, opened for `jazz_bigband`) [R] |
| Mix | Parts | a balance problem that is an orchestration problem: a pad in the lead's octave, too many sources in the low mids | the v1 production guide 2, point 7 [R] |
| Master | Mix | the limiter's largest gain reduction is over the limit at one place | sessions 023, 027 of the swing combo [R]; untested here |

**Scheduling.** X ↔ A is expected on most tracks (the fills are written before the lead is phrased). To keep it out of the reopening budget (V2 7.2), Parts writes its fills to end at least a beat before the lead's written entries, and Performance delays entries by less than that ([performance.md](performance.md) "Placement") [I].

## Priority between steps (the tie-breaker, V2 7.3)

1. **Melody** (the tune). A given tune is never bent.
2. **Performance** (the lead's phrasing). The record exists for it; V2 7.3 puts melody and lead above mix concerns.
3. **Form** (the routine).
4. **Parts** (the orchestra serves the lead and the routine: X ↔ A resolves for X).
5. **Harmony** (a reharmonisation serves the parts, inside "keeping the tune's roots" for a given tune).
6. **Groove.**
7. **Palette.**
8. **Mix.**
9. **Master.**

Positions 1, 2, 8 and 9 follow V2 7.3. The order of 3-7 is this file's inference from the loop-backs [I]; the manifest therefore ranks only the top tier and the last two, and leaves the rest to the resolver.

## Variants that do not change the order

| Variant | What changes | Where |
|---|---|---|
| feel: ballad, swing, bounce, waltz | the drums' vocabulary, the bass feel, the lead's placement band | [groove.md](groove.md), [parts.md](parts.md), [performance.md](performance.md) |
| tune: original, given (a verified carol), quote | how much of Song is fixed | [melody.md](melody.md), [harmony.md](harmony.md) |
| strand `classic` | length, width, the master | [brief.md](brief.md), [mix.md](mix.md), [master.md](master.md) |
| the orchestra: strings, a big band, both | the cast and Parts | [palette.md](palette.md), [parts.md](parts.md) |
| lead mode `vocal_ready` | Palette, Performance and Mix; the order stays | [README.md](README.md) "Lead modes" |

## Model notes

- Creative steps Opus, reviewer Sonnet, resolver Opus (V2 section 10); a session's creative-model override applies to every step agent.
- **No Spectre track has been made in this genre.** Every threshold here is unverified against a track of ours, and the row itself is a proposal: the first track is a test of the configs as much as of the engine.
- Parts is the largest step (a string section, pads, fills, the handover, the introduction). It is the step most likely to need a strong model [I].
- The reviewer cannot hear: whether the lead croons and whether the record is warm or wallpaper are the owner's ear.

## Sources

- [V] Wikipedia, "The Christmas Song", "White Christmas (song)", "Thirty-two-bar form"; Sound On Sound, "Inside Track: Michael Bublé" and "Top Brass" part 4; "Marty Paich: Arranging for Vocalists"; The Irish Times (URLs and dates in the background in [README.md](README.md) "Sources").
- [R] docs/v2/producer-workflow.md 2.1, 2.3, 4; docs/V2.md 2.1-2.3, 7; docs/genres/caroling/workflow.md; docs/genres/jazz_bigband/workflow.md (Mossman, scoredchanges.com: opened there, not here); docs/genres/jazz_swing_combo/workflow.md; the v1 production guide 2.
