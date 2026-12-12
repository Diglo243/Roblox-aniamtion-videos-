"""WHO MAKES THE JUMP? — FEAR vs COURAGE vs CONFIDENCE, MindPulse style (MindFrame look).
One continuous 36 s story, 3 stacked strips. Courage, repeated, becomes Confidence."""
import math
import random
import cairo
from rig import *
from mf import *
from fcc_common import STAND, LOOK_DOWN, LEAN_BACK, HIPS, HUG, HUG_LOW, WIN, flail, tremble, walker

TOP, SH, SG = 262, 500, 16          # strips: y of first strip, height, gap
GY = 418                             # ground line inside a strip
EL, ER = 400, 700                    # gap between the two platforms
U = 42.0
X_START, X_TAKE, X_LAND = 120.0, 372.0, 800.0
CARD1, CARD2 = 10.4, 18.4            # '30 DAYS LATER', '100 DAYS LATER'
DAY30, DAY100 = CARD1 + 1.2, CARD2 + 1.0
LAND = 21.7                          # successful jump lands on the music drop
TAKE = 21.05
MORPH = 22.0
FALL_DUR = 0.42                      # time to apex*2 of a jump arc (k = 0..1)

HIP_G = None
CROUCH = resolve(dict(lean=0.45, head=0.2, th1=1.35, sh1=-2.2, th2=0.75, sh2=-1.8, ua1=0.9, fa1=0.6, ua2=0.5, fa2=0.6))
TUCK = resolve(dict(lean=0.3, head=-0.2, ua1=2.4, fa1=0.3, ua2=2.1, fa2=0.3, th1=1.5, sh1=-1.9, th2=0.9, sh2=-1.6))
REACH = resolve(dict(lean=0.35, head=-0.3, h1=(2.2, -3.4), h2=(2.0, -3.2), th1=0.3, sh1=-0.6, th2=-0.3, sh2=-0.4))


def _hip_g():
    return grounded(STAND, 0, GY, U)['hip'][1]


HIP_G = _hip_g()


# ---------------------------------------------------------------- motion building blocks
def stand_at(q, x):
    return grounded(q, x, GY, U)


def run_to(t, t0, t1, x0, x1):
    x = lerp(x0, x1, seg(t, t0, t1))
    return grounded(walker(x, 260, run=1.0), x, GY, U), x


def walk_to(t, t0, t1, x0, x1, careful=0.0):
    x = lerp(x0, x1, eio(seg(t, t0, t1)))
    return grounded(walker(x, 170, careful=careful), x, GY, U), x


def jump_ok(t, t0, dur=0.65, x0=X_TAKE, x1=X_LAND):
    """successful jump: flight then landing crouch then standing"""
    k = (t - t0) / dur
    if k < 1:
        x = lerp(x0, x1, k)
        y = HIP_G - 45 * 4 * k * (1 - k)
        q = blend(TUCK, STAND, ss(0.75, 1.0, k))
        return joints(q, (x, y), U)
    q = blend(CROUCH, STAND, ss(0.25, 0.6, t - t0 - dur))
    return grounded(q, x1, GY, U)


def jump_fail(t, t0, reach):
    """jump that falls short: x stops near `reach`, then the body drops into the abyss"""
    k = (t - t0) / FALL_DUR
    x = X_TAKE + (reach - X_TAKE) * min(k, 1.0) + 25 * max(0.0, k - 1)
    y = HIP_G - 55 * 4 * k * (1 - k)
    q = blend(TUCK, REACH, ss(0.4, 0.9, k))
    q = blend(q, flail(t, 1.0), ss(1.0, 1.3, k))
    return joints(q, (x, y), U)


def fail_attempt(t, t0, reach, walk_in=True):
    """walk in from the left, run up, jump and fall. Returns J or None (off-screen)."""
    a, b, c = t0, t0 + 0.45, t0 + 0.95
    if t < a:
        return None
    if t < b:
        if not walk_in:
            return stand_at(STAND, X_START)
        J, _ = walk_to(t, a, b, -90, X_START)
        return J
    if t < c:
        J, _ = run_to(t, b, c, X_START, X_TAKE)
        return J
    if t < c + FALL_DUR * 2.3:
        return jump_fail(t, c, reach)
    return None


