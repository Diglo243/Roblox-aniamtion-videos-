"""WHO CROSSES SAFELY? — INTELLIGENCE vs EXPERIENCE vs WISDOM, MindPulse style (MindFrame look). 36 s, 9:16.
One river, six stepping stones, two of them fake. Intelligence falls (FALLS 2), Experience already paid
(FALLS 31), Wisdom watches the others and crosses with FALLS 0.
Moral: SMART PEOPLE LEARN FROM THEIR MISTAKES. WISE PEOPLE LEARN FROM OTHERS'."""
import math
import random
import cairo
from rig import *
from mf import *
from fcc_common import STAND, HUG, HIPS, LEAN_BACK, tremble, walker, tread, flail

U = 48.0
GY = 1180.0                     # top of the banks and of the stones
WS = 1212.0                     # water surface
BANK_L, BANK_R = 285.0, 868.0
STONES = [330.0, 425.0, 520.0, 615.0, 710.0, 805.0]
FAKE = {2, 4}                   # stones 3 and 5 sink
ARRIVE = 23.5                   # Wisdom reaches the far bank on the music drop
TEXT1 = 28.2

COL['INTELLIGENCE'] = CYAN
COL['EXPERIENCE'] = AMBER
COL['WISDOM'] = GOLD

HIP_G = None
CROUCH = resolve(dict(lean=0.4, head=0.1, th1=1.2, sh1=-2.0, th2=0.7, sh2=-1.7, ua1=0.7, fa1=0.6, ua2=0.4, fa2=0.6))
HOPQ = resolve(dict(lean=0.25, head=-0.1, ua1=1.6, fa1=0.4, ua2=-0.6, fa2=0.5, th1=0.9, sh1=-1.3, th2=-0.2, sh2=-0.6))
SIT = resolve(dict(lean=0.05, head=-0.05, th1=1.9, sh1=-2.5, th2=1.75, sh2=-2.4, h1=(1.35, -0.7), h2=(1.2, -0.6)))
THINK = resolve(dict(lean=0.0, head=0.1, h1=(0.75, -2.75), h2=(0.35, -1.6), th1=0.05, sh1=-0.08))
BENT = dict(lean=0.28, head=-0.15)


def _hip_g():
    return grounded(STAND, 0, GY, U)['hip'][1]


HIP_G = _hip_g()


# ---------------------------------------------------------------- stones
STEPS_ON = {}        # stone index -> list of (time stepped, kind) filled by the motion scripts below


def stone_off(i, t):
    """vertical offset of a stone (sinking under a foot, wobbling when tapped)"""
    off = 0.0
    for ts, kind in STEPS_ON.get(i, []):
        if kind == 'step' and i in FAKE:
            off += 46 * ss(ts, ts + 0.25, t) * (1 - ss(ts + 1.6, ts + 2.3, t))
        elif kind == 'tap' and i in FAKE:
            k = t - ts
            if 0 <= k < 0.8:
                off += 7 * math.sin(k * 30) * (1 - k / 0.8)
    return off


def ground_y(x, t):
    for i, sx in enumerate(STONES):
        if abs(x - sx) < 40:
            return GY + stone_off(i, t)
    return GY


# ---------------------------------------------------------------- motion helpers
def stand(q, x, t, lift=0.0):
    return grounded(q, x, ground_y(x, t), U, lift=lift)


def hop(t, t0, t1, x0, x1, h=38):
    k = seg(t, t0, t1)
    x = lerp(x0, x1, k)
    y0, y1 = ground_y(x0, t0), ground_y(x1, t1)
    q = blend(blend(CROUCH, HOPQ, ss(0.0, 0.3, k)), STAND, ss(0.75, 1.0, k))
    J = grounded(q, x, lerp(y0, y1, k), U)
    dy = -h * 4 * k * (1 - k)
    return {kk: (v[0], v[1] + dy) for kk, v in J.items()}


def walk_x(t, t0, t1, x0, x1, q_extra=None, stride=170, careful=0.0):
    x = lerp(x0, x1, eio(seg(t, t0, t1)))
    q = walker(x, stride, careful=careful)
    if q_extra:
        p = dict(q)
        p.update(q_extra)
        q = resolve(p)
    return stand(q, x, t), x


