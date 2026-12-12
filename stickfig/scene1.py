"""Micro-story 1 — NOW vs LATER (shared 2-character canvas, field at night -> sunrise)."""
import math
import random
import cairo
from rig import *

U = 100.0            # character unit -> 700 px tall figures (36 % of frame)
GY = 1560            # ground line
HOR = 1180           # horizon
NOW_X, LAT_X = 205, 520
TREE_X = LAT_X + 2.95 * U
F0 = (690, 868)      # fruit that gets plucked (world)

_r = random.Random(11)
STARS = [(_r.uniform(-150, 1230), _r.uniform(-100, 1050), _r.uniform(1, 2.6), _r.uniform(0, 6.28)) for _ in range(150)]
CLUSTERS0 = [(0, 0, 185), (-150, 45, 130), (150, 35, 140), (-85, -120, 140), (95, -130, 130), (0, -205, 110),
            (-205, -35, 95), (215, -55, 95), (-105, 150, 112), (125, 150, 112), (0, 125, 125)]
CLUSTERS = [(x * .85, y * .85, r * .85) for x, y, r in CLUSTERS0]
FRUITS = [(F0[0] - TREE_X, F0[1] - 620), (60, 185), (-20, 55), (140, 75), (-170, 15), (205, -20), (-60, -110),
          (85, -95), (10, -215), (-185, 120), (160, -170), (-140, -160)]
FRUITS = FRUITS[:1] + [(x * .85, y * .85) for x, y in FRUITS[1:]]
HILLS_FAR = [(-200, 1120), (60, 1060), (230, 1095), (420, 1030), (600, 1080), (780, 1015), (950, 1075), (1120, 1040), (1300, 1110)]
HILLS_NEAR = [(-200, 1170), (120, 1120), (330, 1150), (520, 1110), (700, 1160), (900, 1125), (1100, 1165), (1300, 1140)]
DIG_HITS = [3.12, 3.42, 3.72]
WATER_P = 0.8
W0 = 4.75


# ---------------------------------------------------------------- characters
def now_pose(t):
    breathe = math.sin(t * 2.6) * 0.02
    hold = dict(lean=.06 + breathe, head=.35, h1=(1.45, -1.15), h2=(1.25, -0.95))
    eat = dict(lean=-.04, head=-.12, ua1=1.25, fa1=2.05, h2=(1.1, -0.7))
    pat = dict(lean=.02, head=.1, h1=(0.75, -0.35), h2=(0.6, -0.25))
    sit = dict(lean=.38 + .1 * ss(4.6, 8, t) + math.sin(t * 9) * .015, head=.5 + .15 * ss(4.6, 8, t),
               th1=2.1, sh1=-2.7, th2=2.0, sh2=-2.6, h1=(1.35, -0.35), h2=(1.25, -0.25))
    kneel = dict(lean=.24, head=-.28, th1=.15, sh1=-1.65, th2=.05, sh2=-1.6, ua1=.12, fa1=.12, ua2=.02, fa2=.1)
    kneel_low = dict(lean=.34, head=.05, th1=.15, sh1=-1.65, th2=.05, sh2=-1.6, ua1=.05, fa1=.05, ua2=-.02, fa2=.08)
    P = {k: resolve(v) for k, v in dict(hold=hold, eat=eat, pat=pat, sit=sit, kneel=kneel, kneel_low=kneel_low).items()}
    if t < 2.55:
        return P['hold']
    if t < 3.0:
        return blend(P['hold'], P['eat'], eio(seg(t, 2.55, 3.0)))
    if t < 3.35:
        q = dict(P['eat'])
        q['head'] += math.sin((t - 3.0) * 40) * 0.04
        return q
    if t < 3.75:
        return blend(P['eat'], P['pat'], eio(seg(t, 3.35, 3.75)))
    if t < 4.55:
        return blend(P['pat'], P['sit'], eio(seg(t, 3.85, 4.55)))
    if t < 8.1:
        return P['sit']
    if t < 9.0:
        return blend(P['sit'], P['kneel'], eio(seg(t, 8.1, 9.0)))
    return blend(P['kneel'], P['kneel_low'], eio(seg(t, 9.8, 10.8)))


