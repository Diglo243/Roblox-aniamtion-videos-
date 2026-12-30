"""Bruitages synthétisés (aucun échantillon externe) : sfx.py events.json sortie.wav"""
import json, sys
import numpy as np
from scipy.signal import butter, sosfilt
from scipy.io import wavfile
SR = 44100; rng = np.random.default_rng(7); ev = json.load(open(sys.argv[1])); N = int(ev['dur'] * SR); out = np.zeros(N + SR * 4)
t_ = lambda d: np.arange(int(d * SR)) / SR
def bp(x, lo, hi): return sosfilt(butter(2, [lo, hi], 'band', fs=SR, output='sos'), x)
def add(t, x, g=1.):
    i = int(t * SR)
    if i < 0: x = x[-i:]; i = 0
    x = x[:len(out) - i].copy(); k = min(220, len(x) // 2); x[:k // 4 + 1] *= np.linspace(0, 1, k // 4 + 1); x[-k:] *= np.linspace(1, 0, k); out[i:i + len(x)] += g * x
noise = lambda d: rng.standard_normal(int(d * SR))
def whoosh(d=.22, up=True):
    t = t_(d); return sum(bp(noise(d)[:len(t)], f, f * 2) * np.exp(-((t - d * (c if up else 1 - c)) / (d * .22)) ** 2) for f, c in ((400, .3), (1200, .5), (3000, .7))) * .8
def mix(*xs):
    y = np.zeros(max(map(len, xs)))
    for x in xs: y[:len(x)] += x
    return y
def tone(f, d, dec, h=(1,)): t = t_(d); return sum(a * np.sin(2 * np.pi * f * (i + 1) * t) for i, a in enumerate(h)) * np.exp(-t * dec)
def thump(f0=190, f1=48, d=.16, dec=22): t = t_(d); return np.sin(2 * np.pi * np.cumsum(f1 + (f0 - f1) * np.exp(-t * 28)) / SR) * np.exp(-t * dec)
def ding(t, big=False):
    for i, f in enumerate((1350, 1700) + ((2250,) if big else ())):
        add(t + i * .055, mix(tone(f, .4, 14), .5 * tone(f * 2.55, .3, 18)), .11)
def crunch(kind):
    d = .3; x = np.zeros(int(d * SR)); lo, hi, n, dec = {'soft': (150, 1400, 5, 24), 'flesh': (90, 1500, 10, 16), 'crisp': (900, 9000, 14, 16), 'glass': (2500, 12000, 16, 14), 'shell': (600, 7000, 13, 15), 'bone': (350, 5000, 12, 14), 'stone': (180, 4200, 14, 12), 'metal': (300, 9000, 10, 11)}[kind]
    for i in range(n):
        o = int((rng.random() ** 2 * .16 if i else 0) * SR); g = noise(.05) * np.exp(-t_(.05) * (70 + 60 * rng.random())); g = g[:len(x) - o]; x[o:o + len(g)] += g * (1 if not i else .3 + .5 * rng.random())
    x = bp(x, lo, hi) + .25 * bp(noise(d), lo, hi) * np.exp(-t_(d) * dec * 1.6)
    if kind in ('glass', 'metal'):
        for f in ((3100, 4270, 5630, 7900) if kind == 'glass' else (620, 1480, 2210, 3390)): x += .16 * tone(f * (1 + .02 * rng.random()), d, 9 if kind == 'metal' else 15)
    return x / np.abs(x).max()
def creak(d, f0, f1):
    """grincement : impulsions irrégulières de plus en plus aiguës"""
    x = np.zeros(int(d * SR)); t = 0.
    while t < d - .03:
        k = t / d; f = f0 + (f1 - f0) * k; g = tone(f * (.9 + .2 * rng.random()), .02, 130, (1, .5, .3)); i = int(t * SR); x[i:i + len(g)] += g * (.4 + .6 * k); t += (.02 + .05 * (1 - k)) * (.6 + .8 * rng.random())
    return x
def voice(f, d, amp, breath=.05, form=((700, 160), (1200, 220), (2700, 400))):
    """source glottique + formants ; f = hauteur par échantillon"""
    ph = np.cumsum(f) / SR; src = 2 * (ph % 1) - 1 + breath * noise(d + .01)[:len(f)]; y = sum(bp(src, a - b, a + b) * g for (a, b), g in zip(form, (1, .75, .35))); return y / (np.abs(y).max() + 1e-9) * amp
def curve(d, *pts): t = t_(d); return np.interp(t / d, [p[0] for p in pts], [p[1] for p in pts])
def cry(kind):
    d = {'man': 1.1, 'dog': .95, 'hyena': 1.2, 'beast': 1.0, 'low': 1.15}[kind]; t = t_(d); env = np.minimum(1, t / .03) * np.clip((d - t) / .35, 0, 1)
    if kind == 'man': f = curve(d, (0, 300), (.18, 470), (.5, 440), (1, 210)) * (1 + .025 * np.sin(2 * np.pi * 6.5 * t)); return voice(f, d, env)
    if kind == 'dog': k = t % .3; f = 620 + 620 * np.exp(-((k - .07) / .06) ** 2) - 150 * t; return voice(f, d, env * np.exp(-k * 5), .03, ((1000, 350), (1900, 400), (3200, 500)))
    if kind == 'hyena': k = t % .14; f = 520 + 420 * np.sin(np.pi * k / .14) + 160 * np.sin(2 * np.pi * t / d); return voice(f, d, env * (.25 + .75 * np.sin(np.pi * k / .14)), .08, ((900, 300), (1700, 350), (2900, 450)))
    if kind == 'beast': f = curve(d, (0, 150), (.15, 240), (1, 85)) * (1 + .12 * np.sin(2 * np.pi * 27 * t)); return voice(f, d, env, .7, ((480, 200), (1100, 350), (2400, 600)))
    f = curve(d, (0, 90), (.2, 150), (1, 55)) * (1 + .15 * np.sin(2 * np.pi * 21 * t)); return voice(f, d, env, .5, ((330, 150), (800, 260), (1900, 500)))
def growl(kind, d=.42): x = cry(kind)[:int(d * SR)] * np.hanning(int(d * SR) * 2)[:int(d * SR)][::-1] ** .5; return x

for r in ev['rungs']:
    s, C, a = r['s'], r['C'], r['s'] + r['n0']; L = C - a; k = r['snd']
    if s: add(s, thump(420, 160, .07, 45), .22)
    if r['first'] and s: add(s + .18, growl(r['voice']), .22)
    add(a - .02, whoosh(), .32); add(a + .2, thump(240, 90, .08, 38), .3); add(a + .2, bp(noise(.03), 800, 5000), .1)
    if k == 'flesh':  # gargouillis + cœur
        d = L - .32; add(a + .3, creak(d, 420, 900), .1); t = t_(d); f = 260 + 90 * np.sin(2 * np.pi * 7 * t) + 120 * t; add(a + .3, voice(f, d, np.clip(t * 3, 0, 1) * (.4 + .6 * np.abs(np.sin(2 * np.pi * 4.3 * t))), .3, ((600, 220), (1100, 260), (2000, 400))), .1)
    elif L > .45 and k != 'soft': add(a + .28, creak(L - .3, 700, 1700), .07 + .06 * r['smax'])
    if r['smax'] > .25:  # tension : tons qui montent, battements qui accélèrent, petites fissures
        d = L - .45; t = t_(d); q = t / d
        for m, g in ((1, .5), (2.02, .22), (3.01, .1)): f = (180 + 260 * q ** 1.4) * m * (1 + .012 * np.sin(2 * np.pi * 9 * t)); add(a + .45, np.sin(2 * np.pi * np.cumsum(f) / SR) * q ** 1.6, g * .22 * r['smax'])
        u = a + .4
        while u < C - .08: add(u, thump(150, 45, .15, 20), .42); q = (u - a) / L; u += .42 - .25 * q
        for _ in range(int(9 * r['smax'])): add(a + .5 + (L - .6) * rng.random() ** .7, bp(noise(.03) * np.exp(-t_(.03) * 160), 1200, 7000), .28)
    add(C - .035, crunch(k), .75); add(C - .03, thump(170 if k in ('soft', 'crisp') else 210, 45, .22, 15), .55)
    if k == 'flesh': add(C, bp(noise(.4) * np.exp(-t_(.4) * 9), 250, 2200), .4); [add(C + .15 + i * .09 + .03 * rng.random(), thump(700 + 300 * rng.random(), 300, .05, 60), .12) for i in range(5)]
    if r['fail']:
        add(C, noise(.35) * np.exp(-t_(.35) * 14), .22); add(C, thump(130, 32, .5, 7), .7); add(C + .05, cry(r['voice']), .5)
        for q in (17, 20, 23): add(C + q / 30, mix(tone(2600 + 300 * rng.random(), .14, 38), .6 * tone(4700, .1, 50)), .2)
    else:
        ding(C + .06, r['i'] > 4)
        for i in range(5): add(C + .12 + i * .07 + .04 * rng.random(), bp(noise(.02) * np.exp(-t_(.02) * 220), 1500, 8000), .12)
    if r['last'] and not r['fail']:  # victoire puis la dent tombe
        for i, f in enumerate((523, 659, 784, 1047)): add(C + .12 + i * .09, tone(f, .6, 6, (1, .4, .2)), .13)
        add(C + 38 / 30, thump(900, 250, .1, 30), .4); add(C + 47 / 30, mix(tone(2700, .2, 28), .6 * tone(4800, .1, 40)), .28); add(C + 1.4, growl(r['voice'], .5), .35)
for w in ev['wipes']: add(w - .32, whoosh(.3), .4); add(w - .06, thump(160, 40, .22, 14), .7); add(w - .06, crunch('bone'), .3); add(w + .03, whoosh(.24, False), .3)
x = out[:N]; t = np.arange(N) / SR; x += .012 * np.sin(2 * np.pi * 60 * t)  # léger ronflement de labo
x = np.tanh(x * 1.35); x *= .89 / np.abs(x).max(); wavfile.write(sys.argv[2], SR, (np.stack([x, x], 1) * 32767).astype(np.int16)); print('son', round(N / SR, 2), 's')
