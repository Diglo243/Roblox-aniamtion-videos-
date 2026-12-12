"""Micro-story 3 — SKIP vs STEP (shared canvas, two ladders up a brick building, storm -> dawn)."""
import math
import random
import cairo
from rig import *

U = 640 / 7.0
S = 56.0
LX_SKIP, LX_STEP = 320.0, 760.0
LADDER_HW = 66
ROOF = -2830.0
PARAPET = -2880.0
RAIL_TOP = -2960.0
STEP_TOP_C = 40.0
BREAKS = [  # (time of snap, hand-rung offset, hop start, hop duration, hops, landing time, roll)
    dict(tb=3.9, t0=2.55, dh=0.1928, n=7, hoff=13, foff=1, tl=4.45, roll=1.45),
    dict(tb=6.15, t0=5.05, dh=0.1375, n=8, hoff=14, foff=2, tl=6.68, roll=-1.45),
]
FLASHES = [1.25, 5.45]

_r = random.Random(21)
RAIN = [(_r.uniform(0, 1300), _r.uniform(0, 2100), _r.uniform(0.7, 1.3)) for _ in range(240)]
SKY_BLDG = []
x = -1300
while x < 2500:
    w = _r.uniform(140, 320)
    SKY_BLDG.append((x, w, _r.uniform(-2300, -700)))
    x += w + _r.uniform(-20, 30)
WIN_LIT = {(c, r): _r.random() < 0.45 for c in range(3) for r in range(7)}


def rungY(k):
    return -40.0 * k if k < 1 else -40.0 - (k - 1) * S


def lr(c, ph):
    x = c - ph
    return ph + math.floor(x) + ss(0.5, 1.0, frac(x))


# ---------------------------------------------------------------- poses
STAND = resolve(dict(hdrop=-0.08, ua1=.12, fa1=.1, ua2=.12, fa2=.1, th1=.04, sh1=0, th2=.04, sh2=0), 'front')
HIPS = resolve(dict(h1=(0.52, -0.45), h2=(-0.52, -0.45), hs1=-1, hs2=1, th1=.12, sh1=-.02, th2=.12, sh2=-.02,
                    hdrop=-0.06), 'front')
SIT = resolve(dict(hdrop=0.42, head=0.2, th1=2.3, sh1=-2.5, th2=2.3, sh2=-2.5, ua1=.55, fa1=.9, ua2=.55, fa2=.9),
              'front')
SIT_LOW = resolve(dict(hdrop=0.55, head=0.3, th1=2.35, sh1=-2.55, th2=2.35, sh2=-2.55, ua1=.4, fa1=1.0, ua2=.45,
                       fa2=1.0), 'front')


def lie(roll):
    return resolve(dict(rot=roll, ua1=1.3, fa1=.3, ua2=1.1, fa2=.25, th1=.35, sh1=-.45, th2=.18, sh2=-.25), 'front')


def flail(t, roll, k):
    q = resolve(dict(ua1=2.5 + .5 * math.sin(t * 31), fa1=.4 + .4 * math.sin(t * 27),
                     ua2=2.3 + .5 * math.sin(t * 29 + 1), fa2=.5 + .3 * math.sin(t * 25),
                     th1=.6 + .4 * math.sin(t * 23), sh1=-.8, th2=.3 + .4 * math.sin(t * 21 + 2), sh2=-.6,
                     rot=roll * k, hdrop=-0.05), 'front')
    return q


def climb_joints(x, hip_y, hands, feet, head_up=0.0):
    hip = (x, hip_y)
    J = {'hip': hip, 'neck': (x, hip_y - L_NECK * U), 'head': (x, hip_y - (L_NECK + L_HEAD + head_up) * U)}
    for i, s in (('1', 1), ('2', -1)):
        sh = (x + s * 0.42 * U, hip_y - L_TORSO * U)
        el, ha = ik(sh, hands[i], L_UA * U, L_FA * U, s)
        J['sh' + i], J['el' + i], J['ha' + i] = sh, el, ha
        hp = (x + s * 0.22 * U, hip_y)
        kn, ft = ik(hp, feet[i], L_TH * U, L_SH * U, -s)
        J['hp' + i], J['kn' + i], J['ft' + i] = hp, kn, ft
    return J


