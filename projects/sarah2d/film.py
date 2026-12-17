"""« Sarah, toujours en retard » — shot-by-shot direction timed on the voice-over word timestamps."""
import json, math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
import numpy as np
import skia
from animator2d.core import *
from animator2d.character import Character, Pose, HEAD_Y, SH_Y
from animator2d import actions as A, sets as S, props as P, captions as CAP

HERE = os.path.dirname(os.path.abspath(__file__))
WORDS = json.load(open(os.path.join(HERE, "words.json")))
DURATION = 66.116

# ------------------------------------------------------------------ cast (fixed identities)
_SAR = dict(skin="#ffe0cc", hair="long", hair_col="#c9873b", lashes=True, cheeks="#ff9aa8", bow="#ff3d7f", seed=0.0)
SARAH_PJ = Character("Sarah", top="pj", top_col="#b8a6e8", top_col2="#ffffff", pants="#b8a6e8", shoes="#ffb3c1", **_SAR)
SARAH = Character("Sarah", top="dress", top_col="#ff3d7f", top_col2="#ffd23f", sleeves="short", skirt="#ff3d7f",
                  shoes="#e3263b", **_SAR)
NADIA = Character("Nadia", skin="#8d5a3b", hair="curly", hair_col="#1d1a1a", top="tee", top_col="#ffd23f",
                  top_col2=None, pants="#2f5fa7", lashes=True, seed=1.1)
CHLOE = Character("Chloe", skin="#f6d0b8", hair="pony", hair_col="#e8b04a", top="hoodie", top_col="#3ec46d",
                  top_col2="#ffffff", pants="#3b3f6e", lashes=True, seed=2.2)
PRES = Character("President", skin="#f1c7a8", hair="buzz", hair_col="#8a8f9c", top="jacket", top_col="#23284a",
                 top_col2="#ffffff", pants="#23284a", shoes="#1d1d27", seed=3.3)

# ------------------------------------------------------------------ voice envelope
_ENV = np.zeros(int(DURATION * 100) + 200)
for w in WORDS:
    _ENV[int(w["s"] * 100): int(max(w["e"], w["s"] + 0.1) * 100)] = 1.0


def speak(T):
    i = int(T * 100)
    return float(_ENV[i]) if 0 <= i < len(_ENV) else 0.0


def draw(c, ch, p, x, y, s=0.9, flip=1):
    p.x, p.y, p.s, p.flip = x, y, s, flip
    ch.draw(c, p)
    return p


def hand_w(p, side):
    hx, hy = p.hand[side]
    return p.x + p.flip * hx * p.s, p.y + p.bob + hy * p.s * p.sq


def stamp(c, label, T, t0, x=W / 2, y=300, size=110, col="#e3262b", rot=-8):
    if T < t0:
        return
    k = seg(T, t0, t0 + 0.18)
    text(c, label, x, y, size, col, ow=size * 0.18, scale=lerp(2.6, 1.0, ease_out(k)), rot=rot, a=clamp(k * 3))


def badge(c, txt, T, t0, x=210, y=230):
    """clock badge popping in the top-left corner (time of the scene)."""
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


def confetti(c, t, n=40, seed=5):
    rnd = random.Random(seed)
    for i in range(n):
        x = rnd.random() * W + 60 * math.sin(t * 2 + i)
        y = -100 + ((t * (300 + rnd.random() * 300) + rnd.random() * 2000) % 2100)
        c.save()
        c.translate(x, y)
        c.rotate(t * 200 + i * 40)
        rect(c, -14, -7, 28, 14, ["#ff3d7f", "#ffd23f", "#4d8cff", "#3ec46d", "#7b3fe4"][i % 5], 0)
        c.restore()


def tap_watch(t, seed, **kw):
    p = A.base(t, seed, **kw)
    tap = abs(math.sin(t * 9))
    p.hand["l"] = (30, SH_Y + 110)
    p.hint["l"] = (-1, 0.6)
    p.hand["r"] = (-10, SH_Y + 80 - 26 * tap)
    p.hint["r"] = (1, 0.6)
    p.front = {"r"}
    p.look = (0, 0.6) if int(t * 1.3) % 2 == 0 else (0.6 * (1 if seed > 1.5 else -1), 0)
    return p


def couch_room(c, T, wall="#ffd6a5"):
    S.bedroom(c, T, night=False, wall=wall, poster=("CHILL", "MODE"))
    S.couch_back(c, 540, 1700, 900, col="#7b9fe0")


# ------------------------------------------------------------------ phone chat screen
def chat_screen(title, msgs, T, typing=None):
    """msgs: [(t0, side 'l'|'r', name, [lines], colour)]"""
    def f(c, w, h, t):
        rect(c, 0, 0, w, h, "#ece5dd")
        rect(c, 0, 0, w, h * 0.12, "#3ec46d")
        text(c, title, w / 2, h * 0.085, w * 0.09, "#ffffff", ow=0, shadow=False)
        y = h * 0.16
        for (t0, side, name, lines, col) in msgs:
            k = back(seg(T, t0, t0 + 0.22))
            if k <= 0:
                continue
            bw = w * 0.84
            bh = h * (0.065 + 0.06 * len(lines))
            x = w * 0.04 if side == "l" else w * 0.96 - bw
            c.save()
            c.translate(x + bw / 2, y + bh / 2)
            c.scale(k, k)
            rrect(c, -bw / 2, -bh / 2, bw, bh, 18, col, 3)
            if name:
                text(c, name, -bw / 2 + 16, -bh / 2 + h * 0.042, w * 0.06, "#7b3fe4", ow=0, shadow=False, align="l")
            for i, ln in enumerate(lines):
                text(c, ln, -bw / 2 + 16, -bh / 2 + h * (0.1 + 0.06 * i), w * 0.088, "#2b2d3a", ow=0,
                     shadow=False, align="l")
            c.restore()
            y += bh + h * 0.025
    return f


# ================================================================== SHOTS
# ---- 1. "Voici Sarah," -----------------------------------------------------------------------
def s_hook(c, t, T):
    cam_keys(t, [(0, (540, 980, 1.22)), (0.9, (540, 960, 1.0))]).apply(c)
    S.street(c, T, shop="CAFÉ")
    S.light_rays(c, 540, 760, T, a=0.32)
    draw(c, NADIA, tap_watch(T, 1.1, brows="angry", mouth="flat"), 170, 1390, 0.6)
    draw(c, CHLOE, tap_watch(T, 2.2, brows="angry", mouth="flat"), 910, 1390, 0.6)
    if t < 0.7:
        p = A.run(t, 0, dir=1)
        p.mouth, p.eyes = "grin", "open"
        x = lerp(80, 540, ease_out(t / 0.7))
    else:
        p = A.wave(T, 0, mouth="grin")
        p.eyes = "happy"
        p.bob -= 30 * math.sin(clamp((t - 0.7) / 0.25) * math.pi)
        x = 540
    p.fx = {"messy"}
    draw(c, SARAH, p, x, 1560, 0.95)
    P.dust(c, 540, 1565, seg(t, 0.65, 1.15), s=1.3)


