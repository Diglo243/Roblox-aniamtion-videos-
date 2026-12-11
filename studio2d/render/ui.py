"""Screen-space graphics (STYLE_BIBLE §5): title, word captions, bubbles, labels, cards, phone UI,
gauges, charts. Every element is a function draw_x(c, t_local, **params) where t_local is the time
since the element appeared (seconds) and `out` the time left before it disappears (for fade-outs)."""
import math

import skia

from .gfx import (W, H, col, fill, stroke, font, draw_text, text_width, cap_height, lin_grad, rad_grad, shader_paint,
                  rrect, pop, ease_out, ease_in_out, ease_out_back, clamp, lerp, glow)

SCREEN = skia.BlendMode.kScreen


def _alpha_layer(c, a):
    c.saveLayerAlpha(None, int(255 * clamp(a)))


def _scaled(c, cx, cy, s):
    c.translate(cx, cy)
    c.scale(s, s)
    c.translate(-cx, -cy)


def appear(t, out, fin=0.12, fout=0.18):
    a = clamp(t / fin) if fin > 0 else 1.0
    if out is not None:
        a = min(a, clamp(out / fout))
    return a


# ------------------------------------------------------------------ title (opening card)
def draw_title(c, t, out, kicker, line1, line2, y=200):
    a = appear(t, out, 0.1, 0.25)
    if a <= 0:
        return
    s = pop(t, 0.18)
    _alpha_layer(c, a)
    c.save()
    _scaled(c, W / 2, y + 60, s)
    fk = font("inter700", 26)
    draw_text(c, kicker.upper(), W / 2, y - 18, fk, fill("grey", 0.9), spacing=7)
    f1 = font("poppins800", 74)
    sz1 = min(1.0, 980 / max(1, text_width(line1.upper(), f1)))
    f1 = font("poppins800", 74 * sz1)
    p1 = skia.Paint(AntiAlias=True, Shader=lin_grad((0, y + 10), (0, y + 75), [col(0xFFFFFFFF), col(0xFFB9BCC4)]))
    draw_text(c, line1.upper(), W / 2 + 3, y + 72 + 4, f1, fill(0xFF000000, 0.6, blur=6))
    draw_text(c, line1.upper(), W / 2, y + 72, f1, p1)
    if line2:
        f2 = font("poppins800", 74)
        sz2 = min(1.0, 980 / max(1, text_width(line2.upper(), f2)))
        f2 = font("poppins800", 74 * sz2)
        draw_text(c, line2.upper(), W / 2, y + 158, f2, fill("red", 0.55, blur=18))
        draw_text(c, line2.upper(), W / 2, y + 158, f2, fill("red"))
        c.drawLine(W / 2 - 40, y + 196, W / 2 + 40, y + 196, stroke("red", 5))
    c.restore()
    c.restore()


# ------------------------------------------------------------------ word captions
def draw_word(c, t, word, big=False, y=1495, color="white"):
    """One spoken word, popping in (STYLE_BIBLE §5)."""
    if not word:
        return
    s = pop(t, 0.13) * (1.3 if big else 1.0)
    f = font("poppins600", 47)
    w = text_width(word, f)
    if w * s > 960:
        s *= 960 / (w * s)
    c.save()
    _scaled(c, W / 2, y - 20, s)
    draw_text(c, word, W / 2, y + 5, f, fill(0xFF000000, 0.75, blur=9))
    draw_text(c, word, W / 2 + 2, y + 3, f, fill(0xFF000000, 0.6))
    draw_text(c, word, W / 2, y, f, fill("red" if color == "red" else 0xFFFFFFFF))
    c.restore()


