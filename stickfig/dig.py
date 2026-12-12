"""DIGGING TO THE LIGHT — MOTIVATION vs DISCIPLINE vs OBSESSION, underground cross-section, 12 s, 9:16."""
import math
import random
import cairo
from rig import *

U = 600 / 7.0
XS = {'mot': 200.0, 'dis': 540.0, 'obs': 880.0}
SHAFT_W = 230
FLOOR = 2700.0
CEIL0 = FLOOR - 700.0
STAND_H = 690.0                   # feet are this far below the ceiling while digging

_r = random.Random(31)
ROCKS = [(_r.uniform(-700, 1800), _r.uniform(60, 3400), _r.uniform(10, 46), _r.uniform(0, 3.1)) for _ in range(420)]
EMBERS = [(_r.uniform(-700, 1800), _r.uniform(1200, 3300), _r.uniform(3, 7)) for _ in range(90)]
ROOTS = [(_r.uniform(-600, 1700), _r.uniform(60, 260), _r.uniform(-0.6, 0.6)) for _ in range(30)]
BANDS = [(0, hx('1E2418')), (70, hx('2A2019')), (520, hx('231A15')), (1150, hx('1B1714')), (1800, hx('171517')),
         (2500, hx('111013')), (4000, None)]


# ---------------------------------------------------------------- progress (ceiling depth)
def ceil_mot(t):
    return CEIL0 - 230 * eout(seg(t, 2.5, 2.95))


def ceil_dis(t):
    if t < 8.9:
        return CEIL0 - (CEIL0 - 40) * seg(t, 2.5, 8.5) * (1 if t < 8.5 else 1) - 60 * ss(8.5, 8.9, t)
    return -20.0


def ceil_obs(t):
    if t < 8.45:
        return CEIL0 * (1 - seg(t, 2.5, 8.45) ** 0.8)
    return -20.0


CEIL = {'mot': ceil_mot, 'dis': ceil_dis, 'obs': ceil_obs}
PERIOD = {'mot': 0.15, 'dis': 0.3, 'obs': 0.22}
BREAK = {'dis': 8.9, 'obs': 8.45}


def swing(t, who):
    """0 = wound up (pick low behind), 1 = strike (pick up at ceiling)."""
    if who == 'mot':
        if not 2.5 <= t < 2.95:
            return 0.0
    elif not 2.5 <= t < BREAK[who]:
        return 0.0
    p = frac((t - 2.5) / PERIOD[who])
    return eio(seg(p, 0.0, 0.45)) - eio(seg(p, 0.55, 1.0))


WIND = dict(lean=-0.05, head=-0.45, h1=(-0.55, -0.6), h2=(-0.35, -0.35))
STRIKE = dict(lean=0.05, head=-0.6, h1=(0.45, -3.85), h2=(0.25, -3.45))
IDLE = dict(lean=0.0, head=-0.55, h1=(0.55, 0.15), h2=(0.3, 0.2))
SIT = dict(lean=0.45, head=0.75, th1=2.1, sh1=-2.6, th2=2.0, sh2=-2.5, h1=(1.25, -0.3), h2=(1.1, -0.2))
WIN = dict(lean=-0.12, head=-0.42, h1=(0.75, -4.1), h2=(-0.75, -3.95))
HIPS = dict(lean=0.0, head=-0.2, h1=(0.32, 0.05), h2=(-0.05, 0.05))
P = {k: resolve(v) for k, v in dict(WIND=WIND, STRIKE=STRIKE, IDLE=IDLE, SIT=SIT, WIN=WIN, HIPS=HIPS).items()}


def state(t, who):
    """pose, feet y, has pick"""
    x = XS[who]
    c = CEIL[who](t)
    feet = c + STAND_H
    if t < 2.5:
        q = blend(P['IDLE'], P['WIND'], ss(2.2, 2.5, t))
        q['lean'] += math.sin(t * 2.4 + x) * 0.015
        return q, feet, True
    if who == 'mot':
        if t < 2.95:
            return blend(P['WIND'], P['STRIKE'], swing(t, who)), feet, True
        k = eio(seg(t, 3.0, 3.6))
        q = blend(P['IDLE'], P['SIT'], k)
        q['lean'] += 0.06 * ss(4.5, 8, t) + math.sin(t * 1.6) * 0.02 * k
        q['head'] += 0.1 * ss(4.5, 8, t)
        return q, feet, t < 3.2
    tb = BREAK[who]
    if t < tb:
        return blend(P['WIND'], P['STRIKE'], swing(t, who)), feet, True
    # climb out onto the surface
    k = eio(seg(t, tb, tb + 0.7))
    feet = lerp(c + STAND_H if False else (CEIL[who](tb - 1e-3) + STAND_H), -2.0, k)
    q = blend(P['STRIKE'], P['IDLE'], ss(tb, tb + 0.3, t))
    end = P['WIN'] if who == 'obs' else P['HIPS']
    q = blend(q, end, eback(seg(t, tb + 0.6, tb + 1.1)) if who == 'obs' else eio(seg(t, tb + 0.6, tb + 1.1)))
    return q, feet, t < tb + 0.35


