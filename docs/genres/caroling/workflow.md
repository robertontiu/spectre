# Caroling: workflow

The verified step order for `caroling` ([V2.md](../../V2.md) 2.2), written 2026-11-30. Evidence labels as in [docs/steps/README.md](../../steps/README.md). The manifest (`engine/genres/caroling/workflow.json`) is written later from this file.

**Family:** given tune + chorale harmonisation (producer-workflow.md 7 [R]). **Default mode: no sung words.** Instruments play the four choir parts and the melody is an instrument lead; a wordless synthesized voice is an instrument, allowed but never the lead (owner, 2026-11-30 and 2026-12-01; V2 2.2 and section 9).

## Order

**B → (P) → M → H → F → A → X → Mix → Holistic → Master.** Groove and Detail are skipped.

| # | Step | What it does here | Weight |
|---|---|---|---|
| 1 | Brief | the feeling, the place (door, street, parlour, church), the strand, the ensemble, the carol or "original tune" | normal |
| 2 | Palette | casting: which instruments take soprano, alto, tenor, bass and the lead; bells; the room | **light** |
| 3 | Melody | **the first musical step.** A verified public-domain carol, parsed and locked; or an original tune in the idiom; or an original tune with one quoted phrase. Locks tempo and key | normal (short when the tune is given) |
| 4 | Harmony | the harmonisation: the chart **and the bass voice** | **main step, with Parts** |
| 5 | Form | the verse plan: how many verses, what changes in each, the introduction, the held ending, the tempo map | normal |
| 6 | Parts | alto, tenor, descant, doublings, bells, interludes; which instrument plays which line in which verse | **main step, with Harmony** |
| 7 | Performance | phrasing as if sung: breaths, phrase dynamics, the lifts of the whole ensemble; the lead first | normal |
| 8-10 | Mix, Holistic, Master | as shared, with the genre's configs | |

## The V2 row, checked

V2 2.2 row: `B → M (given) → H → F → A → X`, skipped `G, D, (P)`, loop-back `H ↔ A`.

