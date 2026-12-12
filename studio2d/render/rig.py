"""Character rig: proportions, poses, forward kinematics and drawing (STYLE_BIBLE §2).

Angles in degrees. Limb angle 0 = hanging straight down, + = rotating towards the facing direction.
Arms rotate with the torso (lean); legs are absolute. Elbow + bends the forearm forward/up,
knee + bends the shin backwards. Standing poses are grounded automatically (lowest foot on y=0).
"""
import math
from dataclasses import dataclass, field

import skia

from .gfx import col, fill, stroke, rad_grad, lin_grad, shader_paint, lerp, clamp, noise1
from .face import draw_face

# proportions (fraction of the character height H) — measured on the references
PM = dict(R=0.135, neck=0.004, torso=0.40, tw=0.14, upper=0.2, fore=0.19, arm_w=0.066,
          thigh=0.168, shin=0.16, leg_w=0.074, hip_sep=0.033, outline=0.0105, sh_drop=0.045, sh_off=0.066)
PF = dict(PM, R=0.126, neck=0.02, torso=0.33, tw=0.085, upper=0.18, fore=0.17, arm_w=0.062,
          thigh=0.185, shin=0.175, leg_w=0.066, hip_sep=0.03, sh_off=0.052)
P = PM


def props_of(cd):
    return PF if cd.gender == "f" else PM


@dataclass
class CharDef:
    name: str
    gender: str = "m"          # m | f
    height: float = 470.0      # px at zoom 1
    accessory: list = field(default_factory=list)   # beanie, glasses, tie, tuft, beard, bow
    tint: int = 0xFFF4F5F8     # body colour (background figures are grey)
    tie_color: int = 0xFFFF2E4B
    leg_scale: float = 1.0


# ------------------------------------------------------------------ poses
POSE0 = dict(lean=0.0, head=0.0, aF=6.0, eF=8.0, aB=-5.0, eB=6.0, lF=2.0, kF=0.0, lB=-2.0, kB=0.0,
             mode=0.0, seat=0.24, hipx=0.0, hipy=0.0, rot=0.0, hand="", bust=0.0)
# mode 0 = grounded (stand), 1 = seated at `seat`*H, 2 = free (hipy absolute, fraction of H above floor)

