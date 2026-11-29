"""`singer` `"source": "svs"`: words sung by a singing voice synthesizer (DiffSinger, OpenVPI ONNX voicebanks as
OpenUtau uses them).

A neural model trained on a singer's recordings sings the line in one piece: its duration model sets each phoneme's
length, its pitch model draws the f0 (scoops, transitions, vibrato) around the notes, its acoustic model and a vocoder
make the sound. The engine only gives it the words, the notes and the voice; it does not stitch anything.

The code path follows OpenUtau (OpenUtau.Core/DiffSinger: DiffSingerBasePhonemizer.ProcessPart, DiffSingerPitch,
DiffSingerRenderer) with OpenUtau's defaults, plus: a closing SP token after each phrase (DiffSinger's training phrases
end in SP; without it a final consonant can hang for half a second), an optional breath (AP) before a phrase, and the
diffusion noise fed from a seeded generator instead of onnxruntime's own, so every phrase renders bit for bit the same
regardless of what was rendered before (the models are patched once: their RandomNormalLike node becomes an input).

A voice with `"sing_up"` in voices.json (the male voices, `hanami-male` and `hanami-male-es`) has its duration and pitch
models sing that many semitones above the written notes, inside the bank's trained register; the pitch curve is moved
back down inside the synthesizer (Bank.render `f0_shift`) before the acoustic model and the vocoder, and the voice's
`gender` lowers the formants: a derivative voice made with the synthesizer's own settings, as Lotte V's terms allow.

Voices are listed in engine/voices.json (id, bank, vocal mode, licence, credit, tags); docs/voice/VOICES.md describes
them. Model files never go in the repo: banks live in ~/.cache/spectre/svs/<bank>/bank/ (SPECTRE_SVS_DIR moves it),
rendered phrases in ~/.cache/spectre/svs/phrases/ (safe to delete; they regenerate identically).
Needs: pip install onnxruntime onnx cmudict pyyaml.
"""
import hashlib
import json
import os
import sys

import numpy as np

SR = 44100
PAD_MS = 500.0  # OpenUtau: room for the consonants before the first note
HEAD_FR = TAIL_FR = 8
# hold "nucleus" (Bank.render; `hanami-ro2`): the longest a non-vowel phoneme between two note onsets may last, ms,
# by phoneme or by its dsdict type. Measured on native references (docs/voice/languages/ro.md "Native references"):
# glides 80 (median glide of held notes in the Lucăcești colinde), tap 60 (r between vowels, LibriVox speech,
# median 65 / 45 ms), fricatives and affricates 110 (s ș ț in speech: medians 50-105, upper quartiles 62-135);
# stops, nasals and the rest are hand-tuned.
HOLD_CAP_MS = {"semivowel": 80.0, "tap": 60.0, "fricative": 110.0, "affricate": 110.0, "trill": 90.0, "stop": 90.0,
               "nasal": 110.0, "aspirate": 110.0, "glottal": 60.0}
# fricative emphasis (opt-in, `hanami-ro2`, `hanami-ro2-dark`, `hanami-male-ro`; docs/voice/languages/ro.md
# "ș and the fricatives"): a voice's `fric_min_ms` {phoneme: ms} is the shortest a fricative or affricate may
# last, also at a phrase start (Bank.render `fric_min`), and `fric_gain_db` lifts the band above `fric_hp_hz`
# over those phonemes only, by their timing (fric_emphasis). The nucleus keeps at least FRIC_NUC_FLOOR of its span.
FRIC_NUC_FLOOR = 0.35
VERSION = 2  # bump when the rendering changes: part of every phrase cache key
LANG_VERSION = 1  # bump when a non-English G2P (lang_es.py) changes: part of those phrases' cache keys
HERE = os.path.dirname(os.path.abspath(__file__))
SVS_DIR = os.path.expanduser(os.environ.get("SPECTRE_SVS_DIR", "~/.cache/spectre/svs"))
PHRASES = os.path.join(SVS_DIR, "phrases")


def _warn(msg):
    print(f"warning: singer svs: {msg}", file=sys.stderr)


def voices():
    return json.load(open(os.path.join(HERE, "voices.json"), encoding="utf-8"))


def voice_spec(p):
    """The voice for a track: `svs_voice` or `voice` (an id from voices.json), default the first listed."""
    vs = voices()
    vid = p.get("svs_voice") or p.get("voice")
    byid = {v["id"]: v for v in vs["voices"]}
    if vid in ("female", None):
        vid = vs["default"]
    if vid not in byid:
        _warn(f"unknown svs voice {vid!r}; using {vs['default']} (voices: {', '.join(byid)})")
        vid = vs["default"]
    return byid[vid], vs["banks"]


# ------------------------------------------------------------------------------------------------ helpers
def _yaml(path):
    import yaml
    return yaml.safe_load(open(path, encoding="utf-8"))


def _entries(path):
    out = {}
    if os.path.exists(path):
        for e in _yaml(path).get("entries") or []:
            out[str(e["grapheme"]).lower()] = list(e["phonemes"])
    return out


def frames_from_ms(durs_ms, frame_ms):
    """OpenUtau DiffSingerUtils.DurationsMsToFrames: cumulative rounding, round(cum/frame + 0.5)."""
    out, acc, prev = [], 0.0, 0
    for d in durs_ms:
        acc += d
        f = int(np.round(acc / frame_ms + 0.5))
        out.append(f - prev)
        prev = f
    return out


def _atomic_save(path, data_fn):
    tmp = f"{path}.{os.getpid()}.tmp"
    data_fn(tmp)
    os.replace(tmp, path)