# ---- 2. "la fille qui est toujours en retard" ------------------------------------------------
def s_late(c, t, T):
    c.save()
    cam_keys(t, [(0, (540, 1000, 1.1)), (1.5, (540, 980, 1.2))]).apply(c)
    S.street(c, T, shop="CAFÉ")
    S.clock(c, 540, 330, 130, T * 25)          # hands spinning fast
    draw(c, NADIA, tap_watch(T, 1.1, eyes="angry", brows="angry", mouth="teeth", fx={"vein"}), 210, 1560, 0.8)
    draw(c, CHLOE, tap_watch(T, 2.2, eyes="half", brows="angry", mouth="frown"), 870, 1560, 0.8)
    p = A.wave(T, 0, mouth="grin")
    p.eyes = "happy"
    p.fx = {"messy"}
    draw(c, SARAH, p, 540, 1640, 0.88)
    c.restore()
    for i, (txt, t0, x, y) in enumerate([("+1H", 1.8, 230, 640), ("+2H", 2.3, 850, 600), ("+3H", 2.6, 540, 160)]):
        P.symbol(c, txt, x, y, 100, "#e3262b", pop(T, t0), (-1) ** i * 10)


# ---- 3. "même quand elle n'a absolument rien à faire." ----------------------------------------
def planner(cc):
    rrect(cc, -170, -120, 340, 240, 14, "#ffffff", 6)
    rect(cc, -170, -120, 340, 50, "#ff3d7f", 0)
    text(cc, "AGENDA", 0, -82, 36, "#ffffff", ow=0, shadow=False)
    text(cc, "AUJOURD'HUI :", 0, -20, 34, "#2b2d3a", ow=0, shadow=False)
    text(cc, "RIEN", 0, 60, 80, "#8a8f9c", ow=0, shadow=False)


def s_nothing(c, t, T):
    c.save()
    cam_keys(t, [(0, (540, 980, 1.2)), (2.8, (540, 940, 1.35))]).apply(c)
    couch_room(c, T)
    if T < 4.85:
        p = A.base(T, 0, eyes="half", mouth="flat", look=(0.2, -0.9))
        p.hand["r"] = (110, SH_Y + 120)
        p.hand["l"] = (-110, SH_Y + 120)
        p.head_tilt = -12
    else:
        p = A.shocked(T, 0, t0=4.85)
    p.legs_visible = False
    draw(c, SARAH_PJ, p, 540, 1700, 0.9)
    S.couch_front(c, 540, 1700, 900, col="#7b9fe0")
    c.restore()
    P.thought(c, 560, 390, 500, 380, pop(T, 3.3), draw=planner, tail_to=(560, 700))
    stamp(c, "EN RETARD !", T, 4.84, y=760, size=120)


# ---- 4. "Lundi matin," ----------------------------------------------------------------------------
def s_monday(c, t, T):
    S.sunburst(c, T, "#7cc3f5", "#a8d8fa")
    P.calendar(c, 540, lerp(-500, 820, back(seg(t, 0, 0.3))), "LUNDI", "MATIN", s=1.15, rot=-4 + 3 * math.sin(T * 3))


# ---- 5. "elle doit retrouver ses amies à 10h." ----------------------------------------------------
def s_plan(c, t, T):
    S.sunburst(c, T, "#ffb3c1", "#ffd1dc")
    msgs = [(6.5, "l", "NADIA", ["RDV 10H", "AU RESTO !"], "#ffffff"),
            (7.0, "l", "CHLOÉ", ["OUIII !"], "#ffffff"),
            (7.7, "r", "", ["J'Y SERAI", "À L'HEURE !"], "#dcf8c6")]
    k = back(seg(t, 0, 0.25))
    P.phone(c, 450, 840, w=720 * k + 1, h=1240 * k + 1, screen=chat_screen("LES FILLES", msgs, T), t=T)
    p = A.thumbs_up(T, 0, mouth="grin")
    p.eyes = "happy"
    draw(c, SARAH_PJ, p, 940, 1720, 0.5)
    if T > 7.68:
        stamp(c, "10H", T, 7.68, x=900, y=330, size=130, col="#ffd23f", rot=10)


# ---- 6. "À 9h, elle est encore dans son lit," ---------------------------------------------------
def girl_room(c, T):
    S.bedroom(c, T, night=False, wall="#ffc8dd", poster=("GIRL", "POWER"))


def s_bed(c, t, T):
    c.save()
    cam_keys(t, [(0, (540, 1040, 1.1)), (2.1, (540, 1000, 1.25))]).apply(c)
    girl_room(c, T)
    S.bed_back(c, 540, 1350, 860)
    awake = T > 10.25
    if not awake:
        p = A.base(T, 0, eyes="closed", mouth="o")
        p.head_tilt = 14
        p.talk = 0.3 + 0.2 * math.sin(T * 4)
    else:
        p = A.arms_up(T, 0, k=smooth(seg(T, 10.25, 10.5)), eyes="half", mouth="o")
    p.legs_visible = False
    p.fx = {"messy"}
    draw(c, SARAH_PJ, p, 540, 1600, 0.9)
    S.bed_front(c, 540, 1350, 860, col="#ff8fb8", t=T, top=1190)
    c.restore()
    if not awake:
        for i in range(3):
            k = (T * 0.8 + i / 3) % 1
            P.symbol(c, "Z", 660 + k * 160, 560 - k * 260, 60 + 40 * k, "#ffffff", 1, 10)
    badge(c, "9H00", T, 8.55)


# ---- 7. "en train de choisir sa tenue" -------------------------------------------------------------
def s_outfits(c, t, T):
    c.save()
    cam_keys(t, [(0, (540, 960, 1.3)), (1.8, (540, 930, 1.4))]).apply(c)
    girl_room(c, T)
    S.bed_back(c, 540, 1350, 860)
    sw = math.sin(T * 5)
    p = A.base(T, 0, brows="worried", mouth="wavy", look=(0.8 * (1 if sw > 0 else -1), -0.3))
    p.hand["l"] = (-200, SH_Y - 40 - 80 * max(0, -sw))
    p.hint["l"] = (-1, 0.6)
    p.hand["r"] = (200, SH_Y - 40 - 80 * max(0, sw))
    p.hint["r"] = (1, 0.6)
    p.turn = 0.5 if sw > 0 else -0.5
    p.legs_visible = False
    p.fx = {"messy"}
    draw(c, SARAH_PJ, p, 540, 1600, 0.9)
    lx, ly = hand_w(p, "l")
    rx, ry = hand_w(p, "r")
    P.dress(c, lx, ly + 70, 0.9, rot=sw * 6, col="#ff3d7f")
    P.shirt(c, rx, ry + 60, 0.8, rot=-sw * 6, col="#4d8cff")
    S.bed_front(c, 540, 1350, 860, col="#ff8fb8", t=T, top=1190)
    # clothes flying out of the frame
    for i in range(4):
        k = ((T - 10.66) * 1.3 + i * 0.27) % 1
        x = lerp(560, [-100, 1200, -60, 1150][i], k)
        y = lerp(1100, 500, k) + 900 * (k - 0.5) ** 2 - 225
        fn = [P.shirt, P.dress, P.sneaker, P.shirt][i]
        fn(c, x, y, 0.5, rot=k * 500, col=["#ffd23f", "#3ec46d", "#ffffff", "#7b3fe4"][i])
    c.restore()