def later_pose(t):
    breathe = math.sin(t * 2.6 + 1) * 0.02
    hold = dict(lean=.06 + breathe, head=.35, h1=(1.45, -1.15), h2=(1.25, -0.95))
    kneel_legs = dict(th1=1.7, sh1=-1.7, th2=.6, sh2=-2.17)
    dig_up = dict(lean=1.0, head=.35, h1=(2.65, 0.55), h2=(2.4, 0.75), **kneel_legs)
    dig_dn = dict(lean=1.14, head=.45, h1=(3.0, 1.35), h2=(2.7, 1.35), **kneel_legs)
    place = dict(lean=1.14, head=.5, h1=(2.95, 1.4), h2=(2.0, 0.9), **kneel_legs)
    water = dict(lean=.16, head=.42, h1=(1.55, -0.55), h2=(0.25, 0.4))
    wipe = dict(lean=.02, head=-.15, h1=(1.2, 0.1), h2=(0.75, -2.65))
    look = dict(lean=-.08, head=-.45, h1=(0.4, 0.5), h2=(0.2, 0.5))
    reach_rel = ((F0[0] - LAT_X) / U, (F0[1] - (GY - 3.27 * U)) / U)
    reach = dict(lean=.05, head=-.55, h1=reach_rel, h2=(0.5, -0.3), f1=(0.2, 3.2), f2=(-0.15, 3.25))
    win = dict(lean=-.14, head=-.42, h1=(0.35, -4.35), h2=(-0.2, -4.2))
    win2 = dict(lean=-.1, head=-.35, h1=(0.45, -4.38), h2=(-0.35, -4.1))
    P = {k: resolve(v) for k, v in dict(hold=hold, dig_up=dig_up, dig_dn=dig_dn, place=place, water=water,
                                        wipe=wipe, look=look, reach=reach, win=win, win2=win2).items()}
    if t < 2.55:
        return P['hold']
    if t < 2.98:
        return blend(P['hold'], P['dig_up'], eio(seg(t, 2.55, 2.98)))
    if t < 3.98:
        ph = frac((t - 2.98) / 0.3)
        k = eio(seg(ph, 0.0, 0.45)) - eio(seg(ph, 0.55, 1.0))
        return blend(P['dig_up'], P['dig_dn'], k)
    if t < 4.3:
        return blend(P['dig_up'], P['place'], eio(seg(t, 3.98, 4.2)))
    if t < W0:
        return blend(P['place'], P['water'], eio(seg(t, 4.3, W0)))
    if t < 8.0:
        ph = frac((t - W0) / WATER_P)
        k = eio(seg(ph, 0.55, 0.7)) - eio(seg(ph, 0.85, 1.0))
        q = blend(P['water'], P['wipe'], k)
        return q
    if t < 8.6:
        return blend(P['water'], P['look'], eio(seg(t, 8.0, 8.6)))
    if t < 9.3:
        return blend(P['look'], P['reach'], eio(seg(t, 8.6, 9.3)))
    if t < 9.95:
        return blend(P['reach'], P['win'], eback(seg(t, 9.3, 9.95)) * 0.97 + 0.03 * seg(t, 9.3, 9.95))
    return blend(P['win'], P['win2'], 0.5 - 0.5 * math.cos((t - 9.95) * 7))


def watering(t):
    if W0 <= t < 8.0:
        ph = frac((t - W0) / WATER_P)
        return ph < 0.55, ph
    return False, 0


# ---------------------------------------------------------------- environment
def sky(ctx, t, p, q):
    night = [hx('050507'), hx('0B0D14'), hx('171B27')]
    dusk = [hx('09070F'), hx('1A1428'), hx('3A2338')]
    rise = [hx('120E1A'), hx('4A2630'), hx('E0791F')]
    cols = [mixc(mixc(a, b, p), c, q) for a, b, c in zip(night, dusk, rise)]
    vgrad(ctx, -300, -300, 1380, HOR + 20, [(0, cols[0]), (0.6, cols[1]), (1, cols[2])])
    sa = 1 - q
    for x, y, r, ph in STARS:
        a = sa * (0.35 + 0.35 * math.sin(t * 2 + ph)) * (1 - y / 1200)
        if a > 0.02:
            ctx.arc(x, y, r, 0, 6.283)
            ctx.set_source_rgba(1, 1, 1, a)
            ctx.fill()
    # sun
    sy = lerp(1320, 1085, ss(7.3, 10.6, t))
    if q > 0:
        glow(ctx, TREE_X + 40, sy, 900, AMBER, 0.45 * q)
        glow(ctx, TREE_X + 40, sy, 380, GOLD, 0.55 * q)
        ctx.arc(TREE_X + 40, sy, 78, 0, 6.283)
        ctx.set_source_rgba(*mixc(GOLD, (1, .97, .85), .5), q)
        ctx.fill()


