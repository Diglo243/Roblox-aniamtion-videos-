"""« Dylan, le faux milliardaire » — shot-by-shot direction timed on the voice-over word timestamps."""
import json, math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
import numpy as np
import skia
from animator2d.core import *
from animator2d.character import Character, Pose, HEAD_Y, SH_Y, NECK_Y
from animator2d import actions as A, sets as S, props as P, captions as CAP

HERE = os.path.dirname(os.path.abspath(__file__))
WORDS = json.load(open(os.path.join(HERE, "words.json")))
DURATION = 67.239

# ------------------------------------------------------------------ cast (fixed identities)
DYLAN = Character("Dylan", skin="#e0a77e", hair="quiff", hair_col="#141414", top="jacket", top_col="#f4f1ea",
                  top_col2="#1d1d27", pants="#1d1d27", shoes="#ffffff", beard=True, seed=0.0)
DYLAN_PJ = Character("Dylan", skin="#e0a77e", hair="quiff", hair_col="#141414", top="pj", top_col="#ffd23f",
                     top_col2="#ffffff", pants="#ffd23f", shoes="#ffffff", beard=True, seed=0.0)
LUCAS = Character("Lucas", skin="#f6d0b8", hair="curly", hair_col="#c9873b", top="hoodie", top_col="#4d8cff",
                  top_col2="#ffffff", pants="#3b3f6e", seed=1.1)
MOUSSA = Character("Moussa", skin="#6b4129", hair="buzz", hair_col="#141414", top="tee", top_col="#ff8a3d",
                   top_col2=None, pants="#2f5fa7", seed=2.2)
WAITER = Character("Serveur", skin="#f1c7a8", hair="quiff", hair_col="#8a8f9c", top="jacket", top_col="#1d1d27",
                   top_col2="#ffffff", pants="#1d1d27", shoes="#1d1d27", seed=3.3)
VOISIN = Character("Voisin", skin="#f1c7a8", hair="buzz", hair_col="#bfc4cc", top="cardigan", top_col="#5c8a5a",
                   top_col2="#ffd23f", pants="#6b5b45", shoes="#5a3418", beard=True, glasses=True, seed=4.4)
CONSEIL = Character("Conseillere", skin="#f6d0b8", hair="bun", hair_col="#3a2618", top="jacket", top_col="#23356e",
                    top_col2="#ffffff", pants="#23356e", glasses=True, lashes=True, seed=5.5)

# ------------------------------------------------------------------ voice envelope
_ENV = np.zeros(int(DURATION * 100) + 200)
for w in WORDS:
    _ENV[int(w["s"] * 100): int(max(w["e"], w["s"] + 0.1) * 100)] = 1.0


def speak(T):
    i = int(T * 100)
    return float(_ENV[i]) if 0 <= i < len(_ENV) else 0.0


def draw(c, ch, p, x, y, s=0.9, flip=1, chain=False):
    p.x, p.y, p.s, p.flip = x, y, s, flip
    ch.draw(c, p)
    if chain:
        gold_chain(c, p)
    return p


def gold_chain(c, p):
    """Dylan's (fake) gold chain, drawn over the chest."""
    c.save()
    c.translate(p.x, p.y + p.bob)
    c.scale(p.s * p.flip, p.s * p.sq)
    if p.lean:
        c.rotate(p.lean)
    y0 = SH_Y + 5
    curve(c, (-48, y0), (0, y0 + 120), (48, y0), "#e8b923", 12)
    circle(c, 0, y0 + 66, 26, "#ffd23f", 5)
    text(c, "$", 0, y0 + 80, 36, "#b8860b", ow=0, shadow=False)
    c.restore()


def hand_w(p, side):
    hx, hy = p.hand[side]
    return p.x + p.flip * hx * p.s, p.y + p.bob + hy * p.s * p.sq


def stamp(c, label, T, t0, x=W / 2, y=300, size=110, col="#e3262b", rot=-8):
    if T < t0:
        return
    k = seg(T, t0, t0 + 0.18)
    text(c, label, x, y, size, col, ow=size * 0.18, scale=lerp(2.6, 1.0, ease_out(k)), rot=rot, a=clamp(k * 3))


def badge(c, txt, T, t0, x=210, y=230):
    k = pop(T, t0, 0.3)
    if k <= 0:
        return
    c.save()
    c.translate(x, y)
    c.scale(k, k)
    c.rotate(-4 + 2 * math.sin(T * 3))
    rrect(c, -150, -62, 300, 124, 30, "#2b2d3a")
    circle(c, -95, 0, 38, "#ffffff", 5)
    a = T * 6
    line(c, [(-95, 0), (-95 + math.sin(a) * 26, -math.cos(a) * 26)], INK, 5)
    line(c, [(-95, 0), (-95 + 16, 6)], INK, 6)
    text(c, txt, 40, 26, 72, "#ffd23f", ow=0, shadow=False)
    c.restore()


def money_rain(c, T, n=14, seed=3, a=1.0):
    rnd = random.Random(seed)
    for i in range(n):
        x = rnd.random() * W + 80 * math.sin(T * 1.5 + i)
        y = -150 + ((T * (220 + rnd.random() * 200) + rnd.random() * 2100) % 2200)
        P.bill(c, x, y, s=0.55, rot=math.sin(T * 3 + i) * 40, label=rnd.choice(["100", "500", "50"]))


def pop_in(c, T, t0, x, y, fn, s=1.0, rot=0.0):
    k = pop(T, t0, 0.3)
    if k <= 0:
        return
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    c.scale(k * s, k * s)
    fn(c)
    c.restore()


# ------------------------------------------------------------------ local props
def luxury_car(c, x, y, s=1.0, t=0.0, col="#16181f", shine=True):
    """long black luxury sedan, side view, wheels on y."""
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    pth = skia.Path()
    pth.moveTo(-380, -60)
    pth.lineTo(-380, -150)
    pth.quadTo(-370, -185, -300, -190)
    pth.lineTo(-170, -200)
    pth.quadTo(-100, -300, 0, -305)
    pth.lineTo(110, -305)
    pth.quadTo(190, -300, 240, -205)
    pth.lineTo(340, -190)
    pth.quadTo(395, -180, 395, -130)
    pth.lineTo(395, -60)
    pth.close()
    shape(c, pth, col)
    poly(c, [(-150, -205), (-80, -285), (20, -288), (20, -205)], "#9fc3dd", 5)
    poly(c, [(45, -205), (45, -288), (110, -288), (205, -205)], "#9fc3dd", 5)
    line(c, [(-360, -140), (380, -140)], "#c9ced6", 6)
    rrect(c, 350, -170, 40, 24, 8, "#fff3b0", 4)
    rrect(c, -382, -170, 22, 26, 6, "#ff4d4d", 4)
    for wx in (-230, 240):
        circle(c, wx, -50, 62, "#1b1b1b")
        circle(c, wx, -50, 34, "#d9dee6", 5)
        for k in range(5):
            a = t * 2 + k * 1.2566
            line(c, [(wx, -50), (wx + math.cos(a) * 30, -50 + math.sin(a) * 30)], "#8a8f9c", 4)
    if shine:
        k = (t * 0.7) % 1
        sx = lerp(-380, 400, k)
        P.sparkle(c, sx, -230, 40, "#ffffff", rot=t * 100)
        P.sparkle(c, 300, -250, 26 + 8 * math.sin(t * 6), "#ffffff")
    c.restore()


def watch(c, x, y, s=1.0, rot=0.0, t=0.0, broken=0.0):
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    c.scale(s, s)
    rrect(c, -40, -150, 80, 300, 20, "#c99a3b")
    circle(c, 0, 0, 80, "#ffd23f")
    circle(c, 0, 0, 58, "#ffffff", 5)
    for k in range(12):
        a = k * math.pi / 6
        line(c, [(math.sin(a) * 46, -math.cos(a) * 46), (math.sin(a) * 52, -math.cos(a) * 52)], INK, 4)
    a = t * 2
    line(c, [(0, 0), (math.sin(a) * 40, -math.cos(a) * 40)], INK, 5)
    line(c, [(0, 0), (22, -10)], INK, 7)
    circle(c, 92, -10, 12, "#ffd23f", 4)
    if broken:
        line(c, [(-40, -30), (-5, 5), (-20, 35)], INK, 4)
    c.restore()


def price_tag(c, x, y, txt, s=1.0, rot=-8, col="#ffffff", tcol="#e3262b"):
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    c.scale(s, s)
    w = max(220, text_w(txt, 90) + 80)
    poly(c, [(-w / 2, -70), (w / 2 - 50, -70), (w / 2, 0), (w / 2 - 50, 70), (-w / 2, 70)], col)
    circle(c, w / 2 - 50, 0, 12, "#f0f0f0", 4)
    text(c, txt, -20, 32, 90, tcol, ow=0, shadow=False)
    c.restore()


def cake(c, x, y, s=1.0):
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    ellipse(c, 0, 0, 120, 26, "#ffffff")
    rect(c, -80, -120, 160, 110, "#c2784a", OW)
    rect(c, -80, -80, 160, 20, "#ffe0ea", 0)
    poly(c, [(-86, -120), (86, -120), (80, -100), (-80, -100)], "#ffe0ea")
    circle(c, 0, -140, 22, "#e3262b")
    line(c, [(0, -160), (10, -185)], "#3ec46d", 5)
    c.restore()