# ---- 8. "comme si elle allait rencontrer le président." ---------------------------------------------
def s_president(c, t, T):
    c.save()
    cam_keys(t, [(0, (540, 1000, 1.05)), (1.3, (540, 960, 1.2))]).apply(c)
    rect(c, -700, -900, 2500, 2200, "#3b2a5e")
    for i in range(6):
        x = -200 + i * 300
        line(c, [(x, 200), (x, 1250)], "#d4a537", 26)
    rect(c, -700, 1250, 2500, 900, "#2a1f44")
    poly(c, [(380, 1250), (700, 1250), (900, 2200), (180, 2200)], "#e3262b", OW)
    pp = A.base(T, 3.3, mouth="smile")
    pp.hand["l"] = (-160, SH_Y + 40)
    pp.hint["l"] = (-1, 0.6)
    pp.turn, pp.look = -0.4, (-0.8, 0)
    draw(c, PRES, pp, 780, 1520, 0.86)
    poly(c, [(780 - 70, 1520 - 640 * .86), (780 - 40, 1520 - 640 * .86), (780 + 70, 1520 - 420 * .86),
             (780 + 40, 1520 - 420 * .86)], "#2f5fa7", 3)
    text(c, "PRÉSIDENT", 780, 1520 - 990 * .86, 46, "#ffd23f", ow=7)
    ps = A.wave(T, 0, hand="l", mouth="grin")
    ps.eyes = "half"
    ps.fx = {"glam"}
    ps.turn = 0.4
    ps.hand["r"] = (170, SH_Y + 40)
    ps.hint["r"] = (1, 0.6)
    draw(c, SARAH, ps, 330, 1540, 0.9)
    c.restore()
    if int(T * 7) % 3 == 0:
        rnd = random.Random(int(T * 7))
        x, y = rnd.random() * W, 500 + rnd.random() * 700
        P.sparkle(c, x, y, 70, "#ffffff", rot=20)
    S.thought_frame(c, T, "DANS SA TÊTE")


# ---- 9. "J'arrive dans cinq minutes !" --------------------------------------------------------------
def s_five(c, t, T):
    c.save()
    cam_keys(t, [(0, (560, 880, 1.55)), (1.4, (560, 860, 1.75))]).apply(c)
    girl_room(c, T)
    S.bed_back(c, 540, 1350, 860)
    p = A.phone_ear(T, 0, eyes="half", brows="up", mouth="flat")
    A.set_talk(p, speak(T), T)
    p.legs_visible = False
    p.fx = {"messy"}
    draw(c, SARAH_PJ, p, 540, 1600, 0.9)
    S.bed_front(c, 540, 1350, 860, col="#ff8fb8", t=T, top=1190)
    c.restore()
    k = pop(T, 14.26, 0.3)
    if k:
        c.save()
        c.translate(850, 420)
        c.scale(k, k)
        circle(c, 0, 0, 130, "#ffffff", 8)
        rect(c, -20, -170, 40, 36, INK)
        c.drawArc(skia.Rect(-110, -110, 110, 110), -90, 360 * ((T - 14.26) % 1), True, fillp("#ff3d7f", 0.6))
        text(c, "5 MIN", 0, 26, 64, "#2b2d3a", ow=0, shadow=False)
        c.restore()


# ---- 10. "Elle n'a même pas encore pris sa douche." -------------------------------------------------
def s_shower(c, t, T):
    c.save()
    cam_keys(t, [(0, (560, 900, 1.15)), (2.1, (540, 940, 1.05))]).apply(c)
    S.bathroom(c, T)
    p = A.base(T, 0, eyes="half", mouth="grin", look=(0.8, -0.2))
    p.turn = 0.5
    p.fx = {"messy", "stink"}
    p.hand["r"] = (190, SH_Y - 10)
    p.hint["r"] = (1, 0.6)
    draw(c, SARAH_PJ, p, 200, 1600, 0.9)
    c.restore()
    stamp(c, "0 DOUCHE", T, 16.7, x=700, y=1300, size=100, col="#7cc24a", rot=-8)


# ---- 11. "À 10h, ses amies attendent devant le restaurant." ------------------------------------------
def s_waiting(c, t, T, clock="10:00"):
    c.save()
    cam_keys(t, [(0, (540, 1000, 1.05)), (2.6, (540, 980, 1.18))]).apply(c)
    S.restaurant(c, T, clock)
    pn = tap_watch(T, 1.1, eyes="half", brows="angry", mouth="flat")
    pn.leg["r"] = [6, 6 - 14 * abs(math.sin(T * 8))]   # foot tapping
    draw(c, NADIA, pn, 320, 1600, 0.88)
    pc = A.hold_phone(T, 2.2, eyes="half", brows="neutral", mouth="flat")
    draw(c, CHLOE, pc, 760, 1600, 0.88)
    c.restore()
    badge(c, "10H00", T, 17.4)


# ---- 12. "Sarah, elle, hésite encore entre deux paires de chaussures." ----------------------------------
def s_shoes(c, t, T):
    c.save()
    cam_keys(t, [(0, (540, 980, 1.2)), (2.9, (540, 940, 1.35))]).apply(c)
    girl_room(c, T)
    sw = math.sin(T * 3.5)
    p = A.base(T, 0, brows="worried", mouth="wavy", look=(0.9 * (1 if sw > 0 else -1), -0.4))
    p.turn = 0.5 if sw > 0 else -0.5
    p.hand["l"] = (-220, SH_Y - 60 - 60 * max(0, -sw))
    p.hint["l"] = (-1, 0.6)
    p.hand["r"] = (220, SH_Y - 60 - 60 * max(0, sw))
    p.hint["r"] = (1, 0.6)
    p.fx = {"messy"}
    draw(c, SARAH_PJ, p, 540, 1620, 0.9)
    lx, ly = hand_w(p, "l")
    rx, ry = hand_w(p, "r")
    P.sneaker(c, lx - 10, ly - 30, 0.9 * (1.15 if sw < 0 else 1), rot=-10)
    P.heel(c, rx + 10, ry - 30, 0.9 * (1.15 if sw > 0 else 1), rot=10)
    c.restore()
    P.symbol(c, "VS", 540, 470, 150, "#ffd23f", pop(T, 21.68), -6)
    for i, t0 in enumerate((20.5, 21.0, 22.3)):
        P.symbol(c, "?", [250, 830, 540][i], [420, 380, 260][i], 120, "#ffffff", pop(T, t0), (-1) ** i * 12)


