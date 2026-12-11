"""Motion-graphics overlays reproducing the references' text system.

* label   : tilted title box (blue / red / yellow / white / black / green), thick outline,
            hard drop shadow, pops in with an overshoot, pops out by shrinking
* bubble  : white rounded speech bubble with tail, dark or red uppercase text
* chip    : small top-left episode chips ("PARTIE 1", "11:00")
* clock   : black rounded box with red digital digits
* card    : app-style info card (coloured header, title, stars, quote)
* counter : yellow "x 27" badge; price tag; strike-through (old word crossed, new word below)
* icons   : Zz, music notes, !, ?, hearts, sweat drop, anger mark, sparkles, "BOUM !" comic text
* sunburst: radial rays behind a character (introductions)
All functions draw in the current canvas space; `s` is the pop scale (0..1+).
"""
import math

import skia

from .gfx import (INK, C, circle, draw_text, fill, font, line, oval, poly, rect, rrect, shade, shape, stroke, wrap)

LABEL_STYLES = {
    "blue":   ("#24479b", "#ffffff"),
    "red":    ("#d8312a", "#ffffff"),
    "yellow": ("#f7c934", "#1d1b22"),
    "white":  ("#ffffff", "#1d1b22"),
    "black":  ("#1d1b22", "#ffffff"),
    "green":  ("#5fd07a", "#1d1b22"),
    "orange": ("#f28a2e", "#ffffff"),
    "purple": ("#7b3fe4", "#ffffff"),
}


def _pop(cv, x, y, s, rot=0.0):
    cv.save()
    cv.translate(x, y)
    if rot:
        cv.rotate(rot)
    cv.scale(s, s)


def label(cv, text, x, y, s=1.0, style="blue", rot=-3.0, size=62, maxw=860):
    """centered at (x, y)."""
    if s <= 0.01:
        return
    bg, fg = LABEL_STYLES.get(style, LABEL_STYLES["blue"])
    f = font(size)
    while f.measureText(text.upper()) > maxw and size > 46:   # shrink before wrapping
        size -= 2
        f = font(size)
    lines = wrap(text.upper(), f, maxw)
    w = max(f.measureText(l) for l in lines) + 56
    lh = size * 1.08
    h = lh * len(lines) + size * 0.55
    _pop(cv, x, y, s, rot)
    shape(cv, rrect(-w / 2 + 10, -h / 2 + 12, w, h, 8), INK, 0)            # hard shadow
    shape(cv, rrect(-w / 2, -h / 2, w, h, 8), bg, 6)
    for i, l in enumerate(lines):
        draw_text(cv, l, 0, -h / 2 + size * 0.28 + lh * (i + 0.78), f, fg)
    cv.restore()


def bubble(cv, text, x, y, s=1.0, tail=(0, 1), color="#1d1b22", size=44, maxw=560, shout=False):
    """(x, y) = tip of the tail; bubble drawn above it."""
    if s <= 0.01:
        return
    f = font(size)
    lines = wrap(text.upper(), f, maxw)
    w = max(f.measureText(l) for l in lines) + 70
    lh = size * 1.12
    h = lh * len(lines) + 46
    tx = tail[0] * 0.25 * w
    _pop(cv, x, y, s)
    bx, by = -w / 2 - tx, -h - 40
    p = skia.Path()
    p.addRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(bx, by, w, h), 30, 30))
    tl = poly([(-20 - tx * 0.3, by + h - 4), (22 - tx * 0.3, by + h - 4), (0, 0)])
    p2 = skia.Op(p, tl, skia.PathOp.kUnion_PathOp)
    shape(cv, p2, "#ffffff", 6)
    for i, l in enumerate(lines):
        draw_text(cv, l, bx + w / 2, by + 23 + lh * (i + 0.78), f, "#d8312a" if shout else color)
    cv.restore()


def chip(cv, text, x, y, style="yellow", size=34):
    bg, fg = LABEL_STYLES.get(style, LABEL_STYLES["yellow"])
    f = font(size)
    w = f.measureText(text) + 36
    shape(cv, rrect(x, y, w, size * 1.5, 9), bg, 4)
    draw_text(cv, text, x + w / 2, y + size * 1.08, f, fg)
    return w