# ---------------------------------------------------------------- the three characters
COUR_FAILS = [(3.55, 560, False), (6.9, 595, True), (DAY30 + 0.1, 620, True), (DAY30 + 1.75, 650, True),
              (DAY30 + 3.4, 680, True)]
COUR_JUMP_T = [a + 0.95 for a, _, _ in COUR_FAILS]


# ---------------------------------------------------------------- after the landing: both keep running and jumping
P = 900.0                            # one platform + one gap, repeated
V = 640.0                            # running speed (px/s)
RUN0 = {'cour': 23.25, 'conf': 22.95}
CAM_X = 360.0


def run_dist(t, t0):
    tau = max(0.0, t - t0)
    acc = 0.45
    return V * tau * tau / (2 * acc) if tau < acc else V * (tau - acc / 2)


def run_xw(who, t):
    return X_LAND + run_dist(t, RUN0[who])


def scroll(who, t):
    if who == 'fear':
        return 0.0
    return max(0.0, run_xw(who, t) - CAM_X - (X_LAND - CAM_X) * (1 - ss(RUN0[who], RUN0[who] + 1.0, t)))


def gaps_jumped(who, t):
    if t < RUN0[who]:
        return 0
    xw = run_xw(who, t)
    return sum(1 for n in range(1, 30) if xw > EL + n * P - 30)


def runner(who, t):
    xw = run_xw(who, t)
    q = walker(xw, 260, run=1.0)
    if t < RUN0[who] + 0.3:
        q = blend(STAND, q, ss(RUN0[who], RUN0[who] + 0.3, t))
    for n in range(1, 30):
        a, b = EL + n * P - 30, ER + n * P + 110
        if a <= xw <= b:
            k = (xw - a) / (b - a)
            qj = blend(TUCK, STAND, ss(0.7, 1.0, k))
            return joints(qj, (xw, HIP_G - 60 * 4 * k * (1 - k)), U)
        if b < xw < b + 60:
            q = blend(CROUCH, q, (xw - b) / 60)
    return grounded(q, xw, GY, U)


def courage(t):
    """returns (J or None, aura colour, glow)"""
    aura = mixc(AMBER, WHITE, ss(MORPH, MORPH + 0.6, t))
    if t < 3.55:
        if t < 1.0:
            return stand_at(tremble(STAND, t, 0.4), 300), aura
        if t < 2.6:
            return stand_at(tremble(LOOK_DOWN, t, 1.6), 300), aura
        J, _ = walk_to(t, 2.6, 3.35, 300, X_START, careful=0.6)
        return J, aura
    if t < CARD1:
        for a, reach, wi in COUR_FAILS[:2]:
            J = fail_attempt(t, a, reach, walk_in=wi if a > 4 else False)
            if J is not None and (t < a + 2.0):
                return J, aura
        if t > 9.1:
            J, _ = walk_to(t, 9.1, 9.9, -90, X_START)
            return J, aura
        return None, aura
    if t < CARD2:
        for a, reach, wi in COUR_FAILS[2:]:
            J = fail_attempt(t, a, reach)
            if J is not None and t < a + 1.65:
                return J, aura
        if t > DAY30 + 5.2:
            J, _ = walk_to(t, DAY30 + 5.2, DAY30 + 6.0, -90, X_START)
            if t > DAY30 + 6.0:
                J = stand_at(tremble(STAND, t, 0.3), X_START)
            return J, aura
        return None, aura
    # DAY 100
    if t < TAKE - 0.6:
        return stand_at(blend(STAND, resolve(dict(lean=0.25, head=-0.1, ua1=-0.5, fa1=1.2, ua2=0.6, fa2=1.0,
                                                    th1=0.35, sh1=-0.7, th2=-0.2, sh2=-0.3)),
                              ss(TAKE - 1.2, TAKE - 0.7, t)), X_START), aura
    if t < TAKE:
        J, _ = run_to(t, TAKE - 0.6, TAKE, X_START, X_TAKE)
        return J, aura
    J = jump_ok(t, TAKE, LAND - TAKE)
    if t > LAND + 0.55:
        q = blend(STAND, WIN, ss(LAND + 0.55, LAND + 0.9, t))
        J = grounded(q, X_LAND, GY, U)
    if t > RUN0['cour']:
        J = runner('cour', t)
    return J, aura


