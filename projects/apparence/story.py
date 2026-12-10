"""« Diaspora congolaise et nettoyage en France » (DA v2, drapeau RDC en fond) : storyboard 2D synced on the voice-over.
Run: python3 projects/apparence/story.py  -> projects/apparence/work/timeline.json"""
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
    return A("grace", x, y, **kw)


def num(n, t_in=0.08, who="grace", dy=-30, dx=-175):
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




def G(x=0, y=340, **kw):
    return A("grace", x, y, **kw)


def gs(kind, t_in, dx=160, dy=-80, size=110, **kw):
    return sym(kind, t_in, dx, dy, size, attach="grace", **kw)


def coins_to(t_in, p0, p1, n=3, size=80, gap=0.22):
    return [lambda t0, i=i: fly("coin", t_in + i * gap, p0, [p1[0] + (i - 1) * 50, p1[1] + (i % 2) * 30], 0.6, size, out=t_in + i * gap + 0.7) for i in range(n)]


FLASH = lambda t: {"type": "flash", "at": t}

# ---------------- INTRO : drapeau français accroché au mur ----------------
# Pourquoi certains Africains en France vivent mieux en apparence qu'en réalité ?
shot(0, 11, "living", push(view(40, -60, 1300), view(40, -70, 1150)),
     [lambda t0: G(0, 340, path=[[0, [420, 340]], [1.2, [40, 340]]], holdItems={"R": "phone"},
                   pose=[[0, "phoneLook"], [rt(s(4)), "holdUp"], [rt(s(9)), "shrug"]], expr=[[0, "happy"], [rt(s(4)), "joy"], [rt(s(9)), "awkward"]],
                   look=[[0, -0.4], [1.3, 0.3], [rt(s(9)), -0.3]])],
     [{"type": "wallflag", "country": "fr", "x": 40, "y": -500, "w": 440, "z": -900},
      lambda t0: ic("camera", rt(s(5)), -210, -120, 90),
      lambda t0: ic("post", rt(s(7)), 230, -150, 100),
      lambda t0: low("EN APPARENCE...", rt(s(7)), size=50, y=270, trot=-0.04),
      lambda t0: low("...EN RÉALITÉ ?", rt(s(10)), color="#ff8f8f", y=380, trot=0.04)],
     fx=[lambda t0: {"type": "punch", "at": rt(s(10)), "amt": 0.06}])

# Tu vois leurs photos sur les réseaux sociaux.
shot(11, 19, "disc", JOM,
     [lambda t0: G(pose=[[0, "phoneLook"], [rt(s(17)), "holdUp"]], holdItems={"R": "phone"}, expr=[[0, "neutral"], [rt(s(14)), "surprised"], [rt(s(17)), "happy"]],
                   look=[[0, 0], [rt(s(14)), -0.5], [rt(s(17)), 0.5]])],
     [lambda t0: fly("post", rt(s(14)), [-700, -600], [-200, -580], 0.45, 110),
      lambda t0: fly("post", rt(s(15)), [700, -600], [200, -580], 0.45, 110, C=None),
      lambda t0: ic("heart", rt(s(17)), 0, -700, 70),
      lambda t0: tag("RÉSEAUX SOCIAUX", rt(s(17)), y=330, size=46, color="#ffc4dc")],
     setOpts=DISC(ROSE), trans="whip", lift=300)
