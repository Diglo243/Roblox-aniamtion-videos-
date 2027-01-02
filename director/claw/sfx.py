"""Bruitages « Claw Test » : sfx.py events.json sortie.wav (synthé partagé : bite/synth.py)"""
from synth import *

def shing(d=.34, f=3000):  # lame qui file
    t = t_(d); k = np.exp(-t * 11); return (mix(tone(f, d, 12), .7 * tone(f * 1.51, d, 14), .5 * tone(f * 2.23, d, 17)) * .5 + bp(noise(d)[:len(t)], 3500, 13000) * k * .5) * np.minimum(1, t / .012)
def rip(d=.2, lo=900, hi=8000): t = t_(d); return bp(noise(d)[:len(t)], lo, hi) * (.45 + .55 * (np.sin(2 * np.pi * (70 + 260 * t / d) * t) > 0)) * np.sin(np.pi * np.clip(t / d, 0, 1)) ** .6
def screech(d, f0, f1, rough):  # griffe sur matière dure
    t = t_(d); q = t / d; f = (f0 + (f1 - f0) * q ** 1.3) * (1 + .035 * np.sin(2 * np.pi * 13 * t)) * (1 + .02 * np.interp(t, np.linspace(0, d, 40), rng.standard_normal(40)))
    ph = 2 * np.pi * np.cumsum(f) / SR; x = np.sin(ph) + .5 * np.sin(2.01 * ph) + .3 * np.sin(3.4 * ph); g = .35 + .65 * np.abs(np.sin(2 * np.pi * (3.2 * t + 2 * q * q))); return (x * .45 + rough * bp(noise(d)[:len(t)], 1800, 9000)) * g * np.minimum(1, t / .05)
cloth = {'soft': (500, 6000), 'crisp': (700, 7000), 'glass': (2500, 12000), 'shell': (500, 6000), 'bone': (300, 4500), 'metal': (1500, 11000), 'stone': (400, 5000)}

for r in ev['rungs']:
    s, H, C, k, hd = r['s'], r['H'], r['C'], r['snd'], r['hard']; a = s + r['n0']; L = C - H
    if s: add(s, thump(420, 160, .07, 45), .2)
    add(a, whoosh(.18), .2); add(a + .13, thump(200, 80, .09, 34), .3)
    if r['first'] and s: add(s + .1, growl(r['voice'], .5), .3)
    add(H - .16, whoosh(.2), .5); add(H - .02, thump(230, 70, .11, 26), .5); add(H - .02, crunch(k), .3)
    if L < .4: add(H, rip(L + .1, *cloth[k]), .55)
    else:
        d = L - .06; metal = k in ('metal', 'stone', 'glass')
        add(H + .06, screech(d, 900 if metal else 260, 2100 if metal else 620, .5) if metal else bp(creak(d, 260, 900) + .35 * noise(d + .01)[:int(d * SR)] * (.3 + .7 * np.abs(np.sin(2 * np.pi * 3.2 * t_(d)))), 200, 6000), .13 if metal else .3)
        t = t_(d); q = t / d; add(H + .06, np.sin(2 * np.pi * np.cumsum(170 + 250 * q ** 1.4) / SR) * q ** 1.6, .16 * hd)
        u = H + .1
        while u < C - .1: z = (u - H) / L; add(u, thump(150, 45, .15, 20), .4 * min(1, .4 + hd)); u += .42 - .24 * z
        for _ in range(int(12 * hd)): add(H + .1 + (L - .2) * rng.random(), bp(noise(.03) * np.exp(-t_(.03) * 160), 1200, 8000), .25)
    if r['fail']:
        for q in range(3): add(C + q * .018, crunch('bone'), .55); add(C + q * .02, tone(1900 + 500 * q, .12, 40), .2)
        add(C, thump(130, 32, .5, 7), .7); add(C, noise(.3) * np.exp(-t_(.3) * 15), .2); add(C + .05, cry(r['voice']), .5)
        for q in (16, 19, 22): add(C + q / 30, mix(tone(2600 + 300 * rng.random(), .14, 38), .6 * tone(4700, .1, 50)), .2)
    else:
        add(C - .05, shing(f=2600 + 90 * r['i']), .3); add(C, crunch(k), .7); add(C, thump(190, 45, .22, 15), .5); ding(C + .06, r['i'] > 4)
        if r['juice']: add(C + .02, bp(noise(.3) * np.exp(-t_(.3) * 12), 250, 2600), .4)
        for i in range(3): add(C + .28 + i * .06, (tone(420 + 260 * rng.random(), .25, 14, (1, .6, .4, .3)) if k == 'metal' else thump(260 - 40 * i, 80, .1, 30)), .16)
    if r['final']:
        add(C, noise(.4) * np.exp(-t_(.4) * 10), .25)
        for i, f in enumerate((523, 659, 784, 1047)): add(C + .12 + i * .09, tone(f, .6, 6, (1, .4, .2)), .12)
        if ev.get('laser'):  # finale du point laser : bips, coups de patte dans le vide
            for q in range(5): add(C + 1.2 + q * .11, tone(1900 + 260 * (q % 2), .07, 40), .14)
            for h in ev['hits']: add(C + h / 30 - .1, whoosh(.14), .5); add(C + h / 30, thump(190, 50, .16, 20), .7); add(C + h / 30 + .06, tone(2300, .09, 34), .14)
            add(C + ev['hits'][-1] / 30 + .35, growl(r['voice'], .7), .4)
        else:
            for i in range(9): add(C + .55 + i * .05 + .03 * rng.random(), mix(tone(3300 + 1500 * rng.random(), .2, 22), .5 * tone(6100, .1, 40)), .1)
            d = .62; t = t_(d); f = curve(d, (0, 620), (.35, 980), (1, 560)); add(C + 34 / 30, voice(f, d, np.minimum(1, t / .06) * np.clip((d - t) / .25, 0, 1), .04, ((1000, 350), (2100, 450), (3500, 500))), .5)  # miaou
for w in ev['wipes']:
    for i in range(4): add(w - .3 + i * .045, rip(.16, 1200, 10000), .4); add(w - .3 + i * .045, shing(.2, 2500 + 350 * i), .13)
    add(w - .05, thump(150, 40, .2, 14), .5)
finish()