# ------------------------------------------------------------------ speech bubble
def draw_bubble(c, t, out, text, x, y, tail_x=None, style="white", cps=22.0, max_w=880, size=44, typing=True):
    """Pill bubble whose text types in; (x, y) = centre of the pill bottom edge (screen)."""
    a = appear(t, out, 0.08, 0.15)
    if a <= 0:
        return
    f = font("poppins700", size)
    full_w = text_width(text, f)
    if full_w > max_w - 70:
        f = font("poppins700", size * (max_w - 70) / full_w)
        full_w = text_width(text, f)
    n = len(text) if not typing else int(clamp((t - 0.06) * cps, 0, len(text)))
    shown = text[:n]
    # the pill widens as the text types, from a small capsule to the final width
    grow = ease_out(clamp(t / 0.18))
    tw = max(text_width(shown, f), full_w * 0.15) if typing else full_w
    pw = lerp(60, tw + 70, grow)
    ph = cap_height(f) + 46
    s = pop(t, 0.14)
    x = clamp(x, pw / 2 + 30, W - pw / 2 - 30)
    tail_x = x if tail_x is None else clamp(tail_x, x - pw / 2 + 40, x + pw / 2 - 40)
    _alpha_layer(c, a)
    c.save()
    _scaled(c, tail_x, y + 26, s)
    top = y - ph
    r = rrect(x - pw / 2, top, pw, ph, ph / 2)
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x - pw / 2, top + 8, pw, ph), ph / 2, ph / 2), fill(0xFF000000, 0.5, blur=14))
    if style == "white":
        bp = skia.Paint(AntiAlias=True, Shader=lin_grad((0, top), (0, top + ph), [col(0xFFFFFFFF), col(0xFFE3E5EA)]))
        tc, tail_c = 0xFF1B1C20, 0xFFE8EAEE
    elif style == "red":
        bp = fill(0xFF2A0F15)
        tc, tail_c = 0xFFFFFFFF, 0xFF2A0F15
    else:  # dark (thoughts, messages)
        bp = fill(0xFF2A2C33)
        tc, tail_c = 0xFFFFFFFF, 0xFF2A2C33
    c.drawRRect(r, bp)
    if style == "red":
        c.drawRRect(r, stroke("red", 3))
        c.drawRRect(r, stroke("red", 8, a=0.3, blur=6))
    if style == "thought":
        for k, (dx, dy, rr) in enumerate(((0, 22, 12), (-14, 48, 8))):
            c.drawCircle(tail_x + dx, y + dy, rr, bp)
    else:
        tail = skia.Path()
        tail.moveTo(tail_x - 18, y - 2)
        tail.lineTo(tail_x + 14, y - 2)
        tail.lineTo(tail_x - 6, y + 26)
        tail.close()
        c.drawPath(tail, fill(tail_c))
    if shown:
        c.save()
        c.clipRRect(r, doAntiAlias=True)
        draw_text(c, shown, x - tw / 2 if typing else x, top + ph / 2 + cap_height(f) / 2, f, fill(tc),
                  align="left" if typing else "center")
        c.restore()
    c.restore()
    c.restore()


# ------------------------------------------------------------------ concept label (red glowing pill)
def draw_label(c, t, out, text, y=560, x=W / 2, size=58):
    a = appear(t, out, 0.08, 0.2)
    if a <= 0:
        return
    f = font("poppins700", size)
    txt = text.upper()
    sp = size * 0.1
    tw = text_width(txt, f, sp)
    if tw > 860:
        f = font("poppins700", size * 860 / tw)
        sp *= 860 / tw
        tw = text_width(txt, f, sp)
    pw, ph = tw + 130, size * 1.75
    s = ease_out_back(clamp(t / 0.25)) if t < 0.25 else 1.0
    s = 0.4 + 0.6 * s
    pulse = 0.85 + 0.15 * math.sin(t * 5)
    _alpha_layer(c, a)
    c.save()
    _scaled(c, x, y, s)
    r = rrect(x - pw / 2, y - ph / 2, pw, ph, ph / 2)
    c.drawRRect(r, fill("red", 0.75 * pulse, blur=36))
    c.drawRRect(r, fill("red", 0.5 * pulse, blur=12))
    c.drawRRect(r, shader_paint(lin_grad((0, y - ph / 2), (0, y + ph / 2), [col(0xFFFF4560), col("red2"), col(0xFFC21B36)])))
    c.drawRRect(rrect(x - pw / 2 + 4, y - ph / 2 + 3, pw - 8, ph * 0.42, ph / 2), fill(0xFFFFFFFF, 0.12))
    c.drawCircle(x - tw / 2 - 26, y, size * 0.13, fill(0xFFFFFFFF, 0.9))
    draw_text(c, txt, x + 14, y + cap_height(f) / 2, f, fill(0xFFFFFFFF), spacing=sp)
    c.restore()
    c.restore()