def step_climb(c, x=LX_STEP):
    hip_y = rungY(c + 1) - 255 + math.sin(c * math.pi) * 6
    hands = {'1': (x + 56, rungY(lr(c, 0) + 13) - 6), '2': (x - 56, rungY(lr(c, 0.5) + 13) - 6)}
    feet = {'1': (x + 36, rungY(lr(c, 0.5) + 2) - 8), '2': (x - 36, rungY(lr(c, 0) + 2) - 8)}
    return climb_joints(x, hip_y, hands, feet)


def skip_climb(t, B, x=LX_SKIP):
    xx = clamp((t - B['t0']) / B['dh'], 0, B['n'])
    n = min(math.floor(xx), B['n'])
    f = xx - n if n < B['n'] else 0.0
    c = 3 * n + 3 * eout(ss(0.1, 0.8, f))
    hr = 3 * n + 3 * eout(seg(f, 0, 0.45)) + B['hoff']
    fr = 3 * n + 3 * ss(0.45, 1.0, f) + B['foff']
    hip_y = rungY(c + B['foff']) - 255 - math.sin(f * math.pi) * 40
    hands = {'1': (x + 54, rungY(hr) - 6), '2': (x - 54, rungY(hr) - 6)}
    feet = {'1': (x + 36, rungY(fr) - 8), '2': (x - 36, rungY(fr) - 8)}
    return climb_joints(x, hip_y, hands, feet, head_up=0.05)


def step_J(t):
    if t < 2.5:
        q = dict(STAND)
        q['hdrop'] = -0.08 + math.sin(t * 2.4) * 0.02
        return grounded(q, LX_STEP, 0, U, view='front')
    c = STEP_TOP_C * seg(t, 2.5, 8.0)
    Jc = step_climb(c)
    if t < 2.8:
        return lerpJ(grounded(STAND, LX_STEP, 0, U, view='front'), Jc, eio(seg(t, 2.5, 2.8)))
    if t < 8.0:
        return Jc
    q = dict(HIPS)
    q['hdrop'] = -0.06 + math.sin(t * 2.2) * 0.025
    Jr = grounded(q, LX_STEP, ROOF - 22, U, view='front')
    if t < 8.9:
        k = eio(seg(t, 8.0, 8.9))
        J = lerpJ(step_climb(STEP_TOP_C), Jr, k)
        lift = math.sin(k * math.pi) * 0.8 * U
        return {kk: (v[0], v[1] - lift) for kk, v in J.items()}
    return Jr


_skip_cache = {}


def _fall_params(B):
    key = B['tb']
    if key not in _skip_cache:
        J0 = skip_climb(B['tb'], B)
        y0 = J0['hip'][1]
        Jl = grounded(lie(B['roll']), LX_SKIP, 0, U, view='front')
        _skip_cache[key] = (J0, y0, Jl['hip'][1])
    return _skip_cache[key]


def fall_J(t, B):
    J0, y0, yl = _fall_params(B)
    T = B['tl'] - B['tb']
    s = clamp((t - B['tb']) / T)
    y = y0 + (yl - y0) * s * s
    k = eio(s)
    q = blend(flail(t, B['roll'], k), lie(B['roll']), ss(0.75, 1.0, s))
    Jf = joints(q, (LX_SKIP + B['roll'] * 25 * s, y), U, view='front')
    if s < 0.18:
        return lerpJ(J0, Jf, s / 0.18)
    return Jf


def skip_J(t):
    A, B2 = BREAKS
    if t < 2.5:
        q = dict(STAND)
        q['hdrop'] = -0.08 + math.sin(t * 2.4 + 1) * 0.02
        return grounded(q, LX_SKIP, 0, U, view='front')
    if t < A['tb']:
        Jc = skip_climb(t, A)
        if t < A['t0'] + 0.15:
            return lerpJ(grounded(STAND, LX_SKIP, 0, U, view='front'), Jc, eio(seg(t, 2.5, A['t0'] + 0.15)))
        return Jc
    if t < A['tl']:
        return fall_J(t, A)
    if t < B2['t0']:
        k = eio(seg(t, A['tl'] + 0.05, B2['t0'] - 0.05))
        q = blend(lie(A['roll']), STAND, k)
        return grounded(q, LX_SKIP + A['roll'] * 25 * (1 - k), 0, U, view='front')
    if t < B2['tb']:
        Jc = skip_climb(t, B2)
        if t < B2['t0'] + 0.12:
            return lerpJ(grounded(STAND, LX_SKIP, 0, U, view='front'), Jc, eio(seg(t, B2['t0'], B2['t0'] + 0.12)))
        return Jc
    if t < B2['tl']:
        return fall_J(t, B2)
    xo = LX_SKIP + B2['roll'] * 25
    if t < 7.35:
        q = dict(lie(B2['roll']))
        q['ua1'] += math.sin(t * 3) * 0.05
        return grounded(q, xo, 0, U, view='front')
    k = eio(seg(t, 7.35, 8.15))
    q = blend(lie(B2['roll']), SIT, k)
    q = blend(q, SIT_LOW, ss(9.0, 10.2, t))
    return grounded(q, lerp(xo, LX_SKIP - 20, k), 0, U, view='front')