def plunge(t, ts, x):
    """falls through a fake stone into the river, then treads water"""
    k = t - ts
    y_sub = WS + 2.9 * U
    y_tread = WS + 1.55 * U
    if k < 0.45:
        y = lerp(HIP_G + 46, y_sub, ein(k / 0.45))
        q = flail(t, 1.0)
    else:
        y = lerp(y_sub, y_tread, ss(0.45, 1.2, k)) + math.sin(t * 3) * 5
        q = blend(flail(t, 0.6), tread(t), ss(0.45, 1.0, k))
    return joints(q, (x, y), U)


def swim_back(t, t0, t1, x0, x1):
    x = lerp(x0, x1, eio(seg(t, t0, t1)))
    y = WS + 1.55 * U + math.sin(t * 5) * 6
    q = dict(tread(t * 1.6))
    q['lean'] = -0.25
    return joints(q, (x, y), U, f=-1)


def climb_out(t, t0, t1, x_water, x_bank):
    k = seg(t, t0, t1)
    J0 = joints(tread(t), (x_water, WS + 1.55 * U), U, f=-1)
    J1 = grounded(CROUCH, x_bank, GY, U)
    return lerpJ(J0, J1, eio(k))


# ---------------------------------------------------------------- INTELLIGENCE
I_X0 = 240.0
I_FALL1 = 4.16           # lands on stone 3 (fake)
I_FALL2 = 9.524          # lands on stone 5 (fake)
I_RUN3 = 26.6            # third try, using what it learned


def _i_hops(t, t0, seq, dur=0.32, pause=0.1):
    """seq: list of x targets starting from the bank edge; returns J or None if finished"""
    x = I_X0
    tt = t0
    for x1 in seq:
        d = dur * (1.0 if abs(x1 - x) < 120 else 1.45)
        if t < tt + d:
            return hop(t, tt, tt + d, x, x1, h=38 if d == dur else 70)
        x = x1
        tt += d + pause
    return None


def intelligence(t):
    """returns J, wet(0..1), thinking(0..1)"""
    if t < 3.0:
        q = blend(STAND, THINK, ss(0.6, 1.0, t) * (1 - ss(2.6, 2.95, t)))
        return stand(q, I_X0, t), 0.0, ss(0.8, 1.1, t) * (1 - ss(2.7, 2.95, t))
    if t < I_FALL1:
        J = _i_hops(t, 3.0, [STONES[0], STONES[1], STONES[2]])
        return (J if J is not None else stand(STAND, STONES[2], t)), 0.0, 0.0
    if t < I_FALL1 + 1.3:
        return plunge(t, I_FALL1, STONES[2]), 1.0, 0.0
    if t < 6.0:
        return swim_back(t, I_FALL1 + 1.3, 6.0, STONES[2], BANK_L - 10), 1.0, 0.0
    if t < 6.5:
        return climb_out(t, 6.0, 6.5, BANK_L - 10, I_X0), 1.0, 0.0
    if t < 7.8:
        q = blend(CROUCH, THINK, ss(6.5, 6.9, t))
        return stand(q, I_X0, t), 1 - ss(6.5, 8.0, t), ss(6.6, 6.9, t) * (1 - ss(7.5, 7.8, t))
    if t < I_FALL2:
        J = _i_hops(t, 7.8, [STONES[0], STONES[1], STONES[3], STONES[4]])
        return (J if J is not None else stand(STAND, STONES[4], t)), 0.0, 0.0
    if t < I_FALL2 + 1.3:
        return plunge(t, I_FALL2, STONES[4]), 1.0, 0.0
    if t < 12.0:
        return swim_back(t, I_FALL2 + 1.3, 12.0, STONES[4], BANK_L - 10), 1.0, 0.0
    if t < 12.5:
        return climb_out(t, 12.0, 12.5, BANK_L - 10, I_X0), 1.0, 0.0
    if t < 25.0:
        q = blend(CROUCH, HUG, ss(12.5, 13.0, t))
        return stand(tremble(q, t, 0.5), I_X0 - 20, t), 1 - ss(12.5, 15.0, t), 0.0
    if t < I_RUN3:
        q = blend(HUG, THINK, ss(25.0, 25.5, t))
        x = lerp(I_X0 - 20, I_X0, seg(t, 25.0, 25.5))
        return stand(q, x, t), 0.0, ss(25.3, 25.6, t) * (1 - ss(26.3, 26.6, t))
    J = _i_hops(t, I_RUN3, [STONES[0], STONES[1], STONES[3], STONES[5], 905.0])
    if J is not None:
        return J, 0.0, 0.0
    return _after(t, 'int'), 0.0, 0.0


