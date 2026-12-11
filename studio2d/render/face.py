"""Faces: parametric eyes / brows / mouth, emotions as parameter sets (STYLE_BIBLE §2.2)."""
import math

import skia

from .gfx import col, fill, stroke, lerp, clamp

# eye: open | happy | closed | down (content closed) ; lid 0..1 ; eye_h scale
# brow: angle (+ angry: inner end down), lift (+ up), curve
# mouth: line | smile | frown | grin | o | open | wavy | smirk | talk ; mw width scale ; mo openness
BASE = dict(eye="open", eye_h=1.0, lid=0.0, look_x=0.0, look_y=0.0,
            brow_a=0.0, brow_lift=0.0, brow_show=1.0, brow_curve=0.15,
            mouth="line", mw=1.0, mo=0.0, mcurve=0.0,
            blush=0.0, tears=0.0, sweat=0.0, highlight=1.0)

EMOTIONS = {
    "neutral": dict(),
    "calm": dict(mouth="smile", mcurve=0.25, mw=0.8),
    "happy": dict(mouth="smile", mcurve=0.8, brow_lift=0.15, brow_a=-6),
    "joy": dict(eye="happy", mouth="grin", mo=0.8, brow_lift=0.3, brow_a=-8),
    "laugh": dict(eye="happy", mouth="grin", mo=1.0, brow_lift=0.35, brow_a=-10),
    "love": dict(eye="happy", mouth="smile", mcurve=0.9, blush=0.8, brow_lift=0.2, brow_a=-8),
    "content": dict(eye="down", mouth="smile", mcurve=0.7, brow_lift=0.1, brow_a=-5),
    "shy": dict(mouth="smile", mcurve=0.35, mw=0.6, blush=1.0, look_y=0.4, look_x=-0.3, brow_a=-12, brow_lift=0.1),
    "mischief": dict(mouth="smirk", mcurve=0.7, brow_a=14, brow_lift=0.0, lid=0.25),
    "smug": dict(mouth="smirk", mcurve=0.8, lid=0.45, brow_a=8),
    "sad": dict(mouth="frown", mcurve=0.5, mw=0.8, brow_a=-18, brow_lift=0.1, look_y=0.35, lid=0.2),
    "very_sad": dict(mouth="frown", mcurve=0.9, brow_a=-24, brow_lift=0.15, look_y=0.4, lid=0.3, tears=1.0),
    "cry": dict(eye="closed", mouth="open", mo=0.55, brow_a=-26, brow_lift=0.2, tears=1.0),
    "hurt": dict(mouth="wavy", mw=0.8, brow_a=-22, brow_lift=0.15, lid=0.15, look_y=0.2),
    "worried": dict(mouth="wavy", mw=0.75, brow_a=-20, brow_lift=0.25, eye_h=1.05),
    "anxious": dict(mouth="wavy", mw=0.9, brow_a=-22, brow_lift=0.3, eye_h=1.15, sweat=1.0),
    "surprised": dict(mouth="o", mo=0.6, brow_lift=0.55, eye_h=1.25, brow_a=-4),
    "shocked": dict(mouth="open", mo=1.0, brow_lift=0.7, eye_h=1.4, brow_a=-6, highlight=0.0),
    "angry": dict(mouth="frown", mcurve=0.35, brow_a=26, brow_lift=-0.1, eye_h=0.95),
    "furious": dict(mouth="open", mo=0.7, brow_a=32, brow_lift=-0.15, eye_h=1.0),
    "annoyed": dict(mouth="line", mw=0.85, brow_a=18, lid=0.35, look_x=-0.4),
    "suspicious": dict(mouth="line", mw=0.6, brow_a=14, lid=0.45, look_x=0.5),
    "bored": dict(mouth="line", mw=0.7, lid=0.55, brow_a=-4, brow_lift=-0.05, look_x=0.6),
    "cold": dict(mouth="line", mw=0.7, lid=0.3, brow_a=6, brow_show=0.0),
    "blank": dict(mouth="line", mw=0.6, brow_show=0.0),
    "thinking": dict(mouth="smirk", mcurve=-0.2, mw=0.6, look_x=0.6, look_y=-0.5, brow_a=-6, brow_lift=0.2),
    "confused": dict(mouth="wavy", mw=0.6, brow_a=-14, brow_lift=0.3, look_x=0.2),
    "tired": dict(mouth="line", mw=0.6, lid=0.6, brow_a=-10),
    "sleep": dict(eye="closed", mouth="line", mw=0.5, brow_a=-4, brow_lift=-0.05),
    "focused": dict(mouth="line", mw=0.7, brow_a=12, lid=0.15, look_y=0.35),
    "stressed": dict(mouth="frown", mcurve=0.3, brow_a=24, lid=0.1, sweat=1.0, eye_h=1.05),
    "pleading": dict(mouth="frown", mcurve=0.3, mw=0.6, brow_a=-24, brow_lift=0.3, eye_h=1.15),
    "hopeful": dict(mouth="smile", mcurve=0.4, mw=0.7, brow_a=-14, brow_lift=0.3, eye_h=1.1),
}
NUMERIC = [k for k, v in BASE.items() if not isinstance(v, str)]