def joints_of(t, who):
    q, feet, pick = state(t, who)
    return grounded(q, XS[who] - 20, feet, U), pick


# ---------------------------------------------------------------- camera
WIDE = (0.44, 591.0)


def _fit(t):
    ys = []
    for who in ('dis', 'obs'):
        J, _ = joints_of(t, who)
        ys += [CEIL[who](t) - 40, J['ft1'][1] + 40]
    if t < 3.6:
        J, _ = joints_of(t, 'mot')
        ys += [J['ft1'][1] + 40, ceil_mot(t) - 40]
    top, bot = min(ys) - 160, max(ys) + 60
    z = clamp(1650 / (bot - top), 0.55, 0.95)
    return z, bot - 860 / z


def grind_cam(t):
    n, az, ac = 6, 0.0, 0.0
    for i in range(n):
        z, c = _fit(max(2.5, t - 0.3 * i / (n - 1)))
        az += z
        ac += c
    return az / n, ac / n


def camera(t):
    if t < 2.5:
        z1, c1 = grind_cam(2.5)
        k = eio(seg(t, 0.35, 2.4))
        return lerp(WIDE[0], z1, k), lerp(WIDE[1], c1, k)
    if t < 8.3:
        return grind_cam(t)
    z1, c1 = grind_cam(8.3)
    k = eio(seg(t, 8.3, 9.0))
    z, c = lerp(z1, 0.82, k), lerp(c1, 60.0, k)
    k2 = eio(seg(t, 9.6, 10.9))
    return lerp(z, WIDE[0], k2), lerp(c, WIDE[1], k2)


# ---------------------------------------------------------------- drawing
def soil(ctx, t, dawn):
    for (y0, col), (y1, _) in zip(BANDS, BANDS[1:]):
        g = cairo.LinearGradient(0, y0, 0, y1)
        g.add_color_stop_rgb(0, *[c * 1.6 for c in col])
        g.add_color_stop_rgb(1, *[c * 1.3 for c in col])
        ctx.set_source(g)
        ctx.rectangle(-1400, y0, 4000, y1 - y0)
        ctx.fill()
    for x, y, r, a in ROCKS:
        ctx.save()
        ctx.translate(x, y)
        ctx.rotate(a)
        ctx.scale(1, 0.6)
        ctx.arc(0, 0, r, 0, 6.283)
        ctx.restore()
        shade = 0.06 + 0.05 * (y / 3400)
        ctx.set_source_rgba(1, 1, 1, shade)
        ctx.fill_preserve()
        ctx.set_source_rgba(0, 0, 0, 0.35)
        ctx.set_line_width(3)
        ctx.stroke()
    for x, y, r in EMBERS:
        a = 0.5 + 0.4 * math.sin(t * 3 + x)
        glow(ctx, x, y, r * 5, AMBER, 0.25 * a)
        ctx.arc(x, y, r, 0, 6.283)
        ctx.set_source_rgba(*AMBER, a)
        ctx.fill()
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for x, L, a in ROOTS:
        ctx.move_to(x, 50)
        ctx.curve_to(x + L * 0.3 * math.sin(a), L * .4, x - L * .3 * math.sin(a), L * .7, x + L * a, L)
        ctx.set_source_rgb(*hx('3A2A1E'))
        ctx.set_line_width(5)
        ctx.stroke()
    # grass lip
    ctx.rectangle(-1400, -6, 4000, 18)
    ctx.set_source_rgb(*mixc(hx('1E2A1C'), hx('4A5A26'), dawn))
    ctx.fill()


