"""Flat backgrounds in world space (1080 x 1920). Floor line ~ y=1250, feet ~ y=1500."""
import math, random
import skia
from .core import (W, H, C, INK, OW, fillp, strokep, shape, circle, ellipse, rrect, rect, poly, line, curve,
                   text, mix, clamp, lerp, wobble)
from . import props as P

X0, X1, Y0, Y1 = -700, W + 700, -900, H + 700   # generous bleed for camera moves


def grad(c, top, bot, y0=Y0, y1=Y1, x0=X0, x1=X1):
    sh = skia.GradientShader.MakeLinear([(0, y0), (0, y1)], [C(top), C(bot)])
    c.drawRect(skia.Rect(x0, y0, x1, y1), skia.Paint(Shader=sh))


def floor(c, y, col, col2=None, kind="plain"):
    rect(c, X0, y, X1 - X0, Y1 - y, col)
    line(c, [(X0, y), (X1, y)], INK, OW)
    if kind == "wood":
        for i, yy in enumerate(range(int(y) + 60, int(Y1), 70)):
            line(c, [(X0, yy), (X1, yy)], col2, 4)
            off = (i % 2) * 140
            for xx in range(X0 + off, X1, 280):
                line(c, [(xx, yy - 70 if yy - 70 > y else y), (xx, yy)], col2, 4)
    elif kind == "tiles":
        for yy in range(int(y) + 90, int(Y1), 110):
            line(c, [(X0, yy), (X1, yy)], col2, 4)
        for xx in range(X0, X1, 160):
            line(c, [(xx, y), (xx + (xx - W / 2) * 0.6, Y1)], col2, 4)
    elif kind == "check":
        for j, yy in enumerate(range(int(y), int(Y1), 120)):
            for i, xx in enumerate(range(X0, X1, 150)):
                if (i + j) % 2 == 0:
                    rect(c, xx, yy, 150, 120, col2)


def window(c, x, y, w, h, sky="#9fd3ff", frame="#ffffff", night=False, t=0.0, curtains=None):
    rrect(c, x - 10, y - 10, w + 20, h + 20, 8, frame)
    rect(c, x, y, w, h, sky, OW)
    if night:
        for i in range(6):
            sx = x + (i * 97 % w)
            sy = y + (i * 53 % (h * 0.6)) + 20
            tw = 0.5 + 0.5 * math.sin(t * 3 + i)
            circle(c, sx, sy, 3 + 2 * tw, "#fff6c9", 0)
        circle(c, x + w * 0.72, y + h * 0.28, w * 0.13, "#fff3b0", 4)
        circle(c, x + w * 0.76, y + h * 0.24, w * 0.11, sky, 0)
    line(c, [(x + w / 2, y), (x + w / 2, y + h)], frame, 12)
    line(c, [(x, y + h / 2), (x + w, y + h / 2)], frame, 12)
    rect(c, x, y, w, h, None, OW)
    if curtains:
        for s in (0, 1):
            xx = x - 40 if s == 0 else x + w - 30
            poly(c, [(xx, y - 30), (xx + 70, y - 30), (xx + 50 + 10 * math.sin(t * 1.3 + s), y + h + 30),
                     (xx, y + h + 30)], curtains)


def clock(c, x, y, r, t=0.0):
    circle(c, x, y, r, "#ffffff", OW)
    circle(c, x, y, r, None, 10)
    for i in range(12):
        a = i * math.pi / 6
        line(c, [(x + math.cos(a) * r * .75, y + math.sin(a) * r * .75), (x + math.cos(a) * r * .85, y + math.sin(a) * r * .85)], INK, 4)
    a1 = t * 2.0
    line(c, [(x, y), (x + math.sin(a1) * r * .7, y - math.cos(a1) * r * .7)], INK, 5)
    line(c, [(x, y), (x + math.sin(a1 / 12 + 2) * r * .45, y - math.cos(a1 / 12 + 2) * r * .45)], INK, 7)


def plant(c, x, y, s=1.0, t=0.0):
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    for i, a in enumerate((-50, -25, 0, 25, 50)):
        c.save()
        c.rotate(a + 3 * math.sin(t * 1.5 + i))
        pth = skia.Path()
        pth.moveTo(0, -60)
        pth.quadTo(30, -150, 0, -230)
        pth.quadTo(-30, -150, 0, -60)
        shape(c, pth, "#4caf50" if i % 2 else "#3d9142", 5)
        c.restore()
    poly(c, [(-60, -70), (60, -70), (45, 40), (-45, 40)], "#d9663a")
    c.restore()