# ------------------------------------------------------------------ glass card with kicker + value
def glass(c, x, y, w, h, r=22, a=1.0):
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x, y + 10, w, h), r, r), fill(0xFF000000, 0.55 * a, blur=24))
    c.drawRRect(rrect(x, y, w, h, r), shader_paint(lin_grad((0, y), (0, y + h), [col(0xFF1D1E24, 0.96 * a), col(0xFF131418, 0.96 * a)])))
    c.drawRRect(rrect(x, y, w, h, r), stroke(0xFF34363F, 2.5, a=a))


def draw_card(c, t, out, kicker, value, x=W / 2, y=260, dot=True, value_color="white", size=62, mono=True, strike_at=None):
    """Info card: small grey kicker + big monospace value ('TOGETHER / 12 YEARS', '3 MONTHS AGO')."""
    a = appear(t, out, 0.1, 0.2)
    if a <= 0:
        return
    fv = font("mono" if mono else "poppins800", size)
    fk = font("inter700", 22)
    vw = text_width(value, fv, size * 0.06)
    kw = text_width(kicker.upper(), fk, 4) if kicker else 0
    w = max(vw, kw) + 90
    h = size * 1.25 + (44 if kicker else 26)
    s = pop(t, 0.16)
    _alpha_layer(c, a)
    c.save()
    _scaled(c, x, y + h / 2, s)
    glass(c, x - w / 2, y, w, h)
    yy = y + 24
    if kicker:
        if dot:
            c.drawCircle(x - kw / 2 - 18, yy + 10, 6, fill("red"))
        draw_text(c, kicker.upper(), x, yy + 18, fk, fill("grey"), spacing=4)
        yy += 30
    vc = "red" if value_color == "red" else 0xFFFFFFFF
    if value_color == "red":
        draw_text(c, value, x, yy + size * 0.95, fv, fill("red", 0.6, blur=14), spacing=size * 0.06)
    draw_text(c, value, x, yy + size * 0.95, fv, fill(vc), spacing=size * 0.06)
    if strike_at is not None and t >= strike_at:
        k = ease_out(clamp((t - strike_at) / 0.25))
        sy = yy + size * 0.6
        c.drawLine(x - vw / 2 - 16, sy + 8, x - vw / 2 - 16 + (vw + 32) * k, sy - 8, stroke("red", 9, a=0.5, blur=6))
        c.drawLine(x - vw / 2 - 16, sy + 8, x - vw / 2 - 16 + (vw + 32) * k, sy - 8, stroke("red", 7))
    c.restore()
    c.restore()


def draw_pill(c, t, out, text, x=W / 2, y=250, size=50):
    """Dark translucent pill with monospace text ('3 MONTHS AGO', 'BEFORE')."""
    a = appear(t, out, 0.1, 0.2)
    if a <= 0:
        return
    f = font("mono", size)
    sp = size * 0.18
    tw = text_width(text.upper(), f, sp)
    pw, ph = tw + 80, size * 1.75
    _alpha_layer(c, a)
    c.save()
    _scaled(c, x, y, pop(t, 0.16))
    r = rrect(x - pw / 2, y - ph / 2, pw, ph, ph / 2)
    c.drawRRect(r, fill(0xFF1A1B20, 0.88))
    c.drawRRect(r, stroke(0xFF3A3C44, 2.5))
    draw_text(c, text.upper(), x, y + cap_height(f) / 2, f, fill(0xFFE8E9ED), spacing=sp)
    c.restore()
    c.restore()


