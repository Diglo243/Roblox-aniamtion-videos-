"""World-space effects (STYLE_BIBLE §8). Coordinates are world px; t = seconds since the effect started."""
import math
import random

import skia

from .gfx import col, fill, stroke, glow, rad_grad, lin_grad, shader_paint, clamp, ease_out, ease_in_out, pop, lerp, noise1, font, draw_text

SCREEN = skia.BlendMode.kScreen


def heart_path(cx, cy, s):
    p = skia.Path()
    p.moveTo(cx, cy + s * 0.35)
    p.cubicTo(cx - s * 1.0, cy - s * 0.25, cx - s * 0.5, cy - s * 0.95, cx, cy - s * 0.45)
    p.cubicTo(cx + s * 0.5, cy - s * 0.95, cx + s * 1.0, cy - s * 0.25, cx, cy + s * 0.35)
    p.close()
    return p


def emote(c, kind, x, y, t, scale=1.0):
    """Marks above a head: ! ? rays hearts anger zzz sweat."""
    a = clamp(t / 0.08)
    s = pop(t, 0.15) * scale
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    if kind == "!":
        draw_text(c, "!", 0, 0, font("poppins800", 64), fill(0xFFFFFFFF, a))
    elif kind == "?":
        draw_text(c, "?", 0, 0, font("poppins800", 64), fill(0xFFFFFFFF, a))
    elif kind == "?!":
        draw_text(c, "?!", 0, 0, font("poppins800", 64), fill(0xFFFFFFFF, a))
    elif kind == "rays":
        k = 0.7 + 0.3 * math.sin(t * 14)
        for ang in (-50, -25, 0, 25, 50):
            r = math.radians(ang - 90)
            c.drawLine(math.cos(r) * 30, math.sin(r) * 30, math.cos(r) * (30 + 26 * k), math.sin(r) * (30 + 26 * k), stroke(0xFFFFFFFF, 6, a=a))
    elif kind == "hearts":
        for k in range(4):
            u = (t * 0.6 + k * 0.27) % 1.0
            hx = (k - 1.5) * 26 + 10 * math.sin(t * 3 + k)
            c.drawPath(heart_path(hx, -u * 120, 14 * (1 - 0.3 * u)), fill("red", a * (1 - u)))
    elif kind == "anger":
        p = skia.Path()
        for q in range(4):
            r = math.radians(q * 90 + 45)
            cx, cy = math.cos(r) * 18, math.sin(r) * 18
            p.moveTo(cx * 0.4, cy * 0.4)
            p.quadTo(cx * 1.4, cy * 0.2 if q % 2 else cy * 1.4, cx * 1.6, cy * 1.6)
        c.drawPath(p, stroke("red", 7, a=a))
    elif kind == "zzz":
        for k in range(3):
            u = (t * 0.5 + k * 0.33) % 1.0
            draw_text(c, "z", k * 22 + u * 30, -u * 90, font("poppins700", 30 + k * 8), fill(0xFFFFFFFF, a * (1 - u)))
    elif kind == "sweat":
        p = skia.Path()
        p.moveTo(0, -26)
        p.quadTo(16, 0, 0, 12)
        p.quadTo(-16, 0, 0, -26)
        c.drawPath(p, fill(0xFFA9CBFF, a))
    elif kind == "music":
        draw_text(c, "♪", 0, 0, font("poppins700", 50), fill(0xFFFFFFFF, a))
    c.restore()


def storm_cloud(c, x, y, t, w=420, rain=0.0, lightning=None, color=0xFF2E323C, red=False):
    """Dark puffy cloud; rain 0..1; lightning = list of strike times (seconds since start)."""
    a = clamp(t / 0.3)
    bob = 6 * math.sin(t * 1.3)
    c.save()
    c.translate(x, y + bob)
    s = 0.85 + 0.15 * ease_out(clamp(t / 0.35))
    c.scale(s, s)
    puffs = ((-0.32, 0.05, 0.22), (-0.12, -0.12, 0.27), (0.12, -0.08, 0.25), (0.3, 0.06, 0.2), (0.0, 0.1, 0.24), (-0.2, 0.14, 0.18), (0.2, 0.14, 0.18))
    flash = 0.0
    for lt in (lightning or []):
        if 0 <= t - lt < 0.25:
            flash = max(flash, 1 - (t - lt) / 0.25)
    if rain > 0:
        rng = random.Random(3)
        for k in range(int(46 * rain)):
            rx = rng.uniform(-0.45, 0.45) * w
            sp = rng.uniform(500, 700)
            ry = (rng.uniform(0, 600) + t * sp) % 600 + 0.12 * w
            c.drawLine(rx, ry, rx - 6, ry + 34, stroke(0xFF9AA6C4, 2.5, a=0.45 * a))
    if flash > 0:
        bolt = skia.Path()
        bolt.moveTo(0.02 * w, 0.12 * w)
        bolt.lineTo(-0.06 * w, 0.42 * w)
        bolt.lineTo(0.03 * w, 0.42 * w)
        bolt.lineTo(-0.05 * w, 0.75 * w)
        bolt.lineTo(0.12 * w, 0.32 * w)
        bolt.lineTo(0.03 * w, 0.32 * w)
        bolt.lineTo(0.1 * w, 0.12 * w)
        bolt.close()
        bc = "red" if red else 0xFFD8DEF0
        c.drawPath(bolt, fill(bc, flash, blur=10))
        c.drawPath(bolt, fill(bc, flash))
        glow(c, 0, 0.1 * w, w, "red" if red else 0xFF8FA0D0, 0.5 * flash)
    for (px, py, pr) in puffs:
        c.drawCircle(px * w, py * w, pr * w, shader_paint(rad_grad((px * w - pr * w * 0.3, py * w - pr * w * 0.4), pr * w * 1.3,
                                                                   [col(0xFF4A4F5C, a), col(color, a), col(0xFF1E2128, a)], [0, 0.5, 1])))
    if red:
        glow(c, 0, 0, w * 0.8, "red", 0.35 * a)
    c.restore()