# ---- 13. "À 10h30, elle commence enfin à se maquiller." (we are the mirror) --------------------------------
def s_makeup(c, t, T):
    c.save()
    cam_keys(t, [(0, (540, 860, 1.6)), (2.8, (540, 840, 1.75))]).apply(c)
    girl_room(c, T)
    cyc = (T * 1.3) % 1
    k = smooth(seg(cyc, 0, 0.35)) - smooth(seg(cyc, 0.6, 1))
    p = A.base(T, 0, eyes="half", brows="up", mouth="o" if k > 0.6 else "smile")
    p.hand["r"] = (lerp(160, 30, k), lerp(SH_Y + 40, HEAD_Y + 100, k))
    p.hint["r"] = (1, 0.5)
    p.front = {"r"}
    p.hand["l"] = (-120 + 20 * math.sin(T * 5), HEAD_Y + 70)
    p.hint["l"] = (-1, 0.5)
    p.front.add("l")
    glam = seg(T, 23.9, 25.0)
    p.fx = {"glam"} if glam > 0.5 else {"messy"}
    draw(c, SARAH_PJ, p, 540, 1600, 0.9)
    rx, ry = hand_w(p, "r")
    P.lipstick(c, rx - 10, ry - 30, 0.9, rot=-30)
    lx, ly = hand_w(p, "l")
    circle(c, lx, ly - 20, 40, "#ffe0ea", 5)
    if int(T * 5) % 2 == 0:
        for i in range(4):
            circle(c, lx - 40 + i * 25, ly - 70 - i * 8, 14, "#ffffff", 0, a=0.6)
    c.restore()
    # mirror frame: the viewer is the mirror
    c.save()
    pth = skia.Path()
    pth.addRect(skia.Rect(0, 0, W, H))
    inner = skia.Path()
    inner.addRRect(skia.RRect.MakeRectXY(skia.Rect(70, 160, W - 70, H - 160), 420, 420))
    frame = skia.Op(pth, inner, skia.PathOp.kDifference_PathOp)
    shape(c, frame, "#e7c27a", 10)
    for i in range(9):
        a = math.pi * (0.1 + 0.8 * i / 8)
        circle(c, W / 2 - math.cos(a) * 420, 230 - math.sin(a) * 40 + 40, 18, "#fff6c9", 4)
    c.restore()
    badge(c, "10H30", T, 23.1, y=330)
    if glam > 0.5:
        P.sparkle(c, 760, 700, 50 * pop(T, 25.0), "#ffffff", rot=T * 200)


# ---- 14. "À 11h, elle cherche son téléphone." ----------------------------------------------------------------
def s_search(c, t, T):
    c.save()
    cam_keys(t, [(0, (540, 1000, 1.15)), (1.9, (540, 980, 1.25))]).apply(c)
    girl_room(c, T)
    S.bed_back(c, 540, 1350, 860)
    S.bed_front(c, 540, 1350, 860, col="#ff8fb8", t=T, top=1190)
    sw = math.sin(T * 9)
    p = A.base(T, 0, eyes="wide", brows="worried", mouth="wavy", look=(sw, 0.3))
    p.lean = 8 * sw
    p.hand["r"] = (200, SH_Y - 150 + 20 * sw)       # the phone is IN her raised hand
    p.hint["r"] = (1, 0.4)
    p.hold["r"] = "phone"
    p.hand["l"] = (-210, SH_Y + 40 - 40 * sw)
    p.hint["l"] = (-1, 0.5)
    p.fx = {"sweat", "glam"}
    draw(c, SARAH_PJ, p, 540, 1660, 0.88)
    for i in range(3):     # pillows / clothes thrown around
        k = ((T - 25.8) * 1.6 + i * 0.33) % 1
        x = lerp(420, [-80, 1180, 1100][i], k)
        y = lerp(1000, 400, k) + 900 * (k - 0.5) ** 2 - 225
        if i == 0:
            rrect(c, x - 90, y - 50, 180, 100, 40, "#ffffff")
        else:
            P.shirt(c, x, y, 0.5, rot=k * 600, col=["#ffd23f", "#3ec46d", "#7b3fe4"][i])
    c.restore()
    for i, t0 in enumerate((26.2, 26.6, 27.0)):
        P.symbol(c, "?", [200, 880, 300][i], [420, 520, 700][i], 130, "#ffd23f", pop(T, t0), (-1) ** i * 12)
    badge(c, "11H00", T, 25.9)


# ---- 15. "Il est dans sa main." -------------------------------------------------------------------------------
def s_inhand(c, t, T):
    k = ease_out(seg(t, 0, 0.15))
    c.save()
    Cam(lerp(540, 718, k), lerp(980, 900, k), lerp(1.25, 2.0, k)).apply(c)
    girl_room(c, T)
    S.bed_back(c, 540, 1350, 860)
    S.bed_front(c, 540, 1350, 860, col="#ff8fb8", t=T, top=1190)
    p = A.base(T, 0, eyes="wide", brows="up", mouth="o", look=(0.9, -0.6))
    p.turn = 0.5
    p.hand["r"] = (200, SH_Y - 150)
    p.hint["r"] = (1, 0.4)
    p.hold["r"] = "phone"
    p.fx = {"glam"}
    draw(c, SARAH_PJ, p, 540, 1660, 0.88)
    c.restore()
    if t > 0.12:
        kk = seg(t, 0.12, 0.35)
        c.drawArc(skia.Rect(340, 760, 740, 1280), -90, 360 * kk, False, strokep("#e3262b", 14))
        P.symbol(c, "!", 820, 760, 180, "#e3262b", pop(t, 0.2), 10)


# ---- 16. "À midi, elle envoie un message :" ------------------------------------------------------------------
def s_noon(c, t, T):
    c.save()
    cam_keys(t, [(0, (540, 980, 1.3)), (2.1, (540, 960, 1.45))]).apply(c)
    girl_room(c, T)
    S.bed_back(c, 540, 1350, 860)
    p = A.tap_phone(T, 0, eyes="half", mouth="smirk")
    p.legs_visible = False
    p.fx = {"glam"}
    draw(c, SARAH_PJ, p, 540, 1600, 0.9)
    S.bed_front(c, 540, 1350, 860, col="#ff8fb8", t=T, top=1190)
    c.restore()
    badge(c, "12H00", T, 28.6)


