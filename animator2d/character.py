"""Jointed flat-cartoon character: big round head, thin limbs, glove hands.

Local space: feet on y=0, up is -y, ~1000 px tall at scale 1.
Angles are absolute screen angles in degrees: 0 = pointing down, 90 = +x, 180 = up, -90 = -x.
"""
import math
import skia
from .core import (C, INK, OW, fillp, strokep, shape, circle, ellipse, rrect, rect, poly, line, curve,
                   limb, lerp, clamp, text, mix)
from . import props as P

HIP_Y, SH_Y, NECK_Y, HEAD_Y = -400, -655, -690, -845
HIP_X, SH_X = 34, 80
UPPER = LOWER = 150
THIGH = SHIN = 200
HEAD_R = 150


def rad(a):
    return math.radians(a)


def dirv(a):
    return math.sin(rad(a)), math.cos(rad(a))


def ang(dx, dy):
    return math.degrees(math.atan2(dx, dy))


def ik(sx, sy, tx, ty, l1, l2, hint):
    """2-bone IK. hint=(hx, hy): elbow prefers this direction. returns (upper, lower) angles."""
    dx, dy = tx - sx, ty - sy
    d = max(1e-3, min(math.hypot(dx, dy), l1 + l2 - 1e-3))
    base = math.atan2(dx, dy)
    a = math.acos(clamp((l1 * l1 + d * d - l2 * l2) / (2 * l1 * d), -1, 1))
    best = None
    for sgn in (1, -1):
        u = base + sgn * a
        ex, ey = sx + l1 * math.sin(u), sy + l1 * math.cos(u)
        score = (ex - sx) * hint[0] + (ey - sy) * hint[1]
        if best is None or score > best[0]:
            best = (score, u, ex, ey)
    _, u, ex, ey = best
    return math.degrees(u), ang(tx - ex, ty - ey)


class Pose:
    def __init__(self, **kw):
        self.x, self.y, self.s = 0.0, 0.0, 1.0
        self.flip = 1          # mirror the whole character
        self.lean = 0.0        # body rotation about the feet
        self.bob = 0.0
        self.sq = 1.0          # vertical squash/stretch
        self.arm = {"l": [-7.0, -3.0], "r": [7.0, 3.0]}
        self.hand = {"l": None, "r": None}        # IK targets (local) override arm angles
        self.hint = {"l": (-1, 0.4), "r": (1, 0.4)}
        self.leg = {"l": [-3.0, -2.0], "r": [3.0, 2.0]}
        self.head_tilt = 0.0
        self.head_dy = 0.0
        self.turn = 0.0        # -1..1 features shift (3/4 view)
        self.look = (0.0, 0.0)
        self.eyes = "open"     # open wide half closed happy angry sad squint
        self.brows = "neutral" # neutral up angry sad skeptic worried
        self.mouth = "smile"   # smile grin laugh o flat frown smirk teeth wavy open
        self.talk = 0.0
        self.blink = 0.0
        self.fx = set()        # sweat tears blush vein shades sparkle
        self.hold = {"l": None, "r": None}
        self.hold_rot = {"l": 0.0, "r": 0.0}
        self.hold_kw = {"l": {}, "r": {}}
        self.legs_visible = True
        self.front = set()     # arms drawn over the head
        self.t = 0.0
        self.alpha = 1.0
        self.__dict__.update(kw)


