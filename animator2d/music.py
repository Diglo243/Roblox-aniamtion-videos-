"""Tiny procedural background music: playful marimba/pizzicato loop + suspense section."""
import numpy as np

SR = 48000


def _note(f, d, kind="marimba"):
    n = int(d * SR)
    t = np.arange(n) / SR
    if kind == "marimba":
        x = np.sin(2 * np.pi * f * t) * np.exp(-t * 9) + 0.35 * np.sin(2 * np.pi * f * 4 * t) * np.exp(-t * 30)
    elif kind == "bass":
        x = (np.sin(2 * np.pi * f * t) + 0.3 * np.sin(2 * np.pi * f * 2 * t)) * np.exp(-t * 6)
    elif kind == "pad":
        x = sum(np.sin(2 * np.pi * f * k * t + k) / k for k in (1, 2, 3)) * np.minimum(1, t / 0.4) * np.exp(-t * 0.8)
    elif kind == "tick":
        rng = np.random.default_rng(int(f))
        x = rng.standard_normal(n) * np.exp(-t * 80)
        x = np.diff(np.concatenate([[0], x]))
    else:
        x = np.zeros(n)
    a = min(n, 200)
    x[:a] *= np.linspace(0, 1, a)
    return x


def hz(m):
    return 440.0 * 2 ** ((m - 69) / 12)


def generate(duration, sections, bpm=112):
    """sections: [(t0, t1, mood)] mood in fun|suspense|silent."""
    n = int(duration * SR) + SR
    out = np.zeros(n)
    beat = 60.0 / bpm
    prog = [(60, [64, 67, 72]), (57, [60, 64, 69]), (53, [57, 60, 65]), (55, [59, 62, 67])]
    pattern = [0, 2, 1, 2, 0, 2, 1, 2]

    def add(x, t, g):
        o = int(t * SR)
        L = min(len(x), n - o)
        if L > 0 and o >= 0:
            out[o:o + L] += x[:L] * g

    for (t0, t1, mood) in sections:
        if mood == "fun":
            step = beat / 2
            i = 0
            t = t0
            while t < t1:
                bar = int((t - t0) / (beat * 4)) % 4
                root, ch = prog[bar]
                if i % 4 == 0:
                    add(_note(hz(root - 24), beat * 1.6, "bass"), t, 0.55)
                if i % 4 == 2:
                    add(_note(hz(root - 17), beat * 1.0, "bass"), t, 0.35)
                add(_note(hz(ch[pattern[i % 8]] + 12), step * 2.5, "marimba"), t, 0.22)
                if i % 2 == 1:
                    add(_note(i, 0.05, "tick"), t, 0.10)
                t += step
                i += 1
        elif mood == "suspense":
            t = t0
            i = 0
            while t < t1:
                add(_note(hz(45), beat * 2, "bass"), t, 0.6)
                add(_note(hz(46 if i % 2 else 45) + 0.0, beat * 2.2, "pad"), t, 0.10)
                add(_note(hz(81 + (i % 3)), beat, "marimba"), t + beat, 0.08)
                t += beat * 2
                i += 1
    m = np.max(np.abs(out)) or 1
    return out[: int(duration * SR)] / m * 0.9
