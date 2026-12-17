"""« Kevin le mytho » — shot-by-shot direction, timed on the voice-over word timestamps.

Every sentence of the script has its own visual action; times are in seconds of the voice-over.
"""
import json, math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
import numpy as np
import skia
from animator2d.core import *
from animator2d.character import Character, Pose, HEAD_Y, SH_Y
from animator2d import actions as A, sets as S, props as P, captions as CAP

HERE = os.path.dirname(os.path.abspath(__file__))
WORDS = json.load(open(os.path.join(HERE, "words.json")))
DURATION = 58.3575

# ------------------------------------------------------------------ cast (fixed identities)
KEV = Character("Kevin", hair="quiff", hair_col="#5a3418", top="jacket", top_col="#e2412f",
                top_col2="#ffffff", pants="#34507f", shoes="#ffffff", seed=0.0)
YAN = Character("Yanis", skin="#d9a27a", hair="curly", hair_col="#1d1a1a", top="hoodie", top_col="#2fb39a",
                top_col2="#ffffff", pants="#2b2d3a", shoes="#f2f2f2", seed=1.3)
MAM = Character("Mamie", hair="bun", hair_col="#e8e8ef", top="cardigan", top_col="#a98bd6", top_col2="#ffd23f",
                skirt="#6e5a8c", glasses=True, ears=False, shoes="#7a4a2a", cheeks="#ff9aa8", seed=2.1)
INES = Character("Ines", hair="pony", hair_col="#a0522d", top="tee", top_col="#ffb02e", top_col2="#ffffff",
                 pants="#4b6cb7", lashes=True, seed=3.4)
TOM = Character("Tom", skin="#8d5a3b", hair="cap", hair_col="#3a6df0", top="tee", top_col="#8e44ad",
                top_col2=None, pants="#333333", seed=4.7)
LEA = Character("Lea", skin="#f1c7a8", hair="long", hair_col="#1d1a1a", top="tee", top_col="#ff6b8b",
                top_col2=None, pants="#3b3f6e", lashes=True, seed=5.9)

# ------------------------------------------------------------------ voice envelope (mouth sync)
_ENV = np.zeros(int(DURATION * 100) + 200)
for w in WORDS:
    _ENV[int(w["s"] * 100): int(max(w["e"], w["s"] + 0.1) * 100)] = 1.0


def speak(T):
    i = int(T * 100)
    return float(_ENV[i]) if 0 <= i < len(_ENV) else 0.0


def put(ch, p, x, y, s=0.9, flip=1, T=None):
    p.x, p.y, p.s, p.flip = x, y, s, flip
    ch.draw(None if False else _C[0], p)
    return p


_C = [None]


def draw(c, ch, p, x, y, s=0.9, flip=1):
    p.x, p.y, p.s, p.flip = x, y, s, flip
    ch.draw(c, p)
    return p


def head_screen(p):
    return p.x, p.y + p.bob + (HEAD_Y + p.head_dy) * p.s


def stamp(c, label, t, t0, x=W / 2, y=300, size=110, col="#e3262b", rot=-8):
    if t < t0:
        return
    k = seg(t, t0, t0 + 0.18)
    sc = lerp(2.6, 1.0, ease_out(k))
    text(c, label, x, y, size, col, ow=size * 0.18, scale=sc, rot=rot, a=clamp(k * 3))


def rays(c, t, cx, cy, a=0.3):
    S.light_rays(c, cx, cy, t, a=a)


def money_rain(c, t, n=14, seed=3, y0=-200):
    rnd = random.Random(seed)
    for i in range(n):
        x = rnd.random() * W
        sp = 500 + rnd.random() * 400
        y = y0 + ((t * sp + rnd.random() * 2400) % 2400)
        P.bill(c, x, y - 300, s=0.6, rot=math.sin(t * 3 + i) * 40, label="100")


def crumbs(c, t, x, y, t0, n=10):
    if t < t0:
        return
    k = t - t0
    rnd = random.Random(int(t0 * 10))
    for i in range(n):
        vx = (rnd.random() - 0.5) * 600
        vy = -300 - rnd.random() * 300
        P.chip(c, x + vx * k, y + vy * k + 900 * k * k, s=0.4, rot=k * 400 + i * 30)


# ================================================================== SHOTS
# ---- 1. hook: "Voici Kevin," ------------------------------------------------
def s_hook(c, t, T):
    cam_keys(t, [(0, (540, 980, 1.22)), (0.9, (540, 960, 1.0))]).apply(c)
    S.street(c, T)
    rays(c, T, 540, 760, 0.32)
    draw(c, INES, A.base(T, 3.4, brows="skeptic", mouth="flat", look=(0.7, 0)), 175, 1390, 0.6)
    draw(c, TOM, A.cross_arms(T, 4.7, brows="skeptic", mouth="smirk", look=(-0.7, 0)), 905, 1390, 0.6)
    if t < 0.75:
        x = lerp(80, 540, ease_out(t / 0.75))
        p = A.walk(t, 0, dir=1, speed=1.5, mouth="grin")
    else:
        x = 540
        p = A.point_self(t, 0, mouth="grin", eyes="half", brows="up")
        p.bob -= 30 * math.sin(clamp((t - 0.75) / 0.25) * math.pi)
    draw(c, KEV, p, x, 1560, 0.95)
    P.dust(c, 540, 1565, seg(t, 0.7, 1.2), s=1.3)


# ---- 2. "le mec qui ment tellement souvent" : lies pile up on his head ------------
LIES = [("J'AI UN JET PRIVÉ", 1.40), ("JE SUIS CEINTURE NOIRE", 1.78), ("J'AI 3 FERRARI", 2.12),
        ("JE PARLE 12 LANGUES", 2.55)]


def s_lies(c, t, T):
    c.save()
    Cam(540, 820, 1.28).apply(c)
    S.street(c, T)
    rays(c, T, 540, 760, 0.28)
    draw(c, INES, A.base(T, 3.4, eyes="half", brows="skeptic", mouth="flat", look=(0.7, -0.3)), 175, 1390, 0.6)
    draw(c, TOM, A.facepalm(T, 4.7), 905, 1390, 0.6)
    p = A.talk(T, 0, amt=speak(T), energy=1.3, mouth="grin")
    p.eyes = "half"
    p.brows = "up"
    draw(c, KEV, p, 540, 1560, 0.95)
    c.restore()
    # notifications-style lie bubbles stacking on his head (screen space)
    for i, (txt, t0) in enumerate(LIES):
        if T < t0:
            continue
        land = 700 - i * 86
        k = ease_out(seg(T, t0, t0 + 0.18))
        y = lerp(-80, land, k) + 6 * math.sin(T * 6 + i)
        x = 540 + (i % 2 * 2 - 1) * 40
        rot = (i % 2 * 2 - 1) * 4
        c.save()
        c.translate(x, y)
        c.rotate(rot)
        rrect(c, -250, -40, 500, 80, 22, "#ffffff", 6)
        circle(c, -210, 0, 22, "#3ec46d", 4)
        text(c, txt, 15, 14, 36, "#2b2d3a", ow=0, shadow=False)
        c.restore()


# ---- 3. "qu'il a fini par oublier sa propre vie" ------------------------------------
def id_card(c, k_stamp, T):
    rrect(c, -170, -105, 340, 210, 18, "#eaf3ff", 6)
    rect(c, -170, -105, 340, 44, "#4d8cff", 0)
    text(c, "CARTE D'IDENTITÉ", 0, -73, 26, "#ffffff", ow=0, shadow=False)
    rrect(c, -150, -45, 100, 120, 10, "#d6dbe4", 4)
    text(c, "?", -100, 45, 80, "#8a8f9c", ow=0, shadow=False)
    for i, lab in enumerate(["NOM : ???", "ÂGE : ???", "VIE : ???"]):
        text(c, lab, 60, -15 + i * 42, 30, "#2b2d3a", ow=0, shadow=False)
    if k_stamp > 0:
        c.save()
        c.rotate(-12)
        sc = lerp(2.2, 1, ease_out(k_stamp))
        c.scale(sc, sc)
        text(c, "INCONNU", 0, 20, 70, "#e3262b", ow=6, a=clamp(k_stamp * 3))
        c.restore()


def s_forget(c, t, T):
    z = keys(t, [(0, 1.95), (1.9, 2.05), (2.2, 1.55)])
    c.save()
    Cam(540, 820 - (2.05 - z) * 40, z).apply(c)
    S.street(c, T)
    if T < 5.0:
        p = A.scratch_head(T, 0, eyes="wide" if T > 3.75 else "open")
        p.look = (0.5 * math.sin(T * 2), -0.6)
        if T > 4.5:
            p.eyes = "dots"
            p.mouth = "o"
    else:
        p = A.shrug(T, 0, k=smooth(seg(T, 5.0, 5.2)), mouth="wavy", brows="worried")
        p.eyes = "dots"
    draw(c, KEV, p, 540, 1560, 0.95)
    c.restore()
    hx, hy = 540, (1560 - 845 * 0.95 - (820 - (2.05 - z) * 40)) * z + 960
    for i, (t0, dx, rot) in enumerate([(3.05, -260, -15), (3.35, 270, 12), (3.62, -230, 8)]):
        k = pop(T, t0)
        P.symbol(c, "?", hx + dx + 8 * math.sin(T * 5 + i), hy - 220 + i * 30, 150, "#ffd23f", k, rot)
    # thought cloud with his own ID card
    k = pop(T, 3.80, 0.3)
    P.thought(c, 560, 360, 520, 380, k, tail_to=(560, hy - 150),
              draw=lambda cc: id_card(cc, seg(T, 4.50, 4.68), T))


