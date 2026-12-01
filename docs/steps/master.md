# Step 12: Master

Turning the premaster into a release: balanced, controlled, loud enough for its genre, safe on every playback system. The master step writes only the `master` layer (V2 section 5).

Conventions: [README.md](README.md). **This doc builds on [MASTERING.md](../MASTERING.md)**, which holds the research, the engine's chain (`engine/master.py`), the target curves and their provenance. Read its "Principles", "Implementation" and "Loudness" sections; this doc adds the step's rules and its handoff.

## What the step owns

- **Writes:** the `master` layer: genre and strand, target curve, loudness target, true-peak ceiling, EQ strength, the dynamics path (`normal` or `keep`), translation amount, mono point, and any explicit override with its reason. Its outputs: the mastered WAV and MP3, the master report, the tonal-balance picture.
- **Reads:** the premaster (the render the holistic pass ended on), the brief (genre, strand, era), the mix ledger, the genre's `master` and `master_by_strand` settings in `engine/genres.json`.
- **Does not:** change the mix or any other layer. A master that needs large corrections is a sign the mix needs work: the fix is a queued request to Mix (the Master to Mix loop-back: [producer-workflow.md](../v2/producer-workflow.md) 4), not a harder master. It does not publish: nothing reaches the site without the owner's approval by ear (AGENTS.md rule 11).

## How to work

**Mastering is a separate craft, normally done by a different person with fresh ears** [B: Katz, via producer-workflow.md 3]. The step's stance follows: change as little as possible, measure everything, and send problems back rather than hide them.

1. **Choose the genre and strand from the brief**, never by taste at this point. A genre is several masters: in some genres the strand moves the target more than the era, in others the era does [R: LESSONS.md, "A genre is several masters"]. There is no default genre; `--genre` (and `--strand` where the brief names one) selects target, loudness, ceiling and dynamics path [R: MASTERING.md "Genre configurations"]. Check where the target came from before trusting it: a borrowed or pooled curve is a stop-gap and is labelled as one [R: PRODUCTION.md 3].
2. **Run the chain as built**: corrective EQ toward the target, gentle dynamics (multiband only where needed), saturation for small-speaker translation, mono low end, soft clip and a true-peak limiter last, the loudness solved to the target [R: MASTERING.md "Principles", "Implementation"].
3. **Read the report before listening to anything else in it.** In order: EQ bands at their limit (the mix is off the target: send it back); top-end deviation; true peak of the WAV *and* of the MP3; PLR and loudness range against the genre's; low-end correlation; width; laptop loss; the phone check; warnings.
4. **Know what loudness is for.** Streaming services normalise to about -14 LUFS (Apple about -16) and turn louder masters down; a louder master matters only where nothing normalises (DJ decks, downloads) [R: MASTERING.md "Loudness"]. A recommendation for streaming distribution is a target no louder than about -16 LUFS with peaks under -1 dBTP [V, secondary summaries of AES TD1008]. Commercial pop and dance masters sit near -8 LUFS all the same [R: MASTERING.md]. The genre config's number resolves this per genre; do not push past it.
5. **Keep the dynamics the track was built on.** With normalisation, a dynamic master's playback level is set by its peak-to-loudness ratio, so extra limiting on an acoustic track buys nothing and costs the quiet passages [R: MASTERING.md "Quiet masters on streaming"]. Acoustic genres use the `keep` path [R: MASTERING.md "Strands and the dynamic path"].
6. **Check the form survived.** Limiting flattens: compare each section's loudness relative to the track before and after. The peaks must still be the peaks.
7. **Where the integrated target and the climax level conflict, say so and choose.** With a quiet first half the climax may sit too low at the strand's integrated target; set the loudness by the climax when the brief makes the climax the measure, and flag it [R: LESSONS.md session 018].
8. **Hand over for the owner's ear** with the report's numbers and every open item. Report misses as misses.

## Rules