def ridge(ctx, pts, col, rim_a, base=HOR + 40):
    ctx.move_to(pts[0][0], base)
    for x, y in pts:
        ctx.line_to(x, y)
    ctx.line_to(pts[-1][0], base)
    ctx.close_path()
    ctx.set_source_rgb(*col)
    ctx.fill()
    # low-poly facets
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        mx = (x0 + x1) / 2
        ctx.move_to(x0, y0)
        ctx.line_to(x1, y1)
        ctx.line_to(mx + 30, base)
        ctx.close_path()
        ctx.set_source_rgba(1, 1, 1, 0.025 if y1 < y0 else 0.0)
        ctx.fill()
    if rim_a > 0:
        ctx.move_to(*pts[0])
        for p in pts[1:]:
            ctx.line_to(*p)
        ctx.set_source_rgba(*GOLD, rim_a)
        ctx.set_line_width(3)
        ctx.stroke()


def ground(ctx, t, p, q):
    vgrad(ctx, -300, HOR, 1380, 2300, [(0, mixc(hx('16151B'), hx('2A1C16'), q)), (0.25, hx('101014')), (1, hx('060607'))])
    # furrows converging to vanishing point
    ctx.set_line_width(3)
    for i in range(-9, 11):
        bx = 540 + i * 190
        ctx.move_to(540 + i * 14, HOR + 6)
        ctx.line_to(bx * 1.9 - 486, 2200)
        ctx.set_source_rgba(0.16, 0.15, 0.17, 0.55)
        ctx.stroke()
    for k in range(1, 14):
        y = HOR + 6 + (k ** 2) * 6.2
        ctx.move_to(-300, y)
        ctx.line_to(1380, y)
        ctx.set_source_rgba(0.14, 0.13, 0.15, 0.35)
        ctx.set_line_width(1.5 + k * 0.25)
        ctx.stroke()
    glow(ctx, TREE_X, GY - 20, 620, AMBER, 0.20 * q)
    # mist
    for i, (y, sp, a) in enumerate(((HOR + 10, 18, .16), (HOR + 120, -12, .10), (HOR - 40, 9, .12))):
        x = 540 + math.sin(t * 0.3 + i) * 80 + sp * t
        ctx.save()
        ctx.translate(x, y)
        ctx.scale(1, 0.09)
        g = cairo.RadialGradient(0, 0, 0, 0, 0, 900)
        col = mixc(hx('8C8FA8'), hx('F0B070'), q)
        g.add_color_stop_rgba(0, *col, a)
        g.add_color_stop_rgba(1, *col, 0)
        ctx.set_source(g)
        ctx.arc(0, 0, 900, 0, 6.283)
        ctx.fill()
        ctx.restore()


def tree_growth(t):
    return ss(4.35, 8.0, t) ** 0.9