# ---- 4. "Lundi matin" -----------------------------------------------------------------
def alarm_clock(c, x, y, s, t, ring=True):
    sh = math.sin(t * 60) * 8 if ring else 0
    c.save()
    c.translate(x + sh, y)
    c.rotate(sh * 0.8)
    c.scale(s, s)
    for sg in (-1, 1):
        circle(c, sg * 70, -95, 34, "#e3413b")
    line(c, [(-60, 90), (-80, 120)], INK, 10)
    line(c, [(60, 90), (80, 120)], INK, 10)
    circle(c, 0, 0, 110, "#e3413b")
    circle(c, 0, 0, 88, "#ffffff")
    line(c, [(0, 0), (0, -60)], INK, 8)
    line(c, [(0, 0), (40, 10)], INK, 8)
    c.restore()
    if ring:
        for i in range(3):
            a = (t * 3 + i / 3) % 1
            c.drawArc(skia.Rect(x - 130 - 60 * a, y - 130 - 60 * a, x + 130 + 60 * a, y + 130 + 60 * a), -60, 40, False,
                      strokep(INK, 8, 1 - a))
            c.drawArc(skia.Rect(x - 130 - 60 * a, y - 130 - 60 * a, x + 130 + 60 * a, y + 130 + 60 * a), -160, 40, False,
                      strokep(INK, 8, 1 - a))


def s_monday(c, t, T):
    S.sunburst(c, T, "#7cc3f5", "#a8d8fa")
    y = lerp(-500, 820, back(seg(t, 0, 0.3)))
    P.calendar(c, 540, y, "LUNDI", "MATIN", s=1.15, rot=-4 + 3 * math.sin(T * 3))
    k = pop(t, 0.18)
    if k:
        alarm_clock(c, 860, 1180, 0.9 * k, T)


# ---- 5. "son pote lui demande pourquoi il était absent hier" --------------------------
def s_ask(c, t, T):
    cam_keys(t, [(0, (540, 1020, 1.12)), (2.4, (540, 1000, 1.25))]).apply(c)
    S.lycee(c, T)
    turn = smooth(seg(t, 0.5, 0.8))
    pk = A.hold_phone(T, 0, eyes="half")
    if t > 0.5:
        pk = A.base(T, 0, eyes="half", mouth="flat", brows="neutral")
        pk.turn, pk.look = -0.5 * turn, (-0.8 * turn, 0)
    draw(c, KEV, pk, 760, 1560, 0.92)
    if t < 0.6:
        x = lerp(-150, 320, ease_out(t / 0.6))
        p = A.walk(t, 1.3, dir=1, speed=1.4)
    else:
        x = 320
        p = A.shrug(T, 1.3, k=0.6 + 0.4 * math.sin(T * 3) ** 2, mouth="flat", brows="up")
        A.set_talk(p, speak(T), T)
        p.turn, p.look = 0.5, (0.8, 0)
    draw(c, YAN, p, x, 1570, 0.9)
    c.restore() if False else None


def s_ask_ov(c, t, T):
    k = pop(T, 7.15, 0.3)
    P.bubble(c, 330, 420, 540, 170, "", 54, k, tail=(-0.2, 1), lines=["T'ÉTAIS OÙ", "HIER ?"])


# ---- 6. "Il répond tranquillement" ------------------------------------------------------
def s_calm(c, t, T):
    c.save()
    cam_keys(t, [(0, (600, 900, 1.7)), (1.2, (590, 880, 1.85))]).apply(c)
    S.lycee(c, T)
    p = A.hand_on_chest(T, 0)
    p.turn, p.look = -0.4, (-0.6, 0)
    p.mouth = "smile"
    p.brows = "up"
    draw(c, KEV, p, 640, 1560, 0.92)
    c.restore()
    if t > 0.5:
        P.sparkle(c, 600, 900, 40 * pop(t, 0.5), "#ffffff", rot=T * 200)
    # over-the-shoulder: Yanis's back in the foreground
    P.back_head(c, 120, 1700, 1.6, hair="#1d1a1a", skin="#d9a27a", top="#2fb39a", quiff=False)


# ---- 7. "J'étais à l'hôpital" (Kevin's version) -----------------------------------------
def s_hospital(c, t, T):
    c.save()
    cam_keys(t, [(0, (540, 1000, 1.0)), (1.0, (540, 960, 1.15))]).apply(c)
    S.hospital(c, T)
    S.bed_back(c, 540, 1300, 800)
    p = A.thumbs_up(T, 0, mouth="grin")
    p.fx = {"bandage", "sparkle"}
    p.legs_visible = False
    p.eyes = "half"
    A.set_talk(p, speak(T), T)
    draw(c, KEV, p, 540, 1520, 0.9)
    S.bed_front(c, 540, 1300, 800, col="#9ad0f5", t=T, top=1080)
    c.restore()
    S.thought_frame(c, T, "VERSION DE KEVIN")


# ---- 8. "parce que j'ai sauvé une vieille dame d'un accident" -----------------------------
def road(c):
    rect(c, -700, 1420, 2500, 330, "#55596a", OW)
    for x in range(-700, 1800, 200):
        rect(c, x, 1575, 110, 18, "#ffffff")
    for i in range(6):
        rect(c, 300 + i * 70, 1430, 44, 310, "#e6e6e6", 0)


def s_rescue(c, t, T):
    shake = 1.0 if 12.45 < T < 12.85 else 0
    c.save()
    Cam(540, 1000, 1.0, shake=shake, t=T).apply(c)
    S.street(c, T, shop="BOULANGERIE")
    road(c)
    # timeline (global): mamie crosses 11.1-11.9, car 11.9 -> 13.0, Kevin dives 12.0-12.45
    if T < 12.05:
        mx = lerp(250, 470, seg(T, 11.1, 12.05))
        pm = A.walk(T * 0.6, 2.1, dir=1, swing=12)
        pm.hand["r"] = (120, -480)
        pm.hold["r"] = "cane"
        pm.hold_kw["r"] = {"length": 470}
        my = 1640
        if T > 11.75:
            pm = A.shocked(T, 2.1, t0=11.75)
    else:
        k = ease_out(seg(T, 12.05, 12.45))
        mx = lerp(470, 180, k)
        my = lerp(1640, 1400, k) - 140 * math.sin(k * math.pi)
        pm = A.base(T, 2.1, eyes="wide", mouth="o", brows="up")
        if T > 12.75:
            pm = A.base(T, 2.1, eyes="happy", mouth="smile")
            pm.fx = {"blush"}
    # car
    cx = lerp(1700, -900, seg(T, 11.9, 13.0))
    if T < 12.05:
        draw(c, MAM, pm, mx, my, 0.78)
        if T > 11.75:
            kx = lerp(-150, 340, seg(T, 11.75, 12.05))
            pk = A.run(T, 0, dir=1)
            pk.eyes, pk.brows, pk.mouth = "angry", "angry", "open"
            draw(c, KEV, pk, kx, 1640, 0.86)
    else:
        draw(c, MAM, pm, mx, my, 0.78)
        if T < 12.45:
            pk = A.run(T, 0, dir=-1)
            pk.hand["l"] = (-230, SH_Y + 40)
            pk.hand["r"] = (-200, SH_Y + 90)
            pk.hint["r"] = (0, 1)
            pk.eyes, pk.brows, pk.mouth = "angry", "angry", "open"
            pk.lean = -18
            draw(c, KEV, pk, mx + 250, my + 30, 0.86)
        else:
            pk = A.arms_up(T, 0, eyes="half", mouth="grin", brows="up")
            pk.fx = {"sparkle"}
            draw(c, KEV, pk, 330, 1420, 0.86)
    P.car(c, cx, 1690, 1.15, T)
    c.restore()
    if 11.9 < T < 13.0:
        S.speed_lines(c, T, a=0.35 * (1 - abs(T - 12.5) / 0.6))
    if T > 12.6:
        for i in range(3):
            P.sparkle(c, 250 + i * 140, 520 + 40 * math.sin(T * 4 + i), 40 * pop(T, 12.6 + i * 0.08), "#fff3b0", rot=T * 180)
        P.heart(c, 160, 700 - 60 * (T - 12.75), 30 * pop(T, 12.8), a=clamp(1 - (T - 13.0) * 2))
    S.thought_frame(c, T, "VERSION DE KEVIN")


