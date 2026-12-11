"""Environments (STYLE_BIBLE §3). World units: px at zoom 1, floor at y = 0, x centred.

A set draws in three layers:
  back(c, t)    wall, windows, lamps, light cones — not reflected
  floor(c, t)   furniture standing on the floor — reflected on the glossy floor
  front(c, t)   furniture in front of the actors (counter, table top, duvet) — reflected
Lights are declared so the renderer can draw cones and floor pools consistently.
"""
import math
import random

import skia

from .gfx import col, fill, stroke, lin_grad, rad_grad, shader_paint, mix, glow, clamp, noise1, rrect, path_poly, PAL

SCREEN = skia.BlendMode.kScreen
MOODS = {
    #           wall top     wall low     floor near   tint
    "neutral": (0xFF07080B, 0xFF15171D, 0xFF0F1116),
    "warm": (0xFF0A0806, 0xFF1C1813, 0xFF13100C),
    "blue": (0xFF070912, 0xFF161B30, 0xFF0D1020),
    "dark": (0xFF040405, 0xFF0C0D10, 0xFF09090B),
    "red": (0xFF0B0507, 0xFF1F0E13, 0xFF12090B),
}


class Light:
    def __init__(self, kind, x, y, color="warm", power=1.0, spread=1.0, flicker=0.0, on=1.0, pool=True):
        self.kind, self.x, self.y, self.color, self.power, self.spread = kind, x, y, color, power, spread
        self.flicker, self.on, self.pool = flicker, on, pool


class Set:
    seat_h = 112.0          # sofa / chair seat height (px)

    def __init__(self, mood="neutral", **opts):
        self.mood = mood
        self.o = opts
        self.lights = []
        self.rng = random.Random(opts.get("seed", 7))
        self.build()

    def build(self):
        pass

    # ---- layers
    def back(self, c, t):
        self.wall(c)
        self.extras_back(c, t)
        self.draw_light_fixtures(c, t)

    def extras_back(self, c, t):
        pass

    def floor(self, c, t):
        pass

    def front(self, c, t):
        pass

    # ---- common pieces
    def wall(self, c):
        top, low, flo = MOODS.get(self.mood, MOODS["neutral"])
        c.drawRect(skia.Rect.MakeLTRB(-3000, -3200, 3000, 0),
                   shader_paint(lin_grad((0, -1500), (0, 0), [col(top), col(mix(top, low, 0.55)), col(low)], [0, 0.55, 1])))
        # floor: glossy dark
        c.drawRect(skia.Rect.MakeLTRB(-3000, 0, 3000, 2500),
                   shader_paint(lin_grad((0, 0), (0, 700), [col(flo), col(0xFF060709)])))
        # skirting line
        c.drawRect(skia.Rect.MakeLTRB(-3000, -3, 3000, 2), fill(0xFF2A2E38, 0.55))
        c.drawRect(skia.Rect.MakeLTRB(-3000, -26, 3000, -3), fill(0xFF000000, 0.18))

    def light_amount(self, L, t):
        a = L.on * L.power
        if L.flicker > 0:
            a *= 1 - L.flicker * (0.5 + 0.5 * math.sin(t * 23.0)) * (noise1(t * 3, L.x) > 0.6)
        return a

    def draw_light_fixtures(self, c, t):
        for L in self.lights:
            a = self.light_amount(L, t)
            if L.kind == "pendant":
                draw_pendant(c, L.x, L.y, a, L.spread, L.color)
            elif L.kind == "floorlamp":
                draw_floorlamp(c, L.x, L.y, a, L.spread)
            elif L.kind == "desklamp":
                pass
            elif L.kind == "street":
                draw_streetlamp(c, L.x, L.y, a, L.spread)
            elif L.kind == "spot":
                draw_spot(c, L.x, L.y, a, L.spread, L.color)

    def pools(self, c, t):
        """Warm light pools on the floor (drawn before the reflections)."""
        for L in self.lights:
            if not L.pool:
                continue
            a = self.light_amount(L, t)
            if a <= 0.01:
                continue
            cx = L.x if L.kind != "floorlamp" else L.x + 120 * L.spread
            rx = 430 * L.spread
            colr = col("cone" if L.color == "warm" else ("blue2" if L.color == "blue" else "red3"), 0.9 * a)
            c.save()
            c.scale(1, 0.11)
            c.drawCircle(cx, 0, rx, shader_paint(rad_grad((cx, 0), rx, [colr, col(0xFF000000, 0)]), blend=SCREEN))
            c.restore()
            c.save()
            c.scale(1, 0.05)
            c.drawCircle(cx, 0, rx * 0.55, shader_paint(rad_grad((cx, 0), rx * 0.55, [col("warm2" if L.color == "warm" else "blue", 0.35 * a), col(0xFF000000, 0)]), blend=SCREEN))
            c.restore()


