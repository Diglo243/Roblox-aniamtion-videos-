#!/usr/bin/env python3
"""Synthesised dark bass-heavy music bed + frame-synced SFX for NOW vs LATER (33 s)."""
import sys
import numpy as np
from scipy import signal
from scipy.io import wavfile

SR = 48000
DUR = 33.0
N = int(SR * DUR)
rng = np.random.default_rng(42)
BPM = 128
BEAT = 60 / BPM


def tt(n):
    return np.arange(n) / SR


def env(n, a=0.005, d=0.3):
    t = tt(n)
    e = np.minimum(1, t / max(a, 1e-4)) * np.exp(-t / d)
    return e


def lp(x, fc, order=2):
    b, a = signal.butter(order, min(fc / (SR / 2), 0.99), 'low')
    return signal.lfilter(b, a, x)


def hp(x, fc, order=2):
    b, a = signal.butter(order, min(fc / (SR / 2), 0.99), 'high')
    return signal.lfilter(b, a, x)


def bp(x, lo, hi, order=2):
    b, a = signal.butter(order, [lo / (SR / 2), min(hi / (SR / 2), .99)], 'band')
    return signal.lfilter(b, a, x)


class Bus:
    def __init__(self):
        self.x = np.zeros((N, 2))

    def add(self, t0, sig, gain=1.0, pan=0.0):
        i = int(t0 * SR)
        if i >= N or i + len(sig) <= 0:
            return
        if i < 0:
            sig = sig[-i:]
            i = 0
        sig = sig[:N - i]
        l, r = np.sqrt(0.5 * (1 - pan)), np.sqrt(0.5 * (1 + pan))
        self.x[i:i + len(sig), 0] += sig * gain * l * 1.414
        self.x[i:i + len(sig), 1] += sig * gain * r * 1.414


# ------------------------------------------------------------------ instruments
def kick(dur=0.45):
    n = int(dur * SR)
    t = tt(n)
    f = 45 + 110 * np.exp(-t * 28)
    ph = 2 * np.pi * np.cumsum(f) / SR
    s = np.sin(ph) * np.exp(-t * 7)
    s += 0.25 * hp(rng.standard_normal(n), 2000) * np.exp(-t * 90)
    return np.tanh(s * 1.6)


def sub808(freq, dur):
    n = int(dur * SR)
    t = tt(n)
    f = freq * (1 + 0.6 * np.exp(-t * 30))
    ph = 2 * np.pi * np.cumsum(f) / SR
    s = np.sin(ph) * np.minimum(1, t / 0.004) * np.exp(-t * 1.4)
    s *= np.clip((dur - t) / 0.05, 0, 1)
    return np.tanh(s * 2.2) * 0.8


def hat(dur=0.05, open_=False):
    n = int((0.25 if open_ else dur) * SR)
    s = hp(rng.standard_normal(n), 7000) * np.exp(-tt(n) * (14 if open_ else 70))
    return s * 0.5


def clap():
    n = int(0.3 * SR)
    t = tt(n)
    e = np.exp(-t * 18) + 0.6 * np.exp(-np.maximum(t - 0.012, 0) * 40) * (t > .012) + 0.5 * np.exp(-np.maximum(t - 0.024, 0) * 40) * (t > .024)
    return bp(rng.standard_normal(n), 900, 3500) * e * 0.6


def pad_note(freq, dur):
    n = int(dur * SR)
    t = tt(n)
    s = np.zeros(n)
    for det in (-0.12, 0.0, 0.11):
        f = freq * 2 ** (det / 12)
        for h in range(1, 9):
            s += np.sin(2 * np.pi * f * h * t + h * 1.3) / h
    s = lp(s, 900)
    a = np.minimum(1, t / 0.6) * np.minimum(1, (dur - t) / 0.6).clip(0, 1)
    return s * a * 0.05


def bell(freq, dur=1.2):
    n = int(dur * SR)
    t = tt(n)
    s = (np.sin(2 * np.pi * freq * t) + 0.4 * np.sin(2 * np.pi * freq * 2.76 * t) * np.exp(-t * 3)
         + 0.2 * np.sin(2 * np.pi * freq * 5.4 * t) * np.exp(-t * 6))
    return s * np.exp(-t * 2.8) * np.minimum(1, t / 0.003)


