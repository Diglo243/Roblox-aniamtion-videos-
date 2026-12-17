"""Objects: held props (drawn at a hand) and free props / inserts."""
import math
import skia
from .core import (C, INK, OW, fillp, strokep, shape, circle, ellipse, rrect, rect, poly, line, curve,
                   text, mix, clamp, lerp, back, seg)


# ------------------------------------------------------------------ phone
def phone(c, x, y, w=96, h=180, rot=0.0, screen=None, case="#2b2d3a", glow=0.0, t=0.0, **kw):
    c.save()
    c.translate(x, y)
    if rot:
        c.rotate(rot)
    if glow:
        p = skia.Paint(Color=C("#9fe0ff", 0.45 * glow), AntiAlias=True,
                       MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, w * 0.35))
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(-w * .7, -h * .62, w * .7, h * .62), 30, 30), p)
    rrect(c, -w / 2, -h / 2, w, h, w * 0.18, case, OW)
    sx, sy, sw, sh = -w / 2 + w * .08, -h / 2 + w * .1, w * .84, h - w * .2
    rrect(c, sx, sy, sw, sh, w * .1, "#e9f2ff", 0)
    if screen:
        c.save()
        c.clipRRect(skia.RRect.MakeRectXY(skia.Rect(sx, sy, sx + sw, sy + sh), w * .1, w * .1), True)
        c.translate(sx, sy)
        screen(c, sw, sh, t)
        c.restore()
    else:
        rect(c, sx, sy, sw, sh * .16, "#4d8cff")
    rrect(c, -w * .16, -h / 2 + w * .04, w * .32, w * .05, 3, "#111111", 0)
    c.restore()


def chips_bag(c, x, y, s=1.0, rot=0.0, open_=True):
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    c.scale(s, s)
    pth = skia.Path()
    pth.moveTo(-58, -80)
    pth.lineTo(58, -80)
    pth.quadTo(66, 0, 58, 80)
    pth.lineTo(-58, 80)
    pth.quadTo(-66, 0, -58, -80)
    pth.close()
    shape(c, pth, "#ffcf2e")
    for i in range(7):
        line(c, [(-56 + i * 18.6, -80), (-50 + i * 18.6, -92)], INK, 4)
    rect(c, -60, -20, 120, 40, "#e8382f")
    text(c, "CHIPS", 0, 13, 34, "#ffffff", ow=5, shadow=False)
    ellipse(c, 0, 50, 26, 16, "#f5a623", 4)
    c.restore()


def chip(c, x, y, s=1.0, rot=0.0):
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    c.scale(s, s)
    ellipse(c, 0, 0, 22, 15, "#ffc94a", 4)
    curve(c, (-12, -2), (0, 6), (12, -2), "#e0a020", 3)
    c.restore()


def cane(c, x, y, length=430, rot=0.0):
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    line(c, [(0, -10), (0, length)], INK, 26)
    line(c, [(0, -10), (0, length)], "#8b5a2b", 16)
    pth = skia.Path()
    pth.moveTo(0, 0)
    pth.quadTo(0, -60, -50, -50)
    pth.quadTo(-70, -40, -66, -18)
    c.drawPath(pth, strokep(INK, 26))
    c.drawPath(pth, strokep("#8b5a2b", 16))
    c.restore()


def magnifier(c, x, y, rot=0.0, s=1.0):
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    c.scale(s, s)
    line(c, [(0, 0), (0, -70)], INK, 26)
    line(c, [(0, 0), (0, -70)], "#6b3b1f", 16)
    circle(c, 0, -140, 70, "#bfe8ff", 0, a=0.35)
    circle(c, 0, -140, 70, None, 14)
    circle(c, 0, -140, 70, None, 0)
    p = strokep("#ffd23f", 8)
    c.drawCircle(0, -140, 70, p)
    curve(c, (-40, -170), (-30, -190), (-6, -196), "#ffffff", 7, a=0.9)
    c.restore()


