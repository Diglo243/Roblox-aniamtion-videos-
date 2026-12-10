"""« Diaspora congolaise et nettoyage en France » (DA v2, drapeau RDC en fond) : storyboard 2D synced on the voice-over.
Run: python3 projects/diaspora2/story.py  -> projects/diaspora2/work/timeline.json"""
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


# ---------------- INTRO (drapeau de la RDC accroché au mur, derrière Jonathan) ----------------
# Pourquoi beaucoup de Congolais de la diaspora travaillent dans le nettoyage en France ?
shot(0, 13, "living", push(view(40, -60, 1300), view(40, -70, 1150)),
     [lambda t0: J(0, 340, path=[[0, [420, 340]], [1.3, [40, 340]]], app=UNI, holdItems={"R": "mop"},
                   pose=[[0, "hold"], [rt(s(7)), "think"], [rt(s(10)), "holdUp"]], expr=[[0, "happy"], [rt(s(7)), "confused"], [rt(s(10)), "awkward"]],
                   look=[[0, -0.4], [1.4, 0.0], [rt(s(7)), 0.3]])],
     [{"type": "wallflag", "country": "cd", "x": 40, "y": -600, "w": 500, "z": -900},
      {"type": "bucket", "x": 330, "y": 360, "z": 900},
      lambda t0: sym("?", rt(s(7)), 160, -80, 110, attach="jo"),
      lambda t0: low("DIASPORA CONGOLAISE", rt(s(3)), size=48, y=270, trot=-0.04),
      lambda t0: low("LE NETTOYAGE ?", rt(s(10)), color="#a8e6ff", y=380, trot=0.04)],
     fx=[lambda t0: {"type": "punch", "at": rt(s(10)), "amt": 0.06}])

# Tu arrives en France avec des rêves plein la tête.
shot(13, 23, "disc", WIDE,
     [lambda t0: J(0, 340, path=[[0, [-560, 340]], [1.5, [-80, 340]]], pose=[[0, "idle"], [1.6, "waveBoth"], [rt(s(20)), "think"]],
                   expr=[[0, "joy"], [rt(s(20)), "sweet"]], hop=[[1.6, 2.1]])],
     [lambda t0: fly("plane", 0.05, [-700, -800], [700, -930], 1.6, 170),
      lambda t0: {"type": "suitcase", "path": [[0, [-430, 340]], [1.5, [50, 340]]], "z": 500},
      lambda t0: {"type": "flagcard", "country": "fr", "x": 250, "y": -620, "in": rt(s(15)), "w": 230, "float": 10},
      lambda t0: tag("BIENVENUE EN FRANCE", rt(s(16)), y=-760, color="#ffd23f", size=50),
      lambda t0: {"type": "thought", "text": "Des rêves !", "attach": "jo", "dx": 150, "dy": -180, "in": rt(s(19)), "size": 40, "w": 300, "h": 170, "z": 9e5},
      lambda t0: sym("sparkle", rt(s(21)), -150, -150, 70, attach="jo")], setOpts=DISC(SKY), trans="whip", lift=250)

# Tu imagines un bon salaire, un bureau, une belle carrière
shot(23, 33, "disc", JOM,
     [lambda t0: J(pose=[[0, "think"], [rt(s(27)), "pointL"], [rt(s(29)), "point"], [rt(s(32)), "cheer"]],
                   expr=[[0, "sweet"], [rt(s(27)), "happy"], [rt(s(32)), "joy"]], look=[[0, 0], [rt(s(27)), -0.6], [rt(s(29)), 0.6], [rt(s(32)), 0]],
                   hop=[[rt(s(32)), rt(s(32)) + 0.5]])],
     [lambda t0: ic("coin", rt(s(26)), -200, -640, 150), lambda t0: tag("SALAIRE", rt(s(27)), x=-200, y=-500, size=38, color="#9be7a8"),
      lambda t0: ic("tower", rt(s(28)), 200, -600, 150), lambda t0: tag("BUREAU", rt(s(29)), x=200, y=-480, size=38, color="#a8e6ff"),
      lambda t0: ic("stairs", rt(s(31)), 0, -680, 150), lambda t0: tag("CARRIÈRE", rt(s(32)), x=0, y=-590, size=38, color="#ffd23f")],
     setOpts=DISC(VAN), lift=300)

