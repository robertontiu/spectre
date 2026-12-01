# Step 12: Master

Turning the premaster into a release: balanced, controlled, loud enough for its genre, safe on every playback system. The master step writes only the `master` layer (V2 section 5).

Conventions: [README.md](README.md). The engine's chain is `engine/master.py`; its settings per genre and strand are in `engine/genres.json`, the target curves in `engine/targets.json`.

**What the chain does and why** [R S33, S34]:
- **Order:** corrective EQ, then dynamics (gentle glue; multiband only where needed), then saturation, then stereo, then a true-peak limiter last. Working mastering engineers use multiband compression much less than tutorials suggest.
- **True peak, not sample peak:** reconstruction between samples can exceed 0 dBFS, so peaks are measured and limited at 4x oversampling. The MP3 encode adds about 0.2-0.7 dB of overshoot; the engine trims it automatically.
- **Mono low end:** everything below about 120-200 Hz is mono (the genre sets the point).
- **Small-speaker translation:** laptops and phones cannot play sub bass. Harmonics of the bass, made by saturation, let the ear infer the missing fundamental; mid-range energy, not sub, is what makes a track read on small speakers.
- **Tonal EQ:** the target curve is laid over the mix at its level around 1 kHz (500 Hz-2 kHz); above 2 kHz cuts are made at full strength and boosts above 5 kHz are capped at +2 dB; at most -8/+4 dB per band (-12 at 12.5-16 kHz); a closed loop then holds 1-16 kHz within 1 dB of the curve. Bands at their limit mean the mix is off the target.
- **Two dynamics paths:** `normal` (multiband peak riding, 2:1 glue taking 1-2 dB, soft clipper, limiter) and `keep` for acoustic genres (no multiband, a light glue, no clipper, the limiter alone). Measured on the same chamber premaster, the limiter took up to 0.6 dB in `normal` and 6.2 dB on the loudest transients in `keep`.
- **Loudness and dynamics in the charts:** chart-topping pop, dance and rock masters average about -8.3 LUFS; their peak-to-loudness ratio fell from 12.6 dB (1990) to 9.3 (2010 and 2020) [R S35]. Side-minus-mid width averaged -8.5 LU, half of the songs between -10.9 and -6 [R S35].
- **Fix it in the mix:** a master that has to make large corrections is a sign the mix needs work. Noise and hiss baked into a stem cannot be removed by the master; they are a palette or mix fix.

## What the step owns

- **Writes:** the `master` layer: genre and strand, target curve, loudness target, true-peak ceiling, EQ strength, the dynamics path (`normal` or `keep`), translation amount, mono point, and any explicit override with its reason. Its outputs: the mastered WAV and MP3, the master report, the tonal-balance picture.
- **Reads:** the premaster (the render the holistic pass ended on), the brief (genre, strand, era), the mix ledger, the genre's `master` and `master_by_strand` settings in `engine/genres.json`.
- **Does not:** change the mix or any other layer. A master that needs large corrections is a sign the mix needs work: the fix is a queued request to Mix (the Master to Mix loop-back [R S2]), not a harder master. It does not publish: nothing reaches the site without the owner's approval by ear (AGENTS.md rule 11).

## How to work

**Mastering is a separate craft, normally done by a different person with fresh ears** [B S2, S40]. The step's stance follows: change as little as possible, measure everything, and send problems back rather than hide them.