def controller(c, x, y, rot=0.0, s=1.0, col="#2f3242"):
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    c.scale(s, s)
    pth = skia.Path()
    pth.moveTo(-70, -30)
    pth.quadTo(0, -44, 70, -30)
    pth.quadTo(100, 10, 86, 46)
    pth.quadTo(70, 60, 50, 30)
    pth.lineTo(-50, 30)
    pth.quadTo(-70, 60, -86, 46)
    pth.quadTo(-100, 10, -70, -30)
    pth.close()
    shape(c, pth, col)
    for i, cl in enumerate(["#3ec46d", "#e3262b", "#4d8cff", "#ffd23f"]):
        a = i * math.pi / 2
        circle(c, 46 + math.cos(a) * 14, -6 + math.sin(a) * 14, 6, cl, 2)
    rect(c, -58, -10, 30, 8, "#888888")
    rect(c, -47, -21, 8, 30, "#888888")
    c.restore()


def paper(c, x, y, w, h, rot=0.0, title=None, lines=5, col="#ffffff", title_col="#2b2d3a", stamp=None,
          stamp_k=0.0, big=None, big_col="#2b2d3a"):
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    rrect(c, -w / 2 + 8, -h / 2 + 10, w, h, 10, "#000000", 0, a=0.18)
    rrect(c, -w / 2, -h / 2, w, h, 10, col)
    y0 = -h / 2 + 30
    if title:
        text(c, title, 0, -h / 2 + w * .15, w * .13, title_col, ow=0, shadow=False)
        y0 = -h / 2 + w * .25
    if big:
        text(c, big, 0, 8 + w * .06, w * .17, big_col, ow=w * .02, shadow=False)
    else:
        for i in range(lines):
            yy = y0 + i * (h - (y0 + h / 2) - 20) / max(1, lines)
            line(c, [(-w * .36, yy), (w * (.36 - .14 * (i % 2)), yy)], "#b9c0cc", 7)
    if stamp and stamp_k > 0:
        sc = lerp(2.4, 1.0, back(stamp_k))
        c.save()
        c.rotate(-14)
        c.scale(sc, sc)
        a = clamp(stamp_k * 3)
        rrect(c, -w * .42, -w * .14, w * .84, w * .26, 12, None, 10, a=a)
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(-w * .42, -w * .14, w * .42, w * .12), 12, 12),
                    strokep("#e3262b", 10, a))
        text(c, stamp, 0, w * .06, w * .17, "#e3262b", ow=0, shadow=False, a=a)
        c.restore()
    c.restore()


def bill(c, x, y, s=1.0, rot=0.0, label="50", wings=0.0, t=0.0):
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    c.scale(s, s)
    if wings:
        for sgn in (-1, 1):
            fl = math.sin(t * 22) * 25 * wings
            c.save()
            c.translate(sgn * 70, -10)
            c.rotate(sgn * (-20 + fl))
            pth = skia.Path()
            pth.moveTo(0, 0)
            pth.quadTo(sgn * 80, -70, sgn * 120, -40)
            pth.quadTo(sgn * 90, -20, sgn * 100, 0)
            pth.quadTo(sgn * 60, 10, 0, 10)
            pth.close()
            shape(c, pth, "#ffffff", 5)
            c.restore()
    rrect(c, -90, -48, 180, 96, 10, "#7cc576")
    rrect(c, -76, -36, 152, 72, 8, "#9ad690", 4)
    circle(c, 0, 0, 26, "#7cc576", 4)
    text(c, label, -50, 14, 34, "#2e6b2a", ow=0, shadow=False)
    text(c, "€", 52, 14, 34, "#2e6b2a", ow=0, shadow=False)
    c.restore()


def cocktail(c, x, y, s=1.0, rot=0.0):
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    c.scale(s, s)
    poly(c, [(-36, -60), (36, -60), (4, -10), (-4, -10)], "#ff8a3d", 5)
    line(c, [(0, -10), (0, 30)], INK, 6)
    line(c, [(-22, 30), (22, 30)], INK, 6)
    line(c, [(10, -60), (34, -110)], "#e3262b", 6)
    poly(c, [(14, -110), (60, -120), (40, -92)], "#ff5c8a", 4)
    circle(c, -26, -62, 12, "#ffd23f", 4)
    c.restore()


