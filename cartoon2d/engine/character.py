"""Parametric 2D cartoon character, drawn front-facing in the reference house style.

Anatomy (local coordinates, origin = between the feet on the floor, y down, scale 1 ~ 690 px tall):
    head   : egg-shaped, centre (0,-612), rx 52, ry 62, small half-ear on each side
    eyes   : big white discs with thick outline + small black pupil + tiny highlight
    face   : hooked "J" nose stroke, pink blush ovals, small mouth (shape depends on expression)
    neck   : thin outlined rectangle
    torso  : slim rounded trapezoid (clothing), shoulders at y=-520, waist y=-300
    limbs  : long outlined tubes (sleeve/pant colour), round mitten hands, flat oval shoes

A Look (appearance) is fixed per character for the whole video; a Pose (angles + expression) changes
over time and is produced by actions.py.
"""
import math

import skia

from .gfx import (INK, OUT, C, circle, fill, line, oval, poly, rect, rrect, shade, shape, stroke, tube)

SKIN_TONES = ["#f6cfae", "#efc19c", "#e2a77f", "#c98b62", "#a86c45", "#7c4d2f"]

# ------------------------------------------------------------------ geometry constants
HEAD_Y, HEAD_RX, HEAD_RY = -616.0, 55.0, 66.0
NECK_TOP, SHOULDER_Y, WAIST_Y = -555.0, -520.0, -300.0
SH_X, HIP_X = 60.0, 25.0
UPPER, FORE, ARM_W, HAND_R = 118.0, 112.0, 30.0, 17.0
THIGH, SHIN, LEG_W = 140.0, 135.0, 34.0


def default_look():
    return {
        "skin": "#f6cfae", "hair": "short", "hair_color": "#5a3521", "hat": None, "hat_color": "#d33a2f",
        "top": "tshirt", "top_color": "#2f6fdc", "top2": "#ffffff", "tie": "#c22f2f",
        "pants": "#2c3e66", "shoes": "#2a2a2e", "beard": None, "mustache": False, "glasses": False,
        "build": "slim", "female": False, "age": "adult", "blush": True, "brows": None,
    }


class Pose(dict):
    """angles in degrees. Arms: a = upper arm angle from straight down (+ = outward),
    b = forearm angle relative to upper arm (+ = keeps rotating outward/up).
    Legs: same convention. head: tilt (deg), look: (-1..1, -1..1) pupil direction."""

    def __init__(self, **kw):
        super().__init__(la=7, lb=3, ra=7, rb=3, ll=3, lk=0, rl=3, rk=0, head=0, lean=0, bob=0,
                         look=(0.0, 0.0), expr="neutral", mouth=0.0, blink=0.0, hand_l="open", hand_r="open",
                         prop_r=None, prop_l=None, sit=False)
        self.update(kw)


# ------------------------------------------------------------------ helpers
def _dir(angle_deg, side):
    a = math.radians(angle_deg)
    return side * math.sin(a), math.cos(a)


def _limb(origin, a1, a2, l1, l2, side):
    dx, dy = _dir(a1, side)
    e = (origin[0] + dx * l1, origin[1] + dy * l1)
    dx2, dy2 = _dir(a1 + a2, side)
    w = (e[0] + dx2 * l2, e[1] + dy2 * l2)
    return e, w


def _egg(cx, cy, rx, ry, chin=0.86):
    """egg-shaped head (slightly narrower at the chin)."""
    p = skia.Path()
    k = 0.5523
    top, bot = cy - ry, cy + ry
    p.moveTo(cx, top)
    p.cubicTo(cx + rx * k, top, cx + rx, cy - ry * k, cx + rx, cy)
    p.cubicTo(cx + rx, cy + ry * k * 1.05, cx + rx * chin * k * 1.2, bot, cx, bot)
    p.cubicTo(cx - rx * chin * k * 1.2, bot, cx - rx, cy + ry * k * 1.05, cx - rx, cy)
    p.cubicTo(cx - rx, cy - ry * k, cx - rx * k, top, cx, top)
    p.close()
    return p


# ------------------------------------------------------------------ main entry
def draw(cv, look, pose, x, y, scale=1.0, t=0.0, flip=False):
    cv.save()
    cv.translate(x, y)
    s = scale * (0.78 if look.get("age") == "kid" else 1.0)
    cv.scale(-s if flip else s, s)
    if pose.get("bob"):
        cv.translate(0, pose["bob"])
    if pose.get("sit"):
        _legs_sitting(cv, look, pose)
    else:
        _legs(cv, look, pose)
    cv.save()
    if pose.get("lean"):
        cv.rotate(pose["lean"], 0, WAIST_Y)
    if look.get("hair") in ("long", "bob", "ponytail") or look.get("hair_back"):
        _hair_back(cv, look, pose)
    _torso(cv, look, pose)
    _arms(cv, look, pose)
    _head(cv, look, pose, t)
    cv.restore()
    cv.restore()


