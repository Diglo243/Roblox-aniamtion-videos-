"""Storyboard language + timeline runtime.

A storyboard is a Python function `build(S)` receiving a Story bound to the voice-over transcript.
Everything is timed on the spoken words, so a scene stays in sync whatever the voice:

    her = S.char("elle", "f"); him = S.char("lui", "m")
    S.title("PSYCHOLOGIE", "POURQUOI ELLE DEVIENT", "SILENCIEUSE ?")
    sh = S.shot("Pourquoi", "stage", cam="medium")          # the shot starts on the word "Pourquoi"
    a = sh.put(her, x=-130, d=1, pose="stand", emo="sad")
    b = sh.put(him, x=140, d=-1, pose="phone", emo="bored")
    a.pose("reach", at="ignorée").emo("hurt", at="ignorée")
    sh.bubble(a, "Tu m'écoutes ?", at="quand")
    sh.ui("label", "RETRAIT ÉMOTIONNEL", at="retrait")

Time references (`at`, `until`): None (shot start), seconds (float, from the shot start), a word
("mot", "mot#2" for its 2nd occurrence, "deux mots"), or (word, offset_seconds).
"""
import hashlib
import math
import re
import unicodedata

import skia

from .render import gfx, rig, face as facemod, sets as setsmod, ui, fx as fxmod
from .render.gfx import W, H, FPS, clamp, lerp, ease_in_out, ease_out, noise1
from .render.scene import Camera, draw_world, vignette, FLOOR_SCREEN_Y

STOP = set("""le la les un une des de du d l et à au aux en ce cet cette ces se sa son ses ta ton tes ma mon mes
que qui quoi ne pas plus il elle ils elles on nous vous je tu me te lui leur y a est sont être avoir c ça qu s n t m j
pour par sur dans avec mais ou donc car si comme the a an and or of to in on is are was were be he she it they you
i we his her its their my your this that at for with as but not so do does did have has had just""".split())


def fold(s):
    s = unicodedata.normalize("NFD", s.lower().replace("’", "'"))
    s = "".join(ch for ch in s if unicodedata.category(ch) != "Mn")
    return re.sub(r"[^\w'\-]+", "", s).strip("'-")


def caption_text(w, first_in_sentence, lang="fr", nouns=frozenset()):
    t = w.replace("’", "'")
    t = re.sub(r"[\.,!?;:…\"«»„“”‚‘()\[\]]+", "", t).strip()
    if not t:
        return ""
    if lang == "de":
        # German: nouns keep their capital; a sentence-initial word is lowered unless it is a known noun
        if first_in_sentence and t[:1].isupper() and t not in nouns and not (t.upper() == t and len(t) > 1):
            return t[:1].lower() + t[1:]
        return t
    if t.upper() == t and len(t) > 1 and not t.isdigit():
        return t  # acronym
    if t == "I":
        return t
    if first_in_sentence or not t[:1].isupper():
        return t.lower()
    return t  # proper noun


class TimeRef:
    pass