# ---- 17. "Désolée les filles, je suis presque arrivée." -------------------------------------------------------
def s_msg(c, t, T):
    S.sunburst(c, T, "#ffb3c1", "#ffd1dc")
    msgs = [(6.5 - 100, "l", "NADIA", ["T'ES OÙ ???"], "#ffffff"),
            (30.7, "r", "", ["DÉSOLÉE LES FILLES,", "JE SUIS PRESQUE", "ARRIVÉE ! 🏃"[:-2]], "#dcf8c6")]
    msgs[0] = (30.6 - 10, "l", "NADIA", ["T'ES OÙ ???"], "#ffffff")
    P.phone(c, 450, 840, w=720, h=1240, screen=chat_screen("LES FILLES", msgs, T), t=T)
    if T > 32.2:
        text(c, "VU", 700, 1120, 44, "#4d8cff", ow=0, shadow=False)
    for ch, x, sd in ((NADIA, 860, 1.1), (CHLOE, 990, 2.2)):
        p = A.cross_arms(T, sd, eyes="half", brows="skeptic", mouth="flat", look=(-0.8, -0.3))
        draw(c, ch, p, x, 1740, 0.45)


# ---- 18. "Elle est encore chez elle !" ----------------------------------------------------------------------
def s_home(c, t, T):
    z = lerp(1.9, 1.15, ease_out(seg(t, 0, 0.5)))
    c.save()
    Cam(540, lerp(840, 980, ease_out(seg(t, 0, 0.5))), z).apply(c)
    couch_room(c, T)
    p = A.base(T, 0, eyes="closed", mouth="smile")
    p.fx = {"mask"}
    p.hand["l"] = (-150, HEAD_Y + 40)
    p.hint["l"] = (-1, 0.2)
    p.front = {"l"}
    p.hand["r"] = (130, SH_Y + 80)
    p.hold["r"] = "cocktail"
    p.legs_visible = False
    p.lean = -6
    draw(c, SARAH_PJ, p, 540, 1700, 0.9)
    S.couch_front(c, 540, 1700, 900, col="#7b9fe0")
    c.restore()
    stamp(c, "ENCORE CHEZ ELLE !", T, 33.2, y=330, size=96)


# ---- 19. "Le plus incroyable, c'est qu'elle arrive toujours avec une excuse différente." ------------------------
def excuse_list(c, T, t0):
    k = ease_out(seg(T, t0, t0 + 0.6))
    if k <= 0:
        return
    h = 560 * k
    rrect(c, 260, 170, 560, 60, 30, "#e9d6a8")
    rect(c, 290, 200, 500, h, "#fff6d6", OW)
    text(c, "MES EXCUSES", 540, 215, 44, "#e3262b", ow=6)
    items = ["BOUCHONS", "RÉVEIL", "TÉLÉPHONE", "MÉTÉO", "MON CHAT", "LA LUNE"]
    for i, it in enumerate(items):
        y = 290 + i * 80
        if y < 200 + h - 20:
            text(c, f"{i + 1}. {it}", 320, y, 42, "#2b2d3a", ow=0, shadow=False, align="l")


def s_excuses(c, t, T):
    c.save()
    cam_keys(t, [(0, (540, 1000, 1.05)), (3.5, (540, 990, 1.15))]).apply(c)
    S.restaurant(c, T, "11:30")
    for ch, x, sd in ((NADIA, 260, 1.1), (CHLOE, 830, 2.2)):
        p = A.cross_arms(T, sd, eyes="half", brows="angry", mouth="flat", look=(0.6 if x < 540 else -0.6, 0))
        draw(c, ch, p, x, 1560, 0.82)
    if T < 35.2:
        p = A.run(T, 0, dir=1)
        p.mouth = "grin"
        x = lerp(-150, 540, ease_out(seg(T, 34.4, 35.2)))
    else:
        p = A.talk(T, 0, amt=1.0 if 35.3 < T < 37.6 else 0, energy=1.4, mouth="grin")
        p.brows = "worried"
        x = 540
    p.fx = {"glam"}
    draw(c, SARAH, p, x, 1640, 0.9)
    c.restore()
    excuse_list(c, T, 36.5)


# ---- 20. "Une fois, elle accuse les embouteillages" -----------------------------------------------------------
def s_traffic(c, t, T):
    c.save()
    cam_keys(t, [(0, (540, 1000, 1.05)), (1.8, (540, 980, 1.15))]).apply(c)
    S.traffic(c, T)
    p = A.open_arms(T, 0, mouth="grin", brows="worried")
    A.set_talk(p, 1.0, T)
    p.fx = {"glam"}
    draw(c, SARAH, p, 540, 1380, 0.8)
    c.restore()
    P.bubble(c, 540, 330, 620, 170, "", 54, pop(T, 38.3), tail=(0, 1), lines=["Y'AVAIT TROP", "DE BOUCHONS !"])
    S.thought_frame(c, T, "SON EXCUSE")


# ---- 21. "alors qu'elle habite à trois minutes." ---------------------------------------------------------------
def s_map(c, t, T):
    c.save()
    cam_keys(t, [(0, (540, 960, 1.1)), (1.7, (540, 960, 1.0))]).apply(c)
    S.map_insert(c, T, k=seg(T, 39.8, 40.5))
    c.restore()
    k = pop(T, 40.56, 0.3)
    if k:
        c.save()
        c.translate(760, 1130)
        c.scale(k, k)
        rrect(c, -170, -80, 340, 160, 40, "#ffffff", 8)
        text(c, "3 MIN", 0, 34, 96, "#e3262b", ow=0, shadow=False)
        c.restore()
    p = A.walk(T, 0, dir=1, speed=1.2, mouth="smile")
    p.fx = {"glam"}
    draw(c, SARAH, p, lerp(240, 560, seg(T, 39.8, 41.4)), lerp(1500, 1080, seg(T, 39.8, 41.4)), 0.32)


# ---- 22. "Une autre fois, elle accuse son réveil," ----------------------------------------------------------------
def s_alarm(c, t, T):
    S.sunburst(c, T, "#ff8a7a", "#ffb0a3")
    k = back(seg(t, 0, 0.3))
    P.broken_clock(c, 470, 760, 2.0 * k + 0.01, T)
    p = A.point(T, 0, dir=-1, up=0.6, mouth="open", brows="angry")
    A.set_talk(p, speak(T), T)
    p.fx = {"glam"}
    draw(c, SARAH, p, 860, 1680, 0.6)
    P.symbol(c, "C'EST LUI !", 400, 1180, 120, "#ffffff", pop(T, 42.6), -6)


# ---- 23. "puis son téléphone," ------------------------------------------------------------------------------------
def s_battery(c, t, T):
    S.sunburst(c, T, "#ffd27a", "#ffe6b0")
    k = back(seg(t, 0, 0.25))
    P.phone(c, 470, 820, w=380 * k + 1, h=720 * k + 1, case="#2b2d3a",
            screen=lambda cc, w, h, tt: (rect(cc, 0, 0, w, h, "#111318"), P.battery(cc, w / 2, h / 2, 0.9, T)), t=T)
    p = A.shrug(T, 0, mouth="wavy")
    p.fx = {"glam"}
    draw(c, SARAH, p, 860, 1680, 0.6)