def draw_head_only(cv, look, pose, x, y, scale=1.0, rot=0.0, t=0.0):
    """sleeping in bed, peeking, portraits in frames: just the head (centered at x,y)."""
    cv.save()
    cv.translate(x, y)
    cv.rotate(rot)
    cv.scale(scale, scale)
    cv.translate(0, -HEAD_Y)
    if look.get("hair") in ("long", "bob", "ponytail"):
        _hair_back(cv, look, pose)
    _head(cv, look, pose, t, neck=False)
    cv.restore()


# ------------------------------------------------------------------ legs
def _legs(cv, look, pose):
    pc, sc = look["pants"], look["shoes"]
    bare = look.get("top") == "dress"
    for side, a, k in ((-1, pose["ll"], pose["lk"]), (1, pose["rl"], pose["rk"])):
        hip = (side * HIP_X, WAIST_Y + 10)
        knee, ankle = _limb(hip, a, -k, THIGH, SHIN, side)
        col = look["skin"] if bare else pc
        tube(cv, [hip, knee, ankle], LEG_W - (6 if bare else 0), col)
        # shoe: flat oval pointing slightly outward
        sx = ankle[0] + side * 9
        shape(cv, oval(sx, ankle[1] + 10, 27, 15), sc)
        cv.drawPath(oval(sx - side * 6, ankle[1] + 5, 9, 4), fill("#ffffff", 0.25))


def _legs_sitting(cv, look, pose):
    """seen from the front, the thighs are foreshortened: knees just below the hips."""
    pc, sc = look["pants"], look["shoes"]
    for side in (-1, 1):
        hip = (side * HIP_X, WAIST_Y + 10)
        knee = (side * (HIP_X + 12), WAIST_Y + 40)
        ankle = (side * (HIP_X + 14), WAIST_Y + 40 + SHIN)
        tube(cv, [hip, knee], LEG_W + 10, pc)
        tube(cv, [knee, ankle], LEG_W, pc)
        shape(cv, oval(ankle[0] + side * 8, ankle[1] + 10, 27, 15), sc)


# ------------------------------------------------------------------ torso / clothes
def _torso_path(look, extra_bottom=0.0):
    big = look.get("build") == "large"
    sw = SH_X + (14 if big else 0)
    ww = 52 + (26 if big else 0)
    top, bot = SHOULDER_Y, WAIST_Y + 14 + extra_bottom
    p = skia.Path()
    p.moveTo(-sw + 22, top)
    p.lineTo(sw - 22, top)
    p.quadTo(sw + 4, top, sw + 4, top + 30)
    p.lineTo(ww + (10 if big else 2), bot - 10)
    p.quadTo(ww + 2, bot, ww - 10, bot)
    p.lineTo(-ww + 10, bot)
    p.quadTo(-ww - 2, bot, -ww - (10 if big else 2), bot - 10)
    p.lineTo(-sw - 4, top + 30)
    p.quadTo(-sw - 4, top, -sw + 22, top)
    p.close()
    return p


