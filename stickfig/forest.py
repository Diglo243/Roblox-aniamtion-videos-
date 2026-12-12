"""THE DARK FOREST — FEAR vs COURAGE vs CONFIDENCE walking through a forest full of red eyes.
Shared canvas, side view, 12 s, 9:16."""
import math
import random
import cairo
from rig import *
from fcc_common import *

U = 94.0
X0 = {'fear': -700.0, 'cour': -440.0, 'conf': -180.0}
CONF_END = 1720.0
COUR_END = 1440.0
HIDE_X = -1290.0
TRUNK_X = -1010.0
STRIDE = 225.0
REVEAL = 8.2
VILLAGE = 1560.0

_r = random.Random(44)
EYES = [(x, _r.uniform(-330, -120), _r.uniform(0.8, 1.15), _r.uniform(0, 6)) for x in
        (430, 560, 700, 790, 900, 980, 1080, 1180)]
BUSHES = [(x + _r.uniform(-40, 40), _r.uniform(110, 170)) for x in range(380, 1260, 90)]
TREES = [(x + _r.uniform(-60, 60), _r.uniform(60, 120)) for x in range(-1700, 2000, 260)]
FAR = [(_r.uniform(-400, 1500), _r.uniform(0.6, 1.2)) for _ in range(40)]
MID = [(_r.uniform(-1500, 2600), _r.uniform(0.8, 1.3)) for _ in range(30)]


# ---------------------------------------------------------------- motion
def with_torch(q, raise_=0.0):
    p = dict(q)
    p['h1'] = (1.2 + 0.25 * raise_, -3.0 - 0.9 * raise_)
    return resolve(p)


def conf_x(t):
    if t < 2.5:
        return X0['conf']
    return lerp(X0['conf'], CONF_END, seg(t, 2.5, 6.9))


def conf_q(t):
    x = conf_x(t)
    if t < 2.5:
        return blend(STAND, HIPS, ss(0.6, 1.3, t))
    q = walker(x, STRIDE, careful=0.0)
    if t < 2.8:
        q = blend(HIPS, q, ss(2.5, 2.8, t))
    q = blend(q, STAND, ss(6.8, 7.1, t))
    return blend(q, HIPS, ss(7.1, 7.5, t))


PAUSE = (5.0, 5.8)


def _tau(t):
    tau = max(0.0, min(t, 9.0) - 3.2)
    return tau - max(0.0, min(t, PAUSE[1]) - PAUSE[0])


COUR_MOVE = (9.0 - 3.2) - (PAUSE[1] - PAUSE[0])


def cour_x(t):
    if t < 3.2:
        return X0['cour']
    return lerp(X0['cour'], COUR_END, _tau(t) / COUR_MOVE)


def cour_q(t):
    x = cour_x(t)
    if t < 3.2:
        return with_torch(tremble(STAND, t, 0.8 * ss(1.5, 2.5, t)), ss(2.2, 3.0, t) * 0.6)
    q = walker(x, STRIDE * 0.85, careful=0.6)
    k = ss(PAUSE[0] - 0.1, PAUSE[0] + 0.15, t) * (1 - ss(PAUSE[1] - 0.1, PAUSE[1] + 0.1, t))
    q = blend(q, tremble(LEAN_BACK, t, 1.6), k * 0.7)
    q = blend(q, STAND, ss(8.9, 9.1, t))
    q = with_torch(q, 0.5 + 0.5 * k)
    win = resolve(dict(lean=-0.12, head=-0.4, h1=(1.0, -4.3), h2=(-0.75, -3.95)))
    return blend(q, win, ss(9.0, 9.4, t))


def fear_x(t):
    if t < 2.6:
        return X0['fear']
    if t < 3.4:
        return lerp(X0['fear'], -610, eio(seg(t, 2.6, 3.4)))
    return lerp(-610, HIDE_X, eio(seg(t, 3.75, 4.6)))