POSES = {
    "stand": dict(),
    "bust": dict(bust=1.0),
    "relaxed": dict(aF=10, eF=14, aB=-10, eB=12),
    "hands_hips": dict(aF=28, eF=-115, aB=-28, eB=115),
    "arms_crossed": dict(aF=18, eF=118, aB=10, eB=125, head=-3),
    "point": dict(aF=88, eF=2, aB=-6, eB=10, lean=-2),
    "point_up": dict(aF=150, eF=5, aB=-4, eB=10),
    "accuse": dict(aF=92, eF=-2, aB=-14, eB=20, lean=6, head=4),
    "wave": dict(aF=145, eF=35, aB=-5, eB=8),
    "raise_hand": dict(aF=165, eF=8, aB=-5, eB=8),
    "reach": dict(aF=78, eF=6, aB=30, eB=20, lean=8, head=4),
    "reach_both": dict(aF=78, eF=6, aB=70, eB=6, lean=10, head=4),
    "offer": dict(aF=62, eF=30, aB=55, eB=35, lean=4),
    "give": dict(aF=75, eF=10, aB=-5, eB=12, lean=6),
    "push": dict(aF=90, eF=0, aB=80, eB=0, lean=-6),
    "stop_hand": dict(aF=85, eF=70, aB=-8, eB=10, lean=-6, head=-4),
    "think": dict(aF=22, eF=150, aB=15, eB=95, head=-6),
    "chin": dict(aF=20, eF=155, aB=12, eB=100, head=4),
    "shrug": dict(aF=35, eF=-70, aB=-35, eB=70, head=-8),
    "surprised": dict(aF=40, eF=100, aB=-40, eB=-100, lean=-6, head=-4),
    "hands_up": dict(aF=150, eF=20, aB=-150, eB=-20, lean=-4),
    "cheer": dict(aF=160, eF=10, aB=-160, eB=-10, head=-8),
    "facepalm": dict(aF=30, eF=145, aB=-6, eB=8, head=14, lean=6),
    "head_hands": dict(aF=40, eF=150, aB=-40, eB=-150, head=14, lean=10),
    "cry": dict(aF=30, eF=148, aB=-30, eB=-148, head=16, lean=10),
    "sad": dict(aF=2, eF=4, aB=-2, eB=4, lean=8, head=18),
    "dejected": dict(aF=0, eF=0, aB=0, eB=0, lean=14, head=24),
    "angry": dict(aF=20, eF=30, aB=-20, eB=-30, lean=8, head=6),
    "fists": dict(aF=15, eF=70, aB=-15, eB=-70, lean=6, head=4),
    "phone": dict(aF=22, eF=118, aB=8, eB=92, head=14, lean=2, hand="phone"),
    "phone_up": dict(aF=45, eF=95, aB=6, eB=10, head=-2, hand="phone"),
    "phone_ear": dict(aF=20, eF=160, aB=-5, eB=10, head=6, hand="phone"),
    "phone_show": dict(aF=80, eF=20, aB=-5, eB=10, lean=4, hand="phone"),
    "hold_chest": dict(aF=20, eF=125, aB=12, eB=120, head=10),
    "hug": dict(aF=80, eF=55, aB=72, eB=60, lean=8, head=8),
    "hold_hand": dict(aF=28, eF=12, aB=-6, eB=8),
    "lean_on": dict(aF=55, eF=40, aB=-10, eB=10, lean=12, head=8),
    "drink": dict(aF=30, eF=150, aB=-5, eB=10, head=-12, hand="cup"),
    "hold_cup": dict(aF=20, eF=95, aB=-5, eB=10, hand="cup"),
    "look_back": dict(aF=-4, eF=4, aB=4, eB=4, head=-6),
    "bow_head": dict(aF=0, eF=4, aB=0, eB=4, head=26, lean=4),
    "kneel": dict(lF=80, kF=90, lB=-8, kB=100, aF=10, eF=10, aB=-8, eB=10, mode=2.0, hipy=0.24),
    "crouch": dict(lF=60, kF=120, lB=50, kB=120, lean=20, mode=0.0),
    "sit": dict(mode=1.0, lF=88, kF=88, lB=84, kB=84, aF=22, eF=50, aB=14, eB=50, lean=-2),
    "sit_relaxed": dict(mode=1.0, lF=86, kF=80, lB=80, kB=76, aF=-15, eF=10, aB=-25, eB=10, lean=-8, head=-4),
    "sit_lean": dict(mode=1.0, lF=88, kF=88, lB=84, kB=84, aF=48, eF=36, aB=30, eB=48, lean=10, head=6),
    "sit_slump": dict(mode=1.0, lF=86, kF=86, lB=82, kB=82, aF=10, eF=40, aB=6, eB=40, lean=18, head=22),
    "sit_phone": dict(mode=1.0, lF=88, kF=88, lB=84, kB=84, aF=30, eF=110, aB=20, eB=95, lean=6, head=16, hand="phone"),
    "sit_type": dict(mode=1.0, lF=88, kF=88, lB=84, kB=84, aF=62, eF=28, aB=55, eB=30, lean=8, head=10),
    "sit_point": dict(mode=1.0, lF=88, kF=88, lB=84, kB=84, aF=86, eF=4, aB=14, eB=50, lean=0),
    "sit_hands_face": dict(mode=1.0, lF=88, kF=88, lB=84, kB=84, aF=35, eF=150, aB=-35, eB=-150, lean=14, head=16),
    "sit_eat": dict(mode=1.0, lF=88, kF=88, lB=84, kB=84, aF=70, eF=60, aB=40, eB=40, lean=8),
    "lie": dict(mode=2.0, hipy=0.06, rot=-90, lF=0, kF=0, lB=4, kB=6, aF=170, eF=0, aB=20, eB=30, head=-8),
    "lie_phone": dict(mode=2.0, hipy=0.06, rot=-90, lF=0, kF=0, lB=6, kB=10, aF=120, eF=40, aB=10, eB=20, head=-10, hand="phone"),
    "fallen": dict(mode=2.0, hipy=0.05, rot=-90, lF=6, kF=30, lB=-4, kB=12, aF=150, eF=20, aB=40, eB=30, head=10),
}


