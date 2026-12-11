"""Low-level 2D drawing helpers (skia) shared by characters, decors and overlays.

House style measured on the references:
* every shape = flat fill + dark outline (#1d1b22), outline ~6 px at 1080x1920 for props/characters
* no gradients on shapes, except very soft wall shading and a light vignette
* "hard" drop shadows (offset, no blur) under labels and cards
"""
import math
import os

import skia

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
FONT_DIR = os.path.join(ROOT, "assets", "fonts")

INK = 0xFF1D1B22          # outline colour
OUT = 6.0                 # default outline width (px at 1080 wide)
W, H = 1080, 1920


def C(hexstr, a=255):
    """'#RRGGBB' -> skia colour int (with alpha)."""
    if isinstance(hexstr, int):
        return hexstr
    h = hexstr.lstrip("#")
    if len(h) == 8:
        a = int(h[6:8], 16)
        h = h[:6]
    r, g, b = int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16)
    return skia.Color(r, g, b, a)


def shade(hexstr, f):
    """darken (f<1) or lighten (f>1) a hex colour; returns hex."""
    h = hexstr.lstrip("#")
    r, g, b = int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16)
    if f < 1:
        r, g, b = r * f, g * f, b * f
    else:
        k = f - 1
        r, g, b = r + (255 - r) * k, g + (255 - g) * k, b + (255 - b) * k
    return "#%02x%02x%02x" % (int(max(0, min(255, r))), int(max(0, min(255, g))), int(max(0, min(255, b))))


# ---------------------------------------------------------------- paints
_paint_cache = {}


def fill(col, alpha=None):
    p = skia.Paint(AntiAlias=True, Style=skia.Paint.kFill_Style, Color=C(col))
    if alpha is not None:
        p.setAlphaf(alpha)
    return p


def stroke(col=INK, w=OUT, cap=skia.Paint.kRound_Cap, join=skia.Paint.kRound_Join, alpha=None):
    p = skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, Color=C(col), StrokeWidth=w,
                   StrokeCap=cap, StrokeJoin=join)
    if alpha is not None:
        p.setAlphaf(alpha)
    return p


def shape(cv, path, col, ow=OUT, oc=INK):
    """flat fill + outline"""
    cv.drawPath(path, fill(col))
    if ow:
        cv.drawPath(path, stroke(oc, ow))


def rrect(x, y, w, h, r):
    p = skia.Path()
    p.addRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x, y, w, h), r, r))
    return p


def rect(x, y, w, h):
    p = skia.Path()
    p.addRect(skia.Rect.MakeXYWH(x, y, w, h))
    return p


def oval(cx, cy, rx, ry):
    p = skia.Path()
    p.addOval(skia.Rect.MakeLTRB(cx - rx, cy - ry, cx + rx, cy + ry))
    return p


def circle(cx, cy, r):
    return oval(cx, cy, r, r)


def poly(pts, close=True):
    p = skia.Path()
    p.moveTo(*pts[0])
    for q in pts[1:]:
        p.lineTo(*q)
    if close:
        p.close()
    return p


def tube(cv, pts, width, col, ow=OUT, oc=INK):
    """thick rounded polyline (limbs): outline stroke then colour stroke."""
    p = poly(pts, close=False)
    cv.drawPath(p, stroke(oc, width + 2 * ow))
    cv.drawPath(p, stroke(col, width))


def line(cv, pts, col=INK, w=OUT):
    cv.drawPath(poly(pts, close=False), stroke(col, w))


# ---------------------------------------------------------------- fonts / text
_fonts = {}


def typeface(name="Poppins-900"):
    if name not in _fonts:
        path = os.path.join(FONT_DIR, name + ".ttf")
        _fonts[name] = skia.Typeface.MakeFromFile(path)
    return _fonts[name]


def font(size, name="Poppins-900"):
    f = skia.Font(typeface(name), size)
    f.setEdging(skia.Font.Edging.kAntiAlias)
    f.setSubpixel(True)
    return f


def text_width(txt, f):
    return f.measureText(txt)


def draw_text(cv, txt, x, y, f, col="#ffffff", outline=None, ow=0.0, shadow=None, align="center"):
    """y = baseline. outline drawn as a stroke under the fill (round join)."""
    w = f.measureText(txt)
    if align == "center":
        x -= w / 2
    elif align == "right":
        x -= w
    blob = skia.TextBlob.MakeFromString(txt, f)
    if blob is None:
        return w
    if shadow:
        dx, dy, sc = shadow
        if outline:
            cv.drawTextBlob(blob, x + dx, y + dy, stroke(sc, ow))
        cv.drawTextBlob(blob, x + dx, y + dy, fill(sc))
    if outline:
        cv.drawTextBlob(blob, x, y, stroke(outline, ow))
    cv.drawTextBlob(blob, x, y, fill(col))
    return w


def wrap(txt, f, maxw):
    words, lines, cur = txt.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if cur and f.measureText(t) > maxw:
            lines.append(cur)
            cur = w
        else:
            cur = t
    if cur:
        lines.append(cur)
    return lines


# ---------------------------------------------------------------- easing
def clamp(x, a=0.0, b=1.0):
    return a if x < a else b if x > b else x


def lerp(a, b, t):
    return a + (b - a) * t


def ease_io(t):
    t = clamp(t)
    return 4 * t * t * t if t < 0.5 else 1 - (-2 * t + 2) ** 3 / 2


def ease_out(t):
    t = clamp(t)
    return 1 - (1 - t) ** 3


def ease_back(t, s=1.9):
    """overshoot ease used for pop-ins (scale 0 -> ~1.12 -> 1)."""
    t = clamp(t)
    c3 = s + 1
    return 1 + c3 * (t - 1) ** 3 + s * (t - 1) ** 2


def pop_scale(t, t_in, t_out=None, dur_in=0.22, dur_out=0.14):
    """scale factor for an element appearing at t_in (and leaving at t_out)."""
    if t < t_in:
        return 0.0
    s = ease_back((t - t_in) / dur_in)
    if t_out is not None and t > t_out - dur_out:
        s *= clamp((t_out - t) / dur_out)
    return max(0.0, s)


def wobble(t, freq=1.0, amp=1.0, phase=0.0):
    return amp * math.sin(2 * math.pi * freq * t + phase)