def drink(c, x, y, s=1.0, col="#ff8a3d"):
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    poly(c, [(-45, -170), (45, -170), (35, 0), (-35, 0)], "#e9f6ff")
    poly(c, [(-40, -130), (40, -130), (35, -4), (-35, -4)], col, 0)
    poly(c, [(-45, -170), (45, -170), (35, 0), (-35, 0)], "#ffffff", OW, a=0.0)
    line(c, [(-45, -170), (-35, 0), (35, 0), (45, -170)], INK, OW)
    line(c, [(10, -150), (40, -230)], "#ff3d7f", 9)
    circle(c, -46, -170, 22, "#ffe066", 4)
    c.restore()


def plate(c, x, y, s=1.0, t=0.0):
    """expensive dish: lobster-ish on a plate with steam."""
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    ellipse(c, 0, 0, 170, 42, "#ffffff")
    ellipse(c, 0, -6, 120, 26, "#f2f2f2", 4)
    ellipse(c, 0, -40, 90, 40, "#ff5a3c")
    for k in range(4):
        line(c, [(-60 + k * 40, -60), (-60 + k * 40, -20)], "#c9381f", 5)
    circle(c, -95, -55, 22, "#ff5a3c")
    circle(c, 95, -55, 22, "#ff5a3c")
    for k in range(3):
        yy = -110 - ((t * 60 + k * 40) % 120)
        curve(c, (-40 + k * 40, yy + 40), (-20 + k * 40, yy + 20), (-40 + k * 40, yy), "#ffffff", 6,
              a=0.7)
    c.restore()


def menu_card(c, x, y, s=1.0, hl=0.0, rot=0.0):
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    c.scale(s, s)
    rrect(c, -230, -320, 460, 640, 20, "#fff6d6")
    rrect(c, -205, -295, 410, 590, 14, "#fff6d6", 3)
    text(c, "MENU", 0, -220, 80, "#9c2a2a", ow=0, shadow=False)
    items = [("SALADE", "9 €"), ("BURGER", "14 €"), ("PÂTES", "12 €"), ("HOMARD ROYAL", "189 €"), ("PIZZA", "11 €")]
    for i, (n, pr) in enumerate(items):
        yy = -130 + i * 95
        if i == 3 and hl > 0:
            rrect(c, -205, yy - 52, 410, 76, 16, "#ffd23f", 0, a=hl)
        text(c, n, -180, yy, 36, "#2b2d3a", ow=0, shadow=False, align="l")
        text(c, pr, 185, yy, 36, "#e3262b" if i == 3 else "#2b2d3a", ow=0, shadow=False, align="r")
    c.restore()


def wine_book(c, x, y, s=1.0, rot=0.0):
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    c.scale(s, s)
    rrect(c, -200, -260, 400, 520, 18, "#6d1a2a")
    rrect(c, -180, -240, 360, 480, 12, "#6d1a2a", 3)
    text(c, "CARTE", 0, -90, 70, "#ffd23f", ow=0, shadow=False)
    text(c, "DES VINS", 0, 0, 62, "#ffd23f", ow=0, shadow=False)
    poly(c, [(-20, 70), (20, 70), (14, 170), (-14, 170)], "#ffd23f", 0)
    circle(c, 0, 70, 36, "#ffd23f", 0)
    c.restore()


def addition(c, x, y, s=1.0, rot=0.0):
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    c.scale(s, s)
    ellipse(c, 0, 40, 220, 40, "#c9ced6")
    P.paper(c, 0, -110, 260, 300, title="ADDITION", lines=0, col="#ffffff")
    text(c, "347 €", 0, -60, 84, "#e3262b", ow=0, shadow=False)
    c.restore()


def wc_door(c, x, y, open_=0.0):
    rect(c, x - 140, y - 480, 280, 480, "#2b2d3a", OW)
    c.save()
    c.translate(x - 140, y - 480)
    c.scale(1 - 0.75 * open_, 1)
    rect(c, 0, 0, 280, 480, "#7ec9e0", OW)
    circle(c, 240, 260, 16, "#ffd23f", 4)
    c.restore()
    rrect(c, x - 80, y - 600, 160, 90, 16, "#ffffff")
    text(c, "WC", x, y - 528, 66, "#2f5fa7", ow=0, shadow=False)


def dining_room(c, t=0.0):
    rect(c, S.X0, S.Y0, S.X1 - S.X0, S.Y1 - S.Y0, "#7a2a3a")
    for x in range(-700, 1800, 120):
        rect(c, x, S.Y0, 50, 2200, "#83303f")
    rect(c, S.X0, 1050, S.X1 - S.X0, 30, "#d4a537", OW)
    rect(c, S.X0, 1080, S.X1 - S.X0, 500, "#5c1f2b")
    for (x, y) in ((150, 520), (930, 520)):
        rect(c, x - 110, y - 140, 220, 280, "#d4a537", OW)
        rect(c, x - 85, y - 115, 170, 230, "#9fd3ff", 4)
        poly(c, [(x - 85, y + 115), (x - 20, y + 10), (x + 30, y + 70), (x + 85, y - 10), (x + 85, y + 115)], "#3ec46d", 4)
    # chandelier
    line(c, [(540, -200), (540, 160)], INK, 6)
    poly(c, [(420, 160), (660, 160), (600, 240), (480, 240)], "#d4a537")
    for k in range(5):
        xx = 440 + k * 50
        circle(c, xx, 270 + 10 * math.sin(t * 3 + k), 14, "#fff3b0", 4)
    S.light_rays(c, 540, 230, t, a=0.12)
    S.floor(c, 1580, "#8a5a3b", "#7a4e33", kind="wood")


def table_front(c, x, y, w=860):
    rect(c, x - w / 2, y, w, 40, "#ffffff", OW)
    poly(c, [(x - w / 2, y + 40), (x + w / 2, y + 40), (x + w / 2 - 20, y + 420), (x - w / 2 + 20, y + 420)], "#fdfdfd")
    for k in range(5):
        xx = x - w / 2 + 80 + k * (w - 160) / 4
        curve(c, (xx, y + 60), (xx + 10, y + 220), (xx - 5, y + 400), "#e3e3e3", 5)


def crying_card(c, x, y, s, T):
    c.save()
    c.translate(x, y)
    c.rotate(-6 + 4 * math.sin(T * 3))
    c.scale(s, s)
    rrect(c, -260, -165, 520, 330, 34, "#4d8cff")
    rect(c, -258, -95, 516, 50, "#1d1d27", 0)
    rrect(c, -210, -20, 80, 60, 10, "#ffd23f", 4)
    text(c, "MA BANQUE", 140, -110, 40, "#ffffff", ow=0, shadow=False)
    # sad face
    for ex in (40, 150):
        ellipse(c, ex, 10, 22, 30, "#ffffff", 5)
        circle(c, ex, 18, 11, INK, 0)
        line(c, [(ex - 26, -28), (ex + 22, -14) if ex < 100 else (ex + 26, -28)], INK, 6)
    curve(c, (50, 115), (95, 70), (140, 115), INK, 8)
    for k, ex in enumerate((40, 150)):
        for j in range(3):
            yy = 50 + ((T * 400 + j * 120 + k * 60) % 360)
            ellipse(c, ex + (j - 1) * 10, yy, 12, 20, "#7cc3f5", 3)
    c.restore()


def stopwatch(c, x, y, s, secs):
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    rect(c, -24, -190, 48, 40, INK)
    circle(c, 0, 0, 160, "#ffffff", 10)
    c.drawArc(skia.Rect(-130, -130, 130, 130), -90, 360 * min(secs, 12) / 12.0, True, fillp("#ff3d7f", 0.5))
    a = secs / 12.0 * 2 * math.pi
    line(c, [(0, 0), (math.sin(a) * 120, -math.cos(a) * 120)], INK, 8)
    text(c, f"{min(secs, 12):04.1f}s", 0, 105, 50, "#2b2d3a", ow=0, shadow=False)
    c.restore()


def suitcase(c, x, y, s=1.0, rot=0.0):
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    c.scale(s, s)
    rrect(c, -50, -250, 100, 70, 20, "#ffffff", 8, a=0)
    line(c, [(-40, -190), (-40, -250), (40, -250), (40, -190)], INK, 12)
    rrect(c, -130, -190, 260, 340, 30, "#e3262b")
    for k in (-60, 0, 60):
        line(c, [(k, -170), (k, 130)], mix("#e3262b", "#000000", 0.3), 6)
    rrect(c, -90, -120, 110, 60, 10, "#ffffff", 4)
    text(c, "DUBAÏ", -35, -78, 30, "#2b2d3a", ow=0, shadow=False)
    circle(c, -90, 160, 20, INK, 0)
    circle(c, 90, 160, 20, INK, 0)
    c.restore()


def plane(c, x, y, s=1.0, rot=-8):
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    c.scale(s, s)
    rrect(c, -220, -45, 440, 90, 45, "#ffffff")
    poly(c, [(-40, 0), (60, 0), (-20, 150), (-80, 150)], "#4d8cff")
    poly(c, [(-180, -20), (-140, -20), (-190, -120), (-220, -120)], "#4d8cff")
    for k in range(5):
        circle(c, -100 + k * 55, -10, 13, "#9fd3ff", 3)
    c.restore()