# et une vie complètement différente
shot(33, 41, "office", push(view(-60, 20, 1300), view(0, 20, 1180)),
     [lambda t0: J(0, 340, path=[[0, [-420, 340]], [1.2, [-80, 340]]], app=SUIT, holdItems={"L": "phone"}, pose=[[0, "idle"], [1.3, "phone"], [rt(s(36)) + 0.2, "hips"]],
                   expr=[[0, "happy"], [rt(s(36)) + 0.2, "proud"]], look=0.3)],
     [{"type": "desk", "x": 260, "y": 420, "w": 380, "z": 9e4},
      lambda t0: {"type": "rays", "attach": "jo", "dy": 0, "in": rt(s(36)), "z": -100, "s": 1.2},
      lambda t0: ic("briefcase", rt(s(36)) + 0.2, 300, -560, 130),
      lambda t0: sym("sparkle", rt(s(37)), 160, -120, 80, attach="jo"),
      lambda t0: tag("LA VIE IDÉALE", rt(s(36)), y=-780, color="#ffd23f", size=60)], fx=[MEM], lift=300)

# de celle que tu as quittée au Congo.
shot(41, 46, "disc", JOM,
     [lambda t0: J(pose=[[0, "cross"], [rt(s(44)), "wave"]], expr=[[0, "neutral"], [rt(s(44)), "sweet"]], look=[[0, 0.2], [rt(s(43)), -0.7]])],
     [lambda t0: ic("family", rt(s(43)), -200, -620, 150),
      lambda t0: {"type": "flagcard", "country": "cd", "x": -270, "y": -430, "in": rt(s(45)), "w": 170, "float": 8},
      lambda t0: fly("plane", rt(s(42)), [300, -900], [-700, -760], 1.4, 120, flip=True)], setOpts=DISC(PEACH), lift=300)

# ---------------- LA RÉALITÉ ----------------
# Mais quelques mois après ton arrivée, tu peux te retrouver à nettoyer
shot(46, 57, "office", push(view(0, 20, 1300), view(0, 20, 1180)),
     [lambda t0: J(0, 340, holdItems={"R": "mop"}, app=UNI, pose="hold", expr=[[0, "neutral"], [rt(s(55)), "tired"]],
                   path=[[0, [-200, 340]], [1.6, [60, 340]], [3.0, [-120, 340]], [rt(cut(57)), [80, 340]]], look=[[0, 0.3], [1.6, -0.3], [3.0, 0.3]])],
     [{"type": "bucket", "x": 300, "y": 360, "z": 900},
      lambda t0: {"type": "text", "text": "QUELQUES MOIS PLUS TARD...", "x": 0, "y": -700, "in": rt(s(47)), "out": rt(s(52)), "size": 58, "color": "#ffd23f"},
      lambda t0: {"type": "sym", "kind": "sparkle", "x": -150, "y": 330, "in": rt(s(56)), "size": 60},
      lambda t0: tag("NETTOYAGE", rt(s(57)) - 0.7, y=-700, color="#a8e6ff", size=56)],
     setOpts=NIGHTOFF, trans="whip", lift=300)
# des bureaux, des immeubles ou des centres commerciaux.
shot(57, 66, "disc", JOM,
     [lambda t0: J(holdItems={"R": "mop"}, app=UNI, pose=[[0, "hold"], [rt(s(64)), "shrug"]], expr=[[0, "neutral"], [rt(s(64)), "tired"]],
                   look=[[0, 0], [rt(s(59)), -0.6], [rt(s(61)), 0.6], [rt(s(64)), 0]], tremble=[[rt(s(65)), rt(s(65)) + 0.5]])],
     [lambda t0: ic("tower", rt(s(59)), -200, -620, 140), lambda t0: tag("BUREAUX", rt(s(59)), x=-200, y=-490, size=40, color="#a8e6ff"),
      lambda t0: ic("building", rt(s(61)), 200, -620, 140), lambda t0: tag("IMMEUBLES", rt(s(61)), x=200, y=-490, size=40, color="#c7a6ff"),
      lambda t0: ic("mall", rt(s(64)), 0, -760, 150), lambda t0: tag("CENTRES COMMERCIAUX", rt(s(64)), x=0, y=-640, size=40, color="#ffd23f"),
      {"type": "bucket", "x": 250, "y": 360, "z": 900}],
     fx=[lambda t0: {"type": "punch", "at": rt(s(64)), "amt": 0.05}], setOpts=DISC(LAV), lift=300)
