"""Illustration library: one flat vector drawing per concept, in the house style (thick ink outline,
flat saturated colours, one white highlight). Every drawing is centred on (0, 0) and fits a
~300 x 300 box; the caller scales / rotates it.

Used two ways (see scene.py):
* "sticker": the drawing pops next to the character with a white rim and a hard shadow
* "insert" : a full-screen cutaway on a coloured sunburst (hard cut, like the references' close-ups)

`LEX` maps French words / expressions of the narration to a drawing (see planner/illustrate.py).
"""
import math

import skia

from .gfx import C, INK, circle, draw_text, fill, font, oval, poly, rect, rrect, shade, shape, stroke

OW = 8.0


def S(cv, path, col, ow=OW):
    shape(cv, path, col, ow)


def L(cv, pts, col="#1d1b22", w=OW):
    cv.drawPath(poly(pts, close=False), stroke(col, w))


def hl(cv, x, y, w, h, a=0.55):
    """white highlight stroke"""
    cv.drawPath(rrect(x, y, w, h, min(w, h) / 2), fill("#ffffff", a))


def arc(cx, cy, rx, ry, a0, sweep):
    p = skia.Path()
    p.addArc(skia.Rect.MakeLTRB(cx - rx, cy - ry, cx + rx, cy + ry), a0, sweep)
    return p


def star_path(cx, cy, r, r2=None, n=5, rot=-90):
    r2 = r2 or r * 0.45
    pts = []
    for i in range(n * 2):
        a = math.radians(rot + i * 180 / n)
        rr = r if i % 2 == 0 else r2
        pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
    return poly(pts)


def txt(cv, s, x, y, size, col="#ffffff", outline=None, ow=0):
    draw_text(cv, s, x, y, font(size), col, outline=outline, ow=ow)


# =============================================================== FOOD
def kebab(cv, t=0):
    S(cv, poly([(-95, -110), (95, -110), (20, 150), (-20, 150)]), "#f2d08b")
    S(cv, poly([(-88, -118), (88, -118), (60, -40), (-60, -40)]), "#9a5a2b")
    for x in (-50, -10, 30):
        S(cv, oval(x, -125, 26, 16), "#7c4520", 6)
    S(cv, oval(-55, -138, 22, 14), "#47b04b", 6)
    S(cv, oval(40, -140, 22, 14), "#47b04b", 6)
    S(cv, circle(0, -145, 17), "#e8412c", 6)
    L(cv, [(-60, -30), (60, -30)], "#d9b46a", 8)
    L(cv, [(-45, 20), (45, 20)], "#d9b46a", 8)
    S(cv, poly([(-100, -40), (100, -40), (40, 40), (-40, 40)]), "#ffffff", 6)
    hl(cv, -70, -100, 14, 50)


def sushi(cv, t=0):
    for dx in (-70, 70):
        S(cv, rrect(dx - 62, -20, 124, 80, 30), "#fbfbf5")
        S(cv, poly([(dx - 70, -10), (dx - 50, -70), (dx + 60, -78), (dx + 72, -20), (dx + 40, 0)]), "#f58a5a")
        for k in range(3):
            L(cv, [(dx - 40 + k * 30, -60), (dx - 30 + k * 30, -10)], "#ffd0b8", 7)
        S(cv, rect(dx - 14, -22, 28, 82), "#1f3a2a", 5)
    hl(cv, -110, 0, 12, 40)


def pizza(cv, t=0):
    S(cv, poly([(0, 140), (-120, -90), (120, -90)]), "#ffcf4a")
    S(cv, rrect(-135, -125, 270, 50, 25), "#d9922b")
    for x, y in ((-40, -40), (35, -30), (0, 40), (-10, -70)):
        S(cv, circle(x, y, 20), "#d6362c", 6)
    hl(cv, -95, -115, 60, 12)


def burger(cv, t=0):
    S(cv, arc(0, -30, 130, 110, 180, 180), "#e9a94a")
    S(cv, rrect(-130, -40, 260, 30, 12), "#47b04b")
    S(cv, rrect(-125, -12, 250, 46, 20), "#6b3a1f")
    S(cv, rrect(-128, 30, 256, 22, 10), "#ffcf3a")
    S(cv, rrect(-125, 50, 250, 52, 22), "#e9a94a")
    for x in (-60, -10, 40, 70):
        S(cv, oval(x, -95 + abs(x) * 0.2, 8, 5), "#fff3d6", 3)
    hl(cv, -90, -110, 50, 14)


def fries(cv, t=0):
    for i, x in enumerate(range(-70, 80, 28)):
        S(cv, rrect(x - 11, -140 + (i % 3) * 18, 24, 160, 6), "#ffd84a", 6)
    S(cv, poly([(-100, -30), (100, -30), (80, 140), (-80, 140)]), "#e8412c")
    S(cv, circle(0, 50, 34), "#ffd21f", 6)


def can(cv, t=0):
    S(cv, rrect(-70, -130, 140, 260, 26), "#e3262b")
    S(cv, rrect(-62, -140, 124, 22, 10), "#c9ccd2")
    S(cv, rrect(-62, 118, 124, 22, 10), "#c9ccd2")
    p = skia.Path()
    p.moveTo(-70, 20); p.cubicTo(-20, -40, 20, 60, 70, 0)
    cv.drawPath(p, stroke("#ffffff", 16))
    hl(cv, -50, -100, 14, 180)


def coffee(cv, t=0):
    for k, x in enumerate((-30, 10, 50)):
        p = skia.Path()
        y0 = -80 - 8 * math.sin(t * 4 + k)
        p.moveTo(x, y0); p.cubicTo(x - 20, y0 - 30, x + 20, y0 - 50, x, y0 - 80)
        cv.drawPath(p, stroke("#ffffff", 9, alpha=0.8))
    S(cv, arc(105, 10, 45, 45, -90, 180), "#ffffff", 0)
    cv.drawPath(arc(100, 10, 42, 42, -90, 180), stroke(INK, 32))
    cv.drawPath(arc(100, 10, 42, 42, -90, 180), stroke("#ffffff", 16))
    S(cv, poly([(-100, -60), (110, -60), (80, 120), (-70, 120)]), "#ffffff")
    S(cv, rect(-90, -20, 192, 50), "#7a4a2a", 5)
    S(cv, oval(0, 130, 140, 22), "#ffffff")


def beer(cv, t=0):
    cv.drawPath(arc(90, 20, 45, 50, -90, 180), stroke(INK, 34))
    cv.drawPath(arc(90, 20, 45, 50, -90, 180), stroke("#dfe7ee", 18))
    S(cv, rrect(-90, -90, 170, 230, 22), "#f5b52a")
    for x in (-50, 0, 40):
        L(cv, [(x, -50), (x, 110)], "#ffd472", 10)
    S(cv, poly([(-105, -70), (-90, -130), (-40, -145), (20, -140), (70, -150), (100, -100), (95, -70)]), "#ffffff")
    hl(cv, -70, -30, 14, 110)


def wine(cv, t=0):
    S(cv, poly([(-80, -140), (80, -140), (70, -40), (0, 10), (-70, -40)]), "#ffffff", 7)
    S(cv, poly([(-76, -90), (76, -90), (68, -42), (0, 4), (-68, -42)]), "#9e1a3c", 6)
    S(cv, rect(-10, 8, 20, 110), "#ffffff", 7)
    S(cv, oval(0, 125, 70, 18), "#ffffff", 7)


def baguette(cv, t=0):
    cv.save(); cv.rotate(-35)
    S(cv, rrect(-170, -36, 340, 72, 36), "#e2a24c")
    for x in (-110, -50, 10, 70, 125):
        L(cv, [(x - 15, -18), (x + 20, 14)], "#a86a26", 8)
    hl(cv, -140, -28, 220, 10)
    cv.restore()


def croissant(cv, t=0):
    S(cv, oval(0, 10, 150, 80), "#e7a64b")
    for x in (-90, -40, 10, 60, 105):
        L(cv, [(x, -55), (x + 10, 70)], "#b06b24", 7)
    hl(cv, -60, -40, 90, 12)


def cheese(cv, t=0):
    S(cv, poly([(-140, 80), (140, 80), (140, -20), (-60, -110)]), "#ffd23f")
    S(cv, poly([(-140, 80), (140, 80), (140, 110), (-140, 110)]), "#f2b81c")
    for x, y, r in ((40, 20, 22), (-40, 40, 14), (95, -15, 12), (-30, -30, 13)):
        S(cv, circle(x, y, r), "#e5a90f", 5)


def cake(cv, t=0):
    S(cv, rrect(-130, -20, 260, 150, 18), "#ff9ec7")
    S(cv, rrect(-130, -40, 260, 50, 22), "#ffffff")
    for x in (-90, -30, 30, 90):
        S(cv, rrect(x - 9, -110, 18, 70, 6), "#6fb5ff", 5)
        fl = 1 + 0.15 * math.sin(t * 12 + x)
        S(cv, oval(x, -128, 10 * fl, 17 * fl), "#ffbf1f", 4)
    for x in (-80, 0, 80):
        S(cv, circle(x, 60, 12), "#e8412c", 5)


def apple(cv, t=0):
    S(cv, oval(-40, 20, 90, 110), "#e8412c")
    S(cv, oval(40, 20, 90, 110), "#e8412c")
    S(cv, rrect(-6, -120, 14, 50, 6), "#6b3a1f", 5)
    S(cv, oval(40, -105, 40, 18), "#47b04b", 6)
    hl(cv, -90, -30, 16, 60)


# =============================================================== TECH
def phone(cv, t=0, screen="#3b8cff", app=None):
    S(cv, rrect(-85, -150, 170, 300, 30), "#22222a")
    cv.drawPath(rrect(-70, -125, 140, 245, 12), fill(screen))
    S(cv, rrect(-25, -142, 50, 10, 5), "#000000", 0)
    if app == "video":
        S(cv, poly([(-25, -40), (35, 0), (-25, 40)]), "#ffffff", 6)
        for k, y in enumerate((-80, -10, 60)):
            S(cv, circle(48, y + 20, 13), ["#ff3b6b", "#ffffff", "#ffffff"][k], 4)
        L(cv, [(-55, 95), (35, 95)], "#ffffff", 8)
    elif app == "notif":
        S(cv, rrect(-60, -100, 120, 50, 12), "#ffffff", 5)
        S(cv, circle(-35, -75, 13), "#34b36b", 4)
        L(cv, [(-15, -82), (45, -82)], "#9aa3ad", 6)
        L(cv, [(-15, -66), (30, -66)], "#9aa3ad", 6)
    else:
        for y in (-80, -30, 20, 70):
            S(cv, rrect(-55, y, 110, 32, 10), "#ffffff", 4)
    hl(cv, -60, -115, 10, 80, 0.3)