# ---- 9. "En réalité, il était dans son lit" -----------------------------------------------
def tv_glow(c, T, a=0.22):
    f = 0.5 + 0.5 * math.sin(T * 7) * math.sin(T * 2.3)
    c.drawRect(skia.Rect(0, 0, W, H), skia.Paint(Color=C("#5fa8ff", a * (0.6 + 0.4 * f))))


def s_reality(c, t, T):
    c.save()
    cam_keys(t, [(0, (560, 1040, 1.15)), (1.4, (560, 980, 1.35))]).apply(c)
    S.bedroom(c, T)
    S.bed_back(c, 540, 1350, 860)
    p = A.base(T, 0, eyes="half", mouth="smile", look=(0.9, -0.2))
    p.turn = 0.4
    p.legs_visible = False
    p.hand["r"] = (40 + 20 * math.sin(T * 9), -520)
    p.hint["r"] = (1, 0.4)
    draw(c, KEV, p, 560, 1600, 0.9)
    S.bed_front(c, 540, 1350, 860, t=T, top=1190)
    c.restore()
    tv_glow(c, T)
    stamp(c, "LA RÉALITÉ", T, 13.36, y=300, size=130)


# ---- 10. "à regarder Netflix" (back view, over the shoulder) ---------------------------------
def stream_screen(c, w, h, t):
    rect(c, 0, 0, w, h, "#141414")
    text(c, "STREAMING", 30, 64, 52, "#e50914", ow=0, shadow=False, align="l")
    for i in range(4):
        rrect(c, 30 + i * 180, 110, 160, 220, 10, ["#7b3fe4", "#ff7a1a", "#2fb39a", "#e3413b"][i], 0)
        text(c, ["EP.1", "EP.2", "EP.3", "EP.4"][i], 110 + i * 180, 240, 34, "#ffffff", ow=4, shadow=False)
    rect(c, 30, 360, w - 60, 12, "#444444")
    rect(c, 30, 360, (w - 60) * (0.3 + 0.05 * t), 12, "#e50914")
    text(c, "ÉPISODE SUIVANT DANS 3 S", w / 2, 430, 30, "#ffffff", ow=0, shadow=False, ui=True)


def s_netflix(c, t, T):
    c.save()
    cam_keys(t, [(0, (540, 900, 1.0)), (1.0, (540, 860, 1.12))]).apply(c)
    S.bedroom(c, T)
    P.tv(c, 540, 700, 840, 520, screen=stream_screen, t=t, stand=False)
    c.restore()
    tv_glow(c, T, 0.12)
    sh = math.sin(T * 30) * 8 if T > 15.0 else 0
    P.back_head(c, 540 + sh, 1700 + abs(sh), 1.7)
    for i, t0 in enumerate((15.05, 15.3)):
        P.symbol(c, "HAHA", 760 + i * 60, 1290 - i * 110, 90, "#ffd23f", pop(T, t0), 10 - i * 18)


# ---- 11. "avec un paquet de chips" ----------------------------------------------------------
def s_chips(c, t, T):
    z = 1.45 if T < 16.4 else lerp(1.45, 1.85, ease_out(seg(T, 16.4, 16.55)))
    c.save()
    Cam(470 if T < 16.4 else 420, 880, z).apply(c)
    S.bedroom(c, T)
    S.bed_back(c, 540, 1350, 860)
    p = A.eat(T, 0)
    p.legs_visible = False
    p.eyes = "half"
    draw(c, KEV, p, 560, 1600, 0.9)
    S.bed_front(c, 540, 1350, 860, t=T, top=1190)
    c.restore()
    tv_glow(c, T, 0.18)
    crumbs(c, T, 520, 900, 15.95)
    crumbs(c, T, 520, 900, 16.45, 16)
    P.symbol(c, "CRUNCH !", 600, 420, 120, "#ffd23f", pop(T, 16.44), -8)


# ---- 12. "Mardi" ------------------------------------------------------------------------------
def s_tuesday(c, t, T):
    S.sunburst(c, T, "#8fd694", "#b5e8b8")
    P.calendar(c, 540, lerp(-500, 820, back(seg(t, 0, 0.25))), "MARDI", s=1.15, rot=3 * math.sin(T * 3),
               prev="LUNDI", flip=ease_in(seg(T, 17.1, 17.45)), col="#2e9d3a")


# ---- 13. "il arrive au lycée avec des lunettes de soleil" --------------------------------------
def s_arrive(c, t, T):
    if T < 18.72:
        cam = cam_keys(t, [(0, (540, 1000, 1.05)), (0.85, (560, 990, 1.12))])
    else:
        k = ease_out(seg(T, 18.72, 18.88))
        cam = Cam(lerp(560, 620, k), lerp(990, 800, k), lerp(1.12, 2.1, k))
    c.save()
    cam.apply(c)
    S.lycee(c, T)
    for ch, x, sd in ((INES, 150, 3.4), (TOM, 330, 4.7)):
        p = A.base(T, sd, look=(0.9, 0), mouth="o" if T > 18.4 else "flat", eyes="wide" if T > 18.4 else "open")
        p.turn = 0.4
        draw(c, ch, p, x, 1400, 0.62)
    if T < 18.6:
        x = lerp(1250, 640, seg(T, 17.85, 18.6))
        p = A.walk(T, 0, dir=-1, speed=0.9, swing=20)
        p.lean = -2 + 4 * math.sin(T * 6)
        p.mouth = "smirk"
    else:
        x = 640
        p = A.hips(T, 0, mouth="smirk")
    p.fx = {"shades"}
    draw(c, KEV, p, x, 1560, 0.92)
    c.restore()
    if T > 18.8:
        P.sparkle(c, 640, 720, 70 * pop(T, 18.82), "#ffffff", rot=T * 300)
        P.sparkle(c, 420, 760, 40 * pop(T, 18.9), "#ffffff", rot=-T * 300)


# ---- 14. "et annonce" ---------------------------------------------------------------------------
def s_announce(c, t, T):
    c.save()
    cam_keys(t, [(0, (560, 820, 2.0)), (0.85, (560, 840, 1.8))]).apply(c)
    S.lycee(c, T)
    p = A.shades_off(T, 0, k=smooth(seg(T, 19.55, 19.95)))
    p.brows = "up"
    p.mouth = "smirk" if T < 20.1 else "grin"
    p.eyes = "half"
    draw(c, KEV, p, 560, 1560, 0.92)
    c.restore()


# ---- 15. "Les gars, j'ai passé la nuit à Dubaï !" ------------------------------------------------
def s_dubai(c, t, T):
    c.save()
    cam_keys(t, [(0, (540, 1010, 1.15)), (2.4, (540, 980, 1.25))]).apply(c)
    S.lycee(c, T)
    r = ease_out(seg(T, 21.55, 21.95)) * 1800
    if r > 0:
        c.save()
        clip = skia.Path()
        clip.addCircle(540, 800, r)
        c.clipPath(clip, doAntiAlias=True)
        S.dubai(c, T)
        c.restore()
        c.drawCircle(540, 800, r, strokep("#ffffff", 14))
    react = T > 21.95
    for ch, x, sd, fl in ((INES, 140, 3.4, 1), (TOM, 940, 4.7, -1)):
        p = A.shocked(T, sd, t0=21.95) if react else A.base(T, sd, look=(0.8 * fl, 0))
        if not react:
            p.turn = 0.4 * fl
        draw(c, ch, p, x, 1450, 0.66)
    p = A.open_arms(T, 0, mouth="grin", eyes="half", brows="up")
    A.set_talk(p, speak(T), T)
    p.hold["r"] = "sunglasses"
    draw(c, KEV, p, 540, 1580, 0.92)
    c.restore()
    if T > 21.95:
        for i in range(4):
            P.sparkle(c, 150 + i * 260, 330 + 60 * (i % 2), 50 * pop(T, 21.95 + i * 0.06), "#ffd23f", rot=T * 200)


# ---- 16. "Son billet d'avion ?" -----------------------------------------------------------------
def ticket_screen(c, w, h, t):
    rect(c, 0, 0, w, h, "#ffffff")
    rect(c, 0, 0, w, h * 0.14, "#4d8cff")
    text(c, "MON BILLET", w / 2, h * 0.1, w * 0.12, "#ffffff", ow=0, shadow=False)
    text(c, "PARIS", w / 2, h * 0.32, w * 0.16, "#2b2d3a", ow=0, shadow=False)
    text(c, "→", w / 2, h * 0.45, w * 0.16, "#4d8cff", ow=0, shadow=False, ui=True)
    text(c, "DUBAÏ", w / 2, h * 0.6, w * 0.16, "#2b2d3a", ow=0, shadow=False)
    for i in range(9):
        rect(c, w * 0.15 + i * w * 0.075, h * 0.72, w * (0.02 + 0.03 * (i % 3 == 0)), h * 0.16, "#2b2d3a")


