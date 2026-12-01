# Pop rock: Detail (genre config)

Adds to [docs/steps/detail.md](../../steps/detail.md). Light to medium: a band record's "sweetening". Evidence: [reference.md](reference.md) "Song form" (lift tricks), "Layer roles" (chorus backbeat layer), D (keys and synths), G.

## The devices of the genre

A tambourine or clap layered on the chorus backbeat; a shaker; a cymbal swell or reverse cymbal into a chorus; the **drop-out before the last chorus** (one bar of the lead alone, or silence); a held guitar feedback or a ring-out at the end; delay throws on the lead's phrase ends; a filter or level ride on a pad into the bridge; small "clinks and clacks" layered into the drums (2020s) [R: reference.md "Song form", "Layer roles", G 1]. Drum fills are the drummer's and belong to Groove.

## Rules

- **detail.pop_rock.R1** [tool] A drop-out before a chorus is real: in a declared drop-out the band stems are at least 30 dB under their level in the bar before, tails and returns included, except the part declared to remain. *Check:* `detail.dropout_depth`. *Source:* "a drop-out before the last chorus (one bar of only the voice, or silence)" [R: reference.md "Song form"]; true silence needs tails stopped [R: LESSONS.md session 007]; 30 dB hand-tuned.
- **detail.pop_rock.R2** [tool] Sweetening stays under the band: percussion overdubs (tambourine, shaker, claps) sit at least 6 dB under the snare, and `phone.top_end` passes. *Checks:* `detail.sweetening_level`, `phone.top_end`. *Source:* shelved hats and cymbals so the top end is not harsh on phones [R: reference.md "What session 008 learned"]; 6 dB hand-tuned; warn.
- **detail.pop_rock.R3** [judge] No electronic build devices unless the strand has them: noise risers, snare-roll builds and impacts appear only in `altpop` or a 2010s `arena` brief that declares electronic layers; elsewhere transitions are made by the band (a fill, a swell, a stop). *Source:* the band's instruments "as the foundation, or their illusion" [R: reference.md C]; electronic layers by period [R: reference.md D]; detail.general.R19 (less in acoustic genres) [R].
- **detail.pop_rock.R4** [guide] Stomp-clap and gang shouts outside `folkpop` read as a motivational anthem. *Source:* [R: reference.md "Nearest wrong feelings"].
- **detail.pop_rock.R5** [guide] A doubled last chorus wants one added detail in its second half (the ride's bell, a tambourine, an octave line). *Source:* [R: reference.md "Song form"].

## Rule room

**Fixed 25% / free 75%**, as shared (hand-tuned). First value; derivation: [control-run1-analysis.md](../../v2/control-run1-analysis.md).

## Shared rules, configured

| Rule | Value here | Source |
|---|---|---|
| detail.general.R4 | on: highlight drought 32 bars, event drought 16 | PRODUCTION.md 4c |
| detail.general.R5 | off | not a DJ genre |

## Checks needed

| Check id | What it measures | Default here | Threshold source | Rules |
|---|---|---|---|---|
| `detail.dropout_depth` | level of band stems in a declared drop-out against the bar before, after the `silence` exits; in a drop-out of all tracks with nothing kept, every bus and return too (the render's `k_rms`) | at least 30 dB under; warn | LESSONS.md 007; hand-tuned | R1 |
| `detail.sweetening_level` (new) | percussion overdub stems against the snare stem (the kit's own pieces, fill toms included, are not overdubs) | at least 6 dB under; warn | hand-tuned | R2 |
| `phone.top_end`, `seams.unprepared_swap`, `seams.carried_jump`, `events.bare_freeze`, `events.highlight_drought`, `events.drought_bars`, `groove.roll_rate`, `detail.lead_mask_delta`, `detail.in_key` | as shared | shared | shared | R2; detail.general |
| `tension.respiro_rise` | off | | | |
