"""Extra UI-style sound effects for the 2D pencil style (blips, bloops, clicks, thuds) on top of director/sfx.py."""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "director"))
import sfx as S  # noqa: E402

SR = S.SR


def _tone(f, d, decay=18.0):
    t = S._t(d)
    return np.sin(2 * np.pi * f * t) * np.exp(-t * decay) * S._env(len(t), 0.002, 0.02)


def blip(d=0.12, f=2350):
    return S._norm(_tone(f, d, 30) + 0.3 * _tone(f * 2, d, 40))


def bloop(d=0.32):
    x = np.zeros(int(SR * d))
    a, b = _tone(1760, 0.14, 22), _tone(2350, 0.18, 20)
    x[: len(a)] += a
    o = int(0.085 * SR)
    x[o:o + len(b)] += b[: len(x) - o]
    return S._norm(x)


def blips(d=0.6):
    x = np.zeros(int(SR * d))
    for i, f in enumerate((1568, 1976, 2349, 2794)):
        b = _tone(f, 0.12, 28)
        o = int(i * 0.09 * SR)
        x[o:o + len(b)] += b[: len(x) - o]
    return S._norm(x)


def click(d=0.08):
    t = S._t(d)
    return S._norm(S._noise(len(t), 3) * np.exp(-t * 160) + 0.5 * np.sin(2 * np.pi * 3200 * t) * np.exp(-t * 120))


def thud(d=0.4):
    t = S._t(d)
    f = 140 * np.exp(-t * 9) + 45
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 11) + 0.25 * S._lp(S._noise(len(t), 5), 0.08) * np.exp(-t * 30)
    return S._norm(x)


def slide(d=0.9):
    t = S._t(d)
    f = 300 + 500 * (t / d) ** 1.3
    return S._norm(np.sin(2 * np.pi * np.cumsum(f) / SR) * S._env(len(t), 0.05, 0.2))


S.LIBRARY.update({"blip": blip, "bloop": bloop, "blips": blips, "click": click, "thud": thud, "slide": slide})
render_bed = S.render_bed