# Et cette réalité concerne de nombreux Congolais installés en France.
shot(66, 76, "disc", push(view(0, 0, 1500), view(0, 0, 1380)),
     [J(0, 345, pose=[[0, "cross"], [0.9, "hips"]], expr="neutral", app=UNI),
      lambda t0: A("grace", -260, 330, path=[[0, [-800, 330]], [1.0, [-260, 330]]], pose=[[0, "idle"], [1.1, "wave"]], app=UNI, expr="happy", look=0.4),
      lambda t0: A("prof", 260, 330, path=[[0.2, [800, 330]], [1.2, [260, 330]]], pose=[[0, "idle"], [1.3, "cross"]], app=dict(UNI, glasses=False), expr="neutral", look=-0.4),
      lambda t0: A("sami", -470, 345, path=[[0.5, [-900, 345]], [1.6, [-470, 345]]], holdItems={"R": "mop"}, pose="hold", app=dict(UNI, age="adult"), expr="deadpan", look=0.4),
      lambda t0: A("maman_jo", 470, 345, path=[[0.7, [900, 345]], [1.8, [470, 345]]], pose=[[0, "idle"], [1.9, "hips"]], app=UNI, expr="tired", look=-0.4)],
     [lambda t0: tag("UNE RÉALITÉ", rt(s(68)), y=-780, color="#a8e6ff", size=56),
      lambda t0: tag("DE NOMBREUX CONGOLAIS", rt(s(71)), y=-660, color="#ffd23f", size=50),
      lambda t0: {"type": "flagcard", "country": "fr", "x": 0, "y": -900, "in": rt(s(75)), "w": 150, "float": 8}],
     fx=[lambda t0: {"type": "ring", "at": rt(s(71)), "x": 0, "y": -500}], setOpts=DISC(MINT), lift=170)

# Mais pourquoi le secteur du nettoyage attire-t-il autant de personnes dans la diaspora congolaise ?
shot(76, 90, "burst", NEURO,
     [lambda t0: A("neuro", 0, 80, pose=[[0, "shrug"], [rt(s(82)), "think"], [rt(s(88)), "pointUp"]], expr=[[0, "confused"], [rt(s(88)), "smug"]],
                   look=[[0, 0.3], [rt(s(82)), -0.3]], talk=[[0.1, 0.9]])],
     [{"type": "sym", "kind": "?", "x": -260, "y": -330, "in": 0.2, "size": 120, "float": 16},
      lambda t0: {"type": "sym", "kind": "?", "x": 270, "y": -250, "in": rt(s(81)), "size": 90, "float": 16},
      lambda t0: ic("building", rt(s(83)), 200, -470, 110),
      lambda t0: tag("POURQUOI CE SECTEUR ?", rt(s(79)), y=-500, color="#ffd23f", size=50)], setOpts=BURST, trans="whip")

# ---------------- RAISON 1 ----------------
shot(90, 95, "disc", JOM, [lambda t0: J(pose=[[0, "pointUp"], [rt(s(93)), "explain"]], expr="happy", app=UNI)],
     [num(1), lambda t0: tag("L'ACCÈS À L'EMPLOI", rt(s(92)), y=-720, size=54), lambda t0: ic("cv", rt(s(93)), 200, -560, 130)],
     fx=[{"type": "ring", "at": 0.12, "x": -175, "y": -420}, speed()], setOpts=DISC(VAN), trans="whip", lift=300)
# Certaines entreprises recrutent sans exiger de longues expériences ou des diplômes français.
shot(95, 107, "office", DUOA,
     [lambda t0: A("maman", -190, 340, pose=[[0, "hold"], [rt(s(97)), "pointUp"], [rt(s(102)), "hold"]], holdItems={"L": "clipboard"}, expr="happy", look=0.6, talk=[[rt(s(97)), rt(e(98))]]),
      lambda t0: J(190, 340, path=[[0, [600, 340]], [1.0, [190, 340]]], app=UNI, pose=[[0, "idle"], [rt(s(102)), "shrug"], [rt(s(106)) + 0.3, "cheer"]],
                   expr=[[0, "neutral"], [rt(s(102)), "worried"], [rt(s(106)) + 0.3, "joy"]], look=-0.6, hop=[[rt(s(106)) + 0.3, rt(s(106)) + 0.8]])],
     [lambda t0: bub("On recrute !", rt(s(97)), "maman", 40, -170, 40),
      lambda t0: tag("EXPÉRIENCE", rt(s(101)), x=-150, y=-740, color="#ffc4dc", size=46, xAt=0.45),
      lambda t0: tag("DIPLÔME FRANÇAIS", rt(s(105)), x=110, y=-620, color="#a8e6ff", size=46, xAt=0.45),
      lambda t0: sym("check", rt(s(106)) + 0.4, 150, -90, 100, attach="jo")], lift=330)
