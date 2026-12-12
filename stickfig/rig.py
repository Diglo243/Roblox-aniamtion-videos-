"""Shared helpers for the dark stick-figure renderer: easing, 2.5D cel-shaded
capsule rig (side + front views, FK and IK), text, bubbles, particles."""
import math
import cairo

W, H = 1080, 1920
FPS = 30


# ----------------------------------------------------------------- colours
def hx(h):
    h = h.lstrip('#')
    return tuple(int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))


OUT = hx('111114')
SHADE = hx('9A9EA6')
BODY = hx('EAEAEA')
WHITE = (1.0, 1.0, 1.0)
AMBER = hx('FF9F1C')
GOLD = hx('FFD166')
CYAN = hx('38BDF8')
RED = hx('EF4444')
OBS = hx('08080A')
CHARC = hx('141418')
SLATE = hx('1B1D24')
SLATE2 = hx('262932')


# ----------------------------------------------------------------- easing
def clamp(x, a=0.0, b=1.0):
    return a if x < a else (b if x > b else x)


def lerp(a, b, t):
    return a + (b - a) * t


def seg(t, a, b):
    if b == a:
        return 1.0 if t >= b else 0.0
    return clamp((t - a) / (b - a))


def ss(a, b, t):
    x = seg(t, a, b)
    return x * x * (3 - 2 * x)


def eio(x):
    x = clamp(x)
    return 4 * x ** 3 if x < .5 else 1 - (-2 * x + 2) ** 3 / 2


def eout(x):
    x = clamp(x)
    return 1 - (1 - x) ** 3


def ein(x):
    x = clamp(x)
    return x ** 3


def eback(x):
    x = clamp(x)
    c1 = 1.70158
    c3 = c1 + 1
    return 1 + c3 * (x - 1) ** 3 + c1 * (x - 1) ** 2


def mixc(a, b, t):
    return tuple(lerp(i, j, t) for i, j in zip(a, b))


def frac(x):
    return x - math.floor(x)


def shake(t, events, freq=38.0, decay=9.0):
    dx = dy = 0.0
    for te, amp in events:
        if t >= te:
            k = amp * math.exp(-(t - te) * decay)
            dx += k * math.sin((t - te) * freq * 6.283 + te * 3.1)
            dy += k * math.cos((t - te) * freq * 5.1 + te * 1.7)
    return dx, dy


# ----------------------------------------------------------------- rig
LIMB, TORSO, NECKW, HEADR = 0.46, 0.80, 0.34, 0.62
L_UA, L_FA, L_TH, L_SH = 1.25, 1.15, 1.65, 1.60
L_TORSO, L_NECK, L_HEAD = 2.0, 2.3, 0.8

BASE = dict(lean=0.0, head=0.0, ua1=0.06, fa1=0.18, ua2=-0.06, fa2=0.2,
            th1=0.05, sh1=-0.08, th2=-0.05, sh2=-0.05, rot=0.0, hdrop=0.0)
ANGLE_KEYS = ('lean', 'head', 'ua1', 'fa1', 'ua2', 'fa2', 'th1', 'sh1', 'th2', 'sh2', 'rot', 'hdrop')


def Dv(a, f):
    return (math.sin(a) * f, math.cos(a))


def Uv(a, f):
    return (math.sin(a) * f, -math.cos(a))


def add(p, v, s=1.0):
    return (p[0] + v[0] * s, p[1] + v[1] * s)


def ang_of(v, f):
    return math.atan2(v[0] * f, v[1])


def wrap(a):
    return (a + math.pi) % (2 * math.pi) - math.pi


def ik(root, tgt, l1, l2, sign):
    dx, dy = tgt[0] - root[0], tgt[1] - root[1]
    d = math.hypot(dx, dy)
    d = clamp(d, abs(l1 - l2) + 1e-4, l1 + l2 - 1e-4)
    base = math.atan2(dy, dx)
    c = (l1 * l1 + d * d - l2 * l2) / (2 * l1 * d)
    a = math.acos(clamp(c, -1, 1))
    j = (root[0] + math.cos(base + sign * a) * l1, root[1] + math.sin(base + sign * a) * l1)
    e = (root[0] + math.cos(base) * d, root[1] + math.sin(base) * d)
    return j, e