# ---------------------------------------------------------------- fixtures & furniture
def cone(c, x, y_top, w_top, w_bot, y_bot, colr, a, blur=18):
    pth = skia.Path()
    pth.moveTo(x - w_top / 2, y_top)
    pth.lineTo(x + w_top / 2, y_top)
    pth.lineTo(x + w_bot / 2, y_bot)
    pth.lineTo(x - w_bot / 2, y_bot)
    pth.close()
    c.drawPath(pth, shader_paint(lin_grad((0, y_top), (0, y_bot), [col(colr, 0.55 * a), col(colr, 0.22 * a), col(colr, 0.07 * a)], [0, 0.45, 1]),
                                 blend=SCREEN, blur=blur))
    # bright core
    pth2 = skia.Path()
    pth2.moveTo(x - w_top * 0.35, y_top)
    pth2.lineTo(x + w_top * 0.35, y_top)
    pth2.lineTo(x + w_bot * 0.28, y_bot)
    pth2.lineTo(x - w_bot * 0.28, y_bot)
    pth2.close()
    c.drawPath(pth2, shader_paint(lin_grad((0, y_top), (0, y_bot), [col(colr, 0.35 * a), col(colr, 0.0)]), blend=SCREEN, blur=blur * 2))


def draw_pendant(c, x, y, a, spread=1.0, color="warm"):
    lc = {"warm": "cone", "blue": "blue2", "red": "red3"}[color]
    bulb = {"warm": "warm2", "blue": 0xFFB8C8FF, "red": "red"}[color]
    c.drawLine(x, y - 2500, x, y - 40, stroke(0xFF2A2D35, 3))
    # shade
    pth = skia.Path()
    pth.moveTo(x - 22, y - 46)
    pth.lineTo(x + 22, y - 46)
    pth.lineTo(x + 70, y)
    pth.lineTo(x - 70, y)
    pth.close()
    c.drawPath(pth, fill(0xFF1D1F25))
    c.drawLine(x - 22, y - 46, x + 22, y - 46, stroke(0xFF3A3F4B, 2))
    if a > 0.01:
        cone(c, x, y, 130, 1050 * spread, y + 1500, lc, a)
        c.drawOval(skia.Rect.MakeXYWH(x - 62, y - 8, 124, 16), fill(bulb, 0.95 * min(1, a + 0.2)))
        glow(c, x, y, 150, lc, 0.9 * a)
        glow(c, x, y + 4, 60, bulb, 0.6 * a)
    else:
        c.drawOval(skia.Rect.MakeXYWH(x - 62, y - 8, 124, 16), fill(0xFF3A3D45))


def draw_spot(c, x, y, a, spread=1.0, color="warm"):
    lc = {"warm": "cone", "blue": "blue2", "red": "red3"}[color]
    c.drawLine(x, y - 2500, x, y - 18, stroke(0xFF2A2D35, 3))
    c.drawRRect(rrect(x - 40, y - 22, 80, 24, 8), fill(0xFF22252C))
    if a > 0.01:
        cone(c, x, y, 70, 820 * spread, y + 1450, lc, a * 1.1, blur=24)
        c.drawOval(skia.Rect.MakeXYWH(x - 34, y - 6, 68, 12), fill("warm2" if color == "warm" else "blue", 0.95))
        glow(c, x, y, 120, lc, 0.9 * a)


def draw_floorlamp(c, x, y, a, spread=1.0):
    # pole from the floor to the shade at height y (negative)
    c.drawLine(x, 0, x, y + 30, stroke(0xFF2A2D35, 6))
    c.drawOval(skia.Rect.MakeXYWH(x - 45, -10, 90, 16), fill(0xFF22252C))
    pth = skia.Path()
    pth.moveTo(x - 55, y - 70)
    pth.lineTo(x + 55, y - 70)
    pth.lineTo(x + 85, y + 30)
    pth.lineTo(x - 85, y + 30)
    pth.close()
    c.drawPath(pth, fill(0xFF2E2A24))
    if a > 0.01:
        c.drawPath(pth, fill("cone", 0.6 * a, blend=SCREEN))
        # light falls down and sideways
        pth2 = skia.Path()
        pth2.moveTo(x - 80, y + 30)
        pth2.lineTo(x + 80, y + 30)
        pth2.lineTo(x + 520 * spread, 0)
        pth2.lineTo(x - 300 * spread, 0)
        pth2.close()
        c.drawPath(pth2, shader_paint(lin_grad((0, y + 30), (0, 0), [col("cone", 0.5 * a), col("cone", 0.08 * a)]), blend=SCREEN, blur=26))
        glow(c, x, y - 20, 220, "cone", 0.7 * a)
        c.drawOval(skia.Rect.MakeXYWH(x - 78, y + 22, 156, 14), fill("warm2", 0.8 * a))