# ---------------------------------------------------------------- EXPERIENCE (old, walking stick, taps each stone)
E_X0 = 150.0
E_PLAN = [  # (t_tap, stone index, next x target, hop start, hop end)
    (12.7, 0, STONES[0], 12.95, 13.35),
    (13.5, 1, STONES[1], 13.7, 14.1),
    (14.3, 2, STONES[3], 14.95, 15.5),     # taps the fake stone 3, leaps over it
    (15.8, 4, STONES[5], 16.3, 16.9),      # taps the fake stone 5, leaps over it
]
E_ARRIVE = 18.2


def experience(t):
    """returns J, tap point or None"""
    bent = resolve(dict(STAND, **BENT)) if False else resolve(dict(lean=0.28, head=-0.15, ua1=0.5, fa1=0.4))
    if t < 12.0:
        q = tremble(bent, t, 0.15)
        return stand(q, E_X0, t), None
    if t < 12.6:
        J, _ = walk_x(t, 12.0, 12.6, E_X0, BANK_L - 25, q_extra=BENT, careful=0.6)
        return J, None
    x = BANK_L - 25
    for t_tap, si, xn, h0, h1 in E_PLAN:
        tap_pt = (STONES[si], ground_y(STONES[si], t) - 4)
        if t < h0:
            k = ss(t_tap - 0.15, t_tap, t) * (1 - ss(t_tap + 0.15, t_tap + 0.3, t))
            reach = resolve(dict(lean=0.4, head=0.2, h1=(1.6 + 0.4 * (si in FAKE and xn == STONES[si + 1]), -0.4),
                                 th1=0.1, sh1=-0.3, th2=-0.1, sh2=-0.2))
            q = blend(bent, reach, k)
            return stand(q, x, t), (tap_pt if k > 0.05 else None)
        if t < h1:
            return hop(t, h0, h1, x, xn, h=36 if xn - x < 120 else 66), None
        x = xn
    if t < E_ARRIVE:
        J, _ = walk_x(t, 17.0, E_ARRIVE, x, 1080, q_extra=BENT, careful=0.6)
        return J, None
    return _after(t, 'exp'), None


# ---------------------------------------------------------------- WISDOM (watches, then crosses with zero falls)
W_X0 = 70.0
W_PLAN = [(20.75, 21.05, STONES[0]), (21.15, 21.45, STONES[1]), (21.55, 22.05, STONES[3]),
          (22.15, 22.65, STONES[5]), (22.75, 23.15, 905.0)]


def wisdom(t):
    if t < 19.4:
        q = SIT
        p = dict(q)
        # head follows the action
        p['head'] = -0.1 + 0.15 * math.sin(t * 0.8)
        return stand(resolve(p) if False else q, W_X0, t)
    if t < 20.0:
        return stand(blend(SIT, STAND, ss(19.4, 20.0, t)), W_X0, t)
    if t < 20.6:
        J, _ = walk_x(t, 20.0, 20.6, W_X0, BANK_L - 25)
        return J
    x = BANK_L - 25
    for h0, h1, xn in W_PLAN:
        if t < h0:
            return stand(STAND, x, t)
        if t < h1:
            return hop(t, h0, h1, x, xn, h=36 if xn - x < 120 else 60)
        x = xn
    return _after(t, 'wis')


# ---------------------------------------------------------------- far bank, then all three walk off together
AFTER_X = {'wis': 905.0, 'exp': 940.0, 'int': 905.0}
LEAVE = {'wis': 33.4, 'exp': 33.9, 'int': 34.2}