def pose(name, **kw):
    p = dict(POSE0)
    p.update(POSES.get(name, {}))
    p.update(kw)
    return p


def blend_pose(a, b, t):
    out = {}
    for k, v in POSE0.items():
        if isinstance(v, str):
            out[k] = b[k] if t >= 0.5 else a[k]
        else:
            out[k] = lerp(a[k], b[k], t)
    return out


# ------------------------------------------------------------------ procedural motion layers
def walk_layer(p, phase, amp=1.0, run=False):
    """Overlay a walk/run cycle (phase in cycles) on a pose."""
    s = math.sin(phase * 2 * math.pi)
    c2 = math.cos(phase * 2 * math.pi)
    A = (34 if run else 24) * amp
    p = dict(p)
    p["lF"], p["lB"] = A * s, -A * s
    p["kF"] = max(0.0, (40 if run else 26) * amp * max(0, -c2) + 6 * amp)
    p["kB"] = max(0.0, (40 if run else 26) * amp * max(0, c2) + 6 * amp)
    if not p.get("hand"):
        p["aF"], p["aB"] = -A * 0.8 * s + (30 if run else 4), A * 0.8 * s + (30 if run else -4)
        p["eF"] = p["eB"] = (85 if run else 16)
    p["lean"] = p["lean"] + (12 if run else 3) * amp
    p["hipy"] = p.get("hipy", 0) + 0.012 * amp * abs(c2)
    return p


def idle_layer(p, t, seed, energy=1.0):
    """Breathing + micro sway so nobody is ever frozen (STYLE_BIBLE §2.3)."""
    p = dict(p)
    br = math.sin(t * 2 * math.pi * 0.8 + seed)
    p["aF"] += 2.5 * energy * noise1(t * 0.9, seed)
    p["aB"] += 2.0 * energy * noise1(t * 0.8, seed + 3)
    p["eF"] += 3.0 * energy * noise1(t * 1.1, seed + 5)
    p["eB"] += 3.0 * energy * noise1(t * 1.0, seed + 7)
    p["head"] += 2.0 * energy * noise1(t * 0.6, seed + 9)
    p["lean"] += 0.8 * energy * br
    p["breath"] = br
    return p


# ------------------------------------------------------------------ kinematics
def _seg(p0, ang, L, d):
    a = math.radians(ang)
    return (p0[0] + d * math.sin(a) * L, p0[1] + math.cos(a) * L)


def skeleton(cd: CharDef, p, d):
    """Return joint positions relative to the feet anchor (x=0, floor y=0), before body rotation."""
    Hh = cd.height
    P = props_of(cd)
    th, sh = P["thigh"] * Hh * cd.leg_scale, P["shin"] * Hh * cd.leg_scale

    def leg_drop(l, k):
        return math.cos(math.radians(l)) * th + math.cos(math.radians(l - k)) * sh

    mode = int(round(p["mode"]))
    if mode == 0:
        hip_y = -max(leg_drop(p["lF"], p["kF"]), leg_drop(p["lB"], p["kB"])) - p["hipy"] * Hh
    elif mode == 1:
        hip_y = -p["seat"] * Hh
    else:
        hip_y = -p["hipy"] * Hh
    hip = (p["hipx"] * Hh, hip_y)
    lean = p["lean"]
    up = (d * math.sin(math.radians(lean)), -math.cos(math.radians(lean)))
    fwd = (d * math.cos(math.radians(lean)), math.sin(math.radians(lean)))
    T = P["torso"] * Hh
    base = (hip[0] + up[0] * 0.02 * Hh, hip[1] + up[1] * 0.02 * Hh)
    shoulder = (hip[0] + up[0] * T, hip[1] + up[1] * T)
    hd = P["R"] * Hh + P["neck"] * Hh
    ha = math.radians(lean + p["head"])
    head = (shoulder[0] + d * math.sin(ha) * hd, shoulder[1] - math.cos(ha) * hd)
    J = dict(hip=hip, base=base, shoulder=shoulder, head=head, up=up, fwd=fwd)
    for side, s in (("F", 1), ("B", -1)):
        root = (shoulder[0] - up[0] * P["sh_drop"] * Hh + fwd[0] * s * P["sh_off"] * Hh,
                shoulder[1] - up[1] * P["sh_drop"] * Hh + fwd[1] * s * P["sh_off"] * Hh)
        ua = lean + p["a" + side]
        el = _seg(root, ua, P["upper"] * Hh, d)
        ha2 = ua + p["e" + side]
        hand = _seg(el, ha2, P["fore"] * Hh, d)
        J["arm" + side] = (root, el, hand, ha2)
        lr = (hip[0] + d * s * P["hip_sep"] * Hh, hip[1])
        kn = _seg(lr, p["l" + side], th, d)
        ft = _seg(kn, p["l" + side] - p["k" + side], sh, d)
        J["leg" + side] = (lr, kn, ft)
    return J


