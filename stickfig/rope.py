"""WHO LASTS 365 DAYS? — MOTIVATION vs DISCIPLINE vs OBSESSION hanging on ropes over a chasm.
Shared 3-character canvas, 12 s, 9:16."""
import math
import random
import cairo
from rig import *
import scene3

U = 82.0                     # 574 px figures (~30 % of frame)
XS = {'mot': 200.0, 'dis': 540.0, 'obs': 880.0}
S = 60.0                     # rope grip spacing
HIP0 = 1190.0                # starting hip height (world, cliff edge = 0)
TOP_C = (HIP0 - 0 - 2.0 * U - 205) / S   # c at which hands reach the edge
OBS_END, DIS_8 = 7.6, 0.68
FLASHES = [4.15, 6.3]
DROP = 4.15

_r = random.Random(77)


def _mesh():
    pts = {}
    cols, rows = 16, 30
    for j in range(rows + 1):
        for i in range(cols + 1):
            x = -500 + i * 2100 / cols + (_r.uniform(-45, 45) if 0 < i < cols else 0)
            y = 0 + j * 2700 / rows + (_r.uniform(-35, 35) if j > 0 else 0)
            pts[(i, j)] = (x, y)
    tris = []
    for j in range(rows):
        for i in range(cols):
            a, b, c, d = pts[(i, j)], pts[(i + 1, j)], pts[(i, j + 1)], pts[(i + 1, j + 1)]
            for tri in ((a, b, c), (b, d, c)):
                tris.append((tri, _r.uniform(-0.035, 0.035)))
    return tris


MESH = _mesh()
STARS = [(_r.uniform(-500, 1600), _r.uniform(-1500, -60), _r.uniform(0.8, 2.4)) for _ in range(90)]


# ---------------------------------------------------------------- motion
def sway(t, y, ph):
    storm = ss(2.4, 3.2, t) * (1 - ss(7.2, 8.5, t))
    a = 10 + 30 * storm
    return a * (max(y, 0) / 1000) * math.sin(t * 2.3 + ph)


def lr(c, ph):
    x = c - ph
    return ph + math.floor(x) + ss(0.5, 1.0, frac(x))


def rope_pose(x0, c, t, ph, hang=0.0):
    """Joints for a figure on the rope at climb progress c (grips)."""
    hip_y = HIP0 - c * S
    x = x0 + sway(t, hip_y, ph)
    rx = lambda y: x0 + sway(t, y, ph)
    g0 = HIP0 - 2.0 * U - 205
    hands = {'1': (None, g0 - S * lr(c, 0)), '2': (None, g0 - S * lr(c, 0.5))}
    hands = {k: (rx(v[1]) + (6 if k == '1' else -6), v[1]) for k, v in hands.items()}
    kick = math.sin(t * 3 + ph) * 18
    f_clamp = {'1': (rx(hip_y + 190) + 22, HIP0 + 190 - S * lr(c, 0.5)),
               '2': (rx(hip_y + 205) - 22, HIP0 + 205 - S * lr(c, 0.0))}
    f_hang = {'1': (x + 30 + kick, hip_y + 262), '2': (x - 30 - kick * 0.7, hip_y + 262)}
    feet = {k: (lerp(f_clamp[k][0], f_hang[k][0], hang), lerp(f_clamp[k][1], f_hang[k][1], hang)) for k in '12'}
    return scene3_climb(x, hip_y, hands, feet)


def scene3_climb(x, hip_y, hands, feet):
    J = {'hip': (x, hip_y), 'neck': (x, hip_y - L_NECK * U), 'head': (x, hip_y - (L_NECK + L_HEAD + .04) * U)}
    for i, s in (('1', 1), ('2', -1)):
        sh = (x + s * 0.42 * U, hip_y - L_TORSO * U)
        el, ha = ik(sh, hands[i], L_UA * U, L_FA * U, s)
        J['sh' + i], J['el' + i], J['ha' + i] = sh, el, ha
        hp = (x + s * 0.22 * U, hip_y)
        kn, ft = ik(hp, feet[i], L_TH * U, L_SH * U, -s)
        J['hp' + i], J['kn' + i], J['ft' + i] = hp, kn, ft
    return J


def jitter(J, amt, t, seed_):
    if amt <= 0:
        return J
    dx = math.sin(t * 61 + seed_) * amt
    dy = math.cos(t * 47 + seed_) * amt * 0.5
    return {k: (v[0] + dx, v[1] + dy) for k, v in J.items()}