def _after(t, who):
    x0 = AFTER_X[who]
    if who == 'exp':
        if t < 19.2:
            return stand(blend(STAND, SIT, ss(18.3, 18.9, t)), 1080, t)
        if t < LEAVE[who]:
            return stand(blend(SIT, STAND, ss(30.5, 31.1, t)), 1080, t)
        J, _ = walk_x(t, LEAVE[who], LEAVE[who] + 2.6, 1080, 1420, q_extra=BENT, careful=0.5)
        return J
    if who == 'wis':
        if t < 24.4:
            return stand(blend(STAND, HIPS, ss(ARRIVE, ARRIVE + 0.4, t)), x0, t)
        if t < 25.0:
            J, _ = walk_x(t, 24.4, 25.0, x0, 990)
            return J
        if t < LEAVE[who]:
            # turns to face the river (and the others) — side view: small bow
            q = blend(HIPS, resolve(dict(lean=0.18, head=0.25, h1=(0.4, -1.6), h2=(0.1, -1.2))),
                      ss(26.4, 26.8, t) * (1 - ss(27.6, 28.0, t)))
            return stand(q, 990, t)
        J, _ = walk_x(t, LEAVE[who], LEAVE[who] + 2.6, 990, 1360)
        return J
    # intelligence after the third try
    if t < LEAVE[who]:
        return stand(blend(STAND, HIPS, ss(29.4, 29.8, t)), 905, t)
    J, _ = walk_x(t, LEAVE[who], LEAVE[who] + 2.4, 905, 1270)
    return J


# register the steps on stones (for the sinking / wobbling)
def _register():
    for i in range(6):
        STEPS_ON[i] = []
    STEPS_ON[2].append((I_FALL1, 'step'))
    STEPS_ON[4].append((I_FALL2, 'step'))
    for t_tap, si, *_ in E_PLAN:
        STEPS_ON[si].append((t_tap, 'tap'))


_register()


# ---------------------------------------------------------------- set
_r = random.Random(23)
STARS = [(_r.uniform(-500, 2200), _r.uniform(-150, 900), _r.uniform(0.7, 2.0)) for _ in range(120)]
TREES = [(_r.uniform(-550, 2250), _r.uniform(0.7, 1.3)) for _ in range(40)]
FLOW = [(_r.uniform(0, 2900), _r.uniform(WS + 20, 1880), _r.uniform(40, 140), _r.uniform(60, 140)) for _ in range(70)]
XL, XR, YB = -650.0, 2300.0, 1950.0   # world extent covered by the set (camera moves inside it)


def scenery(ctx, t, dawn, cam=(540.0, 1.0)):
    vgrad(ctx, XL, -250, XR, 1250, [(0, hx('050507')), (0.7, mixc(hx('0C0E16'), hx('2A1A12'), dawn)),
                                  (1, mixc(hx('141620'), hx('6A3A1A'), dawn))])
    for x, y, r in STARS:
        ctx.arc(x, y, r, 0, 6.283)
        ctx.set_source_rgba(1, 1, 1, (0.3 + 0.25 * math.sin(t * 2 + x)) * (1 - 0.6 * dawn))
        ctx.fill()
    cx, z = cam
    mx, my = (900 - 0.1 * (cx - 540) - 540) / z + cx, (860 - SY) / z + GY
    ma = 1 - dawn / 0.55
    glow(ctx, mx, my, 220 / z, hx('BFD8F0'), 0.14 * ma)
    ctx.arc(mx, my, 44 / z, 0, 6.283)
    ctx.set_source_rgba(*hx('E6EEF6'), ma)
    ctx.fill()
    # far tree line
    for x, s in TREES:
        ctx.move_to(x, 1010 - 230 * s)
        ctx.line_to(x - 70 * s, 1110)
        ctx.line_to(x + 70 * s, 1110)
        ctx.close_path()
        ctx.set_source_rgb(*hx('0A0C10'))
        ctx.fill()
    ctx.rectangle(XL, 1100, XR - XL, WS - 1100)
    ctx.set_source_rgb(*hx('0A0C10'))
    ctx.fill()
    # river
    vgrad(ctx, XL, WS - 6, XR, YB, [(0, hx('0F2233')), (1, hx('04080D'))])
    for x, y, L, sp in FLOW:
        xx = (x + t * sp) % 2900 - 620
        ctx.rectangle(xx, y, L, 2)
        ctx.set_source_rgba(*hx('9FC7E8'), 0.10)
        ctx.fill()
    # moon reflection
    for i in range(8):
        y = WS + 20 + i * 26
        w = 50 + i * 10 + 10 * math.sin(t * 2 + i)
        ctx.rectangle(820 - w / 2, y, w, 3)
        ctx.set_source_rgba(*hx('BFD8F0'), 0.12)
        ctx.fill()
    # banks
    for x0, x1 in ((XL, BANK_L), (BANK_R, XR)):
        ctx.rectangle(x0, GY, x1 - x0, YB - GY)
        g = cairo.LinearGradient(0, GY, 0, YB)
        g.add_color_stop_rgb(0, *hx('1E1B19'))
        g.add_color_stop_rgb(1, *hx('090808'))
        ctx.set_source(g)
        ctx.fill()
        ctx.rectangle(x0, GY - 2, x1 - x0, 4)
        ctx.set_source_rgba(1, 1, 1, 0.22)
        ctx.fill()
    # warm light on the far bank (the goal)
    glow(ctx, 980, GY - 120, 300, GOLD, 0.14 + 0.25 * ss(ARRIVE, ARRIVE + 0.6, t))