# ------------------------------------------------------------------ STREET (hook)
def street(c, t=0.0, sky=("#ffd9a8", "#ffefd6"), shop="SNACK"):
    grad(c, sky[0], sky[1], Y0, 1200)
    rnd = random.Random(3)
    cols = ["#e9d3b4", "#dcc4a6", "#efdcc0", "#e3c9a8"]
    xs = [-520, -240, 60, 380, 700, 1010, 1300]
    hs = [900, 1150, 1000, 1250, 950, 1100, 1000]
    for i, (x, h) in enumerate(zip(xs, hs)):
        wd = 300
        y = 1250 - h
        rect(c, x, y, wd, h, cols[i % 4], OW)
        for r in range(int(h / 130)):
            for k in range(3):
                rect(c, x + 34 + k * 88, y + 40 + r * 130, 56, 72, "#a9cbe6" if (r + k + i) % 4 else "#ffe9a3", 5)
    # shop
    rect(c, 250, 960, 560, 290, "#f6f0e6", OW)
    for i in range(8):
        poly(c, [(250 + i * 70, 940), (320 + i * 70, 940), (320 + i * 70, 1010), (250 + i * 70, 1010)],
             "#e3413b" if i % 2 == 0 else "#ffffff", 4)
    rect(c, 250, 880, 560, 64, "#e3413b", OW)
    text(c, shop, 530, 932, 52, "#ffd23f", ow=7)
    rect(c, 300, 1050, 200, 200, "#bde0f7", OW)
    rect(c, 560, 1050, 190, 200, "#8a5a3b", OW)
    # lamp post
    line(c, [(-60, 1250), (-60, 700)], INK, 22)
    line(c, [(-60, 1250), (-60, 700)], "#5b6170", 12)
    curve(c, (-60, 700), (-60, 650), (10, 650), "#5b6170", 12)
    rrect(c, -10, 640, 70, 34, 10, "#5b6170")
    floor(c, 1250, "#d8d2c8", "#c3bcb1", kind="tiles")
    # planter
    rrect(c, 820, 1560, 260, 70, 8, "#8a5a3b")
    for i, xx in enumerate((860, 950, 1040)):
        line(c, [(xx, 1560), (xx, 1470)], "#3d9142", 8)
        for a in range(5):
            aa = a * 2 * math.pi / 5 + t
            circle(c, xx + math.cos(aa) * 20, 1460 + math.sin(aa) * 20, 16, "#ff7aa2", 4)
        circle(c, xx, 1460, 12, "#ffd23f", 4)


# ------------------------------------------------------------------ LYCEE (school exterior)
def lycee(c, t=0.0, sky=("#8fd0ff", "#dff2ff")):
    grad(c, sky[0], sky[1], Y0, 1200)
    for i, (x, y) in enumerate([(-200, 200), (300, 120), (850, 260), (1300, 160)]):
        xx = x + ((t * 18 + i * 300) % 1800) - 300
        for dx, r in ((0, 50), (50, 66), (110, 48)):
            circle(c, xx + dx, y, r, "#ffffff", 0)
    rect(c, -300, 520, 1680, 730, "#f1d9b5", OW)
    rect(c, -300, 500, 1680, 40, "#c9794a", OW)
    for r in range(3):
        for k in range(9):
            x = -240 + k * 190
            if 380 < x < 700 and r == 2:
                continue
            rect(c, x, 590 + r * 200, 120, 130, "#9fd3ff", 5)
            line(c, [(x + 60, 590 + r * 200), (x + 60, 720 + r * 200)], "#ffffff", 6)
    rrect(c, 380, 560, 320, 90, 12, "#2f5fa7")
    text(c, "LYCÉE", 540, 628, 64, "#ffffff", ow=7)
    rect(c, 440, 1000, 200, 250, "#8a5a3b", OW)
    line(c, [(540, 1000), (540, 1250)], INK, 5)
    # trees
    for x in (-150, 1180):
        rect(c, x - 18, 980, 36, 270, "#8a5a3b", OW)
        for dx, dy, r in ((0, 900, 120), (-80, 960, 90), (80, 960, 90)):
            circle(c, x + dx, dy + 6 * math.sin(t * 1.2 + dx), r, "#5cb85c", OW)
    floor(c, 1250, "#b9bcc4", "#a5a8b0", kind="tiles")
    # fence front-ish
    rect(c, X0, 1180, X1 - X0, 16, "#3b4252", 0)
    for x in range(-600, 1700, 48):
        line(c, [(x, 1080), (x, 1250)], "#3b4252", 8)