def market(c, T):
    S.grad(c, "#8fd0ff", "#dff2ff", S.Y0, 1250)
    for i in range(6):
        x = -300 + i * 300
        rect(c, x, 700, 260, 600, ["#f3d9b1", "#e9c7a0"][i % 2], OW)
    S.floor(c, 1250, "#cfc4b5", "#bdb1a1", kind="tiles")
    # stall
    for i in range(8):
        poly(c, [(100 + i * 110, 520), (210 + i * 110, 520), (210 + i * 110, 640), (100 + i * 110, 640)],
             "#3ec46d" if i % 2 == 0 else "#ffffff", 4)
    for i in range(8):
        ellipse(c, 155 + i * 110, 640, 55, 30, "#3ec46d" if i % 2 == 0 else "#ffffff", 4)
    line(c, [(110, 640), (110, 1300)], INK, 14)
    line(c, [(970, 640), (970, 1300)], INK, 14)
    rrect(c, 330, 400, 420, 110, 18, "#ffd23f")
    text(c, "MARCHÉ", 540, 485, 80, "#e3262b", ow=0, shadow=False)
    rect(c, 80, 1080, 920, 60, "#c99a64", OW)
    rect(c, 100, 1140, 880, 240, "#a87b4f", OW)
    for i in range(7):
        watch(c, 170 + i * 120, 1060, 0.38, rot=90, t=T + i)
    price_tag(c, 830, 900, "4 €", s=0.9, rot=8, col="#ffffff", tcol="#e3262b")
    rrect(c, 200, 860, 420, 90, 16, "#ffffff")
    text(c, "MONTRES", 410, 925, 60, "#2b2d3a", ow=0, shadow=False)


# ------------------------------------------------------------------ phone screens
def bank_screen(title, amount, col, sub=None, T=0.0, t0=0.0, alert=False):
    def f(c, w, h, t):
        rect(c, 0, 0, w, h, "#f4f6fb")
        rect(c, 0, 0, w, h * 0.14, "#23356e")
        text(c, title, w / 2, h * 0.095, w * 0.085, "#ffffff", ow=0, shadow=False)
        text(c, "SOLDE", w / 2, h * 0.3, w * 0.08, "#8a8f9c", ow=0, shadow=False)
        k = pop(T, t0, 0.3)
        c.save()
        c.translate(w / 2, h * 0.43)
        c.scale(max(k, 0.01), max(k, 0.01))
        text(c, amount, 0, 0, w * 0.17, col, ow=0, shadow=False)
        c.restore()
        if sub:
            text(c, sub, w / 2, h * 0.55, w * 0.07, "#2b2d3a", ow=0, shadow=False)
        if alert and int(T * 4) % 2 == 0:
            rrect(c, w * 0.08, h * 0.65, w * 0.84, h * 0.14, 20, "#e3262b", 0)
            text(c, "ALERTE", w / 2, h * 0.745, w * 0.1, "#ffffff", ow=0, shadow=False)
        for i in range(3):
            rrect(c, w * 0.08, h * (0.83 + i * 0.05), w * 0.84, h * 0.035, 10, "#e2e6ef", 0)
    return f


def chat_screen(title, msgs, T):
    def f(c, w, h, t):
        rect(c, 0, 0, w, h, "#ece5dd")
        rect(c, 0, 0, w, h * 0.12, "#1f8f5f")
        text(c, title, w / 2, h * 0.085, w * 0.08, "#ffffff", ow=0, shadow=False)
        y = h * 0.16
        for (t0, side, name, lines, col) in msgs:
            k = back(seg(T, t0, t0 + 0.22))
            if k <= 0:
                continue
            bw = w * 0.86
            bh = h * (0.065 + 0.06 * len(lines))
            x = w * 0.04 if side == "l" else w * 0.96 - bw
            c.save()
            c.translate(x + bw / 2, y + bh / 2)
            c.scale(k, k)
            rrect(c, -bw / 2, -bh / 2, bw, bh, 18, col, 3)
            if name:
                text(c, name, -bw / 2 + 16, -bh / 2 + h * 0.042, w * 0.06, "#7b3fe4", ow=0, shadow=False, align="l")
            for i, ln in enumerate(lines):
                text(c, ln, -bw / 2 + 16, -bh / 2 + h * (0.1 + 0.06 * i), w * 0.085, "#2b2d3a", ow=0,
                     shadow=False, align="l")
            c.restore()
            y += bh + h * 0.022
    return f


def post_screen(T, t0):
    def f(c, w, h, t):
        rect(c, 0, 0, w, h, "#ffffff")
        circle(c, w * 0.12, h * 0.06, w * 0.06, "#ffd23f", 3)
        text(c, "dylan_billionaire", w * 0.22, h * 0.075, w * 0.065, "#2b2d3a", ow=0, shadow=False, align="l")
        c.save()
        c.clipRect(skia.Rect(0, h * 0.11, w, h * 0.62))
        rect(c, 0, h * 0.11, w, h * 0.51, "#bfe3ff")
        rect(c, 0, h * 0.5, w, h * 0.12, "#c9ced6")
        luxury_car(c, w * 0.5, h * 0.6, 0.5, T, shine=False)
        pp = A.base(T, 0.0, eyes="half", mouth="smirk")
        pp.fx = {"shades"}
        pp.hand["r"] = (110, SH_Y - 20)
        pp.hint["r"] = (1, 0.5)
        draw(c, DYLAN, pp, w * 0.22, h * 0.62, 0.3, chain=True)
        c.restore()
        likes = int(lerp(3, 12, seg(T, t0, t0 + 2)))
        P.heart(c, w * 0.1, h * 0.67, w * 0.04)
        text(c, f"{likes} J'AIME", w * 0.18, h * 0.685, w * 0.06, "#2b2d3a", ow=0, shadow=False, align="l")
        cap = "NOUVEAU BÉBÉ, NOUVELLE VIE."
        n = int(len(cap) * seg(T, t0, t0 + 1.2))
        text(c, cap[:n], w * 0.06, h * 0.76, w * 0.052, "#2b2d3a", ow=0, shadow=False, align="l")
        text(c, "#MERCEDES #RICHLIFE", w * 0.06, h * 0.82, w * 0.055, "#2f5fa7", ow=0, shadow=False, align="l")
    return f


# ================================================================== SHOTS
# ---- 1. "Voici Dylan, le mec" ----------------------------------------------------------------
def s_hook(c, t, T):
    cam_keys(t, [(0, (540, 900, 1.35)), (1.2, (540, 960, 1.05))]).apply(c)
    S.dubai(c, T)
    S.light_rays(c, 540, 700, T, a=0.3)
    p = A.base(T, 0, eyes="half", mouth="smirk")
    p.fx = {"shades", "sparkle"}
    k = abs(math.sin(T * 5))
    p.hand["r"] = (160, SH_Y - 120 - 60 * k)     # throwing bills
    p.hint["r"] = (1, 0.5)
    p.hand["l"] = (-150, SH_Y + 90)
    p.hint["l"] = (-1, 0.6)
    p.lean = -4
    draw(c, DYLAN, p, 360, 1560, 0.95, chain=True)
    money_rain(c, T, n=12)


# ---- 2. "qui se croit milliardaire" ------------------------------------------------------------
def s_billion(c, t, T):
    S.sunburst(c, T, "#f6c64e", "#fbd877")
    p = A.arms_up(T, 0, eyes="half", mouth="grin")
    p.fx = {"shades"}
    p.bob -= 25 * abs(math.sin(T * 6))
    draw(c, DYLAN, p, 540, 1700, 0.85, chain=True)
    # crown
    c.save()
    c.translate(540, 1700 + p.bob - 1040 * 0.85)
    c.rotate(5 * math.sin(T * 4))
    poly(c, [(-110, 40), (-130, -70), (-60, -10), (0, -100), (60, -10), (130, -70), (110, 40)], "#ffd23f")
    for x in (-130, 0, 130):
        circle(c, x, -80 if x else -110, 16, "#e3262b", 4)
    c.restore()
    money_rain(c, T, n=10, seed=8)
    stamp(c, "MILLIARDAIRE ?", T, 2.14, y=560, size=104, col="#ffd23f", rot=-6)


# ---- 3. "alors que son compte bancaire" ------------------------------------------------------------
def s_account(c, t, T):
    S.sunburst(c, T, "#7d8597", "#9aa2b3", speed=2)
    k = back(seg(t, 0, 0.25))
    P.phone(c, 540, 860, w=640 * k + 1, h=1160 * k + 1,
            screen=bank_screen("MA BANQUE", "???", "#8a8f9c", "CHARGEMENT...", T, 2.8), t=T)


# ---- 4. "pleure depuis 3 semaines." -----------------------------------------------------------------
def s_cry(c, t, T):
    S.sunburst(c, T, "#6d7fa3", "#8798bb", speed=2)
    P.rain_cloud(c, 540, 380, T, 1.4)
    crying_card(c, 540, 860, lerp(0.4, 1.4, back(seg(t, 0, 0.3))), T)
    k = pop(T, 4.72, 0.3)
    if k:
        P.calendar(c, 540, 1260, "3", "SEMAINES", s=0.6 * k, rot=6)