# Vêtements de marque, restaurants, sorties, voyages
shot(19, 26, "disc", JOM,
     [lambda t0: G(pose=[[0, "hips"], [rt(s(22)), "pointL"], [rt(s(23)), "point"], [rt(s(24)), "cheer"]], expr=[[0, "proud"], [rt(s(22)), "joy"]],
                   look=[[0, -0.5], [rt(s(22)), -0.6], [rt(s(23)), 0.6], [rt(s(24)), 0]], hop=[[rt(s(24)), rt(s(24)) + 0.5]])],
     [lambda t0: ic("bag", rt(s(19)), -200, -600, 110), lambda t0: tag("MARQUE", rt(s(20)), x=-200, y=-470, size=38, color="#ffc4dc"),
      lambda t0: ic("plate", rt(s(22)), 200, -600, 100), lambda t0: tag("RESTO", rt(s(22)), x=200, y=-470, size=38, color="#ffd23f"),
      lambda t0: ic("sparkle", rt(s(23)), -200, -330, 100), lambda t0: tag("SORTIES", rt(s(23)), x=-200, y=-200, size=38, color="#c7a6ff"),
      lambda t0: fly("plane", rt(s(24)), [700, -300], [200, -330], 0.4, 110), lambda t0: tag("VOYAGES", rt(s(24)), x=200, y=-200, size=38, color="#a8e6ff")],
     setOpts=DISC(PEACH), lift=300)
# et publications qui donnent l'impression d'une vie réussie.
shot(26, 33, "disc", JOC,
     [lambda t0: G(holdItems={"R": "phone"}, pose=[[0, "holdUp"], [rt(s(29)), "hips"], [rt(s(32)), "cheer"]], expr=[[0, "happy"], [rt(s(29)), "smug"], [rt(s(32)), "joy"]],
                   look=[[0, 0.4], [rt(s(29)), 0]], hop=[[rt(s(32)), rt(s(32)) + 0.5]])],
     [lambda t0: ic("post", rt(s(26)), 150, -470, 110), lambda t0: ic("post", rt(s(27)), -150, -470, 100),
      lambda t0: {"type": "rays", "attach": "grace", "dy": 0, "in": rt(s(31)), "z": -100, "s": 1.2},
      lambda t0: low("UNE VIE RÉUSSIE", rt(s(31)), size=50, y=260, color="#9be7a8")],
     fx=[lambda t0: {"type": "confetti", "from": rt(s(32)), "n": 40}], setOpts=DISC(MINT), lift=330)
# Pourtant, derrière ces images, la réalité peut être très différente.
shot(33, 43, "spot", push(view(0, 20, 1350), view(0, 0, 1050)),
     [lambda t0: G(holdItems=[[0, {"R": "phone"}], [rt(s(37)), None]], pose=[[0, "phoneLook"], [rt(s(37)), "idle"], [rt(s(41)), "face"]],
                   expr=[[0, "happy"], [rt(s(34)), "neutral"], [rt(s(37)), "sad"], [rt(s(41)), "worried"]], tremble=[[rt(s(42)), rt(s(42)) + 0.5]])],
     [lambda t0: ic("post", rt(s(34)), -200, -560, 120, out=rt(s(37)) + 0.05),
      lambda t0: ic("cracked", rt(s(37)) + 0.05, -200, -560, 120),
      lambda t0: tag("LA RÉALITÉ", rt(s(38)), y=-780, size=56, color="#ff8f8f"),
      lambda t0: ic("chartdown", rt(s(41)), 200, -560, 110)],
     fx=[lambda t0: {"type": "ring", "at": rt(s(37)), "x": -200, "y": -500}, lambda t0: {"type": "shake", "from": rt(s(42)), "to": rt(s(42)) + 0.3, "amt": 5},
         {"type": "vignette", "color": "rgba(20,20,60,0.3)"}], setOpts={"x": 0}, trans="whip", lift=300)

# Cette situation existe dans une partie de la diaspora africaine.
shot(43, 53, "disc", push(view(0, 0, 1500), view(0, 0, 1380)),
     [G(0, 345, pose=[[0, "idle"], [1.0, "hips"]], expr="neutral"),
      lambda t0: A("lea", -270, 330, path=[[0, [-800, 330]], [1.0, [-270, 330]]], pose=[[0, "idle"], [1.1, "wave"]], expr="happy", look=0.4),
      lambda t0: A("jo", 270, 330, path=[[0.2, [800, 330]], [1.2, [270, 330]]], pose=[[0, "idle"], [1.3, "cross"]], expr="neutral", look=-0.4)],
     [lambda t0: ic("africa", rt(s(51)), 0, -650, 120),
      lambda t0: tag("DIASPORA AFRICAINE", rt(s(51)), y=-800, color="#ffd23f", size=50)],
     fx=[lambda t0: {"type": "ring", "at": rt(s(51)), "x": 0, "y": -600}], setOpts=DISC(VAN), trans="whip", lift=170)