def patched_model(src, dst_dir):
    """A copy of an ONNX model whose top-level RandomNormalLike (the diffusion/flow starting noise) is replaced by an
    input `noise_in`, so the caller supplies seeded noise. Returns (path, noise shape prefix, has_inner_random).
    Inner random nodes (DDPM banks add noise inside the sampling loop) get a fixed seed attribute instead."""
    os.makedirs(dst_dir, exist_ok=True)
    dst = os.path.join(dst_dir, os.path.basename(src))
    meta_p = dst + ".json"
    if os.path.exists(dst) and os.path.exists(meta_p):
        m = json.load(open(meta_p))
        return dst, m["prefix"], m["inner"]
    import onnx
    import onnxruntime as ort
    m = onnx.load(src)
    top = [n for n in m.graph.node if n.op_type == "RandomNormalLike"]
    inner = 0

    def walk(g, depth):
        nonlocal inner
        for n in g.node:
            if depth and n.op_type.startswith("Random"):
                inner += 1
                n.attribute.append(onnx.helper.make_attribute("seed", 1234.0))
            for a in n.attribute:
                if a.type == onnx.AttributeProto.GRAPH:
                    walk(a.g, depth + 1)
    walk(m.graph, 0)
    prefix = None
    if len(top) == 1:
        node = top[0]
        shape_src = [x for x in m.graph.node if node.input[0] in x.output][0].input[0]
        # probe the noise shape: expose the shape tensor and run a tiny input
        probe = onnx.ModelProto()
        probe.CopyFrom(m)
        probe.graph.output.append(onnx.helper.make_tensor_value_info(shape_src, onnx.TensorProto.INT64, None))
        s = ort.InferenceSession(probe.SerializeToString(), providers=["CPUExecutionProvider"])
        out = s.run([shape_src], _probe_feed(s))[0]
        prefix = [int(x) for x in out[:-1]]
        m.graph.node.remove(node)
        m.graph.input.append(onnx.helper.make_tensor_value_info("noise_in", onnx.TensorProto.FLOAT,
                                                                 [None] * (len(prefix) + 1)))
        m.graph.node.insert(0, onnx.helper.make_node("Identity", ["noise_in"], [node.output[0]]))
    _atomic_save(dst, lambda t: onnx.save(m, t))
    json.dump({"prefix": prefix, "inner": inner > 0}, open(meta_p, "w"))
    return dst, prefix, inner > 0


def _probe_feed(s, T=37, n=5):
    feed = {}
    for i in s.get_inputs():
        sh = [(T if "frame" in d else n) if isinstance(d, str) else d for d in i.shape]
        dt = {"tensor(int64)": np.int64, "tensor(float)": np.float32, "tensor(bool)": bool}[i.type]
        feed[i.name] = np.ones(sh, dtype=dt)
    for k in ("durations", "ph_dur", "note_dur"):
        if k in feed:
            feed[k] = np.array([[7, 7, 7, 8, 8]], dtype=np.int64)
    if "encoder_out" in feed:
        feed["encoder_out"] = np.zeros(feed["encoder_out"].shape, np.float32)
    if "f0" in feed:
        feed["f0"] = feed["f0"] * 220
    for k, v in (("depth", None), ("steps", 4), ("speedup", 100)):
        if k in feed:
            feed[k] = (np.array(0.5, np.float32) if feed[k].dtype == np.float32 else np.array(400, np.int64)) \
                if k == "depth" else np.array(v, np.int64)
    return feed