# ------------------------------------------------------------------ CLASSROOM
def classroom(c, t=0.0, board="", board2=""):
    rect(c, X0, Y0, X1 - X0, 1250 - Y0, "#f3e6c8")
    rect(c, X0, 1000, X1 - X0, 250, "#8fb5d9", 0)
    line(c, [(X0, 1000), (X1, 1000)], INK, 5)
    rrect(c, 150, 330, 780, 430, 12, "#7a4a2a")
    rect(c, 172, 352, 736, 386, "#2f6b4f", OW)
    if board:
        text(c, board, 540, 460, 74, "#f4f4f4", ow=0, shadow=False)
    if board2:
        text(c, board2, 540, 560, 44, "#cfe9d8", ow=0, shadow=False)
    curve(c, (330, 640), (420, 590), (520, 650), "#e6f2ea", 5)
    ellipse(c, 700, 640, 70, 40, None, 0)
    c.drawOval(skia.Rect(630, 600, 770, 680), strokep("#e6f2ea", 5))
    rect(c, 172, 738, 736, 20, "#a87b52", OW)
    clock(c, 70, 300, 60, t)
    window(c, -420, 360, 300, 360)
    rrect(c, 1000, 520, 130, 480, 8, "#a9693d")
    circle(c, 1020, 770, 10, "#ffd23f", 4)
    rrect(c, 1180, 300, 160, 200, 6, "#ffffff")
    floor(c, 1250, "#d9a46a", "#c28d55", kind="wood")


def desk_row(c, y, x0, x1, col="#c99a64"):
    """back-row desk (students stand behind it)."""
    rect(c, x0, y, x1 - x0, 46, col, OW)
    rect(c, x0 + 10, y + 46, x1 - x0 - 20, 150, mix(col, "#000000", 0.12), OW)


def front_desk(c, x, y, w=700, col="#d8a86e"):
    rect(c, x - w / 2, y, w, 40, mix(col, "#ffffff", 0.15), OW)
    rect(c, x - w / 2 + 20, y + 40, w - 40, 380, col, OW)


# ------------------------------------------------------------------ BEDROOM (night)
def bedroom(c, t=0.0, night=True, tv_screen=None, wall=None, poster=("GAME", "OVER")):
    wall = wall or ("#3a3f73" if night else "#b8a6e8")
    rect(c, X0, Y0, X1 - X0, 1250 - Y0, wall)
    for xx in range(X0, X1, 120):
        line(c, [(xx, Y0), (xx, 1250)], mix(wall, "#000000", 0.08), 18)
    window(c, 640, 300, 300, 330, sky="#1b2350" if night else "#9fd3ff", night=night, t=t,
           curtains="#7b5cc4")
    rrect(c, 150, 260, 230, 300, 6, "#e94f64")
    text(c, poster[0], 265, 380, 54, "#ffd23f", ow=6)
    text(c, poster[1], 265, 450, 54, "#ffffff", ow=6)
    floor(c, 1250, "#5a4a6e" if night else "#c49a6c", "#4c3e5e" if night else "#b08758", kind="wood")
    rrect(c, -330, 1040, 200, 210, 10, "#6b4a33")
    rect(c, -300, 980, 20, 60, INK)
    poly(c, [(-340, 900), (-240, 900), (-210, 980), (-370, 980)], "#ffd27a")
    if night:
        p = skia.Paint(Color=C("#ffd27a", 0.25), AntiAlias=True, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 60))
        c.drawCircle(-290, 950, 160, p)


def bed_back(c, x=540, y=1250, w=760):
    rrect(c, x - w / 2 - 20, y - 480, 60, 520, 16, "#6b4a33")
    rrect(c, x - w / 2 + 10, y - 360, 220, 100, 40, "#ffffff")