def s_ticket(c, t, T):
    c.save()
    cam_keys(t, [(0, (600, 960, 1.15)), (0.95, (600, 800, 1.5))]).apply(c)
    S.lycee(c, T)
    p = A.hold_phone(T, 0, up=smooth(seg(t, 0, 0.3)), look=False, mouth="smirk", eyes="half")
    p.hold_kw["r"] = {"screen": ticket_screen, "rot": 0}
    p.look = (0.7, 0)
    draw(c, KEV, p, 400, 1560, 0.92)
    py = A.base(T, 1.3, eyes="squint", brows="skeptic", mouth="flat", look=(-0.9, -0.2))
    py.turn = -0.5
    py.lean = -8
    py.hand["l"] = (-230, SH_Y - 40)
    py.hint["l"] = (-1, 0.6)
    py.hold["l"] = "magnifier"
    py.hold_kw["l"] = {"rot": -50, "s": 0.8}
    draw(c, YAN, py, lerp(1300, 1000, ease_out(seg(t, 0.1, 0.45))), 1580, 0.9)
    c.restore()


# ---- 17. "Une photo trouvée sur Google." ----------------------------------------------------------
def search_screen(T):
    def f(c, w, h, t):
        rect(c, 0, 0, w, h, "#ffffff")
        q = "billet avion dubai"
        n = int(clamp((T - 23.85) / 0.4) * len(q))
        rrect(c, w * 0.06, h * 0.05, w * 0.88, h * 0.07, h * 0.035, "#f1f3f4", 3)
        text(c, q[:n] + ("|" if int(T * 4) % 2 else ""), w * 0.12, h * 0.1, w * 0.06, "#2b2d3a", ow=0,
             shadow=False, align="l", ui=True)
        text(c, "IMAGES", w * 0.2, h * 0.17, w * 0.05, "#4d8cff", ow=0, shadow=False, ui=True)
        line(c, [(w * 0.1, h * 0.18), (w * 0.3, h * 0.18)], "#4d8cff", 4)
        cols = ["#ffd27a", "#9fd3ff", "#b5e8b8", "#ffb3c1", "#d6c4ff", "#ffe066"]
        for i in range(6):
            x = w * 0.06 + (i % 2) * w * 0.46
            y = h * 0.22 + (i // 2) * h * 0.25
            rrect(c, x, y, w * 0.42, h * 0.22, 8, cols[i], 3)
            if i == 2:
                rrect(c, x + w * 0.05, y + h * 0.05, w * 0.32, h * 0.12, 6, "#ffffff", 3)
                text(c, "BILLET", x + w * 0.21, y + h * 0.13, w * 0.06, "#2b2d3a", ow=0, shadow=False)
                if T > 24.25:
                    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(x - 6, y - 6, x + w * 0.42 + 6, y + h * 0.22 + 6), 10, 10),
                                strokep("#e3262b", 8))
            else:
                circle(c, x + w * 0.21, y + h * 0.11, w * 0.06, "#ffffff", 3)
    return f


def s_google(c, t, T):
    S.sunburst(c, T, "#b8c4d6", "#cfd8e6")
    k = back(seg(t, 0, 0.25))
    P.phone(c, 470, 880, w=560 * k + 1, h=1060 * k + 1, screen=search_screen(T), t=T)
    if T > 24.2:
        k2 = ease_out(seg(T, 24.2, 24.4))
        hx, hy = lerp(800, 420, k2), lerp(1300, 900, k2)
        circle(c, hx, hy, 40, "#ffffff", 6)
    p = A.base(T, 0, mouth="wavy", eyes="half", brows="worried", look=(-0.8, -0.3))
    p.fx = {"sweat"}
    draw(c, KEV, p, 900, 1660, 0.55)
    stamp(c, "COPIÉ-COLLÉ", T, 24.66, x=470, y=1490, size=96, rot=-10)


# ---- 18. "Mercredi, il affirme" --------------------------------------------------------------------
def students_row(c, T, react=False, t0=0):
    for ch, x, sd in ((INES, 180, 3.4), (TOM, 420, 4.7), (LEA, 660, 5.9), (YAN, 900, 1.3)):
        if react and ch is not YAN:
            p = A.shocked(T, sd, t0=t0 + sd * 0.02)
        else:
            p = A.base(T, sd, look=(0, 0.2), mouth="flat")
            if ch is YAN:
                p = A.cross_arms(T, sd, brows="skeptic", eyes="half", mouth="flat", look=(-0.6, 0.2))
        p.legs_visible = False
        draw(c, ch, p, x, 1380, 0.62)
    S.desk_row(c, 1150, -100, 1180)


def s_wednesday(c, t, T):
    c.save()
    cam_keys(t, [(0, (540, 960, 1.0)), (1.3, (540, 1000, 1.12))]).apply(c)
    S.classroom(c, T, board="MERCREDI")
    students_row(c, T)
    p = A.point_self(T, 0, mouth="grin", eyes="half", brows="up")
    A.set_talk(p, speak(T), T)
    draw(c, KEV, p, 540, 1640, 0.95)
    c.restore()


# ---- 19. "qu'il connaît personnellement Mbappé" ----------------------------------------------------
def contact_screen(T):
    def f(c, w, h, t):
        rect(c, 0, 0, w, h, "#ffffff")
        rect(c, 0, 0, w, h * 0.14, "#3ec46d")
        text(c, "CONTACTS", w / 2, h * 0.1, w * 0.12, "#ffffff", ow=0, shadow=False)
        circle(c, w / 2, h * 0.33, w * 0.2, "#2f5fa7", 4)
        text(c, "⚽", w / 2, h * 0.37, w * 0.2, "#ffffff", ow=0, shadow=False, ui=True)
        text(c, "KYLIAN", w / 2, h * 0.6, w * 0.15, "#2b2d3a", ow=0, shadow=False)
        text(c, "MEILLEUR POTE", w / 2, h * 0.7, w * 0.08, "#3ec46d", ow=0, shadow=False)
        rrect(c, w * 0.2, h * 0.78, w * 0.6, h * 0.1, h * 0.05, "#3ec46d", 3)
        text(c, "APPELER", w / 2, h * 0.85, w * 0.08, "#ffffff", ow=0, shadow=False)
    return f


def s_mbappe(c, t, T):
    if T < 27.55:
        cam = cam_keys(t, [(0, (560, 980, 1.2)), (0.8, (600, 900, 1.35))])
    else:
        k = ease_out(seg(T, 27.55, 27.72))
        cam = Cam(lerp(600, 710, k), lerp(900, 700, k), lerp(1.35, 2.0, k))
    c.save()
    cam.apply(c)
    S.classroom(c, T, board="MERCREDI")
    students_row(c, T, react=True, t0=27.7)
    p = A.hold_phone(T, 0, up=smooth(seg(t, 0, 0.3)), look=False, mouth="grin", eyes="half", brows="up")
    p.hold_kw["r"] = {"screen": contact_screen(T), "rot": 0}
    A.set_talk(p, speak(T), T)
    draw(c, KEV, p, 560, 1640, 0.95)
    c.restore()
    if T > 27.7:
        P.sparkle(c, 820, 380, 60 * pop(T, 27.7), "#ffd23f", rot=T * 200)


# ---- 20. "et qu'ils jouent parfois ensemble" (Kevin's version, back view) ----------------------------
def football_screen(T, goal_t=None):
    def f(c, w, h, t):
        rect(c, 0, 0, w, h, "#3fae4f")
        for i in range(6):
            rect(c, i * w / 6, 0, w / 12, h, "#48bb59")
        line(c, [(w / 2, 0), (w / 2, h)], "#ffffff", 5)
        c.drawCircle(w / 2, h / 2, h * 0.18, strokep("#ffffff", 5))
        bx = w / 2 + math.sin(t * 2.3) * w * 0.35
        by = h / 2 + math.sin(t * 3.1) * h * 0.3
        for i in range(4):
            circle(c, w * (0.2 + i * 0.2) + 30 * math.sin(t * 3 + i), h * (0.3 + 0.4 * (i % 2)), 14,
                   "#e3262b" if i % 2 else "#2f5fa7", 3)
        circle(c, bx, by, 12, "#ffffff", 3)
        if goal_t is not None and T > goal_t:
            text(c, "BUT !", w / 2, h * 0.62, h * 0.4, "#ffd23f", ow=14, scale=pop(T, goal_t, 0.3))
    return f


def s_play_back(c, t, T):
    c.save()
    cam_keys(t, [(0, (540, 960, 1.0)), (1.3, (540, 900, 1.12))]).apply(c)
    S.game_room(c, T, screen=football_screen(T))
    S.couch_back(c, 540, 1750, 900)
    b1 = abs(math.sin(T * 7)) * 14
    b2 = abs(math.sin(T * 7 + 1.5)) * 14
    P.back_head(c, 330, 1500 - b1, 1.1)
    P.back_head(c, 760, 1500 - b2, 1.1, hair="#1d1a1a", skin="#8d5a3b", top="#2f5fa7", quiff=False)
    text(c, "10", 760, 1720, 110, "#ffffff", ow=10, shadow=False)
    c.restore()
    S.thought_frame(c, T, "VERSION DE KEVIN")


