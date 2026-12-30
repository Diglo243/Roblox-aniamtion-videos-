"""Bruitages « Bite Test » : sfx.py events.json sortie.wav"""
from synth import *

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
finish()