def bed_front(c, x=540, y=1250, w=760, col="#4f74c9", t=0.0, top=None):
    top = y - 230 if top is None else top
    pth = skia.Path()
    pth.moveTo(x - w / 2, top + 20)
    pth.quadTo(x, top - 30 + 4 * math.sin(t * 2.4), x + w / 2, top + 10)
    pth.lineTo(x + w / 2 + 20, y + 40)
    pth.lineTo(x - w / 2 - 20, y + 40)
    pth.close()
    shape(c, pth, col)
    for i in range(4):
        curve(c, (x - w / 2 + 60 + i * 170, top + 60), (x - w / 2 + 120 + i * 170, top + 120),
              (x - w / 2 + 90 + i * 170, top + 200), mix(col, "#000000", 0.2), 5)
    rect(c, x - w / 2 - 30, y + 40, w + 60, 80, "#6b4a33", OW)


# ------------------------------------------------------------------ HOSPITAL
def hospital(c, t=0.0):
    rect(c, X0, Y0, X1 - X0, 1250 - Y0, "#cfeee3")
    rect(c, X0, 980, X1 - X0, 270, "#a6dccb", 0)
    window(c, 120, 300, 320, 330)
    for i in range(7):
        line(c, [(120, 310 + i * 45), (440, 310 + i * 45)], "#e9e2c8", 14)
    # monitor
    rrect(c, 700, 380, 300, 220, 16, "#3b4252")
    rect(c, 722, 402, 256, 176, "#0e1a14", 0)
    pts = []
    for i in range(60):
        xx = 722 + i * 256 / 59
        ph = (i / 59 * 3 - t * 1.6) % 1.0
        yy = 490 - (70 if 0.45 < ph < 0.5 else -30 if 0.5 < ph < 0.55 else 0)
        pts.append((xx, yy))
    line(c, pts, "#3fff8b", 5)
    text(c, "♥ 72", 930, 440, 30, "#3fff8b", ow=0, shadow=False, ui=True)
    line(c, [(1080, 300), (1080, 1250)], "#9aa3b0", 12)
    rrect(c, 1030, 300, 100, 150, 30, "#d9f4ff")
    curve(c, (1080, 450), (1000, 700), (760, 900), "#9aa3b0", 5)
    rect(c, -260, 360, 180, 120, "#ffffff", OW)
    poly(c, [(-190, 380), (-150, 380), (-150, 400), (-130, 400), (-130, 440), (-150, 440), (-150, 460),
             (-190, 460), (-190, 440), (-210, 440), (-210, 400), (-190, 400)], "#e3262b", 3)
    floor(c, 1250, "#e8ecef", "#d3d9de", kind="tiles")


# ------------------------------------------------------------------ MAMIE'S LIVING ROOM
def salon_mamie(c, t=0.0, photo_k=0.0, photo_draw=None):
    rect(c, X0, Y0, X1 - X0, 1250 - Y0, "#f6d6dc")
    for j, yy in enumerate(range(Y0, 1250, 110)):
        for i, xx in enumerate(range(X0, X1, 110)):
            if (i + j) % 2 == 0:
                circle(c, xx + 55, yy + 55, 12, "#ecb6c2", 0)
                for a in range(4):
                    aa = a * math.pi / 2
                    circle(c, xx + 55 + math.cos(aa) * 14, yy + 55 + math.sin(aa) * 14, 8, "#f1c4ce", 0)
    rect(c, X0, 1050, X1 - X0, 200, "#c9a27a", OW)
    window(c, 640, 330, 280, 320, curtains="#c45c7b", t=t)
    # frames on the wall
    rrect(c, 140, 350, 170, 200, 8, "#c99a4a")
    rect(c, 160, 370, 130, 160, "#bfe3c4", 0)
    circle(c, 225, 430, 30, "#e9c39b", 4)
    # the big reveal photo frame (pops in with photo_k)
    if photo_draw:
        photo_draw(c, photo_k)
    # lamp
    line(c, [(-200, 1250), (-200, 800)], INK, 12)
    poly(c, [(-280, 700), (-120, 700), (-90, 810), (-310, 810)], "#ffe08a")
    floor(c, 1250, "#b77d55", "#a56c46", kind="wood")
    ellipse(c, 540, 1560, 520, 120, "#c45c7b", OW)
    ellipse(c, 540, 1560, 420, 90, None, 5)