def clock(cv, text, x, y, s=1.0, size=70):
    if s <= 0.01:
        return
    f = font(size)
    w = f.measureText(text) + 50
    h = size * 1.35
    _pop(cv, x, y, s)
    shape(cv, rrect(-w / 2, -h / 2, w, h, 16), "#1d1b22", 5)
    draw_text(cv, text, 0, size * 0.36, f, "#ff3b30")
    cv.restore()


def counter(cv, text, x, y, s=1.0, size=64, rot=4):
    label(cv, text, x, y, s, "yellow", rot, size)


def price_tag(cv, text, x, y, s=1.0, size=54):
    if s <= 0.01:
        return
    f = font(size)
    w = f.measureText(text) + 30
    _pop(cv, x, y, s, -6)
    line(cv, [(0, -50), (0, -16)], INK, 3)
    p = poly([(-w / 2, -10), (0, -30), (w / 2, -10), (w / 2, size + 20), (-w / 2, size + 20)])
    shape(cv, p, "#ffffff", 4)
    cv.drawPath(circle(0, -14, 5), stroke(INK, 3))
    draw_text(cv, text, 0, size + 4, f, "#d8312a")
    cv.restore()


def card(cv, x, y, s=1.0, header="INFO", title="", body="", stars=None, color="#2f6fdc", w=640, progress=None,
         value=None):
    """app-style notification / review card, centered at x, top at y."""
    if s <= 0.01:
        return
    fb = font(40, "Poppins-800")
    lines = wrap(body, fb, w - 70) if body else []
    h = 92 + (66 if title else 0) + (62 if stars is not None else 0) + len(lines) * 50 + (60 if progress is not None else 0) + 30
    _pop(cv, x, y + h / 2, s)
    oy = -h / 2
    shape(cv, rrect(-w / 2 + 10, oy + 12, w, h, 22), INK, 0)
    shape(cv, rrect(-w / 2, oy, w, h, 22), "#ffffff", 6)
    cv.save()
    cv.clipPath(rrect(-w / 2, oy, w, h, 22), doAntiAlias=True)
    cv.drawRect(skia.Rect.MakeXYWH(-w / 2, oy, w, 74), fill(color))
    cv.restore()
    cv.drawLine(-w / 2, oy + 74, w / 2, oy + 74, stroke(INK, 5))
    hs = 36
    while font(hs).measureText(header.upper()) > w - (220 if value else 60) and hs > 22:
        hs -= 2
    draw_text(cv, header.upper(), 0 if not value else -w / 2 + 30, oy + 52, font(hs), "#ffffff",
              align="center" if not value else "left")
    yy = oy + 74
    if title:
        ts = 50
        while font(ts).measureText(title) > w - 60 and ts > 26:
            ts -= 2
        draw_text(cv, title, 0, yy + 58, font(ts), INK)
        yy += 66
    if stars is not None:
        for i in range(5):
            _star(cv, -120 + i * 60, yy + 38, 25, "#f7c934" if i < stars else "#ffffff")
        yy += 62
    for i, l in enumerate(lines):
        draw_text(cv, l, 0, yy + 46 + i * 50, fb, INK)
    yy += len(lines) * 50
    if progress is not None:
        shape(cv, rrect(-w / 2 + 40, yy + 26, w - 80, 22, 11), "#e4e4ea", 4)
        cv.drawPath(rrect(-w / 2 + 42, yy + 28, max(0, (w - 84) * min(1, progress)), 18, 9), fill("#d8312a"))
    if value is not None:
        draw_text(cv, value, w / 2 - 30, oy + 52, font(32), "#ffffff", align="right")
    cv.restore()


def _star(cv, x, y, r, col):
    pts = []
    for i in range(10):
        a = -math.pi / 2 + i * math.pi / 5
        rr = r if i % 2 == 0 else r * 0.45
        pts.append((x + math.cos(a) * rr, y + math.sin(a) * rr))
    shape(cv, poly(pts), col, 4)


