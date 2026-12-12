"""MindPulse house style (MindFrame look): thin glowing line stick figures, Oswald titles,
colour-coded mindsets, fixed name tags, inner-voice lines, live counters, MindPulse watermark.
Poses / joints still come from rig.py (resolve, joints, grounded, walk cycles...)."""
import math
import cairo
from rig import *

TITLE_FONT = 'Oswald'
WATERMARK = 'MindPulse'

# mindset colour code
PURPLE = hx('8B7CF6')
COL = {
    'FEAR': PURPLE, 'FOCUS': GOLD, 'DISCIPLINE': GOLD, 'PATIENCE': GOLD, 'COURAGE': AMBER,
    'ANGER': RED, 'OBSESSION': RED, 'EGO': RED, 'MOTIVATION': WHITE, 'CONFIDENCE': WHITE, 'YOU': WHITE,
}
LIMB_W = 0.30          # limb thickness in u
HEAD_R = 0.58


def _poly(ctx, pts):
    ctx.move_to(*pts[0])
    for p in pts[1:]:
        ctx.line_to(*p)


def line_fig(ctx, J, u, col=WHITE, aura=None, alpha=1.0, dim=1.0, streak=None, glow_k=1.0):
    """MindFrame-style figure. aura: colour of the outer glow (None = soft white);
    streak: colour drawn along the arms (red streaks of OBSESSION)."""
    if alpha <= 0.01:
        return
    ctx.push_group()
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    w = LIMB_W * u
    paths = [[J['hp1'], J['kn1'], J['ft1']], [J['hp2'], J['kn2'], J['ft2']],
             [J['hip'], J['neck']], [J['sh1'], J['el1'], J['ha1']], [J['sh2'], J['el2'], J['ha2']]]
    hd = J['head']
    ag = aura or (1.0, 1.0, 1.0)
    # glow passes
    for k, a in ((4.2, 0.05), (2.8, 0.08), (1.9, 0.12)):
        for p in paths:
            _poly(ctx, p)
            ctx.set_source_rgba(*ag, a * glow_k)
            ctx.set_line_width(w * k)
            ctx.stroke()
        ctx.arc(hd[0], hd[1], HEAD_R * u + w * (k - 1) * 0.5, 0, 6.2832)
        ctx.set_source_rgba(*ag, a * glow_k)
        ctx.fill()
    c = tuple(v * dim for v in col)
    if aura and aura != col:
        for p in paths:
            _poly(ctx, p)
            ctx.set_source_rgba(*aura, 0.9)
            ctx.set_line_width(w * 1.45)
            ctx.stroke()
        ctx.arc(hd[0], hd[1], HEAD_R * u + w * 0.22, 0, 6.2832)
        ctx.set_source_rgba(*aura, 0.9)
        ctx.fill()
    for p in paths:
        _poly(ctx, p)
        ctx.set_source_rgb(*c)
        ctx.set_line_width(w)
        ctx.stroke()
    ctx.arc(hd[0], hd[1], HEAD_R * u, 0, 6.2832)
    ctx.set_source_rgb(*c)
    ctx.fill()
    if streak:
        for p in paths[3:]:
            _poly(ctx, p)
            ctx.set_source_rgba(*streak, 0.85)
            ctx.set_line_width(w * 0.35)
            ctx.stroke()
    ctx.pop_group_to_source()
    ctx.paint_with_alpha(alpha)