def _torso(cv, look, pose):
    top = look.get("top", "tshirt")
    col = look["top_color"]
    # neck first (torso overlaps its base)
    shape(cv, rect(-13, NECK_TOP - 8, 26, 50), look["skin"])
    long_coat = top in ("labcoat", "coat")
    if top == "dress":
        # skirt
        sk = poly([(-52, WAIST_Y - 6), (52, WAIST_Y - 6), (80, WAIST_Y + 120), (-80, WAIST_Y + 120)])
        shape(cv, sk, look.get("top2", shade(col, 0.8)))
    body = _torso_path(look, extra_bottom=130 if long_coat else 0)
    shape(cv, body, col)
    y0 = SHOULDER_Y
    if top == "hoodie":
        # hood rim around the neck, drawstrings, kangaroo pocket
        cv.drawPath(oval(0, y0 + 4, 40, 16), fill(shade(col, 0.82)))
        cv.drawPath(oval(0, y0 + 4, 40, 16), stroke(INK, 5))
        cv.drawPath(oval(0, y0 + 2, 16, 8), fill(look["skin"]))
        for sx in (-12, 12):
            line(cv, [(sx, y0 + 16), (sx + (2 if sx > 0 else -2), y0 + 70)], "#ffffff", 5)
        pk = poly([(-40, WAIST_Y - 70), (40, WAIST_Y - 70), (50, WAIST_Y), (-50, WAIST_Y)])
        shape(cv, pk, shade(col, 0.9), 5)
        cv.drawPath(rect(-52, WAIST_Y - 2, 104, 14), fill(shade(col, 0.85)))
        line(cv, [(-52, WAIST_Y - 2), (52, WAIST_Y - 2)], INK, 4)
    elif top in ("suit", "waiter", "police"):
        shirt = "#ffffff" if top != "police" else col
        v = poly([(-22, y0), (22, y0), (0, y0 + 95)])
        shape(cv, v, shirt, 4)
        if top == "suit":
            shape(cv, poly([(-6, y0 + 10), (6, y0 + 10), (9, y0 + 80), (0, y0 + 95), (-9, y0 + 80)]), look.get("tie", "#c22f2f"), 3)
        elif top == "waiter":
            shape(cv, poly([(-16, y0 + 8), (0, y0 + 14), (16, y0 + 8), (16, y0 + 24), (0, y0 + 18), (-16, y0 + 24)]), "#1d1b22", 2)
        # lapels
        for sd in (-1, 1):
            lp = poly([(sd * 22, y0), (sd * 40, y0 + 8), (sd * 18, y0 + 70), (sd * 6, y0 + 92)])
            shape(cv, lp, shade(col, 0.85), 4)
        for by in (y0 + 120, y0 + 165):
            cv.drawPath(circle(0, by, 5), fill(INK if top != "waiter" else "#1d1b22"))
        if top == "police":
            shape(cv, rrect(22, y0 + 40, 22, 26, 5), "#f5c542", 3)
    elif top in ("shirt", "polo"):
        for sd in (-1, 1):
            shape(cv, poly([(0, y0 + 4), (sd * 26, y0 - 4), (sd * 30, y0 + 18), (sd * 4, y0 + 30)]), look.get("top2", shade(col, 1.25)), 4)
        for by in (y0 + 50, y0 + 95, y0 + 140, y0 + 185):
            cv.drawPath(circle(0, by, 4.5), fill(INK))
        line(cv, [(0, y0 + 30), (0, WAIST_Y + 10)], INK, 3)
    elif top == "pyjama":
        for sd in (-1, 1):
            shape(cv, poly([(0, y0 + 50), (sd * 26, y0 - 2), (sd * 40, y0 + 10), (sd * 10, y0 + 60)]), shade(col, 0.92), 4)
        for by in (y0 + 80, y0 + 120, y0 + 160, y0 + 200):
            shape(cv, circle(0, by, 6), "#ffffff", 3)
    elif top in ("labcoat", "coat"):
        # opening shows the shirt, stethoscope for doctors
        shape(cv, poly([(-24, y0), (24, y0), (12, y0 + 150), (-12, y0 + 150)]), look.get("top2", "#8fc1e8"), 4)
        line(cv, [(0, y0 + 150), (0, WAIST_Y + 140)], INK, 4)
        for sd in (-1, 1):
            shape(cv, poly([(sd * 24, y0), (sd * 44, y0 + 6), (sd * 16, y0 + 110), (sd * 10, y0 + 150)]), shade(col, 0.93), 4)
        if top == "labcoat":
            cv.drawPath(poly([(-20, y0 + 4), (-26, y0 + 80), (0, y0 + 105), (26, y0 + 80), (20, y0 + 4)], close=False), stroke("#3d4a5a", 6))
            shape(cv, circle(0, y0 + 110, 11), "#c8d3de", 4)
        shape(cv, rrect(-46, y0 + 60, 26, 30, 4), "#ffffff", 3)
    elif top == "bomber":
        shape(cv, rrect(-30, y0 - 6, 60, 22, 10), shade(col, 0.6), 4)            # ribbed collar
        line(cv, [(0, y0 + 16), (0, WAIST_Y + 4)], "#c9ced6", 5)                 # zip
        cv.drawPath(rect(-54, WAIST_Y - 6, 108, 22), fill(shade(col, 0.6)))
        line(cv, [(-54, WAIST_Y - 6), (54, WAIST_Y - 6)], INK, 4)
        shape(cv, rrect(-46, y0 + 40, 30, 12, 4), "#f28a2e", 3)                 # sleeve pocket badge
    elif top == "cardigan":
        shape(cv, poly([(-22, y0), (22, y0), (0, y0 + 80)]), look.get("top2", "#ffffff"), 4)
        line(cv, [(0, y0 + 80), (0, WAIST_Y + 10)], INK, 4)
        for by in (y0 + 105, y0 + 145, y0 + 185):
            shape(cv, circle(-10, by, 6), "#e8b938", 3)
    elif top == "dress":
        shape(cv, poly([(-20, y0), (20, y0), (0, y0 + 40)]), look["skin"], 4)
    else:  # tshirt / sweater
        cv.drawPath(oval(0, y0 + 2, 24, 10), fill(look["skin"]))
        cv.drawPath(poly([(-24, y0 + 2), (-14, y0 + 13), (14, y0 + 13), (24, y0 + 2)], close=False), stroke(INK, 4))
        if look.get("logo"):
            shape(cv, circle(0, y0 + 90, 22), look.get("top2", "#ffffff"), 4)
    # belt line for trousers under short tops
    if top in ("tshirt", "shirt", "polo", "sweater"):
        cv.drawPath(rect(-50, WAIST_Y + 4, 100, 10), fill(shade(look["pants"], 0.85)))


