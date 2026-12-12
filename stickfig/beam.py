"""THE GAP — FEAR vs COURAGE vs CONFIDENCE crossing a steel beam between two rooftops.
Shared canvas, side view, 12 s, 9:16."""
import math
import random
import cairo
from rig import *
from fcc_common import *

U = 86.0
BEAM_L = 1100.0
X0 = {'fear': -700.0, 'cour': -440.0, 'conf': -180.0}
CONF_END = 1600.0
COUR_END = 1050.0
LAND = 1200.0
PAUSES = [(5.4, 6.0), (6.8, 7.3)]
STRIDE = 230.0

_r = random.Random(31)
SKY_STARS = [(_r.uniform(0, 1080), _r.uniform(0, 1300), _r.uniform(0.7, 2.0)) for _ in range(80)]
CITY = []
x = -200
while x < 1400:
    w = _r.uniform(50, 130)
    h = _r.uniform(60, 280)
    wins = [(_r.uniform(6, w - 12), _r.uniform(8, h - 10), _r.random() < 0.45) for _ in range(int(w * h / 900))]
    CITY.append((x, w, h, wins))
    x += w + _r.uniform(4, 20)
WINDOWS_L = [(_r.uniform(-1900, -60), _r.uniform(160, 2600), _r.random()) for _ in range(140)]
WINDOWS_R = [(_r.uniform(1660, 3500), _r.uniform(160, 2600), _r.random()) for _ in range(140)]


# ---------------------------------------------------------------- motion
def conf_x(t):
    if t < 2.5:
        return X0['conf']
    return lerp(X0['conf'], CONF_END, seg(t, 2.5, 6.6))


def conf_q(t):
    x = conf_x(t)
    if t < 2.5:
        return blend(STAND, HIPS, ss(0.6, 1.4, t))
    q = walker(x, STRIDE, careful=0.2)
    if t < 2.8:
        q = blend(HIPS, q, ss(2.5, 2.8, t))
    q = blend(q, STAND, ss(6.5, 6.8, t))
    return blend(q, HIPS, ss(6.8, 7.2, t))


def _cour_tau(t):
    """moving time spent on the beam (excluding balance pauses)"""
    tau = max(0.0, min(t, 8.2) - 3.3)
    for a, b in PAUSES:
        tau -= max(0.0, min(t, b) - a)
    return tau


COUR_MOVE = (8.2 - 3.3) - sum(b - a for a, b in PAUSES)


def cour_x(t):
    if t < 2.5:
        return X0['cour']
    if t < 3.3:
        return lerp(X0['cour'], -60, eio(seg(t, 2.5, 3.3)))
    if t < 8.2:
        return lerp(-60, COUR_END, _cour_tau(t) / COUR_MOVE)
    k = seg(t, 8.2, 8.6)
    return lerp(COUR_END, LAND, k)


def cour_state(t):
    """pose, x, lift"""
    x = cour_x(t)
    if t < 2.5:
        return tremble(STAND, t, 0.6), x, 0.0
    if t < 3.3:
        q = walker(x, STRIDE * 0.7, careful=0.9)
        q = blend(q, BALANCE, ss(2.9, 3.3, t))
        return q, x, 0.0
    if t < 8.2:
        q = blend(walker(x, STRIDE * 0.8, careful=0.7), BALANCE, 0.55)
        for a, b in PAUSES:
            if a - 0.1 < t < b + 0.15:
                k = ss(a - 0.1, a + 0.1, t) * (1 - ss(b - 0.05, b + 0.15, t))
                q = blend(q, flail(t, 0.8), k)
                q = dict(q)
                q['rot'] = 0.16 * math.sin((t - a) * 11) * k
        return q, x, 0.0
    if t < 8.6:
        k = seg(t, 8.2, 8.6)
        q = blend(LEAN_BACK, DIVE, 0.3)
        q = blend(flail(t, 0.6), resolve(dict(lean=0.35, head=-0.2, ua1=2.4, fa1=0.2, ua2=2.2, fa2=0.2,
                                              th1=1.2, sh1=-1.6, th2=-0.2, sh2=-0.6)), 0.7)
        return q, x, 70 * math.sin(k * math.pi)
    crouch = resolve(dict(lean=0.4, head=0.2, th1=1.4, sh1=-2.3, th2=0.7, sh2=-1.8, ua1=0.9, fa1=0.6, ua2=0.6, fa2=0.6))
    q = blend(crouch, WIN, ss(9.0, 9.5, t))
    return q, x, 0.0


