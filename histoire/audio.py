"""Sound design for the 2D history videos: synthesised SFX (no external assets) and an original
procedural music bed (dark minor ostinato + drums), mixed far under the narration."""
import os
import sys
import wave

import numpy as np
from scipy.signal import lfilter, butter

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "director"))
import sfx as base  # noqa: E402  (existing library: whoosh, boom, knock, engine, wind, ...)

SR = 48000


def _t(d):
    return np.arange(int(SR * d)) / SR


def _n(n, seed):
    return np.random.default_rng(seed).standard_normal(n)


def lp(x, fc, order=2):
    b, a = butter(order, min(0.99, fc / (SR / 2)), "low")
    return lfilter(b, a, x)


def hp(x, fc, order=2):
    b, a = butter(order, min(0.99, fc / (SR / 2)), "high")
    return lfilter(b, a, x)


def bp(x, f1, f2, order=2):
    b, a = butter(order, [f1 / (SR / 2), min(0.99, f2 / (SR / 2))], "band")
    return lfilter(b, a, x)


def norm(x, peak=0.89):
    return x / (np.max(np.abs(x)) + 1e-9) * peak


# ---------------- SFX ----------------
def stamp(seed=1):
    t = _t(0.45)
    body = np.sin(2 * np.pi * (90 * np.exp(-t * 18) + 55) * t) * np.exp(-t * 16)
    click = hp(_n(len(t), seed), 1500) * np.exp(-t * 90)
    return norm(body * 1.4 + click * 0.6)


def tick(seed=2):
    t = _t(0.05)
    return norm(bp(_n(len(t), seed), 2500, 7000) * np.exp(-t * 160) + np.sin(2 * np.pi * 1800 * t) * np.exp(-t * 200) * 0.5)


def paper(seed=3):
    t = _t(0.5)
    x = bp(_n(len(t), seed), 900, 6000) * (np.sin(np.pi * t / 0.5) ** 2) * (0.6 + 0.4 * np.sin(2 * np.pi * 23 * t))
    return norm(x)


def swish(seed=4):
    t = _t(0.35)
    f = np.linspace(400, 4000, len(t))
    x = np.zeros(len(t))
    noise = _n(len(t), seed)
    for i in range(0, len(t), 512):  # crude sweep with block-wise band-pass
        seg = noise[i:i + 512]
        x[i:i + 512] = bp(seg, max(100, f[i] * 0.5), min(20000, f[i] * 1.5), 1)
    return norm(x * np.sin(np.pi * t / 0.35) ** 2)


def hit(seed=5):  # cinematic impact
    t = _t(1.8)
    sub = np.sin(2 * np.pi * (48 * np.exp(-t * 3) + 32) * t) * np.exp(-t * 2.6)
    crack = lp(_n(len(t), seed), 3000) * np.exp(-t * 18)
    tail = lp(_n(len(t), seed + 1), 400) * np.exp(-t * 2.2) * 0.4
    return norm(sub * 1.6 + crack * 0.7 + tail)


def riser(d=1.4, seed=6):
    t = _t(d)
    x = bp(_n(len(t), seed), 300, 5000) * (t / d) ** 2
    tone = np.sin(2 * np.pi * np.cumsum(200 + 900 * (t / d) ** 2) / SR) * (t / d) ** 3 * 0.4
    return norm(x + tone)


def glitch(seed=7):
    t = _t(0.3)
    sq = np.sign(np.sin(2 * np.pi * 220 * t * (1 + 3 * (np.floor(t * 40) % 3))))
    return norm(sq * (np.random.default_rng(seed).random(len(t)) > 0.3) * np.exp(-t * 6) * 0.6 + hp(_n(len(t), seed), 3000) * 0.3)


def roll(seed=8):  # counter rolling
    x = np.zeros(int(SR * 1.3))
    tk = tick(seed)
    i, step = 0, 0.035
    while i / SR < 1.2:
        x[i:i + len(tk)] += tk[: len(x) - i] * 0.7
        i += int(step * SR)
        step *= 1.05
    return norm(x)


def bell(seed=9):  # tolling funeral bell
    t = _t(3.5)
    x = sum(a * np.sin(2 * np.pi * f * t) * np.exp(-t * d) for f, a, d in [(196, 1, 1.2), (392.5, 0.6, 1.6), (466, 0.35, 2.2), (587, 0.3, 2.6), (98, 0.5, 0.9)])
    return norm(x * (1 - np.exp(-t * 200)))