def draw_streetlamp(c, x, y, a, spread=1.0):
    c.drawLine(x, 0, x, y + 40, stroke(0xFF23262E, 10))
    pth = skia.Path()
    pth.moveTo(x, y + 40)
    pth.quadTo(x, y - 30, x + 70, y - 20)
    c.drawPath(pth, stroke(0xFF23262E, 10))
    c.drawRRect(rrect(x + 50, y - 34, 90, 26, 10), fill(0xFF22252C))
    if a > 0.01:
        cone(c, x + 95, y - 10, 90, 900 * spread, 0, "cone", a, blur=20)
        c.drawOval(skia.Rect.MakeXYWH(x + 58, y - 14, 74, 10), fill("warm2", 0.9))
        glow(c, x + 95, y - 10, 160, "cone", 0.9 * a)


def string_lights(c, x0, x1, y, sag, n, t, on=None, dim=1.0):
    """Catenary of warm bulbs (restaurant / terrace / bedroom)."""
    pth = skia.Path()
    pts = []
    for i in range(41):
        u = i / 40
        pts.append((x0 + (x1 - x0) * u, y + sag * 4 * u * (1 - u)))
    pth.moveTo(*pts[0])
    for p in pts[1:]:
        pth.lineTo(*p)
    c.drawPath(pth, stroke(0xFF2C2F37, 3))
    for k in range(n):
        u = (k + 0.5) / n
        bx = x0 + (x1 - x0) * u
        by = y + sag * 4 * u * (1 - u)
        c.drawLine(bx, by, bx, by + 34, stroke(0xFF2C2F37, 2.5))
        c.drawRRect(rrect(bx - 9, by + 30, 18, 14, 3), fill(0xFF2C2F37))
        lit = (on[k] if on is not None and k < len(on) else 1.0) * dim
        flick = 1 - 0.06 * (0.5 + 0.5 * math.sin(t * 7 + k * 1.7))
        if lit > 0.02:
            glow(c, bx, by + 62, 110, "cone", 0.75 * lit * flick)
            c.drawCircle(bx, by + 62, 22, fill(mix(0xFF2A2D35, PALW, lit)))
            c.drawCircle(bx, by + 62, 22, shader_paint(rad_grad((bx - 5, by + 56), 24, [col("warm2", lit), col("warm", lit * 0.9)])))
            glow(c, bx, by + 62, 40, "warm2", 0.5 * lit)
        else:
            c.drawCircle(bx, by + 62, 22, fill(0xFF26282F))
            c.drawCircle(bx, by + 62, 22, stroke(0xFF3A3F4B, 2))


PALW = 0xFFFEE3AC


def window(c, x, y, w, h, t, moon=True, city=True, blinds=False, glow_a=1.0, seed=3):
    """Night window: frame, sky, moon, lit buildings."""
    rng = random.Random(seed)
    c.drawRect(skia.Rect.MakeXYWH(x - 12, y - 12, w + 24, h + 24), fill(0xFF1D2029))
    c.drawRect(skia.Rect.MakeXYWH(x, y, w, h), shader_paint(lin_grad((0, y), (0, y + h), [col(0xFF0C1022), col(0xFF141A33)])))
    c.save()
    c.clipRect(skia.Rect.MakeXYWH(x, y, w, h))
    if moon:
        mx, my = x + w * 0.7, y + h * 0.28
        glow(c, mx, my, 120, 0xFFB8C4E8, 0.25 * glow_a)
        c.drawCircle(mx, my, 26, fill(0xFFDCE2F0, 0.95))
    if city:
        bx = x - 10
        while bx < x + w:
            bw = rng.randint(50, 110)
            bh = rng.randint(int(h * 0.25), int(h * 0.65))
            c.drawRect(skia.Rect.MakeXYWH(bx, y + h - bh, bw, bh), fill(0xFF0A0C16))
            for wy in range(int(y + h - bh + 14), int(y + h - 10), 26):
                for wx in range(int(bx + 10), int(bx + bw - 12), 22):
                    if rng.random() < 0.18:
                        c.drawRect(skia.Rect.MakeXYWH(wx, wy, 9, 11), fill(0xFFE8B866, 0.85 * glow_a))
            bx += bw + rng.randint(4, 20)
    if blinds:
        for by in range(int(y), int(y + h), 22):
            c.drawRect(skia.Rect.MakeXYWH(x, by, w, 12), fill(0xFF2C3550, 0.85))
    c.restore()
    c.drawLine(x + w / 2, y, x + w / 2, y + h, stroke(0xFF1D2029, 10, cap="butt"))
    c.drawLine(x, y + h * 0.55, x + w, y + h * 0.55, stroke(0xFF1D2029, 10, cap="butt"))
    c.drawRect(skia.Rect.MakeXYWH(x - 30, y + h + 10, w + 60, 14), fill(0xFF20232B))


