"""THE CLIFF — FEAR vs COURAGE vs CONFIDENCE, 3-panel vertical split-screen, 12 s, 9:16.
Each panel: a cliff over the sea at night. Who jumps?"""
import math
import random
import cairo
from rig import *
from fcc_common import *

GAP = 15
PH = (H - 2 * GAP) // 3          # 630
U = 54.0
EDGE = 600.0                      # cliff edge x (world)
WY = 760.0                        # sea level below the cliff top (world)
REST_CY = -170.0                  # world y at panel centre while on the cliff
HORZ = 250.0                      # horizon (panel coords)
HIP_STAND = None

_r = random.Random(12)
STARS = [(_r.uniform(0, 1080), _r.uniform(0, HORZ - 20), _r.uniform(0.7, 1.9)) for _ in range(45)]
FACE = [(EDGE, 0), (EDGE + 18, 90), (EDGE - 14, 230), (EDGE + 34, 380), (EDGE + 6, 560), (EDGE + 52, WY + 60),
        (EDGE + 60, 2600)]


def _hip_stand():
    return grounded(STAND, 0, 0, U)['hip'][1]


HIP_STAND = _hip_stand()


# ---------------------------------------------------------------- motion helpers
def flight(t, t0, t1, x0, x1, arc, y_end):
    k = seg(t, t0, t1)
    kk = k ** 1.25
    return lerp(x0, x1, k), lerp(HIP_STAND, y_end, kk) - arc * 4 * k * (1 - k)


def tread_y():
    return WY + 1.75 * U


# CONFIDENCE: walks straight to the edge and dives head first
C_T0, C_T1 = 3.25, 4.25


def conf_state(t):
    """returns (J, submerged?)"""
    if t < 2.5:
        return grounded(blend(STAND, HIPS, ss(0.5, 1.2, t)), 330, 0, U)
    if t < 2.95:
        x = lerp(330, 545, seg(t, 2.5, 2.95))
        q = blend(HIPS, walker(x, 200, careful=0.1), ss(2.5, 2.65, t))
        return grounded(blend(q, STAND, ss(2.85, 2.95, t)), x, 0, U)
    if t < C_T0:
        return grounded(blend(STAND, DIVE_PREP, ss(2.95, 3.2, t)), 545, 0, U)
    if t < C_T1:
        x, y = flight(t, C_T0, C_T1, 545, 820, 150, WY + 4.5 * U)
        q = dict(blend(DIVE_PREP, DIVE, ss(C_T0, C_T0 + 0.15, t)))
        q['rot'] = lerp(0.0, 2.75, eio(seg(t, C_T0, C_T1 - 0.1)))
        return joints(q, (x, y), U)
    # underwater, then surfaces and treads water
    k = ss(4.75, 5.35, t)
    y = lerp(WY + 4.5 * U, tread_y(), k) + math.sin(t * 3) * 5 * k
    q = blend(blend(DIVE, tread(t), 0.5), tread(t), k)
    q = dict(q)
    q['rot'] = lerp(2.75, 0.0, ss(4.3, 4.9, t))
    q = blend(q, resolve(dict(lean=-0.1, head=-0.35, h1=(0.75, -4.1), h2=(-0.75, -3.95), th1=0.3, sh1=-0.5,
                              th2=0.0, sh2=-0.3)), ss(8.5, 8.9, t))
    y -= 0.45 * U * ss(8.5, 8.9, t)
    return joints(q, (lerp(820, 860, k), y), U)


# COURAGE: hesitates, backs up, runs and jumps feet first
K_T0, K_T1 = 5.0, 5.9


def cour_state(t):
    if t < 2.5:
        return grounded(tremble(STAND, t, 0.5), 330, 0, U)
    if t < 3.2:
        x = lerp(330, 530, eio(seg(t, 2.5, 3.2)))
        return grounded(blend(walker(x, 170, careful=0.8), LOOK_DOWN, ss(3.0, 3.2, t)), x, 0, U)
    if t < 4.0:
        return grounded(tremble(LOOK_DOWN, t, 1.2), 530, 0, U)
    if t < 4.5:
        x = lerp(530, 300, eio(seg(t, 4.0, 4.5)))
        return grounded(blend(LEAN_BACK, walker(-x, 170, careful=0.6), 0.5), x, 0, U)
    if t < K_T0:
        x = lerp(300, 570, ein(seg(t, 4.5, K_T0)) * 0.6 + seg(t, 4.5, K_T0) * 0.4)
        return grounded(walker(x, 300, run=1.0), x, 0, U)
    if t < K_T1:
        x, y = flight(t, K_T0, K_T1, 570, 790, 110, WY + 3.5 * U)
        q = flail(t, 1.0)
        return joints(q, (x, y), U)
    k = ss(6.7, 7.3, t)
    y = lerp(WY + 3.5 * U, tread_y(), k) + math.sin(t * 3 + 1) * 5 * k
    q = blend(flail(t, 0.3), tread(t), ss(5.9, 6.6, t))
    q = blend(q, resolve(dict(lean=-0.1, head=-0.35, h1=(0.75, -4.1), h2=(-0.75, -3.95), th1=0.3, sh1=-0.5,
                              th2=0.0, sh2=-0.3)), ss(8.5, 8.9, t))
    y -= 0.45 * U * ss(8.5, 8.9, t)
    return joints(q, (lerp(790, 830, k), y), U)


