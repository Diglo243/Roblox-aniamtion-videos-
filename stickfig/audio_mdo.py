#!/usr/bin/env python3
"""Sound effects only (no background music) for MOTIVATION vs DISCIPLINE vs OBSESSION (3 x 12 s).
usage: audio_mdo.py rope.wav out.wav   (rope.wav comes from audio_rope.py)"""
import sys
import numpy as np
from scipy.io import wavfile

import audio as A

A.DUR = 12.0
A.N = int(A.SR * A.DUR)
SR = A.SR
import audio_rope as R  # noqa: E402
import lake  # noqa: E402
import dig  # noqa: E402


def snow_step(gain=1.0):
    n = int(0.11 * SR)
    t = np.arange(n) / SR
    x = A.rng.standard_normal(n) * (A.rng.random(n) < 0.35)
    return A.bp(x, 900, 5000) * np.exp(-t * 35) * gain


def clink(f=1900):
    n = int(0.25 * SR)
    t = np.arange(n) / SR
    s = (np.sin(2 * np.pi * f * t) + 0.5 * np.sin(2 * np.pi * f * 2.7 * t)) * np.exp(-t * 28)
    return s * 0.35 + A.bp(A.rng.standard_normal(n), 300, 2500) * np.exp(-t * 30) * 0.6


def rubble(dur=0.5):
    n = int(dur * SR)
    t = np.arange(n) / SR
    x = A.rng.standard_normal(n) * (A.rng.random(n) < 0.05)
    return A.lp(x, 2500) * np.exp(-t * 6) * 1.5


def finish(b):
    mix = b.x
    fo = int(0.5 * SR)
    mix[-fo:] *= np.linspace(1, 0, fo)[:, None] ** 2
    return np.tanh(mix / (np.max(np.abs(mix)) + 1e-9) * 1.3) * 0.9


def lake_bus():
    b = A.Bus()
    b.add(0, R.wind(12.0), 0.7)
    # footsteps
    for who, xf, pan, g in (('mot', lake.mot_x, -0.5, 0.55), ('dis', lake.dis_x, 0.0, 0.45), ('obs', lake.obs_x, 0.5, 0.45)):
        prev = None
        for i in range(int(9.3 * 240)):
            t = i / 240
            x = xf(t)
            if who == 'mot' and t > 4.4:
                break
            k = int(x // (95 if who != 'mot' or t < 2.5 else 150))
            if k != prev and prev is not None:
                b.add(t, snow_step(), g, pan=pan)
            prev = k
    for g in (3.65, 3.9, 4.15):
        b.add(g, R.creak(), 0.5, pan=-0.5)
    b.add(4.38, A.crack(), 0.9, pan=-0.5)
    b.add(4.42, A.splash(1.5, 1.3), 1.0, pan=-0.5)
    b.add(4.42, A.thud(0.7), 0.6)
    last = None
    for i in range(int((8.6 - 2.55) * 30)):
        t = 2.55 + i / 30
        n = 1 + int(round(79 * (t - 2.55) / 6.05))
        if n != last and i % 2 == 0:
            b.add(t, A.tick(2600), 0.12)
            last = n
    b.add(7.7, A.thud(0.5), 0.5, pan=0.5)
    b.add(8.55, A.impact(0.8, 42), 0.75)
    b.add(8.55, A.shimmer(1.2), 0.55)
    b.add(9.3, A.thud(0.5), 0.45)
    b.add(11.25, A.whoosh(0.6), 0.3)
    return finish(b)


def dig_bus():
    b = A.Bus()
    for i, g in enumerate((0.4, 1.3)):
        b.add(g, rubble(0.6), 0.4, pan=0.2 - i * 0.4)
    for who, pan in (('mot', -0.6), ('dis', 0.0), ('obs', 0.6)):
        per = dig.PERIOD[who]
        end = 2.95 if who == 'mot' else dig.BREAK[who]
        k = 0
        while True:
            t = 2.5 + (k + 0.45) * per
            if t >= end:
                break
            b.add(t, clink(1700 + 300 * (hash(who) % 3)), 0.5 if who != 'mot' else 0.6, pan=pan)
            if k % 3 == 0:
                b.add(t + 0.02, rubble(0.35), 0.3, pan=pan)
            k += 1
    b.add(3.55, A.thud(0.4), 0.45, pan=-0.6)
    last = None
    for i in range(int((8.45 - 2.55) * 30)):
        t = 2.55 + i / 30
        d = 1 + int(round(299 * (t - 2.55) / 5.9))
        if d != last and i % 2 == 0:
            b.add(t, A.tick(2600), 0.1)
            last = d
    b.add(8.45, A.crack(), 0.9, pan=0.6)
    b.add(8.45, A.impact(0.9, 40), 0.85)
    b.add(8.45, rubble(1.0), 0.8, pan=0.6)
    b.add(8.5, A.shimmer(1.2), 0.55)
    b.add(8.9, A.crack(), 0.6)
    b.add(8.9, A.thud(0.6), 0.6)
    b.add(9.6, A.impact(0.6, 34), 0.6)
    b.add(10.0, A.shimmer(1.4), 0.5)
    return finish(b)


def main():
    rope_path, out = sys.argv[1], sys.argv[2]
    _, r = wavfile.read(rope_path)
    r = r.astype(np.float64) / 32767
    mix = np.concatenate([r[:A.N], lake_bus(), dig_bus()])
    wavfile.write(out, SR, (mix * 32767).astype(np.int16))
    print('audio', out, len(mix) / SR)


if __name__ == '__main__':
    main()