# ------------------------------------------------------------------ arms
def _arm_color(look):
    top = look.get("top")
    if top == "dress":
        return look["skin"]
    return look["top_color"]


def _arms(cv, look, pose):
    col = _arm_color(look)
    big = look.get("build") == "large"
    for side, a, b, hand, prop in ((-1, pose["la"], pose["lb"], pose["hand_l"], pose.get("prop_l")),
                                   (1, pose["ra"], pose["rb"], pose["hand_r"], pose.get("prop_r"))):
        sh = (side * (SH_X - 8 + (14 if big else 0)), SHOULDER_Y + 22)
        el, wr = _limb(sh, a, b, UPPER, FORE, side)
        tube(cv, [sh, el, wr], ARM_W, col)
        # cuff line
        fx, fy = wr[0] - el[0], wr[1] - el[1]
        L = math.hypot(fx, fy) or 1
        ux, uy = fx / L, fy / L
        cx, cy = wr[0] - ux * 8, wr[1] - uy * 8
        nx, ny = -uy, ux
        if look.get("top") not in ("dress",):
            line(cv, [(cx - nx * 14, cy - ny * 14), (cx + nx * 14, cy + ny * 14)], shade(col, 0.75), 4)
        hx, hy = wr[0] + ux * 10, wr[1] + uy * 10
        if prop:
            _hand_prop(cv, prop, hx, hy, side, ux, uy)
        shape(cv, circle(hx, hy, HAND_R), look["skin"], 5)


def ik(side, tx, ty, bend=1.0):
    """2-bone IK: arm angles (a, b) putting the wrist of arm `side` (-1 left, 1 right) at (tx, ty)
    in local coordinates; the elbow bends outward (bend=1) or inward (bend=-1)."""
    sx, sy = side * (SH_X - 8), SHOULDER_Y + 22
    dx, dy = tx - sx, ty - sy
    d = max(abs(UPPER - FORE) + 1, min(UPPER + FORE - 1, math.hypot(dx, dy)))
    td = math.degrees(math.atan2(side * dx, dy))
    al = math.degrees(math.acos(max(-1, min(1, (UPPER ** 2 + d ** 2 - FORE ** 2) / (2 * UPPER * d)))))
    sols = []
    for sg in (1, -1):
        a = td + al * sg
        ex = sx + side * math.sin(math.radians(a)) * UPPER
        ey = sy + math.cos(math.radians(a)) * UPPER
        sols.append((side * ex, a, ex, ey))
    sols.sort(reverse=(bend > 0))          # bend>0: elbow on the outer side of the body
    _, a, ex, ey = sols[0]
    fa = math.degrees(math.atan2(side * (tx - ex), ty - ey))
    return a, fa - a


def hand_positions(pose, look=None):
    out = {}
    for side, a, b, k in ((-1, pose["la"], pose["lb"], "l"), (1, pose["ra"], pose["rb"], "r")):
        sh = (side * (SH_X - 8), SHOULDER_Y + 22)
        el, wr = _limb(sh, a, b, UPPER, FORE, side)
        out[k] = wr
    return out