def resolve(p, view='side'):
    """Pose dict -> pure angle dict. Optional IK targets (unit = u, hip-relative,
    x = forward (side) / screen-right (front), y = down): h1,h2 hands, f1,f2 feet."""
    q = dict(BASE)
    q.update({k: v for k, v in p.items()})
    if view == 'side':
        up = Uv(q['lean'], 1)
        shp = (up[0] * L_TORSO, up[1] * L_TORSO)
        for i in '12':
            tg = q.get('h' + i)
            if tg is not None:
                el, ha = ik(shp, tg, L_UA, L_FA, q.get('hs' + i, 1))
                ua = ang_of((el[0] - shp[0], el[1] - shp[1]), 1)
                q['ua' + i] = ua
                q['fa' + i] = wrap(ang_of((ha[0] - el[0], ha[1] - el[1]), 1) - ua)
            tg = q.get('f' + i)
            if tg is not None:
                kn, ft = ik((0, 0), tg, L_TH, L_SH, q.get('fs' + i, -1))
                th = ang_of(kn, 1)
                q['th' + i] = th
                q['sh' + i] = wrap(ang_of((ft[0] - kn[0], ft[1] - kn[1]), 1) - th)
    else:
        for i, s in (('1', 1), ('2', -1)):
            shp = (s * 0.42, -L_TORSO + q['hdrop'] * 0.25)
            tg = q.get('h' + i)
            if tg is not None:
                el, ha = ik(shp, tg, L_UA, L_FA, q.get('hs' + i, s))
                ua = ang_of((el[0] - shp[0], el[1] - shp[1]), s)
                q['ua' + i] = ua
                q['fa' + i] = wrap(ang_of((ha[0] - el[0], ha[1] - el[1]), s) - ua)
            tg = q.get('f' + i)
            if tg is not None:
                hp = (s * 0.22, 0)
                kn, ft = ik(hp, tg, L_TH, L_SH, q.get('fs' + i, -s))
                th = ang_of((kn[0] - hp[0], kn[1] - hp[1]), s)
                q['th' + i] = th
                q['sh' + i] = wrap(ang_of((ft[0] - kn[0], ft[1] - kn[1]), s) - th)
    return {k: q[k] for k in ANGLE_KEYS}


def blend(a, b, t):
    return {k: lerp(a[k], b[k], t) for k in ANGLE_KEYS}


def joints(q, hip, u, f=1, view='side'):
    J = {}
    if view == 'side':
        up = Uv(q['lean'], f)
        J['hip'] = J['hp1'] = J['hp2'] = (0.0, 0.0)
        J['sh1'] = J['sh2'] = (up[0] * L_TORSO * u, up[1] * L_TORSO * u)
        J['neck'] = (up[0] * L_NECK * u, up[1] * L_NECK * u)
        J['head'] = add(J['neck'], Uv(q['lean'] + q['head'], f), L_HEAD * u)
        for i in '12':
            el = add(J['sh' + i], Dv(q['ua' + i], f), L_UA * u)
            J['el' + i] = el
            J['ha' + i] = add(el, Dv(q['ua' + i] + q['fa' + i], f), L_FA * u)
            kn = Dv(q['th' + i], f)
            J['kn' + i] = (kn[0] * L_TH * u, kn[1] * L_TH * u)
            J['ft' + i] = add(J['kn' + i], Dv(q['th' + i] + q['sh' + i], f), L_SH * u)
    else:
        J['hip'] = (0.0, 0.0)
        J['neck'] = (0.0, (-L_NECK + q['hdrop'] * 0.3) * u)
        J['head'] = (q['head'] * 0.35 * u, -(L_NECK + L_HEAD - q['hdrop']) * u)
        for i, s in (('1', 1), ('2', -1)):
            shp = (s * 0.42 * u, (-L_TORSO + q['hdrop'] * 0.25) * u)
            J['sh' + i] = shp
            el = add(shp, Dv(q['ua' + i], s), L_UA * u)
            J['el' + i] = el
            J['ha' + i] = add(el, Dv(q['ua' + i] + q['fa' + i], s), L_FA * u)
            hp = (s * 0.22 * u, 0.0)
            J['hp' + i] = hp
            kn = add(hp, Dv(q['th' + i], s), L_TH * u)
            J['kn' + i] = kn
            J['ft' + i] = add(kn, Dv(q['th' + i] + q['sh' + i], s), L_SH * u)
    r = q['rot'] * (f if view == 'side' else 1)
    if r:
        c, s_ = math.cos(r), math.sin(r)
        J = {k: (v[0] * c - v[1] * s_, v[0] * s_ + v[1] * c) for k, v in J.items()}
    return {k: (v[0] + hip[0], v[1] + hip[1]) for k, v in J.items()}


