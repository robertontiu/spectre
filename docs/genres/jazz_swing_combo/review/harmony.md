# Review: Harmony (jazz_swing_combo)

Derived from [../harmony.md](../harmony.md). Only its `[judge]` rules, as goals. Read together with the shared reviewer doc [docs/steps/review/harmony.md](../../../steps/review/harmony.md); how reviewer docs work: [docs/steps/README.md](../../../steps/README.md) "How reviewer docs derive". Floors, never taste.

**You receive:** the brief, the `harmony` layer, the melody layer and the parsed source chart if the tune is given, the ledger block, the check results, the chord-chart view. **You do not judge** whether the changes are fresh or the colours well chosen.

## Goals

- `harmony.jazz_swing_combo.R6` **A given tune's chords are kept.**
  - Evidence: the source chart and the layer, bar by bar; the stated keys per section; the given melody's strong-beat notes against the chords under them.
  - Fail when: a section is in a key the source does not have; or the tonic chord no longer functions as the tonic (a modal reharmonisation); or a strong-beat note of the given melody is neither a chord tone nor an allowed tension of the chord under it. Name the bar. Passes when the tune is original.

- `harmony.jazz_swing_combo.R7` **The chorus turns around and closes.**
  - Evidence: the last one or two bars of each section of the chorus form; the ledger.
  - Fail when: a repeated section's end has neither a turnaround nor a dominant leading back; or the chorus's last section does not end on the tonic and the ledger does not name the open ending as intended. Modal sections pass.

- `harmony.jazz_swing_combo.R8` **Intro, tag and ending come from the tune.**
  - Evidence: the chords of the intro, tag and ending; the chorus form's last 4 bars; the ledger.
  - Fail when: the intro is neither the tune's last bars nor a ii-V or turnaround vamp of the key, the tag is neither the last 2-4 bars nor a turnaround, or the ending is not a held tonic chord, and the ledger gives no reason for the other choice.