# ---- 24. "puis même le mauvais temps." ----------------------------------------------------------------------------
def s_weather(c, t, T):
    c.save()
    cam_keys(t, [(0, (540, 980, 1.2)), (1.4, (540, 960, 1.3))]).apply(c)
    S.street(c, T, shop="CAFÉ", sky=("#7d8597", "#b8c0cc"))
    p = A.shrug(T, 0, mouth="smile")
    p.eyes = "half"
    p.fx = {"glam"}
    p.hand["r"] = (120, SH_Y - 40)
    p.hint["r"] = (1, 0.6)
    draw(c, SARAH, p, 540, 1600, 0.9)
    rx, ry = hand_w(p, "r")
    P.umbrella(c, rx, ry - 170, 1.1, rot=8 * math.sin(T * 3))
    P.rain_cloud(c, 540, 420, T, 1.4, bolt=True)
    c.restore()


# ---- 25. "Mais un samedi," ----------------------------------------------------------------------------------------
def s_saturday(c, t, T):
    S.sunburst(c, T, "#1e2340", "#2a3058", speed=3)
    P.calendar(c, 540, lerp(-500, 850, back(seg(t, 0, 0.3))), "SAMEDI", s=1.15 * lerp(1, 1.1, t), col="#7b3fe4")
    S.vignette(c, "#000000", 0.5)


# ---- 26. "ses amies décident de lui donner une leçon." --------------------------------------------------------------
def scheme(T, seed, sgn):
    p = A.base(T, seed, eyes="half", brows="angry", mouth="smirk", look=(0.6 * sgn, 0.2))
    rub = math.sin(T * 14) * 18
    p.hand["l"] = (-20 + rub, SH_Y + 90)
    p.hint["l"] = (-1, 0.6)
    p.hand["r"] = (20 - rub, SH_Y + 95)
    p.hint["r"] = (1, 0.6)
    p.turn = 0.4 * sgn
    p.lean = 6 * sgn
    return p


def s_plot(c, t, T):
    c.save()
    cam_keys(t, [(0, (540, 980, 1.15)), (1.9, (540, 920, 1.35))]).apply(c)
    S.restaurant(c, T, sky=("#6d5a9c", "#e0b0c8"))
    draw(c, NADIA, scheme(T, 1.1, 1), 330, 1600, 0.88)
    draw(c, CHLOE, scheme(T, 2.2, -1), 750, 1600, 0.88)
    S.terrace_table(c, 540, 1750)
    c.restore()
    S.vignette(c, "#000000", 0.45)
    k = pop(T, 47.9, 0.3)
    if k:
        c.save()
        c.translate(540, 330)
        c.scale(k, k)
        P.sparkle(c, 0, -10, 150, "#fff3b0", rot=T * 60)
        circle(c, 0, 0, 80, "#ffe066", 7)
        rect(c, -34, 70, 68, 50, "#9aa3b0", 6)
        c.restore()


# ---- 27. "Elles lui donnent rendez-vous à 14h" -----------------------------------------------------------------------
def s_rdv(c, t, T):
    S.sunburst(c, T, "#c5b3ff", "#ddd2ff")
    msgs = [(48.9, "l", "NADIA", ["SARAH ! RDV", "À 14H !"], "#ffffff"), (49.9, "r", "", ["OK !!"], "#dcf8c6")]
    P.phone(c, 450, 840, w=720, h=1240, screen=chat_screen("LES FILLES", msgs, T), t=T)
    p = A.base(T, 1.1, eyes="half", mouth="smirk", brows="angry")
    p.blink = 1.0 if 49.8 < T < 50.1 else p.blink
    draw(c, NADIA, p, 940, 1720, 0.5)
    stamp(c, "14H", T, 49.76, x=850, y=330, size=130, col="#ffd23f", rot=10)


# ---- 28. "alors qu'elles ont prévu de sortir à 17h." ------------------------------------------------------------------
def s_real(c, t, T):
    c.save()
    cam_keys(t, [(0, (540, 1000, 1.1)), (2.3, (540, 980, 1.2))]).apply(c)
    S.restaurant(c, T, sky=("#6d5a9c", "#e0b0c8"))
    for ch, x, sd in ((NADIA, 300, 1.1), (CHLOE, 780, 2.2)):
        p = A.thumbs_up(T, sd, hand="r" if x < 540 else "l", mouth="grin")
        p.eyes = "half"
        draw(c, ch, p, x, 1600, 0.86)
    c.restore()
    k = pop(T, 51.6, 0.3)
    if k:
        c.save()
        c.translate(540, 420)
        c.scale(k, k)
        P.digital_clock(c, 0, 0, "17:00", s=1.0, col="#3fff8b", blink_t=T)
        text(c, "LE VRAI PLAN", 0, 180, 64, "#ffffff", ow=10)
        c.restore()


# ---- 29. "À 17h," -----------------------------------------------------------------------------------------------------
def s_17(c, t, T):
    S.sunburst(c, T, "#ffb02e", "#ffc95e")
    k = back(seg(t, 0, 0.3))
    P.digital_clock(c, 540, 860, "17:00", s=1.6 * k + 0.01, col="#ff5c5c", blink_t=T)


# ---- 30. "Sarah débarque enfin, parfaitement maquillée, et demande :" ---------------------------------------------------
def s_arrive(c, t, T):
    if T < 55.15:
        cam = cam_keys(t, [(0, (540, 1000, 1.05)), (1.3, (540, 990, 1.12))])
    else:
        k = ease_out(seg(T, 55.15, 55.35))
        cam = Cam(540, lerp(990, 780, k), lerp(1.12, 1.9, k))
    c.save()
    cam.apply(c)
    S.restaurant(c, T, "17:00")
    if T < 54.45:
        p = A.run(T, 0, dir=1, mouth="grin")
        x = lerp(-150, 540, ease_out(seg(T, 53.84, 54.45)))
    else:
        p = A.base(T, 0, eyes="half", mouth="smile", brows="up")
        p.hand["r"] = (170, HEAD_Y - 40 + 20 * math.sin(T * 4))   # hair flip
        p.hint["r"] = (1, 0.2)
        p.hand["l"] = (-100, -420)
        p.hint["l"] = (-1, -0.3)
        x = 540
    p.fx = {"glam"}
    draw(c, SARAH, p, x, 1600, 0.92)
    c.restore()
    P.dust(c, 540, 1600, seg(T, 54.4, 54.9), s=1.3)
    if T > 55.3:
        for i in range(5):
            P.sparkle(c, 250 + i * 140, 380 + 80 * (i % 2), 50 * pop(T, 55.3 + i * 0.05), "#ffffff", rot=T * 200)


