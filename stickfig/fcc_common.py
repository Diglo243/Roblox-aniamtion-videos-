"""Shared poses / helpers for FEAR vs COURAGE vs CONFIDENCE (side-view walkers)."""
import math
from rig import *
from lake import walk

STAND = resolve(dict(lean=0.0, head=0.05))
LOOK_DOWN = resolve(dict(lean=0.18, head=0.75, ua1=0.25, fa1=0.3, ua2=0.15, fa2=0.3))
LEAN_BACK = resolve(dict(lean=-0.22, head=0.35, ua1=-0.4, fa1=0.6, ua2=-0.5, fa2=0.5, th1=-0.15, sh1=-0.1, th2=0.2, sh2=-0.3))
WIN = resolve(dict(lean=-0.12, head=-0.4, h1=(0.75, -4.1), h2=(-0.75, -3.95)))
HIPS = resolve(dict(lean=0.0, head=-0.15, h1=(0.32, 0.05), h2=(-0.05, 0.05), hs1=1, hs2=1))
HUG = resolve(dict(lean=0.42, head=0.6, th1=2.1, sh1=-2.7, th2=2.0, sh2=-2.6, h1=(1.35, -0.35), h2=(1.25, -0.25)))
HUG_LOW = resolve(dict(lean=0.55, head=0.85, th1=2.1, sh1=-2.7, th2=2.0, sh2=-2.6, h1=(1.3, -0.25), h2=(1.2, -0.15)))
BALANCE = resolve(dict(lean=0.04, head=0.3, ua1=1.25, fa1=0.25, ua2=-1.15, fa2=-0.25))
DIVE_PREP = resolve(dict(lean=0.1, head=0.1, h1=(0.4, -4.2), h2=(0.25, -4.15), th1=0.15, sh1=-0.5, th2=0.05, sh2=-0.45))
DIVE = resolve(dict(lean=0.0, head=-0.1, h1=(0.15, -4.4), h2=(0.05, -4.4), th1=0.0, sh1=0.0, th2=-0.05, sh2=0.0))
CANNON = resolve(dict(lean=0.3, head=0.3, th1=1.9, sh1=-2.4, th2=1.7, sh2=-2.2, h1=(1.2, -0.6), h2=(1.0, -0.5)))


def flail(t, k=1.0):
    return resolve(dict(lean=-0.1, head=-0.3,
                        ua1=2.3 + 0.8 * math.sin(t * 19) * k, fa1=0.4 + 0.3 * math.sin(t * 23),
                        ua2=1.9 + 0.8 * math.sin(t * 17 + 2) * k, fa2=0.4,
                        th1=0.6 + 0.5 * math.sin(t * 15) * k, sh1=-0.7, th2=0.1 - 0.4 * math.sin(t * 15) * k, sh2=-0.4))


def tread(t):
    return resolve(dict(lean=0.0, head=-0.15, ua1=1.3 + 0.45 * math.sin(t * 6), fa1=0.5,
                        ua2=1.1 - 0.45 * math.sin(t * 6), fa2=0.5,
                        th1=0.3 + 0.3 * math.sin(t * 7), sh1=-0.5, th2=0.1 - 0.3 * math.sin(t * 7), sh2=-0.4))


def tremble(q, t, amt):
    q = dict(q)
    q['lean'] += math.sin(t * 47) * 0.02 * amt
    q['head'] += math.sin(t * 53 + 1) * 0.05 * amt
    q['ua1'] += math.sin(t * 41) * 0.06 * amt
    q['ua2'] += math.sin(t * 43 + 2) * 0.06 * amt
    return q


def walker(x, stride=180.0, **kw):
    return walk(x / stride * 2 * math.pi, **kw)


def fig_style(dawn=0.0, light=(-0.55, -0.85)):
    return Style(hi=mixc(BODY, hx('FFE2BC'), dawn * .7), sh=mixc(SHADE, hx('A8968A'), dawn * .5), light=light)


def names_text(ctx, name, x, y, size, a=1.0):
    text(ctx, name, clamp(x, 150, 930), y, size, a=a, track=0.08)


def place_labels(ctx, items, size, track=0.08, pad=22, lo=40, hi=1040):
    """items: list of [name, x, y, alpha]; pushes overlapping labels apart horizontally, then draws."""
    boxes = []
    for name, x, y, a in items:
        w = text_width(ctx, name, size, track)[0]
        boxes.append([x, y, w, name, a])
    boxes.sort(key=lambda b: b[0])
    for _ in range(8):
        for i in range(len(boxes) - 1):
            A, B = boxes[i], boxes[i + 1]
            if abs(A[1] - B[1]) > size * 1.3:
                continue
            need = (A[2] + B[2]) / 2 + pad - (B[0] - A[0])
            if need > 0:
                A[0] -= need / 2
                B[0] += need / 2
        for b in boxes:
            b[0] = clamp(b[0], lo + b[2] / 2, hi - b[2] / 2)
    for x, y, w, name, a in boxes:
        text(ctx, name, x, y, size, a=a, track=track)
