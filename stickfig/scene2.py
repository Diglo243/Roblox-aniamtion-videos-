"""Micro-story 2 — PULL vs WAIT (2-panel vertical split-screen, night lake cross-section)."""
import math
import random
import cairo
from rig import *

PH = 950             # panel height
GAP = 20
U = 88.0             # 560 px figures, seated waist-up framing (~45-60 % of panel)
HIP = (300, 427)
WATER = 590
LAND = (800, WATER)
HOOK_Y = 748
ROD_L = 400
NPULL = 19
PERIOD = 5.5 / NPULL

_r = random.Random(5)
STARS = [(_r.uniform(0, 1080), _r.uniform(0, 520), _r.uniform(0.8, 2.2), _r.uniform(0, 6.28)) for _ in range(70)]
BUBBLES = [(_r.uniform(420, 1060), _r.uniform(0, 1), _r.uniform(3, 8), _r.uniform(0.15, 0.4)) for _ in range(22)]
WEEDS = [(x, _r.uniform(90, 200), _r.uniform(0, 6.28)) for x in (470, 520, 610, 930, 990, 1040)]
SHORE = [(0, 560), (90, 548), (180, 556), (320, 538), (460, 552), (620, 534), (760, 550), (900, 530), (1080, 548)]


# ---------------------------------------------------------------- rod / pose logic
def cast(t):
    """alpha (rod angle above horizontal), grip offset blend (0 rest, 1 wind-up), lean."""
    if t < 0.5:
        k = eio(seg(t, 0, 0.5))
        return lerp(0.5, 2.0, k), k, lerp(0.05, -0.12, k)
    if t < 0.72:
        k = ein(seg(t, 0.5, 0.72)) ** 0.7
        return lerp(2.0, 0.3, k), 1 - k, lerp(-0.12, 0.22, k)
    k = eout(seg(t, 0.72, 1.25))
    return lerp(0.3, 0.5, k), 0.0, lerp(0.22, 0.05, k)


def pull_phase(t):
    if 2.5 <= t < 8.0:
        n = int((t - 2.5) / PERIOD)
        return n, frac((t - 2.5) / PERIOD)
    return None, 0.0