# Pour un nouvel arrivant, c'est parfois l'une des premières possibilités de gagner de l'argent rapidement.
shot(107, 122, "disc", WIDE,
     [lambda t0: J(0, 340, app=UNI, path=[[0, [-560, 340]], [1.3, [-300, 340]], [rt(s(115)) + 0.5, [-300, 340]], [rt(s(118)), [-20, 340]]],
                   pose=[[0, "idle"], [1.4, "think"], [rt(s(115)), "cheer"], [rt(s(116)), "idle"], [rt(s(119)), "cheer"]],
                   expr=[[0, "neutral"], [rt(s(115)), "joy"]], hop=[[rt(s(121)), rt(s(121)) + 0.5]])],
     [lambda t0: {"type": "suitcase", "path": [[0, [-660, 340]], [1.3, [-400, 340]]], "z": 500},
      lambda t0: {"type": "door", "x": 230, "y": 340, "z": -50, "openAt": rt(s(115)), "color": "#7b3fe4"},
      lambda t0: tag("NOUVEL ARRIVANT", rt(s(109)), y=-860, color="#a8e6ff", size=50, out=rt(s(115)) - 0.1),
      lambda t0: tag("1ʳᵉ POSSIBILITÉ", rt(s(115)), y=-860, color="#ffd23f", size=52),
      lambda t0: tag("DE L'ARGENT, VITE", rt(s(120)), y=-740, color="#9be7a8", size=50)]
     + [lambda t0, i=i, x=x: fly("coin", rt(s(118)) + i * 0.15, [x, -1100], [x * 0.6, -420], 0.5, 80) for i, x in enumerate((-160, -20, 120, 260))],
     fx=[lambda t0: {"type": "ring", "at": rt(s(115)) + 0.1, "x": 230, "y": -300}, lambda t0: speed(rt(s(121)), 0.6)], setOpts=DISC(MINT), lift=250)

# ---------------- RAISON 2 ----------------
shot(122, 126, "disc", JOM, [lambda t0: J(pose=[[0, "pointUp"], [rt(s(125)), "holdUp"]], holdItems={"R": "diploma"}, expr="neutral")],
     [num(2), lambda t0: tag("LES DIPLÔMES", rt(s(124)), y=-720, size=56), lambda t0: ic("cap", rt(s(125)), 200, -580, 130)],
     fx=[{"type": "ring", "at": 0.12, "x": -175, "y": -420}, speed()], setOpts=DISC(SKY), trans="whip", lift=300)
# Des Congolais arrivent avec des formations universitaires,
shot(126, 133, "disc", JOC, [lambda t0: J(pose=[[0, "idle"], [rt(s(128)), "holdUp"]], holdItems={"R": "diploma"}, expr=[[0, "happy"], [rt(s(128)), "proud"]], app=SUIT, hop=[[rt(s(132)), rt(s(132)) + 0.5]])],
     [lambda t0: fly("cap", rt(s(130)), [-500, -900], [0, -560], 0.6, 130),
      lambda t0: sym("sparkle", rt(s(132)), 160, -120, 90, attach="jo"),
      lambda t0: low("FORMATIONS UNIVERSITAIRES", rt(s(131)), size=44, y=260)],
     fx=[lambda t0: {"type": "confetti", "from": rt(s(132)), "n": 50}], setOpts=DISC(VAN), lift=330)