# ---- 31. "Alors les filles, vous avez beaucoup attendu ?" -----------------------------------------------------------------
def s_ask(c, t, T):
    c.save()
    cam_keys(t, [(0, (560, 880, 1.45)), (2.6, (560, 860, 1.55))]).apply(c)
    S.restaurant(c, T, "17:00")
    p = A.wave(T, 0, hand="l", mouth="grin")
    A.set_talk(p, speak(T), T)
    p.eyes = "half"
    p.brows = "up"
    p.hand["r"] = (100, -420)
    p.hint["r"] = (1, -0.3)
    p.turn, p.look = 0.5, (0.8, 0)
    p.fx = {"glam"}
    draw(c, SARAH, p, 520, 1600, 0.92)
    c.restore()


# ---- 32. "Ses amies étaient déjà rentrées chez elles depuis deux heures." ---------------------------------------------------
def s_gone(c, t, T):
    c.save()
    c.clipRect(skia.Rect(0, 0, W, H / 2))
    c.translate(0, -H / 4)
    Cam(540, 1150, 1.0).apply(c)
    S.game_room(c, T, screen=lambda cc, w, h, tt: (rect(cc, 0, 0, w, h, "#1a2a4a"),
                                                   text(cc, "FILM", w / 2, h * 0.6, 120, "#ffd23f", ow=10)))
    S.couch_back(c, 540, 1750, 900, col="#e0a43a")
    p = A.base(T, 1.1, eyes="happy", mouth="grin")
    p.hand["r"] = (40 + 60 * abs(math.sin(T * 3)), HEAD_Y + 120 + 120 * (1 - abs(math.sin(T * 3))))
    p.hint["r"] = (1, 0.6)
    p.front = {"r"}
    p.legs_visible = False
    draw(c, NADIA, p, 540, 1700, 0.9)
    P.popcorn(c, 380, 1300, 1.0)
    S.couch_front(c, 540, 1750, 900, col="#e0a43a")
    c.restore()
    c.save()
    c.clipRect(skia.Rect(0, H / 2, W, H))
    c.translate(0, H / 4)
    Cam(540, 1190, 1.0).apply(c)
    S.bedroom(c, T, night=False, wall="#c5e8d0", poster=("ZEN", "MODE"))
    S.bed_back(c, 540, 1350, 860)
    p = A.hold_phone(T, 2.2, eyes="closed", mouth="smile")
    p.fx = {"mask"}
    p.legs_visible = False
    draw(c, CHLOE, p, 540, 1600, 0.9)
    S.bed_front(c, 540, 1350, 860, col="#7ec9a0", t=T, top=1190)
    c.restore()
    rect(c, 0, H / 2 - 8, W, 16, "#ffffff", OW)
    k = pop(T, 60.9, 0.3)
    if k:
        c.save()
        c.translate(540, H / 2)
        c.scale(k, k)
        rrect(c, -260, -80, 520, 160, 50, "#ff3d7f", 8)
        text(c, "DEPUIS 2H", 0, 34, 92, "#ffffff", ow=10)
        c.restore()


# ---- 33. "Pour la première fois de sa vie, Sarah est arrivée à l'heure…" ------------------------------------------------------
def s_ontime(c, t, T):
    c.save()
    cam_keys(t, [(0, (540, 980, 1.15)), (2.4, (540, 940, 1.3))]).apply(c)
    S.restaurant(c, T, "17:00")
    S.light_rays(c, 540, 700, T, a=0.3)
    p = A.arms_up(T, 0, eyes="happy", mouth="laugh")
    p.fx = {"glam"}
    p.bob -= 20 * abs(math.sin(T * 6))
    draw(c, SARAH, p, 540, 1600, 0.92)
    c.restore()
    confetti(c, T - 62.0)
    k = pop(T, 62.6, 0.3)
    if k:
        c.save()
        c.translate(540, 360)
        c.scale(k, k)
        circle(c, 0, 0, 110, "#ffd23f", 8)
        text(c, "1RE", 0, -4, 56, "#ffffff", ow=8)
        text(c, "FOIS", 0, 56, 50, "#ffffff", ow=8)
        poly(c, [(-60, 90), (-20, 90), (-40, 200)], "#e3262b", 6)
        poly(c, [(20, 90), (60, 90), (40, 200)], "#4d8cff", 6)
        c.restore()
    stamp(c, "À L'HEURE !", T, 64.3, y=1260, size=110, col="#3ec46d", rot=-6)


# ---- 34. "mais personne n'était là !" -------------------------------------------------------------------------------------------
def s_empty(c, t, T):
    k = smooth(seg(T, 64.45, 65.3))
    c.save()
    Cam(lerp(540, 820, k), lerp(940, 1000, k), lerp(1.3, 0.95, k)).apply(c)
    S.restaurant(c, T, "17:00")
    for x in (900, 1250):
        S.chair(c, x - 110, 1700)
        S.chair(c, x + 110, 1700, -1)
        S.terrace_table(c, x, 1720)
    drop = T > 65.2
    p = A.base(T, 0, eyes="wide" if drop else "happy", mouth="o" if drop else "grin", brows="sad" if drop else "up",
               look=(0.9, 0))
    p.turn = 0.5 if drop else 0
    p.fx = {"glam"}
    draw(c, SARAH, p, 520, 1600, 0.92)
    P.tumbleweed(c, lerp(1700, 300, seg(T, 64.6, 66.1)), 1640 - 60 * abs(math.sin(T * 6)), 70, T)
    c.restore()
    if T > 65.4:
        text(c, "cri... cri...", 760, 1320, 64, "#ffffff", ow=8, a=seg(T, 65.4, 65.6))
    if drop:
        P.symbol(c, "?!", 300, 520, 170, "#ffd23f", pop(T, 65.25), -8)


# ================================================================== timeline
def shot(t0, t1, fn, **kw):
    d = {"t0": t0, "t1": t1, "fn": fn, "name": fn.__name__}
    d.update(kw)
    return d