def lowest(J, u):
    cands = [J['ft1'][1] + LIMB * u / 2, J['ft2'][1] + LIMB * u / 2,
             J['kn1'][1] + LIMB * u / 2, J['kn2'][1] + LIMB * u / 2,
             J['hip'][1] + TORSO * u / 2, J['head'][1] + HEADR * u,
             J['ha1'][1] + LIMB * u / 2, J['ha2'][1] + LIMB * u / 2,
             J['el1'][1] + LIMB * u / 2, J['el2'][1] + LIMB * u / 2]
    return max(cands)


def grounded(q, x, gy, u, f=1, view='side', lift=0.0):
    J0 = joints(q, (0, 0), u, f, view)
    low = lowest(J0, u)
    return joints(q, (x, gy - low - lift), u, f, view)


def lerpJ(A, B, t):
    return {k: (lerp(A[k][0], B[k][0], t), lerp(A[k][1], B[k][1], t)) for k in A}


class Style:
    def __init__(self, hi=BODY, sh=SHADE, out=OUT, light=(-0.6, -0.8)):
        self.hi, self.sh, self.out = hi, sh, out
        n = math.hypot(*light)
        self.light = (light[0] / n, light[1] / n)


DEFAULT_STYLE = Style()


def _path(ctx, pts):
    ctx.move_to(*pts[0])
    for p in pts[1:]:
        ctx.line_to(*p)
    if len(pts) == 1:
        ctx.line_to(pts[0][0] + 0.01, pts[0][1])


def chain(ctx, pts, w, st, dim=1.0):
    ol = max(3.0, w * 0.15)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    _path(ctx, pts)
    ctx.set_source_rgb(*st.out)
    ctx.set_line_width(w + 2 * ol)
    ctx.stroke()
    _path(ctx, pts)
    ctx.set_source_rgb(*[c * dim for c in st.sh])
    ctx.set_line_width(w)
    ctx.stroke()
    ctx.set_source_rgb(*[c * dim for c in st.hi])
    ctx.set_line_width(w * 0.66)
    lx, ly = st.light
    for a, b in zip(pts, pts[1:] or pts):
        dx, dy = b[0] - a[0], b[1] - a[1]
        L = math.hypot(dx, dy)
        if L < 1e-6:
            nx, ny = lx, ly
        else:
            nx, ny = -dy / L, dx / L
            if nx * lx + ny * ly < 0:
                nx, ny = -nx, -ny
        o = w * 0.16
        ctx.move_to(a[0] + nx * o, a[1] + ny * o)
        ctx.line_to(b[0] + nx * o + 0.01, b[1] + ny * o)
        ctx.stroke()


def head_ball(ctx, c, r, st, dim=1.0):
    ol = max(3.0, r * 0.22)
    ctx.arc(c[0], c[1], r + ol, 0, 6.2832)
    ctx.set_source_rgb(*st.out)
    ctx.fill()
    ctx.arc(c[0], c[1], r, 0, 6.2832)
    ctx.set_source_rgb(*[x * dim for x in st.sh])
    ctx.fill()
    lx, ly = st.light
    ctx.arc(c[0] + lx * r * 0.17, c[1] + ly * r * 0.17, r * 0.8, 0, 6.2832)
    ctx.set_source_rgb(*[x * dim for x in st.hi])
    ctx.fill()