def armchair(c, x, y, col="#7aa6c9"):
    rrect(c, x - 220, y - 520, 440, 420, 90, col)
    rrect(c, x - 260, y - 260, 110, 280, 50, mix(col, "#000000", 0.08))
    rrect(c, x + 150, y - 260, 110, 280, 50, mix(col, "#000000", 0.08))


def armchair_front(c, x, y, col="#7aa6c9"):
    rrect(c, x - 200, y - 200, 400, 160, 40, mix(col, "#ffffff", 0.1))
    rrect(c, x - 270, y - 300, 120, 320, 50, mix(col, "#000000", 0.08))
    rrect(c, x + 150, y - 300, 120, 320, 50, mix(col, "#000000", 0.08))
    rect(c, x - 220, y + 20, 30, 60, INK)
    rect(c, x + 190, y + 20, 30, 60, INK)


# ------------------------------------------------------------------ FRIEND'S ROOM (dusk)
def yanis_room(c, t=0.0):
    rect(c, X0, Y0, X1 - X0, 1250 - Y0, "#5d4a8a")
    window(c, 120, 300, 320, 330, sky="#ff9a6b", t=t, curtains="#2fb39a")
    grad(c, "#ff8e5e", "#ffd08a", 300, 630, 120, 440)
    rect(c, 120, 300, 320, 330, None, OW)
    line(c, [(280, 300), (280, 630)], "#ffffff", 12)
    rrect(c, 640, 300, 300, 380, 6, "#ffffff")
    text(c, "ENQUÊTE", 790, 360, 44, "#e3262b", ow=0, shadow=False)
    for i in range(3):
        rect(c, 670 + i * 90, 390 + (i % 2) * 40, 70, 90, "#ffe9a3", 3)
    line(c, [(705, 430), (795, 470), (885, 430)], "#e3262b", 4)
    floor(c, 1250, "#8a6a4e", "#7a5c42", kind="wood")


# ------------------------------------------------------------------ SUNBURST insert background
def sunburst(c, t=0.0, c1="#f6c64e", c2="#fbd877", cx=W / 2, cy=H * 0.45, n=18, speed=6.0):
    rect(c, X0, Y0, X1 - X0, Y1 - Y0, c1)
    R = 3000
    for i in range(n):
        a0 = math.radians(i * 360 / n + t * speed)
        a1 = a0 + math.radians(360 / n / 2)
        poly(c, [(cx, cy), (cx + math.cos(a0) * R, cy + math.sin(a0) * R),
                 (cx + math.cos(a1) * R, cy + math.sin(a1) * R)], c2, 0)
    p = skia.Paint(AntiAlias=True)
    p.setShader(skia.GradientShader.MakeRadial((cx, cy), 1100, [C("#ffffff", 0.35), C("#ffffff", 0.0)]))
    c.drawCircle(cx, cy, 1100, p)


def light_rays(c, cx, cy, t=0.0, a=0.35, col="#fff3b0", n=12):
    """translucent rotating rays behind a hero (hook look)."""
    R = 1600
    for i in range(n):
        a0 = math.radians(i * 360 / n + t * 10)
        a1 = a0 + math.radians(360 / n / 2.4)
        poly(c, [(cx, cy), (cx + math.cos(a0) * R, cy + math.sin(a0) * R),
                 (cx + math.cos(a1) * R, cy + math.sin(a1) * R)], col, 0, a=a)


# ------------------------------------------------------------------ DUBAI (dream)
def dubai(c, t=0.0):
    grad(c, "#2a1b5e", "#ff9a5c", Y0, 1250)
    for i in range(30):
        x = (i * 137) % 1500 - 200
        y = (i * 71) % 600 - 100
        circle(c, x, y, 3 + 2 * math.sin(t * 4 + i), "#fff6c9", 0)
    circle(c, 820, 330, 90, "#fff3b0", 0)
    rnd = random.Random(7)
    for i in range(16):
        x = -300 + i * 110
        h = rnd.randint(300, 650)
        rect(c, x, 1250 - h, 100, h, "#1b1442" if i % 2 else "#241a52", 4)
        for r in range(int(h / 70)):
            if rnd.random() < .6:
                rect(c, x + 20 + rnd.randint(0, 50), 1250 - h + 30 + r * 70, 14, 22, "#ffd27a", 0)
    # needle tower
    poly(c, [(500, 1250), (580, 1250), (560, 600), (545, 260), (530, 600)], "#2d2470", 5)
    line(c, [(545, 260), (545, 120)], INK, 6)
    for k in range(6):
        line(c, [(520 + k * 2, 1150 - k * 100), (560 - k * 2, 1150 - k * 100)], "#ffd27a", 4)
    rect(c, X0, 1250, X1 - X0, Y1 - 1250, "#e8b86b", OW)
    for x in range(-600, 1700, 260):
        curve(c, (x, 1320), (x + 130, 1290), (x + 260, 1320), "#d9a65a", 6)