# ---- 21. "sur PlayStation" (front view, button mashing) -----------------------------------------------
def s_play_front(c, t, T):
    c.save()
    cam_keys(t, [(0, (540, 980, 1.25)), (1.2, (540, 960, 1.4))]).apply(c)
    S.game_room(c, T)
    S.couch_back(c, 540, 1750, 900)
    p = A.controller_play(T, 0, mouth="laugh" if T > 29.6 else "grin", eyes="happy" if T > 29.6 else "open")
    p.legs_visible = False
    p.look = (0, -0.4)
    draw(c, KEV, p, 540, 1700, 0.95)
    S.couch_front(c, 540, 1750, 900)
    c.restore()
    tv_glow(c, T, 0.1)
    P.symbol(c, "BUT !", 540, 560, 170, "#ffd23f", pop(T, 29.6, 0.3), -6)
    S.thought_frame(c, T, "VERSION DE KEVIN")


# ---- 22. "Jeudi, il raconte" ----------------------------------------------------------------------------
def s_thursday(c, t, T):
    c.save()
    cam_keys(t, [(0, (540, 960, 1.0)), (1.35, (560, 980, 1.15))]).apply(c)
    S.classroom(c, T, board="JEUDI")
    S.desk_row(c, 1150, -100, 1180)
    py = A.cross_arms(T, 1.3, brows="skeptic", eyes="half", mouth="flat", look=(0.7, 0))
    py.turn = 0.4
    draw(c, YAN, py, 240, 1600, 0.88)
    p = A.talk(T, 0, amt=speak(T), energy=1.2, mouth="grin")
    p.eyes, p.brows = "half", "up"
    p.turn, p.look = -0.3, (-0.4, 0)
    if T > 31.8:
        p = A.no_finger(T, 0)
        A.set_talk(p, speak(T), T)
    draw(c, KEV, p, 690, 1620, 0.92)
    c.restore()


# ---- 23. "qu'il a refusé un travail à 8 000 euros par mois" ------------------------------------------------
def s_job(c, t, T):
    S.sunburst(c, T, "#8fd694", "#b5e8b8")
    if T > 32.9:
        money_rain(c, T - 32.9)
    k = back(seg(T, 31.82, 32.05))
    rip = ease_out(seg(T, 33.4, 33.75))
    if k > 0:
        c.save()
        c.translate(480, 760)
        c.scale(k, k)
        P.contract(c, 0, 0, w=440, rot=-4 + 2 * math.sin(T * 3), rip=rip)
        c.restore()
    if T > 32.9 and rip < 0.5:
        text(c, "8 000 € / MOIS", 480, 330, 100, "#ffffff", ow=16, scale=pop(T, 32.9))
    p = A.no_finger(T, 0) if T < 33.3 else A.laugh(T, 0)
    p.fx = {"shades"} if T > 33.4 else set()
    draw(c, KEV, p, 860, 1720, 0.62)
    if 33.4 < T < 33.6:
        S.speed_lines(c, T, 0.5, 480, 760)
    S.thought_frame(c, T, "VERSION DE KEVIN")


# ---- 24. "parce qu'il préfère profiter de la vie" -----------------------------------------------------------
def s_beach(c, t, T):
    c.save()
    cam_keys(t, [(0, (540, 1000, 1.05)), (2.0, (540, 960, 1.2))]).apply(c)
    S.beach(c, T)
    p = A.base(T, 0, mouth="grin", brows="up")
    sw = math.sin(T * 5)
    p.lean = 6 * sw
    p.bob += -abs(sw) * 14
    p.fx = {"shades"}
    sip = 34.65 < T < 35.2
    p.hand["r"] = (60 if sip else 200, HEAD_Y + 140 if sip else SH_Y - 30 + 20 * sw)
    p.hint["r"] = (1, 0.6)
    p.hold["r"] = "cocktail"
    p.front = {"r"} if sip else set()
    p.arm["l"] = [-120 - 20 * sw, -170 - 20 * sw]
    p.leg["l"] = [-6 + 10 * sw, -6]
    p.leg["r"] = [6 + 10 * sw, 6]
    if sip:
        p.mouth = "o"
    draw(c, KEV, p, 560, 1620, 0.9)
    c.restore()
    S.thought_frame(c, T, "VERSION DE KEVIN")


# ---- 25. "Son compte bancaire affiche moins 14 euros." -----------------------------------------------------
def bank_screen(T):
    def f(c, w, h, t):
        rect(c, 0, 0, w, h, "#f4f6fa")
        rect(c, 0, 0, w, h * 0.16, "#2f5fa7")
        text(c, "MA BANQUE", w / 2, h * 0.11, w * 0.11, "#ffffff", ow=0, shadow=False)
        text(c, "SOLDE", w / 2, h * 0.3, w * 0.09, "#8a8f9c", ow=0, shadow=False)
        k = clamp((T - 36.3) / 0.95)
        val = 8000 * (1 - k) ** 2 - 14 * k
        neg = val < 0
        s = f"{'-' if neg else ''}{abs(val):,.0f} €".replace(",", " ")
        if T > 37.25:
            s = "-14,00 €"
        sh = math.sin(T * 50) * 8 if T > 37.25 else 0
        text(c, s, w / 2 + sh, h * 0.45, w * 0.19, "#e3262b" if neg else "#2e9d3a", ow=0, shadow=False)
        for i in range(4):
            y = h * 0.56 + i * h * 0.1
            rrect(c, w * 0.06, y, w * 0.88, h * 0.08, 10, "#ffffff", 3)
            text(c, ["CHIPS", "STREAMING", "CHIPS", "CHIPS"][i], w * 0.1, y + h * 0.055, w * 0.06, "#2b2d3a", ow=0,
                 shadow=False, align="l")
            text(c, ["-2,50", "-13,99", "-2,50", "-2,50"][i], w * 0.9, y + h * 0.055, w * 0.06, "#e3262b", ow=0,
                 shadow=False, align="r")
    return f


def s_bank(c, t, T):
    S.sunburst(c, T, "#9aa3b0", "#b3bac5", speed=2)
    z = 1.0 if T < 37.25 else lerp(1.0, 1.25, ease_out(seg(T, 37.25, 37.4)))
    c.save()
    c.translate(470, 700)
    c.scale(z, z)
    c.translate(-470, -700)
    k = back(seg(t, 0, 0.25))
    P.phone(c, 470, 860, w=540 * k + 1, h=1020 * k + 1, screen=bank_screen(T), t=T)
    c.restore()
    p = A.base(T, 0, mouth="wavy", eyes="dots" if T > 37.4 else "half", brows="worried", look=(-0.8, -0.3))
    p.fx = {"sweat", "pale"}
    if T > 37.4:
        p = A.shocked(T, 0, t0=37.4, eyes="dots", mouth="wavy")
        p.fx = {"sweat", "pale"}
    draw(c, KEV, p, 900, 1680, 0.55)
    if T > 37.5:
        text(c, "cri... cri...", 540, 1360, 60, "#ffffff", ow=8, a=seg(T, 37.5, 37.7), ui=False)


# ---- 26. "Mais vendredi" --------------------------------------------------------------------------------------
def s_friday(c, t, T):
    S.sunburst(c, T, "#1e2340", "#2a3058", speed=3)
    sc = lerp(1.0, 1.15, t / 1.0)
    P.calendar(c, 540, lerp(-500, 850, back(seg(t, 0, 0.3))), "VENDREDI", s=1.15 * sc, prev="JEUDI",
               flip=ease_in(seg(T, 38.3, 38.7)), col="#7a1f25")
    S.vignette(c, "#000000", 0.6)


# ---- 27. "son meilleur ami décide" -------------------------------------------------------------------------------
def s_decide(c, t, T):
    c.save()
    cam_keys(t, [(0, (540, 1000, 1.2)), (1.15, (540, 860, 1.7))]).apply(c)
    S.yanis_room(c, T)
    p = A.base(T, 1.3, eyes="squint", brows="angry", mouth="flat")
    hit = (T * 2.2) % 1
    k = smooth(seg(hit, 0, 0.3)) - smooth(seg(hit, 0.5, 1))
    p.hand["l"] = (-20, SH_Y + 80)
    p.hint["l"] = (-1, 0.6)
    p.hand["r"] = (lerp(140, 10, k), SH_Y + lerp(20, 70, k))
    p.hint["r"] = (1, 0.6)
    draw(c, YAN, p, 540, 1600, 0.92)
    c.restore()
    S.vignette(c, "#000000", 0.55)


