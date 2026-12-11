"""ITU-R BS.1770-4 / EBU R128 loudness (integrated, momentary, short-term) and true peak, in numpy."""
import numpy as np
from scipy.signal import lfilter, resample_poly

SR = 48000
# K-weighting at 48 kHz
_B1, _A1 = [1.53512485958697, -2.69169618940638, 1.19839281085285], [1.0, -1.69065929318241, 0.73248077421585]
_B2, _A2 = [1.0, -2.0, 1.0], [1.0, -1.99004745483398, 0.99007225036621]


def _stereo(x):
    x = np.asarray(x, dtype=np.float64)
    return x[:, None] if x.ndim == 1 else x


def kweight(x):
    x = _stereo(x)
    return lfilter(_B2, _A2, lfilter(_B1, _A1, x, axis=0), axis=0)


def _block_power(y, win=0.4, hop=0.1):
    n, w, h = len(y), int(win * SR), int(hop * SR)
    if n < w:
        w = max(1, n)
    c = np.cumsum(np.concatenate([np.zeros((1, y.shape[1])), y ** 2]), axis=0)
    starts = np.arange(0, max(1, n - w + 1), h)
    p = (c[starts + w] - c[starts]) / w  # per channel mean square
    return starts, p.sum(axis=1)  # channel weights 1.0 (L, R)


def integrated(x):
    """integrated loudness (LUFS) with absolute (-70) and relative (-10 LU) gating"""
    y = kweight(x)
    if y.shape[1] == 1:  # mono played on two speakers
        y = np.repeat(y, 2, axis=1)
    _, p = _block_power(y)
    lk = -0.691 + 10 * np.log10(p + 1e-12)
    g = p[lk > -70]
    if not len(g):
        return -70.0
    rel = -0.691 + 10 * np.log10(g.mean()) - 10
    g2 = p[(lk > -70) & (lk > rel)]
    return float(-0.691 + 10 * np.log10(g2.mean() + 1e-12)) if len(g2) else -70.0


def momentary(x, hop=0.1):
    """(times, LUFS) of 400 ms windows every `hop` s"""
    y = kweight(x)
    if y.shape[1] == 1:
        y = np.repeat(y, 2, axis=1)
    st, p = _block_power(y, 0.4, hop)
    return st / SR, -0.691 + 10 * np.log10(p + 1e-12)


def max_momentary(x):
    _, m = momentary(x, 0.05)
    return float(m.max()) if len(m) else -70.0


def true_peak_db(x, os_=4):
    x = _stereo(x)
    up = resample_poly(x, os_, 1, axis=0)
    return float(20 * np.log10(np.max(np.abs(up)) + 1e-12))


def db(x):
    return 10 ** (x / 20)