def draw_tree(ctx, t, q):
    g = tree_growth(t)
    planted = t >= 4.15
    if planted:
        # mound
        ctx.save()
        ctx.translate(TREE_X, GY + 2)
        ctx.scale(1, 0.32)
        ctx.arc(0, 0, 62, 3.1416, 6.2832)
        ctx.set_source_rgb(*hx('231A15'))
        ctx.fill_preserve()
        ctx.set_source_rgb(*OUT)
        ctx.set_line_width(5)
        ctx.stroke()
        ctx.restore()
    if g <= 0:
        return
    trunk_h = 800 * eout(min(1, g * 1.1))
    gc = ss(0.18, 1.0, g)
    top = (TREE_X, GY - trunk_h)
    cc = (TREE_X, GY - trunk_h - 115 * gc)
    trunk_col = mixc(hx('1E1714'), hx('3A2416'), q)
    # trunk
    bw, tw = 8 + 44 * g, 4 + 14 * g
    sway = math.sin(t * 1.3) * 6 * g
    ctx.move_to(TREE_X - bw, GY)
    ctx.curve_to(TREE_X - bw * 0.7, GY - trunk_h * 0.4, TREE_X - tw - 14 * g + sway, GY - trunk_h * 0.7, top[0] - tw + sway, top[1])
    ctx.line_to(top[0] + tw + sway, top[1])
    ctx.curve_to(TREE_X + tw + 18 * g + sway, GY - trunk_h * 0.7, TREE_X + bw * 0.7, GY - trunk_h * 0.4, TREE_X + bw, GY)
    ctx.close_path()
    ctx.set_source_rgb(*trunk_col)
    ctx.fill_preserve()
    ctx.set_source_rgb(*OUT)
    ctx.set_line_width(6)
    ctx.stroke()
    if g < 0.25:
        # sprout leaves
        k = seg(g, 0.0, 0.2)
        for s in (-1, 1):
            ctx.save()
            ctx.translate(top[0] + sway, top[1] + 6)
            ctx.rotate(s * 0.7)
            ctx.scale(1, 0.45)
            ctx.arc(s * 26 * k, 0, 26 * k + 2, 0, 6.283)
            ctx.restore()
            ctx.set_source_rgb(*hx('2F5A3C'))
            ctx.fill_preserve()
            ctx.set_source_rgb(*OUT)
            ctx.set_line_width(4)
            ctx.stroke()
    if gc <= 0:
        return
    # branches
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for dx, dy, r in CLUSTERS[1:8]:
        ctx.move_to(top[0] + sway, top[1] + 60 * gc)
        ctx.line_to(cc[0] + dx * gc * 0.8 + sway, cc[1] + dy * gc * 0.8)
        ctx.set_source_rgb(*OUT)
        ctx.set_line_width(16 * gc + 4)
        ctx.stroke_preserve()
        ctx.set_source_rgb(*trunk_col)
        ctx.set_line_width(10 * gc + 2)
        ctx.stroke()
    leaf = mixc(hx('17211D'), hx('2B2E1E'), q)
    leaf_hi = mixc(hx('22302A'), hx('6B4E22'), q)
    for dx, dy, r in CLUSTERS:
        x, y, rr = cc[0] + dx * gc + sway * 1.3, cc[1] + dy * gc, r * gc
        ctx.arc(x, y, rr + 6, 0, 6.283)
        ctx.set_source_rgb(*OUT)
        ctx.fill()
    for dx, dy, r in CLUSTERS:
        x, y, rr = cc[0] + dx * gc + sway * 1.3, cc[1] + dy * gc, r * gc
        ctx.arc(x, y, rr, 0, 6.283)
        ctx.set_source_rgb(*leaf)
        ctx.fill()
        ctx.arc(x - rr * 0.18, y - rr * 0.22, rr * 0.72, 0, 6.283)
        ctx.set_source_rgb(*leaf_hi)
        ctx.fill()
    if q > 0:
        # golden rim light from the rising sun behind
        for dx, dy, r in CLUSTERS:
            x, y, rr = cc[0] + dx * gc + sway * 1.3, cc[1] + dy * gc, r * gc
            ctx.arc(x, y, rr - 2, 3.6, 5.9)
            ctx.set_source_rgba(*GOLD, 0.55 * q)
            ctx.set_line_width(5)
            ctx.stroke()


def fruit_pos(i, t, hand):
    dx, dy = FRUITS[i]
    x, y = TREE_X + dx + math.sin(t * 1.3) * 7, 620 + dy
    if i == 0 and t >= 9.3:
        return (hand[0] + 14, hand[1] - 10)
    return (x, y)


def draw_fruits(ctx, t, hand):
    for i in range(len(FRUITS)):
        t0 = 8.0 + i * 0.06
        if t < t0:
            continue
        k = eback(seg(t, t0, t0 + 0.35))
        x, y = fruit_pos(i, t, hand)
        r = 21 * k
        glow(ctx, x, y, 95 * k, AMBER, 0.55)
        ctx.arc(x, y, r + 5, 0, 6.283)
        ctx.set_source_rgb(*OUT)
        ctx.fill()
        ctx.arc(x, y, r, 0, 6.283)
        ctx.set_source_rgb(*AMBER)
        ctx.fill()
        ctx.arc(x - r * .25, y - r * .25, r * .55, 0, 6.283)
        ctx.set_source_rgb(*GOLD)
        ctx.fill()
        sparkle(ctx, x + 22, y - 24, 16 * (1 - seg(t, t0 + .1, t0 + .6)), 0.9)
    if t >= 9.3:
        x, y = fruit_pos(0, t, hand)
        sparkle(ctx, x - 30, y - 40, 22 * abs(math.sin(t * 5)), 0.9)
        glow(ctx, x, y, 230, GOLD, 0.35 * ss(9.3, 9.9, t))


def seed(ctx, x, y, a=1.0, r=13):
    glow(ctx, x, y, 75, AMBER, 0.75 * a)
    ctx.arc(x, y, r + 4, 0, 6.283)
    ctx.set_source_rgba(*OUT, a)
    ctx.fill()
    ctx.arc(x, y, r, 0, 6.283)
    ctx.set_source_rgba(*GOLD, a)
    ctx.fill()


