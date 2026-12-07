#!/usr/bin/env python3
"""Offline word aligner that needs no ASR model (aeneas-style).

1. The script is synthesised word by word with espeak-ng (French), so the start of every word in
   the synthetic audio is known exactly.
2. MFCC features of the synthetic and the real voice-over are aligned with DTW.
3. Each synthetic word start is mapped through the warping path onto the real audio, then snapped
   to the nearest speech onset when one is close (pauses make reliable anchors).

usage: python3 director/tts_align.py voice.mp3 script.txt
"""
import os
import subprocess
import sys
import tempfile

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import audio_align as A  # noqa: E402

SR = 16000
HOP = 0.02  # 20 ms frames


def _espeak(text, path, speed):
    subprocess.run(["espeak-ng", "-v", "fr", "-s", str(speed), "-w", path, text], check=True,
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)


def synth_words(words, speed=175):
    """Synthesise every word; returns (audio, starts, ends) with pauses after punctuation."""
    import soundfile as sf
    chunks, starts, ends, t = [], [], [], 0.0
    with tempfile.TemporaryDirectory() as td:
        for i, w in enumerate(words):
            p = os.path.join(td, f"{i}.wav")
            txt = w["word"].replace("'", "'")
            _espeak(txt, p, speed)
            x, sr = sf.read(p, dtype="float32")
            if x.ndim > 1:
                x = x.mean(1)
            if sr != SR:
                import librosa
                x = librosa.resample(x, orig_sr=sr, target_sr=SR)
            # trim espeak's own leading/trailing silence
            nz = np.where(np.abs(x) > 0.01)[0]
            x = x[nz[0]: nz[-1] + 1] if len(nz) else x[:1]
            starts.append(t)
            chunks.append(x)
            t += len(x) / SR
            ends.append(t)
            gap = 0.32 if any(c in w["punct"] for c in ".!?…") else 0.16 if any(c in w["punct"] for c in ",;:") else 0.0
            if gap:
                chunks.append(np.zeros(int(gap * SR), np.float32))
                t += gap
    return np.concatenate(chunks), np.array(starts), np.array(ends)


def feats(x):
    import librosa
    hop = int(SR * HOP)
    m = librosa.feature.mfcc(y=x, sr=SR, n_mfcc=20, hop_length=hop, n_fft=512, n_mels=40, fmin=60, fmax=7000)
    m = m[1:]  # drop energy
    d = librosa.feature.delta(m)
    f = np.vstack([m, d])
    f = (f - f.mean(1, keepdims=True)) / (f.std(1, keepdims=True) + 1e-6)
    e = librosa.feature.rms(y=x, hop_length=hop, frame_length=512)[0]
    e = np.log(e + 1e-5)
    e = (e - e.mean()) / (e.std() + 1e-6)
    return np.vstack([f, 2.0 * e[None, : f.shape[1]]])


def dtw_map(fs, fr):
    """Return a function mapping synthetic frame index -> real frame index."""
    import librosa
    n, m = fs.shape[1], fr.shape[1]
    # banded DTW: the speaking rates differ, but not by more than ~40 % locally
    C = librosa.sequence.dtw(X=fs, Y=fr, metric="cosine", backtrack=True, global_constraints=True, band_rad=0.18)
    wp = C[1][::-1]
    xs, ys = wp[:, 0], wp[:, 1]
    # for each synthetic frame, the mean matched real frame
    out = np.zeros(n)
    for i in range(n):
        sel = ys[xs == i]
        out[i] = sel.mean() if len(sel) else np.nan
    idx = np.arange(n)
    ok = ~np.isnan(out)
    out = np.interp(idx, idx[ok], out[ok])
    return lambda f: float(np.interp(f, idx, out))


def onsets_from_vad(speech):
    return np.array([s for s, _ in speech])


def align(audio_path, script_text, speed=175):
    import soundfile  # noqa: F401  (fail early if missing)
    words = A.tokenize_script(script_text)
    real = A.load_pcm(audio_path)
    duration = len(real) / SR
    speech, pauses = A.vad(real)
    v0 = speech[0][0] if speech else 0.0
    v1 = speech[-1][1] if speech else duration
    syn, s_st, s_en = synth_words(words, speed)
    # align only the voiced part of the real audio (leading/trailing silence would bias the DTW)
    seg = real[int(v0 * SR): int(v1 * SR)]
    fmap = dtw_map(feats(syn), feats(seg))
    starts = np.array([v0 + fmap(s / HOP) * HOP for s in s_st])
    ends = np.array([v0 + fmap(e / HOP) * HOP for e in s_en])
    # snap starts to a speech onset after a pause when one is within 0.25 s
    ons = onsets_from_vad(speech)
    for i in range(len(starts)):
        if i == 0 or words[i - 1]["punct"]:
            k = np.argmin(np.abs(ons - starts[i]))
            if abs(ons[k] - starts[i]) < 0.25:
                starts[i] = ons[k]
    starts = np.maximum.accumulate(starts)
    for i in range(len(words)):
        e = ends[i]
        if i + 1 < len(words):
            e = min(max(e, starts[i] + 0.06), starts[i + 1] if starts[i + 1] > starts[i] else e)
        words[i]["start"], words[i]["end"] = round(float(starts[i]), 3), round(float(max(e, starts[i] + 0.06)), 3)
    return {"duration": duration, "method": "tts-dtw", "speech": speech, "pauses": pauses,
            "voice_start": v0, "voice_end": v1, "words": words}


if __name__ == "__main__":
    a = align(sys.argv[1], open(sys.argv[2], encoding="utf-8").read())
    for w in a["words"][:40]:
        print(f'{w["start"]:7.2f} {w["end"]:7.2f} {w["word"]}{w["punct"]}')