def stones(ctx, t):
    for i, x in enumerate(STONES):
        y = GY + stone_off(i, t)
        ctx.save()
        ctx.translate(x, y + 14)
        ctx.scale(1, 0.42)
        ctx.arc(0, 0, 46, 0, 6.283)
        ctx.restore()
        g = cairo.LinearGradient(0, y - 8, 0, y + 34)
        g.add_color_stop_rgb(0, *hx('6A6A70'))
        g.add_color_stop_rgb(1, *hx('26262A'))
        ctx.set_source(g)
        ctx.fill()
        ctx.move_to(x - 40, y + 2)
        ctx.line_to(x + 40, y + 2)
        ctx.set_source_rgba(1, 1, 1, 0.25)
        ctx.set_line_width(3)
        ctx.stroke()
        # ripples around each stone
        ctx.save()
        ctx.translate(x, WS + 4)
        ctx.scale(1, 0.2)
        ctx.arc(0, 0, 56 + 6 * math.sin(t * 3 + i), 0, 6.283)
        ctx.restore()
        ctx.set_source_rgba(1, 1, 1, 0.12)
        ctx.set_line_width(2)
        ctx.stroke()


def water_front(ctx, t):
    ctx.move_to(XL, WS)
    for i in range(int(XL), int(XR) + 20, 20):
        ctx.line_to(i, WS + 3 * math.sin(i * 0.03 + t * 2.5))
    ctx.line_to(XR, YB)
    ctx.line_to(XL, YB)
    ctx.close_path()
    g = cairo.LinearGradient(0, WS, 0, WS + 220)
    g.add_color_stop_rgba(0, *hx('17364E'), 0.7)
    g.add_color_stop_rgba(1, *hx('050B12'), 0.97)
    ctx.set_source(g)
    ctx.fill()
    # banks drawn again in front of the water layer
    for x0, x1 in ((XL, BANK_L), (BANK_R, XR)):
        ctx.rectangle(x0, GY + 2, x1 - x0, YB - GY)
        g = cairo.LinearGradient(0, GY, 0, YB)
        g.add_color_stop_rgb(0, *hx('1E1B19'))
        g.add_color_stop_rgb(1, *hx('090808'))
        ctx.set_source(g)
        ctx.fill()


def splash(ctx, t, t0, x):
    dt = t - t0
    if not 0 <= dt < 1.0:
        return
    r = random.Random(int(t0 * 10))
    a = 1 - dt
    for _ in range(30):
        vx, vy = r.uniform(-260, 260), -r.uniform(300, 760)
        px, py = x + vx * dt, WS + vy * dt + 0.5 * 2400 * dt * dt
        if py > WS + 5:
            continue
        ctx.arc(px, py, r.uniform(3, 8), 0, 6.283)
        ctx.set_source_rgba(*mixc(CYAN, WHITE, .6), a)
        ctx.fill()


def mark_x(ctx, x, y, a, s=26):
    glow(ctx, x, y, 60, RED, 0.3 * a)
    ctx.new_path()
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for d in ((-1, -1, 1, 1), (-1, 1, 1, -1)):
        ctx.move_to(x + d[0] * s, y + d[1] * s)
        ctx.line_to(x + d[2] * s, y + d[3] * s)
    ctx.set_source_rgba(*RED, a)
    ctx.set_line_width(9)
    ctx.stroke()


def mark_ok(ctx, x, y, a, s=22):
    glow(ctx, x, y, 50, GOLD, 0.25 * a)
    ctx.new_path()
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.move_to(x - s, y)
    ctx.line_to(x - s * 0.3, y + s * 0.7)
    ctx.line_to(x + s, y - s * 0.8)
    ctx.set_source_rgba(*GOLD, a)
    ctx.set_line_width(8)
    ctx.stroke()