def draw_calendar(c, t, out, header, values, x=W / 2, y=150, step=0.9):
    """White card with a red 'TIME PASSED' header; the value ticks through `values`."""
    a = appear(t, out, 0.1, 0.2)
    if a <= 0:
        return
    k = min(len(values) - 1, int(t / step))
    flip = clamp((t - k * step) / 0.12) if k > 0 else 1.0
    w, h = 250, 190
    _alpha_layer(c, a)
    c.save()
    _scaled(c, x, y + h / 2, pop(t, 0.16))
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x - w / 2, y + 10, w, h), 16, 16), fill(0xFF000000, 0.5, blur=20))
    c.drawRRect(rrect(x - w / 2, y, w, h, 16), fill(0xFFF1F2F5))
    c.save()
    c.clipRRect(rrect(x - w / 2, y, w, h, 16), doAntiAlias=True)
    c.drawRect(skia.Rect.MakeXYWH(x - w / 2, y, w, 44), fill("red"))
    c.restore()
    fh = font("inter800", 21)
    draw_text(c, header.upper(), x, y + 30, fh, fill(0xFFFFFFFF), spacing=2.5)
    fv = font("mono", 50)
    c.save()
    c.clipRect(skia.Rect.MakeXYWH(x - w / 2, y + 44, w, h - 44))
    off = (1 - ease_out(flip)) * 60
    draw_text(c, values[k], x, y + 140 - off, fv, fill(0xFF18191D), spacing=2)
    c.restore()
    c.drawLine(x - w / 2 + 20, y + 44, x + w / 2 - 20, y + 44, stroke(0xFFFFFFFF, 2, a=0.5))
    c.restore()
    c.restore()


def draw_clock(c, t, out, frm, to, flip_at, x=W / 2, y=300, size=96):
    """'8:59 PM' -> '9:00 PM' turning red with radar rings at flip_at (seconds since appear)."""
    a = appear(t, out, 0.1, 0.2)
    if a <= 0:
        return
    on = t >= flip_at
    txt = to if on else frm
    f = font("mono", size)
    _alpha_layer(c, a)
    if on:
        u = t - flip_at
        for k in range(3):
            rr = 80 + ((u * 160 + k * 70) % 220)
            c.drawCircle(x, y - size * 0.35, rr, stroke("red", 3, a=0.6 * (1 - (rr - 80) / 220)))
        draw_text(c, txt, x, y, f, fill("red", 0.7, blur=20), spacing=8)
    draw_text(c, txt, x, y, f, fill("red" if on else 0xFFE8E9ED), spacing=8)
    c.restore()


# ------------------------------------------------------------------ indicators
def draw_gauge(c, t, out, title, v0, v1, move_t=(0.3, 1.6), x=W / 2, y=330, w=640, h=440, red_at=None):
    """Semi-circular dial LOW..MAX with an animated needle; values in 0..1."""
    a = appear(t, out, 0.1, 0.2)
    if a <= 0:
        return
    u = ease_in_out(clamp((t - move_t[0]) / max(0.01, move_t[1] - move_t[0])))
    v = lerp(v0, v1, u) + 0.006 * math.sin(t * 17)
    _alpha_layer(c, a)
    c.save()
    _scaled(c, x, y + h / 2, pop(t, 0.16))
    glass(c, x - w / 2, y, w, h, 34)
    draw_text(c, title.upper(), x, y + 70, font("inter700", 38), fill(0xFFB9BCC4), spacing=5)
    cx, cy, R = x, y + h - 120, w * 0.33
    for k in range(21):
        ang = math.pi * (1 - k / 20)
        r0 = R * (0.86 if k % 5 else 0.78)
        hot = k / 20 > 0.75
        lit = k / 20 <= v + 0.02
        cc = ("red" if hot else 0xFFFFFFFF) if lit else 0xFF4A4C55
        c.drawLine(cx + math.cos(ang) * r0, cy - math.sin(ang) * r0, cx + math.cos(ang) * R, cy - math.sin(ang) * R, stroke(cc, 7 if k % 5 == 0 else 5))
    ang = math.pi * (1 - v)
    c.drawLine(cx, cy, cx + math.cos(ang) * R * 0.78, cy - math.sin(ang) * R * 0.78, stroke(0xFFFFFFFF, 7))
    c.drawCircle(cx, cy, 20, fill(0xFF15161B))
    c.drawCircle(cx, cy, 20, stroke(0xFFFFFFFF, 5))
    fl = font("inter700", 30)
    draw_text(c, "LOW", cx - R - 10, cy + 60, fl, fill(0xFF8C919C), spacing=3)
    draw_text(c, "MAX", cx + R + 10, cy + 60, fl, fill(0xFF8C919C), spacing=3)
    if red_at is not None and v1 > v0 and u > 0.95:
        for k in range(2):
            rr = R * 1.1 + ((t * 120 + k * 80) % 160)
            c.drawCircle(cx, cy, rr, stroke("red", 3, a=0.5 * (1 - (rr - R * 1.1) / 160)))
    c.restore()
    c.restore()


