# Musique originale + bruitages synthétisés + placement de la voix off
import json, math, numpy as np, soundfile as sf
from scipy import signal
from scipy.signal import fftconvolve
import librosa

SR = 44100
rng = np.random.default_rng(7)


def note(n):  # n : nom ex 'A4' ou midi int
    if isinstance(n, (int, float)):
        return 440 * 2 ** ((n - 69) / 12)
    names = {'C': 0, 'D': 2, 'E': 4, 'F': 5, 'G': 7, 'A': 9, 'B': 11}
    k = names[n[0]]
    i = 1
    if n[1] in '#b':
        k += 1 if n[1] == '#' else -1
        i = 2
    o = int(n[i:])
    return 440 * 2 ** ((k + 12 * (o + 1) - 69) / 12)


def env(n, a=0.01, r=0.1, sus=1.0):
    e = np.ones(n) * sus
    na, nr = max(1, int(a * SR)), max(1, int(r * SR))
    e[:na] = np.linspace(0, 1, na) * sus if na < n else np.linspace(0, 1, n)[:n]
    if nr < n:
        e[-nr:] *= np.linspace(1, 0, nr)
    return e


def lp(x, fc, order=2):
    b, a = signal.butter(order, min(fc / (SR / 2), 0.99), 'low')
    return signal.lfilter(b, a, x)


def hp(x, fc, order=2):
    b, a = signal.butter(order, min(fc / (SR / 2), 0.99), 'high')
    return signal.lfilter(b, a, x)


def bp(x, f1, f2, order=2):
    b, a = signal.butter(order, [f1 / (SR / 2), min(f2 / (SR / 2), 0.99)], 'band')
    return signal.lfilter(b, a, x)


# --------------------------------------------------------------- instruments
def piano(f, d, vel=0.6):
    n = int(d * SR)
    t = np.arange(n) / SR
    x = np.zeros(n)
    for k in range(1, 9):
        fk = f * k * (1 + 0.0004 * k * k)
        if fk > 15000:
            break
        x += (vel / k ** 1.6) * np.sin(2 * np.pi * fk * t) * np.exp(-t * (1.2 + 0.7 * k))
    x *= env(n, 0.004, min(0.25, d * 0.3))
    return x


def musicbox(f, d, vel=0.5):
    n = int(d * SR)
    t = np.arange(n) / SR
    x = vel * (np.sin(2 * np.pi * f * t) * np.exp(-t * 3) + 0.4 * np.sin(2 * np.pi * f * 2.76 * t) * np.exp(-t * 7) + 0.2 * np.sin(2 * np.pi * f * 5.4 * t) * np.exp(-t * 12))
    return x * env(n, 0.002, 0.05)


def saw(f, t, nh=14):
    x = np.zeros_like(t)
    fm = np.max(f)
    ph = 2 * np.pi * (np.cumsum(f * np.ones_like(t)) / SR if np.ndim(f) else f * t)
    for k in range(1, nh + 1):
        if fm * k > 12000:
            break
        x += np.sin(k * ph) / k
    return x


def pad(fs, d, bright=1200, vel=0.25, att=0.8, rel=1.0, vib=0.0):
    n = int(d * SR)
    t = np.arange(n) / SR
    x = np.zeros(n)
    for f in fs:
        for det in (-0.004, 0, 0.004):
            ff = f * (1 + det)
            if vib:
                ph = 2 * np.pi * np.cumsum(ff * (1 + vib * np.sin(2 * np.pi * 5.2 * t))) / SR
                xx = np.zeros(n)
                for k in range(1, 10):
                    xx += np.sin(k * ph) / k
                x += xx
            else:
                x += saw(ff, t, 10)
    x = lp(x, bright)
    return vel * x / (len(fs) * 3) * env(n, att, rel)


def pluck(f, d, vel=0.5, damp=0.996):
    n = int(d * SR)
    N = max(2, int(SR / f))
    buf = rng.uniform(-1, 1, N)
    out = np.zeros(n)
    for i in range(n):
        out[i] = buf[i % N]
        buf[i % N] = damp * 0.5 * (buf[i % N] + buf[(i + 1) % N])
    return vel * lp(out, 4000) * env(n, 0.002, 0.05)


