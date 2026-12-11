"""Decors (backgrounds) and props, in the flat outlined house style.

World coordinates: the visible frame at camera zoom 1 is x 0..1080, y 0..1920. Decors are drawn
from x=-700 to 1780 so the camera can pan. Interiors: wall down to FLOOR_Y, white baseboard,
wooden floor below. Characters stand with their feet at FEET_Y.
"""
import math

import skia

from .gfx import (INK, OUT, C, circle, draw_text, fill, font, line, oval, poly, rect, rrect, shade, shape,
                  stroke, wrap)

FLOOR_Y = 1320.0
FEET_Y = 1372.0
X0, X1 = -700.0, 1780.0

# ------------------------------------------------------------------ palettes (measured on the refs)
WALLS = {
    "lilac":  ("#eadcf0", "#e2d0ea"),
    "pink":   ("#f3d9e6", "#ecccdc"),
    "mint":   ("#dcebdf", "#d0e3d4"),
    "cream":  ("#f3e6c8", "#ecdcb8"),
    "yellow": ("#f6dfa0", "#f0d48c"),
    "beige":  ("#efdcbf", "#e7d0ad"),
    "blue":   ("#d9e6f0", "#cddcea"),
    "navy":   ("#2a3566", "#25305d"),
    "night":  ("#1f2752", "#1b2249"),
    "peach":  ("#f6d9c4", "#efcdb5"),
    "sage":   ("#d8e2c8", "#ccd8b9"),
    "grey":   ("#e1e1e4", "#d6d6da"),
}
FLOORS = {"wood": ("#a9734a", "#8f5f3b"), "darkwood": ("#7d5235", "#6a442b"), "tile": ("#e9e5dc", "#d5d0c4"),
          "navy": ("#1d2448", "#161c3a"), "grey": ("#b9bcc4", "#a2a6b0"), "green": ("#7cbf5a", "#69a84b")}