# FEAR: goes to the edge, looks down, backs away and sits
def fear_state(t):
    if t < 2.5:
        return grounded(tremble(STAND, t, 0.5), 330, 0, U)
    if t < 3.5:
        x = lerp(330, 515, eio(seg(t, 2.5, 3.5)))
        return grounded(blend(walker(x, 150, careful=1.0), LOOK_DOWN, ss(3.3, 3.5, t)), x, 0, U)
    if t < 4.7:
        return grounded(tremble(LOOK_DOWN, t, 1.4 + ss(3.8, 4.4, t)), 515, 0, U)
    if t < 5.4:
        x = lerp(515, 250, eio(seg(t, 4.7, 5.4)))
        return grounded(tremble(blend(LEAN_BACK, walker(-x, 150, careful=1.0), 0.5), t, 1.5), x, 0, U)
    q = blend(LEAN_BACK, HUG, ss(5.4, 6.0, t))
    q = blend(q, HUG_LOW, ss(8.6, 9.6, t))
    return grounded(tremble(q, t, 0.6), 250, 0, U)


def splash_time(fn, t0, t1):
    t = t0
    while t < t1:
        J = fn(t)
        if max(v[1] for v in J.values()) >= WY:
            return t
        t += 1 / 120
    return t1


C_SPLASH = splash_time(conf_state, C_T0, C_T1)
K_SPLASH = splash_time(cour_state, K_T0, K_T1)


# ---------------------------------------------------------------- camera (per panel)
def camera(who, t):
    if who == 'fear':
        return 540.0, REST_CY
    if who == 'conf':
        k = eio(seg(t, C_T0 + 0.1, C_SPLASH + 0.25))
    else:
        k = eio(seg(t, K_T0 + 0.1, K_SPLASH + 0.25))
    cx = lerp(540, 690, k)
    cy = lerp(REST_CY, WY - 95, k)
    return cx, cy


# ---------------------------------------------------------------- drawing
def backdrop(ctx, t, dawn, cy):
    hz = HORZ - (cy - REST_CY) * 0.08
    vgrad(ctx, 0, -10, 0, hz, [(0, hx('07070B')), (0.7, mixc(hx('10121C'), hx('3A2418'), dawn)),
                                (1, mixc(hx('1A1C28'), hx('B4602A'), dawn))])
    for x, y, r in STARS:
        ctx.arc(x, y - (cy - REST_CY) * 0.05, r, 0, 6.283)
        ctx.set_source_rgba(1, 1, 1, (0.3 + 0.25 * math.sin(t * 2 + x)) * (1 - dawn))
        ctx.fill()
    # sunrise on the horizon (reward)
    if dawn > 0:
        glow(ctx, 940, hz, 520, AMBER, 0.55 * dawn)
        ctx.arc(940, hz + 40 - 30 * dawn, 62, 0, 6.283)
        ctx.set_source_rgba(*GOLD, dawn)
        ctx.fill()
    if dawn < 1:
        glow(ctx, 975, 62, 150, hx('BFD8F0'), 0.14 * (1 - dawn))
        ctx.arc(975, 62, 20, 0, 6.283)
        ctx.set_source_rgba(*hx('E6EEF6'), 1 - dawn)
        ctx.fill()
    vgrad(ctx, 0, hz, 0, PH + 10, [(0, mixc(hx('22344A'), hx('7A4A2A'), dawn)), (0.5, mixc(hx('111C2A'), hx('3A2A22'), dawn)),
                                    (1, hx('070B12'))])
    ctx.move_to(0, hz)
    ctx.line_to(1080, hz)
    ctx.set_source_rgba(*mixc(hx('BFD8F0'), GOLD, dawn), 0.35)
    ctx.set_line_width(2)
    ctx.stroke()
    # glints on the far sea
    r = random.Random(21)
    for i in range(40):
        x = r.uniform(620, 1080)
        y = hz + 6 + r.uniform(0, 1) ** 2 * (PH - hz)
        w = r.uniform(10, 34) * (1 + (y - hz) / 300)
        a = 0.22 * (0.5 + 0.5 * math.sin(t * 3 + i * 1.7))
        ctx.rectangle(x - w / 2, y, w, 2)
        ctx.set_source_rgba(*mixc(hx('BFD8F0'), GOLD, dawn), a)
        ctx.fill()