def _hand_prop(cv, prop, x, y, side, ux, uy):
    if prop == "phone":
        cv.save(); cv.translate(x, y - 10); cv.rotate(-12 * side)
        shape(cv, rrect(-16, -46, 32, 58, 7), "#2b2b31", 5)
        cv.drawPath(rrect(-11, -40, 22, 42, 4), fill("#7fb6ff"))
        cv.restore()
    elif prop == "cup":
        shape(cv, rrect(x - 18, y - 40, 32, 38, 5), "#ffffff", 5)
        cv.drawPath(oval(x + 18, y - 22, 9, 10), stroke(INK, 5))
    elif prop == "paper":
        cv.save(); cv.translate(x, y - 30); cv.rotate(-8 * side)
        shape(cv, rect(-26, -36, 52, 68), "#ffffff", 4)
        for i in range(4):
            line(cv, [(-16, -22 + i * 13), (16, -22 + i * 13)], "#9aa3ad", 4)
        cv.restore()
    elif prop == "money":
        cv.save(); cv.translate(x, y - 16); cv.rotate(-15 * side)
        shape(cv, rect(-34, -18, 68, 36), "#7fc86a", 4)
        shape(cv, circle(0, 0, 9), "#5aa64a", 3)
        cv.restore()
    elif prop == "suitcase":
        shape(cv, rrect(x - 40, y + 10, 80, 100, 10), "#2f62c9", 5)
        line(cv, [(x - 10, y + 10), (x - 10, y - 4), (x + 10, y - 4), (x + 10, y + 10)], INK, 5)
    elif prop == "tray":
        shape(cv, oval(x + side * 30, y - 14, 46, 9), "#d9dde3", 4)
    elif prop == "kebab":
        cv.save(); cv.translate(x, y - 30); cv.rotate(-20 * side)
        shape(cv, poly([(-26, -40), (26, -40), (8, 30), (-8, 30)]), "#f1d39a", 5)
        cv.drawPath(oval(0, -40, 26, 12), fill("#7fc86a"))
        cv.drawPath(oval(0, -44, 18, 8), fill("#b5502e"))
        cv.drawPath(oval(0, -40, 26, 12), stroke(INK, 4))
        cv.restore()
    elif prop == "sushi":
        shape(cv, rrect(x - 50, y - 26, 100, 20, 6), "#2b2b31", 4)
        for i in range(3):
            shape(cv, oval(x - 30 + i * 30, y - 36, 13, 10), "#ffffff", 3)
            cv.drawPath(oval(x - 30 + i * 30, y - 40, 11, 6), fill("#f2865a"))
    elif prop == "can":
        shape(cv, rrect(x - 16, y - 56, 32, 54, 6), "#d8312a", 4)
        line(cv, [(x - 10, y - 30), (x + 10, y - 36)], "#ffffff", 4)
    elif prop == "mic":
        shape(cv, rrect(x - 6, y - 50, 12, 44, 5), "#2b2b31", 4)
        shape(cv, circle(x, y - 56, 13), "#55575e", 4)
    elif prop == "book":
        shape(cv, rect(x - 30, y - 50, 60, 44), "#c0392b", 5)
    elif prop == "sign":
        line(cv, [(x, y + 20), (x, y - 170)], "#8a5a33", 9)
        shape(cv, rrect(x - 90, y - 250, 180, 100, 8), "#ffffff", 6)


# ------------------------------------------------------------------ head
def _head(cv, look, pose, t, neck=True):
    cv.save()
    if pose.get("head"):
        cv.rotate(pose["head"], 0, NECK_TOP)
    cx, cy = 0.0, HEAD_Y
    skin = look["skin"]
    # ears
    for sd in (-1, 1):
        shape(cv, oval(cx + sd * (HEAD_RX + 2), cy + 6, 11, 15), skin, 5)
        cv.drawPath(oval(cx + sd * (HEAD_RX + 2), cy + 6, 4, 7), fill(shade(skin, 0.85)))
    shape(cv, _egg(cx, cy, HEAD_RX, HEAD_RY), skin, OUT)
    _facial_hair(cv, look, cx, cy)
    _face(cv, look, pose, cx, cy, t)
    _hair_front(cv, look, cx, cy)
    _hat(cv, look, cx, cy)
    cv.restore()


