"""THE FROZEN LAKE — MOTIVATION vs DISCIPLINE vs OBSESSION, 3-panel vertical split-screen, 12 s, 9:16."""
import math
import random
import cairo
from rig import *

GAP = 15
PH = (H - 2 * GAP) // 3          # 630
U = 52.0                          # 364 px figures (~58 % of panel)
GY = 525                          # feet line on the ice (panel coords)
HORZ = 285                        # far edge of the lake
SHORE = 2320.0
HOLE_X = None                     # set below

_r = random.Random(9)
CRACKS = []
for _ in range(60):
    x, y = _r.uniform(-200, SHORE), _r.uniform(HORZ + 20, PH)
    pts = [(x, y)]
    for _ in range(_r.randint(2, 5)):
        x += _r.uniform(15, 70)
        y += _r.uniform(-14, 14)
        pts.append((x, y))
    CRACKS.append(pts)
STARS = [(_r.uniform(0, 1400), _r.uniform(0, HORZ - 60), _r.uniform(0.8, 2.0)) for _ in range(60)]
SNOW = [(_r.uniform(0, 1080), _r.uniform(0, PH), _r.uniform(1.5, 4), _r.uniform(0.6, 1.4)) for _ in range(70)]
MTN = [(-400, 250), (-150, 190), (60, 235), (300, 170), (520, 225), (760, 160), (980, 215), (1250, 175), (1500, 240)]
PINES = [(SHORE + 90, 1.0), (SHORE + 260, 1.3), (SHORE + 560, 1.1), (SHORE + 700, 1.5), (SHORE + 850, 1.2)]


# ---------------------------------------------------------------- motion
def mot_x(t):
    if t < 2.5:
        return 200 + 110 * t
    tt = min(t, 4.4) - 2.5
    return 475 + 170 * tt + 150 * tt * tt


HOLE_X = mot_x(4.4) + 40


def dis_x(t):
    if t < 2.5:
        return 200 + 105 * t
    if t < 8.6:
        return 462 + (SHORE + 20 - 462) * seg(t, 2.5, 8.6)
    return SHORE + 20 + 110 * eout(seg(t, 8.6, 9.3))


def obs_x(t):
    if t < 2.5:
        return 200 + 112 * t
    if t < 7.7:
        return 480 + (SHORE + 40 - 480) * seg(t, 2.5, 7.7)
    return SHORE + 40 + 230 * eout(seg(t, 7.7, 8.5))


def walk(ph, run=0.0, careful=0.0):
    A = 0.42 + 0.38 * run - 0.12 * careful
    q = dict(lean=0.06 + 0.32 * run + 0.06 * careful, head=0.12 + 0.25 * careful - 0.1 * run)
    for i, p in (('1', ph), ('2', ph + math.pi)):
        q['th' + i] = A * math.sin(p) + 0.05
        q['sh' + i] = -(0.08 + (0.55 + 0.8 * run) * max(0.0, math.cos(p)))
    q['ua1'] = -0.55 * A * math.sin(ph) * (1 + run) + 0.1 + 0.55 * careful
    q['ua2'] = -0.55 * A * math.sin(ph + math.pi) * (1 + run) + 0.1 + 0.55 * careful
    q['fa1'] = 0.3 + 1.0 * run
    q['fa2'] = 0.3 + 1.0 * run
    return resolve(q)


STAND = resolve(dict(lean=0.0, head=0.05))
WIN = resolve(dict(lean=-0.12, head=-0.4, h1=(0.75, -4.1), h2=(-0.75, -3.95)))
HIPS = resolve(dict(lean=0.0, head=-0.15, h1=(0.32, 0.05), h2=(-0.05, 0.05), hs1=1, hs2=1))


def mot_state(t):
    """(pose, hip x, extra sink in px, clip?)"""
    x = mot_x(t)
    if t < 2.5:
        return walk(x / 100 * math.pi * 0.9), x, 0.0
    if t < 4.4:
        run = ss(2.5, 3.0, t)
        return walk(x / 160 * math.pi, run=run), x, 0.0
    # through the ice
    k = ss(4.4, 4.75, t)
    flail = resolve(dict(lean=0.0, head=-0.3, ua1=2.7 + .4 * math.sin(t * 17), fa1=.4,
                         ua2=2.4 + .4 * math.sin(t * 15 + 1), fa2=.5, th1=.4, sh1=-.6, th2=.1, sh2=-.3))
    cling = resolve(dict(lean=0.42, head=0.55, h1=(1.75, -1.85), h2=(1.45, -1.8), th1=.2, sh1=-.4, th2=.05, sh2=-.2))
    q = blend(walk(HOLE_X / 160 * math.pi, run=1), flail, ss(4.4, 4.6, t))
    q = blend(q, cling, ss(8.2, 8.9, t))
    sink = lerp(0, 3.3 * U, eout(k)) + math.sin(t * 6) * 6 * ss(4.8, 5.2, t) - 0.35 * U * ss(8.2, 8.9, t)
    return q, lerp(x, HOLE_X, ss(4.4, 4.6, t)), sink