def noise_sweep(dur, f0, f1, gain=1.0, rise=True):
    n = int(dur * SR)
    t = tt(n)
    x = rng.standard_normal(n)
    out = np.zeros(n)
    blocks = 40
    for b in range(blocks):
        i0, i1 = b * n // blocks, (b + 1) * n // blocks
        fc = f0 * (f1 / f0) ** (b / blocks)
        out[i0:i1] = bp(x[max(0, i0 - 2000):i1], fc * 0.7, fc * 1.4)[-(i1 - i0):]
    e = (t / dur) ** 2 if rise else np.exp(-t * 4 / dur)
    return out * e * gain


def whoosh(dur=0.35, gain=0.6):
    n = int(dur * SR)
    t = tt(n)
    e = np.sin(np.pi * t / dur) ** 2
    return noise_sweep(dur, 300, 2500, 1, rise=True) * 0 + bp(rng.standard_normal(n), 400, 3000) * e * gain


def impact(gain=1.0, low=50):
    n = int(1.6 * SR)
    t = tt(n)
    f = low + 90 * np.exp(-t * 18)
    ph = 2 * np.pi * np.cumsum(f) / SR
    s = np.sin(ph) * np.exp(-t * 2.4) * 1.1
    s += lp(rng.standard_normal(n), 900) * np.exp(-t * 9) * 0.5
    return np.tanh(s * 1.5) * gain


def thud(gain=1.0):
    n = int(0.5 * SR)
    t = tt(n)
    f = 60 + 80 * np.exp(-t * 25)
    s = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 9)
    s += lp(rng.standard_normal(n), 600) * np.exp(-t * 18) * 0.7
    return np.tanh(s * 1.8) * gain


def crunch():
    n = int(0.25 * SR)
    t = tt(n)
    x = rng.standard_normal(n) * (rng.random(n) < 0.18)
    return bp(x, 1200, 6000) * np.exp(-t * 14) * 1.4


def dig():
    n = int(0.22 * SR)
    t = tt(n)
    s = bp(rng.standard_normal(n), 200, 1800) * np.exp(-t * 22)
    s += np.sin(2 * np.pi * 110 * t) * np.exp(-t * 30) * 0.5
    return s


def tick(f=2400):
    n = int(0.03 * SR)
    t = tt(n)
    return np.sin(2 * np.pi * f * t) * np.exp(-t * 220) * 0.5


def pour(dur):
    n = int(dur * SR)
    t = tt(n)
    s = bp(rng.standard_normal(n), 1500, 6000) * (0.6 + 0.4 * np.sin(2 * np.pi * 13 * t))
    return s * np.minimum(1, t / 0.05) * np.clip((dur - t) / 0.08, 0, 1) * 0.3


def plop():
    n = int(0.25 * SR)
    t = tt(n)
    f = 300 + 900 * np.exp(-t * 30)
    s = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 16)
    return s * 0.7 + bp(rng.standard_normal(n), 800, 5000) * np.exp(-t * 25) * 0.3


def splash(gain=1.0, dur=0.9):
    n = int(dur * SR)
    t = tt(n)
    s = bp(rng.standard_normal(n), 500, 7000) * np.exp(-t * 5 / dur)
    s += lp(rng.standard_normal(n), 400) * np.exp(-t * 8) * 0.8
    return s * gain


def reel(dur, rate=28):
    n = int(dur * SR)
    out = np.zeros(n)
    c = tick(3200)
    for k in np.arange(0, dur, 1 / rate):
        i = int(k * SR)
        m = min(len(c), n - i)
        out[i:i + m] += c[:m]
    return out


def wood(f=180):
    n = int(0.12 * SR)
    t = tt(n)
    s = np.sin(2 * np.pi * f * t) * np.exp(-t * 40) + bp(rng.standard_normal(n), 400, 2500) * np.exp(-t * 60) * 0.4
    return s


def crack():
    n = int(0.4 * SR)
    t = tt(n)
    s = hp(rng.standard_normal(n), 1500) * np.exp(-t * 25) * 1.2
    s += bp(rng.standard_normal(n), 200, 1200) * np.exp(-t * 12) * 0.6
    return s