# ---- 28. "enfin de vérifier une de ses histoires" -----------------------------------------------------------------
def s_verify(c, t, T):
    c.save()
    cam_keys(t, [(0, (720, 760, 1.25)), (2.1, (740, 760, 1.4))]).apply(c)
    S.yanis_room(c, T)
    # big investigation board
    rrect(c, 380, 260, 680, 840, 12, "#c99a64")
    rect(c, 400, 280, 640, 800, "#e9c99a", 0)
    text(c, "ENQUÊTE : KEVIN", 720, 350, 50, "#e3262b", ow=0, shadow=False)
    cards = [("HÔPITAL ?", 540, 520), ("DUBAÏ ?", 880, 500), ("MBAPPÉ ?", 560, 820), ("8 000 € ?", 890, 830)]
    line(c, [(540, 520), (880, 500), (890, 830), (560, 820), (540, 520)], "#e3262b", 5)
    rrect(c, 650, 560, 140, 170, 8, "#ffffff", 5)
    circle(c, 720, 640, 46, "#ffe3cf", 4)
    poly(c, [(675, 620), (700, 580), (760, 585), (770, 620)], "#5a3418", 4)
    for i, (lab, x, y) in enumerate(cards):
        rrect(c, x - 120, y - 55, 240, 110, 8, "#fff6c9", 5)
        circle(c, x, y - 55, 12, "#e3262b", 3)
        text(c, lab, x, y + 15, 38, "#2b2d3a", ow=0, shadow=False)
    if T > 41.7:
        k = seg(T, 41.7, 42.0)
        c.drawArc(skia.Rect(400, 440, 680, 600), -90, 360 * k, False, strokep("#e3262b", 10))
    # Yanis with magnifier at the left
    p = A.base(T, 1.3, eyes="squint", brows="skeptic", mouth="flat", look=(1, -0.3))
    p.turn = 0.7
    mx = 0.5 + 0.5 * math.sin(T * 2.4)
    tgt = (lerp(330, 560, mx), SH_Y - lerp(40, 160, mx)) if T < 41.6 else (300, SH_Y - 120)
    p.hand["r"] = tgt
    p.hint["r"] = (0, 1)
    p.hold["r"] = "magnifier"
    p.hold_kw["r"] = {"rot": 30, "s": 1.1}
    draw(c, YAN, p, 180, 1500, 1.0)
    c.restore()
    S.vignette(c, "#000000", 0.4)


# ---- 29. "Il appelle la vieille dame" -------------------------------------------------------------------------------
def call_screen(T):
    def f(c, w, h, t):
        rect(c, 0, 0, w, h, "#20242e")
        circle(c, w / 2, h * 0.3, w * 0.22, "#a98bd6", 4)
        text(c, "?", w / 2, h * 0.35, w * 0.25, "#ffffff", ow=0, shadow=False)
        text(c, "LA VIEILLE", w / 2, h * 0.55, w * 0.11, "#ffffff", ow=0, shadow=False)
        text(c, "DAME", w / 2, h * 0.64, w * 0.11, "#ffffff", ow=0, shadow=False)
        called = T > 42.85
        circle(c, w / 2, h * 0.83, w * 0.13 * (1 + 0.1 * math.sin(T * 12) * called), "#3ec46d", 4)
        text(c, "APPEL..." if called else "", w / 2, h * 0.73, w * 0.08, "#3ec46d", ow=0, shadow=False)
    return f


def s_call(c, t, T):
    c.save()
    cam_keys(t, [(0, (540, 800, 1.7)), (1.05, (520, 760, 1.95))]).apply(c)
    S.yanis_room(c, T)
    p = A.tap_phone(T, 1.3, eyes="squint", brows="angry", mouth="flat")
    p.hold_kw["l"] = {"screen": call_screen(T), "rot": 0}
    draw(c, YAN, p, 540, 1600, 0.92)
    c.restore()


# ---- 30. split screen: "que Kevin prétend avoir sauvée" ---------------------------------------------------------------
def ring_waves(c, x, y, T, side=1):
    for i in range(3):
        a = (T * 2.5 + i / 3) % 1
        r = 60 + 90 * a
        c.drawArc(skia.Rect(x - r, y - r, x + r, y + r), -40 if side > 0 else 140, 80, False, strokep("#ffffff", 9, 1 - a))


def s_split(c, t, T):
    # top: Yanis (phone at ear)
    c.save()
    c.clipRect(skia.Rect(0, 0, W, H / 2))
    c.translate(0, -H / 4)
    Cam(540, 960, 1.45).apply(c)
    S.yanis_room(c, T)
    p = A.phone_ear(T, 1.3, eyes="squint", brows="skeptic", mouth="flat", look=(0.5, 0.4))
    draw(c, YAN, p, 540, 1600, 0.92)
    c.restore()
    # bottom: Mamie answers
    c.save()
    c.clipRect(skia.Rect(0, H / 2, W, H))
    c.translate(0, H / 4)
    Cam(540, 960, 1.45).apply(c)
    S.salon_mamie(c, T)
    S.armchair(c, 540, 1560)
    picked = T > 43.75
    if picked:
        p = A.phone_ear(T, 2.1, hand="l", eyes="open", mouth="smile")
        A.set_talk(p, 1.0 if 43.8 < T < 44.3 else 0, T)
    else:
        p = A.base(T, 2.1, eyes="wide", mouth="o", look=(-0.6, -0.2))
        p.bob -= 30 * abs(math.sin(T * 20)) * (T > 43.4)
    draw(c, MAM, p, 540, 1600, 0.92)
    S.armchair_front(c, 540, 1560)
    c.restore()
    if not picked:
        ring_waves(c, 360, 1320, T, -1)
        P.symbol(c, "DRING !", 800, 1180, 80, "#ffd23f", pop(T, 43.45), 8)
    else:
        P.bubble(c, 830, 1150, 300, 120, "ALLÔ ?", 56, pop(T, 43.8), tail=(-0.6, 1))
    rect(c, 0, H / 2 - 8, W, 16, "#ffffff", OW)


# ---- 31. "Elle répond qu'elle n'a jamais eu d'accident" -------------------------------------------------------------------
def no_accident(cc):
    P.car(cc, 0, 70, 0.55, 0)
    line(cc, [(-130, -110), (130, 110)], "#e3262b", 22)
    line(cc, [(130, -110), (-130, 110)], "#e3262b", 22)


def s_never(c, t, T):
    c.save()
    cam_keys(t, [(0, (560, 960, 1.25)), (1.85, (560, 900, 1.4))]).apply(c)
    S.salon_mamie(c, T)
    S.armchair(c, 560, 1560)
    p = A.phone_ear(T, 2.1, hand="l", eyes="half", mouth="smile")
    A.set_talk(p, speak(T), T)
    p.head_tilt = 9 * math.sin(T * 7)          # shaking her head: "non"
    w = math.sin(T * 12)
    p.hand["r"] = (150 + 35 * w, SH_Y - 120)
    p.hint["r"] = (1, 0.6)
    draw(c, MAM, p, 560, 1600, 0.92)
    S.armchair_front(c, 560, 1560)
    c.restore()
    P.thought(c, 800, 420, 420, 320, pop(T, 46.25), draw=no_accident, tail_to=(640, 640))


# ---- 32. "et qu'elle est même la grand-mère de Kevin" -----------------------------------------------------------------------
def family_photo(c, k, T):
    """big frame on the wall: Kevin & Mamie hugging."""
    if k <= 0:
        return
    c.save()
    c.translate(800, 560)
    sc = 0.7 + 0.3 * back(k)
    c.scale(sc, sc)
    c.rotate(-4)
    rrect(c, -190, -230, 380, 440, 14, "#c99a4a")
    rect(c, -160, -200, 320, 380, "#bfe3ff", OW)
    c.save()
    c.clipRect(skia.Rect(-160, -200, 160, 180))
    pk = A.base(T, 0, eyes="happy", mouth="grin")
    pk.arm["r"] = [60, 100]
    KEV.draw(c, Pose(**{**pk.__dict__, "x": -55, "y": 380, "s": 0.46}))
    pm = A.base(T, 2.1, eyes="happy", mouth="grin")
    pm.fx = {"blush"}
    pm.arm["l"] = [-60, -100]
    MAM.draw(c, Pose(**{**pm.__dict__, "x": 70, "y": 380, "s": 0.42}))
    c.restore()
    P.heart(c, 0, -150, 28)
    text(c, "MON KEVIN", 0, 240, 44, "#ffffff", ow=7)
    c.restore()


def s_grandma(c, t, T):
    k = ease_out(seg(T, 47.0, 47.6))
    z = 1.3 if T < 47.7 else lerp(1.3, 1.6, ease_out(seg(T, 47.7, 47.9)))
    c.save()
    Cam(lerp(560, 720, k), lerp(900, 760, k), z).apply(c)
    S.salon_mamie(c, T, photo_k=seg(T, 47.3, 47.6), photo_draw=lambda cc, kk: family_photo(cc, kk, T))
    S.armchair(c, 560, 1560)
    p = A.phone_ear(T, 2.1, hand="l", eyes="half", mouth="smile")
    A.set_talk(p, speak(T), T)
    if T > 47.1:
        p.hand["r"] = (260, SH_Y - 240)
        p.hint["r"] = (1, 0.6)
        p.turn, p.look = 0.5, (0.8, -0.6)
    p.fx = {"blush"}
    draw(c, MAM, p, 560, 1600, 0.92)
    S.armchair_front(c, 560, 1560)
    c.restore()
    if T > 47.75:
        P.heart(c, 860, 260 - (T - 47.75) * 200, 34 * pop(T, 47.75))