def draw_fig(ctx, J, u, view='side', st=None, alpha=1.0, far_dim=0.8, dim=1.0):
    if alpha <= 0.01:
        return
    st = st or DEFAULT_STYLE
    grp = alpha < 0.999
    if grp:
        ctx.push_group()
    lw = LIMB * u

    def leg(i, d):
        chain(ctx, [J['hp' + i], J['kn' + i], J['ft' + i]], lw, st, d * dim)

    def arm(i, d):
        chain(ctx, [J['sh' + i], J['el' + i], J['ha' + i]], lw * 0.9, st, d * dim)

    neck_base = (lerp(J['sh1'][0], J['neck'][0], 0.5), lerp(J['sh1'][1], J['neck'][1], 0.5))
    if view == 'side':
        arm('2', far_dim)
        leg('2', far_dim)
        chain(ctx, [J['hip'], J['sh1']], TORSO * u, st, dim)
        leg('1', 1.0)
        chain(ctx, [J['neck'], J['head']], NECKW * u, st, dim)
        head_ball(ctx, J['head'], HEADR * u, st, dim)
        arm('1', 1.0)
    else:
        leg('2', 0.92)
        leg('1', 1.0)
        top = (lerp(J['hip'][0], J['neck'][0], 0.86), lerp(J['hip'][1], J['neck'][1], 0.86))
        chain(ctx, [J['hip'], top], TORSO * u * 1.04, st, dim)
        chain(ctx, [J['sh2'], J['sh1']], lw * 1.05, st, dim)
        arm('2', 0.92)
        arm('1', 1.0)
        chain(ctx, [neck_base if False else J['neck'], J['head']], NECKW * u, st, dim)
        head_ball(ctx, J['head'], HEADR * u, st, dim)
    if grp:
        ctx.pop_group_to_source()
        ctx.paint_with_alpha(alpha)


def ground_shadow(ctx, x, y, rx, a=0.45):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(1, 0.16)
    g = cairo.RadialGradient(0, 0, 0, 0, 0, rx)
    g.add_color_stop_rgba(0, 0, 0, 0, a)
    g.add_color_stop_rgba(1, 0, 0, 0, 0)
    ctx.set_source(g)
    ctx.arc(0, 0, rx, 0, 6.2832)
    ctx.fill()
    ctx.restore()


# ----------------------------------------------------------------- light
def glow(ctx, x, y, r, col, a, op=cairo.OPERATOR_ADD):
    if a <= 0.003 or r <= 0:
        return
    ctx.save()
    ctx.set_operator(op)
    g = cairo.RadialGradient(x, y, 0, x, y, r)
    g.add_color_stop_rgba(0, *col, a)
    g.add_color_stop_rgba(0.35, *col, a * 0.45)
    g.add_color_stop_rgba(1, *col, 0)
    ctx.set_source(g)
    ctx.arc(x, y, r, 0, 6.2832)
    ctx.fill()
    ctx.restore()


def vgrad(ctx, x0, y0, x1, y1, stops):
    g = cairo.LinearGradient(0, y0, 0, y1)
    for s in stops:
        if len(s) == 2:
            g.add_color_stop_rgb(s[0], *s[1])
        else:
            g.add_color_stop_rgba(s[0], *s[1], s[2])
    ctx.set_source(g)
    ctx.rectangle(x0, y0, x1 - x0, y1 - y0)
    ctx.fill()


def rrect(ctx, x, y, w, h, r):
    r = min(r, w / 2, h / 2)
    ctx.new_sub_path()
    ctx.arc(x + w - r, y + r, r, -1.5708, 0)
    ctx.arc(x + w - r, y + h - r, r, 0, 1.5708)
    ctx.arc(x + r, y + h - r, r, 1.5708, 3.1416)
    ctx.arc(x + r, y + r, r, 3.1416, 4.7124)
    ctx.close_path()


# ----------------------------------------------------------------- text
FONT = 'Poppins'


