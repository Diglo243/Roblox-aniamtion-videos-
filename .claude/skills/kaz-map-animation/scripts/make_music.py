#!/usr/bin/env python3
"""Lit musical doux et original (nappe d'accords + arpège léger), synthétisé : aucun droit d'auteur."""
import sys, numpy as np, wave

dur = float(sys.argv[1]) if len(sys.argv) > 1 else 90
sr, bpm = 44100, 92
beat = 60 / bpm
n = int(dur * sr); t = np.arange(n) / sr
# Am – F – C – G, 2 mesures (8 temps) par accord
chords = [[57, 60, 64], [53, 57, 60], [48, 55, 60], [55, 59, 62]]
f = lambda m: 440 * 2 ** ((m - 69) / 12)
out = np.zeros(n)
bar = 8 * beat
for k in range(int(dur / bar) + 1):
    t0 = k * bar; ch = chords[k % 4]
    i0, i1 = int(t0 * sr), min(n, int((t0 + bar + 1.0) * sr))
    if i0 >= n: break
    tt = t[i0:i1] - t0
    env = np.minimum(1, tt / 1.2) * np.exp(-np.maximum(0, tt - bar) * 3)
    for m in ch + [ch[0] - 12]:
        out[i0:i1] += 0.12 * env * (np.sin(2 * np.pi * f(m) * tt) + 0.3 * np.sin(2 * np.pi * f(m) * 2.003 * tt))
    # arpège doux (une note par demi-temps)
    for j in range(16):
        a0 = t0 + j * beat / 2; ia = int(a0 * sr); ib = min(n, ia + int(0.6 * sr))
        if ia >= n: break
        ta = t[ia:ib] - a0; m = ch[j % 3] + 12
        out[ia:ib] += 0.05 * np.exp(-ta * 6) * np.sin(2 * np.pi * f(m) * ta)
# filtre passe-bas simple + fondu entrée/sortie
k = 12; out = np.convolve(out, np.ones(k) / k, 'same')
fade = np.minimum(1, np.minimum(t / 1.5, (dur - t) / 2.5))
out *= fade / (np.abs(out).max() + 1e-9) * 0.5
st = np.stack([out, np.roll(out, 300)], 1)
with wave.open('music.wav', 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(sr)
    w.writeframes((st * 32767).astype(np.int16).tobytes())
print('music.wav', dur, 's')