VICTORY = resolve(dict(ua1=2.75, fa1=.12, ua2=2.75, fa2=.12, th1=.1, sh1=0, th2=.1, sh2=0, hdrop=-0.12), 'front')
VICTORY2 = resolve(dict(ua1=2.55, fa1=.25, ua2=2.6, fa2=.2, th1=.12, sh1=0, th2=.12, sh2=0, hdrop=-0.1), 'front')
CROUCH = resolve(dict(th1=1.35, sh1=-1.9, th2=1.35, sh2=-1.9, ua1=.5, fa1=.2, ua2=.5, fa2=.2, hdrop=0.1), 'front')


def mantle(Jc, Jg, k):
    J = lerpJ(Jc, Jg, eio(k))
    lift = math.sin(eio(k) * math.pi) * 0.9 * U
    return {kk: (v[0], v[1] - lift) for kk, v in J.items()}


def obs_c(t):
    return TOP_C * eio(seg(t, 2.5, OBS_END)) ** 0.85 if t >= 2.5 else 0.0


def dis_c(t):
    if t < 2.5:
        return 0.0
    if t < 8.0:
        return TOP_C * DIS_8 * seg(t, 2.5, 8.0)
    return TOP_C * lerp(DIS_8, 1.0, eout(seg(t, 8.0, 10.0)))


def obs_J(t):
    x0 = XS['obs']
    if t < OBS_END:
        hang = 1 - ss(2.4, 2.9, t)
        return rope_pose(x0, obs_c(t), t, 2.0, hang)
    Jc = rope_pose(x0, TOP_C, OBS_END, 2.0, 0)
    q = blend(VICTORY, VICTORY2, 0.5 + 0.5 * math.sin((t - 8.6) * 6)) if t > 8.6 else VICTORY
    q = blend(STAND_Q, q, eback(seg(t, 8.5, 9.0)))
    Jg = grounded(q, x0, 0, U, view='front')
    if t < 8.45:
        return mantle(Jc, Jg, seg(t, OBS_END, 8.45))
    return Jg


STAND_Q = resolve(dict(ua1=.15, fa1=.1, ua2=.15, fa2=.1, th1=.08, sh1=0, th2=.08, sh2=0, hdrop=-0.05), 'front')


def dis_J(t):
    x0 = XS['dis']
    if t < 10.0:
        hang = 1 - ss(2.4, 2.9, t)
        J = rope_pose(x0, dis_c(t), t, 0.7, hang)
        return jitter(J, 2.5 * ss(2.8, 3.4, t) * (1 - ss(7.4, 8.2, t)), t, 3)
    Jc = rope_pose(x0, TOP_C, 10.0, 0.7, 0)
    Jg = grounded(CROUCH, x0, 0, U, view='front')
    return mantle(Jc, Jg, seg(t, 10.0, 11.2))


def flail(t, k):
    return resolve(dict(ua1=2.6 + .5 * math.sin(t * 31), fa1=.4 + .4 * math.sin(t * 27),
                        ua2=2.4 + .5 * math.sin(t * 29 + 1), fa2=.5 + .3 * math.sin(t * 25),
                        th1=.6 + .4 * math.sin(t * 23), sh1=-.8, th2=.3 + .4 * math.sin(t * 21 + 2), sh2=-.6,
                        rot=0.9 * k, hdrop=-0.05), 'front')


def mot_J(t):
    x0 = XS['mot']
    if t < DROP:
        J = rope_pose(x0, 0.0, t, 4.0, 1.0)
        J = jitter(J, 1.5 + 5 * ss(2.8, 4.1, t), t, 9)
        k = ss(3.6, 3.85, t)
        if k > 0:
            # one hand slips off and dangles
            sh = J['sh1']
            tgt = (lerp(J['ha1'][0], sh[0] + 70, k), lerp(J['ha1'][1], sh[1] + 150, k))
            el, ha = ik(sh, tgt, L_UA * U, L_FA * U, -1)
            J['el1'], J['ha1'] = el, ha
            # body swings toward the remaining hand
            dx = -22 * k
            J = {kk: (v[0] + (dx if kk not in ('ha2',) else 0), v[1]) for kk, v in J.items()}
        return J
    d = t - DROP
    J0 = mot_J(DROP - 1e-3)
    y = J0['hip'][1] + 0.5 * 4200 * d * d
    Jf = joints(flail(t, ss(0, 0.9, d)), (J0['hip'][0] - 30 * d, y), U, view='front')
    if d < 0.12:
        return lerpJ(J0, Jf, d / 0.12)
    return Jf