def dis_state(t):
    x = dis_x(t)
    if t < 2.5:
        return walk(x / 100 * math.pi * 0.9), x
    if t < 9.3:
        careful = ss(2.5, 3.0, t) * (1 - ss(8.6, 9.0, t))
        q = walk(x / 90 * math.pi, careful=careful)
        if t > 9.0:
            q = blend(q, STAND, ss(9.0, 9.3, t))
        return q, x
    return blend(STAND, HIPS, eio(seg(t, 9.3, 9.8))), x


def obs_state(t):
    x = obs_x(t)
    if t < 8.5:
        q = walk(x / 100 * math.pi * 0.9)
        if t > 8.25:
            q = blend(q, STAND, ss(8.25, 8.5, t))
        return q, x
    k = eback(seg(t, 8.55, 9.15))
    q = blend(STAND, WIN, clamp(k, 0, 1.1))
    return q, x


# ---------------------------------------------------------------- environment
def cam_x(x):
    return clamp(x - 360, 0, SHORE + 800 - 1080)


def background(ctx, t, cx, dawn):
    vgrad(ctx, -10, -10, 1090, HORZ + 10, [(0, mixc(hx('05060B'), hx('140F22'), dawn)),
                                            (1, mixc(hx('121828'), hx('3A2840'), dawn))])
    for x, y, r in STARS:
        ctx.arc((x - cx * 0.05) % 1200 - 60, y, r, 0, 6.283)
        ctx.set_source_rgba(1, 1, 1, 0.35 + 0.25 * math.sin(t * 2 + x))
        ctx.fill()
    glow(ctx, 860 - cx * 0.05, 90, 200, hx('BFD8F0'), 0.2)
    ctx.arc(860 - cx * 0.05, 90, 30, 0, 6.283)
    ctx.set_source_rgb(*hx('E6EEF6'))
    ctx.fill()
    ox = -cx * 0.15
    ctx.move_to(-500, HORZ)
    for x, y in MTN:
        ctx.line_to(x + ox, y)
    ctx.line_to(1600, HORZ)
    ctx.close_path()
    ctx.set_source_rgb(*hx('0C0F18'))
    ctx.fill()
    for x, y in MTN[1:-1]:
        ctx.move_to(x + ox - 26, y + 22)
        ctx.line_to(x + ox, y)
        ctx.line_to(x + ox + 26, y + 22)
        ctx.close_path()
        ctx.set_source_rgba(.85, .9, 1, 0.35)
        ctx.fill()


def ice(ctx, t, cx):
    vgrad(ctx, -10, HORZ, 1090, PH + 10, [(0, hx('1C2A3A')), (0.4, hx('12202E')), (1, hx('0A121B'))])
    # perspective sheen
    for k in range(12):
        y = HORZ + 6 + k * k * 2.6
        ctx.move_to(-10, y)
        ctx.line_to(1090, y)
        ctx.set_source_rgba(*mixc(CYAN, WHITE, .5), 0.05)
        ctx.set_line_width(1 + k * 0.3)
        ctx.stroke()
    ctx.set_line_width(2)
    for pts in CRACKS:
        if pts[0][0] - cx < -150 or pts[0][0] - cx > 1250:
            continue
        ctx.move_to(pts[0][0] - cx, pts[0][1])
        for x, y in pts[1:]:
            ctx.line_to(x - cx, y)
        ctx.set_source_rgba(.75, .9, 1, 0.16)
        ctx.stroke()
    glow(ctx, 540, GY, 520, CYAN, 0.06)


