#!/usr/bin/env python3
"""A sung (or spoken) Romanian reference take -> phoneme timing and pronunciation for a `singer` svs voice.

Forced alignment of Romanian audio to its lyrics at phoneme level, mapped onto the project's notes, written as a file
that a voice part reads with `"phon_ref": "<path>"` (engine/svs.py), and a consonant/vowel report that compares the
reference with what our voice renders, so a pronunciation fix is measured instead of guessed.

THE ALIGNER (why this one). A Romanian wav2vec2 CTC model, `anton-l/wav2vec2-large-xlsr-53-romanian` (XLSR-53
fine-tuned on Common Voice Romanian, Apache-2.0) in its ONNX export (`w2v2-ro` in engine/third_party.json, 1.26 GB),
run with onnxruntime on the CPU: no GPU, no torch, nothing the engine does not already need (onnxruntime runs the
DiffSinger banks). About 8x faster than real time on 4 cores, 1.7 GB of memory. Its output alphabet is Romanian
letters, and Romanian spelling is close to phonemic, so the letters are mapped onto engine/lang_ro.py's phonemes
(the same g2p and overrides the voice sings with) by a small letter-phoneme alignment (x -> kx s, ch -> ky, the
silent e of "cea"). The alignment is a Viterbi pass over the model's letter posteriors with the CTC blank removed
(each letter holds its frames until the next one takes over, so held vowels get their length instead of a CTC spike),
optional silences between syllables (posterior of blank/word-gap times a frame-energy voice-activity term), and the
posteriors interpolated to a 10 ms grid. Rejected: the Montreal Forced Aligner's Romanian model (romanian_mfa) needs
Kaldi through conda (kalpy/_kalpy are conda-forge only), which this pip-only setup has neither of; its HMM-GMM
boundaries would not be peaky, but the blank-free Viterbi removes the CTC peakiness here too, and the round trip
below measures what is left. torchaudio's CTC forced_align needs torch (about 2 GB) and is deprecated; the numpy
Viterbi here does the same job. Measured, not assumed: `selftest` aligns a hanami-male-ro render of two lines of
track 021 against the phoneme times the engine itself logged (SPECTRE_SVS_PHONES). 2026-11-29, 37 phonemes: the
offset found 17 ms late (1.387 s for 1.370 s); phoneme starts median |error| 21 ms (vowel onsets 10 ms, consonants and
glides 28 ms), 90th percentile 72 ms; lengths median |error| 37 ms. The hook itself is exact (the engine's own lengths
as phon_ref reproduce its timing to 0.0 ms), so the round trip (a render with the aligned file as phon_ref against
the first render: starts median 9 ms, 90th percentile 74 ms, max 108 ms) is all aligner error. Where it misses: a
coda r or glide (rx, I1, y after a vowel) starts 40-90 ms early (the vowel's r-coloured tail is read as r), the
closure of ț is given to the vowel before it (ț 30-40 ms for 110), and a z after a rest starts late. Other misses: the
model was trained on read speech, not singing, so a human take with long held vowels or a guide track bleeding in
will align less surely than the test; formants of a sung vowel high in the voice are biased by the harmonics (LPC),
and a short vowel's F1/F2 are unreliable (an o of 130 ms read F2 1800 on the LibriVox test), so read them with care.

PERSONAL DATA. An owner's take is for analysis only: never in git, the bucket or a track. Keep it under
~/.cache/spectre/ or the session folder and delete it when done. This tool prints and writes only timings and
measurements (no audio, no transcript, no file name: the output names the take by a short hash).

Usage (run tools/remix/waitfree.sh whisper first: the model is a heavy job; `report` and `selftest` also render:
waitfree.sh render):
  python3 tools/vocal_ref.py map TAKE.wav --project sessions/021-sculati/project.json --out sessions/021-sculati/phon_ref.json
        [--track voice] [--sections c1,c2] [--offset S] [--band S] [--start S --end S] [--window A:B]
      align the take to the voice part's lyrics (all its sections in arrangement order, or --sections), find where
      the song's 0:00 sits in the take (--offset to give it), and write per note: the phonemes and their reference
      lengths (`dur_ms`, for `phon_ref`), the vowel-onset offset against the engine's note and the written grid,
      consonant lengths and levels against the vowel, the flow (vowel-to-vowel and glide transitions: where they
      fall against the note onset, F2 transition time) and per-phoneme measurements for the report.
      --window A:B (song seconds) maps only the syllables sung there: a take of one line (per-line takes).
  python3 tools/vocal_ref.py spread LINE1.json LINE2.json ... --project P --out phon_ref.json
      per-line maps -> one phon_ref file: each line's entries copied onto every repeat of the same syllables
      (refrains, a repeated closing line), with that place's note indices; a later map wins on overlap.
  python3 tools/vocal_ref.py report sessions/021-sculati/phon_ref.json [--project P] [--ours VOICE.wav] [--out R.json]
      render our voice for the same notes (dry, through the phrase cache; or --ours, a dry voice render starting at
      the song's 0:00), align it the same way and compare r, ș, ț, z, j, s and ă, î, e, o with the reference:
      lengths, level against the vowel, frication band level, centroid and peak, r closures and depth, F1/F2.
  python3 tools/vocal_ref.py text AUDIO --text "Romanian words ..." [--start S --end S]
      align any Romanian speech or singing to a text (no project); prints the phoneme table and the class summary.
  python3 tools/vocal_ref.py selftest [--keep DIR]
      the round trip without a human take: render two lines of track 021 with hanami-male-ro, align the render
      (with 1.37 s of noise in front, so the offset is found too) against the engine's own phoneme times, render it
      again with that file as `phon_ref` and compare the timing with the first render.

Then put on the voice part's `inst`: "phon_ref": "sessions/021-sculati/phon_ref.json" (and optionally
"phon_ref_fit": "nucleus", "phon_ref_onset": 0.5); docs/MANUAL.md "Voices".
"""
import argparse
import hashlib
import json
import os
import subprocess
import sys
import tempfile

import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "engine"))

SR = 44100        # measurement rate (the engine's)
MSR = 16000       # the model's rate
HOP = 10.0        # ms: the alignment grid (the model's 20 ms frames interpolated)
F0_MS = 7.5       # ms: where frame 0 of the 10 ms grid starts (wav2vec2 frame k is centred at 20k + 12.5 ms)
NEG = -1e30
VOWEL_LETTERS = set("aăâeiîouy")
MIN_FR_CONS, MIN_FR_VOWEL = 3, 2  # minimum letter lengths in 10 ms frames (hand-tuned: no consonant under 30 ms)
SIL_PENALTY = 0.0  # added to a silence state's emission (log); 0 = as the model and the energy say


# ------------------------------------------------------------------------------------------------ the model
def model_dir():
    d = json.load(open(os.path.join(ROOT, "engine", "third_party.json"), encoding="utf-8"))
    r = next(x for x in d["resources"] if x["id"] == "w2v2-ro")
    hf = os.path.expanduser(os.environ.get("HF_HOME", "~/.cache/spectre/svs/hf"))
    snap = os.path.join(hf, r["path"], "snapshots", r["revision"])
    if not os.path.exists(os.path.join(snap, r["files"][-1]["name"])):
        sys.exit(f"vocal_ref: the Romanian CTC model is not installed: python3 tools/engine_assets.py install w2v2-ro")
    return snap