def phone_vibrate(cv, t=0):
    cv.save(); cv.rotate(8 * math.sin(t * 60))
    phone(cv, t, "#34b36b", "notif")
    cv.restore()
    for s in (-1, 1):
        for k in range(2):
            L(cv, [(s * (110 + k * 22), -40), (s * (125 + k * 22), 0), (s * (110 + k * 22), 40)], INK, 7)


def video_app(cv, t=0):
    phone(cv, t, "#1d1b22", "video")
    S(cv, circle(-110, -110, 34), "#ff3b6b", 6)
    S(cv, poly([(-122, -126), (-92, -110), (-122, -94)]), "#ffffff", 4)


def laptop(cv, t=0):
    S(cv, rrect(-130, -130, 260, 170, 14), "#3a3f4a")
    cv.drawPath(rrect(-112, -112, 224, 134, 6), fill("#6fb5ff"))
    S(cv, poly([(-160, 40), (160, 40), (180, 80), (-180, 80)]), "#c9ccd2")
    hl(cv, -100, -100, 14, 60, 0.35)


def tv(cv, t=0):
    S(cv, rrect(-150, -110, 300, 200, 18), "#2b2b33")
    cv.drawPath(rrect(-130, -92, 260, 164, 8), fill("#5fb0ff"))
    L(cv, [(-40, -150), (0, -112), (40, -150)], INK, 8)
    S(cv, rrect(-60, 90, 120, 22, 8), "#2b2b33")


def gamepad(cv, t=0):
    S(cv, poly([(-140, -40), (140, -40), (170, 80), (120, 100), (70, 40), (-70, 40), (-120, 100), (-170, 80)]), "#3a3f4a")
    S(cv, rect(-110, -12, 60, 20), "#ffffff", 4)
    S(cv, rect(-90, -32, 20, 60), "#ffffff", 4)
    for (x, y, c) in ((80, -15, "#e8412c"), (110, 10, "#34b36b"), (50, 10, "#2f6fdc"), (80, 35, "#ffd21f")):
        S(cv, circle(x, y - 5, 13), c, 4)


def headphones(cv, t=0):
    cv.drawPath(arc(0, 10, 120, 130, 180, 180), stroke(INK, 34))
    cv.drawPath(arc(0, 10, 120, 130, 180, 180), stroke("#e8412c", 18))
    for s in (-1, 1):
        S(cv, rrect(s * 120 - 35, -10, 70, 120, 26), "#2b2b33")


def camera(cv, t=0):
    S(cv, rrect(-60, -110, 90, 40, 10), "#3a3f4a")
    S(cv, rrect(-150, -80, 300, 190, 26), "#3a3f4a")
    S(cv, circle(0, 15, 72), "#c9ccd2")
    S(cv, circle(0, 15, 48), "#2f6fdc")
    S(cv, circle(-14, 0, 12), "#ffffff", 0)
    S(cv, circle(110, -50, 14), "#ffd21f", 5)


def clapper(cv, t=0):
    k = 0.5 + 0.5 * math.sin(t * 6)
    cv.save(); cv.translate(-130, -40); cv.rotate(-18 * k)
    S(cv, rect(0, -50, 260, 46), "#1d1b22")
    for x in range(10, 250, 56):
        S(cv, poly([(x, -50), (x + 28, -50), (x + 10, -4), (x - 18, -4)]), "#ffffff", 0)
    cv.restore()
    S(cv, rect(-130, -40, 260, 170), "#1d1b22")
    for y in (10, 50, 90):
        L(cv, [(-100, y), (100, y)], "#ffffff", 6)


def popcorn(cv, t=0):
    for x, y in ((-60, -90), (-10, -115), (45, -95), (80, -60), (-85, -55), (15, -70), (-35, -65)):
        S(cv, circle(x, y, 32), "#fff6d8", 6)
    S(cv, poly([(-100, -50), (100, -50), (75, 140), (-75, 140)]), "#ffffff")
    for x in (-60, 0, 60):
        S(cv, poly([(x - 18, -50), (x + 18, -50), (x * 0.75 + 14, 140), (x * 0.75 - 14, 140)]), "#e8412c", 0)
    cv.drawPath(poly([(-100, -50), (100, -50), (75, 140), (-75, 140)]), stroke(INK, OW))


def mic(cv, t=0):
    cv.save(); cv.rotate(20)
    S(cv, rrect(-26, 0, 52, 160, 20), "#2b2b33")
    S(cv, circle(0, -40, 66), "#c9ccd2")
    for k in (-30, 0, 30):
        L(cv, [(-50, -40 + k), (50, -40 + k)], "#8a929c", 5)
    cv.restore()


def music(cv, t=0):
    b = 10 * math.sin(t * 5)
    S(cv, poly([(-60, -120 + b), (80, -150 + b), (80, -110 + b), (-60, -80 + b)]), INK, 0)
    L(cv, [(-60, -100 + b), (-60, 70 + b)], INK, 14)
    L(cv, [(80, -130 + b), (80, 40 + b)], INK, 14)
    S(cv, oval(-90, 75 + b, 40, 30), "#8a63c9")
    S(cv, oval(50, 45 + b, 40, 30), "#8a63c9")


def speaker(cv, t=0):
    S(cv, rrect(-110, -150, 220, 300, 24), "#2b2b33")
    p = 1 + 0.06 * abs(math.sin(t * 9))
    S(cv, circle(0, 50, 70 * p), "#8a929c")
    S(cv, circle(0, 50, 30 * p), "#3a3f4a")
    S(cv, circle(0, -85, 32), "#8a929c")


# =============================================================== MONEY
def banknotes(cv, t=0):
    for k, (dx, dy, r) in enumerate(((-20, 30, -12), (10, 0, 6), (0, -30, -4))):
        cv.save(); cv.translate(dx, dy); cv.rotate(r)
        S(cv, rrect(-140, -70, 280, 140, 14), "#5fbf6a")
        S(cv, circle(0, 0, 42), "#8fdc95", 6)
        txt(cv, "€", 0, 22, 62, "#2c7a35")
        cv.restore()


def coins(cv, t=0):
    for k in range(5):
        S(cv, oval(-50, 100 - k * 32, 80, 26), "#ffcc33")
    S(cv, circle(70, 20, 78), "#ffcc33")
    S(cv, circle(70, 20, 56), "#f2b01c", 6)
    txt(cv, "€", 70, 50, 82, "#ffffff", INK, 8)


def wallet(cv, t=0):
    S(cv, rrect(-150, -90, 300, 190, 26), "#8a5a33")
    S(cv, rrect(40, -30, 130, 80, 22), "#6b4226")
    S(cv, circle(90, 10, 14), "#ffd21f", 5)
    S(cv, rrect(-120, -120, 180, 50, 8), "#5fbf6a", 6)


def credit_card(cv, t=0):
    cv.save(); cv.rotate(-8)
    S(cv, rrect(-160, -100, 320, 200, 22), "#2f6fdc")
    S(cv, rect(-160, -60, 320, 40), INK, 0)
    S(cv, rrect(-120, 0, 60, 46, 8), "#ffd21f", 5)
    L(cv, [(-120, 70), (100, 70)], "#ffffff", 9)
    cv.restore()


def piggy(cv, t=0):
    S(cv, oval(0, 10, 150, 110), "#ff9ec7")
    for x in (-90, -30, 40, 100):
        S(cv, rrect(x - 18, 90, 36, 50, 10), "#ff9ec7", 6)
    S(cv, oval(150, 10, 30, 40), "#ff86b8")
    S(cv, circle(145, 0, 6), INK, 0); S(cv, circle(155, 20, 6), INK, 0)
    S(cv, poly([(40, -90), (80, -150), (95, -80)]), "#ff86b8", 6)
    S(cv, circle(90, -30, 10), INK, 0)
    S(cv, rrect(-40, -110, 80, 16, 8), INK, 0)


def moneybag(cv, t=0):
    S(cv, oval(0, 40, 140, 115), "#d9a649")
    S(cv, poly([(-50, -70), (50, -70), (80, -130), (-80, -130)]), "#d9a649")
    S(cv, rrect(-60, -80, 120, 26, 12), "#8a5a33")
    txt(cv, "€", 0, 85, 130, "#ffffff", INK, 9)


def receipt(cv, t=0):
    pts = [(-110, -150), (110, -150), (110, 140)]
    for k in range(8):
        pts.append((110 - (k + 0.5) * 27.5, 155 if k % 2 == 0 else 140))
    pts.append((-110, 140))
    S(cv, poly(pts), "#ffffff")
    for y in (-110, -70, -30, 10):
        L(cv, [(-80, y), (20, y)], "#9aa3ad", 8)
        L(cv, [(50, y), (80, y)], "#9aa3ad", 8)
    L(cv, [(-80, 70), (80, 70)], "#e8412c", 12)


def chart_up(cv, t=0, down=False):
    S(cv, rrect(-150, -140, 300, 280, 20), "#ffffff")
    pts = [(-110, 90), (-50, 30), (0, 60), (60, -20), (110, -90)]
    if down:
        pts = [(x, -y) for x, y in pts]
    col = "#e8412c" if down else "#34b36b"
    L(cv, pts, col, 16)
    x, y = pts[-1]
    S(cv, circle(x, y, 16), col, 6)


def chart_down(cv, t=0):
    chart_up(cv, t, down=True)