def strike(cv, old, new, x, y, s=1.0, k=1.0, size=58):
    """old word in a white label crossed by a red bar (k = progress of the bar), new word below."""
    label(cv, old, x, y, s, "white", -3, size)
    if k > 0 and s > 0.5:
        f = font(size)
        w = f.measureText(old.upper()) + 40
        cv.save(); cv.translate(x, y); cv.rotate(-3)
        cv.drawLine(-w / 2, 6, -w / 2 + w * k, -6, stroke("#d8312a", 12))
        cv.restore()
    if new and k >= 1:
        label(cv, new, x + 40, y + size * 1.7, 1.0, "yellow", 3, size * 0.8)


def sunburst(cv, x, y, t, s=1.0, color="#fff3b0", n=16, r=1400):
    if s <= 0.01:
        return
    cv.save(); cv.translate(x, y); cv.rotate(t * 8)
    for i in range(n):
        a = i * 2 * math.pi / n
        p = poly([(0, 0), (math.cos(a) * r, math.sin(a) * r), (math.cos(a + 0.13) * r, math.sin(a + 0.13) * r)])
        cv.drawPath(p, fill(color, 0.55 * min(1, s)))
    cv.restore()
    sh = skia.GradientShader.MakeRadial((x, y), 300, [C("#ffffff", int(150 * min(1, s))), C("#ffffff", 0)])
    cv.drawCircle(x, y, 300, skia.Paint(Shader=sh, AntiAlias=True))


# ------------------------------------------------------------------ icons
def icon(cv, kind, x, y, t, s=1.0):
    if s <= 0.01:
        return
    _pop(cv, x, y, s)
    if kind == "zz":
        for i in range(3):
            ph = (t * 0.9 + i / 3) % 1
            draw_text(cv, "Z", 30 * i + 10 * ph, -40 * i - 60 * ph, font(40 + 14 * i), "#4c6fd8", INK, 6)
    elif kind == "notes":
        for i in range(3):
            ph = (t * 0.7 + i / 3) % 1
            _note(cv, -60 + i * 70 + 20 * math.sin(ph * 6), -90 * ph, 1 - ph)
    elif kind in ("!", "?"):
        bob = 6 * math.sin(t * 10)
        draw_text(cv, kind, 0, bob, font(130), "#d8312a" if kind == "!" else "#f7c934", INK, 10)
    elif kind == "!!":
        draw_text(cv, "!!", 0, 6 * math.sin(t * 12), font(120), "#d8312a", INK, 10)
    elif kind == "heart":
        for i in range(3):
            ph = (t * 0.8 + i / 3) % 1
            _heart(cv, -50 + i * 50, -100 * ph, 26 * (1 - ph * 0.4))
    elif kind == "sweat":
        p = skia.Path()
        p.moveTo(0, -30); p.quadTo(22, 0, 14, 14); p.quadTo(0, 28, -14, 14); p.quadTo(-22, 0, 0, -30)
        shape(cv, p, "#8fd3ff", 4)
    elif kind == "anger":
        for a in range(4):
            cv.save(); cv.rotate(a * 90 + 45)
            p = skia.Path(); p.moveTo(10, 10); p.quadTo(30, 14, 34, 34)
            cv.drawPath(p, stroke("#d8312a", 9))
            cv.restore()
    elif kind == "sparkle":
        for i in range(4):
            ph = (t * 1.3 + i * 0.25) % 1
            k = math.sin(ph * math.pi)
            _spark(cv, math.cos(i * 1.7) * 90, math.sin(i * 2.3) * 70, 26 * k)
    elif kind == "money":
        for i in range(4):
            ph = (t * 0.6 + i / 4) % 1
            cv.save(); cv.translate(-90 + i * 60, -200 + 320 * ph); cv.rotate(20 * math.sin(ph * 9 + i))
            shape(cv, rect(-36, -18, 72, 36), "#7fc86a", 4)
            draw_text(cv, "€", 0, 12, font(28), "#2f7a2f")
            cv.restore()
    elif kind == "tear":
        for sd in (-1, 1):
            ph = (t * 1.4 + (sd + 1) * 0.25) % 1
            p = skia.Path(); cx, cy = sd * 22, 60 * ph
            p.moveTo(cx, cy - 14); p.quadTo(cx + 10, cy, cx, cy + 10); p.quadTo(cx - 10, cy, cx, cy - 14)
            shape(cv, p, "#8fd3ff", 3)
    elif kind == "boom":
        cv.rotate(-8)
        draw_text(cv, "BOUM !", 0, 0, font(76), "#f7c934", INK, 12)
    elif kind == "arrow_down":
        b = 10 * math.sin(t * 8)
        shape(cv, poly([(-24, -90 + b), (24, -90 + b), (24, -30 + b), (50, -30 + b), (0, 20 + b), (-50, -30 + b), (-24, -30 + b)]), "#d8312a", 5)
    elif kind == "check":
        shape(cv, circle(0, 0, 50), "#3bb54a", 5)
        cv.drawPath(poly([(-22, 0), (-6, 18), (24, -16)], close=False), stroke("#ffffff", 10))
    elif kind == "cross":
        shape(cv, circle(0, 0, 50), "#d8312a", 5)
        cv.drawLine(-18, -18, 18, 18, stroke("#ffffff", 10)); cv.drawLine(18, -18, -18, 18, stroke("#ffffff", 10))
    cv.restore()