class Aligner:
    """Letter posteriors of the Romanian wav2vec2 CTC model, on a 10 ms grid."""

    def __init__(self, threads=4):
        import onnxruntime as ort
        snap = model_dir()
        self.vocab = json.load(open(os.path.join(snap, "vocab.json"), encoding="utf-8"))
        so = ort.SessionOptions()
        so.intra_op_num_threads = threads
        self.s = ort.InferenceSession(os.path.join(snap, "onnx", "model.onnx"), so, providers=["CPUExecutionProvider"])
        self.blank = self.vocab["[PAD]"]
        self.gap = self.vocab["|"]
        # a letter may be written two ways in the training text (cedilla and comma below)
        alt = {"ș": ["ș", "ş"], "ț": ["ț", "ţ"], "ş": ["ș", "ş"], "ţ": ["ț", "ţ"]}
        self.cls = {ch: [self.vocab[c] for c in alt.get(ch, [ch]) if c in self.vocab] for ch in self.vocab
                    if len(ch) == 1 and ch != "|"}
        for ch in "șțşţ":
            self.cls[ch] = [self.vocab[c] for c in alt[ch] if c in self.vocab]

    def logits(self, x, chunk_s=20.0, over_s=2.0):
        """x: mono float32 at 16 kHz -> log posteriors (frames of 20 ms, 40 classes); long audio in overlapping
        chunks (the model's attention is quadratic in length)."""
        step, L, ov = 320, int(chunk_s * MSR), int(over_s * MSR)
        nf = max(1, (len(x) - 400) // step + 1)
        out = np.zeros((nf, len(self.vocab)), np.float32)
        s0 = 0
        name = self.s.get_inputs()[0].name
        while True:
            seg = x[s0:s0 + L]
            if len(seg) < 400:
                break
            seg = (seg - seg.mean()) / (seg.std() + 1e-7)
            lg = self.s.run(None, {name: seg[None].astype(np.float32)})[0][0]
            f0 = s0 // step
            a = 0 if s0 == 0 else ov // step
            b = len(lg) if s0 + L >= len(x) else len(lg) - ov // step
            out[f0 + a:f0 + b] = lg[a:b][:max(0, nf - f0 - a)]
            if s0 + L >= len(x):
                break
            s0 += L - 2 * ov
        m = out.max(1, keepdims=True)
        return out - m - np.log(np.exp(out - m).sum(1, keepdims=True))

    def emissions(self, x):
        """10 ms grid: log posteriors interpolated between the 20 ms frames."""
        lp = self.logits(x)
        up = np.empty((2 * len(lp) - 1, lp.shape[1]), np.float32)
        up[0::2] = lp
        up[1::2] = 0.5 * (lp[:-1] + lp[1:])
        return up


def activity(x, n):
    """Voice activity per 10 ms frame (0-1) from the 100-5000 Hz band energy, relative to the take's own floor and
    level (so a quiet phone take and a loud render read the same)."""
    from scipy.signal import butter, sosfilt
    y = sosfilt(butter(4, [100, 5000], "bandpass", fs=MSR, output="sos"), x.astype(np.float64))
    w = int(0.025 * MSR)
    c = np.cumsum(np.concatenate([[0], y ** 2]))
    centers = (F0_MS + HOP / 2 + HOP * np.arange(n)) / 1000 * MSR
    a = np.clip((centers - w / 2).astype(int), 0, len(y))
    b = np.clip((centers + w / 2).astype(int), 0, len(y))
    e = 10 * np.log10((c[b] - c[a]) / np.maximum(b - a, 1) + 1e-12)
    hi = np.percentile(e, 97)
    lo = max(np.percentile(e, 10), hi - 50.0)  # a digital-silence floor (a dry render) would put the threshold too low
    th = lo + 0.3 * (hi - lo)
    return np.clip(1 / (1 + np.exp(-(e - th) / 2.5)), 0.02, 0.98)


# ------------------------------------------------------------------------------------------------ letters and phonemes
def norm_letters(s):
    s = s.lower().replace("ş", "ș").replace("ţ", "ț")
    return [c for c in s if c.isalpha()]


def compat_table(over=None):
    """letter -> the phonemes engine/lang_ro.py may sing for it (with a voice's overrides)."""
    import lang_ro
    t = {}
    for k, v in lang_ro._V.items():
        t.setdefault(k, set()).add(v)
    for k, v in lang_ro._C.items():
        t.setdefault(k, set()).update(v)
    extra = {"c": {"kx", "ch", "ky"}, "g": {"g", "jh", "gy"}, "h": {"hh", "x"}, "n": {"n", "ng"}, "e": {"y"},
             "i": {"y", "I1"}, "o": {"w"}, "u": {"w", "U1"}, "r": {"rx", "rr"}, "x": {"kx", "s"}}
    for k, v in extra.items():
        t.setdefault(k, set()).update(v)
    for k, v in (over or {}).items():
        key = "r" if k == "r-" else k
        t.setdefault(key, set()).update([v] if isinstance(v, str) else v)
    t["ș"] = t.get("ș", set()) | t.get("ş", set())
    t["ț"] = t.get("ț", set()) | t.get("ţ", set())
    return t


def letter_map(letters, phs, compat):
    """Monotonic letter-phoneme alignment: for each phoneme, the indices of the letters it comes from; a letter may
    be silent (h of ch, e of cea) and one letter may give two phonemes (x -> kx s, e -> y e)."""
    n, m = len(letters), len(phs)
    INF = 1e9
    D = np.full((n + 1, m + 1), INF)
    B = np.zeros((n + 1, m + 1), int)
    D[0, 0] = 0
    for i in range(n + 1):
        for j in range(m + 1):
            if D[i, j] >= INF:
                continue
            if i < n and j < m and phs[j] in compat.get(letters[i], ()):   # letter i gives phoneme j
                if D[i, j] < D[i + 1, j + 1]:
                    D[i + 1, j + 1], B[i + 1, j + 1] = D[i, j], 1
            if i < n:                                                     # letter i is silent
                c = D[i, j] + (0.5 if letters[i] in "hei" else 1.5)
                if c < D[i + 1, j]:
                    D[i + 1, j], B[i + 1, j] = c, 2
            if j < m and i > 0 and phs[j] in compat.get(letters[i - 1], ()):  # letter i-1 gives a second phoneme
                c = D[i, j] + 1.0
                if c < D[i, j + 1]:
                    D[i, j + 1], B[i, j + 1] = c, 3
            if j < m:                                                     # an unmatched phoneme (last resort)
                c = D[i, j] + 5.0
                if c < D[i, j + 1]:
                    D[i, j + 1], B[i, j + 1] = c, 4
    own = [[] for _ in phs]
    silent = []
    i, j = n, m
    while i or j:
        b = B[i, j]
        if b == 1:
            own[j - 1].append(i - 1); i -= 1; j -= 1
        elif b == 2:
            silent.append(i - 1); i -= 1
        elif b == 3:
            own[j - 1].append(i - 1); j -= 1
        else:
            j -= 1
    for li in sorted(silent):  # a silent letter's frames go to the phoneme before it (ch+e of "cea"), else after
        prev = [q for q in range(m) if own[q] and max(own[q]) < li]
        nxt = [q for q in range(m) if own[q] and min(own[q]) > li]
        q = prev[-1] if prev else (nxt[0] if nxt else None)
        if q is not None:
            own[q].append(li)
    return [sorted(set(o)) for o in own]


# ------------------------------------------------------------------------------------------------ the Viterbi pass
def viterbi(lp, act, units, cls, blank, gap, band=None):
    """lp: (T, C) log posteriors; act: (T,) voice activity; units: [letters per unit (syllable or word)].
    States: an optional silence before each unit and at the end, then the unit's letters, each at least one frame.
    Letters score their posterior with the blank removed; silences the blank/word-gap posterior; both weighted by
    voice activity. band: per unit (lo, hi) frames it may occupy, or None. Returns per unit, per letter (a, b)
    frames (b exclusive)."""
    T = len(lp)
    nb = lp.copy()
    nb[:, [blank, gap]] = NEG
    m = nb.max(1, keepdims=True)
    nb = nb - m - np.log(np.exp(nb - m).sum(1, keepdims=True))
    la, l1a = np.log(act), np.log(1 - act)
    sil = np.logaddexp(lp[:, blank], lp[:, gap]) + l1a + SIL_PENALTY
    states, owner, stay = [], [], []
    for u, letters in enumerate(units):
        states.append(None); owner.append((u, -1)); stay.append(True)
        for q, ch in enumerate(letters):
            m = MIN_FR_VOWEL if ch in VOWEL_LETTERS else MIN_FR_CONS  # a minimum length: m chained states
            for r in range(m):
                states.append(cls.get(ch) or [blank]); owner.append((u, q)); stay.append(r == m - 1)
    states.append(None); owner.append((len(units), -1)); stay.append(True)
    stay = np.array(stay)
    S = len(states)
    E = np.empty((T, S), np.float32)
    for s, c in enumerate(states):
        if c is None:
            E[:, s] = sil
        else:
            col = nb[:, c[0]] if len(c) == 1 else np.logaddexp.reduce(nb[:, c], axis=1)
            E[:, s] = col + la
            if band is not None and band[owner[s][0]] is not None:
                lo, hi = band[owner[s][0]]
                E[:max(0, lo), s] = NEG
                E[min(T, hi):, s] = NEG
    is_sil = np.array([c is None for c in states])
    skip_ok = np.zeros(S, bool)
    skip_ok[2:] = is_sil[1:-1]
    dp = np.full(S, NEG)
    dp[0] = E[0, 0]
    dp[1] = E[0, 1]
    bp = np.zeros((T, S), np.int8)
    for t in range(1, T):
        c1 = np.concatenate([[NEG], dp[:-1]])
        c2 = np.concatenate([[NEG, NEG], dp[:-2]])
        c2[~skip_ok] = NEG
        st = np.stack([np.where(stay, dp, NEG), c1, c2])
        k = st.argmax(0)
        dp = st[k, np.arange(S)] + E[t]
        bp[t] = k
    s = S - 1 if dp[S - 1] >= dp[S - 2] else S - 2
    path = np.empty(T, int)
    for t in range(T - 1, -1, -1):
        path[t] = s
        s = int(s) - int(bp[t, s])
    out = [[None] * len(x) for x in units]
    for t, s in enumerate(path):
        u, q = owner[s]
        if q >= 0:
            out[u][q] = (t, t + 1) if out[u][q] is None else (out[u][q][0], t + 1)
    return out


def fr2ms(f):
    return F0_MS + HOP * f


def ms2fr(ms):
    return int(round((ms - F0_MS) / HOP))


def unit_phones(spans, lmap, phs):
    """Letter spans (frames) of a unit -> (start, end) ms of each of its phonemes. A letter that gives two phonemes
    is split: a glide before its vowel (initial e = [je]) gets 35%, x's kx and s half each (hand-tuned)."""
    out = []
    for q, own in enumerate(lmap):
        fr = [spans[i] for i in own if i < len(spans) and spans[i]]
        if not fr:
            out.append(None)
            continue
        out.append([fr2ms(min(a for a, _ in fr)), fr2ms(max(b for _, b in fr))])
    for q in range(len(phs) - 1):  # two phonemes on the same letters: split the span
        if out[q] and out[q + 1] and out[q] == out[q + 1]:
            a, b = out[q]
            c = a + (b - a) * (0.35 if phs[q] in ("y", "w") else 0.5)
            out[q], out[q + 1] = [a, c], [c, b]
    for q in range(len(out)):  # a phoneme without frames (no letter matched): zero length at its neighbour
        if out[q] is None:
            t = next((out[r][0] for r in range(q + 1, len(out)) if out[r]), None)
            if t is None:
                t = next((out[r][1] for r in range(q - 1, -1, -1) if out[r]), 0.0)
            out[q] = [t, t]
    return out


# ------------------------------------------------------------------------------------------------ audio
def load_audio(path, sr, start=None, end=None):
    cmd = ["ffmpeg", "-nostdin", "-loglevel", "error"]
    if start:
        cmd += ["-ss", str(start)]
    if end:
        cmd += ["-to", str(end)] if not start else ["-t", str(end - start)]
    cmd += ["-i", path, "-ac", "1", "-ar", str(sr), "-f", "f32le", "-"]
    raw = subprocess.run(cmd, check=True, capture_output=True).stdout
    return np.frombuffer(raw, np.float32).copy()


def source_rate(path):
    try:
        r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "a:0", "-show_entries", "stream=sample_rate",
                            "-of", "csv=p=0", path], capture_output=True, text=True, check=True)
        return int(r.stdout.strip().split()[0])
    except Exception:
        return SR


