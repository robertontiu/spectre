# Fanfare: Parts (genre config)

Adds to [docs/steps/parts.md](../../steps/parts.md). **Runs merged with Groove, as one agent** ([workflow.md](workflow.md) "The merged step"): read [groove.md](groove.md) with this file. This layer holds the tubas, the afterbeat horns and the melody horns that double or answer the lead. Background: [reference.md](reference.md) sections 2 and 3.

## The three sections under the lead

| Section | What it plays | Evidence |
|---|---|---|
| tubas (`bass`) | the chord's root on the beats, the fifth on the second beat of a bar, a stepwise approach into a new strain | tubas "provide the accompaniment" [V: EZ-brass]; the bass figure itself is the lăutar band's [R: docs/genres/joc_tiganesc/parts.md] and is [I] here |
| tenor and baritone horns (`brass`) | the chord on the afterbeats, short; a counter-line in the lead's gaps | [I]: see [groove.md](groove.md) "The feel". One review hears "tubas and baritone horns puff at different tempos to create a polyrhythmic pistonlike underpinning" (unverified: reference.md section 2) |
| other melody horns (`brass`) | the tune with the lead in unison or octaves; a strain taken in turn; held notes or riffs under an improvisation | sections of trumpets and reeds [V: NG; BC]; a second player "harmonizing at different points" [V: TOL p. 97] |

Under the improvisation "the accompanying instruments continue performing the piece's rhythmic and harmonic groove" [V: TOL p. 114]; while one horn improvises another may hold the melody [V: TOL pp. 90-91].

## Rules

- **parts.fanfare.R1** [tool] In every dance section the accompaniment answers the beat: an accompaniment voice above the bass (a horn chord, the cymbal, the snare) sounds on at least 60% of the afterbeats. The check reports this as its warn part; its error part is groove.fanfare.R1. *Check:* `groove.duple_pulse`. *Source:* the afterbeat of the dance band [R: docs/genres/joc_tiganesc/groove.md], carried to the brass band by inference; the 60% is hand-tuned.
- **parts.fanfare.R2** [judge] Under the improvisation section the band holds a groove: the tubas, the afterbeat horns and the drum repeat a figure of one or two pattern bars over the section's chords, and no accompaniment part plays the theme against the soloist. *Source:* "the accompanying instruments continue performing the piece's rhythmic and harmonic groove" [V: TOL p. 114].
- **parts.fanfare.R3** [judge] The ledger gives the doubling plan: for each strain and repeat, which horns play the tune and at what interval (unison, octave, third), and which lay out. *Source:* sections of reeds and trumpets carry the tune [V: EZ-brass; NG]; "harmonizing at different points" [V: TOL p. 97].
- **parts.fanfare.R4** [guide] Double in unison and octaves first; a third above or below belongs at a cadence or in the last statement. *Source:* [V: TOL p. 97]; [I] for the placement.
- **parts.fanfare.R5** [guide] Change who carries the tune from strain to strain (reeds, trumpets, everyone): with a fixed beat and light harmony, this is where a strain's repeat gets its colour. *Source:* [I]; rate of change [R: engine/genres.json `fanfare`].
- **parts.fanfare.R6** [guide] Keep the afterbeat chords short and close, in the octave below the lead, three notes at most: a tenor horn and a baritone horn are two players. *Source:* the line-up [V: BC]; [I].
- **parts.fanfare.R7** [guide] The tuba's line is root and fifth on the beats; walk it by step only into a new strain or a new key. Keep it above D1 and mostly in the octave from B♭1. *Source:* the synth's range [R: docs/MANUAL.md]; [I].
- **parts.fanfare.R8** [guide] (retired 2026-12-01: voice work dropped, Spectre makes instrumentals only) Was: In `voice` mode the horns answer between the sung phrases and take the strains between verses; none of them carries the `lead` role.

## Rule room

**Fixed 50% / free 50%.** The shared value. Fixed: the beat and afterbeat as bounds, the held groove under the improvisation, the tuba on the chart. Free: voicings, counter-lines, the doubling plan itself.

## Shared rules, configured

| Rule | Value here | Source |
|---|---|---|
| parts.general.R4 | the tuba's note at a chord onset is the root in at least 80% of cases (shared) | shared |
| parts.general.R5 | lead clearance: unison and octave doublings of the lead are exempt as doublings (the ledger's doubling plan names them) | R3 of this file |
| parts.general.R6 | core roles `lead`, `brass`, `bass`, `kick` | [palette.md](palette.md) |
| parts.general.R7 | voice motion: applies to the afterbeat horns' chords | shared |
| parts.general.R9 | parallels: off, as shared (not independent part writing) | shared |

## Ledger block, additions

- **Decisions:** the afterbeat figure and the tuba figure per dance; the doubling plan; the groove under the improvisation.
- **Locked:** the accompaniment figure of each strain.
- **Open items:** a section the palette's instrument cannot play at tempo (a request to Palette: [workflow.md](workflow.md), change 3).

## Checks needed

| Check id | What it measures | Value here | Threshold source | Rules |
|---|---|---|---|---|
| `groove.duple_pulse` (new) | as in Groove; here the afterbeat share is the part that matters | at least 60% of afterbeats; warn part | inference; hand-tuned | R1 |
| `bass.follows_chart` | the tuba on the root at chord onsets | at least 80%; warn | shared | parts.general.R4 |
| `clarity.role_empty` | core roles in the peak | `lead`, `brass`, `bass`, `kick`; error | this config | parts.general.R6 |
| `clarity.masked_share`, `clarity.lowmid_crowd`, `parts.range`, `parts.low_interval_limit`, `parts.chart_fidelity`, `parts.lead_clearance`, `parts.voice_motion`, `parts.vocal_window`, `parts.parallels` | as shared | shared | shared | parts.general |

## Sources

[V] TOL, EZ-brass, NG, BC; [R] docs/genres/joc_tiganesc/groove.md, parts.md; docs/MANUAL.md.