# mais découvrent que leurs qualifications ne sont pas toujours immédiatement reconnues.
shot(133, 144, "office", DUOA,
     [lambda t0: A("maman", -190, 340, pose=[[0, "hold"], [rt(s(141)), "cross"]], holdItems={"L": "clipboard"}, expr=[[0, "neutral"], [rt(s(141)), "annoyed"]],
                   look=[[0, 0.6], [rt(s(141)), 0.2], [rt(s(141)) + 0.25, 0.8], [rt(s(141)) + 0.5, 0.2], [rt(s(141)) + 0.75, 0.6]]),
      lambda t0: J(190, 340, pose=[[0, "holdOut"], [rt(s(143)), "idle"]], holdItems={"R": "diploma"}, app=SUIT, expr=[[0, "happy"], [rt(s(143)), "sad"]], look=-0.6)],
     [lambda t0: tag("QUALIFICATIONS", rt(s(137)), y=-720, color="#ffd23f", size=50, xAt=rt(s(143)) - rt(s(137))),
      lambda t0: tag("NON RECONNUES", rt(s(143)), y=-600, color="#ff8f8f", size=46),
      lambda t0: sym("drop", rt(s(143)) + 0.2, -140, -60, 70, attach="jo")],
     fx=[lambda t0: {"type": "shake", "from": rt(s(143)), "to": rt(s(143)) + 0.35, "amt": 5}], lift=330)
# Ils doivent alors accepter un emploi
shot(144, 150, "disc", JOM, [lambda t0: J(pose=[[0, "think"], [rt(s(147)), "shrug"]], expr=[[0, "worried"], [rt(s(147)), "neutral"]], app=UNI, look=[[0, 0.4], [rt(s(147)), -0.3]])],
     [lambda t0: nth("Bac + 5...", 0.2, 140, -200, 44, 300, 170) | {"attach": "jo"},
      {"type": "bigclock", "x": -230, "y": -620, "r": 80, "speed": 6, "z": 9e5, "in": 0.3},
      lambda t0: low("ACCEPTER", rt(s(147)), color="#a8e6ff", size=54)], setOpts=DISC(LAV), lift=300)
# différent de celui qu'ils avaient imaginé.
shot(150, 156, "office", push(view(0, 20, 1300), view(0, 20, 1180)),
     [lambda t0: J(0, 340, holdItems={"R": "mop"}, app=UNI, pose="hold", expr=[[0, "neutral"], [rt(s(154)), "tired"]],
                   path=[[0, [160, 340]], [1.5, [-100, 340]], [rt(cut(156)), [60, 340]]], look=[[0, -0.3], [1.5, 0.3]])],
     [{"type": "bucket", "x": -300, "y": 360, "z": 900},
      lambda t0: ic("cap", rt(s(150)), 200, -640, 130),
      lambda t0: {"type": "sym", "kind": "cross", "x": 230, "y": -640, "in": rt(s(155)), "size": 130},
      lambda t0: tag("≠ CE QU'IL IMAGINAIT", rt(s(154)), y=-820, color="#ff8f8f", size=50)], setOpts=NIGHTOFF, lift=300)

# ---------------- RAISON 3 ----------------
shot(156, 161, "disc", JOM, [lambda t0: J(pose=[[0, "pointUp"], [rt(s(159)), "face"]], expr=[[0, "neutral"], [rt(s(159)), "worried"]])],
     [num(3), lambda t0: tag("RESPONSABILITÉS", rt(s(159)), y=-720, size=52), lambda t0: tag("FINANCIÈRES", rt(s(160)), y=-610, size=46, color="#9be7a8"),
      lambda t0: ic("coin", rt(s(160)), 200, -460, 110)],
     fx=[{"type": "ring", "at": 0.12, "x": -175, "y": -420}, speed()], setOpts=DISC(PEACH), trans="whip", lift=300)
# Entre le loyer, les factures, les transports
shot(161, 168, "disc", JOM,
     [lambda t0: J(pose=[[0, "cross"], [rt(s(165)), "face"]], expr=[[0, "worried"], [rt(s(167)), "shock"]], app=UNI, tremble=[[rt(s(167)), rt(s(168)) + 0.4]],
                   look=[[0, -0.5], [rt(s(165)), 0], [rt(s(167)), 0.5]])],
     [lambda t0: fly("house", rt(s(163)), [-300, -1100], [-200, -600], 0.4, 140), lambda t0: tag("LOYER", rt(s(163)) + 0.3, x=-200, y=-470, size=40, color="#ffc4dc"),
      lambda t0: fly("bill", rt(s(165)), [0, -1100], [0, -640], 0.4, 120), lambda t0: tag("FACTURES", rt(s(165)) + 0.3, x=0, y=-500, size=40, color="#ffd23f"),
      lambda t0: fly("bus", rt(s(167)), [700, -620], [200, -620], 0.4, 140), lambda t0: tag("TRANSPORTS", rt(s(167)) + 0.3, x=200, y=-470, size=40, color="#a8e6ff")],
     fx=[lambda t0: {"type": "punch", "at": rt(s(167)) + 0.35, "amt": 0.06}], setOpts=DISC(PEACH), lift=300)