| Part of the row | Verdict | Evidence |
|---|---|---|
| Melody before Harmony | **confirmed** | Harmonising a given melody is the craft: a university guide to chorale harmonisation starts from the melody, finds the key and the cadences, sketches the bass at the cadences, fills the middle voices at the cadences, then writes "the whole bass line and chord positions" [V: University of Oxford Faculty of Music, "Harmonising a chorale melody in four voice parts", read 2026-11-30]. A choir-arranging guide builds its examples from the tune, adding one part at a time [V: organistsonline.org, Choir Trainer's Toolkit, "Arranging"]. The carol books print one verse of music under a known tune [R: reference/tradition.md] |
| The bass belongs to Harmony | **confirmed** | The same guide writes the bass with the chords, before any inner voice, and revises it as the harmony is revised ("be prepared to make more judicious changes of this kind to the bass line") [V: Oxford]. "The bass line is crucial to a successful hymn re-harmonization" [R: producer-workflow.md 5] |
| Form after Harmony, before Parts | **confirmed** | The verse is the unit and verses vary by texture, not by new material [R: reference/tradition.md "Harmony, rhythm, form"]; the last verse may be re-harmonised and carry a descant [V: Wikipedia "Last verse harmonisation"; R: reference/strands-and-masters.md, strand B]. So the verse plan must exist before the parts of each verse are written, and it needs the harmonisation of one verse first |
| Parts after Form | **confirmed** | inner voices come after the outer-voice frame [V: Oxford, steps two and three]; adding an alto, moving the tune to the altos under a soprano descant, and interludes taken from a phrase of the tune are per-verse arranging decisions [V: organistsonline.org] |
| Loop-back H ↔ A | **confirmed** | an inner voice that cannot be led without parallels or a bad spacing is fixed by changing the chord position or the bass [V: Oxford, step three] |
| Groove skipped | **confirmed for the default; see the exception** | no backbeat and no drum kit in strands A, B, E, F; "the pulse lives in the harmony changes and the bells" [R: reference/strands-and-masters.md, Configuration and "The shared core"] |
| Detail skipped | **confirmed** | no risers or effect fills in the idiom; the only "transition" devices are the introduction, the interlude, the ritardando and a change of place, which belong to Form, Parts and Mix [I] |
| (P) light | **confirmed, and given a position** | see change 1 |
| "M (given)" | **widened** | see change 2 |

## Changes to the V2 row (flagged)

1. **Palette gets a fixed position: right after Brief, before Melody.** The V2 row lists `(P)` as light without placing it. With instruments playing the choir parts the casting decides ranges and the key, so it has to come before the tune is transposed and locked. Evidence: a brass carol book maps the four parts onto named instruments (soprano: solo and 1st cornet; alto: 2nd cornet and 1st horn; tenor: 2nd horn, baritone, tenor instruments; bass: the basses; "other parts are employed in doubling, decoration or colouring") [V: retailer's description of the Salvation Army's *New Christmas Praise*, 4barsrest.com, via search 2026-11-30]; arranging for brass starts from "the limited range of the trumpet" [V: thetrumpetblog.com, via search]; hymnal keys are transposed for the ensemble at hand ("it's going to be necessary to transpose quite a lot of repertoire down") [V: organistsonline.org]. Placing it there is [I]; the need for it is the owner's decision of 2026-11-30.
2. **The melody is not always given.** The only caroling track so far (012) quoted one phrase of a verified carol and wrote everything else ("a quote can be the hinge instead of the material") [R: LESSONS.md, 012], only two carols are verified for quoting, and current practice includes a new carol every year [R: reference/strands-and-masters.md, "Current practice" item 3]. Melody therefore has three cases: *given* (locked, never changed by any step), *original in the idiom*, *original with a quoted phrase*. For an original tune a second loop-back **H → M** is allowed (a line wants to bend for a cadence); for a given tune it is not.
3. **Groove is skipped.** The one place the v1 research names a beat is the `crooner` strand (and `acappella` in voice mode): there the secular songs may swing or carry a light two-beat from a rhythm section or vocal percussion [R: reference/strands-and-masters.md, "The shared core", meter row]. The crooner record with a rhythm section became its own genre on 2026-12-01 ([`caroling_crooner`](../caroling_crooner/workflow.md): B → (P) → Song → F → G → A → X), so this workflow keeps Groove out without exception; vocal percussion for `acappella` in voice mode is still undocumented.

## Merges, skips, loop-backs

- **Merge:** none. Harmony and Parts stay two steps: the bass and the chart are settled for one verse before the verse plan exists, and the inner parts differ per verse. (Song = Harmony + Melody does not apply: the melody comes first and is usually fixed.)
- **Skip:** Groove, Detail. Their stub files ([groove.md](groove.md), [detail.md](detail.md)) say where their usual content lives here.
- **Light:** Palette.
- **Loop-backs:** `H ↔ A` (voice leading); `H → M` only for an original tune; `X → A` when a phrase cannot be breathed or bowed as written (a line too long for one breath: [I]).

## Priority between steps (the tie-breaker, V2 7.3)

1. **Melody.** A given tune is never changed for any other step's convenience [R: LESSONS.md 021 "parsed, never retyped"; reference/carols.md].
2. **Harmony and Parts** (the part writing). Correct four-part writing beats performance and mix wishes [I, from the idiom: the harmony is the texture].
3. **Performance.**
4. **Form.**
5. **Mix**, then **Master**. Tone is never bought by re-voicing toward a curve: the targets here are loose guards [R: reference/strands-and-masters.md "Era assessment"].

The order below Melody is [I]: no source ranks them, and no session has run this workflow.

## Where the bass lives

**Harmony** (V2 2.1). The harmony layer holds the chart plus one bass line. Parts may double it (organ pedal, a contrabass an octave below, tuba) but does not rewrite it; a different bass note is a request to Harmony.

## Lead modes (V2 section 9)

| Mode | What changes |
|---|---|
| `instrument` (default) | the tune on a lead instrument (or on the ensemble's soprano instrument, declared as the lead); four parts on instruments; no `singer` anywhere |
| `vocal_ready` | no lead: the soprano line is not played; alto, tenor and bass stay and leave the tune's octave clear; `exports/guide_melody.mid` carries the tune in a singable key (D4-E5: the hymnal range) with its phrase breaks |
| `voice` (experimental, only when the prompt asks) | the voice replaces the instrument lead: the tune is sung (words or vowels); upper parts may be sung too; all of [reference/voice-mode.md](reference/voice-mode.md) and [docs/voice/](../../voice/) applies. The `acappella` strand exists only in this mode |

## Model notes

- Creative model: the track's default (Opus unless the owner names another); reviewer Sonnet; resolver Opus or Fable (V2 section 10). No per-step exception.
- Harmony and Parts carry most of the craft and most of the mechanical checks (parallels, spacing, ranges). Expect the two-round review limit to be reached there first.
- The engine's grid for triple and compound metres (a carol bar of three beats = 12 steps; four carol bars = three engine bars) makes bar counting error-prone: every step counts phrases in **carol bars and steps**, never in engine bars [R: reference/carols.md "The grid"].

## Sources

- [V] University of Oxford, Faculty of Music, "Harmonising a chorale melody in four voice parts" (admissions guide, PDF): https://music.web.ox.ac.uk/files/choraleharmonisationinstructions-2pdf (redirects to music.site.ox.ac.uk).
- [V] organistsonline.org, Choir Trainer's Toolkit, "Arranging": https://organistsonline.org/choir-trainers-toolkit/arranging.aspx
- [V] Wikipedia, "Last verse harmonisation" (search summary, not opened in full): https://en.wikipedia.org/wiki/Last_verse_harmonisation
- [V, via search result text only] 4barsrest.com, "Full band set of New Christmas Praise": https://www.4barsrest.com/news/41985/4br-shop-full-band-set-of-new-christmas-praise ; thetrumpetblog.com, "How to arrange music for your trumpet quartet": https://www.thetrumpetblog.com/?p=1031
- [R] docs/v2/producer-workflow.md 2.5, 4, 5, 7; docs/V2.md 2.1, 2.2, 9; docs/LESSONS.md (012, 021); the reference files of this folder.