def fear_x(t):
    if t < 3.0:
        return X0['fear']
    if t < 4.0:
        return lerp(X0['fear'], -110, eio(seg(t, 3.0, 4.0)))
    return lerp(-110, -330, eio(seg(t, 5.2, 5.9)))


def fear_q(t):
    x = fear_x(t)
    if t < 3.0:
        return tremble(STAND, t, 0.4)
    if t < 4.0:
        return blend(walker(x, STRIDE * 0.6, careful=1.0), LOOK_DOWN, ss(3.75, 4.0, t))
    if t < 5.2:
        return tremble(LOOK_DOWN, t, 1.0 + ss(4.2, 4.9, t))
    if t < 5.9:
        q = walker(-x, STRIDE * 0.5, careful=1.0)
        return tremble(blend(LEAN_BACK, q, 0.5), t, 1.5)
    q = blend(LEAN_BACK, HUG, ss(5.9, 6.5, t))
    q = blend(q, HUG_LOW, ss(9.0, 10.0, t))
    return tremble(q, t, 0.7)


# ---------------------------------------------------------------- camera
def _raw_cam(t):
    xf, xc, xn = fear_x(t), cour_x(t), conf_x(t)
    if t < 2.5:
        return -440.0, 0.95
    if t < 5.2:
        lo, hi = xf - 280, max(xc + 420, min(xn, xc + 700) + 240)
    elif t < 8.0:
        lo, hi = xc - 280, max(xc + 520, min(xn, xc + 900) + 260)
    else:
        lo, hi = xc - 300, xn + 280
    c = (lo + hi) / 2
    z = clamp(1080 / (hi - lo), 0.66, 0.95)
    return c, z


def camera(t):
    n = 12
    cs = zs = 0.0
    for i in range(n):
        c, z = _raw_cam(t - i * 0.05)
        cs += c
        zs += z
    c, z = cs / n, zs / n
    k = eio(seg(t, 8.6, 10.0))
    c = lerp(c, 635, k)
    z = lerp(z, 0.48, k)
    return c, z


# ---------------------------------------------------------------- drawing
def sky(ctx, t, c, z):
    vgrad(ctx, 0, 0, 0, 1920, [(0, hx('07070B')), (0.55, hx('0E1018')), (1, hx('17141A'))])
    for x, y, r in SKY_STARS:
        xx = (x - c * 0.03) % 1080
        ctx.arc(xx, y, r, 0, 6.283)
        ctx.set_source_rgba(1, 1, 1, 0.3 + 0.25 * math.sin(t * 2 + x))
        ctx.fill()
    mx = 880 - c * 0.03
    glow(ctx, mx, 150, 220, hx('BFD8F0'), 0.16)
    ctx.arc(mx, 150, 32, 0, 6.283)
    ctx.set_source_rgb(*hx('E6EEF6'))
    ctx.fill()
    # far city deep below (parallax)
    base = 1800 - 160 * (1 - z)
    ox = -c * 0.12
    glow(ctx, 540, base, 700, AMBER, 0.14)
    for (x, w, h, wins) in CITY:
        xx = x + ox
        if xx > 1100 or xx + w < -20:
            continue
        hh = h * 0.8
        ctx.rectangle(xx, base - hh, w, hh)
        ctx.set_source_rgb(*hx('0B0C11'))
        ctx.fill()
        for (wx, wy, lit) in wins:
            if not lit:
                continue
            ctx.rectangle(xx + wx, base - hh + wy * 0.8, 4, 6)
            ctx.set_source_rgba(*GOLD, 0.6)
            ctx.fill()
    # street lights far below
    for i in range(14):
        sx = (i * 97 + ox * 1.3) % 1200 - 60
        glow(ctx, sx, base + 10, 60, AMBER, 0.25)
    # haze
    g = cairo.LinearGradient(0, base - 420, 0, base)
    g.add_color_stop_rgba(0, 0.08, 0.08, 0.11, 0)
    g.add_color_stop_rgba(1, 0.08, 0.08, 0.11, 0.65)
    ctx.set_source(g)
    ctx.rectangle(0, base - 420, 1080, 480)
    ctx.fill()


