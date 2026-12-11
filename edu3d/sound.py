"""Sound design library.

Every sound has a name and a category (whoosh, impact, animal, foley, riser, ambience). A real recording
dropped in `assets/sfx/<name>/` (or `projects/<p>/input/sfx/<name>/`) always wins over the built-in
procedural version, so the library can be upgraded with licensed / CC0 recordings at any time
(wav, mp3, ogg, flac: several files = random-but-deterministic variations).

The procedural sounds are deliberately soft and short; levels are set later by mix.py relative to the
voice-over, never here.
"""
import glob
import hashlib
import os
import subprocess

import numpy as np
from scipy.signal import butter, lfilter, sosfilt

SR = 48000
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def t_(d):
    return np.arange(int(SR * d)) / SR


def noise(n, seed):
    return np.random.default_rng(seed).standard_normal(n)


def env(n, a=0.01, r=0.2, curve=2.0):
    e = np.ones(n)
    na, nr = max(1, min(n, int(a * SR))), max(1, min(n, int(r * SR)))
    e[:na] = np.linspace(0, 1, na)
    e[-nr:] *= np.linspace(1, 0, nr) ** curve
    return e


def bp(x, lo, hi, order=2):
    sos = butter(order, [max(20, lo) / (SR / 2), min(hi, SR / 2 - 100) / (SR / 2)], btype="band", output="sos")
    return sosfilt(sos, x)


def lp(x, f, order=2):
    return sosfilt(butter(order, min(f, SR / 2 - 100) / (SR / 2), output="sos"), x)


def hp(x, f, order=2):
    return sosfilt(butter(order, max(20, f) / (SR / 2), btype="high", output="sos"), x)