# ---- 33. Yanis shocked ----------------------------------------------------------------------------------------------------------
def s_shock(c, t, T):
    k = ease_out(seg(t, 0, 0.12))
    c.save()
    Cam(540, lerp(960, 820, k), lerp(1.3, 1.75, k), shake=1.0 if t < 0.4 else 0.3, t=T).apply(c)
    S.yanis_room(c, T)
    p = A.shocked(T, 1.3, t0=48.22)
    p.hand["r"] = (170, HEAD_Y + 20)
    p.hold["r"] = "phone_ear"
    p.front = {"r"}
    draw(c, YAN, p, 540, 1600, 0.92)
    c.restore()
    P.symbol(c, "!!", 820, 420, 200, "#e3262b", pop(T, 48.25), 10)
    S.speed_lines(c, T, 0.45)


# ---- 34. "Mais le pire arrive maintenant..." ------------------------------------------------------------------------------------
def s_worst(c, t, T):
    S.sunburst(c, T, "#5a0f14", "#7a1f25", speed=-4)
    z = lerp(1.0, 1.3, t / 1.4)
    c.save()
    c.translate(540, 960)
    c.scale(z, z)
    c.translate(-540, -960)
    p = A.phone_ear(T, 1.3, eyes="wide", brows="worried", mouth="wavy", look=(0, -0.1))
    p.fx = {"sweat", "pale"}
    p.bob += math.sin(T * 40) * 2
    draw(c, YAN, p, 540, 2050, 1.45)
    c.restore()
    hb = 0.35 + 0.25 * max(0, math.sin(T * 2 * math.pi * 1.2)) ** 8
    S.vignette(c, "#000000", 0.55 + hb * 0.4)


# ---- 35. "Elle ajoute" ------------------------------------------------------------------------------------------------------------
def s_adds(c, t, T):
    c.save()
    cam_keys(t, [(0, (560, 820, 1.7)), (1.05, (560, 800, 1.85))]).apply(c)
    S.salon_mamie(c, T)
    S.armchair(c, 560, 1560)
    p = A.phone_ear(T, 2.1, hand="l", eyes="open", brows="up", mouth="smile")
    A.set_talk(p, speak(T), T)
    p.hand["r"] = (160, HEAD_Y - 10 + 10 * math.sin(T * 6))
    p.hint["r"] = (1, 0.6)
    draw(c, MAM, p, 560, 1600, 0.92)
    S.armchair_front(c, 560, 1560)
    c.restore()


# ---- 36. "Kevin m'a aussi raconté qu'il était orphelin" (Mamie's memory) --------------------------------------------------------
def s_orphan(c, t, T):
    c.save()
    cam_keys(t, [(0, (540, 1000, 1.05)), (2.0, (560, 960, 1.2))]).apply(c)
    S.salon_mamie(c, T)
    pm = A.base(T, 2.1, mouth="flat", brows="up", look=(-0.8, 0))
    pm.turn = -0.5
    pm.hand["r"] = (-160, SH_Y - 30)          # palm out: "mes 50 € ?"
    pm.hint["r"] = (1, 0.5)
    if T > 52.84:
        pm = A.base(T, 2.1, mouth="o", eyes="wide", brows="sad", look=(-0.8, 0))
        pm.hand["r"] = (-40, SH_Y + 70)
        pm.hint["r"] = (1, 0.5)
    draw(c, MAM, pm, 800, 1560, 0.86)
    if T < 52.6:
        pk = A.talk(T, 0, amt=0.0, mouth="wavy")
        pk.eyes, pk.brows = "half", "worried"
        pk.turn, pk.look = 0.4, (0.8, 0)
        pk.fx = {"sweat"}
    else:
        pk = A.cry(T, 0)
        if T > 53.15:    # peeks through his fingers... fake tears
            pk.eyes = "half"
            pk.mouth = "smirk"
            pk.look = (0.9, 0)
    draw(c, KEV, pk, 320, 1600, 0.9)
    c.restore()
    P.bubble(c, 790, 400, 360, 130, "MES 50 € ?", 56, pop(T, 51.5) * (T < 52.55), tail=(0.3, 1))
    P.bubble(c, 330, 380, 480, 170, "", 50, pop(T, 52.6), tail=(-0.2, 1), lines=["JE SUIS", "ORPHELIN..."])
    S.thought_frame(c, T, "SOUVENIR DE MAMIE", a=1.0)


# ---- 37. "pour éviter de me rembourser" -----------------------------------------------------------------------------------------
def s_escape(c, t, T):
    c.save()
    cam_keys(t, [(0, (560, 960, 1.2)), (1.15, (480, 960, 1.15))]).apply(c)
    S.salon_mamie(c, T)
    pm = A.base(T, 2.1, mouth="o", eyes="wide", brows="sad", look=(-0.9, 0))
    pm.turn = -0.6
    draw(c, MAM, pm, 840, 1560, 0.86)
    x = lerp(520, 40, seg(T, 53.45, 54.55))
    pk = A.sneak(T, 0, dir=-1)
    pk.hand["l"] = (-180, SH_Y - 10)
    pk.hold["l"] = "bill"
    pk.eyes = "half"
    pk.mouth = "smirk"
    pk.look = (0.9, 0)
    pk.fx = set()
    draw(c, KEV, pk, x, 1600, 0.9)
    c.restore()
    S.thought_frame(c, T, "SOUVENIR DE MAMIE")


# ---- 38. "ses 50 euros !" -------------------------------------------------------------------------------------------------------
def s_fifty(c, t, T):
    S.sunburst(c, T, "#8fd694", "#b5e8b8")
    x = lerp(-150, 1250, seg(t, 0, 0.8))
    y = 1050 + 120 * math.sin(t * 7)
    P.bill(c, x, y, s=1.8, rot=10 * math.sin(T * 5), label="50", wings=1, t=T)
    text(c, "50 €", 540, 600, 230, "#ffffff", ow=30, scale=pop(T, 54.6, 0.3), rot=-6)
    for i in range(5):
        P.sparkle(c, 200 + i * 170, 420 + 80 * (i % 2), 40 * pop(T, 54.65 + i * 0.05), "#fff3b0", rot=T * 150)


# ---- 39. "Même sa grand-mère" ----------------------------------------------------------------------------------------------------
def s_caught(c, t, T):
    c.save()
    cam_keys(t, [(0, (540, 1000, 1.1)), (1.45, (560, 980, 1.18))]).apply(c)
    S.lycee(c, T)
    turn = T > 56.15
    if not turn:
        x = lerp(-100, 380, seg(T, 55.3, 56.1))
        pk = A.walk(T, 0, dir=1, speed=1.0, mouth="smile")
        pk.eyes = "happy"
    else:
        x = 380
        pk = A.shocked(T, 0, t0=56.25)
        pk.fx = {"sweat", "pale"}
        pk.turn, pk.look = 0.6, (0.9, 0)
    draw(c, KEV, pk, x, 1600, 0.9)
    if not turn:
        for i in range(3):
            P.symbol(c, "♪", x + 140 + i * 50, 700 - ((T * 120 + i * 50) % 160), 70, "#2b2d3a", 1, 10)
    mx = lerp(1300, 790, ease_out(seg(T, 55.95, 56.3)))
    pm = A.angry(T, 2.1)
    pm.hand["r"] = (160, HEAD_Y - 80)
    pm.hold["r"] = "cane"
    pm.hold_kw["r"] = {"rot": 160 + 15 * math.sin(T * 14), "length": 420}
    pm.front = {"r"}
    pm.turn = -0.5
    draw(c, MAM, pm, mx, 1600, 0.86)
    py = A.cross_arms(T, 1.3, brows="angry", eyes="half", mouth="smirk", look=(-0.8, 0))
    draw(c, YAN, py, lerp(1400, 1000, ease_out(seg(T, 56.1, 56.5))), 1470, 0.7)
    c.restore()
    if turn:
        P.symbol(c, "!", 360, 520, 200, "#e3262b", pop(T, 56.25), -8)


# ---- 40. "est devenue une victime" ----------------------------------------------------------------------------------------------
def s_furious(c, t, T):
    c.save()
    Cam(560, 820, 1.75, shake=0.6, t=T).apply(c)
    S.lycee(c, T)
    pm = A.angry(T, 2.1)
    pm.hand["r"] = (170, HEAD_Y - 120)
    pm.hold["r"] = "cane"
    pm.hold_kw["r"] = {"rot": 160 + 20 * math.sin(T * 16), "length": 420}
    pm.front = {"r"}
    A.set_talk(pm, 0, T)
    draw(c, MAM, pm, 560, 1600, 0.9)
    c.restore()
    stamp(c, "VICTIME !", T, 57.2, y=360, size=130)


