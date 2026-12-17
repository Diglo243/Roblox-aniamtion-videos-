"""Procedural actions -> Pose. Every action carries idle life (breathing, blinking, sway)."""
import math
from .character import Pose, SH_X, SH_Y, HEAD_Y, NECK_Y
from .core import lerp, clamp, smooth, seg, wobble, back, ease_out


def blink_at(t, seed):
    ph = (t + seed * 1.37) % 3.4
    return 1.0 if ph < 0.11 else 0.0


def base(t, seed=0.0, **kw):
    p = Pose(t=t)
    br = math.sin(t * 2.4 + seed) 
    p.bob = br * 3
    p.sq = 1 + br * 0.006
    sw = wobble(t, 0.35, seed)
    p.arm["l"] = [-7 - 3 * sw, -3 - 4 * sw]
    p.arm["r"] = [7 + 3 * sw, 3 + 4 * sw]
    p.head_tilt = 2.0 * wobble(t, 0.27, seed + 3)
    p.blink = blink_at(t, seed)
    p.look = (0.25 * wobble(t, 0.18, seed + 1), 0.05)
    p.__dict__.update(kw)
    return p


def set_talk(p, amt, t):
    """amt: 0..1 envelope (speaking or not) -> flapping mouth."""
    if amt <= 0:
        p.talk = 0.0
        return p
    f = 0.5 + 0.5 * math.sin(t * 2 * math.pi * 4.3) * math.sin(t * 2 * math.pi * 1.7 + 1)
    p.talk = amt * (0.25 + 0.75 * abs(f))
    return p


# ------------------------------------------------------------------ locomotion
def walk(t, seed=0.0, speed=1.0, dir=1, swing=24, **kw):
    p = base(t, seed, **kw)
    ph = t * 2 * math.pi * 1.9 * speed
    s = math.sin(ph)
    p.leg["l"] = [dir * swing * s - 2, dir * (swing * s - 10 * max(0, -math.cos(ph))) - 2]
    p.leg["r"] = [-dir * swing * s + 2, dir * (-swing * s - 10 * max(0, math.cos(ph))) + 2]
    p.arm["l"] = [-6 - dir * 20 * s, -6 - dir * 26 * s]
    p.arm["r"] = [6 + dir * 20 * s, 6 + dir * 26 * s]
    p.bob = -abs(math.cos(ph)) * 12
    p.turn = 0.5 * dir
    p.look = (0.6 * dir, 0)
    p.lean = 3 * dir
    return p


def run(t, seed=0.0, dir=1, **kw):
    p = base(t, seed, **kw)
    ph = t * 2 * math.pi * 3.0
    s = math.sin(ph)
    p.leg["l"] = [dir * 42 * s, dir * (42 * s - 40 * max(0, -math.cos(ph))) - dir * 10]
    p.leg["r"] = [-dir * 42 * s, dir * (-42 * s - 40 * max(0, math.cos(ph))) - dir * 10]
    p.arm["l"] = [-10 - dir * 40 * s, -10 - dir * 40 * s + dir * 80]
    p.arm["r"] = [10 + dir * 40 * s, 10 + dir * 40 * s + dir * 80]
    p.bob = -abs(math.cos(ph)) * 26
    p.lean = 10 * dir
    p.turn = 0.7 * dir
    p.look = (0.8 * dir, 0)
    return p


# ------------------------------------------------------------------ gestures
def talk(t, seed=0.0, amt=1.0, hand="r", energy=1.0, **kw):
    """talking with a gesturing hand."""
    p = base(t, seed, **kw)
    sgn = 1 if hand == "r" else -1
    g = 0.5 + 0.5 * math.sin(t * 3.1 + seed)
    p.hand[hand] = (sgn * (130 + 40 * g * energy), SH_Y + 120 - 90 * g * energy)
    p.head_tilt += 4 * math.sin(t * 2.3) * energy
    set_talk(p, amt, t)
    p.mouth = kw.get("mouth", p.mouth)
    return p


