"""Oversampled memoryless nonlinearities: every waveshaper in the engine (tanh drives and saturators, the guitar and
bass amps' clipping stages, wavefolders, soft and hard clippers) runs through `shape`, so the harmonics it makes above
the Nyquist frequency are filtered out instead of folding back as inharmonic tones.

Why: a memoryless nonlinearity widens the spectrum; at the engine rate everything above 22.05 kHz folds back into the
audio band (aliasing). A listener heard it on track 029 ("some frequencies sound broken"); mix.aliasing measured the
clean amp at drive 3.0 at -6.8 dB ANMR, over the -10 dB line that separates audible from inaudible aliasing
(Kahles, Esqueda & Välimäki 2019, JAES 67(6)). Oversampling and antiderivative antialiasing (ADAA) are the standard
remedies, and Kahles et al. 2019 find their combination the cheapest way under the line (Esqueda, Bilbao &
Välimäki 2016 on what aliasing sounds like; Lehtonen, Pekonen & Välimäki 2012 for the noise-to-mask measure).

How:
- Only the memoryless shaper runs fast: `shape(x, fn)` upsamples x by `factor()`, applies fn sample by sample, and
  filters and decimates back. The device's own linear filters (pre-EQ, tone stack, cabinet) stay at the engine rate,
  so its tone does not move (running a whole amp oversampled moved its filters' responses).
- The resampler is a cascade of 2x stages (the classic multistage design: Crochiere & Rabiner 1981, "Multirate
  Digital Signal Processing"), each a linear-phase Kaiser FIR, delay compensated so nothing shifts in time. Every
  stage is flat to 20 kHz and at least 100 dB down wherever its output rate would fold anything onto 0-22.05 kHz:
  the first stage from 22.05 kHz (the engine's Nyquist), the stage between R and 2R from R - 22.05 kHz. Nothing
  folds at the engine rate, not even into 20-22.05 kHz, so a chain of shapers (a drive into a sat) does not
  intermodulate one stage's folded transition band in the next (a stopband from 24.1 kHz let 20-22 kHz aliases
  through: +70 dB ANMR on drive 24 dB into sat 1.0, at any factor). The first stage carries most of the taps (277,
  the sharp 20 to 22.05 kHz cut) and runs by FFT overlap-add; the later ones are short (27, 19, 17 taps) and run
  polyphase (scipy's resample_poly).
- Long signals are processed in blocks with an overlap of the filters' length; a memoryless shaper makes the blocked
  result equal to the whole-signal one, and memory stays bounded at any track length.
- Shapers with a closed-form antiderivative also get first-order antiderivative antialiasing at the fast rate (`F1`,
  ADAA1: Parker, Zavalishin & Le Bivic 2016, DAFx; Bilbao, Esqueda, Parker & Välimäki 2017, IEEE SPL): the hard clip,
  the amps' and the drive's high-gain tanh, the folders, the soft clippers, every tanh_norm. Oversampling alone left
  them over the line on high, hot tones (the guitar amp's first stage at drive 1.0 on a full-scale 3 kHz sine: +80 dB
  at 8x and at 16x; the hard clip at 24 dB on 3.5 kHz: +68 at 8x and 16x); with ADAA1 they are under it.
- The factor (FACTOR) was chosen by measurement (docs/MANUAL.md "Oversampled distortion"): the lowest factor at
  which every engine shaper stays under the -10 dB ANMR line on high sines (1.3-6.5 kHz, half and full scale) and
  in chains (tools/test_oversample.py). `oversampling(k)` overrides it inside a `with` block (mix.aliasing uses it
  for its reference run; `oversampling(1)` gives the old, aliasing behaviour for A/B tests).
"""
from contextlib import contextmanager
from functools import lru_cache

import numpy as np
from scipy import signal