# et l'argent envoyé à la famille restée au Congo,
shot(168, 177, "disc", DUOA,
     [lambda t0: J(-190, 340, pose=[[0, "idle"], [rt(s(169)), "holdOut"]], holdItems={"R": "bills"}, app=UNI, expr="sweet", look=0.6),
      lambda t0: A("maman_jo", 200, 340, pose=[[0, "idle"], [rt(s(173)), "cheer"]], expr=[[0, "happy"], [rt(s(173)), "joy"]], look=-0.6, hop=[[rt(s(173)), rt(s(173)) + 0.5]])],
     [lambda t0: fly("coin", rt(s(170)), [-130, -380], [180, -560], 0.7, 90), lambda t0: fly("coin", rt(s(170)) + 0.25, [-130, -380], [240, -520], 0.7, 80),
      lambda t0: fly("coin", rt(s(170)) + 0.5, [-130, -380], [140, -500], 0.7, 80),
      lambda t0: {"type": "sym", "kind": "heart", "attach": "maman_jo", "dx": 130, "dy": -60, "in": rt(s(173)), "size": 90},
      lambda t0: {"type": "flagcard", "country": "cd", "x": 200, "y": -740, "in": rt(s(176)), "w": 160, "float": 8},
      lambda t0: tag("LA FAMILLE", rt(s(173)), y=-880, color="#ffd23f", size=50)], setOpts=DISC(MINT), lift=330)
# il faut rapidement trouver une source de revenus.
shot(177, 185, "disc", JOM,
     [lambda t0: J(pose=[[0, "face"], [rt(s(180)), "fist"], [rt(s(184)), "hold"]], holdItems=[[0, None], [rt(s(184)), {"R": "mop"}]],
                   expr=[[0, "worried"], [rt(s(180)), "angry"], [rt(s(184)), "proud"]], app=UNI, tremble=[[0.1, rt(s(179)) + 0.4]])],
     [{"type": "bigclock", "x": -220, "y": -560, "r": 85, "speed": 14, "z": 9e5, "in": 0.05},
      lambda t0: tag("VITE !", rt(s(179)), y=-720, color="#ff8f8f", size=60),
      lambda t0: ic("coin", rt(s(184)), 200, -480, 120), lambda t0: tag("DES REVENUS", rt(s(184)), x=200, y=-350, size=40, color="#9be7a8")],
     fx=[lambda t0: {"type": "punch", "at": rt(s(180)), "amt": 0.06}, lambda t0: speed(rt(s(179)), 0.5)], setOpts=DISC(SKY), lift=300)

# ---------------- DERRIÈRE L'UNIFORME ----------------
shot(185, 193, "spot", push(view(0, 20, 1350), view(0, 0, 1000)),
     [lambda t0: J(pose=[[0, "idle"], [rt(s(188)), "hips"]], expr=[[0, "neutral"], [rt(s(188)), "proud"]], app=UNI)],
     [lambda t0: tag("DERRIÈRE L'UNIFORME...", rt(s(187)), y=-760, size=52)], setOpts={"x": 0}, trans="whip", lift=300)
shot(193, 195, "disc", JOM, [lambda t0: J(pose="holdUp", holdItems={"R": "diploma"}, expr="proud", app=SUIT, hop=[[0.1, 0.5]])],
     [lambda t0: ic("cap", 0.05, 200, -620, 140), lambda t0: tag("UN DIPLÔMÉ", 0.05, y=-760, size=56)], fx=[MEM], setOpts=DISC(VAN), lift=300)
shot(195, 198, "disc", JOM,
     [lambda t0: A("prof", 0, 340, pose=[[0, "explain"], [rt(s(197)), "holdOut"]], holdItems={"R": "bills"}, app={"glasses": False, "shirt": "#ff7a1a", "design": "plaid"}, expr="proud", talk=[[0.1, 1.0]])],
     [lambda t0: ic("mall", rt(s(196)), 200, -620, 140), lambda t0: tag("UN COMMERÇANT", rt(s(196)), y=-760, size=54)], fx=[MEM], setOpts=DISC(PEACH), lift=300)