def rain(c, t, x0=-1400, x1=1400, y0=-2400, y1=0, density=1.0, alpha=0.35):
    rng = random.Random(11)
    n = int(220 * density)
    for k in range(n):
        rx = rng.uniform(x0, x1)
        sp = rng.uniform(1300, 1800)
        ln = rng.uniform(26, 46)
        ry = y0 + ((rng.uniform(0, y1 - y0) + t * sp) % (y1 - y0))
        c.drawLine(rx, ry, rx - 5, ry + ln, stroke(0xFFAAB4CC, 2.2, a=alpha * rng.uniform(0.5, 1)))


def stars(c, t, x0=-1300, x1=1300, y0=-2300, y1=-700, n=70):
    rng = random.Random(5)
    for k in range(n):
        sx, sy = rng.uniform(x0, x1), rng.uniform(y0, y1)
        tw = 0.5 + 0.5 * math.sin(t * rng.uniform(1, 3) + k)
        c.drawCircle(sx, sy, rng.uniform(1.5, 3.2), fill(0xFFFFFFFF, 0.25 + 0.5 * tw))


def big_heart(c, x, y, t, size=90, beat=True, crack=0.0, alpha=1.0):
    s = size * (1 + (0.08 * max(0, math.sin(t * 7)) if beat else 0)) * ease_out(clamp(t / 0.25))
    glow(c, x, y, size * 2.4, "red", 0.6 * alpha)
    c.drawPath(heart_path(x, y, s), fill("red", alpha, blur=size * 0.12))
    c.drawPath(heart_path(x, y, s * 0.96), fill(0xFFFF4A63, alpha))
    if crack > 0:
        p = skia.Path()
        p.moveTo(x, y - s * 0.45)
        p.lineTo(x - s * 0.12, y - s * 0.15)
        p.lineTo(x + s * 0.1, y + s * 0.02)
        p.lineTo(x - s * 0.04, y + s * 0.33)
        c.drawPath(p, stroke(0xFF0B0D12, 6 * crack))


def hearts_rise(c, x, y, t, n=7, spread=120, alpha=1.0):
    rng = random.Random(int(x) % 97)
    for k in range(n):
        ph = rng.random()
        u = (t * 0.45 + ph) % 1.0
        hx = x + rng.uniform(-spread, spread) + 12 * math.sin(t * 2 + k)
        hy = y - u * 260
        c.drawPath(heart_path(hx, hy, rng.uniform(10, 18)), fill("red", alpha * clamp(t / 0.3) * (1 - u) ** 0.7))


def thread(c, p0, p1, t, tension=0.0, broken=0.0, glow_a=1.0):
    """Red thread between two points; tension 0 (slack) .. 1 (taut, trembling); broken 0..1."""
    mx, my = (p0[0] + p1[0]) / 2, (p0[1] + p1[1]) / 2
    sag = lerp(90, 0, tension) + (4 * math.sin(t * 40) if tension > 0.8 else 0)
    if broken > 0:
        gap = 30 + 200 * ease_out(broken)
        for side, (ex, ey) in ((-1, p0), (1, p1)):
            ox = mx + side * gap
            p = skia.Path()
            p.moveTo(ex, ey)
            p.quadTo((ex + ox) / 2, (ey + my) / 2 + sag * 0.5 + 120 * broken, ox, my + 160 * broken)
            c.drawPath(p, stroke("red", 6, a=0.4 * glow_a, blur=8))
            c.drawPath(p, stroke("red", 4))
        return
    p = skia.Path()
    p.moveTo(*p0)
    p.quadTo(mx, my + sag * 2, *p1)
    c.drawPath(p, stroke("red", 10, a=0.35 * glow_a, blur=10))
    c.drawPath(p, stroke("red", 4.5))
    if tension > 0.6:
        for k in range(3):
            rr = 40 + ((t * 120 + k * 50) % 150)
            c.drawCircle(mx, my + sag, rr, stroke("red", 2.5, a=0.5 * (1 - (rr - 40) / 150)))