def can(ctx, hand, ang, q):
    ctx.save()
    ctx.translate(*hand)
    ctx.rotate(ang)
    ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    col = mixc(SLATE2, hx('4A3A2E'), q * .5)
    # spout
    ctx.move_to(40, 30)
    ctx.line_to(108, -12)
    ctx.set_source_rgb(*OUT)
    ctx.set_line_width(18)
    ctx.stroke()
    ctx.move_to(40, 30)
    ctx.line_to(108, -12)
    ctx.set_source_rgb(*col)
    ctx.set_line_width(9)
    ctx.stroke()
    rrect(ctx, -38, 8, 86, 66, 12)
    ctx.set_source_rgb(*col)
    ctx.fill_preserve()
    ctx.set_source_rgb(*OUT)
    ctx.set_line_width(6)
    ctx.stroke()
    ctx.move_to(-30, 18)
    ctx.line_to(36, 18)
    ctx.set_source_rgba(1, 1, 1, .18)
    ctx.set_line_width(5)
    ctx.stroke()
    ctx.restore()
    # spout tip in world
    c, s = math.cos(ang), math.sin(ang)
    return (hand[0] + 108 * c + 12 * s, hand[1] + 108 * s - 12 * c)


def water_stream(ctx, tip, t):
    for i in range(14):
        ph = frac(t * 2.6 + i / 14)
        x = tip[0] + 40 * ph + math.sin(i * 7) * 3
        y = tip[1] + 30 * ph + 0.5 * 1700 * (ph * 0.42) ** 2 * 1.0 + ph * 120
        if y > GY:
            continue
        ctx.arc(x, y, 6 - ph * 2, 0, 6.283)
        ctx.set_source_rgba(*mixc(CYAN, WHITE, .3), 0.85)
        ctx.fill()
    glow(ctx, TREE_X, GY - 10, 60, CYAN, 0.25)


def particles(ctx, t, t0, origin, n, seed_, col, spread=260, up=520, life=0.55, size=7):
    if not (t0 <= t < t0 + life):
        return
    r = random.Random(seed_)
    dt = t - t0
    for _ in range(n):
        vx = r.uniform(-spread, spread)
        vy = -r.uniform(up * 0.5, up)
        x = origin[0] + vx * dt
        y = origin[1] + vy * dt + 0.5 * 2600 * dt * dt
        a = 1 - dt / life
        ctx.rectangle(x - size / 2, y - size / 2, size, size)
        ctx.set_source_rgba(*col, a)
        ctx.fill()


def calendar(ctx, t):
    a = ss(3.3, 3.6, t) * (1 - ss(8.7, 9.1, t))
    if a <= 0:
        return
    k = eback(seg(t, 3.3, 3.65))
    day = 1 + int(round(59 * eio(seg(t, 3.6, 8.0))))
    ctx.save()
    ctx.translate(540, 300)
    ctx.scale(k, k)
    ctx.push_group()
    rrect(ctx, -170, -100, 340, 200, 22)
    ctx.set_source_rgb(*hx('1B1D24'))
    ctx.fill_preserve()
    ctx.set_source_rgba(1, 1, 1, .5)
    ctx.set_line_width(3)
    ctx.stroke()
    rrect(ctx, -170, -100, 340, 52, 22)
    ctx.rectangle(-170, -70, 340, 22)
    ctx.set_source_rgb(*RED)
    ctx.fill()
    for x in (-90, 90):
        ctx.arc(x, -100, 11, 0, 6.283)
        ctx.set_source_rgb(*OUT)
        ctx.fill()
    flip = frac(day * 0.37)
    text(ctx, 'DAY %d' % day, 0, 25 + (2 if flip > .5 else 0), 74, tab=True, track=0.12, shadow=0.6)
    ctx.pop_group_to_source()
    ctx.paint_with_alpha(a)
    ctx.restore()