# ------------------------------------------------------------------------------------------------ a voicebank
class Bank:
    _cache = {}

    @classmethod
    def get(cls, name, banks):
        if name not in cls._cache:
            cls._cache[name] = cls(name, banks[name])
        return cls._cache[name]

    def __init__(self, name, info, threads=2):
        import onnxruntime as ort
        self.ort = ort
        self.name = name
        self.root = os.path.join(SVS_DIR, info.get("dir", name), "bank")
        if not os.path.exists(os.path.join(self.root, "dsconfig.yaml")):
            raise FileNotFoundError(f"svs bank {name!r} not found at {self.root}: download it from {info['url']} "
                                    "and unpack it there (docs/voice/VOICES.md)")
        self.cfg = _yaml(os.path.join(self.root, "dsconfig.yaml"))
        self.frame_ms = 1000.0 * self.cfg.get("hop_size", 512) / SR
        so = ort.SessionOptions()
        so.intra_op_num_threads = threads
        so.inter_op_num_threads = 1
        self.so = so
        self.dur_dir = os.path.join(self.root, "dsdur")
        self.pitch_dir = os.path.join(self.root, "dspitch")
        self.dur_cfg = _yaml(os.path.join(self.dur_dir, "dsconfig.yaml"))
        self.pitch_cfg = _yaml(os.path.join(self.pitch_dir, "dsconfig.yaml"))
        self.tok_ac = self._phonemes(os.path.join(self.root, self.cfg["phonemes"]))
        self.tok_dur = self._phonemes(os.path.join(self.dur_dir, self.dur_cfg["phonemes"]))
        self.tok_pitch = self._phonemes(os.path.join(self.pitch_dir, self.pitch_cfg["phonemes"]))
        self.types = {s["symbol"]: s["type"] for s in _yaml(os.path.join(self.dur_dir, "dsdict.yaml"))["symbols"]}
        self.words = {}
        for fn in ("dsdict-en.yaml", "dsdict-en-tgm.yaml"):
            self.words.update(_entries(os.path.join(self.dur_dir, fn)))
        self.lang_words = {}  # lang -> the bank's own dictionary for that language (dsdict-<lang>.yaml), loaded on use
        voc = info.get("vocoder")
        vy = os.path.join(SVS_DIR, os.path.dirname(voc), "vocoder.yaml") if voc else os.path.join(
            self.root, "dsvocoder", "vocoder.yaml")
        vcfg = _yaml(vy)
        self.vocoder = os.path.join(os.path.dirname(vy), vcfg["model"])
        # the acoustic model's mel may be log10 (older banks) and the vocoder's natural log, or the reverse (OpenUtau
        # converts the same way)
        a_base, v_base = str(self.cfg.get("mel_base", "10")), str(vcfg.get("mel_base", "10"))
        self.mel_scale = 1.0 if a_base == v_base else (np.log(10) if a_base == "10" else 1 / np.log(10))
        pdir = os.path.join(SVS_DIR, info.get("dir", name), "patched")
        self.ac_path, self.ac_prefix, self.ac_inner = patched_model(os.path.join(self.root, self.cfg["acoustic"]),
                                                                    pdir)
        self.pitch_path, self.pitch_prefix, self.pitch_inner = patched_model(
            os.path.join(self.pitch_dir, self.pitch_cfg["pitch"]), os.path.join(pdir, "pitch"))
        self._s = {}

    def _phonemes(self, path):
        return {ln.strip(): i for i, ln in enumerate(open(path, encoding="utf-8")) if ln.strip()}

    def sess(self, path, fresh=False):
        if fresh or path not in self._s:
            self._s[path] = self.ort.InferenceSession(path, self.so, providers=["CPUExecutionProvider"])
        return self._s[path]

    def emb(self, sub_dir, spk_list, mode):
        if not spk_list:
            return np.zeros(256, dtype=np.float32)
        pick = [s for s in spk_list if os.path.basename(s).endswith(mode)] if mode else []
        s = (pick or spk_list)[0]
        return np.fromfile(os.path.join(sub_dir, s + ".emb"), dtype=np.float32)

    def mix_emb(self, sub_dir, spk_list, mix):
        """mix: {mode: weight}; embeddings interpolated (OpenUtau speaker mixing)."""
        tot = sum(mix.values())
        return sum(self.emb(sub_dir, spk_list, m) * (w / tot) for m, w in mix.items()).astype(np.float32)

    def is_vowel(self, ph):
        return ph in ("SP", "AP") or self.types.get(ph) == "vowel"

    def is_glide(self, ph):
        return self.types.get(ph) in ("semivowel", "liquid")

    # -------------------------------------------------------------------------------------------- words
    def g2p(self, word, lang="en", prev=None):
        if lang == "es":
            import lang_es
            if "es" not in self.lang_words:
                self.lang_words["es"] = _entries(os.path.join(self.dur_dir, "dsdict-es.yaml"))
            w = lang_es._clean(word)
            if w in self.lang_words["es"]:
                return list(self.lang_words["es"][w])
            return lang_es.g2p(word, prev) or None
        w = word.lower().strip(",.!?;:'\"")
        if w in self.words:
            return list(self.words[w])
        import cmudict
        global _CMU
        try:
            _CMU
        except NameError:
            _CMU = cmudict.dict()
        prons = _CMU.get(w)
        if not prons:
            return None
        return ["".join(c for c in ph if not c.isdigit()).lower() for ph in prons[0]]

    def syllables(self, word, n, lang="en", prev=None, ro_vowels=None):
        """A word's phonemes cut into n syllables (one vowel each). Consonants between two vowels: one goes to the
        next syllable, the rest stay with the previous one (Spanish: lang_es.syllables). Falls back to each hyphen
        part spelled on its own."""
        parts = [x for x in word.split("-") if x]
        if lang == "ro":  # Romanian by phoneme mapping (engine/lang_ro.py; Hanami only)
            import lang_ro
            cut = lang_ro.syllables(word, n, ro_vowels, prev if ro_vowels and "r-" in ro_vowels else None)
            if cut:
                return cut
            _warn(f"word {word!r}: {n} notes but the Romanian syllables don't match; hyphenate it (pri-mă-va-ră)")
            out = lang_ro.g2p_ro("-".join(parts), ro_vowels, prev if ro_vowels and "r-" in ro_vowels else None)[:n]
            return out + [["a"]] * (n - len(out))
        if lang == "es":
            import lang_es
            whole = self.g2p("".join(parts), "es", prev)
            cut = lang_es.syllables(whole, n) if whole else None
            if cut:
                return cut
            out, pv = [], prev
            for x in parts[:n]:
                ph = self.g2p(x, "es", pv) or ["a"]
                out.append(ph)
                pv = ph[-1]
            if len(parts) != n:
                _warn(f"word {word!r}: {n} notes but the Spanish syllables don't match; hyphenate it (co-ra-zon)")
            return out + [["a"]] * (n - len(out))
        whole = self.g2p("".join(parts))
        if whole:
            vi = [i for i, ph in enumerate(whole) if self.is_vowel(ph)]
            if len(vi) == n:
                cuts = [0] + [max(vi[k] - 1, vi[k - 1] + 1) for k in range(1, n)] + [len(whole)]
                return [whole[cuts[k]:cuts[k + 1]] for k in range(n)]
        out = []
        for x in parts[:n]:
            ph = self.g2p(x)
            if not ph:
                _warn(f"word {word!r} not in the dictionary: sung as 'ah'")
                ph = ["ah"]
            out.append(ph)
        return out + [["ah"]] * (n - len(out))

    def note_groups(self, phs):
        """OpenUtau ProcessWord: (before-vowel part, from-vowel part) of one syllable."""
        isv = [self.is_vowel(x) for x in phs]
        start = 0
        for i in range(len(phs)):
            if isv[i]:
                start = i - 1 if (i >= 2 and self.is_glide(phs[i - 1]) and not isv[i - 2]) else i
                break
        return phs[:start], phs[start:]

    # -------------------------------------------------------------------------------------------- one phrase
    def render(self, sylls, notes, mode, seed, steps=20, pitch_steps=10, gender=0.0, velocity=1.0, breath=False,
               tail_sp_ms=300.0, detune_cents=0.0, mix=None, vibrato=1.0, f0_shift=0.0, hold="model",
               fric_min=None, ph_ref=None, ref_fit="scale"):
        """sylls: [phonemes per syllable]; notes: [(start_ms, dur_ms, midi, syllable index)] contiguous, in order
        (melisma notes repeat the syllable index). Returns (wave, t0_ms, phones).
        vibrato: scales the pitch model's vibrato and other fast pitch movement inside held notes (transitions
        between notes are kept). 1.0 = as the model sings it (bit-identical).
        f0_shift: semitones added to the pitch curve after the pitch model, before the acoustic model and the
        vocoder: the duration and pitch models work at the written register (where the bank was trained), the sound is
        made lower or higher (the `hanami-male` voices: a voice's `sing_up`). 0 = off (bit-identical).
        hold: "model" (default, bit-identical: every phoneme between two note onsets is stretched by the same ratio,
        as OpenUtau does) or "nucleus": between two note onsets the glides, offglides and consonants are kept to
        at most their length in native Romanian singing and speech (HOLD_CAP_MS) and the syllable's vowel (its
        nucleus) takes the rest, so a held note sustains the vowel and not the i/u of a diphthong or a coda
        (`hanami-ro2`).
        fric_min: {phoneme: ms}, the shortest those phonemes may last (also in the phrase's first onset, which
        then starts earlier); None = off (bit-identical).
        ph_ref: per syllable, a list of phoneme lengths in ms (in the syllable's phoneme order) or None: a reference
        singer's lengths (tools/vocal_ref.py, `phon_ref` on the part) replace the duration model's for those
        phonemes; the hold caps and fric_min floors are skipped for them. Between two note onsets the lengths are
        scaled to fit the span (ref_fit "scale": every phoneme by the same ratio; "nucleus": the non-vowels keep the
        reference ms, at most 1 - FRIC_NUC_FLOOR of the span, and the vowel takes the rest). The phrase's first
        onset keeps the reference ms and ends on the first note. None = off (bit-identical)."""
        fm = self.frame_ms
        rng = np.random.default_rng(seed)
        first_note = {}
        for j, n in enumerate(notes):
            first_note.setdefault(n[3], j)
        groups = [[("SP", -1, "pad")] + ([("AP", -1, "pad")] if breath else [])]
        for k, phs in enumerate(sylls):
            pre, post = self.note_groups(phs)
            groups[-1] += [(x, k, "on") for x in pre]
            groups.append([(x, k, "nu") for x in post])
        spos = [notes[first_note[k]][0] for k in range(len(sylls))]
        end = notes[-1][0] + notes[-1][1]
        pos = [spos[0] - PAD_MS] + spos + [end]
        if tail_sp_ms > 0:
            groups.append([("SP", len(sylls) - 1, "pad")])
            pos.append(end + tail_sp_ms)
        flat = [g for grp in groups for g in grp]
        midi_s = [notes[first_note[k]][2] for k in range(len(sylls))]
        tokens = np.array([[self.tok_dur[x] for x, _, _ in flat]], dtype=np.int64)
        word_div = np.array([[len(g) for g in groups]], dtype=np.int64)
        word_dur = np.array([frames_from_ms(np.diff(pos), fm)], dtype=np.int64)
        ling = self.sess(os.path.join(self.dur_dir, self.dur_cfg["linguistic"]))
        enc, mask = ling.run(None, {"tokens": tokens, "word_div": word_div, "word_dur": word_dur})
        dur = self.sess(os.path.join(self.dur_dir, self.dur_cfg["dur"]))
        midi_ph = [midi_s[0]] * len(groups[0]) + [midi_s[min(k, len(sylls) - 1)] for k in range(len(groups) - 1)
                                                  for _ in groups[k + 1]]
        e = (self.mix_emb(self.dur_dir, self.dur_cfg.get("speakers"), mix) if mix
             else self.emb(self.dur_dir, self.dur_cfg.get("speakers"), mode))
        feed = {"encoder_out": enc, "x_masks": mask, "ph_midi": np.array([midi_ph], dtype=np.int64),
                "spk_embed": np.tile(e[None, None, :], (1, len(flat), 1)), "word_div": word_div, "word_dur": word_dur}
        names = [i.name for i in dur.get_inputs()]
        dpred = dur.run(None, {k: v for k, v in feed.items() if k in names})[0][0].astype(np.float64)
        refv = _ref_lengths(flat, ph_ref) if ph_ref else None  # reference ms per flat phoneme, or None
        # OpenUtau alignment: the first group keeps its predicted lengths and ends on the first note
        n0 = len(groups[0])
        g0 = dpred[1:n0]
        if fric_min:  # the phrase's first onset (Și at a phrase start): never shorter than the minimum
            g0 = np.array([max(d0, fric_min.get(x, 0.0) / fm) if not (refv and refv[1 + q] is not None) else d0
                           for q, (d0, (x, _, _)) in enumerate(zip(g0, groups[0][1:]))])
        if refv:
            g0 = np.array([refv[1 + q] / fm if refv[1 + q] is not None else d0 for q, d0 in enumerate(g0)])
        starts = list(pos[1] - g0.sum() * fm + np.concatenate([[0], np.cumsum(g0 * fm)])[:-1])
        i = n0
        for k in range(1, len(groups)):
            g = dpred[i:i + len(groups[k])]
            span = pos[k + 1] - pos[k]
            r = span / max(g.sum(), 1e-6)
            d = g * r
            nuc = None
            gr = refv[i:i + len(groups[k])] if refv else None
            if gr and any(x is not None for x in gr):  # reference lengths (tools/vocal_ref.py): fit them to the span
                d = _fit_ref(np.array([x if x is not None else g[q] * fm for q, x in enumerate(gr)]), span,
                             next((q for q, (x, _, part) in enumerate(groups[k]) if part == "nu"
                                   and self.types.get(x) == "vowel"), None) if ref_fit == "nucleus" else None)
                starts += list(pos[k] + np.concatenate([[0], np.cumsum(d)])[:-1])
                i += len(groups[k])
                continue
            if hold == "nucleus":
                nuc = next((q for q, (x, _, part) in enumerate(groups[k]) if part == "nu" and x not in ("SP", "AP")
                            and self.types.get(x) == "vowel"), None)
            if nuc is not None:  # the other phonemes keep at most their native length; the vowel takes the rest
                for q, (x, _, _) in enumerate(groups[k]):
                    if q != nuc:
                        d[q] = min(d[q], HOLD_CAP_MS.get(x, HOLD_CAP_MS.get(self.types.get(x), d[q])))
                if fric_min:
                    lo = {q: fric_min[x] for q, (x, _, _) in enumerate(groups[k]) if q != nuc and x in fric_min}
                    room = span * (1 - FRIC_NUC_FLOOR) - sum(d[q] for q in range(len(d)) if q != nuc and q not in lo)
                    need = sum(max(d[q], m) for q, m in lo.items())
                    f = min(1.0, max(room, 0.0) / need) if need > 0 else 1.0
                    for q, m in lo.items():
                        d[q] = max(d[q], max(d[q], m) * f)
                d[nuc] = span - (d.sum() - d[nuc])
            starts += list(pos[k] + np.concatenate([[0], np.cumsum(d)])[:-1])
            i += len(groups[k])
        ends = starts[1:] + [pos[-1]]
        phones = [(x, s, en, k, part) for (x, k, part), s, en in zip(flat[1:], starts, ends)
                  if not (part == "pad" and x == "SP")]
        # pitch (phoneme mode)
        t0 = phones[0][1] - HEAD_FR * fm
        seg = [("SP", HEAD_FR * fm)] + [(x, en - s) for x, s, en, _, _ in phones] + [("SP", TAIL_FR * fm)]
        ph_dur = frames_from_ms([d for _, d in seg], fm)
        total = sum(ph_dur)
        pd = np.array([ph_dur], dtype=np.int64)
        pling = self.sess(os.path.join(self.pitch_dir, self.pitch_cfg["linguistic"]))
        penc, _ = pling.run(None, {"tokens": np.array([[self.tok_pitch[x] for x, _ in seg]], dtype=np.int64),
                                   "ph_dur": pd})
        nd = [max(0.0, notes[0][0] - t0)] + [n[1] for n in notes] + [TAIL_FR * fm]
        nm = [notes[0][2]] + [n[2] for n in notes] + [notes[-1][2]]
        nr = [True] + [False] * len(notes) + [True]
        note_dur = frames_from_ms(nd, fm)
        note_dur[-1] += total - sum(note_dur)
        pe = (self.mix_emb(self.pitch_dir, self.pitch_cfg.get("speakers"), mix) if mix
              else self.emb(self.pitch_dir, self.pitch_cfg.get("speakers"), mode))
        if self.pitch_inner:
            self.ort.set_seed(int(seed) % (2 ** 31))
        pitch = self.sess(self.pitch_path, fresh=self.pitch_inner)
        pf = {"encoder_out": penc, "ph_dur": pd, "note_midi": np.array([nm], dtype=np.float32),
              "note_rest": np.array([nr], dtype=bool), "note_dur": np.array([note_dur], dtype=np.int64),
              "pitch": np.full((1, total), 60.0, dtype=np.float32), "expr": np.ones((1, total), dtype=np.float32),
              "retake": np.ones((1, total), dtype=bool),
              "spk_embed": np.tile(pe[None, None, :], (1, total, 1)).astype(np.float32),
              "steps": np.array(pitch_steps, dtype=np.int64), "speedup": np.array(self._speedup(pitch_steps), np.int64)}
        if self.pitch_prefix is not None:
            pf["noise_in"] = rng.standard_normal(self.pitch_prefix + [total]).astype(np.float32)
        names = [x.name for x in pitch.get_inputs()]
        curve = pitch.run(None, {k: v for k, v in pf.items() if k in names})[0][0]
        if vibrato != 1.0:
            curve = scale_vibrato(curve, [((n[0] - t0) / fm, (n[0] + n[1] - t0) / fm) for n in notes], fm, vibrato)
        if f0_shift:
            curve = curve + np.float32(f0_shift)
        f0 = (440.0 * 2 ** ((curve + detune_cents / 100.0 - 69) / 12)).astype(np.float32)
        # acoustic + vocoder
        if self.ac_inner:
            self.ort.set_seed(int(seed + 1) % (2 ** 31))
        ac = self.sess(self.ac_path, fresh=self.ac_inner)
        ae = (self.mix_emb(self.root, self.cfg.get("speakers"), mix) if mix
              else self.emb(self.root, self.cfg.get("speakers"), mode))
        depth, speedup = self._depth(steps)
        af = {"tokens": np.array([[self.tok_ac[x] for x, _ in seg]], dtype=np.int64), "durations": pd,
              "f0": f0[None, :], "gender": np.full((1, total), gender, dtype=np.float32),
              "velocity": np.full((1, total), velocity, dtype=np.float32),
              "spk_embed": np.tile(ae[None, None, :], (1, total, 1)).astype(np.float32),
              "depth": depth, "steps": np.array(steps, dtype=np.int64), "speedup": speedup,
              "key_shift": np.zeros((1, total), np.float32), "speed": np.ones((1, total), np.float32)}
        if self.ac_prefix is not None:
            af["noise_in"] = rng.standard_normal(self.ac_prefix + [total]).astype(np.float32)
        names = [x.name for x in ac.get_inputs()]
        mel = ac.run(None, {k: v for k, v in af.items() if k in names and v is not None})[0]
        wav = self.sess(self.vocoder).run(None, {"mel": (mel * self.mel_scale).astype(np.float32),
                                                 "f0": f0[None, :]})[0][0]
        return wav.astype(np.float32), t0, phones

    def _speedup(self, steps):
        sp = max(1, int(round(1000 / max(0.5, steps))))
        while 1000 % sp and sp > 1:
            sp -= 1
        return sp

    def _depth(self, steps):
        var = self.cfg.get("use_variable_depth", self.cfg.get("use_shallow_diffusion", False))
        if self.cfg.get("use_continuous_acceleration"):
            return np.array(min(1.0, float(self.cfg.get("max_depth", 1.0))) if var else 1.0, np.float32), None
        if var:
            dd = int(round(min(1.0, float(self.cfg.get("max_depth", 1000)) / 1000.0) * 1000))
            sp = max(1, dd // steps)
            return np.array(dd // sp * sp, np.int64), np.array(sp, np.int64)
        sp = max(1, 1000 // steps)
        while 1000 % sp and sp > 1:
            sp -= 1
        return np.array(1000, np.int64), np.array(sp, np.int64)


def _ref_lengths(flat, ph_ref):
    """Bank.render's flat phoneme list -> each phoneme's reference length in ms (ph_ref: per syllable, a list of ms in
    the syllable's phoneme order, or None), None where there is none (pads, syllables without a reference)."""
    out, cnt = [], {}
    for x, k, part in flat:
        if k < 0 or part == "pad":
            out.append(None)
            continue
        q = cnt.get(k, 0)
        cnt[k] = q + 1
        r = ph_ref[k] if k < len(ph_ref) else None
        out.append(float(r[q]) if r is not None and q < len(r) else None)
    return out


def _fit_ref(ms, span, nuc=None):
    """Reference lengths (ms) fitted to a span between two note onsets: scaled by one ratio, or, with nuc (the vowel's
    index), the other phonemes keep their ms (shrunk together if they would leave the vowel under FRIC_NUC_FLOOR of
    the span) and the vowel takes the rest."""
    ms = np.maximum(np.asarray(ms, dtype=np.float64), 1.0)
    if nuc is None:
        return ms * (span / ms.sum())
    rest = ms.sum() - ms[nuc]
    f = min(1.0, span * (1 - FRIC_NUC_FLOOR) / max(rest, 1e-6))
    d = ms * f
    d[nuc] = span - (d.sum() - d[nuc])
    return d


def load_phon_ref(spec):
    """A part's `phon_ref`: a path (absolute, or relative to the working directory or the repo root) to a
    tools/vocal_ref.py file, or the same JSON inline. Returns {note index: entry} or None."""
    if not spec:
        return None
    if isinstance(spec, str):
        path = os.path.expanduser(spec)
        if not os.path.isabs(path) and not os.path.exists(path):
            path = os.path.join(HERE, "..", path)
        if not os.path.exists(path):
            _warn(f"phon_ref {spec!r} not found; the duration model's lengths are used")
            return None
        spec = json.load(open(path, encoding="utf-8"))
    return {int(e["i"]): e for e in spec.get("notes", []) if e.get("dur_ms")}


def scale_vibrato(curve, spans, frame_ms, amount, sigma_ms=70.0, edge_ms=100.0, ramp_ms=50.0):
    """Scale the fast part of a pitch curve (MIDI per frame) inside held notes. The slow part is a Gaussian low-pass of
    the curve (sigma_ms 70: a 5-6 Hz vibrato passes at 3-10%, a 2 Hz drift or scoop at about 75%); the fast part
    (vibrato, jitter) is the rest. Only frames at least edge_ms inside a note are scaled (ramped in over ramp_ms), so
    transitions between notes stay as sung. spans: (start, end) of each note in frames."""
    c = np.asarray(curve, dtype=np.float64)
    sg = sigma_ms / frame_ms
    h = int(np.ceil(3 * sg))
    k = np.exp(-0.5 * (np.arange(-h, h + 1) / sg) ** 2)
    smooth = np.convolve(np.pad(c, (h, h), mode="edge"), k / k.sum(), mode="valid")
    mask = np.zeros(len(c))
    e, r = edge_ms / frame_ms, max(1.0, ramp_ms / frame_ms)
    idx = np.arange(len(c))
    for a, b in spans:
        inside = np.minimum(idx - (a + e), (b - e) - idx)
        mask = np.maximum(mask, np.clip(inside / r, 0.0, 1.0))
    return (c + (amount - 1.0) * mask * (c - smooth)).astype(np.float32)


# ------------------------------------------------------------------------------------------------ the line
def _groups(p, notes):
    """Notes -> syllable groups: [(token, [note indices])] (a `_` token extends the previous group: a melisma)."""
    toks = list(p.get("_lyrics") or [])
    groups = []
    for i, nt in enumerate(notes):
        tok = nt.get("syl")
        implicit = False
        if tok is None:
            implicit = i >= len(toks)
            tok = toks[i] if i < len(toks) else "_"
        if implicit and groups and i > 0:  # a note without any lyric (2026-11-26 fix): it holds the vowel over legato
            prev = notes[i - 1]          # notes only; after a rest it starts a new "oo", so the phrase ends at the rest
            gap = (nt["t0"] - (prev["t0"] + prev["n"])) / SR * 1000   # (the same rest rule as _phrases) instead of
            slot = (nt["t0"] - prev["t0"]) / SR * 1000                 # one endless melisma through every rest
            if gap > max(25.0, 0.12 * slot):
                tok = ("oo", 0, 1)
        if tok == "_" and groups:
            groups[-1][1].append(i)
        else:
            if tok == "_":
                tok = ("oo", 0, 1)
            groups.append((tok, [i]))
    return groups


def _phrases(notes, groups, legato=0.12, min_gap_ms=25.0):
    """Split syllable groups into phrases at rests. A gap counts as legato (the notes are joined, as notes touch in
    OpenUtau) when it is under `legato` of the note's slot or under min_gap_ms: the engine plays notes at 95% length."""
    out = [[groups[0]]]
    for g in groups[1:]:
        prev = notes[out[-1][-1][1][-1]]
        a = notes[g[1][0]]
        gap = (a["t0"] - (prev["t0"] + prev["n"])) / SR * 1000
        slot = (a["t0"] - prev["t0"]) / SR * 1000
        if gap > max(min_gap_ms, legato * slot):
            out.append([g])
        else:
            out[-1].append(g)
    return out


def _key(*parts):
    return hashlib.sha1(json.dumps(parts, sort_keys=True, default=str).encode()).hexdigest()[:20]


def fric_emphasis(wav, t0, phones, names, gain_db, hp_hz=2500.0, ramp_ms=10.0):
    """Lift the frication band (above hp_hz; hp_hz 0 = the whole band) by gain_db over the phones named in `names`
    only, by their timing (Bank.render's phones, ms; the wave starts at t0 ms), with ramp_ms fades. Mono float32."""
    from scipy.signal import butter, sosfiltfilt
    env = np.zeros(len(wav))
    r = max(1, int(ramp_ms / 1000 * SR))
    for x, a, b, _, _ in phones:
        if x not in names:
            continue
        i, j = int((a - t0) / 1000 * SR), int((b - t0) / 1000 * SR)
        i0, j1 = max(0, i - r), min(len(wav), j + r)
        if j1 <= i0:
            continue
        t = np.arange(i0, j1)
        e = np.clip(np.minimum((t - (i - r)) / r, ((j + r) - t) / r), 0, 1)
        env[i0:j1] = np.maximum(env[i0:j1], e)
    if not env.any():
        return wav
    hi = (sosfiltfilt(butter(4, hp_hz, "highpass", fs=SR, output="sos"), wav.astype(np.float64)) if hp_hz > 0
          else wav.astype(np.float64))
    return (wav + (10 ** (gain_db / 20) - 1) * hi * env).astype(np.float32)


def take(p, notes, total_n, seed, jitter_ms=0.0, detune_cents=0.0):
    """One take of the line: every phrase rendered (or loaded from the phrase cache) and placed. Mono float32."""
    v, banks = voice_spec(p)
    bank_name = v["bank"]
    info = banks[bank_name]
    mode = v.get("mode")
    mix = v.get("mix")
    gender = float(p.get("gender", v.get("gender", 0.0)))
    velocity = float(p.get("velocity", v.get("velocity", 1.0)))
    steps = int(p.get("svs_steps", 20))
    vib = float(p.get("svs_vibrato", 1.0))
    # the bank sings `up` semitones above the written notes and the pitch curve is moved back down inside the
    # synthesizer (the male voices: hanami-male; module docstring)
    up = int(v.get("sing_up", 0))
    hold = str(p.get("svs_hold", v.get("hold", "model")))  # "nucleus": held notes sustain the vowel (Bank.render)
    ro_vowels = p.get("ro_vowels", v.get("ro_vowels"))  # Romanian vowel overrides (lang_ro.g2p_ro; hanami-ro2)
    ro_cons = p.get("ro_consonants", v.get("ro_consonants"))  # Romanian consonant overrides (ș -> sh1)
    if ro_cons:
        ro_vowels = dict(ro_vowels or {}, **ro_cons)
    fric_min = p.get("fric_min_ms", v.get("fric_min_ms"))  # fricative minimum lengths, ms (FRIC_NUC_FLOOR)
    fric_db = float(p.get("fric_gain_db", v.get("fric_gain_db", 0.0)))  # frication-band lift, dB (fric_emphasis)
    fric_hp = float(p.get("fric_hp_hz", v.get("fric_hp_hz", 2500.0)))
    fric_names = set(p.get("fric_phonemes", v.get("fric_phonemes", list(fric_min or {}))))
    r_db = float(p.get("r_gain_db", v.get("r_gain_db", 0.0)))  # whole-band gain over the r phonemes, dB
    r_names = set(p.get("r_phonemes", v.get("r_phonemes", ["rr"])))
    # reference phoneme lengths per note (tools/vocal_ref.py; opt-in): `phon_ref` a file or inline JSON,
    # `phon_ref_fit` "scale" or "nucleus" (Bank.render ref_fit), `phon_ref_onset` 0-1: the share of the reference's
    # vowel-onset offset (its `onset_ms` against the engine's note) applied to the note's start
    pref = load_phon_ref(p.get("phon_ref"))
    ref_fit = str(p.get("phon_ref_fit", "scale"))
    ref_on = float(p.get("phon_ref_onset", 0.0))
    groups = _groups(p, notes)
    lang = str(p.get("lang") or v.get("lang") or "en")
    if lang != "en" and lang not in info.get("languages", ["en"]) + info.get("languages_mapped", []):
        _warn(f"voice {v['id']!r} (bank {bank_name}) has no {lang!r} data; languages: {info.get('languages', ['en'])}")
    y = np.zeros(total_n + SR, dtype=np.float32)
    rng = np.random.default_rng(seed)
    prev_end = -1e9
    fade_in = float(p.get("svs_fade_in_ms", 5.0))
    fade_out = float(p.get("svs_fade_out_ms", 5.0))
    breath_after = float(p.get("breath_after_s", 0.4))
    breath = float(p.get("inhale", 0.0)) > 0
    bank = None
    for ph in _phrases(notes, groups):
        ns = []
        for k, (tok, idx) in enumerate(ph):
            for j in idx:
                nt = notes[j]
                ns.append([nt["t0"] / SR * 1000, nt["n"] / SR * 1000, 69 + 12 * np.log2(nt["f"] / 440.0), k])
        ref_k = None
        if pref:  # the reference's lengths for each syllable of this phrase, keyed by its first note's index
            ref_k = [pref.get(idx[0]) for _, idx in ph]
            if ref_on:  # move each syllable's first note by a share of the reference's onset offset
                end0 = ns[-1][0] + ns[-1][1]
                firsts = {idx[0]: k for k, (_, idx) in enumerate(ph)}
                j = 0
                for k, (_, idx) in enumerate(ph):
                    for jj in idx:
                        e = pref.get(jj) if jj in firsts else None
                        if e and e.get("onset_ms") is not None:
                            lim = 0.4 * ns[j][1]
                            ns[j][0] += float(np.clip(ref_on * float(e["onset_ms"]), -lim, lim))
                        j += 1
                ns[-1][1] = end0 - ns[-1][0]
        for a, b in zip(ns, ns[1:]):  # legato: each note lasts to the next onset
            a[1] = b[0] - a[0]
        ns = [(a, d, int(round(m)), k) for a, d, m, k in ns]
        sh = float(rng.normal(0, jitter_ms)) if jitter_ms else 0.0
        ns = [(a + sh, d, m, k) for a, d, m, k in ns]
        words = [tok for tok, _ in ph]
        br = breath and (ns[0][0] - prev_end) / 1000 >= breath_after
        pseed = int(_key("seed", seed, words, ns)[:8], 16)
        key = _key(VERSION, bank_name, info.get("vocoder"), mode, mix, gender, velocity, steps, br, detune_cents,
                   words, [(round(a, 1), round(d, 1), m, k) for a, d, m, k in ns], pseed,
                   *(() if lang == "en" else ("lang", lang, LANG_VERSION)),
                   *(() if vib == 1.0 else ("vib", vib)),
                   *(() if not up else ("sing_up", up)),
                   *(() if hold == "model" else ("hold", hold, sorted(HOLD_CAP_MS.items()))),
                   *(() if not ro_vowels else ("ro_vowels", sorted(ro_vowels.items()))),
                   *(() if not fric_min else ("fric_min", sorted(fric_min.items()), FRIC_NUC_FLOOR)),
                   *(() if not fric_db else ("fric_gain", fric_db, fric_hp, sorted(fric_names))),
                   *(() if not r_db else ("r_gain", r_db, sorted(r_names))),
                   *(() if not (ref_k and any(ref_k)) else ("phon_ref", ref_fit, [(e or {}).get("ph") for e in ref_k],
                                                            [(e or {}).get("dur_ms") for e in ref_k])))
        path = os.path.join(PHRASES, key[:2], key + ".npz")
        if os.path.exists(path):
            z = np.load(path)
            wav, t0 = z["wav"], float(z["t0"])
        else:
            if bank is None:
                bank = Bank.get(bank_name, banks)
            phs = []
            done = {}
            prev = None  # last phoneme of the previous word in this phrase (Spanish connected-speech allophones)
            for wi, (word, si, n) in enumerate(words):
                if lang == "en":
                    if (word, n) not in done:
                        done[(word, n)] = bank.syllables(word, n)
                    phs.append(done[(word, n)][si])
                    continue
                if wi > 0 and si == 0:
                    prev = phs[-1][-1] if phs and phs[-1] else prev
                kk = (word, n, prev)
                if kk not in done:
                    done[kk] = (bank.syllables(word, n, lang, prev, ro_vowels) if ro_vowels
                                else bank.syllables(word, n, lang, prev))
                phs.append(done[kk][si])
            ph_ref = None
            if ref_k and any(ref_k):  # a reference entry counts only where its phonemes are the ones sung here
                ph_ref = []
                for k, e in enumerate(ref_k):
                    ok = e is not None and list(e.get("ph") or []) == list(phs[k]) and len(e["dur_ms"]) == len(phs[k])
                    if e is not None and not ok:
                        _warn(f"phon_ref: note {ph[k][1][0]} has {e.get('ph')} but sings {phs[k]}; not used")
                    ph_ref.append(e["dur_ms"] if ok else None)
            if up:  # sung `up` semitones higher (the bank's trained register), moved back down in the synthesizer
                wav, t0, phones = bank.render(phs, [(a, d, m + up, k) for a, d, m, k in ns], mode, pseed,
                                              steps=steps, gender=gender, velocity=velocity, breath=br,
                                              detune_cents=detune_cents, mix=mix, vibrato=vib, f0_shift=-float(up),
                                              hold=hold, fric_min=fric_min, ph_ref=ph_ref, ref_fit=ref_fit)
            else:
                wav, t0, phones = bank.render(phs, ns, mode, pseed, steps=steps, gender=gender, velocity=velocity,
                                              breath=br, detune_cents=detune_cents, mix=mix, vibrato=vib, hold=hold,
                                              fric_min=fric_min, ph_ref=ph_ref, ref_fit=ref_fit)
            if fric_db:
                wav = fric_emphasis(wav, t0, phones, fric_names, fric_db, fric_hp)
            if r_db:
                wav = fric_emphasis(wav, t0, phones, r_names, r_db, 0.0, ramp_ms=6.0)
            if os.environ.get("SPECTRE_SVS_PHONES"):  # debugging: the phone timings of each phrase, appended
                with open(os.environ["SPECTRE_SVS_PHONES"], "a") as f:
                    f.write(json.dumps({"t0": float(t0), "words": [w for w, _, _ in words],
                                        "phones": [(x, float(a), float(b)) for x, a, b, _, _ in phones]}) + "\n")
            os.makedirs(os.path.dirname(path), exist_ok=True)
            _atomic_save(path, lambda t: np.savez(open(t, "wb"), wav=wav, t0=t0))
        wav = wav.copy()
        fi = min(len(wav) // 4, int(fade_in / 1000 * SR))
        fo = min(len(wav) // 4, int(fade_out / 1000 * SR))
        if fi > 0:
            wav[:fi] *= np.linspace(0, 1, fi) ** 2
        if fo > 0:
            wav[-fo:] *= np.linspace(1, 0, fo) ** 2
        a = int(round(t0 / 1000 * SR))
        if a < 0:
            wav, a = wav[-a:], 0
        b = min(len(y), a + len(wav))
        if b > a:
            y[a:b] += wav[:b - a]
        prev_end = ns[-1][0] + ns[-1][1]
    return y[:total_n]


_NOTED = set()  # voices whose `status` note (voices.json) was printed in this process


def sing(p, notes, total_n):
    """singer.sing for `source: "svs"`: mono, or stereo (2, N) with a double (a second take: its own seeded pitch
    and timbre noise, its phrases moved by a few ms, a few cents off, panned opposite), levelled by singer._norm."""
    import singer as _singer
    p = dict(p)
    if "lyrics" in p and not p.get("_lyrics"):
        p["_lyrics"] = _singer.parse_lyrics(p["lyrics"])
    if not notes:
        return np.zeros(total_n, dtype=np.float32)
    v, _ = voice_spec(p)
    if v.get("status") and v["id"] not in _NOTED:
        _NOTED.add(v["id"])
        _warn(f"voice {v['id']!r}: {v['status']}")
    lo, hi = v.get("range_midi", [0, 127])
    out = [nt for nt in notes if not lo <= 69 + 12 * np.log2(nt["f"] / 440.0) <= hi]
    if out:
        _warn(f"{len(out)} of {len(notes)} notes are outside {v['id']}'s range "
              f"({v.get('range', '')}); transpose the line")
    seed = int(p.get("seed", 1))
    main = take(p, notes, total_n, _singer._seed("svs", seed, 0))
    norm = _singer._norm(main)
    dbl = float(p.get("double", 0.0))
    if dbl <= 0:
        return (main * norm).astype(np.float32)
    take2 = take(p, notes, total_n, _singer._seed("svs", seed, 1), jitter_ms=float(p.get("double_ms", 12)),
                 detune_cents=float(p.get("double_cents", 7)))
    sp_ = float(p.get("double_pan", 0.5))
    a = (sp_ + 1) * np.pi / 4
    b = (-sp_ + 1) * np.pi / 4
    L = main * np.cos(b) + dbl * take2 * np.cos(a)
    R = main * np.sin(b) + dbl * take2 * np.sin(a)
    return (np.stack([L, R]) / (1 + dbl) * norm).astype(np.float32)
