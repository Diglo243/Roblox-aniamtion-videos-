#!/usr/bin/env python3
"""Music (S0N6F0RMYD34TH, ultra slowed: drop on Wisdom's arrival) + sound effects for WHO CROSSES SAFELY? (36 s).
usage: audio_wisdom.py music.mp3 out.wav"""
import subprocess
import sys
import numpy as np
from scipy.io import wavfile

import audio as A

A.DUR = 36.0
A.N = int(A.SR * A.DUR)
SR = A.SR
import wisdom as W  # noqa: E402

A.DUR = 36.0
A.N = int(A.SR * A.DUR)

MUSIC_DROP = 29.6            # drop of S0N6F0RMYD34TH (ultra slowed), in seconds
OFFSET = MUSIC_DROP - W.ARRIVE


def load_music(path):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-ss', '%.3f' % OFFSET, '-t', '%.3f' % A.DUR, '-i', path,
                          '-ac', '2', '-ar', str(SR), '-f', 's16le', '-'], capture_output=True, check=True).stdout
    m = np.frombuffer(raw, np.int16).astype(np.float64).reshape(-1, 2) / 32768
    out = np.zeros((A.N, 2))
    out[:len(m)] = m[:A.N]
    return out


def step(gain=1.0):
    n = int(0.09 * SR)
    t = np.arange(n) / SR
    return (A.lp(A.rng.standard_normal(n), 900) * np.exp(-t * 45) + np.sin(2 * np.pi * 90 * t) * np.exp(-t * 40) * 0.5) * gain


def stone_land():
    """foot on a stepping stone: low knock + grit"""
    n = int(0.16 * SR)
    t = np.arange(n) / SR
    return np.sin(2 * np.pi * 120 * t) * np.exp(-t * 30) * 0.8 + A.bp(A.rng.standard_normal(n), 900, 4000) * np.exp(-t * 50) * 0.35


def stroke():
    """one swimming stroke"""
    n = int(0.35 * SR)
    t = np.arange(n) / SR
    return A.bp(A.rng.standard_normal(n), 300, 2500) * np.sin(np.pi * t / 0.35) ** 2 * 0.5


def blip(f):
    n = int(0.07 * SR)
    t = np.arange(n) / SR
    return np.sin(2 * np.pi * f * t) * np.exp(-t * 60) * 0.5


def river():
    n = A.N
    t = np.arange(n) / SR
    s = A.lp(A.rng.standard_normal(n), 700) * (0.8 + 0.2 * np.sin(2 * np.pi * 0.23 * t))
    s += A.bp(A.rng.standard_normal(n), 2000, 6000) * 0.12
    return s * 0.35


def hop_lands(t0, seq, x0=W.I_X0, dur=0.32, pause=0.1):
    out, x, tt = [], x0, t0
    for x1 in seq:
        d = dur * (1.0 if abs(x1 - x) < 120 else 1.45)
        out.append((tt, tt + d))
        x = x1
        tt += d + pause
    return out


def walk(b, t0, t1, every=0.3, gain=0.3, pan=0.0, stick=False):
    t, k = t0 + 0.05, 0
    while t < min(t1, 36.0):
        b.add(t, step(), gain, pan=pan)
        if stick and k % 2 == 0:
            b.add(t + 0.12, A.wood(260), 0.25, pan=pan)
        t += every
        k += 1


