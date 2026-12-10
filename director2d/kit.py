"""Helpers for writing 2D storyboards: word timing, framing, actor/prop builders, captions."""
import json
import re

HEIGHT = {"adult": 494, "teen": 457, "preteen": 410, "kid": 362, "small": 306, "baby": 198}
R = {"adult": 92, "teen": 90, "preteen": 88, "kid": 86, "small": 80, "baby": 64}


class Words:
    def __init__(self, align_path):
        a = json.load(open(align_path))
        self.w = a["words"]
        for i, w in enumerate(self.w):
            w["i"] = i
        self.duration = a["duration"]

    def s(self, i):
        return self.w[i]["start"]

    def e(self, i):
        return self.w[i]["end"]


def view(x, cy, vh):
    """camera centred on (x, cy) showing vh world px of height"""
    return [x, cy, 1920.0 / vh]


def frame(x, Y, age="adult", kind="medium", s=1.0, top=None):
    """camera framing one character standing at floor y=Y (vertical 9:16: a close-up still shows the upper body)"""
    h = HEIGHT[age] * s
    if kind == "wide":
        vh = h * 3.4
        return view(x, Y - 0.28 * vh, vh)
    if kind == "full":
        vh = h * 2.3
        return view(x, Y - 0.3 * vh, vh)
    mult, tp = {"medium": (1.75, 0.22), "close": (1.3, 0.17), "two": (2.1, 0.25)}[kind]
    vh = h * mult
    tp = tp if top is None else top
    return view(x, Y - h + (0.5 - tp) * vh, vh)


def frame2(xa, xb, Y, age="adult", kind="two", s=1.0, top=None):
    """two (or more) characters between xa and xb"""
    c = frame((xa + xb) / 2, Y, age, kind, s, top)
    need = (abs(xb - xa) + 2.6 * R[age] * s) / 0.5625
    if 1920 / c[2] < need:
        h = HEIGHT[age] * s
        tp = top if top is not None else 0.25
        return view((xa + xb) / 2, Y - h + (0.5 - tp) * need, need)
    return c


def actor(id, x, y, age=None, s=1.0, **kw):
    a = {"id": id, "x": x, "y": y, "s": s}
    app = kw.pop("app", {})
    if age:
        app["age"] = age
    if app:
        a["app"] = app
    a.update(kw)
    return a


def captions(words, t_end, max_words=3, max_chars=15, keywords=None):
    """1-3 word captions, punctuation kept, French spacing before ? ! :
    keywords: word indices (int) or lowercase words (str) drawn in the highlight colour."""
    kw = set(keywords or [])
    groups, cur = [], []
    for i, w in enumerate(words):
        cur.append(w)
        txt = " ".join(x["display"] for x in cur)
        nxt = words[i + 1] if i + 1 < len(words) else None
        end_p = bool(re.search(r"[.!?,:;]", w["punct"]))
        if end_p or len(cur) >= max_words or len(txt) >= max_chars or (nxt and len(txt) + len(nxt["display"]) + 1 > max_chars + 2):
            groups.append(cur)
            cur = []
    if cur:
        groups.append(cur)
    out = []
    for gi, g in enumerate(groups):
        t0 = g[0]["start"] - 0.04
        nxt = groups[gi + 1][0]["start"] - 0.04 if gi + 1 < len(groups) else t_end
        t1 = min(nxt, g[-1]["end"] + 0.45)
        parts = []
        for w in g:
            p = w["punct"]
            wd = w["word"]
            if w.get("i") in kw or wd.lower() in kw:
                wd = "*" + wd + "*"
            d = wd + ((" " + p) if p and p[0] in "?!:;" else p)
            parts.append(d)
        out.append({"t0": round(t0, 3), "t1": round(t1, 3), "text": " ".join(parts).replace("  ", " ")})
    return out