def papers(c, x, y_floor, t, n=8, spread=320, seed=1, labels=("$$$", "!", "", "")):
    """Papers/envelopes raining down and piling up around a point (overload)."""
    rng = random.Random(seed)
    for k in range(n):
        t0 = k * 0.18
        u = clamp((t - t0) / 0.7)
        if u <= 0:
            continue
        px = x + rng.uniform(-spread, spread)
        rot = rng.uniform(-35, 35) * (1 - u) + rng.uniform(-12, 12)
        py = lerp(y_floor - 900, y_floor - 40 - rng.uniform(0, 30), ease_in_out(u))
        c.save()
        c.translate(px, py)
        c.rotate(rot)
        env_ = k % 3 == 0
        if env_:
            c.drawRect(skia.Rect.MakeXYWH(-50, -34, 100, 68), fill(0xFFF0F1F4))
            pth = skia.Path()
            pth.moveTo(-50, -34)
            pth.lineTo(0, 4)
            pth.lineTo(50, -34)
            c.drawPath(pth, stroke(0xFFB9BCC4, 3))
            c.drawCircle(46, -30, 9, fill("red"))
        else:
            c.drawRect(skia.Rect.MakeXYWH(-40, -52, 80, 104), fill(0xFFF0F1F4))
            for q in range(4):
                c.drawLine(-26, -34 + q * 16, 26, -34 + q * 16, stroke(0xFFB9BCC4, 4))
            lab = labels[k % len(labels)]
            if lab:
                draw_text(c, lab, 0, 40, font("inter800", 22), fill("red"))
        c.restore()


def scribble(c, x, y, t, untangle=0.0, size=110):
    """Red stress tangle that can unravel into a line (untangle 0..1)."""
    rng = random.Random(4)
    pts = []
    n = 60
    for k in range(n):
        u = k / (n - 1)
        ang = u * 18 + rng.uniform(-0.4, 0.4)
        r = size * (0.35 + 0.65 * abs(math.sin(u * 7 + 0.5))) * (1 - untangle)
        tx = x + (u - 0.5) * size * 3.4 * untangle
        ty = y + 20 * math.sin(u * 6 + t * 2) * untangle
        pts.append((tx + math.cos(ang + t * 0.8) * r, ty + math.sin(ang + t * 0.8) * r * 0.8))
    p = skia.Path()
    p.moveTo(*pts[0])
    for k in range(1, len(pts) - 1, 2):
        p.quadTo(*pts[k], *pts[k + 1])
    a = clamp(t / 0.3)
    c.drawPath(p, stroke("red", 12, a=0.3 * a, blur=10))
    c.drawPath(p, stroke("red", 5.5, a=a))


def ring_world(c, x, y, t, r0=70, span=220, n=3, color="red"):
    for k in range(n):
        rr = r0 + ((t * 150 + k * span / n) % span)
        c.drawCircle(x, y, rr, stroke(color, 3.5, a=0.7 * (1 - (rr - r0) / span)))


def tear_drops(c, x, y, t):
    for k in range(3):
        u = (t * 0.9 + k * 0.33) % 1.0
        c.drawCircle(x + (k - 1) * 8, y + u * 80, 6 * (1 - u * 0.5), fill(0xFFA9CBFF, 0.8 * (1 - u)))


def phone_buzz(c, x, y, t, n=3):
    k = 0.6 + 0.4 * math.sin(t * 20)
    for s in (-1, 1):
        for q in range(n):
            r = 40 + q * 18
            p = skia.Path()
            p.addArc(skia.Rect.MakeXYWH(x - r, y - r, 2 * r, 2 * r), (0 if s > 0 else 180) - 30, 60)
            c.drawPath(p, stroke(0xFFFFFFFF, 4, a=0.6 * k * (1 - q / n)))


def dust(c, x0, x1, y0, y1, t, n=26, color="warm", alpha=0.35):
    """Floating motes in a light cone (atmosphere)."""
    rng = random.Random(21)
    for k in range(n):
        bx = rng.uniform(x0, x1)
        by = rng.uniform(y0, y1)
        px = bx + 30 * math.sin(t * 0.3 + k)
        py = by - ((t * 12 + k * 40) % (y1 - y0))
        if py < y0:
            py += (y1 - y0)
        c.drawCircle(px, py, rng.uniform(1.5, 3), fill(color, alpha * (0.4 + 0.6 * abs(math.sin(t + k)))))


def shield(c, x, y, t, r=330, crack=0.0):
    """Protective bubble around someone (emotional protection)."""
    k = ease_out(clamp(t / 0.35))
    rr = r * (0.6 + 0.4 * k)
    c.drawCircle(x, y, rr, shader_paint(rad_grad((x, y), rr, [col(0xFF000000, 0), col("red", 0.06 * k), col("red", 0.22 * k)], [0, 0.75, 1])))
    c.drawCircle(x, y, rr, stroke("red", 14, a=0.35 * k, blur=12))
    c.drawCircle(x, y, rr, stroke("red", 4.5, a=0.9 * k))
    for q in range(16):
        ang = q / 16 * 2 * math.pi + t * 0.3
        c.drawLine(x + math.cos(ang) * (rr - 14), y + math.sin(ang) * (rr - 14), x + math.cos(ang) * (rr - 4), y + math.sin(ang) * (rr - 4),
                   stroke("red", 3, a=0.6 * k))
