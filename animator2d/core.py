"""Drawing primitives, easing, text and camera helpers."""
import math, os
import skia

W, H, FPS = 1080, 1920, 30
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FONT = skia.Typeface.MakeFromFile(os.path.join(ROOT, "assets/fonts/LuckiestGuy-Regular.ttf"))
FONT_UI = skia.Typeface.MakeFromFile(os.path.join(ROOT, "assets/fonts/Poppins-800.ttf"))
INK = "#24201f"     # outline colour used by every drawing
OW = 6              # default outline width (world px)


# ---------------------------------------------------------------- colours
def C(h, a=1.0):
    if isinstance(h, int):
        return h
    h = h.lstrip("#")
    r, g, b = int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16)
    return skia.Color(r, g, b, int(max(0, min(1, a)) * 255))


def mix(h1, h2, k):
    a = [int(h1.lstrip("#")[i:i + 2], 16) for i in (0, 2, 4)]
    b = [int(h2.lstrip("#")[i:i + 2], 16) for i in (0, 2, 4)]
    return "#" + "".join(f"{int(a[i] + (b[i] - a[i]) * k):02x}" for i in range(3))


def fillp(col, a=1.0):
    return skia.Paint(Color=C(col, a), AntiAlias=True, Style=skia.Paint.kFill_Style)


def strokep(col, w, a=1.0, cap=skia.Paint.kRound_Cap):
    return skia.Paint(Color=C(col, a), AntiAlias=True, Style=skia.Paint.kStroke_Style,
                      StrokeWidth=w, StrokeCap=cap, StrokeJoin=skia.Paint.kRound_Join)


# ---------------------------------------------------------------- easing
def clamp(x, a=0.0, b=1.0):
    return a if x < a else b if x > b else x


def lerp(a, b, k):
    return a + (b - a) * k


def seg(t, a, b):
    return clamp((t - a) / (b - a)) if b != a else float(t >= a)


def smooth(k):
    k = clamp(k)
    return k * k * (3 - 2 * k)


def ease_out(k):
    k = clamp(k)
    return 1 - (1 - k) ** 3


def ease_in(k):
    k = clamp(k)
    return k ** 3


def back(k, s=1.9):
    k = clamp(k)
    k -= 1
    return k * k * ((s + 1) * k + s) + 1


def elastic(k):
    k = clamp(k)
    if k in (0, 1):
        return k
    return 2 ** (-10 * k) * math.sin((k - 0.075) * (2 * math.pi) / 0.3) + 1


def pop(t, t0, d=0.28):
    """0 before t0, overshooting scale-in to 1."""
    return back(seg(t, t0, t0 + d)) if t >= t0 else 0.0


def wobble(t, f=1.0, seed=0.0):
    return math.sin(t * f * 2 * math.pi + seed) * 0.6 + math.sin(t * f * 3.7 + seed * 2.3) * 0.4


def keys(t, ks):
    """piecewise smooth interpolation through [(t, value), ...]; values may be tuples."""
    if t <= ks[0][0]:
        return ks[0][1]
    for (t0, v0), (t1, v1) in zip(ks, ks[1:]):
        if t <= t1:
            k = smooth(seg(t, t0, t1))
            if isinstance(v0, tuple):
                return tuple(lerp(a, b, k) for a, b in zip(v0, v1))
            return lerp(v0, v1, k)
    return ks[-1][1]


# ---------------------------------------------------------------- shapes
def shape(c, path, fill, ow=OW, ink=INK, a=1.0):
    if fill:
        c.drawPath(path, fillp(fill, a))
    if ow:
        c.drawPath(path, strokep(ink, ow, a))


def circle(c, x, y, r, fill, ow=OW, a=1.0):
    p = skia.Path()
    p.addCircle(x, y, r)
    shape(c, p, fill, ow, a=a)


def ellipse(c, x, y, rx, ry, fill, ow=OW, a=1.0):
    p = skia.Path()
    p.addOval(skia.Rect(x - rx, y - ry, x + rx, y + ry))
    shape(c, p, fill, ow, a=a)


