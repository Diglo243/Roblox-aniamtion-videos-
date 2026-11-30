"""Procedurally synthesised sound effects (no external assets) + low-level mixing under the voice-over.

Every effect is generated deterministically with numpy, normalised to -1 dBFS peak, then placed on
the timeline at a LOW gain (default -24 dB) so the narration always stays clearly on top.
"""
import os
import subprocess
import wave

import numpy as np

SR = 48000


def _t(d):
    return np.arange(int(SR * d)) / SR


def _env(n, a=0.01, r=0.2, curve=2.0):
    e = np.ones(n)
    na, nr = max(1, int(a * SR)), max(1, int(r * SR))
    e[:na] = np.linspace(0, 1, na)
    e[-nr:] *= np.linspace(1, 0, nr) ** curve
    return e


def _noise(n, seed):
    return np.random.default_rng(seed).standard_normal(n)


def _lp(x, alpha):
    """one-pole low-pass, alpha in (0,1] (array allowed for sweeps)"""
    y = np.empty_like(x)
    acc = 0.0
    al = np.broadcast_to(alpha, x.shape)
    for i in range(len(x)):
        acc += al[i] * (x[i] - acc)
        y[i] = acc
    return y


def _norm(x, peak=0.89):
    m = np.max(np.abs(x)) + 1e-9
    return x / m * peak


def whoosh(d=0.55, seed=1):
    n = int(SR * d)
    sweep = np.linspace(0.02, 0.35, n) ** 1.5
    x = _lp(_noise(n, seed), sweep) - _lp(_lp(_noise(n, seed), sweep), 0.02)
    return _norm(x * np.sin(np.linspace(0, np.pi, n)) ** 2)


def boom(d=1.6, seed=2):
    t = _t(d)
    f = 70 * np.exp(-t * 2.5) + 35
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 2.2)
    x += _lp(_noise(len(t), seed), 0.03) * np.exp(-t * 3) * 3
    return _norm(x)


def rumble(d=2.5, seed=3):
    n = int(SR * d)
    x = _lp(_lp(_noise(n, seed), 0.008), 0.01)
    x *= 1 + 0.5 * np.sin(2 * np.pi * 7 * _t(d))
    return _norm(x * _env(n, 0.4, 0.8, 1.0))


def crack(d=0.9, seed=4):
    n = int(SR * d)
    x = np.zeros(n)
    rng = np.random.default_rng(seed)
    for k in range(9):
        p = int(rng.uniform(0, 0.5) * SR)
        L = int(0.05 * SR)
        x[p:p + L] += _noise(L, seed + k)[: max(0, min(L, n - p))] * np.exp(-np.arange(min(L, n - p)) / (0.01 * SR))
    x = x - _lp(x, 0.05)
    return _norm(x + rumble(d, seed) * 0.3)


def ding(d=1.4, f=1320, seed=5):
    t = _t(d)
    x = sum(a * np.sin(2 * np.pi * f * m * t) * np.exp(-t * (2.5 + m)) for m, a in ((1, 1), (2.76, 0.4), (5.4, 0.15)))
    return _norm(x * _env(len(t), 0.002, 0.05))


def cash(d=1.0, seed=6):
    a = ding(0.8, 2093)
    b = ding(0.8, 2637)
    x = np.zeros(int(SR * d))
    x[: len(a)] += a
    o = int(0.09 * SR)
    x[o:o + len(b)] += b[: len(x) - o]
    return _norm(x)


def pop(d=0.18, seed=7):
    t = _t(d)
    f = 900 * np.exp(-t * 18) + 300
    return _norm(np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 28))


def sparkle(d=1.2, seed=8):
    rng = np.random.default_rng(seed)
    x = np.zeros(int(SR * d))
    for k in range(10):
        s = ding(0.5, rng.uniform(2200, 4200))
        o = int(rng.uniform(0, d - 0.5) * SR)
        x[o:o + len(s)] += s * rng.uniform(0.3, 1)
    return _norm(x)