# ou une personne qui avait de tout autres ambitions avant son arrivée en France.
shot(198, 212, "disc", JOC, [lambda t0: J(pose=[[0, "cross"], [rt(s(203)), "think"], [rt(s(209)), "idle"]], expr=[[0, "neutral"], [rt(s(203)), "sweet"], [rt(s(209)), "sad"]], app=UNI, look=[[0, -0.2], [rt(s(203)), 0.4], [rt(s(209)), 0]])],
     [lambda t0: nth("D'autres rêves...", rt(s(202)), 140, -200, 42, 330, 170) | {"attach": "jo"},
      lambda t0: ic("stairs", rt(s(205)), -200, -520, 120),
      lambda t0: fly("plane", rt(s(208)), [-700, -900], [700, -1000], 1.4, 120),
      lambda t0: low("D'AUTRES AMBITIONS", rt(s(206)), color="#c7a6ff", size=50, y=260)], setOpts=DISC(LAV), lift=330)

# ---------------- QUESTION FINALE ----------------
shot(212, 220, "burst", NEURO,
     [lambda t0: A("neuro", 0, 80, pose=[[0, "pointUp"], [rt(s(215)), "think"]], expr=[[0, "smug"], [rt(s(215)), "confused"]], look=0.2, talk=[[0.1, 1.0]])],
     [lambda t0: tag("ALORS ?", rt(s(212)), y=-500, color="#ffd23f", size=60),
      lambda t0: ic("building", rt(s(216)), -240, -420, 110)], setOpts=BURST, trans="whip")
shot(220, 223, "disc", JOM,
     [lambda t0: J(holdItems={"R": "mop"}, app=UNI, pose="hold", expr=[[0, "neutral"], [rt(s(221)), "sad"]], look=[[0, 0], [rt(s(221)), -0.4]])],
     [lambda t0: {"type": "sym", "kind": "cloud", "attach": "jo", "dx": 0, "dy": -230, "in": rt(s(221)), "size": 140},
      lambda t0: tag("UN ÉCHEC ?", rt(s(221)), y=-720, color="#ff8f8f", size=60)],
     fx=[lambda t0: {"type": "vignette", "color": "rgba(20,20,60,0.4)"}], setOpts=DISC(SKY), lift=300)
shot(223, None, "disc", JOM,
     [lambda t0: J(0, 340, pose=[[0, "idle"], [rt(s(226)), "cheer"], [rt(s(229)), "hips"]], app=UNI, expr=[[0, "neutral"], [rt(s(226)), "joy"], [rt(s(229)), "proud"]],
                   hop=[[rt(s(226)), rt(s(226)) + 0.5]])],
     [lambda t0: {"type": "rays", "attach": "jo", "dy": 0, "in": rt(s(226)), "z": -100, "s": 1.2},
      lambda t0: ic("stairs", rt(s(226)), 200, -600, 150),
      lambda t0: ic("house", rt(s(230)), -200, -600, 130),
      lambda t0: sym("check", rt(s(227)), -170, -90, 110, attach="jo"),
      lambda t0: tag("UNE ÉTAPE ?", rt(s(226)), y=-760, color="#9be7a8", size=60)],
     fx=[lambda t0: {"type": "confetti", "from": rt(s(229)), "n": 60}], setOpts=DISC(MINT), lift=300)

KEY = [3, 10, 12, 19, 27, 29, 32, 45, 57, 59, 61, 65, 68, 72, 79, 94, 102, 105, 116, 121, 125, 132, 143, 147, 155, 159, 160, 163, 165, 167, 173, 179, 184, 188, 194, 197, 206, 216, 221, 226, 231]

for i in range(1, len(SHOTS)):
    SHOTS[i - 1]["t1"] = SHOTS[i]["t0"]
SHOTS[-1]["t1"] = DUR
tl = {"duration": DUR, "cast": cast, "shots": SHOTS, "cutPop": 0.045,
      "captions": captions(V.w, DUR, keywords=KEY), "captionStyle": {"y": 0.635, "size": 68, "outline": 9, "hl": "#ffd23f"}}
json.dump(tl, open(os.path.join(HERE, "work", "timeline.json"), "w"), ensure_ascii=False, indent=0)
print(f"{len(SHOTS)} shots, {len(tl['captions'])} captions, {DUR}s; avg shot {DUR / len(SHOTS):.2f}s")