# ====================================================================== actors
class Act:
    def __init__(self, shot, cd, x=0.0, y=0.0, d=1, pose="stand", emo="neutral", energy=1.0, alpha=1.0, prop=None, **pkw):
        self.shot, self.cd = shot, cd
        self.x0, self.y, self.d0 = float(x), float(y), d
        self.energy = energy
        self.poses = [(0.0, rig.pose(pose, **pkw), 0.001)]
        self.emos = [(0.0, facemod.face_params(emo), 0.001)]
        self.moves = []      # (t0, t1, x0, x1, gait)
        self.turns = []      # (t, d)
        self.talks = []      # (t0, t1)
        self.loops = []      # (t0, t1, kind)
        self.emotes = []     # (t0, t1, kind)
        self.alphas = [(0.0, alpha, 0.001)]
        self.props = []      # (t, prop)
        self.looks = []      # (t, look_x)
        self.seed = int(hashlib.md5(cd.name.encode()).hexdigest()[:6], 16) % 1000 / 100.0
        self.blink_seed = self.seed * 7.3

    def _t(self, at):
        return self.shot.t(at)

    def pose(self, name, at=None, dur=0.28, **kw):
        self.poses.append((self._t(at), rig.pose(name, **kw), dur))
        self.poses.sort(key=lambda e: e[0])
        return self

    def emo(self, name, at=None, dur=0.16, **kw):
        self.emos.append((self._t(at), facemod.face_params(name, kw or None), dur))
        self.emos.sort(key=lambda e: e[0])
        return self

    def do(self, pose=None, emo=None, at=None, dur=0.28):
        if pose:
            self.pose(pose, at, dur)
        if emo:
            self.emo(emo, at)
        return self

    def move(self, x, at=None, dur=None, gait="walk", until=None):
        t0 = self._t(at)
        x_from = self.x_at(t0)
        dist = abs(x - x_from)
        if until is not None:
            dur = self._t(until) - t0
        if dur is None:
            dur = max(0.4, dist / (190.0 if gait == "walk" else 520.0))
        self.moves.append((t0, t0 + dur, x_from, float(x), gait))
        self.moves.sort(key=lambda e: e[0])
        if gait in ("walk", "run") and x != x_from:
            self.turns.append((t0, 1 if x > x_from else -1))
            self.turns.sort(key=lambda e: e[0])
        return self

    def turn(self, d, at=None):
        self.turns.append((self._t(at), d))
        self.turns.sort(key=lambda e: e[0])
        return self

    def talk(self, at=None, until=None):
        t0 = self._t(at)
        t1 = self._t(until) if until is not None else t0 + 1.2
        self.talks.append((t0, t1))
        return self

    def loop(self, kind, at=None, until=None):
        t0 = self._t(at)
        t1 = self._t(until) if until is not None else 1e9
        self.loops.append((t0, t1, kind))
        return self

    def emote(self, kind, at=None, dur=1.3, until=None):
        t0 = self._t(at)
        t1 = self._t(until) if until is not None else t0 + dur
        self.emotes.append((t0, t1, kind))
        self.shot.story.sfx_at(self.shot.t0 + t0, "tick" if kind in ("!", "?", "rays") else "pop_soft")
        return self

    def fade(self, alpha, at=None, dur=0.45):
        self.alphas.append((self._t(at), alpha, dur))
        self.alphas.sort(key=lambda e: e[0])
        return self

    def hold(self, prop, at=None):
        self.props.append((self._t(at), prop))
        self.props.sort(key=lambda e: e[0])
        return self

    def look(self, lx, at=None):
        self.looks.append((self._t(at), lx))
        return self

    # ---- evaluation
    def x_at(self, u):
        x = self.x0
        for (t0, t1, xa, xb, g) in self.moves:
            if u >= t1:
                x = xb
            elif u > t0:
                k = (u - t0) / (t1 - t0)
                k = k if g in ("walk", "run") else ease_in_out(k)
                if g in ("walk", "run"):  # ease the first/last 15 %
                    k = ease_in_out(k) * 0.3 + k * 0.7
                x = lerp(xa, xb, k)
                break
        return x

    def state(self, u):
        # pose blend
        cur = self.poses[0][1]
        for (t0, p, dur) in self.poses:
            if u >= t0:
                k = clamp((u - t0) / max(dur, 1e-3))
                cur = rig.blend_pose(cur, p, ease_in_out(k)) if k < 1 else p
            else:
                break
        p = dict(cur)
        # face blend
        fc = self.emos[0][1]
        for (t0, f, dur) in self.emos:
            if u >= t0:
                k = clamp((u - t0) / max(dur, 1e-3))
                fc = facemod.blend_face(fc, f, k) if k < 1 else f
            else:
                break
        fc = dict(fc)
        for (t0, lx) in self.looks:
            if u >= t0:
                fc["look_x"] = lx
        # facing
        d = self.d0
        for (t0, dd) in self.turns:
            if u >= t0:
                d = dd
        # locomotion
        x = self.x_at(u)
        walking = None
        for (t0, t1, xa, xb, g) in self.moves:
            if t0 <= u < t1 and g in ("walk", "run") and xa != xb:
                walking = (g, (abs(x - xa)) / (150.0 if g == "walk" else 260.0) * (self.cd.height / 470.0) ** -1)
        if walking:
            p = rig.walk_layer(p, walking[1], 1.0, run=walking[0] == "run")
        # loops
        talk = 0.0
        for (t0, t1, kind) in self.loops:
            if t0 <= u < t1:
                p = apply_loop(p, kind, u - t0, self.seed)
                if kind == "laugh":
                    talk = max(talk, 0.0)
        for (t0, t1) in self.talks:
            if t0 <= u < t1:
                ph = (u - t0) * 9.0
                talk = max(talk, 0.25 + 0.75 * abs(math.sin(ph) * math.sin(ph * 0.47 + 1)))
                p["head"] += 2.0 * math.sin(ph * 0.5)
        p = rig.idle_layer(p, u + self.shot.t0, self.seed, self.energy * (0.35 if walking else 1.0))
        # blink: every 2.5–4.5 s, 0.12 s
        blink = 0.0
        tt = u + self.shot.t0 + self.blink_seed
        period = 3.2 + 1.1 * math.sin(self.seed)
        ph = tt % period
        if ph < 0.13:
            blink = math.sin(ph / 0.13 * math.pi)
        # alpha
        al = self.alphas[0][1]
        for (t0, a, dur) in self.alphas:
            if u >= t0:
                al = lerp(al, a, ease_in_out(clamp((u - t0) / max(dur, 1e-3))))
        for (t0, prop) in self.props:
            if u >= t0:
                p["hand"] = prop or ""
        return dict(x=x, y=self.y, d=d, pose=p, face=fc, talk=talk, blink=blink, alpha=al)

    def head_world(self, u):
        st = self.state(u)
        R = rig.props_of(self.cd)["R"] * self.cd.height
        if st["pose"].get("bust", 0) > 0.5:
            return st["x"], -st["y"] + rig.bust_head_y(R), R, st
        J = rig.skeleton(self.cd, st["pose"], st["d"])
        hx, hy = J["head"]
        if abs(st["pose"]["rot"]) > 0.1:
            a = math.radians(st["pose"]["rot"] * st["d"])
            ox, oy = J["hip"]
            dx, dy = hx - ox, hy - oy
            hx, hy = ox + dx * math.cos(a) - dy * math.sin(a), oy + dx * math.sin(a) + dy * math.cos(a)
        R = rig.props_of(self.cd)["R"] * self.cd.height
        return st["x"] + hx, -st["y"] + hy, R, st

    def hand_world(self, u, side="F"):
        st = self.state(u)
        J = rig.skeleton(self.cd, st["pose"], st["d"])
        hx, hy = J["arm" + side][2]
        return st["x"] + hx, -st["y"] + hy