SR = 44100
FACTOR = 8              # measured: see the module docstring and docs/MANUAL.md "Oversampled distortion"
PASS_HZ = 20000.0       # top of hearing: flat up to here
ATTEN_DB = 100.0        # stopband attenuation of every resampling stage
BLOCK = 1 << 16         # base-rate samples per block
_OVR = []


def _pow2(k):
    """k rounded up to a power of two (the cascade goes up in 2x stages)."""
    k = max(1, int(k))
    return 1 << (k - 1).bit_length()


def factor():
    """The oversampling factor in force (FACTOR, or the innermost `oversampling` override)."""
    return _OVR[-1] if _OVR else FACTOR


@contextmanager
def oversampling(k):
    """Run every engine shaper at factor k (rounded up to a power of two) inside the block (k=1: no oversampling)."""
    _OVR.append(_pow2(k))
    try:
        yield
    finally:
        _OVR.pop()


@lru_cache(maxsize=None)
def stage_kernel(i, even=False):
    """The linear-phase low-pass FIR of the stage between SR 2^i and SR 2^(i+1), at the higher rate: flat to PASS_HZ,
    ATTEN_DB down from SR 2^i - SR/2 (what would fold onto 0 - SR/2 at the lower rate). Odd length (a whole-sample
    delay, removed exactly); `even`: one tap longer, a delay of a whole sample and a half, which `down` uses to take
    back ADAA1's half-sample delay."""
    fs = SR * 2 ** (i + 1)
    stop = SR * 2 ** i - SR / 2
    n, beta = signal.kaiserord(ATTEN_DB, (stop - PASS_HZ) / (fs / 2))
    n += 1 - n % 2
    return signal.firwin(n + int(even), (PASS_HZ + stop) / 2, window=("kaiser", beta), fs=fs)


def _stages(k):
    return (_pow2(k) - 1).bit_length()


def _fir0(z):
    """The first stage's long filter (z at 2 SR), by FFT overlap-add: the same result as resample_poly's direct
    polyphase filter (to 1e-14) in about 60 % of the time; the short later stages stay direct."""
    h = stage_kernel(0)
    d = len(h) // 2
    return signal.oaconvolve(z, h.reshape((1,) * (z.ndim - 1) + (-1,)), axes=-1)[..., d:d + z.shape[-1]]


def up(x, k):
    """x at k times the engine rate (k a power of two), time on the last axis."""
    if _stages(k) == 0:
        return x
    z = np.zeros(x.shape[:-1] + (2 * x.shape[-1],))
    z[..., ::2] = x
    x = 2 * _fir0(z)
    for i in range(1, _stages(k)):
        x = signal.resample_poly(x, 2, 1, axis=-1, window=stage_kernel(i))
    return x