# ------------------------------------------------------------------ drawing
def _limb(c, pts, w, o, body, line, shade=None):
    path = skia.Path()
    path.moveTo(*pts[0])
    for q in pts[1:]:
        path.lineTo(*q)
    c.drawPath(path, stroke(line, w + 2 * o))
    c.drawPath(path, stroke(shade if shade is not None else body, w))


def draw_prop_in_hand(c, kind, hand, ang, Hh, d, t=0.0, glow_a=1.0):
    if not kind:
        return
    c.save()
    c.translate(*hand)
    if kind == "phone":
        w, h = 0.075 * Hh, 0.125 * Hh
        c.rotate(-d * 8)
        # screen glow
        g = shader_paint(rad_grad((0, -h * 0.1), 0.32 * Hh, [col("blue", 0.45 * glow_a), col("blue2", 0.12 * glow_a), col("blue2", 0)], [0, 0.4, 1]),
                         blend=skia.BlendMode.kScreen)
        c.drawCircle(0, -h * 0.1, 0.32 * Hh, g)
        r = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-w / 2, -h * 0.75, w, h), w * 0.18, w * 0.18)
        c.drawRRect(r, fill(0xFF1A1C24))
        c.drawRRect(r, stroke(0xFF3A3F4B, max(1, 0.004 * Hh)))
        sr = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-w / 2 + w * 0.1, -h * 0.75 + w * 0.12, w * 0.8, h - w * 0.24), w * 0.1, w * 0.1)
        c.drawRRect(sr, shader_paint(skia.GradientShader.MakeLinear([skia.Point(0, -h * 0.7), skia.Point(0, h * 0.2)],
                                                                    [col(0xFF8FA8F0), col("blue")])))
        c.drawRect(skia.Rect.MakeXYWH(-w * 0.3, -h * 0.55, w * 0.6, h * 0.06), fill(0xFFFFFFFF, 0.8))
        c.drawRect(skia.Rect.MakeXYWH(-w * 0.3, -h * 0.4, w * 0.45, h * 0.06), fill(0xFFFFFFFF, 0.6))
    elif kind == "cup":
        w, h = 0.07 * Hh, 0.075 * Hh
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-w / 2, -h * 0.8, w, h), w * 0.12, w * 0.12), fill(0xFFF4F5F8))
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-w / 2, -h * 0.8, w, h), w * 0.12, w * 0.12), stroke("line", 0.008 * Hh))
        c.drawRect(skia.Rect.MakeXYWH(-w / 2, -h * 0.45, w, h * 0.22), fill("red"))
        for k in range(2):  # steam
            x0 = -w * 0.2 + k * w * 0.4
            ph = t * 1.5 + k
            pth = skia.Path()
            pth.moveTo(x0, -h * 0.95)
            pth.cubicTo(x0 + w * 0.25 * math.sin(ph), -h * 1.25, x0 - w * 0.25 * math.sin(ph), -h * 1.5, x0, -h * 1.8)
            c.drawPath(pth, stroke(0xFFFFFFFF, 0.006 * Hh, a=0.35))
    elif kind == "glass":
        w = 0.05 * Hh
        c.drawLine(0, -0.02 * Hh, 0, -0.08 * Hh, stroke(0xFFE8E8EE, 0.006 * Hh))
        pth = skia.Path()
        pth.moveTo(-w / 2, -0.16 * Hh)
        pth.lineTo(w / 2, -0.16 * Hh)
        pth.quadTo(w / 2, -0.08 * Hh, 0, -0.08 * Hh)
        pth.quadTo(-w / 2, -0.08 * Hh, -w / 2, -0.16 * Hh)
        c.drawPath(pth, fill(0xFF9E1B32))
        c.drawPath(pth, stroke(0xFFE8E8EE, 0.005 * Hh))
    elif kind == "bouquet":
        c.rotate(-d * 10)
        c.drawLine(0, 0, 0, -0.12 * Hh, stroke(0xFF4A6B4F, 0.01 * Hh))
        for k, (dx, dy) in enumerate(((-0.03, -0.14), (0.03, -0.15), (0, -0.18), (-0.04, -0.19), (0.04, -0.2))):
            c.drawCircle(dx * Hh, dy * Hh, 0.03 * Hh, fill("red2"))
            c.drawCircle(dx * Hh, dy * Hh, 0.03 * Hh, stroke(0xFF8E1428, 0.004 * Hh))
    elif kind == "paper":
        c.rotate(d * 6)
        r = skia.Rect.MakeXYWH(-0.045 * Hh, -0.13 * Hh, 0.09 * Hh, 0.12 * Hh)
        c.drawRect(r, fill(0xFFF0F1F4))
        c.drawRect(r, stroke("line", 0.005 * Hh))
        for k in range(4):
            c.drawLine(-0.03 * Hh, (-0.11 + k * 0.025) * Hh, 0.03 * Hh, (-0.11 + k * 0.025) * Hh, stroke(0xFF9A9EA8, 0.006 * Hh))
    elif kind == "bag":
        r = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-0.06 * Hh, 0.02 * Hh, 0.12 * Hh, 0.1 * Hh), 0.015 * Hh, 0.015 * Hh)
        c.drawRRect(r, fill(0xFF2C303B))
        c.drawLine(-0.03 * Hh, 0.02 * Hh, 0, -0.01 * Hh, stroke(0xFF2C303B, 0.008 * Hh))
        c.drawLine(0.03 * Hh, 0.02 * Hh, 0, -0.01 * Hh, stroke(0xFF2C303B, 0.008 * Hh))
    elif kind == "fries":
        for k, (dx, ln, rot) in enumerate(((-0.025, 0.07, -12), (-0.008, 0.085, -4), (0.01, 0.08, 5), (0.027, 0.065, 14), (0.0, 0.06, 0))):
            c.save()
            c.translate(dx * Hh, -0.07 * Hh)
            c.rotate(rot)
            r = skia.Rect.MakeXYWH(-0.006 * Hh, -ln * Hh, 0.012 * Hh, ln * Hh)
            c.drawRect(r, fill(0xFFF2E6C4))
            c.drawRect(r, stroke(0xFFB89C5A, 0.002 * Hh))
            c.restore()
        pth = skia.Path()
        pth.moveTo(-0.045 * Hh, -0.085 * Hh)
        pth.lineTo(0.045 * Hh, -0.085 * Hh)
        pth.lineTo(0.032 * Hh, 0.0)
        pth.lineTo(-0.032 * Hh, 0.0)
        pth.close()
        c.drawPath(pth, fill("red2"))
        c.drawPath(pth, stroke(0xFF8E1428, 0.004 * Hh))
    elif kind == "umbrella":
        c.drawLine(0, 0.03 * Hh, 0, -0.55 * Hh, stroke(0xFF6B6F7A, 0.008 * Hh))
        pth = skia.Path()
        pth.moveTo(-0.42 * Hh, -0.45 * Hh)
        pth.quadTo(0, -0.78 * Hh, 0.42 * Hh, -0.45 * Hh)
        pth.close()
        c.drawPath(pth, fill(0xFF1A1C24, 0.85))
        for k in range(-3, 4):
            c.drawLine(0, -0.6 * Hh, k * 0.12 * Hh, -0.46 * Hh, stroke(0xFF3A3F4B, 0.004 * Hh))
        arc = skia.Path()
        arc.moveTo(-0.42 * Hh, -0.45 * Hh)
        arc.quadTo(0, -0.78 * Hh, 0.42 * Hh, -0.45 * Hh)
        c.drawPath(arc, stroke("red", 0.012 * Hh, blur=0))
        c.drawPath(arc, stroke("red", 0.03 * Hh, a=0.35, blur=0.02 * Hh))
    c.restore()