# Elles travaillent, paient leurs factures
shot(53, 59, "disc", JOM,
     [lambda t0: G(pose=[[0, "explain"], [rt(s(55)), "holdOut"]], holdItems=[[0, None], [rt(s(55)), {"R": "bills"}]], expr=[[0, "neutral"], [rt(s(55)), "tired"]],
                   look=[[0, -0.5], [rt(s(55)), 0.5]])],
     [lambda t0: ic("briefcase", rt(s(54)), -200, -600, 110), lambda t0: tag("TRAVAIL", rt(s(54)), x=-200, y=-470, size=38, color="#a8e6ff"),
      lambda t0: ic("bill", rt(s(56)), 200, -600, 100), lambda t0: ic("bill", rt(s(57)), 230, -560, 100),
      lambda t0: tag("FACTURES", rt(s(57)), x=200, y=-420, size=38, color="#ff8f8f")]
     + coins_to(rt(s(57)), [-60, -260], [220, -560]), setOpts=DISC(SKY), lift=300)
# et doivent parfois répondre aux attentes de plusieurs personnes, ici comme au pays.
shot(59, 71, "disc", WIDE,
     [lambda t0: G(-200, 340, pose=[[0, "think"], [rt(s(63)), "shrug"], [rt(s(67)), "pointL"], [rt(s(69)), "point"]],
                   expr=[[0, "neutral"], [rt(s(63)), "worried"], [rt(s(67)), "awkward"]], look=[[0, 0.5], [rt(s(67)), -0.5], [rt(s(69)), 0.6]]),
      lambda t0: A("maman_jo", 220, 340, path=[[rt(s(65)) - 0.3, [800, 340]], [rt(s(65)) + 0.6, [220, 340]]], pose=[[0, "idle"], [rt(s(66)), "holdOut"]], expr="sweet", look=-0.6)],
     [lambda t0: ic("family", rt(s(63)), 0, -650, 120), lambda t0: tag("DES ATTENTES", rt(s(63)), y=-800, size=48, color="#ffd23f"),
      lambda t0: {"type": "flagcard", "country": "fr", "x": -260, "y": -480, "in": rt(s(67)), "w": 150, "float": 8},
      lambda t0: ic("africa", rt(s(70)), 260, -480, 100),
      lambda t0: {"type": "sym", "kind": "?", "x": 0, "y": -420, "in": rt(s(66)), "size": 90, "float": 10}],
     setOpts=DISC(LAV), lift=250)

# Mais pourquoi certaines personnes donnent-elles l'impression de vivre dans le confort
shot(71, 82, "burst", NEURO,
     [lambda t0: A("neuro", 0, 80, pose=[[0, "shrug"], [rt(s(75)), "think"], [rt(s(81)), "pointUp"]], expr=[[0, "confused"], [rt(s(81)), "smug"]],
                   look=[[0, 0.3], [rt(s(75)), -0.3]], talk=[[0.1, 0.9]])],
     [{"type": "sym", "kind": "?", "x": -150, "y": -330, "in": 0.2, "size": 100, "float": 16},
      lambda t0: ic("sparkle", rt(s(81)), 150, -330, 90),
      lambda t0: tag("LE CONFORT ?", rt(s(81)), y=-500, color="#9be7a8", size=54)], setOpts=BURST, trans="whip")
