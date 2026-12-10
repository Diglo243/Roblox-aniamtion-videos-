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


# ---- cartoon UI sounds (DA v2: short, soft, placed at low level) -------------------------------
def _sine_sweep(f0, f1, d, decay=8.0, shape=1.0):
    t = _t(d)
    f = f0 + (f1 - f0) * (t / d) ** shape
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * decay)


def boing(d=0.5, seed=23):
    t = _t(d)
    f = 220 + 160 * np.sin(2 * np.pi * 9 * t) * np.exp(-t * 5) + 120 * np.exp(-t * 8)
    return _norm(np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 5) * _env(len(t), 0.003, 0.08))


def blip(d=0.14, seed=24):
    return _norm(_sine_sweep(600, 1400, d, 14, 0.6) * _env(int(SR * d), 0.002, 0.04))


def swish(d=0.28, seed=25):
    n = int(SR * d)
    sweep = np.linspace(0.05, 0.5, n)
    x = _lp(_noise(n, seed), sweep) - _lp(_noise(n, seed), 0.01)
    return _norm(x * np.sin(np.linspace(0, np.pi, n)) ** 3)


def slam(d=0.45, seed=26):
    t = _t(d)
    body = np.sin(2 * np.pi * np.cumsum(110 * np.exp(-t * 9) + 55) / SR) * np.exp(-t * 11)
    click = _noise(len(t), seed) * np.exp(-t * 90) * 0.6
    return _norm(body + click)


def tick(d=0.06, seed=27):
    t = _t(d)
    x = np.sin(2 * np.pi * 2400 * t) * np.exp(-t * 160) + _noise(len(t), seed) * np.exp(-t * 300) * 0.3
    return _norm(x)


def ticktock(d=2.0, seed=28):
    x = np.zeros(int(SR * d))
    for k in range(int(d * 2)):
        s = tick(0.06, seed + k) * (1.0 if k % 2 == 0 else 0.7)
        if k % 2:
            s = _norm(np.sin(2 * np.pi * 1700 * _t(0.06)) * np.exp(-_t(0.06) * 160)) * 0.7
        o = int(k * 0.5 * SR)
        x[o:o + len(s)] += s[: len(x) - o]
    return _norm(x)


def zap(d=0.35, seed=29):
    t = _t(d)
    f = 1800 * np.exp(-t * 10) + 200
    sq = np.sign(np.sin(2 * np.pi * np.cumsum(f) / SR))
    return _norm(_lp(sq, 0.25) * np.exp(-t * 9))


def plink(d=0.35, seed=30):
    return _norm(_sine_sweep(1500, 2600, d, 12, 0.3) + 0.4 * _sine_sweep(3000, 5200, d, 20, 0.3))


def buzz(d=0.5, seed=31):
    t = _t(d)
    x = np.sign(np.sin(2 * np.pi * 150 * t)) * 0.6 + np.sin(2 * np.pi * 300 * t) * 0.4
    gate = (np.sin(2 * np.pi * 14 * t) > -0.2).astype(float)
    return _norm(_lp(x, 0.2) * gate * _env(len(t), 0.005, 0.08))


def wrong(d=0.45, seed=32):
    t = _t(d)
    x = np.sign(np.sin(2 * np.pi * 180 * t)) + np.sign(np.sin(2 * np.pi * 185 * t))
    return _norm(_lp(x, 0.15) * _env(len(t), 0.005, 0.12))


def scribble(d=0.8, seed=33):
    n = int(SR * d)
    x = _lp(_noise(n, seed), 0.6) - _lp(_noise(n, seed), 0.05)
    am = 0.5 + 0.5 * np.abs(np.sin(2 * np.pi * 7 * _t(d)))
    return _norm(x * am * _env(n, 0.02, 0.1))


def bloop_down(d=0.6, seed=34):
    return _norm(_sine_sweep(700, 180, d, 4, 0.8) * _env(int(SR * d), 0.005, 0.15))


def bloop_up(d=0.5, seed=35):
    return _norm(_sine_sweep(300, 1000, d, 4, 0.7) * _env(int(SR * d), 0.005, 0.12))


def tada(d=1.2, seed=36):
    x = np.zeros(int(SR * d))
    for k, f in enumerate((1047, 1319, 1568)):
        s = ding(0.9, f)
        o = int(k * 0.07 * SR)
        x[o:o + len(s)] += s[: len(x) - o] * 0.8
    return _norm(x)


def gulp(d=0.3, seed=37):
    return _norm(_sine_sweep(500, 150, d, 9, 0.5) + _sine_sweep(260, 520, d, 14, 1.5) * 0.5)


LIBRARY.update({"boing": boing, "blip": blip, "swish": swish, "slam": slam, "tick": tick, "ticktock": ticktock,
                "zap": zap, "plink": plink, "buzz": buzz, "wrong": wrong, "scribble": scribble,
                "bloop_down": bloop_down, "bloop_up": bloop_up, "tada": tada, "gulp": gulp})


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