def draw(ctx, t):
    p = ss(2.5, 8.0, t)
    q = ss(7.6, 9.4, t)
    z = lerp(1.0, 1.05, eio(seg(t, 0, 8.0))) - 0.08 * eio(seg(t, 8.2, 11))
    sx, sy = shake(t, [(8.0, 7)])
    ctx.save()
    ctx.translate(540 + sx, 960 + sy)
    ctx.scale(z, z)
    ctx.translate(-540, -1010)
    sky(ctx, t, p, q)
    ridge(ctx, HILLS_FAR, mixc(hx('121420'), hx('3B2230'), q * .8), 0.35 * q)
    ridge(ctx, HILLS_NEAR, mixc(hx('0C0D13'), hx('24161A'), q * .8), 0.5 * q)
    ground(ctx, t, p, q)

    lat_style = Style(hi=mixc(BODY, hx('FFE7C2'), q * .8), sh=mixc(SHADE, hx('B49A86'), q * .6),
                      light=(lerp(-0.6, 0.75, q), -0.8))
    now_style = Style(hi=mixc(BODY, hx('D9D2C8'), q * .5), sh=SHADE, light=(lerp(-0.6, 0.75, q), -0.8))

    draw_tree(ctx, t, q)

    # NOW
    qn = now_pose(t)
    Jn = grounded(qn, NOW_X, GY, U)
    ground_shadow(ctx, Jn['hip'][0] + 30, GY, 150)
    ndim = lerp(1.0, 0.86, ss(4.5, 8.0, t))
    draw_fig(ctx, Jn, U, st=now_style, dim=ndim)
    if t < 3.18:
        h = Jn['ha1']
        seed(ctx, h[0] + 16, h[1] - 14, 1.0)
    particles(ctx, t, 3.18, (Jn['head'][0] + 50, Jn['head'][1] + 40), 9, 3, AMBER, spread=180, up=250, life=0.6, size=8)

    # LATER (+ ghost trails during fast-forward)
    ff = 4.7 <= t < 8.0
    if ff:
        for k, a in ((2, 0.12), (1, 0.24)):
            tg = t - 0.075 * k
            Jg = grounded(later_pose(tg), LAT_X, GY, U)
            draw_fig(ctx, Jg, U, st=lat_style, alpha=a)
    ql = later_pose(t)
    Jl = grounded(ql, LAT_X, GY, U)
    ground_shadow(ctx, Jl['hip'][0] + 30, GY, 150)
    pour, ph = watering(t)
    if 4.3 <= t < 8.0:
        ang = 0.55 if pour else 0.05
        ang = lerp(0.05, 0.55, eio(seg(ph, 0.0, 0.12))) if pour else lerp(0.55, 0.05, eio(seg(ph, 0.55, 0.65)))
        if t < W0:
            ang = 0.05
        tip = can(ctx, Jl['ha1'], ang, q)
        if pour and seg(ph, 0.0, 0.12) > 0.6:
            water_stream(ctx, tip, t)
    elif t >= 8.0:
        can(ctx, (LAT_X + 150, GY - 82), 0.0, q)
    draw_fig(ctx, Jl, U, st=lat_style)
    if t < 4.15:
        h = Jl['ha1']
        seed(ctx, h[0] + 16, h[1] - 14 if t < 2.6 else h[1], 1.0)
    for i, th in enumerate(DIG_HITS):
        particles(ctx, t, th, (TREE_X - 10, GY - 6), 10, 20 + i, hx('3A2A20'), spread=240, up=650, life=0.5, size=11)
    # sweat drops while working
    if ff:
        ph2 = frac((t - W0) / WATER_P)
        if 0.72 < ph2 < 0.98:
            d = (ph2 - 0.72) / 0.26
            hd = Jl['head']
            ctx.arc(hd[0] - 40 - 80 * d, hd[1] - 40 + 300 * d * d - 60 * d, 8, 0, 6.283)
            ctx.set_source_rgba(*mixc(CYAN, WHITE, .5), 1 - d)
            ctx.fill()

    draw_fruits(ctx, t, Jl['ha1'])
    if 8.0 <= t < 8.7:
        glow(ctx, TREE_X, 620, 600 * eout(seg(t, 8.0, 8.5)), GOLD, 0.35 * (1 - seg(t, 8.2, 8.7)))
    ctx.restore()

    # -------- screen-space text
    ly = 700 - 110 * eio(seg(t, 9.1, 9.55))
    label(ctx, 'NOW', NOW_X + 25, ly, t, 0.15)
    label(ctx, 'LATER', LAT_X + 5, ly, t, 0.3)
    calendar(ctx, t)
    hd = Jn['head']
    bx = (hd[0] - 540) * z + 540 + 95
    by = (hd[1] - 1010) * z + 960 - 165
    bubble(ctx, 'HUNGRY.', bx, by, t, 5.3, 8.4, tail=((hd[0] - 540) * z + 540 + 20, (hd[1] - 1010) * z + 960 - 75))
