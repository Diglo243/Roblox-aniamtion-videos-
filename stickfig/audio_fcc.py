#!/usr/bin/env python3
"""Sound effects only (no background music) for FEAR vs COURAGE vs CONFIDENCE (3 x 12 s).
usage: audio_fcc.py out.wav"""
import sys
import numpy as np
from scipy.io import wavfile

import audio as A

A.DUR = 12.0
A.N = int(A.SR * A.DUR)
SR = A.SR
import audio_rope as R  # noqa: E402
import beam  # noqa: E402
import dive  # noqa: E402
import forest  # noqa: E402


def step(kind='metal', gain=1.0):
    n = int(0.14 * SR)
    t = np.arange(n) / SR
    if kind == 'metal':
        s = np.sin(2 * np.pi * 310 * t) * np.exp(-t * 30) * 0.5 + np.sin(2 * np.pi * 740 * t) * np.exp(-t * 45) * 0.25
        s += A.bp(A.rng.standard_normal(n), 300, 2500) * np.exp(-t * 50) * 0.5
    elif kind == 'rock':
        s = A.bp(A.rng.standard_normal(n), 250, 2600) * np.exp(-t * 40)
    else:  # dirt / leaves
        x = A.rng.standard_normal(n) * (A.rng.random(n) < 0.4)
        s = A.bp(x, 500, 4500) * np.exp(-t * 30) + A.lp(A.rng.standard_normal(n), 300) * np.exp(-t * 40) * 0.6
    return s * gain


