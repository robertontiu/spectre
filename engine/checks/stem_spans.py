"""Per-section bands of a few stems from one render (040 retro G1).

audio.stem_bands measures one window, with a render of the whole band for it: right for one section, but a check that
reads every section paid one render per section (clarity.kick_under_bass: 32 on 040, 8-19 minutes a run, and more
windows than cache.MEMO_KEEP holds, so a second run paid again). Here the project is rendered once, over its whole
length, with only the tracks the check reads, and each stem is cut at the sections."""
import json

import numpy as np

from . import audio as A
from . import cache as CC


def only_tracks(P, tracks):
    """The project with every other track muted. A muted track is still scheduled, so it keys the sidechains and chokes
    of the ones that sound, and a sampler still finds its source; the stem hook hands a track over before the buses and
    returns, so nothing else of the mix reaches it. With shared seeds every track draws from one random stream in
    order: muting one would change the next, so such a project stays whole."""
    import studio as ST
    if not ST.per_track_seeds(P):
        return P
    return dict(P, tracks={k: tr if k in tracks else dict(tr, mute=True) for k, tr in P["tracks"].items()})


def section_bands(ctx, tracks):
    """{section: {stem: 28 third-octave powers}} of `tracks` in every section of the current render, measured as
    audio.stem_bands does. One full-length render, its unchanged tracks read from the stem cache (the render under
    check stored them). The stems are the full mix's, sample for sample; a window's are not: it plays only its own
    notes, so a sampler's takes fall differently, and it drops a hit humanized to before 0:00 (up to 0.5 dB on
    039-041, as much as another pre-roll moves a window's own number). Kept between runs per project file, tracks and
    sections (cache.render_memo)."""
    tracks = sorted(set(tracks))

    def f():
        import clarity as CL
        import stemcache as SC
        import studio as ST
        path = ctx.render["project"]
        spans = [[n, float(a), float(b)] for n, a, b in A.section_spans(ctx)]

        def run():
            with open(path) as fh:
                P = only_tracks(json.load(fh), tracks)
            out = {n: {} for n, _, _ in spans}

            def hook(name, st):
                if name not in tracks:
                    return
                mono = ((st[0] + st[1]) * 0.5).astype(np.float32)
                for n, a, b in spans:
                    x = mono[int(round(a * 44100)):int(round(b * 44100))]
                    out[n][name] = CL.band_power(x).sum(1)
            cache = SC.StemCache() if SC.enabled_by_env() else None
            A.ctx_quiet(lambda: ST.render(P, stem_hook=hook, cache=cache, quick_master=False, quiet=True))
            return out
        got = CC.render_memo(ctx, "section_bands", [CC.file_digest(path), tracks, spans], run)
        return {n: {t: np.asarray(v, dtype=np.float32) for t, v in d.items()} for n, d in got.items()}
    return ctx._once(("stem_bands", "sections", tuple(tracks)), f)   # the inputs ONCE_DEPS names for stem_bands
