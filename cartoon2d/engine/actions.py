"""Character actions -> Pose over time.

Every action is a small procedural animation (looped where it makes sense) so that a character is
never frozen: breathing bob, blinking, idle arm sway and lip-flap are layered on top.
Switching action blends the previous pose into the new one over ~0.22 s (no snapping).
"""
import math

from .character import Pose, ik
from .gfx import ease_io

NUMERIC = ("la", "lb", "ra", "rb", "ll", "lk", "rl", "rk", "head", "lean", "bob", "mouth", "blink")

# action -> default expression
ACTION_EXPR = {
    "idle": "neutral", "talk": "neutral", "wave": "happy", "fist_up": "happy", "cheer": "laugh", "hips": "smug",
    "point": "neutral", "think": "worried", "phone": "neutral", "look_phone": "neutral", "facepalm": "sad",
    "shrug": "worried", "cross_arms": "angry", "shock": "shock", "sad": "sad", "angry": "angry", "sleep": "sleep",
    "walk": "neutral", "run": "worried", "dance": "laugh", "hold": "happy", "present": "happy", "laugh": "laugh",
    "scared": "scared", "stretch": "tired", "count": "neutral", "yell": "yell", "sit": "neutral", "jump": "happy",
    "money": "happy", "cry": "sad", "proud": "smug", "bored": "bored", "nod": "happy", "no": "angry",
}

ACTIONS = sorted(ACTION_EXPR)


def _blink(t, seed):
    p = (t + seed * 0.731) % 3.3
    return 1.0 if p < 0.11 else 0.0


def _flap(t, seed):
    """lip flap while speaking: pseudo-random open amounts at ~11 Hz."""
    k = int(t * 11 + seed * 7)
    v = (math.sin(k * 12.9898 + seed) * 43758.5453) % 1.0
    return 0.25 + 0.75 * v