# ------------------------------------------------------------------ BEACH (dream)
def beach(c, t=0.0):
    grad(c, "#5cc6ff", "#c9f0ff", Y0, 1000)
    circle(c, 860, 280, 110, "#ffe066", 0)
    for i in range(12):
        a = math.radians(i * 30 + t * 20)
        line(c, [(860 + math.cos(a) * 140, 280 + math.sin(a) * 140), (860 + math.cos(a) * 190, 280 + math.sin(a) * 190)], "#ffe066", 12)
    rect(c, X0, 1000, X1 - X0, 260, "#2e9bd6", OW)
    for i, x in enumerate(range(-600, 1700, 160)):
        xx = x + 40 * math.sin(t * 1.5 + i)
        curve(c, (xx, 1060 + i % 2 * 60), (xx + 50, 1040 + i % 2 * 60), (xx + 100, 1060 + i % 2 * 60), "#bfe8ff", 6)
    rect(c, X0, 1250, X1 - X0, Y1 - 1250, "#f5d993", OW)
    # palm
    pth = skia.Path()
    pth.moveTo(-30, 1300)
    pth.quadTo(10, 900, 120, 600)
    c.drawPath(pth, strokep(INK, 56))
    c.drawPath(pth, strokep("#a0703c", 44))
    for i, a in enumerate((-160, -120, -60, -20, 20)):
        c.save()
        c.translate(120, 600)
        c.rotate(a + 4 * math.sin(t * 2 + i))
        p2 = skia.Path()
        p2.moveTo(0, 0)
        p2.quadTo(130, -60, 260, 20)
        p2.quadTo(130, 0, 0, 0)
        shape(c, p2, "#3fae4f", 5)
        c.restore()


# ------------------------------------------------------------------ PLAY ROOM (dream couch + TV)
def game_room(c, t=0.0, screen=None):
    rect(c, X0, Y0, X1 - X0, 1250 - Y0, "#2b2f5a")
    for i in range(5):
        p = skia.Paint(Color=C(["#ff4fd8", "#4fd8ff", "#7b3fe4", "#ffd23f", "#3fff8b"][i], 0.18),
                       AntiAlias=True, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 90))
        c.drawCircle(100 + i * 230, 300 + 80 * math.sin(t + i), 160, p)
    P.tv(c, 540, 560, 760, 440, screen=screen, t=t)
    floor(c, 1250, "#3b3f6e", "#33375f", kind="wood")


def couch_front(c, x, y, w=820, col="#e0a43a"):
    rrect(c, x - w / 2, y - 210, w, 170, 40, mix(col, "#ffffff", 0.1))
    rrect(c, x - w / 2 - 50, y - 300, 120, 330, 50, mix(col, "#000000", 0.1))
    rrect(c, x + w / 2 - 70, y - 300, 120, 330, 50, mix(col, "#000000", 0.1))
    rect(c, x - w / 2 - 20, y + 30, w + 40, 60, mix(col, "#000000", 0.25), OW)


def couch_back(c, x, y, w=820, col="#e0a43a"):
    rrect(c, x - w / 2, y - 560, w, 400, 60, col)
    for k in range(3):
        rrect(c, x - w / 2 + 30 + k * (w - 60) / 3, y - 520, (w - 60) / 3 - 10, 320, 40, mix(col, "#ffffff", 0.08), 5)