def _font(ctx, size):
    ctx.select_font_face(FONT, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
    ctx.set_font_size(size)


def text_width(ctx, s, size, track=0.16, tab=False):
    ctx.new_path()
    _font(ctx, size)
    dw = max(ctx.text_extents(d).x_advance for d in '0123456789') if tab else 0
    advs = [dw if (tab and ch.isdigit()) else ctx.text_extents(ch).x_advance for ch in s]
    return sum(advs) + track * size * (len(s) - 1), advs, dw


def text(ctx, s, x, y, size, rgb=WHITE, a=1.0, track=0.16, align='c', tab=False, shadow=1.0):
    """y = vertical centre of capitals."""
    if a <= 0.01:
        return
    tw, advs, dw = text_width(ctx, s, size, track, tab)
    x0 = x - tw / 2 if align == 'c' else (x - tw if align == 'r' else x)
    base = y + size * 0.36

    def run(dx, dy, col, al):
        ctx.set_source_rgba(*col, al)
        cx = x0 + dx
        for ch, adv in zip(s, advs):
            off = (adv - ctx.text_extents(ch).x_advance) / 2 if (tab and ch.isdigit()) else 0
            ctx.move_to(cx + off, base + dy)
            ctx.show_text(ch)
            cx += adv + track * size
        ctx.new_path()

    if shadow:
        for dx, dy, al in ((0, 7, .28), (0, 4, .42), (3, 5, .2), (-3, 5, .2), (0, 10, .15)):
            run(dx, dy, (0, 0, 0), al * a * shadow)
    run(0, 0, rgb, a)


def label(ctx, s, x, y, t, t_in, size=66, t_out=None, align='c'):
    a = ss(t_in, t_in + 0.35, t)
    if t_out is not None:
        a *= 1 - ss(t_out, t_out + 0.3, t)
    if a <= 0:
        return
    text(ctx, s, x, y + (1 - eout(seg(t, t_in, t_in + 0.35))) * 24, size, a=a, align=align)


def bubble(ctx, s, x, y, t, t_in, t_out, tail=None, size=38, dark=True):
    if t < t_in or t > t_out + 0.25:
        return
    k = eback(seg(t, t_in, t_in + 0.28))
    a = clamp(seg(t, t_in, t_in + 0.12)) * (1 - seg(t, t_out, t_out + 0.25))
    if a <= 0:
        return
    tw, _, _ = text_width(ctx, s, size, 0.1)
    bw, bh = tw + 64, size * 2.0
    ctx.save()
    ctx.new_path()
    ctx.translate(x, y)
    ctx.scale(k, k)
    ctx.push_group()
    bg = (0.07, 0.07, 0.09) if dark else (0.93, 0.93, 0.93)
    fg = WHITE if dark else OUT
    if tail:
        tx, ty = (tail[0] - x) / max(k, .01), (tail[1] - y) / max(k, .01)
        for i, rr in ((0.55, 11), (0.8, 7)):
            ctx.arc(tx * i, ty * i, rr, 0, 6.2832)
            ctx.set_source_rgb(*bg)
            ctx.fill_preserve()
            ctx.set_source_rgba(1, 1, 1, .55)
            ctx.set_line_width(2.5)
            ctx.stroke()
    rrect(ctx, -bw / 2, -bh / 2, bw, bh, bh / 2)
    ctx.set_source_rgb(*bg)
    ctx.fill_preserve()
    ctx.set_source_rgba(1, 1, 1, .6 if dark else 0)
    ctx.set_line_width(3)
    ctx.stroke()
    text(ctx, s, 0, 0, size, rgb=fg, track=0.1, shadow=0)
    ctx.pop_group_to_source()
    ctx.paint_with_alpha(a)
    ctx.restore()


def sparkle(ctx, x, y, r, a, col=GOLD):
    if a <= 0:
        return
    ctx.save()
    ctx.set_source_rgba(*col, a)
    ctx.move_to(x, y - r)
    ctx.curve_to(x + r * .12, y - r * .12, x + r * .12, y - r * .12, x + r, y)
    ctx.curve_to(x + r * .12, y + r * .12, x + r * .12, y + r * .12, x, y + r)
    ctx.curve_to(x - r * .12, y + r * .12, x - r * .12, y + r * .12, x - r, y)
    ctx.curve_to(x - r * .12, y - r * .12, x - r * .12, y - r * .12, x, y - r)
    ctx.fill()
    ctx.restore()
    glow(ctx, x, y, r * 2.2, col, a * .5)