def typewriter(seed=10):
    x = np.zeros(int(SR * 1.0))
    rng = np.random.default_rng(seed)
    for k in range(9):
        o = int((k * 0.1 + rng.random() * 0.03) * SR)
        c = tick(seed + k)
        x[o:o + len(c)] += c
    return norm(x)


def drumroll(d=2.6, seed=11):
    t = _t(d)
    rate = 18 + 20 * (t / d)
    env = 0.5 + 0.5 * np.abs(np.sin(np.pi * np.cumsum(rate) / SR))
    x = bp(_n(len(t), seed), 150, 2500) * env * (0.35 + 0.65 * t / d)
    return norm(x)


def thud(seed=12):
    t = _t(0.6)
    return norm(np.sin(2 * np.pi * (70 * np.exp(-t * 10) + 45) * t) * np.exp(-t * 9) + lp(_n(len(t), seed), 800) * np.exp(-t * 25) * 0.6)


def murmur(d=3.0, seed=13):  # distant crowd
    t = _t(d)
    x = bp(_n(len(t), seed), 250, 1400) * (0.7 + 0.3 * np.sin(2 * np.pi * 0.7 * t)) * np.minimum(1, np.minimum(t, d - t) * 3)
    return norm(x)


def sob(seed=14):
    t = _t(1.2)
    f = 330 + 40 * np.sin(2 * np.pi * 3 * t)
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) * (np.sin(np.pi * np.clip(t * 3 % 1, 0, 1)) ** 2) * np.exp(-t * 1.2)
    return norm(lp(x + 0.2 * _n(len(t), seed), 1500))


def pop(seed=15):
    t = _t(0.12)
    return norm(np.sin(2 * np.pi * (900 * np.exp(-t * 40) + 300) * t) * np.exp(-t * 40))


def wind(d=4.0, seed=16):
    t = _t(d)
    x = lp(_n(len(t), seed), 600) * (0.6 + 0.4 * np.sin(2 * np.pi * 0.25 * t + 1)) * np.minimum(1, np.minimum(t, d - t) * 2)
    return norm(x)


def car(d=3.0, seed=17):
    t = _t(d)
    f = 38 + 6 * np.sin(2 * np.pi * 0.5 * t)
    x = np.sign(np.sin(2 * np.pi * np.cumsum(f) / SR)) * 0.5 + lp(_n(len(t), seed), 300)
    x = lp(x, 500) * np.minimum(1, np.minimum(t * 1.2, (d - t) * 2))
    return norm(x)


def heartbeat(d=2.0, seed=18):
    x = np.zeros(int(SR * d))
    for o in np.arange(0, d - 0.3, 0.85):
        for k, g in ((0, 1.0), (0.22, 0.7)):
            th = thud(seed)
            i = int((o + k) * SR)
            x[i:i + len(th)] += th[: len(x) - i] * g
    return norm(x)


def scribble(seed=19):
    t = _t(0.7)
    x = bp(_n(len(t), seed), 2000, 8000) * (0.5 + 0.5 * np.sign(np.sin(2 * np.pi * 9 * t)))
    return norm(x * np.sin(np.pi * t / 0.7))


LIB = {
    "stamp": stamp, "tick": tick, "paper": paper, "swish": swish, "hit": hit, "riser": riser, "glitch": glitch,
    "roll": roll, "bell": bell, "typewriter": typewriter, "drumroll": drumroll, "thud": thud, "murmur": murmur,
    "sob": sob, "pop": pop, "wind": wind, "car": car, "heartbeat": heartbeat, "scribble": scribble,
    "knock": lambda seed=0: base.knock(), "whoosh": lambda seed=0: base.whoosh(), "creak": lambda seed=0: base.creak(),
    "shutter": lambda seed=0: base.shutter(), "boom": lambda seed=0: base.boom(),
}


def render_sfx(events, duration, out):
    n = int(round(duration * SR))
    bed = np.zeros(n)
    cache = {}
    for ev in events:
        name = ev["name"]
        if name not in LIB:
            print(f"[sfx] unknown effect {name}")
            continue
        key = (name, ev.get("d"))
        if key not in cache:
            fn = LIB[name]
            cache[key] = fn(ev["d"]) if ev.get("d") else fn()
        snd = cache[key] * 10 ** (ev.get("gain", -20) / 20)
        o = int(max(0, ev["t"]) * SR)
        L = min(len(snd), n - o)
        if L > 0:
            bed[o:o + L] += snd[:L]
    write(out, bed)