# ---------------------------------------------------------------- camera
def _bounds(t):
    ys = []
    for J in (skip_J(t), step_J(t)):
        ys += [J['head'][1] - HEADR * U, J['ft1'][1], J['ft2'][1], J['hip'][1]]
    return min(ys) - 230, max(ys) + 110


def grind_cam(t):
    acc_z = acc_c = 0
    n = 7
    for i in range(n):
        tt = max(2.5, t - 0.35 * i / (n - 1))
        top, bot = _bounds(tt)
        z = clamp(1600 / (bot - top), 0.5, 0.92)
        acc_z += z
        acc_c += bot - 800 / z
    return acc_z / n, acc_c / n


WIDE = (0.396, -2070.0)
ROOFCAM = (0.85, -3130.0)


def camera(t):
    if t < 2.5:
        z0, c0 = WIDE
        z1, c1 = grind_cam(2.5)
        k = eio(seg(t, 0.45, 2.45))
        return lerp(z0, z1, k), lerp(c0, c1, k)
    if t < 8.1:
        return grind_cam(t)
    z1, c1 = grind_cam(8.1)
    k = eio(seg(t, 8.1, 9.05))
    z, c = lerp(z1, ROOFCAM[0], k), lerp(c1, ROOFCAM[1], k)
    k2 = eio(seg(t, 9.15, 10.55))
    return lerp(z, WIDE[0], k2), lerp(c, WIDE[1], k2)


# ---------------------------------------------------------------- environment
def brick_pattern():
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 120, 56)
    c = cairo.Context(s)
    c.set_source_rgb(*hx('121216'))
    c.paint()
    r = random.Random(3)
    for row in range(2):
        off = 0 if row == 0 else -30
        for i in range(3):
            v = r.uniform(-0.03, 0.03)
            col = (0.17 + v, 0.135 + v, 0.14 + v)
            c.rectangle(off + i * 60 + 2, row * 28 + 2, 56, 24)
            c.set_source_rgb(*col)
            c.fill()
            c.rectangle(off + i * 60 + 2, row * 28 + 2, 56, 3)
            c.set_source_rgba(1, 1, 1, 0.04)
            c.fill()
    p = cairo.SurfacePattern(s)
    p.set_extend(cairo.EXTEND_REPEAT)
    return p


BRICK = brick_pattern()


def flash(t):
    f = 0.0
    for te in FLASHES:
        d = t - te
        if 0 <= d < 0.5:
            f = max(f, math.exp(-d * 7) * (1.0 if d < 0.07 or 0.13 < d < 0.2 else 0.45))
    return f


def sky(ctx, t, dawn, fl):
    storm = [hx('07080C'), hx('10121A'), hx('1B1D24')]
    rise = [hx('1A1430'), hx('5A2E44'), hx('F08A2A')]
    cols = [mixc(mixc(a, b, dawn), (0.45, 0.5, 0.65), fl * 0.5) for a, b in zip(storm, rise)]
    vgrad(ctx, 0, 0, W, H, [(0, cols[0]), (0.55, cols[1]), (1, cols[2])])