def face_params(emotion, overrides=None):
    p = dict(BASE)
    p.update(EMOTIONS.get(emotion, {}))
    if overrides:
        p.update(overrides)
    return p


def blend_face(a, b, t):
    out = {}
    for k in BASE:
        if k in NUMERIC:
            out[k] = lerp(a[k], b[k], t)
        else:
            out[k] = b[k] if t >= 0.5 else a[k]
    # when switching mouth type, pass through "small"
    if a["mouth"] != b["mouth"]:
        out["mw"] *= 0.6 + 0.4 * abs(2 * t - 1)
    return out


def draw_face(c, R, dirn, p, talk=0.0, blink=0.0, skin=0xFFF4F5F8):
    """Face centred on the head centre (0,0), radius R; dirn = +1 facing right."""
    ink = col("ink")
    lw = max(1.2, 0.07 * R)
    fx = dirn * 0.12 * R + p["look_x"] * 0.07 * R * dirn
    fy = p["look_y"] * 0.06 * R
    ex = 0.36 * R
    ey = fy - 0.14 * R
    ew, eh = 0.22 * R, 0.29 * R * p["eye_h"]
    lid = clamp(max(p["lid"], blink))
    pk = skia.Paint(AntiAlias=True, Color=ink)
    for side in (-1, 1):
        # 3/4 view: the eye on the far side is a bit closer to the centre
        x = fx + side * ex * (0.88 if side == -dirn else 1.0)
        kind = p["eye"]
        if kind == "open" and lid > 0.92:
            kind = "closed"
        if kind == "open":
            c.save()
            top = ey - eh / 2 + lid * eh
            c.clipRect(skia.Rect.MakeLTRB(x - ew, top, x + ew, ey + eh))
            c.drawOval(skia.Rect.MakeXYWH(x - ew / 2, ey - eh / 2, ew, eh), pk)
            c.restore()
            if lid > 0.12:
                c.drawLine(x - ew * 0.62, top, x + ew * 0.62, top + side * dirn * 0.0, stroke("ink", lw * 0.9))
            if p["highlight"] > 0.5 and R > 55 and lid < 0.5:
                c.drawCircle(x + ew * 0.18, ey - eh * 0.2, ew * 0.16, fill(0xFFFFFFFF, 0.9))
        elif kind == "happy":
            path = skia.Path()
            path.moveTo(x - ew * 0.75, ey + eh * 0.15)
            path.quadTo(x, ey - eh * 0.65, x + ew * 0.75, ey + eh * 0.15)
            c.drawPath(path, stroke("ink", lw * 1.1))
        elif kind == "down":
            path = skia.Path()
            path.moveTo(x - ew * 0.75, ey - eh * 0.05)
            path.quadTo(x, ey + eh * 0.5, x + ew * 0.75, ey - eh * 0.05)
            c.drawPath(path, stroke("ink", lw * 1.1))
        else:  # closed
            c.drawLine(x - ew * 0.7, ey + eh * 0.1, x + ew * 0.7, ey + eh * 0.1, stroke("ink", lw))
        # tears
        if p["tears"] > 0.05:
            tp = fill(0xFFA9CBFF, 0.85 * p["tears"])
            c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x - ew * 0.22, ey + eh * 0.45, ew * 0.44, R * 0.55 * p["tears"]),
                                              ew * 0.22, ew * 0.22), tp)
        # brows
        if p["brow_show"] > 0.05:
            by = ey - eh / 2 - 0.13 * R - p["brow_lift"] * 0.16 * R
            bl = 0.3 * R
            a = math.radians(p["brow_a"])
            # inner end is the one towards the centre of the face
            inner = (x - side * bl * 0.45, by + math.sin(a) * bl * 0.5)
            outer = (x + side * bl * 0.55, by - math.sin(a) * bl * 0.5)
            path = skia.Path()
            path.moveTo(*inner)
            mx, my = (inner[0] + outer[0]) / 2, (inner[1] + outer[1]) / 2 - p["brow_curve"] * 0.12 * R
            path.quadTo(mx, my, *outer)
            c.drawPath(path, stroke("ink", lw * 0.95, a=p["brow_show"]))
    # blush
    if p["blush"] > 0.05:
        for side in (-1, 1):
            x = fx + side * ex * 1.15
            c.drawOval(skia.Rect.MakeXYWH(x - 0.13 * R, ey + 0.2 * R, 0.26 * R, 0.12 * R), fill("red", 0.35 * p["blush"], blur=0.04 * R))
    # mouth
    mx, my = fx, fy + 0.33 * R
    mw = 0.36 * R * p["mw"]
    kind = p["mouth"]
    mo = p["mo"]
    if talk > 0.01 and kind in ("line", "smile", "frown", "smirk", "wavy"):
        kind, mo = "talk", talk
    if kind == "line":
        c.drawLine(mx - mw / 2, my, mx + mw / 2, my, stroke("ink", lw))
    elif kind in ("smile", "frown"):
        s = 1 if kind == "smile" else -1
        path = skia.Path()
        path.moveTo(mx - mw / 2, my - s * 0.02 * R)
        path.quadTo(mx, my + s * p["mcurve"] * 0.22 * R, mx + mw / 2, my - s * 0.02 * R)
        c.drawPath(path, stroke("ink", lw))
    elif kind == "smirk":
        path = skia.Path()
        path.moveTo(mx - mw / 2, my + 0.02 * R)
        path.quadTo(mx + mw * 0.05, my + 0.07 * R, mx + mw / 2 * dirn * 0 + mw / 2, my - p["mcurve"] * 0.12 * R)
        if dirn < 0:
            c.save()
            c.translate(2 * mx, 0)
            c.scale(-1, 1)
            c.drawPath(path, stroke("ink", lw))
            c.restore()
        else:
            c.drawPath(path, stroke("ink", lw))
    elif kind == "wavy":
        path = skia.Path()
        n = 4
        path.moveTo(mx - mw / 2, my)
        for i in range(n):
            x0 = mx - mw / 2 + mw * (i + 0.5) / n
            x1 = mx - mw / 2 + mw * (i + 1) / n
            path.quadTo(x0, my + (0.06 if i % 2 == 0 else -0.06) * R, x1, my)
        c.drawPath(path, stroke("ink", lw * 0.9))
    elif kind == "grin":
        h = 0.12 * R + 0.14 * R * mo
        path = skia.Path()
        path.moveTo(mx - mw * 0.55, my - 0.03 * R)
        path.lineTo(mx + mw * 0.55, my - 0.03 * R)
        path.quadTo(mx + mw * 0.5, my + h, mx, my + h)
        path.quadTo(mx - mw * 0.5, my + h, mx - mw * 0.55, my - 0.03 * R)
        path.close()
        c.drawPath(path, pk)
        if mo > 0.5:
            c.save()
            c.clipPath(path, doAntiAlias=True)
            c.drawOval(skia.Rect.MakeXYWH(mx - mw * 0.28, my + h * 0.45, mw * 0.56, h * 0.8), fill(0xFFE0485E))
            c.restore()
    elif kind in ("o", "open", "talk"):
        if kind == "o":
            w, h = 0.16 * R + 0.06 * R * mo, 0.2 * R + 0.1 * R * mo
        elif kind == "open":
            w, h = 0.28 * R, 0.16 * R + 0.2 * R * mo
        else:
            w, h = 0.24 * R, 0.05 * R + 0.17 * R * mo
        c.drawOval(skia.Rect.MakeXYWH(mx - w / 2, my - h / 2 + 0.02 * R, w, h), pk)
    # sweat drop
    if p["sweat"] > 0.05:
        sx, sy = -dirn * 0.82 * R, -0.35 * R
        path = skia.Path()
        path.moveTo(sx, sy - 0.16 * R)
        path.quadTo(sx + 0.1 * R, sy + 0.02 * R, sx, sy + 0.08 * R)
        path.quadTo(sx - 0.1 * R, sy + 0.02 * R, sx, sy - 0.16 * R)
        c.drawPath(path, fill(0xFFA9CBFF, 0.9 * p["sweat"]))