def sunglasses(c, x, y, s=1.0, rot=0.0):
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    c.scale(s, s)
    for sgn in (-1, 1):
        rrect(c, sgn * 50 - 40, -26, 80, 52, 18, "#1d1d27", 5)
    line(c, [(-10, -10), (10, -10)], INK, 7)
    c.restore()


def contract(c, x, y, w=300, rot=0.0, rip=0.0):
    """contract paper; rip 0..1 tears it in two halves flying apart."""
    h = w * 1.3
    if rip <= 0:
        paper(c, x, y, w, h, rot, title="CONTRAT", lines=4)
        text(c, "8 000 €", x, y + h * .28, w * .2, "#2e9d3a", ow=w * .02, shadow=False)
        return
    for sgn in (-1, 1):
        c.save()
        c.translate(x + sgn * rip * 120, y + rip * rip * 200)
        c.rotate(rot + sgn * rip * 30)
        c.clipRect(skia.Rect(-w if sgn < 0 else 0, -h, 0 if sgn < 0 else w, h))
        paper(c, 0, 0, w, h, 0, title="CONTRAT", lines=4)
        text(c, "8 000 €", 0, h * .28, w * .2, "#2e9d3a", ow=w * .02, shadow=False)
        c.restore()


def tv(c, x, y, w, h, screen=None, t=0.0, stand=True):
    if stand:
        rect(c, x - w * .2, y + h / 2, w * .4, 30, "#2b2d3a", OW)
    rrect(c, x - w / 2, y - h / 2, w, h, 14, "#23242e")
    rrect(c, x - w / 2 + 14, y - h / 2 + 14, w - 28, h - 28, 6, "#121a2e", 0)
    if screen:
        c.save()
        c.clipRect(skia.Rect(x - w / 2 + 14, y - h / 2 + 14, x + w / 2 - 14, y + h / 2 - 14))
        c.translate(x - w / 2 + 14, y - h / 2 + 14)
        screen(c, w - 28, h - 28, t)
        c.restore()


# ------------------------------------------------------------------ held dispatcher
def held(c, name, hx, hy, fa, side, pose, **kw):
    t = pose.t
    sgn = -1 if side == "l" else 1
    if name == "phone":
        phone(c, hx + sgn * 6, hy - 40, rot=kw.get("rot", sgn * 6), screen=kw.get("screen"),
              glow=kw.get("glow", 0), t=t)
        circle(c, hx, hy - 4, 19, "#ffffff", 5)   # thumb over the phone
    elif name == "phone_ear":
        phone(c, hx - sgn * 8, hy - 30, w=70, h=130, rot=sgn * -18)
        circle(c, hx, hy, 19, "#ffffff", 5)
    elif name == "chips":
        chips_bag(c, hx, hy - 50, s=kw.get("s", .8), rot=sgn * 8)
        circle(c, hx, hy, 19, "#ffffff", 5)
    elif name == "chip":
        chip(c, hx, hy - 22, s=1.0, rot=20)
    elif name == "cane":
        cane(c, hx, hy, length=kw.get("length", 420) - (hy * 0), rot=kw.get("rot", 0))
        circle(c, hx, hy, 19, "#ffffff", 5)
    elif name == "magnifier":
        magnifier(c, hx, hy + 10, rot=kw.get("rot", sgn * 15), s=kw.get("s", 1.0))
        circle(c, hx, hy, 19, "#ffffff", 5)
    elif name == "controller":
        controller(c, hx + sgn * -40, hy - 6, s=0.9)
    elif name == "sunglasses":
        sunglasses(c, hx, hy - 20, s=0.8, rot=sgn * 10)
        circle(c, hx, hy, 19, "#ffffff", 5)
    elif name == "cocktail":
        cocktail(c, hx, hy - 30, s=1.0)
        circle(c, hx, hy, 19, "#ffffff", 5)
    elif name == "ticket":
        paper(c, hx, hy - 60, 170, 110, rot=sgn * 8, title="BILLET", lines=2, col="#fff6d6")
        circle(c, hx, hy, 19, "#ffffff", 5)
    elif name == "contract":
        contract(c, hx, hy - 120, w=220, rot=kw.get("rot", 0), rip=kw.get("rip", 0))
        circle(c, hx, hy, 19, "#ffffff", 5)
    elif name == "bill":
        bill(c, hx, hy - 30, s=0.7, rot=20)
        circle(c, hx, hy, 19, "#ffffff", 5)
    elif name == "fist":
        pass