def world(ctx, t, dawn, fl):
    # far skyline
    for bx, bw, top in SKY_BLDG:
        if -120 < bx < 1150 and top < -1500:
            top = -1450
        ctx.rectangle(bx, top, bw, -top + 10)
        ctx.set_source_rgb(*mixc(hx('0C0D13'), hx('2A1A26'), dawn * .7))
        ctx.fill()
        rr = random.Random(int(bx))
        for j in range(int(-top / 90)):
            for i in range(int(bw / 60)):
                if rr.random() < 0.16:
                    ctx.rectangle(bx + 18 + i * 60, top + 40 + j * 90, 22, 30)
                    ctx.set_source_rgba(*AMBER, 0.55)
                    ctx.fill()
    # rooftop goal glow + rising sun
    glow(ctx, 540, PARAPET - 40, 900 + 700 * dawn, AMBER, 0.42 + 0.3 * dawn)
    glow(ctx, 540, PARAPET - 120, 380, GOLD, 0.35 + 0.35 * dawn)
    if dawn > 0:
        sy = lerp(-2700, -3080, dawn)
        ctx.arc(540, sy, 120, 0, 6.283)
        ctx.set_source_rgba(*mixc(GOLD, (1, .97, .88), .5), dawn)
        ctx.fill()
    # street
    vgrad(ctx, -1400, 0, 2600, 1400, [(0, hx('17171C')), (0.3, hx('0C0C10')), (1, hx('060608'))])
    ctx.rectangle(-1400, 0, 4000, 14)
    ctx.set_source_rgb(*hx('2A2B33'))
    ctx.fill()
    for px, pw in ((120, 260), (690, 340), (-500, 300), (1400, 380)):
        ctx.save()
        ctx.translate(px + pw / 2, 120)
        ctx.scale(1, 0.12)
        ctx.arc(0, 0, pw / 2, 0, 6.283)
        ctx.restore()
        ctx.set_source_rgba(*mixc(hx('3A4A66'), AMBER, dawn), 0.35)
        ctx.fill()
    # neighbours
    for x0, x1, top, col in ((-820, -20, -1850, hx('15161D')), (1150, 1950, -2250, hx('131419'))):
        ctx.rectangle(x0, top, x1 - x0, -top)
        ctx.set_source_rgb(*mixc(col, hx('2B1F28'), dawn * .5))
        ctx.fill()
        for j in range(int(-top / 260)):
            for i in range(int((x1 - x0) / 200)):
                wx, wy = x0 + 60 + i * 200, top + 90 + j * 260
                lit = (i * 7 + j * 3) % 5 == 0
                ctx.rectangle(wx, wy, 90, 130)
                ctx.set_source_rgba(*(AMBER if lit else hx('1F2A3A')), 0.75 if lit else 0.9)
                ctx.fill()
    # side wall (2.5D depth)
    ctx.move_to(1040, PARAPET)
    ctx.line_to(1140, PARAPET + 70)
    ctx.line_to(1140, 0)
    ctx.line_to(1040, 0)
    ctx.close_path()
    ctx.set_source_rgb(*hx('0D0C10'))
    ctx.fill()
    # front wall
    ctx.rectangle(40, ROOF, 1000, -ROOF)
    ctx.set_source(BRICK)
    ctx.fill()
    g = cairo.LinearGradient(0, ROOF, 0, 0)
    g.add_color_stop_rgba(0, *mixc((0, 0, 0), hx('3A1E10'), dawn), 0.25 - 0.1 * dawn)
    g.add_color_stop_rgba(0.5, 0, 0, 0, 0.45)
    g.add_color_stop_rgba(1, 0, 0, 0, 0.3)
    ctx.set_source(g)
    ctx.rectangle(40, ROOF, 1000, -ROOF)
    ctx.fill()
    if fl > 0:
        ctx.rectangle(40, ROOF, 1000, -ROOF)
        ctx.set_source_rgba(0.6, 0.7, 0.9, fl * 0.18)
        ctx.fill()
    # windows
    for ci, (wx, ww) in enumerate(((150, 110), (540, 150), (930, 110))):
        for ri in range(7):
            wy = -330 - ri * 380
            lit = WIN_LIT[(ci, ri)]
            x0, y0, hh = wx - ww / 2, wy - 190, 190
            ctx.rectangle(x0 - 8, y0 - 8, ww + 16, hh + 16)
            ctx.set_source_rgb(*hx('0B0B0E'))
            ctx.fill()
            if lit:
                vgrad(ctx, x0, y0, x0 + ww, y0 + hh, [(0, hx('FFB347')), (1, hx('C86A16'))])
                glow(ctx, wx, wy - 95, 230, AMBER, 0.22)
            else:
                vgrad(ctx, x0, y0, x0 + ww, y0 + hh, [(0, hx('1A2333')), (1, hx('0E131C'))])
                ctx.move_to(x0 + 10, y0 + hh - 20)
                ctx.line_to(x0 + ww - 20, y0 + 20)
                ctx.set_source_rgba(*CYAN, 0.12 + fl * .4)
                ctx.set_line_width(5)
                ctx.stroke()
            ctx.rectangle(wx - 3, y0, 6, hh)
            ctx.rectangle(x0, y0 + hh / 2 - 3, ww, 6)
            ctx.set_source_rgb(*hx('0B0B0E'))
            ctx.fill()