def bust_head_y(R):
    return -(1.55 * R + 0.22 * R + R)


def draw_bust(c, cd, p, d, face, talk, blink, t, alpha):
    """Close-up bust (STYLE_BIBLE §6, very close shot): shoulder dome + neck + head. Anchor = dome bottom."""
    P = props_of(cd)
    Hh = cd.height
    R = P["R"] * Hh
    o = P["outline"] * Hh * 0.7
    line, body = col("line"), cd.tint
    if alpha < 0.999:
        c.saveLayerAlpha(None, int(255 * clamp(alpha)))
    br = 0.8 * math.sin(t * 2 * math.pi * 0.8)
    c.save()
    c.translate(0, br)
    dw, dh = 1.45 * R, 1.55 * R
    # torso continues below the frame and falls off into the dark (keeps the caption zone readable)
    ext = skia.Rect.MakeLTRB(-dw, -2, dw, 1.2 * R)
    c.drawRect(ext, shader_paint(lin_grad((0, -2), (0, 1.2 * R), [col(0xFF7E828B), col(0xFF30333A, 0.55), col(0xFF000000, 0)], [0, 0.4, 1])))
    dome = skia.Path()
    dome.moveTo(-dw, 0)
    dome.cubicTo(-dw, -dh * 0.75, -dw * 0.55, -dh, 0, -dh)
    dome.cubicTo(dw * 0.55, -dh, dw, -dh * 0.75, dw, 0)
    dome.close()
    c.drawPath(dome, stroke(line, 2 * o))
    c.drawPath(dome, shader_paint(rad_grad((0, -dh * 0.9), dw * 1.3, [col(0xFFFFFFFF), col(body), col(0xFFC9CCD3)], [0, 0.5, 1])))
    nk = skia.Rect.MakeXYWH(-0.2 * R, -dh - 0.3 * R, 0.4 * R, 0.42 * R)
    c.drawRect(nk, fill(line))
    c.drawRect(skia.Rect.MakeXYWH(-0.2 * R + o, -dh - 0.3 * R, 0.4 * R - 2 * o, 0.42 * R + o), fill(body))
    collar = skia.Path()
    collar.moveTo(-0.5 * R, -dh + 0.02 * R)
    collar.quadTo(0, -dh + 0.22 * R, 0.5 * R, -dh + 0.02 * R)
    c.drawPath(collar, stroke(0xFFB9BCC4, o * 1.2))
    hy = bust_head_y(R)
    J = dict(head=(0.0, hy), up=(0.0, -1.0))
    _draw_head(c, cd, J, Hh, o, body, line, d, face, talk, blink, t)
    c.restore()
    if alpha < 0.999:
        c.restore()