def thunder(dur=3.0):
    n = int(dur * SR)
    t = tt(n)
    s = lp(rng.standard_normal(n), 220, 3) * 3
    e = np.minimum(1, t / 0.05) * np.exp(-t * 1.3) * (1 + 0.5 * np.sin(2 * np.pi * 3 * t))
    return np.tanh(s * e)


def rain(dur):
    n = int(dur * SR)
    s = bp(rng.standard_normal(n), 2000, 9000) * 0.12
    drops = (rng.random(n) < 0.002) * rng.standard_normal(n)
    s += hp(drops, 3000) * 0.5
    return s


def shimmer(dur=0.8):
    n = int(dur * SR)
    out = np.zeros(n)
    for i, f in enumerate((1760, 2093, 2637, 3136, 3520)):
        b = bell(f, 0.6)
        j = int(i * 0.06 * SR)
        m = min(len(b), n - j)
        out[j:j + m] += b[:m] * 0.15
    return out


# ------------------------------------------------------------------ build
def music(bus):
    # D minor: Dm  Bb  Gm  A  (2 bars each)
    roots = [73.42, 58.27, 49.0, 55.0]
    chords = [[146.8, 174.6, 220.0], [116.5, 146.8, 174.6], [98.0, 116.5, 146.8], [110.0, 138.6, 164.8]]
    bar = 4 * BEAT
    t = 0.0
    i = 0
    while t < DUR:
        c = chords[i % 4]
        for f in c:
            bus.add(t, pad_note(f, 2 * bar + 0.6), 1.0, pan=rng.uniform(-.4, .4))
        t += 2 * bar
        i += 1

    def grind(g):
        lt = g % 11.0
        return 2.5 <= lt < 8.0

    def drop_gap(g):
        lt = g % 11.0
        return 7.75 <= lt < 8.05 or lt >= 10.6

    n16 = int(DUR / (BEAT / 4)) + 1
    for k in range(n16):
        g = k * BEAT / 4
        if g >= DUR - 0.6 or drop_gap(g):
            continue
        lt = g % 11.0
        story = int(g // 11)
        intro = lt < 2.5
        step = k % 16
        root = roots[int(g // (2 * bar)) % 4]
        if step in (0, 10) and not (intro and step == 10):
            bus.add(g, kick(), 0.9 if not intro else 0.6)
            bus.add(g, sub808(root, BEAT * (1.5 if step == 0 else 1.2)), 0.75)
        if step == 8 and not intro:
            bus.add(g, clap(), 0.45)
        if not intro:
            if step % 2 == 0 or grind(g):
                bus.add(g, hat(), (0.22 if step % 4 == 0 else 0.13) * (1.2 if grind(g) else 1), pan=0.3)
        else:
            if step % 4 == 2:
                bus.add(g, hat(), 0.1, pan=0.3)
        # dark arp
        if step % 4 == 0 and lt >= 2.5:
            notes = [293.7, 349.2, 440.0, 349.2]
            bus.add(g, bell(notes[(k // 4) % 4] / (1 if story != 2 else 1), 0.8), 0.07, pan=-0.3)
    # risers into every payoff + story ends
    for s in range(3):
        o = s * 11
        bus.add(o + 6.2, noise_sweep(1.8, 400, 6000), 0.18)
        bus.add(o + 10.45, whoosh(0.55), 0.35)
    # payoff drops
    for g in (8.0, 20.0, 30.9):
        bus.add(g, impact(), 0.95)
        bus.add(g, sub808(36.7, 1.6), 0.9)
        bus.add(g, shimmer(), 0.7)


def sfx(bus):
    # transition whooshes + payoff hits (sound effects, kept without music)
    for st in range(3):
        bus.add(st * 11 + 10.45, whoosh(0.55), 0.3)
    for g in (8.0, 20.0, 30.9):
        bus.add(g, impact(), 0.8)
        bus.add(g, shimmer(), 0.6)
    # ---- story 1 (0 s)
    bus.add(0.05, shimmer(0.6), 0.35)
    bus.add(3.18, crunch(), 0.9, pan=-0.5)
    for th in (3.12, 3.42, 3.72):
        bus.add(th - 0.02, dig(), 0.8, pan=0.3)
    bus.add(4.15, tick(1400), 0.6, pan=0.4)
    last = None
    for i in range(int((8.0 - 3.6) * 30)):
        g = 3.6 + i / 30
        x = (g - 3.6) / 4.4
        e = 4 * x ** 3 if x < .5 else 1 - (-2 * x + 2) ** 3 / 2
        d = 1 + int(round(59 * e))
        if d != last:
            bus.add(g, tick(2600), 0.18)
            last = d
    for c in range(5):
        g = 4.75 + c * 0.8
        if g < 8.0:
            bus.add(g + 0.05, pour(0.38), 0.6, pan=0.5)
    for i in range(12):
        bus.add(8.0 + i * 0.06, bell(1568 * 2 ** ((i % 5) / 12 * 2), 0.5), 0.08, pan=0.4)
    bus.add(9.3, plop(), 0.5, pan=0.2)
    bus.add(9.4, noise_sweep(0.6, 800, 5000), 0.12)
    # ---- story 2 (11 s)
    o = 11.0
    bus.add(o + 0.5, whoosh(0.3), 0.6)
    bus.add(o + 0.72, reel(0.5), 0.35)
    bus.add(o + 1.3, plop(), 0.7, pan=0.5)
    period = 5.5 / 19
    for n in range(19):
        g = o + 2.5 + (n + 0.45) * period
        bus.add(g, whoosh(0.16, 0.5), 0.5, pan=-0.2)
        bus.add(g + 0.02, splash(0.35, 0.25), 0.4, pan=0.4)
        bus.add(o + 2.5 + n * period, tick(2200), 0.2)
    for i in range(int(5.5 * 2)):
        bus.add(o + 2.5 + i * 0.5, tick(1800 if i % 2 else 1500), 0.22, pan=-0.6)
    bus.add(o + 8.0, plop(), 0.8, pan=0.5)
    bus.add(o + 8.0, reel(1.0, 40), 0.45)
    bus.add(o + 9.0, splash(1.4, 1.2), 0.9, pan=0.3)
    bus.add(o + 9.0, impact(0.8, 45), 0.6)
    bus.add(o + 8.05, thud(0.6), 0.6)
    bus.add(o + 9.55, thud(0.4), 0.5)
    # ---- story 3 (22 s)
    o = 22.0
    bus.add(o, rain(9.4) * np.clip(np.linspace(9.4, 0, int(9.4 * SR)) / 1.6, 0, 1), 0.9)
    for f in (1.25, 5.45):
        bus.add(o + f, thunder(), 0.6)
    # STEP: steady rungs
    for i in range(int(5.5 * 9)):
        bus.add(o + 2.55 + i / 9, wood(200 + (i % 3) * 20), 0.25, pan=0.4)
    # SKIP: leaps
    for t0, dh, n in ((2.55, 0.1928, 7), (5.05, 0.1375, 8)):
        for k in range(n):
            bus.add(o + t0 + k * dh + 0.06, wood(140), 0.45, pan=-0.4)
    for tb, tl in ((3.9, 4.45), (6.15, 6.68)):
        bus.add(o + tb, crack(), 0.8, pan=-0.4)
        bus.add(o + tb + 0.05, whoosh(tl - tb, 0.7), 0.6, pan=-0.4)
        bus.add(o + tl, thud(1.0), 1.0, pan=-0.3)
        bus.add(o + tl, impact(0.6, 40), 0.5)
    bus.add(o + 8.85, thud(0.5), 0.5, pan=0.4)
    bus.add(o + 9.7, impact(0.8, 36), 0.7)
    bus.add(o + 9.7, shimmer(1.2), 0.5)


def main():
    out = sys.argv[1]
    m = Bus()
    s = Bus()
    if '--music' in sys.argv:   # background music is off by default (user preference)
        music(m)
    sfx(s)
    mix = m.x * 0.8 + s.x * 0.75
    # fade at very end
    fo = int(0.65 * SR)
    mix[-fo:] *= np.linspace(1, 0, fo)[:, None] ** 2
    mix = np.tanh(mix / (np.max(np.abs(mix)) + 1e-9) * 1.3) * 0.9
    wavfile.write(out, SR, (mix * 32767).astype(np.int16))
    print('audio', out, mix.shape)


if __name__ == '__main__':
    main()