def point(t, seed=0.0, dir=1, up=0.0, hand=None, **kw):
    p = base(t, seed, **kw)
    hand = hand or ("r" if dir > 0 else "l")
    sgn = 1 if hand == "r" else -1
    p.hand[hand] = (sgn * SH_X + dir * 285, SH_Y - 20 - up * 200 + 6 * math.sin(t * 6))
    p.turn = 0.4 * dir
    p.look = (0.7 * dir, -0.2 * up)
    return p


def point_self(t, seed=0.0, **kw):
    p = base(t, seed, **kw)
    k = 0.5 + 0.5 * math.sin(t * 7)
    p.hand["r"] = (30, SH_Y + 50 - 10 * k)
    p.hint["r"] = (1, 0.2)
    p.hand["l"] = (-30, SH_Y + 70 - 10 * k)
    p.hint["l"] = (-1, 0.2)
    return p


def wave(t, seed=0.0, hand="r", **kw):
    p = base(t, seed, **kw)
    sgn = 1 if hand == "r" else -1
    p.arm[hand] = [sgn * 140, sgn * (170 + 25 * math.sin(t * 14))]
    p.mouth = kw.get("mouth", "grin")
    return p


def shrug(t, seed=0.0, k=1.0, **kw):
    p = base(t, seed, **kw)
    j = k * (0.85 + 0.15 * math.sin(t * 5))
    p.arm["l"] = [-25 - 15 * j, -25 - 95 * j]
    p.arm["r"] = [25 + 15 * j, 25 + 95 * j]
    p.head_tilt = 10 * j
    p.head_dy = 10 * j
    p.brows = kw.get("brows", "up")
    p.mouth = kw.get("mouth", "flat")
    return p


def arms_up(t, seed=0.0, k=1.0, **kw):
    p = base(t, seed, **kw)
    w = math.sin(t * 9) * 8
    p.arm["l"] = [-150 * k - w, -165 * k - w]
    p.arm["r"] = [150 * k + w, 165 * k + w]
    return p


def open_arms(t, seed=0.0, **kw):
    p = base(t, seed, **kw)
    w = math.sin(t * 4) * 6
    p.arm["l"] = [-110 - w, -140 - w]
    p.arm["r"] = [110 + w, 140 + w]
    return p


def hips(t, seed=0.0, **kw):
    p = base(t, seed, **kw)
    p.hand["l"] = (-96, -420)
    p.hint["l"] = (-1, -0.3)
    p.hand["r"] = (96, -420)
    p.hint["r"] = (1, -0.3)
    return p


def cross_arms(t, seed=0.0, **kw):
    p = base(t, seed, **kw)
    p.hand["l"] = (60, SH_Y + 120)
    p.hint["l"] = (-1, 0.6)
    p.hand["r"] = (-60, SH_Y + 130)
    p.hint["r"] = (1, 0.6)
    return p


def scratch_head(t, seed=0.0, **kw):
    p = base(t, seed, **kw)
    s = math.sin(t * 16) * 14
    p.hand["r"] = (110 + s, HEAD_Y - 120)
    p.hint["r"] = (1, -0.2)
    p.front = {"r"}
    p.head_tilt = -8
    p.brows = kw.get("brows", "worried")
    p.mouth = kw.get("mouth", "wavy")
    p.look = (0.3, -0.6)
    return p


def think(t, seed=0.0, **kw):
    p = base(t, seed, **kw)
    p.hand["r"] = (40, HEAD_Y + 140)
    p.hint["r"] = (1, 0.3)
    p.front = {"r"}
    p.hand["l"] = (70, SH_Y + 140)
    p.hint["l"] = (-1, 0.4)
    p.look = (0.5, -0.7)
    p.brows = "skeptic"
    p.mouth = "flat"
    return p


def hold_phone(t, seed=0.0, hand="r", up=0.0, look=True, **kw):
    """phone in front of the chest (up=1 raises it to show it)."""
    p = base(t, seed, **kw)
    sgn = 1 if hand == "r" else -1
    p.hand[hand] = (sgn * lerp(70, 150, up), lerp(SH_Y + 60, SH_Y - 170, up) + 4 * math.sin(t * 3))
    p.hint[hand] = (sgn, 0.6)
    p.hold[hand] = "phone"
    if look and up < 0.5:
        p.look = (0.45 * sgn, 0.75)
        p.head_tilt = 6 * sgn
    return p