def state(t, which):
    """Return dict with pose, rod grip, rod angle, rod bend, bobber, hook, extras."""
    hip = HIP
    breath = math.sin(t * (1.6 if which == 'wait' else 2.6)) * 0.02
    legs = dict(th1=1.4 + math.sin(t * 2.0) * .05, sh1=-1.25, th2=1.3 + math.sin(t * 2.0 + 1.5) * .05, sh2=-1.05)
    alpha, wk, lean = cast(t)
    grip_rest = (1.3, -1.05)
    grip_wind = (0.9, -1.8)
    g = (lerp(grip_rest[0], grip_wind[0], wk), lerp(grip_rest[1], grip_wind[1], wk))
    bend = 0.0
    head = 0.25
    bob = (LAND[0], LAND[1] + math.sin(t * 3.1) * 3)
    flying = None
    if t < 0.72:
        bob = None
    elif t < 1.3:
        k = seg(t, 0.72, 1.3)
        flying = k
    extra = {}
    arms = None
    rod_drop = 0.0
    if which == 'pull':
        n, p = pull_phase(t)
        if n is not None:
            k = eout(seg(p, .44, .56)) - eio(seg(p, .62, .98))
            alpha = lerp(0.5, 1.22, k)
            g = (lerp(1.3, 1.0, k), lerp(-1.05, -1.65, k))
            lean = lerp(0.05 + breath, -0.2, k)
            dip = seg(p, .34, .44) * (1 - seg(p, .44, .5))
            bob = (LAND[0] - 160 * k, LAND[1] + 9 * dip - 80 * k * (1 - k) * 3)
            extra['yank'] = k
            if t > 5.2 and p > .6:
                head = 0.25 + 0.16 * math.sin(t * 46)
            extra['fish'] = p
        if t >= 8.0:
            k = eio(seg(t, 8.0, 8.8))
            lean = lerp(0.05, 0.55, k)
            head = lerp(0.25, 0.72, k)
            rod_drop = eio(seg(t, 8.0, 8.4))
            arms = dict(h1=(2.0, -1.85), h2=(1.8, -2.0)), k
    else:
        if 8.0 <= t < 9.0:
            k = eout(seg(t, 8.0, 8.25))
            jit = math.sin(t * 70) * 0.04
            alpha = lerp(0.5, 0.98, k) + jit
            g = (lerp(1.3, 1.05, k), lerp(-1.05, -1.5, k))
            lean = lerp(0.05, -0.28, k) + jit * 0.5
            bend = 85 * k + math.sin(t * 55) * 8
            bob = (LAND[0] + 10 * k, WATER + 45 * ss(8.0, 8.15, t))
            head = 0.1
        elif t >= 9.0:
            rod_drop = eio(seg(t, 9.0, 9.35))
            k = eback(seg(t, 9.05, 9.55))
            lean = lerp(-0.28, -0.2, k)
            head = lerp(0.1, -0.42, k)
            kick = ss(9.5, 9.8, t)
            legs = dict(th1=1.4 + math.sin(t * 13) * .3 * kick, sh1=-1.25 - .2 * kick,
                        th2=1.3 + math.sin(t * 13 + 2) * .3 * kick, sh2=-1.05 - .2 * kick)
            bob = None
            bounce = math.sin(max(0, t - 9.6) * 9) * 0.08 * ss(9.6, 9.8, t)
            arms = dict(h1=(0.5, -3.55 + bounce), h2=(0.0, -3.45 + bounce)), clamp(k, 0, 1.2)
        else:
            lean = 0.05 + breath * 0.5
    if t >= 1.3 and which == 'wait' and t < 8.0:
        lean = 0.05 + breath * 0.5
    # rod geometry
    G = (hip[0] + g[0] * U, hip[1] + g[1] * U)
    if rod_drop > 0:
        Gd = (hip[0] + 1.55 * U, hip[1] - 0.1 * U)
        G = (lerp(G[0], Gd[0], rod_drop), lerp(G[1], Gd[1], rod_drop))
        alpha = lerp(alpha, -0.06, rod_drop)
        bend = lerp(bend, 0, rod_drop)
    d = (math.cos(alpha), -math.sin(alpha))
    G2 = (G[0] - d[0] * 46, G[1] - d[1] * 46)
    pose = dict(lean=lean, head=head, h1=((G[0] - hip[0]) / U, (G[1] - hip[1]) / U),
                h2=((G2[0] - hip[0]) / U, (G2[1] - hip[1]) / U), **legs)
    q = resolve(pose)
    if arms is not None:
        tgt, k = arms
        qa = resolve(dict(pose, **tgt))
        q = blend(q, qa, clamp(k, 0, 1.15))
    tip = (G[0] + d[0] * ROD_L, G[1] + d[1] * ROD_L + bend)
    return dict(q=q, G=G, d=d, tip=tip, bend=bend, bob=bob, flying=flying, extra=extra, rod_drop=rod_drop)