def parapet(ctx, dawn):
    ctx.rectangle(20, PARAPET, 1040, ROOF - PARAPET + 6)
    ctx.set_source_rgb(*mixc(hx('22232B'), hx('4A3226'), dawn))
    ctx.fill_preserve()
    ctx.set_source_rgb(*OUT)
    ctx.set_line_width(6)
    ctx.stroke()
    ctx.rectangle(20, PARAPET, 1040, 8)
    ctx.set_source_rgba(*GOLD, 0.25 + 0.5 * dawn)
    ctx.fill()


def broken(t, k):
    """rung k of the SKIP ladder: None (intact) or time since break."""
    for B in BREAKS:
        if k == 3 * B['n'] + B['hoff'] and t >= B['tb']:
            return t - B['tb']
    return None


def ladder(ctx, x, t, is_skip, fl):
    col = hx('4A4E5A')
    for sx in (-LADDER_HW, LADDER_HW):
        ctx.move_to(x + sx, 6)
        ctx.line_to(x + sx, RAIL_TOP)
        ctx.set_source_rgb(*OUT)
        ctx.set_line_width(22)
        ctx.stroke()
        ctx.move_to(x + sx, 6)
        ctx.line_to(x + sx, RAIL_TOP)
        ctx.set_source_rgb(*col)
        ctx.set_line_width(13)
        ctx.stroke()
        ctx.move_to(x + sx - 3, 6)
        ctx.line_to(x + sx - 3, RAIL_TOP)
        ctx.set_source_rgba(1, 1, 1, 0.12 + fl * .3)
        ctx.set_line_width(4)
        ctx.stroke()
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for k in range(1, 51):
        y = rungY(k)
        dt = broken(t, k) if is_skip else None
        if dt is None:
            segs = [((x - LADDER_HW, y), (x + LADDER_HW, y))]
        else:
            segs = [((x - LADDER_HW, y), (x - LADDER_HW + 34, y + 26)), ((x + LADDER_HW, y), (x + LADDER_HW - 30, y + 24))]
            # falling pieces
            for j, (sgn, spin) in enumerate(((-1, 7), (1, -9))):
                if dt < 1.2:
                    px = x + sgn * (18 + 120 * dt)
                    py = y + 0.5 * 2600 * dt * dt - 200 * dt
                    a = spin * dt
                    segs.append(((px - 30 * math.cos(a), py - 30 * math.sin(a)), (px + 30 * math.cos(a), py + 30 * math.sin(a))))
        for a, b in segs:
            ctx.move_to(*a)
            ctx.line_to(*b)
            ctx.set_source_rgb(*OUT)
            ctx.set_line_width(14)
            ctx.stroke()
            ctx.move_to(*a)
            ctx.line_to(*b)
            ctx.set_source_rgb(*col)
            ctx.set_line_width(7)
            ctx.stroke()


def dust(ctx, t, t0, x, y, seed_):
    dt = t - t0
    if not (0 <= dt < 0.9):
        return
    r = random.Random(seed_)
    a = 1 - dt / 0.9
    for _ in range(16):
        vx = r.uniform(-420, 420)
        vy = -r.uniform(40, 260)
        rad = r.uniform(25, 60) * (0.6 + dt)
        px = x + vx * eout(dt / 0.9) * 0.9
        py = y + vy * eout(dt / 0.9) * 0.6
        g = cairo.RadialGradient(px, py, 0, px, py, rad)
        g.add_color_stop_rgba(0, .55, .55, .6, .35 * a)
        g.add_color_stop_rgba(1, .55, .55, .6, 0)
        ctx.set_source(g)
        ctx.arc(px, py, rad, 0, 6.283)
        ctx.fill()


def rain(ctx, t, amount):
    if amount <= 0:
        return
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.set_line_width(2.4)
    for x0, y0, sp in RAIN:
        y = (y0 + t * 2300 * sp) % 2150 - 100
        x = (x0 - t * 520 * sp - (y - y0) * 0.0) % 1300 - 100
        ctx.move_to(x, y)
        ctx.line_to(x - 12 * sp, y + 46 * sp)
        ctx.set_source_rgba(.75, .82, .95, 0.28 * amount * sp)
        ctx.stroke()