def fear_state(t):
    """pose, facing"""
    x = fear_x(t)
    if t < 2.6:
        return tremble(STAND, t, 0.5), 1
    if t < 3.4:
        return walker(x, STRIDE * 0.6, careful=1.0), 1
    if t < 3.75:
        return tremble(LEAN_BACK, t, 2.0), 1
    if t < 4.6:
        q = walker(-x, STRIDE * 1.1, run=1.0)
        return q, -1
    peek = resolve(dict(lean=0.28, head=0.25, h1=(0.85, -2.4), h2=(0.7, -2.0), th1=0.25, sh1=-0.6, th2=-0.1, sh2=-0.3))
    q = blend(STAND, peek, ss(4.6, 5.2, t))
    q = blend(q, HUG, ss(7.0, 7.6, t))
    return tremble(q, t, 1.0), 1


# ---------------------------------------------------------------- camera
def _raw_cam(t):
    xc, xn = cour_x(t), conf_x(t)
    if t < 2.5:
        return -250.0, 0.85
    if t < 3.9:
        lo, hi = fear_x(t) - 260, max(xc, xn) + 280
    elif t < 7.5:
        lo, hi = xc - 280, max(xc + 520, min(xn, xc + 820) + 260)
    else:
        lo, hi = xc - 320, xn + 280
    c = (lo + hi) / 2
    z = clamp(1080 / (hi - lo), 0.62, 0.92)
    return c, z


def camera(t):
    n = 12
    cs = zs = 0.0
    for i in range(n):
        c, z = _raw_cam(min(t, 9.6) - i * 0.05)
        cs += c
        zs += z
    c, z = cs / n, zs / n
    k = eio(seg(t, 9.55, 10.25))
    c = lerp(c, HIDE_X + 120, k)
    z = lerp(z, 0.92, k)
    return c, z


# ---------------------------------------------------------------- drawing
def backdrop(ctx, t, c):
    vgrad(ctx, 0, 0, 0, 1920, [(0, hx('06070B')), (0.6, hx('0B1018')), (1, hx('0A0C10'))])
    # moon behind clouds
    glow(ctx, 260 - c * 0.02, 260, 260, hx('BFD8F0'), 0.10)
    ctx.arc(260 - c * 0.02, 260, 30, 0, 6.283)
    ctx.set_source_rgba(*hx('D6E2EE'), 0.7)
    ctx.fill()
    for layer, par, col, base in ((FAR, 0.25, hx('0E141C'), 1180), (MID, 0.55, hx('0B0F15'), 1230)):
        for x, s in layer:
            xx = (x - c * par) % 2200 - 560
            h = 700 * s
            ctx.move_to(xx, base - h)
            ctx.line_to(xx - 90 * s, base)
            ctx.line_to(xx + 90 * s, base)
            ctx.close_path()
            ctx.set_source_rgb(*col)
            ctx.fill()
    # mist
    g = cairo.LinearGradient(0, 900, 0, 1300)
    g.add_color_stop_rgba(0, 0.4, 0.5, 0.6, 0)
    g.add_color_stop_rgba(1, 0.4, 0.5, 0.6, 0.08)
    ctx.set_source(g)
    ctx.rectangle(0, 900, 1080, 400)
    ctx.fill()