# ---------------------------------------------------------------- drawing
def background(ctx, t, which):
    vgrad(ctx, -60, -60, 1140, WATER, [(0, hx('06070B')), (0.7, hx('0E121C')), (1, hx('172030'))])
    for x, y, r, ph in STARS:
        a = 0.25 + 0.3 * math.sin(t * 2.3 + ph)
        ctx.arc(x + t * 2, y, r, 0, 6.283)
        ctx.set_source_rgba(1, 1, 1, max(0, a))
        ctx.fill()
    mx = 690 - (t * 8 if which == 'wait' else 0)
    glow(ctx, mx, 170, 260, hx('BFD8F0'), 0.28)
    ctx.arc(mx, 170, 42, 0, 6.283)
    ctx.set_source_rgb(*hx('E6EEF6'))
    ctx.fill()
    ctx.arc(mx + 12, 162, 36, 0, 6.283)
    ctx.set_source_rgba(*hx('0E121C'), 0.25)
    ctx.fill()
    # far shore
    ctx.move_to(-60, WATER)
    for x, y in SHORE:
        ctx.line_to(x, y)
    ctx.line_to(1140, WATER)
    ctx.close_path()
    ctx.set_source_rgb(*hx('0A0C12'))
    ctx.fill()
    for x in (240, 610, 880):
        ctx.rectangle(x, 546, 6, 5)
        ctx.set_source_rgba(*AMBER, .8)
        ctx.fill()
        glow(ctx, x + 3, 548, 22, AMBER, .3)
    # fog
    ctx.save()
    ctx.translate(540 + math.sin(t * .4) * 60, WATER - 30)
    ctx.scale(1, 0.08)
    g = cairo.RadialGradient(0, 0, 0, 0, 0, 900)
    g.add_color_stop_rgba(0, .55, .62, .75, .22)
    g.add_color_stop_rgba(1, .55, .62, .75, 0)
    ctx.set_source(g)
    ctx.arc(0, 0, 900, 0, 6.283)
    ctx.fill()
    ctx.restore()
    # underwater
    vgrad(ctx, -60, WATER, 1140, PH + 60, [(0, hx('0B2433')), (0.45, hx('071722')), (1, hx('03070B'))])
    ctx.save()
    ctx.set_operator(cairo.OPERATOR_ADD)
    for i, x in enumerate((470, 650, 820, 990)):
        sw = math.sin(t * .8 + i) * 30
        ctx.move_to(x - 25, WATER)
        ctx.line_to(x + 25, WATER)
        ctx.line_to(x + 120 + sw, PH)
        ctx.line_to(x - 10 + sw, PH)
        ctx.close_path()
        g = cairo.LinearGradient(0, WATER, 0, PH)
        g.add_color_stop_rgba(0, *CYAN, 0.13)
        g.add_color_stop_rgba(1, *CYAN, 0)
        ctx.set_source(g)
        ctx.fill()
    ctx.restore()
    for x, h, ph in WEEDS:
        ctx.move_to(x, PH)
        sw = math.sin(t * 1.4 + ph) * 22
        ctx.curve_to(x + sw, PH - h * .4, x - sw, PH - h * .7, x + sw * 1.4, PH - h)
        ctx.set_source_rgb(*hx('061016'))
        ctx.set_line_width(12)
        ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ctx.stroke()
    for x, ph, r, sp in BUBBLES:
        y = PH - frac(ph + t * sp) * (PH - WATER)
        ctx.arc(x + math.sin(t * 3 + ph * 9) * 5, y, r, 0, 6.283)
        ctx.set_source_rgba(.7, .9, 1, .35)
        ctx.set_line_width(2)
        ctx.stroke()


def posts(ctx):
    for x in (40, 200, 360):
        ctx.rectangle(x - 13, 440, 26, PH - 440 + 40)
        ctx.set_source_rgb(*hx('1C1611'))
        ctx.fill_preserve()
        ctx.set_source_rgb(*OUT)
        ctx.set_line_width(4)
        ctx.stroke()


def water_surface(ctx, t):
    # translucent tint over the submerged part of posts / lines
    ctx.rectangle(-60, WATER, 1200, PH)
    ctx.set_source_rgba(*hx('0B2433'), 0.32)
    ctx.fill()
    ctx.move_to(-60, WATER)
    for x in range(-60, 1160, 20):
        ctx.line_to(x, WATER + math.sin(x * 0.03 + t * 3) * 2.5)
    ctx.set_source_rgba(*mixc(CYAN, WHITE, .4), 0.65)
    ctx.set_line_width(3)
    ctx.stroke()
    for i in range(6):
        y = WATER + 10 + i * 9
        w = 60 - i * 8
        ctx.move_to(690 - w + math.sin(t * 2 + i) * 6, y)
        ctx.line_to(690 + w + math.sin(t * 2 + i) * 6, y)
        ctx.set_source_rgba(.85, .92, 1, 0.22 - i * 0.03)
        ctx.set_line_width(3)
        ctx.stroke()