def rrect(c, x, y, w, h, r, fill, ow=OW, a=1.0):
    p = skia.Path()
    p.addRRect(skia.RRect.MakeRectXY(skia.Rect(x, y, x + w, y + h), r, r))
    shape(c, p, fill, ow, a=a)


def rect(c, x, y, w, h, fill, ow=0, a=1.0):
    p = skia.Path()
    p.addRect(skia.Rect(x, y, x + w, y + h))
    shape(c, p, fill, ow, a=a)


def poly(c, pts, fill, ow=OW, closed=True, a=1.0):
    p = skia.Path()
    p.moveTo(*pts[0])
    for q in pts[1:]:
        p.lineTo(*q)
    if closed:
        p.close()
    shape(c, p, fill, ow, a=a)


def line(c, pts, col=INK, w=OW, a=1.0):
    p = skia.Path()
    p.moveTo(*pts[0])
    for q in pts[1:]:
        p.lineTo(*q)
    c.drawPath(p, strokep(col, w, a))


def curve(c, p0, p1, p2, col=INK, w=OW, a=1.0):
    p = skia.Path()
    p.moveTo(*p0)
    p.quadTo(*p1, *p2)
    c.drawPath(p, strokep(col, w, a))


def limb(c, pts, col, w, ow=OW):
    """thick polyline with an ink outline (arms, legs)."""
    p = skia.Path()
    p.moveTo(*pts[0])
    for q in pts[1:]:
        p.lineTo(*q)
    c.drawPath(p, strokep(INK, w + 2 * ow))
    c.drawPath(p, strokep(col, w))


# ---------------------------------------------------------------- text
_fcache = {}


def _font(size, ui=False):
    k = (round(size, 1), ui)
    if k not in _fcache:
        f = skia.Font(FONT_UI if ui else FONT, size)
        f.setEdging(skia.Font.Edging.kAntiAlias)
        _fcache[k] = f
    return _fcache[k]


def text_w(s, size, ui=False):
    if "€" in s:          # the display font has no euro glyph
        ui = True
    return _font(size, ui).measureText(s)


def text(c, s, x, y, size, fill="#ffffff", ink=INK, ow=None, align="c", ui=False, a=1.0,
         scale=1.0, rot=0.0, shadow=True):
    """draw text with a thick ink outline; (x, y) = baseline anchor."""
    if not s or a <= 0 or scale <= 0:
        return
    if "€" in s:          # the display font has no euro glyph
        ui = True
    f = _font(size, ui)
    w = f.measureText(s)
    ox = {"c": -w / 2, "l": 0, "r": -w}[align]
    ow = size * 0.16 if ow is None else ow
    c.save()
    c.translate(x, y)
    if rot:
        c.rotate(rot)
    if scale != 1:
        c.scale(scale, scale)
    blob = skia.TextBlob.MakeFromString(s, f)
    if shadow and ow:
        c.drawTextBlob(blob, ox + size * 0.04, size * 0.07, strokep(ink, ow, a * 0.9))
    if ow:
        c.drawTextBlob(blob, ox, 0, strokep(ink, ow, a))
    c.drawTextBlob(blob, ox, 0, fillp(fill, a))
    c.restore()


# ---------------------------------------------------------------- camera
class Cam:
    """world (1080x1920 design space) -> screen. cx, cy = point at screen centre."""

    def __init__(self, cx=W / 2, cy=H / 2, z=1.0, rot=0.0, shake=0.0, t=0.0):
        self.cx, self.cy, self.z, self.rot = cx, cy, z, rot
        if shake:
            self.cx += shake * wobble(t, 7.3, 1.1) * 14
            self.cy += shake * wobble(t, 6.1, 4.2) * 14
            self.rot += shake * wobble(t, 5.2, 2.7) * 0.8

    def apply(self, c):
        c.translate(W / 2, H / 2)
        c.scale(self.z, self.z)
        if self.rot:
            c.rotate(self.rot)
        c.translate(-self.cx, -self.cy)


def cam_keys(t, ks, shake=0.0):
    """ks: [(t, (cx, cy, z)), ...] smooth-interpolated."""
    cx, cy, z = keys(t, ks)
    return Cam(cx, cy, z, shake=shake, t=t)