# ------------------------------------------------------------------ overlays (screen space)
def thought_frame(c, t=0.0, label="", col="#ffffff", a=1.0):
    """cloud border = 'imagination / Kevin's version'."""
    p = skia.Paint(AntiAlias=True)
    p.setShader(skia.GradientShader.MakeRadial((W / 2, H / 2), 1150, [C("#ffffff", 0.0), C("#bfa6ff", 0.0), C("#9d7bff", 0.55 * a)], [0, 0.65, 1.0]))
    c.drawRect(skia.Rect(0, 0, W, H), p)
    pts = []
    n = 26
    for i in range(n):
        k = i / n
        per = 2 * (W + H)
        d = k * per + t * 40
        d %= per
        if d < W:
            pts.append((d, 0))
        elif d < W + H:
            pts.append((W, d - W))
        elif d < 2 * W + H:
            pts.append((W - (d - W - H), H))
        else:
            pts.append((0, H - (d - 2 * W - H)))
    for (x, y) in pts:
        circle(c, x, y, 95 + 8 * math.sin(t * 3 + x), col, 0, a=a)
    if label:
        rrect(c, W / 2 - 300, 120, 600, 96, 48, "#7b3fe4", OW, a=a)
        text(c, label, W / 2, 188, 54, "#ffffff", ow=7, a=a)


def vignette(c, col="#000000", a=0.5):
    p = skia.Paint(AntiAlias=True)
    p.setShader(skia.GradientShader.MakeRadial((W / 2, H / 2), 1200, [C(col, 0.0), C(col, a)], [0.45, 1.0]))
    c.drawRect(skia.Rect(0, 0, W, H), p)


def speed_lines(c, t, a=0.6, cx=W / 2, cy=H / 2):
    rnd = random.Random(int(t * 15))
    for i in range(40):
        ang = rnd.random() * math.pi * 2
        r0 = 520 + rnd.random() * 300
        r1 = r0 + 400 + rnd.random() * 500
        line(c, [(cx + math.cos(ang) * r0, cy + math.sin(ang) * r0), (cx + math.cos(ang) * r1, cy + math.sin(ang) * r1)],
             "#ffffff", 6 + rnd.random() * 8, a=a)



# ------------------------------------------------------------------ BATHROOM
def bathroom(c, t=0.0, dusty=True):
    rect(c, X0, Y0, X1 - X0, 1250 - Y0, "#dff3f7")
    for yy in range(Y0, 1250, 90):
        line(c, [(X0, yy), (X1, yy)], "#bfe0e8", 4)
    for xx in range(X0, X1, 90):
        line(c, [(xx, Y0), (xx, 1250)], "#bfe0e8", 4)
    # shower cabin
    rect(c, 420, 240, 520, 1010, "#cfeefc", OW)
    line(c, [(860, 260), (860, 420)], INK, 14)
    line(c, [(860, 260), (860, 420)], "#c9ced6", 8)
    curve(c, (860, 260), (860, 200), (760, 200), "#c9ced6", 10)
    poly(c, [(700, 230), (800, 230), (780, 270), (720, 270)], "#c9ced6")
    if dusty:
        # cobweb in the corner + dangling spider
        for i in range(5):
            a = math.radians(i * 22)
            line(c, [(420, 240), (420 + math.cos(a) * 200, 240 + math.sin(a) * 200)], "#8a8f9c", 3)
        for r in (60, 110, 160):
            pts = [(420 + math.cos(math.radians(i * 22)) * r, 240 + math.sin(math.radians(i * 22)) * r) for i in range(5)]
            line(c, pts, "#8a8f9c", 3)
        sy = 420 + 40 * math.sin(t * 2)
        line(c, [(560, 240), (560, sy)], "#8a8f9c", 3)
        circle(c, 560, sy, 22, INK, 0)
        for k in (-1, 1):
            for j in range(3):
                line(c, [(560, sy), (560 + k * 38, sy - 12 + j * 14), (560 + k * 46, sy + j * 14)], INK, 4)
        text(c, "POUSSIÈRE", 680, 900, 46, "#9aa3b0", ow=0, shadow=False, rot=-8)
    rrect(c, -330, 520, 260, 340, 120, "#cfeefc")
    rrect(c, -320, 960, 260, 290, 20, "#ffffff")
    rrect(c, 120, 640, 160, 70, 20, "#ff9ac1")
    floor(c, 1250, "#e8ecef", "#d3d9de", kind="tiles")