# ---------------------------------------------------------------- typography
def _tfont(ctx, size):
    ctx.select_font_face(TITLE_FONT, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
    ctx.set_font_size(size)


def runs_width(ctx, runs, size, track):
    _tfont(ctx, size)
    n = sum(len(s) for s, _ in runs)
    return sum(ctx.text_extents(ch).x_advance for s, _ in runs for ch in s) + track * size * (n - 1)


def otext(ctx, runs, x, y, size, a=1.0, track=0.06, align='c', shadow=True, glow_col=None):
    """Oswald text made of coloured runs: [('WHO GETS ', WHITE), ('OUT?', RED)]. y = cap centre."""
    if a <= 0.01:
        return
    if isinstance(runs, str):
        runs = [(runs, WHITE)]
    tw = runs_width(ctx, runs, size, track)
    x0 = x - tw / 2 if align == 'c' else (x - tw if align == 'r' else x)
    base = y + size * 0.36
    _tfont(ctx, size)

    def put(dx, dy, colf, al):
        cx = x0 + dx
        for s, col in runs:
            ctx.set_source_rgba(*colf(col), al)
            for ch in s:
                ctx.move_to(cx, base + dy)
                ctx.show_text(ch)
                cx += ctx.text_extents(ch).x_advance + track * size
        ctx.new_path()
    if glow_col is not None:
        for r, al in ((6, 0.10), (3, 0.16)):
            for dx, dy in ((r, 0), (-r, 0), (0, r), (0, -r)):
                put(dx, dy, lambda c: glow_col, al * a)
    if shadow:
        put(0, 5, lambda c: (0, 0, 0), 0.6 * a)
    put(0, 0, lambda c: c, a)


def title(ctx, runs, t, y=150, size=74, t_out=None):
    """Title question held at the top for the whole video."""
    a = ss(0.0, 0.25, t)
    if t_out is not None:
        a *= 1 - ss(t_out, t_out + 0.3, t)
    otext(ctx, runs, 540, y, size, a=a, track=0.06)


def name_tag(ctx, name, x, y, size=40, a=1.0, dot=False, align='c'):
    col = COL.get(name, WHITE)
    if dot:
        ctx.arc(x - 18 if align == 'l' else x, y, 7, 0, 6.2832)
        ctx.set_source_rgba(*col, a)
        ctx.fill()
        x += 4
    otext(ctx, [(name, col)], x, y, size, a=a, track=0.12, align=align, glow_col=col)


def voice(ctx, runs, x, y, t, t_in, t_out, size=34, align='c'):
    """Inner-voice line next to a character (no bubble), with a short pop."""
    if t < t_in or t > t_out + 0.25:
        return
    a = clamp(seg(t, t_in, t_in + 0.1)) * (1 - seg(t, t_out, t_out + 0.25))
    dy = (1 - eout(seg(t, t_in, t_in + 0.25))) * 14
    otext(ctx, runs, x, y + dy, size, a=a, track=0.05, align=align)


def counter(ctx, label, value, x, y, a=1.0, size=58, col=WHITE):
    otext(ctx, [(label, COL.get(label, col))], x, y, size * 0.48, a=a, track=0.12)
    otext(ctx, [('{:,}'.format(int(value)), WHITE if label not in ('OBSESSION', 'ANGER') else hx('F2F2F2'))],
          x, y + size * 0.9, size, a=a, track=0.02)


def time_card(ctx, text_, t, t0, dur=1.2):
    """Black card '30 DAYS LATER' for time jumps."""
    if not t0 <= t < t0 + dur:
        return
    k = seg(t, t0, t0 + dur)
    a = ss(0, 0.15, k) * (1 - ss(0.8, 1.0, k))
    ctx.set_source_rgba(0, 0, 0, min(1.0, a * 1.4))
    ctx.paint()
    otext(ctx, text_, 540, 960, 64, a=a, track=0.14)
    ctx.rectangle(540 - 150 * a, 1010, 300 * a, 3)
    ctx.set_source_rgba(1, 1, 1, 0.5 * a)
    ctx.fill()


def watermark(ctx):
    otext(ctx, [(WATERMARK, hx('8A8A92'))], 540, 1850, 34, a=0.75, track=0.12, shadow=False)


def bokeh(ctx, t, seed=1, n=40, col=AMBER, region=(0, 0, 1080, 1920), a=0.10):
    import random
    r = random.Random(seed)
    x0, y0, w, h = region
    for _ in range(n):
        x = x0 + r.uniform(0, w)
        y = y0 + (r.uniform(0, h) - t * r.uniform(4, 16)) % h
        rad = r.uniform(6, 22)
        ctx.arc(x, y, rad, 0, 6.2832)
        ctx.set_source_rgba(*col, a * (0.5 + 0.5 * math.sin(t * r.uniform(0.5, 2) + x)))
        ctx.fill()


def shards(ctx, t, t0, x, y, col=RED, n=22, power=700, dur=1.0, seed=3):
    """Red shard burst (impact FX)."""
    import random
    dt = t - t0
    if not 0 <= dt < dur:
        return
    r = random.Random(seed)
    a = 1 - dt / dur
    for _ in range(n):
        ang = r.uniform(0, 6.283)
        sp = r.uniform(0.3, 1.0) * power
        px, py = x + math.cos(ang) * sp * dt, y + math.sin(ang) * sp * dt + 500 * dt * dt
        s = r.uniform(8, 22)
        rot = r.uniform(0, 6) + dt * r.uniform(-8, 8)
        ctx.move_to(px + math.cos(rot) * s, py + math.sin(rot) * s)
        ctx.line_to(px + math.cos(rot + 2.3) * s * 0.6, py + math.sin(rot + 2.3) * s * 0.6)
        ctx.line_to(px + math.cos(rot + 4.0) * s * 0.5, py + math.sin(rot + 4.0) * s * 0.5)
        ctx.close_path()
        ctx.set_source_rgba(*col, a)
        ctx.fill()