def apply_loop(p, kind, u, seed):
    p = dict(p)
    s = math.sin
    if kind == "gesture":      # talking hands
        p["aF"] += 18 * (0.5 + 0.5 * s(u * 5.0 + seed))
        p["eF"] += 30 * (0.5 + 0.5 * s(u * 6.3 + seed))
    elif kind == "laugh":
        p["lean"] -= 6 + 4 * s(u * 14)
        p["head"] -= 8 + 5 * abs(s(u * 14))
        p["hipy"] += 0.008 * abs(s(u * 14))
    elif kind == "cry" or kind == "sob":
        p["head"] += 3 * s(u * 16)
        p["lean"] += 2 * s(u * 16)
    elif kind == "shake" or kind == "tremble":
        p["hipx"] += 0.004 * s(u * 50)
        p["head"] += 2 * s(u * 37)
    elif kind == "angry":
        p["aF"] += 10 * s(u * 9)
        p["aB"] -= 10 * s(u * 9 + 1)
        p["lean"] += 3 * s(u * 9)
    elif kind == "nod":
        p["head"] += 9 * max(0, s(u * 7))
    elif kind == "no":
        p["head"] += 3 * s(u * 9)
    elif kind == "type":
        p["eF"] += 10 * s(u * 22)
        p["eB"] += 10 * s(u * 22 + 1.6)
    elif kind == "bounce" or kind == "jump":
        h = abs(s(u * 7))
        p["hipy"] += (0.06 if kind == "jump" else 0.015) * h
    elif kind == "wave":
        p["eF"] += 28 * s(u * 9)
    elif kind == "scroll":
        p["eF"] += 4 * s(u * 3)
        p["head"] += 1.5 * s(u * 2)
    elif kind == "breathe_hard":
        p["lean"] += 4 * s(u * 6)
        p["head"] += 3 * s(u * 6)
    elif kind == "stomp":
        p["lF"] = 25 * max(0, s(u * 8))
        p["kF"] = 30 * max(0, s(u * 8))
    elif kind == "sway":
        p["lean"] += 4 * s(u * 1.5)
        p["head"] += 6 * s(u * 1.5 + 0.5)
    return p