def confidence(t):
    def day(t0):
        if t < t0:
            return stand_at(HIPS, 300)
        if t < t0 + 0.4:
            J, _ = walk_to(t, t0, t0 + 0.4, 300, 200)
            return J
        if t < t0 + 0.95:
            J, _ = run_to(t, t0 + 0.4, t0 + 0.95, 200, X_TAKE)
            return J
        J = jump_ok(t, t0 + 0.95)
        if t > t0 + 2.2:
            J = grounded(blend(STAND, HIPS, ss(t0 + 2.2, t0 + 2.6, t)), X_LAND, GY, U)
        return J
    if t < CARD1:
        return day(1.7)
    if t < CARD2:
        return day(DAY30 + 0.6)
    J = day(DAY100 + 0.2)
    if t > LAND + 0.4:
        J = grounded(blend(HIPS, resolve(dict(lean=-0.05, head=-0.25, h1=(0.85, -3.9), h2=(0.3, 0.05))),
                           ss(LAND + 0.4, LAND + 0.8, t)), X_LAND, GY, U)
    if t > RUN0['conf']:
        J = runner('conf', t)
    return J


def fear(t):
    if t < CARD1:
        if t < 0.8:
            return stand_at(tremble(STAND, t, 0.5), 260)
        if t < 1.5:
            J, _ = walk_to(t, 0.8, 1.5, 260, 330, careful=1.0)
            return J
        if t < 3.4:
            return stand_at(tremble(LOOK_DOWN, t, 1.4 + ss(2.0, 3.0, t)), 330)
        if t < 4.1:
            x = lerp(330, 170, eio(seg(t, 3.4, 4.1)))
            return stand_at(tremble(blend(LEAN_BACK, walker(-x, 150, careful=1.0), 0.5), t, 1.5), x)
        return stand_at(tremble(blend(LEAN_BACK, HUG, ss(4.1, 4.7, t)), t, 0.8), 170)
    q = blend(HUG, HUG_LOW, ss(DAY100, DAY100 + 1.0, t))
    return stand_at(tremble(q, t, 0.6), 170)


# rocks of negative thoughts that fall on FEAR and pile up
ROCKS = [(DAY30 + 0.4, 235, 363, "NOT YOU", 60), (DAY30 + 1.5, 95, 378, "TOO RISKY", 66),
         (DAY30 + 2.7, 300, 293, "YOU'LL FALL", 70), (DAY30 + 3.9, 160, 288, "STAY", 52),
         (DAY30 + 5.0, 40, 333, "WHY TRY", 58), (DAY100 + 0.6, 245, 223, "TOO LATE", 62),
         (DAY100 + 3.6, 120, 208, "NEVER", 58), (DAY100 + 5.4, 345, 373, "WAIT", 46)]
_rr = random.Random(17)
for _i, _w in enumerate(("NOT ME", "THEY'RE LUCKY", "TOO HARD", "LATER", "I'M NOT READY", "NO", "WHAT IF", "STOP")):
    ROCKS.append((24.4 + _i * 1.35, _rr.uniform(40, 380), _rr.uniform(150, 260), _w, _rr.uniform(46, 64)))