def draw_bars(c, t, out, title, values, labels, x=W / 2, y=420, w=740, h=560, red_last=True, step=0.25, vmax=None, fmt="{}"):
    """Bar chart: bars grow one after the other, the last one red."""
    a = appear(t, out, 0.1, 0.2)
    if a <= 0:
        return
    vmax = vmax or max(values)
    _alpha_layer(c, a)
    c.save()
    _scaled(c, x, y + h / 2, pop(t, 0.16))
    glass(c, x - w / 2, y, w, h, 34)
    draw_text(c, title.upper(), x, y + 70, font("inter700", 36), fill(0xFFB9BCC4), spacing=5)
    n = len(labels)
    bw = (w - 100) / n
    base = y + h - 110
    top = y + 150
    fv, fl = font("inter800", 36), font("inter700", 30)
    for k in range(n):
        bx = x - w / 2 + 50 + k * bw + bw * 0.18
        draw_text(c, labels[k], bx + bw * 0.32, base + 56, fl, fill(0xFF8C919C))
        if k >= len(values):
            continue
        g = ease_out(clamp((t - 0.2 - k * step) / 0.35))
        if g <= 0:
            continue
        bh = max(18, (base - top) * values[k] / vmax) * g
        red = red_last and k == len(values) - 1
        r = rrect(bx, base - bh, bw * 0.64, bh, 12)
        if red:
            c.drawRRect(r, fill("red", 0.6, blur=16))
        c.drawRRect(r, fill("red" if red else 0xFFE4E6EA))
        draw_text(c, fmt.format(values[k]), bx + bw * 0.32, base - bh - 16, fv, fill(0xFFFFFFFF, g))
    c.restore()
    c.restore()


def draw_meter(c, t, out, label, level, x, y, n=10, color_hi="red", from_level=None, move=(0.2, 1.0)):
    """Vertical stack of bars (HER / HIM)."""
    a = appear(t, out, 0.1, 0.2)
    if a <= 0:
        return
    lv = level if from_level is None else lerp(from_level, level, ease_in_out(clamp((t - move[0]) / (move[1] - move[0]))))
    _alpha_layer(c, a)
    glass(c, x - 55, y, 110, n * 30 + 40, 18)
    for k in range(n):
        yy = y + 20 + (n - 1 - k) * 30
        on = k < lv * n
        cc = (color_hi if k >= n * 0.6 else 0xFFFFFFFF) if on else 0xFF34363F
        c.drawRRect(rrect(x - 34, yy, 68, 16, 5), fill(cc))
    draw_text(c, label.upper(), x, y + n * 30 + 80, font("inter700", 26), fill(0xFF8C919C), spacing=4)
    c.restore()