- **master.general.R1** [tool] The master names its genre (and strand, where the brief names one), and the settings in the master layer are that genre's or strand's settings from `engine/genres.json`, except overrides listed with a reason. *Check:* `master.settings_from_genre`. *Source:* MASTERING.md "Genre configurations": no default genre [R].
- **master.general.R2** [tool] Integrated loudness equals the target within the tolerance. *Check:* `master.lufs`. *Source:* loudness measured to ITU-R BS.1770 / EBU R 128 [B]; the engine solves to ±0.15 LU [R: MASTERING.md "Implementation"]; the check's default tolerance of ±0.5 LU is hand-tuned.
- **master.general.R3** [tool] True peak, measured at 4x oversampling, is at or below the ceiling for the WAV and for the MP3. *Check:* `master.true_peak`. *Source:* Spotify asks for under -1 dBTP, or under -2 dBTP for masters louder than -14 LUFS; inter-sample peaks can exceed 0 dBFS [R: MASTERING.md "Principles", "Loudness"]; the default ceiling is -1 dBTP, the genre's setting wins.
- **master.general.R4** [tool] The master did not have to force the tone: no EQ band is at its limit, and the largest remaining top-end deviation (1-16 kHz) is inside the limit. *Checks:* `master.eq_at_limit`, `spectrum.target_dev`. *Source:* MASTERING.md "Implementation" (limits -8/+4 dB per band; +2 dB cap on top-end boosts; `eq_at_limit`, `top_end_max_abs_dev_db` in the report) [R]; the default top-end limit of 2 dB is hand-tuned from the closed loop's 1 dB aim.
- **master.general.R5** [tool] The genre's dynamics are kept: PLR is at or above the genre's minimum, and loudness range inside its band. *Checks:* `master.plr`, `master.lra`. *Source:* measured PLR of commercial masters 9.3-12.6 dB by era [R: MASTERING.md "Dynamics (PLR)"]; loudness range per EBU Tech 3342 [B]; per-genre values in the genre configs, and a proposed floor for chamber and caroling masters (dynamic complexity or LRA about 5, hand-tuned there) [R: MASTERING.md "Dynamics by genre"].
- **master.general.R6** [tool] The form survives the limiter: each section's loudness relative to the track is within the limit of the premaster's. *Check:* `master.contour_delta`. *Source:* "section loudness contour within about 1 LU" [R: PRODUCTION.md section 6, remix rule 4]; the 1.5 LU default allows for the limiter's work on the loudest sections and is hand-tuned. One-hit-plus-tail sections are checked second by second, because gated loudness misreads them [R: LESSONS.md, remix pass].
- **master.general.R7** [tool] The low end is mono below the genre's mono point. *Check:* `master.low_end_mono`. *Source:* MASTERING.md "Principles" (120-200 Hz) and the report's low-end L/R correlation [R]; the 0.9 default is hand-tuned.
- **master.general.R8** [tool] The master translates to small speakers: the phone check passes, and laptop loss (the loudness change after a 180 Hz high-pass) is at or under the genre's limit. *Checks:* `phone.top_end`, `master.laptop_loss`. *Source:* MASTERING.md "Why it was added" and QC stage [R]; the default limit of 3 LU is hand-tuned.
- **master.general.R9** [tool] Stereo width lies in the genre's range. *Check:* `master.width`. *Source:* MASTERING.md "Stereo width" [R]; ranges per genre.
- **master.general.R10** [tool] The file starts and ends cleanly: no more than the limit of silence before the first sound, and the tail has decayed below the threshold before the file ends. *Check:* `master.head_tail`. *Source:* [I] from delivery practice; defaults (at most 0.5 s lead-in; the last 100 ms under -60 dBFS) are hand-tuned.
- **master.general.R11** [tool] The limiter is not doing the mix's work: its largest gain reduction is at or under the path's limit. *Check:* `master.limiter_gr`. *Source:* measured on session 015: up to 0.6 dB in the `normal` path after the clipper, up to 6.2 dB on the loudest transients in the `keep` path [R: MASTERING.md "Measured on 015"]; defaults (3 dB `normal`, 7 dB `keep`) are hand-tuned around those; warn.
- **master.general.R12** [judge] Every warning in the master report is dealt with in one of three ways, recorded in the ledger: fixed by a setting the genre config allows; sent back as a queued request to Mix; or accepted with a reason that cites a rule or a measurement. A warning with no entry fails. *Source:* "fix in the mix when you can" [R: MASTERING.md]; AGENTS.md rule 10.
- **master.general.R13** [judge] The strand and dynamics path match the brief: the strand is the one the brief names, or, where the brief names none, the ledger says which strand of the modern era was chosen and why; acoustic briefs use the path the genre config gives them. *Source:* PRODUCTION.md section 5, item 10; ORCHESTRATION.md standing rule 20 [R].
- **master.general.R14** [judge] Every override of a genre setting has a reason from a measurement or a doc rule (for example, the climax level against the integrated target), stated in the ledger. "It sounded better" is not available to this step and fails. *Source:* AGENTS.md rule 9; LESSONS.md session 018 [R].
- **master.general.R15** [guide] Do less. If the report is clean, the master is finished; do not iterate for a tenth of a dB. *Source:* [B: Katz, *Mastering Audio*].
- **master.general.R16** [guide] Louder is not better where everything is normalised. Past the genre's target, loudness only costs dynamics. *Source:* MASTERING.md "Loudness" [R].
- **master.general.R17** [guide] The target is a ruler, not a source: follow it where the mix can follow, and never carve a sound to fit a curve that is borrowed or under review. Report it instead. *Source:* PRODUCTION.md 3 and section 6, process item 4 [R].
- **master.general.R18** [guide] One master EQ follows the loudest section; check that it has not darkened or thinned the quiet ones. *Source:* LESSONS.md, remix pass, session 015 [R].
- **master.general.R19** [guide] Choose the target by measuring across the candidates when a genre has several, and keep the simplest master as the fallback. *Source:* LESSONS.md, remix pass [R].
- **master.general.R20** [guide] (retired 2026-12-01: voice work dropped, Spectre makes instrumentals only) Was: With a voice in the track, read voice/MIXING.md section 4 before mastering: brightening a master to reach a curve raises sibilance and breath.

## Rule room

**Fixed 100% / free 0%.** First value; evidence: tested.

