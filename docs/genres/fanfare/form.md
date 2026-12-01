# Fanfare: Form (genre config)

Adds to [docs/steps/form.md](../../steps/form.md).

## The form: a chain

The players build a piece while playing: they "alternated in assembling together four-beat and eight-beat melodic phrases one after the other" [V S6], "may often assemble several musical periods into one long piece" and "play a number of tunes in sequence without a break" [V S27]. In v2 that chain is written down here.

| Section kind (`form.marks.sections[sec].kind`) | What it is | Evidence |
|---|---|---|
| `intro` | the lead alone, or a call from the band; may be free (`free: true`) | an "unaccompanied" saxophone line that opens and returns, in the thesis author's own arrangement in the style [V S56]; an "a cappella opening" on a record [V S10] |
| `strain` | one period, usually played twice | [V S25] |
| `cue` | a short phrase on the dominant, repeated, that calls the band to the improvisation; or a break of two bars (`break: true`: no pulse is expected there) | "a two-bar 'cue' over E-major harmony that repeats four times" [V S57]; "a two-bar break" [V S63] |
| `solo` (the section's name contains `solo`, or `lead: "solo"`) | the improvisation over the band's held groove; soloists may alternate | [V S64] |
| `return` | a strain heard before, after the improvisation | the piece "resumes" [V S56] |
| `ending` | the last strain's cadence, a held chord or a stop | tunes closed on "a long, slightly dissonant, unresolved chord" in concert [V S10] |

Strains follow one another by key: tonic, dominant, relative minor, subdominant [V S53].

## Rules

- **form.fanfare.R1** [tool] Every section's tempo lies in the brief's range (100-200), unless the form declares a tempo plan (`form.marks.tempo_plan`: a slow opening, an accelerating last strain). *Check:* `form.tempo_plan`. *Source:* the brief's range [R S65, S66].
- **form.fanfare.R2** [judge] Every section has a kind from the table above, and the ledger lists the chain with each strain's centre. *Source:* the chain of periods [V S67].
- **form.fanfare.R3** [judge] If the form has an improvisation section, a cue or a break comes directly before it and a strain heard earlier comes after it. *Source:* the cue "serves to guide the ensemble to an improvisation section"; the piece resumes after it [V S68].
- **form.fanfare.R4** [guide] Play a strain twice, and make the second time different in who plays it or how (Parts, Performance), not in its notes. *Source:* [V S69].
- **form.fanfare.R5** [guide] One improvisation section is enough for a track of three minutes; place it after the strains have all been heard. Its length is Performance's to ask for. *Source:* [V S56]; [I].
- **form.fanfare.R6** [guide] Let the band's density carry the energy curve: a thin first statement (lead, tuba, rim), the full band by the second strain, everyone on the last. A medley of two tunes is in the idiom; declare it (`"acts": "intended"`). *Source:* [V S27]; [I].
- **form.fanfare.R7** [guide] End on purpose: a held chord for the whole band, or a stop on the beat. No fade. *Source:* [V S10]; [I].

## Rule room

**Fixed 75% / free 25%.** The shared value. Fixed: the section kinds, the cue before the improvisation and the return after it, the tempo range, the bar grid. Free: the number and order of strains, the repeats, where the band thins, the ending.

## Shared rules, configured

| Rule | Value here | Source |
|---|---|---|
| form.general.R1 | phrase unit **1 pattern bar** (two bars of 2/4): strains of 2, 3 and 4 pattern bars | periods of 4, 6 and 8 bars [V S26] |
| form.general.R5 | a medley declares `"acts": "intended"`; otherwise `coherence.two_songs` applies | tunes "in sequence without a break" [V S27] |
| form.general.R6 | no event drought over 16 pattern bars (shared); no loop unchanged over 8 pattern bars | hand-tuned |
| form.general.R7 | not enabled for this genre (the shared check runs only for the electronic genres) | shared |
| form.general.R8 | simultaneous roles: the shared cap; a band of 12 is four roles (lead, brass, bass, drum) | shared |

## Ledger block, additions

- **Decisions:** the chain (kind, strain, centre, bars, who leads); the tempo plan if any; the ending.
- **Locked:** the chain and the section lengths, except the improvisation section's length (Performance may ask for more).

## Checks needed

| Check id | What it measures | Value here | Threshold source | Rules |
|---|---|---|---|---|
| `form.tempo_plan` | per-section tempo against the genre range, unless a plan is declared | 100-200; warn | brief range; hand-tuned | R1 |
| `form.bar_counts` | section lengths against the phrase unit | unit 1 pattern bar; error | reference | form.general.R1 |
| `loops.run_bars`, `events.drought_bars` | unchanged loops; event droughts | 8 and 16 pattern bars; error | hand-tuned | form.general.R6 |
| `form.references_resolve`, `form.energy_curve`, `seams.unprepared_swap`, `coherence.two_songs`, `form.simultaneous_roles` | as shared | shared | shared | form.general |