# ---------------------------------------------------------------- drawing
def sky(ctx, t, dawn, fl):
    night = [hx('06070B'), hx('0E1018'), hx('1B1D24')]
    rise = [hx('1A1430'), hx('5B2C44'), hx('F2902C')]
    cols = [mixc(mixc(a, b, dawn), (0.5, 0.55, 0.7), fl * 0.5) for a, b in zip(night, rise)]
    vgrad(ctx, -700, -1700, 1800, 40, [(0, cols[0]), (0.6, cols[1]), (1, cols[2])])
    for x, y, r in STARS:
        a = (1 - dawn) * (1 - ss(2.3, 3.0, t) * (1 - ss(7.3, 8.0, t))) * 0.6
        if a > 0.02:
            ctx.arc(x, y, r, 0, 6.283)
            ctx.set_source_rgba(1, 1, 1, a)
            ctx.fill()
    sy = lerp(120, -260, ss(7.4, 11, t))
    glow(ctx, 540, sy, 1100, AMBER, 0.25 + 0.4 * dawn)
    glow(ctx, 540, sy, 420, GOLD, 0.15 + 0.5 * dawn)
    if dawn > 0:
        ctx.arc(540, sy, 110, 0, 6.283)
        ctx.set_source_rgba(*mixc(GOLD, (1, .97, .88), .5), dawn)
        ctx.fill()
    # distant ridge on the far side of the chasm
    ctx.move_to(-700, 10)
    for i, (x, y) in enumerate(((-700, -90), (-300, -150), (0, -70), (260, -120), (560, -60), (820, -140), (1100, -80), (1500, -130), (1800, -70))):
        ctx.line_to(x, y)
    ctx.line_to(1800, 10)
    ctx.close_path()
    ctx.set_source_rgb(*mixc(hx('0C0D13'), hx('3A2230'), dawn * .8))
    ctx.fill()


def wall(ctx, t, dawn, fl):
    for (a, b, c), v in MESH:
        y = (a[1] + b[1] + c[1]) / 3
        depth = clamp(y / 2300)
        base = mixc(hx('2A2C35'), hx('0A0A0D'), depth ** 0.8)
        lit = (1 - depth) ** 2
        col = mixc(base, hx('7A4A2A'), dawn * lit * 0.55)
        col = mixc(col, (0.55, 0.6, 0.75), fl * lit * 0.6)
        col = tuple(clamp(ch + v) for ch in col)
        ctx.move_to(*a)
        ctx.line_to(*b)
        ctx.line_to(*c)
        ctx.close_path()
        ctx.set_source_rgb(*col)
        ctx.fill_preserve()
        ctx.set_source_rgba(0, 0, 0, 0.25)
        ctx.set_line_width(1.5)
        ctx.stroke()
    # cliff lip
    ctx.rectangle(-700, -14, 2600, 28)
    ctx.set_source_rgb(*mixc(hx('34363F'), hx('8A5A34'), dawn))
    ctx.fill()
    ctx.rectangle(-700, -14, 2600, 5)
    ctx.set_source_rgba(*GOLD, 0.3 + 0.5 * dawn)
    ctx.fill()
    # fog in the depths
    g = cairo.LinearGradient(0, 1350, 0, 2300)
    g.add_color_stop_rgba(0, .12, .13, .17, 0)
    g.add_color_stop_rgba(0.6, .1, .11, .14, .85)
    g.add_color_stop_rgba(1, .06, .06, .08, 1)
    ctx.set_source(g)
    ctx.rectangle(-700, 1350, 2600, 1600)
    ctx.fill()


def fog_front(ctx, t):
    for i, (y, sp, a) in enumerate(((1700, 30, .5), (1900, -22, .6), (1560, 14, .3))):
        x = 540 + math.sin(t * .5 + i * 2) * 120 + sp * t
        ctx.save()
        ctx.translate(x, y)
        ctx.scale(1, 0.12)
        g = cairo.RadialGradient(0, 0, 0, 0, 0, 1100)
        g.add_color_stop_rgba(0, .3, .32, .38, a)
        g.add_color_stop_rgba(1, .3, .32, .38, 0)
        ctx.set_source(g)
        ctx.arc(0, 0, 1100, 0, 6.283)
        ctx.fill()
        ctx.restore()