def base_pose(action, t, seed=0, talking=False, side_target=None):
    """Pose for `action` at local time t (s since the action started)."""
    s = math.sin
    p = Pose()
    sway = s(t * 1.7 + seed) * 2.5
    p.update(la=7 + sway, ra=7 - sway, bob=s(t * 2.4 + seed) * 1.6, blink=_blink(t, seed))
    a = action
    if a == "talk" or (talking and a == "idle"):
        # alternating explanatory gestures
        ph = (t * 0.8 + seed * 0.37) % 2
        if ph < 1:
            r = ik(1, 70, -400 + 12 * s(t * 5))
            p.update(ra=r[0], rb=r[1], hand_r="open")
        else:
            r = ik(-1, -70, -400 + 12 * s(t * 5))
            p.update(la=r[0], lb=r[1])
    elif a == "wave":
        p.update(ra=148, rb=10 + 28 * s(t * 11))
    elif a == "fist_up":
        k = min(1, t / 0.2)
        p.update(ra=150 * k + 7 * (1 - k), rb=20 + 8 * s(t * 9), hand_r="fist", bob=-abs(s(t * 9)) * 4)
    elif a == "cheer" or a == "dance":
        k = abs(s(t * 7))
        if a == "cheer":
            p.update(la=150 + 10 * k, lb=15, ra=150 + 10 * k, rb=15, bob=-k * 14, hand_l="fist", hand_r="fist")
        else:
            al = s(t * 6)
            p.update(la=110 + 40 * al, lb=40, ra=110 - 40 * al, rb=40, bob=-abs(s(t * 6)) * 12,
                     lean=4 * s(t * 3), ll=3 + 8 * max(0, al), rl=3 + 8 * max(0, -al))
    elif a == "hips" or a == "proud":
        l = ik(-1, -60, -305)
        r = ik(1, 60, -305)
        p.update(la=l[0], lb=l[1], ra=r[0], rb=r[1], lean=1.5 * s(t * 1.3))
    elif a == "point":
        p.update(ra=82 + 2 * s(t * 3), rb=-4)
    elif a == "present":
        p.update(ra=60 + 3 * s(t * 2), rb=-25, la=7)
    elif a == "think":
        r = ik(1, 34, -690, bend=1)
        p.update(ra=r[0], rb=r[1] + 6 * s(t * 8), head=-5, look=(0.6, -0.8))
    elif a == "phone":
        r = ik(1, 62, -615)
        p.update(ra=r[0], rb=r[1], prop_r="phone", head=4)
    elif a == "look_phone" or a == "count" or a == "money" or a == "hold":
        r = ik(1, 46, -470 + 4 * s(t * 2))
        prop = {"look_phone": "phone", "money": "money", "count": "money"}.get(a, None)
        p.update(ra=r[0], rb=r[1], prop_r=prop, look=(0.3, 0.9) if a == "look_phone" else (0, 0))
    elif a == "facepalm":
        r = ik(1, 8, -625)
        p.update(ra=r[0], rb=r[1], head=6, look=(0, 1))
    elif a == "shrug":
        l = ik(-1, -150, -390)
        r = ik(1, 150, -390)
        k = ease_io(min(1, t / 0.25))
        p.update(la=l[0] * k + 7 * (1 - k), lb=l[1] * k, ra=r[0] * k + 7 * (1 - k), rb=r[1] * k, head=-6 * k,
                 bob=-4 * k)
    elif a == "cross_arms":
        l = ik(-1, 48, -430, bend=1)
        r = ik(1, -48, -420, bend=1)
        p.update(la=l[0], lb=l[1], ra=r[0], rb=r[1], hand_l="fist", hand_r="fist")
    elif a in ("shock", "scared"):
        k = min(1, t / 0.12)
        l = ik(-1, -66, -590)
        r = ik(1, 66, -590)
        jitter = 2 * s(t * 40) if a == "scared" else 0
        p.update(la=l[0] * k + 7 * (1 - k), lb=l[1] * k, ra=r[0] * k + 7 * (1 - k), rb=r[1] * k,
                 bob=-10 * k * max(0, 1 - t * 3) + jitter)
    elif a == "sad" or a == "cry":
        p.update(la=4, ra=4, head=8 * s(t * 1.2) * 0.3 + 6, look=(0, 1), bob=2)
    elif a in ("angry", "no", "yell"):
        sh = s(t * 22) * 4
        if a == "yell":
            r = ik(1, 90, -560)
            p.update(ra=r[0], rb=r[1] + sh * 2, hand_r="fist", lean=-3)
        else:
            p.update(la=14 + sh, lb=-12, ra=14 - sh, rb=-12, hand_l="fist", hand_r="fist", head=sh * 0.4)
        if a == "no":
            p.update(head=10 * s(t * 9))
    elif a == "sleep":
        p.update(head=12, blink=1, bob=s(t * 1.5) * 3)
    elif a == "bored":
        p.update(head=5, la=3, ra=3)
    elif a == "nod":
        p.update(head=0, bob=4 * abs(s(t * 7)))
    elif a == "stretch":
        k = ease_io(min(1, t / 0.5))
        p.update(la=7 + 160 * k, lb=10, ra=7 + 160 * k, rb=10, bob=-6 * k, head=-4 * k)
    elif a == "laugh":
        p.update(head=-8 + 3 * s(t * 18), bob=3 * s(t * 18), la=20, lb=-60, ra=20, rb=-60)
    elif a in ("walk", "run"):
        f = 2.2 if a == "walk" else 3.4
        amp = 22 if a == "walk" else 34
        ph = s(t * f * 2 * math.pi)
        p.update(ll=3 + amp * 0.45 * max(0, ph), lk=12 * max(0, ph), rl=3 + amp * 0.45 * max(0, -ph),
                 rk=12 * max(0, -ph), la=10 + amp * 0.5 * ph, ra=10 - amp * 0.5 * ph,
                 bob=-abs(ph) * (6 if a == "walk" else 12), lean=(0 if a == "walk" else -4))
    elif a == "sit":
        p.update(sit=True)
    elif a == "jump":
        h = max(0, s(min(1, t / 0.6) * math.pi))
        p.update(bob=-90 * h, la=40 + 80 * h, ra=40 + 80 * h, lk=20 * h, rk=20 * h)
    if talking:
        p["mouth"] = _flap(t, seed)
    return p


def blend(p0, p1, k):
    if k >= 1:
        return p1
    out = Pose(**p1)
    for key in NUMERIC:
        out[key] = p0[key] + (p1[key] - p0[key]) * k
    out["look"] = tuple(p0["look"][i] + (p1["look"][i] - p0["look"][i]) * k for i in range(2))
    return out


def pose_at(track, t, seed=0, talking=False, expr_override=None, look=None):
    """track: sorted list of (t_start, action, expr|None). Returns blended Pose."""
    cur, prev = None, None
    for item in track:
        if item[0] <= t:
            prev, cur = cur, item
        else:
            break
    if cur is None:
        cur = track[0]
    t0, act, ex = cur[0], cur[1], (cur[2] if len(cur) > 2 else None)
    p = base_pose(act, max(0.0, t - t0), seed, talking)
    p["expr"] = expr_override or ex or ACTION_EXPR.get(act, "neutral")
    if prev is not None and t - t0 < 0.22:
        q = base_pose(prev[1], t - prev[0], seed, talking)
        q["expr"] = p["expr"]
        p = blend(q, p, ease_io((t - t0) / 0.22))
    if look is not None and p["look"] == (0.0, 0.0):
        p["look"] = look
    return p