# ====================================================================== shots
class Shot:
    def __init__(self, story, idx, t0, w0, setname, mood, cam, trans, setopts):
        self.story, self.idx, self.t0, self.w0 = story, idx, t0, w0
        self.t1 = None
        self.setname, self.mood, self.setopts = setname, mood, setopts
        self.camspec = dict(preset=cam) if isinstance(cam, str) else dict(cam or {})
        self.trans = trans
        self.acts = []
        self.overlays = []   # (t0, t1, kind, params, space)  space: 'screen' | 'world'
        self._set = None
        self.tint = setopts.pop("tint", None)

    # ---- time
    def t(self, at):
        if at is None:
            return 0.0
        if isinstance(at, (int, float)):
            return float(at)
        off = 0.0
        if isinstance(at, tuple):
            at, off = at
        idx = self.story.find(at, self.w0)
        return self.story.words[idx]["s"] - self.t0 + off

    @property
    def dur(self):
        return (self.t1 or (self.t0 + 3)) - self.t0

    # ---- content
    def put(self, cd, **kw):
        a = Act(self, cd, **kw)
        self.acts.append(a)
        return a

    def cam(self, preset=None, **kw):
        if preset:
            self.camspec["preset"] = preset
        self.camspec.update(kw)
        return self

    def ui(self, kind, *args, at=None, until=None, sfx=True, **params):
        t0 = self.t(at)
        t1 = self.t(until) if until is not None else None
        self.overlays.append(dict(t0=t0, t1=t1, kind=kind, args=args, params=params, space="screen"))
        if sfx:
            self.story.sfx_at(self.t0 + t0, {"label": "pop_big", "card": "tick", "pill": "tick", "calendar": "tick",
                                             "phone": "swipe", "notification": "ding", "gauge": "tick", "bars": "tick",
                                             "clock": "tick", "list": "tick", "counter": "tick", "balance": "tick", "share": "swipe"}.get(kind, "pop_soft"))
        return self

    def bubble(self, act, text, at=None, until=None, style="white", dy=0.0, dx=0.0, talk=True, typing=True, size=44):
        t0 = self.t(at)
        t1 = self.t(until) if until is not None else None
        self.overlays.append(dict(t0=t0, t1=t1, kind="bubble", args=(text,), params=dict(act=act, style=style, dy=dy, dx=dx, typing=typing, size=size), space="screen"))
        if talk and act is not None:
            n = len(text) / 22.0 + 0.15
            act.talks.append((t0, min(t0 + n, t1 if t1 is not None else 1e9)))
        self.story.sfx_at(self.t0 + t0, "pop")
        return self

    def fx(self, kind, at=None, until=None, **params):
        t0 = self.t(at)
        t1 = self.t(until) if until is not None else None
        self.overlays.append(dict(t0=t0, t1=t1, kind=kind, args=(), params=params, space="world"))
        if kind == "cloud" and params.get("lightning"):
            for lt in params["lightning"]:
                self.story.sfx_at(self.t0 + t0 + lt, "thunder")
        return self

    def sfx(self, kind, at=None, gain=1.0):
        self.story.sfx_at(self.t0 + self.t(at), kind, gain)
        return self

    # ---- runtime
    def get_set(self):
        if self._set is None:
            self._set = setsmod.make_set(self.setname, self.mood, **self.setopts)
        return self._set

    def camera(self, u):
        cs = self.camspec
        preset = cs.get("preset", "medium")
        focus = cs.get("on")
        acts = [a for a in self.acts if a.cd.tint == 0xFFF4F5F8] or self.acts
        if isinstance(focus, Act):
            fxw = focus.x_at(min(u, self.dur))
            hh = focus.cd.height
        elif isinstance(focus, (int, float)):
            fxw, hh = float(focus), 470.0
        elif acts:
            xs = [a.x_at(0) for a in acts]
            fxw, hh = (min(xs) + max(xs)) / 2, max(a.cd.height for a in acts)
        else:
            fxw, hh = 0.0, 470.0
        if focus is None and acts and cs.get("follow"):
            xs = [a.x_at(u) for a in acts]
            fxw = (min(xs) + max(xs)) / 2
        base = {"wide": (0.78, 0.0, 1400), "medium": (1.0, 0.0, 1390), "medium_close": (1.32, -0.2, 1320),
                "close": (1.9, -0.62, 1080), "face": (3.1, -0.86, 960), "top": (1.0, 0.0, 1560)}[preset]
        z, fy, ay = base
        z = cs.get("zoom", z)
        fy = cs.get("fy", fy * hh) if "fy" in cs else fy * hh
        if isinstance(focus, Act) and preset in ("close", "face"):
            fy = -focus.y + fy
        ay = cs.get("ay", ay)
        fxw += cs.get("dx", 0.0)
        k = ease_in_out(clamp(u / max(0.5, self.dur)))
        z *= 1.0 + cs.get("push", 0.05) * k
        fxw += cs.get("pan", 0.0) * k
        for pt in cs.get("punch", []):
            pt = self.t(pt)
            if u >= pt:
                e = u - pt
                z *= 1.0 + 0.11 * (ease_out(clamp(e / 0.12)) if e < 0.12 else math.exp(-(e - 0.12) * 5) * 0.6 + 0.4 * 0 + 0.0)
        cam = Camera(fxw, fy, z, ay=ay)
        for (st, amp, sd) in cs.get("shake", []):
            st = self.t(st)
            if st <= u < st + sd:
                e = 1 - (u - st) / sd
                cam.x += amp * e * noise1(u * 40, 1) * 14 / z
                cam.y += amp * e * noise1(u * 43, 2) * 14 / z
        return cam