def sky(ctx, t, dawn):
    g = cairo.LinearGradient(0, -2200, 0, 0)
    g.add_color_stop_rgb(0, *mixc(hx('06070B'), hx('1A1430'), dawn))
    g.add_color_stop_rgb(0.7, *mixc(hx('0E1018'), hx('6A3040'), dawn))
    g.add_color_stop_rgb(1, *mixc(hx('1E1C22'), hx('F08A2A'), dawn))
    ctx.set_source(g)
    ctx.rectangle(-1400, -2200, 4000, 2200)
    ctx.fill()
    # thin line of light on the surface: the goal
    glow(ctx, 540, -10, 1100 + 900 * dawn, AMBER, 0.45 + 0.3 * dawn)
    glow(ctx, 540, -10, 300, GOLD, 0.25 + 0.4 * dawn)
    if dawn > 0:
        sy = lerp(60, -260, dawn)
        ctx.arc(540, sy, 130, 0, 6.283)
        ctx.set_source_rgba(*mixc(GOLD, (1, .97, .88), .5), dawn)
        ctx.fill()


def shaft(ctx, who, t):
    x = XS[who]
    c = CEIL[who](t)
    J, _ = joints_of(t, who)
    bottom = max(J['ft1'][1], J['ft2'][1]) + 20
    r = random.Random(hash(who) % 1000)
    # carved tunnel from ceiling down to the rubble the digger stands on
    left, right = [], []
    y = c
    while y < FLOOR + 40:
        left.append((x - SHAFT_W / 2 + r.uniform(-14, 14), y))
        right.append((x + SHAFT_W / 2 + r.uniform(-14, 14), y))
        y += 70
    ctx.move_to(*left[0])
    for p in left[1:]:
        ctx.line_to(*p)
    for p in reversed(right):
        ctx.line_to(*p)
    ctx.close_path()
    ctx.set_source_rgb(*hx('0A0909'))
    ctx.fill_preserve()
    ctx.set_source_rgba(1, 1, 1, 0.06)
    ctx.set_line_width(6)
    ctx.stroke()
    # rubble pile below the digger
    ctx.rectangle(x - SHAFT_W / 2 - 6, bottom, SHAFT_W + 12, FLOOR + 40 - bottom)
    ctx.set_source_rgb(*hx('2B221C'))
    ctx.fill()
    for i in range(int((FLOOR - bottom) / 40)):
        ctx.arc(x + r.uniform(-90, 90), bottom + 20 + i * 40 + r.uniform(-10, 10), r.uniform(10, 22), 0, 6.283)
        ctx.set_source_rgba(1, 1, 1, 0.05)
        ctx.fill()
    # lantern warmth
    hd = J['head']
    glow(ctx, hd[0], hd[1] + 60, 330, AMBER, 0.28 if not (who == 'mot' and t > 4) else 0.1)


def pick(ctx, J):
    h1, h2 = J['ha1'], J['ha2']
    dx, dy = h1[0] - h2[0], h1[1] - h2[1]
    L = math.hypot(dx, dy) or 1
    ux, uy = dx / L, dy / L
    a = (h2[0] - ux * 30, h2[1] - uy * 30)
    b = (h1[0] + ux * 95, h1[1] + uy * 95)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for w, col in ((15, OUT), (8, hx('6E4E32'))):
        ctx.move_to(*a)
        ctx.line_to(*b)
        ctx.set_source_rgb(*col)
        ctx.set_line_width(w)
        ctx.stroke()
    nx, ny = -uy, ux
    p1 = (b[0] + nx * 62 - ux * 18, b[1] + ny * 62 - uy * 18)
    p2 = (b[0] - nx * 62 - ux * 18, b[1] - ny * 62 - uy * 18)
    for w, col in ((16, OUT), (9, hx('8A909C'))):
        ctx.move_to(*p1)
        ctx.curve_to(b[0] + nx * 20 + ux * 10, b[1] + ny * 20 + uy * 10, b[0] - nx * 20 + ux * 10,
                     b[1] - ny * 20 + uy * 10, *p2)
        ctx.set_source_rgb(*col)
        ctx.set_line_width(w)
        ctx.stroke()
    return b


def chips(ctx, t, who):
    if who == 'mot' and not 2.5 <= t < 3.2:
        return
    if who != 'mot' and not 2.5 <= t < BREAK[who] + 0.5:
        return
    per = PERIOD[who]
    n = int((t - 2.5) / per)
    for k in (n, n - 1):
        th = 2.5 + (k + 0.45) * per
        dt = t - th
        if not 0 <= dt < 0.45:
            continue
        r = random.Random(k * 7 + len(who))
        y0 = CEIL[who](th)
        for _ in range(7):
            vx, vy = r.uniform(-260, 260), r.uniform(-60, 120)
            px, py = XS[who] + vx * dt, y0 + vy * dt + 0.5 * 2600 * dt * dt
            ctx.rectangle(px - 6, py - 6, 12, 12)
            ctx.set_source_rgba(*hx('7A6450'), 1 - dt / 0.45)
            ctx.fill()
        sparkle(ctx, XS[who] + r.uniform(-30, 30), y0 + 6, 22 * (1 - dt / 0.45), 0.8)


