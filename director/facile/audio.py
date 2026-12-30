"""Bruitages discrets sous la voix (pas de musique). usage: audio.py <voix ou -> events.json durée sortie.wav"""
import numpy as np, sys, json, subprocess, os
vo, ev, D, out = sys.argv[1], json.load(open(sys.argv[2])), float(sys.argv[3]), sys.argv[4]
SR = 44100; N = int(D * SR); r = np.random.default_rng(3); fx = np.zeros(N + SR * 2); v = np.zeros(N)
if os.path.exists(vo):
    x = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', vo, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout, np.float32)[:N]; v[:len(x)] = x
else: print('⚠ pas de voix off : bruitages seuls')
def add(t, x, g): i = max(0, int(t * SR)); x = x[:len(fx) - i]; fx[i:i + len(x)] += x * g
ax = lambda d: np.arange(int(d * SR)) / SR
def sweep(a, b, d, k=5): t = ax(d); return np.sin(2 * np.pi * np.cumsum(a + (b - a) * t / d) / SR) * np.exp(-t / d * k) * np.minimum(1, t / .004)
def ns(d, k): x = r.normal(0, 1, int(d * SR)); return np.convolve(x, np.ones(k) / k, 'same') * np.sqrt(k)
def bell(f, d=.5): t = ax(d); return sum(a * np.sin(2 * np.pi * f * m * t) for m, a in ((1, 1), (2.4, .4), (3.9, .2))) * np.exp(-t * 9) * np.minimum(1, t / .002)
last = -1
for t, k, d in sorted(ev):
    if k == 'whoosh': x = ns(.32, 12); add(t - .08, x * np.sin(np.linspace(0, np.pi, len(x))) ** 2, .30)
    elif k == 'pop' and t - last > .09: last = t; add(t, sweep(430 + r.uniform(-60, 140), 980, .09), .42)
    elif k == 'slam': add(t, sweep(150, 48, .28), 1.1); x = ns(.07, 5); add(t, x * np.linspace(1, 0, len(x)) ** 2, .5)
    elif k == 'cash': add(t, bell(1750), .35); add(t + .09, bell(2350), .4)
    elif k == 'ding': add(t, bell(2100, .4), .32)
    elif k == 'ring': q = ax(d or .7); add(t, (np.sin(2 * np.pi * 1900 * q) + np.sin(2 * np.pi * 2350 * q)) * (np.sin(2 * np.pi * 24 * q) > 0), .22)
    elif k == 'buzz': q = ax(.34); add(t, np.sign(np.sin(2 * np.pi * 155 * q)) * np.minimum(1, (.34 - q) / .04), .25)
G = .035 if v.any() else .16  # demande permanente : bruitages TRÈS bas sous la voix
if v.any():
    m = np.abs(fx[:N]) > 1e-3; db = lambda x: 20 * np.log10(np.sqrt((x ** 2).mean())); print('voix', round(db(v), 1), 'dB ; bruitages', round(db(fx[:N][m] * G), 1), 'dB')
y = v * 10 ** (1.2 / 20) + fx[:N] * G; y *= min(1, .89 / max(1e-6, np.abs(y).max()))
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', '-ac', '2', out], input=y.astype(np.float32).tobytes(), check=True)