# alors que leur situation financière est beaucoup plus compliquée ?
shot(82, 91, "disc", JOC,
     [lambda t0: G(holdItems=[[0, None], [rt(s(85)), {"R": "phone"}]], pose=[[0, "idle"], [rt(s(85)), "phoneLook"], [rt(s(89)), "face"]],
                   expr=[[0, "neutral"], [rt(s(85)), "worried"], [rt(s(89)), "shock"]], tremble=[[rt(s(90)), rt(s(90)) + 0.6]])],
     [lambda t0: ic("wallet", rt(s(85)), -150, -470, 100), lambda t0: ic("chartdown", rt(s(88)), 150, -470, 110),
      lambda t0: gs("drop", rt(s(90)), 120, -170, 70),
      lambda t0: low("COMPLIQUÉE", rt(s(90)), size=50, y=260, color="#ff8f8f")],
     fx=[lambda t0: {"type": "shake", "from": rt(s(90)), "to": rt(s(90)) + 0.3, "amt": 5}], setOpts=DISC(PEACH), lift=330)

# ---------------- RAISON 1 : la pression de l'apparence ----------------
shot(91, 97, "disc", JOM, [lambda t0: G(pose=[[0, "pointUp"], [rt(s(94)), "explain"]], expr=[[0, "neutral"], [rt(s(94)), "worried"]])],
     [num(1), lambda t0: tag("LA PRESSION DE L'APPARENCE", rt(s(93)), y=-720, size=42), lambda t0: ic("weight", rt(s(94)), 200, -560, 110)],
     fx=[{"type": "ring", "at": 0.12, "x": -175, "y": -420}, speed()], setOpts=DISC(ROSE), trans="whip", lift=300)
# Dans un environnement où les réseaux sociaux montrent surtout les bons moments,
shot(97, 109, "disc", JOM,
     [lambda t0: G(holdItems={"R": "phone"}, pose=[[0, "phoneLook"], [rt(s(104)), "holdUp"], [rt(s(107)), "hips"]], expr=[[0, "neutral"], [rt(s(104)), "happy"], [rt(s(107)), "joy"]],
                   look=[[0, 0], [rt(s(104)), 0.5], [rt(s(107)), -0.5]])],
     [lambda t0: fly("post", rt(s(102)), [-700, -600], [-200, -600], 0.4, 110),
      lambda t0: fly("post", rt(s(104)), [700, -600], [200, -600], 0.4, 110),
      lambda t0: ic("heart", rt(s(105)), -200, -330, 70), lambda t0: ic("heart", rt(s(106)), 200, -330, 70),
      lambda t0: tag("LES BONS MOMENTS", rt(s(107)), y=330, size=46, color="#9be7a8")],
     setOpts=DISC(SKY), lift=300)
# certains ressentent le besoin de présenter une image de réussite.
shot(109, 119, "disc", JOC,
     [lambda t0: G(pose=[[0, "think"], [rt(s(114)), "hips"], [rt(s(118)), "cheer"]], expr=[[0, "worried"], [rt(s(114)), "proud"], [rt(s(118)), "smug"]],
                   look=[[0, 0.3], [rt(s(114)), -0.3]], hop=[[rt(s(118)), rt(s(118)) + 0.5]])],
     [lambda t0: {"type": "thought", "text": "Il faut briller...", "attach": "grace", "dx": 150, "dy": -190, "in": rt(s(111)), "size": 36, "w": 320, "h": 170, "z": 9e5},
      lambda t0: ic("stairs", rt(s(117)), -150, -470, 110),
      lambda t0: low("IMAGE DE RÉUSSITE", rt(s(117)), size=46, y=260, color="#ffd23f")],
     fx=[lambda t0: {"type": "punch", "at": rt(s(118)), "amt": 0.05}], setOpts=DISC(VAN), lift=330)
