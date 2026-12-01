"""Every nonlinear stage of the engine runs oversampled (engine/oversample.py), so a high sine through it does not
fold back as inharmonic tones. Each test feeds a steady high sine through one device and measures the aliased energy
the way mix.aliasing judges it: the A-weighted noise-to-mask ratio (ANMR; Kahles, Esqueda & Välimäki 2019, JAES 67(6);
-10 dB is the line between audible and inaudible aliasing), with the output's harmonics of the input as the reference
and everything else as the noise. The input frequency is SR * m / N with m prime to N, so the sampled tone repeats
every N samples and every alias lands in an FFT bin of its own, away from the harmonics (bins m, 2m, ...).
With the engine as it runs (oversampled) every device reads under the line; with oversample.oversampling(1), the
engine before 2026-12 (no oversampling), the same input reads over it.
Run: python3 tools/test_oversample.py (or pytest)"""
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(HERE), "engine"))
import oversample as OS  # noqa: E402
from checks.mix_space import nmr  # noqa: E402

SR = 44100
N = 8192
LINE = -10.0
M_HI = 557      # 2998.6 Hz (557 is prime)
M_MID = 245     # 1318.8 Hz (5 x 7 x 7)
M_TOP = 1201    # 6465.5 Hz (1201 is prime)


def tone(m, sec=1.2, amp=0.5):
    t = np.arange(int(sec * SR))
    return (amp * np.sin(2 * np.pi * m * t / N)).astype(np.float32)


def alias_anmr(y, m, skip=0.25):
    """ANMR of everything in y that is not a harmonic of the input (bins multiple of m), over whole periods of N
    samples after `skip` seconds (the attack). The reference is the harmonic part."""
    y = np.asarray(y, np.float64)
    if y.ndim == 2:
        y = y.mean(0)
    a = int(skip * SR)
    nb = (len(y) - a) // N
    seg = y[a:a + nb * N].reshape(nb, N)
    F = np.fft.rfft(seg, axis=1)
    keep = np.zeros(F.shape[1], bool)
    keep[::m] = True
    h = np.fft.irfft(np.where(keep[None, :], F, 0), n=N, axis=1).ravel()
    return nmr(h, seg.ravel())[0]


def both(fn, m, **kw):
    """(ANMR as the engine runs now, ANMR with no oversampling)."""
    now = alias_anmr(fn(), m, **kw)
    with OS.oversampling(1):
        old = alias_anmr(fn(), m, **kw)
    return now, old


def check(name, fn, m, **kw):
    now, old = both(fn, m, **kw)
    assert now <= LINE, f"{name}: {now:+.1f} dB ANMR with oversampling (line {LINE})"
    assert old > LINE, f"{name}: {old:+.1f} dB ANMR without oversampling should be over the line"
    return now, old


# ---------------------------------------------------------------- the filter itself

def test_filter_is_flat_to_20k_and_blocks_agree():
    """The resampling filter is flat (within 0.01 dB) to 20 kHz, so a linear signal comes back unchanged in the
    audio band, and the blocked processing equals one pass over the whole signal."""
    from scipy import signal
    rng = np.random.default_rng(0)
    x = rng.standard_normal(SR * 2)
    y = OS.shape(x, lambda u: u)
    f, pxy = signal.csd(x, y, SR, nperseg=8192)
    _, pxx = signal.welch(x, SR, nperseg=8192)
    g = 20 * np.log10(np.abs(pxy / pxx))
    band = (f > 20) & (f <= 20000)
    assert np.abs(g[band]).max() < 0.01, np.abs(g[band]).max()
    old = OS.BLOCK
    try:
        OS.BLOCK = 3000
        a = OS.shape(x[:20000], np.tanh)
    finally:
        OS.BLOCK = old
    b = OS.shape(x[:20000], np.tanh)
    assert np.abs(a - b).max() < 1e-9