# Wisdom's notes: what it learned by watching, with the moment it learned it
NOTES = [('x', 2, I_FALL1 + 0.3), ('x', 4, I_FALL2 + 0.3), ('ok', 0, 13.2), ('ok', 1, 14.0),
         ('ok', 3, 15.4), ('ok', 5, 16.8)]


def notes(ctx, t, whead):
    fade = 1 - ss(30.0, 31.0, t)
    for kind, si, t0 in NOTES:
        if t < t0:
            continue
        a = ss(t0, t0 + 0.3, t) * fade
        x, y = STONES[si], GY - 70
        # dotted 'learning' line from Wisdom's head while it notes it
        k = seg(t, t0, t0 + 0.9)
        if k < 1:
            hx_, hy = whead
            ctx.set_dash([6, 10])
            ctx.move_to(hx_ + 20, hy)
            ctx.line_to(lerp(hx_ + 20, x, min(1, k * 2)), lerp(hy, y, min(1, k * 2)))
            ctx.set_source_rgba(*GOLD, 0.7 * (1 - k))
            ctx.set_line_width(3)
            ctx.stroke()
            ctx.set_dash([])
        if kind == 'x':
            mark_x(ctx, x, y, a)
        else:
            mark_ok(ctx, x, y, a * 0.9)
    # Wisdom follows the notes when it crosses: path glow
    if 20.4 < t < 24.0:
        for si in (0, 1, 3, 5):
            glow(ctx, STONES[si], GY + 8, 70, GOLD, 0.25 * (1 - ss(23.4, 24.0, t)))


def formulas(ctx, t, J, a):
    if a <= 0:
        return
    hd = J['head']
    items = ["X+Y=87%", "2.4 SEC", "Σ OK", "π/2", "100%", "√SAFE"]
    for i, s in enumerate(items):
        ang = t * 1.3 + i * 1.05
        x = hd[0] + math.cos(ang) * 95
        y = hd[1] - 30 + math.sin(ang) * 48
        otext(ctx, [(s, CYAN)], x, y, 22, a=a * (0.55 + 0.45 * math.sin(t * 4 + i)), track=0.04, shadow=False,
              glow_col=CYAN)


def stick(ctx, J, tap):
    hx_, hy = J['ha1']
    if tap:
        ex, ey = tap
    else:
        ex, ey = hx_ + 18, max(J['ft1'][1], J['ft2'][1]) + 8
    ctx.move_to(hx_, hy - 10)
    ctx.line_to(ex, ey)
    ctx.set_source_rgb(*hx('8A6A44'))
    ctx.set_line_width(6)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.stroke()


def falls(who, t):
    if who == 'int':
        return (t > I_FALL1 + 0.15) + (t > I_FALL2 + 0.15)
    if who == 'exp':
        return 31
    return 0


# ---------------------------------------------------------------- camera (follows whoever acts, wide at the end)
SY = 1400.0          # screen y of the bank top


def _cam_target(t):
    if t < 3.0:
        return 190.0, 1.62
    if t < 12.4:
        return clamp(intelligence(t)[0]['hip'][0] + 50, 300, 640), 1.70
    if t < 18.4:
        return clamp(experience(t)[0]['hip'][0] + 50, 300, 980), 1.70
    if t < 20.3:
        return 260.0, 1.55
    if t < ARRIVE:
        return clamp(wisdom(t)['hip'][0] + 40, 300, 900), 1.70
    if t < 25.2:
        return 620.0, 1.20           # wide on the drop: Wisdom over there, Intelligence still on its bank
    if t < 28.6:
        return clamp(intelligence(t)[0]['hip'][0] + 60, 360, 990), 1.55
    if t < LEAVE['wis']:
        return 990.0, 1.55
    xs = [_after(t, k)['hip'][0] for k in ('wis', 'exp', 'int')]
    return max(990.0, sum(xs) / 3), 1.55


def camera(t, n=14, span=0.8):
    cx = z = 0.0
    for i in range(n):
        a, b = _cam_target(max(0.0, t - span * i / (n - 1)))
        cx += a
        z += b
    return cx / n, z / n