def cliff(ctx, dawn):
    ctx.move_to(-800, 0)
    for p in FACE:
        ctx.line_to(*p)
    ctx.line_to(-800, 2600)
    ctx.close_path()
    g = cairo.LinearGradient(0, 0, 0, WY + 200)
    g.add_color_stop_rgb(0, *mixc(hx('1C1D24'), hx('2C2220'), dawn))
    g.add_color_stop_rgb(1, hx('0B0B0F')[0], hx('0B0B0F')[1], hx('0B0B0F')[2])
    ctx.set_source(g)
    ctx.fill()
    # rim light on the cliff top and face
    ctx.move_to(-800, 0)
    ctx.line_to(EDGE, 0)
    ctx.set_source_rgb(*mixc(hx('5C6270'), hx('C08A5A'), dawn))
    ctx.set_line_width(6)
    ctx.stroke()
    ctx.move_to(*FACE[0])
    for p in FACE[1:5]:
        ctx.line_to(*p)
    ctx.set_source_rgba(1, 1, 1, 0.08)
    ctx.set_line_width(4)
    ctx.stroke()
    # rock cracks
    r = random.Random(3)
    ctx.set_line_width(2.5)
    for _ in range(14):
        x, y = r.uniform(-300, EDGE - 40), r.uniform(60, WY)
        ctx.move_to(x, y)
        ctx.line_to(x + r.uniform(-40, 40), y + r.uniform(30, 90))
        ctx.set_source_rgba(0, 0, 0, 0.45)
        ctx.stroke()


def sea(ctx, t, dawn, front=False):
    def surf():
        ctx.move_to(EDGE - 40, WY)
        for i in range(0, 1700, 20):
            x = EDGE - 40 + i
            ctx.line_to(x, WY + 5 * math.sin(x * 0.02 + t * 2.2) + 3 * math.sin(x * 0.051 - t * 3))
        ctx.line_to(EDGE + 1700, WY + 1400)
        ctx.line_to(EDGE - 40, WY + 1400)
        ctx.close_path()
    surf()
    if not front:
        g = cairo.LinearGradient(0, WY, 0, WY + 500)
        g.add_color_stop_rgb(0, *mixc(hx('16314A'), hx('3A4A5A'), dawn))
        g.add_color_stop_rgb(1, *hx('050A12'))
        ctx.set_source(g)
        ctx.fill()
    else:
        g = cairo.LinearGradient(0, WY, 0, WY + 260)
        g.add_color_stop_rgba(0, *mixc(hx('1C4766'), hx('4A5A6A'), dawn), 0.72)
        g.add_color_stop_rgba(1, *hx('061220'), 0.96)
        ctx.set_source(g)
        ctx.fill()
        ctx.move_to(EDGE - 40, WY)
        for i in range(0, 1700, 20):
            x = EDGE - 40 + i
            ctx.line_to(x, WY + 5 * math.sin(x * 0.02 + t * 2.2) + 3 * math.sin(x * 0.051 - t * 3))
        ctx.set_source_rgba(*mixc(hx('BFE6FF'), GOLD, dawn), 0.75)
        ctx.set_line_width(4)
        ctx.stroke()


def splash(ctx, t, t0, x, big):
    dt = t - t0
    if not 0 <= dt < 1.2:
        return
    r = random.Random(8 if big else 5)
    a = 1 - dt / 1.2
    n = 46 if big else 16
    for _ in range(n):
        vx = r.uniform(-280, 280) * (1.0 if big else 0.5)
        vy = -r.uniform(350, 900) * (1.0 if big else 0.55)
        px, py = x + vx * dt, WY + vy * dt + 0.5 * 2400 * dt * dt
        if py > WY + 5:
            continue
        ctx.arc(px, py, r.uniform(4, 9), 0, 6.283)
        ctx.set_source_rgba(*mixc(CYAN, WHITE, .65), a)
        ctx.fill()
    # ring
    ctx.save()
    ctx.translate(x, WY + 4)
    ctx.scale(1, 0.18)
    ctx.arc(0, 0, (60 + 380 * dt) * (1.0 if big else 0.6), 0, 6.283)
    ctx.restore()
    ctx.set_source_rgba(1, 1, 1, 0.5 * a)
    ctx.set_line_width(4)
    ctx.stroke()


STATES = {'fear': fear_state, 'cour': cour_state, 'conf': conf_state}