class Character:
    def __init__(self, name, skin="#ffe3cf", hair="quiff", hair_col="#6b3b1f", top="jacket",
                 top_col="#e2412f", top_col2="#ffffff", sleeves="long", pants="#3d5a8a",
                 shoes="#ffffff", skirt=None, glasses=False, ears=True, beard=False, seed=0.0,
                 lashes=False, cheeks=None, bow=None):
        self.__dict__.update(locals())
        del self.__dict__["self"]

    # ------------------------------------------------------------------ public
    def draw(self, c, p: Pose):
        c.save()
        c.translate(p.x, p.y + p.bob)
        c.scale(p.s * p.flip, p.s * p.sq)
        if p.lean:
            c.rotate(p.lean)
        if p.alpha < 1:
            c.saveLayerAlpha(None, int(255 * p.alpha))
        hands = self._arms(p)
        self._hair(c, p, back=True)
        if p.legs_visible:
            self._legs(c, p)
        self._torso(c, p)
        # arm drawn behind a prop held in front of the chest should still be over the torso
        for side in ("l", "r"):
            if side not in p.front:
                self._arm(c, p, side, hands[side])
        self._head(c, p)
        for side in ("l", "r"):
            if side in p.front:
                self._arm(c, p, side, hands[side])
        for side in ("l", "r"):
            if p.hold[side]:
                hx, hy, fa = hands[side]
                P.held(c, p.hold[side], hx, hy, fa + p.hold_rot[side], side, p, **p.hold_kw[side])
        if p.alpha < 1:
            c.restore()
        c.restore()

    def head_pos(self, p):
        """world position of the head centre (for bubbles / symbols)."""
        return p.x, p.y + p.bob + (HEAD_Y + p.head_dy) * p.s * p.sq

    # ------------------------------------------------------------------ arms
    def _arms(self, p):
        out = {}
        for side, sx in (("l", -SH_X), ("r", SH_X)):
            sy = SH_Y
            if p.hand[side] is not None:
                u, lo = ik(sx, sy, *p.hand[side], UPPER, LOWER, p.hint[side])
                p.arm[side] = [u, lo]
            u, lo = p.arm[side]
            ex, ey = sx + UPPER * dirv(u)[0], sy + UPPER * dirv(u)[1]
            hx, hy = ex + LOWER * dirv(lo)[0], ey + LOWER * dirv(lo)[1]
            out[side] = (hx, hy, lo)
            p.__dict__.setdefault("_elbow", {})[side] = (sx, sy, ex, ey)
        return out

    def _arm(self, c, p, side, hand):
        sx, sy, ex, ey = p._elbow[side]
        hx, hy, lo = hand
        col = self.top_col
        fore = col if self.sleeves == "long" else self.skin
        limb(c, [(sx, sy), (ex, ey)], col, 30)
        limb(c, [(ex, ey), (hx, hy)], fore, 27)
        if self.sleeves == "long":
            limb(c, [(ex, ey), (hx, hy)], col, 27)
        else:
            # short sleeve: redraw upper arm cuff over the joint
            limb(c, [(sx, sy), (lerp(sx, ex, 0.75), lerp(sy, ey, 0.75))], col, 36)
        circle(c, hx, hy, 21, "#ffffff", 5)          # glove hand
        dx, dy = math.sin(rad(lo)), math.cos(rad(lo))
        line(c, [(hx - dy * 8 + dx * 4, hy + dx * 8 + dy * 4), (hx + dx * 10, hy + dy * 10)], INK, 3)

    # ------------------------------------------------------------------ legs
    def _legs(self, c, p):
        for side, hx in (("l", -HIP_X), ("r", HIP_X)):
            th, sh = p.leg[side]
            kx, ky = hx + THIGH * dirv(th)[0], HIP_Y + THIGH * dirv(th)[1]
            fx, fy = kx + SHIN * dirv(sh)[0], ky + SHIN * dirv(sh)[1]
            col = self.pants if not self.skirt else "#e9d6c5"
            limb(c, [(hx, HIP_Y), (kx, ky), (fx, fy)], col, 34 if not self.skirt else 22)
            # shoe: rounded blob pointing outward / along the stride
            sgn = -1 if side == "l" else 1
            c.save()
            c.translate(fx + sgn * 12, fy - 4)
            c.rotate(clamp(sh, -30, 30) * 0.5)
            pth = skia.Path()
            pth.addRRect(skia.RRect.MakeRectXY(skia.Rect(-38, -22, 40, 16), 20, 20))
            shape(c, pth, self.shoes)
            line(c, [(-30, 6), (32, 6)], mix(self.shoes, "#000000", 0.25), 4)
            c.restore()
        if not self.skirt:
            rrect(c, -78, HIP_Y - 40, 156, 62, 26, self.pants)

    # ------------------------------------------------------------------ torso
    def _torso(self, c, p):
        tp = skia.Path()
        tp.moveTo(-54, SH_Y - 32)
        tp.quadTo(-92, SH_Y - 28, -94, SH_Y + 20)
        tp.lineTo(-84, HIP_Y + 4)
        tp.quadTo(0, HIP_Y + 16, 84, HIP_Y + 4)
        tp.lineTo(94, SH_Y + 20)
        tp.quadTo(92, SH_Y - 28, 54, SH_Y - 32)
        tp.close()
        if self.skirt:
            poly(c, [(-80, HIP_Y - 20), (80, HIP_Y - 20), (118, HIP_Y + 190), (-118, HIP_Y + 190)],
                 self.skirt)
            line(c, [(-40, HIP_Y + 10), (-56, HIP_Y + 180)], mix(self.skirt, "#000000", .2), 4)
            line(c, [(40, HIP_Y + 10), (56, HIP_Y + 180)], mix(self.skirt, "#000000", .2), 4)
        shape(c, tp, self.top_col)
        k2 = self.top_col2
        if self.top == "jacket":
            # open jacket over a tee
            poly(c, [(-34, SH_Y - 30), (34, SH_Y - 30), (20, HIP_Y + 10), (-20, HIP_Y + 10)], k2, 5)
            line(c, [(-34, SH_Y - 30), (-26, HIP_Y + 12)], INK, 5)
            line(c, [(34, SH_Y - 30), (26, HIP_Y + 12)], INK, 5)
            rrect(c, -86, HIP_Y - 26, 172, 30, 12, mix(self.top_col, "#000000", 0.25), 5)
            for sx in (-1, 1):   # varsity stripes on the cuffs-ish chest
                line(c, [(sx * 60, SH_Y + 40), (sx * 60, SH_Y + 120)], k2, 6)
        elif self.top == "hoodie":
            rrect(c, -54, HIP_Y - 110, 108, 70, 22, mix(self.top_col, "#000000", 0.12), 5)
            curve(c, (-52, SH_Y - 30), (0, SH_Y + 30), (52, SH_Y - 30), INK, 5)
            line(c, [(-18, SH_Y), (-20, SH_Y + 70)], k2, 5)
            line(c, [(18, SH_Y), (20, SH_Y + 70)], k2, 5)
        elif self.top == "cardigan":
            line(c, [(0, SH_Y - 28), (0, HIP_Y + 12)], INK, 5)
            for i in range(4):
                circle(c, 14, SH_Y + 20 + i * 62, 8, k2, 3)
            poly(c, [(-30, SH_Y - 30), (30, SH_Y - 30), (0, SH_Y + 30)], "#ffffff", 4)
        elif self.top == "tee":
            curve(c, (-40, SH_Y - 30), (0, SH_Y + 6), (40, SH_Y - 30), INK, 5)
            if k2:
                circle(c, 0, SH_Y + 90, 34, k2, 5)
        elif self.top == "pj":
            curve(c, (-40, SH_Y - 30), (0, SH_Y + 6), (40, SH_Y - 30), INK, 5)
            for i, (x, y) in enumerate([(-50, SH_Y + 60), (30, SH_Y + 40), (-10, SH_Y + 130), (55, SH_Y + 150),
                                        (-55, SH_Y + 200), (20, SH_Y + 230)]):
                circle(c, x, y, 9, k2, 0)
        elif self.top == "dress":
            curve(c, (-40, SH_Y - 30), (0, SH_Y + 16), (40, SH_Y - 30), INK, 5)
            rrect(c, -84, HIP_Y - 60, 168, 26, 10, k2, 4)
        elif self.top == "jersey":
            text(c, "7", 0, SH_Y + 150, 120, k2, ow=10, shadow=False)

    # ------------------------------------------------------------------ head
    def _head(self, c, p):
        c.save()
        c.translate(0, NECK_Y)
        if p.head_tilt:
            c.rotate(p.head_tilt)
        rrect(c, -22, -20, 44, 44, 8, self.skin, 5)
        hy = HEAD_Y - NECK_Y + p.head_dy
        tx = p.turn * 22
        if self.ears:
            for s in (-1, 1):
                ellipse(c, s * 146 + tx * 0.3, hy + 10, 22, 30, self.skin, 5)
        ellipse(c, 0, hy, HEAD_R, HEAD_R * 1.02, self.skin, OW)
        if self.beard:
            pass
        self._face(c, p, tx, hy)
        self._hair(c, p, back=False, hy=hy, tx=tx)
        if self.bow:
            bx, by = -HEAD_R * 0.55 + tx * 0.4, hy - HEAD_R * 0.86
            for sg in (-1, 1):
                poly(c, [(bx, by), (bx + sg * 62, by - 34), (bx + sg * 62, by + 34)], self.bow, 5)
            circle(c, bx, by, 16, mix(self.bow, "#000000", 0.15), 5)
        if self.glasses or "shades" in p.fx:
            self._glasses(c, p, tx, hy, shades="shades" in p.fx)
        self._fx(c, p, tx, hy)
        c.restore()

    def _face(self, c, p, tx, hy):
        lx, ly = p.look
        ey = hy + 8
        blink = p.blink > 0.5
        eyes = "closed" if blink and p.eyes in ("open", "wide", "half", "angry", "sad", "squint") else p.eyes
        for s in (-1, 1):
            x = s * 50 + tx
            if eyes in ("open", "wide", "half", "angry", "sad", "squint"):
                rx, ry = (30, 38) if eyes == "wide" else (24, 29)
                ellipse(c, x, ey, rx, ry, "#ffffff", 5)
                pr = 9 if eyes == "wide" else 11
                c.drawCircle(x + lx * (rx - pr - 4), ey + ly * (ry - pr - 6), pr, fillp(INK))
                c.drawCircle(x + lx * (rx - pr - 4) + 3, ey + ly * (ry - pr - 6) - 4, 3, fillp("#ffffff"))
                lid = None
                if eyes == "half":
                    lid = [(x - rx - 3, ey - ry - 3), (x + rx + 3, ey - ry - 3), (x + rx + 3, ey - 2), (x - rx - 3, ey - 2)]
                elif eyes == "angry":
                    lid = [(x - rx - 3, ey - ry - 3), (x + rx + 3, ey - ry - 3),
                           (x + rx + 3, ey - (2 if s < 0 else ry * .9)), (x - rx - 3, ey - (ry * .9 if s < 0 else 2))]
                elif eyes == "sad":
                    lid = [(x - rx - 3, ey - ry - 3), (x + rx + 3, ey - ry - 3),
                           (x + rx + 3, ey - (ry * .9 if s < 0 else 4)), (x - rx - 3, ey - (4 if s < 0 else ry * .9))]
                elif eyes == "squint":
                    lid = [(x - rx - 3, ey - ry - 3), (x + rx + 3, ey - ry - 3), (x + rx + 3, ey + 4), (x - rx - 3, ey + 4)]
                if lid:
                    c.save()
                    clip = skia.Path()
                    clip.addOval(skia.Rect(x - rx, ey - ry, x + rx, ey + ry))
                    c.clipPath(clip, doAntiAlias=True)
                    poly(c, lid, self.skin, 0)
                    c.restore()
                    line(c, [lid[3], lid[2]], INK, 6)
                    ellipse(c, x, ey, rx, ry, None, 5)
            elif eyes == "closed":
                curve(c, (x - 22, ey), (x, ey + 10), (x + 22, ey), INK, 6)
            elif eyes == "happy":
                curve(c, (x - 22, ey + 6), (x, ey - 16), (x + 22, ey + 6), INK, 7)
            elif eyes == "tight":   # >_<
                line(c, [(x - s * 20, ey - 14), (x + s * 14, ey), (x - s * 20, ey + 14)], INK, 7)
            elif eyes == "dots":
                c.drawCircle(x, ey, 9, fillp(INK))
        # brows
        by = hy - 42
        b = p.brows
        for s in (-1, 1):
            x = s * 50 + tx
            dy, rot = 0, 0
            if b == "up":
                dy = -20
            elif b == "angry":
                rot, dy = -s * 22, 6
            elif b == "sad" or b == "worried":
                rot, dy = s * 18, -6
            elif b == "skeptic":
                dy, rot = (-18, -8) if s > 0 else (4, 6)
            c.save()
            c.translate(x, by + dy)
            c.rotate(rot)
            line(c, [(-20, 0), (20, 0)], INK, 9)
            c.restore()
        if self.lashes:
            for s in (-1, 1):
                line(c, [(s * 74 + tx, ey - 18), (s * 86 + tx, ey - 26)], INK, 5)
        # cheeks
        if self.cheeks:
            for s in (-1, 1):
                ellipse(c, s * 86 + tx, hy + 62, 20, 11, self.cheeks, 0, a=0.6)
        # mouth
        self._mouth(c, p, tx, hy + 92)

    def _mouth(self, c, p, tx, my):
        m, k = p.mouth, clamp(p.talk)
        x = tx * 1.1
        if k > 0.05 and m not in ("laugh", "o", "teeth"):
            # talking: rounded D shape opening with k
            h = 10 + 34 * k
            pth = skia.Path()
            pth.moveTo(x - 30, my - 4)
            pth.quadTo(x, my - 10, x + 30, my - 4)
            pth.quadTo(x + 26, my + h, x, my + h)
            pth.quadTo(x - 26, my + h, x - 30, my - 4)
            shape(c, pth, "#7a1f25", 5)
            if h > 22:
                ellipse(c, x, my + h - 10, 14, 7, "#ef6f7a", 0)
            return
        if m == "smile":
            curve(c, (x - 30, my - 6), (x, my + 22), (x + 30, my - 6), INK, 7)
        elif m == "smirk":
            curve(c, (x - 28, my + 4), (x + 4, my + 14), (x + 32, my - 12), INK, 7)
        elif m == "flat":
            line(c, [(x - 24, my + 4), (x + 24, my + 4)], INK, 7)
        elif m == "frown":
            curve(c, (x - 28, my + 16), (x, my - 8), (x + 28, my + 16), INK, 7)
        elif m == "wavy":
            line(c, [(x - 30, my + 6), (x - 15, my - 2), (x, my + 6), (x + 15, my - 2), (x + 30, my + 6)], INK, 6)
        elif m in ("grin", "laugh", "open"):
            h = {"grin": 34, "laugh": 58, "open": 40}[m]
            wd = {"grin": 46, "laugh": 50, "open": 34}[m]
            pth = skia.Path()
            pth.moveTo(x - wd, my - 8)
            pth.quadTo(x, my - 2, x + wd, my - 8)
            pth.quadTo(x + wd * .9, my + h, x, my + h)
            pth.quadTo(x - wd * .9, my + h, x - wd, my - 8)
            shape(c, pth, "#7a1f25", 5)
            c.save()
            c.clipPath(pth, doAntiAlias=True)
            if m != "open":
                c.drawRect(skia.Rect(x - wd, my - 10, x + wd, my + 6), fillp("#ffffff"))
            ellipse(c, x, my + h - 6, wd * .5, 14, "#ef6f7a", 0)
            c.restore()
            shape(c, pth, None, 5)
        elif m == "o":
            r = 16 + 12 * max(k, 0.5)
            ellipse(c, x, my + 10, r * 0.8, r, "#7a1f25", 5)
        elif m == "teeth":
            rrect(c, x - 40, my - 10, 80, 38, 12, "#ffffff", 5)
            line(c, [(x - 38, my + 9), (x + 38, my + 9)], INK, 3)
            for i in (-20, 0, 20):
                line(c, [(x + i, my - 8), (x + i, my + 26)], INK, 3)

    def _glasses(self, c, p, tx, hy, shades=False):
        ey = hy + 8
        if shades:
            for s in (-1, 1):
                pth = skia.Path()
                pth.addRRect(skia.RRect.MakeRectXY(skia.Rect(s * 50 + tx - 40, ey - 26, s * 50 + tx + 40, ey + 26), 18, 18))
                shape(c, pth, "#1d1d27", 5)
                line(c, [(s * 50 + tx - 22, ey - 12), (s * 50 + tx - 6, ey - 18)], "#ffffff", 5, a=0.8)
            line(c, [(-10 + tx, ey - 10), (10 + tx, ey - 10)], INK, 7)
            line(c, [(-90 + tx, ey - 10), (-140, ey - 18)], INK, 6)
            line(c, [(90 + tx, ey - 10), (140, ey - 18)], INK, 6)
        else:
            for s in (-1, 1):
                ellipse(c, s * 50 + tx, ey, 36, 34, None, 6)
                ellipse(c, s * 50 + tx, ey, 36, 34, "#bfe3ff", 0, a=0.25)
            line(c, [(-14 + tx, ey - 4), (14 + tx, ey - 4)], INK, 6)

    # ------------------------------------------------------------------ hair
    def _hair(self, c, p, back, hy=None, tx=0.0):
        st, col = self.hair, self.hair_col
        if back:
            # layers behind the head/body (body space)
            if st in ("long",):
                c.save()
                c.translate(0, NECK_Y)
                c.rotate(p.head_tilt)
                hy2 = HEAD_Y - NECK_Y + p.head_dy
                rrect(c, -170, hy2 - 60, 340, 330, 90, col)
                c.restore()
            if st == "pony":
                c.save()
                c.translate(0, NECK_Y)
                c.rotate(p.head_tilt)
                hy2 = HEAD_Y - NECK_Y + p.head_dy
                sw = math.sin(p.t * 5) * 6
                pth = skia.Path()
                pth.moveTo(110, hy2 - 90)
                pth.quadTo(230 + sw, hy2 - 60, 190 + sw, hy2 + 120)
                pth.quadTo(160, hy2 + 20, 90, hy2 - 30)
                pth.close()
                shape(c, pth, col)
                c.restore()
            return
        R = HEAD_R
        if st == "quiff":
            pth = skia.Path()
            pth.moveTo(-R - 6, hy + 10)
            pth.cubicTo(-R - 14, hy - R * 1.15, R * .2, hy - R * 1.3, R * .55, hy - R * 1.05)
            pth.quadTo(R * 1.25, hy - R * 1.32, R * 1.0, hy - R * .55)   # swoop up front
            pth.quadTo(R + 12, hy - 20, R + 4, hy + 6)
            pth.lineTo(R - 14, hy - 40)
            pth.lineTo(R * .6, hy - 66)
            pth.lineTo(R * .35, hy - 50)
            pth.lineTo(R * .05, hy - 84)
            pth.lineTo(-R * .25, hy - 58)
            pth.lineTo(-R * .55, hy - 84)
            pth.lineTo(-R * .78, hy - 50)
            pth.lineTo(-R + 6, hy - 30)
            pth.close()
            shape(c, pth, col)
            curve(c, (-R * .3, hy - R * .9), (R * .2, hy - R * 1.1), (R * .7, hy - R * .95), mix(col, "#ffffff", .3), 6)
        elif st == "curly":
            pts = []
            for i in range(11):
                a = math.radians(190 + i * 16)
                pts.append((math.cos(a) * (R + 6), hy + math.sin(a) * (R + 6) + 10))
            pth = skia.Path()
            pth.addOval(skia.Rect(-R - 4, hy - R - 8, R + 4, hy + 6))
            c.save()
            clip = skia.Path()
            clip.addRect(skia.Rect(-R - 60, hy - R - 80, R + 60, hy - 46))
            c.clipPath(clip, doAntiAlias=True)
            shape(c, pth, col, 0)
            c.restore()
            for (x, y) in pts:
                circle(c, x, y, 40, col, 5)
            for (x, y) in pts[2:-2:2]:
                circle(c, x * .6, y + 34, 34, col, 0)
            rrect(c, -R * .82, hy - 92, R * 1.64, 46, 20, col, 0)
            # fringe outline
            for i, x in enumerate(range(-100, 101, 40)):
                curve(c, (x - 20, hy - 50), (x, hy - 34), (x + 20, hy - 50), INK, 5)
        elif st == "bun":
            pth = skia.Path()
            for i in range(9):
                a = math.radians(185 + i * 21.2)
                pth.addCircle(math.cos(a) * (R - 6), hy + math.sin(a) * (R - 6) + 6, 44)
            circle(c, 0, hy - R - 30, 58, col)
            shape(c, pth, col)
            c.save()
            fill = skia.Path()
            fill.addOval(skia.Rect(-R + 10, hy - R + 4, R - 10, hy - 30))
            c.drawPath(fill, fillp(col))
            c.restore()
            for x in (-60, 0, 60):
                curve(c, (x - 26, hy - 86), (x, hy - 104), (x + 26, hy - 86), mix(col, "#000000", .2), 4)
        elif st in ("long", "pony", "buzz"):
            pth = skia.Path()
            pth.moveTo(-R - 8, hy + (40 if st == "long" else 0))
            pth.cubicTo(-R - 10, hy - R * 1.32, R + 10, hy - R * 1.32, R + 8, hy + (40 if st == "long" else 0))
            if st == "buzz":
                pth.quadTo(R - 10, hy - 50, R * .5, hy - 80)
                pth.quadTo(0, hy - 96, -R * .5, hy - 80)
                pth.quadTo(-R + 10, hy - 50, -R - 8, hy)
            else:
                pth.lineTo(R - 18, hy + 30)
                pth.quadTo(R - 10, hy - 70, R * .2, hy - 74)
                pth.quadTo(-R * .4, hy - 60, -R * .7, hy - 100)
                pth.quadTo(-R + 10, hy - 50, -R + 16, hy + 30)
            pth.close()
            shape(c, pth, col)
            if st == "pony":
                circle(c, R * .78, hy - R * .62, 18, "#ff5c8a", 5)
        elif st == "cap":
            pth = skia.Path()
            pth.moveTo(-R - 4, hy - 30)
            pth.cubicTo(-R - 6, hy - R * 1.35, R + 6, hy - R * 1.35, R + 4, hy - 30)
            pth.close()
            shape(c, pth, col)
            rrect(c, -R - 10, hy - 54, 2 * R + 80, 34, 16, mix(col, "#000000", .2))
            circle(c, 0, hy - R - 6, 12, mix(col, "#000000", .2), 4)

    # ------------------------------------------------------------------ fx
    def _fx(self, c, p, tx, hy):
        t = p.t
        if "blush" in p.fx:
            for s in (-1, 1):
                ellipse(c, s * 88 + tx, hy + 64, 26, 14, "#ff7b8f", 0, a=0.65)
        if "sweat" in p.fx:
            y = hy - 70 + (t * 120) % 70
            pth = skia.Path()
            x0 = R_ = 120 + tx
            pth.moveTo(x0, y - 30)
            pth.quadTo(x0 + 22, y + 4, x0, y + 10)
            pth.quadTo(x0 - 22, y + 4, x0, y - 30)
            shape(c, pth, "#7fd3ff", 4)
        if "tears" in p.fx:
            for s in (-1, 1):
                x = s * 50 + tx
                pth = skia.Path()
                pth.moveTo(x - 12, hy + 30)
                pth.quadTo(x + s * 6, hy + 120, x - 4 + s * 10, hy + 200)
                c.drawPath(pth, strokep("#59c4ff", 18, 0.9))
                for i in range(2):
                    k = ((t * 1.8 + i * .5) % 1)
                    circle(c, x + s * (20 + k * 60), hy + 40 + k * 160, 10, "#59c4ff", 3, a=1 - k)
        if "vein" in p.fx:
            x, y = 70 + tx, hy - 80
            sc = 1 + 0.15 * math.sin(t * 18)
            for a in (45, 135, 225, 315):
                dx, dy = math.cos(math.radians(a)), math.sin(math.radians(a))
                curve(c, (x + dx * 8 * sc, y + dy * 8 * sc), (x + dx * 26 * sc + dy * 6, y + dy * 26 * sc - dx * 6),
                      (x + dx * 30 * sc, y + dy * 30 * sc), "#e3262b", 8)
        if "glam" in p.fx:
            for sg in (-1, 1):
                for k in range(3):
                    line(c, [(sg * (34 + k * 14) + tx, hy - 18), (sg * (40 + k * 18) + tx, hy - 36 - k * 2)], INK, 5)
                ellipse(c, sg * 86 + tx, hy + 64, 24, 12, "#ff6f91", 0, a=0.55)
            sp = (math.sin(t * 6) + 1) / 2
            P.sparkle(c, 120 + tx, hy - 60, 18 + 10 * sp, "#ffffff", rot=t * 120)
        if "mask" in p.fx:
            pth = skia.Path()
            pth.addOval(skia.Rect(-HEAD_R, hy - HEAD_R, HEAD_R, hy + HEAD_R))
            c.save()
            c.clipPath(pth, doAntiAlias=True)
            c.drawRect(skia.Rect(-HEAD_R, hy - 70, HEAD_R, hy + HEAD_R), fillp("#9be39b", 0.85))
            c.restore()
            for sg in (-1, 1):
                circle(c, sg * 50 + tx, hy + 8, 34, "#c8f0a0", 5)
                circle(c, sg * 50 + tx, hy + 8, 22, "#e9ffd0", 3)
        if "stink" in p.fx:
            for i in range(3):
                x0 = -170 + i * 170
                ph = (t * 1.2 + i * 0.33) % 1
                pts = [(x0 + 18 * math.sin(ph * 12 + k), hy - 80 - k * 26 - ph * 60) for k in range(6)]
                line(c, pts, "#7cc24a", 8, a=1 - ph)
            for i in range(3):
                a = t * 4 + i * 2.1
                fx_, fy_ = math.cos(a) * 200, hy - 40 + math.sin(a * 1.3) * 90
                circle(c, fx_, fy_, 9, INK, 0)
                ellipse(c, fx_ - 6, fy_ - 10, 8, 5, "#ffffff", 2, a=0.8)
                ellipse(c, fx_ + 6, fy_ - 10, 8, 5, "#ffffff", 2, a=0.8)
        if "messy" in p.fx:
            for i, a in enumerate((-150, -120, -70, -40, -100)):
                ra = math.radians(a)
                x0, y0 = math.cos(ra) * HEAD_R * 0.95, hy + math.sin(ra) * HEAD_R * 1.05
                curve(c, (x0, y0), (x0 + math.cos(ra) * 40 + 10, y0 + math.sin(ra) * 40),
                      (x0 + math.cos(ra) * 70, y0 + math.sin(ra) * 70 + 15 * math.sin(t * 3 + i)), self.hair_col, 9)
        if "bandage" in p.fx:
            rrect(c, -HEAD_R + 4, hy - 112, 2 * HEAD_R - 8, 44, 14, "#ffffff", 5)
            rect(c, 40 + tx, hy - 106, 34, 10, "#e3262b")
            rect(c, 52 + tx, hy - 118, 10, 34, "#e3262b")
        if "red" in p.fx:
            pth = skia.Path()
            pth.addOval(skia.Rect(-HEAD_R, hy - HEAD_R, HEAD_R, hy + HEAD_R))
            c.save()
            c.clipPath(pth, doAntiAlias=True)
            c.drawRect(skia.Rect(-HEAD_R, hy - 20, HEAD_R, hy + HEAD_R), fillp("#ff3b30", 0.35))
            c.restore()
        if "pale" in p.fx:
            pth = skia.Path()
            pth.addOval(skia.Rect(-HEAD_R, hy - HEAD_R, HEAD_R, hy + HEAD_R))
            c.save()
            c.clipPath(pth, doAntiAlias=True)
            c.drawRect(skia.Rect(-HEAD_R, hy - HEAD_R, HEAD_R, hy - 20), fillp("#6a7cff", 0.35))
            c.restore()