# Les vêtements, les sorties et les photos deviennent une façon de montrer
shot(119, 131, "disc", JOM,
     [lambda t0: G(pose=[[0, "pointL"], [rt(s(122)), "point"], [rt(s(125)), "holdUp"], [rt(s(129)), "hips"]], holdItems=[[0, None], [rt(s(125)), {"R": "phone"}]],
                   expr=[[0, "happy"], [rt(s(125)), "joy"], [rt(s(129)), "proud"]], look=[[0, -0.6], [rt(s(122)), 0.6], [rt(s(125)), 0]])],
     [lambda t0: ic("shirt", rt(s(120)), -200, -600, 110), lambda t0: ic("plate", rt(s(122)), 200, -600, 100),
      lambda t0: ic("camera", rt(s(125)), -200, -330, 100), lambda t0: ic("post", rt(s(126)), 200, -330, 100),
      lambda t0: tag("MONTRER", rt(s(130)), y=-760, size=52, color="#ffc4dc")],
     setOpts=DISC(PEACH), lift=300)
# que leur départ en France a porté ses fruits.
shot(131, 140, "disc", JOM,
     [lambda t0: G(pose=[[0, "explain"], [rt(s(133)), "pointL"], [rt(s(137)), "cheer"]], expr=[[0, "neutral"], [rt(s(133)), "happy"], [rt(s(137)), "joy"]],
                   look=[[0, 0], [rt(s(133)), -0.6]], hop=[[rt(s(138)), rt(s(138)) + 0.5]])],
     [lambda t0: fly("plane", rt(s(133)), [700, -650], [-150, -620], 0.8, 110),
      lambda t0: {"type": "flagcard", "country": "fr", "x": -200, "y": -420, "in": rt(s(135)), "w": 150, "float": 8},
      lambda t0: gs("check", rt(s(138)), 160, -90, 110),
      lambda t0: tag("ÇA A MARCHÉ !", rt(s(138)), y=330, size=48, color="#9be7a8")],
     fx=[lambda t0: {"type": "confetti", "from": rt(s(138)), "n": 30}], setOpts=DISC(MINT), lift=300)

# ---------------- RAISON 2 : les obligations familiales ----------------
shot(140, 145, "disc", JOM, [lambda t0: G(pose=[[0, "pointUp"], [rt(s(143)), "think"]], expr=[[0, "neutral"], [rt(s(143)), "sweet"]])],
     [num(2), lambda t0: tag("LES OBLIGATIONS FAMILIALES", rt(s(142)), y=-720, size=42), lambda t0: ic("family", rt(s(144)), 200, -560, 110)],
     fx=[{"type": "ring", "at": 0.12, "x": -175, "y": -420}, speed()], setOpts=DISC(LAV), trans="whip", lift=300)
# Entre les dépenses personnelles, les factures et l'aide envoyée aux proches restés au pays,
shot(145, 159, "disc", WIDE,
     [lambda t0: G(-200, 340, pose=[[0, "explain"], [rt(s(150)), "holdOut"], [rt(s(152)), "point"]], holdItems=[[0, None], [rt(s(150)), {"R": "bills"}]],
                   expr=[[0, "neutral"], [rt(s(150)), "tired"], [rt(s(152)), "sweet"]], look=[[0, -0.3], [rt(s(152)), 0.6]]),
      lambda t0: A("maman_jo", 230, 340, path=[[rt(s(153)) - 0.5, [800, 340]], [rt(s(153)) + 0.4, [230, 340]]], pose=[[0, "idle"], [rt(s(156)), "waveBoth"]],
                   expr=[[0, "sweet"], [rt(s(156)), "joy"]], look=-0.6)],
     [lambda t0: ic("cart", rt(s(147)), -200, -650, 100), lambda t0: ic("bill", rt(s(150)), 0, -650, 100),
      lambda t0: fly("send", rt(s(152)), [-150, -400], [230, -480], 0.6, 100),
      lambda t0: ic("africa", rt(s(157)), 230, -700, 100),
      lambda t0: tag("L'AIDE AU PAYS", rt(s(156)), y=-850, size=46, color="#9be7a8")]
     + coins_to(rt(s(153)), [-150, -300], [230, -380]), setOpts=DISC(PEACH), lift=250)
