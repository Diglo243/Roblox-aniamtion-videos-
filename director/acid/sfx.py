"""Bruitages « Stomach Test » : sfx.py events.json sortie.wav (synthé partagé : bite/synth.py)"""
from synth import *

def bubble(f=300): t = t_(.1); return np.sin(2 * np.pi * np.cumsum(f * (1 + 2 * t / .1)) / SR) * np.sin(np.pi * t / .1) ** .7
def gulp(): t = t_(.2); f = curve(.2, (0, 170), (.45, 420), (1, 120)); return mix(np.sin(2 * np.pi * np.cumsum(f) / SR) * np.sin(np.pi * t / .2) ** .6, .25 * bp(noise(.2) * np.hanning(int(.2 * SR)), 150, 900))
def splash(): t = t_(.4); return mix(bp(noise(.41)[:len(t)] * np.exp(-t * 11), 350, 5000), .7 * thump(260, 60, .2, 16), *[np.pad(bubble(260 + 90 * i), (int(.05 * i * SR), 0)) * .5 for i in range(4)])
def fizz(d, lo=2200, hi=9000):
    n = int(d * SR); x = bp(noise(d + .01)[:n], lo, hi) * .5
    for _ in range(int(d * 60)): i = int(rng.random() * max(1, n - 420)); x[i:i + 300] += rng.standard_normal(300) * np.exp(-np.arange(300) / 45) * rng.random()
    return x * np.minimum(1, np.arange(n) / 800) * np.minimum(1, np.arange(n)[::-1] / 1500)
def growlie(d=.6): t = t_(d); f = 62 + 26 * np.sin(2 * np.pi * 3.1 * t) + 12 * np.sin(2 * np.pi * 7.3 * t); return voice(f, d, np.sin(np.pi * t / d), .35, ((140, 80), (320, 140), (700, 250)))
def burp(d=.95): t = t_(d); f = curve(d, (0, 74), (.15, 108), (.6, 84), (1, 46)) * (1 + .22 * np.sin(2 * np.pi * 24 * t) + .1 * np.interp(t, np.linspace(0, d, 40), rng.standard_normal(40))); return voice(f, d, np.minimum(1, t / .03) * np.clip((d - t) / .25, 0, 1), .25, ((420, 180), (900, 300), (2100, 500)))

for r in ev['rungs']:
    s, H, Q, C, hd, k = r['s'], r['H'], r['Q'], r['C'], r['hard'], r['snd']; L = C - Q
    if s: add(s, thump(420, 160, .07, 45), .18)
    if r['first'] and s: add(s + .1, growl(r['voice'], .5), .3)
    add(H - .27, whoosh(.24), .4); add(H, thump(240, 90, .08, 38), .35); add(H, crunch(k), .14); add(H + .05, gulp(), .6); add(Q, splash(), .6)
    add(Q + .05, fizz(L), .22 + .05 * hd); u = Q + .1
    while u < C: add(u, bubble(150 + 330 * rng.random()), .17); u += .06 + .11 * rng.random()
    if hd > .3:
        u = Q + .35
        while u < C - .3: add(u, growlie(.5 + .2 * rng.random()), .4); u += .62
        u = Q + .2
        while u < C - .1: add(u, thump(150, 45, .15, 20), .34); z = (u - Q) / L; u += .44 - .24 * z
        d = L - .3; t = t_(d); add(Q + .3, np.sin(2 * np.pi * np.cumsum(120 + 240 * (t / d) ** 1.5) / SR) * (t / d) ** 1.5, .13 * hd)
    if r['final']: S0 = Q + .6 * L; add(S0, thump(110, 30, .6, 6), .7); add(S0, noise(.35) * np.exp(-t_(.35) * 9), .2); add(S0 + .03, cry(r['voice']), .42)
    if r['fail']:
        add(C, gulp()[::-1], .7); add(C + .1, burp(), .85); add(C + .12, whoosh(.3), .35); add(C + .14, bp(noise(.3) * np.exp(-t_(.3) * 10), 300, 3000), .3); add(C + .62, crunch(k), .35); add(C + .6, thump(200, 60, .15, 20), .4)
        for q in range(5): add(C + .75 + q * .16, tone(1500 + 420 * (q % 2), .12, 24), .08)
        add(C + 1., mix(tone(2300, .09, 45), thump(520, 200, .06, 45)), .2)
    else:
        add(C, mix(bubble(130), bubble(210)), .5); add(C, fizz(.25), .25); ding(C + .05, r['i'] > 4)
    if r['final']:
        for i, f in enumerate((523, 659, 784, 1047)): add(C + .12 + i * .09, tone(f, .6, 6, (1, .4, .2)), .12)
        G0 = C + ev['goldt']
        for q in range(26): add(G0 + q * .055, mix(tone(700 * 1.055 ** q, .3, 13), .4 * tone(1400 * 1.055 ** q, .2, 20)), .1)
        add(G0 - .1, growlie(.5), .4); add(G0 + .25, cry(r['voice'])[:int(.7 * SR)], .25); B = G0 + 44 / 30; add(B, mix(*[tone(f, 1.6, 2.6, (1, .6, .35)) for f in (523, 1318, 2093, 2794)]), .17); add(B, thump(160, 45, .3, 11), .7); add(B + .32, crunch('bone'), .3); add(B + .32, thump(130, 40, .3, 12), .6)
        for q in range(6): add(B + .5 + q * .24, mix(tone(3520 + 500 * rng.random(), .3, 13), .5 * tone(5600, .2, 18)), .08)
for w in ev['wipes']:
    t = t_(.75); add(w - .38, bp(noise(.76)[:len(t)], 200, 2200) * np.sin(np.pi * t / .75), .6); [add(w - .34 + .05 * q, bubble(140 + 240 * rng.random()), .26) for q in range(13)]
finish()