def bass(f, d, vel=0.5):
    n = int(d * SR)
    t = np.arange(n) / SR
    x = np.sin(2 * np.pi * f * t) + 0.35 * np.sin(4 * np.pi * f * t)
    return vel * x * env(n, 0.005, 0.08) * np.exp(-t * 1.2)


def kick(vel=0.9):
    n = int(0.4 * SR)
    t = np.arange(n) / SR
    f = 50 + 110 * np.exp(-t * 30)
    return vel * np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 9)


def snare(vel=0.5):
    n = int(0.25 * SR)
    t = np.arange(n) / SR
    return vel * (hp(rng.normal(0, 1, n), 1500) * np.exp(-t * 18) * 0.7 + np.sin(2 * np.pi * 190 * t) * np.exp(-t * 25) * 0.5)


def hat(vel=0.2, d=0.05):
    n = int(d * SR)
    t = np.arange(n) / SR
    return vel * hp(rng.normal(0, 1, n), 7000) * np.exp(-t * 60)


def taiko(vel=0.9):
    n = int(0.9 * SR)
    t = np.arange(n) / SR
    f = 70 + 40 * np.exp(-t * 12)
    return vel * (np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 5) + 0.25 * lp(rng.normal(0, 1, n), 800) * np.exp(-t * 20))


def cymbal(vel=0.3):
    n = int(2.5 * SR)
    t = np.arange(n) / SR
    return vel * hp(rng.normal(0, 1, n), 5000) * np.exp(-t * 2)


def shaker(vel=0.12):
    n = int(0.08 * SR)
    t = np.arange(n) / SR
    return vel * bp(rng.normal(0, 1, n), 4000, 10000) * np.sin(np.pi * t / 0.08)


def mix_in(buf, x, t0):
    i = int(t0 * SR)
    if i >= len(buf):
        return
    j = min(len(buf), i + len(x))
    buf[i:j] += x[:j - i]


CH = {  # accords (notes midi)
    'C': [60, 64, 67], 'Am': [57, 60, 64], 'F': [53, 57, 60], 'G': [55, 59, 62], 'Dm': [50, 53, 57], 'Bb': [58, 62, 65], 'Em': [52, 55, 59],
    'D': [50, 54, 57], 'A': [57, 61, 64], 'Bm': [59, 62, 66], 'E': [52, 56, 59], 'Fmaj7': [53, 57, 60, 64], 'Em7': [52, 55, 59, 62],
    'Dm7': [50, 53, 57, 60], 'Cmaj7': [48, 52, 55, 59], 'Gm': [55, 58, 62], 'Eb': [51, 55, 58], 'Cm': [48, 51, 55], 'Ab': [56, 60, 63],
}


