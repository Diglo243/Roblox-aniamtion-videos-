"""Low-level drawing helpers on top of skia: palette, fonts, paints, shapes, text, easing."""
import math
import os

import skia

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
FONT_DIR = os.path.join(ROOT, "assets", "fonts")
W, H = 1080, 1920
FPS = 30

# ---------------------------------------------------------------- palette (STYLE_BIBLE §4)
PAL = {
    "bg0": 0xFF050608, "bg": 0xFF0B0D12, "night0": 0xFF0D1020, "night": 0xFF181C31,
    "set1": 0xFF1A1D26, "set2": 0xFF23262F, "set3": 0xFF2C303B, "edge": 0xFF3A3F4B,
    "white": 0xFFF4F5F8, "shade": 0xFFD5D8DE, "line": 0xFF1E2026, "ink": 0xFF121317,
    "red": 0xFFFF2E4B, "red2": 0xFFE82441, "red3": 0xFFC9203A,
    "warm": 0xFFFEE3AC, "warm2": 0xFFFFEED1, "cone": 0xFF64533C,
    "blue": 0xFF5B7BD6, "blue2": 0xFF3B5BBF,
    "grey": 0xFF8C919C, "grey2": 0xFF5C616B, "card": 0xFF16171C, "card2": 0xFF2A2C33,
    "figure": 0xFF9AA0AA,
}


def col(c, a=1.0):
    """Palette name or 0xAARRGGBB int -> skia color with alpha multiplier."""
    if isinstance(c, str):
        c = PAL[c]
    base_a = (c >> 24) & 0xFF
    return skia.ColorSetARGB(int(max(0, min(1, a)) * base_a), (c >> 16) & 0xFF, (c >> 8) & 0xFF, c & 0xFF)


def mix(c1, c2, t):
    if isinstance(c1, str):
        c1 = PAL[c1]
    if isinstance(c2, str):
        c2 = PAL[c2]
    t = max(0.0, min(1.0, t))
    ch = [int(((c1 >> s) & 0xFF) * (1 - t) + ((c2 >> s) & 0xFF) * t) for s in (24, 16, 8, 0)]
    return (ch[0] << 24) | (ch[1] << 16) | (ch[2] << 8) | ch[3]


# ---------------------------------------------------------------- fonts
_TF = {}
FONTS = {
    "poppins500": "Poppins-500.ttf", "poppins600": "Poppins-600.ttf", "poppins700": "Poppins-700.ttf",
    "poppins800": "Poppins-800.ttf", "poppins900": "Poppins-900.ttf",
    "inter600": "Inter-SemiBold.otf", "inter700": "Inter-Bold.otf", "inter800": "Inter-ExtraBold.otf",
    "mono": "JetBrainsMono-Bold.ttf",
}


def typeface(name):
    if name not in _TF:
        _TF[name] = skia.Typeface.MakeFromFile(os.path.join(FONT_DIR, FONTS[name]))
    return _TF[name]


def font(name, size):
    f = skia.Font(typeface(name), size)
    f.setSubpixel(True)
    f.setEdging(skia.Font.Edging.kSubpixelAntiAlias)
    return f


def text_width(txt, fnt, spacing=0.0):
    if not txt:
        return 0.0
    w = fnt.measureText(txt)
    return w + spacing * (len(txt) - 1)


def draw_text(c, txt, x, y, fnt, paint, align="center", spacing=0.0):
    """Draw text with baseline y; align center/left/right; optional letter spacing (px)."""
    w = text_width(txt, fnt, spacing)
    if align == "center":
        x0 = x - w / 2
    elif align == "right":
        x0 = x - w
    else:
        x0 = x
    if spacing == 0:
        c.drawString(txt, x0, y, fnt, paint)
    else:
        cx = x0
        for ch in txt:
            c.drawString(ch, cx, y, fnt, paint)
            cx += fnt.measureText(ch) + spacing
    return w