def shore(ctx, t, cx, dawn):
    x0 = SHORE - cx
    if x0 > 1150:
        return
    # snowy shore: land from the far edge down to the foreground, edge slanted in perspective
    col = mixc(hx('9AA6B8'), hx('D9B898'), dawn)
    ctx.move_to(x0 + 140, HORZ)
    ctx.curve_to(x0 + 60, HORZ + 120, x0 + 20, GY - 20, x0 - 60, PH + 10)
    ctx.line_to(x0 + 2000, PH + 10)
    ctx.line_to(x0 + 2000, HORZ)
    ctx.close_path()
    g = cairo.LinearGradient(0, HORZ, 0, PH)
    g.add_color_stop_rgb(0, *[c * 0.55 for c in col])
    g.add_color_stop_rgb(1, *col)
    ctx.set_source(g)
    ctx.fill()
    ctx.move_to(x0 + 140, HORZ)
    ctx.curve_to(x0 + 60, HORZ + 120, x0 + 20, GY - 20, x0 - 60, PH + 10)
    ctx.set_source_rgba(1, 1, 1, .7)
    ctx.set_line_width(5)
    ctx.stroke()
    # cabin with warm window
    bx, by = x0 + 470, GY - 120
    glow(ctx, bx + 60, by - 90, 420, AMBER, 0.38)
    ctx.move_to(bx - 20, by - 150)
    ctx.line_to(bx + 70, by - 230)
    ctx.line_to(bx + 160, by - 150)
    ctx.close_path()
    ctx.set_source_rgb(*hx('1A1414'))
    ctx.fill()
    ctx.rectangle(bx, by - 150, 140, 150)
    ctx.set_source_rgb(*hx('2A1E18'))
    ctx.fill()
    ctx.rectangle(bx + 48, by - 115, 44, 44)
    ctx.set_source_rgb(*GOLD)
    ctx.fill()
    ctx.move_to(bx - 26, by - 150)
    ctx.line_to(bx + 70, by - 236)
    ctx.line_to(bx + 166, by - 150)
    ctx.set_source_rgb(*mixc(hx('D8E0EA'), WHITE, .3))
    ctx.set_line_width(10)
    ctx.stroke()
    for px, s in PINES:
        x = px - cx
        if abs(x - bx) < 120:
            continue
        ctx.move_to(x, GY - 140 - 230 * s)
        ctx.line_to(x - 55 * s, GY - 130)
        ctx.line_to(x + 55 * s, GY - 130)
        ctx.close_path()
        ctx.set_source_rgb(*hx('0C1512'))
        ctx.fill()


def hole(ctx, t, cx, front=False):
    if t < 3.6:
        return
    x = HOLE_X - cx
    k = ss(3.6, 4.4, t)
    # spider cracks
    if not front:
        r = random.Random(4)
        ctx.set_line_width(3)
        for i in range(12):
            a = i / 12 * 6.283 + r.uniform(-.2, .2)
            L = r.uniform(70, 170) * k
            ctx.move_to(x, GY + 4)
            ctx.line_to(x + math.cos(a) * L, GY + 4 + math.sin(a) * L * 0.25)
            ctx.set_source_rgba(.85, .95, 1, 0.7)
            ctx.stroke()
    if t < 4.4:
        return
    o = ss(4.4, 4.55, t)
    if not front:
        ctx.save()
        ctx.translate(x, GY + 4)
        ctx.scale(1, 0.24)
        ctx.arc(0, 0, 95 * o, 0, 6.283)
        ctx.restore()
        ctx.set_source_rgb(*hx('03080D'))
        ctx.fill_preserve()
        ctx.set_source_rgba(.85, .95, 1, .8)
        ctx.set_line_width(4)
        ctx.stroke()
    else:
        # front lip of the hole hides the submerged body
        ctx.save()
        ctx.translate(x, GY + 4)
        ctx.scale(1, 0.24)
        ctx.arc(0, 0, 95 * o, 0, 3.1416)
        ctx.restore()
        ctx.line_to(x - 95 * o, PH + 10)
        ctx.line_to(x + 95 * o, PH + 10)
        ctx.close_path()
        ctx.set_source_rgb(*hx('101C29'))
        ctx.fill()
        ctx.save()
        ctx.translate(x, GY + 4)
        ctx.scale(1, 0.24)
        ctx.arc(0, 0, 95 * o, 0, 3.1416)
        ctx.restore()
        ctx.set_source_rgba(.85, .95, 1, .8)
        ctx.set_line_width(4)
        ctx.stroke()