SHOTS = [
    shot(0.00, 1.28, s_hook),
    shot(1.28, 2.84, s_late, **{"in": ("flash", 0.08)}),
    shot(2.84, 5.68, s_nothing, **{"in": ("whip", 0.15, 1)}),
    shot(5.68, 6.44, s_monday, **{"in": ("whip", 0.15, -1)}),
    shot(6.44, 8.48, s_plan, **{"in": ("whip", 0.15, 1)}),
    shot(8.48, 10.66, s_bed, **{"in": ("flash", 0.1)}),
    shot(10.66, 12.44, s_outfits),
    shot(12.44, 13.80, s_president, **{"in": ("xfade", 0.2)}),
    shot(13.80, 15.26, s_five, **{"in": ("flash", 0.1)}),
    shot(15.26, 17.36, s_shower, **{"in": ("whip", 0.15, 1)}),
    shot(17.36, 20.02, s_waiting, **{"in": ("whip", 0.15, -1)}),
    shot(20.02, 22.95, s_shoes, **{"in": ("whip", 0.15, 1)}),
    shot(22.95, 25.80, s_makeup, **{"in": ("flash", 0.1)}),
    shot(25.80, 27.75, s_search, **{"in": ("whip", 0.15, -1)}),
    shot(27.75, 28.52, s_inhand),
    shot(28.52, 30.60, s_noon, **{"in": ("flash", 0.1)}),
    shot(30.60, 32.75, s_msg, **{"in": ("whip", 0.15, 1)}),
    shot(32.75, 34.40, s_home, **{"in": ("flash", 0.1)}),
    shot(34.40, 37.95, s_excuses, **{"in": ("whip", 0.15, 1)}),
    shot(37.95, 39.75, s_traffic, **{"in": ("xfade", 0.2)}),
    shot(39.75, 41.45, s_map, **{"in": ("whip", 0.15, 1)}),
    shot(41.45, 43.30, s_alarm, **{"in": ("whip", 0.15, -1)}),
    shot(43.30, 44.25, s_battery, **{"in": ("whip", 0.15, 1)}),
    shot(44.25, 45.70, s_weather, **{"in": ("whip", 0.15, -1)}),
    shot(45.70, 46.80, s_saturday, **{"in": ("flash", 0.1, "#1e2340")}),
    shot(46.80, 48.75, s_plot),
    shot(48.75, 50.40, s_rdv, **{"in": ("whip", 0.15, 1)}),
    shot(50.40, 52.70, s_real, **{"in": ("whip", 0.15, -1)}),
    shot(52.70, 53.84, s_17, **{"in": ("flash", 0.1)}),
    shot(53.84, 56.55, s_arrive, **{"in": ("whip", 0.15, 1)}),
    shot(56.55, 59.20, s_ask),
    shot(59.20, 62.05, s_gone, **{"in": ("flash", 0.1)}),
    shot(62.05, 64.45, s_ontime, **{"in": ("whip", 0.15, 1)}),
    shot(64.45, DURATION + 1, s_empty),
]

CAPS = CAP.chunks([w for w in WORDS if w["s"] >= 2.84])
HOOK = [w for w in WORDS if w["s"] < 2.84]


def overlay(c, T):
    if T < 2.84:
        CAP.title(c, HOOK, T, 2.84, y=200, size=80, max_chars=15)
    else:
        CAP.draw(c, CAPS, T, y=1505, size=84)


SFX = [
    {"name": "whoosh", "t": 0.0, "gain": -20}, {"name": "steps", "t": 0.05, "gain": -24}, {"name": "pop", "t": 0.72, "gain": -16},
    {"name": "pop", "t": 1.8, "gain": -18}, {"name": "pop", "t": 2.3, "gain": -18}, {"name": "pop", "t": 2.6, "gain": -18},
    {"name": "whoosh", "t": 2.8, "gain": -20}, {"name": "pop", "t": 3.3, "gain": -18}, {"name": "boom", "t": 4.84, "gain": -18},
    {"name": "whoosh", "t": 5.64, "gain": -18}, {"name": "whoosh", "t": 6.4, "gain": -20},
    {"name": "pop", "t": 6.5, "gain": -18}, {"name": "pop", "t": 7.0, "gain": -18}, {"name": "pop", "t": 7.7, "gain": -18},
    {"name": "boom", "t": 7.68, "gain": -22},
    {"name": "pop", "t": 8.55, "gain": -18}, {"name": "alarm", "t": 8.6, "gain": -28, "dur": 0.6},
    {"name": "whoosh", "t": 10.8, "gain": -22}, {"name": "whoosh", "t": 11.6, "gain": -22},
    {"name": "sparkle", "t": 12.44, "gain": -20}, {"name": "shutter", "t": 12.7, "gain": -18}, {"name": "shutter", "t": 13.2, "gain": -18},
    {"name": "pop", "t": 14.26, "gain": -16}, {"name": "whoosh", "t": 15.2, "gain": -20}, {"name": "boom", "t": 16.7, "gain": -20},
    {"name": "whoosh", "t": 17.3, "gain": -20}, {"name": "pop", "t": 17.4, "gain": -18},
    {"name": "whoosh", "t": 20.0, "gain": -20}, {"name": "pop", "t": 21.68, "gain": -16},
    {"name": "pop", "t": 23.1, "gain": -18}, {"name": "sparkle", "t": 25.0, "gain": -20},
    {"name": "whoosh", "t": 25.8, "gain": -20}, {"name": "pop", "t": 25.9, "gain": -18},
    {"name": "boom", "t": 27.8, "gain": -16}, {"name": "pop", "t": 28.6, "gain": -18},
    {"name": "whoosh", "t": 30.6, "gain": -20}, {"name": "pop", "t": 30.7, "gain": -16}, {"name": "ding", "t": 32.2, "gain": -26},
    {"name": "boom", "t": 33.2, "gain": -18}, {"name": "whoosh", "t": 34.4, "gain": -20}, {"name": "steps", "t": 34.45, "gain": -22},
    {"name": "pop", "t": 36.5, "gain": -18}, {"name": "engine", "t": 37.95, "gain": -22, "dur": 1.8},
    {"name": "pop", "t": 38.3, "gain": -16}, {"name": "whoosh", "t": 39.75, "gain": -20}, {"name": "pop", "t": 40.56, "gain": -14},
    {"name": "whoosh", "t": 41.45, "gain": -20}, {"name": "alarm", "t": 41.6, "gain": -28, "dur": 0.5},
    {"name": "whoosh", "t": 43.3, "gain": -20}, {"name": "whoosh", "t": 44.25, "gain": -20}, {"name": "rumble", "t": 44.3, "gain": -22, "dur": 1.3},
    {"name": "rumble", "t": 45.7, "gain": -24, "dur": 1.0}, {"name": "heartbeat", "t": 46.8, "gain": -22},
    {"name": "sparkle", "t": 47.9, "gain": -18}, {"name": "pop", "t": 48.9, "gain": -18}, {"name": "pop", "t": 49.9, "gain": -18},
    {"name": "pop", "t": 51.6, "gain": -16}, {"name": "ding", "t": 52.7, "gain": -22},
    {"name": "whoosh", "t": 53.84, "gain": -18}, {"name": "steps", "t": 53.9, "gain": -22}, {"name": "sparkle", "t": 55.2, "gain": -18},
    {"name": "boom", "t": 59.2, "gain": -20}, {"name": "pop", "t": 60.9, "gain": -16},
    {"name": "cheer", "t": 62.1, "gain": -26, "dur": 1.6}, {"name": "pop", "t": 62.6, "gain": -18}, {"name": "ding", "t": 64.3, "gain": -20},
    {"name": "wind", "t": 64.5, "gain": -22, "dur": 1.6}, {"name": "boom", "t": 65.25, "gain": -18},
]
MUSIC = []
