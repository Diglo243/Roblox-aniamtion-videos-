"""Bruitages « Headbutt Test » : sfx.py events.json sortie.wav (synthé partagé : bite/synth.py)"""
from synth import *

def boom(k): return mix(thump(150, 30, .55, 8) * (.5 + .5 * k), .35 * bp(noise(.35) * np.exp(-t_(.35) * 13), 60, 900))
def bonk(f=330): return mix(tone(f, .3, 15, (1, .5, .25)), .6 * tone(f * 2.76, .2, 24), .5 * thump(420, 130, .09, 40))
def hoof(): return mix(thump(210, 70, .08, 36), .25 * bp(noise(.06) * np.exp(-t_(.06) * 60), 300, 2500))
def peep(f=3000, d=.09): t = t_(d); return np.sin(2 * np.pi * np.cumsum(f + 900 * np.sin(np.pi * t / d)) / SR) * np.sin(np.pi * t / d)
def birds(t, n=7):
    for i in range(n): add(t + i * .16, peep(2300 + 500 * (i % 2), .1), .1)

for r in ev['rungs']:
    s, C, k, hd, hits = r['s'], r['C'], r['snd'], r['hard'], r['hits']; a = s + r['n0']; n = len(hits)
    if s: add(s, thump(420, 160, .07, 45), .2)
    add(a, whoosh(.18), .18); add(a + .13, thump(200, 80, .09, 34), .3)
    if r['first'] and s: add(s + .1, growl(r['voice'], .5), .32)
    for j, h in enumerate(hits):
        last = j == n - 1; p = (j + 1) / n
        if n > 2 and last:  # grand élan : sabot qui gratte, grondement, montée
            for q in range(3): add(h - .62 + q * .15, bp(noise(.1) * np.hanning(int(.1 * SR)), 300, 3500), .3)
            d = .62; t = t_(d); add(h - d, np.sin(2 * np.pi * np.cumsum(120 + 260 * (t / d) ** 2) / SR) * (t / d) ** 1.6, .2); add(h - .55, growl(r['voice'], .4), .2)
        for q in range(3): add(h - .2 + q * .06, hoof(), .35)
        add(h - .17, whoosh(.19), .55)
        add(h - .01, boom(max(.25, hd * p)), .75); add(h - .01, bonk(300 - 90 * hd), .3 if last and not r['fail'] else .42)
        if not last: add(h, crunch(k), .45); [add(h + .05 + .04 * q, bp(noise(.03) * np.exp(-t_(.03) * 160), 1200, 8000), .22) for q in range(4)]
    if r['fail']:
        add(C, crunch('bone'), .5); add(C, thump(130, 32, .5, 7), .7); add(C + .06, cry(r['voice']), .42); birds(C + .5)
        for q in range(4): add(C + .1 + q * .07, tone(1800 + 380 * q, .16, 20), .08)
        add(C + 1., mix(tone(2700, .16, 32), .6 * tone(4800, .1, 45)), .24)
    else:
        add(C, crunch(k), .85); add(C + .03, crunch(k), .5); add(C, noise(.3) * np.exp(-t_(.3) * 16), .14 + .12 * hd); ding(C + .07, r['i'] > 4)
        if r['juice']: add(C + .02, bp(noise(.3) * np.exp(-t_(.3) * 12), 250, 2600), .4)
        for q in range(6): add(C + .18 + q * .055 + .03 * rng.random(), tone(500 + 900 * rng.random(), .14, 26, (1, .6, .3)) if k in ('metal', 'glass') else thump(280 - 25 * q, 80, .09, 34), .15)
    if r['final']:
        for i, f in enumerate((523, 659, 784, 1047)): add(C + .12 + i * .09, tone(f, .6, 6, (1, .4, .2)), .12)
        for q in (.95, 1.12, 1.6): add(C + q, peep(3100), .22)
        P = C + ev['peck']; add(P - .16, peep(2400, .14), .25); add(P - .1, whoosh(.12), .25); add(P, bonk(620), .6); add(P, boom(.6), .5); add(P + .08, cry('low'), .42); birds(P + .35, 4)
        t = t_(.5); add(P + .8, np.sin(2 * np.pi * np.cumsum(900 - 1200 * t) / SR) * (1 - t / .5), .14); add(P + 1.3, boom(1), .8)
        for q in (.62, .8, .98): add(P + q, peep(3300), .2)
for w in ev['wipes']: add(w - .32, bp(noise(.6), 120, 1400) * np.hanning(int(.6 * SR)), .6); add(w - .08, thump(120, 40, .25, 12), .45); [add(w - .3 + .07 * q, hoof(), .3) for q in range(6)]
finish()