def draw_list(c, t, out, title, items, highlight=None, x=W / 2, y=300, w=560, move=None, times=None, ranks=True):
    """Ranking card ('HIS PRIORITIES'); `highlight` index is red; move=(from_idx, to_idx, t0, t1)."""
    a = appear(t, out, 0.1, 0.2)
    if a <= 0:
        return
    rowh = 74
    h = 100 + rowh * len(items)
    _alpha_layer(c, a)
    c.save()
    _scaled(c, x, y + h / 2, pop(t, 0.16))
    glass(c, x - w / 2, y, w, h, 26)
    draw_text(c, title.upper(), x, y + 58, font("inter700", 26), fill(0xFF8C919C), spacing=5)
    order = list(range(len(items)))
    pos = {i: float(i) for i in order}
    if move:
        fi, ti, t0, t1 = move
        u = ease_in_out(clamp((t - t0) / (t1 - t0)))
        seq = [i for i in order if i != fi]
        seq.insert(ti, fi)
        for i in order:
            pos[i] = lerp(order.index(i), seq.index(i), u)
    fi_ = font("inter800", 34)
    for i, it in enumerate(items):
        yy = y + 90 + pos[i] * rowh
        hl = highlight == i
        ia = 1.0
        if times is not None:
            if t < times[i]:
                continue
            ia = clamp((t - times[i]) / 0.18)
            c.save()
            _scaled(c, x, yy + rowh / 2, 0.85 + 0.15 * ease_out_back(ia))
        r = rrect(x - w / 2 + 28, yy, w - 56, rowh - 14, 14)
        c.drawRRect(r, fill(0xFF2A0F15 if hl else 0xFF22242B))
        if hl:
            c.drawRRect(r, stroke("red", 3))
        rank = int(round(pos[i])) + 1
        if ranks:
            draw_text(c, str(rank), x - w / 2 + 70, yy + 46, fi_, fill("red" if hl else 0xFF8C919C))
            draw_text(c, it.upper(), x - w / 2 + 110, yy + 46, fi_, fill(0xFFFFFFFF), align="left")
        else:
            draw_text(c, it.upper(), x, yy + 46, fi_, fill("red" if hl else 0xFFFFFFFF), spacing=2)
        if times is not None:
            c.restore()
    c.restore()
    c.restore()


def draw_balance(c, t, out, left, right, tilt0, tilt1, x=W / 2, y=420, move=(0.2, 1.2)):
    """Scale GUILT vs DESIRE; tilt in degrees (+ = left side down)."""
    a = appear(t, out, 0.1, 0.2)
    if a <= 0:
        return
    tl = lerp(tilt0, tilt1, ease_in_out(clamp((t - move[0]) / (move[1] - move[0])))) + 1.2 * math.sin(t * 2.2)
    _alpha_layer(c, a)
    c.drawLine(x, y, x, y + 380, stroke(0xFF8C919C, 8))
    c.drawLine(x - 70, y + 380, x + 70, y + 380, stroke(0xFF8C919C, 8))
    c.save()
    c.translate(x, y)
    c.rotate(-tl)
    c.drawLine(-300, 0, 300, 0, stroke(0xFFB9BCC4, 8))
    c.restore()
    a_ = math.radians(-tl)
    for side, txt, red in ((-1, left, True), (1, right, False)):
        px, py = x + side * 300 * math.cos(a_), y + side * 300 * math.sin(a_)
        c.drawLine(px, py, px - 60, py + 120, stroke(0xFF6B6F7A, 3))
        c.drawLine(px, py, px + 60, py + 120, stroke(0xFF6B6F7A, 3))
        c.drawLine(px - 75, py + 120, px + 75, py + 120, stroke(0xFFB9BCC4, 7))
        if red:
            c.drawRRect(rrect(px - 34, py + 62, 68, 58, 10), fill("red"))
            c.drawRRect(rrect(px - 34, py + 62, 68, 58, 10), fill("red", 0.5, blur=14))
        f = font("inter800", 38)
        draw_text(c, txt.upper(), px, py + 180, f, fill("red" if red else 0xFFFFFFFF), spacing=4)
    c.drawCircle(x, y, 12, fill(0xFFB9BCC4))
    c.restore()