def alarm(d=2.0, seed=9):
    t = _t(d)
    f = 650 + 250 * (np.sin(2 * np.pi * 1.2 * t) > 0)
    x = np.sign(np.sin(2 * np.pi * np.cumsum(f) / SR)) * 0.5 + np.sin(2 * np.pi * np.cumsum(f) / SR)
    return _norm(_lp(x, 0.2) * _env(len(t), 0.05, 0.3))


def engine(d=2.5, seed=10):
    t = _t(d)
    x = np.sign(np.sin(2 * np.pi * 42 * t)) + 0.5 * np.sin(2 * np.pi * 84 * t)
    x = _lp(x + _lp(_noise(len(t), seed), 0.05) * 0.6, 0.04)
    return _norm(x * _env(len(t), 0.3, 0.6, 1.0))


def wind(d=3.0, seed=11):
    n = int(SR * d)
    mod = 0.02 + 0.03 * (1 + np.sin(2 * np.pi * 0.4 * _t(d)))
    x = _lp(_noise(n, seed), mod) - _lp(_noise(n, seed), 0.004)
    return _norm(x * _env(n, 0.6, 0.8, 1.0))


def shutter(d=0.25, seed=12):
    n = int(SR * d)
    x = np.zeros(n)
    for o in (0, int(0.07 * SR)):
        L = int(0.03 * SR)
        x[o:o + L] += (_noise(L, seed + o) - _lp(_noise(L, seed + o), 0.1)) * np.exp(-np.arange(L) / (0.006 * SR))
    return _norm(x)


def heartbeat(d=1.6, seed=13):
    t = _t(d)
    x = np.zeros(len(t))
    for o in (0.0, 0.25, 0.8, 1.05):
        i = int(o * SR)
        L = int(0.18 * SR)
        tt = np.arange(L) / SR
        x[i:i + L] += np.sin(2 * np.pi * 55 * tt) * np.exp(-tt * 22)
    return _norm(x)


def riser(d=1.5, seed=14):
    t = _t(d)
    f = 200 * np.exp(t / d * np.log(6))
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) * 0.4 + _lp(_noise(len(t), seed), np.linspace(0.02, 0.4, len(t))) * 0.6
    return _norm(x * np.linspace(0, 1, len(t)) ** 2)


def cheer(d=2.5, seed=15):
    n = int(SR * d)
    rng = np.random.default_rng(seed)
    x = np.zeros(n)
    for k in range(40):  # many short "voices" = band-passed noise bursts with pitch wobble
        L = int(rng.uniform(0.3, 1.2) * SR)
        o = int(rng.uniform(0, d - 0.3) * SR)
        L = min(L, n - o)
        f0 = rng.uniform(250, 700)
        tt = np.arange(L) / SR
        v = np.sin(2 * np.pi * np.cumsum(f0 * (1 + 0.1 * np.sin(2 * np.pi * 5 * tt))) / SR) * _lp(_noise(L, seed + k), 0.05)
        x[o:o + L] += v * np.sin(np.linspace(0, np.pi, L))
    x += _lp(_noise(n, seed), 0.15) * 0.3
    return _norm(x * _env(n, 0.2, 0.6, 1.0))


def pad(d=8.0, seed=16, chord=(220.0, 277.18, 329.63, 440.0)):
    """soft warm ambient pad (slow attack, gentle chorus) - the background bed"""
    t = _t(d)
    x = np.zeros(len(t))
    for k, f in enumerate(chord):
        for det in (-0.6, 0.6):
            x += np.sin(2 * np.pi * (f + det) * t + k) * (0.5 if f > 300 else 0.8)
    x = _lp(x, 0.05) * (0.75 + 0.25 * np.sin(2 * np.pi * 0.15 * t))
    return _norm(x * _env(len(t), 1.5, 1.5, 1.0))


def hum(d=6.0, seed=17):
    t = _t(d)
    x = np.sin(2 * np.pi * 55 * t) + 0.5 * np.sin(2 * np.pi * 110 * t) + _lp(_noise(len(t), seed), 0.01) * 2
    return _norm(_lp(x, 0.02) * _env(len(t), 1.0, 1.0, 1.0))