def draw_character(c, cd: CharDef, p, d=1, face=None, talk=0.0, blink=0.0, t=0.0, alpha=1.0, extra_prop=None):
    """Draw character with feet anchor at canvas origin (0,0). p = pose dict; d = facing (+1 right)."""
    if p.get("bust", 0) > 0.5:
        return draw_bust(c, cd, p, d, face, talk, blink, t, alpha)
    Hh = cd.height
    P = props_of(cd)
    J = skeleton(cd, p, d)
    o = P["outline"] * Hh
    body = cd.tint
    line = col("line") if cd.tint == 0xFFF4F5F8 else col(0xFF2A2D35)
    shade = 0xFFD9DCE2 if cd.tint == 0xFFF4F5F8 else 0xFF868C96
    use_layer = alpha < 0.999
    if use_layer:
        c.saveLayerAlpha(None, int(255 * clamp(alpha)))
    c.save()
    if abs(p["rot"]) > 0.01:
        c.translate(*J["hip"])
        c.rotate(p["rot"] * d)
        c.translate(-J["hip"][0], -J["hip"][1])
    aw, lw = P["arm_w"] * Hh, P["leg_w"] * Hh
    rF, eF, hF, angF = J["armF"]
    rB, eB, hB, angB = J["armB"]
    legF, legB = J["legF"], J["legB"]
    hand = p.get("hand", "") or ""
    # back arm (+ its prop when it is a two-hand prop)
    _limb(c, [rB, eB, hB], aw, o, body, line, shade)
    # legs + torso
    if cd.gender == "f":
        _limb(c, list(legB), lw, o, body, line, shade)
        _limb(c, list(legF), lw, o, body, line)
        _draw_female_torso(c, J, Hh, o, body, line, d)
    else:
        _limb(c, list(legB), lw, o, body, line, shade)
        sh, base = J["shoulder"], J["base"]
        c.drawLine(*base, *sh, stroke(line, P["tw"] * Hh + 2 * o))
        c.drawLine(*base, *sh, stroke(body, P["tw"] * Hh))
        _limb(c, list(legF), lw, o, body, line)
        if "tie" in cd.accessory:
            up = J["up"]
            a0 = (sh[0] - up[0] * 0.03 * Hh, sh[1] - up[1] * 0.03 * Hh)
            pth = skia.Path()
            pth.moveTo(*a0)
            pth.lineTo(a0[0] - up[0] * 0.13 * Hh + 0.012 * Hh, a0[1] - up[1] * 0.13 * Hh)
            pth.lineTo(a0[0] - up[0] * 0.15 * Hh, a0[1] - up[1] * 0.15 * Hh)
            pth.lineTo(a0[0] - up[0] * 0.13 * Hh - 0.012 * Hh, a0[1] - up[1] * 0.13 * Hh)
            pth.close()
            c.drawPath(pth, fill(cd.tie_color))
    # head
    _draw_head(c, cd, J, Hh, o, body, line, d, face, talk, blink, t)
    # front arm and its prop
    if hand in ("umbrella",):
        draw_prop_in_hand(c, hand, hF, angF, Hh, d, t)
    _limb(c, [rF, eF, hF], aw, o, body, line)
    if hand and hand not in ("umbrella",):
        draw_prop_in_hand(c, hand, hF, angF, Hh, d, t)
    if extra_prop:
        draw_prop_in_hand(c, extra_prop, hB, angB, Hh, d, t)
    c.restore()
    if use_layer:
        c.restore()
    return J