def tap_phone(t, seed=0.0, **kw):
    """phone in left hand, right index tapping the screen."""
    p = base(t, seed, **kw)
    p.hand["l"] = (-30, SH_Y + 40)
    p.hint["l"] = (-1, 0.6)
    p.hold["l"] = "phone"
    tap = abs(math.sin(t * 10))
    p.hand["r"] = (-10 + 10 * math.sin(t * 3.7), SH_Y + 10 - 28 * tap)
    p.hint["r"] = (1, 0.6)
    p.front = {"r"}
    p.look = (-0.2, 0.8)
    p.head_tilt = -4
    return p


def phone_ear(t, seed=0.0, hand="r", **kw):
    p = base(t, seed, **kw)
    sgn = 1 if hand == "r" else -1
    p.hand[hand] = (sgn * 150, HEAD_Y + 30)
    p.hint[hand] = (sgn, 0.6)
    p.front = {hand}
    p.hold[hand] = "phone_ear"
    return p


def shocked(t, seed=0.0, t0=0.0, **kw):
    """jump-back reaction starting at t0."""
    p = base(t, seed, **kw)
    k = seg(t, t0, t0 + 0.18)
    j = math.sin(clamp((t - t0) / 0.35) * math.pi) if t >= t0 else 0
    p.bob -= 70 * j
    p.sq = 1 + 0.08 * j
    if t >= t0:
        p.arm["l"] = [lerp(-7, -120, k), lerp(-3, -170, k)]
        p.arm["r"] = [lerp(7, 120, k), lerp(3, 170, k)]
        p.eyes = kw.get("eyes", "wide")
        p.mouth = kw.get("mouth", "o")
        p.brows = "up"
        p.talk = 1
        p.look = (0, -0.1)
    return p


def facepalm(t, seed=0.0, **kw):
    p = base(t, seed, **kw)
    p.hand["r"] = (20, HEAD_Y + 10)
    p.hint["r"] = (1, 0.4)
    p.front = {"r"}
    p.head_tilt = 8 + 3 * math.sin(t * 3)
    p.head_dy = 14
    p.eyes = "closed"
    p.mouth = kw.get("mouth", "frown")
    return p


def laugh(t, seed=0.0, **kw):
    p = base(t, seed, **kw)
    sh = math.sin(t * 28)
    p.hand["l"] = (-40, -480 + 6 * sh)
    p.hint["l"] = (-1, 0.2)
    p.hand["r"] = (40, -480 - 6 * sh)
    p.hint["r"] = (1, 0.2)
    p.lean = -4 + 1.5 * sh
    p.bob += 6 * sh
    p.head_tilt = -10
    p.eyes = "happy"
    p.mouth = "laugh"
    p.brows = "up"
    return p


def cry(t, seed=0.0, **kw):
    p = base(t, seed, **kw)
    sh = math.sin(t * 22)
    p.hand["l"] = (-60, HEAD_Y + 60 + 6 * sh)
    p.hint["l"] = (-1, 0.5)
    p.hand["r"] = (60, HEAD_Y + 60 - 6 * sh)
    p.hint["r"] = (1, 0.5)
    p.bob += 4 * sh
    p.front = {"l", "r"}
    p.eyes = "tight"
    p.mouth = "laugh"
    p.brows = "sad"
    p.fx = {"tears"}
    return p


def angry(t, seed=0.0, **kw):
    p = base(t, seed, **kw)
    sh = math.sin(t * 26)
    p.arm["l"] = [-30, -150 + 10 * sh]
    p.arm["r"] = [30, 150 - 10 * sh]
    p.bob += 4 * sh
    p.eyes = "angry"
    p.brows = "angry"
    p.mouth = "teeth"
    p.fx = {"vein", "red"}
    return p


def sneak(t, seed=0.0, dir=1, **kw):
    p = walk(t * 0.7, seed, dir=dir, swing=18, **kw)
    p.t = t
    p.hand["l"] = (-60 + dir * 60, SH_Y + 30)
    p.hint["l"] = (-1, 0.5)
    p.hand["r"] = (60 + dir * 60, SH_Y + 20)
    p.hint["r"] = (1, 0.5)
    p.sq = 0.92
    p.lean = 8 * dir
    p.eyes = "half"
    p.mouth = "wavy"
    p.look = (-dir, 0)
    p.fx = {"sweat"}
    return p