# =============================================================== PLACES / TRANSPORT
def house(cv, t=0):
    S(cv, rect(-110, -30, 220, 160), "#ffe0b3")
    S(cv, poly([(-145, -20), (0, -150), (145, -20)]), "#e8412c")
    S(cv, rrect(-30, 40, 60, 90, 6), "#8a5a33", 6)
    S(cv, rect(50, 10, 44, 44), "#9fd3ff", 6)
    S(cv, rect(-95, 10, 44, 44), "#9fd3ff", 6)


def building(cv, t=0):
    S(cv, rect(-100, -150, 200, 290), "#c7b7a3")
    for r in range(4):
        for c in range(3):
            S(cv, rect(-75 + c * 55, -125 + r * 58, 38, 38), "#9fd3ff", 5)
    S(cv, rect(-25, 95, 50, 45), "#6b4226", 5)


def car(cv, t=0):
    S(cv, poly([(-90, -40), (-50, -100), (60, -100), (100, -40)]), "#9fd3ff")
    S(cv, rrect(-160, -45, 320, 90, 30), "#e8412c")
    for x in (-90, 90):
        S(cv, circle(x, 50, 36), "#2b2b33")
        S(cv, circle(x, 50, 14), "#c9ccd2", 5)
    S(cv, circle(140, -15, 10), "#ffd21f", 4)


def plane(cv, t=0):
    cv.save(); cv.rotate(-20)
    S(cv, poly([(-20, -10), (40, -10), (-30, -130), (-60, -130)]), "#c9ccd2")
    S(cv, poly([(-20, 10), (40, 10), (-30, 130), (-60, 130)]), "#c9ccd2")
    S(cv, poly([(-150, -10), (-130, -60), (-110, -60), (-110, 10)]), "#e8412c")
    S(cv, rrect(-160, -25, 330, 50, 25), "#ffffff")
    for x in (-60, -20, 20, 60, 100):
        S(cv, circle(x, -2, 7), "#2f6fdc", 3)
    cv.restore()


def train(cv, t=0):
    S(cv, rrect(-120, -140, 240, 250, 40), "#2f6fdc")
    S(cv, rrect(-90, -110, 180, 90, 14), "#9fd3ff")
    S(cv, circle(-60, 50, 16), "#ffd21f", 5); S(cv, circle(60, 50, 16), "#ffd21f", 5)
    L(cv, [(-80, 110), (-120, 150)]); L(cv, [(80, 110), (120, 150)])


def suitcase(cv, t=0):
    S(cv, rrect(-50, -140, 100, 50, 16), "#3a3f4a")
    cv.drawPath(rrect(-30, -125, 60, 40, 10), fill("#ffffff"))
    S(cv, rrect(-150, -100, 300, 220, 24), "#8a5a33")
    L(cv, [(-150, -10), (150, -10)], "#5e3b20", 10)
    S(cv, rrect(-15, -25, 30, 30, 6), "#ffd21f", 5)


def pin(cv, t=0):
    b = 8 * math.sin(t * 5)
    S(cv, oval(0, 135, 60, 14), "#000000", 0)
    p = skia.Path()
    p.moveTo(0, 130 + b); p.cubicTo(-140, -30 + b, -90, -150 + b, 0, -150 + b)
    p.cubicTo(90, -150 + b, 140, -30 + b, 0, 130 + b)
    S(cv, p, "#e8412c")
    S(cv, circle(0, -55 + b, 38), "#ffffff", 6)


def globe(cv, t=0):
    S(cv, circle(0, 0, 140), "#4aa8ff")
    cv.save()
    cv.clipPath(circle(0, 0, 136))
    o = (t * 30) % 280 - 140
    for dx in (o - 280, o):
        S(cv, poly([(dx - 60, -100), (dx + 20, -110), (dx + 40, -40), (dx - 10, 30), (dx - 70, -20)]), "#47b04b", 6)
        S(cv, poly([(dx + 90, 0), (dx + 150, 20), (dx + 120, 110), (dx + 80, 70)]), "#47b04b", 6)
    cv.restore()
    cv.drawPath(circle(0, 0, 140), stroke(INK, OW))


def shop(cv, t=0):
    S(cv, rect(-140, -40, 280, 170), "#ffe0b3")
    for i in range(6):
        S(cv, poly([(-150 + i * 50, -110), (-100 + i * 50, -110), (-100 + i * 50, -40), (-150 + i * 50, -40)]),
          "#e8412c" if i % 2 == 0 else "#ffffff", 6)
    S(cv, rect(-110, 0, 120, 80), "#9fd3ff", 6)
    S(cv, rect(40, 0, 70, 130), "#8a5a33", 6)


def gradcap(cv, t=0):
    S(cv, poly([(-70, -10), (70, -10), (70, 70), (-70, 70)]), "#2b2b33")
    S(cv, poly([(-170, -30), (0, -100), (170, -30), (0, 40)]), "#2b2b33")
    L(cv, [(120, -30), (130, 80)], "#ffd21f", 8)
    S(cv, rrect(118, 70, 26, 50, 10), "#ffd21f", 5)


def diploma(cv, t=0):
    cv.save(); cv.rotate(-10)
    S(cv, rrect(-150, -60, 300, 120, 50), "#fff3d6")
    S(cv, oval(-150, 0, 26, 60), "#f2dcae")
    S(cv, rect(-40, -62, 34, 124), "#e8412c", 6)
    cv.restore()


def hospital(cv, t=0):
    S(cv, rrect(-130, -130, 260, 260, 40), "#ffffff")
    S(cv, poly([(-30, -90), (30, -90), (30, -30), (90, -30), (90, 30), (30, 30), (30, 90), (-30, 90), (-30, 30),
                (-90, 30), (-90, -30), (-30, -30)]), "#e8412c")


# =============================================================== SYMBOLS
def heart(cv, t=0):
    p = 1 + 0.08 * abs(math.sin(t * 6))
    cv.save(); cv.scale(p, p)
    path = skia.Path()
    path.moveTo(0, 130); path.cubicTo(-200, 0, -120, -170, 0, -70)
    path.cubicTo(120, -170, 200, 0, 0, 130)
    S(cv, path, "#ff3b6b")
    hl(cv, -95, -80, 18, 50)
    cv.restore()


def broken_heart(cv, t=0):
    for s in (-1, 1):
        cv.save(); cv.translate(s * 14, 0); cv.rotate(s * 8)
        path = skia.Path()
        path.moveTo(0, 130); path.cubicTo(s * 200, 0, s * 120, -170, 0, -70)
        path.lineTo(s * 20, -30); path.lineTo(-s * 15, 20); path.lineTo(s * 15, 60); path.close()
        S(cv, path, "#ff3b6b")
        cv.restore()


def brain(cv, t=0):
    for x, y, r in ((-70, -40, 70), (0, -70, 75), (70, -40, 70), (-60, 40, 65), (60, 40, 65), (0, 20, 70)):
        S(cv, circle(x, y, r), "#ff9ec7", 7)
    L(cv, [(0, -130), (0, 100)], "#d96a9a", 8)
    for x, y in ((-60, -40), (60, -40), (-40, 50), (40, 50)):
        cv.drawPath(arc(x, y, 30, 20, 200, 140), stroke("#d96a9a", 7))


def bulb(cv, t=0):
    k = 0.5 + 0.5 * math.sin(t * 8)
    for i in range(8):
        a = math.radians(i * 45 - 90)
        r0, r1 = 120, 150 + 10 * k
        L(cv, [(r0 * math.cos(a), -30 + r0 * math.sin(a)), (r1 * math.cos(a), -30 + r1 * math.sin(a))], "#ffd21f", 12)
    S(cv, circle(0, -30, 90), "#ffe45c")
    S(cv, rrect(-42, 50, 84, 70, 12), "#c9ccd2")
    L(cv, [(-40, 75), (40, 75)], INK, 6); L(cv, [(-40, 98), (40, 98)], INK, 6)
    hl(cv, -55, -80, 16, 50)


def trophy(cv, t=0):
    for s in (-1, 1):
        cv.drawPath(arc(s * 95, -60, 45, 50, 90 - s * 90 if s > 0 else 90, -180 * s), stroke(INK, 30))
        cv.drawPath(arc(s * 95, -60, 45, 50, 90 - s * 90 if s > 0 else 90, -180 * s), stroke("#ffcc33", 14))
    S(cv, poly([(-100, -130), (100, -130), (80, -10), (20, 30), (-20, 30), (-80, -10)]), "#ffcc33")
    S(cv, rect(-18, 30, 36, 50), "#ffcc33", 7)
    S(cv, rrect(-80, 80, 160, 50, 10), "#8a5a33")
    S(cv, star_path(0, -65, 36), "#ffffff", 5)


def medal(cv, t=0):
    S(cv, poly([(-80, -150), (-30, -150), (20, -30), (-30, -30)]), "#2f6fdc")
    S(cv, poly([(80, -150), (30, -150), (-20, -30), (30, -30)]), "#e8412c")
    S(cv, circle(0, 40, 85), "#ffcc33")
    S(cv, star_path(0, 40, 50), "#fff3b0", 6)


def crown(cv, t=0):
    S(cv, poly([(-140, 80), (-150, -90), (-75, -10), (0, -120), (75, -10), (150, -90), (140, 80)]), "#ffcc33")
    S(cv, rect(-140, 60, 280, 40), "#f2b01c")
    for x, c in ((-80, "#e8412c"), (0, "#2f6fdc"), (80, "#34b36b")):
        S(cv, circle(x, 80, 13), c, 5)


def alarm(cv, t=0):
    sh = 5 * math.sin(t * 50)
    cv.save(); cv.rotate(sh)
    for s in (-1, 1):
        S(cv, circle(s * 85, -105, 38), "#e8412c")
    S(cv, circle(0, 10, 125), "#e8412c")
    S(cv, circle(0, 10, 98), "#ffffff", 6)
    L(cv, [(0, 10), (0, -55)], INK, 10)
    L(cv, [(0, 10), (45, 35)], INK, 10)
    for s in (-1, 1):
        L(cv, [(s * 70, 110), (s * 95, 150)], INK, 12)
    cv.restore()