# ---- 5. "Chaque matin, il se réveille à 11h," ---------------------------------------------------------
def dylan_room(c, T):
    S.bedroom(c, T, night=False, wall="#cfe3f7", poster=("BOSS", "LIFE"))


def s_wake(c, t, T):
    c.save()
    cam_keys(t, [(0, (540, 1040, 1.1)), (1.9, (540, 1000, 1.25))]).apply(c)
    dylan_room(c, T)
    S.bed_back(c, 540, 1350, 860)
    if T < 7.0:
        p = A.base(T, 0, eyes="closed", mouth="o")
        p.head_tilt = 14
        p.talk = 0.3 + 0.2 * math.sin(T * 4)
    else:
        p = A.arms_up(T, 0, k=smooth(seg(T, 7.0, 7.3)), eyes="half", mouth="o")
    p.legs_visible = False
    draw(c, DYLAN_PJ, p, 540, 1600, 0.9)
    S.bed_front(c, 540, 1350, 860, col="#2f5fa7", t=T, top=1190)
    c.restore()
    if T < 7.0:
        for i in range(3):
            k = (T * 0.8 + i / 3) % 1
            P.symbol(c, "Z", 660 + k * 160, 560 - k * 260, 60 + 40 * k, "#ffffff", 1, 10)
    badge(c, "11H00", T, 7.3)


# ---- 6. "enfile ses lunettes de soleil" ------------------------------------------------------------------
def s_shades(c, t, T):
    c.save()
    cam_keys(t, [(0, (540, 820, 1.8)), (1.3, (540, 800, 2.0))]).apply(c)
    dylan_room(c, T)
    k = 1 - smooth(seg(T, 8.2, 8.75))
    p = A.shades_off(T, 0, k=k, eyes="half", mouth="smirk")
    p.legs_visible = False
    draw(c, DYLAN_PJ, p, 540, 1600, 0.9)
    c.restore()
    if T > 8.75:
        P.sparkle(c, 640, 640, 70 * pop(T, 8.75), "#ffffff", rot=T * 200)
        P.sparkle(c, 430, 660, 46 * pop(T, 8.85), "#ffffff", rot=-T * 200)


# ---- 7. "et regarde son téléphone" -----------------------------------------------------------------------
def s_stare(c, t, T):
    c.save()
    cam_keys(t, [(0, (540, 980, 1.3)), (1.5, (540, 940, 1.45))]).apply(c)
    dylan_room(c, T)
    S.bed_back(c, 540, 1350, 860)
    p = A.hold_phone(T, 0, up=0.3, eyes="wide", mouth="flat")
    p.fx = {"shades"}
    p.look = (0.5, 0.6)
    p.legs_visible = False
    draw(c, DYLAN_PJ, p, 540, 1600, 0.9)
    S.bed_front(c, 540, 1350, 860, col="#2f5fa7", t=T, top=1190)
    c.restore()
    for i in range(3):
        P.symbol(c, ".", 760 + i * 70, 560, 140, "#2b2d3a", pop(T, 9.6 + i * 0.25))


# ---- 8. "comme s'il attendait un virement de 10 millions." ------------------------------------------------
def s_transfer(c, t, T):
    S.sunburst(c, T, "#3ec46d", "#6fd893")
    def scr(cc, w, h, tt):
        rect(cc, 0, 0, w, h, "#f4f6fb")
        rect(cc, 0, 0, w, h * 0.14, "#23356e")
        text(cc, "VIREMENT", w / 2, h * 0.095, w * 0.09, "#ffffff", ow=0, shadow=False)
        text(cc, "EN ATTENTE...", w / 2, h * 0.3, w * 0.085, "#8a8f9c", ow=0, shadow=False)
        k = pop(T, 11.76, 0.3)
        if k:
            cc.save()
            cc.translate(w / 2, h * 0.45)
            cc.scale(k, k)
            text(cc, "10 000 000 €", 0, 0, w * 0.12, "#1f8f5f", ow=0, shadow=False)
            cc.restore()
        cc.save()
        cc.translate(w / 2, h * 0.66)
        cc.rotate(T * 360)
        for i in range(8):
            a = i * math.pi / 4
            circle(cc, math.cos(a) * 60, math.sin(a) * 60, 12, "#4d8cff", 0, a=(i + 1) / 8)
        cc.restore()
        rrect(cc, w * 0.1, h * 0.8, w * 0.8, 30, 15, "#e2e6ef", 0)
        rrect(cc, w * 0.1, h * 0.8, w * 0.8 * (0.97 + 0.02 * math.sin(T * 6)), 30, 15, "#3ec46d", 0)
    k = back(seg(t, 0, 0.25))
    P.phone(c, 450, 860, w=640 * k + 1, h=1160 * k + 1, screen=scr, t=T, glow=0.6)
    p = A.base(T, 0, eyes="half", mouth="grin")
    p.fx = {"shades"}
    p.look = (-0.8, 0)
    draw(c, DYLAN_PJ, p, 930, 1720, 0.5)


# ---- 9. "L'argent, c'est fait pour circuler les gars !" -----------------------------------------------------
def s_circulate(c, t, T):
    c.save()
    cam_keys(t, [(0, (540, 960, 1.1)), (2.3, (540, 940, 1.22))]).apply(c)
    S.street(c, T, shop="SNACK")
    for ch, x, sd in ((LUCAS, 170, 1.1), (MOUSSA, 910, 2.2)):
        p = A.cross_arms(T, sd, eyes="half", brows="skeptic", mouth="flat", look=(0.6 if x < 540 else -0.6, 0))
        draw(c, ch, p, x, 1560, 0.78)
    p = A.open_arms(T, 0, mouth="grin")
    A.set_talk(p, speak(T), T)
    p.fx = {"shades"}
    p.brows = "up"
    p.head_tilt = 8 * math.sin(T * 2)
    draw(c, DYLAN, p, 540, 1640, 0.92, chain=True)
    c.restore()
    # imaginary bills flying from his hands
    for i in range(5):
        k = ((T - 12.5) * 0.9 + i * 0.2) % 1
        x = lerp(540, [80, 1000, 200, 900, 540][i], k)
        y = lerp(1000, [400, 380, 200, 250, 120][i], k)
        P.bill(c, x, y, s=0.5, rot=k * 300, label="100", wings=1.0, t=T)


# ---- 10. "Son compte affiche 3,42€." -------------------------------------------------------------------------
def s_342(c, t, T):
    S.sunburst(c, T, "#ff8a7a", "#ffb0a3")
    zoom = 1 + 0.25 * ease_out(seg(T, 15.82, 16.0))
    P.phone(c, 540, 820, w=640 * zoom, h=1160 * zoom,
            screen=bank_screen("MA BANQUE", "3,42 €", "#e3262b", None, T, 15.82), t=T)
    P.tumbleweed(c, lerp(-100, 1200, seg(T, 16.2, 17.8)), 1640, 60, T)
    if T > 16.2:
        text(c, "cri... cri...", 540, 1700, 60, "#ffffff", ow=8, a=seg(T, 16.2, 16.4))


# ---- 11. "Au restaurant, Dylan commande" -----------------------------------------------------------------------
def restaurant_table(c, T, dylan_pose, friends=True, cam=None, waiter=None, dylan=True):
    c.save()
    (cam or Cam(540, 960, 1.0)).apply(c)
    dining_room(c, T)
    if friends:
        for ch, x, sd in ((LUCAS, 180, 1.1), (MOUSSA, 900, 2.2)):
            pf = friends(T, ch, x, sd) if callable(friends) else A.base(T, sd, mouth="smile", look=(0.6 if x < 540 else -0.6, 0))
            pf.legs_visible = False
            draw(c, ch, pf, x, 1640, 0.8)
    if dylan:
        dylan_pose.legs_visible = False
        draw(c, DYLAN, dylan_pose, 540, 1660, 0.88, chain=True)
    if waiter:
        waiter(c)
    table_front(c, 540, 1300, 1100)
    return c


def s_order(c, t, T):
    p = A.point(T, 0, dir=1, up=0.4, mouth="grin")
    A.set_talk(p, speak(T), T)
    p.fx = {"shades"}
    p.look = (0.8, -0.2)
    restaurant_table(c, T, p, cam=cam_keys(t, [(0, (580, 1000, 1.05)), (1.6, (640, 980, 1.1))]),
                     waiter=lambda cc: draw(cc, WAITER, A.base(T, 3.3, mouth="smile", look=(-0.8, 0)), 1120, 1700, 0.86,
                                            flip=-1))
    c.restore()


# ---- 12. "le plat le plus cher," -----------------------------------------------------------------------------------
def s_menu(c, t, T):
    S.sunburst(c, T, "#ffd27a", "#ffe6b0")
    menu_card(c, 540, 860, s=lerp(0.3, 1.45, back(seg(t, 0, 0.25))), hl=seg(T, 19.8, 20.0), rot=-3)
    if T > 19.8:
        k = ease_out(seg(T, 19.8, 20.0))
        c.save()
        c.translate(lerp(1200, 900, k), 1075)
        circle(c, 0, 0, 50, "#e0a77e")
        rrect(c, -10, -40, 130, 40, 20, "#e0a77e")
        c.restore()
        P.symbol(c, "$$$", 860, 380, 120, "#3ec46d", pop(T, 20.0), 10)