def dock(ctx):
    ctx.rectangle(-60, 418, 462, 14)
    ctx.set_source_rgb(*hx('3A2C20'))
    ctx.fill()
    ctx.rectangle(-60, 430, 462, 30)
    ctx.set_source_rgb(*hx('251C14'))
    ctx.fill()
    for x in range(-40, 400, 58):
        ctx.move_to(x, 430)
        ctx.line_to(x, 460)
        ctx.set_source_rgba(0, 0, 0, .5)
        ctx.set_line_width(3)
        ctx.stroke()
    ctx.rectangle(-60, 418, 462, 42)
    ctx.set_source_rgb(*OUT)
    ctx.set_line_width(5)
    ctx.stroke()


def clock(ctx, t):
    x, y = 120, 215
    ctx.rectangle(x - 6, y + 40, 12, 418 - y - 40)
    ctx.set_source_rgb(*hx('1C1611'))
    ctx.fill_preserve()
    ctx.set_source_rgb(*OUT)
    ctx.set_line_width(3)
    ctx.stroke()
    ctx.arc(x, y, 50, 0, 6.283)
    ctx.set_source_rgb(*OUT)
    ctx.fill()
    ctx.arc(x, y, 44, 0, 6.283)
    ctx.set_source_rgb(*hx('1B1D24'))
    ctx.fill_preserve()
    ctx.set_source_rgba(1, 1, 1, .7)
    ctx.set_line_width(3)
    ctx.stroke()
    for i in range(12):
        a = i * math.pi / 6
        ctx.move_to(x + math.cos(a) * 34, y + math.sin(a) * 34)
        ctx.line_to(x + math.cos(a) * 40, y + math.sin(a) * 40)
        ctx.set_source_rgba(1, 1, 1, .7)
        ctx.stroke()
    turns = 9 * eio(seg(t, 2.5, 8.0))
    mh = turns * 6.283 + math.floor(t * 2) * 0.05
    for ang, ln, w in ((mh, 34, 4), (mh / 12 + 1.0, 22, 6)):
        ctx.move_to(x, y)
        ctx.line_to(x + math.sin(ang) * ln, y - math.cos(ang) * ln)
        ctx.set_source_rgb(1, 1, 1)
        ctx.set_line_width(w)
        ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ctx.stroke()
    glow(ctx, x, y, 90, CYAN, .12)


def fish(ctx, x, y, L, ang, bright=False, a=1.0, flip=1):
    if a <= 0.01:
        return
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(ang)
    ctx.scale(flip, 1)
    ctx.push_group()
    h = L * 0.22
    ctx.move_to(L / 2, 0)
    ctx.curve_to(L * .3, -h * 1.3, -L * .2, -h * 1.2, -L * .32, 0)
    ctx.curve_to(-L * .2, h * 1.1, L * .3, h * 1.15, L / 2, 0)
    ctx.close_path()
    ctx.move_to(-L * .3, 0)
    ctx.line_to(-L / 2, -L * .17)
    ctx.line_to(-L * .44, 0)
    ctx.line_to(-L / 2, L * .17)
    ctx.close_path()
    ctx.move_to(L * .02, -h * 1.05)
    ctx.line_to(-L * .12, -h * 1.75)
    ctx.line_to(-L * .16, -h * .95)
    ctx.close_path()
    if bright:
        ctx.set_source_rgb(*SHADE)
        ctx.fill_preserve()
        ctx.set_source_rgb(*OUT)
        ctx.set_line_width(max(4, L * .025))
        ctx.stroke()
        ctx.move_to(L * .42, -h * .2)
        ctx.curve_to(L * .25, -h * 1.0, -L * .15, -h * .95, -L * .26, -h * .2)
        ctx.curve_to(-L * .1, -h * .1, L * .2, -h * .05, L * .42, -h * .2)
        ctx.set_source_rgb(*BODY)
        ctx.fill()
    else:
        ctx.set_source_rgb(*hx('0A161D'))
        ctx.fill_preserve()
        ctx.set_source_rgba(*CYAN, .6)
        ctx.set_line_width(3)
        ctx.stroke()
    ctx.pop_group_to_source()
    ctx.paint_with_alpha(a)
    ctx.restore()