def tower(ctx, x0, x1, wins, warm):
    ctx.rectangle(x0, 0, x1 - x0, 4000)
    g = cairo.LinearGradient(0, 0, 0, 2600)
    g.add_color_stop_rgb(0, *hx('1B1D25'))
    g.add_color_stop_rgb(1, *hx('0B0B10'))
    ctx.set_source(g)
    ctx.fill()
    for (wx, wy, r) in wins:
        if wx < x0 + 30 or wx > x1 - 40:
            continue
        ctx.rectangle(wx, wy, 26, 36)
        if r < 0.22:
            ctx.set_source_rgba(*GOLD, 0.5)
        elif r < 0.3:
            ctx.set_source_rgba(*CYAN, 0.35)
        else:
            ctx.set_source_rgba(1, 1, 1, 0.035)
        ctx.fill()
    # parapet
    ctx.rectangle(x0, -14, x1 - x0, 22)
    ctx.set_source_rgb(*hx('2B2F3A'))
    ctx.fill()
    ctx.rectangle(x0, -14, x1 - x0, 4)
    ctx.set_source_rgb(*hx('5C6270'))
    ctx.fill()


def scenery(ctx, t, dawn):
    tower(ctx, -2400, 0, WINDOWS_L, False)
    tower(ctx, BEAM_L, 3800, WINDOWS_R, True)
    # left roof props: water tower
    wx = -880
    for lx in (-60, 60):
        ctx.move_to(wx + lx, -14)
        ctx.line_to(wx + lx * 0.7, -260)
        ctx.set_source_rgb(*hx('121319'))
        ctx.set_line_width(14)
        ctx.stroke()
    ctx.rectangle(wx - 95, -470, 190, 220)
    ctx.set_source_rgb(*hx('131419'))
    ctx.fill()
    ctx.move_to(wx - 105, -470)
    ctx.line_to(wx, -540)
    ctx.line_to(wx + 105, -470)
    ctx.close_path()
    ctx.fill()
    # right roof: stair door with a light that switches on at the reward
    dx = 2230
    on = 0.35 + 0.65 * ss(8.6, 9.0, t)
    glow(ctx, dx + 70, -150, 520, AMBER, 0.32 * on)
    ctx.rectangle(dx - 40, -330, 220, 330)
    ctx.set_source_rgb(*hx('1D1A1C'))
    ctx.fill()
    ctx.rectangle(dx + 30, -230, 90, 230)
    ctx.set_source_rgb(*mixc(hx('3A2A16'), GOLD, on))
    ctx.fill()
    ctx.rectangle(dx - 50, -345, 240, 18)
    ctx.set_source_rgb(*hx('2B2F3A'))
    ctx.fill()


def beam(ctx, t):
    y0, th = 4, 46
    ctx.rectangle(-60, y0, BEAM_L + 120, th)
    g = cairo.LinearGradient(0, y0, 0, y0 + th)
    g.add_color_stop_rgb(0, *hx('4A505C'))
    g.add_color_stop_rgb(0.25, *hx('2C3039'))
    g.add_color_stop_rgb(1, *hx('15171C'))
    ctx.set_source(g)
    ctx.fill()
    ctx.rectangle(-60, y0, BEAM_L + 120, 4)
    ctx.set_source_rgb(*hx('8A92A0'))
    ctx.fill()
    for i in range(int(BEAM_L / 80) + 2):
        ctx.arc(-30 + i * 80, y0 + 26, 4, 0, 6.283)
        ctx.set_source_rgba(1, 1, 1, 0.15)
        ctx.fill()
    # hazard stripes at both ends
    for xa in (-60, BEAM_L - 60):
        ctx.save()
        ctx.rectangle(xa, y0 + 8, 120, th - 8)
        ctx.clip()
        for k in range(-3, 10):
            ctx.move_to(xa + k * 24, y0 + th)
            ctx.line_to(xa + k * 24 + 30, y0)
            ctx.line_to(xa + k * 24 + 42, y0)
            ctx.line_to(xa + k * 24 + 12, y0 + th)
            ctx.close_path()
            ctx.set_source_rgba(*AMBER, 0.7)
            ctx.fill()
        ctx.restore()