def test_adaa_delay_is_taken_back():
    """ADAA1 delays by half a fast-rate sample; the decimation takes it back, so a shaper stays sample-aligned with
    its input (mix.aliasing compares the engine's run with a 32x one sample by sample: a 1/16-sample offset read as
    -0.6 dB ANMR on the clean amp). Near-linear tanh on 18 kHz-band noise against the linear gain: the residue is only
    ADAA1's two-sample average (cos(pi f / 352.8 kHz)), far under -40 dB at 8x; left in, the delay reads over -25."""
    from scipy import signal
    rng = np.random.default_rng(1)
    x = signal.sosfilt(signal.butter(8, 18000, fs=SR, output="sos"), rng.standard_normal(SR)) * 1e-3
    ref = x * 2 / np.tanh(2.0)
    err = lambda y: 20 * np.log10(np.std((y - ref)[1000:-1000]) / np.std(ref[1000:-1000]))
    fn, F1 = (lambda u: np.tanh(2 * u) / np.tanh(2.0)), (lambda u: OS.lncosh(2 * u) / (2 * np.tanh(2.0)))
    assert err(OS.tanh_norm(x, 2.0)) < -40
    assert err(OS.shape(x, fn, F1=F1, k=8)) < -40
    assert err(OS.shape(x, fn, F1=F1, k=8, delay=0)) > -25
    import bass as B                                              # two ADAA1 stages in one pass: a whole fast sample
    yb = B.waveshape(x, 1e-3, 1e-3)
    gb = np.dot(yb, x) / np.dot(x, x)
    assert 20 * np.log10(np.std((yb - gb * x)[1000:-1000]) / np.std(x[1000:-1000]) / gb) < -40


def test_factor_override():
    with OS.oversampling(1):
        assert OS.factor() == 1
        with OS.oversampling(32):
            assert OS.factor() == 32
    assert OS.factor() == OS.FACTOR >= 8


# ---------------------------------------------------------------- the amps (029: gtrL's clean amp at drive 3.0)

def test_clean_amp():
    import instruments as I
    check("clean_amp drive 3.0", lambda: I.clean_amp({"drive": 3.0, "chorus": 0}, tone(M_HI, amp=0.5)), M_HI)


def test_guitar_amp():
    import instruments as I
    check("guitar_amp drive 0.7", lambda: I.guitar_amp({"drive": 0.7}, tone(M_MID, amp=0.3)), M_MID)
    check("guitar_amp drive 1.0", lambda: I.guitar_amp({"drive": 1.0}, tone(M_HI, amp=0.3)), M_HI)
    check("guitar_amp drive 1.0, full scale", lambda: I.guitar_amp({"drive": 1.0}, tone(M_HI, amp=1.0)), M_HI)


def test_guitar_amp_first_stage_needs_16x():
    """The amp's first stage (46 dB of gain at drive 1.0) runs at 16x: at the engine's default 8x a 6.5 kHz sine still
    aliases over the line."""
    import instruments as I
    amp = lambda: I.guitar_amp({"drive": 1.0}, tone(M_TOP, amp=0.5))
    check("guitar_amp drive 1.0, 6.5 kHz", amp, M_TOP)
    with OS.oversampling(8):
        assert alias_anmr(amp(), M_TOP) > LINE


def test_bass_amp():
    import instruments as I
    check("bass_amp drive 1.0", lambda: I.bass_amp({"drive": 1.0, "tone": 20000}, tone(M_HI, amp=0.8)), M_HI)


def test_soft():
    """instruments.soft: the per-note drive of the synth voices, organ, drums."""
    import instruments as I
    check("soft drive 1.0", lambda: I.soft(tone(M_HI, amp=0.5), 1.0), M_HI)


# ---------------------------------------------------------------- the fx (studio.apply_fx)

def _fx(fx, amp, m=M_HI):
    import studio as ST
    return lambda: ST.apply_fx(np.stack([tone(m, amp=amp)] * 2), [fx], 120)


def test_fx_drive():
    check("drive 34 dB", _fx({"type": "drive", "db": 34}, 0.3), M_HI)


def test_fx_sat():
    check("sat 1.0", _fx({"type": "sat", "amount": 1.0}, 1.0), M_HI)


def test_fx_clip():
    """engine/mixbus.py clip (4x with scipy's default filter until 2026-12: +84 dB ANMR here)."""
    check("clip drive 24 dB", _fx({"type": "clip", "drive_db": 24, "ceiling_db": -1}, 0.7), M_HI)