def world(ctx, t):
    # ground
    ctx.rectangle(-3000, 0, 7000, 2500)
    g = cairo.LinearGradient(0, 0, 0, 700)
    g.add_color_stop_rgb(0, *hx('15171A'))
    g.add_color_stop_rgb(1, *hx('08090B'))
    ctx.set_source(g)
    ctx.fill()
    ctx.rectangle(-3000, -3, 7000, 6)
    ctx.set_source_rgb(*hx('2A2E33'))
    ctx.fill()
    # dirt path in perspective
    ctx.move_to(-3000, 8)
    ctx.line_to(4000, 8)
    ctx.line_to(4000, 150)
    ctx.line_to(-3000, 150)
    ctx.close_path()
    ctx.set_source_rgb(*hx('1E1C1A'))
    ctx.fill()
    r = random.Random(6)
    for _ in range(160):
        x, y = r.uniform(-2500, 3200), r.uniform(20, 140)
        ctx.arc(x, y, r.uniform(2, 6), 0, 6.283)
        ctx.set_source_rgba(1, 1, 1, 0.05)
        ctx.fill()
    for _ in range(120):
        x = r.uniform(-2500, 3200)
        y = r.choice((4, 160 + r.uniform(0, 300)))
        for a in (-0.5, -0.15, 0.25):
            ctx.move_to(x, y)
            ctx.line_to(x + math.sin(a) * 40, y - math.cos(a) * r.uniform(30, 60))
        ctx.set_source_rgb(*hx('11161A'))
        ctx.set_line_width(5)
        ctx.stroke()
    # tree trunks
    for x, w in TREES:
        if abs(x - TRUNK_X) < 200 or VILLAGE - 100 < x:
            continue
        ctx.rectangle(x - w / 2, -2600, w, 2600)
        ctx.set_source_rgb(*hx('101216'))
        ctx.fill()
        ctx.rectangle(x - w / 2, -2600, w * 0.18, 2600)
        ctx.set_source_rgba(1, 1, 1, 0.03)
        ctx.fill()
    # village (goal)
    vx = VILLAGE
    glow(ctx, vx + 380, -300, 900, AMBER, 0.42)
    for i, (hx_, hw, hh) in enumerate(((vx + 260, 320, 300), (vx + 700, 380, 360))):
        ctx.rectangle(hx_, -hh, hw, hh)
        ctx.set_source_rgb(*hx('1E1714'))
        ctx.fill()
        ctx.move_to(hx_ - 30, -hh)
        ctx.line_to(hx_ + hw / 2, -hh - 170)
        ctx.line_to(hx_ + hw + 30, -hh)
        ctx.close_path()
        ctx.set_source_rgb(*hx('17110F'))
        ctx.fill()
        for k in range(2):
            ctx.rectangle(hx_ + 50 + k * (hw - 150), -hh + 80, 60, 70)
            ctx.set_source_rgb(*GOLD)
            ctx.fill()
    # lantern post
    ctx.rectangle(vx + 60, -520, 16, 520)
    ctx.set_source_rgb(*hx('1A1612'))
    ctx.fill()
    glow(ctx, vx + 68, -540, 300, GOLD, 0.5)
    ctx.arc(vx + 68, -540, 22, 0, 6.283)
    ctx.set_source_rgb(*GOLD)
    ctx.fill()


def bushes(ctx, t):
    for x, r in BUSHES:
        ctx.save()
        ctx.translate(x, 0)
        ctx.scale(1, 0.85)
        for dx, rr in ((-r * 0.6, r * 0.75), (0, r), (r * 0.6, r * 0.8)):
            ctx.arc(dx, -rr * 0.9, rr, 0, 6.283)
            ctx.new_sub_path()
        ctx.restore()
        ctx.set_source_rgb(*hx('0C1210'))
        ctx.fill()


def eyes(ctx, t, flies):
    """flies=False: the red eyes in the bushes (drawn before the figures);
    flies=True: the fireflies they turn into (drawn above everything)."""
    k = ss(REVEAL, REVEAL + 0.4, t)
    for i, (x, y, s, ph) in enumerate(EYES):
        app = ss(0.8 + i * 0.12, 1.1 + i * 0.12, t)
        if not flies and k < 1 and app > 0:
            blink = 1.0
            b = (t * 0.7 + ph) % 3.0
            if b < 0.14:
                blink = abs(b - 0.07) / 0.07
            for dx in (-22 * s, 22 * s):
                ex, ey = x + dx, y
                glow(ctx, ex, ey, 60 * s, RED, 0.35 * (1 - k) * app)
                ctx.save()
                ctx.translate(ex, ey)
                ctx.scale(1, max(0.08, 0.55 * blink))
                ctx.arc(0, 0, 13 * s, 0, 6.283)
                ctx.restore()
                ctx.set_source_rgba(*mixc(RED, GOLD, k), (1 - k) * app)
                ctx.fill()
        if flies and k > 0:
            for j, dx in enumerate((-22 * s, 22 * s)):
                dt = t - REVEAL
                fx = x + dx + math.sin(dt * 2.2 + i + j) * 40 * dt - 60 * dt
                fy = y - 120 * dt - math.cos(dt * 3 + i * 2 + j) * 30 * dt
                a = k * (0.6 + 0.4 * math.sin(t * 9 + i * 3 + j))
                glow(ctx, fx, fy, 50, GOLD, 0.45 * a)
                ctx.arc(fx, fy, 6, 0, 6.283)
                ctx.set_source_rgba(*GOLD, a)
                ctx.fill()


