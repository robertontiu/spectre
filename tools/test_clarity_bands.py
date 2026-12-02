"""clarity.band_power (the ears' third-octave frames) is bit-identical to the gather-and-square version it replaced
in 2026-12, on float32 and float64 input of several lengths. Run: python3 tools/test_clarity_bands.py (or pytest)"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "engine"))
import clarity as CL  # noqa: E402


def old_band_power(x):
    n = (len(x) - CL.NFFT) // CL.HOP + 1
    if n < 1:
        return np.zeros((len(CL.THIRD), 0), dtype=np.float32)
    idx = np.arange(n)[:, None] * CL.HOP + np.arange(CL.NFFT)[None, :]
    out = np.empty((n, len(CL.THIRD)), dtype=np.float32)
    for s in range(0, n, 256):
        X = np.fft.rfft(x[idx[s:s + 256]] * CL.WIN, axis=1)
        out[s:s + 256] = (np.abs(X) ** 2).astype(np.float32) @ CL.BANDS
    return out.T


def test_band_power_identical():
    rng = np.random.default_rng(5)
    for n in (0, 100, CL.NFFT, CL.NFFT + 1, CL.NFFT + CL.HOP * 300 + 17, 44100 * 20):
        for dt in (np.float32, np.float64):
            x = (rng.standard_normal(n) * 0.2).astype(dt)
            a, b = old_band_power(x), CL.band_power(x)
            assert a.dtype == b.dtype and a.shape == b.shape and np.array_equal(a, b), (n, dt)


if __name__ == "__main__":
    test_band_power_identical()
    print("ok")