def hourglass(cv, t=0):
    S(cv, rrect(-110, -150, 220, 30, 10), "#8a5a33")
    S(cv, rrect(-110, 120, 220, 30, 10), "#8a5a33")
    S(cv, poly([(-85, -120), (85, -120), (12, 0), (85, 120), (-85, 120), (-12, 0)]), "#dff3ff")
    k = (t * 0.4) % 1
    S(cv, poly([(-60 * (1 - k), -90 + 80 * k), (60 * (1 - k), -90 + 80 * k), (0, -5)]), "#ffcc33", 0)
    S(cv, poly([(-70, 118), (70, 118), (0, 118 - 80 * k)]), "#ffcc33", 0)


def calendar(cv, t=0):
    S(cv, rrect(-130, -120, 260, 250, 20), "#ffffff")
    S(cv, rrect(-130, -120, 260, 70, 20), "#e8412c")
    for x in (-70, 70):
        S(cv, rrect(x - 10, -145, 20, 50, 8), "#c9ccd2", 5)
    for r in range(3):
        for c in range(4):
            S(cv, rrect(-100 + c * 52, -30 + r * 50, 34, 34, 6), "#dfe7ee" if (r, c) != (1, 2) else "#ffd21f", 4)


def bed(cv, t=0):
    S(cv, rrect(-160, -60, 40, 200, 10), "#8a5a33")
    S(cv, rrect(-140, 20, 300, 70, 14), "#2f6fdc")
    S(cv, oval(-80, 0, 55, 32), "#ffffff", 7)
    S(cv, rrect(-140, 80, 300, 30, 8), "#8a5a33")
    txt(cv, "Z", 90, -40, 80, "#ffffff", INK, 8)
    txt(cv, "z", 140, -100, 56, "#ffffff", INK, 7)


def fire(cv, t=0):
    f = 1 + 0.07 * math.sin(t * 13)
    cv.save(); cv.scale(1, f)
    p = skia.Path()
    p.moveTo(0, 140); p.cubicTo(-160, 120, -120, -40, -50, -80); p.cubicTo(-40, -20, -10, -10, 0, -150)
    p.cubicTo(60, -80, 150, 0, 110, 90); p.cubicTo(90, 130, 50, 140, 0, 140)
    S(cv, p, "#ff7a1f")
    q = skia.Path()
    q.moveTo(0, 130); q.cubicTo(-80, 120, -60, 20, -10, -20); q.cubicTo(10, 30, 70, 40, 60, 90); q.cubicTo(50, 120, 30, 130, 0, 130)
    S(cv, q, "#ffd21f", 6)
    cv.restore()


def bomb(cv, t=0):
    S(cv, circle(-10, 30, 115), "#2b2b33")
    S(cv, rrect(30, -105, 60, 50, 10), "#3a3f4a")
    p = skia.Path(); p.moveTo(60, -105); p.cubicTo(80, -150, 120, -130, 130, -160)
    cv.drawPath(p, stroke("#8a5a33", 9))
    s = 1 + 0.3 * abs(math.sin(t * 15))
    S(cv, star_path(132, -162, 26 * s, 12 * s, 6), "#ffd21f", 5)
    hl(cv, -80, -20, 20, 40, 0.35)


def bolt(cv, t=0):
    S(cv, poly([(30, -160), (-90, 20), (-10, 20), (-40, 160), (90, -30), (10, -30), (50, -160)]), "#ffd21f")


def skull(cv, t=0):
    S(cv, oval(0, -30, 120, 115), "#ffffff")
    S(cv, rrect(-60, 50, 120, 80, 18), "#ffffff")
    for s in (-1, 1):
        S(cv, oval(s * 48, -25, 32, 36), INK, 0)
    S(cv, poly([(0, 25), (-15, 50), (15, 50)]), INK, 0)
    for x in (-30, 0, 30):
        L(cv, [(x, 90), (x, 130)], INK, 7)


def star(cv, t=0):
    cv.save(); cv.rotate(8 * math.sin(t * 3))
    S(cv, star_path(0, 0, 150, 70), "#ffd21f")
    hl(cv, -40, -60, 14, 40)
    cv.restore()


def thumbs_up(cv, t=0, down=False):
    cv.save()
    if down:
        cv.rotate(180)
    S(cv, rrect(-150, -10, 70, 150, 14), "#2f6fdc")
    p = skia.Path()
    p.moveTo(-80, 0); p.lineTo(-20, -60); p.lineTo(0, -150); p.cubicTo(50, -150, 50, -90, 40, -40)
    p.lineTo(120, -40); p.cubicTo(160, -40, 160, 10, 130, 20); p.cubicTo(160, 40, 150, 80, 120, 80)
    p.cubicTo(140, 110, 120, 140, 90, 140); p.lineTo(-80, 140); p.close()
    S(cv, p, "#ffcc9a")
    cv.restore()


def thumbs_down(cv, t=0):
    thumbs_up(cv, t, True)


def dumbbell(cv, t=0):
    cv.save(); cv.rotate(-20)
    S(cv, rrect(-110, -14, 220, 28, 10), "#8a929c")
    for s in (-1, 1):
        S(cv, rrect(s * 130 - 30, -80, 60, 160, 14), "#2b2b33")
        S(cv, rrect(s * 90 - 18, -55, 36, 110, 10), "#3a3f4a")
    cv.restore()


def football(cv, t=0):
    cv.save(); cv.rotate(t * 90)
    S(cv, circle(0, 0, 135), "#ffffff")
    S(cv, poly([(0, -45), (43, -14), (27, 37), (-27, 37), (-43, -14)]), INK, 0)
    for i in range(5):
        a = math.radians(-90 + i * 72)
        L(cv, [(48 * math.cos(a), 48 * math.sin(a)), (115 * math.cos(a), 115 * math.sin(a))], INK, 7)
    cv.restore()


def book(cv, t=0):
    S(cv, rrect(-130, -150, 260, 290, 16), "#2f6fdc")
    S(cv, rect(-130, -150, 36, 290), "#1f4fae", 6)
    S(cv, rrect(-60, -100, 150, 60, 8), "#ffffff", 6)
    S(cv, rect(-110, 120, 230, 20), "#ffffff", 6)


def pill(cv, t=0):
    cv.save(); cv.rotate(-35)
    S(cv, rrect(-140, -50, 140, 100, 50), "#e8412c")
    S(cv, rrect(-10, -50, 150, 100, 50), "#ffffff")
    cv.restore()
    hl(cv, -60, -40, 60, 12)


def syringe(cv, t=0):
    cv.save(); cv.rotate(-40)
    S(cv, rrect(-110, -32, 190, 64, 10), "#dff3ff")
    cv.drawPath(rect(-20, -26, 94, 52), fill("#5fbf6a"))
    S(cv, rect(-150, -6, 40, 12), "#8a929c", 5)
    S(cv, rect(-110, -50, 14, 100), "#8a929c", 5)
    L(cv, [(80, 0), (160, 0)], "#8a929c", 8)
    cv.restore()


def dna(cv, t=0):
    o = t * 3
    for k in range(14):
        y = -150 + k * 23
        a = o + k * 0.55
        x1, x2 = 70 * math.sin(a), -70 * math.sin(a)
        L(cv, [(x1, y), (x2, y)], "#c9ccd2", 7)
        S(cv, circle(x1, y, 14), "#2f6fdc", 5)
        S(cv, circle(x2, y, 14), "#e8412c", 5)


def envelope(cv, t=0):
    S(cv, rrect(-150, -100, 300, 200, 14), "#ffffff")
    L(cv, [(-148, -96), (0, 20), (148, -96)])
    S(cv, circle(120, -90, 34), "#e8412c", 6)
    txt(cv, "1", 120, -73, 44)


def package(cv, t=0):
    S(cv, poly([(-140, -60), (0, -120), (140, -60), (0, 0)]), "#e8b878")
    S(cv, poly([(-140, -60), (0, 0), (0, 150), (-140, 90)]), "#d9a35f")
    S(cv, poly([(140, -60), (0, 0), (0, 150), (140, 90)]), "#c48d4c")
    L(cv, [(-70, -90), (70, -30), (70, 40)], "#f2d6a8", 14)
    S(cv, rect(-110, 20, 70, 40), "#ffffff", 5)


def tshirt(cv, t=0, col="#2f6fdc"):
    S(cv, poly([(-60, -140), (-150, -90), (-110, -20), (-80, -40), (-80, 140), (80, 140), (80, -40), (110, -20),
                (150, -90), (60, -140), (30, -110), (-30, -110)]), col)


def jacket(cv, t=0):
    tshirt(cv, t, "#4b5a3a")
    L(cv, [(0, -110), (0, 140)], "#c9ccd2", 7)
    S(cv, rect(-80, 120, 160, 22), "#2c2f38", 6)
    S(cv, rect(-60, -40, 30, 10), "#f08a24", 4)


def sneaker(cv, t=0):
    S(cv, poly([(-150, 60), (-140, -40), (-60, -50), (20, 0), (140, 20), (160, 60)]), "#ffffff")
    S(cv, rrect(-160, 50, 330, 40, 16), "#e8412c")
    for x in (-60, -30, 0):
        L(cv, [(x, -30), (x + 15, 5)], INK, 6)


def sunglasses(cv, t=0):
    L(cv, [(-150, -20), (150, -20)], INK, 14)
    for s in (-1, 1):
        S(cv, rrect(s * 80 - 65, -30, 130, 80, 30), "#1d1b22")
        hl(cv, s * 80 - 45, -18, 40, 10, 0.5)


def ring(cv, t=0):
    cv.drawPath(circle(0, 40, 95), stroke(INK, 44))
    cv.drawPath(circle(0, 40, 95), stroke("#ffcc33", 26))
    S(cv, poly([(-50, -80), (50, -80), (70, -110), (0, -160), (-70, -110)]), "#bfe9ff")


def gift(cv, t=0):
    S(cv, rect(-130, -40, 260, 180), "#e8412c")
    S(cv, rect(-145, -80, 290, 50), "#ff5a45")
    S(cv, rect(-22, -80, 44, 220), "#ffd21f", 6)
    for s in (-1, 1):
        S(cv, oval(s * 45, -110, 45, 28), "#ffd21f", 6)