# une partie du salaire est déjà engagée avant même la fin du mois.
shot(159, 172, "disc", JOM,
     [lambda t0: G(holdItems=[[0, {"R": "bills"}], [rt(s(165)), None]], pose=[[0, "holdOut"], [rt(s(165)), "shrug"], [rt(s(169)), "face"]],
                   expr=[[0, "neutral"], [rt(s(165)), "awkward"], [rt(s(169)), "worried"]], look=[[0, 0.5], [rt(s(169)), -0.5]], tremble=[[rt(s(171)), rt(s(171)) + 0.5]])],
     [lambda t0: ic("wallet", rt(s(160)), 200, -330, 100),
      lambda t0: tag("SALAIRE DÉJÀ ENGAGÉ", rt(s(164)), y=-780, size=46, color="#ff8f8f"),
      lambda t0: ic("calendar", rt(s(169)), -200, -600, 110)]
     + coins_to(rt(s(163)), [200, -380], [700, -700], 4, 70),
     fx=[lambda t0: {"type": "punch", "at": rt(s(171)), "amt": 0.05}], setOpts=DISC(SKY), lift=300)

# ---------------- RAISON 3 : crédits et paiements différés ----------------
shot(172, 180, "disc", JOM, [lambda t0: G(pose=[[0, "pointUp"], [rt(s(175)), "explain"]], expr=[[0, "neutral"], [rt(s(177)), "awkward"]])],
     [num(3), lambda t0: tag("CRÉDITS ET PAIEMENTS DIFFÉRÉS", rt(s(174)), y=-720, size=40), lambda t0: ic("card", rt(s(175)), 200, -560, 110)],
     fx=[{"type": "ring", "at": 0.12, "x": -175, "y": -420}, speed()], setOpts=DISC(VAN), trans="whip", lift=300)
# Certains achats sont financés en plusieurs fois.
shot(180, 187, "disc", JOC,
     [lambda t0: G(pose=[[0, "holdUp"], [rt(s(183)), "explain"], [rt(s(185)), "hips"]], holdItems=[[0, {"R": "phone"}], [rt(s(183)), None]],
                   expr=[[0, "joy"], [rt(s(183)), "smug"]], look=[[0, 0.4], [rt(s(185)), -0.4]])],
     [lambda t0: ic("bag", rt(s(181)), 150, -470, 110), lambda t0: ic("card", rt(s(183)), -150, -470, 100),
      lambda t0: low("PAYER EN 4 FOIS", rt(s(185)), size=48, y=260, color="#a8e6ff")],
     fx=[lambda t0: {"type": "punch", "at": rt(s(185)), "amt": 0.04}], setOpts=DISC(ROSE), lift=330)
# Cela peut donner accès à des biens coûteux, mais aussi réduire l'argent disponible chaque mois.
shot(187, 202, "disc", JOM,
     [lambda t0: G(pose=[[0, "hips"], [rt(s(193)), "cheer"], [rt(s(195)), "think"], [rt(s(199)), "face"]],
                   expr=[[0, "proud"], [rt(s(193)), "joy"], [rt(s(195)), "worried"], [rt(s(199)), "shock"]],
                   look=[[0, 0.5], [rt(s(195)), -0.5]], hop=[[rt(s(193)), rt(s(193)) + 0.5]], tremble=[[rt(s(200)), rt(s(200)) + 0.6]])],
     [lambda t0: ic("bag", rt(s(192)), 200, -620, 110), lambda t0: ic("shirt", rt(s(193)), 200, -360, 90),
      lambda t0: tag("BIENS COÛTEUX", rt(s(193)), y=-780, size=48, color="#ffd23f"),
      lambda t0: ic("wallet", rt(s(197)), -200, -500, 110), lambda t0: ic("chartdown", rt(s(199)), -200, -280, 90),
      lambda t0: tag("MOINS D'ARGENT", rt(s(199)), y=330, size=46, color="#ff8f8f")]
     + coins_to(rt(s(197)) + 0.2, [-200, -500], [-700, -900], 4, 70),
     setOpts=DISC(MINT), lift=300)