def steps(d=1.6, seed=18):
    x = np.zeros(int(SR * d))
    for k in range(int(d / 0.32)):
        o = int(k * 0.32 * SR); L = int(0.09 * SR)
        x[o:o + L] += _lp(_noise(L, seed + k), 0.08) * np.exp(-np.arange(L) / (0.02 * SR))
    return _norm(x)


def creak(d=1.4, seed=19):
    t = _t(d)
    f = 180 + 60 * np.sin(2 * np.pi * 1.3 * t) + 30 * np.sin(2 * np.pi * 7 * t)
    x = np.sign(np.sin(2 * np.pi * np.cumsum(f) / SR)) * _lp(_noise(len(t), seed), 0.3)
    return _norm(_lp(x, 0.15) * _env(len(t), 0.1, 0.3, 1.0))


def birds(d=3.0, seed=20):
    rng = np.random.default_rng(seed)
    x = np.zeros(int(SR * d))
    for k in range(10):
        o = int(rng.uniform(0, d - 0.3) * SR); L = int(0.12 * SR); tt = np.arange(L) / SR
        f = rng.uniform(2500, 4200) + 900 * np.sin(2 * np.pi * rng.uniform(15, 30) * tt)
        x[o:o + L] += np.sin(2 * np.pi * np.cumsum(f) / SR) * np.sin(np.linspace(0, np.pi, L)) * rng.uniform(0.4, 1)
    return _norm(x)


def waves(d=4.0, seed=21):
    n = int(SR * d)
    x = _lp(_noise(n, seed), 0.06) * (0.6 + 0.4 * np.sin(2 * np.pi * 0.25 * _t(d)) ** 2)
    return _norm(x * _env(n, 0.8, 0.8, 1.0))


def knock(d=1.2, seed=22):
    x = np.zeros(int(SR * d))
    for o in (0.0, 0.25, 0.5):
        i = int(o * SR); L = int(0.12 * SR); tt = np.arange(L) / SR
        x[i:i + L] += (np.sin(2 * np.pi * 120 * tt) + _lp(_noise(L, seed + i), 0.2)) * np.exp(-tt * 40)
    return _norm(x)


LIBRARY = {"pad": pad, "hum": hum, "steps": steps, "creak": creak, "birds": birds, "waves": waves, "knock": knock,"whoosh": whoosh, "boom": boom, "rumble": rumble, "crack": crack, "ding": ding, "cash": cash, "pop": pop,
           "sparkle": sparkle, "alarm": alarm, "engine": engine, "wind": wind, "shutter": shutter, "heartbeat": heartbeat,
           "riser": riser, "cheer": cheer}


# ---- cartoon set (2D "psycho-facts" style) ------------------------------------------------
def tick(d=1.0, seed=23):
    """clock tick-tock (2 ticks/s)"""
    x = np.zeros(int(SR * d))
    for k in range(int(d / 0.5) + 1):
        i = int(k * 0.5 * SR); L = int(0.03 * SR); tt = np.arange(L) / SR
        if i + L > len(x): break
        f = 2600 if k % 2 == 0 else 2100
        x[i:i + L] += np.sin(2 * np.pi * f * tt) * np.exp(-tt * 260)
    return _norm(x)


def slide_up(d=0.45, seed=24):
    t = _t(d); f = 380 * 2 ** (2.2 * t / d)
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) * (1 + 0.15 * np.sin(2 * np.pi * 9 * t))
    return _norm(x * _env(len(t), 0.02, 0.08, 1.0))


def slide_down(d=0.5, seed=25):
    t = _t(d); f = 1500 * 2 ** (-2.0 * t / d)
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) * (1 + 0.15 * np.sin(2 * np.pi * 9 * t))
    return _norm(x * _env(len(t), 0.02, 0.1, 1.0))


def boing(d=0.5, seed=26):
    t = _t(d); f = 160 + 140 * np.exp(-t * 6) * np.sin(2 * np.pi * 14 * t)
    x = np.sin(2 * np.pi * np.cumsum(f) / SR)
    return _norm(x * np.exp(-t * 6))