def lone_firefly(ctx, t):
    """one firefly drifts up to FEAR at the end: the monster was harmless all along"""
    if t < 10.0:
        return
    k = seg(t, 10.0, 11.4)
    x = lerp(HIDE_X + 420, HIDE_X + 110, eout(k)) + math.sin(t * 3) * 25
    y = lerp(-420, -330, k) + math.cos(t * 4) * 18
    a = ss(10.0, 10.3, t) * (0.7 + 0.3 * math.sin(t * 11))
    glow(ctx, x, y, 70, GOLD, 0.5 * a)
    ctx.arc(x, y, 7, 0, 6.283)
    ctx.set_source_rgba(*GOLD, a)
    ctx.fill()


def torch(ctx, J, t):
    hx_, hy = J['ha1']
    ctx.move_to(hx_ - 10, hy + 46)
    ctx.line_to(hx_ + 14, hy - 56)
    ctx.set_source_rgb(*hx('3A2A1E'))
    ctx.set_line_width(14)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.stroke()
    fx, fy = hx_ + 16, hy - 70
    fl = 1 + 0.12 * math.sin(t * 23) + 0.08 * math.sin(t * 37)
    glow(ctx, fx, fy, 220 * fl, AMBER, 0.45)
    ctx.move_to(fx - 18 * fl, fy + 6)
    ctx.curve_to(fx - 20, fy - 30 * fl, fx + 4, fy - 40 * fl, fx + 2 * math.sin(t * 17), fy - 62 * fl)
    ctx.curve_to(fx + 16, fy - 34 * fl, fx + 22, fy - 16, fx + 18 * fl, fy + 6)
    ctx.close_path()
    ctx.set_source_rgb(*AMBER)
    ctx.fill()
    ctx.arc(fx, fy - 8, 9 * fl, 0, 6.283)
    ctx.set_source_rgb(*GOLD)
    ctx.fill()
    return fx, fy


def darkness(ctx, holes, a=0.62):
    ctx.push_group()
    ctx.set_source_rgba(0.0, 0.0, 0.02, a)
    ctx.paint()
    ctx.set_operator(cairo.OPERATOR_DEST_OUT)
    for x, y, r, s in holes:
        g = cairo.RadialGradient(x, y, 0, x, y, r)
        g.add_color_stop_rgba(0, 0, 0, 0, s)
        g.add_color_stop_rgba(0.5, 0, 0, 0, s * 0.7)
        g.add_color_stop_rgba(1, 0, 0, 0, 0)
        ctx.set_source(g)
        ctx.arc(x, y, r, 0, 6.283)
        ctx.fill()
    ctx.set_operator(cairo.OPERATOR_OVER)
    ctx.pop_group_to_source()
    ctx.paint()