def rope(ctx, x0, t, ph, grip_y=None, tail=1500):
    pts = []
    for i in range(41):
        y = tail * i / 40
        x = x0 + sway(t, y, ph)
        if grip_y is not None and y > grip_y:
            x += math.sin(t * 3.1 + ph + y * 0.004) * 10 * (y - grip_y) / 600
        pts.append((x, y))
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    for w, col in ((17, OUT), (10, hx('8C6A45'))):
        ctx.move_to(*pts[0])
        for p in pts[1:]:
            ctx.line_to(*p)
        ctx.set_source_rgb(*col)
        ctx.set_line_width(w)
        ctx.stroke()
    ctx.set_line_width(2.5)
    ctx.set_source_rgba(0.25, 0.18, 0.1, 0.8)
    for i in range(0, len(pts) - 1):
        for k in range(3):
            y = pts[i][1] + k * (tail / 120)
            x = pts[i][0]
            ctx.move_to(x - 5, y)
            ctx.line_to(x + 5, y + 7)
        ctx.stroke()
    # piton + knot
    ctx.rectangle(x0 - 22, -30, 44, 22)
    ctx.set_source_rgb(*hx('3A3D48'))
    ctx.fill_preserve()
    ctx.set_source_rgb(*OUT)
    ctx.set_line_width(4)
    ctx.stroke()
    ctx.arc(x0, 4, 13, 0, 6.283)
    ctx.set_source_rgb(*hx('6B5034'))
    ctx.fill_preserve()
    ctx.set_source_rgb(*OUT)
    ctx.stroke()


def pebble(ctx, t):
    if not (0.25 <= t < 1.6):
        return
    d = t - 0.25
    y = 0.5 * 2600 * d * d
    x = 380 + 40 * d + (10 if y > 600 else 0)
    a = 1 - ss(1500, 1800, y)
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(d * 9)
    ctx.rectangle(-11, -9, 22, 18)
    ctx.restore()
    ctx.set_source_rgba(*hx('55575F'), a)
    ctx.fill()


def flash(t):
    f = 0.0
    for te in FLASHES:
        d = t - te
        if 0 <= d < 0.5:
            f = max(f, math.exp(-d * 7) * (1.0 if d < 0.07 or 0.13 < d < 0.2 else 0.45))
    return f


def bolt(ctx, t):
    for te in FLASHES:
        d = t - te
        if 0 <= d < 0.22:
            r = random.Random(int(te * 10))
            x, y = r.uniform(-200, 1300), -1500
            ctx.move_to(x, y)
            while y < -40:
                x += r.uniform(-90, 90)
                y += r.uniform(80, 160)
                ctx.line_to(x, min(y, -40))
            ctx.set_source_rgba(0.85, 0.9, 1, 1 - d / 0.22)
            ctx.set_line_width(6)
            ctx.stroke()


def camera(t):
    z0, c0 = 0.95, 760.0
    z = lerp(z0, 1.0, eio(seg(t, 0, 2.5)))
    c = lerp(c0, 800, eio(seg(t, 0, 2.5)))
    c = lerp(c, 560, eio(seg(t, 3.5, 7.0)))
    c = lerp(c, 180, eio(seg(t, 6.9, 8.5)))
    z = lerp(z, 0.95, eio(seg(t, 6.9, 8.5)))
    z = lerp(z, 0.82, eio(seg(t, 8.6, 11.4)))
    c = lerp(c, 300, eio(seg(t, 8.6, 11.4)))
    return z, c