def rocks(ctx, t):
    for t0, x, y, word, r in ROCKS:
        if t < t0:
            continue
        k = seg(t, t0, t0 + 0.35)
        yy = lerp(-120, y, k * k)
        if k >= 1:
            yy = y - 14 * abs(math.sin((t - t0 - 0.35) * 18)) * math.exp(-(t - t0 - 0.35) * 8)
        ctx.save()
        ctx.translate(x, yy)
        ctx.scale(1, 0.82)
        g = cairo.RadialGradient(-r * 0.3, -r * 0.4, r * 0.1, 0, 0, r)
        g.add_color_stop_rgb(0, *hx('6A6A70'))
        g.add_color_stop_rgb(1, *hx('2A2A2E'))
        ctx.arc(0, 0, r, 0, 6.2832)
        ctx.set_source(g)
        ctx.fill_preserve()
        ctx.set_source_rgba(0, 0, 0, 0.7)
        ctx.set_line_width(3)
        ctx.stroke()
        ctx.restore()
        otext(ctx, [(word, RED)], x, yy, r * 0.36, track=0.04, shadow=False, glow_col=RED)


# ---------------------------------------------------------------- set
THOUGHTS = ["YOU'LL FALL", "TOO FAR", "WHAT IF", "NOT YOU", "GIVE UP"]


def strip_bg(ctx, t, who, morph=0.0, sc=0.0):
    vgrad(ctx, 0, 0, W, SH, [(0, hx('0A0909')), (1, hx('120E0C'))])
    bokeh(ctx, t, seed={'fear': 2, 'cour': 5, 'conf': 9}[who], n=14, region=(0, 0, W, SH), a=0.07)
    glow(ctx, 960 - sc, GY - 110, 320, GOLD, 0.16 + 0.25 * morph)
    # ground, then the gaps cut into it (one every P px once the runners leave)
    ctx.rectangle(-20, GY, W + 40, SH - GY + 10)
    g = cairo.LinearGradient(0, GY, 0, SH)
    g.add_color_stop_rgb(0, *hx('1E1B19'))
    g.add_color_stop_rgb(1, *hx('0B0A09'))
    ctx.set_source(g)
    ctx.fill()
    ctx.rectangle(-20, GY - 2, W + 40, 4)
    ctx.set_source_rgba(1, 1, 1, 0.22)
    ctx.fill()
    n_max = 0 if who == 'fear' else 30
    for n in range(0, n_max + 1):
        x0 = EL + n * P - sc
        if x0 > W + 20:
            break
        if x0 + (ER - EL) < -20:
            continue
        ctx.rectangle(x0, GY - 3, ER - EL, SH - GY + 13)
        g = cairo.LinearGradient(0, GY, 0, SH)
        g.add_color_stop_rgb(0, *hx('0D0B0B'))
        g.add_color_stop_rgb(1, *mixc(hx('0D0B0B'), RED, 0.22 if who != 'conf' else 0.1))
        ctx.set_source(g)
        ctx.fill()
    # door of light on the first far side
    ctx.rectangle(925 - sc, GY - 170, 82, 170)
    ctx.set_source_rgba(*GOLD, 0.55 + 0.45 * morph)
    ctx.fill()
    glow(ctx, 966 - sc, GY - 85, 150, GOLD, 0.35)
    # negative thoughts rising from the first abyss
    if who != 'conf':
        r = random.Random(7 if who == 'fear' else 3)
        for i in range(5):
            ph = i * 0.8 + r.uniform(0, 0.3)
            k = ((t + ph) % 4.0) / 4.0
            x = EL + 70 + (i * 2 % 5) * 40 - sc
            y = lerp(SH + 10, GY - 60, k)
            a = math.sin(math.pi * k) * 0.55
            otext(ctx, [(THOUGHTS[i], RED)], x, y, 22, a=a, track=0.08, shadow=False)
    # speed lines while running
    if sc > 0:
        r = random.Random(11 if who == 'cour' else 13)
        for _ in range(10):
            y = r.uniform(60, GY - 20)
            x = (r.uniform(0, 1400) - sc * 1.6) % 1400 - 160
            ctx.rectangle(x, y, r.uniform(60, 160), 2)
            ctx.set_source_rgba(1, 1, 1, 0.08)
            ctx.fill()


def frame_box(ctx):
    rrect(ctx, 6, 3, W - 12, SH - 6, 14)
    ctx.set_source_rgba(1, 1, 1, 0.09)
    ctx.set_line_width(2)
    ctx.stroke()