def xmas_tree(cv, t=0):
    S(cv, rect(-25, 110, 50, 40), "#8a5a33")
    for k, (w, y) in enumerate(((150, 120), (115, 40), (80, -40))):
        S(cv, poly([(-w, y), (w, y), (0, y - 110)]), "#2e9b4a")
    S(cv, star_path(0, -150, 30), "#ffd21f", 5)
    for x, y, c in ((-60, 90, "#e8412c"), (50, 70, "#2f6fdc"), (-20, 10, "#ffd21f"), (30, -50, "#e8412c")):
        S(cv, circle(x, y, 12), c, 4)


def document(cv, t=0):
    S(cv, poly([(-110, -150), (60, -150), (110, -100), (110, 150), (-110, 150)]), "#ffffff")
    S(cv, poly([(60, -150), (60, -100), (110, -100)]), "#dfe7ee", 6)
    for y in (-90, -50, -10, 30):
        L(cv, [(-75, y), (70, y)], "#9aa3ad", 9)
    S(cv, circle(50, 95, 32), "#e8412c", 6)


def stamp(cv, t=0):
    S(cv, rrect(-140, -60, 280, 120, 14), "#ffffff", 0)
    cv.drawPath(rrect(-140, -60, 280, 120, 14), stroke("#e8412c", 12))
    txt(cv, "REFUSÉ", 0, 24, 64, "#e8412c")


def handcuffs(cv, t=0):
    for s in (-1, 1):
        cv.drawPath(circle(s * 75, 30, 65), stroke(INK, 40))
        cv.drawPath(circle(s * 75, 30, 65), stroke("#c9ccd2", 24))
    L(cv, [(-15, -30), (15, -30)], "#8a929c", 14)


def gavel(cv, t=0):
    a = -20 + 25 * max(0, math.sin(t * 6))
    S(cv, rrect(-130, 100, 200, 40, 10), "#8a5a33")
    cv.save(); cv.translate(40, 40); cv.rotate(a)
    S(cv, rrect(-20, -30, 160, 26, 10), "#a8703c")
    S(cv, rrect(-70, -90, 70, 140, 16), "#8a5a33")
    cv.restore()


def ballot(cv, t=0):
    S(cv, rrect(-130, -40, 260, 180, 14), "#2f6fdc")
    S(cv, rect(-70, -40, 140, 14), INK, 0)
    cv.save(); cv.translate(0, -60 + 20 * math.sin(t * 3)); cv.rotate(-6)
    S(cv, rect(-60, -80, 120, 90), "#ffffff", 6)
    L(cv, [(-30, -40), (-10, -20), (30, -60)], "#34b36b", 10)
    cv.restore()


def megaphone(cv, t=0):
    S(cv, poly([(-120, -40), (60, -120), (60, 120), (-120, 40)]), "#e8412c")
    S(cv, oval(60, 0, 30, 120), "#ffffff")
    S(cv, rrect(-150, -40, 40, 80, 12), "#3a3f4a")
    S(cv, rrect(-90, 40, 34, 70, 10), "#3a3f4a")
    for k in range(3):
        cv.drawPath(arc(100, 0, 60 + k * 30, 60 + k * 30, -30, 60), stroke(INK, 7))


def cigarette(cv, t=0):
    cv.save(); cv.rotate(-20)
    S(cv, rect(-150, -18, 220, 36), "#ffffff")
    S(cv, rect(-150, -18, 70, 36), "#f08a24", 6)
    S(cv, rect(70, -18, 26, 36), "#e8412c", 6)
    cv.restore()
    for k in range(2):
        p = skia.Path(); y = -60 - 30 * k
        p.moveTo(100, y); p.cubicTo(80, y - 30, 130, y - 50, 110, y - 80)
        cv.drawPath(p, stroke("#c9ccd2", 10))


def eye(cv, t=0):
    p = skia.Path()
    p.moveTo(-160, 0); p.quadTo(0, -150, 160, 0); p.quadTo(0, 150, -160, 0)
    S(cv, p, "#ffffff")
    S(cv, circle(15 * math.sin(t * 2), 0, 55), "#2f9b6a")
    S(cv, circle(15 * math.sin(t * 2), 0, 25), INK, 0)


def pencil(cv, t=0):
    cv.save(); cv.rotate(-45)
    S(cv, rect(-110, -28, 190, 56), "#ffcc33")
    S(cv, poly([(80, -28), (150, 0), (80, 28)]), "#ffe0b3")
    S(cv, poly([(130, -8), (150, 0), (130, 8)]), INK, 0)
    S(cv, rrect(-150, -28, 44, 56, 10), "#ff9ec7")
    cv.restore()


def drawing(cv, t=0):
    S(cv, rrect(-130, -140, 240, 270, 10), "#ffffff")
    S(cv, star_path(-10, -10, 70), "#2f6fdc", 7)
    cv.save(); cv.translate(80, 60); cv.scale(0.55, 0.55); pencil(cv, t); cv.restore()


def magnifier(cv, t=0):
    L(cv, [(50, 50), (140, 140)], INK, 34)
    L(cv, [(60, 60), (135, 135)], "#8a5a33", 18)
    S(cv, circle(-20, -20, 95), "#bfe9ff")
    cv.drawPath(circle(-20, -20, 95), stroke("#c9ccd2", 16))
    cv.drawPath(circle(-20, -20, 104), stroke(INK, OW))
    hl(cv, -70, -70, 16, 40)


def key(cv, t=0):
    cv.save(); cv.rotate(-30)
    S(cv, circle(-90, 0, 60), "#ffcc33")
    S(cv, circle(-90, 0, 22), "#ffffff", 6)
    S(cv, rect(-35, -16, 190, 32), "#ffcc33")
    S(cv, rect(100, 10, 20, 40), "#ffcc33", 6)
    S(cv, rect(130, 10, 20, 30), "#ffcc33", 6)
    cv.restore()


def lock(cv, t=0):
    cv.drawPath(arc(0, -40, 70, 80, 180, 180), stroke(INK, 40))
    cv.drawPath(arc(0, -40, 70, 80, 180, 180), stroke("#c9ccd2", 22))
    S(cv, rrect(-110, -40, 220, 180, 22), "#ffcc33")
    S(cv, circle(0, 30, 20), INK, 0)
    S(cv, rect(-8, 30, 16, 50), INK, 0)


def sun(cv, t=0):
    cv.save(); cv.rotate(t * 20)
    for i in range(12):
        a = math.radians(i * 30)
        S(cv, poly([(95 * math.cos(a - 0.15), 95 * math.sin(a - 0.15)), (150 * math.cos(a), 150 * math.sin(a)),
                    (95 * math.cos(a + 0.15), 95 * math.sin(a + 0.15))]), "#ffb21f", 6)
    cv.restore()
    S(cv, circle(0, 0, 95), "#ffd21f")


def rain(cv, t=0):
    for k, x in enumerate((-70, -10, 50, 100)):
        y = 60 + ((t * 300 + k * 40) % 90)
        L(cv, [(x, y), (x - 10, y + 30)], "#2f6fdc", 10)
    for x, y, r in ((-70, -30, 60), (0, -70, 75), (70, -30, 60)):
        S(cv, circle(x, y, r), "#c9d3dd", 7)
    S(cv, rrect(-130, -40, 260, 70, 35), "#c9d3dd", 7)


def rocket(cv, t=0):
    cv.save(); cv.rotate(35)
    fl = 1 + 0.2 * math.sin(t * 20)
    S(cv, poly([(-30, 100), (0, 100 + 70 * fl), (30, 100)]), "#ff7a1f", 6)
    for s in (-1, 1):
        S(cv, poly([(s * 45, 30), (s * 95, 110), (s * 45, 100)]), "#e8412c")
    p = skia.Path()
    p.moveTo(0, -160); p.cubicTo(70, -100, 60, 40, 50, 100); p.lineTo(-50, 100); p.cubicTo(-60, 40, -70, -100, 0, -160)
    S(cv, p, "#ffffff")
    S(cv, circle(0, -40, 26), "#4aa8ff", 6)
    cv.restore()


def shield(cv, t=0):
    p = skia.Path()
    p.moveTo(0, -150); p.lineTo(130, -100); p.cubicTo(130, 40, 70, 110, 0, 150)
    p.cubicTo(-70, 110, -130, 40, -130, -100); p.close()
    S(cv, p, "#2f6fdc")
    L(cv, [(-50, 0), (-10, 40), (60, -50)], "#ffffff", 18)


def helmet(cv, t=0):
    """knight helmet (Jeanne d'Arc, chevalier)"""
    p = skia.Path()
    p.moveTo(-100, 130); p.lineTo(-100, -40); p.cubicTo(-100, -150, 100, -150, 100, -40); p.lineTo(100, 130); p.close()
    S(cv, p, "#c9ccd2")
    S(cv, rect(-80, -30, 160, 24), INK, 0)
    for x in (-40, 0, 40):
        S(cv, rect(x - 6, 20, 12, 60), INK, 0)
    p2 = skia.Path(); p2.moveTo(0, -125); p2.cubicTo(30, -190, 90, -170, 120, -200)
    cv.drawPath(p2, stroke(INK, 30)); cv.drawPath(p2, stroke("#2f6fdc", 16))


def sword(cv, t=0):
    cv.save(); cv.rotate(40)
    S(cv, poly([(-16, -160), (0, -185), (16, -160), (16, 50), (-16, 50)]), "#dfe7ee")
    S(cv, rrect(-70, 50, 140, 26, 10), "#ffcc33")
    S(cv, rrect(-14, 76, 28, 70, 8), "#8a5a33")
    cv.restore()


def siren(cv, t=0):
    on = int(t * 6) % 2
    for k in range(3):
        a = math.radians(-150 + k * 60)
        L(cv, [(110 * math.cos(a), -10 + 110 * math.sin(a)), (150 * math.cos(a), -10 + 150 * math.sin(a))],
          "#e8412c" if on else "#2f6fdc", 12)
    S(cv, rrect(-130, 70, 260, 60, 14), "#3a3f4a")
    S(cv, arc(0, 70, 90, 120, 180, 180), "#e8412c" if on else "#2f6fdc")
    cv.drawPath(poly([(-90, 70), (90, 70)], close=False), stroke(INK, OW))