def draw(ctx, t):
    c, z = camera(t)
    by = 1480 - 200 * (1 - z)
    shx, shy = shake(t, [(3.45, 5)])
    ctx.set_source_rgb(*OBS)
    ctx.paint()
    backdrop(ctx, t, c)

    def scr(p):
        return ((p[0] - c) * z + 540 + shx, p[1] * z + by + shy)

    ctx.save()
    ctx.translate(540 + shx, by + shy)
    ctx.scale(z, z)
    ctx.translate(-c, 0)
    world(ctx, t)
    bushes(ctx, t)
    eyes(ctx, t, False)
    st = Style(hi=BODY, sh=SHADE, light=(0.55, -0.85))
    qf, ff = fear_state(t)
    Jf = grounded(qf, fear_x(t), 0, U, f=ff)
    ground_shadow(ctx, Jf['hip'][0], 2, 90)
    draw_fig(ctx, Jf, U, st=st, dim=lerp(1, 0.8, ss(4.6, 6, t)))
    # foreground trunk FEAR hides behind
    ctx.rectangle(TRUNK_X - 70, -2600, 140, 2600)
    ctx.set_source_rgb(*hx('0E1013'))
    ctx.fill()
    ctx.rectangle(TRUNK_X + 40, -2600, 18, 2600)
    ctx.set_source_rgba(1, 1, 1, 0.04)
    ctx.fill()
    if 2.6 < t < 6.8:
        draw_fig(ctx, grounded(conf_q(t - 0.06), conf_x(t - 0.06), 0, U), U, st=st, alpha=0.12)
    Jn = grounded(conf_q(t), conf_x(t), 0, U)
    ground_shadow(ctx, Jn['hip'][0] + 10, 2, 90)
    draw_fig(ctx, Jn, U, st=st)
    Jc = grounded(cour_q(t), cour_x(t), 0, U)
    ground_shadow(ctx, Jc['hip'][0] + 10, 2, 90)
    draw_fig(ctx, Jc, U, st=st)
    fpos = torch(ctx, Jc, t)
    ctx.restore()

    tx, ty = scr(fpos)
    vx, vy = scr((VILLAGE + 380, -300))
    holes = [(tx, ty + 120 * z, 520 * z, 0.95), (vx, vy, 1100 * z, 1.0)]
    if t < REVEAL + 0.4:
        for (x, y, s_, ph) in EYES:
            ex, ey = scr((x, y))
            holes.append((ex, ey, 90 * z, 0.9 * (1 - ss(REVEAL, REVEAL + 0.4, t))))
    fx_, fy_ = scr((HIDE_X, -250))
    holes.append((fx_, fy_, 420 * z, 0.45 * ss(9.6, 10.2, t)))
    darkness(ctx, holes, 0.5)
    # eyes and fireflies glow above the darkness; torch flame redrawn bright
    ctx.save()
    ctx.translate(540 + shx, by + shy)
    ctx.scale(z, z)
    ctx.translate(-c, 0)
    eyes(ctx, t, True)
    lone_firefly(ctx, t)
    torch(ctx, Jc, t)
    if REVEAL + 0.6 <= t < REVEAL + 1.6:
        k = seg(t, REVEAL + 0.6, REVEAL + 1.6)
        hd = Jc['head']
        sparkle(ctx, hd[0] - 150, hd[1] - 80, 44 * (1 - k), 0.9)
        sparkle(ctx, hd[0] + 170, hd[1] - 20, 32 * (1 - k), 0.9)
    ctx.restore()

    def top(J):
        hd = scr(J['head'])
        y = min(hd[1] - HEADR * U * z, scr(J['ha1'])[1] - LIMB * U * z, scr(J['ha2'])[1] - LIMB * U * z)
        return hd[0], y - 38

    pf, pc, pn = top(Jf), top(Jc), top(Jn)
    pc = (pc[0], min(pc[1], scr(fpos)[1] - 110 * z))
    size = 38 * clamp(z / 0.9, 0.85, 1.0)
    la = ss(0.9, 1.4, t)
    items = []
    for name, p, a in (('FEAR', pf, la), ('COURAGE', pc, la), ('CONFIDENCE', pn, la)):
        if -100 < p[0] < 1180:
            items.append([name, p[0], max(p[1], 560), a])
    place_labels(ctx, items, size)
    bubble(ctx, 'NOPE.', clamp(pf[0] + 40, 160, 900), pf[1] - 80, t, 3.5, 4.1, size=30, tail=(pf[0], pf[1] - 30))
    bubble(ctx, 'KEEP WALKING.', clamp(pc[0] + 30, 240, 840), pc[1] - 80, t, 5.05, 6.6, size=30,
           tail=(pc[0], pc[1] - 30))
    text(ctx, 'WHO MAKES IT THROUGH?', 540, 330, 60, a=ss(0.15, 0.5, t) * (1 - ss(2.3, 2.6, t)), track=0.1)
    hk = ss(10.2, 10.55, t)
    if hk > 0:
        text(ctx, 'MOST MONSTERS ARE', 540, 330 + (1 - eout(seg(t, 10.2, 10.6))) * 30, 66, a=hk, track=0.12)
        text(ctx, 'JUST SHADOWS.', 540, 420 + (1 - eout(seg(t, 10.3, 10.7))) * 30, 66, a=ss(10.3, 10.65, t),
             track=0.12, rgb=mixc(WHITE, GOLD, .45))