def draw(ctx, t):
    dawn = ss(7.3, 9.4, t)
    fl = flash(t)
    z, cy = camera(t)
    shx, shy = shake(t, [(DROP, 10), (6.3, 6), (8.45, 6)])
    ctx.set_source_rgb(*OBS)
    ctx.paint()
    ctx.save()
    ctx.translate(540 + shx, 960 + shy)
    ctx.scale(z, z)
    ctx.translate(-540, -cy)
    sky(ctx, t, dawn, fl)
    bolt(ctx, t)
    wall(ctx, t, dawn, fl)
    pebble(ctx, t)

    st = Style(hi=mixc(BODY, hx('FFE2BC'), dawn * .7), sh=mixc(SHADE, hx('A8968A'), dawn * .5),
               light=(0.0, -1.0) if dawn > .5 else (-0.5, -0.85))
    Jm, Jd, Jo = mot_J(t), dis_J(t), obs_J(t)
    rope(ctx, XS['mot'], t, 4.0, Jm['ha2'][1] if t < DROP else None)
    rope(ctx, XS['dis'], t, 0.7, Jd['ha1'][1] if t < 10.0 else None)
    rope(ctx, XS['obs'], t, 2.0, Jo['ha1'][1] if t < OBS_END else None)
    # MOTIVATION (fades into the fog when falling)
    if t < DROP + 1.2:
        a = 1 - ss(1500, 1950, Jm['hip'][1])
        draw_fig(ctx, Jm, U, 'front', st=st, alpha=a, dim=lerp(1, 0.8, ss(3.0, 4.1, t)))
    # DISCIPLINE
    draw_fig(ctx, Jd, U, 'front', st=st)
    # OBSESSION + speed ghosts while climbing
    if 2.6 < t < OBS_END:
        for k, a in ((2, 0.12), (1, 0.25)):
            draw_fig(ctx, obs_J(t - 0.06 * k), U, 'front', st=st, alpha=a)
    draw_fig(ctx, Jo, U, 'front', st=st)
    if 8.45 <= t < 9.2:
        sparkle(ctx, XS['obs'] - 120, -520, 40 * (1 - seg(t, 8.45, 9.2)), 0.9)
        sparkle(ctx, XS['obs'] + 110, -440, 30 * (1 - seg(t, 8.5, 9.2)), 0.9)
    fog_front(ctx, t)
    ctx.restore()

    scene3.rain(ctx, t, ss(2.4, 2.9, t) * (1 - ss(7.0, 8.2, t)))
    if fl > 0:
        ctx.set_source_rgba(0.8, 0.85, 1, fl * 0.3)
        ctx.paint()

    def scr(p):
        return ((p[0] - 540) * z + 540 + shx, (p[1] - cy) * z + 960 + shy)

    def top(J):
        hd = scr(J['head'])
        y = min(hd[1] - HEADR * U * z, scr(J['ha1'])[1] - LIMB * U * z, scr(J['ha2'])[1] - LIMB * U * z)
        return hd[0], max(y - 40, ymin)

    ymin = lerp(335, 70, ss(8.0, 8.3, t))
    size = 38 * min(1.0, z / 0.95)
    if t < DROP:
        pm = top(Jm)
        mot_pos = pm
    else:
        J0 = mot_J(DROP - 1e-3)
        pm = top(J0)
        pm = (scr((XS['mot'], 0))[0], pm[1])
    am = 1.0 if t < DROP else lerp(1.0, 0.45, ss(DROP, DROP + 0.6, t))
    if am > 0:
        text(ctx, 'MOTIVATION', pm[0] + 10, pm[1], size, a=am, track=0.08)
    pd, po = top(Jd), top(Jo)
    for name, p, t_in in (('DISCIPLINE', pd, -1), ('OBSESSION', (po[0] - 10, po[1]), -1)):
        a_ = ss(t_in, t_in + 0.35, t)
        text(ctx, name, p[0], p[1] + (1 - eout(seg(t, t_in, t_in + 0.35))) * 24, size, a=a_, track=0.08)
    bubble(ctx, "I'M DONE.", pm[0] + 20, pm[1] - 72, t, 2.9, 4.1, size=30)
    bubble(ctx, 'HOLD.', pd[0], pd[1] - 72, t, 4.6, 7.4, size=30)
    bubble(ctx, 'HIGHER.', po[0] - 20, po[1] - 72, t, 3.0, 5.8, size=30)
    # header -> day counter
    text(ctx, 'WHO LASTS 365 DAYS?', 540, 170, 62, a=1 - ss(2.3, 2.6, t), track=0.1)
    a = ss(2.5, 2.75, t) * (1 - ss(8.0, 8.3, t))
    if a > 0:
        day = 1 + int(round(364 * eio(seg(t, 2.55, 8.0))))
        text(ctx, 'DAY %d' % day, 540, 170, 78, a=a, tab=True, rgb=mixc(WHITE, GOLD, .3))