def short_hash(path):
    h = hashlib.sha1()
    with open(path, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()[:12]


# ------------------------------------------------------------------------------------------------ measurements
def _seg(y, a_ms, b_ms):
    a, b = max(0, int(a_ms / 1000 * SR)), min(len(y), int(b_ms / 1000 * SR))
    return y[a:b] if b > a else y[:0]


def _rms_db(x):
    return float(10 * np.log10(np.mean(x.astype(np.float64) ** 2) + 1e-12)) if len(x) else None


def _band(x, lo, hi):
    from scipy.signal import butter, sosfiltfilt
    if len(x) < 64:
        return x
    if lo <= 0:
        return sosfiltfilt(butter(4, hi, "lowpass", fs=SR, output="sos"), x.astype(np.float64))
    return sosfiltfilt(butter(4, [lo, hi], "bandpass", fs=SR, output="sos"), x.astype(np.float64))


def spectrum_shape(x, lo=1000.0, hi=11000.0):
    """Centroid and peak (Hz) of a segment's power spectrum between lo and hi."""
    if len(x) < 256:
        return None, None
    from scipy.signal import welch
    f, p = welch(x.astype(np.float64), SR, nperseg=min(1024, len(x)))
    k = (f >= lo) & (f <= hi)
    if not k.any() or p[k].sum() <= 0:
        return None, None
    ps = np.convolve(p[k], np.ones(3) / 3, mode="same")
    return float((f[k] * p[k]).sum() / p[k].sum()), float(f[k][ps.argmax()])


def formants(x, sr_in=SR):
    """F1, F2 (Hz) of a vowel segment: LPC (autocorrelation, order 12 at 11025 Hz) on 30 ms Hamming frames every
    10 ms over the segment, the roots with a bandwidth under 400 Hz, medians."""
    from scipy.signal import resample_poly
    from scipy.linalg import solve_toeplitz
    if len(x) < int(0.04 * sr_in):
        return None, None
    y = resample_poly(x.astype(np.float64), 1, 4)  # 44100 -> 11025
    fs = sr_in / 4
    y = np.append(y[0], y[1:] - 0.63 * y[:-1])
    w, h = int(0.03 * fs), int(0.01 * fs)
    F1, F2 = [], []
    for a in range(0, len(y) - w, h):
        fr = y[a:a + w] * np.hamming(w)
        r = np.correlate(fr, fr, "full")[w - 1:w + 13]
        if r[0] <= 0:
            continue
        try:
            c = solve_toeplitz(r[:12], -r[1:13])
        except Exception:
            continue
        roots = np.roots(np.concatenate([[1], c]))
        roots = roots[np.imag(roots) > 0]
        fq = np.angle(roots) * fs / (2 * np.pi)
        bw = -np.log(np.abs(roots)) * fs / np.pi
        fq = np.sort(fq[(bw < 400) & (fq > 180)])
        f1 = fq[(fq < 1100)]
        if len(f1):
            F1.append(f1[0])
            f2 = fq[(fq > max(f1[0] + 200, 650)) & (fq < 3200)]
            if len(f2):
                F2.append(f2[0])
    return (float(np.median(F1)) if F1 else None), (float(np.median(F2)) if F2 else None)


def f2_track(y, a_ms, b_ms):
    """F2 every 5 ms between a_ms and b_ms (30 ms frames): [(ms, F2)]."""
    out = []
    for t in np.arange(a_ms, b_ms, 5.0):
        f1, f2 = formants(_seg(y, t - 20, t + 20))
        if f2:
            out.append((float(t), f2))
    return out


def r_closures(y, a_ms, b_ms):
    """r as in docs/voice/languages/ro.md "r": the 100-4000 Hz envelope in 6 ms windows; depth = the deepest dip
    inside the r under the lower of the two neighbouring peaks (30 ms each side), closures = dips of at least 4 dB."""
    x = _band(_seg(y, a_ms - 30, b_ms + 30), 100, 4000)
    w = int(0.006 * SR)
    if len(x) < 4 * w:
        return None, None
    n = len(x) // w
    env = 10 * np.log10(np.mean(x[:n * w].reshape(n, w) ** 2, 1) + 1e-12)
    k = max(1, int(30 / 6))
    pre, mid, post = env[:k], env[k:max(k + 1, n - k)], env[max(k + 1, n - k):]
    if not len(mid) or not len(pre) or not len(post):
        return None, None
    ref = min(pre.max(), post.max())
    depth = float(ref - mid.min())
    dips = 0
    for i in range(1, len(mid) - 1):
        if mid[i] < mid[i - 1] and mid[i] <= mid[i + 1] and ref - mid[i] >= 4:
            dips += 1
    return round(depth, 1), dips


LETTER_CLASS = {"s": "s", "ș": "ș", "ş": "ș", "ț": "ț", "ţ": "ț", "z": "z", "j": "j", "r": "r", "ă": "ă", "î": "î",
                "â": "î", "e": "e", "o": "o"}
VOWEL_CLASSES = ("ă", "î", "e", "o")


def measure(y, phones, types, hi_hz):
    """Per-phoneme measurements, in place. phones: dicts with ph, cls, a, b (ms in y's time), k (syllable)."""
    vow = {}
    for p in phones:
        if types.get(p["ph"]) == "vowel" and p["b"] - p["a"] > 20:
            vow.setdefault(p["k"], p)
    for p in phones:
        p["dur_ms"] = round(p["b"] - p["a"], 1)
        x = _seg(y, p["a"], p["b"])
        v = vow.get(p["k"]) or min(vow.values(), key=lambda q: abs(q["a"] - p["a"]), default=None)
        vdb = _rms_db(_seg(y, v["a"], v["b"])) if v else None
        cls = p.get("cls")
        if cls in ("s", "ș", "ț", "z", "j", "r") and len(x) > 64:
            lv = _rms_db(x)
            p["level_db"] = round(lv - vdb, 1) if (lv is not None and vdb is not None) else None
            hf = _rms_db(_band(x, 2000, hi_hz))
            p["hf_db"] = round(hf - vdb, 1) if (hf is not None and vdb is not None) else None
            c, pk = spectrum_shape(x, 1000, hi_hz)
            p["centroid_hz"], p["peak_hz"] = (round(c) if c else None), (round(pk) if pk else None)
            if cls == "r":
                p["r_depth_db"], p["r_closures"] = r_closures(y, p["a"], p["b"])
        if cls in VOWEL_CLASSES and types.get(p["ph"]) == "vowel":
            mid = (p["a"] + 0.2 * (p["b"] - p["a"]), p["b"] - 0.2 * (p["b"] - p["a"]))
            f1, f2 = formants(_seg(y, *mid))
            p["F1"], p["F2"] = (round(f1) if f1 else None), (round(f2) if f2 else None)
    return phones


# ------------------------------------------------------------------------------------------------ the project's line
def bank_types(bank="hanami"):
    import svs
    import yaml
    info = svs.voices()["banks"][bank]
    path = os.path.join(svs.SVS_DIR, info.get("dir", bank), "bank", "dsdur", "dsdict.yaml")
    return {s["symbol"]: s["type"] for s in yaml.safe_load(open(path, encoding="utf-8"))["symbols"]}


def note_groups(phs, types):
    """engine/svs.py Bank.note_groups: the index where the note's onset falls in a syllable."""
    isv = [x in ("SP", "AP") or types.get(x) == "vowel" for x in phs]
    for i in range(len(phs)):
        if isv[i]:
            return i - 1 if (i >= 2 and types.get(phs[i - 1]) in ("semivowel", "liquid") and not isv[i - 2]) else i
    return 0


def line(project, track=None, sections=None):
    """The voice part as the engine sings it: its notes (engine time, and the written straight grid), syllables with
    the phonemes svs.take gives them (same g2p, overrides and phrase context)."""
    import copy
    import studio
    import svs
    import singer
    from hand import Hand, midi_to_hz
    P0 = json.load(open(project, encoding="utf-8"))
    P = studio._voice_defaults(studio._prepare(studio._rumble_setup(studio._bank_prepare(studio._presets(P0)))))
    if track is None:
        track = next(k for k, tr in P["tracks"].items() if (tr.get("inst") or {}).get("type") == "singer")
    p = dict(P["tracks"][track]["inst"])

    def sched(Px):
        hand = Hand(Px["bpm"], Px.get("swing", 0.5), Px.get("seed", 1))
        ev, _, secs, total = studio.schedule(Px, hand)
        return sorted(ev[track], key=lambda e: e["t"]), secs, total
    evs, secs, total = sched(P)
    Pg = copy.deepcopy(P)
    for k in ("swing8", "push_ms", "humanize"):
        Pg["tracks"][track].pop(k, None)
    Pg["swing"] = 0.5
    gevs, _, _ = sched(Pg)
    if len(gevs) != len(evs):
        gevs = evs
    notes = [dict(t0=max(0, int(e["t"] * SR)), n=int(e["dur"] * SR), f=midi_to_hz(e["midi"] + p.get("transpose", 0)),
                  vel=e["vel"], glide=e.get("glide", False), **({"syl": e["syl"]} if "syl" in e else {})) for e in evs]
    grid = [e["t"] * 1000 for e in gevs]
    sec_of = []
    for nt in notes:
        t = nt["t0"] / SR
        sec_of.append(next((S["name"] for S in secs if S["start"] - 1e-6 <= t < S["end"]), secs[-1]["name"]))
    v, banks = svs.voice_spec(p)
    lang = str(p.get("lang") or v.get("lang") or "en")
    if lang != "ro":
        sys.exit(f"vocal_ref: track {track!r} sings {lang!r}; this tool aligns Romanian only")
    ro_vowels = p.get("ro_vowels", v.get("ro_vowels"))
    ro_cons = p.get("ro_consonants", v.get("ro_consonants"))
    if ro_cons:
        ro_vowels = dict(ro_vowels or {}, **ro_cons)
    if "lyrics" in p and not p.get("_lyrics"):
        p["_lyrics"] = singer.parse_lyrics(p["lyrics"])
    types = bank_types(v["bank"])
    groups = svs._groups(p, notes)
    sylls = []
    for pi, ph in enumerate(svs._phrases(notes, groups)):
        phs, done, prev = [], {}, None
        for wi, ((word, si, n), idx) in enumerate(ph):
            if wi > 0 and si == 0:
                prev = phs[-1][-1] if phs and phs[-1] else prev
            kk = (word, n, prev)
            if kk not in done:
                done[kk] = (svs.Bank.syllables(None, word, n, "ro", prev, ro_vowels) if ro_vowels
                            else svs.Bank.syllables(None, word, n, "ro", prev))
            phs.append(done[kk][si])
            parts = [x for x in word.lower().strip(",.!?;:'\"()«»„”").split("-") if x]
            sylls.append(dict(i=idx[0], notes=list(idx), word=word, si=si, text=parts[si] if si < len(parts) else word,
                              ph=list(phs[-1]), phrase=pi, section=sec_of[idx[0]],
                              engine_ms=notes[idx[0]]["t0"] / SR * 1000, grid_ms=grid[idx[0]],
                              end_ms=(notes[idx[-1]]["t0"] + notes[idx[-1]]["n"]) / SR * 1000))
    for a, b in zip(sylls, sylls[1:]):  # the span to the next syllable's onset in the same phrase (legato)
        a["span_ms"] = (b["engine_ms"] if b["phrase"] == a["phrase"] else a["end_ms"]) - a["engine_ms"]
    if sylls:
        sylls[-1]["span_ms"] = sylls[-1]["end_ms"] - sylls[-1]["engine_ms"]
    if sections:
        keep = set(sections)
        sylls = [s for s in sylls if s["section"] in keep]
    return dict(P=P, track=track, p=p, notes=notes, sylls=sylls, types=types, ro_over=ro_vowels, total=total,
                voice=v["id"])


# ------------------------------------------------------------------------------------------------ alignment of a line
def align_line(al, x16, sylls, types, ro_over, offset=None, band_s=0.6):
    """Align audio (16 kHz) to a line's syllables. Returns (offset_s, per syllable [(a, b) ms in the audio's time]
    per phoneme)."""
    lp = al.emissions(x16)
    act = activity(x16, len(lp))
    compat = compat_table(ro_over)
    units = [norm_letters(s["text"]) for s in sylls]
    lmaps = [letter_map(u, s["ph"], compat) for u, s in zip(units, sylls)]

    def run(band):
        spans = viterbi(lp, act, units, al.cls, al.blank, al.gap, band)
        return [unit_phones(sp, lm, s["ph"]) for sp, lm, s in zip(spans, lmaps, sylls)]

    def onset(s, ph):
        return ph[note_groups(s["ph"], types)][0]
    first = None
    if offset is None:
        first = run(None)
        d = np.array([onset(s, ph) - s["engine_ms"] for s, ph in zip(sylls, first)])
        offset = float(np.median(d)) / 1000
    band = []
    for s in sylls:
        lo = s["engine_ms"] + offset * 1000 - 400 - band_s * 1000
        hi = s["engine_ms"] + s["span_ms"] + offset * 1000 + band_s * 1000
        band.append((ms2fr(lo), ms2fr(hi) + 1))
    return offset, run(band)


def phone_records(sylls, aligned, offset_s, types, over=None):
    """Flat phoneme records in song time (ms), with the letter class for the report."""
    compat = compat_table(over)
    out = []
    for k, (s, ph) in enumerate(zip(sylls, aligned)):
        letters = norm_letters(s["text"])
        lm = letter_map(letters, s["ph"], compat)
        for q, (x, (a, b)) in enumerate(zip(s["ph"], ph)):
            cls = None
            for li in lm[q]:
                c = LETTER_CLASS.get(letters[li]) if li < len(letters) else None
                if c and (c not in VOWEL_CLASSES or types.get(x) == "vowel"):
                    cls = c
                    break
            out.append(dict(k=k, q=q, ph=x, cls=cls, a=a - offset_s * 1000, b=b - offset_s * 1000))
    return out


def note_entries(sylls, aligned, offset_s, types, phones):
    """Per note: reference lengths for `phon_ref`, onset offsets, consonant lengths and levels against the vowel."""
    out = []
    by_k = {}
    for p in phones:
        by_k.setdefault(p["k"], []).append(p)
    for k, (s, ph) in enumerate(zip(sylls, aligned)):
        st = [a - offset_s * 1000 for a, _ in ph]
        en = [b - offset_s * 1000 for _, b in ph]
        dur = [max(1.0, round(b - a, 1)) for a, b in zip(st, en)]
        on = st[note_groups(s["ph"], types)]
        nuc = next((q for q, x in enumerate(s["ph"]) if types.get(x) == "vowel"), None)
        cons = [dict(ph=p["ph"], dur_ms=p["dur_ms"], level_db=p.get("level_db"), hf_db=p.get("hf_db"))
                for p in by_k.get(k, []) if types.get(p["ph"]) != "vowel"]
        nxt = sylls[k + 1] if k + 1 < len(sylls) and sylls[k + 1]["phrase"] == s["phrase"] else None
        ref_span = ((aligned[k + 1][note_groups(nxt["ph"], types)][0] - offset_s * 1000) - on) if nxt else None
        out.append(dict(i=s["i"], notes=s["notes"], section=s["section"], syl=s["text"], ph=s["ph"], dur_ms=dur,
                        t_ms=[round(x, 1) for x in st], engine_ms=round(s["engine_ms"], 1),
                        grid_ms=round(s["grid_ms"], 1), onset_ms=round(on - s["engine_ms"], 1),
                        onset_grid_ms=round(on - s["grid_ms"], 1), span_ms=round(s["span_ms"], 1),
                        ref_span_ms=round(ref_span, 1) if ref_span else None,
                        vowel=(dict(ph=s["ph"][nuc], dur_ms=dur[nuc],
                                    share=round(dur[nuc] / ref_span, 3) if ref_span else None) if nuc is not None
                               else None),
                        cons=cons))
    return out


def flow(sylls, aligned, offset_s, types, y):
    """Vowel-to-vowel and glide transitions (diphthongs inside a syllable, hiatus across two notes): where the
    boundary falls against the note onset it leads into (or the syllable's onset) and how long F2 takes from 20% to
    80% of its way between the two sounds (None where the formants are not readable)."""
    vowelish = lambda x: types.get(x) in ("vowel", "semivowel") or x in ("I1", "U1", "y", "w")
    seq = []
    for k, (s, ph) in enumerate(zip(sylls, aligned)):
        for q, x in enumerate(s["ph"]):
            seq.append((k, q, x, ph[q][0] - offset_s * 1000, ph[q][1] - offset_s * 1000))
    out = []
    for (k1, q1, x1, a1, b1), (k2, q2, x2, a2, b2) in zip(seq, seq[1:]):
        if not (vowelish(x1) and vowelish(x2)) or abs(b1 - a2) > 30:
            continue
        if k1 != k2 and sylls[k1]["phrase"] != sylls[k2]["phrase"]:
            continue
        kind = "hiatus" if k1 != k2 else "diphthong"
        ref = sylls[k2]["engine_ms"]
        tr = f2_track(y, max(a1, b1 - 80), min(b2, a2 + 80)) if y is not None else []
        f2ms = None
        if len(tr) >= 5:
            f = np.array([v for _, v in tr])
            lo, hi = np.median(f[:2]), np.median(f[-2:])
            if abs(hi - lo) > 150:
                g = (f - lo) / (hi - lo)
                t = np.array([t for t, _ in tr])
                i20 = np.argmax(g >= 0.2) if (g >= 0.2).any() else None
                i80 = np.argmax(g >= 0.8) if (g >= 0.8).any() else None
                if i20 is not None and i80 is not None and i80 >= i20:
                    f2ms = float(t[i80] - t[i20])
        out.append(dict(i=sylls[k2]["i"], kind=kind, pair=[x1, x2], boundary_ms=round(a2 - ref, 1),
                        first_ms=round(b1 - a1, 1), second_ms=round(b2 - a2, 1),
                        f2_transition_ms=round(f2ms, 1) if f2ms is not None else None))
    return out


def summary(phones):
    """Per class: medians of the measurements."""
    out = {}
    keys = ("dur_ms", "level_db", "hf_db", "centroid_hz", "peak_hz", "r_depth_db", "r_closures", "F1", "F2")
    for c in ("r", "ș", "ț", "z", "j", "s") + VOWEL_CLASSES:
        ps = [p for p in phones if p.get("cls") == c]
        if not ps:
            continue
        row = {"n": len(ps)}
        for key in keys:
            v = [p[key] for p in ps if p.get(key) is not None]
            if v:
                row[key] = round(float(np.median(v)), 1)
        if c == "r":
            row["phonemes"] = sorted({p["ph"] for p in ps})
        out[c] = row
    return out


def print_summary(ref, ours=None):
    cols = [("dur_ms", "ms"), ("level_db", "lvl dB"), ("hf_db", ">2k dB"), ("centroid_hz", "centr"),
            ("peak_hz", "peak"), ("r_depth_db", "r dB"), ("r_closures", "clos"), ("F1", "F1"), ("F2", "F2")]
    print(f"{'':4} {'n':>7} " + " ".join(f"{h:>13}" for _, h in cols))
    for c in ref:
        a, b = ref[c], (ours or {}).get(c, {})
        cells = []
        for key, _ in cols:
            x, z = a.get(key), b.get(key)
            if x is None and z is None:
                cells.append(f"{'':>13}")
            elif ours is None:
                cells.append(f"{x:>13g}" if x is not None else f"{'-':>13}")
            else:
                cells.append(f"{(f'{x:g}' if x is not None else '-') + ' / ' + (f'{z:g}' if z is not None else '-'):>13}")
        n = f"{a['n']}" + (f"/{b.get('n', 0)}" if ours is not None else "")
        print(f"{c:4} {n:>7} " + " ".join(cells))


# ------------------------------------------------------------------------------------------------ commands
def cmd_map(a):
    L = line(a.project, a.track, a.sections.split(",") if a.sections else None)
    if a.window:  # one line of the song: a take of that line alone (per-line takes, `spread` copies it to its repeats)
        w0, w1 = (float(x) for x in a.window.split(":"))
        L["sylls"] = [s for s in L["sylls"] if w0 <= s["engine_ms"] / 1000 < w1]
    if not L["sylls"]:
        sys.exit("vocal_ref: no sung syllables in the selected sections")
    al = Aligner()
    x16 = load_audio(a.take, MSR, a.start, a.end)
    y = load_audio(a.take, SR, a.start, a.end)
    hi = min(11000.0, 0.45 * source_rate(a.take))
    off, aligned = align_line(al, x16, L["sylls"], L["types"], L["ro_over"], a.offset, a.band)
    phones = measure_aligned(y, L, aligned, off, hi)
    notes = note_entries(L["sylls"], aligned, off, L["types"], phones)
    fl = flow(L["sylls"], aligned, off, L["types"], _shift(y, off))
    out = dict(about="tools/vocal_ref.py map: reference phoneme timing per note (ms, song time) and measurements; "
                     "no audio. Read by a svs voice part's \"phon_ref\".",
               take=dict(sha1=short_hash(a.take), start_s=a.start, end_s=a.end, offset_s=round(off + (a.start or 0), 3),
                         band_hz=round(hi)),
               project=os.path.relpath(os.path.abspath(a.project), ROOT), track=L["track"], voice=L["voice"],
               sections=a.sections.split(",") if a.sections else None, window=a.window,
               notes=notes, flow=fl, phones=[_round(p) for p in phones], summary=summary(phones))
    os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True)
    json.dump(out, open(a.out, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    on = np.array([n["onset_ms"] for n in notes])
    print(f"aligned {len(notes)} syllables; the song's 0:00 is at {off + (a.start or 0):.3f} s in the take")
    print(f"vowel onsets against the engine's notes: median {np.median(on):+.0f} ms, IQR "
          f"{np.percentile(on, 25):+.0f}..{np.percentile(on, 75):+.0f} ms; against the written grid: median "
          f"{np.median([n['onset_grid_ms'] for n in notes]):+.0f} ms")
    print_summary(out["summary"])
    print(f"wrote {a.out}")


def cmd_spread(a):
    """Per-line maps (`map --window`) -> one phon_ref file: each line's entries copied onto every place in the voice
    part where the same syllables (text and phonemes, consecutive) are sung again (a refrain, a repeated line), with
    the note indices and engine times of that place. A later map wins where two cover the same notes."""
    L = line(a.project, a.track)
    sy = L["sylls"]
    out, used = {}, []
    for path in a.maps:
        m = json.load(open(path, encoding="utf-8"))
        seq = [(n["syl"], tuple(n["ph"])) for n in m["notes"]]
        hits = [k for k in range(len(sy) - len(seq) + 1)
                if all((sy[k + q]["text"], tuple(sy[k + q]["ph"])) == seq[q] for q in range(len(seq)))]
        for k in hits:
            for q, n in enumerate(m["notes"]):
                s = sy[k + q]
                e = dict(n, i=s["i"], notes=s["notes"], section=s["section"], engine_ms=round(s["engine_ms"], 1),
                         grid_ms=round(s["grid_ms"], 1), src=m["take"]["sha1"])
                e.pop("t_ms", None)
                out[s["i"]] = e
        used.append((m["take"]["sha1"], len(seq), [sy[k]["section"] + f"@{sy[k]['engine_ms'] / 1000:.2f}" for k in hits]))
    for h, n, where in used:
        print(f"take {h}: {n} syllables -> {len(where)} place(s): {', '.join(where) or 'NONE (phonemes differ?)'}")
    res = dict(about="tools/vocal_ref.py spread: per-line reference timing copied onto each repeat of the line; "
                     "no audio. Read by a svs voice part's \"phon_ref\".",
               project=os.path.relpath(os.path.abspath(a.project), ROOT), track=L["track"], voice=L["voice"],
               notes=[out[i] for i in sorted(out)])
    os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True)
    json.dump(res, open(a.out, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(f"{len(out)} of {len(sy)} sung syllables have a reference; wrote {a.out}")


def _shift(y, off_s):
    """The take moved to song time (sample 0 = the song's 0:00)."""
    n = int(round(off_s * SR))
    return y[n:] if n >= 0 else np.concatenate([np.zeros(-n, np.float32), y])


def _round(p):
    return {k: (round(v, 1) if isinstance(v, float) else v) for k, v in p.items()}


def measure_aligned(y, L, aligned, off, hi):
    phones = phone_records(L["sylls"], aligned, off, L["types"], L["ro_over"])
    return measure(_shift(y, off), phones, L["types"], hi)


def render_ours(L, sylls):
    """Our voice, dry, for the notes of these syllables' phrases (the phrase cache keeps it cheap). Mono, song time."""
    import singer
    keep = {j for s in sylls for j in s["notes"]}
    ph_of = {}
    for s in L["sylls"]:
        ph_of.setdefault(s["phrase"], set()).update(s["notes"])
    use = sorted({j for ns in ph_of.values() if ns & keep for j in ns})
    total_n = int((max(L["notes"][j]["t0"] + L["notes"][j]["n"] for j in use) / SR + 2.0) * SR)
    p = dict(L["p"])
    toks = list(p.get("_lyrics") or [])
    p["_lyrics"] = []  # each kept note carries its own syllable (the subset loses the lyric order)
    notes = [dict(L["notes"][j], syl=L["notes"][j].get("syl", toks[j] if j < len(toks) else "_")) for j in use]
    wav = singer.sing(p, notes, total_n)
    return wav.mean(0) if wav.ndim == 2 else wav


def cmd_report(a):
    ref = json.load(open(a.ref, encoding="utf-8"))
    project = a.project or os.path.join(ROOT, ref["project"])
    L = line(project, ref["track"], ref.get("sections"))
    want = {n["i"] for n in ref["notes"]}
    sylls = [s for s in L["sylls"] if s["i"] in want]
    if a.ours:
        y = load_audio(a.ours, SR)
    else:
        y = render_ours(L, sylls)
    from scipy.signal import resample_poly
    x16 = resample_poly(y.astype(np.float64), 160, 441).astype(np.float32)
    al = Aligner()
    off, aligned = align_line(al, x16, sylls, L["types"], L["ro_over"], 0.0, a.band)
    hi = float(ref["take"].get("band_hz", 11000))
    L2 = dict(L, sylls=sylls)
    phones = measure_aligned(y, L2, aligned, 0.0, hi)
    ours = summary(phones)
    print(f"reference / ours ({L['voice']}), medians; levels against the syllable's vowel; band up to {hi:.0f} Hz")
    print_summary(ref["summary"], ours)
    rn = {n["i"]: n for n in ref["notes"]}
    on = note_entries(sylls, aligned, 0.0, L["types"], phones)
    dd = [(n["dur_ms"], rn[n["i"]]["dur_ms"], n["ph"]) for n in on if n["i"] in rn and rn[n["i"]]["ph"] == n["ph"]]
    vs = [(x[q], y_[q]) for x, y_, ph in dd for q, p_ in enumerate(ph) if L["types"].get(p_) == "vowel"]
    cs = [(x[q], y_[q]) for x, y_, ph in dd for q, p_ in enumerate(ph) if L["types"].get(p_) != "vowel"]
    if vs:
        print(f"vowels: ours/ref length median {np.median([o / max(r, 1) for o, r in vs]):.2f}; "
              f"consonants and glides: {np.median([o / max(r, 1) for o, r in cs]) if cs else float('nan'):.2f}")
    if a.out:
        json.dump(dict(ref=ref["summary"], ours=ours, voice=L["voice"], phones=[_round(p) for p in phones]),
                  open(a.out, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        print(f"wrote {a.out}")


def cmd_text(a):
    import lang_ro
    types = bank_types()
    al = Aligner()
    x16 = load_audio(a.audio, MSR, a.start, a.end)
    y = load_audio(a.audio, SR, a.start, a.end)
    words = [w for w in a.text.replace("\n", " ").split() if norm_letters(w)]
    sylls = []
    for w in words:
        clean = "".join(c for c in w if c.isalpha() or c == "-")
        parts = [p for p in clean.lower().split("-") if p]
        phs = lang_ro.g2p_ro("-".join(parts), None)
        for si, (pt, ph) in enumerate(zip(parts, phs)):
            if ph:
                sylls.append(dict(text=pt, ph=list(ph), phrase=0, i=len(sylls), engine_ms=0.0, span_ms=0.0))
    lp = al.emissions(x16)
    act = activity(x16, len(lp))
    compat = compat_table()
    units = [norm_letters(s["text"]) for s in sylls]
    spans = viterbi(lp, act, units, al.cls, al.blank, al.gap, None)
    aligned = [unit_phones(sp, letter_map(u, s["ph"], compat), s["ph"]) for sp, u, s in zip(spans, units, sylls)]
    phones = measure(y, phone_records(sylls, aligned, 0.0, types), types, min(11000.0, 0.45 * source_rate(a.audio)))
    if a.table:
        for s, ph in zip(sylls, aligned):
            print(f"{s['text']:>12}  " + "  ".join(f"{x} {a_:.0f}+{b_ - a_:.0f}" for x, (a_, b_) in zip(s["ph"], ph)))
    print_summary(summary(phones))
    if a.out:
        json.dump(dict(phones=[_round(p) for p in phones], summary=summary(phones)),
                  open(a.out, "w", encoding="utf-8"), ensure_ascii=False, indent=1)


def _truth(path):
    ph = []
    for ln in open(path):
        ph += [tuple(x) for x in json.loads(ln)["phones"]]
    return sorted(ph, key=lambda x: x[1])


def cmd_selftest(a):
    """Round trip on two lines of track 021 (see the module docstring)."""
    import svs
    import singer
    keep = a.keep or tempfile.mkdtemp(prefix="vocal_ref_selftest_")
    os.makedirs(keep, exist_ok=True)
    P = json.load(open(os.path.join(ROOT, "sessions", "021-sculati", "project.json"), encoding="utf-8"))
    c1 = P["patterns"]["c1"]["voice"]
    notes_s = " ".join(x for x in c1["notes"].split() if int(x.split(":")[0]) < 120)
    lyr = " ".join(c1["lyrics"].split()[:len(notes_s.split())])
    T = dict(title="vocal_ref selftest", bpm=P["bpm"], seed=P["seed"], seeds="per-track", voice_defaults=2,
             tracks={"voice": P["tracks"]["voice"]},
             patterns={"two": {"bars": 8, "voice": {"notes": notes_s, "lyrics": lyr}}},
             arrangement=[{"name": "intro", "bars": 1, "play": []}, {"name": "two", "bars": 8, "play": ["two"]}])
    proj = os.path.join(keep, "project.json")
    json.dump(T, open(proj, "w"), ensure_ascii=False, indent=1)
    svs.PHRASES = os.path.join(keep, "phrases")  # a fresh phrase cache, so the engine logs its phoneme times
    L = line(proj)

    def render(tag, extra=None):
        log = os.path.join(keep, f"phones_{tag}.jsonl")
        if os.path.exists(log):
            os.remove(log)
        os.environ["SPECTRE_SVS_PHONES"] = log
        p = dict(L["p"], **(extra or {}))
        total_n = int((L["total"] + 2) * SR)
        w = singer.sing(p, L["notes"], total_n)
        os.environ.pop("SPECTRE_SVS_PHONES")
        return (w.mean(0) if w.ndim == 2 else w), _truth(log)
    y, truth = render("orig")
    rng = np.random.default_rng(1)
    lead = int(1.37 * SR)
    take = np.concatenate([np.zeros(lead, np.float32), y]) + rng.normal(0, 10 ** (-55 / 20), lead + len(y)).astype(np.float32)
    import soundfile as sf
    tpath = os.path.join(keep, "fake_take.wav")
    sf.write(tpath, take, SR, subtype="FLOAT")
    ref = os.path.join(keep, "phon_ref.json")
    cmd_map(argparse.Namespace(take=tpath, project=proj, track=None, sections=None, offset=None, band=0.6,
                               start=None, end=None, out=ref))
    R = json.load(open(ref, encoding="utf-8"))
    # 1. the alignment against the engine's own phoneme times
    est = [(x, a_, a_ + d) for n in R["notes"] for x, a_, d in zip(n["ph"], n["t_ms"], n["dur_ms"])]
    tr = [(x, a_, b_) for x, a_, b_, *_ in truth if x not in ("SP", "AP")]
    print(f"\nphonemes: aligned {len(est)}, engine {len(tr)}; same sequence: {[x for x, *_ in est] == [x for x, *_ in tr]}")
    if [x for x, *_ in est] == [x for x, *_ in tr]:
        st = np.array([e[1] - t[1] for e, t in zip(est, tr)])
        du = np.array([(e[2] - e[1]) - (t[2] - t[1]) for e, t in zip(est, tr)])
        print(f"offset found {R['take']['offset_s']:.3f} s (true 1.370 s)")
        print(f"boundary error (aligned - engine): median |e| {np.median(np.abs(st)):.1f} ms, mean |e| "
              f"{np.mean(np.abs(st)):.1f} ms, 90th pct {np.percentile(np.abs(st), 90):.1f} ms, bias {np.median(st):+.1f} ms")
        print(f"duration error: median |e| {np.median(np.abs(du)):.1f} ms, 90th pct {np.percentile(np.abs(du), 90):.1f} ms")
        types = L["types"]
        for name, sel in (("vowels", lambda x: types.get(x) == "vowel"), ("consonants and glides", lambda x: types.get(x) != "vowel")):
            k = np.array([sel(e[0]) for e in est])
            if k.any():
                print(f"  {name}: median |boundary e| {np.median(np.abs(st[k])):.1f} ms, |duration e| {np.median(np.abs(du[k])):.1f} ms (n {k.sum()})")
    # 2. the round trip: render with the file as phon_ref and compare the timing with the first render
    y2, truth2 = render("ref", {"phon_ref": ref})
    t2 = [(x, a_, b_) for x, a_, b_, *_ in truth2 if x not in ("SP", "AP")]
    if [x for x, *_ in t2] == [x for x, *_ in tr]:
        st = np.array([e[1] - t[1] for e, t in zip(t2, tr)])
        du = np.array([(e[2] - e[1]) - (t[2] - t[1]) for e, t in zip(t2, tr)])
        print(f"round trip (render with phon_ref - first render): boundaries median |e| {np.median(np.abs(st)):.1f} ms, "
              f"90th pct {np.percentile(np.abs(st), 90):.1f} ms, max {np.abs(st).max():.1f} ms; durations median |e| "
              f"{np.median(np.abs(du)):.1f} ms, 90th pct {np.percentile(np.abs(du), 90):.1f} ms")
    else:
        print("round trip: the phoneme sequences differ")
    json.dump(dict(truth=tr, aligned=est, roundtrip=t2), open(os.path.join(keep, "selftest.json"), "w"))
    print(f"files in {keep}")


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    m = sub.add_parser("map", help="align a take to a project's voice part and write the phon_ref file")
    m.add_argument("take")
    m.add_argument("--project", required=True)
    m.add_argument("--out", required=True)
    m.add_argument("--track")
    m.add_argument("--sections", help="comma-separated section names the take covers (default: all with lyrics)")
    m.add_argument("--offset", type=float, help="seconds into the take (after --start) where the song's 0:00 is")
    m.add_argument("--band", type=float, default=0.6, help="seconds a syllable may sit off its note (default 0.6)")
    m.add_argument("--start", type=float, help="use the take from this second")
    m.add_argument("--end", type=float, help="use the take up to this second")
    m.add_argument("--window", help="A:B song seconds: map only the syllables sung there (a take of one line)")
    sp = sub.add_parser("spread", help="per-line maps -> one phon_ref file covering every repeat of each line")
    sp.add_argument("maps", nargs="+")
    sp.add_argument("--project", required=True)
    sp.add_argument("--out", required=True)
    sp.add_argument("--track")
    r = sub.add_parser("report", help="compare the reference's consonants and vowels with our voice")
    r.add_argument("ref")
    r.add_argument("--project")
    r.add_argument("--ours", help="a dry voice render from the song's 0:00 (default: render it)")
    r.add_argument("--band", type=float, default=0.3)
    r.add_argument("--out")
    t = sub.add_parser("text", help="align Romanian audio to a text")
    t.add_argument("audio")
    t.add_argument("--text", required=True)
    t.add_argument("--start", type=float)
    t.add_argument("--end", type=float)
    t.add_argument("--table", action="store_true", help="print every phoneme's start and length")
    t.add_argument("--out")
    s = sub.add_parser("selftest", help="the round trip on a render of two lines of track 021")
    s.add_argument("--keep", help="folder for the test files (default: a new temporary folder)")
    a = ap.parse_args()
    {"map": cmd_map, "spread": cmd_spread, "report": cmd_report, "text": cmd_text, "selftest": cmd_selftest}[a.cmd](a)


if __name__ == "__main__":
    main()
