"""Bruitages « Lava Teeth » : sfx.py events.json sortie.wav (synthé partagé : bite/synth.py)"""
from synth import *

def sizzle(d, lo=2500, hi=12000):  # grésillement : souffle + crépitements
    n = int(d * SR); x = bp(noise(d + .01)[:n], lo, hi) * (.55 + .45 * np.interp(np.arange(n), np.linspace(0, n, max(4, int(d * 30))), rng.random(max(4, int(d * 30)))))
    for _ in range(int(d * 45)):
        i = int(rng.random() * max(1, n - 500)); g = rng.standard_normal(400) * np.exp(-np.arange(400) / 60); x[i:i + 400] += .9 * rng.random() * g
    e = np.minimum(1, np.arange(n) / 900) * np.minimum(1, np.arange(n)[::-1] / 1800); return x * e
def bubble(f=300): t = t_(.09); return np.sin(2 * np.pi * np.cumsum(f * (1 + 2.2 * t / .09)) / SR) * np.sin(np.pi * t / .09) ** .7
def drip(): return mix(bubble(520 + 300 * rng.random()), .3 * thump(600, 200, .05, 60))
def servo(d=.22): t = t_(d); return np.sign(np.sin(2 * np.pi * np.cumsum(260 + 240 * np.sin(np.pi * t / d)) / SR)) * np.sin(np.pi * t / d) * .5
def splat(): return mix(bp(noise(.22) * np.exp(-t_(.22) * 17), 200, 3000), thump(260, 60, .18, 18))

for r in ev['rungs']:
    s, H, C, hd = r['s'], r['H'], r['C'], r['hard']; a = s + r['n0']; L = C - H
    if s: add(s, thump(420, 160, .07, 45), .18)
    if r['first'] and s: add(s + .1, growl(r['voice'], .5), .3)
    add(a, servo(), .1); add(a + .2, thump(300, 120, .06, 45), .2)
    add(H - .1, whoosh(.14), .3); add(H, sizzle(.16), .35); add(H, thump(200, 60, .12, 24), .4)
    add(H + .04, sizzle(L, 3500 if r['cold'] else 1800, 13000 if r['cold'] else 9000), .24)
    if r['hot']: t = t_(L); add(H, np.sin(2 * np.pi * np.cumsum(70 + 25 * t / L) / SR) * np.minimum(1, t / .1), .12)
    u = H + .12
    while u < C + .1: add(u, bubble(180 + 260 * rng.random()), .16); add(u + .22, drip(), .1); u += .09 + .13 * rng.random()
    if hd > .3:
        d = L - .2; t = t_(d); q = t / d; end = ev['surge'] if r['final'] else 1; down = np.where(q < end, 1, 0)
        add(H + .2, np.sin(2 * np.pi * np.cumsum(420 - 240 * np.minimum(1, q / end)) / SR) * np.minimum(1, q * 4) * down, .07 + .05 * hd)  # la chaleur baisse
        u = H + .2; stop = H + L * (ev['surge'] if r['final'] else 1)
        while u < stop - .1: add(u, thump(150, 45, .15, 20), .36); z = (u - H) / L; u += .44 - .24 * z
        for q0 in np.arange(H + .55 * L, stop - .05, .16): add(q0, mix(tone(1500, .05, 40)), .09)  # alarme froid
    if r['final']:
        S0 = H + L * ev['surge']; add(S0, thump(110, 30, .6, 6), .8); add(S0, noise(.4) * np.exp(-t_(.4) * 8), .22); add(S0 + .03, cry(r['voice']), .5); d = C - S0; t = t_(d); add(S0, np.sin(2 * np.pi * np.cumsum(160 + 620 * (t / d) ** 1.5) / SR) * (t / d), .2); add(S0, sizzle(d, 900, 12000), .4)
    if r['fail']:
        add(C, sizzle(.7, 3500, 14000) * np.exp(-t_(.7)[:int(.7 * SR)] * 3), .6); add(C, thump(130, 32, .5, 7), .5); add(C + .05, cry(r['voice']), .32)
        for q in range(3): add(C + .4 + q * .05, crunch('stone'), .5)
        for q in range(26): add(C + .7 + q * .036, mix(tone(2300 + 500 * (q % 2), .025, 130), .5 * thump(700, 400, .02, 90)), .16 * (1 - q / 34))  # claquement de dents
        for q in (30, 33, 36): add(C + q / 30, thump(520, 180, .07, 40), .3)
        t = t_(.8); add(C + .6, bp(noise(.81)[:len(t)], 500, 1800) * np.sin(np.pi * t / .8), .14)
    else:
        add(C, splat(), .65); add(C, sizzle(.3), .35); ding(C + .07, r['i'] > 4)
        for q in range(3): add(C + .15 + .07 * q, drip(), .14)
        if r['final']:
            for i, f in enumerate((523, 659, 784, 1047)): add(C + .12 + i * .09, tone(f, .6, 6, (1, .4, .2)), .12)
            F = C + ev['flood']; d = r['E'] - F + .1; t = t_(d); add(F - .1, bp(noise(d + .01)[:len(t)], 120, 1600) * np.interp(t, (0, .25, 1.1, 1.8, d), (0, 1, .85, .25, .2)), .7); add(F + .35, sizzle(.7, 3000, 13000), .5)
            for q in range(34): add(F + .5 + q * .075 + .05 * rng.random(), bubble(300 + 500 * rng.random()), .1)
            for q in (1.5, 1.72, 2.6): k = t_(.13); add(F + q, np.sin(2 * np.pi * np.cumsum(1500 + 900 * np.sin(np.pi * k / .13)) / SR) * np.sin(np.pi * k / .13), .28)  # coin du canard
for w in ev['wipes']: t = t_(.7); add(w - .36, bp(noise(.71)[:len(t)], 60, 700) * np.sin(np.pi * t / .7), .9); [add(w - .3 + .07 * q, bubble(120 + 90 * rng.random()), .3) for q in range(8)]; add(w - .3, sizzle(.5, 1500, 9000), .18)
finish()