def dive(t, seed=0.0, dir=1, **kw):
    """heroic leap with both arms forward."""
    p = base(t, seed, **kw)
    p.arm["l"] = [dir * 95, dir * 100]
    p.arm["r"] = [dir * 105, dir * 105]
    p.leg["l"] = [-dir * 40, -dir * 70]
    p.leg["r"] = [-dir * 20, -dir * 50]
    p.lean = dir * 50
    p.eyes = "angry"
    p.brows = "angry"
    p.mouth = "open"
    p.turn = dir
    p.look = (dir, 0)
    return p


def thumbs_up(t, seed=0.0, hand="r", **kw):
    p = base(t, seed, **kw)
    sgn = 1 if hand == "r" else -1
    p.hand[hand] = (sgn * 180, SH_Y - 40 + 6 * math.sin(t * 8))
    p.hint[hand] = (sgn, 0.6)
    p.mouth = kw.get("mouth", "grin")
    return p


def no_finger(t, seed=0.0, **kw):
    """wagging index: 'non non non'."""
    p = base(t, seed, **kw)
    w = math.sin(t * 14)
    p.hand["r"] = (120 + 40 * w, HEAD_Y + 90)
    p.hint["r"] = (1, 0.6)
    p.head_tilt = -6 * w
    p.eyes = kw.get("eyes", "half")
    p.mouth = kw.get("mouth", "smirk")
    p.brows = kw.get("brows", "skeptic")
    return p


def hand_on_chest(t, seed=0.0, **kw):
    p = base(t, seed, **kw)
    p.hand["r"] = (-20, SH_Y + 80)
    p.hint["r"] = (1, 0.5)
    p.hand["l"] = (-150, SH_Y + 40 - 30 * (0.5 + 0.5 * math.sin(t * 3)))
    p.hint["l"] = (-1, 0.6)
    p.eyes = "half"
    p.head_tilt = -6
    return p


def shades_off(t, seed=0.0, k=0.0, **kw):
    """k 0..1: hand lowers the sunglasses from the face."""
    p = base(t, seed, **kw)
    p.hand["r"] = (lerp(60, 150, k), lerp(HEAD_Y + 20, SH_Y + 20, k))
    p.hint["r"] = (1, 0.6)
    p.front = {"r"}
    if k < 0.3:
        p.fx = set(p.fx) | {"shades"}
    else:
        p.hold["r"] = "sunglasses"
    return p


def eat(t, seed=0.0, **kw):
    """chips bag in the left hand, right hand loops bag -> mouth."""
    p = base(t, seed, **kw)
    p.hand["l"] = (-110, SH_Y + 90)
    p.hint["l"] = (-1, 0.6)
    p.hold["l"] = "chips"
    cyc = (t * 1.25) % 1.0
    k = smooth(seg(cyc, 0.0, 0.45)) - smooth(seg(cyc, 0.6, 1.0))
    p.hand["r"] = (lerp(-100, 40, k), lerp(SH_Y + 30, HEAD_Y + 110, k))
    p.hint["r"] = (1, 0.6)
    p.front = {"r"}
    if k > 0.2:
        p.hold["r"] = "chip"
    p.mouth = "open" if k > 0.85 else "smile"
    if 0.0 < cyc < 0.08 or 0.62 < cyc < 0.85:
        p.mouth = "grin"
    p.look = (0.4, -0.1)
    return p


def controller_play(t, seed=0.0, **kw):
    p = base(t, seed, **kw)
    m = math.sin(t * 30) * 5
    p.hand["l"] = (-60, SH_Y + 120 + m)
    p.hint["l"] = (-1, 0.6)
    p.hand["r"] = (60, SH_Y + 120 - m)
    p.hint["r"] = (1, 0.6)
    p.hold["r"] = "controller"
    p.lean = 4 * math.sin(t * 2.4)
    p.look = (0, -0.3)
    p.mouth = kw.get("mouth", "grin")
    return p


def dial_ear(t, seed=0.0, **kw):
    return phone_ear(t, seed, **kw)