def _draw_female_torso(c, J, Hh, o, body, line, d):
    hip, sh, up, fwd = J["hip"], J["shoulder"], J["up"], J["fwd"]
    waist = (hip[0] + up[0] * 0.16 * Hh, hip[1] + up[1] * 0.16 * Hh)
    # bodice
    c.drawLine(*waist, *sh, stroke(line, PF["tw"] * Hh + 2 * o))
    c.drawLine(*waist, *sh, stroke(body, PF["tw"] * Hh))
    # skirt: trapezoid from the waist to the hem
    hem_c = (hip[0] - up[0] * 0.09 * Hh, hip[1] - up[1] * 0.09 * Hh)
    tw, bw = 0.046 * Hh, 0.118 * Hh
    pts = [(waist[0] - fwd[0] * tw, waist[1] - fwd[1] * tw), (waist[0] + fwd[0] * tw, waist[1] + fwd[1] * tw),
           (hem_c[0] + fwd[0] * bw, hem_c[1] + fwd[1] * bw), (hem_c[0] - fwd[0] * bw, hem_c[1] - fwd[1] * bw)]
    pth = skia.Path()
    pth.moveTo(*pts[0])
    pth.lineTo(*pts[1])
    pth.lineTo(*pts[2])
    pth.quadTo(hem_c[0] - up[0] * 0.012 * Hh, hem_c[1] - up[1] * 0.012 * Hh, *pts[3])
    pth.close()
    sp = stroke(line, 2 * o)
    c.drawPath(pth, sp)
    c.drawPath(pth, fill(body))
    # belt
    c.drawLine(waist[0] - fwd[0] * 0.048 * Hh, waist[1] - fwd[1] * 0.048 * Hh,
               waist[0] + fwd[0] * 0.048 * Hh, waist[1] + fwd[1] * 0.048 * Hh, stroke(line, o * 1.3, cap="butt"))