def draw(ctx, t):
    dawn = ss(7.9, 9.7, t)
    fl = flash(t)
    z, cy = camera(t)
    shx, shy = shake(t, [(B['tl'], 16) for B in BREAKS] + [(B['tb'], 6) for B in BREAKS] + [(8.9, 6)])
    sky(ctx, t, dawn, fl)
    ctx.save()
    ctx.translate(540 + shx, 960 + shy)
    ctx.scale(z, z)
    ctx.translate(-540, -cy)
    world(ctx, t, dawn, fl)
    ladder(ctx, LX_SKIP, t, True, fl)
    ladder(ctx, LX_STEP, t, False, fl)

    style = Style(hi=mixc(BODY, hx('FFE2BC'), dawn * .7), sh=mixc(SHADE, hx('A8968A'), dawn * .5),
                  light=(-0.4 if dawn < .5 else 0.0, -0.9))
    Js = skip_J(t)
    Jt = step_J(t)
    # ground shadows
    if t < 2.8:
        ground_shadow(ctx, LX_SKIP, 4, 120)
        ground_shadow(ctx, LX_STEP, 4, 120)
    if t >= BREAKS[0]['tb']:
        ground_shadow(ctx, Js['hip'][0], 4, 200, a=0.5 * ss(-900, -100, Js['hip'][1]))
    # SKIP ghost trails while leaping (fast-forward)
    for B in BREAKS:
        if B['t0'] < t < B['tb']:
            for kk, a in ((2, 0.12), (1, 0.25)):
                draw_fig(ctx, skip_J(t - 0.045 * kk), U, 'front', st=style, alpha=a)
    draw_fig(ctx, Js, U, 'front', st=style, dim=lerp(1, 0.85, ss(7, 9, t)))
    if 2.5 < t < 8.0:
        draw_fig(ctx, step_J(t - 0.05), U, 'front', st=style, alpha=0.18)
    draw_fig(ctx, Jt, U, 'front', st=style)
    parapet(ctx, dawn)
    for i, B in enumerate(BREAKS):
        dust(ctx, t, B['tl'], Js['hip'][0], 0, 40 + i)
        if t >= B['tb'] and t < B['tb'] + 0.4:
            y = rungY(3 * B['n'] + B['hoff'])
            sparkle(ctx, LX_SKIP, y, 60 * (1 - (t - B['tb']) / 0.4), 0.9, col=RED)
    ctx.restore()

    rain(ctx, t, 1 - ss(7.6, 9.0, t))
    if fl > 0:
        ctx.set_source_rgba(0.8, 0.85, 1, fl * 0.32)
        ctx.paint()
    # sun rays in the wide reveal
    if dawn > 0:
        sx_, sy_ = (540 - 540) * z + 540, (lerp(-2700, -3080, dawn) - cy) * z + 960
        glow(ctx, sx_, sy_, 900, AMBER, 0.18 * dawn)

    def scr(p):
        return ((p[0] - 540) * z + 540 + shx, (p[1] - cy) * z + 960 + shy)

    a = ss(2.5, 2.75, t) * (1 - ss(7.85, 8.05, t))
    ymin = lerp(120, 265, a)
    lsize = lerp(50, 66, ss(0.45, 0.75, z))
    spread = 40 * (1 - ss(0.45, 0.75, z))

    def top(J):
        hd = scr(J['head'])
        y = min(hd[1] - HEADR * U * z, scr(J['ha1'])[1] - LIMB * U * z, scr(J['ha2'])[1] - LIMB * U * z)
        return hd[0], max(y - 30 - lsize * 0.4, ymin)

    hs, ht = top(Js), top(Jt)
    label(ctx, 'SKIP', hs[0] - spread, hs[1], t, 0.15, size=lsize)
    label(ctx, 'STEP', ht[0] + spread, ht[1], t, 0.3, size=lsize)
    if a > 0:
        n = 1 + int(round(49 * seg(t, 2.55, 7.85)))
        text(ctx, 'STEP %d' % n, 540, 175, 64, a=a, tab=True, rgb=mixc(WHITE, GOLD, .35))
    hk = ss(9.7, 10.05, t)
    if hk > 0:
        text(ctx, 'SLOW IS FAST.', 540, 200 + (1 - eout(seg(t, 9.7, 10.1))) * 30, 76, a=hk, track=0.14)
