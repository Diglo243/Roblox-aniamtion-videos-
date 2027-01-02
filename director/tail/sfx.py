"""Bruitages « Tail Test » : sfx.py events.json sortie.wav (synthé partagé : bite/synth.py)"""
from synth import *

def crack(): return mix(noise(.05) * np.exp(-t_(.05) * 130), .5 * bp(noise(.09) * np.exp(-t_(.09) * 60), 2000, 12000))  # fouet
def slide(f0, f1, d, g=1): t = t_(d); return np.sin(2 * np.pi * np.cumsum(f0 + (f1 - f0) * (t / d)) / SR) * np.minimum(1, t / .03) * (1 - t / d) ** .5 * g
def boing(): t = t_(.55); return np.sin(2 * np.pi * np.cumsum(190 + 70 * np.sin(2 * np.pi * 11 * t) * np.exp(-t * 4)) / SR) * np.exp(-t * 6)
def keys(): return mix(*[np.pad(tone(f, .7, 4.5, (1, .5, .3, .15)), (int(i * .018 * SR), 0)) for i, f in enumerate((131, 139, 196, 277, 311, 466, 622))]) * .3
def honk(d=.2): t = t_(d); return (np.sign(np.sin(2 * np.pi * 392 * t)) + np.sign(np.sin(2 * np.pi * 494 * t))) * .3 * np.minimum(1, t / .01) * np.minimum(1, (d - t) / .02)

for r in ev['rungs']:
    s, C, k, hd, hits = r['s'], r['C'], r['snd'], r['hard'], r['hits']; a = s + r['n0']; n = len(hits)
    if s: add(s, thump(420, 160, .07, 45), .2)
    add(a, whoosh(.18), .18); add(a + .13, thump(200, 80, .09, 34), .3)
    if r['first'] and s: add(s + .1, growl(r['voice'], .55), .32)
    for j, h in enumerate(hits):
        last = j == n - 1; p = (j + 1) / n
        if n > 2 and last: d = .6; t = t_(d); add(h - d, np.sin(2 * np.pi * np.cumsum(140 + 320 * (t / d) ** 2) / SR) * (t / d) ** 1.6, .18); [add(h - .55 + .14 * q, whoosh(.12), .2) for q in range(3)]
        add(h - .15, whoosh(.17), .6); add(h - .015, crack(), .55); add(h, thump(190, 40, .3, 12), .5 + .2 * hd)
        if not last: add(h, crunch(k), .45)
        if r['music']: add(h, keys(), .3 + .25 * p)
    if r['fail']:
        add(C, crunch(k), .35); add(C + .02, boing(), .55); add(C, thump(130, 32, .5, 7), .5); add(C + .1, cry(r['voice']), .45)
        for q in range(5): add(C + .55 + q * .17, tone(1500 + 420 * (q % 2), .13, 24), .09)
        add(C + 1., thump(520, 180, .07, 40), .25)
    else:
        add(C, crunch(k), .75); ding(C + .07, r['i'] > 4)
        if r['brk']: add(C + .03, crunch(k), .5); [add(C + .16 + q * .05, bp(noise(.03) * np.exp(-t_(.03) * 160), 1200, 9000), .2) for q in range(6)]
        elif not r['final']: add(C + .04, slide(500, 1900, .5), .11); add(C + .58, mix(tone(3520, .35, 11), .6 * tone(5280, .25, 15)), .15)  # s'envole… ting
    if r['final']:
        add(C + .03, slide(350, 2600, .9), .16); add(C, noise(.5) * np.exp(-t_(.5) * 7), .2)
        for i, f in enumerate((523, 659, 784, 1047)): add(C + .55 + i * .1, tone(f, .55, 6, (1, .4, .2)), .12)
        F = C + ev['fall']; add(F - 1.15, slide(2400, 420, 1.15), .2); add(F, thump(110, 26, .9, 4.5), 1.); add(F, crunch('metal'), .9); add(F + .04, crunch('glass'), .4); add(F, noise(.4) * np.exp(-t_(.4) * 10), .28); add(F + .05, boing(), .4); add(F + .12, cry('low'), .5)
        for q in (20, 25, 36, 42): add(F + q / 30, honk(.13), .34)
        for q in (1.65, 1.95): add(F + q, cry('dog')[:int(.22 * SR)], .25)
for w in ev['wipes']: add(w - .36, whoosh(.34), .7); add(w - .2, whoosh(.3), .5); add(w + .02, whoosh(.26, False), .5); add(w - .05, thump(140, 45, .2, 14), .4)
finish()