# ------------------------------------------------------------------ RESTAURANT (exterior)
def restaurant(c, t=0.0, clock_txt=None, empty=False, sky=("#8fd0ff", "#dff2ff")):
    grad(c, sky[0], sky[1], Y0, 1200)
    rect(c, -400, 300, 1880, 950, "#f3d9b1", OW)
    rect(c, -400, 280, 1880, 40, "#9c4a2a", OW)
    rrect(c, 220, 380, 640, 120, 16, "#2f5fa7")
    text(c, "RESTAURANT", 540, 470, 74, "#ffd23f", ow=8)
    for i in range(10):
        poly(c, [(150 + i * 78, 540), (228 + i * 78, 540), (228 + i * 78, 620), (150 + i * 78, 620)],
             "#e3413b" if i % 2 == 0 else "#ffffff", 4)
    rect(c, 150, 520, 780, 26, "#e3413b", OW)
    rect(c, 200, 700, 260, 300, "#bde0f7", OW)
    rect(c, 620, 700, 260, 300, "#bde0f7", OW)
    rect(c, 470, 760, 140, 490, "#8a5a3b", OW)
    if clock_txt:
        rrect(c, -230, 560, 300, 130, 20, "#2b2d3a")
        text(c, clock_txt, -80, 650, 80, "#ff5c5c", ow=0, shadow=False, ui=True)
    floor(c, 1250, "#cfc4b5", "#bdb1a1", kind="tiles")
    # terrace tables
    for x in (-180, 1260):
        rect(c, x - 10, 1250, 20, 160, INK)
        ellipse(c, x, 1250, 130, 30, "#ffffff")


def terrace_table(c, x, y):
    rect(c, x - 12, y - 220, 24, 220, INK)
    ellipse(c, x, y - 220, 170, 38, "#ffffff")
    ellipse(c, x, y, 70, 14, INK, 0)


def chair(c, x, y, flip=1):
    line(c, [(x - 50 * flip, y), (x - 50 * flip, y - 300)], INK, 12)
    line(c, [(x + 50 * flip, y), (x + 50 * flip, y - 150)], INK, 12)
    rrect(c, x - 70, y - 160, 140, 24, 8, "#c99a64")
    rrect(c, x - 70 * flip - (0 if flip > 0 else 0) - (20 if flip > 0 else -20), y - 320, 40, 170, 10, "#c99a64")


# ------------------------------------------------------------------ TRAFFIC JAM (dream)
def traffic(c, t=0.0):
    street(c, t, shop="PARKING", sky=("#ffb27a", "#ffe0c2"))
    rect(c, -700, 1300, 2500, 500, "#55596a", OW)
    for x in range(-700, 1800, 200):
        rect(c, x, 1530, 110, 18, "#ffffff")
    cols = ["#4d8cff", "#3ec46d", "#ffb02e", "#8e44ad", "#e3413b"]
    for i, x in enumerate(range(-560, 1700, 430)):
        P.car(c, x + 4 * math.sin(t * 9 + i), 1500, 0.95, 0, col=cols[i % 5], dir=1)
        if (int(t * 4) + i) % 3 == 0:
            text(c, "TUUUT", x + 40, 1180, 46, "#ffd23f", ow=7, rot=-8)


# ------------------------------------------------------------------ MAP insert
def map_insert(c, t=0.0, k=1.0):
    rect(c, X0, Y0, X1 - X0, Y1 - Y0, "#e7f0d8")
    for yy in range(-200, 2200, 260):
        rect(c, X0, yy, X1 - X0, 60, "#ffffff")
    for xx in range(-300, 1500, 300):
        rect(c, xx, Y0, 60, Y1 - Y0, "#ffffff")
    for (x, y) in ((140, 520), (760, 1260), (880, 380), (200, 1500)):
        rrect(c, x - 70, y - 60, 140, 120, 12, "#b5e8b8", 4)
    # house and restaurant pins
    def pin(x, y, label, col):
        pth = skia.Path()
        pth.moveTo(x, y)
        pth.quadTo(x - 70, y - 110, x - 70, y - 160)
        pth.quadTo(x - 70, y - 240, x, y - 240)
        pth.quadTo(x + 70, y - 240, x + 70, y - 160)
        pth.quadTo(x + 70, y - 110, x, y)
        shape(c, pth, col)
        circle(c, x, y - 165, 34, "#ffffff", 5)
        text(c, label, x, y + 70, 52, "#2b2d3a", ow=0, shadow=False)
    n = int(14 * clamp(k))
    for i in range(n):
        x = lerp(330, 760, i / 13)
        y = lerp(1180, 760, i / 13)
        circle(c, x, y, 12, "#e3262b", 0)
    pin(300, 1250, "CHEZ SARAH", "#ff5fa2")
    pin(780, 700, "RESTO", "#4d8cff")