def count(who, t):
    if who == 'fear':
        return 0
    if who == 'conf':
        if t < CARD1:
            return 1000 + (t > 1.7 + 1.0)
        if t < CARD2:
            return 1030 + (t > DAY30 + 1.6)
        return 1100 + (t > DAY100 + 1.2) + gaps_jumped('conf', t)
    # courage
    if t < CARD1:
        return sum(1 for jt in COUR_JUMP_T[:2] if t > jt)
    if t < CARD2:
        return int(round(lerp(3, 30, seg(t, DAY30, DAY30 + 5.0))))
    return 99 + (t > TAKE) + gaps_jumped('cour', t)


def draw(ctx, t):
    ctx.set_source_rgb(0.02, 0.02, 0.025)
    ctx.paint()
    morph = ss(MORPH, MORPH + 0.6, t)
    sh = shake(t, [(LAND, 16), (COUR_JUMP_T[0] + 0.6, 5)])
    ctx.save()
    ctx.translate(*sh)
    tops = {}
    heads = {}
    for i, who in enumerate(('fear', 'cour', 'conf')):
        y0 = TOP + i * (SH + SG)
        tops[who] = y0
        ctx.save()
        ctx.translate(0, y0)
        rrect(ctx, 6, 3, W - 12, SH - 6, 14)
        ctx.clip()
        sc = scroll(who, t)
        strip_bg(ctx, t, who, morph if who == 'cour' else 0.0, sc)
        ctx.translate(-sc, 0)
        if who == 'fear':
            J = fear(t)
            dim = lerp(1.0, 0.55, ss(DAY30, DAY100 + 3, t))
            line_fig(ctx, J, U, col=mixc(hx('C9C0FF'), hx('6E6A80'), ss(DAY30, DAY100 + 3, t)), aura=PURPLE,
                     dim=dim, glow_k=lerp(1, 0.4, ss(DAY30, DAY100, t)))
            rocks(ctx, t)
            heads[who] = J['head']
        elif who == 'cour':
            J, aura = courage(t)
            if J is not None:
                if TAKE - 0.6 < t < LAND or t > RUN0['cour'] or any(jt - 0.5 < t < jt + 0.4 for jt in COUR_JUMP_T):
                    Jg, _ = courage(t - 0.05)
                    if Jg is not None:
                        line_fig(ctx, Jg, U, aura=aura, alpha=0.25)
                line_fig(ctx, J, U, aura=aura, glow_k=1.0 + 0.8 * morph)
                heads[who] = (J['head'][0] - sc, J['head'][1])
            for jt in COUR_JUMP_T:
                shards(ctx, t, jt + 0.55, 520, SH - 20, col=RED, n=14, power=420, dur=0.7, seed=int(jt * 10))
            shards(ctx, t, LAND, X_LAND, GY - 120, col=GOLD, n=34, power=900, dur=1.2, seed=11)
            if LAND <= t < LAND + 0.25:
                ctx.set_source_rgba(1, 0.9, 0.6, 0.5 * (1 - seg(t, LAND, LAND + 0.25)))
                ctx.paint()
        else:
            J = confidence(t)
            if t > RUN0['conf']:
                line_fig(ctx, confidence(t - 0.05), U, glow_k=1.0, alpha=0.25)
            line_fig(ctx, J, U, glow_k=1.6)
            heads[who] = (J['head'][0] - sc, J['head'][1])
        frame_box(ctx)
        ctx.restore()
    ctx.restore()

    # name tags (top-left, dot) and counters (top-right) per strip
    for who, base in (('fear', 'FEAR'), ('cour', 'COURAGE'), ('conf', 'CONFIDENCE')):
        y0 = tops[who] + 36
        if who == 'cour' and morph > 0:
            name_tag(ctx, 'COURAGE', 46, y0, size=30, a=1 - morph, dot=True, align='l')
            name_tag(ctx, 'CONFIDENCE', 46, y0, size=30, a=morph, dot=True, align='l')
        else:
            a = lerp(1, 0.5, ss(DAY30, DAY100 + 3, t)) if who == 'fear' else 1.0
            name_tag(ctx, base, 46, y0, size=30, a=a, dot=True, align='l')
        n = count(who, t)
        col = GOLD if (who == 'cour' and t > TAKE) else WHITE
        otext(ctx, [('JUMPS ', hx('8A8A92')), ('{:,}'.format(n), col)], 1034, y0, 30, track=0.06, align='r')

    # inner voice lines, just above the speaker's head
    def v(who, runs, t0, t1, dx=0, at=None):
        if at is not None:
            voice(ctx, runs, at[0], tops[who] + at[1], t, t0, t1, size=30, align='l')
            return
        hd = heads.get(who)
        if hd is None:
            hd = {'fear': (170, 300), 'cour': (X_START, 170), 'conf': (X_LAND, 170)}[who]
        y = tops[who] + max(hd[1] - 6, 80)
        if hd[0] > 600:
            voice(ctx, runs, hd[0] - 48, y, t, t0, t1, size=30, align='r')
        else:
            voice(ctx, runs, max(hd[0], 30) + 48, y, t, t0, t1, size=30, align='l')

    v('fear', [("I ", WHITE), ("CAN'T.", RED)], 2.0, 3.6)
    v('fear', [("MAYBE ", WHITE), ("TOMORROW.", RED)], DAY30 + 3.0, DAY30 + 4.8, at=(420, 120))
    v('fear', [("MAYBE ", WHITE), ("TOMORROW.", RED)], DAY100 + 3.2, DAY100 + 5.4, at=(420, 120))
    v('cour', [("I'M ", WHITE), ("SCARED.", AMBER)], 1.1, 2.5)
    v('cour', [("I'LL ", WHITE), ("TRY.", AMBER)], 2.7, 3.6)
    v('cour', [("AGAIN.", AMBER)], 6.5, 7.5)
    v('cour', [("AGAIN.", AMBER)], DAY30 + 1.2, DAY30 + 1.9)
    v('cour', [("AGAIN.", AMBER)], DAY30 + 2.85, DAY30 + 3.55)
    v('cour', [("ONE ", WHITE), ("MORE.", AMBER)], DAY100 + 0.1, TAKE - 0.5)
    v('conf', [("COME ", WHITE), ("ON.", GOLD)], 4.6, 6.3)
    v('conf', [("KEEP ", WHITE), ("GOING.", GOLD)], DAY30 + 2.4, DAY30 + 4.4)
    v('conf', [("LET'S ", WHITE), ("GO.", GOLD)], 22.2, 23.3)
    v('cour', [("NEXT.", GOLD)], 22.6, 23.6)
    v('fear', [("WAIT ", WHITE), ("FOR ME...", RED)], 28.6, 30.6, at=(420, 120))
    v('fear', [("NOT ", WHITE), ("TODAY.", RED)], 32.2, 34.4, at=(420, 120))

    # title / day / punchline / CTA
    title(ctx, [('WHO MAKES THE ', WHITE), ('JUMP?', AMBER)], t, y=118, size=72, t_out=26.4)
    day = 'DAY 1' if t < CARD1 else ('DAY 30' if t < CARD2 else 'DAY 100')
    otext(ctx, day, 540, 205, 40, a=ss(0.2, 0.5, t) * (1 - ss(26.4, 26.7, t)), track=0.14)
    pa = ss(26.7, 27.0, t) * (1 - ss(31.2, 31.5, t))
    otext(ctx, [('CONFIDENCE IS', WHITE)], 540, 105, 66, a=pa, track=0.06)
    otext(ctx, [('COURAGE, ', AMBER), ('REPEATED.', AMBER)], 540, 190, 66, a=ss(27.0, 27.3, t) * (1 - ss(31.2, 31.5, t)),
          track=0.06, glow_col=AMBER)
    otext(ctx, [('WHICH ONE ARE ', WHITE), ('YOU?', AMBER)], 540, 150, 78, a=ss(31.5, 31.8, t), track=0.06)
    watermark(ctx)
    time_card(ctx, '30 DAYS LATER', t, CARD1, 1.2)
    time_card(ctx, '100 DAYS LATER', t, CARD2, 1.0)