1. **Choose the genre and strand from the brief**, never by taste at this point. A genre is several masters: in some genres the strand moves the target more than the era, in others the era does [R S3]. There is no default genre; `--genre` (and `--strand` where the brief names one) selects target, loudness, ceiling and dynamics path [R S34]. Check where the target came from before trusting it: a borrowed or pooled curve is a stop-gap and is labelled as one [R S16].
2. **Run the chain as built**: corrective EQ toward the target, gentle dynamics (multiband only where needed), saturation for small-speaker translation, mono low end, soft clip and a true-peak limiter last, the loudness solved to the target [R S33, S34].
3. **Read the report before listening to anything else in it.** In order: EQ bands at their limit (the mix is off the target: send it back); top-end deviation; true peak of the WAV *and* of the MP3; PLR and loudness range against the genre's; low-end correlation; width; laptop loss; the phone check; warnings.
4. **Know what loudness is for.** Streaming services normalise to about -14 LUFS (Apple about -16) and turn louder masters down; a louder master matters only where nothing normalises (DJ decks, downloads) [R S33]. A recommendation for streaming distribution is a target no louder than about -16 LUFS with peaks under -1 dBTP [V S38]. Commercial pop and dance masters sit near -8 LUFS all the same [R S33]. The genre config's number resolves this per genre; do not push past it.
5. **Keep the dynamics the track was built on.** With normalisation, a dynamic master's playback level is set by its peak-to-loudness ratio, so extra limiting on an acoustic track buys nothing and costs the quiet passages [R S35]. Acoustic genres use the `keep` path [R S34].
6. **Check the form survived.** Limiting flattens: compare each section's loudness relative to the track before and after. The peaks must still be the peaks.
7. **Where the integrated target and the climax level conflict, say so and choose.** With a quiet first half the climax may sit too low at the strand's integrated target; set the loudness by the climax when the brief makes the climax the measure, and flag it [R S3].
8. **Hand over for the owner's ear** with the report's numbers and every open item. Report misses as misses.

## Rules