def sweep_lp(x, f0, f1, block=256):
    """time-varying low-pass (block-wise one-pole) for whooshes"""
    y = np.empty_like(x)
    zi = np.zeros(1)
    n = len(x)
    fs = np.geomspace(max(f0, 20), max(f1, 20), max(1, n // block + 1))
    for k, i in enumerate(range(0, n, block)):
        a = 1 - np.exp(-2 * np.pi * fs[k] / SR)
        y[i:i + block], zi = lfilter([a], [1, a - 1], x[i:i + block], zi=zi)
    return y


def nrm(x, peak=0.9):
    m = np.max(np.abs(x)) + 1e-9
    return x / m * peak


def osc(f, d, shape="sine", phase=0.0):
    """oscillator with (array) frequency"""
    n = int(SR * d)
    f = np.broadcast_to(np.asarray(f, dtype=float), (n,))
    ph = 2 * np.pi * np.cumsum(f) / SR + phase
    if shape == "saw":
        return 2 * ((ph / (2 * np.pi)) % 1.0) - 1
    if shape == "tri":
        return 2 * np.abs(2 * ((ph / (2 * np.pi)) % 1.0) - 1) - 1
    return np.sin(ph)


# ------------------------------------------------------------- transitions --
def whoosh(d=0.55, seed=1, variant=0):
    d = [0.5, 0.62, 0.42][variant % 3] if d == 0.55 else d
    n = int(SR * d)
    x = noise(n, seed + variant)
    rise = np.sin(np.linspace(0, np.pi, n)) ** (1.6 + 0.4 * variant)
    y = sweep_lp(x, 300, 5000 + 1500 * variant) - sweep_lp(x, 120, 900)
    y = hp(y, 180) * rise
    # light stereo-ish air: add a softer delayed copy
    return nrm(y)


def zoom_hit(d=0.6, seed=2):
    n = int(SR * d)
    a = whoosh(0.4, seed)
    out = np.zeros(n)
    out[: len(a)] += a * 0.8
    k = int(0.34 * SR)
    th = thump(0.26, seed)
    out[k:k + len(th)] += th[: n - k] * 0.7
    return nrm(out)


def impact_whoosh(d=0.7, seed=3):
    return zoom_hit(d, seed)


def slowmo(d=1.1, seed=4):
    t = t_(d)
    x = sweep_lp(noise(len(t), seed), 1200, 150) * np.sin(np.linspace(0, np.pi, len(t))) ** 1.2
    sub = np.sin(2 * np.pi * np.cumsum(np.linspace(90, 40, len(t))) / SR) * np.exp(-t * 2.5) * 0.6
    return nrm(hp(x, 60) + sub)


def riser(d=1.4, seed=5):
    t = t_(d)
    f = 180 * np.exp(t / d * np.log(5))
    x = osc(f, d) * 0.3 + sweep_lp(noise(len(t), seed), 300, 7000) * 0.7
    return nrm(hp(x, 120) * (np.linspace(0, 1, len(t)) ** 2.2) * env(len(t), 0.01, 0.06, 1))


def thump(d=0.3, seed=6):
    t = t_(d)
    body = np.sin(2 * np.pi * np.cumsum(110 * np.exp(-t * 18) + 48) / SR) * np.exp(-t * 16)
    click = hp(noise(len(t), seed), 2500) * np.exp(-t * 120) * 0.25
    return nrm(body + click)


def impact(d=0.45, seed=7):
    """soft UI impact for info boxes: low thump + short bright tick + airy tail"""
    t = t_(d)
    tick = bp(noise(len(t), seed), 2500, 7000) * np.exp(-t * 70) * 0.35
    ring = np.sin(2 * np.pi * 880 * t) * np.exp(-t * 22) * 0.12
    x = thump(d, seed) * 0.9 + tick + ring
    return nrm(x * env(len(t), 0.001, 0.08, 1))


def tick(d=1.6, seed=8):
    """stopwatch ticking"""
    x = np.zeros(int(SR * d))
    for k in range(int(d / 0.25)):
        o = int(k * 0.25 * SR)
        L = int(0.018 * SR)
        tt = np.arange(L) / SR
        x[o:o + L] += bp(noise(L, seed + k), 3000, 9000) * np.exp(-tt * 300) * (1 if k % 2 == 0 else 0.6)
    return nrm(x)


def pop(d=0.16, seed=9):
    t = t_(d)
    return nrm(np.sin(2 * np.pi * np.cumsum(700 * np.exp(-t * 20) + 260) / SR) * np.exp(-t * 30))


# ----------------------------------------------------------------- animals --
def roar(d=2.0, seed=10):
    """big-cat roar: low pulsed fundamental + noisy formants, rising then falling"""
    t = t_(d)
    shape = np.sin(np.clip(t / d, 0, 1) * np.pi) ** 0.7
    f0 = 85 + 40 * np.sin(np.clip(t / d, 0, 1) * np.pi) + 6 * np.sin(2 * np.pi * 7 * t)
    src = osc(f0, d, "saw") * 0.7 + noise(len(t), seed) * 0.5
    voc = bp(src, 180, 520) * 1.0 + bp(src, 650, 1200) * 0.55 + bp(src, 1500, 2600) * 0.18
    grit = 1 + 0.35 * np.sign(np.sin(2 * np.pi * 28 * t)) * np.random.default_rng(seed).uniform(0.6, 1, len(t))
    return nrm(lp(voc * grit, 3500) * shape * env(len(t), 0.08, 0.5, 1.5))


def growl(d=1.4, seed=11):
    t = t_(d)
    f0 = 70 + 10 * np.sin(2 * np.pi * 3 * t)
    src = osc(f0, d, "saw") * 0.6 + noise(len(t), seed) * 0.6
    am = 0.6 + 0.4 * (np.sin(2 * np.pi * 22 * t) > 0)
    return nrm(lp(bp(src, 120, 900) * am, 2000) * env(len(t), 0.1, 0.4, 1.2))


def howl(d=2.6, seed=12):
    t = t_(d)
    u = t / d
    f = 420 + 260 * np.sin(np.clip(u * 1.2, 0, 1) * np.pi / 2) - 180 * np.clip(u - 0.7, 0, 1) / 0.3 + 6 * np.sin(2 * np.pi * 5.5 * t)
    x = osc(f, d) + 0.35 * osc(2 * f, d) + 0.12 * osc(3 * f, d) + bp(noise(len(t), seed), 400, 1600) * 0.08
    return nrm(x * env(len(t), 0.35, 0.8, 1.3))


def trumpet(d=1.6, seed=13):
    t = t_(d)
    f = 360 + 90 * np.sin(np.clip(t / d, 0, 1) * np.pi) + 12 * np.sin(2 * np.pi * 6 * t)
    x = osc(f, d, "saw")
    x = bp(x, 300, 3200) + 0.3 * bp(noise(len(t), seed), 800, 3000)
    return nrm(np.tanh(x * 2.5) * env(len(t), 0.05, 0.4, 1.2))


def screech(d=1.0, seed=14):
    t = t_(d)
    f = 2600 - 900 * (t / d) + 200 * np.sin(2 * np.pi * 30 * t)
    x = osc(f, d) * 0.6 + bp(noise(len(t), seed), 2000, 5000) * 0.4
    return nrm(x * env(len(t), 0.02, 0.5, 1.5))


def whale(d=3.0, seed=15):
    t = t_(d)
    f = 120 + 80 * np.sin(2 * np.pi * 0.25 * t + 1) + 40 * np.sin(2 * np.pi * 0.6 * t)
    x = osc(f, d) + 0.4 * osc(f * 2.01, d) + 0.2 * osc(f * 3.02, d)
    rev = np.convolve(x, np.exp(-np.arange(int(0.4 * SR)) / (0.12 * SR)) * 0.002, mode="same")
    return nrm((x + rev * 3) * env(len(t), 0.6, 1.0, 1.0))


def dolphin(d=1.2, seed=16):
    t = t_(d)
    f = 6000 + 3000 * np.sin(2 * np.pi * 2.5 * t) ** 3
    x = osc(f, d) * env(len(t), 0.02, 0.3)
    clicks = np.zeros(len(t))
    for k in range(18):
        i = int((0.05 + k * 0.045) * SR)
        clicks[i:i + 60] += noise(60, seed + k) * np.exp(-np.arange(60) / 10)
    return nrm(x * 0.6 + hp(clicks, 3000))


def hiss(d=1.2, seed=17):
    n = int(SR * d)
    return nrm(bp(noise(n, seed), 3000, 9000) * env(n, 0.1, 0.5, 1.0))


def grunt(d=0.8, seed=18):
    t = t_(d)
    x = osc(65 + 20 * np.exp(-t * 4), d, "saw") + noise(len(t), seed) * 0.3
    return nrm(lp(x, 700) * env(len(t), 0.03, 0.5, 1.5) * (0.7 + 0.3 * np.sin(2 * np.pi * 14 * t)))


def neigh(d=1.3, seed=19):
    t = t_(d)
    f = 700 + 300 * np.sin(np.clip(t / d, 0, 1) * np.pi) + 60 * np.sin(2 * np.pi * 11 * t)
    x = osc(f, d, "saw")
    return nrm(bp(x, 500, 3000) * env(len(t), 0.05, 0.5, 1.4))


def snort(d=0.5, seed=20):
    n = int(SR * d)
    return nrm(bp(noise(n, seed), 300, 2500) * env(n, 0.01, 0.35, 1.5))


# ------------------------------------------------------------------- foley --
def _steps(d, period, seed, low=True, jitter=0.03):
    x = np.zeros(int(SR * d))
    rng = np.random.default_rng(seed)
    k = 0
    while True:
        o = int((k * period + rng.uniform(-jitter, jitter)) * SR)
        if o >= len(x) - 10:
            break
        if o >= 0:
            L = min(int(0.12 * SR), len(x) - o)
            tt = np.arange(L) / SR
            hit = (np.sin(2 * np.pi * (55 if low else 120) * tt) * 1.0 + lp(noise(L, seed + k), 900 if low else 2500) * 0.6) * np.exp(-tt * (28 if low else 45))
            x[o:o + L] += hit * rng.uniform(0.7, 1.0)
        k += 1
    return nrm(x)


def heavy_steps(d=2.5, seed=21):
    return _steps(d, 0.62, seed, True)


def run_steps(d=2.0, seed=22):
    return _steps(d, 0.2, seed, False, 0.01)


def gallop(d=2.0, seed=23):
    x = np.zeros(int(SR * d))
    for base in np.arange(0, d, 0.42):
        for off in (0, 0.07, 0.15, 0.21):
            o = int((base + off) * SR)
            if o < len(x) - 10:
                L = min(int(0.08 * SR), len(x) - o)
                tt = np.arange(L) / SR
                x[o:o + L] += (np.sin(2 * np.pi * 90 * tt) + lp(noise(L, o), 1500) * 0.5) * np.exp(-tt * 40)
    return nrm(x)


def wings(d=2.0, seed=24):
    t = t_(d)
    am = np.maximum(0, np.sin(2 * np.pi * 1.6 * t)) ** 2
    return nrm(bp(noise(len(t), seed), 200, 1500) * am * env(len(t), 0.1, 0.3, 1.0))


def splash(d=1.5, seed=25):
    t = t_(d)
    x = bp(noise(len(t), seed), 300, 6000) * np.exp(-t * 3.5)
    bub = np.zeros(len(t))
    rng = np.random.default_rng(seed)
    for k in range(25):
        o = int(rng.uniform(0.1, d - 0.2) * SR)
        L = int(0.05 * SR)
        f = rng.uniform(500, 1500)
        bub[o:o + L] += np.sin(2 * np.pi * np.cumsum(np.linspace(f, f * 1.6, L)) / SR) * np.exp(-np.arange(L) / (0.012 * SR)) * 0.3
    return nrm(x + bub + thump(d, seed) * 0.5 * (t < 0.3))


def bubbles(d=1.5, seed=26):
    x = np.zeros(int(SR * d))
    rng = np.random.default_rng(seed)
    for k in range(30):
        o = int(rng.uniform(0, d - 0.1) * SR)
        L = int(0.04 * SR)
        f = rng.uniform(400, 1400)
        x[o:o + L] += np.sin(2 * np.pi * np.cumsum(np.linspace(f, f * 1.8, L)) / SR) * np.exp(-np.arange(L) / (0.01 * SR))
    return nrm(x)


# ---------------------------------------------------------------- ambience --
def _birds(n, seed, density=0.6, lo=2500, hi=4500):
    rng = np.random.default_rng(seed)
    x = np.zeros(n)
    for k in range(int(n / SR * density * 3)):
        o = int(rng.uniform(0, n / SR - 0.4) * SR)
        L = int(rng.uniform(0.06, 0.18) * SR)
        tt = np.arange(L) / SR
        f = rng.uniform(lo, hi) + rng.uniform(400, 1200) * np.sin(2 * np.pi * rng.uniform(10, 35) * tt)
        x[o:o + L] += np.sin(2 * np.pi * np.cumsum(f) / SR) * np.sin(np.linspace(0, np.pi, L)) * rng.uniform(0.2, 1)
    return x


def _wind(n, seed, f=500, depth=0.5):
    t = np.arange(n) / SR
    mod = 1 + depth * np.sin(2 * np.pi * 0.11 * t + seed) * np.sin(2 * np.pi * 0.037 * t)
    return bp(noise(n, seed), f * 0.3, f * 2) * mod


def _insects(n, seed):
    t = np.arange(n) / SR
    rng = np.random.default_rng(seed)
    x = np.zeros(n)
    for k in range(3):
        f = rng.uniform(3800, 6000)
        chirp = (np.sin(2 * np.pi * rng.uniform(14, 30) * t) > 0.3).astype(float)
        x += np.sin(2 * np.pi * f * t) * chirp * (0.5 + 0.5 * np.sin(2 * np.pi * rng.uniform(0.05, 0.2) * t + k))
    return lp(x, 7000)


def ambience(biome, d, seed=30, time="day"):
    n = int(SR * d)
    if biome in ("forest", "river", "plains", "meadow", "prairie", "lake"):
        x = _wind(n, seed, 700, 0.6) * 0.5 + _birds(n, seed, 0.5 if time != "night" else 0.05) * 0.25
        if biome in ("river", "lake"):
            x += bp(noise(n, seed + 3), 800, 5000) * 0.25 * (1 + 0.2 * np.sin(np.arange(n) / SR * 3))
        if time == "night":
            x += _insects(n, seed) * 0.18
    elif biome == "jungle":
        x = _insects(n, seed) * 0.3 + _birds(n, seed, 0.9, 1500, 3800) * 0.3 + _wind(n, seed, 600, 0.3) * 0.3
    elif biome == "savanna":
        x = _wind(n, seed, 450, 0.7) * 0.7 + _insects(n, seed) * 0.12 + _birds(n, seed, 0.15) * 0.12
    elif biome in ("desert", "arctic", "mountain", "ice"):
        x = _wind(n, seed, 380 if biome != "mountain" else 520, 0.9) * 1.0
    elif biome in ("ocean", "coast"):
        t = np.arange(n) / SR
        swell = 0.55 + 0.45 * np.sin(2 * np.pi * t / 6.5) ** 2
        x = lp(noise(n, seed), 1800) * swell + _wind(n, seed, 600, 0.3) * 0.3
    elif biome == "underwater":
        bub = np.tile(bubbles(4.0, seed), int(np.ceil(d / 4.0)))[:n] * 0.15
        x = lp(noise(n, seed), 260, 4) * 2.0 + bub
    else:
        x = _wind(n, seed, 500, 0.5)
    return nrm(x * env(n, 0.8, 0.8, 1.0), 0.7)


# ----------------------------------------------------------------- music ----
def music(d, seed=40, bpm=84, mood="wonder"):
    """discreet procedural underscore: warm pad chords + sparse soft plucks (meant to sit ~20 dB under the voice)"""
    n = int(SR * d)
    t = np.arange(n) / SR
    beat = 60 / bpm
    bar = beat * 4
    prog = {"wonder": [(57, 60, 64, 69), (53, 57, 60, 65), (48, 52, 55, 60), (55, 59, 62, 67)],
            "tension": [(57, 60, 64, 67), (58, 62, 65, 69), (57, 60, 64, 68), (55, 58, 62, 65)]}[mood]
    hz = lambda m: 440 * 2 ** ((m - 69) / 12)
    pad = np.zeros(n)
    for b in range(int(np.ceil(d / bar)) + 1):
        ch = prog[b % len(prog)]
        s0, s1 = int(b * bar * SR), int(min(n, (b + 1) * bar * SR + 0.6 * SR))
        if s0 >= n:
            break
        L = s1 - s0
        tt = np.arange(L) / SR
        seg = np.zeros(L)
        for k, m in enumerate(ch):
            for det in (-0.9, 0.9):
                seg += np.sin(2 * np.pi * (hz(m) + det) * tt + k) * (0.6 if k else 0.9)
        e = np.minimum(1, tt / 0.9) * np.minimum(1, (L / SR - tt) / 0.6)
        pad[s0:s1] += seg * e
    pad = lp(pad, 1400)
    pl = np.zeros(n)
    rng = np.random.default_rng(seed)
    pat = [0, 2, 3, 1, 2, 0, 3, 2]
    for i in range(int(d / (beat / 2))):
        if rng.random() < 0.42:
            continue
        ch = prog[int(i * beat / 2 / bar) % len(prog)]
        m = ch[pat[i % len(pat)]] + 12
        o = int(i * beat / 2 * SR)
        L = min(int(1.2 * SR), n - o)
        if L <= 0:
            break
        tt = np.arange(L) / SR
        f = hz(m)
        pl[o:o + L] += (np.sin(2 * np.pi * f * tt) + 0.3 * np.sin(4 * np.pi * f * tt) * np.exp(-tt * 6)) * np.exp(-tt * 3.2) * rng.uniform(0.5, 0.9)
    bass = np.zeros(n)
    for b in range(int(np.ceil(d / bar))):
        o = int(b * bar * SR)
        L = min(int(bar * SR), n - o)
        if L <= 0:
            break
        tt = np.arange(L) / SR
        bass[o:o + L] += np.sin(2 * np.pi * hz(prog[b % len(prog)][0] - 12) * tt) * np.minimum(1, tt / 0.05) * np.exp(-tt * 0.9)
    x = pad * 0.5 + lp(pl, 5000) * 0.35 + bass * 0.35
    return nrm(x * env(n, 2.0, 2.5, 1.0), 0.8)


LIBRARY = {
    "whoosh": (whoosh, "whoosh"), "zoom_hit": (zoom_hit, "whoosh"), "impact_whoosh": (impact_whoosh, "whoosh"), "slowmo": (slowmo, "whoosh"),
    "riser": (riser, "riser"), "impact": (impact, "impact"), "tick": (tick, "impact"), "pop": (pop, "impact"), "thump": (thump, "impact"),
    "roar": (roar, "animal"), "growl": (growl, "animal"), "howl": (howl, "animal"), "trumpet": (trumpet, "animal"), "screech": (screech, "animal"),
    "whale": (whale, "animal"), "dolphin": (dolphin, "animal"), "hiss": (hiss, "animal"), "grunt": (grunt, "animal"), "neigh": (neigh, "animal"), "snort": (snort, "animal"),
    "heavy_steps": (heavy_steps, "foley"), "run_steps": (run_steps, "foley"), "gallop": (gallop, "foley"), "wings": (wings, "foley"),
    "splash": (splash, "foley"), "bubbles": (bubbles, "foley"),
}

AUDIO_EXT = (".wav", ".mp3", ".ogg", ".flac", ".m4a", ".aac")


def channels(path):
    out = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "a:0", "-show_entries", "stream=channels", "-of", "csv=p=0", path],
                         capture_output=True, text=True).stdout.strip()
    return int(out or 1)