def draw_counter(c, t, out, kicker, values, x=W / 2, y=300, step=0.6, size=110, times=None):
    """Days-without-X style counter that ticks through values (every `step` s, or at `times`)."""
    a = appear(t, out, 0.1, 0.2)
    if a <= 0:
        return
    if times:
        k = max(0, sum(1 for tt in times if t >= tt) - 1)
        tk0 = times[k]
    else:
        k = min(len(values) - 1, int(t / step))
        tk0 = k * step
    _alpha_layer(c, a)
    c.save()
    _scaled(c, x, y + 100, pop(t, 0.16))
    w = 360
    glass(c, x - w / 2, y, w, 250, 26)
    fk = font("inter700", 24)
    lines = kicker.upper().split("\n")
    for i, ln in enumerate(lines):
        draw_text(c, ln, x, y + 50 + i * 30, fk, fill(0xFF8C919C), spacing=4)
    tk = t - tk0
    s = pop(tk, 0.12) if k > 0 else 1.0
    c.save()
    _scaled(c, x, y + 180, s)
    draw_text(c, str(values[k]), x, y + 205, font("mono", size), fill(0xFFFFFFFF), spacing=4)
    c.restore()
    c.restore()
    c.restore()


# ------------------------------------------------------------------ phone overlay (chat)
def draw_phone(c, t, out, contact, messages, x=W / 2, y=260, w=600, h=1000, status="online", typing_at=None, slide=True):
    """Big phone in overlay. messages: list of (time_since_appear, side 'me'|'them', text, color 'white'|'red'|'dark')."""
    a = appear(t, out, 0.15, 0.2)
    if a <= 0:
        return
    off = (1 - ease_out(clamp(t / 0.3))) * 220 if slide else 0
    _alpha_layer(c, a)
    c.save()
    c.translate(0, off)
    glow(c, x, y + h * 0.5, 700, "blue2", 0.35)
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x - w / 2, y + 14, w, h), 60, 60), fill(0xFF000000, 0.6, blur=30))
    c.drawRRect(rrect(x - w / 2, y, w, h, 60), shader_paint(lin_grad((0, y), (0, y + h), [col(0xFF1A1D2A), col(0xFF141A33), col(0xFF10131F)])))
    c.drawRRect(rrect(x - w / 2, y, w, h, 60), stroke(0xFF3A3F55, 4))
    c.drawRRect(rrect(x - 60, y + 18, 120, 26, 13), fill(0xFF06070A))
    # header
    hy = y + 90
    c.drawCircle(x - w / 2 + 70, hy + 20, 26, fill(0xFF2C3040))
    c.drawCircle(x - w / 2 + 70, hy + 14, 10, fill(0xFFE8E9ED))
    c.drawRRect(rrect(x - w / 2 + 52, hy + 26, 36, 16, 8), fill(0xFFE8E9ED))
    draw_text(c, contact, x - w / 2 + 112, hy + 20, font("inter800", 32), fill(0xFFFFFFFF), align="left")
    draw_text(c, status, x - w / 2 + 112, hy + 52, font("inter600", 22), fill(0xFF8C919C), align="left")
    c.drawLine(x - w / 2 + 30, hy + 80, x + w / 2 - 30, hy + 80, stroke(0xFF2C3040, 2))
    my = hy + 130
    fm = font("inter700", 28)
    for (mt, side, text, colr) in messages:
        if t < mt:
            continue
        u = t - mt
        tw = min(w - 140, text_width(text, fm) + 48)
        bh = 64
        bx = x + w / 2 - 36 - tw if side == "me" else x - w / 2 + 36
        s = pop(u, 0.12)
        c.save()
        _scaled(c, bx + (tw if side == "me" else 0), my + bh / 2, s)
        bc = {"white": 0xFFF1F2F5, "red": 0xFFFF2E4B, "dark": 0xFF2C3040}[colr]
        tc = 0xFF15161B if colr == "white" else 0xFFFFFFFF
        c.drawRRect(rrect(bx, my, tw, bh, 24), fill(bc))
        draw_text(c, text, bx + 24, my + 42, fm, fill(tc), align="left")
        c.restore()
        my += bh + 22
    if typing_at is not None and t >= typing_at:
        bx = x - w / 2 + 36
        c.drawRRect(rrect(bx, my, 110, 56, 24), fill(0xFF2C3040))
        for k in range(3):
            ph = 0.5 + 0.5 * math.sin(t * 8 - k * 0.9)
            c.drawCircle(bx + 30 + k * 25, my + 28, 7, fill(0xFFFFFFFF, 0.35 + 0.65 * ph))
    c.restore()
    c.restore()