def frame_on_wall(c, x, y, w, h, inner=None):
    c.drawRect(skia.Rect.MakeXYWH(x, y, w, h), fill(0xFF15171D))
    c.drawRect(skia.Rect.MakeXYWH(x, y, w, h), stroke(0xFF2E323C, 5))
    if inner:
        c.drawRect(skia.Rect.MakeXYWH(x + 14, y + 14, w - 28, h - 28), fill(inner, 0.6))


def sofa(c, x, w=620, color=0xFF1E2129, edge=0xFF2C303A):
    h_back, h_seat = 250, 112
    c.drawRRect(rrect(x - w / 2, -h_back, w, h_back - 60, 34), fill(color))
    c.drawRRect(rrect(x - w / 2, -h_back, w, h_back - 60, 34), stroke(edge, 3))
    c.drawRRect(rrect(x - w / 2 + 10, -h_seat - 8, w - 20, 70, 18), fill(mix(color, 0xFF000000, 0.15)))
    c.drawRRect(rrect(x - w / 2 + 10, -h_seat - 8, w - 20, 70, 18), stroke(edge, 3))
    for s in (-1, 1):
        c.drawRRect(rrect(x + s * (w / 2 - 25) - 45, -178, 90, 160, 30), fill(color))
        c.drawRRect(rrect(x + s * (w / 2 - 25) - 45, -178, 90, 160, 30), stroke(edge, 3))
    c.drawRect(skia.Rect.MakeXYWH(x - w / 2 + 30, -40, w - 60, 40), fill(0xFF0F1116))
    for s in (-1, 1):
        c.drawRect(skia.Rect.MakeXYWH(x + s * (w / 2 - 40) - 6, -20, 12, 20), fill(0xFF101217))


