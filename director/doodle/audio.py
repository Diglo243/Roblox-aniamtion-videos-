"""Lit musical original (piano feutré) + bruitages très discrets sous la voix. usage: audio.py voix events.json sortie.wav"""
import numpy as np, sys, json, subprocess, os
MUSIC = False  # pas de musique par défaut (choix de la chaîne)
for f in (os.path.join(os.path.dirname(os.path.abspath(__file__)), 'style.json'), sys.argv[4] if len(sys.argv) > 4 else ''):
    if os.path.exists(f): MUSIC = json.load(open(f)).get('music', MUSIC)
SR = 44100; vo = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', sys.argv[1], '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout, np.float32)
N = len(vo); r = np.random.default_rng(3); mus = np.zeros(N + SR * 4); fx = np.zeros(N + SR * 2)
def add(b, t, x, g=1.): i = int(t * SR); x = x[:max(0, len(b) - i)]; b[i:i + len(x)] += x * g
def note(m, d=2.2):
    f = 440 * 2 ** ((m - 69) / 12); t = np.arange(int(d * SR)) / SR
    x = sum(a * np.sin(2 * np.pi * f * k * (1 + .0004 * k * k) * t) * np.exp(-t * (1.5 + .9 * k)) for k, a in ((1, 1), (2, .32), (3, .1), (4, .04)))
    return x * np.minimum(1, t / .012) * np.minimum(1, (d - t) / .1)
calm = MUSIC == 'calme'; beat = 60 / (69 if calm else 96); ch = [[45, 57, 60, 64, 67], [41, 53, 57, 60, 64], [48, 55, 60, 64, 67], [43, 55, 59, 62, 69]]; pat = [0, 2, 3, 2, 4, 3, 2, 3]; t = 0.; k = 0
if calm: ch, pat = [[48, 55, 64, 67, 71], [45, 57, 60, 64, 71], [41, 53, 60, 64, 69], [43, 55, 60, 62, 67]], [0, 1, 2, 3, 4, 3, 2, 1]
while t < N / SR:
    c = ch[(k // 8) % 4]; add(mus, t + r.uniform(0, .012), note(c[pat[k % 8]]), .8 if k % 8 == 0 else .42 + r.uniform(-.06, .06))
    if k % 8 == 0: add(mus, t, note(c[1]), .4)
    if (k // 32) % 2 and k % 8 in (0, 3, 6): add(mus, t, note(c[2 + (k // 3) % 3] + 12), .3)
    t += beat / 2; k += 1
ir = r.normal(0, 1, int(1.6 * SR)) * np.exp(-np.arange(int(1.6 * SR)) / SR * 4); ir = np.convolve(ir, np.ones(12) / 12, 'same'); ir /= np.sqrt((ir ** 2).sum())
L = 1 << 22; mus = mus * .75 + np.fft.irfft(np.fft.rfft(mus, L) * np.fft.rfft(ir, L), L)[:len(mus)] * .5
def ns(d, k): x = r.normal(0, 1, int(d * SR)); return np.convolve(x, np.ones(k) / k, 'same') * np.sqrt(k)
def sweep(f0, f1, d): t = np.arange(int(d * SR)) / SR; f = f0 + (f1 - f0) * t / d; return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / d * 5) * np.minimum(1, t / .004)
E = json.load(open(sys.argv[2])); last = -1
for t, kind, d in sorted(E):
    if kind == 'pop':
        if t - last < .1: continue
        last = t; add(fx, t, sweep(420 + r.uniform(-60, 120), 900, .09), .5)
    elif kind == 'pan': n = int(.45 * SR); add(fx, t, ns(.45, 14)[:n] * np.sin(np.linspace(0, np.pi, n)) ** 2, .2)
    elif kind == 'dive': n = int(1.0 * SR); x = ns(1.0, 10)[:n] * np.sin(np.linspace(0, np.pi, n)) ** 2; x = x + sweep(*((180, 620) if d > 0 else (620, 180)), 1.0)[:n] * .5; add(fx, t, x, .34)
    elif kind == 'pen': n = int(d * SR); q = np.arange(n) / SR; x = ns(d, 3)[:n]; add(fx, t, x * (.5 + .5 * np.abs(np.sin(q * 22))) * np.minimum(1, (d - q) / .05), .08)
    elif kind == 'boom': add(fx, t, sweep(130, 45, .4), 1.5); add(fx, t, ns(.12, 20) * np.linspace(1, 0, int(.12 * SR)) ** 2, .4)
    elif kind == 'ring': n = int(d * SR); q = np.arange(n) / SR; add(fx, t, (np.sin(2 * np.pi * 1900 * q) + np.sin(2 * np.pi * 2350 * q)) * (np.sin(2 * np.pi * 24 * q) > 0), .22)
    elif kind == 'ding': add(fx, t, note(88, .9) + note(93, .9) * .7, .7)
rms = lambda x: np.sqrt((x ** 2).mean()); vg = 10 ** (1.2 / 20)
m = mus[:N] / rms(mus[:N]) * 10 ** (-31 / 20) * np.minimum(1, np.arange(N) / SR / .6) * np.minimum(1, np.arange(N)[::-1] / SR / .35)
out = vo * vg + (m if MUSIC else 0) + fx[:N] * .042; pk = np.abs(out).max(); out *= min(1, .89 / pk); print('crête', round(20 * np.log10(np.abs(out).max()), 1), 'dB')
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', '-ac', '2', sys.argv[3]], input=out.astype(np.float32).tobytes(), check=True)