def wind(ctx, t):
    r = random.Random(5)
    for _ in range(22):
        y = r.uniform(0, 1920)
        sp = r.uniform(900, 1700)
        L = r.uniform(80, 220)
        x = 1200 - ((t * sp + r.uniform(0, 3000)) % 1600)
        ctx.move_to(x, y)
        ctx.line_to(x + L, y - 6)
        ctx.set_source_rgba(1, 1, 1, 0.06)
        ctx.set_line_width(2)
        ctx.stroke()


def draw(ctx, t):
    dawn = ss(8.6, 10.0, t) * 0.5
    c, z = camera(t)
    by = 1160 - 220 * (1 - z)
    shx, shy = shake(t, [(8.6, 10)])
    ctx.set_source_rgb(*OBS)
    ctx.paint()
    sky(ctx, t, c, z)
    ctx.save()
    ctx.translate(540 + shx, by + shy)
    ctx.scale(z, z)
    ctx.translate(-c, 0)
    scenery(ctx, t, dawn)
    beam(ctx, t)
    st = fig_style(dawn, light=(-0.45, -0.9))
    # FEAR
    Jf = grounded(fear_q(t), fear_x(t), 0, U)
    ground_shadow(ctx, Jf['hip'][0] + 10, 2, 90)
    draw_fig(ctx, Jf, U, st=st, dim=lerp(1, 0.78, ss(5.3, 6.5, t)))
    # CONFIDENCE
    if 2.6 < t < 6.5:
        draw_fig(ctx, grounded(conf_q(t - 0.06), conf_x(t - 0.06), 0, U), U, st=st, alpha=0.12)
    Jn = grounded(conf_q(t), conf_x(t), 0, U)
    ground_shadow(ctx, Jn['hip'][0] + 10, 2, 90)
    draw_fig(ctx, Jn, U, st=st)
    # COURAGE
    q, xc, lift = cour_state(t)
    Jc = grounded(q, xc, 0, U, lift=lift)
    ground_shadow(ctx, Jc['hip'][0] + 10, 2, 90 * (1 - lift / 140))
    draw_fig(ctx, Jc, U, st=st)
    if 8.6 <= t < 9.4:  # noqa
        k = seg(t, 8.6, 9.4)
        sparkle(ctx, LAND - 140, -480, 46 * (1 - k), 0.9)
        sparkle(ctx, LAND + 150, -420, 34 * (1 - k), 0.9)
    ctx.restore()
    wind(ctx, t)

    def scr(p):
        return ((p[0] - c) * z + 540 + shx, p[1] * z + by + shy)

    def top(J):
        hd = scr(J['head'])
        y = min(hd[1] - HEADR * U * z, scr(J['ha1'])[1] - LIMB * U * z, scr(J['ha2'])[1] - LIMB * U * z)
        return hd[0], y - 38

    size = 38 * clamp(z / 0.9, 0.85, 1.0)
    la = ss(0.9, 1.4, t)
    pf, pc, pn = top(Jf), top(Jc), top(Jn)
    items = []
    for name, p, a in (('FEAR', pf, la * (1 - 0.3 * ss(6, 7, t))), ('COURAGE', pc, la), ('CONFIDENCE', pn, la)):
        if -100 < p[0] < 1180:
            items.append([name, p[0], max(p[1], 520 if t < 2.6 else 560), a])
    place_labels(ctx, items, size)
    bubble(ctx, 'WHAT IF I FALL?', clamp(pf[0] + 60, 230, 850), pf[1] - 80, t, 4.1, 5.1, size=30,
           tail=(pf[0] + 10, pf[1] - 30))
    bubble(ctx, "DON'T LOOK DOWN.", clamp(pc[0] + 40, 250, 830), pc[1] - 80, t, 5.45, 6.9, size=30,
           tail=(pc[0], pc[1] - 30))
    text(ctx, 'WHO CROSSES THE GAP?', 540, 300, 62, a=ss(0.15, 0.5, t) * (1 - ss(2.3, 2.6, t)), track=0.1)
    hk = ss(10.0, 10.35, t)
    if hk > 0:
        text(ctx, 'FEAR WATCHES.', 540, 300 + (1 - eout(seg(t, 10.0, 10.4))) * 30, 70, a=hk, track=0.12)
        text(ctx, 'COURAGE CROSSES.', 540, 390 + (1 - eout(seg(t, 10.1, 10.5))) * 30, 70, a=ss(10.1, 10.45, t),
             track=0.12, rgb=mixc(WHITE, GOLD, .45))