def draw(ctx, t):
    ctx.set_source_rgb(0.02, 0.02, 0.025)
    ctx.paint()
    dawn = 0.55 * ss(ARRIVE, ARRIVE + 2.0, t)
    sh = shake(t, [(I_FALL1 + 0.2, 6), (I_FALL2 + 0.2, 6), (ARRIVE, 10)])
    cx, z = camera(t)

    def scr(p):
        return ((p[0] - cx) * z + 540, (p[1] - GY) * z + SY)

    ctx.save()
    ctx.translate(540 + sh[0], SY + sh[1])
    ctx.scale(z, z)
    ctx.translate(-cx, -GY)
    scenery(ctx, t, dawn, (cx, z))
    bokeh(ctx, t, seed=4, n=30, region=(XL, -100, XR - XL, 1000), a=0.06)
    stones(ctx, t)
    Ji, wet, think = intelligence(t)
    Je, tap = experience(t)
    Jw = wisdom(t)
    notes(ctx, t, Jw['head'])
    # figures
    line_fig(ctx, Je, U, col=hx('F4E8D8'), aura=AMBER, glow_k=0.9)
    stick(ctx, Je, tap)
    if 20.6 < t < ARRIVE:
        line_fig(ctx, wisdom(t - 0.06), U, aura=GOLD, alpha=0.25)
    line_fig(ctx, Jw, U, aura=GOLD, glow_k=1.4 + 0.8 * ss(ARRIVE, ARRIVE + 0.4, t))
    line_fig(ctx, Ji, U, col=hx('E8F6FF'), aura=CYAN, dim=lerp(1, 0.8, wet), glow_k=0.9)
    water_front(ctx, t)
    stones(ctx, t)  # stones stay above the water layer
    splash(ctx, t, I_FALL1 + 0.12, STONES[2])
    splash(ctx, t, I_FALL2 + 0.12, STONES[4])
    shards(ctx, t, I_FALL1 + 0.15, STONES[2], GY - 40, col=RED, n=16, power=500, dur=0.8, seed=5)
    shards(ctx, t, I_FALL2 + 0.15, STONES[4], GY - 40, col=RED, n=16, power=500, dur=0.8, seed=6)
    formulas(ctx, t, Ji, think)
    if ARRIVE <= t < ARRIVE + 1.4:
        k = seg(t, ARRIVE, ARRIVE + 1.4)
        shards(ctx, t, ARRIVE, 905, GY - 200, col=GOLD, n=30, power=800, dur=1.4, seed=9)
        sparkle(ctx, 905 - 110, GY - 420, 40 * (1 - k), 0.9)
        sparkle(ctx, 905 + 120, GY - 350, 30 * (1 - k), 0.9)
    ctx.restore()
    if ARRIVE <= t < ARRIVE + 0.25:
        ctx.set_source_rgba(1, 0.92, 0.6, 0.35 * (1 - seg(t, ARRIVE, ARRIVE + 0.25)))
        ctx.paint()

    # small name over each head (stacked upwards when two names would overlap)
    labs = []
    for who, J in (('INTELLIGENCE', Ji), ('EXPERIENCE', Je), ('WISDOM', Jw)):
        hd = J['head']
        y = min(hd[1], J['ha1'][1], J['ha2'][1]) - HEADR * U - 22
        if J is Ji and wet > 0.5 and hd[1] > WS - 60:
            y = WS - 110
        x, y = scr((hd[0], y))
        if x < -40 or x > 1120:
            continue
        x = clamp(x, 110, 970)
        w = runs_width(ctx, [(who, WHITE)], 24, 0.1)
        labs.append([x, y, w, who])
    labs.sort(key=lambda b: -b[1])
    placed = []
    for b in labs:
        for _ in range(4):
            hit = [p for p in placed if abs(p[0] - b[0]) < (p[2] + b[2]) / 2 + 12 and abs(p[1] - b[1]) < 32]
            if not hit:
                break
            b[1] = min(p[1] for p in hit) - 34
        placed.append(b)
        otext(ctx, [(b[3], COL[b[3]])], b[0], b[1], 24, a=ss(0.3, 0.8, t), track=0.1, glow_col=COL[b[3]])

    # inner voices (next to the speaker)
    def v(J, runs, t0, t1, side='r', dy=-60):
        if not (t0 <= t <= t1 + 0.3):
            return
        hx_, hy = scr(J['head'])
        w = runs_width(ctx, runs, 34, 0.05)
        if side == 'r' and hx_ + 70 + w > 1050:
            side = 'l'
        if side == 'l' and hx_ - 70 - w < 30:
            side = 'r'
        x = hx_ + (70 if side == 'r' else -70)
        voice(ctx, runs, x, hy + dy * z, t, t0, t1, size=34, align='l' if side == 'r' else 'r')

    v(Ji, [("EASY. I DID ", WHITE), ("THE MATH.", CYAN)], 0.9, 2.8)
    v(Jw, [("I'LL ", WHITE), ("WATCH.", GOLD)], 2.6, 3.8, side='l', dy=-70)
    v(Ji, [("IMPOSSIBLE...", CYAN)], 5.6, 6.8, side='r', dy=-110)
    v(Ji, [("RECALCULATING.", CYAN)], 6.9, 7.8)
    v(Ji, [("NOT ", WHITE), ("AGAIN!", RED)], I_FALL2 + 0.6, I_FALL2 + 1.8, dy=-110)
    v(Je, [("I FELL HERE ", WHITE), ("31 TIMES.", AMBER)], 11.6, 13.2, dy=-90)
    v(Je, [("NOT ", WHITE), ("THAT ONE.", RED)], 14.35, 15.4, dy=-80)
    v(Je, [("NOT THAT ONE ", WHITE), ("EITHER.", RED)], 15.85, 16.9, dy=-80)
    v(Jw, [("I ", WHITE), ("WATCHED.", GOLD)], 19.6, 20.6, dy=-90)
    v(Ji, [("NOW ", WHITE), ("I KNOW.", CYAN)], 29.6, 31.0, side='l', dy=-90)

    # title and the FALLS board
    ta = 1 - ss(TEXT1 - 0.3, TEXT1, t)
    title(ctx, [('WHO CROSSES ', WHITE), ('SAFELY?', GOLD)], t, y=110, size=70, t_out=TEXT1 - 0.3)
    otext(ctx, [('FALLS', hx('8A8A92'))], 540, 195, 26, a=ss(0.3, 0.6, t), track=0.3)
    for who, key, x in (('INTELLIGENCE', 'int', 190), ('EXPERIENCE', 'exp', 540), ('WISDOM', 'wis', 890)):
        n = falls(key, t)
        pop = 0.0
        for ft in ((I_FALL1 + 0.15, I_FALL2 + 0.15) if key == 'int' else ()):
            pop = max(pop, 1 - seg(t, ft, ft + 0.4)) if t >= ft else pop
        hl = ss(TEXT1, TEXT1 + 0.5, t)
        size = 58 + 14 * pop + (18 * hl if key == 'wis' else 0)
        otext(ctx, [(who, COL[who])], x, 240, 26, a=ss(0.3, 0.6, t), track=0.1, glow_col=COL[who])
        col = RED if (key == 'int' and pop > 0) else (GOLD if key == 'wis' and t > ARRIVE else WHITE)
        otext(ctx, [('{:,}'.format(n), col)], x, 300, size, a=ss(0.3, 0.6, t), track=0.02,
              glow_col=GOLD if key == 'wis' and t > ARRIVE else None)
    # moral (stays readable): two lines, then the question
    a1 = ss(TEXT1, TEXT1 + 0.35, t) * (1 - ss(32.9, 33.2, t))
    a2 = ss(TEXT1 + 0.8, TEXT1 + 1.15, t) * (1 - ss(32.9, 33.2, t))
    otext(ctx, [('SMART PEOPLE LEARN', WHITE)], 540, 430, 54, a=a1, track=0.04)
    otext(ctx, [('FROM ', WHITE), ('THEIR MISTAKES.', CYAN)], 540, 498, 54, a=a1, track=0.04, glow_col=CYAN)
    otext(ctx, [('WISE PEOPLE LEARN', WHITE)], 540, 610, 66, a=a2, track=0.04)
    otext(ctx, [('FROM ', WHITE), ('OTHERS\'.', GOLD)], 540, 692, 76, a=a2, track=0.04, glow_col=GOLD)
    otext(ctx, [('WHICH ONE ARE ', WHITE), ('YOU?', GOLD)], 540, 110, 74, a=ss(33.2, 33.5, t), track=0.06)
    watermark(ctx)
