"""Bruitages des vidéos muettes « explain » : sfx.py events.json sortie.wav. Chaque évènement = [t, nom, gain, durée]"""
from synth import *

def bubble(f=300, d=.1): t = t_(d); return np.sin(2 * np.pi * np.cumsum(f * (1 + 2 * t / d)) / SR) * np.sin(np.pi * t / d) ** .7
def gl(f0, f1, d, w=0): t = t_(d); return np.sin(2 * np.pi * np.cumsum((f0 + (f1 - f0) * t / d) * (1 + w * np.sin(2 * np.pi * 7 * t))) / SR) * np.sin(np.pi * np.clip(t / d, 0, 1)) ** .5
def seq(*xs): return mix(*[np.pad(x, (int(o * SR), 0)) for o, x in xs])
def water(d): n = int(d * SR); x = bp(noise(d + .01)[:n], 500, 5200) * (.7 + .3 * np.interp(np.arange(n), np.linspace(0, n, int(d * 18) + 3), rng.random(int(d * 18) + 3))); return x * np.minimum(1, np.arange(n) / 3000) * np.minimum(1, np.arange(n)[::-1] / 6000) * .6
def siren(d): t = t_(d); return np.sin(2 * np.pi * np.cumsum(760 + 230 * np.sign(np.sin(2 * np.pi * 1.9 * t))) / SR) * np.minimum(1, t / .05) * np.minimum(1, (d - t) / .2) * .5
def sob(): return seq(*[(i * .3, voice(curve(.26, (0, 420 - 20 * i), (.3, 520 - 20 * i), (1, 330)), .26, np.sin(np.pi * t_(.26) / .26), .12, ((650, 200), (1250, 260), (2700, 400)))) for i in range(4)])
F = {
 'chop': lambda d: seq((0, mix(thump(330, 90, .09, 38), .5 * bp(noise(.06) * np.exp(-t_(.06) * 70), 1200, 8000))), (.0, .35 * crunch('crisp'))),
 'slice': lambda d: mix(.6 * whoosh(.2), .5 * bp(noise(.2) * np.exp(-t_(.2) * 14), 2500, 11000), .4 * tone(3100, .25, 14)),
 'mix': lambda d: seq(*[(i * .05, bubble(200 + 70 * i)) for i in range(6)]), 'puff': lambda d: mix(bp(noise(.3) * np.exp(-t_(.3) * 12), 200, 1800), bubble(140, .18)),
 'giggle': lambda d: seq(*[(i * .11, voice(curve(.09, (0, 520 + 40 * (i % 2)), (1, 400)), .09, np.sin(np.pi * t_(.09) / .09), .1, ((800, 250), (1700, 350), (3000, 400)))) for i in range(6)]),
 'snore': lambda d: seq((0, bp(noise(.5) * np.hanning(int(.5 * SR)), 150, 700) * .8), (.6, gl(500, 300, .4) * .25)), 'rise': lambda d: gl(260, 720, 1.1, .03), 'gasp': lambda d: bp(noise(.3) * np.linspace(0, 1, int(.3 * SR)) ** 1.5, 900, 5000),
 'wobble': lambda d: gl(420, 330, .5, .08), 'cry': lambda d: sob(), 'ask': lambda d: seq((0, tone(523, .2, 12, (1, .4))), (.13, tone(784, .35, 8, (1, .4)))), 'whoosh': lambda d: whoosh(.45),
 'sting': lambda d: mix(bp(noise(.35) * np.exp(-t_(.35) * 9), 3000, 12000), tone(1900, .12, 30), .5 * thump(300, 90, .08, 40)), 'tension': lambda d: gl(140, 420, d or 1.5, .02), 'zap': lambda d: bp(np.sign(np.sin(2 * np.pi * np.cumsum(90 + 60 * np.interp(t_(.4), np.linspace(0, .4, 40), rng.standard_normal(40))) / SR)), 600, 7000) * np.exp(-t_(.4) * 6),
 'siren': lambda d: siren(d or 2), 'squeak': lambda d: seq(*[(i * .14, gl(900 + 160 * i, 1400 + 160 * i, .11)) for i in range(3)]), 'water': lambda d: water(d or 2), 'relief': lambda d: seq(*[(i * .1, tone(f, .5, 6, (1, .4, .2))) for i, f in enumerate((523, 659, 784))]),
 'idea': lambda d: seq((0, tone(1047, .5, 7, (1, .3))), (.09, tone(1568, .7, 5, (1, .3)))), 'door': lambda d: mix(gl(180, 240, .25, .1) * .4, bp(noise(.25) * np.hanning(int(.25 * SR)), 200, 1500)), 'thunk': lambda d: mix(thump(170, 50, .2, 18), .3 * bp(noise(.08) * np.exp(-t_(.08) * 50), 200, 2500)),
 'freeze': lambda d: seq(*[(i * .06, tone(2400 + 420 * (i % 4) + 90 * i, .4, 12)) for i in range(9)]), 'tick': lambda d: mix(tone(2100, .03, 120), .4 * thump(700, 400, .02, 90)), 'bell': lambda d: mix(tone(2093, .9, 5, (1, .5, .25)), .5 * tone(3136, .6, 7)), 'sparkle': lambda d: seq(*[(i * .07, tone(2600 + 500 * i, .35, 11)) for i in range(5)]),
 'pop': lambda d: bubble(420, .08), 'ok': lambda d: seq((0, tone(784, .18, 12, (1, .4))), (.1, tone(1175, .5, 7, (1, .4)))), 'no': lambda d: seq((0, tone(220, .16, 12, (1, .6, .4, .3))), (.16, tone(165, .35, 8, (1, .6, .4, .3)))) }
for t, n, g, d in ev['snd']: x = F[n](d); add(t, x / (np.abs(x).max() + 1e-9), g * .75)
finish()