def counter(c, x0, x1, top=-260, color=0xFF1E2027):
    c.drawRect(skia.Rect.MakeLTRB(x0, top, x1, 0), shader_paint(lin_grad((0, top), (0, 0), [col(0xFF25272E), col(0xFF15161B)])))
    c.drawRect(skia.Rect.MakeLTRB(x0 - 20, top - 22, x1 + 20, top), fill(0xFF34363D))
    c.drawRect(skia.Rect.MakeLTRB(x0 - 20, top - 22, x1 + 20, top - 18), fill(0xFF4A4C53))
    n = max(1, int((x1 - x0) // 240))
    for k in range(n):
        xx = x0 + (x1 - x0) * k / n
        c.drawRect(skia.Rect.MakeXYWH(xx + 18, top + 30, (x1 - x0) / n - 36, -top - 60), stroke(0xFF2A2C33, 3))


def shelves(c, x0, x1, y, rng, n=2):
    for k in range(n):
        yy = y + k * 170
        c.drawRect(skia.Rect.MakeLTRB(x0, yy, x1, yy + 12), fill(0xFF23252C))
        xx = x0 + 30
        while xx < x1 - 60:
            hgt = rng.randint(50, 110)
            wd = rng.randint(36, 70)
            c.drawRRect(rrect(xx, yy - hgt, wd, hgt, 8), fill(0xFF1C1E24))
            c.drawRRect(rrect(xx, yy - hgt, wd, hgt, 8), stroke(0xFF2C2F37, 2))
            xx += wd + rng.randint(20, 60)


def fridge(c, x, w=220, h=760):
    c.drawRRect(rrect(x, -h, w, h, 12), fill(0xFF17191E))
    c.drawRRect(rrect(x, -h, w, h, 12), stroke(0xFF2A2D35, 3))
    c.drawLine(x, -h * 0.62, x + w, -h * 0.62, stroke(0xFF2A2D35, 3))
    c.drawLine(x + w - 30, -h * 0.85, x + w - 30, -h * 0.7, stroke(0xFF3A3D46, 7))
    c.drawLine(x + w - 30, -h * 0.55, x + w - 30, -h * 0.35, stroke(0xFF3A3D46, 7))


def round_table(c, x, w=300, top=-200, wine=True, plates=True):
    c.drawLine(x - w * 0.35, top, x - w * 0.42, 0, stroke(0xFF1E2027, 10))
    c.drawLine(x + w * 0.35, top, x + w * 0.42, 0, stroke(0xFF1E2027, 10))
    if wine:
        c.drawRRect(rrect(x - 16, top - 120, 32, 110, 8), fill(0xFF2A1218))
        c.drawRect(skia.Rect.MakeXYWH(x - 7, top - 160, 14, 44), fill(0xFF2A1218))
        c.drawRect(skia.Rect.MakeXYWH(x - 7, top - 166, 14, 10), fill("red"))
        c.drawRect(skia.Rect.MakeXYWH(x - 16, top - 80, 32, 34), fill(0xFFE8E8EE))
    if plates:
        for s in (-1, 1):
            c.drawOval(skia.Rect.MakeXYWH(x + s * w * 0.28 - 55, top - 14, 110, 18), fill(0xFFE8E9EE))
    c.drawRRect(rrect(x - w / 2, top - 8, w, 22, 11), fill(0xFF20232A))
    c.drawRRect(rrect(x - w / 2, top - 8, w, 22, 11), stroke(0xFF33363F, 3))


def chair(c, x, d=1, h=112):
    c.drawLine(x - d * 50, -h, x - d * 50, -h - 240, stroke(0xFF1E2027, 10))
    c.drawLine(x - d * 50, -h, x + d * 50, -h, stroke(0xFF1E2027, 12))
    c.drawLine(x - d * 50, -h, x - d * 50, 0, stroke(0xFF1E2027, 8))
    c.drawLine(x + d * 50, -h, x + d * 50, 0, stroke(0xFF1E2027, 8))


def desk(c, x, w=560, top=-230, laptop=True, t=0.0, screen_a=1.0):
    c.drawRect(skia.Rect.MakeXYWH(x - w / 2, top, w, 18), fill(0xFF25272E))
    c.drawLine(x - w / 2 + 30, top + 18, x - w / 2 + 30, 0, stroke(0xFF1C1E24, 12))
    c.drawLine(x + w / 2 - 30, top + 18, x + w / 2 - 30, 0, stroke(0xFF1C1E24, 12))
    if laptop:
        lx = x - 40
        glow(c, lx, top - 80, 360, "blue2", 0.55 * screen_a)
        pth = skia.Path()
        pth.moveTo(lx - 110, top - 6)
        pth.lineTo(lx + 110, top - 6)
        pth.lineTo(lx + 130, top)
        pth.lineTo(lx - 130, top)
        pth.close()
        c.drawPath(pth, fill(0xFF33363F))
        c.save()
        c.translate(lx + 100, top - 6)
        c.skew(-0.15, 0)
        c.drawRRect(rrect(-200, -150, 200, 150, 8), fill(0xFF1A1C22))
        c.drawRRect(rrect(-192, -142, 184, 134, 5), shader_paint(lin_grad((0, -140), (0, 0), [col(0xFF8EA6EE, screen_a), col("blue", screen_a)])))
        c.restore()


def bed(c, x, w=760, duvet=0xFF22305A):
    c.drawRRect(rrect(x - w / 2 - 20, -420, w + 40, 420, 30), fill(0xFF1A1D25))
    c.drawRRect(rrect(x - w / 2 - 20, -420, w + 40, 420, 30), stroke(0xFF2A2E38, 3))
    for s in (-1, 1):
        c.drawRRect(rrect(x + s * w * 0.24 - 140, -330, 280, 110, 46), fill(0xFF3A4258))
        c.drawRRect(rrect(x + s * w * 0.24 - 140, -330, 280, 110, 46), stroke(0xFF4A5368, 3))


def bed_front(c, x, w=760, duvet=0xFF22305A, top=-215):
    pth = skia.Path()
    pth.moveTo(x - w / 2, top + 20)
    pth.quadTo(x - w / 4, top - 18, x, top + 4)
    pth.quadTo(x + w / 4, top - 18, x + w / 2, top + 20)
    pth.lineTo(x + w / 2 + 10, -10)
    pth.lineTo(x - w / 2 - 10, -10)
    pth.close()
    c.drawPath(pth, shader_paint(lin_grad((0, top), (0, 0), [col(mix(duvet, 0xFFFFFFFF, 0.12)), col(duvet), col(mix(duvet, 0xFF000000, 0.35))])))
    c.drawPath(pth, stroke(mix(duvet, 0xFFFFFFFF, 0.25), 3))
    c.drawLine(x, top + 10, x, -14, stroke(mix(duvet, 0xFF000000, 0.3), 3))


def door(c, x, w=230, h=600, open_a=0.0, light="blue"):
    c.drawRect(skia.Rect.MakeXYWH(x - w / 2 - 16, -h - 16, w + 32, h + 16), fill(0xFF22252D))
    if open_a > 0.01:
        lc = "blue" if light == "blue" else "warm"
        c.drawRect(skia.Rect.MakeXYWH(x - w / 2, -h, w, h), shader_paint(lin_grad((0, -h), (0, 0), [col(lc, 0.7 * open_a), col(lc, 0.95 * open_a)])))
        glow(c, x, -h / 2, 520, "blue2" if light == "blue" else "cone", 0.6 * open_a)
        pth = skia.Path()
        pth.moveTo(x - w / 2, 0)
        pth.lineTo(x + w / 2, 0)
        pth.lineTo(x + w * 1.6, 160)
        pth.lineTo(x - w * 1.4, 160)
        pth.close()
        c.drawPath(pth, fill("blue2" if light == "blue" else "cone", 0.45 * open_a, blur=24, blend=SCREEN))
        # door leaf swung open
        c.drawRect(skia.Rect.MakeXYWH(x - w / 2 - w * 0.25 * open_a, -h, w * (1 - 0.75 * open_a), h), fill(0xFF14161B))
    else:
        c.drawRect(skia.Rect.MakeXYWH(x - w / 2, -h, w, h), fill(0xFF16181E))
        c.drawRect(skia.Rect.MakeXYWH(x - w / 2 + 26, -h + 26, w - 52, h * 0.42), stroke(0xFF262931, 3))
        c.drawRect(skia.Rect.MakeXYWH(x - w / 2 + 26, -h * 0.5, w - 52, h * 0.42), stroke(0xFF262931, 3))
    c.drawCircle(x + w / 2 - 30, -h * 0.48, 9, fill(0xFF4A4E58))


def tree(c, x, s=1.0, color=0xFF141823):
    c.drawLine(x, 0, x, -220 * s, stroke(color, 22 * s))
    for dx, dy, r in ((-60, -300, 110), (60, -320, 120), (0, -400, 130), (-20, -250, 90), (80, -230, 80)):
        c.drawCircle(x + dx * s, dy * s, r * s, fill(color))


def building_row(c, x0, x1, rng, top=-1100, base=0):
    xx = x0
    while xx < x1:
        bw = rng.randint(180, 320)
        bh = rng.randint(500, 1000)
        c.drawRect(skia.Rect.MakeXYWH(xx, -bh, bw, bh), fill(0xFF11131B))
        for wy in range(-bh + 40, -120, 90):
            for wx in range(int(xx + 30), int(xx + bw - 50), 80):
                c.drawRect(skia.Rect.MakeXYWH(wx, wy, 40, 54), stroke(0xFF181B24, 3))
                if rng.random() < 0.06:
                    c.drawRect(skia.Rect.MakeXYWH(wx, wy, 40, 54), fill(0xFFB8935A, 0.3))
        xx += bw + rng.randint(10, 40)


# ---------------------------------------------------------------- concrete sets
class Void(Set):
    """Dark void with a soft halo (close-ups, concepts)."""

    def build(self):
        if self.o.get("spot", True):
            self.lights.append(Light("spot", self.o.get("spot_x", 0), self.o.get("spot_y", -1250), self.o.get("color", "warm"),
                                     self.o.get("power", 1.0), self.o.get("spread", 0.85)))

    def extras_back(self, c, t):
        if self.o.get("halo", True):
            hc = {"neutral": 0xFF2A2F45, "blue": 0xFF26305A, "warm": 0xFF3A3020, "red": 0xFF4A1520, "dark": 0xFF1A1C22}.get(self.mood, 0xFF2A2F45)
            glow(c, self.o.get("halo_x", 0), self.o.get("halo_y", -420), 900, hc, 0.7)


class Stage(Set):
    """Hallway / stage: spotlight + doors in the dark (R2 opener)."""

    def build(self):
        self.lights.append(Light("spot", self.o.get("spot_x", -60), -1250, self.o.get("color", "warm"), self.o.get("power", 1.0), 0.95))

    def extras_back(self, c, t):
        for dx in self.o.get("doors", (-640, 560)):
            door(c, dx, open_a=self.o.get("open", 0.0) if dx == self.o.get("open_door", 560) else 0.0)
        if self.o.get("frames", True):
            frame_on_wall(c, -260, -780, 170, 220)


def plant(c, x, s=1.0, color=0xFF161A22, pot=0xFF262A33):
    """Potted plant silhouette: dark leaves, rim-lit pot."""
    c.save()
    c.translate(x, 0)
    c.scale(s, s)
    pot_p = path_poly([(-46, 0), (46, 0), (58, -110), (-58, -110)])
    c.drawPath(pot_p, fill(pot))
    c.drawRect(skia.Rect.MakeLTRB(-62, -124, 62, -108), fill(0xFF30343E))
    rng = random.Random(11)
    for i in range(9):
        a = math.radians(-90 + rng.uniform(-62, 62))
        L = rng.uniform(170, 290)
        tip = (math.cos(a) * L, -120 + math.sin(a) * L)
        leaf = skia.Path()
        leaf.moveTo(0, -120)
        nx, ny = -math.sin(a) * 34, math.cos(a) * 34
        mx, my = tip[0] * 0.55, -120 + (tip[1] + 120) * 0.55
        leaf.quadTo(mx + nx, my + ny, *tip)
        leaf.quadTo(mx - nx, my - ny, 0, -120)
        c.drawPath(leaf, fill(color))
        c.drawPath(leaf, stroke(0xFF2A2F3A, 2))
    c.restore()


def side_table(c, x, t, lamp=True, a=1.0):
    c.drawRect(skia.Rect.MakeLTRB(x - 70, -250, x + 70, -236), fill(0xFF2A2E37))
    c.drawRect(skia.Rect.MakeLTRB(x - 58, -236, x - 48, 0), fill(0xFF1C1F27))
    c.drawRect(skia.Rect.MakeLTRB(x + 48, -236, x + 58, 0), fill(0xFF1C1F27))
    if lamp:
        c.drawRect(skia.Rect.MakeLTRB(x - 6, -330, x + 6, -250), fill(0xFF30343E))
        sh = path_poly([(x - 52, -330), (x + 52, -330), (x + 34, -400), (x - 34, -400)])
        c.drawCircle(x, -345, 120, fill("warm", 0.22 * a, blur=40))
        c.drawPath(sh, fill(mix(0xFF3A3530, PAL["warm"], 0.55 * a)))
        cone(c, x, -330, 100, 300, -250, PAL["warm"], 0.16 * a, blur=14)


def rug(c, x, w=760):
    r = skia.Rect.MakeLTRB(x - w / 2, -6, x + w / 2, 30)
    c.drawOval(r, fill(0xFF1B1E26))
    c.drawOval(r, stroke(0xFF2B2F39, 2))


class Living(Set):
    def build(self):
        lamp = self.o.get("lamp", "floor")
        if lamp == "floor":
            self.lights.append(Light("floorlamp", self.o.get("lamp_x", -560), -560, "warm", self.o.get("power", 1.0), 1.0))
        elif lamp == "pendant":
            self.lights.append(Light("pendant", self.o.get("lamp_x", 0), -1180, "warm", self.o.get("power", 1.0), 1.0))
        self.sofa_x = self.o.get("sofa_x", 0)

    def extras_back(self, c, t):
        if self.o.get("window", True):
            window(c, self.o.get("window_x", 380), -1000, 300, 380, t, blinds=self.o.get("blinds", False))
        if self.o.get("door_x") is not None:
            door(c, self.o["door_x"], open_a=self.door_open(t), light=self.o.get("door_light", "warm"))
        if self.o.get("frames", True):
            frame_on_wall(c, -330, -820, 150, 190)
            frame_on_wall(c, -150, -760, 110, 130)
        if self.o.get("dressing", True):
            c.drawRect(skia.Rect.MakeLTRB(80, -690, 300, -676), fill(0xFF262A33))
            for i, (bw, bh, cc) in enumerate([(22, 90, 0xFF2E323C), (18, 74, 0xFF3A2A30), (26, 96, 0xFF2A2F3A), (20, 68, 0xFF34383F)]):
                bx = 100 + i * 30
                c.drawRect(skia.Rect.MakeLTRB(bx, -690 - bh, bx + bw, -690), fill(cc))
            c.drawCircle(262, -712, 22, fill(0xFF2B2F38))

    def door_open(self, t):
        a = self.o.get("door_open", 0.0)
        at = self.o.get("door_open_at")
        if at is not None:
            a = clamp((t - at) / 0.5)
        return a

    def floor(self, c, t):
        dress = self.o.get("dressing", True)
        if dress:
            rug(c, self.sofa_x, self.o.get("sofa_w", 640) + 240)
        if self.o.get("sofa", True):
            sofa(c, self.sofa_x, self.o.get("sofa_w", 640))
        if dress:
            sx = self.sofa_x + self.o.get("sofa_w", 640) / 2 + 110
            side_table(c, sx, t, lamp=self.o.get("table_lamp", True), a=self.o.get("power", 1.0))
            plant(c, self.o.get("plant_x", -760), 1.0)


class Kitchen(Set):
    def build(self):
        self.lights.append(Light("pendant", self.o.get("lamp_x", 0), -1150, "warm", self.o.get("power", 1.0), 0.9))
        self.counter_top = -205

    def extras_back(self, c, t):
        fridge(c, -820)
        shelves(c, -420, 520, -760, random.Random(4), 2)
        window(c, 560, -1060, 240, 300, t, moon=False)

    def front(self, c, t):
        if self.o.get("counter", True):
            counter(c, -480, 900, self.counter_top)


class Bedroom(Set):
    def build(self):
        self.lights.append(Light("pendant", self.o.get("lamp_x", 0), -1250, self.o.get("color", "blue"), self.o.get("power", 0.55), 1.0, pool=False))
        if self.mood == "neutral":
            self.mood = "blue"

    def extras_back(self, c, t):
        window(c, -700, -1100, 260, 340, t, blinds=True)
        if self.o.get("string", False):
            string_lights(c, -700, 700, -1180, 120, 6, t)

    def floor(self, c, t):
        bed(c, self.o.get("bed_x", 0))

    def front(self, c, t):
        bed_front(c, self.o.get("bed_x", 0))


class Office(Set):
    def build(self):
        self.lights.append(Light("pendant", self.o.get("lamp_x", -420), -1200, "warm", self.o.get("power", 0.8), 0.8))

    def extras_back(self, c, t):
        # filing cabinet
        x = self.o.get("cab_x", 440)
        c.drawRect(skia.Rect.MakeXYWH(x, -720, 300, 720), fill(0xFF17191F))
        for k in range(4):
            c.drawRect(skia.Rect.MakeXYWH(x + 16, -700 + k * 175, 268, 155), stroke(0xFF2A2D35, 3))
            c.drawLine(x + 120, -630 + k * 175, x + 180, -630 + k * 175, stroke(0xFF3A3D46, 6))
        frame_on_wall(c, -150, -1000, 260, 180)

    def floor(self, c, t):
        if self.o.get("chair", True):
            chair(c, self.o.get("chair_x", 40), d=-1)
        desk(c, self.o.get("desk_x", -40), t=t, screen_a=self.o.get("screen", 1.0))


class Restaurant(Set):
    def build(self):
        self.on = self.o.get("bulbs_on")

    def extras_back(self, c, t):
        frame_on_wall(c, -200, -980, 300, 220)
        if self.o.get("floorlamp", True):
            draw_floorlamp(c, -900, -560, 0.8)
        string_lights(c, -760, 760, -1250, 150, self.o.get("bulbs", 6), t, on=self.on, dim=self.o.get("dim", 1.0))
        glow(c, 0, -1100, 900, "cone", 0.35 * self.o.get("dim", 1.0))

    def floor(self, c, t):
        if self.o.get("table", True):
            for s in (-1, 1):
                chair(c, self.o.get("table_x", 0) + s * 250, d=-s)

    def front(self, c, t):
        if self.o.get("table", True):
            round_table(c, self.o.get("table_x", 0), top=-205)

    def pools(self, c, t):
        a = self.o.get("dim", 1.0)
        c.save()
        c.scale(1, 0.1)
        c.drawCircle(0, 0, 700, shader_paint(rad_grad((0, 0), 700, [col("cone", 0.7 * a), col(0xFF000000, 0)]), blend=SCREEN))
        c.restore()


class Street(Set):
    def build(self):
        self.lights.append(Light("street", self.o.get("lamp_x", -620), -880, "warm", self.o.get("power", 1.0), 1.0))
        if self.mood == "neutral":
            self.mood = "blue"

    def extras_back(self, c, t):
        rng = random.Random(9)
        building_row(c, -1400, 1400, rng)
        if self.o.get("moon", True):
            glow(c, 420, -1350, 260, 0xFFB8C4E8, 0.25)
            c.drawCircle(420, -1350, 46, fill(0xFFDCE2F0))
        if self.o.get("trees", True):
            tree(c, 520, 1.1)
            tree(c, 760, 0.9)


class Terrace(Restaurant):
    """Night terrace / date: string lights, no table by default."""

    def build(self):
        super().build()
        self.o.setdefault("table", False)


SETS = {"void": Void, "stage": Stage, "living": Living, "kitchen": Kitchen, "bedroom": Bedroom,
        "office": Office, "restaurant": Restaurant, "terrace": Terrace, "street": Street}


def make_set(name, mood="neutral", **opts):
    return SETS[name](mood=mood, **opts)