def _face(cv, look, pose, cx, cy, t):
    e = pose.get("expr", "neutral")
    blink = pose.get("blink", 0.0)
    if look.get("blush", True):
        for sd in (-1, 1):
            cv.drawPath(oval(cx + sd * 30, cy + 22, 13, 8), fill("#f08a8a", 0.45))
    # eyes
    er = 15 if e != "shock" else 17.5
    ey = cy + 2
    lx, ly = pose.get("look", (0, 0))
    pr = 6.2 if e not in ("shock", "scared") else 4.6
    for sd in (-1, 1):
        ex = cx + sd * 21
        if blink > 0.5 or e in ("sleep", "laugh"):
            # closed eye arc
            p = skia.Path()
            if e == "laugh":
                p.moveTo(ex - 12, ey + 3); p.quadTo(ex, ey - 12, ex + 12, ey + 3)
            else:
                p.moveTo(ex - 12, ey); p.quadTo(ex, ey + 9, ex + 12, ey)
            cv.drawPath(p, stroke(INK, 5))
            continue
        shape(cv, circle(ex, ey, er), "#ffffff", 4.5)
        if e in ("smug", "tired", "bored"):
            lid = skia.Path()
            lid.addRect(skia.Rect.MakeLTRB(ex - er - 2, ey - er - 2, ex + er + 2, ey - 2))
            cv.save(); cv.clipPath(circle(ex, ey, er - 1), doAntiAlias=True)
            cv.drawPath(lid, fill(shade(look["skin"], 0.92)))
            cv.restore()
            line(cv, [(ex - er, ey - 2), (ex + er, ey - 2)], INK, 4)
        px, py = ex + lx * 6, ey + ly * 5 + (2 if e in ("smug", "tired", "bored") else 0)
        cv.drawPath(circle(px, py, pr), fill(INK))
        cv.drawPath(circle(px - 2, py - 2.4, 1.9), fill("#ffffff"))
    if look.get("glasses"):
        for sd in (-1, 1):
            cv.drawPath(circle(cx + sd * 21, ey, er + 5), stroke("#2a2a2e", 4))
        line(cv, [(cx - 4, ey - 2), (cx + 4, ey - 2)], "#2a2a2e", 4)
    # eyebrows
    bc = look.get("brows") or shade(look.get("hair_color", "#5a3521"), 0.8)
    if look.get("hair") == "bald":
        bc = "#8b8b8b"
    by = ey - er - 8
    tilt = {"angry": 1, "sad": -1, "worried": -1, "scared": -1, "shock": 0, "smug": 0.4}.get(e, 0)
    lift = {"shock": -7, "scared": -4, "happy": -2, "laugh": -2}.get(e, 0)
    for sd in (-1, 1):
        x0, x1 = cx + sd * 10, cx + sd * 31
        y0 = by + lift + tilt * 6
        y1 = by + lift - tilt * 5
        p = skia.Path()
        p.moveTo(x0, y0); p.quadTo((x0 + x1) / 2, min(y0, y1) - 5, x1, y1)
        cv.drawPath(p, stroke(bc, 6))
    # nose: hooked J
    p = skia.Path()
    p.moveTo(cx + 2, cy + 4); p.cubicTo(cx - 8, cy + 18, cx - 6, cy + 26, cx + 7, cy + 24)
    cv.drawPath(p, stroke(INK, 4.5))
    # mouth
    my = cy + 40
    talk = pose.get("mouth", 0.0)
    if look.get("mustache"):
        mp = skia.Path()
        mp.moveTo(cx, my - 9)
        mp.cubicTo(cx - 10, my - 16, cx - 26, my - 12, cx - 28, my - 2)
        mp.cubicTo(cx - 18, my - 6, cx - 8, my - 6, cx, my - 4)
        mp.cubicTo(cx + 8, my - 6, cx + 18, my - 6, cx + 28, my - 2)
        mp.cubicTo(cx + 26, my - 12, cx + 10, my - 16, cx, my - 9)
        shape(cv, mp, look.get("hair_color", "#5a3521") if look.get("hair") != "bald" else "#6d6d6d", 3)
    if talk > 0.15 or e in ("shock", "scared", "laugh", "happy", "yell"):
        o = max(talk, {"shock": 0.9, "scared": 0.6, "laugh": 1.0, "happy": 0.55, "yell": 1.0}.get(e, 0))
        if e in ("shock", "scared") and talk < 0.15:
            shape(cv, oval(cx, my + 4, 9, 13 * o), "#7a1f24", 4)
        else:
            w, h = 17 + 3 * o, 4 + 15 * o
            mp = skia.Path()
            mp.moveTo(cx - w, my); mp.quadTo(cx, my + 3, cx + w, my)
            mp.quadTo(cx + w * 0.9, my + h * 1.3, cx, my + h * 1.3)
            mp.quadTo(cx - w * 0.9, my + h * 1.3, cx - w, my)
            mp.close()
            shape(cv, mp, "#7a1f24", 4)
            if o > 0.45:
                cv.save(); cv.clipPath(mp, doAntiAlias=True)
                cv.drawPath(oval(cx, my + h * 1.3, w * 0.55, h * 0.45), fill("#e06470"))
                cv.restore()
    else:
        p = skia.Path()
        if e in ("sad", "angry", "worried", "bored"):
            p.moveTo(cx - 12, my + 6); p.quadTo(cx, my - 4, cx + 12, my + 6)
        elif e in ("smug",):
            p.moveTo(cx - 12, my + 2); p.quadTo(cx + 4, my + 8, cx + 15, my - 4)
        elif e in ("tired", "sleep"):
            p.moveTo(cx - 8, my + 2); p.lineTo(cx + 8, my + 2)
        else:  # neutral small smile
            p.moveTo(cx - 13, my); p.quadTo(cx, my + 9, cx + 13, my)
        cv.drawPath(p, stroke(INK, 4.5))