def panel(ctx, t, who, oy):
    dawn = ss(8.4, 9.8, t)
    cx, cy = camera(who, t)
    J = STATES[who](t)
    ctx.save()
    ctx.translate(0, oy)
    ctx.rectangle(0, 0, W, PH)
    ctx.clip()
    backdrop(ctx, t, 0.0 if who == 'fear' else dawn, cy)
    ctx.save()
    ctx.translate(540 - cx, PH / 2 - cy)
    dd = 0.0 if who == 'fear' else dawn
    sea(ctx, t, dd)
    cliff(ctx, dd)
    st = fig_style(0.0 if who == 'fear' else dawn, light=(0.45, -0.9) if dawn > 0.4 else (0.3, -0.95))
    if max(v[1] for v in J.values()) < 2:
        ground_shadow(ctx, J['hip'][0] + 10, 2, 80)
    if who == 'conf' and C_T0 < t < C_SPLASH:
        draw_fig(ctx, conf_state(t - 0.05), U, st=st, alpha=0.18)
    if who == 'cour' and 4.55 < t < K_SPLASH:
        draw_fig(ctx, cour_state(t - 0.05), U, st=st, alpha=0.18)
    dim = lerp(1, 0.75, ss(5.0, 6.5, t)) if who == 'fear' else 1.0
    draw_fig(ctx, J, U, st=st, dim=dim)
    sea(ctx, t, dd, front=True)
    if who == 'conf':
        splash(ctx, t, C_SPLASH, 860, False)
    if who == 'cour':
        splash(ctx, t, K_SPLASH, 800, True)
    if dawn > 0 and who != 'fear':
        k = seg(t, 8.5, 9.4)
        if k < 1:
            sparkle(ctx, J['head'][0] - 120, J['head'][1] - 90, 34 * (1 - k), 0.9)
            sparkle(ctx, J['head'][0] + 130, J['head'][1] - 40, 26 * (1 - k), 0.9)
    ctx.restore()
    ctx.restore()
    hd = (J['head'][0] - cx + 540, J['head'][1] - cy + PH / 2 + oy)
    top = min(hd[1] - HEADR * U, J['ha1'][1] - cy + PH / 2 + oy - LIMB * U, J['ha2'][1] - cy + PH / 2 + oy - LIMB * U)
    return hd, top - 30


def draw(ctx, t):
    ctx.set_source_rgb(*OBS)
    ctx.paint()
    sh = shake(t, [(K_SPLASH, 9)])
    ctx.save()
    ctx.translate(*sh)
    pf = panel(ctx, t, 'fear', 0)
    pc = panel(ctx, t, 'cour', PH + GAP)
    pn = panel(ctx, t, 'conf', 2 * (PH + GAP))
    ctx.restore()
    for y in (PH, 2 * PH + GAP):
        ctx.rectangle(0, y, W, GAP)
        ctx.set_source_rgb(*OBS)
        ctx.fill()
    size = 40
    for name, (hd, top), oy in (('FEAR', pf, 0), ('COURAGE', pc, PH + GAP), ('CONFIDENCE', pn, 2 * (PH + GAP))):
        y = clamp(top, oy + 42, oy + PH - 30)
        a = 1.0 if name != 'FEAR' else lerp(1, 0.6, ss(5.5, 6.5, t))
        if name == 'FEAR' and t > 9.6:
            a *= 1 - ss(9.6, 9.9, t)
        text(ctx, name, clamp(hd[0], 170, 910), y, size, a=a, track=0.08)
    hf, tf = pf
    bubble(ctx, 'NOT TODAY.', clamp(hf[0] + 210, 200, 880), tf - 40, t, 4.75, 6.3, size=30, tail=(hf[0] + 60, tf - 10))
    hc, tc = pc
    for i, (s, a0) in enumerate((('3...', 3.35), ('2...', 3.75), ('1...', 4.15))):
        bubble(ctx, s, clamp(hc[0] + 190, 200, 880), tc - 30, t, a0, a0 + 0.3, size=30, tail=(hc[0] + 60, tc - 5))
    bubble(ctx, 'NOW!', clamp(hc[0] + 170, 200, 880), tc - 30, t, 4.6, 5.25, size=30, tail=(hc[0] + 60, tc - 5))
    text(ctx, 'WHO JUMPS?', 700, 200, 62, a=ss(0.15, 0.5, t) * (1 - ss(2.3, 2.6, t)), track=0.1)
    hk = ss(9.9, 10.25, t)
    if hk > 0:
        text(ctx, 'CONFIDENCE IS', 540, 150 + (1 - eout(seg(t, 9.9, 10.3))) * 30, 64, a=hk, track=0.12)
        text(ctx, 'COURAGE, REPEATED.', 540, 235 + (1 - eout(seg(t, 10.0, 10.4))) * 30, 64,
             a=ss(10.0, 10.35, t), track=0.12, rgb=mixc(WHITE, GOLD, .45))