def group(cv, t=0):
    for x, y, col, s in ((-95, 20, "#8a63c9", 0.85), (95, 20, "#34b36b", 0.85), (0, 0, "#e8412c", 1.0)):
        cv.save(); cv.translate(x, y); cv.scale(s, s)
        S(cv, rrect(-70, 30, 140, 130, 60), col)
        S(cv, oval(0, -40, 50, 58), "#f6cfae")
        cv.restore()


def baby_bottle(cv, t=0):
    S(cv, poly([(-20, -160), (20, -160), (35, -110), (-35, -110)]), "#ffcc9a")
    S(cv, rrect(-60, -115, 120, 30, 10), "#ff9ec7")
    S(cv, rrect(-65, -85, 130, 230, 30), "#ffffff")
    cv.drawPath(rrect(-58, 0, 116, 138, 24), fill("#fff3d6"))
    for y in (-40, 0, 40):
        L(cv, [(20, y), (50, y)], "#9aa3ad", 6)


def dog(cv, t=0):
    w = 15 * math.sin(t * 12)
    L(cv, [(-110, 10), (-160, -40 + w)], INK, 30); L(cv, [(-110, 10), (-160, -40 + w)], "#a0652d", 16)
    S(cv, rrect(-130, -10, 200, 100, 46), "#a0652d")
    for x in (-110, -60, 20, 60):
        S(cv, rrect(x - 14, 60, 28, 80, 12), "#a0652d", 6)
    S(cv, oval(80, -60, 70, 62), "#a0652d")
    S(cv, poly([(40, -100), (30, -170), (80, -115)]), "#5a3a1a", 6)
    S(cv, poly([(110, -110), (140, -170), (135, -90)]), "#5a3a1a", 6)
    S(cv, oval(140, -40, 40, 28), "#d9a66a", 6)
    S(cv, circle(172, -48, 11), INK, 0)
    S(cv, circle(90, -70, 9), INK, 0)


def cat(cv, t=0):
    w = 15 * math.sin(t * 4)
    p = skia.Path(); p.moveTo(-90, 80); p.cubicTo(-170, 60, -150, -40, -130 + w, -60)
    cv.drawPath(p, stroke(INK, 30)); cv.drawPath(p, stroke("#f08a24", 16))
    S(cv, oval(-20, 60, 100, 80), "#f08a24")
    S(cv, circle(40, -50, 75), "#f08a24")
    for s in (-1, 1):
        S(cv, poly([(40 + s * 25, -110), (40 + s * 70, -150), (40 + s * 70, -80)]), "#f08a24", 6)
        S(cv, oval(40 + s * 28, -55, 10, 16), INK, 0)
    S(cv, poly([(30, -25), (50, -25), (40, -15)]), "#ff9ec7", 4)


def poop(cv, t=0):
    for w, y in ((150, 90), (110, 20), (70, -45)):
        S(cv, rrect(-w, y - 40, 2 * w, 80, 40), "#8a5a33")
    S(cv, poly([(-20, -80), (0, -140), (25, -80)]), "#8a5a33")
    for s in (-1, 1):
        S(cv, circle(s * 40, 15, 20), "#ffffff", 5)
        S(cv, circle(s * 40, 18, 9), INK, 0)


def question(cv, t=0):
    S(cv, circle(0, 0, 140), "#ffd21f")
    txt(cv, "?", 0, 78, 220, "#ffffff", INK, 12)


def exclam(cv, t=0):
    S(cv, circle(0, 0, 140), "#e8412c")
    txt(cv, "!", 0, 78, 220, "#ffffff", INK, 12)


def cross_mark(cv, t=0):
    S(cv, circle(0, 0, 140), "#e8412c")
    L(cv, [(-60, -60), (60, 60)], "#ffffff", 34); L(cv, [(60, -60), (-60, 60)], "#ffffff", 34)


def check_mark(cv, t=0):
    S(cv, circle(0, 0, 140), "#34b36b")
    L(cv, [(-65, 0), (-15, 55), (70, -55)], "#ffffff", 34)


def flag(cv, t=0, country="france"):
    spec = FLAGS.get(country, FLAGS["france"])
    W_, H_ = 260, 175
    cv.save()
    cv.translate(-110, -110)
    L(cv, [(0, 0), (0, 290)], INK, 20)
    L(cv, [(0, 0), (0, 290)], "#8a5a33", 8)
    path = skia.Path()
    ph = t * 4
    n = 12
    top = [(10 + i * W_ / n, 8 * math.sin(ph + i * 0.5)) for i in range(n + 1)]
    path.moveTo(*top[0])
    for q in top[1:]:
        path.lineTo(*q)
    for q in reversed(top):
        path.lineTo(q[0], q[1] + H_)
    path.close()
    cv.save(); cv.clipPath(path, doAntiAlias=True)
    kind, cols = spec[0], spec[1]
    if kind == "v":
        for i, c in enumerate(cols):
            cv.drawRect(skia.Rect.MakeXYWH(10 + i * W_ / len(cols), -20, W_ / len(cols) + 1, H_ + 40), fill(c))
    elif kind == "h":
        for i, c in enumerate(cols):
            cv.drawRect(skia.Rect.MakeXYWH(0, -20 + i * (H_ + 40) / len(cols), W_ + 20, (H_ + 40) / len(cols) + 1), fill(c))
    elif kind == "disc":
        cv.drawRect(skia.Rect.MakeXYWH(0, -20, W_ + 20, H_ + 40), fill(cols[0]))
        cv.drawPath(circle(10 + W_ * cols[2], H_ / 2, 48), fill(cols[1]))
    elif kind == "star":
        cv.drawRect(skia.Rect.MakeXYWH(0, -20, W_ + 20, H_ + 40), fill(cols[0]))
        cv.drawPath(star_path(10 + W_ * cols[2], H_ * cols[3], 44), fill(cols[1]))
    elif kind == "us":
        for i in range(7):
            cv.drawRect(skia.Rect.MakeXYWH(0, -20 + i * 30, W_ + 20, 15), fill("#d6362c"))
            cv.drawRect(skia.Rect.MakeXYWH(0, -5 + i * 30, W_ + 20, 15), fill("#ffffff"))
        cv.drawRect(skia.Rect.MakeXYWH(0, -20, 120, 100), fill("#24408e"))
    elif kind == "uk":
        cv.drawRect(skia.Rect.MakeXYWH(0, -20, W_ + 20, H_ + 40), fill("#24408e"))
        L(cv, [(0, -10), (W_ + 10, H_ + 10)], "#ffffff", 34); L(cv, [(0, H_ + 10), (W_ + 10, -10)], "#ffffff", 34)
        L(cv, [(0, -10), (W_ + 10, H_ + 10)], "#d6362c", 12); L(cv, [(0, H_ + 10), (W_ + 10, -10)], "#d6362c", 12)
        cv.drawRect(skia.Rect.MakeXYWH(0, H_ / 2 - 28, W_ + 20, 56), fill("#ffffff"))
        cv.drawRect(skia.Rect.MakeXYWH(W_ / 2 - 18, -20, 56, H_ + 40), fill("#ffffff"))
        cv.drawRect(skia.Rect.MakeXYWH(0, H_ / 2 - 16, W_ + 20, 32), fill("#d6362c"))
        cv.drawRect(skia.Rect.MakeXYWH(W_ / 2 - 6, -20, 32, H_ + 40), fill("#d6362c"))
    elif kind == "cuba":
        for i in range(5):
            cv.drawRect(skia.Rect.MakeXYWH(0, -20 + i * 43, W_ + 20, 43), fill("#24408e" if i % 2 == 0 else "#ffffff"))
        cv.drawPath(poly([(10, -20), (130, H_ / 2), (10, H_ + 20)]), fill("#d6362c"))
        cv.drawPath(star_path(50, H_ / 2, 24), fill("#ffffff"))
    elif kind == "cross":
        cv.drawRect(skia.Rect.MakeXYWH(0, -20, W_ + 20, H_ + 40), fill(cols[0]))
        cv.drawRect(skia.Rect.MakeXYWH(W_ / 2 - 15, H_ / 2 - 50, 50, 100), fill(cols[1]))
        cv.drawRect(skia.Rect.MakeXYWH(W_ / 2 - 40, H_ / 2 - 25, 100, 50), fill(cols[1]))
    elif kind == "crescent":
        cv.drawRect(skia.Rect.MakeXYWH(0, -20, W_ + 20, H_ + 40), fill(cols[0]))
        if len(cols) > 2:
            cv.drawRect(skia.Rect.MakeXYWH(0, -20, W_ / 2 + 10, H_ + 40), fill(cols[2]))
        cv.drawPath(circle(W_ / 2 + 10, H_ / 2, 50), fill(cols[1]))
        cv.drawPath(circle(W_ / 2 + 28, H_ / 2, 42), fill(cols[0] if len(cols) < 3 else "#ffffff"))
        cv.drawPath(star_path(W_ / 2 + 50, H_ / 2, 22), fill(cols[1]))
    cv.restore()
    cv.drawPath(path, stroke(INK, OW))
    cv.restore()


FLAGS = {
    "france": ("v", ["#24408e", "#ffffff", "#e8412c"]), "italie": ("v", ["#2e9b4a", "#ffffff", "#e8412c"]),
    "belgique": ("v", ["#1d1b22", "#ffd21f", "#e8412c"]), "irlande": ("v", ["#2e9b4a", "#ffffff", "#f08a24"]),
    "allemagne": ("h", ["#1d1b22", "#e8412c", "#ffcc33"]), "espagne": ("h", ["#d6362c", "#ffcc33", "#ffcc33", "#d6362c"]),
    "russie": ("h", ["#ffffff", "#24408e", "#e8412c"]), "pays-bas": ("h", ["#d6362c", "#ffffff", "#24408e"]),
    "portugal": ("disc", ["#2e9b4a", "#ffcc33", 0.38]), "bangladesh": ("disc", ["#1f7a4a", "#e8412c", 0.45]),
    "japon": ("disc", ["#ffffff", "#e8412c", 0.5]), "maroc": ("star", ["#d6362c", "#1f7a4a", 0.5, 0.5]),
    "chine": ("star", ["#e8412c", "#ffd21f", 0.2, 0.3]), "vietnam": ("star", ["#e8412c", "#ffd21f", 0.5, 0.5]),
    "senegal": ("v", ["#1f9b4a", "#ffd21f", "#e8412c"]), "mali": ("v", ["#1f9b4a", "#ffd21f", "#e8412c"]),
    "usa": ("us", []), "uk": ("uk", []), "cuba": ("cuba", []), "suisse": ("cross", ["#e8412c", "#ffffff"]),
    "turquie": ("crescent", ["#e8412c", "#ffffff"]), "algerie": ("crescent", ["#ffffff", "#e8412c", "#1f9b4a"]),
    "tunisie": ("crescent", ["#e8412c", "#ffffff"]), "bresil": ("disc", ["#2e9b4a", "#24408e", 0.5]),
    "ukraine": ("h", ["#2f6fdc", "#ffd21f"]), "pologne": ("h", ["#ffffff", "#e8412c"]),
}


