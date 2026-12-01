# Hip hop: Mix (genre config)

Adds to [docs/steps/mix.md](../../steps/mix.md). Evidence: [reference.md](reference.md) "Layering and EQ carving" (EQ map, glue, how to build it), "Mixing the voice", C "Mixing moves", E, CRAFT 8. The EQ map is `engine/eqmaps.json` `hiphop`.

## Rules

- **mix.hiphop.R1** [tool] Kick and 808 are separated in the mix: the 808's masked share against the kick is at most 45% in every section where both play. *Check:* `clarity.masked_share`. *Source:* [R: reference.md "Where Spectre stands" (59% in session 011, no notch or ducking); "Layer roles" (time, frequency, level)]; 45% hand-tuned.
- **mix.hiphop.R2** [tool] The drums lead the balance: in hook sections the kick and the snare or clap stems are each louder (short-term) than every melodic stem; the 808 may equal them. *Check:* `mix.drums_on_top`. *Source:* "Kick and snare are the loudest elements after any vocal; the 808 is felt more than heard; melodic elements sit under the drums" [R: reference.md CRAFT 8]; craft, unsourced there.
- **mix.hiphop.R3** [tool] The lead's level: an instrument lead sits -5 to -2 LU against the rest of the mix (kick and 808 included), and never over the kick's peaks; a voice (opt-in) sits +1 to +5 dB over the accompaniment. *Check:* `mix.lead_level`. *Source:* rap leads 3.2 dB over the accompaniment on average [R: reference.md "Mixing the voice" (Gerdes & Siedenburg 2023)]; the hook fragment "1-3 LU over the beat's music without the 808 and kick" (hand-tuned in v1); the instrument range is converted from hand-tuned: the old figure, read by the earlier unweighted stem RMS, plus the difference between the two readings measured on the same renders: the v1 figure (0 to +3 LU against the music without kick and 808, unweighted) reads 3.7-4.3 LU lower as the check reads it (K-weighted, gated, against everything else) on session 001's hooks and 5.6-6.5 lower on session 011's, mean of the two medians -4.9 [M, 2026-12-01]; session 011's piano lead reads -6.0 to -3.8 in its hooks.
- **mix.hiphop.R4** [tool] The mix is narrow and the low end mono: correlation at least 0.9 below 120 Hz (150 Hz for `golden`), and side minus mid at or under -8.5 LU. *Checks:* `mix.low_end_mono`, `mix.width`. *Source:* hip-hop/rap is the narrowest genre in the 2024 top-10 set, whose all-genre mean is -8.5 LU [R: reference.md "Configuration", Low end and width (iZotope 2024)]; vinyl-era mono bass to about 150-200 Hz [R: reference.md E]; using the mean as the upper bound is hand-tuned.
- **mix.hiphop.R5** [tool] Everything that is not kick or bass is high-passed at 100 Hz or above. *Check:* `clarity.low_end_owner`. *Source:* [R: reference.md CRAFT 8; "EQ map"].
- **mix.hiphop.R6** [judge] The low end is settled in the mix, by named means: the ledger says how kick and 808 are kept apart (tail length, keyed notch, duck, tuning) and that the 30-100 Hz region was read against the target before mastering, with the number. *Source:* "hip-hop masters are dense ... so the low end must be settled in the mix" [R: reference.md "Glue"]; the remasters sat 7-10 dB over the curve at 40 Hz [R: reference.md "Aggressive hip hop"].
- **mix.hiphop.R7** [guide] Glue: drums on one bus with light compression and saturation (`clip` 1-2 dB); the melody stack on one bus with a light kick sidechain (depth 0.2-0.3); a short room for drums, a hall for melody and voice, cut at 300-600 Hz. *Source:* [R: reference.md "Glue"; "How to build it in Spectre"].
- **mix.hiphop.R8** [guide] 808 weight from saturation and its second harmonic, not from EQ; a duplicate 808 distorted and blended is the documented move. *Source:* [R: reference.md "EQ map", 808; C "Low end" (SOS 2019)].
- **mix.hiphop.R9** [guide] Anger is dry and close; reverb is distance. Loud by clipping the 808 and drum buses, not by the master. *Source:* [R: reference.md "Aggressive hip hop"; E].
- **mix.hiphop.R10** [guide] Check in mono and low-passed: the groove should still hit. Check on the phone view: a phone has no 808, so the balance changes most there. *Source:* [R: reference.md CRAFT 8; "How to check"].
- **mix.hiphop.R11** [guide] With a voice: cut the voice at 300 Hz, not the 808; the limiter ducks a voice that sits on kick and 808 beats and its reverb comes up between them, so keep sends small. The chains are in reference.md "Mixing the voice". *Source:* [R: reference.md "Mixing the voice"].

## Rule room

**Fixed 50% / free 50%**, as shared (tested there). First value; derivation: [control-run1-analysis.md](../../v2/control-run1-analysis.md).

## Shared rules, configured

| Rule | Value here | Source |
|---|---|---|
| mix.general.R1 | target by strand: `hiphop_2015` (default), `trap_2015`, `boombap_2010`, `boombap_golden`; ±4 dB per region | measured curves, reference.md "Era assessment", C |
| mix.general.R2 | lead masked share at most 35% | shared, hand-tuned |
| mix.general.R4 | mono point 120 Hz (150 for `golden`) | engine default (hand-tuned); vinyl practice |
| mix.general.R7 | see R3 | Gerdes & Siedenburg |
| mix.general.R10 | return high-pass at least 200 Hz, low-pass 6-12 kHz | reference.md "EQ map" |
| mix.general.R11 | see R4 | iZotope 2024 |
| mix.general.R12 | mid crest at least 6 dB in the hook (hand-tuned; 4.5 dB was a fault in the remix pass) | LESSONS.md |
| mix.general.R15 | the foundation (kick, snare, 808) is on top by design (R2) | CRAFT 8 |

## Checks needed

| Check id | What it measures | Default here | Threshold source | Rules |
|---|---|---|---|---|
| `clarity.masked_share` | 808 against kick; lead | at most 45%; lead at most 35%; warn | measured cases; hand-tuned | R1 |
| `mix.drums_on_top` (new) | short-term loudness of kick and snare or clap stems against each melodic stem in hooks | each at or above; warn | CRAFT 8 (craft) | R2 |
| `mix.lead_level` | lead against the rest, kick and 808 included (instrument); voice against accompaniment | -5 to -2 LU; +1 to +5 dB; warn | Gerdes & Siedenburg; converted from hand-tuned (sessions 001, 011) | R3 |
| `mix.low_end_mono` | correlation below the mono point | at least 0.9 below 120 Hz (150 `golden`); error | hand-tuned; vinyl practice | R4 |
| `mix.width` | side minus mid | at most -8.5 LU; warn | iZotope 2024; bound hand-tuned | R4 |
| `clarity.low_end_owner` | non-low-end stems below 100 Hz | 12 dB down; warn | CRAFT 8 | R5 |
| `spectrum.target_dev`, `clarity.lowmid_crowd`, `clarity.role_empty`, `mix.mono_fold`, `mix.headroom`, `phone.top_end`, `ring.tone`, `mix.section_contour`, `mix.returns_filtered`, `clarity.crest`, `mix.eq_extreme` | as shared, values in the configured table | | | mix.general |