def mood(name, dur):
    n = int(dur * SR) + SR
    L = np.zeros(n)
    def loop(bpm, prog, per_bar):
        bar = 4 * 60 / bpm
        t = 0.0
        i = 0
        while t < dur + bar:
            per_bar(t, prog[i % len(prog)], bar, i)
            t += bar
            i += 1
    if name == 'lullaby':
        mel = [72, 76, 79, 76, 74, 77, 81, 77, 72, 76, 79, 84, 83, 79, 74, 71]
        def b(t, c, bar, i):
            mix_in(L, pad([note(x) for x in CH[c]], bar + 0.5, 900, 0.22), t)
            for k in range(4):
                mix_in(L, musicbox(note(mel[(i * 4 + k) % 16]), 1.2, 0.35), t + k * bar / 4)
            mix_in(L, piano(note(CH[c][0] - 12), bar, 0.35), t)
        loop(70, ['C', 'Am', 'F', 'G'], b)
    elif name == 'playful':
        def b(t, c, bar, i):
            q = bar / 8
            for k in range(8):
                if k % 2 == 0:
                    mix_in(L, pluck(note(CH[c][0] - 12), 0.3, 0.5), t + k * q)
                else:
                    mix_in(L, pluck(note(CH[c][(k // 2) % 3] + 12), 0.25, 0.35), t + k * q)
            for k in (2, 6):
                mix_in(L, snare(0.18), t + k * q)
            for k in range(8):
                mix_in(L, shaker(), t + k * q)
            mix_in(L, musicbox(note(CH[c][2] + 12), 0.8, 0.2), t + bar / 2)
        loop(112, ['G', 'Em', 'C', 'D'], b)
    elif name == 'sad':
        def b(t, c, bar, i):
            mix_in(L, pad([note(x - 12) for x in CH[c]], bar + 1.0, 700, 0.3, att=1.2, vib=0.003), t)
            notes = CH[c] + [CH[c][1] + 12]
            for k in range(8):
                mix_in(L, piano(note(notes[[0, 1, 2, 3, 2, 1, 2, 1][k]]), 1.6, 0.32), t + k * bar / 8)
            mix_in(L, piano(note(CH[c][0] - 24), bar, 0.4), t)
        loop(64, ['Am', 'F', 'C', 'G'], b)
    elif name == 'emotional':
        mel = [69, 72, 74, 72, 77, 76, 74, 72]
        def b(t, c, bar, i):
            mix_in(L, pad([note(x - 12) for x in CH[c]], bar + 1.0, 1400, 0.35, att=0.6, vib=0.004), t)
            mix_in(L, piano(note(mel[(i * 2) % 8]), 2.0, 0.45), t)
            mix_in(L, piano(note(mel[(i * 2 + 1) % 8]), 2.0, 0.4), t + bar / 2)
            for k in range(4):
                mix_in(L, piano(note(CH[c][k % 3]), 1.2, 0.2), t + k * bar / 4)
        loop(70, ['F', 'C', 'Dm', 'Bb'], b)
    elif name == 'tension':
        def b(t, c, bar, i):
            q = bar / 8
            mix_in(L, pad([note(38), note(45), note(51 if i % 2 else 50)], bar + 0.5, 500, 0.35, att=0.3), t)
            for k in range(8):
                mix_in(L, bass(note(38), q * 0.9, 0.35), t + k * q)
                mix_in(L, hat(0.08), t + k * q + q / 2)
            mix_in(L, taiko(0.35), t)
            if i % 2:
                mix_in(L, taiko(0.25), t + bar * 0.75)
        loop(100, ['Dm'], b)
    elif name == 'hope':
        def b(t, c, bar, i):
            s = bar / 16
            notes = CH[c] + [CH[c][0] + 12]
            for k in range(16):
                mix_in(L, piano(note(notes[[0, 1, 2, 3, 2, 1, 2, 3][k % 8]] + 12), 0.8, 0.22), t + k * s)
            mix_in(L, pad([note(x) for x in CH[c]], bar + 0.5, 1500, 0.22), t)
            mix_in(L, bass(note(CH[c][0] - 24), bar, 0.4), t)
            if i >= 2:
                for k in range(4):
                    mix_in(L, kick(0.35), t + k * bar / 4)
        loop(84, ['C', 'G', 'Am', 'F'], b)
    elif name == 'upbeat':
        def b(t, c, bar, i):
            q = bar / 8
            for k in (0, 3, 6):
                for nn in CH[c]:
                    mix_in(L, pluck(note(nn), 0.4, 0.22), t + k * q)
            for k in range(8):
                mix_in(L, shaker(0.15), t + k * q)
            for k in (0, 3, 6):
                mix_in(L, bass(note(CH[c][0] - 24), q * 2.5, 0.45), t + k * q)
            mix_in(L, kick(0.5), t); mix_in(L, kick(0.5), t + bar / 2)
            mix_in(L, snare(0.25), t + bar / 4); mix_in(L, snare(0.25), t + 3 * bar / 4)
        loop(112, ['A', 'D', 'E', 'D'], b)
    elif name in ('rise', 'epic'):
        prog = ['Em', 'C', 'G', 'D'] if name == 'rise' else ['Dm', 'Bb', 'F', 'C']
        bpm = 96 if name == 'rise' else 90
        def b(t, c, bar, i):
            e = bar / 8
            for k in range(8):
                mix_in(L, pad([note(CH[c][k % 2 * 2] )], e * 0.9, 2500, 0.25, att=0.01, rel=0.05), t + k * e)
            mix_in(L, pad([note(x - 12) for x in CH[c]], bar + 0.3, 1800, 0.35, att=0.2, vib=0.003), t)
            mix_in(L, bass(note(CH[c][0] - 24), bar, 0.5), t)
            mix_in(L, taiko(0.6), t); mix_in(L, taiko(0.45), t + bar * 0.5)
            if name == 'epic' or i >= 2:
                mix_in(L, taiko(0.4), t + bar * 0.375); mix_in(L, taiko(0.4), t + bar * 0.875)
                for k in range(4):
                    mix_in(L, snare(0.12), t + bar * 0.75 + k * e / 2)
        loop(bpm, prog, b)
    elif name == 'triumph':
        def b(t, c, bar, i):
            mix_in(L, pad([note(x) for x in CH[c]] + [note(CH[c][0] + 12)], bar + 0.3, 3000, 0.45, att=0.05, vib=0.004), t)
            mix_in(L, pad([note(x - 12) for x in CH[c]], bar + 0.5, 1200, 0.3, att=0.4), t)
            mix_in(L, bass(note(CH[c][0] - 24), bar, 0.55), t)
            for k in range(4):
                mix_in(L, kick(0.7), t + k * bar / 4)
            mix_in(L, snare(0.35), t + bar / 4); mix_in(L, snare(0.35), t + 3 * bar / 4)
            for k in range(8):
                mix_in(L, hat(0.1), t + k * bar / 8)
            if i % 4 == 0:
                mix_in(L, cymbal(0.25), t)
        loop(100, ['C', 'G', 'Am', 'F'], b)
    elif name == 'lofi':
        def b(t, c, bar, i):
            x = sum(piano(note(nn), bar * 0.95, 0.25) for nn in CH[c])
            x = lp(x, 1800) * (1 + 0.15 * np.sin(2 * np.pi * 4 * np.arange(len(x)) / SR))
            mix_in(L, x, t)
            mix_in(L, kick(0.45), t); mix_in(L, kick(0.35), t + bar * 0.625)
            mix_in(L, snare(0.2), t + bar / 4); mix_in(L, snare(0.2), t + 3 * bar / 4)
            for k in range(8):
                mix_in(L, hat(0.06), t + k * bar / 8 + (0.02 if k % 2 else 0))
        loop(80, ['Fmaj7', 'Em7', 'Dm7', 'Cmaj7'], b)
        L += lp(rng.normal(0, 0.004, n), 3000)
    elif name == 'warm':
        def b(t, c, bar, i):
            e = bar / 8
            for k in range(8):
                mix_in(L, pluck(note(CH[c][[0, 1, 2, 1][k % 4]] + (12 if k >= 4 else 0)), 0.8, 0.3), t + k * e)
            mix_in(L, pad([note(x) for x in CH[c]], bar + 0.4, 1300, 0.22), t)
            mix_in(L, bass(note(CH[c][0] - 24), bar, 0.35), t)
        loop(90, ['D', 'A', 'Bm', 'G'], b)
    else:
        return np.zeros((n, 2))
    L = L[:n]
    # stéréo léger + réverb
    ir_n = int(2.2 * SR)
    ir = rng.normal(0, 1, ir_n) * np.exp(-np.arange(ir_n) / SR * 3)
    ir = lp(ir, 5000)
    wet = fftconvolve(L, ir)[:n]
    wet *= np.abs(L).max() / (np.abs(wet).max() + 1e-9)
    st = np.stack([L * 0.85 + wet * 0.3, np.roll(L, 220) * 0.85 + np.roll(wet, 500) * 0.3], 1)
    st /= np.abs(st).max() + 1e-9
    return st * 0.8


# --------------------------------------------------------------- bruitages
def noise(d):
    return rng.normal(0, 1, int(d * SR))


def tt(d):
    return np.arange(int(d * SR)) / SR


def S_pop():
    t = tt(0.09); f = 500 + 900 * t / 0.09
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 40)


def S_whoosh(d=0.5):
    x = noise(d); t = tt(d)
    out = np.zeros_like(x)
    seg = 512
    for i in range(0, len(x), seg):
        fc = 300 + 3000 * (i / len(x))
        out[i:i + seg] = bp(x[max(0, i - 2048):i + seg], fc * 0.6, fc * 1.6)[-len(x[i:i + seg]):]
    return out * np.sin(np.pi * t / d) ** 2


def S_impact():
    t = tt(0.9)
    f = 45 + 80 * np.exp(-t * 20)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 5) + 0.5 * lp(noise(0.9), 2000) * np.exp(-t * 18)


def S_boom():
    t = tt(2.5)
    f = 35 + 60 * np.exp(-t * 6)
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 1.6) + 0.3 * lp(noise(2.5), 400) * np.exp(-t * 3)
    return x


def S_scratch(d=0.4):
    t = tt(d)
    return bp(noise(d), 2000, 6000) * (0.6 + 0.4 * np.sin(2 * np.pi * 30 * t)) * np.sin(np.pi * t / d)


def S_write():
    out = np.zeros(int(1.8 * SR))
    for k in range(9):
        mix_in(out, S_scratch(0.12 + rng.uniform(0, 0.08)) * rng.uniform(0.5, 1), k * 0.19)
    return out


def S_pin():
    t = tt(0.12)
    return np.sin(2 * np.pi * 2500 * t) * np.exp(-t * 80) + 0.6 * np.sin(2 * np.pi * 180 * t) * np.exp(-t * 40)


def S_stamp():
    t = tt(0.35)
    return np.sin(2 * np.pi * 110 * t) * np.exp(-t * 18) + 0.6 * lp(noise(0.35), 2500) * np.exp(-t * 30)


def S_paper(d=0.5):
    t = tt(d)
    return bp(noise(d), 1000, 7000) * np.abs(np.sin(2 * np.pi * 9 * t)) * np.sin(np.pi * t / d)


def S_chime():
    t = tt(2.0)
    return sum(a * np.sin(2 * np.pi * f * t) * np.exp(-t * dd) for f, a, dd in ((1568, 0.6, 2.5), (2093, 0.4, 3), (3136, 0.2, 5)))


def S_ding():
    t = tt(1.0)
    return np.sin(2 * np.pi * 1760 * t) * np.exp(-t * 5)


def S_cash():
    out = np.zeros(int(1.2 * SR))
    mix_in(out, S_stamp() * 0.4, 0)
    t = tt(1.0)
    mix_in(out, (np.sin(2 * np.pi * 2637 * t) + np.sin(2 * np.pi * 3520 * t)) * np.exp(-t * 4) * 0.5, 0.12)
    return out


def S_crowd(d=4.0, level=1.0, swell=False):
    t = tt(d)
    x = bp(noise(d), 300, 2500) * (0.7 + 0.3 * np.sin(2 * np.pi * 0.7 * t) * np.sin(2 * np.pi * 1.3 * t))
    e = np.minimum(1, t / 0.4) * np.minimum(1, (d - t) / 1.2)
    if swell:
        e *= np.minimum(1, 0.3 + t / 0.6)
    return x * e * level


def S_ooh():
    d = 1.6; t = tt(d)
    x = sum(saw(f, t, 8) for f in (180, 225, 270, 320))
    return lp(x, 900) * np.sin(np.pi * t / d) * 0.25 + S_crowd(d, 0.5)


def S_boo():
    d = 1.8; t = tt(d)
    x = sum(saw(f * (1 + 0.01 * np.sin(2 * np.pi * 3 * t)), t, 8) for f in (110, 131, 147, 98))
    return lp(x, 600) * np.sin(np.pi * t / d) * 0.25 + S_crowd(d, 0.4)


def S_whistle():
    out = np.zeros(int(1.0 * SR))
    for k, d in ((0, 0.25), (0.35, 0.55)):
        t = tt(d)
        x = np.sin(2 * np.pi * 2900 * t) * (0.6 + 0.4 * np.sign(np.sin(2 * np.pi * 28 * t))) * env(len(t), 0.01, 0.05)
        mix_in(out, x, k)
    return out


def S_kick():
    t = tt(0.15)
    return np.sin(2 * np.pi * 150 * t) * np.exp(-t * 35) + 0.4 * hp(noise(0.15), 2000) * np.exp(-t * 90)


def S_net():
    d = 0.5; t = tt(d)
    return hp(noise(d), 3000) * np.exp(-t * 7) * 0.6


def S_heartbeat():
    out = np.zeros(int(2.0 * SR))
    for k in (0, 0.25, 0.95, 1.2):
        t = tt(0.25)
        mix_in(out, np.sin(2 * np.pi * 55 * t) * np.exp(-t * 18), k)
    return out


def S_tick():
    t = tt(0.05)
    return np.sin(2 * np.pi * 3000 * t) * np.exp(-t * 200) + 0.5 * np.sin(2 * np.pi * 1200 * t) * np.exp(-t * 120)


def S_clock():
    out = np.zeros(int(3.2 * SR))
    for k in range(4):
        mix_in(out, S_tick() * (1 if k % 2 == 0 else 0.7), k * 0.8)
    return out


def S_rewind():
    d = 1.2; t = tt(d)
    f = 300 + 2500 * (t / d) ** 2
    x = np.sign(np.sin(2 * np.pi * np.cumsum(f) / SR)) * 0.25 + bp(noise(d), 1500, 6000) * 0.5
    return x * (0.6 + 0.4 * np.sin(2 * np.pi * 14 * t)) * env(len(t), 0.05, 0.2)


def S_factory():
    d = 2.5; t = tt(d)
    x = 0.4 * lp(noise(d), 200) + 0.3 * np.sin(2 * np.pi * 60 * t)
    for k in (0.3, 1.1, 1.9):
        mix_in(x, sum(np.sin(2 * np.pi * f * tt(0.6)) * np.exp(-tt(0.6) * 8) for f in (523, 1371, 2477)) * 0.25, k)
    return x * env(len(t), 0.3, 0.6)


def S_plane():
    d = 3.5; t = tt(d)
    x = lp(noise(d), 1200) + 0.3 * saw(110 + 15 * t, t, 6)
    return x * np.sin(np.pi * t / d) ** 2 * 0.6


def S_rain():
    d = 5.0; t = tt(d)
    return hp(lp(noise(d), 6000), 800) * env(len(t), 0.8, 1.2) * 0.35


def S_boing():
    d = 0.5; t = tt(d)
    f = 200 + 250 * t / d + 60 * np.sin(2 * np.pi * 18 * t)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 5)


def S_punch():
    t = tt(0.25)
    return np.sin(2 * np.pi * 90 * t) * np.exp(-t * 20) + 0.7 * lp(noise(0.25), 3000) * np.exp(-t * 35)


def S_crack():
    t = tt(0.35)
    x = hp(noise(0.35), 1500) * np.exp(-t * 25)
    for k in (0, 0.03, 0.07):
        mix_in(x, np.sin(2 * np.pi * 900 * tt(0.02)) * 1.5, k)
    return x


def S_camera():
    out = np.zeros(int(0.2 * SR))
    mix_in(out, hp(noise(0.03), 2000) * np.exp(-tt(0.03) * 100), 0)
    mix_in(out, hp(noise(0.04), 1500) * np.exp(-tt(0.04) * 80) * 0.8, 0.08)
    return out


def S_kiss():
    t = tt(0.2)
    return bp(noise(0.2), 800, 3000) * np.exp(-t * 25) + 0.3 * np.sin(2 * np.pi * 600 * t) * np.exp(-t * 30)


def S_choir():
    d = 2.5; t = tt(d)
    x = sum(saw(note(n), t, 12) for n in (60, 64, 67, 72))
    x = bp(x, 500, 1100) + 0.5 * bp(x, 2200, 3200)
    return x * env(len(t), 0.4, 0.8) * 0.15


SFX = {'pop': (S_pop, -17), 'whoosh': (S_whoosh, -15), 'impact': (S_impact, -11), 'boom': (S_boom, -9), 'scratch': (S_scratch, -17),
       'write': (S_write, -18), 'pin': (S_pin, -17), 'stamp': (S_stamp, -13), 'paper': (S_paper, -17), 'chime': (S_chime, -18),
       'ding': (S_ding, -18), 'cash': (S_cash, -15), 'crowd': (lambda: S_crowd(4.0), -24), 'crowd_cheer': (lambda: S_crowd(3.5, 1, True), -17),
       'crowd_ooh': (S_ooh, -16), 'boo': (S_boo, -15), 'whistle': (S_whistle, -18), 'kick': (S_kick, -14), 'net': (S_net, -17),
       'heartbeat': (S_heartbeat, -12), 'tick': (S_tick, -16), 'clock': (S_clock, -17), 'rewind': (S_rewind, -16), 'factory': (S_factory, -20),
       'plane': (S_plane, -18), 'rain': (S_rain, -20), 'boing': (S_boing, -16), 'punch': (S_punch, -13), 'crack': (S_crack, -12),
       'camera': (S_camera, -16), 'kiss': (S_kiss, -16), 'choir': (S_choir, -14), 'page': (S_paper, -16)}


def norm_peak(x):
    return x / (np.abs(x).max() + 1e-9)


if __name__ == '__main__':
    plan = json.load(open('plan.json'))
    total = plan['total']
    N = int((total + 1) * SR)
    # ---- voix off
    vo, _ = librosa.load('vo.wav', sr=SR, mono=True)
    VO = np.zeros(N)
    cuts = [0.0] + [ti for ti, g in plan['inserts']] + [len(vo) / SR]
    for j in range(len(cuts) - 1):
        a, b = cuts[j], cuts[j + 1]
        off = sum(g for ti, g in plan['inserts'] if ti <= a + 1e-6 and j > 0 and ti <= a + 1e-6)
        off = sum(g for ti, g in plan['inserts'][:j])
        seg = vo[int(a * SR):int(b * SR)]
        mix_in(VO, seg, a + off)
    # ---- musique
    MU = np.zeros((N, 2))
    cues = plan['music']
    cards = [(s, e) for k, s, e in plan['items'] if k in ('card', 'book')]
    end_start = [s for k, s, e in plan['items'] if k == 'end'][0]
    for j, (t0, m) in enumerate(cues):
        t1 = cues[j + 1][0] if j + 1 < len(cues) else total
        if m is None or t1 <= t0:
            continue
        # démarrer plus tôt si une carte "livre" précède (prologue)
        for s, e in cards:
            if 0 < t0 - e < 0.6 and m == 'lullaby':
                t0 = s
        x = mood(m, t1 - t0 + 2.0)
        n = int((t1 - t0 + 1.5) * SR)
        x = x[:n]
        e = np.ones(len(x))
        fi = int(0.6 * SR); fo = int(1.5 * SR)
        e[:fi] = np.linspace(0, 1, fi)
        e[-fo:] = np.linspace(1, 0, fo)
        # silence pendant les cartes de chapitre
        x = x * e[:, None]
        i0 = int(t0 * SR)
        j1 = min(N, i0 + len(x))
        MU[i0:j1] += x[:j1 - i0]
    for s, e in cards:
        if any(abs(s - ti - 0) < 0 for ti, _ in plan['inserts']):
            pass
        a, b = int(s * SR), int(e * SR)
        ramp = np.ones(b - a)
        k = min(int(0.4 * SR), len(ramp) // 2)
        ramp[:k] = np.linspace(1, 0.15, k); ramp[k:-k] = 0.15; ramp[-k:] = np.linspace(0.15, 1, k)
        MU[a:b] *= ramp[:, None]
    # ---- bruitages
    FX = np.zeros(N)
    cache = {}
    for name, t in plan['events']:
        if name not in SFX:
            continue
        fn, db = SFX[name]
        x = norm_peak(fn()) * 10 ** (db / 20)
        mix_in(FX, x, max(0, t))
    sf.write('stem_vo.wav', VO, SR)
    sf.write('stem_music.wav', MU, SR)
    sf.write('stem_fx.wav', np.stack([FX, FX], 1), SR)
    print('stems ok', total)