def _flag_fn(country):
    def f(cv, t=0):
        flag(cv, t, country)
    return f


# =============================================================== registry
PICTOS = {
    "kebab": kebab, "sushi": sushi, "pizza": pizza, "burger": burger, "fries": fries, "can": can, "coffee": coffee,
    "beer": beer, "wine": wine, "baguette": baguette, "croissant": croissant, "cheese": cheese, "cake": cake,
    "apple": apple, "phone": phone, "phone_vibrate": phone_vibrate, "video_app": video_app, "laptop": laptop,
    "tv": tv, "gamepad": gamepad, "headphones": headphones, "camera": camera, "clapper": clapper, "popcorn": popcorn,
    "mic": mic, "music": music, "speaker": speaker, "banknotes": banknotes, "coins": coins, "wallet": wallet,
    "credit_card": credit_card, "piggy": piggy, "moneybag": moneybag, "receipt": receipt, "chart_up": chart_up,
    "chart_down": chart_down, "house": house, "building": building, "car": car, "plane": plane, "train": train,
    "suitcase": suitcase, "pin": pin, "globe": globe, "shop": shop, "gradcap": gradcap, "diploma": diploma,
    "hospital": hospital, "heart": heart, "broken_heart": broken_heart, "brain": brain, "bulb": bulb,
    "trophy": trophy, "medal": medal, "crown": crown, "alarm": alarm, "hourglass": hourglass, "calendar": calendar,
    "bed": bed, "fire": fire, "bomb": bomb, "bolt": bolt, "skull": skull, "star": star, "thumbs_up": thumbs_up,
    "thumbs_down": thumbs_down, "dumbbell": dumbbell, "football": football, "book": book, "pill": pill,
    "syringe": syringe, "dna": dna, "envelope": envelope, "package": package, "tshirt": tshirt, "jacket": jacket,
    "sneaker": sneaker, "sunglasses": sunglasses, "ring": ring, "gift": gift, "xmas_tree": xmas_tree,
    "document": document, "stamp": stamp, "handcuffs": handcuffs, "gavel": gavel, "ballot": ballot,
    "megaphone": megaphone, "cigarette": cigarette, "eye": eye, "pencil": pencil, "drawing": drawing,
    "magnifier": magnifier, "key": key, "lock": lock, "sun": sun, "rain": rain, "rocket": rocket, "shield": shield,
    "helmet": helmet, "sword": sword, "siren": siren, "group": group, "baby_bottle": baby_bottle, "dog": dog,
    "cat": cat, "poop": poop, "question": question, "exclam": exclam, "cross_mark": cross_mark,
    "check_mark": check_mark,
}
for _c in FLAGS:
    PICTOS["flag_" + _c] = _flag_fn(_c)

# background colour of the cutaway for each drawing family (so the drawing always pops)
INSERT_BG = ["#ffd21f", "#2f6fdc", "#34b36b", "#8a63c9", "#f08a24", "#ff7eb6", "#29b5c8", "#e8412c"]


def draw(cv, key, t=0.0):
    fn = PICTOS.get(key)
    if fn:
        fn(cv, t)


# =============================================================== French lexicon
# word (normalised: lowercase, no accent, no elided article) -> drawing. Multi-word expressions first.
PHRASES = [
    (("berger", "allemand"), "dog"), (("drapeau", "francais"), "flag_france"), (("jeanne", "d'arc"), "helmet"),
    (("jeanne", "darc"), "helmet"), (("carte", "bleue"), "credit_card"), (("carte", "bancaire"), "credit_card"),
    (("test", "adn"), "dna"), (("compte", "bancaire"), "piggy"), (("salle", "de", "sport"), "dumbbell"),
    (("pole", "emploi"), "document"), (("france", "travail"), "document"), (("fin", "du", "mois"), "calendar"),
    (("reseaux", "sociaux"), "video_app"), (("site", "chinois"), "package"), (("pere", "noel"), "gift"),
    (("repas", "de", "noel"), "xmas_tree"), (("coup", "de", "foudre"), "heart"), (("bonne", "idee"), "bulb"),
    (("premiere", "fois"), "star"), (("tout", "le", "monde"), "group"), (("son", "de", "rap"), "music"),
]

