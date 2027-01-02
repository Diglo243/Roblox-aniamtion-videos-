"""Bruitages « Tongue Test » : sfx.py events.json sortie.wav (synthé partagé : bite/synth.py)"""
from synth import *

def zip_(f0, f1, d): t = t_(d); return np.sin(2 * np.pi * np.cumsum(f0 + (f1 - f0) * (t / d) ** .7) / SR) * np.sin(np.pi * np.clip(t / d, 0, 1)) ** .5
def splat(): return mix(bp(noise(.16) * np.exp(-t_(.16) * 26), 250, 4200), .8 * thump(330, 90, .12, 26), .4 * zip_(700, 260, .09))
def slurp(d=.26): n = int(d * SR); t = np.arange(n) / SR; x = bp(noise(d + .01)[:n], 600, 5200) * (.45 + .55 * (np.sin(2 * np.pi * (28 + 60 * t / d) * t) > -.2)); return mix(x * np.sin(np.pi * t / d) ** .6, .5 * zip_(260, 820, d))
def gulp(): t = t_(.2); f = curve(.2, (0, 170), (.45, 420), (1, 120)); return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.sin(np.pi * t / .2) ** .6
def rubber(d, a=1.): t = t_(d); q = t / d; f = (110 + 330 * a * q ** 1.3) * (1 + .05 * np.sin(2 * np.pi * (8 + 9 * q) * t)); ph = 2 * np.pi * np.cumsum(f) / SR; return (np.sin(ph) + .5 * np.sin(2 * ph) + .25 * np.sin(3.02 * ph)) * (.3 + .7 * q) * (.55 + .45 * np.abs(np.sin(2 * np.pi * 2.6 * t)))
def twang(): t = t_(.5); return np.sin(2 * np.pi * np.cumsum(240 + 130 * np.sin(2 * np.pi * 15 * t) * np.exp(-t * 5)) / SR) * np.exp(-t * 7)
def slap(): return mix(noise(.07) * np.exp(-t_(.07) * 75), .8 * bp(noise(.15) * np.exp(-t_(.15) * 30), 500, 6000), .7 * thump(240, 60, .18, 18))
def buzz(d): t = t_(d); f = 215 + 30 * np.sin(2 * np.pi * 1.9 * t) + 16 * np.sin(2 * np.pi * 5.3 * t); ph = np.cumsum(f) / SR; return (2 * (ph % 1) - 1) * (.5 + .5 * np.abs(np.sin(2 * np.pi * .9 * t))) * np.minimum(1, t / .1) * np.minimum(1, (d - t) / .05)

for r in ev['rungs']:
    s, H, C, hd, k = r['s'], r['H'], r['C'], r['hard'], r['snd']; L = C - H; a = s + r['n0']
    if s: add(s, thump(420, 160, .07, 45), .2)
    if r['first'] and s: add(s + .1, growl(r['voice'], .5), .3)
    add(a, whoosh(.18), .18); add(a + .13, thump(200, 80, .09, 34), .3)
    add(H - .1, zip_(260, 980, .1), .3); add(H - .1, whoosh(.12), .4); add(H, splat(), .65)
    if L > .35:
        add(H + .06, rubber(L - .06, .5 + .6 * hd), .12 + .1 * hd)
        u = H + .3
        while u < C - .15: add(u, bp(noise(.13) * np.hanning(int(.13 * SR)), 250, 2600), .2); add(u, thump(150, 45, .15, 20), .3); u += .44 - .2 * (u - H) / L
        if r['music']: [add(H + .4 + q * .5, mix(tone(131, .5, 6, (1, .5, .3)), tone(139, .5, 6, (1, .5))), .1) for q in range(int(L / .5))]
    if r['fail']:
        add(C, twang(), .55); add(C, whoosh(.14), .6); S0 = C + 4 / 30; add(S0, slap(), .95); add(S0, thump(130, 32, .5, 7), .5); add(S0 + .08, cry(r['voice']), .4); add(C + .55, splat(), .4)
        for q in range(5): add(C + .62 + q * .16, tone(1500 + 420 * (q % 2), .12, 24), .08)
        add(C + 1.07, thump(520, 180, .07, 40), .25)
    else:
        add(C - .03, slurp(.24), .6); add(C + .17, gulp(), .6); add(C + .18, crunch(k), .5); ding(C + .2, r['i'] > 4); [add(C + .26 + q * .09, crunch(k), .16) for q in range(2)]
    if r['final']:
        for i, f in enumerate((523, 659, 784, 1047)): add(C + .3 + i * .09, tone(f, .55, 6, (1, .4, .2)), .12)
        F, K0, P, U = C + ev['fly'], C + ev['look'], C + ev['splat'], C + ev['suck']; add(F, buzz(P - F), .1); add(K0 - .1, tone(880, .1, 30), .12); add(K0 + .1, tone(660, .14, 24), .12)
        add(P - .14, zip_(240, 1500, .14), .4); add(P - .14, whoosh(.15), .6); add(P, splat(), 1.); add(P, thump(120, 30, .6, 6), .9); add(P + .02, slap(), .5)
        for q in (14, 24, 33): add(P + q / 30, rubber(.24, .6), .22); add(P + q / 30, thump(160, 40, .25, 14), .6); add(P + q / 30, bp(noise(.16) * np.hanning(int(.16 * SR)), 400, 3600), .3)
        d = 21 / 30; t = t_(d); add(U, bp(noise(d + .01)[:len(t)], 200, 3000) * (t / d) ** 1.4, .9); add(U, np.sin(2 * np.pi * np.cumsum(900 - 820 * (t / d)) / SR) * (t / d) ** .6, .2); add(U + d, gulp(), .9); add(U + d, thump(100, 30, .25, 10), .6)
for w in ev['wipes']: t = t_(.62); add(w - .34, slurp(.6), .55); add(w - .3, whoosh(.5), .4); add(w - .03, splat(), .35)
finish()
