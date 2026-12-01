# Contemporary jazz: Melody (genre config)

Adds to [docs/steps/melody.md](../../steps/melody.md). The melody layer holds **the theme** (and a second theme where the form has one). It may run before or after the `cycle` step ([workflow.md](workflow.md)); whichever runs first locks tempo and key.

## The theme in this genre

- **It has a stated relation to the cycle.** Three relations are documented [V: Orco 2025; Schumann]:
  - *riding*: the theme's accents fall on the group starts of the ostinato;
  - *crossing*: the theme states another grouping against the timeline (a melody in 2+3+2+3 over 1+2+2+2);
  - *floating*: long notes over a busy cell, so that the rhythm section's meter is heard against a slow line. This third one is [I] from the reference lists, not from the two analyses.
- **Singable against a hard rhythm.** One composer's themes draw on folk song [V: Schumann 2.2, Armenian folk music]; the piano-trio strand favours short, song-like themes. A theme that is as complex as its ostinato leaves the listener nothing to hold: "one of the two is the simple one" [R: song.general.R7].
- **Often doubled.** Themes are stated in unison or octaves by two instruments (the piano's right hand and a horn; a bass doubling the theme's low octave). The doubling is declared in Parts; the melody layer holds one line.
- **Given tunes** stay note for note (melody.general.R7); their re-metering is declared (R2).

## Shared rules, configured

| Rule | Value here | Source |
|---|---|---|
| melody.general.R1, span | at most 24 semitones for piano, guitar and vibraphone leads; 19 (shared) for winds and in `vocal_ready` mode | post-bop solos span a median of 32-36 semitones, wider than older styles [R: reference.md "Measured on the Weimar Jazz Database"]; a composed theme is narrower than a solo; both values hand-tuned |
| melody.general.R2, interval profile | as shared (at least 50% steps and repeats; `warn`) | shared, hand-tuned. Wide-interval themes exist; the check stays a warning |
| melody.general.R4, share and tensions | at least 60%; the tension table in [harmony.md](harmony.md) | hand-tuned |
| melody.general.R5 | wind leads: at most 4 bars of the piece's own meter without a rest of one beat; others: 8 bars | [I]; hand-tuned |
| melody.general.R13 (`vocal_ready`) | guide melody inside A3-D5 unless the brief names a range; no note shorter than about 150 ms carries a syllable; a rest of at least one beat before each phrase | [R: reference.md "Voice mode"] |

## Rules

- **melody.jazz_contemporary.R1** [tool] The theme's length in pulses is a whole multiple of the metric cycle of the section form it is written for; pickups are marked. *Check:* `melody.matches_form`. *Source:* V2 2.1 (the section form is Harmony's); [V: Schumann 2.8].
- **melody.jazz_contemporary.R2** [tool] A given tune that is re-metered keeps every pitch and the order and relative length ranking of its notes within each phrase; the mapping from the source's bars to the new meter is declared. *Check:* `melody.given_intact`, configured with `remeter: declared`. *Source:* LESSONS.md session 021 ("parsed, never retyped"; "when the notes are wrong the melody is lost") [R]; the "relative length ranking" tolerance is hand-tuned and untested.
- **melody.jazz_contemporary.R3** [judge] The ledger states the theme's relation to the cycle (riding, crossing or floating) and the notes agree: riding puts most accented or long notes on group starts; crossing shows a second grouping the ledger names; floating has a median note length of at least two groups. *Source:* [V: Orco; Schumann]; "floating" is [I].
- **melody.jazz_contemporary.R4** [guide] If the cycle is complex, write a theme a child could sing; if the theme is intricate, ask `cycle` for a plainer bar. *Source:* [R: song.general.R7]; melody.general.R14.
- **melody.jazz_contemporary.R5** [guide] End the theme's phrases where the cycle realigns: the listener hears the bar line through the melody. *Source:* points of alignment [V: Schumann 2.3]; melody.general.R11.
- **melody.jazz_contemporary.R6** [guide] A theme built from one interval or one rhythmic cell, moved through the mode, suits this idiom better than a long through-written line. *Source:* [I]; melody.general.R10.
- **melody.jazz_contemporary.R7** [guide] Leave the lowest octave of the theme free of the ostinato's pitch range, or ask Parts for an octave doubling above. *Source:* melody.general.R19; [I].

## Rule room

**Fixed 25% / free 75%** for an original theme, as shared (tested). Fixed: bounds only (a length in whole metric cycles with marked pickups, a stated relation to the cycle that the notes agree with). Free: the line. **Fixed 100%** for a given tune as it stands. Reason for the higher value: the notes are the parsed source's (melody.general.R7). **Fixed 75% / free 25%** for a given tune that is re-metered (hand-tuned). Reason: every pitch, the order and the ranking of the note lengths stay the source's (R2); the new meter and the mapping onto it are the step's. First value; derivation of the shared values: [control-run1-analysis.md](../../v2/control-run1-analysis.md).

## Checks needed

| Check id | What it measures | Default here | Threshold source | Rules |
|---|---|---|---|---|
| `melody.matches_form` (new; shared with `jazz_cool`) | the theme's length in pulses against the metric cycle of its section form; pickups marked | a whole multiple; error | V2 2.1 | R1 |
| `melody.given_intact` | as shared; with a declared re-metering, pitch sequence and per-phrase length ranking | 100% of pitches; ranking kept; error | LESSONS.md 021; tolerance hand-tuned | R2; melody.general.R7 |
| `melody.range` | span by lead type | 24 semitones (keys, guitar, vibraphone); 19 (winds, `vocal_ready`); warn | hand-tuned | melody.general.R1 |
| `melody.chord_fit` | with the genre's tension table | at least 60%; warn | hand-tuned | melody.general.R4 |
| `melody.phrase_rests` | longest run without a rest | 4 bars (winds), 8 bars (others); error | hand-tuned | melody.general.R5 |
| `melody.interval_profile`, `melody.leap_recovery`, `melody.motif_recurrence`, `melody.notes_only`, `melody.climax` | as shared | shared | shared | melody.general |

## Sources

[V] Orco 2025; Schumann (URLs in [workflow.md](workflow.md)). [R] [reference.md](reference.md); docs/LESSONS.md session 021; docs/steps/song.md, melody.md.