def splash(ctx, t, t0, x, y):
    dt = t - t0
    if not 0 <= dt < 0.9:
        return
    r = random.Random(2)
    a = 1 - dt / 0.9
    for _ in range(26):
        vx, vy = r.uniform(-260, 260), -r.uniform(300, 700)
        px, py = x + vx * dt, y + vy * dt + 0.5 * 2200 * dt * dt
        if py > y + 5:
            continue
        ctx.arc(px, py, r.uniform(3, 7), 0, 6.283)
        ctx.set_source_rgba(*mixc(CYAN, WHITE, .6), a)
        ctx.fill()


def snow(ctx, t, seed_off):
    for x, y, r, sp in SNOW:
        yy = (y + t * 70 * sp + seed_off) % (PH + 20) - 10
        xx = (x + math.sin(t * sp + y) * 20 - t * 25) % 1100 - 10
        ctx.arc(xx, yy, r, 0, 6.283)
        ctx.set_source_rgba(1, 1, 1, 0.55)
        ctx.fill()


def panel(ctx, t, who, oy):
    dawn = ss(8.2, 9.8, t) * 0.6
    if who == 'mot':
        q, x, sink = mot_state(t)
    elif who == 'dis':
        (q, x), sink = dis_state(t), 0.0
    else:
        (q, x), sink = obs_state(t), 0.0
    cx = cam_x(x if who != 'mot' else min(x, HOLE_X))
    ctx.save()
    ctx.translate(0, oy)
    ctx.rectangle(0, 0, W, PH)
    ctx.clip()
    background(ctx, t, cx, dawn)
    ice(ctx, t, cx)
    shore(ctx, t, cx, dawn)
    if who == 'mot':
        hole(ctx, t, cx)
    st = Style(hi=mixc(BODY, hx('FFE6C8'), dawn), light=(0.5, -0.85))
    J = grounded(q, x - cx, GY, U)
    if sink:
        J = {k: (v[0], v[1] + sink) for k, v in J.items()}
    else:
        ground_shadow(ctx, J['hip'][0] + 10, GY + 3, 85)
    if who == 'mot' and 2.6 < t < 4.4:
        for kk, a in ((2, 0.12), (1, 0.24)):
            qg, xg, _ = mot_state(t - 0.05 * kk)
            draw_fig(ctx, grounded(qg, xg - cx, GY, U), U, st=st, alpha=a)
    if who in ('dis', 'obs') and 2.6 < t < 8.4:
        qg, xg = (dis_state if who == 'dis' else obs_state)(t - 0.06)
        draw_fig(ctx, grounded(qg, xg - cx, GY, U), U, st=st, alpha=0.18)
    draw_fig(ctx, J, U, st=st, dim=lerp(1, 0.8, ss(4.4, 6, t)) if who == 'mot' else 1)
    if who == 'mot':
        hole(ctx, t, cx, front=True)
        splash(ctx, t, 4.42, HOLE_X - cx, GY)
    snow(ctx, t, {'mot': 0, 'dis': 200, 'obs': 400}[who])
    ctx.restore()
    hd = J['head']
    return (hd[0], oy + hd[1] - HEADR * U - 34), x


def draw(ctx, t):
    ctx.set_source_rgb(*OBS)
    ctx.paint()
    sh = shake(t, [(4.42, 9)])
    ctx.save()
    ctx.translate(*sh)
    pm, _ = panel(ctx, t, 'mot', 0)
    pd, _ = panel(ctx, t, 'dis', PH + GAP)
    po, _ = panel(ctx, t, 'obs', 2 * (PH + GAP))
    ctx.restore()
    for y in (PH, 2 * PH + GAP):
        ctx.rectangle(0, y, W, GAP)
        ctx.set_source_rgb(*OBS)
        ctx.fill()
    size = 40
    for name, p, oy in (('MOTIVATION', pm, 0), ('DISCIPLINE', pd, PH + GAP), ('OBSESSION', po, 2 * (PH + GAP))):
        y = clamp(p[1], oy + 42, oy + PH - 30)
        text(ctx, name, clamp(p[0], 170, 910), y, size, track=0.08)
    bubble(ctx, 'FASTER!', clamp(pm[0], 170, 910) + 250, max(pm[1], 42) + 30, t, 2.7, 4.2, size=30,
           tail=(clamp(pm[0], 170, 910) + 110, max(pm[1], 42) + 50))
    a = ss(2.5, 2.75, t) * (1 - ss(8.55, 8.85, t))
    if a > 0:
        n = 1 + int(round(79 * seg(t, 2.55, 8.6)))
        text(ctx, 'STEP %d' % n, 1040, PH + GAP + 48, 44, a=a, tab=True, align='r', rgb=mixc(WHITE, GOLD, .35))