def rod(ctx, S):
    G, d, tip, bend = S['G'], S['d'], S['tip'], S['bend']
    butt = (G[0] - d[0] * 80, G[1] - d[1] * 80)
    mid = ((butt[0] + tip[0]) / 2, (butt[1] + tip[1]) / 2 - bend * 0.15)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for w, col in ((13, OUT), (6, hx('7A5534'))):
        ctx.move_to(*butt)
        ctx.curve_to(mid[0], mid[1], mid[0] + d[0] * 60, mid[1] + d[1] * 60, tip[0], tip[1])
        ctx.set_source_rgb(*col)
        ctx.set_line_width(w)
        ctx.stroke()
    # reel
    rp = (G[0] - d[0] * 22, G[1] - d[1] * 22 + 14)
    ctx.arc(rp[0], rp[1], 14, 0, 6.283)
    ctx.set_source_rgb(*SLATE2)
    ctx.fill_preserve()
    ctx.set_source_rgb(*OUT)
    ctx.set_line_width(4)
    ctx.stroke()


def line(ctx, a, b, sag=30, alpha=0.75):
    mx, my = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2 + sag
    ctx.move_to(*a)
    ctx.curve_to(mx, my, mx, my, b[0], b[1])
    ctx.set_source_rgba(.85, .88, .92, alpha)
    ctx.set_line_width(2.2)
    ctx.stroke()


def bobber(ctx, p):
    x, y = p
    ctx.arc(x, y, 15, 0, 6.283)
    ctx.set_source_rgb(*OUT)
    ctx.fill()
    ctx.arc(x, y, 11, 3.1416, 6.2832)
    ctx.set_source_rgb(*RED)
    ctx.fill()
    ctx.arc(x, y, 11, 0, 3.1416)
    ctx.set_source_rgb(*BODY)
    ctx.fill()
    glow(ctx, x, y, 34, RED, .25)


def splash(ctx, t, t0, x, y, power=1.0, n=14, seed_=1):
    dt = t - t0
    life = 0.45 + 0.35 * power
    if not (0 <= dt < life):
        return
    r = random.Random(seed_)
    a = 1 - dt / life
    for i in range(3):
        rr = (30 + 140 * power) * eout(dt / life) * (0.5 + i * 0.3)
        ctx.save()
        ctx.translate(x, y)
        ctx.scale(1, 0.18)
        ctx.arc(0, 0, rr, 0, 6.283)
        ctx.restore()
        ctx.set_source_rgba(.8, .93, 1, a * .6)
        ctx.set_line_width(3)
        ctx.stroke()
    for _ in range(n):
        vx = r.uniform(-260, 260) * power
        vy = -r.uniform(300, 760) * (0.6 + 0.6 * power)
        px, py = x + vx * dt, y + vy * dt + 0.5 * 2400 * dt * dt
        if py > y + 4:
            continue
        ctx.arc(px, py, r.uniform(3, 7) * (0.7 + 0.5 * power), 0, 6.283)
        ctx.set_source_rgba(*mixc(CYAN, WHITE, .55), a)
        ctx.fill()


def angler(ctx, t, which, alpha=1.0, extras=True):
    S = state(t, which)
    J = joints(S['q'], HIP, U)
    if alpha < 1:
        ctx.push_group()
    draw_fig(ctx, J, U, st=Style(light=(-0.7, -0.7)))
    rod(ctx, S)
    if S['rod_drop'] < 0.5 or which == 'pull' and t < 8:
        h = J['ha1']
        ctx.arc(h[0], h[1], LIMB * U * 0.5, 0, 6.283)
        ctx.set_source_rgb(*OUT)
        ctx.fill()
        ctx.arc(h[0], h[1], LIMB * U * 0.5 - 4, 0, 6.283)
        ctx.set_source_rgb(*BODY)
        ctx.fill()
    if alpha < 1:
        ctx.pop_group_to_source()
        ctx.paint_with_alpha(alpha)
    return S, J


