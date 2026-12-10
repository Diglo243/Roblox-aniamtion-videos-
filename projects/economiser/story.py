"""« Pourquoi c'est dur d'économiser » (DA v2, drapeau au mur dans l'intro) : storyboard 2D synced on the voice-over.
Run: python3 projects/economiser/story.py  -> projects/economiser/work/timeline.json"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "director2d"))
from kit import Words, view, frame, frame2, actor as A, captions  # noqa: E402

V = Words(os.path.join(HERE, "work", "align.json"))
s, e = V.s, V.e
DUR = round(V.duration, 3)
cast = json.load(open(os.path.join(HERE, "cast2d.json")))
SHOTS = []
T0 = 0.0


def rt(T):
    return round(T - T0, 3)


def talk(i0, i1):
    return [[rt(s(i0) - 0.03), rt(e(i1))]]


def cut(i):
    return s(i) - 0.06 if i > 0 else 0.0


def shot(i0, i1, set_, cam, actors=(), props=(), fx=(), **kw):
    global T0
    t0 = cut(i0)
    t1 = cut(i1) if i1 is not None else DUR
    T0 = t0
    cam = cam(t1 - t0) if callable(cam) else cam
    acts = [a(t0) if callable(a) else a for a in actors]
    prps = [p(t0) if callable(p) else p for p in props]
    fxs = [f(t0) if callable(f) else f for f in fx]
    lift = kw.pop("lift", 0)
    if lift:  # move overlays / icons / tags placed in world space (above the floor) when the framing changes
        for it in prps + fxs:
            if it.get("attach") or it.get("type") in ("desk", "bucket", "suitcase", "door"):
                continue
            if isinstance(it.get("y"), (int, float)) and it["y"] < 0:
                it["y"] += lift
            if it.get("path"):
                it["path"] = [[q[0], [q[1][0], q[1][1] + lift if q[1][1] < 0 else q[1][1]]] for q in it["path"]]
    d = {"t0": round(t0, 3), "t1": round(t1, 3), "set": set_, "cam": cam, "actors": acts, "props": prps, "fx": fxs}
    d.update(kw)
    SHOTS.append(d)


def push(c0, c1):
    return lambda d: [[0, c0], [d, c1]]


def at(i):  # time of word i relative to the current shot (evaluated lazily)
    return lambda: rt(s(i))


ROOM = {"night": True}                       # Nino's cosy room
FRIEND_DARK = {"night": True, "wall": "#9aa6c4", "duvet": "#3e4f86", "curtain": "#5c6a99", "poster1": "#58628c", "poster2": "#6b7aa8"}
PARTY = {"party": True}
OFFICE = {}
NINO = {}
BOOK = {"both": "book"}


def N(x=0, y=340, **kw):
    return A("nino", x, y, **kw)


def L(f):  # helper: build lazily so rt() uses the current shot start
    return f




OC = push(view(0, -40, 1300), view(0, -40, 1220))
NIGHT = {"night": True, "noBed": True, "wall": "#8d86c0", "poster1": "#7a6aa8", "poster2": "#5a78b0"}
DARK = [{"type": "vignette", "color": "rgba(10,10,50,0.55)"}]


def board(lines, t_write=None, brain=False, size=54, ats=None, x=150):
    d = {"type": "whiteboard", "x": x, "y": -60, "z": -10, "w": 400, "h": 400, "lines": lines, "size": size, "brain": brain}
    if t_write is not None:
        d["writeAt"] = t_write
    if ats is not None:
        d["writeAts"] = ats
    return d


# Nino lying in bed (side view, head on the pillow at about x=450, y=-265)
def BEDNINO(**kw):
    kw.setdefault("expr", "tired")
    return A("nino", 890, -265, rot=-1.5708, pose="idle", **kw)


BED = [{"type": "bed", "x": 690, "y": 0, "w": 720, "z": -1000}, {"type": "duvet", "x": 800, "y": -150, "w": 470, "h": 230, "z": 1e4}]
BW = push(view(690, -140, 1420), view(680, -150, 1320))       # wide: bed + room for thoughts
BC = push(view(530, -190, 860), view(520, -200, 790))         # close on the face
HEADX, HEADY = 450, -265


def th(text, x, y, t_in, size=40, w=260, h=150):
    size, w, h = int(size * 1.3), int(w * 1.3), int(h * 1.3)
    return {"type": "thought", "text": text, "x": x, "y": y, "in": t_in, "size": size, "w": w, "h": h, "z": 2e4}


def scrib(x, y, t_in, size=90, color=None):
    d = {"type": "sym", "kind": "scribble", "x": x, "y": y, "in": t_in, "size": size, "z": 2e4}
    if color:
        d["color"] = color
    return d


DUO = lambda d: [[0, frame2(-200, 200, 340, "adult", "two")], [d, frame2(-200, 200, 340, "adult", "two", 0.93)]]
MED = lambda d: [[0, frame(0, 340, "adult", "medium", 1.0, 0.3)], [d, frame(0, 340, "adult", "medium", 0.94, 0.3)]]
MC = lambda d: [[0, frame(0, 340, "adult", "medium")], [d, frame(0, 340, "adult", "close")]]
FLASH = {"type": "vignette", "color": "rgba(60,40,120,0.45)"}
GROUP = [("lila", -230, 320), ("max", 230, 320), ("sami", -110, 240), ("kid3", 120, 230)]


PLAIN = {"color": "#b9a8e6", "pattern": "dots"}
PLAIN2 = {"color": "#bfe3ff", "pattern": "dots"}
CALM = {"color": "#c8f0d2", "pattern": "dots"}


def tag(text, t_in, x=0, y=-270, color="#ffd23f", size=56, **kw):
    d = {"type": "tag", "text": text, "x": x, "y": y, "in": t_in, "size": size, "color": color, "z": 9.5e5}
    d.update(kw)
    return d


def sym(kind, t_in, dx=150, dy=-90, size=110, **kw):
    d = {"type": "sym", "kind": kind, "attach": "nino", "dx": dx, "dy": dy, "in": t_in, "size": size}
    d.update(kw)
    return d


def nth(text, t_in, dx=110, dy=-180, size=44, w=300, h=170):
    return {"type": "thought", "text": text, "attach": "nino", "dx": dx, "dy": dy, "in": t_in, "size": size, "w": w, "h": h, "z": 9e5}



# ---- DA v2 helpers -------------------------------------------------------------------------------
LAV, SKY, MINT, PEACH, VAN, ROSE = "#d9ccff", "#cfe6ff", "#c9efd9", "#ffd6c9", "#ffe3b3", "#f7d0f0"
DISC = lambda col, **kw: dict({"color": col}, **kw)
SCHOOL = {"sign": "COLLÈGE"}
EVE = {"night": True}
DW = push(view(0, -300, 1500), view(0, -300, 1400))          # disc wide
PUSHC = lambda d: [[0, frame(0, 340, "adult", "medium", 1.0, 0.3)], [d, frame(0, 340, "adult", "close", 1.0, 0.3)]]


def gauge(level, t_in=None, dx=175, dy=-40, who="nino"):
    d = {"type": "gauge", "attach": who, "dx": dx, "dy": dy, "level": level, "label": "PATIENCE", "z": 9e5}
    if t_in is not None:
        d["in"] = t_in
    return d


def bub(text, t_in, who="nino", dx=60, dy=-170, size=42):
    return {"type": "bubble", "text": text, "attach": who, "dx": dx, "dy": dy, "in": t_in, "size": size, "z": 9e5}


def H(i, x, y, **kw):  # floating head
    return A(i, x, y, headOnly=True, **kw)





MEM = {"type": "memory"}
UNI = {"shirt": "#2f6db5", "design": "buttons", "collar": "#7fd0ff", "pants": "#253055", "shoes": "#2b2b3a"}
SUIT = {"shirt": "#ffffff", "design": "buttons", "collar": "#ffd23f", "pants": "#2a2a40", "shoes": "#2b2b3a"}
JOM = push(view(0, 0, 1250), view(0, 0, 1150))          # Jo medium with headroom for icons
JOC = push(view(0, 20, 900), view(0, 10, 800))           # closer push-in
WIDE = push(view(-40, 0, 1500), view(40, 0, 1380))
DUOA = push(view(0, 40, 1200), view(0, 40, 1100))
NEURO = push(view(0, -140, 900), view(0, -140, 820))
NIGHTOFF = {"night": True}
BURST = {"color": "#23205a"}


def J(x=0, y=340, **kw):
    return A("jo", x, y, **kw)


def num(n, t_in=0.08, who="jo", dy=-30, dx=-175):
    return {"type": "num", "text": n, "attach": who, "dx": dx, "dy": dy, "in": t_in, "r": 105, "z": 9.6e5, "wob": 0.08}


def low(text, t_in, color="#ffd23f", size=52, y=300, **kw):
    return tag(text, t_in, y=y, color=color, size=size, **kw)


def ic(kind, t_in, x, y, size=150, **kw):
    d = {"type": "icon", "kind": kind, "x": x, "y": y, "in": t_in, "size": size, "float": 12, "wob": 0.06, "seed": x * 0.013, "z": 9.4e5}
    d.update(kw)
    return d


def fly(kind, t_in, p0, p1, dur=0.7, size=140, **kw):  # icon travelling from p0 to p1
    d = {"type": "icon", "kind": kind, "in": t_in, "size": size, "path": [[t_in, p0], [t_in + dur, p1]], "z": 9.4e5, "wob": 0.1}
    d.update(kw)
    return d


def speed(t=0.0, d=0.55):
    return {"type": "speedlines", "from": t, "to": t + d}



def coins_rain(t_in, xs=(-120, 30, 150), y0=-1000, y1=-260, size=90, gap=0.18):
    return [lambda t0, i=i, x=x: fly("coin", t_in + i * gap, [x, y0], [x * 0.5, y1], 0.55, size) for i, x in enumerate(xs)]


def coins_away(t_in, x0=0, y0=-250, n=4, size=90):
    return [lambda t0, i=i: fly("coin", t_in + i * 0.15, [x0, y0], [(-1) ** i * (380 + 60 * i), -1100], 0.8, size, out=t_in + i * 0.15 + 0.8) for i in range(n)]


# ---------------- INTRO : drapeau français accroché au mur ----------------
# Pourquoi les Africains français ont-ils autant de mal à économiser de l'argent ?
shot(0, 12, "living", push(view(40, -60, 1300), view(40, -70, 1150)),
     [lambda t0: J(0, 340, path=[[0, [420, 340]], [1.4, [40, 340]]], holdItems={"R": "phone"},
                   pose=[[0, "phoneLook"], [rt(s(9)), "shrug"]], expr=[[0, "neutral"], [rt(s(5)), "worried"], [rt(s(9)), "confused"]],
                   look=[[0, -0.4], [1.5, 0.0], [rt(s(9)), 0.3]])],
     [{"type": "wallflag", "country": "fr", "x": 40, "y": -600, "w": 500, "z": -900},
      lambda t0: ic("africa", rt(s(2)), -190, -170, 110),
      lambda t0: ic("piggy", rt(s(9)), 240, -170, 110),
      lambda t0: sym("?", rt(s(10)), 160, -80, 110, attach="jo"),
      lambda t0: low("ÉCONOMISER ?", rt(s(9)), size=56, y=300, trot=-0.04)],
     fx=[lambda t0: {"type": "punch", "at": rt(s(9)), "amt": 0.06}])

# Tu vis en France, tu travailles tous les mois, ton salaire tombe régulièrement…
shot(12, 25, "disc", JOM,
     [lambda t0: J(pose=[[0, "pointUp"], [rt(s(16)), "explain"], [rt(s(22)), "cheer"]], expr=[[0, "neutral"], [rt(s(16)), "happy"], [rt(s(22)), "joy"]],
                   look=[[0, 0], [rt(s(17)), 0.5], [rt(s(22)), -0.2]], hop=[[rt(s(22)), rt(s(22)) + 0.5]])],
     [lambda t0: ic("tower", rt(s(16)), 230, -180, 130),
      lambda t0: {"type": "days", "x": 0, "y": -400, "n": 7, "gap": 80, "tickFrom": rt(s(18)), "tickEvery": 0.12, "in": rt(s(18)) - 0.1}]
     + coins_rain(rt(s(22)) + 0.05), setOpts=DISC(SKY), trans="whip", lift=0)

# mais à la fin du mois, ton compte bancaire est presque vide.
shot(25, 37, "disc", JOM,
     [lambda t0: J(holdItems={"R": "phone"}, pose=[[0, "phoneLook"], [rt(s(36)), "face"]], expr=[[0, "happy"], [rt(s(32)), "worried"], [rt(s(36)), "shock"]],
                   tremble=[[rt(s(36)), rt(s(36)) + 0.8]])],
     [lambda t0: {"type": "calendar", "x": -230, "y": -330, "in": rt(s(27)), "z": 9e5, "s": 0.6},
      lambda t0: ic("card", rt(s(32)), 220, -330, 140, wob=0.12),
      lambda t0: ic("wallet", rt(s(35)), 0, -440, 120),
      lambda t0: low("PRESQUE VIDE", rt(s(36)), color="#ff8f8f", size=56)],
     fx=[lambda t0: {"type": "shake", "from": rt(s(36)), "to": rt(s(36)) + 0.4, "amt": 6}, lambda t0: {"type": "punch", "at": rt(s(36)), "amt": 0.07}], setOpts=DISC(PEACH))

# Et le plus étrange, c'est que tu n'as même pas l'impression d'avoir fait des folies.
shot(37, 52, "disc", JOM,
     [lambda t0: J(pose=[[0, "think"], [rt(s(44)), "shrug"], [rt(s(50)), "cross"]], expr=[[0, "confused"], [rt(s(44)), "awkward"], [rt(s(50)), "deadpan"]],
                   look=[[0, -0.4], [rt(s(44)), 0.4], [rt(s(50)), 0]])],
     [lambda t0: nth("J'ai rien acheté...", rt(s(40)), 150, -200, 38, 330, 170) | {"attach": "jo"},
      lambda t0: ic("cart", rt(s(49)), -220, -380, 130),
      lambda t0: {"type": "sym", "kind": "cross", "x": -220, "y": -400, "in": rt(s(51)), "size": 130},
      lambda t0: low("PAS DE FOLIES", rt(s(51)), color="#c7a6ff")], setOpts=DISC(LAV))

# Pour beaucoup d'Africains installés en France, économiser de l'argent est devenu un véritable défi.
shot(52, 66, "disc", push(view(0, 0, 1500), view(0, 0, 1380)),
     [lambda t0: J(0, 345, pose=[[0, "idle"], [rt(s(58)), "hips"]], expr="neutral"),
      lambda t0: A("grace", -260, 330, path=[[0, [-800, 330]], [1.0, [-260, 330]]], pose=[[0, "idle"], [1.1, "wave"], [rt(s(64)), "cross"]], expr=[[0, "happy"], [rt(s(64)), "worried"]], look=0.4),
      lambda t0: A("prof", 260, 330, path=[[0.2, [800, 330]], [1.2, [260, 330]]], pose=[[0, "idle"], [rt(s(64)), "shrug"]], app={"glasses": False, "shirt": "#2ec4a0", "design": "plaid"}, expr=[[0, "neutral"], [rt(s(64)), "confused"]], look=-0.4),
      lambda t0: A("maman_jo", -470, 345, path=[[0.5, [-900, 345]], [1.6, [-470, 345]]], pose="idle", expr="happy", look=0.4),
      lambda t0: A("sami", 470, 345, path=[[0.7, [900, 345]], [1.8, [470, 345]]], app={"age": "adult"}, pose=[[0, "idle"], [rt(s(64)), "face"]], expr=[[0, "neutral"], [rt(s(64)), "worried"]], look=-0.4)],
     [lambda t0: ic("piggy", rt(s(58)), 0, -560, 140),
      lambda t0: tag("UN VÉRITABLE DÉFI", rt(s(64)), y=-720, color="#ffd23f", size=58)],
     fx=[lambda t0: {"type": "ring", "at": rt(s(64)), "x": 0, "y": -480}], setOpts=DISC(MINT), trans="whip", lift=170)

# Pourtant, lorsqu'on regarde leur salaire depuis l'Afrique, on pourrait croire qu'ils gagnent énormément.
shot(66, 79, "disc", DUOA,
     [lambda t0: A("sami", -190, 340, app={"age": "adult"}, holdItems={"R": "phone"}, pose=[[0, "phoneLook"], [rt(s(75)), "cheer"]], expr=[[0, "neutral"], [rt(s(75)), "excited"]],
                   look=0.6, hop=[[rt(s(78)), rt(s(78)) + 0.5]]),
      lambda t0: J(190, 340, pose=[[0, "idle"], [rt(s(77)), "shrug"]], expr=[[0, "happy"], [rt(s(77)), "awkward"]], look=-0.6)],
     [lambda t0: ic("africa", rt(s(71)), -190, -560, 120),
      lambda t0: {"type": "thought", "text": "Il est riche !", "attach": "sami", "dx": 150, "dy": -170, "in": rt(s(74)), "size": 36, "w": 300, "h": 160, "z": 9e5},
      lambda t0: low("ÉNORMÉMENT ?", rt(s(78)), color="#ffd23f", size=56, y=330)] + coins_rain(rt(s(77)), xs=(120, 220, 300), y1=-400, size=80),
     setOpts=DISC(VAN), lift=0)

# ---------------- RAISON 1 : le coût de la vie ----------------
shot(79, 86, "disc", JOM, [lambda t0: J(pose=[[0, "pointUp"], [rt(s(82)), "explain"]], expr=[[0, "neutral"], [rt(s(82)), "worried"]])],
     [num(1), lambda t0: tag("LE COÛT DE LA VIE", rt(s(81)), y=-420, size=54)],
     fx=[{"type": "ring", "at": 0.12, "x": -175, "y": -120}, speed()], setOpts=DISC(PEACH), trans="whip", lift=0)
# Entre le loyer, l'électricité, les transports, les assurances et les courses,
shot(86, 97, "disc", JOM,
     [lambda t0: J(pose=[[0, "cross"], [rt(s(91)), "face"], [rt(s(96)), "shrug"]], expr=[[0, "worried"], [rt(s(93)), "desperate"]],
                   look=[[0, -0.5], [rt(s(89)), 0.5], [rt(s(91)), -0.5], [rt(s(93)), 0.5], [rt(s(96)), 0]], tremble=[[rt(s(96)), rt(s(97)) + 0.4]])],
     [lambda t0: fly("house", rt(s(88)), [-700, -400], [-200, -380], 0.35, 110), lambda t0: tag("LOYER", rt(s(88)) + 0.25, x=-200, y=-250, size=40, color="#ffc4dc"),
      lambda t0: fly("bulb", rt(s(89)), [700, -400], [200, -380], 0.35, 110), lambda t0: tag("ÉLECTRICITÉ", rt(s(89)) + 0.25, x=200, y=-250, size=40, color="#ffd23f"),
      lambda t0: fly("bus", rt(s(91)), [-700, -150], [-200, -60], 0.35, 100), lambda t0: tag("TRANSPORTS", rt(s(91)) + 0.25, x=-200, y=40, size=40, color="#a8e6ff"),
      lambda t0: fly("shield", rt(s(93)), [700, -150], [200, -70], 0.35, 100), lambda t0: tag("ASSURANCES", rt(s(93)) + 0.25, x=200, y=40, size=40, color="#9be7a8"),
      lambda t0: fly("cart", rt(s(96)), [0, -1100], [0, -460], 0.35, 120), lambda t0: tag("COURSES", rt(s(96)) + 0.25, x=0, y=-330, size=40, color="#c7a6ff")],
     fx=[lambda t0: {"type": "punch", "at": rt(s(96)) + 0.3, "amt": 0.05}], setOpts=DISC(VAN), lift=0)
# une grande partie du salaire disparaît avant même d'avoir commencé à vivre.
shot(97, 109, "disc", JOC,
     [lambda t0: J(pose=[[0, "holdOut"], [rt(s(102)), "face"], [rt(s(107)), "cross"]], holdItems=[[0, {"R": "bills"}], [rt(s(102)), None]],
                   expr=[[0, "happy"], [rt(s(102)), "shock"], [rt(s(107)), "sad"]], look=[[0, 0.3], [rt(s(102)), 0], [rt(s(103)), -0.5]])]
     + [],
     coins_away(rt(s(102)), 120, -100, 5, 80) +
     [lambda t0: {"type": "text", "text": "POUF !", "x": 200, "y": -330, "in": rt(s(102)), "out": rt(s(103)) + 0.3, "size": 80, "color": "#ffd23f"},
      lambda t0: low("AVANT MÊME DE VIVRE", rt(s(106)), color="#ff8f8f", size=48, y=260)],
     fx=[lambda t0: {"type": "punch", "at": rt(s(102)), "amt": 0.07}], setOpts=DISC(PEACH))

# ---------------- RAISON 2 : la famille restée au pays ----------------
shot(109, 116, "disc", JOM, [lambda t0: J(pose=[[0, "pointUp"], [rt(s(112)), "idle"]], expr=[[0, "neutral"], [rt(s(112)), "sweet"]])],
     [num(2), lambda t0: tag("LA FAMILLE AU PAYS", rt(s(111)), y=-420, size=52),
      lambda t0: ic("family", rt(s(112)), 220, -260, 120), lambda t0: ic("africa", rt(s(115)), 220, -60, 90)],
     fx=[{"type": "ring", "at": 0.12, "x": -175, "y": -120}, speed()], setOpts=DISC(MINT), trans="whip", lift=0)
# Quand un proche tombe malade, quand un parent demande de l'aide ou qu'un frère a besoin de frais scolaires,
shot(116, 135, "disc", DUOA,
     [lambda t0: J(-190, 340, holdItems={"R": "phone"}, pose=[[0, "phone"], [rt(s(126)), "face"], [rt(s(134)), "phone"]], expr=[[0, "neutral"], [rt(s(120)), "worried"], [rt(s(134)), "tired"]], look=0.6),
      lambda t0: A("maman_jo", 200, 340, holdItems={"L": "phone"}, pose=[[0, "phone"], [rt(s(124)), "explain"], [rt(s(129)), "phone"]], expr=[[0, "sad"], [rt(s(124)), "worried"]], look=-0.6, talk=[[rt(s(117)), rt(e(134))]])],
     [lambda t0: ic("medkit", rt(s(119)), 200, -600, 110), lambda t0: tag("MALADE", rt(s(120)), x=200, y=-470, size=40, color="#ffc4dc", out=rt(s(124)) - 0.1),
      lambda t0: dict(bub("Tu peux aider ?", rt(s(124)), "maman_jo", -40, -170, 36), out=rt(s(128)) - 0.1),
      lambda t0: ic("school", rt(s(133)), 200, -600, 110, **{"in": rt(s(133))}), lambda t0: tag("FRAIS SCOLAIRES", rt(s(134)), x=150, y=-470, size=40, color="#a8e6ff"),
      lambda t0: ic("africa", 0.2, 200, -820, 80)], setOpts=DISC(ROSE), lift=0)
# il devient difficile de dire non.
shot(135, 141, "disc", JOC,
     [lambda t0: J(pose=[[0, "cross"], [rt(s(139)), "shrug"]], expr=[[0, "worried"], [rt(s(139)), "awkward"]],
                   look=[[0, -0.5], [0.25, 0.5], [0.5, -0.5], [0.75, 0.5], [1.0, 0.0]])],
     [lambda t0: low("DIRE NON ?", rt(s(138)), color="#ff8f8f", size=58, y=260, xAt=rt(s(140)) + 0.25 - rt(s(138))),
      lambda t0: sym("drop", rt(s(140)), -150, -60, 70, attach="jo")], setOpts=DISC(LAV))
# Et ces petites aides répétées peuvent représenter une somme considérable sur une année.
shot(141, 154, "disc", JOM,
     [lambda t0: J(holdItems={"R": "phone"}, pose=[[0, "phone"], [rt(s(149)), "face"]], expr=[[0, "neutral"], [rt(s(149)), "shock"]], tremble=[[rt(s(150)), rt(s(150)) + 0.6]], look=0.4)],
     [lambda t0: ic("send", rt(s(143)), 230, -260, 120),
      lambda t0: {"type": "days", "x": 0, "y": -420, "n": 12, "gap": 58, "tickFrom": rt(s(144)), "tickEvery": 0.2, "in": rt(s(143))},
      lambda t0: fly("weight", rt(s(149)), [0, -1100], [-220, -300], 0.4, 140),
      lambda t0: low("UNE SOMME ÉNORME", rt(s(150)), color="#ffd23f", size=50)]
     + [lambda t0, i=i: fly("coin", rt(s(144)) + i * 0.4, [120, -200], [520, -560], 0.5, 60, out=rt(s(144)) + i * 0.4 + 0.5) for i in range(7)],
     fx=[lambda t0: {"type": "punch", "at": rt(s(149)) + 0.4, "amt": 0.06}, lambda t0: {"type": "shake", "from": rt(s(149)) + 0.4, "to": rt(s(149)) + 0.7, "amt": 5}], setOpts=DISC(SKY), lift=0)

# ---------------- RAISON 3 : la pression sociale ----------------
shot(154, 159, "disc", JOM, [lambda t0: J(pose=[[0, "pointUp"], [rt(s(158)), "face"]], expr=[[0, "neutral"], [rt(s(158)), "worried"]])],
     [num(3), lambda t0: tag("LA PRESSION SOCIALE", rt(s(156)), y=-420, size=52), lambda t0: fly("weight", rt(s(157)), [220, -1100], [220, -280], 0.35, 120)],
     fx=[{"type": "ring", "at": 0.12, "x": -175, "y": -120}, speed(), lambda t0: {"type": "shake", "from": rt(s(157)) + 0.35, "to": rt(s(157)) + 0.6, "amt": 5}],
     setOpts=DISC(LAV), trans="whip", lift=0)
# Il faut parfois bien s'habiller, participer aux événements familiaux,
shot(159, 168, "disc", JOM,
     [lambda t0: J(pose=[[0, "idle"], [rt(s(163)), "hips"], [rt(s(166)), "clap"]],
                   expr=[[0, "neutral"], [rt(s(163)), "proud"], [rt(s(166)), "joy"]], hop=[[rt(s(166)), rt(s(166)) + 0.5]], look=[[0, 0.3], [rt(s(166)), 0]])],
     [lambda t0: fly("shirt", rt(s(162)), [-700, -500], [-230, -320], 0.4, 120), lambda t0: tag("BIEN S'HABILLER", rt(s(163)), x=-200, y=-190, size=40, color="#c7a6ff"),
      lambda t0: {"type": "garland", "x": 0, "y": -560, "x0": -500, "x1": 500, "in": rt(s(165)), "z": 9e5},
      lambda t0: {"type": "balloon", "path": [[rt(s(165)), [240, 100]], [rt(s(165)) + 2.5, [260, -500]]], "color": "#ff5d8f", "in": rt(s(165)), "z": 9e5},
      lambda t0: {"type": "balloon", "path": [[rt(s(166)), [-260, 140]], [rt(s(166)) + 2.5, [-240, -460]]], "color": "#5ec8ff", "in": rt(s(166)), "z": 9e5, "seed": 2}],
     fx=[lambda t0: {"type": "confetti", "from": rt(s(166)), "n": 50}], setOpts=DISC(ROSE), lift=0)
# envoyer des cadeaux et montrer que la vie en France se passe bien.
shot(168, 181, "disc", JOM,
     [lambda t0: J(holdItems=[[0, None], [rt(s(172)), {"R": "phone"}]], pose=[[0, "holdOut"], [rt(s(172)), "phone"], [rt(s(179)), "hips"]],
                   expr=[[0, "happy"], [rt(s(172)), "joy"], [rt(s(179)), "smug"]], look=[[0, 0.5], [rt(s(172)), 0]])],
     [lambda t0: fly("gift", rt(s(169)), [80, -200], [700, -620], 0.7, 110, out=rt(s(169)) + 0.7),
      lambda t0: fly("gift", rt(s(170)), [80, -200], [700, -480], 0.7, 100, out=rt(s(170)) + 0.7, color="#ffd23f"),
      lambda t0: tag("DES CADEAUX", rt(s(170)), x=-200, y=-380, size=40, color="#ffc4dc", out=rt(s(172))),
      lambda t0: sym("sparkle", rt(s(175)), 150, -150, 80, attach="jo"),
      lambda t0: tag("TOUT VA BIEN !", rt(s(179)), y=-420, size=54, color="#9be7a8"),
      lambda t0: {"type": "flagcard", "country": "fr", "x": 230, "y": -260, "in": rt(s(177)), "w": 150, "float": 8}], setOpts=DISC(VAN), lift=0)
# Même quand la réalité financière est beaucoup moins confortable.
shot(181, 190, "spot", push(view(0, 20, 1350), view(0, 0, 1000)),
     [lambda t0: J(pose=[[0, "hips"], [rt(s(184)), "cross"]], expr=[[0, "smug"], [rt(s(184)), "sad"]], look=[[0, 0], [rt(s(185)), -0.4]])],
     [lambda t0: ic("wallet", rt(s(185)), -220, -260, 110), lambda t0: ic("chartdown", rt(s(188)), 220, -260, 110),
      lambda t0: tag("LA RÉALITÉ", rt(s(184)), y=-460, size=52, color="#ff8f8f")], setOpts={"x": 0}, trans="whip", lift=0)

# ---------------- CONCLUSION ----------------
# Finalement, certains ne manquent pas forcément de volonté pour économiser.
shot(190, 200, "disc", JOM,
     [lambda t0: J(pose=[[0, "idle"], [rt(s(195)), "fist"], [rt(s(199)), "hips"]], expr=[[0, "neutral"], [rt(s(195)), "angry"], [rt(s(199)), "proud"]])],
     [lambda t0: ic("piggy", rt(s(198)), 220, -320, 130),
      lambda t0: tag("LA VOLONTÉ", rt(s(197)), y=-440, size=54, color="#9be7a8"),
      lambda t0: sym("check", rt(s(197)) + 0.2, -170, -90, 100, attach="jo")],
     fx=[lambda t0: {"type": "punch", "at": rt(s(195)), "amt": 0.05}], setOpts=DISC(MINT), lift=0)
# Ils portent simplement plusieurs responsabilités avec un seul salaire.
shot(200, 209, "disc", JOM,
     [lambda t0: J(pose=[[0, "idle"], [rt(s(201)), "cheer"]], expr=[[0, "neutral"], [rt(s(203)), "desperate"]], tremble=[[rt(s(204)), rt(cut(209))]])],
     [lambda t0, k=k, i=i: fly(k, rt(s(201)) + i * 0.3, [(-1) ** i * 300, -1200], [(-1) ** i * 30, -330 - i * 95], 0.35, 110, wob=0.04)
      for i, k in enumerate(("house", "family", "school", "medkit", "gift"))] +
     [lambda t0: ic("coin", rt(s(206)), 260, -120, 110), lambda t0: tag("1 SEUL SALAIRE", rt(s(207)), y=300, size=50, color="#ffd23f")],
     fx=[lambda t0: {"type": "punch", "at": rt(s(206)), "amt": 0.05}], setOpts=DISC(PEACH), lift=0)

# Mais selon toi, vivre en France oblige-t-il parfois les Africains à sacrifier leur propre avenir financier pour aider leur famille ?
shot(209, 219, "burst", NEURO,
     [lambda t0: A("neuro", 0, 80, pose=[[0, "pointUp"], [rt(s(212)), "think"], [rt(s(216)), "point"]], expr=[[0, "smug"], [rt(s(212)), "confused"]], look=0.2, talk=[[0.1, 1.0]])],
     [lambda t0: tag("SELON TOI ?", rt(s(210)), y=-500, color="#ffd23f", size=60),
      lambda t0: {"type": "flagcard", "country": "fr", "x": 250, "y": -330, "in": rt(s(214)), "w": 140, "float": 8},
      lambda t0: ic("africa", rt(s(218)), -250, -280, 100)], setOpts=BURST, trans="whip")
shot(219, None, "disc", JOM,
     [lambda t0: J(pose=[[0, "think"], [rt(s(224)), "pointL"], [rt(s(227)), "point"]], expr=[[0, "worried"], [rt(s(227)), "sweet"]],
                   look=[[0, 0], [rt(s(222)), -0.6], [rt(s(226)), 0.6]])],
     [lambda t0: ic("piggy", rt(s(222)), -230, -330, 130), lambda t0: tag("TON AVENIR", rt(s(223)), x=-230, y=-200, size=40, color="#9be7a8"),
      lambda t0: ic("family", rt(s(226)), 230, -330, 130), lambda t0: tag("TA FAMILLE", rt(s(228)), x=230, y=-200, size=40, color="#ffc4dc"),
      lambda t0: sym("?", rt(s(228)) + 0.2, 0, -230, 120, attach="jo")], setOpts=DISC(SKY), lift=0)

KEY = [9, 11, 22, 36, 51, 65, 72, 78, 82, 85, 88, 89, 91, 93, 96, 102, 108, 112, 120, 126, 134, 140, 150, 157, 163, 166, 170, 180, 189, 197, 199, 204, 208, 220, 223, 228]

for i in range(1, len(SHOTS)):
    SHOTS[i - 1]["t1"] = SHOTS[i]["t0"]
SHOTS[-1]["t1"] = DUR
tl = {"duration": DUR, "cast": cast, "shots": SHOTS, "cutPop": 0.045,
      "captions": captions(V.w, DUR, keywords=KEY), "captionStyle": {"y": 0.635, "size": 68, "outline": 9, "hl": "#ffd23f"}}
json.dump(tl, open(os.path.join(HERE, "work", "timeline.json"), "w"), ensure_ascii=False, indent=0)
print(f"{len(SHOTS)} shots, {len(tl['captions'])} captions, {DUR}s; avg shot {DUR / len(SHOTS):.2f}s")