def _facial_hair(cv, look, cx, cy):
    b = look.get("beard")
    if not b:
        return
    col = look.get("hair_color", "#5a3521") if look.get("hair") != "bald" else "#8d8d8d"
    cv.save()
    cv.clipPath(_egg(cx, cy, HEAD_RX - 2, HEAD_RY - 2), doAntiAlias=True)
    p = skia.Path()
    if b == "full":
        p.moveTo(cx - HEAD_RX, cy + 4)
        p.quadTo(cx - 30, cy + 20, cx - 22, cy + 28)
        p.quadTo(cx, cy + 22, cx + 22, cy + 28)
        p.quadTo(cx + 30, cy + 20, cx + HEAD_RX, cy + 4)
        p.lineTo(cx + HEAD_RX, cy + HEAD_RY + 4)
        p.lineTo(cx - HEAD_RX, cy + HEAD_RY + 4)
        p.close()
        cv.drawPath(p, fill(col))
    else:  # stubble
        cv.drawPath(oval(cx, cy + HEAD_RY - 6, HEAD_RX * 0.9, 34), fill(col, 0.35))
    cv.restore()
    if b == "full":
        cv.drawPath(_egg(cx, cy, HEAD_RX, HEAD_RY), stroke(INK, OUT))


def _hair_back(cv, look, pose):
    hc, st = look["hair_color"], look["hair"]
    cx, cy = 0.0, HEAD_Y
    cv.save()
    if pose.get("head"):
        cv.rotate(pose["head"], 0, NECK_TOP)
    if st == "long":
        p = skia.Path()
        p.moveTo(cx - 62, cy - 30)
        p.quadTo(cx - 74, cy + 70, cx - 70, cy + 108)
        p.lineTo(cx + 70, cy + 108)
        p.quadTo(cx + 74, cy + 70, cx + 62, cy - 30)
        p.close()
        shape(cv, p, shade(hc, 0.92))
    elif st == "bob":
        shape(cv, rrect(cx - 66, cy - 40, 132, 112, 36), shade(hc, 0.92))
    elif st == "ponytail":
        p = skia.Path()
        p.moveTo(cx + 40, cy - 50)
        p.cubicTo(cx + 100, cy - 60, cx + 96, cy + 40, cx + 70, cy + 80)
        p.cubicTo(cx + 74, cy + 20, cx + 70, cy - 20, cx + 36, cy - 30)
        p.close()
        shape(cv, p, hc)
    cv.restore()