def panel(ctx, t, which):
    z = lerp(1.0, 1.04, eio(seg(t, 0, 8)))
    if which == 'wait':
        z += 0.06 * eout(seg(t, 9.0, 9.4)) - 0.02 * seg(t, 9.4, 11)
        sx, sy = shake(t, [(9.0, 12), (8.0, 4)])
        sy += 45 * eio(seg(t, 9.0, 9.6))
    else:
        z += 0.07 * eio(seg(t, 8.0, 11))
        sx, sy = 0, 0
    ctx.save()
    ctx.translate(540 + sx, PH / 2 + sy)
    ctx.scale(z, z)
    ctx.translate(-560, -PH / 2 + 20)
    background(ctx, t, which)
    if which == 'wait':
        clock(ctx, t)
    posts(ctx)
    S = state(t, which)
    hook = None
    # underwater fish + line
    if which == 'pull':
        n, p = pull_phase(t)
        if n is not None and S['bob'] is not None:
            hook = (S['bob'][0], HOOK_Y + (S['bob'][1] - WATER) * 0.8)
            fx = lerp(1120, hook[0] + 46, eout(seg(p, 0, 0.42))) + 640 * ein(seg(p, 0.5, 0.85))
            fa = 1 - seg(p, 0.7, 0.9)
            fish(ctx, fx, HOOK_Y + 8 + math.sin(p * 20) * 4, 78, 0, a=fa, flip=-1)
    else:
        if t < 9.0:
            k = ss(2.6, 7.95, t)
            fx = lerp(1330, LAND[0] + 128, k)
            fy = lerp(850, HOOK_Y + 22, k) + math.sin(t * 2.2) * 6
            if t >= 8.0:
                fx = LAND[0] + 128 + math.sin(t * 40) * 14
                fy = HOOK_Y + 22 - 60 * ss(8.0, 9.0, t) + math.cos(t * 33) * 8
            fish(ctx, fx, fy, 270, math.sin(t * 2.0) * 0.06 - (0.3 * ss(8.6, 9.0, t)), a=ss(2.6, 3.4, t) * 0.95, flip=-1)
    if S['bob'] is not None and S['flying'] is None:
        b = S['bob']
        if b[1] >= WATER - 2:
            line(ctx, b, (b[0], HOOK_Y if which == 'pull' or t < 8 else b[1] + 60), sag=0, alpha=0.45)
    water_surface(ctx, t)
    dock(ctx)

    if which == 'pull' and 2.5 <= t < 8.0:
        for k, a in ((2, 0.12), (1, 0.25)):
            angler(ctx, t - 0.03 * k, which, alpha=a)
    S, J = angler(ctx, t, which)
    tip = S['tip']
    # line + bobber
    if S['flying'] is not None:
        k = S['flying']
        t0tip = state(0.72, which)['tip']
        bx = lerp(t0tip[0], LAND[0], k)
        by = lerp(t0tip[1], LAND[1], k) - math.sin(k * math.pi) * 220
        line(ctx, tip, (bx, by), sag=0)
        bobber(ctx, (bx, by))
    elif S['bob'] is None and t < 0.72:
        bobber(ctx, (tip[0], tip[1] + 40))
        line(ctx, tip, (tip[0], tip[1] + 40), sag=0)
    elif S['bob'] is not None:
        line(ctx, tip, S['bob'], sag=40 if S['rod_drop'] > 0.5 else (6 if S['bend'] > 0 else 26))
        bobber(ctx, S['bob'])
    splash(ctx, t, 1.3, LAND[0], WATER, 0.35, 8, 2)
    if which == 'pull':
        n, p = pull_phase(t)
        if n is not None:
            splash(ctx, t, 2.5 + (n + 0.45) * PERIOD, LAND[0], WATER, 0.25, 6, 10 + n)
    else:
        splash(ctx, t, 8.0, LAND[0], WATER, 0.45, 10, 4)
        if t >= 9.0:
            k = eio(seg(t, 9.0, 9.55))
            hands = ((J['ha1'][0] + J['ha2'][0]) / 2, (J['ha1'][1] + J['ha2'][1]) / 2 - 40)
            fx = lerp(LAND[0] + 20, hands[0] + 20, k)
            fy = lerp(WATER + 30, hands[1], k) - math.sin(k * math.pi) * 260
            ang = lerp(-1.3, 0.0, eout(seg(t, 9.0, 9.6))) + math.sin(min(k, 1) * math.pi) * 0.5
            glow(ctx, fx, fy, 260, CYAN, 0.18 + 0.2 * (1 - k))
            fish(ctx, fx, fy, 250, ang, bright=True, flip=-1)
            if t > 9.55:
                sparkle(ctx, fx + 140, fy - 50, 20 * abs(math.sin(t * 5)), .9, col=mixc(CYAN, WHITE, .5))
                sparkle(ctx, fx - 150, fy - 30, 15 * abs(math.cos(t * 4)), .8, col=mixc(CYAN, WHITE, .5))
                # re-draw hands over fish
                for h in (J['ha1'], J['ha2']):
                    ctx.arc(h[0], h[1], LIMB * U * 0.48, 0, 6.283)
                    ctx.set_source_rgb(*OUT)
                    ctx.fill()
                    ctx.arc(h[0], h[1], LIMB * U * 0.48 - 4, 0, 6.283)
                    ctx.set_source_rgb(*BODY)
                    ctx.fill()
        splash(ctx, t, 9.0, LAND[0] + 10, WATER, 1.25, 30, 9)
    ctx.restore()
    return J, z, (sx, sy)