# ------------------------------------------------------------------ vehicles & free props
def car(c, x, y, s=1.0, t=0.0, col="#e3413b", dir=-1):
    """side-view hatchback, wheels on y. dir=-1 drives left."""
    c.save()
    c.translate(x, y)
    c.scale(s * (-dir), s)
    pth = skia.Path()
    pth.moveTo(-230, -50)
    pth.lineTo(-230, -130)
    pth.quadTo(-225, -150, -190, -150)
    pth.lineTo(-120, -150)
    pth.lineTo(-60, -250)
    pth.lineTo(120, -250)
    pth.quadTo(150, -250, 170, -210)
    pth.lineTo(200, -150)
    pth.quadTo(240, -145, 240, -110)
    pth.lineTo(240, -50)
    pth.close()
    shape(c, pth, col)
    poly(c, [(-100, -150), (-50, -232), (20, -232), (20, -150)], "#bfe3ff", 5)
    poly(c, [(40, -150), (40, -232), (115, -232), (165, -150)], "#bfe3ff", 5)
    rrect(c, 200, -130, 40, 26, 8, "#ffe066", 4)
    rrect(c, -232, -130, 24, 26, 6, "#ff8a3d", 4)
    line(c, [(30, -150), (30, -50)], mix(col, "#000000", 0.3), 4)
    for wx in (-140, 140):
        circle(c, wx, -40, 52, "#2b2d3a")
        circle(c, wx, -40, 24, "#c9ced6", 4)
        a = t * 30
        line(c, [(wx + math.cos(a) * 22, -40 + math.sin(a) * 22), (wx - math.cos(a) * 22, -40 - math.sin(a) * 22)], INK, 4)
    c.restore()


def calendar(c, x, y, day, sub="", s=1.0, rot=0.0, flip=0.0, prev=None, col="#e3413b"):
    """tear-off calendar page; flip 0..1 tears the previous page away."""
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    c.scale(s, s)
    rrect(c, -230 + 14, -250 + 16, 460, 520, 28, "#000000", 0, a=0.2)
    rrect(c, -230, -250, 460, 520, 28, "#ffffff")
    pth = skia.Path()
    pth.addRRect(skia.RRect.MakeRectXY(skia.Rect(-230, -250, 230, -90), 28, 28))
    shape(c, pth, col)
    rect(c, -228, -120, 456, 30, col)
    line(c, [(-230, -90), (230, -90)], INK, OW)
    for k in (-120, 120):
        rrect(c, k - 14, -290, 28, 80, 12, "#c9ced6")
    text(c, day, 0, 80 + (0 if len(day) < 7 else 0), 118 if len(day) < 7 else 92, "#2b2d3a", ow=0, shadow=False)
    if sub:
        text(c, sub, 0, 190, 54, "#8a8f9c", ow=0, shadow=False)
    text(c, "2026", 0, -140, 60, "#ffffff", ow=0, shadow=False)
    if prev and flip < 1:
        c.save()
        k = flip
        c.translate(0, -90 + k * 900)
        c.rotate(k * 40)
        rrect(c, -230, 0, 460, 360, 20, "#ffffff")
        text(c, prev, 0, 170, 118 if len(prev) < 7 else 92, "#2b2d3a", ow=0, shadow=False)
        c.restore()
    c.restore()


def heart(c, x, y, r, col="#ff4f6d", ow=5, a=1.0):
    pth = skia.Path()
    pth.moveTo(x, y + r * 0.9)
    pth.cubicTo(x - r * 1.6, y - r * 0.2, x - r * 0.7, y - r * 1.4, x, y - r * 0.5)
    pth.cubicTo(x + r * 0.7, y - r * 1.4, x + r * 1.6, y - r * 0.2, x, y + r * 0.9)
    shape(c, pth, col, ow, a=a)