# ====================================================================== story
class Story:
    def __init__(self, transcript, fps=FPS):
        self.T = transcript
        self.words = transcript["words"]
        self.duration = transcript["duration"]
        self.fps = fps
        self.shots = []
        self.cast = {}
        self.title_spec = None
        self.emph = set()
        self.hide = set()
        self.sfx = []
        self.cursor = 0
        self.tail = 0.7
        self.music = dict(on=True, gain_db=-6.0, mood="dark")
        self.captions = True
        self._folded = [fold(w["w"]) for w in self.words]

    # ---- words
    def find(self, spec, start=0):
        spec = spec.strip()
        nth = 1
        m = re.match(r"^(.*)#(\d+)$", spec)
        if m:
            spec, nth = m.group(1), int(m.group(2))
        toks = [fold(x) for x in spec.split()]
        hits = 0
        for i in range(start, len(self.words)):
            if all(i + k < len(self.words) and self._folded[i + k] == toks[k] for k in range(len(toks))):
                hits += 1
                if hits == nth:
                    return i
        # fuzzy fallback: prefix match
        for i in range(start, len(self.words)):
            if self._folded[i].startswith(toks[0][:max(3, len(toks[0]) - 2)]):
                return i
        raise KeyError(f"word '{spec}' not found after word #{start} ({self.words[start]['w'] if start < len(self.words) else 'END'})")

    def char(self, key, gender="m", **kw):
        if key not in self.cast:
            h = kw.pop("height", 470.0 if gender == "m" else 425.0)
            self.cast[key] = rig.CharDef(key, gender, h, **kw)
        return self.cast[key]

    def figure(self, key, gender="m", height=380.0, **kw):
        """Grey background figure (crowd, ex, friends)."""
        return self.char(key, gender, height=height, tint=0xFF8C919C, **kw)

    def title(self, kicker, line1, line2="", until=None):
        self.title_spec = dict(kicker=kicker, line1=line1, line2=line2, until=until)

    def emphasize(self, *words):
        for w in words:
            self.emph.add(fold(w))

    def sfx_at(self, t, kind, gain=1.0):
        self.sfx.append((round(t, 3), kind, gain))

    def shot(self, start=None, setname="void", mood="neutral", cam="medium", trans="fade", **setopts):
        if not self.shots:
            t0, w0 = 0.0, 0
            if start is not None and not isinstance(start, (int, float)):
                w0 = self.find(start, 0)
        elif isinstance(start, (int, float)):
            t0 = float(start)
            w0 = next((i for i, w in enumerate(self.words) if w["s"] >= t0), len(self.words) - 1)
        else:
            w0 = self.find(start, self.cursor)
            t0 = max(self.shots[-1].t0 + 0.2, self.words[w0]["s"] - 1.0 / self.fps)
        sh = Shot(self, len(self.shots), t0, w0, setname, mood, cam, trans if self.shots else "cut", dict(setopts))
        if self.shots:
            self.shots[-1].t1 = t0
        self.shots.append(sh)
        self.cursor = w0 + 1
        if trans != "cut" and self.shots and len(self.shots) > 1:
            self.sfx_at(t0, "whoosh", 0.6)
        return sh

    def finalize(self):
        end = self.duration + self.tail if self.words else self.duration
        end = max(end, self.duration)
        self.end = end
        if self.shots:
            self.shots[-1].t1 = end
        self.nframes = int(math.ceil(end * self.fps))
        self._build_captions()
        return self

    def _build_captions(self):
        caps = []
        sent_start = True
        lang = self.T.get("language", "fr")
        nouns = set()
        if lang == "de":
            prev_end = True
            for w in self.words:
                t = re.sub(r"[\.,!?;:…\"«»„“”‚‘()\[\]]+", "", w["w"]).strip()
                if t and not prev_end and not w["w"].startswith("„") and t[:1].isupper():
                    nouns.add(t)
                prev_end = bool(re.search(r"[\.!?…:]$", w["w"].strip("\"»“")))
        loud = sorted([w["loud"] for w in self.words if len(fold(w["w"])) >= 4 and fold(w["w"]) not in STOP])
        thr = loud[int(len(loud) * 0.86)] if loud else 99
        for k, w in enumerate(self.words):
            txt = caption_text(w["w"], sent_start or w["w"].startswith("„"), lang, nouns)
            sent_start = bool(re.search(r"[\.!?…]$", w["w"].strip("\"»“")))
            if not txt:
                continue
            nxt = self.words[k + 1]["s"] if k + 1 < len(self.words) else w["e"] + 0.5
            t1 = nxt if nxt - w["e"] < 0.55 else w["e"] + 0.25
            f = fold(w["w"])
            big = f in self.emph or (f not in STOP and len(f) >= 4 and w["loud"] >= thr) or f.isdigit()
            if f in self.hide:
                continue
            caps.append((w["s"], t1, txt, big))
        self.caps = caps

    def shot_at(self, t):
        for sh in self.shots:
            if sh.t0 <= t < sh.t1:
                return sh
        return self.shots[-1]