# ---- 13. "prend un dessert, 2 boissons" ------------------------------------------------------------------------------
def s_dessert(c, t, T):
    p = A.thumbs_up(T, 0, mouth="grin")
    p.eyes = "happy"
    p.fx = {"shades"}
    restaurant_table(c, T, p, cam=cam_keys(t, [(0, (540, 1180, 1.25)), (1.4, (540, 1160, 1.32))]))
    plate(c, 540, 1310, 0.9, T)
    pop_in(c, T, 20.72, 290, 1320, lambda cc: cake(cc, 0, 0, 0.9))
    pop_in(c, T, 21.28, 770, 1320, lambda cc: drink(cc, 0, 0, 0.9, "#ff8a3d"))
    pop_in(c, T, 21.5, 860, 1325, lambda cc: drink(cc, 0, 0, 0.9, "#7b3fe4"))
    c.restore()


# ---- 14. "et demande même la carte des vins." -------------------------------------------------------------------------
def s_wine(c, t, T):
    p = A.base(T, 0, mouth="smirk")
    A.set_talk(p, speak(T), T)
    p.fx = {"shades"}
    p.hand["l"] = (-120, SH_Y - 30)
    p.hint["l"] = (-1, 0.6)
    p.hand["r"] = (120, SH_Y - 30)
    p.hint["r"] = (1, 0.6)
    p.front = {"l", "r"}
    def fr(T_, ch, x, sd):
        return A.base(T_, sd, eyes="wide", mouth="o", brows="up", look=(0.7 if x < 540 else -0.7, 0))
    restaurant_table(c, T, p, friends=fr, cam=cam_keys(t, [(0, (540, 1060, 1.2)), (1.6, (540, 1020, 1.3))]))
    plate(c, 540, 1310, 0.9, T)
    cake(c, 290, 1320, 0.9)
    drink(c, 770, 1320, 0.9, "#ff8a3d")
    drink(c, 860, 1325, 0.9, "#7b3fe4")
    wine_book(c, 760, 1660 + p.bob - 560 * 0.88, 0.62 * pop(T, 22.4, 0.3) + 0.001, rot=8 + 2 * math.sin(T * 2))
    c.restore()


# ---- 15. "Mais quand l'addition arrive," ---------------------------------------------------------------------------------
def s_bill(c, t, T):
    k = ease_out(seg(T, 23.5, 24.4))
    def waiter(cc):
        pw = A.walk(T, 3.3, dir=-1, mouth="smile") if k < 1 else A.base(T, 3.3, mouth="smile")
        pw.hand["r"] = (150, SH_Y - 110)
        pw.hint["r"] = (1, 0.6)
        draw(cc, WAITER, pw, lerp(1400, 1060, k), 1700, 0.86, flip=-1)
        hx, hy = hand_w(pw, "r")
        addition(cc, hx, hy - 30, 0.8)
    p = A.base(T, 0, eyes="wide", mouth="o", brows="up", look=(0.8, 0))
    p.fx = {"shades", "sweat"}
    restaurant_table(c, T, p, cam=cam_keys(t, [(0, (600, 1000, 1.05)), (1.2, (640, 980, 1.1))]), waiter=waiter)
    plate(c, 540, 1310, 0.9, T)
    c.restore()
    if T > 24.2:
        P.symbol(c, "347 €", 760, 330, 120, "#e3262b", pop(T, 24.2), -6)


# ---- 16. "il disparaît mystérieusement aux toilettes." -------------------------------------------------------------------
def s_wc(c, t, T):
    c.save()
    cam_keys(t, [(0, (700, 1000, 1.0)), (2.1, (700, 980, 1.08))]).apply(c)
    dining_room(c, T)
    wc_door(c, 1150, 1580, open_=seg(T, 25.7, 25.85) - seg(T, 26.15, 26.3))
    for ch, x, sd in ((LUCAS, 180, 1.1), (MOUSSA, 760, 2.2)):
        pf = A.base(T, sd, eyes="wide", mouth="o", brows="up", look=(1.0, 0))
        pf.legs_visible = False
        draw(c, ch, pf, x, 1640, 0.8)
    table_front(c, 470, 1300, 900)
    if T < 26.1:
        p = A.sneak(T, 0, dir=1, mouth="flat")
        p.fx = {"shades"}
        x = lerp(470, 1150, smooth(seg(T, 24.72, 26.0)))
        draw(c, DYLAN, p, x, 1720, 0.86, chain=True)
    P.dust(c, 470, 1250, seg(T, 24.7, 25.3), s=1.5)
    c.restore()
    if T > 26.2:
        P.symbol(c, "POUF !", 860, 420, 120, "#ffffff", pop(T, 26.2), -8)


# ---- 17. "Ses amis ont créé un groupe WhatsApp" -------------------------------------------------------------------------
def s_group(c, t, T):
    S.sunburst(c, T, "#3ec46d", "#6fd893")
    msgs = [(27.0, "l", "LUCAS", ["GROUPE CRÉÉ :", "ALERTE DYLAN"], "#ffffff"),
            (28.1, "r", "", ["BIEN VU", "MDR"], "#dcf8c6")]
    k = back(seg(t, 0, 0.25))
    P.phone(c, 450, 840, w=720 * k + 1, h=1240 * k + 1, screen=chat_screen("ALERTE DYLAN", msgs, T), t=T)
    p = A.tap_phone(T, 1.1, mouth="smirk")
    draw(c, LUCAS, p, 950, 1730, 0.45)


# ---- 18. "uniquement pour surveiller ses déplacements quand le serveur approche." -----------------------------------------
def s_watch_group(c, t, T):
    k = ease_out(seg(T, 29.2, 30.9))
    def waiter(cc):
        pw = A.walk(T, 3.3, dir=-1, mouth="smile")
        pw.hand["r"] = (150, SH_Y - 110)
        pw.hint["r"] = (1, 0.6)
        draw(cc, WAITER, pw, lerp(1400, 1080, k), 1700, 0.86, flip=-1)
        hx, hy = hand_w(pw, "r")
        addition(cc, hx, hy - 30, 0.7)
    def fr(T_, ch, x, sd):
        pf = A.hold_phone(T_, sd, up=0.6, eyes="half", brows="angry", mouth="smirk")
        pf.look = (0.6 if x < 540 else -0.6, 0)
        return pf
    up = T > 30.3
    p = A.sneak(T, 0, dir=1, mouth="flat") if up else A.base(T, 0, eyes="half", mouth="smile", look=(0.9, 0))
    p.fx = {"shades", "sweat"} if up else {"shades"}
    restaurant_table(c, T, p, friends=fr, cam=Cam(540, 960, 1.0), waiter=waiter)
    c.restore()
    # targeting reticle on Dylan
    r = 150 + 20 * math.sin(T * 8)
    cx, cy = 540, 860
    c.drawCircle(cx, cy, r, strokep("#e3262b", 10))
    for a in range(4):
        ang = a * math.pi / 2
        line(c, [(cx + math.cos(ang) * (r - 40), cy + math.sin(ang) * (r - 40)),
                 (cx + math.cos(ang) * (r + 40), cy + math.sin(ang) * (r + 40))], "#e3262b", 10)
    rrect(c, 260, 260, 560, 110, 30, "#e3262b")
    text(c, "SERVEUR EN APPROCHE !", 540, 335, 52, "#ffffff", ow=0, shadow=False,
         a=1.0 if int(T * 4) % 2 == 0 else 0.4)


# ---- 19. "Le dimanche," --------------------------------------------------------------------------------------------------
def s_sunday(c, t, T):
    S.sunburst(c, T, "#ff9ad5", "#ffc3e6")
    P.calendar(c, 540, lerp(-500, 820, back(seg(t, 0, 0.3))), "DIMANCHE", s=1.15, rot=-4 + 3 * math.sin(T * 3),
               col="#7b3fe4")


# ---- 20. "il publie une photo devant une Mercedes" ------------------------------------------------------------------------
def s_photo(c, t, T):
    c.save()
    cam_keys(t, [(0, (540, 1000, 1.05)), (2.4, (540, 980, 1.15))]).apply(c)
    S.street(c, T, shop="GARAGE", sky=("#8fd0ff", "#dff2ff"))
    luxury_car(c, 600, 1520, 1.05, T)
    p = A.hold_phone(T, 0, up=1.0, look=False, mouth="smirk")
    p.eyes = "half"
    p.fx = {"shades"}
    p.hand["l"] = (-60, -430)
    p.hint["l"] = (-1, -0.3)
    p.lean = -6
    draw(c, DYLAN, p, 330, 1640, 0.9, chain=True)
    c.restore()
    if int(T * 3) % 2 == 0 and T > 32.6:
        rect(c, 0, 0, W, H, "#ffffff", a=0.35 * (1 - ((T * 3) % 1)))
    P.symbol(c, "CLIC !", 300, 420, 100, "#ffffff", pop(T, 32.64), -8)


# ---- 21. "avec la légende « Nouveau bébé, nouvelle vie »." -----------------------------------------------------------------
def s_post(c, t, T):
    S.sunburst(c, T, "#ff9ad5", "#ffc3e6")
    k = back(seg(t, 0, 0.25))
    P.phone(c, 540, 860, w=720 * k + 1, h=1240 * k + 1, screen=post_screen(T, 34.7), t=T)
    for i in range(4):
        kk = ((T - 34.7) * 0.8 + i * 0.25) % 1
        if T > 35.0:
            P.heart(c, 900 + 40 * math.sin(i + T), lerp(1400, 300, kk), 40, a=1 - kk)