- **master.general.R1** [tool] The master names its genre (and strand, where the brief names one), and the settings in the master layer are that genre's or strand's settings from `engine/genres.json`, except overrides listed with a reason. *Check:* `master.settings_from_genre`. *Source:* [R S34].
- **master.general.R2** [tool] Integrated loudness equals the target within the tolerance. *Check:* `master.lufs`. *Source:* [B S39]; [R S34]; the check's default tolerance of ±0.5 LU is hand-tuned.
- **master.general.R3** [tool] True peak, measured at 4x oversampling, is at or below the ceiling for the WAV and for the MP3. *Check:* `master.true_peak`. *Source:* [R S33]; the default ceiling is -1 dBTP, the genre's setting wins.
- **master.general.R4** [tool] The master did not have to force the tone: no EQ band is at its limit, and the largest remaining top-end deviation (1-16 kHz) is inside the limit. *Checks:* `master.eq_at_limit`, `spectrum.target_dev`. *Source:* [R S34]; the default top-end limit of 2 dB is hand-tuned from the closed loop's 1 dB aim.
- **master.general.R5** [tool] The genre's dynamics are kept: PLR is at or above the genre's minimum, and loudness range inside its band. *Checks:* `master.plr`, `master.lra`. *Source:* [R S35]; [B S39]; values hand-tuned.
- **master.general.R6** [tool] The form survives the limiter: each section's loudness relative to the track is within the limit of the premaster's. *Check:* `master.contour_delta`. *Source:* [R S31, S4]; the 1.5 LU default allows for the limiter's work on the loudest sections and is hand-tuned.
- **master.general.R7** [tool] The low end is mono below the genre's mono point. *Check:* `master.low_end_mono`. *Source:* [R S33]; the 0.9 default is hand-tuned.
- **master.general.R8** [tool] The master translates to small speakers: the phone check passes, and laptop loss (the loudness change after a 180 Hz high-pass) is at or under the genre's limit. *Checks:* `phone.top_end`, `master.laptop_loss`. *Source:* [R S34]; the default limit of 3 LU is hand-tuned.
- **master.general.R9** [tool] Stereo width lies in the genre's range. *Check:* `master.width`. *Source:* [R S35]; ranges per genre.
- **master.general.R10** [tool] The file starts and ends cleanly: no more than the limit of silence before the first sound, and the tail has decayed below the threshold before the file ends. *Check:* `master.head_tail`. *Source:* [I]; defaults (at most 0.5 s lead-in; the last 100 ms under -60 dBFS) are hand-tuned.
- **master.general.R11** [tool] The limiter is not doing the mix's work: its largest gain reduction is at or under the path's limit. *Check:* `master.limiter_gr`. *Source:* [R S34]; defaults (3 dB `normal`, 7 dB `keep`) are hand-tuned around those; warn.
- **master.general.R12** [judge] Every warning in the master report is dealt with in one of three ways, recorded in the ledger: fixed by a setting the genre config allows; sent back as a queued request to Mix; or accepted with a reason that cites a rule or a measurement. A warning with no entry fails. *Source:* [R S33, S81].
- **master.general.R13** [judge] The strand and dynamics path match the brief: the strand is the one the brief names, or, where the brief names none, the ledger says which strand of the modern era was chosen and why; acoustic briefs use the path the genre config gives them. *Source:* [R S32, S81].
- **master.general.R14** [judge] Every override of a genre setting has a reason from a measurement or a doc rule (for example, the climax level against the integrated target), stated in the ledger. "It sounded better" is not available to this step and fails. *Source:* [R S81, S3].
- **master.general.R15** [guide] Do less. If the report is clean, the master is finished; do not iterate for a tenth of a dB. *Source:* [B S40].
- **master.general.R16** [guide] Louder is not better where everything is normalised. Past the genre's target, loudness only costs dynamics. *Source:* [R S33].
- **master.general.R17** [guide] The target is a ruler, not a source: follow it where the mix can follow, and never carve a sound to fit a curve that is borrowed or under review. Report it instead. *Source:* [R S16, S31].
- **master.general.R18** [guide] One master EQ follows the loudest section; check that it has not darkened or thinned the quiet ones. *Source:* [R S4].
- **master.general.R19** [guide] Choose the target by measuring across the candidates when a genre has several, and keep the simplest master as the fallback. *Source:* [R S4].
- **master.general.R20** [guide] (retired: voice work dropped, Spectre makes instrumentals only.)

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
| `master.settings_from_genre` | `genre` (and `strand`) present; each setting equals genres.json or is listed as an override with a reason | error | [R S33] | R1 |
| `master.lufs` | integrated loudness against the target (report: LUFS) | ±0.5 LU; error | [R S39]; tolerance hand-tuned | R2 |
| `master.true_peak` | true peak at 4x, WAV and MP3 (report: true peak, `mp3_true_peak`) | at most the ceiling (default -1 dBTP); error | [R S33] | R3 |
| `master.eq_at_limit` | report: `eq_at_limit` | none; error | [R S33] | R4 |
| `spectrum.target_dev` | report: `top_end_max_abs_dev_db` and remaining tonal deviations | at most 2 dB at 1-16 kHz; warn | hand-tuned | R4 |
| `master.plr` | report: PLR | at least the genre's minimum; warn | genre configs; [R S33] | R5 |
| `master.lra` | report: loudness range (and dynamic complexity where the genre uses it) | the genre's band; warn | genre configs; [R S39] | R5 |
| `master.contour_delta` | per section: loudness relative to the track, master minus premaster | within 1.5 LU; warn | [R S31]; hand-tuned | R6 |
| `master.low_end_mono` | report: low-end L/R correlation | at least 0.9; error | [R S33]; value hand-tuned | R7 |
| `phone.top_end` | report: `phone` (premaster and master) | existing thresholds | [R S80] | R8 |
| `master.laptop_loss` | report: laptop loss (loudness change after a 180 Hz high-pass) | at most 3 LU; warn | hand-tuned | R8 |
| `master.width` | report: `width_side_minus_mid_lu` | the genre's range; warn | [R S33]; per genre | R9 |
| `master.head_tail` | silence before the first sound; level of the last 100 ms | at most 0.5 s; under -60 dBFS; warn | hand-tuned | R10 |
| `master.limiter_gr` | largest limiter gain reduction (needs the limiter's trace in the report: not there today) | at most 3 dB (`normal`), 7 dB (`keep`); warn | [R S34]; hand-tuned | R11 |