def load_audio(path, sr=SR, stereo=False):
    """decode to float64 at 48 kHz. Mono sources are duplicated to L/R without pan-law attenuation."""
    nch = 2 if (stereo and channels(path) >= 2) else 1
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-ac", str(nch), "-ar", str(sr), "-f", "f32le", "-"],
                         capture_output=True, check=True).stdout
    x = np.frombuffer(raw, dtype=np.float32).astype(np.float64)
    if stereo:
        return x.reshape(-1, 2) if nch == 2 else np.stack([x, x], axis=1)
    return x


class SoundBank:
    """resolves a sound name: user recordings first (project, then repo library), procedural fallback."""

    def __init__(self, dirs):
        self.dirs = [d for d in dirs if d and os.path.isdir(d)]
        self.cache = {}
        self.used = {}

    def files_for(self, name):
        out = []
        for d in self.dirs:
            out += sorted(f for f in glob.glob(os.path.join(d, name, "*")) if f.lower().endswith(AUDIO_EXT))
            out += sorted(f for f in glob.glob(os.path.join(d, name + ".*")) if f.lower().endswith(AUDIO_EXT))
        return out

    def get(self, name, dur=None, variant=0, seed=0):
        key = (name, dur, variant, seed)
        if key in self.cache:
            return self.cache[key]
        files = self.files_for(name)
        if files:
            f = files[int(hashlib.md5(f"{name}{variant}{seed}".encode()).hexdigest(), 16) % len(files)]
            x = load_audio(f)
            if dur and len(x) > dur * SR * 1.2:
                x = x[: int(dur * SR)] * env(int(dur * SR), 0.005, min(0.4, dur * 0.3), 1.0)
            src = "file:" + os.path.relpath(f, ROOT)
        elif name in LIBRARY:
            fn = LIBRARY[name][0]
            kw = {}
            if dur:
                kw["d"] = dur
            if name == "whoosh":
                kw["variant"] = variant
            x = fn(seed=seed + 1, **kw)
            src = "procedural"
        else:
            return None
        self.used[name] = src
        self.cache[key] = x
        return x


def category(name):
    return LIBRARY.get(name, (None, "foley"))[1]