def test_fx_bass_music():
    """engine/bassfx.py: fold, asym and hardclip (4x with scipy's default filter until 2026-12, which still let a
    3 kHz sine through fold 1.0 or hardclip 18 dB alias)."""
    check("fold 1.0", _fx({"type": "fold", "amount": 1.0}, 1.0), M_HI)
    check("asym 1.0", _fx({"type": "asym", "amount": 1.0}, 0.5), M_HI)
    check("hardclip 18 dB", _fx({"type": "hardclip", "drive_db": 18}, 1.0), M_HI)
    check("hardclip 24 dB, 3.5 kHz", _fx({"type": "hardclip", "drive_db": 24}, 1.0, 653), 653)


def test_quick_master_sat():
    import studio as ST
    check("quick master sat 1.0", lambda: ST.quick_sat(np.stack([tone(M_HI, amp=1.0)] * 2), {"sat": 1.0}), M_HI)


# ---------------------------------------------------------------- shapers inside voices

def test_bass_voice_fold_and_drive():
    """engine/bass.py: the bass voice's folder and drive, on a sine core."""
    import bass as B
    x = tone(M_HI, amp=0.7).astype(np.float64)
    ws = lambda: B.waveshape(x, 0.3, 0.8)
    check("bass voice fold 0.3 drive 0.8", ws, M_HI)


def test_bass_voice_full_fold_and_drive_needs_16x():
    """Fold 1.0 into drive 1.0 runs at 16x: at 8x a full-scale 3.5 kHz sine and a half-scale 6.5 kHz one alias over the
    line."""
    import bass as B
    for m, amp in ((653, 1.0), (M_TOP, 0.5)):
        x = tone(m, amp=amp).astype(np.float64)
        ws = lambda: B.waveshape(x, 1.0, 1.0)
        check(f"bass voice fold 1.0 drive 1.0, m {m} amp {amp}", ws, m)
        with OS.oversampling(8):
            assert alias_anmr(ws(), m) > LINE


def test_acid():
    """engine/acid.py: the ladder's tanh sits inside its feedback loop, so the whole voice runs oversampled. A held
    221 Hz note with the resonance high and the filter driven (the oscillator is band-limited, polyBLEP, at bass
    pitches; the aliasing measured here is the ladder's)."""
    import acid
    m = 41
    f = SR * m / N

    def line():
        return acid.acid_line({"reso": 0.9, "cutoff": 1200, "env_mod": 0.0, "drive": 0.6},
                              [dict(t0=0, n=int(1.4 * SR), f=f, vel=0.9)], int(1.5 * SR))
    check("acid", line, m)


def test_techno_rumble():
    """engine/techno.py: the rumble's distortion after the reverb (drive 24 dB on the peak-normalized tail; the
    low-pass at 390 Hz comes after it, so what folds below 390 Hz stays)."""
    import techno
    m = M_MID
    x = np.stack([tone(m, sec=3.0, amp=0.5)] * 2)
    check("techno rumble (defaults)", lambda: techno.rumble(x, {}, 0.5, []), m, skip=1.2)


def test_master_soft_clip():
    """master.py's soft clip before the true-peak limiter (4x with scipy's default filter until 2026-12)."""
    import master as MA
    m = M_TOP                                                     # 6 dB into the clip
    check("master soft clip", lambda: MA.soft_clip(np.stack([tone(m, amp=2.0)] * 2), -0.5, 1.0), m)


def test_master_translation_shaper():
    """master.py's bass harmonics: a tanh on the 55-150 Hz band. Its harmonics that could fold are of order 147 and
    more, so it does not alias even without oversampling; the stage runs at 2x and stays under the line."""
    t = np.arange(int(1.2 * SR))
    m = 19                                                        # 102 Hz
    x = np.sin(2 * np.pi * m * t / N)
    y = OS.shape(x, lambda u: np.tanh(4 * u), k=2)
    assert alias_anmr(y, m) <= LINE


if __name__ == "__main__":
    for n_, f_ in list(globals().items()):
        if n_.startswith("test_"):
            f_()
            print("ok", n_)