# ---------------- CE QU'ON NE PUBLIE JAMAIS ----------------
shot(202, 213, "spot", push(view(0, 20, 1350), view(0, 0, 1050)),
     [lambda t0: G(holdItems={"R": "phone"}, pose=[[0, "phoneLook"], [rt(s(208)), "idle"], [rt(s(211)), "cross"]], expr=[[0, "neutral"], [rt(s(208)), "sad"], [rt(s(211)), "teary"]],
                   look=[[0, 0], [rt(s(208)), -0.4]])],
     [lambda t0: ic("post", rt(s(207)), 0, -580, 120), lambda t0: {"type": "sym", "kind": "cross", "x": 0, "y": -640, "in": rt(s(211)), "size": 120},
      lambda t0: ic("lock", rt(s(212)), 210, -420, 90),
      lambda t0: tag("JAMAIS PUBLIÉ", rt(s(211)), y=-800, size=54, color="#ff8f8f")],
     fx=[lambda t0: {"type": "ring", "at": rt(s(211)), "x": 0, "y": -560}, {"type": "vignette", "color": "rgba(20,20,60,0.35)"}],
     setOpts={"x": 0}, trans="whip", lift=300)
# les imprévus, les dettes, les fins de mois compliquées
shot(213, 222, "disc", JOM,
     [lambda t0: G(pose=[[0, "face"], [rt(s(216)), "shrug"], [rt(s(220)), "face"]], expr=[[0, "shock"], [rt(s(216)), "worried"], [rt(s(220)), "desperate"]],
                   look=[[0, -0.6], [rt(s(216)), 0.6], [rt(s(219)), 0]], tremble=[[rt(s(220)), rt(s(220)) + 0.7]])],
     [lambda t0: ic("warning", rt(s(214)), -200, -600, 110), lambda t0: tag("IMPRÉVUS", rt(s(214)), x=-200, y=-470, size=38, color="#ffd23f"),
      lambda t0: ic("bill", rt(s(216)), 200, -600, 100), lambda t0: tag("DETTES", rt(s(216)), x=200, y=-470, size=38, color="#ff8f8f"),
      lambda t0: ic("calendar", rt(s(218)), 0, -330, 100), lambda t0: tag("FINS DE MOIS", rt(s(219)), y=330, size=46, color="#a8e6ff")],
     fx=[lambda t0: {"type": "shake", "from": rt(s(221)), "to": rt(s(221)) + 0.3, "amt": 5}], setOpts=DISC(LAV), lift=300)
# ou la peur d'avouer qu'on traverse une période difficile.
shot(222, 231, "disc", JOC,
     [lambda t0: G(pose=[[0, "cross"], [rt(s(225)), "face"], [rt(s(229)), "idle"]], expr=[[0, "worried"], [rt(s(224)), "teary"], [rt(s(229)), "sad"]],
                   look=[[0, -0.3], [rt(s(229)), 0.3]], tremble=[[rt(s(224)), rt(s(224)) + 0.6]])],
     [lambda t0: {"type": "thought", "text": "Personne ne doit savoir...", "attach": "grace", "dx": 150, "dy": -190, "in": rt(s(225)), "size": 32, "w": 340, "h": 170, "z": 9e5},
      lambda t0: ic("lock", rt(s(226)), -150, -470, 100),
      lambda t0: gs("drop", rt(s(224)), 110, -160, 70),
      lambda t0: low("LA PEUR D'AVOUER", rt(s(224)), size=48, y=260, color="#ff8f8f")],
     fx=[{"type": "vignette", "color": "rgba(20,20,60,0.3)"}], setOpts=DISC(SKY), lift=330)
