#!/usr/bin/env python3
"""Sound effects only (no background music) for WHO LASTS 365 DAYS? (12 s)."""
import math
import sys
import numpy as np
from scipy.io import wavfile

import audio as A

A.DUR = 12.0
A.N = int(A.SR * A.DUR)
SR = A.SR
import rope  # noqa: E402


def wind(dur):
    n = int(dur * SR)
    t = np.arange(n) / SR
    s = A.bp(A.rng.standard_normal(n), 150, 900) * (0.6 + 0.4 * np.sin(2 * np.pi * 0.23 * t) * np.sin(2 * np.pi * 0.07 * t + 1))
    return s * 0.5


def creak():
    n = int(0.35 * SR)
    t = np.arange(n) / SR
    f = 220 + 60 * np.sin(2 * np.pi * 3 * t)
    s = np.sign(np.sin(2 * np.pi * np.cumsum(f) / SR)) * 0.3
    return A.bp(s, 300, 1800) * np.sin(np.pi * t / 0.35) ** 2


def grip():
    n = int(0.09 * SR)
    t = np.arange(n) / SR
    return A.bp(A.rng.standard_normal(n), 600, 3500) * np.exp(-t * 45)


def fall_whistle(dur=1.0):
    n = int(dur * SR)
    t = np.arange(n) / SR
    f = 900 * np.exp(-t * 1.2)
    s = np.sin(2 * np.pi * np.cumsum(f) / SR) * 0.15 + A.bp(A.rng.standard_normal(n), 500, 2500) * 0.5
    return s * np.exp(-t * 2.2) * np.minimum(1, t / 0.05)


def main():
    out = sys.argv[1]
    b = A.Bus()
    w = wind(12.0)
    w *= np.clip(np.linspace(0, 12, len(w)) / 0.3, 0, 1)[:]
    b.add(0, w, 0.8)
    # pebble bouncing down
    for i, g in enumerate((0.3, 0.55, 0.85, 1.2)):
        b.add(g, A.wood(900 - i * 120), 0.35 * (1 - i * 0.2), pan=-0.3)
    for g in (0.9, 3.1, 5.6, 7.0):
        b.add(g, creak(), 0.35, pan=0.2)
    rain = A.rain(6.0)
    env = np.clip(np.minimum(np.linspace(0, 6, len(rain)) / 0.5, (6 - np.linspace(0, 6, len(rain))) / 1.2), 0, 1)
    b.add(2.4, rain * env, 0.9)
    b.add(rope.DROP, A.thunder(3.0), 0.9)
    b.add(6.3, A.thunder(2.5), 0.6)
    b.add(3.62, A.crack() * 0.3, 0.5, pan=-0.6)
    b.add(rope.DROP + 0.02, fall_whistle(1.1), 0.8, pan=-0.6)
    # hand-over-hand grips, synced to the climb progress
    for name, fn, pan in (('obs', rope.obs_c, 0.6), ('dis', rope.dis_c, 0.0)):
        prev = 0
        for i in range(int(12 * 120)):
            g = i / 120
            c = fn(g)
            k = math.floor(c * 2)
            if k != prev:
                b.add(g, grip(), 0.45 if name == 'obs' else 0.35, pan=pan)
                prev = k
    # day counter ticks
    last = None
    for i in range(int((8.0 - 2.55) * 30)):
        g = 2.55 + i / 30
        x = (g - 2.55) / 5.45
        e = 4 * x ** 3 if x < .5 else 1 - (-2 * x + 2) ** 3 / 2
        d = 1 + int(round(364 * e))
        if d != last and i % 2 == 0:
            b.add(g, A.tick(2600), 0.12)
            last = d
    b.add(7.6, A.thud(0.6), 0.5, pan=0.6)
    b.add(8.45, A.impact(0.9, 40), 0.8)
    b.add(8.45, A.shimmer(1.2), 0.6)
    b.add(10.05, A.thud(0.5), 0.45)
    b.add(11.25, A.whoosh(0.6), 0.3)
    mix = b.x
    fo = int(0.6 * SR)
    mix[-fo:] *= np.linspace(1, 0, fo)[:, None] ** 2
    mix = np.tanh(mix / (np.max(np.abs(mix)) + 1e-9) * 1.3) * 0.9
    wavfile.write(out, SR, (mix * 32767).astype(np.int16))
    print('audio', out)


if __name__ == '__main__':
    main()