# ---- 41. "de ses mensonges !" -> the chase -----------------------------------------------------------------------------------------
def s_chase(c, t, T):
    c.save()
    Cam(540, 1000, 1.0, shake=0.25, t=T).apply(c)
    S.lycee(c, T)
    py = A.facepalm(T, 1.3)
    draw(c, YAN, py, 930, 1460, 0.66)
    kx = lerp(560, -80, seg(T, 57.75, 58.4))
    pk = A.run(T, 0, dir=-1)
    pk.eyes, pk.brows, pk.mouth = "wide", "worried", "o"
    pk.fx = {"sweat", "tears"}
    draw(c, KEV, pk, kx, 1600, 0.88)
    P.dust(c, kx + 120, 1600, ((T - 57.75) * 3) % 1, s=1.0)
    mx = lerp(1150, 520, seg(T, 57.75, 58.4))
    pm = A.run(T * 0.8, 2.1, dir=-1)
    pm.eyes, pm.brows, pm.mouth = "angry", "angry", "teeth"
    pm.fx = {"vein"}
    pm.hand["r"] = (40, HEAD_Y - 120)
    pm.hold["r"] = "cane"
    pm.hold_kw["r"] = {"rot": 150 + 30 * math.sin(T * 18), "length": 400}
    pm.front = {"r"}
    draw(c, MAM, pm, mx, 1600, 0.84)
    c.restore()
    S.speed_lines(c, T, 0.25)


# ================================================================== timeline
def shot(t0, t1, fn, ov=None, **kw):
    def run(c, t, T):
        fn(c, t, T)
        if ov:
            ov(c, t, T)
    d = {"t0": t0, "t1": t1, "fn": run, "name": fn.__name__}
    d.update(kw)
    return d


SHOTS = [
    shot(0.00, 1.30, s_hook),
    shot(1.30, 2.95, s_lies, **{"in": ("flash", 0.08)}),
    shot(2.95, 5.74, s_forget, **{"in": ("flash", 0.1)}),
    shot(5.74, 6.50, s_monday, **{"in": ("whip", 0.18, 1)}),
    shot(6.50, 8.95, s_ask, s_ask_ov, **{"in": ("whip", 0.15, -1)}),
    shot(8.95, 10.15, s_calm),
    shot(10.15, 11.10, s_hospital, **{"in": ("xfade", 0.22)}),
    shot(11.10, 13.30, s_rescue),
    shot(13.30, 14.70, s_reality, **{"in": ("flash", 0.12)}),
    shot(14.70, 15.65, s_netflix),
    shot(15.65, 16.90, s_chips),
    shot(16.90, 17.85, s_tuesday, **{"in": ("whip", 0.18, 1)}),
    shot(17.85, 19.50, s_arrive, **{"in": ("whip", 0.15, -1)}),
    shot(19.50, 20.35, s_announce),
    shot(20.35, 22.80, s_dubai),
    shot(22.80, 23.80, s_ticket),
    shot(23.80, 25.40, s_google, **{"in": ("whip", 0.15, 1)}),
    shot(25.40, 26.70, s_wednesday, **{"in": ("flash", 0.1)}),
    shot(26.70, 27.95, s_mbappe),
    shot(27.95, 29.25, s_play_back, **{"in": ("xfade", 0.2)}),
    shot(29.25, 30.45, s_play_front),
    shot(30.45, 31.80, s_thursday, **{"in": ("flash", 0.1)}),
    shot(31.80, 33.80, s_job, **{"in": ("xfade", 0.15)}),
    shot(33.80, 35.90, s_beach, **{"in": ("whip", 0.15, 1)}),
    shot(35.90, 38.20, s_bank, **{"in": ("flash", 0.08)}),
    shot(38.20, 39.15, s_friday, **{"in": ("flash", 0.1, "#1e2340")}),
    shot(39.15, 40.30, s_decide),
    shot(40.30, 42.40, s_verify),
    shot(42.40, 43.45, s_call),
    shot(43.45, 44.95, s_split, **{"in": ("whip", 0.15, 1)}),
    shot(44.95, 46.80, s_never),
    shot(46.80, 48.20, s_grandma),
    shot(48.20, 48.95, s_shock, **{"in": ("flash", 0.1)}),
    shot(48.95, 50.35, s_worst),
    shot(50.35, 51.40, s_adds),
    shot(51.40, 53.45, s_orphan, **{"in": ("xfade", 0.2)}),
    shot(53.45, 54.55, s_escape),
    shot(54.55, 55.30, s_fifty, **{"in": ("whip", 0.15, 1)}),
    shot(55.30, 56.75, s_caught, **{"in": ("flash", 0.1)}),
    shot(56.75, 57.75, s_furious),
    shot(57.75, DURATION + 1, s_chase),
]

CAPS = CAP.chunks([w for w in WORDS if w["s"] >= 2.95])
HOOK = [w for w in WORDS if w["s"] < 2.95]


def overlay(c, T):
    if T < 2.95:
        CAP.title(c, HOOK, T, 2.95, y=200, size=80, max_chars=15)
    else:
        CAP.draw(c, CAPS, T, y=1505, size=84)


# ================================================================== sound design (low level under the voice)
SFX = [
    {"name": "whoosh", "t": 0.0, "gain": -20}, {"name": "steps", "t": 0.05, "gain": -24},
    {"name": "pop", "t": 0.78, "gain": -16},
    *[{"name": "pop", "t": t0, "gain": -16} for _, t0 in LIES],
    {"name": "pop", "t": 3.05, "gain": -18}, {"name": "pop", "t": 3.35, "gain": -18}, {"name": "pop", "t": 3.62, "gain": -18},
    {"name": "sparkle", "t": 3.8, "gain": -22}, {"name": "boom", "t": 4.5, "gain": -20},
    {"name": "whoosh", "t": 5.7, "gain": -18}, {"name": "alarm", "t": 5.92, "gain": -26, "dur": 0.55},
    {"name": "whoosh", "t": 6.45, "gain": -20}, {"name": "steps", "t": 6.5, "gain": -24},
    {"name": "pop", "t": 7.15, "gain": -16}, {"name": "sparkle", "t": 9.45, "gain": -24},
    {"name": "sparkle", "t": 10.15, "gain": -20}, {"name": "ding", "t": 10.3, "gain": -28},
    {"name": "engine", "t": 11.6, "gain": -18, "dur": 1.5}, {"name": "whoosh", "t": 12.3, "gain": -14},
    {"name": "sparkle", "t": 12.6, "gain": -20},
    {"name": "shutter", "t": 13.3, "gain": -14}, {"name": "boom", "t": 13.36, "gain": -18},
    {"name": "pop", "t": 15.05, "gain": -20}, {"name": "pop", "t": 15.3, "gain": -20},
    {"name": "crack", "t": 16.44, "gain": -24},
    {"name": "whoosh", "t": 16.9, "gain": -18}, {"name": "whoosh", "t": 17.12, "gain": -22},
    {"name": "steps", "t": 17.9, "gain": -24}, {"name": "sparkle", "t": 18.8, "gain": -18},
    {"name": "whoosh", "t": 21.5, "gain": -18}, {"name": "cheer", "t": 21.95, "gain": -28, "dur": 1.0},
    {"name": "pop", "t": 22.85, "gain": -20},
    {"name": "whoosh", "t": 23.78, "gain": -20}, {"name": "pop", "t": 24.3, "gain": -18}, {"name": "boom", "t": 24.66, "gain": -18},
    {"name": "shutter", "t": 25.4, "gain": -18}, {"name": "sparkle", "t": 27.7, "gain": -20},
    {"name": "cheer", "t": 29.6, "gain": -26, "dur": 0.9},
    {"name": "shutter", "t": 30.45, "gain": -18},
    {"name": "pop", "t": 31.82, "gain": -16}, {"name": "cash", "t": 32.9, "gain": -18}, {"name": "crack", "t": 33.4, "gain": -16},
    {"name": "whoosh", "t": 33.8, "gain": -20}, {"name": "waves", "t": 33.85, "gain": -28, "dur": 2.0},
    {"name": "whoosh", "t": 35.9, "gain": -18}, {"name": "boom", "t": 37.25, "gain": -16},
    {"name": "rumble", "t": 38.2, "gain": -24, "dur": 1.6}, {"name": "heartbeat", "t": 39.2, "gain": -20},
    {"name": "pop", "t": 41.7, "gain": -20}, {"name": "pop", "t": 42.85, "gain": -18},
    {"name": "ding", "t": 43.45, "gain": -22}, {"name": "ding", "t": 43.6, "gain": -22},
    {"name": "pop", "t": 46.25, "gain": -18}, {"name": "sparkle", "t": 47.3, "gain": -20},
    {"name": "boom", "t": 48.2, "gain": -16}, {"name": "heartbeat", "t": 48.95, "gain": -16},
    {"name": "riser", "t": 49.2, "gain": -22, "dur": 1.2},
    {"name": "sparkle", "t": 51.4, "gain": -22}, {"name": "pop", "t": 51.5, "gain": -18}, {"name": "pop", "t": 52.6, "gain": -18},
    {"name": "whoosh", "t": 54.55, "gain": -16}, {"name": "cash", "t": 54.6, "gain": -18},
    {"name": "whoosh", "t": 55.3, "gain": -20}, {"name": "boom", "t": 56.25, "gain": -16},
    {"name": "boom", "t": 57.2, "gain": -16}, {"name": "whoosh", "t": 57.75, "gain": -16},
    {"name": "steps", "t": 57.8, "gain": -20},
]
MUSIC = [(0.0, 38.2, "fun"), (38.2, 51.4, "suspense"), (51.4, DURATION, "fun")]