# Une belle photo ne raconte jamais toute une vie.
shot(231, 240, "disc", JOM,
     [lambda t0: G(holdItems={"R": "phone"}, pose=[[0, "holdUp"], [rt(s(234)), "phoneLook"], [rt(s(237)), "hips"]],
                   expr=[[0, "happy"], [rt(s(234)), "neutral"], [rt(s(237)), "sweet"]], look=[[0, 0.4], [rt(s(237)), 0]])],
     [lambda t0: ic("post", rt(s(232)), 0, -620, 130, out=rt(s(236))),
      lambda t0: ic("cracked", rt(s(236)), 0, -620, 130),
      lambda t0: tag("UNE PHOTO ≠ UNE VIE", rt(s(237)), y=330, size=50, color="#ffd23f")],
     fx=[{"type": "memory"}, lambda t0: {"type": "ring", "at": rt(s(236)), "x": 0, "y": -560}, lambda t0: {"type": "punch", "at": rt(s(239)), "amt": 0.05}],
     setOpts=DISC(PEACH), lift=300)

# ---------------- QUESTION FINALE ----------------
shot(240, 251, "burst", NEURO,
     [lambda t0: A("neuro", 0, 80, pose=[[0, "pointUp"], [rt(s(242)), "think"], [rt(s(246)), "point"]], expr=[[0, "smug"], [rt(s(242)), "confused"]], look=0.2, talk=[[0.1, 1.0]])],
     [lambda t0: tag("ALORS ?", rt(s(240)), y=-500, color="#ffd23f", size=60),
      lambda t0: ic("post", rt(s(244)), -150, -330, 90),
      lambda t0: {"type": "sym", "kind": "cross", "x": -150, "y": -360, "in": rt(s(246)), "size": 80}], setOpts=BURST, trans="whip")
shot(251, None, "disc", JOM,
     [lambda t0: G(pose=[[0, "think"], [rt(s(255)), "hips"], [rt(s(259)), "cross"]], expr=[[0, "neutral"], [rt(s(255)), "proud"], [rt(s(259)), "smug"]],
                   look=[[0, 0.4], [rt(s(257)), -0.4]], hop=[[rt(s(255)), rt(s(255)) + 0.5]])],
     [lambda t0: ic("lock", rt(s(257)), -200, -600, 120),
      lambda t0: gs("?", rt(s(260)), 160, -90, 120),
      lambda t0: tag("LE DROIT AU PRIVÉ ?", rt(s(255)), y=-780, color="#c7a6ff", size=50)],
     fx=[lambda t0: {"type": "ring", "at": rt(s(257)), "x": -200, "y": -540}], setOpts=DISC(ROSE), lift=300)

KEY = [8, 10, 18, 21, 22, 23, 24, 26, 32, 38, 42, 52, 57, 66, 81, 90, 94, 96, 103, 108, 118, 120, 122, 125, 139, 144, 147, 150, 153, 162, 171, 175, 179, 186, 194, 198, 208, 212, 214, 216, 221, 224, 233, 239, 246, 257, 260]

for i in range(1, len(SHOTS)):
    SHOTS[i - 1]["t1"] = SHOTS[i]["t0"]
SHOTS[-1]["t1"] = DUR
tl = {"duration": DUR, "cast": cast, "shots": SHOTS, "cutPop": 0.045,
      "captions": captions(V.w, DUR, keywords=KEY), "captionStyle": {"y": 0.635, "size": 68, "outline": 9, "hl": "#ffd23f"}}
json.dump(tl, open(os.path.join(HERE, "work", "timeline.json"), "w"), ensure_ascii=False, indent=0)
print(f"{len(SHOTS)} shots, {len(tl['captions'])} captions, {DUR}s; avg shot {DUR / len(SHOTS):.2f}s")