def zap(d=0.45, seed=27):
    t = _t(d); f = 900 + 600 * np.sin(2 * np.pi * 37 * t)
    x = np.sign(np.sin(2 * np.pi * np.cumsum(f) / SR)) * 0.5 + _noise(len(t), seed) * 0.3
    return _norm(_lp(x, 0.4) * _env(len(t), 0.005, 0.2, 1.5))


def buzz(d=0.6, seed=28):
    t = _t(d); x = np.sign(np.sin(2 * np.pi * 150 * t)) * (np.sin(2 * np.pi * 12 * t) > -0.2)
    return _norm(_lp(x, 0.2) * _env(len(t), 0.01, 0.05, 1.0))


def crickets(d=2.5, seed=29):
    t = _t(d); x = np.sin(2 * np.pi * 4400 * t) * (np.sin(2 * np.pi * 30 * t) > 0.3) * (np.sin(2 * np.pi * 1.6 * t) > 0)
    return _norm(_lp(x, 0.6) * _env(len(t), 0.2, 0.4, 1.0))


def impact(d=0.5, seed=30):
    t = _t(d); f = 120 * np.exp(-t * 5) + 45
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 9) + _lp(_noise(len(t), seed), 0.3) * np.exp(-t * 40)
    return _norm(x)


def snore(d=1.4, seed=31):
    t = _t(d); x = _lp(_noise(len(t), seed), 0.05) * np.sin(np.pi * t / d) ** 2 * (1 + np.sin(2 * np.pi * 70 * t))
    return _norm(_lp(x, 0.1))


def lullaby(d=60.0, seed=32):
    """soft plucked music-box loop (C-Am-F-G, 96 bpm) - background music bed"""
    n = int(SR * d); x = np.zeros(n); beat = 60 / 96
    prog = [(261.63, 329.63, 392.0), (220.0, 261.63, 329.63), (174.61, 220.0, 261.63), (196.0, 246.94, 293.66)]
    k = 0; tpos = 0.0
    while tpos < d:
        ch = prog[(k // 8) % 4]; f = ch[[0, 1, 2, 1][k % 4]] * (2 if k % 8 >= 4 else 1)
        i = int(tpos * SR); L = min(int(beat * 2 * SR), n - i)
        if L <= 0: break
        tt = np.arange(L) / SR
        x[i:i + L] += (np.sin(2 * np.pi * f * tt) + 0.3 * np.sin(2 * np.pi * 2 * f * tt)) * np.exp(-tt * 3.5) * 0.6
        if k % 8 == 0:  # soft bass
            L2 = min(int(beat * 8 * SR), n - i); t2 = np.arange(L2) / SR
            x[i:i + L2] += np.sin(2 * np.pi * ch[0] / 2 * t2) * np.exp(-t2 * 0.6) * 0.5
        k += 1; tpos += beat / 2
    return _norm(x * _env(n, 0.8, 1.5, 1.0))


LIBRARY.update({"tick": tick, "slide_up": slide_up, "slide_down": slide_down, "boing": boing, "zap": zap,
                "buzz": buzz, "crickets": crickets, "impact": impact, "snore": snore, "lullaby": lullaby})


def write_wav(path, x):
    x = np.clip(x, -1, 1)
    st = np.stack([x, x], axis=1)
    with wave.open(path, "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes((st * 32767).astype(np.int16).tobytes())


def render_bed(events, duration, out_path, default_gain_db=-24.0):
    """events: list of {name, t (s), gain (dB, optional)} -> stereo wav bed of exact duration."""
    n = int(round(duration * SR))
    bed = np.zeros(n)
    cache = {}
    for ev in events:
        name = ev["name"]
        if name not in LIBRARY:
            continue
        key = (name, ev.get("dur"), tuple(ev.get("chord", ())))
        if key not in cache:
            fn = LIBRARY[name]
            kw = {"chord": tuple(ev["chord"])} if ev.get("chord") else {}
            cache[key] = fn(ev["dur"], **kw) if ev.get("dur") else fn(**kw)
        snd = cache[key] * 10 ** (ev.get("gain", default_gain_db) / 20)
        o = int(max(0, ev["t"]) * SR)
        L = min(len(snd), n - o)
        if L > 0:
            bed[o:o + L] += snd[:L]
    write_wav(out_path, bed)
    return out_path