def sparkle(c, x, y, r, col="#ffffff", a=1.0, rot=0.0):
    pth = skia.Path()
    for i in range(8):
        ang = math.radians(rot + i * 45)
        rr = r if i % 2 == 0 else r * 0.3
        px, py = x + math.cos(ang) * rr, y + math.sin(ang) * rr
        pth.moveTo(px, py) if i == 0 else pth.lineTo(px, py)
    pth.close()
    shape(c, pth, col, 4, a=a)


def symbol(c, ch, x, y, size=120, col="#ffffff", k=1.0, rot=0.0):
    """! ? ... symbols with a pop scale k."""
    if k <= 0:
        return
    text(c, ch, x, y, size, col, ow=size * 0.14, scale=k, rot=rot)


def dust(c, x, y, k, n=5, s=1.0):
    """expanding dust puffs; k 0..1 life."""
    if k <= 0 or k >= 1:
        return
    for i in range(n):
        dx = (i - (n - 1) / 2) * 50 * s * (0.6 + k)
        r = (24 + 18 * k) * s * (1 - abs(i - (n - 1) / 2) * 0.15)
        circle(c, x + dx, y - 20 * k * s - (i % 2) * 10, r, "#f2efe9", 4, a=1 - k)


def bubble(c, x, y, w, h, txt, size=46, k=1.0, tail=(0, 1), col="#ffffff", txt_col="#2b2d3a", lines=None):
    """speech bubble centred on (x, y); tail=(dx, dy) direction of the pointer."""
    if k <= 0:
        return
    c.save()
    c.translate(x, y)
    c.scale(k, k)
    pth = skia.Path()
    pth.addRRect(skia.RRect.MakeRectXY(skia.Rect(-w / 2, -h / 2, w / 2, h / 2), 36, 36))
    tx, ty = tail
    tp = skia.Path()
    bx = tx * w * 0.25
    tp.moveTo(bx - 26, h / 2 - 4 if ty > 0 else -h / 2 + 4)
    tp.lineTo(bx + tx * 70, (h / 2 + 70) * (1 if ty > 0 else -1))
    tp.lineTo(bx + 26, h / 2 - 4 if ty > 0 else -h / 2 + 4)
    tp.close()
    path = skia.Op(pth, tp, skia.PathOp.kUnion_PathOp)
    shape(c, path, col, 7)
    ls = lines or [txt]
    for i, s in enumerate(ls):
        yy = (i - (len(ls) - 1) / 2) * size * 1.1 + size * 0.36
        text(c, s, 0, yy, size, txt_col, ow=0, shadow=False)
    c.restore()


def thought(c, x, y, w, h, k=1.0, draw=None, tail_to=None):
    """thought cloud with a content callback draw(c) in local coords (centre 0,0)."""
    if k <= 0:
        return
    if tail_to:
        for i, r in enumerate((14, 22, 32)):
            f = (i + 1) / 4
            circle(c, lerp(tail_to[0], x, f), lerp(tail_to[1], y + h / 2, f), r * k, "#ffffff", 5)
    c.save()
    c.translate(x, y)
    c.scale(k, k)
    pth = skia.Path()
    n = 12
    for i in range(n):
        a = i * 2 * math.pi / n
        pth.addCircle(math.cos(a) * w * 0.45, math.sin(a) * h * 0.42, min(w, h) * 0.2)
    pth.addOval(skia.Rect(-w * 0.47, -h * 0.44, w * 0.47, h * 0.44))
    pth.setFillType(skia.PathFillType.kWinding)
    simple = skia.Op(pth, skia.Path(), skia.PathOp.kUnion_PathOp) or pth
    shape(c, simple, "#ffffff", 7)
    if draw:
        draw(c)
    c.restore()