def _draw_head(c, cd, J, Hh, o, body, line, d, face, talk, blink, t):
    hx, hy = J["head"]
    R = props_of(cd)["R"] * Hh
    tilt = J["up"]
    c.save()
    c.translate(hx, hy)
    c.rotate(d * (math.degrees(math.atan2(tilt[0] * d, -tilt[1]))) * 0.0)
    if cd.gender == "f":
        # ponytail: big teardrop sweeping back and down from the top-back of the skull
        sway = 5 * noise1(t * 1.3, len(cd.name))
        c.save()
        c.rotate(-d * sway)
        pth = skia.Path()
        pth.moveTo(-d * 0.3 * R, -1.0 * R)
        pth.cubicTo(-d * 1.15 * R, -1.2 * R, -d * 1.6 * R, -0.25 * R, -d * 1.42 * R, 0.62 * R)
        pth.cubicTo(-d * 1.22 * R, 0.05 * R, -d * 1.02 * R, -0.25 * R, -d * 0.8 * R, -0.42 * R)
        pth.close()
        c.drawPath(pth, stroke(line, 2 * o))
        c.drawPath(pth, fill(body))
        c.restore()
    # head disc with soft shading
    c.drawCircle(0, 0, R + o, fill(line))
    sh = shader_paint(rad_grad((-d * 0.25 * R, -0.3 * R), 1.35 * R, [col(0xFFFFFFFF if body == 0xFFF4F5F8 else body), col(body), col(0xFFDADDE3 if body == 0xFFF4F5F8 else body)], [0, 0.55, 1]))
    c.drawCircle(0, 0, R, sh)
    if cd.gender == "f":
        # hair line + scrunchie
        arc = skia.Path()
        arc.moveTo(-d * R * 0.55, -R * 0.72)
        arc.quadTo(d * R * 0.05, -R * 0.68, d * R * 0.55, -R * 0.78)
        c.drawPath(arc, stroke(line, o * 0.9, a=0.55))
        c.save()
        c.translate(-d * 0.7 * R, -0.74 * R)
        c.rotate(-d * 45)
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-0.15 * R, -0.12 * R, 0.3 * R, 0.24 * R), 0.09 * R, 0.09 * R), fill(0xFFFF2E4B))
        c.restore()
    if face is not None:
        draw_face(c, R, d, face, talk=talk, blink=blink)
    # accessories on the head
    if "beanie" in cd.accessory:
        pth = skia.Path()
        pth.moveTo(-R * 0.95, -R * 0.3)
        pth.cubicTo(-R * 0.95, -R * 1.25, R * 0.95, -R * 1.25, R * 0.95, -R * 0.3)
        pth.close()
        c.drawPath(pth, fill("red"))
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-R * 1.0, -R * 0.42, R * 2.0, R * 0.26), R * 0.12, R * 0.12), fill(0xFFF4F5F8))
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-R * 1.0, -R * 0.42, R * 2.0, R * 0.26), R * 0.12, R * 0.12), stroke(line, o * 0.8))
        c.drawCircle(0, -R * 1.08, R * 0.2, fill(0xFFF4F5F8))
        c.drawCircle(0, -R * 1.08, R * 0.2, stroke(line, o * 0.8))
    if "glasses" in cd.accessory:
        fx = d * 0.13 * R
        for s in (-1, 1):
            c.drawCircle(fx + s * 0.31 * R, 0.0, 0.2 * R, stroke("ink", 0.05 * R))
        c.drawLine(fx - 0.11 * R, 0, fx + 0.11 * R, 0, stroke("ink", 0.05 * R))
    if "tuft" in cd.accessory:
        pth = skia.Path()
        pth.moveTo(-R * 0.4, -R * 0.92)
        pth.quadTo(d * R * 0.1, -R * 1.35, d * R * 0.5, -R * 0.88)
        pth.quadTo(0, -R * 1.05, -R * 0.4, -R * 0.92)
        c.drawPath(pth, fill(line))
    if "beard" in cd.accessory:
        pth = skia.Path()
        pth.moveTo(-R * 0.75, R * 0.2)
        pth.quadTo(d * 0.1 * R, R * 1.25, R * 0.75, R * 0.2)
        pth.quadTo(d * 0.1 * R, R * 0.75, -R * 0.75, R * 0.2)
        c.drawPath(pth, fill(0xFF8C919C, 0.9))
    c.restore()