def burst(ctx, t, who):
    tb = BREAK.get(who)
    if tb is None or not 0 <= t - tb < 1.0:
        return
    dt = t - tb
    r = random.Random(len(who) * 13)
    for _ in range(30):
        vx, vy = r.uniform(-420, 420), -r.uniform(500, 1100)
        px, py = XS[who] + vx * dt, vy * dt + 0.5 * 2600 * dt * dt
        sz = r.uniform(8, 20)
        ctx.rectangle(px - sz / 2, py - sz / 2, sz, sz)
        ctx.set_source_rgba(*hx('5A4636'), 1 - dt)
        ctx.fill()
    glow(ctx, XS[who], -10, 500 * eout(dt * 2), GOLD, 0.5 * (1 - dt))


def draw(ctx, t):
    dawn = ss(8.3, 9.8, t)
    z, cy = camera(t)
    shx, shy = shake(t, [(8.45, 14), (8.9, 9), (9.6, 4)])
    ctx.set_source_rgb(*OBS)
    ctx.paint()
    ctx.save()
    ctx.translate(540 + shx, 960 + shy)
    ctx.scale(z, z)
    ctx.translate(-540, -cy)
    sky(ctx, t, dawn)
    soil(ctx, t, dawn)
    for who in ('mot', 'dis', 'obs'):
        shaft(ctx, who, t)
    st = Style(hi=mixc(BODY, hx('FFE2BC'), 0.35 + 0.4 * dawn), sh=mixc(SHADE, hx('A8968A'), 0.35), light=(0.3, -0.95))
    tops = {}
    for who in ('mot', 'dis', 'obs'):
        J, has_pick = joints_of(t, who)
        if who != 'mot' and 2.6 < t < BREAK[who]:
            Jg, _ = joints_of(t - 0.05, who)
            draw_fig(ctx, Jg, U, st=st, alpha=0.2)
        dim = lerp(1, 0.72, ss(3.2, 5.0, t)) if who == 'mot' else 1.0
        if has_pick:
            pick(ctx, J)
        draw_fig(ctx, J, U, st=st, dim=dim)
        chips(ctx, t, who)
        burst(ctx, t, who)
        tops[who] = J
    ctx.restore()

    def scr(p):
        return ((p[0] - 540) * z + 540 + shx, (p[1] - cy) * z + 960 + shy)

    size = 40 * clamp(z / 0.85, 0.62, 1.0)
    la = ss(1.0, 1.6, t)
    for who, name in (('mot', 'MOTIVATION'), ('dis', 'DISCIPLINE'), ('obs', 'OBSESSION')):
        J = tops[who]
        hd = scr(J['head'])
        y = min(hd[1] - HEADR * U * z, scr(J['ha1'])[1] - 40 * z, scr(J['ha2'])[1] - 40 * z) - 34
        a = la * (1 - 0.35 * ss(3.4, 4.0, t) if who == 'mot' else la)
        x = clamp(hd[0], 150, 930)
        if 0 < y < H + 40:
            text(ctx, name, x, max(y, 270 if t < 8.3 else 120), size, a=a, track=0.08)
        if who == 'mot':
            bubble(ctx, 'TOMORROW.', clamp(hd[0] + 130, 190, 890), hd[1] - 170 * z, t, 3.25, 5.2, size=30,
                   tail=(hd[0] + 40, hd[1] - 80 * z))
    a = ss(2.5, 2.75, t) * (1 - ss(8.25, 8.5, t))
    if a > 0:
        day = 1 + int(round(299 * seg(t, 2.55, 8.45)))
        text(ctx, 'DAY %d' % day, 540, 175, 78, a=a, tab=True, rgb=mixc(WHITE, GOLD, .3))
    hk = ss(10.0, 10.35, t)
    if hk > 0:
        text(ctx, 'FEELINGS FADE.', 540, 175 + (1 - eout(seg(t, 10.0, 10.4))) * 30, 70, a=hk, track=0.12)
        text(ctx, 'HABITS STAY.', 540, 265 + (1 - eout(seg(t, 10.1, 10.5))) * 30, 70, a=ss(10.1, 10.45, t), track=0.12,
             rgb=mixc(WHITE, GOLD, .45))