def steps(b, xf, t0, t1, stride, kind, gain, pan):
    prev = None
    for i in range(int((t1 - t0) * 240)):
        t = t0 + i / 240
        k = int(xf(t) // (stride / 2))
        if prev is not None and k != prev:
            b.add(t, step(kind), gain, pan=pan)
        prev = k


def sea(dur):
    n = int(dur * SR)
    t = np.arange(n) / SR
    s = A.lp(A.rng.standard_normal(n), 700) * (0.5 + 0.5 * np.sin(2 * np.pi * 0.18 * t) ** 2)
    s += A.bp(A.rng.standard_normal(n), 1500, 5000) * 0.15 * np.sin(2 * np.pi * 0.18 * t + 0.6) ** 4
    return s * 0.6


def crickets(dur):
    n = int(dur * SR)
    t = np.arange(n) / SR
    out = np.zeros(n)
    for f, rate, ph in ((4300, 3.1, 0.0), (4700, 2.6, 1.3), (3900, 3.7, 2.1)):
        chirp = (np.sin(2 * np.pi * 38 * t) > 0) * (np.sin(2 * np.pi * rate * t + ph) > 0.55)
        out += np.sin(2 * np.pi * f * t) * chirp * 0.05
    return A.lp(out, 6000)


def growl(dur=1.4):
    n = int(dur * SR)
    t = np.arange(n) / SR
    f = 55 + 8 * np.sin(2 * np.pi * 5 * t)
    s = np.sign(np.sin(2 * np.pi * np.cumsum(f) / SR)) * 0.4
    s = A.lp(s, 400) + A.lp(A.rng.standard_normal(n), 250) * 0.6
    return s * np.sin(np.pi * t / dur) ** 2


def crackle(dur):
    n = int(dur * SR)
    x = A.rng.standard_normal(n) * (A.rng.random(n) < 0.004)
    return A.hp(x, 1500) * 0.8 + A.bp(A.rng.standard_normal(n), 200, 800) * 0.08


def finish(b):
    mix = b.x
    fo = int(0.5 * SR)
    mix[-fo:] *= np.linspace(1, 0, fo)[:, None] ** 2
    return np.tanh(mix / (np.max(np.abs(mix)) + 1e-9) * 1.3) * 0.9


def beam_bus():
    b = A.Bus()
    b.add(0, R.wind(12.0), 0.8)
    steps(b, beam.conf_x, 2.5, 6.7, beam.STRIDE, 'metal', 0.45, 0.2)
    steps(b, beam.cour_x, 3.3, 8.2, beam.STRIDE * 0.8, 'metal', 0.4, -0.1)
    steps(b, beam.fear_x, 3.0, 5.9, beam.STRIDE * 0.6, 'rock', 0.35, -0.5)
    for a, _ in beam.PAUSES:
        b.add(a, R.creak(), 0.6, pan=-0.1)
        b.add(a + 0.05, A.whoosh(0.4), 0.35)
    b.add(4.1, A.tick(1800), 0.25, pan=-0.5)
    b.add(5.45, A.tick(1800), 0.25, pan=-0.1)
    b.add(8.2, A.whoosh(0.4), 0.45)
    b.add(8.6, A.impact(0.8, 42), 0.75)
    b.add(8.6, A.thud(0.7), 0.6)
    b.add(8.65, A.shimmer(1.2), 0.55)
    b.add(10.0, A.shimmer(1.4), 0.45)
    b.add(11.25, A.whoosh(0.6), 0.3)
    return finish(b)


def dive_bus():
    b = A.Bus()
    b.add(0, sea(12.0), 0.9)
    b.add(0, R.wind(12.0), 0.35)
    steps(b, lambda t: 330 + 215 * np.clip((t - 2.5) / 0.45, 0, 1), 2.5, 2.95, 200, 'rock', 0.35, 0.3)
    steps(b, lambda t: 330 + 200 * np.clip((t - 2.5) / 0.7, 0, 1), 2.5, 3.2, 170, 'rock', 0.3, 0.0)
    steps(b, lambda t: 330 + 185 * np.clip((t - 2.5) / 1.0, 0, 1), 2.5, 3.5, 150, 'rock', 0.3, -0.3)
    for i in range(5):
        b.add(4.5 + i * 0.1, step('rock'), 0.45)
    b.add(dive.C_T0, A.whoosh(0.5), 0.35, pan=0.3)
    b.add(dive.C_SPLASH, A.splash(0.8, 0.6), 0.6, pan=0.3)
    b.add(dive.C_SPLASH, A.plop(), 0.4, pan=0.3)
    for k, t0 in enumerate((3.35, 3.75, 4.15)):
        b.add(t0, A.tick(1600 + 200 * k), 0.35)
    b.add(4.6, A.tick(2600), 0.4)
    b.add(dive.K_T0, R.fall_whistle(0.9), 0.5)
    b.add(dive.K_SPLASH, A.splash(1.5, 1.3), 1.0)
    b.add(dive.K_SPLASH, A.impact(0.7, 40), 0.6)
    b.add(4.75, A.tick(1500), 0.25, pan=-0.3)
    b.add(5.4, A.thud(0.3), 0.35, pan=-0.3)
    b.add(8.5, A.impact(0.6, 44), 0.6)
    b.add(8.55, A.shimmer(1.2), 0.55)
    b.add(9.9, A.shimmer(1.4), 0.45)
    b.add(11.25, A.whoosh(0.6), 0.3)
    return finish(b)


def forest_bus():
    b = A.Bus()
    b.add(0, crickets(12.0) * (1 - 0.0), 0.6)
    b.add(0, R.wind(12.0), 0.3)
    b.add(0, crackle(9.6), 0.35, pan=-0.1)
    steps(b, forest.conf_x, 2.5, 6.9, forest.STRIDE, 'dirt', 0.4, 0.2)
    steps(b, forest.cour_x, 3.2, 9.0, forest.STRIDE * 0.85, 'dirt', 0.35, 0.0)
    steps(b, forest.fear_x, 2.6, 4.6, forest.STRIDE * 0.6, 'dirt', 0.35, -0.4)
    b.add(0.9, growl(1.6), 0.6, pan=0.4)
    b.add(3.4, growl(1.2), 0.7, pan=0.3)
    b.add(3.45, A.whoosh(0.4), 0.35, pan=-0.4)
    b.add(3.5, A.tick(1800), 0.25, pan=-0.4)
    b.add(4.95, growl(1.3), 0.55, pan=0.3)
    b.add(5.05, A.tick(1800), 0.25)
    b.add(forest.REVEAL, A.shimmer(1.6), 0.7)
    b.add(forest.REVEAL + 0.15, A.shimmer(1.2), 0.4, pan=0.3)
    b.add(9.0, A.impact(0.5, 46), 0.5)
    b.add(9.55, A.whoosh(0.7), 0.5)
    b.add(10.2, A.shimmer(1.4), 0.4)
    return finish(b)


def main():
    out = sys.argv[1]
    mix = np.concatenate([beam_bus(), dive_bus(), forest_bus()])
    wavfile.write(out, SR, (mix * 32767).astype(np.int16))
    print('audio', out, len(mix) / SR)


if __name__ == '__main__':
    main()