# ---------------- music ----------------
NOTE = {"C": -9, "C#": -8, "D": -7, "D#": -6, "Eb": -6, "E": -5, "F": -4, "F#": -3, "G": -2, "G#": -1, "Ab": -1, "A": 0, "Bb": 1, "B": 2}


def hz(name, octave):
    return 440.0 * 2 ** ((NOTE[name] + 12 * (octave - 4)) / 12)


def music(duration, out, bpm=100, seed=1, intro=0.0, sections=None):
    """Original dark ostinato in D minor: low drone, staccato string pulse, taiko-like drums.
    `intro`: seconds of roulette intro (drums only, rising). `sections`: list of (t, intensity 0..1)."""
    n = int(round(duration * SR))
    out_l = np.zeros(n)
    beat = 60.0 / bpm
    eighth = beat / 2
    prog_chords = [("D", ["D", "F", "A"]), ("Bb", ["Bb", "D", "F"]), ("G", ["G", "Bb", "D"]), ("A", ["A", "C#", "E"])]
    bar = beat * 4
    # intensity envelope
    inten = np.ones(n) * 0.8
    if sections:
        pts = sorted(sections)
        ts = np.array([p[0] for p in pts]) * SR
        vs = np.array([p[1] for p in pts])
        inten = np.interp(np.arange(n), ts, vs)
    t_all = np.arange(n) / SR
    # drone
    start = int(intro * SR)
    k = 0
    while True:
        b0 = intro + k * bar * 2
        if b0 >= duration:
            break
        root, chord = prog_chords[k % 4]
        i0, i1 = int(b0 * SR), min(n, int((b0 + bar * 2) * SR))
        tt = np.arange(i1 - i0) / SR
        f = hz(root, 2)
        saw = sum(np.sin(2 * np.pi * f * h * tt) / h for h in range(1, 8))
        env = np.minimum(1, tt / 0.4) * np.minimum(1, (tt[-1] - tt + 0.01) / 0.3)
        out_l[i0:i1] += lp(saw, 400) * env * 0.18
        # pad (chord, soft)
        pad = sum(np.sin(2 * np.pi * hz(nm, 3) * tt + j) for j, nm in enumerate(chord))
        out_l[i0:i1] += pad * env * 0.035
        # ostinato eighths
        pattern = [0, 0, 3, 0, 2, 0, -2, 0] if root == "D" else [0, 0, 2, 0, 1, 0, 2, 3]
        scale_notes = chord + [chord[0]]
        for e in range(int(bar * 2 / eighth)):
            ts_ = b0 + e * eighth
            if ts_ >= duration:
                break
            j0 = int(ts_ * SR)
            L = int(0.16 * SR)
            if j0 + L > n:
                break
            tt2 = np.arange(L) / SR
            p = pattern[e % 8]
            nm = chord[p % 3] if p >= 0 else chord[0]
            octv = 3 + (1 if p == 3 else 0) - (1 if p < 0 else 0)
            f2 = hz(nm, octv)
            pl = sum(np.sin(2 * np.pi * f2 * h * tt2) / h for h in range(1, 6)) * np.exp(-tt2 * 22)
            out_l[j0:j0 + L] += lp(pl, 1800) * 0.11 * (1.0 if e % 2 == 0 else 0.7)
        k += 1
    # drums
    tdrum = 0.0
    beat_i = 0
    while tdrum < duration:
        j0 = int(tdrum * SR)
        if tdrum >= intro:
            if beat_i % 4 in (0, 2):
                h = hit_small(seed + beat_i)
                L = min(len(h), n - j0)
                out_l[j0:j0 + L] += h[:L] * (0.32 if beat_i % 8 == 0 else 0.22)
            hh = tick(seed + beat_i) * 0.05
            jh = int((tdrum + beat / 2) * SR)
            if jh + len(hh) < n:
                out_l[jh:jh + len(hh)] += hh
        tdrum += beat
        beat_i += 1
    out_l *= inten
    out_l = norm(out_l, 0.7)
    write(out, out_l)


def hit_small(seed):
    t = _t(0.5)
    return np.sin(2 * np.pi * (80 * np.exp(-t * 14) + 48) * t) * np.exp(-t * 7) + lp(_n(len(t), seed), 1200) * np.exp(-t * 30) * 0.5


def write(path, x):
    x = np.clip(x, -1, 1)
    st = np.stack([x, x], axis=1)
    with wave.open(path, "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes((st * 32767).astype(np.int16).tobytes())