# ------------------------------------------------------------------ backgrounds
def wall(cv, colors, pattern="stripes", t=0.0):
    a, b = colors
    cv.drawRect(skia.Rect.MakeLTRB(X0, -400, X1, FLOOR_Y), fill(a))
    if pattern == "stripes":
        w = 58
        x = X0
        i = 0
        while x < X1:
            if i % 2:
                cv.drawRect(skia.Rect.MakeLTRB(x, -400, x + w, FLOOR_Y), fill(b))
            x += w
            i += 1
    elif pattern == "dots":
        for yy in range(-380, int(FLOOR_Y), 70):
            off = 35 if (yy // 70) % 2 else 0
            for xx in range(int(X0), int(X1), 70):
                cv.drawPath(circle(xx + off, yy, 6), fill(b))
    elif pattern == "panels":
        for xx in range(int(X0), int(X1), 240):
            cv.drawPath(rrect(xx + 20, 700, 200, 520, 10), stroke(b, 6))
    # soft light pool + top darkening (the only gradients in the style)
    sh = skia.GradientShader.MakeRadial((540, 760), 900, [C("#ffffff", 70), C("#ffffff", 0)])
    cv.drawRect(skia.Rect.MakeLTRB(X0, -400, X1, FLOOR_Y), skia.Paint(Shader=sh, AntiAlias=True))
    sh2 = skia.GradientShader.MakeLinear([(0, -400), (0, 500)], [C("#000000", 40), C("#000000", 0)])
    cv.drawRect(skia.Rect.MakeLTRB(X0, -400, X1, 500), skia.Paint(Shader=sh2))


def floor(cv, kind="wood"):
    a, b = FLOORS.get(kind, FLOORS["wood"])
    cv.drawRect(skia.Rect.MakeLTRB(X0, FLOOR_Y, X1, 2400), fill(a))
    if kind in ("wood", "darkwood"):
        vx, vy = 540, FLOOR_Y - 900
        for i in range(-30, 31):
            x = 540 + i * 120
            p = poly([(vx + (x - vx) * (FLOOR_Y + 14 - vy) / (2400 - vy), FLOOR_Y + 14), (x, 2400)], close=False)
            cv.drawPath(p, stroke(b, 3, alpha=0.55))
        for yy in (FLOOR_Y + 80, FLOOR_Y + 210, FLOOR_Y + 400):
            cv.drawLine(X0, yy, X1, yy, stroke(b, 2, alpha=0.25))
    elif kind == "tile":
        for xx in range(int(X0), int(X1), 110):
            cv.drawLine(xx, FLOOR_Y, xx + (xx - 540) * 0.6, 2400, stroke(b, 3))
        for yy in (FLOOR_Y + 70, FLOOR_Y + 180, FLOOR_Y + 340, FLOOR_Y + 560):
            cv.drawLine(X0, yy, X1, yy, stroke(b, 3))
    sh = skia.GradientShader.MakeLinear([(0, FLOOR_Y), (0, 1950)], [C("#000000", 0), C("#000000", 60)])
    cv.drawRect(skia.Rect.MakeLTRB(X0, FLOOR_Y, X1, 2400), skia.Paint(Shader=sh))
    # baseboard
    cv.drawRect(skia.Rect.MakeLTRB(X0, FLOOR_Y - 16, X1, FLOOR_Y + 14), fill("#f7f4ee"))
    cv.drawLine(X0, FLOOR_Y - 16, X1, FLOOR_Y - 16, stroke(INK, 4))
    cv.drawLine(X0, FLOOR_Y + 14, X1, FLOOR_Y + 14, stroke(INK, 4))


def sky(cv, top="#7ec8f0", bottom="#cfeefc", horizon=1180):
    sh = skia.GradientShader.MakeLinear([(0, -400), (0, horizon)], [C(top), C(bottom)])
    cv.drawRect(skia.Rect.MakeLTRB(X0, -400, X1, 2400), skia.Paint(Shader=sh))


# ------------------------------------------------------------------ props
def p_plant(cv, x, y, s=1.0, **k):
    cv.save(); cv.translate(x, y); cv.scale(s, s)
    for ang, L in ((-38, 130), (-18, 160), (0, 175), (20, 155), (40, 125), (-55, 95), (58, 100)):
        a = math.radians(ang)
        tx, ty = math.sin(a) * L, -100 - math.cos(a) * L
        lf = skia.Path()
        lf.moveTo(0, -90)
        lf.quadTo(tx * 0.5 - 18, (ty - 90) / 2, tx, ty)
        lf.quadTo(tx * 0.5 + 18, (ty - 90) / 2, 0, -90)
        shape(cv, lf, "#4f9a3c" if ang % 20 else "#3f8530", 4)
    shape(cv, poly([(-48, -100), (48, -100), (36, 0), (-36, 0)]), "#c8673b")
    shape(cv, rrect(-54, -112, 108, 22, 5), "#b65a31", 5)
    cv.restore()


def p_window(cv, x, y, w=300, h=380, view="city", curtains="#c8364f", **k):
    """x,y = top-left."""
    if view == "night":
        cv.drawRect(skia.Rect.MakeXYWH(x, y, w, h), fill("#1b2350"))
        for i in range(14):
            sx, sy = x + (i * 97) % w, y + (i * 53) % (h * 0.6)
            cv.drawPath(circle(sx, sy, 2.5), fill("#ffffff", 0.8))
        shape(cv, circle(x + w * 0.72, y + h * 0.22, 26), "#f8f0c8", 0)
    else:
        sh = skia.GradientShader.MakeLinear([(0, y), (0, y + h)], [C("#8fd0f3"), C("#d6f0fb")])
        cv.drawRect(skia.Rect.MakeXYWH(x, y, w, h), skia.Paint(Shader=sh))
        shape(cv, oval(x + w * 0.3, y + h * 0.18, 40, 16), "#ffffff", 0)
        shape(cv, oval(x + w * 0.42, y + h * 0.14, 30, 16), "#ffffff", 0)
    if view in ("city", "night"):
        bx = x + 14
        for i, (bw, bh) in enumerate(((50, 190), (40, 260), (60, 150), (44, 230), (56, 180), (40, 120))):
            if bx + bw > x + w - 6:
                break
            col = "#c7d3e0" if view == "city" else "#2d376a"
            shape(cv, rect(bx, y + h - bh, bw, bh), col, 3)
            if view == "night":
                for wy in range(int(y + h - bh + 16), int(y + h - 10), 34):
                    cv.drawRect(skia.Rect.MakeXYWH(bx + 10, wy, 10, 12), fill("#ffd76a"))
            bx += bw + 8
    # frame + cross bars
    cv.drawRect(skia.Rect.MakeXYWH(x, y, w, h), stroke("#ffffff", 16))
    cv.drawRect(skia.Rect.MakeXYWH(x - 8, y - 8, w + 16, h + 16), stroke(INK, 5))
    cv.drawRect(skia.Rect.MakeXYWH(x + 8, y + 8, w - 16, h - 16), stroke(INK, 4))
    cv.drawLine(x + w / 2, y + 8, x + w / 2, y + h - 8, stroke("#ffffff", 12))
    cv.drawLine(x + 8, y + h * 0.45, x + w - 8, y + h * 0.45, stroke("#ffffff", 12))
    shape(cv, rect(x - 26, y + h + 6, w + 52, 22), "#f7f4ee", 5)
    if curtains:
        shape(cv, rrect(x - 50, y - 50, w + 100, 18, 9), "#7a4a2a", 5)
        for sd in (-1, 1):
            cx = x - 30 if sd < 0 else x + w + 30
            cp = skia.Path()
            cp.moveTo(cx - 28, y - 38); cp.lineTo(cx + 28, y - 38)
            cp.quadTo(cx + 18 - sd * 10, y + h * 0.6, cx + 30, y + h + 40)
            cp.lineTo(cx - 30, y + h + 40)
            cp.quadTo(cx - 18 - sd * 10, y + h * 0.6, cx - 28, y - 38)
            cp.close()
            shape(cv, cp, curtains)
            cv.drawLine(cx, y - 30, cx - sd * 4, y + h + 30, stroke(shade(curtains, 0.8), 4))


def p_bed(cv, x, y, w=420, color="#2c4da8", **k):
    """x = left, y = floor line."""
    shape(cv, rrect(x, y - 300, 40, 300, 10), "#8a5a33")
    shape(cv, rrect(x + w - 30, y - 200, 30, 200, 8), "#8a5a33")
    shape(cv, rect(x + 20, y - 120, w - 40, 70), "#8a5a33")
    shape(cv, oval(x + 110, y - 190, 80, 42), "#ffffff")
    shape(cv, rrect(x + 160, y - 200, w - 170, 150, 20), color)
    for i in range(1, 4):
        cv.drawLine(x + 160 + i * (w - 170) / 4, y - 190, x + 160 + i * (w - 170) / 4, y - 60,
                    stroke(shade(color, 0.85), 4))


def p_bed_blanket(cv, x, y, w=420, color="#2c4da8", **k):
    """blanket only (drawn over a sleeping head)."""
    shape(cv, rrect(x + 160, y - 200, w - 170, 150, 20), color)


def p_sofa(cv, x, y, w=440, color="#b5504a", **k):
    shape(cv, rrect(x, y - 260, w, 150, 26), shade(color, 0.92))
    shape(cv, rrect(x + 10, y - 150, w - 20, 100, 16), color)
    for i in range(2):
        shape(cv, rrect(x + 40 + i * (w - 80) / 2, y - 140, (w - 100) / 2, 60, 14), shade(color, 1.12), 5)
    for sd in (0, 1):
        shape(cv, rrect(x - 20 + sd * (w - 40), y - 190, 60, 150, 22), shade(color, 0.85))
    for sd in (0, 1):
        shape(cv, rect(x + 30 + sd * (w - 80), y - 50, 20, 40), "#4a2f20", 4)


def p_bookshelf(cv, x, y, w=200, h=560, **k):
    shape(cv, rect(x, y - h, w, h), "#8a5a33")
    cols = ["#d0402e", "#2f6fdc", "#f2b632", "#4b9a52", "#7d4bb3", "#e07a2f"]
    rows = 4
    for r in range(rows):
        sy = y - h + 20 + r * (h - 30) / rows
        sh_h = (h - 30) / rows - 16
        cv.drawRect(skia.Rect.MakeXYWH(x + 14, sy, w - 28, sh_h), fill("#5e3b21"))
        bx = x + 18
        i = r * 2
        while bx < x + w - 34:
            bw = 18 + (i * 7) % 12
            bh = sh_h - 4 - (i * 13) % 26
            shape(cv, rect(bx, sy + sh_h - bh, bw, bh), cols[i % len(cols)], 3)
            bx += bw + 3
            i += 1
        cv.drawLine(x + 10, sy + sh_h, x + w - 10, sy + sh_h, stroke(INK, 5))


def p_lamp(cv, x, y=0, **k):
    """hanging ceiling lamp (y = shade top)."""
    cv.drawLine(x, -400, x, y + 380, stroke(INK, 4))
    shape(cv, poly([(x - 50, y + 440), (x + 50, y + 440), (x + 28, y + 380), (x - 28, y + 380)]), "#f2c12e")


def p_floor_lamp(cv, x, y, **k):
    cv.drawLine(x, y, x, y - 520, stroke(INK, 10))
    cv.drawLine(x, y, x, y - 520, stroke("#5b5b63", 4))
    shape(cv, oval(x, y - 4, 50, 12), "#3c3c44", 5)
    shape(cv, poly([(x - 60, y - 520), (x + 60, y - 520), (x + 36, y - 610), (x - 36, y - 610)]), "#f2c12e")
    sh = skia.GradientShader.MakeRadial((x, y - 520), 260, [C("#fff4b0", 110), C("#fff4b0", 0)])
    cv.drawCircle(x, y - 520, 260, skia.Paint(Shader=sh, AntiAlias=True))


def p_frame(cv, x, y, w=220, h=170, art="mountain", **k):
    shape(cv, rect(x - 14, y - 14, w + 28, h + 28), "#8a5a33")
    cv.drawRect(skia.Rect.MakeXYWH(x, y, w, h), fill("#bfe3f5"))
    if art == "mountain":
        shape(cv, poly([(x + 10, y + h), (x + w * 0.38, y + h * 0.35), (x + w * 0.62, y + h)]), "#5c9a4f", 4)
        shape(cv, poly([(x + w * 0.4, y + h), (x + w * 0.7, y + h * 0.45), (x + w - 10, y + h)]), "#4c8a42", 4)
    cv.drawRect(skia.Rect.MakeXYWH(x, y, w, h), stroke(INK, 5))


def p_poster(cv, x, y, w=240, h=320, title="", color="#d33a2f", **k):
    shape(cv, rect(x, y, w, h), color)
    cx = x + w / 2
    cv.save(); cv.clipRect(skia.Rect.MakeXYWH(x, y, w, h))
    for i in range(16):
        a = i * math.pi / 8
        cv.drawPath(poly([(cx, y + h * 0.45), (cx + math.cos(a) * 400, y + h * 0.45 + math.sin(a) * 400),
                          (cx + math.cos(a + 0.18) * 400, y + h * 0.45 + math.sin(a + 0.18) * 400)]),
                    fill(shade(color, 0.88)))
    cv.restore()
    cv.drawRect(skia.Rect.MakeXYWH(x, y, w, h), stroke(INK, 6))
    cv.drawRect(skia.Rect.MakeXYWH(x - 8, y - 8, w + 16, h + 16), stroke("#ffffff", 6))
    if title:
        shape(cv, rect(x + 14, y + h - 70, w - 28, 50), "#ffffff", 4)
        f = font(min(30, (w - 50) / max(1, len(title)) * 1.7))
        draw_text(cv, title.upper(), cx, y + h - 34, f, color)
    for px, py in ((x + 6, y + 6), (x + w - 6, y + 6)):
        shape(cv, circle(px, py, 6), "#e8e8e8", 3)


def p_flag(cv, x, y, colors=("#2f4fa3", "#ffffff", "#d33a2f"), w=150, h=100, pole=False, **k):
    if pole:
        cv.drawLine(x - 6, y - 10, x - 6, y + 520, stroke(INK, 12))
        cv.drawLine(x - 6, y - 10, x - 6, y + 520, stroke("#c9a24a", 6))
    for i, c in enumerate(colors):
        cv.drawRect(skia.Rect.MakeXYWH(x + i * w / len(colors), y, w / len(colors), h), fill(c))
    cv.drawRect(skia.Rect.MakeXYWH(x, y, w, h), stroke(INK, 5))
    if not pole:
        cv.drawRect(skia.Rect.MakeXYWH(x - 8, y - 8, w + 16, h + 16), stroke("#ffffff", 8))


def p_desk(cv, x, y, w=420, color="#c8643a", **k):
    shape(cv, rect(x, y - 260, w, 40), shade(color, 0.85))
    shape(cv, rect(x + 20, y - 222, w - 40, 222), color)
    cv.drawLine(x + 40, y - 190, x + w - 40, y - 190, stroke(shade(color, 0.8), 4))


def p_table(cv, x, y, w=440, cloth="#f3b6bf", **k):
    shape(cv, rect(x, y - 250, w, 30), "#ffffff")
    cv.save()
    body = rect(x + 6, y - 222, w - 12, 150)
    cv.drawPath(body, fill("#ffffff"))
    cv.clipPath(body)
    for i in range(0, int(w), 44):
        cv.drawRect(skia.Rect.MakeXYWH(x + 14 + i, y - 222, 20, 150), fill(cloth))
    cv.restore()
    cv.drawPath(body, stroke(INK, OUT))
    for sd in (0, 1):
        shape(cv, rect(x + 40 + sd * (w - 100), y - 72, 20, 72), "#6a4027", 4)


def p_tv(cv, x, y, w=300, h=200, screen="#7fb6ff", label="", **k):
    shape(cv, rrect(x, y, w, h, 12), "#2b2b31")
    cv.drawRect(skia.Rect.MakeXYWH(x + 14, y + 14, w - 28, h - 28), fill(screen))
    if label:
        shape(cv, rect(x + 20, y + h - 60, w - 40, 34), "#d33a2f", 0)
        draw_text(cv, label.upper(), x + w / 2, y + h - 34, font(22), "#ffffff")


def p_clock(cv, x, y, r=46, t=0.0, **k):
    shape(cv, circle(x, y, r), "#ffffff")
    a = t * 0.8
    cv.drawLine(x, y, x + math.sin(a) * r * 0.7, y - math.cos(a) * r * 0.7, stroke(INK, 5))
    cv.drawLine(x, y, x + r * 0.45, y, stroke(INK, 6))
    cv.drawPath(circle(x, y, 5), fill(INK))


def p_speaker(cv, x, y, w=120, h=200, label="", **k):
    shape(cv, rrect(x, y - h, w, h, 10), "#2b2b31")
    shape(cv, circle(x + w / 2, y - h * 0.32, w * 0.3), "#55575e", 5)
    shape(cv, circle(x + w / 2, y - h * 0.32, w * 0.1), "#1d1b22", 3)
    shape(cv, circle(x + w / 2, y - h * 0.75, w * 0.15), "#55575e", 4)
    if label:
        shape(cv, rrect(x + 14, y - h - 34, w - 28, 40, 6), "#f5c542", 4)
        draw_text(cv, label.upper(), x + w / 2, y - h - 4, font(24), INK)


def p_rug(cv, x, y, rx=380, ry=70, color="#c23b30", **k):
    shape(cv, oval(x, y, rx, ry), color, 5)
    p = oval(x, y, rx - 30, ry - 16)
    dash = skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, Color=C("#f2c94c"), StrokeWidth=5,
                      PathEffect=skia.DashPathEffect.Make([26, 18], 0))
    cv.drawPath(p, dash)