def cap_height(fnt):
    m = fnt.getMetrics()
    return m.fCapHeight if m.fCapHeight > 0 else fnt.getSize() * 0.7


# ---------------------------------------------------------------- paints
def fill(c, a=1.0, blur=0.0, blend=None):
    p = skia.Paint(AntiAlias=True, Color=col(c, a))
    if blur > 0:
        p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, blur))
    if blend is not None:
        p.setBlendMode(blend)
    return p


def stroke(c, w, a=1.0, cap="round", blur=0.0):
    p = skia.Paint(AntiAlias=True, Color=col(c, a), Style=skia.Paint.kStroke_Style, StrokeWidth=w)
    p.setStrokeCap(skia.Paint.kRound_Cap if cap == "round" else skia.Paint.kButt_Cap)
    p.setStrokeJoin(skia.Paint.kRound_Join)
    if blur > 0:
        p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, blur))
    return p


def lin_grad(p0, p1, colors, pos=None):
    return skia.GradientShader.MakeLinear([skia.Point(*p0), skia.Point(*p1)], colors, pos)


def rad_grad(center, r, colors, pos=None):
    return skia.GradientShader.MakeRadial(skia.Point(*center), max(1e-3, r), colors, pos)


def shader_paint(shader, a=1.0, blend=None, blur=0.0):
    p = skia.Paint(AntiAlias=True, Shader=shader)
    p.setAlphaf(max(0.0, min(1.0, a)))
    if blend is not None:
        p.setBlendMode(blend)
    if blur > 0:
        p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, blur))
    return p


def glow(c, x, y, r, color, a=1.0, blend=skia.BlendMode.kScreen):
    """Soft radial light."""
    p = shader_paint(rad_grad((x, y), r, [col(color, a), col(color, a * 0.35), col(color, 0)], [0, 0.35, 1]), blend=blend)
    c.drawCircle(x, y, r, p)


def rrect(x, y, w, h, r):
    return skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x, y, w, h), r, r)


def path_poly(pts, close=True):
    p = skia.Path()
    p.moveTo(*pts[0])
    for q in pts[1:]:
        p.lineTo(*q)
    if close:
        p.close()
    return p


# ---------------------------------------------------------------- easing
def clamp(x, a=0.0, b=1.0):
    return a if x < a else b if x > b else x


def lerp(a, b, t):
    return a + (b - a) * t


def ease_in_out(t):
    t = clamp(t)
    return t * t * (3 - 2 * t)


def ease_out(t):
    t = clamp(t)
    return 1 - (1 - t) ** 3


def ease_in(t):
    t = clamp(t)
    return t ** 3


def ease_out_back(t, s=1.70158):
    t = clamp(t) - 1
    return 1 + t * t * ((s + 1) * t + s)


def pop(t, dur=0.14):
    """Scale curve for text pop: 0.6 -> 1.12 -> 1.0 (STYLE_BIBLE §5)."""
    if t <= 0:
        return 0.6
    u = t / dur
    if u >= 1.6:
        return 1.0
    if u < 0.6:
        return lerp(0.6, 1.12, ease_out(u / 0.6))
    return lerp(1.12, 1.0, ease_in_out((u - 0.6) / 1.0))


def env(t, t0, t1, fin=0.15, fout=0.15):
    """0..1 envelope: fade in after t0, fade out before t1."""
    if t < t0 or t > t1:
        return 0.0
    a = 1.0
    if fin > 0:
        a = min(a, (t - t0) / fin)
    if fout > 0 and t1 < 1e8:
        a = min(a, (t1 - t) / fout)
    return clamp(a)


def noise1(t, seed=0.0):
    """Smooth deterministic pseudo-noise in [-1, 1]."""
    return (math.sin(t * 1.7 + seed * 12.9898) * 0.5 + math.sin(t * 2.9 + seed * 78.233) * 0.3
            + math.sin(t * 5.3 + seed * 37.719) * 0.2)