def _note(cv, x, y, a):
    cv.drawPath(oval(x, y, 13, 10), fill(INK, a))
    cv.drawLine(x + 12, y, x + 12, y - 46, stroke(INK, 5, alpha=a))
    cv.drawLine(x + 12, y - 46, x + 28, y - 36, stroke(INK, 5, alpha=a))


def _heart(cv, x, y, r):
    p = skia.Path()
    p.moveTo(x, y + r)
    p.cubicTo(x - r * 2, y - r * 0.2, x - r * 0.8, y - r * 1.6, x, y - r * 0.5)
    p.cubicTo(x + r * 0.8, y - r * 1.6, x + r * 2, y - r * 0.2, x, y + r)
    shape(cv, p, "#e8475f", 4)


def _spark(cv, x, y, r):
    if r <= 0:
        return
    shape(cv, poly([(x, y - r), (x + r * 0.25, y - r * 0.25), (x + r, y), (x + r * 0.25, y + r * 0.25), (x, y + r),
                    (x - r * 0.25, y + r * 0.25), (x - r, y), (x - r * 0.25, y - r * 0.25)]), "#f7c934", 3)


# ------------------------------------------------------------------ subtitles
SUB_Y = 1452
SUB_SIZE = 66
SUB_COLORS = {"active": "#ffd21f", "emph": "#ff3b30", "idle": "#ffffff"}


def subtitle(cv, words, active, emph, t_since=1.0, y=SUB_Y, size=SUB_SIZE, maxw=900):
    """words: list of display strings (uppercase); active: index of the word being said;
    emph: set of indices coloured red when active. Past/future words are white.
    The active word fades white->colour in ~80 ms (as in the references)."""
    if not words:
        return
    f = font(size)
    space = f.measureText(" ") * 1.15
    # line breaking
    lines, cur, cw = [], [], 0
    for i, w in enumerate(words):
        ww = f.measureText(w)
        if cur and cw + space + ww > maxw:
            lines.append(cur); cur, cw = [], 0
        cur.append((i, w, ww)); cw += (space if len(cur) > 1 else 0) + ww
    if cur:
        lines.append(cur)
    lh = size * 1.02
    y0 = y - (len(lines) - 1) * lh / 2
    ow = size * 0.2
    for li, ln in enumerate(lines):
        tw = sum(w for _, _, w in ln) + space * (len(ln) - 1)
        x = 540 - tw / 2
        for i, w, ww in ln:
            col = SUB_COLORS["idle"]
            if i == active:
                target = SUB_COLORS["emph"] if i in emph else SUB_COLORS["active"]
                col = _mix("#ffffff", target, min(1.0, t_since / 0.08))
            elif i in emph and i < active:
                col = SUB_COLORS["idle"]
            draw_text(cv, w, x, y0 + li * lh, f, col, INK, ow, shadow=(0, 6, INK), align="left")
            x += ww + space


def _mix(a, b, k):
    a, b = a.lstrip("#"), b.lstrip("#")
    out = []
    for i in (0, 2, 4):
        out.append(int(int(a[i:i + 2], 16) * (1 - k) + int(b[i:i + 2], 16) * k))
    return "#%02x%02x%02x" % tuple(out)