WORDS = {
    # food & drinks
    "kebab": "kebab", "kebabs": "kebab", "tacos": "kebab", "sandwich": "kebab", "sushi": "sushi", "sushis": "sushi",
    "pizza": "pizza", "pizzas": "pizza", "burger": "burger", "burgers": "burger", "hamburger": "burger",
    "mcdo": "burger", "frites": "fries", "coca": "can", "soda": "can", "canette": "can", "redbull": "can",
    "cafe": "coffee", "cafes": "coffee", "the": None, "biere": "beer", "bieres": "beer", "apero": "beer",
    "vin": "wine", "champagne": "wine", "pain": "baguette", "baguette": "baguette", "croissant": "croissant",
    "croissants": "croissant", "fromage": "cheese", "gateau": "cake", "anniversaire": "cake", "pomme": "apple",
    "manger": None, "repas": "pizza", "regime": "apple", "legumes": "apple", "bio": "apple",
    # tech
    "telephone": "phone", "portable": "phone", "smartphone": "phone", "iphone": "phone", "appelle": "phone",
    "appel": "phone", "sms": "phone", "texto": "phone", "vibre": "phone_vibrate", "notification": "phone_vibrate",
    "tiktok": "video_app", "instagram": "video_app", "insta": "video_app", "youtube": "video_app", "snap": "video_app",
    "snapchat": "video_app", "facebook": "video_app", "twitter": "video_app", "poste": "video_app",
    "video": "video_app", "videos": "video_app", "vues": "video_app", "abonnes": "video_app", "likes": "heart",
    "influenceur": "video_app", "influenceuse": "video_app", "story": "video_app", "live": "video_app",
    "ordinateur": "laptop", "ordi": "laptop", "pc": "laptop", "internet": "laptop", "site": "laptop",
    "google": "magnifier", "television": "tv", "tele": "tv", "netflix": "tv", "serie": "tv", "series": "tv",
    "console": "gamepad", "playstation": "gamepad", "jeux": "gamepad", "jeu": "gamepad", "gaming": "gamepad",
    "casque": "headphones", "photo": "camera", "photos": "camera", "selfie": "camera", "cinema": "clapper",
    "film": "clapper", "films": "clapper", "scarface": "clapper", "acteur": "clapper", "popcorn": "popcorn",
    "rap": "mic", "rappeur": "mic", "chante": "mic", "chanson": "music", "musique": "music", "son": None,
    "concert": "speaker", "soiree": "speaker", "fete": "speaker",
    # money
    "argent": "banknotes", "thunes": "banknotes", "fric": "banknotes", "billets": "banknotes", "cash": "banknotes",
    "salaire": "banknotes", "paie": "banknotes", "payer": "banknotes", "paye": "banknotes", "euros": "coins",
    "euro": "coins", "centimes": "coins", "pieces": "coins", "riche": "moneybag", "millionnaire": "moneybag",
    "millions": "moneybag", "fortune": "moneybag", "heritage": "moneybag", "portefeuille": "wallet",
    "carte": None, "economies": "piggy", "epargne": "piggy", "banque": "piggy", "credit": "credit_card",
    "dette": "receipt", "dettes": "receipt", "facture": "receipt", "factures": "receipt", "impots": "receipt",
    "loyer": "house", "forfait": "receipt", "abonnement": "receipt", "prelevement": "receipt", "amende": "receipt",
    "crypto": "chart_up", "bitcoin": "chart_up", "bourse": "chart_up", "investit": "chart_up",
    "investissement": "chart_up", "business": "chart_up", "entreprise": "building", "start-up": "rocket",
    "startup": "rocket", "faillite": "chart_down", "crise": "chart_down", "chomage": "chart_down",
    # places / transport
    "maison": "house", "appart": "building", "appartement": "building", "immeuble": "building", "hlm": "building",
    "voiture": "car", "bagnole": "car", "uber": "car", "taxi": "car", "permis": "car", "avion": "plane",
    "vacances": "plane", "voyage": "suitcase", "valise": "suitcase", "train": "train", "tgv": "train",
    "metro": "train", "boulot": "suitcase", "travail": "suitcase", "taf": "suitcase", "job": "suitcase",
    "ville": "pin", "village": "pin", "quartier": "pin", "monde": "globe", "planete": "globe", "pays": "globe",
    "magasin": "shop", "commercants": "shop", "commerce": "shop", "boutique": "shop", "supermarche": "shop",
    "courses": "shop", "ecole": "gradcap", "lycee": "gradcap", "fac": "gradcap", "universite": "gradcap",
    "etudes": "gradcap", "etudiant": "gradcap", "bac": "diploma", "diplome": "diploma", "master": "diploma",
    "hopital": "hospital", "urgences": "hospital", "medecin": "hospital", "docteur": "hospital",
    "malade": "pill", "medicament": "pill", "medicaments": "pill", "vaccin": "syringe", "piqure": "syringe",
    # symbols / feelings
    "amour": "heart", "amoureux": "heart", "amoureuse": "heart", "coeur": "heart", "aime": "heart",
    "copine": "heart", "copain": "heart", "mariage": "ring", "mariee": "ring", "bague": "ring",
    "rupture": "broken_heart", "divorce": "broken_heart", "largue": "broken_heart",
    "cerveau": "brain", "intelligent": "brain", "genie": "brain", "reflechit": "brain", "idee": "bulb",
    "propose": "bulb", "logo": "drawing", "dessin": "drawing", "dessine": "drawing", "gagne": "trophy",
    "victoire": "trophy", "champion": "trophy", "meilleur": "medal", "medaille": "medal", "roi": "crown",
    "reine": "crown", "patron": "crown", "reveil": "alarm", "reveils": "alarm", "heures": None,
    "attend": "hourglass", "attendre": "hourglass", "attente": "hourglass", "rendez-vous": "calendar",
    "calendrier": "calendar", "semaine": "calendar", "dort": "bed", "dormir": "bed", "rendort": "bed",
    "sieste": "bed", "feu": "fire", "incendie": "fire", "chaud": "fire", "bombe": "bomb",
    "explose": "bomb", "scandale": "bomb", "drame": "bomb", "electricite": "bolt", "energie": "bolt",
    "mort": "skull", "meurt": "skull", "danger": "skull", "star": "star", "celebre": "star", "fame": "star",
    "parfait": "star", "like": "thumbs_up", "sport": "dumbbell", "muscle": "dumbbell", "foot": "football", "football": "football", "match": "football", "livre": "book", "livres": "book",
    "lire": "book", "adn": "dna", "genetique": "dna", "mail": "envelope", "courrier": "envelope",
    "lettre": "envelope", "message": "envelope", "colis": "package", "commande": "package", "livraison": "package",
    "amazon": "package", "carton": "package", "fabrique": "package", "t-shirt": "tshirt", "vetements": "tshirt",
    "fringues": "tshirt", "bomber": "jacket", "veste": "jacket", "blouson": "jacket", "baskets": "sneaker",
    "lunettes": "sunglasses", "cadeau": "gift", "cadeaux": "gift", "noel": "xmas_tree", "papier": "document",
    "papiers": "document", "dossier": "document", "contrat": "document", "formulaire": "document",
    "cv": "document", "caf": "document", "administration": "stamp", "refuse": "stamp", "refusee": "stamp",
    "police": "siren", "flic": "siren", "flics": "siren", "gendarmes": "siren", "arrete": "handcuffs",
    "prison": "handcuffs", "juge": "gavel", "tribunal": "gavel", "proces": "gavel",
    "avocat": "gavel", "loi": "gavel", "vote": "ballot", "votes": "ballot", "election": "ballot",
    "elections": "ballot", "president": "crown", "politique": "ballot", "manif": "megaphone",
    "manifestation": "megaphone", "greve": "megaphone", "militant": "megaphone", "collectif": "megaphone",
    "reunion": "group", "membres": "group", "potes": "group", "amis": "group", "camarades": "group",
    "famille": "group", "clope": "cigarette", "cigarette": "cigarette", "fume": "cigarette", "regarde": "eye",
    "regardent": "eye", "observe": "eye", "ecrit": "pencil", "cherche": "magnifier",
    "enquete": "magnifier", "verifie": "magnifier", "cles": "key", "cle": "key", "jeunes": "group", "vieux": "group",
    "soleil": "sun", "ete": "sun", "plage": "sun", "pluie": "rain", "pleut": "rain", "succes": "rocket",
    "buzz": "rocket", "viral": "rocket", "securite": "shield", "protege": "shield", "patriote": "flag_france",
    "chevalier": "helmet", "guerre": "sword", "combat": "sword", "bebe": "baby_bottle", "enceinte": "baby_bottle",
    "chien": "dog", "chiens": "dog", "chat": "cat", "chats": "cat", "merde": "poop", "nul": "poop",
    "pourquoi": "question", "comment": None, "quoi": None, "jamais": "cross_mark", "interdit": "cross_mark",
    "accord": "check_mark", "valide": "check_mark",
    # social benefits / administration / work (frequent in these satires)
    "aides": "banknotes", "aide": "banknotes", "allocs": "banknotes", "allocations": "banknotes", "apl": "house",
    "rsa": "banknotes", "prime": "coins", "virement": "banknotes", "versement": "banknotes", "paiement": "banknotes",
    "cotise": "coins", "cotisations": "coins", "retraite": "piggy", "smic": "coins", "profiter": "moneybag",
    "deteste": "thumbs_down", "detestent": "thumbs_down", "hait": "thumbs_down", "adore": "heart",
    "travaille": "suitcase", "travaillent": "suitcase", "travailleurs": "suitcase", "bosse": "suitcase",
    "collegues": "group", "voisin": "house", "voisins": "house", "mois": "calendar", "lundi": "calendar",
    "mardi": "calendar", "mercredi": "calendar", "jeudi": "calendar", "vendredi": "calendar", "samedi": "calendar",
    "dimanche": "calendar", "surveille": "eye", "espace": "laptop", "suspendu": "stamp", "suspendue": "stamp",
    "justificatif": "document", "imprimer": "document", "imprime": "document", "document": "document",
    "publie": "video_app", "accuse": "exclam", "sourire": "heart", "solidaire": "heart", "critique": "megaphone",
    "critiques": "megaphone", "denoncer": "megaphone", "droit": "gavel", "droits": "gavel", "assiste": "poop",
    "assistes": "poop", "feignant": "bed", "feignants": "bed", "paresseux": "bed", "sujet": "question",
    # countries & nationalities
    "france": "flag_france", "francais": "flag_france", "francaise": "flag_france", "francaises": "flag_france",
    "drapeau": "flag_france", "italie": "flag_italie", "italien": "flag_italie", "italienne": "flag_italie",
    "belgique": "flag_belgique", "belge": "flag_belgique", "allemagne": "flag_allemagne",
    "allemand": "flag_allemagne", "espagne": "flag_espagne", "espagnol": "flag_espagne",
    "portugal": "flag_portugal", "portugais": "flag_portugal", "maroc": "flag_maroc", "marocain": "flag_maroc",
    "algerie": "flag_algerie", "algerien": "flag_algerie", "tunisie": "flag_tunisie", "tunisien": "flag_tunisie",
    "maghreb": "flag_maroc|flag_algerie|flag_tunisie", "afrique": "globe", "europe": "globe", "chine": "flag_chine", "chinois": "flag_chine", "japon": "flag_japon",
    "japonais": "flag_japon", "bangladesh": "flag_bangladesh", "amerique": "flag_usa", "americain": "flag_usa",
    "americaine": "flag_usa", "usa": "flag_usa", "etats-unis": "flag_usa", "angleterre": "flag_uk",
    "anglais": "flag_uk", "londres": "flag_uk", "cuba": "flag_cuba", "cubain": "flag_cuba", "suisse": "flag_suisse",
    "turquie": "flag_turquie", "turc": "flag_turquie", "senegal": "flag_senegal", "senegalais": "flag_senegal",
    "mali": "flag_mali", "bresil": "flag_bresil", "bresilien": "flag_bresil", "russie": "flag_russie",
    "russe": "flag_russie", "ukraine": "flag_ukraine", "pologne": "flag_pologne", "polonais": "flag_pologne",
    "irlande": "flag_irlande", "paris": "pin", "marseille": "pin", "lyon": "pin", "limoges": "pin",
    "toulouse": "pin", "bordeaux": "pin", "lille": "pin", "nantes": "pin", "nice": "pin", "strasbourg": "pin",
    "montpellier": "pin", "rennes": "pin", "dubai": "plane", "province": "pin", "banlieue": "building", "vietnam": "flag_vietnam", "immigre": "plane", "immigres": "plane",
    "migrants": "plane", "etranger": "globe", "etrangers": "globe",
}

# nationality adjectives that describe something else ("rap americain", "site chinois") keep the flag;
# words that are too vague alone are mapped to None above and never illustrated.


# =============================================================== sticker rendering
# The white die-cut rim + ink edge + hard shadow (a dilate filter, expensive) is computed once per
# drawing and size and cached as an image; the drawing itself stays live vector (animations).
_rims = {}


def _rim_image(key, base):
    ck = (key, round(base, 2))
    if ck in _rims:
        return _rims[ck]
    n = int(620 * base) + 8
    surf = skia.Surface(n, n)
    c = surf.getCanvas()
    c.clear(0)
    c.translate(n / 2, n / 2)
    c.scale(base, base)
    r = 11.0
    sil = skia.ColorFilters.Blend(C("#ffffff"), skia.BlendMode.kSrcIn)
    rim = skia.ImageFilters.ColorFilter(sil, skia.ImageFilters.Dilate(r, r))
    sh = skia.ImageFilters.ColorFilter(skia.ColorFilters.Blend(C("#1d1b22", 110), skia.BlendMode.kSrcIn),
                                       skia.ImageFilters.Offset(9, 12, rim))
    ink = skia.ImageFilters.ColorFilter(skia.ColorFilters.Blend(C("#1d1b22"), skia.BlendMode.kSrcIn),
                                        skia.ImageFilters.Dilate(r + 4, r + 4))
    c.saveLayer(skia.Rect.MakeLTRB(-300, -300, 300, 300),
                skia.Paint(ImageFilter=skia.ImageFilters.Merge([sh, ink, rim])))
    PICTOS[key](c, 0.3)
    c.restore()
    img = surf.makeImageSnapshot()
    _rims[ck] = (img, n)
    return _rims[ck]


def sticker(cv, key, x, y, s=1.0, rot=0.0, t=0.0, rim=True, base=None):
    """drawing with a white die-cut rim and a hard drop shadow (TikTok sticker look).
    base = size the rim is cached at (the scale the sticker is mostly shown at)."""
    if s <= 0.01 or key not in PICTOS:
        return
    base = base or s
    cv.save()
    cv.translate(x, y)
    cv.rotate(rot)
    if rim:
        img, n = _rim_image(key, base)
        k = s / base
        cv.save()
        cv.scale(k, k)
        cv.drawImageRect(img, skia.Rect.MakeXYWH(-n / 2, -n / 2, n, n),
                         skia.SamplingOptions(skia.FilterMode.kLinear), skia.Paint(AntiAlias=True))
        cv.restore()
    cv.scale(s, s)
    PICTOS[key](cv, t)
    cv.restore()