# ---- 22. "La voiture appartient à son voisin" ------------------------------------------------------------------------------
def s_voisin(c, t, T):
    c.save()
    cam_keys(t, [(0, (540, 1000, 1.05)), (1.6, (560, 980, 1.15))]).apply(c)
    S.street(c, T, shop="GARAGE", sky=("#8fd0ff", "#dff2ff"))
    luxury_car(c, 560, 1520, 1.05, T, shine=False)
    pv = A.point_self(T, 4.4, mouth="flat", brows="angry") if T < 37.6 else A.cross_arms(T, 4.4, mouth="flat", brows="angry")
    A.set_talk(pv, 0.0, T)
    draw(c, VOISIN, pv, 830, 1660, 0.9, flip=-1)
    c.restore()
    P.bubble(c, 760, 360, 420, 150, "", 64, pop(T, 36.96), tail=(0, 1), lines=["C'EST À MOI !"])
    pop_in(c, T, 37.0, 300, 380, lambda cc: (rrect(cc, -110, -40, 220, 80, 30, "#ffd23f"),
                                            text(cc, "VOISIN", 0, 22, 54, "#2b2d3a", ow=0, shadow=False)), rot=-6)


# ---- 23. "et Dylan lui a demandé de poser devant pendant exactement 12 secondes." ----------------------------------------------
def s_12s(c, t, T):
    c.save()
    cam_keys(t, [(0, (540, 1040, 1.0)), (3.6, (540, 1000, 1.1))]).apply(c)
    S.street(c, T, shop="GARAGE", sky=("#8fd0ff", "#dff2ff"))
    luxury_car(c, 600, 1520, 1.05, T)
    # Dylan begging, then posing fast
    if T < 39.2:
        p = A.base(T, 0, mouth="grin", brows="worried")
        A.set_talk(p, 1.0, T)
        p.hand["l"] = (-30, SH_Y + 30)
        p.hand["r"] = (30, SH_Y + 30)
        p.hint["l"] = (-1, 0.6)
        p.hint["r"] = (1, 0.6)
        p.front = {"l", "r"}
    else:
        poses = int((T - 39.2) * 3) % 3
        p = [A.thumbs_up(T, 0, mouth="grin"), A.hips(T, 0, mouth="smirk"), A.arms_up(T, 0, mouth="grin")][poses]
    p.fx = {"shades"}
    draw(c, DYLAN, p, 330, 1650, 0.9, chain=True)
    pv = A.cross_arms(T, 4.4, mouth="flat", brows="skeptic", eyes="half")
    pv.look = (-0.8, 0)
    draw(c, VOISIN, pv, 920, 1660, 0.78, flip=-1)
    c.restore()
    if T > 39.6:
        secs = 12 * seg(T, 39.6, 41.0)
        stopwatch(c, 760, 440, 0.95 * pop(T, 39.6), secs)
    if T > 41.0:
        stamp(c, "TERMINÉ !", T, 41.0, y=760, size=100, col="#e3262b")


# ---- 24. "Il porte une montre à 900€," --------------------------------------------------------------------------------------
def s_watch(c, t, T):
    S.sunburst(c, T, "#f6c64e", "#fbd877")
    c.save()
    c.translate(540, 900)
    c.rotate(-10 + 4 * math.sin(T * 2))
    rrect(c, -700, -90, 900, 180, 90, "#e0a77e")             # forearm
    rect(c, -700, -105, 380, 210, "#f4f1ea", OW)            # white sleeve
    circle(c, 260, 0, 120, "#e0a77e")                       # fist
    watch(c, 0, 0, 1.3, rot=90, t=T)
    c.restore()
    for i in range(4):
        P.sparkle(c, 380 + i * 110, 700 + 60 * (i % 2), 40 * pop(T, 42.1 + i * 0.1), "#ffffff", rot=T * 200)
    pop_in(c, T, 42.72, 720, 1250, lambda cc: price_tag(cc, 0, 0, "900 €", tcol="#1f8f5f"), rot=-8)


# ---- 25. "achetée à 4€ au marché," ----------------------------------------------------------------------------------------
def s_market(c, t, T):
    c.save()
    cam_keys(t, [(0, (540, 1000, 1.05)), (1.4, (560, 980, 1.18))]).apply(c)
    market(c, T)
    p = A.base(T, 0, eyes="half", mouth="flat", look=(-0.5, 0.3))
    p.fx = {"shades", "sweat"}
    p.hand["r"] = (-40, SH_Y + 60)
    p.hint["r"] = (1, 0.6)
    p.hold["r"] = "bill"
    p.turn = -0.4
    draw(c, DYLAN, p, 720, 1700, 0.75, chain=True)
    c.restore()
    stamp(c, "4 € !", T, 43.86, x=780, y=780, size=130, col="#e3262b")


# ---- 26. "et explique à tout le monde que c'est une édition limitée." -----------------------------------------------------------
def s_limited(c, t, T):
    c.save()
    cam_keys(t, [(0, (540, 980, 1.05)), (2.6, (540, 960, 1.15))]).apply(c)
    S.street(c, T, shop="SNACK")
    for ch, x, sd in ((LUCAS, 170, 1.1), (MOUSSA, 910, 2.2)):
        p = A.base(T, sd, eyes="half", brows="skeptic", mouth="flat", look=(0.6 if x < 540 else -0.6, 0))
        draw(c, ch, p, x, 1560, 0.78)
    p = A.base(T, 0, mouth="grin")
    A.set_talk(p, speak(T), T)
    p.fx = {"shades"}
    p.hand["l"] = (-70, SH_Y - 60)
    p.hint["l"] = (-1, 0.6)
    p.front = {"l"}
    p.hand["r"] = (60 + 30 * math.sin(T * 4), SH_Y - 40)
    p.hint["r"] = (1, 0.6)
    draw(c, DYLAN, p, 540, 1640, 0.92, chain=True)
    lx, ly = hand_w(p, "l")
    broken = T > 46.8
    watch(c, lx + 10, ly + 30, 0.45, rot=70, t=T, broken=1.0 if broken else 0.0)
    if broken:   # a tiny part falls off
        kk = seg(T, 46.8, 47.5)
        circle(c, lx + 60, ly + 40 + 600 * kk * kk, 14, "#ffd23f", 4)
    c.restore()
    P.bubble(c, 540, 330, 640, 170, "", 60, pop(T, 46.3), tail=(0, 1), lines=["ÉDITION", "LIMITÉE !"])


# ---- 27. "Mais un jour, sa banque l'appelle" ----------------------------------------------------------------------------------
def s_ring(c, t, T):
    S.sunburst(c, T, "#1e2340", "#2a3058", speed=3)
    sh = 14 * math.sin(T * 60) if T > 48.4 else 0
    def scr(cc, w, h, tt):
        rect(cc, 0, 0, w, h, "#1d2a4a")
        circle(cc, w / 2, h * 0.3, w * 0.18, "#23356e", 5)
        text(cc, "$", w / 2, h * 0.34, w * 0.2, "#ffd23f", ow=0, shadow=False)
        text(cc, "MA BANQUE", w / 2, h * 0.52, w * 0.1, "#ffffff", ow=0, shadow=False)
        text(cc, "appel entrant...", w / 2, h * 0.6, w * 0.065, "#bfc4cc", ow=0, shadow=False)
        circle(cc, w * 0.25, h * 0.85, w * 0.09, "#e3262b", 0)
        circle(cc, w * 0.75, h * 0.85, w * 0.09 * (1 + 0.1 * math.sin(T * 10)), "#3ec46d", 0)
    k = back(seg(t, 0, 0.3))
    P.phone(c, 540 + sh, 880, w=640 * k + 1, h=1160 * k + 1, rot=sh * 0.3, screen=scr, t=T, glow=0.5)
    if T > 48.4:
        for i in range(3):
            r = 380 + ((T * 300 + i * 120) % 360)
            c.drawCircle(540, 880, r, strokep("#ffffff", 6, a=max(0, 1 - (r - 380) / 360)))
    S.vignette(c, "#000000", 0.4)


# ---- 28. "pour vérifier une transaction suspecte de 50 000€." --------------------------------------------------------------------
def s_suspect(c, t, T):
    c.save()
    cam_keys(t, [(0, (540, 1000, 1.05)), (2.9, (540, 960, 1.2))]).apply(c)
    rect(c, S.X0, S.Y0, S.X1 - S.X0, S.Y1 - S.Y0, "#dfe7f2")
    rect(c, 140, 300, 800, 120, "#23356e", OW)
    text(c, "BANQUE", 540, 390, 80, "#ffd23f", ow=0, shadow=False)
    S.window(c, 160, 520, 260, 340, t=T)
    S.plant(c, 900, 1290, 1.0, T)
    S.floor(c, 1300, "#b8c3d4", "#a7b3c6", kind="tiles")
    p = A.phone_ear(T, 5.5, mouth="flat", brows="skeptic")
    A.set_talk(p, speak(T), T)
    p.eyes = "half"
    draw(c, CONSEIL, p, 380, 1660, 0.9)
    # monitor
    rect(c, 640, 760, 360, 260, "#2b2d3a", OW)
    rect(c, 660, 780, 320, 220, "#f4f6fb", 0)
    text(c, "SUSPECT", 820, 850, 44, "#e3262b", ow=0, shadow=False, a=1.0 if int(T * 4) % 2 == 0 else 0.3)
    text(c, "50 000 €", 820, 940, 62, "#2b2d3a", ow=0, shadow=False)
    rect(c, 800, 1020, 40, 60, INK)
    S.front_desk(c, 540, 1080, 1000, col="#c9ced6")
    c.restore()
    stamp(c, "50 000 € ?!", T, 50.9, y=1180, size=110, col="#e3262b")