def draw_notification(c, t, out, title, body, x=W / 2, y=240, w=820, red=True):
    a = appear(t, out, 0.1, 0.2)
    if a <= 0:
        return
    off = (1 - ease_out(clamp(t / 0.25))) * -120
    _alpha_layer(c, a)
    c.save()
    c.translate(0, off)
    glass(c, x - w / 2, y, w, 130, 30)
    c.drawCircle(x - w / 2 + 64, y + 65, 30, fill("red" if red else 0xFF2C3040))
    draw_text(c, title, x - w / 2 + 116, y + 54, font("inter800", 32), fill(0xFFFFFFFF), align="left")
    draw_text(c, body, x - w / 2 + 116, y + 96, font("inter600", 28), fill(0xFFB9BCC4), align="left")
    c.restore()
    c.restore()


def draw_rings(c, t, x, y, r0=60, span=200, color="red", n=3, speed=150, width=3):
    """Radar rings drawing attention to a point (screen space)."""
    for k in range(n):
        rr = r0 + ((t * speed + k * span / n) % span)
        c.drawCircle(x, y, rr, stroke(color, width, a=0.75 * (1 - (rr - r0) / span)))
    glow(c, x, y, r0 * 1.6, color, 0.5)


def draw_share(c, t, out, title, contacts, pick=1, pick_at=0.8, x=W / 2, y=220, w=620):
    """Phone share sheet ('ENVOYER À') with a contact getting selected and a red send button."""
    a = appear(t, out, 0.15, 0.2)
    if a <= 0:
        return
    off = (1 - ease_out(clamp(t / 0.3))) * 200
    h = 250 + 110 * len(contacts)
    _alpha_layer(c, a)
    c.save()
    c.translate(0, off)
    glow(c, x, y + h * 0.5, 650, "blue2", 0.3)
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x - w / 2, y + 14, w, h), 56, 56), fill(0xFF000000, 0.6, blur=30))
    c.drawRRect(rrect(x - w / 2, y, w, h, 56), shader_paint(lin_grad((0, y), (0, y + h), [col(0xFF1A1D2A), col(0xFF121522)])))
    c.drawRRect(rrect(x - w / 2, y, w, h, 56), stroke(0xFF3A3F55, 4))
    draw_text(c, title.upper(), x, y + 90, font("inter800", 30), fill(0xFF8C919C), spacing=6)
    sel = t >= pick_at
    for i, name in enumerate(contacts):
        yy = y + 140 + i * 110
        hl = sel and i == pick
        r = rrect(x - w / 2 + 36, yy, w - 72, 90, 24)
        c.drawRRect(r, fill(0xFF2A0F15 if hl else 0xFF22252E))
        if hl:
            c.drawRRect(r, stroke("red", 3))
        c.drawCircle(x - w / 2 + 96, yy + 45, 28, fill(0xFF33384A))
        c.drawCircle(x - w / 2 + 96, yy + 38, 10, fill(0xFFE8E9ED))
        c.drawRRect(rrect(x - w / 2 + 78, yy + 50, 36, 16, 8), fill(0xFFE8E9ED))
        draw_text(c, name, x - w / 2 + 146, yy + 57, font("inter800", 32), fill(0xFFFFFFFF), align="left")
        if hl:
            draw_text(c, "✓", x + w / 2 - 80, yy + 58, font("inter800", 34), fill("red"))
    by = y + h - 80
    k = 0.9 + 0.1 * math.sin(t * 6) if sel else 1.0
    c.drawCircle(x, by, 40 * k, fill("red" if sel else 0xFF3A3F4B))
    if sel:
        c.drawCircle(x, by, 40 * k, fill("red", 0.5, blur=18))
        draw_rings(c, t - pick_at, x, by, 44, 120)
    pth = skia.Path()
    pth.moveTo(x - 14, by - 16)
    pth.lineTo(x + 18, by)
    pth.lineTo(x - 14, by + 16)
    pth.lineTo(x - 6, by)
    pth.close()
    c.drawPath(pth, fill(0xFFFFFFFF))
    c.restore()
    c.restore()