def back_head(c, x, y, s, hair="#5a3418", skin="#ffe3cf", top="#e2412f", t=0.0, quiff=True):
    """character seen from behind, shoulders up (over-the-shoulder / couch shots)."""
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    pth = skia.Path()
    pth.moveTo(-150, 260)
    pth.quadTo(-150, 60, 0, 60)
    pth.quadTo(150, 60, 150, 260)
    pth.close()
    shape(c, pth, top)
    rrect(c, -24, 0, 48, 80, 10, skin, 5)
    for sgn in (-1, 1):
        ellipse(c, sgn * 140, -150, 22, 30, skin, 5)
    ellipse(c, 0, -150, 150, 154, hair)
    if quiff:
        for i in range(5):
            curve(c, (-90 + i * 45, -260), (-70 + i * 45, -180), (-80 + i * 45, -80), mix(hair, "#000000", .25), 6)
    c.restore()


# ------------------------------------------------------------------ wardrobe & beauty
def dress(c, x, y, s=1.0, rot=0.0, col="#e3413b"):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    poly(c, [(-40, -100), (40, -100), (50, -30), (110, 110), (-110, 110), (-50, -30)], col)
    line(c, [(-40, -100), (-30, -140)], INK, 6)
    line(c, [(40, -100), (30, -140)], INK, 6)
    rrect(c, -52, -40, 104, 18, 8, mix(col, "#ffffff", 0.4), 4)
    c.restore()


def shirt(c, x, y, s=1.0, rot=0.0, col="#4d8cff"):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    poly(c, [(-60, -80), (-20, -90), (20, -90), (60, -80), (110, -30), (80, 0), (60, -20), (60, 90), (-60, 90),
             (-60, -20), (-80, 0), (-110, -30)], col)
    curve(c, (-20, -90), (0, -60), (20, -90), INK, 5)
    c.restore()


def sneaker(c, x, y, s=1.0, rot=0.0, col="#ffffff"):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    pth = skia.Path()
    pth.moveTo(-90, 20); pth.lineTo(-90, -40); pth.quadTo(-60, -60, -20, -50); pth.lineTo(20, -10)
    pth.quadTo(90, -10, 95, 20); pth.close()
    shape(c, pth, col)
    rect(c, -92, 12, 188, 18, "#e3413b", OW)
    for i in range(3):
        line(c, [(-40 + i * 16, -40 + i * 10), (-24 + i * 16, -48 + i * 10)], INK, 4)
    c.restore()


def heel(c, x, y, s=1.0, rot=0.0, col="#ff4f8b"):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    pth = skia.Path()
    pth.moveTo(-90, -50); pth.quadTo(-80, -10, -40, 0); pth.lineTo(70, 20); pth.quadTo(95, 25, 90, 35)
    pth.lineTo(-20, 30); pth.quadTo(-70, 20, -90, 30); pth.close()
    shape(c, pth, col)
    poly(c, [(-88, 28), (-74, 28), (-78, 100), (-84, 100)], col, 5)
    c.restore()