# ---- 29. "Dylan panique," ------------------------------------------------------------------------------------------------------
def couch_room(c, T):
    S.bedroom(c, T, night=False, wall="#cfe3f7", poster=("BOSS", "LIFE"))
    S.couch_back(c, 540, 1700, 900, col="#3b3f6e")


def s_panic(c, t, T):
    c.save()
    Cam(560, 1000 + 10 * math.sin(T * 40), 1.2).apply(c)
    couch_room(c, T)
    p = A.phone_ear(T, 0, eyes="wide", brows="worried", mouth="teeth")
    p.fx = {"sweat"}
    p.legs_visible = False
    p.lean = -8             # slumped on the couch
    p.bob += 60
    draw(c, DYLAN, p, 540, 1700, 0.9, chain=True)
    S.couch_front(c, 540, 1700, 900, col="#3b3f6e")
    c.restore()
    P.symbol(c, "!!", 820, 420, 170, "#e3262b", pop(T, 52.2), 10)


# ---- 30. "se redresse sur son canapé et répond immédiatement" ----------------------------------------------------------------------
def s_straighten(c, t, T):
    k = smooth(seg(T, 52.95, 53.4))
    c.save()
    cam_keys(t, [(0, (540, 1000, 1.2)), (2.0, (540, 980, 1.3))]).apply(c)
    couch_room(c, T)
    p = A.phone_ear(T, 0, eyes="half" if k > 0.9 else "wide", brows="up", mouth="smirk" if k > 0.9 else "flat")
    p.lean = lerp(-8, 0, k)
    p.bob += lerp(60, -10, k)
    p.legs_visible = False
    p.fx = {"shades"} if T > 53.8 else set()
    p.hand["l"] = (-60, SH_Y + 10)        # fixes his collar
    p.hint["l"] = (-1, 0.6)
    p.front = {"l", "r"}
    draw(c, DYLAN, p, 540, 1700, 0.9, chain=True)
    S.couch_front(c, 540, 1700, 900, col="#3b3f6e")
    c.restore()
    if T > 53.8:
        P.sparkle(c, 620, 640, 50 * pop(T, 53.8), "#ffffff", rot=T * 200)


# ---- 31. "« Oui, c'est normal, je fais beaucoup d'affaires en ce moment ! »" ---------------------------------------------------------
def s_business(c, t, T):
    c.save()
    cam_keys(t, [(0, (560, 880, 1.5)), (2.7, (560, 860, 1.6))]).apply(c)
    couch_room(c, T)
    p = A.phone_ear(T, 0, mouth="smirk", brows="up")
    A.set_talk(p, speak(T), T)
    p.eyes = "half"
    p.fx = {"shades"}
    p.legs_visible = False
    p.hand["l"] = (-150 - 40 * abs(math.sin(T * 3)), SH_Y - 20)
    p.hint["l"] = (-1, 0.6)
    draw(c, DYLAN, p, 540, 1700, 0.9, chain=True)
    S.couch_front(c, 540, 1700, 900, col="#3b3f6e")
    c.restore()
    # fake "business" chart in a thought frame
    if T > 56.2:
        k = pop(T, 56.2, 0.3)
        c.save()
        c.translate(780, 380)
        c.scale(k, k)
        rrect(c, -220, -170, 440, 340, 30, "#ffffff")
        pts = [(-170, 110), (-90, 40), (-20, 70), (60, -30), (150, -120)]
        line(c, pts[:1 + int(4 * seg(T, 56.3, 57.0))], "#3ec46d", 14)
        text(c, "BUSINESS", 0, 150, 48, "#2b2d3a", ow=0, shadow=False)
        c.restore()


# ---- 32. "La banque lui annonce" --------------------------------------------------------------------------------------------------
def s_announce(c, t, T):
    c.save()
    cam_keys(t, [(0, (420, 860, 1.6)), (1.5, (420, 840, 1.7))]).apply(c)
    rect(c, S.X0, S.Y0, S.X1 - S.X0, S.Y1 - S.Y0, "#dfe7f2")
    rect(c, 140, 300, 800, 120, "#23356e", OW)
    text(c, "BANQUE", 540, 390, 80, "#ffd23f", ow=0, shadow=False)
    S.window(c, 160, 520, 260, 340, t=T)
    S.floor(c, 1300, "#b8c3d4", "#a7b3c6", kind="tiles")
    p = A.phone_ear(T, 5.5, mouth="smirk", brows="skeptic")
    A.set_talk(p, speak(T), T)
    p.eyes = "half"
    draw(c, CONSEIL, p, 380, 1660, 0.9)
    S.front_desk(c, 540, 1080, 1000, col="#c9ced6")
    c.restore()


# ---- 33. "qu'il est à découvert de 50€ depuis 2 mois." ----------------------------------------------------------------------------
def s_overdraft(c, t, T):
    S.sunburst(c, T, "#ff5c5c", "#ff8a8a")
    sh = 10 * math.sin(T * 50) if T > 59.56 else 0
    P.phone(c, 540 + sh, 820, w=640, h=1160,
            screen=bank_screen("MA BANQUE", "-50,00 €", "#e3262b", "DÉCOUVERT", T, 59.56, alert=True), t=T)
    k = pop(T, 60.42, 0.3)
    if k:
        P.calendar(c, 830, 1320, "2 MOIS", s=0.55 * k, rot=8)
    p = A.shocked(T, 0, t0=59.6)
    p.fx = {"sweat", "pale"}
    draw(c, DYLAN, p, 230, 1760, 0.48, chain=True)


# ---- 34. "Dylan raccroche, regarde ses amis et dit" ---------------------------------------------------------------------------------
def s_hangup(c, t, T):
    c.save()
    cam_keys(t, [(0, (540, 1000, 1.05)), (1.9, (540, 980, 1.12))]).apply(c)
    S.bedroom(c, T, night=False, wall="#cfe3f7", poster=("BOSS", "LIFE"))
    S.couch_back(c, 540, 1700, 1040, col="#3b3f6e")
    for ch, x, sd in ((LUCAS, 220, 1.1), (MOUSSA, 860, 2.2)):
        pf = A.base(T, sd, eyes="half", mouth="smirk", brows="up", look=(0.7 if x < 540 else -0.7, 0))
        pf.legs_visible = False
        draw(c, ch, pf, x, 1700, 0.78)
    if T < 62.2:
        k = seg(T, 61.3, 61.8)
        p = A.phone_ear(T, 0, mouth="flat", eyes="half") if k < 0.5 else A.hold_phone(T, 0, mouth="flat")
    else:
        p = A.base(T, 0, mouth="smirk", eyes="half")
        p.look = (-0.8 if int((T - 62.2) * 1.5) % 2 == 0 else 0.8, 0)
    p.fx = {"shades"}
    p.legs_visible = False
    draw(c, DYLAN, p, 540, 1700, 0.85, chain=True)
    S.couch_front(c, 540, 1700, 1040, col="#3b3f6e")
    c.restore()


# ---- 35. "« Les gars, je crois que je vais quitter ce pays," -------------------------------------------------------------------------
def s_leave(c, t, T):
    c.save()
    cam_keys(t, [(0, (540, 1000, 1.1)), (2.3, (540, 960, 1.25))]).apply(c)
    S.dubai(c, T)
    plane(c, lerp(-300, 1400, seg(T, 63.2, 65.4)), lerp(500, 260, seg(T, 63.2, 65.4)), 0.8)
    p = A.base(T, 0, mouth="smirk")
    A.set_talk(p, speak(T), T)
    p.eyes = "half"
    p.fx = {"shades"}
    p.hand["r"] = (170, SH_Y + 120)
    p.hint["r"] = (1, 0.6)
    p.hand["l"] = (-120, HEAD_Y + 60)          # adjusting shades
    p.hint["l"] = (-1, 0.3)
    p.front = {"l"}
    draw(c, DYLAN, p, 340, 1580, 0.92, chain=True)
    rx, ry = hand_w(p, "r")
    suitcase(c, rx + 40, ry + 220, 0.8)
    c.restore()
    stamp(c, "BYE BYE !", T, 64.6, y=1240, size=96, col="#ffd23f", rot=-6)