def _dec_advanced(y, i):
    """y filtered by stage i's even kernel and decimated by 2, half an input sample earlier: full[d + 2j] of the
    convolution, d = len/2, where the even kernel's delay is d - 1/2."""
    h = stage_kernel(i, True)
    n, d = y.shape[-1], len(h) // 2
    if i == 0:
        return signal.oaconvolve(y, h.reshape((1,) * (y.ndim - 1) + (-1,)), axes=-1)[..., d:d + n:2]
    p = d % 2                                            # upfirdn(h, y[p:], 1, 2)[m] = full[2m + p]
    return signal.upfirdn(h, y[..., p:], 1, 2, axis=-1)[..., (d - p) // 2:(d - p) // 2 + (n + 1) // 2]


def down(y, k, delay=0.0):
    """y (at k times the engine rate) filtered and decimated back to the engine rate. delay: fast-rate samples
    (a multiple of 1/2) that the shaper delayed y by (ADAA1: 1/2 per stage), taken back exactly, so a shaped signal
    stays sample-aligned with the input at any factor."""
    st = _stages(k)
    if st == 0:
        return y
    whole, half = int(delay), (delay % 1) >= 0.25
    if whole:
        y = np.concatenate([y[..., whole:], np.repeat(y[..., -1:], whole, axis=-1)], axis=-1)
    for i in reversed(range(st)):
        if half and i == st - 1:
            y = _dec_advanced(y, i)
        elif i == 0:
            y = _fir0(y)[..., ::2]
        else:
            y = signal.resample_poly(y, 1, 2, axis=-1, window=stage_kernel(i))
    return y


def _pad(k):
    """Base-rate samples of overlap each side of a block: the cascade's impulse response, both ways."""
    return sum(len(stage_kernel(i)) // 2 ** i for i in range(_stages(k))) + 8


def _up_ctrl(c, n, k):
    """A control signal of length n at the fast rate (linear interpolation); scalars pass through."""
    if np.ndim(c) == 0 or np.shape(c)[-1] != n:
        return c
    c = np.asarray(c, np.float64)
    t = np.arange(n * k) / k
    return np.interp(t, np.arange(n), c) if c.ndim == 1 else np.stack([np.interp(t, np.arange(n), r) for r in c])


def shape(x, fn, *ctrl, k=None, F1=None, delay=None):
    """fn(x_fast, *ctrl_fast) run at k times the engine rate (default factor()), back at the engine rate.

    F1: fn's antiderivative (F1(u, *ctrl), dF1/du = fn); when given, the fast-rate shaper is ADAA1 (`adaa1`). Its
    two-sample average costs 0.035 dB at 20 kHz at 8x (cos(pi 20k / 352.8k)) and delays by half a fast-rate sample,
    which the decimation takes back (`down`), so the output lines up with the input at every factor (mix.aliasing
    compares factors sample by sample); it is off at k=1.
    delay: fast-rate samples fn delays by, taken back at the decimation (default 1/2 with F1, else 0; a fn that runs
    `adaa1` itself gives 1/2 per stage, bass.py's `waveshape`).
    k: a stage's own factor where the default does not fit it (2 for master.py's band-limited bass harmonics, 16 for
    the guitar amp's 46 dB first stage and the bass voice's folder into drive); an `oversampling` block overrides it.
    x: any shape, time on the last axis. fn must be memoryless (each output sample depends on the same input sample
    and control values only). ctrl: per-sample control arrays with the same last-axis length as x (upsampled by
    linear interpolation) or scalars. Returns x's dtype (float32 for float32 input)."""
    k = factor() if (k is None or _OVR) else _pow2(k)   # an `oversampling` override wins over a stage's own k
    x = np.asarray(x)
    dt = x.dtype if np.issubdtype(x.dtype, np.floating) else np.float32
    if k <= 1:
        return np.asarray(fn(x.astype(np.float64), *ctrl)).astype(dt)
    n = x.shape[-1]
    if n == 0:
        return x.astype(dt)
    pad = _pad(k)
    delay = (0.5 if F1 is not None else 0.0) if delay is None else float(delay)
    out = np.empty(x.shape, np.float64)
    for s in range(0, n, BLOCK):
        e = min(n, s + BLOCK)
        a, b = max(0, s - pad), min(n, e + pad)
        seg = x[..., a:b].astype(np.float64)
        uc = [_up_ctrl(c[..., a:b] if np.ndim(c) and np.shape(c)[-1] == n else c, b - a, k) for c in ctrl]
        u = up(seg, k)
        y = fn(u, *uc) if F1 is None else adaa1(u, fn, F1, uc)
        y = down(y, k, delay)
        out[..., s:e] = y[..., s - a:s - a + (e - s)]
    return out.astype(dt)


def adaa1(u, fn, F1, ctrl=(), eps=1e-6):
    """First-order antiderivative antialiasing of fn along the last axis, at whatever rate u is (call it inside a
    `shape` fn to chain antialiased stages in one oversampled pass): y[n] = (F1(u[n]) - F1(u[n-1])) / (u[n] - u[n-1]),
    fn at the midpoint where the difference is under eps. The first sample repeats itself as its predecessor. With
    per-sample controls both ends of the difference use the current sample's controls, so a control that jumps (a
    drive switched on at a note) never puts two different antiderivatives into one difference. The output is half a
    sample late (pass `delay` to `shape` so it is taken back)."""
    u = np.asarray(u)
    du = np.empty(u.shape, np.result_type(u, np.float64))
    du[..., :1] = 0.0                                    # the first sample is its own predecessor: u[0] - u[0]
    np.subtract(u[..., 1:], u[..., :-1], out=du[..., 1:])
    Fu = F1(u, *ctrl)
    if any(np.ndim(c) for c in ctrl):
        prev = np.concatenate([u[..., :1], u[..., :-1]], axis=-1)
        y = Fu - F1(prev, *ctrl)
    else:
        # the differences in place (no shifted copies): the same subtractions, without the extra arrays
        y = np.empty(Fu.shape, Fu.dtype)
        y[..., :1] = Fu[..., :1] - Fu[..., :1]
        np.subtract(Fu[..., 1:], Fu[..., :-1], out=y[..., 1:])
    small = np.abs(du) < eps
    has_small = small.any()
    if has_small:
        du[small] = 1.0
    if y.shape == du.shape:
        np.divide(y, du, out=y)
    else:
        y = y / du
    if has_small:
        # fn at the midpoint, evaluated only where it is used (silence makes these common): the same values as
        # evaluating it everywhere and selecting, at a fraction of the cost
        prev = np.concatenate([u[..., :1], u[..., :-1]], axis=-1)
        cs = [np.broadcast_to(c, u.shape) if np.ndim(c) else c for c in ctrl]
        if y.shape == u.shape and all(np.ndim(c) == 0 or c.shape == u.shape for c in cs):
            y[small] = fn(0.5 * (u[small] + prev[small]), *[c[small] if np.ndim(c) else c for c in cs])
        else:
            y = np.where(small, fn(0.5 * (u + prev), *ctrl), y)
    return y


def lncosh(v):
    """log(cosh(v)) without overflow: the antiderivative of tanh."""
    return np.logaddexp(v, -v) - np.log(2.0)


def tanh_norm(x, k):
    """tanh(k x) / tanh(k) with the engine's oversampling and ADAA1 (the engine's usual normalized soft clipper)."""
    k = float(k)
    t = np.tanh(k)
    return shape(x, lambda u: np.tanh(u * k) / t, F1=lambda u: lncosh(u * k) / (k * t))


def tanh_gain(x, g, bias=0.0, k=None):
    """tanh(g x + bias) - tanh(bias), oversampled with ADAA1 (the amps' and the drive's high-gain stage)."""
    g, bias, tb = float(g), float(bias), float(np.tanh(bias))
    return shape(x, lambda u: np.tanh(g * u + bias) - tb, F1=lambda u: lncosh(g * u + bias) / g - tb * u, k=k)


def knee_clip(x, thr, c):
    """Soft-knee clipper: linear up to thr, then a tanh knee into the ceiling c; oversampled with ADAA1 (mixbus
    `clip`, the master's soft clip)."""
    thr, c = float(thr), float(c)
    w = max(c - thr, 1e-9)

    # each curve is evaluated only where it applies (most samples sit under the knee): the same values as computing
    # both branches everywhere and selecting, in a fraction of the time
    def f(u):
        a = np.abs(u)
        y = np.array(u, np.float64)
        m = a > thr
        if m.any():
            am = a[m]
            y[m] = np.sign(u[m]) * (thr + w * np.tanh((am - thr) / w))
        return y

    def F1(u):  # f's antiderivative (even, continuous at thr)
        a = np.abs(u)
        y = 0.5 * u * u
        m = a > thr
        if m.any():
            am = a[m]
            y[m] = 0.5 * thr * thr + thr * (am - thr) + w * w * lncosh((am - thr) / w)
        return y
    return shape(x, f, F1=F1)