def lipstick(c, x, y, s=1.0, rot=0.0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    rrect(c, -16, -10, 32, 60, 6, "#d4a537")
    rrect(c, -12, -40, 24, 34, 6, "#e3263b")
    c.restore()


def mirror(c, x, y, w=420, h=520):
    rrect(c, x - w / 2 - 22, y - h / 2 - 22, w + 44, h + 44, w / 2, "#e7c27a")
    rrect(c, x - w / 2, y - h / 2, w, h, w / 2, "#cfeefc")
    line(c, [(x - w * .25, y - h * .25), (x - w * .05, y - h * .38)], "#ffffff", 14, a=0.8)
    for i in range(6):
        a = i / 5 * math.pi
        circle(c, x - math.cos(a) * (w / 2 + 40), y - h / 2 + 60 - math.sin(a) * 60 + (0 if i in (0, 5) else 0), 14, "#fff6c9", 4)


def umbrella(c, x, y, s=1.0, rot=0.0, col="#4d8cff"):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    pth = skia.Path()
    pth.moveTo(-170, 0); pth.quadTo(-160, -150, 0, -160); pth.quadTo(160, -150, 170, 0)
    for i in range(4):
        x0 = 170 - i * 85
        pth.quadTo(x0 - 42, -30, x0 - 85, 0)
    pth.close()
    shape(c, pth, col)
    line(c, [(0, -160), (0, 170)], INK, 8)
    curve(c, (0, 170), (0, 200), (-30, 195), INK, 8)
    c.restore()


def rain_cloud(c, x, y, t, s=1.0, bolt=False):
    c.save(); c.translate(x, y); c.scale(s, s)
    rnd_ = [(-120, 20, 70), (-40, -20, 90), (60, -10, 80), (130, 25, 60), (0, 35, 70)]
    for (dx, dy, r) in rnd_:
        circle(c, dx, dy, r, "#7d8597", OW)
    for (dx, dy, r) in rnd_:
        circle(c, dx, dy, r - 6, "#7d8597", 0)
    for i in range(14):
        rx = -160 + (i * 53) % 320
        ry = 80 + ((t * 900 + i * 137) % 600)
        line(c, [(rx, ry), (rx - 10, ry + 40)], "#59c4ff", 7)
    if bolt and int(t * 6) % 3 == 0:
        poly(c, [(10, 60), (-30, 160), (10, 160), (-20, 260), (60, 130), (20, 130), (50, 60)], "#ffd23f", 5)
    c.restore()


def tumbleweed(c, x, y, r, t):
    c.save(); c.translate(x, y); c.rotate(t * 400)
    circle(c, 0, 0, r, "#c9a36b", OW)
    for i in range(7):
        a = i * 0.9
        c.drawArc(skia.Rect(-r * .8, -r * .8, r * .8, r * .8), a * 57, 140, False, strokep("#8a6a3e", 6))
        c.drawArc(skia.Rect(-r * .5, -r * .5, r * .5, r * .5), a * 80, 120, False, strokep("#8a6a3e", 5))
    c.restore()


def popcorn(c, x, y, s=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    for i in range(7):
        circle(c, -50 + (i % 4) * 33, -90 - (i // 4) * 30, 26, "#fff6d6", 4)
    poly(c, [(-70, -80), (70, -80), (50, 80), (-50, 80)], "#ffffff")
    for i in range(3):
        poly(c, [(-60 + i * 46, -80), (-38 + i * 46, -80), (-30 + i * 40, 80), (-46 + i * 40, 80)], "#e3413b", 0)
    poly(c, [(-70, -80), (70, -80), (50, 80), (-50, 80)], None)
    c.restore()


def broken_clock(c, x, y, s, t):
    c.save(); c.translate(x, y); c.scale(s, s)
    for sg in (-1, 1):
        circle(c, sg * 70, -95, 34, "#e3413b")
    circle(c, 0, 0, 110, "#e3413b")
    circle(c, 0, 0, 88, "#ffffff")
    line(c, [(-60, -50), (-10, 0), (-40, 30), (20, 60)], INK, 6)
    line(c, [(10, -80), (30, -30), (70, -10)], INK, 6)
    for i in range(3):
        a = t * 3 + i * 2
        pth = skia.Path()
        cx_, cy_ = 120 + i * 40, -60 + i * 50
        pth.moveTo(cx_, cy_)
        for k in range(12):
            pth.lineTo(cx_ + (k % 2) * 30 + math.sin(a) * 6, cy_ - k * 8)
        c.drawPath(pth, strokep("#9aa3b0", 5))
    text(c, "BIP?", 0, 20, 50, "#8a8f9c", ow=0, shadow=False)
    c.restore()


def battery(c, x, y, s=1.0, t=0.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    rrect(c, -120, -60, 240, 120, 20, "#ffffff")
    rrect(c, 120, -24, 22, 48, 6, INK, 0)
    if int(t * 3) % 2 == 0:
        rrect(c, -104, -44, 24, 88, 8, "#e3262b", 0)
    text(c, "0 %", 0, 24, 64, "#e3262b", ow=0, shadow=False)
    c.restore()


def digital_clock(c, x, y, txt, s=1.0, col="#e3262b", blink_t=0.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    rrect(c, -220, -110, 440, 220, 36, "#2b2d3a")
    rrect(c, -190, -80, 380, 160, 20, "#111318", 0)
    show = txt if int(blink_t * 2) % 2 == 0 or ":" not in txt else txt.replace(":", " ")
    text(c, show, 0, 50, 140, col, ow=0, shadow=False, ui=True)
    c.restore()