def to_screen(p, z, sh, oy):
    return ((p[0] - 560) * z + 540 + sh[0], (p[1] - PH / 2 + 20) * z + PH / 2 + sh[1] + oy)


def draw(ctx, t):
    ctx.set_source_rgb(*OBS)
    ctx.paint()
    for which, oy in (('pull', 0), ('wait', PH + GAP)):
        ctx.save()
        ctx.translate(0, oy)
        ctx.rectangle(0, 0, W, PH)
        ctx.clip()
        J, z, sh = panel(ctx, t, which)
        ctx.restore()
        hd = to_screen(J['head'], z, sh, oy)
        if which == 'pull':
            label(ctx, 'PULL', 1012, oy + 92, t, 0.15, size=70, align='r')
            label_pos = (1012, oy + 92)
            n, p = pull_phase(t)
            cnt = 1 + n if n is not None else (NPULL + 1 if t >= 8 else None)
            if cnt is not None:
                a = ss(2.5, 2.7, t) * (1 - ss(8.6, 9.0, t))
                text(ctx, 'PULL %d' % min(cnt, 20), 1012, oy + 170, 46, a=a, align='r', tab=True, rgb=mixc(WHITE, RED, .25))
            bubble(ctx, 'COME ON!', hd[0] + 230, hd[1] - 70, t, 5.2, 8.0, tail=(hd[0] + 70, hd[1] - 30))
        else:
            label(ctx, 'WAIT', 1012, oy + 92, t, 0.3, size=70, align='r')
            bubble(ctx, 'NOT YET.', hd[0] + 230, hd[1] - 70, t, 3.4, 7.7, tail=(hd[0] + 70, hd[1] - 30))
    # panel divider
    ctx.rectangle(0, PH, W, GAP)
    ctx.set_source_rgb(*OBS)
    ctx.fill()
    ctx.move_to(60, PH + GAP / 2)
    ctx.line_to(W - 60, PH + GAP / 2)
    ctx.set_source_rgba(1, 1, 1, .08)
    ctx.set_line_width(2)
    ctx.stroke()