def p_door(cv, x, y, w=220, h=470, color="#8a5a33", **k):
    shape(cv, rect(x, y - h, w, h), color)
    shape(cv, rect(x + 26, y - h + 30, w - 52, h * 0.4), shade(color, 0.9), 4)
    shape(cv, rect(x + 26, y - h * 0.5, w - 52, h * 0.4), shade(color, 0.9), 4)
    shape(cv, circle(x + w - 30, y - h * 0.5, 11), "#f2c12e", 4)


def p_fridge(cv, x, y, **k):
    shape(cv, rrect(x, y - 520, 210, 520, 16), "#f4f6f8")
    cv.drawLine(x, y - 340, x + 210, y - 340, stroke(INK, 5))
    for yy in (y - 420, y - 250):
        shape(cv, rrect(x + 170, yy, 14, 70, 6), "#9aa3ad", 3)


def p_counter(cv, x, y, w=600, color="#e9e2d2", **k):
    shape(cv, rect(x, y - 300, w, 30), "#8a5a33")
    shape(cv, rect(x + 10, y - 270, w - 20, 270), color)
    for i in range(int(w // 150)):
        shape(cv, rect(x + 30 + i * 150, y - 240, 120, 200), shade(color, 0.95), 4)


def p_laptop(cv, x, y, w=220, screen="#7fb6ff", **k):
    shape(cv, rrect(x, y - 150, w, 140, 8), "#3a3d45")
    cv.drawRect(skia.Rect.MakeXYWH(x + 12, y - 138, w - 24, 116), fill(screen))
    shape(cv, rrect(x - 20, y - 14, w + 40, 18, 6), "#9aa3ad", 5)


def p_cat(cv, x, y, color="#ee9a3d", **k):
    shape(cv, oval(x, y - 34, 52, 34), color)
    shape(cv, circle(x - 34, y - 70, 30), color)
    for sd in (-1, 1):
        shape(cv, poly([(x - 34 + sd * 22, y - 86), (x - 34 + sd * 26, y - 120), (x - 34 + sd * 6, y - 96)]), color, 5)
    for sd in (-1, 1):
        cv.drawPath(circle(x - 34 + sd * 11, y - 72, 4), fill(INK))
    cv.drawPath(poly([(x - 40, y - 58), (x - 34, y - 54), (x - 28, y - 58)], close=False), stroke(INK, 3))
    tail = skia.Path()
    tail.moveTo(x + 46, y - 30); tail.quadTo(x + 90, y - 40, x + 80, y - 90)
    cv.drawPath(tail, stroke(INK, 18)); cv.drawPath(tail, stroke(color, 9))


def p_tree(cv, x, y, s=1.0, **k):
    shape(cv, rect(x - 22 * s, y - 260 * s, 44 * s, 260 * s), "#8a5a33")
    for dx, dy, r in ((-70, -330, 95), (70, -330, 95), (0, -420, 115), (0, -290, 90)):
        shape(cv, circle(x + dx * s, y + dy * s, r * s), "#5aa64a")


def p_palm(cv, x, y, h=700, **k):
    tr = skia.Path()
    tr.moveTo(x - 16, y); tr.quadTo(x + 10, y - h * 0.5, x + 40, y - h); tr.lineTo(x + 60, y - h)
    tr.quadTo(x + 34, y - h * 0.5, x + 16, y); tr.close()
    shape(cv, tr, "#9a6a3c")
    tx, ty = x + 50, y - h
    for ang in (-160, -125, -60, -20, 15, 200):
        a = math.radians(ang)
        lx, ly = tx + math.cos(a) * 230, ty + math.sin(a) * 120 + 60
        lf = skia.Path()
        lf.moveTo(tx, ty); lf.quadTo((tx + lx) / 2, ty - 70, lx, ly); lf.quadTo((tx + lx) / 2, ty - 20, tx, ty)
        shape(cv, lf, "#3f9a46", 5)


def p_building(cv, x, y, w=320, h=900, color="#f4efe6", windows="#8cc8ec", **k):
    shape(cv, rect(x, y - h, w, h), color)
    for r in range(int((h - 140) // 160)):
        for c in range(int((w - 40) // 120)):
            shape(cv, rect(x + 40 + c * 120, y - h + 60 + r * 160, 80, 100), windows, 5)


def p_shopfront(cv, x, y, w=620, sign="", color="#d33a2f", stripe="#f5c542", **k):
    shape(cv, rect(x, y - 700, w, 700), "#f3e6c8")
    shape(cv, rect(x - 10, y - 700, w + 20, 90), color)
    if sign:
        draw_text(cv, sign.upper(), x + w / 2, y - 640, font(54), "#f5c542", INK, 8)
    # striped awning
    aw = skia.Path(); aw.addRect(skia.Rect.MakeXYWH(x - 30, y - 600, w + 60, 90))
    cv.save(); cv.clipPath(aw)
    for i in range(0, int(w + 60), 60):
        cv.drawPath(poly([(x - 30 + i, y - 600), (x + i, y - 600), (x - 20 + i, y - 510), (x - 50 + i, y - 510)]), fill(stripe))
    cv.restore()
    cv.drawRect(skia.Rect.MakeXYWH(x - 30, y - 600, w + 60, 90), fill(color, 0.0))
    cv.drawRect(skia.Rect.MakeXYWH(x - 30, y - 600, w + 60, 90), stroke(INK, OUT))
    for i in range(int((w + 60) // 60)):
        cv.drawPath(circle(x - 30 + i * 60 + 30, y - 508, 30), fill(stripe if i % 2 else color))
    cv.drawRect(skia.Rect.MakeXYWH(x - 31, y - 540, w + 62, 32), fill("#f3e6c8"))
    shape(cv, rect(x + 40, y - 440, 200, 440), "#5e3b21")
    shape(cv, rect(x + w - 280, y - 440, 230, 260), "#8cc8ec")


def p_car(cv, x, y, color="#d33a2f", **k):
    body = skia.Path()
    body.moveTo(x - 260, y - 60); body.lineTo(x - 250, y - 160); body.lineTo(x - 140, y - 170)
    body.lineTo(x - 80, y - 260); body.lineTo(x + 110, y - 260); body.lineTo(x + 180, y - 170)
    body.lineTo(x + 260, y - 150); body.lineTo(x + 265, y - 60); body.close()
    shape(cv, body, color)
    shape(cv, poly([(x - 60, y - 240), (x + 10, y - 240), (x + 10, y - 175), (x - 110, y - 175)]), "#bfe3f5", 5)
    shape(cv, poly([(x + 30, y - 240), (x + 100, y - 240), (x + 150, y - 175), (x + 30, y - 175)]), "#bfe3f5", 5)
    for wx in (x - 150, x + 160):
        shape(cv, circle(wx, y - 50, 52), "#2b2b31")
        shape(cv, circle(wx, y - 50, 22), "#c9ced6", 4)


def p_board(cv, x, y, w=520, h=300, text="", **k):
    shape(cv, rect(x - 16, y - 16, w + 32, h + 32), "#8a5a33")
    cv.drawRect(skia.Rect.MakeXYWH(x, y, w, h), fill("#2f5d46"))
    if text:
        draw_text(cv, text, x + w / 2, y + h / 2 + 16, font(44, "Poppins-700"), "#f4f4f4")


def p_cross(cv, x, y, s=1.0, **k):
    shape(cv, rrect(x - 50 * s, y - 50 * s, 100 * s, 100 * s, 10), "#ffffff", 5)
    shape(cv, poly([(x - 12 * s, y - 36 * s), (x + 12 * s, y - 36 * s), (x + 12 * s, y - 12 * s), (x + 36 * s, y - 12 * s),
                    (x + 36 * s, y + 12 * s), (x + 12 * s, y + 12 * s), (x + 12 * s, y + 36 * s), (x - 12 * s, y + 36 * s),
                    (x - 12 * s, y + 12 * s), (x - 36 * s, y + 12 * s), (x - 36 * s, y - 12 * s), (x - 12 * s, y - 12 * s)]), "#3bb54a", 4)


def p_spotlights(cv, x=540, y=0, n=4, t=0.0, **k):
    for i in range(n):
        bx = x - 900 + i * 600 + 60 * math.sin(t * 0.5 + i)
        p = poly([(bx - 30, -300), (bx + 30, -300), (bx + 260, FLOOR_Y), (bx - 140, FLOOR_Y)])
        cv.drawPath(p, fill("#ffffff", 0.10))


def p_bokeh(cv, t=0.0, **k):
    cols = ["#e85d75", "#5d8de8", "#e8c95d", "#b05de8", "#5de8b5"]
    for i in range(14):
        x = (i * 173) % 1300 - 100 + 40 * math.sin(t * 0.7 + i)
        y = (i * 311) % 1100 + 100 + 30 * math.cos(t * 0.6 + i * 1.3)
        a = 0.25 + 0.15 * math.sin(t * 2 + i)
        cv.drawPath(circle(x, y, 70 + (i % 3) * 20), fill(cols[i % len(cols)], a))


def p_sun(cv, x, y, r=110, **k):
    cv.drawPath(circle(x, y, r * 1.5), fill("#fde68a", 0.5))
    shape(cv, circle(x, y, r), "#f8d24a", 0)


def p_sea(cv, y=1050, t=0.0, **k):
    cv.drawRect(skia.Rect.MakeLTRB(X0, y, X1, y + 140), fill("#2f7fd0"))
    for i in range(30):
        xx = X0 + i * 90 + (t * 20) % 90
        cv.drawPath(poly([(xx, y + 40 + (i % 3) * 30), (xx + 20, y + 32 + (i % 3) * 30), (xx + 40, y + 40 + (i % 3) * 30)],
                         close=False), stroke("#ffffff", 4, alpha=0.6))


def p_sand(cv, y=1190, **k):
    cv.drawRect(skia.Rect.MakeLTRB(X0, y, X1, 2400), fill("#f1dcaa"))
    cv.drawLine(X0, y, X1, y, stroke(INK, 4))


def p_street(cv, y=FLOOR_Y, **k):
    cv.drawRect(skia.Rect.MakeLTRB(X0, y, X1, y + 120), fill("#cfcfd4"))
    cv.drawLine(X0, y, X1, y, stroke(INK, 5))
    for xx in range(int(X0), int(X1), 140):
        cv.drawLine(xx, y, xx - 30, y + 120, stroke("#b3b3ba", 4))
    cv.drawRect(skia.Rect.MakeLTRB(X0, y + 120, X1, 2400), fill("#55565e"))
    cv.drawLine(X0, y + 120, X1, y + 120, stroke(INK, 5))
    for xx in range(int(X0), int(X1), 260):
        cv.drawRect(skia.Rect.MakeXYWH(xx, y + 380, 140, 18), fill("#f4f4f4"))


def p_grass(cv, y=FLOOR_Y, **k):
    cv.drawRect(skia.Rect.MakeLTRB(X0, y, X1, 2400), fill("#86c65e"))
    cv.drawLine(X0, y, X1, y, stroke(INK, 5))
    for i in range(60):
        xx = X0 + i * 45
        yy = y + 40 + (i * 97) % 500
        cv.drawPath(poly([(xx, yy), (xx + 6, yy - 18), (xx + 12, yy)], close=False), stroke("#5d9c3d", 4))


def p_bench(cv, x, y, **k):
    shape(cv, rect(x, y - 150, 300, 26), "#8a5a33")
    shape(cv, rect(x, y - 100, 300, 26), "#8a5a33")
    for sd in (0, 1):
        shape(cv, rect(x + 20 + sd * 240, y - 76, 20, 76), "#3c3c44", 4)


def p_cloud(cv, x, y, s=1.0, **k):
    p = skia.Path()
    for dx, dy, r in ((0, 0, 50), (50, -20, 60), (110, 0, 48), (60, 18, 50)):
        p.addCircle(x + dx * s, y + dy * s, r * s)
    cv.drawPath(p, fill("#ffffff"))


def p_calendar(cv, x, y, text="2026", head="CALENDRIER", w=200, h=220, **k):
    shape(cv, rect(x, y, w, h), "#ffffff")
    shape(cv, rect(x, y, w, 56), "#d33a2f")
    draw_text(cv, head.upper(), x + w / 2, y + 38, font(24), "#ffffff")
    draw_text(cv, text, x + w / 2, y + h - 50, font(64), INK)
    for sd in (0.3, 0.7):
        shape(cv, rrect(x + w * sd - 6, y - 16, 12, 30, 6), "#9aa3ad", 3)


def p_digital_clock(cv, x, y, text="22:00", w=210, h=90, **k):
    shape(cv, rrect(x, y, w, h, 14), "#1d1b22", 5)
    draw_text(cv, text, x + w / 2, y + h * 0.72, font(h * 0.62), "#ff3b30")


def p_alarm(cv, x, y, text="07:00", **k):
    for sd in (-1, 1):
        shape(cv, circle(x + 90 + sd * 80, y - 140, 22), "#f2c12e", 5)
    shape(cv, rrect(x, y - 140, 180, 130, 18), "#2f62c9")
    shape(cv, rrect(x + 16, y - 120, 148, 70, 8), "#1d1b22", 4)
    draw_text(cv, text, x + 90, y - 68, font(44), "#ff3b30")


def p_nightstand(cv, x, y, **k):
    shape(cv, rect(x, y - 170, 160, 170), "#8a5a33")
    cv.drawLine(x, y - 90, x + 160, y - 90, stroke(INK, 4))
    shape(cv, circle(x + 80, y - 128, 7), "#f2c12e", 3)


def p_chair(cv, x, y, color="#c23b30", **k):
    shape(cv, rrect(x - 70, y - 380, 140, 200, 20), color)
    shape(cv, rect(x - 80, y - 200, 160, 34), shade(color, 0.85))
    for sd in (-1, 1):
        shape(cv, rect(x + sd * 60 - 8, y - 170, 16, 170), "#4a2f20", 4)


def p_mirror(cv, x, y, w=220, h=480, **k):
    shape(cv, rrect(x, y - h, w, h, w / 2), "#c8913a")
    p = rrect(x + 18, y - h + 18, w - 36, h - 36, (w - 36) / 2)
    cv.drawPath(p, fill("#cfe8f2"))
    cv.drawPath(p, stroke(INK, 5))
    for i in range(3):
        cv.drawLine(x + 50 + i * 30, y - h + 90 + i * 20, x + 90 + i * 30, y - h + 50 + i * 20, stroke("#ffffff", 6))


def p_whiteboard(cv, x, y, w=560, h=330, text="", **k):
    shape(cv, rect(x, y, w, h), "#fafafa")
    cv.drawRect(skia.Rect.MakeXYWH(x - 10, y - 10, w + 20, h + 20), stroke("#9aa3ad", 8))
    if text:
        for i, ln in enumerate(wrap(text, font(44, "Poppins-700"), w - 60)[:4]):
            draw_text(cv, ln, x + w / 2, y + 80 + i * 56, font(44, "Poppins-700"), "#2f5fb3")


def p_trophy(cv, x, y, **k):
    shape(cv, poly([(x - 50, y - 200), (x + 50, y - 200), (x + 30, y - 120), (x - 30, y - 120)]), "#f2c12e")
    shape(cv, rect(x - 10, y - 120, 20, 60), "#e0a91f", 4)
    shape(cv, rect(x - 45, y - 60, 90, 60), "#8a5a33")


def p_dog(cv, x, y, color="#a86a32", dark="#3b2a20", **k):
    """German-shepherd style dog sitting, facing the camera."""
    shape(cv, oval(x, y - 70, 62, 72), color)
    shape(cv, oval(x, y - 60, 30, 50), "#e8c48c", 4)
    for sd in (-1, 1):
        shape(cv, oval(x + sd * 34, y - 12, 22, 14), color, 5)
    shape(cv, circle(x, y - 170, 52), color)
    p = skia.Path(); p.addCircle(x, y - 186, 40)
    cv.save(); cv.clipPath(circle(x, y - 170, 52), doAntiAlias=True); cv.drawPath(p, fill(dark)); cv.restore()
    cv.drawPath(circle(x, y - 170, 52), stroke(INK, OUT))
    for sd in (-1, 1):
        shape(cv, poly([(x + sd * 18, y - 208), (x + sd * 46, y - 262), (x + sd * 50, y - 196)]), dark, 5)
    shape(cv, oval(x, y - 146, 26, 20), "#e8c48c", 4)
    shape(cv, oval(x, y - 156, 9, 6), INK, 0)
    for sd in (-1, 1):
        shape(cv, circle(x + sd * 20, y - 180, 8), "#ffffff", 3)
        cv.drawPath(circle(x + sd * 20, y - 179, 3.5), fill(INK))


def p_stairs(cv, x, y, w=620, steps=9, color="#c9a27a", **k):
    """staircase rising to the right, with railing."""
    sh = 64
    pts = [(x, y)]
    for i in range(steps):
        pts += [(x + i * w / steps, y - (i + 1) * sh), (x + (i + 1) * w / steps, y - (i + 1) * sh)]
    pts += [(x + w, y)]
    shape(cv, poly(pts), color)
    for i in range(steps):
        cv.drawLine(x + i * w / steps, y - (i + 1) * sh + 14, x + (i + 1) * w / steps, y - (i + 1) * sh + 14,
                    stroke(shade(color, 0.8), 4))
    for i in range(0, steps, 2):
        bx = x + (i + 0.5) * w / steps
        cv.drawLine(bx, y - (i + 1) * sh, bx, y - (i + 1) * sh - 150, stroke(INK, 6))
    cv.drawLine(x, y - 150, x + w, y - steps * sh - 150, stroke(INK, 18))
    cv.drawLine(x, y - 150, x + w, y - steps * sh - 150, stroke("#8a5a33", 10))


def p_sign(cv, x, y, text="", color="#2f62c9", w=None, **k):
    f = font(46)
    w = w or f.measureText(text.upper()) + 60
    shape(cv, rect(x - w / 2, y, w, 80), color)
    draw_text(cv, text.upper(), x, y + 56, f, "#ffffff")


PROPS = {k[2:]: v for k, v in globals().items() if k.startswith("p_")}


# ------------------------------------------------------------------ decor presets
def _room(cv, colors, flr="wood", pattern="stripes"):
    wall(cv, colors, pattern)
    floor(cv, flr)


DECORS = {}


def decor(name):
    def deco(fn):
        DECORS[name] = fn
        return fn
    return deco


BED_X = 560.0
BED_HEAD = (BED_X + 112, FLOOR_Y - 150)


@decor("bedroom")
def d_bedroom(cv, t, o):
    _room(cv, WALLS[o.get("wall", "lilac")])
    p_window(cv, -420, 300, view=o.get("view", "city"))
    p_poster(cv, 610, 380, w=230, h=300, title=o.get("poster", ""), color=o.get("poster_color", "#2f6fdc"))
    p_plant(cv, 70, FLOOR_Y + 40)
    p_nightstand(cv, 1000, FLOOR_Y + 10)
    p_alarm(cv, 990, FLOOR_Y - 160, text=o.get("clock", "07:00"))
    p_bed(cv, BED_X, FLOOR_Y + 60, color=o.get("bed", "#2c4da8"))


@decor("living")
def d_living(cv, t, o):
    _room(cv, WALLS[o.get("wall", "yellow")])
    p_lamp(cv, 540, 0)
    p_window(cv, 820, 250, view=o.get("view", "city"))
    p_bookshelf(cv, -60, FLOOR_Y)
    p_plant(cv, 40, FLOOR_Y - 560)
    p_flag(cv, 360, 360, colors=o.get("flag_colors", ("#2f4fa3", "#ffffff", "#d33a2f"))) if o.get("flag") else None
    p_sofa(cv, 660, FLOOR_Y + 40)
    p_cat(cv, 1000, FLOOR_Y - 225) if o.get("cat", True) else None
    p_rug(cv, 540, 1700)


@decor("kitchen")
def d_kitchen(cv, t, o):
    _room(cv, WALLS[o.get("wall", "beige")], "tile", pattern="dots")
    p_lamp(cv, 540, 120)
    p_frame(cv, 760, 360)
    p_clock(cv, 170, 470, t=t)
    p_fridge(cv, -330, FLOOR_Y + 10)


@decor("office")
def d_office(cv, t, o):
    _room(cv, WALLS[o.get("wall", "cream")], "darkwood", pattern="panels")
    p_window(cv, -320, 300, view=o.get("view", "city"), curtains=None)
    p_clock(cv, 540, 330, t=t)
    p_plant(cv, 980, FLOOR_Y + 40)
    p_bookshelf(cv, 1180, FLOOR_Y)


@decor("studio")
def d_studio(cv, t, o):
    _room(cv, WALLS["navy"], "navy", pattern="stripes")
    p_spotlights(cv, t=t)
    if o.get("screen", True):
        p_tv(cv, 690, 360, w=320, h=210, label=o.get("screen_label", "DIRECT"))


@decor("clinic")
def d_clinic(cv, t, o):
    _room(cv, WALLS["blue"], "tile")
    p_cross(cv, 150, 420)
    p_door(cv, 820, FLOOR_Y + 10, color="#9ab7cc")
    p_plant(cv, -60, FLOOR_Y + 40)


@decor("night_room")
def d_night_room(cv, t, o):
    _room(cv, WALLS["night"], "darkwood")
    p_window(cv, 820, 280, view="night", curtains="#3a467a")
    p_bokeh(cv, t=t) if o.get("party") else None
    p_speaker(cv, 60, FLOOR_Y + 20, label=o.get("speaker", ""))


@decor("classroom")
def d_classroom(cv, t, o):
    _room(cv, WALLS[o.get("wall", "sage")], "wood")
    p_board(cv, 120, 300, w=840, h=420, text=o.get("board", ""))
    p_clock(cv, 1100, 280, t=t)


@decor("shop")
def d_shop(cv, t, o):
    _room(cv, WALLS[o.get("wall", "mint")], "tile")
    for i in range(3):
        p_bookshelf(cv, -300 + i * 520, FLOOR_Y, w=380, h=600)
    p_counter(cv, 520, FLOOR_Y + 60, w=560)


@decor("street")
def d_street(cv, t, o):
    sky(cv)
    p_cloud(cv, 120, 260); p_cloud(cv, 760, 180, 0.8)
    p_building(cv, -520, FLOOR_Y, w=420, h=1000, color="#f0d6b8")
    p_building(cv, -60, FLOOR_Y, w=400, h=780, color="#d9e6f0")
    p_building(cv, 380, FLOOR_Y, w=360, h=1100, color="#f4efe6")
    p_building(cv, 780, FLOOR_Y, w=440, h=860, color="#f3d9e6")
    p_building(cv, 1260, FLOOR_Y, w=420, h=980, color="#e2ebc8")
    p_street(cv)
    p_tree(cv, 60, FLOOR_Y + 30, 0.9)


@decor("park")
def d_park(cv, t, o):
    sky(cv)
    p_cloud(cv, 160, 300); p_cloud(cv, 820, 220, 0.9)
    p_sun(cv, 900, 260)
    for x in (-400, 0, 1000, 1400):
        p_tree(cv, x, FLOOR_Y + 10, 1.2)
    p_grass(cv)
    p_bench(cv, 650, FLOOR_Y + 120)


@decor("beach")
def d_beach(cv, t, o):
    sky(cv, "#6cc0ee", "#d3f0fb")
    p_sun(cv, 920, 220)
    p_sea(cv, 1060, t)
    p_sand(cv, 1190)
    p_building(cv, -380, 1300, w=360, h=1100, color="#f7f4ee")
    p_palm(cv, 880, 1340)


@decor("terrace")
def d_terrace(cv, t, o):
    sky(cv, "#6cc0ee", "#d3f0fb")
    p_sun(cv, 80, 160)
    p_sea(cv, 1060, t)
    p_sand(cv, 1190)
    p_shopfront(cv, 230, FLOOR_Y, w=620, sign=o.get("sign", "CAFÉ"))
    p_palm(cv, 1000, 1360, 640)
    p_palm(cv, 40, 1380, 560)
    cv.drawRect(skia.Rect.MakeLTRB(X0, FLOOR_Y, X1, 2400), fill("#ece4d6"))
    for xx in range(int(X0), int(X1), 90):
        cv.drawLine(xx, FLOOR_Y, xx + (xx - 540) * 0.5, 2400, stroke("#d6cdbd", 3))
    cv.drawLine(X0, FLOOR_Y, X1, FLOOR_Y, stroke(INK, 5))


@decor("bar")
def d_bar(cv, t, o):
    """indoor French café: wood panels, mirror sign, counter in front, pendant lamps."""
    _room(cv, WALLS[o.get("wall", "peach")], "darkwood", pattern="panels")
    for lx in (200, 880):
        p_lamp(cv, lx, 60)
    shape(cv, rrect(330, 300, 420, 110, 14), "#2f5d46")
    draw_text(cv, o.get("sign", "CAFÉ"), 540, 378, font(66), "#f7c934", INK, 8)
    p_frame(cv, -300, 420)
    p_plant(cv, 1180, FLOOR_Y + 40)
    for i in range(5):
        shape(cv, rrect(860 + i * 34, 640, 26, 90, 8), ["#7a4a2a", "#3f8530", "#c8364f", "#e9c46a", "#2f62c9"][i], 4)
    shape(cv, rect(820, 730, 220, 22), "#8a5a33", 5)


@decor("stairs")
def d_stairs(cv, t, o):
    """apartment-building stairwell: landing, doors, staircase, light."""
    _room(cv, WALLS[o.get("wall", "beige")], "tile")
    p_lamp(cv, 540, 40)
    p_door(cv, -40, FLOOR_Y + 10, color="#7a4a2a")
    shape(cv, rrect(30, 700, 80, 40, 6), "#f7f4ee", 4)
    p_stairs(cv, 560, FLOOR_Y + 14, w=760)
    shape(cv, rrect(250, 520, 120, 160, 8), "#c9ced6", 5)
    for i in range(3):
        for j in range(2):
            shape(cv, rect(262 + j * 52, 534 + i * 48, 44, 38), "#8a8f99", 3)


@decor("stage")
def d_stage(cv, t, o):
    _room(cv, (o.get("c1", "#7d2a8a"), o.get("c2", "#71257d")), "darkwood")
    p_spotlights(cv, t=t)
    shape(cv, rect(X0, FLOOR_Y - 20, X1 - X0, 40), "#5e3b21")


@decor("plain")
def d_plain(cv, t, o):
    _room(cv, WALLS[o.get("wall", "cream")], o.get("floor", "wood"))


# furniture drawn IN FRONT of the actors (they stand behind it), and actor slots per decor
DECOR_FRONT = {
    "kitchen": [{"kind": "table", "x": 230, "y": FEET_Y + 40, "args": {"w": 620}}],
    "office": [{"kind": "desk", "x": 560, "y": FEET_Y + 50, "args": {"w": 460}},
               {"kind": "laptop", "x": 700, "y": FEET_Y - 210}],
    "bar": [{"kind": "counter", "x": 120, "y": FEET_Y + 40, "args": {"w": 840, "color": "#b5763f"}}],
    "classroom": [{"kind": "desk", "x": 640, "y": FEET_Y + 50, "args": {"w": 400, "color": "#d08a3a"}}],
}
SLOTS = {
    "kitchen": [[540], [400, 700], [330, 540, 750]],
    "office": [[760], [330, 760], [250, 540, 820]],
    "classroom": [[830], [300, 830], [220, 520, 840]],
    "bedroom": [[330], [250, 450], [180, 330, 470]],
    "terrace": [[560], [420, 760], [300, 560, 820]],
    "bar": [[540], [360, 720], [260, 540, 820]],
}
DEFAULT_SLOTS = [[540], [360, 720], [250, 540, 830], [180, 420, 660, 900]]


def slots(decor_name, n):
    s = SLOTS.get(decor_name, DEFAULT_SLOTS)
    if n - 1 < len(s):
        return s[n - 1]
    return DEFAULT_SLOTS[min(n, 4) - 1]


def draw_decor(cv, name, t=0.0, opts=None):
    DECORS.get(name, d_plain)(cv, t, opts or {})


def draw_prop(cv, kind, t=0.0, **kw):
    fn = PROPS.get(kind)
    if fn is None:
        return
    try:
        fn(cv, t=t, **kw)
    except TypeError:
        kw.pop("t", None)
        fn(cv, **kw)