Settings come from the genre and strand; the step decides nothing by taste. Its room is the response to a warning (R12): fix by a documented setting, send back, or accept with a reason.

In the control all four masters landed within 0.1 LU and 0.01 dB true peak of each other with no warning. The acts that mattered were checks, not choices: the section span fell by up to 1.3 LU in the master (R6), and the 31.5 Hz band sat at its limit in 4 of 4 because the target asks for sub an acoustic combo does not have (R4 needs a genre setting there). A genre config restates the value. Derivation and limits: [control-run1-analysis.md](../v2/control-run1-analysis.md), section 7.

## Common failures

- **Mastering harder to rescue a mix**: EQ at its limits, the limiter working 6 dB in a pop path.
- **The wrong strand's target**, or a borrowed curve trusted.
- **True peak checked on the WAV only**; the MP3 overshoots.
- **Loud for its own sake** in a genre that is dynamic.
- **The peak section no longer the peak** after limiting.
- **An override by taste.**
- **Publishing.** The step ends at the handover.

## Ledger block

- **Decisions:** genre, strand, target, loudness, ceiling, dynamics path; overrides with reasons; how each report warning was handled.
- **Locked:** the mastered version handed to the owner.
- **Open items:** everything not clean, with its number; every open item inherited from earlier blocks, unchanged. This block is what the owner reads next to the track.
- **Render and readout:** master version; LUFS, true peak (WAV, MP3), PLR, LRA, width, low-end correlation, laptop loss, top-end deviation, EQ at limit, limiter gain reduction, phone result, warnings.

## Views (V2 6.1, "Master")

- **Loudness over time:** short-term loudness of premaster and master, with the section lines.
- **True peak:** the peak trace, WAV and MP3.
- **Spectrogram**, and the existing **tonal-balance picture** (before and after against the target).

## Checks needed

Most read the existing master report (`master-report.json`); the work is wrapping its fields as registry checks.

| Check id | What it measures | Default | Threshold source | Rules |
|---|---|---|---|---|
| `master.settings_from_genre` | `genre` (and `strand`) present; each setting equals genres.json or is listed as an override with a reason | error | MASTERING.md | R1 |
| `master.lufs` | integrated loudness against the target (report: LUFS) | ±0.5 LU; error | BS.1770; tolerance hand-tuned | R2 |
| `master.true_peak` | true peak at 4x, WAV and MP3 (report: true peak, `mp3_true_peak`) | at most the ceiling (default -1 dBTP); error | Spotify, via MASTERING.md | R3 |
| `master.eq_at_limit` | report: `eq_at_limit` | none; error | MASTERING.md | R4 |
| `spectrum.target_dev` | report: `top_end_max_abs_dev_db` and remaining tonal deviations | at most 2 dB at 1-16 kHz; warn | hand-tuned | R4 |
| `master.plr` | report: PLR | at least the genre's minimum; warn | genre configs; MASTERING.md | R5 |
| `master.lra` | report: loudness range (and dynamic complexity where the genre uses it) | the genre's band; warn | genre configs; EBU Tech 3342 | R5 |
| `master.contour_delta` | per section: loudness relative to the track, master minus premaster | within 1.5 LU; warn | PRODUCTION.md remix rule 4; hand-tuned | R6 |
| `master.low_end_mono` | report: low-end L/R correlation | at least 0.9; error | MASTERING.md; value hand-tuned | R7 |
| `phone.top_end` | report: `phone` (premaster and master) | existing thresholds | MANUAL.md | R8 |
| `master.laptop_loss` | report: laptop loss (loudness change after a 180 Hz high-pass) | at most 3 LU; warn | hand-tuned | R8 |
| `master.width` | report: `width_side_minus_mid_lu` | the genre's range; warn | MASTERING.md; per genre | R9 |
| `master.head_tail` | silence before the first sound; level of the last 100 ms | at most 0.5 s; under -60 dBFS; warn | hand-tuned | R10 |
| `master.limiter_gr` | largest limiter gain reduction (needs the limiter's trace in the report: not there today) | at most 3 dB (`normal`), 7 dB (`keep`); warn | MASTERING.md "Measured on 015"; hand-tuned | R11 |

## Sources

- [R] docs/MASTERING.md (all sections named above) and its source list (Spotify loudness normalization; iZotope 2024, 2025; Țînț & Drăgulin 2025; Pestana et al. 2013; Sage Audio; Sound On Sound).
- [R] docs/PRODUCTION.md 3 and section 6; docs/LESSONS.md "Across genres" and "Remix pass"; docs/ORCHESTRATION.md standing rule 20; AGENTS.md rules 9-11; docs/v2/producer-workflow.md 3, 4.
- [V, secondary summaries only] AES Technical Document TD1008 (2021), Recommendations for loudness of internet audio streaming and on-demand distribution: target loudness not above -16 LUFS for music, -1 dBTP. Commentary found this session argues for a lower ceiling (-3 dBTP, EBU R 128 s2) for lossy codecs. The document itself was not opened.
- [B] ITU-R BS.1770 (loudness and true-peak measurement); EBU R 128 and EBU Tech 3342 (loudness range); B. Katz, *Mastering Audio: The Art and the Science*.