def _hair_front(cv, look, cx, cy):
    st, hc = look.get("hair"), look.get("hair_color", "#5a3521")
    if look.get("hat") in ("beanie", "cap", "police"):
        st = "short" if st not in ("long", "bob", "ponytail") else st
    if st in (None, "none"):
        return
    top = cy - HEAD_RY
    if st == "bald":
        for sd in (-1, 1):
            p = skia.Path()
            p.moveTo(cx + sd * (HEAD_RX - 3), cy - 30)
            p.quadTo(cx + sd * (HEAD_RX + 12), cy - 20, cx + sd * (HEAD_RX + 4), cy + 2)
            p.quadTo(cx + sd * (HEAD_RX - 4), cy - 6, cx + sd * (HEAD_RX - 8), cy - 4)
            p.close()
            shape(cv, p, hc, 4)
        cv.drawPath(oval(cx - 16, top + 16, 12, 6), fill("#ffffff", 0.35))
        return
    p = skia.Path()
    if st in ("short", "buzz", "side", "spiky", "curly", "bun", "ponytail"):
        # helmet-like cap from the temples, front edge just above the brows
        p.moveTo(cx - HEAD_RX - 4, cy - 4)
        p.cubicTo(cx - HEAD_RX - 8, top - 10, cx + HEAD_RX + 8, top - 10, cx + HEAD_RX + 4, cy - 4)
        p.lineTo(cx + HEAD_RX - 3, cy - 20)
        if st == "side":
            p.quadTo(cx + 20, cy - 50, cx - 26, cy - 40)
            p.quadTo(cx - 40, cy - 38, cx - HEAD_RX + 3, cy - 20)
        else:
            p.quadTo(cx, cy - 54, cx - HEAD_RX + 3, cy - 20)
        p.close()
        if st == "buzz":
            shape(cv, p, shade(hc, 1.1), 4)
        else:
            shape(cv, p, hc)
        if st == "spiky":
            sp = poly([(cx - 40, top + 8), (cx - 30, top - 20), (cx - 14, top + 2), (cx, top - 26),
                       (cx + 14, top + 2), (cx + 30, top - 20), (cx + 42, top + 8)])
            shape(cv, sp, hc, 5)
        if st == "curly":
            for i in range(7):
                a = math.pi * (i / 6)
                shape(cv, circle(cx - math.cos(a) * 50, top + 14 - math.sin(a) * 18, 19), hc, 5)
        if st == "bun":
            shape(cv, circle(cx, top - 16, 24), hc)
        cv.drawPath(oval(cx - 18, top + 14, 14, 5), fill("#ffffff", 0.18))
    elif st in ("long", "bob"):
        # crown + side curtains framing the face + short fringe
        p.moveTo(cx - HEAD_RX - 8, cy + 30)
        p.cubicTo(cx - HEAD_RX - 14, top - 14, cx + HEAD_RX + 14, top - 14, cx + HEAD_RX + 8, cy + 30)
        p.lineTo(cx + HEAD_RX - 4, cy + 26)
        p.quadTo(cx + HEAD_RX - 4, cy - 14, cx + 24, cy - 30)
        p.quadTo(cx, cy - 22, cx - 24, cy - 30)
        p.quadTo(cx - HEAD_RX + 4, cy - 14, cx - HEAD_RX + 4, cy + 26)
        p.close()
        shape(cv, p, hc)
        cv.drawPath(oval(cx - 18, top + 12, 14, 5), fill("#ffffff", 0.22))


def _hat(cv, look, cx, cy):
    h = look.get("hat")
    if not h:
        return
    hc = look.get("hat_color", "#d33a2f")
    top = cy - HEAD_RY
    if h == "beanie":
        p = skia.Path()
        p.moveTo(cx - HEAD_RX - 6, cy - 18)
        p.cubicTo(cx - HEAD_RX - 6, top - 30, cx + HEAD_RX + 6, top - 30, cx + HEAD_RX + 6, cy - 18)
        p.close()
        shape(cv, p, hc)
        shape(cv, rrect(cx - HEAD_RX - 8, cy - 30, 2 * HEAD_RX + 16, 20, 8), shade(hc, 0.85), 5)
    elif h in ("cap", "police"):
        p = skia.Path()
        p.moveTo(cx - HEAD_RX - 2, cy - 22)
        p.cubicTo(cx - HEAD_RX, top - 24, cx + HEAD_RX, top - 24, cx + HEAD_RX + 2, cy - 22)
        p.close()
        shape(cv, p, hc)
        shape(cv, oval(cx + 14, cy - 22, 52, 10), shade(hc, 0.8), 5)
        if h == "police":
            shape(cv, circle(cx, top + 4, 9), "#f5c542", 3)
    elif h == "straw":
        shape(cv, oval(cx, top + 22, 86, 18), "#f0d98a")
        shape(cv, rrect(cx - 46, top - 30, 92, 54, 12), "#f0d98a")
        cv.drawPath(rect(cx - 46, top + 4, 92, 14), fill("#2f5fb3"))
        cv.drawPath(rrect(cx - 46, top - 30, 92, 54, 12), stroke(INK, 5))
    elif h == "chef":
        shape(cv, rrect(cx - 44, top - 70, 88, 86, 30), "#ffffff")
    elif h == "crown":
        shape(cv, poly([(cx - 40, top + 6), (cx - 40, top - 34), (cx - 20, top - 12), (cx, top - 40),
                        (cx + 20, top - 12), (cx + 40, top - 34), (cx + 40, top + 6)]), "#f5c542", 5)