# ---- 36. "les pauvres commencent à me fatiguer ! »" ------------------------------------------------------------------------------------
def s_tired(c, t, T):
    c.save()
    cam_keys(t, [(0, (540, 980, 1.15)), (1.8, (540, 960, 1.05))]).apply(c)
    S.street(c, T, shop="SNACK")
    pl = A.facepalm(T, 1.1)
    draw(c, LUCAS, pl, 180, 1580, 0.78)
    pm = A.laugh(T, 2.2) if T > 66.5 else A.base(T, 2.2, eyes="half", mouth="flat", brows="skeptic", look=(-0.8, 0))
    draw(c, MOUSSA, pm, 900, 1580, 0.78)
    p = A.base(T, 0, mouth="smirk", eyes="half")
    A.set_talk(p, speak(T), T)
    p.fx = {"shades"}
    sw = math.sin(T * 7)
    p.hand["r"] = (200 + 30 * sw, SH_Y - 120)      # dismissive hand wave
    p.hint["r"] = (1, 0.3)
    p.head_tilt = -10
    p.lean = -4
    draw(c, DYLAN, p, 540, 1640, 0.92, chain=True)
    rx, ry = hand_w(p, "r")
    suitcase(c, 680, 1640, 0.6)
    c.restore()
    P.symbol(c, "3,42 €", 540, 330, 90, "#e3262b", pop(T, 66.4), -6)


# ================================================================== timeline
def shot(t0, t1, fn, **kw):
    d = {"t0": t0, "t1": t1, "fn": fn, "name": fn.__name__}
    d.update(kw)
    return d


SHOTS = [
    shot(0.00, 1.60, s_hook),
    shot(1.60, 2.80, s_billion, **{"in": ("flash", 0.08)}),
    shot(2.80, 3.95, s_account, **{"in": ("whip", 0.15, 1)}),
    shot(3.95, 6.00, s_cry, **{"in": ("whip", 0.15, -1)}),
    shot(6.00, 7.96, s_wake, **{"in": ("flash", 0.1)}),
    shot(7.96, 9.40, s_shades),
    shot(9.40, 10.80, s_stare, **{"in": ("xfade", 0.15)}),
    shot(10.80, 12.50, s_transfer, **{"in": ("whip", 0.15, 1)}),
    shot(12.50, 14.85, s_circulate, **{"in": ("flash", 0.1)}),
    shot(14.85, 17.80, s_342, **{"in": ("whip", 0.15, -1)}),
    shot(17.80, 19.40, s_order, **{"in": ("whip", 0.15, 1)}),
    shot(19.40, 20.40, s_menu, **{"in": ("whip", 0.15, -1)}),
    shot(20.40, 21.85, s_dessert, **{"in": ("whip", 0.15, 1)}),
    shot(21.85, 23.50, s_wine),
    shot(23.50, 24.70, s_bill, **{"in": ("flash", 0.1)}),
    shot(24.70, 26.80, s_wc),
    shot(26.80, 29.10, s_group, **{"in": ("whip", 0.15, 1)}),
    shot(29.10, 31.40, s_watch_group, **{"in": ("whip", 0.15, -1)}),
    shot(31.40, 32.20, s_sunday, **{"in": ("flash", 0.1)}),
    shot(32.20, 34.60, s_photo, **{"in": ("whip", 0.15, 1)}),
    shot(34.60, 36.50, s_post, **{"in": ("whip", 0.15, -1)}),
    shot(36.50, 38.15, s_voisin, **{"in": ("flash", 0.1)}),
    shot(38.15, 41.80, s_12s),
    shot(41.80, 43.55, s_watch, **{"in": ("whip", 0.15, 1)}),
    shot(43.55, 44.95, s_market, **{"in": ("whip", 0.15, -1)}),
    shot(44.95, 47.55, s_limited, **{"in": ("whip", 0.15, 1)}),
    shot(47.55, 49.15, s_ring, **{"in": ("flash", 0.1, "#1e2340")}),
    shot(49.15, 52.05, s_suspect, **{"in": ("whip", 0.15, 1)}),
    shot(52.05, 52.95, s_panic, **{"in": ("flash", 0.1)}),
    shot(52.95, 55.05, s_straighten),
    shot(55.05, 57.80, s_business),
    shot(57.80, 59.30, s_announce, **{"in": ("whip", 0.15, -1)}),
    shot(59.30, 61.20, s_overdraft, **{"in": ("flash", 0.1)}),
    shot(61.20, 63.15, s_hangup, **{"in": ("whip", 0.15, 1)}),
    shot(63.15, 65.45, s_leave, **{"in": ("flash", 0.1)}),
    shot(65.45, DURATION + 1, s_tired, **{"in": ("whip", 0.15, -1)}),
]

HOOK_END = 2.80
CAPS = CAP.chunks([w for w in WORDS if w["s"] >= HOOK_END])
HOOK = [w for w in WORDS if w["s"] < HOOK_END]


def overlay(c, T):
    if T < HOOK_END:
        CAP.title(c, HOOK, T, HOOK_END, y=200, size=80, max_chars=15)
    else:
        CAP.draw(c, CAPS, T, y=1505, size=84)


SFX = [
    {"name": "cash", "t": 0.1, "gain": -18}, {"name": "sparkle", "t": 0.5, "gain": -20},
    {"name": "whoosh", "t": 1.6, "gain": -20}, {"name": "boom", "t": 2.14, "gain": -20},
    {"name": "whoosh", "t": 2.8, "gain": -20}, {"name": "whoosh", "t": 3.95, "gain": -20}, {"name": "pop", "t": 4.72, "gain": -16},
    {"name": "alarm", "t": 7.3, "gain": -28, "dur": 0.6}, {"name": "pop", "t": 7.3, "gain": -18},
    {"name": "sparkle", "t": 8.75, "gain": -16}, {"name": "pop", "t": 9.6, "gain": -20},
    {"name": "whoosh", "t": 10.8, "gain": -20}, {"name": "ding", "t": 11.76, "gain": -20},
    {"name": "cash", "t": 12.6, "gain": -18}, {"name": "whoosh", "t": 14.85, "gain": -20}, {"name": "boom", "t": 15.82, "gain": -16},
    {"name": "wind", "t": 16.2, "gain": -22, "dur": 1.5},
    {"name": "whoosh", "t": 17.8, "gain": -20}, {"name": "whoosh", "t": 19.4, "gain": -20}, {"name": "ding", "t": 19.8, "gain": -20},
    {"name": "pop", "t": 20.72, "gain": -16}, {"name": "pop", "t": 21.28, "gain": -16}, {"name": "pop", "t": 21.5, "gain": -16},
    {"name": "pop", "t": 22.4, "gain": -16}, {"name": "steps", "t": 23.5, "gain": -24}, {"name": "boom", "t": 24.2, "gain": -18},
    {"name": "steps", "t": 24.75, "gain": -22}, {"name": "creak", "t": 25.7, "gain": -22}, {"name": "pop", "t": 26.2, "gain": -14},
    {"name": "whoosh", "t": 26.8, "gain": -20}, {"name": "pop", "t": 27.0, "gain": -16}, {"name": "pop", "t": 28.1, "gain": -16},
    {"name": "alarm", "t": 29.2, "gain": -26, "dur": 1.6}, {"name": "steps", "t": 29.3, "gain": -24},
    {"name": "whoosh", "t": 31.4, "gain": -18}, {"name": "whoosh", "t": 32.2, "gain": -20},
    {"name": "shutter", "t": 32.64, "gain": -16}, {"name": "shutter", "t": 33.3, "gain": -16}, {"name": "shutter", "t": 34.0, "gain": -16},
    {"name": "pop", "t": 35.0, "gain": -20}, {"name": "ding", "t": 35.5, "gain": -24},
    {"name": "boom", "t": 36.5, "gain": -20}, {"name": "pop", "t": 36.96, "gain": -16},
    {"name": "shutter", "t": 39.3, "gain": -18}, {"name": "shutter", "t": 39.65, "gain": -18}, {"name": "shutter", "t": 40.0, "gain": -18},
    {"name": "shutter", "t": 40.35, "gain": -18}, {"name": "ding", "t": 41.0, "gain": -16},
    {"name": "sparkle", "t": 42.1, "gain": -18}, {"name": "pop", "t": 42.72, "gain": -16},
    {"name": "whoosh", "t": 43.55, "gain": -20}, {"name": "boom", "t": 43.86, "gain": -18},
    {"name": "whoosh", "t": 44.95, "gain": -20}, {"name": "pop", "t": 46.3, "gain": -16}, {"name": "crack", "t": 46.8, "gain": -18},
    {"name": "rumble", "t": 47.55, "gain": -22, "dur": 1.2}, {"name": "alarm", "t": 48.4, "gain": -24, "dur": 0.7},
    {"name": "whoosh", "t": 49.15, "gain": -20}, {"name": "boom", "t": 50.9, "gain": -16},
    {"name": "heartbeat", "t": 52.05, "gain": -18}, {"name": "sparkle", "t": 53.8, "gain": -18},
    {"name": "pop", "t": 56.2, "gain": -18}, {"name": "cash", "t": 56.6, "gain": -20},
    {"name": "whoosh", "t": 57.8, "gain": -20}, {"name": "boom", "t": 59.3, "gain": -16}, {"name": "alarm", "t": 59.6, "gain": -24, "dur": 0.8},
    {"name": "pop", "t": 60.42, "gain": -16}, {"name": "whoosh", "t": 61.2, "gain": -20}, {"name": "ding", "t": 61.5, "gain": -26},
    {"name": "riser", "t": 63.2, "gain": -24, "dur": 1.4}, {"name": "whoosh", "t": 63.6, "gain": -20}, {"name": "pop", "t": 64.6, "gain": -16},
    {"name": "whoosh", "t": 65.45, "gain": -20}, {"name": "pop", "t": 66.4, "gain": -16},
]
MUSIC = []