def sfx():
    b = A.Bus()
    S = W.STONES
    # INTELLIGENCE: calculating, two failed tries, the third try
    for i in range(10):
        b.add(0.95 + i * 0.19, blip(1800 + 300 * (i % 4)), 0.22, pan=-0.2)
    for i in range(5):
        b.add(6.95 + i * 0.16, blip(2000 + 250 * (i % 3)), 0.22, pan=-0.2)
    for i in range(6):
        b.add(25.35 + i * 0.17, blip(1900 + 300 * (i % 3)), 0.22)
    for t0, seq in ((3.0, S[:3]), (7.8, [S[0], S[1], S[3], S[4]]), (W.I_RUN3, [S[0], S[1], S[3], S[5], 905.0])):
        for a, l in hop_lands(t0, seq):
            b.add(a, A.whoosh(0.22, 0.4), 0.25)
            b.add(l, stone_land(), 0.45)
    for tf in (W.I_FALL1, W.I_FALL2):
        b.add(tf, A.crack(), 0.5)
        b.add(tf + 0.1, A.splash(1.0, 1.1), 0.9)
        b.add(tf + 0.15, A.impact(0.6, 42), 0.6)
        b.add(tf + 0.15, A.tick(900), 0.5)
        for k in np.arange(tf + 1.35, tf + 3.2, 0.42):
            b.add(k, stroke(), 0.45)
        b.add(tf + 3.4, A.splash(0.5, 0.5), 0.4)        # climbs out, dripping
        b.add(tf + 3.75, A.thud(0.4), 0.4)
    # EXPERIENCE: stick taps, careful hops, the walk to the far bank
    walk(b, 12.0, 12.6, 0.28, 0.25, pan=0.1, stick=True)
    for t_tap, si, xn, h0, h1 in W.E_PLAN:
        b.add(t_tap, A.wood(300 if si in W.FAKE else 220), 0.55)
        if si in W.FAKE:
            b.add(t_tap + 0.05, A.plop(), 0.35)
            b.add(t_tap + 0.1, A.tick(1100), 0.3)
        b.add(h0, A.whoosh(0.25, 0.4), 0.25)
        b.add(h1, stone_land(), 0.45)
    walk(b, 17.0, W.E_ARRIVE, 0.3, 0.25, pan=0.2, stick=True)
    b.add(W.E_ARRIVE + 0.4, A.thud(0.35), 0.3, pan=0.25)
    # WISDOM: notes (what it learns by watching), stands, crosses on the notes
    for kind, si, t0 in W.NOTES:
        if kind == 'x':
            b.add(t0, A.tick(700), 0.4, pan=-0.3)
            b.add(t0 + 0.04, A.tick(520), 0.35, pan=-0.3)
        else:
            b.add(t0, A.bell(1568, 0.5), 0.22, pan=-0.3)
    b.add(19.4, A.whoosh(0.4), 0.3, pan=-0.3)
    walk(b, 20.0, 20.6, 0.2, 0.3, pan=-0.3)
    for h0, h1, xn in W.W_PLAN:
        b.add(h0, A.whoosh(0.22, 0.4), 0.3)
        b.add(h1, stone_land(), 0.5)
        b.add(h1, A.bell(2093, 0.4), 0.12)
    b.add(W.ARRIVE, A.impact(1.0, 40), 1.0)
    b.add(W.ARRIVE, A.crack(), 0.5)
    b.add(W.ARRIVE + 0.05, A.shimmer(1.6), 0.8)
    walk(b, 24.4, 25.0, 0.2, 0.25, pan=0.3)
    # the lesson, the question
    b.add(W.TEXT1, A.impact(0.7, 42), 0.6)
    b.add(W.TEXT1 + 0.8, A.impact(0.8, 40), 0.7)
    b.add(W.TEXT1 + 0.85, A.shimmer(1.2), 0.5)
    b.add(29.6, blip(2400), 0.3)
    b.add(33.2, A.whoosh(0.5), 0.45)
    b.add(33.25, A.impact(0.8, 40), 0.7)
    b.add(33.3, A.shimmer(1.2), 0.45)
    # all three walk off to the very end
    walk(b, W.LEAVE['wis'], 36.0, 0.3, 0.3, pan=0.1)
    walk(b, W.LEAVE['exp'], 36.0, 0.34, 0.25, pan=0.3, stick=True)
    walk(b, W.LEAVE['int'], 36.0, 0.28, 0.25, pan=-0.1)
    return b.x


def main():
    music, out = sys.argv[1], sys.argv[2]
    m = load_music(music)
    s = sfx()
    s = s / (np.max(np.abs(s)) + 1e-9)
    r = river()
    mix = m * 0.55 + s * 0.85 + r[:, None] * 0.12
    fo = int(0.65 * SR)
    mix[-fo:] *= np.linspace(1, 0, fo)[:, None] ** 2
    mix = np.tanh(mix * 0.9)
    wavfile.write(out, SR, (mix / (np.max(np.abs(mix)) + 1e-9) * 0.95 * 32767).astype(np.int16))
    print('audio', out, len(mix) / SR, 'music offset %.2f s' % OFFSET)


if __name__ == '__main__':
    main()
