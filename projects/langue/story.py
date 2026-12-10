"""« Diaspora congolaise et nettoyage en France » (DA v2, drapeau RDC en fond) : storyboard 2D synced on the voice-over.
Run: python3 projects/langue/story.py  -> projects/langue/work/timeline.json"""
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



def KID(x=0, y=340, **kw):
    return A("amani", x, y, age="kid", **kw)


def PAPA(x=0, y=340, **kw):
    return A("jo", x, y, **kw)


def MAMA(x=0, y=340, **kw):
    return A("grace", x, y, **kw)


def bb(text, t_in, who, dx=60, dy=-170, size=40, **kw):
    d = bub(text, t_in, who, dx, dy, size); d.update(kw); return d


def gs_kid(kind, t_in, dx=150, dy=-60, size=100):
    return sym(kind, t_in, dx, dy, size, attach="amani")


def fc(country, t_in, x, y, w=150):
    return {"type": "flagcard", "country": country, "x": x, "y": y, "in": t_in, "w": w, "float": 8}


FAM = push(view(0, -10, 1300), view(0, -20, 1180))

# ---------------- INTRO : drapeau français au mur ----------------
# Pourquoi certains parents africains vivant en France interdisent-ils à leurs enfants de parler leur langue maternelle ?
shot(0, 16, "living", push(view(40, -60, 1350), view(40, -70, 1180)),
     [lambda t0: PAPA(260, 340, pose=[[0, "idle"], [rt(s(7)), "point"], [rt(s(12)), "cross"]], expr=[[0, "neutral"], [rt(s(7)), "angry"], [rt(s(12)), "annoyed"]], look=-0.6),
      lambda t0: KID(-150, 340, path=[[0, [-600, 340]], [1.0, [-150, 340]]], pose=[[0, "wave"], [rt(s(7)), "face"], [rt(s(13)), "idle"]],
                     expr=[[0, "joy"], [rt(s(7)), "shock"], [rt(s(13)), "sad"]], look=0.6, tremble=[[rt(s(7)), rt(s(7)) + 0.5]])],
     [{"type": "wallflag", "country": "fr", "x": 40, "y": -500, "w": 440, "z": -900},
      lambda t0: bb("Mbote !", rt(s(3)), "amani", 70, -150, out=rt(s(7))),
      lambda t0: sym("cross", rt(s(7)), 90, -130, 90, attach="amani"),
      lambda t0: ic("speech", rt(s(13)), 250, -170, 90),
      lambda t0: low("INTERDIT ?", rt(s(7)), size=54, y=270, color="#ff8f8f", trot=-0.04),
      lambda t0: low("LA LANGUE MATERNELLE", rt(s(14)), color="#9be7a8", y=380, size=44, trot=0.04)],
     fx=[lambda t0: {"type": "punch", "at": rt(s(7)), "amt": 0.06}])

# Tu grandis en France, dans une famille africaine.
shot(16, 24, "disc", FAM,
     [lambda t0: KID(0, 345, pose=[[0, "idle"], [rt(s(19)), "waveBoth"]], expr=[[0, "happy"], [rt(s(19)), "joy"]], hop=[[rt(s(19)), rt(s(19)) + 0.5]]),
      lambda t0: PAPA(-260, 330, path=[[0, [-800, 330]], [1.0, [-260, 330]]], pose=[[0, "idle"], [1.1, "wave"]], expr="happy", look=0.4),
      lambda t0: MAMA(260, 330, path=[[0.2, [800, 330]], [1.2, [260, 330]]], pose=[[0, "idle"], [1.3, "hips"]], expr="sweet", look=-0.4)],
     [lambda t0: fc("fr", rt(s(19)), -200, -480), lambda t0: ic("africa", rt(s(23)), 200, -480, 100),
      lambda t0: ic("family", rt(s(22)), 0, -560, 90),
      lambda t0: tag("FAMILLE AFRICAINE", rt(s(22)), y=-690, size=50, color="#ffd23f")],
     setOpts=DISC(PEACH), trans="whip", lift=170)
# À la maison, tes parents parlent leur langue maternelle,
shot(24, 33, "living", push(view(0, -40, 1300), view(0, -50, 1180)),
     [lambda t0: PAPA(-190, 340, pose=[[0, "explain"], [rt(s(29)), "laugh"]], expr=[[0, "happy"], [rt(s(29)), "laugh"]], look=0.6, talk=[[0.2, 1.4]]),
      lambda t0: MAMA(190, 340, pose=[[0, "hips"], [rt(s(30)), "explain"]], expr=[[0, "joy"], [rt(s(30)), "happy"]], look=-0.6, talk=[[1.6, 3.0]])],
     [lambda t0: bb("Mbote !", rt(s(26)), "jo", 60, -170),
      lambda t0: bb("Sango nini ?", rt(s(29)), "grace", -60, -170),
      lambda t0: ic("speech", rt(s(31)), 0, -620, 100),
      lambda t0: low("LANGUE MATERNELLE", rt(s(31)), size=48, y=300, color="#9be7a8")],
     setOpts={}, lift=300)
# mais dès que tu essaies de répondre dans cette langue, ils te demandent de parler français.
shot(33, 49, "disc", DUOA,
     [lambda t0: KID(-190, 340, pose=[[0, "idle"], [rt(s(39)), "raiseWave"], [rt(s(45)), "face"]], expr=[[0, "neutral"], [rt(s(39)), "joy"], [rt(s(45)), "sad"]], look=0.6, talk=[[rt(s(39)), rt(s(42))]]),
      lambda t0: MAMA(200, 340, pose=[[0, "idle"], [rt(s(43)), "point"], [rt(s(47)), "hips"]], expr=[[0, "sweet"], [rt(s(43)), "annoyed"]], look=-0.6, talk=[[rt(s(44)), rt(s(48))]])],
     [lambda t0: bb("Mbote mama !", rt(s(39)), "amani", 60, -150, out=rt(s(44))),
      lambda t0: bb("En français !", rt(s(44)), "grace", -60, -170),
      lambda t0: fc("fr", rt(s(48)), 0, -720),
      lambda t0: {"type": "sym", "kind": "!", "x": 260, "y": -560, "in": rt(s(44)), "size": 90}],
     fx=[lambda t0: {"type": "punch", "at": rt(s(48)), "amt": 0.05}], setOpts=DISC(SKY), lift=330)
# Parfois, ils vont même jusqu'à t'interdire de l'utiliser.
shot(49, 57, "spot", push(view(0, 0, 1350), view(0, -10, 1100)),
     [lambda t0: PAPA(200, 340, pose=[[0, "cross"], [rt(s(54)), "point"]], expr=[[0, "annoyed"], [rt(s(54)), "angry"]], look=-0.6),
      lambda t0: KID(-180, 340, pose=[[0, "idle"], [rt(s(54)), "face"]], expr=[[0, "worried"], [rt(s(54)), "shock"]], look=0.6, tremble=[[rt(s(54)), rt(s(54)) + 0.7]])],
     [lambda t0: ic("speech", rt(s(52)), 0, -540, 110), lambda t0: {"type": "sym", "kind": "cross", "x": 0, "y": -600, "in": rt(s(54)), "size": 120},
      lambda t0: tag("INTERDIT !", rt(s(54)), y=-760, size=58, color="#ff8f8f")],
     fx=[lambda t0: {"type": "ring", "at": rt(s(54)), "x": 0, "y": -620}, lambda t0: {"type": "shake", "from": rt(s(54)), "to": rt(s(54)) + 0.3, "amt": 6}],
     setOpts={"x": 0}, trans="whip", lift=300)
# Pourtant, cette langue fait partie de ton histoire.
shot(57, 65, "disc", push(view(0, 60, 1000), view(0, 50, 900)),
     [lambda t0: KID(pose=[[0, "idle"], [rt(s(60)), "think"], [rt(s(64)), "hips"]], expr=[[0, "sad"], [rt(s(60)), "neutral"], [rt(s(64)), "sweet"]], look=[[0, -0.4], [rt(s(64)), 0.4]])],
     [lambda t0: ic("tree", rt(s(60)), -170, -330, 110), lambda t0: ic("africa", rt(s(63)), 170, -330, 90),
      lambda t0: low("TON HISTOIRE", rt(s(64)), size=50, y=330, color="#ffd23f")],
     fx=[{"type": "memory"}], setOpts=DISC(VAN), lift=300)
# Alors, pourquoi certains parents prennent-ils cette décision ?
shot(65, 72, "burst", NEURO,
     [lambda t0: A("neuro", 0, 80, pose=[[0, "shrug"], [rt(s(69)), "think"]], expr=[[0, "confused"], [rt(s(71)), "smug"]], look=[[0, 0.3], [rt(s(69)), -0.3]], talk=[[0.1, 0.9]])],
     [{"type": "sym", "kind": "?", "x": -150, "y": -330, "in": 0.2, "size": 100, "float": 16},
      lambda t0: ic("family", rt(s(68)), 150, -330, 80),
      lambda t0: tag("POURQUOI ?", rt(s(66)), y=-500, color="#ffd23f", size=58)], setOpts=BURST, trans="whip")

# ---------------- RAISON 1 : la peur des difficultés scolaires ----------------
shot(72, 79, "disc", JOM, [lambda t0: MAMA(pose=[[0, "pointUp"], [rt(s(75)), "think"]], expr=[[0, "neutral"], [rt(s(75)), "worried"]])],
     [num(1, who="grace"), lambda t0: tag("LA PEUR DES DIFFICULTÉS SCOLAIRES", rt(s(74)), y=-720, size=38), lambda t0: ic("school", rt(s(77)), 200, -560, 110)],
     fx=[{"type": "ring", "at": 0.12, "x": -175, "y": -420}, speed()], setOpts=DISC(ROSE), trans="whip", lift=300)
# Certains parents pensent que parler plusieurs langues risque de perturber l'apprentissage du français.
shot(79, 92, "disc", DUOA,
     [lambda t0: MAMA(200, 340, pose=[[0, "think"], [rt(s(84)), "explain"], [rt(s(88)), "face"]], expr=[[0, "neutral"], [rt(s(84)), "worried"], [rt(s(88)), "worried"]], look=-0.5),
      lambda t0: KID(-200, 340, pose=[[0, "idle"], [rt(s(89)), "shrug"]], holdItems=[[0, None]], expr=[[0, "happy"], [rt(s(88)), "confused"]], look=[[0, 0.5], [rt(s(84)), -0.3]])],
     [lambda t0: ic("speech", rt(s(83)), -200, -560, 90), lambda t0: ic("speech", rt(s(84)), -60, -620, 80),
      lambda t0: ic("abc", rt(s(89)), 200, -600, 100),
      lambda t0: {"type": "sym", "kind": "?", "x": 70, "y": -560, "in": rt(s(88)), "size": 80, "float": 10},
      lambda t0: tag("PERTURBER ?", rt(s(88)), y=-740, size=50, color="#ff8f8f")],
     setOpts=DISC(LAV), lift=330)
# Ils veulent que leurs enfants maîtrisent parfaitement la langue de l'école,
shot(92, 103, "disc", DUOA,
     [lambda t0: KID(-190, 340, pose=[[0, "idle"], [rt(s(97)), "holdUp"]], holdItems=[[0, None], [rt(s(97)), {"R": "diploma"}]], expr=[[0, "neutral"], [rt(s(97)), "proud"]], look=0.5,
                     hop=[[rt(s(98)), rt(s(98)) + 0.5]]),
      lambda t0: MAMA(200, 340, pose=[[0, "explain"], [rt(s(98)), "clap"]], expr=[[0, "neutral"], [rt(s(98)), "joy"]], look=-0.5)],
     [lambda t0: ic("abc", rt(s(96)), -200, -560, 100), lambda t0: ic("school", rt(s(102)), 200, -560, 100),
      lambda t0: fc("fr", rt(s(100)), 0, -620, 120),
      lambda t0: tag("PARFAITEMENT", rt(s(98)), y=-750, size=48, color="#9be7a8")],
     fx=[lambda t0: {"type": "confetti", "from": rt(s(98)), "n": 25}], setOpts=DISC(SKY), lift=330)
# même si grandir avec plusieurs langues n'empêche pas de bien apprendre.
shot(103, 114, "disc", push(view(0, 60, 1000), view(0, 50, 900)),
     [lambda t0: KID(pose=[[0, "think"], [rt(s(107)), "explain"], [rt(s(112)), "cheer"]], expr=[[0, "neutral"], [rt(s(107)), "happy"], [rt(s(112)), "joy"]],
                     look=[[0, -0.4], [rt(s(108)), 0.4]], hop=[[rt(s(112)), rt(s(112)) + 0.5]])],
     [lambda t0: ic("speech", rt(s(107)), -170, -380, 90), lambda t0: ic("speech", rt(s(108)), 170, -380, 90, color="#c7a6ff"),
      lambda t0: ic("bulb", rt(s(112)), 0, -420, 90),
      lambda t0: gs_kid("check", rt(s(112))),
      lambda t0: low("PLUSIEURS LANGUES : OK", rt(s(109)), size=42, y=330, color="#9be7a8")],
     fx=[lambda t0: {"type": "confetti", "from": rt(s(112)), "n": 40}], setOpts=DISC(MINT), lift=300)

# ---------------- RAISON 2 : l'intégration ----------------
shot(114, 117, "disc", JOM, [lambda t0: PAPA(pose=[[0, "pointUp"], [rt(s(116)), "explain"]], expr=[[0, "neutral"], [rt(s(116)), "happy"]])],
     [num(2, who="jo"), lambda t0: tag("L'INTÉGRATION", rt(s(115)), y=-720, size=54), lambda t0: ic("handshake", rt(s(116)), 200, -560, 110)],
     fx=[{"type": "ring", "at": 0.12, "x": -175, "y": -420}, speed()], setOpts=DISC(VAN), trans="whip", lift=300)
# Certains ont connu des moqueries à cause de leur accent ou de leurs origines.
shot(117, 131, "disc", push(view(0, 0, 1500), view(0, 0, 1380)),
     [lambda t0: PAPA(0, 345, pose=[[0, "idle"], [rt(s(121)), "face"], [rt(s(127)), "cross"]], expr=[[0, "neutral"], [rt(s(121)), "sad"], [rt(s(127)), "teary"]],
                      tremble=[[rt(s(121)), rt(s(121)) + 0.5]]),
      lambda t0: A("max", -280, 330, path=[[rt(s(119)) - 0.4, [-800, 330]], [rt(s(119)) + 0.4, [-280, 330]]], pose=[[0, "idle"], [rt(s(121)), "laugh"]], expr=[[0, "smug"], [rt(s(121)), "laugh"]], look=0.5),
      lambda t0: A("lila", 280, 330, path=[[rt(s(119)) - 0.2, [800, 330]], [rt(s(119)) + 0.6, [280, 330]]], pose=[[0, "idle"], [rt(s(122)), "laugh"]], expr=[[0, "smug"], [rt(s(122)), "laugh"]], look=-0.5)],
     [lambda t0: {"type": "haha", "text": "HA HA !", "x": -230, "y": -540, "in": rt(s(121)), "size": 80},
      lambda t0: tag("MOQUERIES", rt(s(121)), y=-700, size=54, color="#ff8f8f"),
      lambda t0: tag("L'ACCENT", rt(s(126)), x=180, y=-560, size=40, color="#ffd23f"),
      lambda t0: ic("africa", rt(s(130)), 0, -470, 80)],
     fx=[lambda t0: {"type": "punch", "at": rt(s(121)), "amt": 0.05}], setOpts=DISC(LAV), lift=170)
# Ils veulent éviter à leurs enfants de vivre les mêmes expériences
shot(131, 142, "disc", DUOA,
     [lambda t0: PAPA(180, 340, pose=[[0, "think"], [rt(s(133)), "holdOut"], [rt(s(139)), "hips"]], expr=[[0, "sad"], [rt(s(133)), "neutral"], [rt(s(139)), "proud"]], look=-0.5),
      lambda t0: KID(-190, 340, pose=[[0, "idle"], [rt(s(139)), "waveBoth"]], expr=[[0, "neutral"], [rt(s(139)), "happy"]], look=0.5)],
     [lambda t0: ic("shield", rt(s(133)), -190, -520, 110),
      lambda t0: {"type": "sym", "kind": "heart", "x": 0, "y": -580, "in": rt(s(136)), "size": 90, "float": 10},
      lambda t0: tag("LES PROTÉGER", rt(s(133)), y=-740, size=52, color="#a8e6ff")],
     fx=[lambda t0: {"type": "ring", "at": rt(s(133)), "x": -190, "y": -480}], setOpts=DISC(PEACH), lift=330)
# et pensent que parler uniquement français facilitera leur parcours.
shot(142, 151, "disc", JOM,
     [lambda t0: PAPA(pose=[[0, "explain"], [rt(s(146)), "pointUp"], [rt(s(149)), "hips"]], expr=[[0, "neutral"], [rt(s(146)), "happy"], [rt(s(149)), "proud"]],
                      look=[[0, 0.4], [rt(s(149)), -0.4]])],
     [lambda t0: fc("fr", rt(s(146)), 200, -600, 160),
      lambda t0: low("100 % FRANÇAIS", rt(s(146)), size=48, y=330, color="#a8e6ff"),
      lambda t0: ic("stairs", rt(s(149)), -200, -560, 120)],
     setOpts=DISC(SKY), lift=300)

# ---------------- EXEMPLES ----------------
# Par exemple, certains parents congolais découragent leurs enfants de parler lingala.
shot(151, 162, "disc", DUOA,
     [lambda t0: PAPA(200, 340, pose=[[0, "idle"], [rt(s(156)), "point"]], expr=[[0, "neutral"], [rt(s(156)), "annoyed"]], look=-0.5),
      lambda t0: KID(-190, 340, pose=[[0, "raiseWave"], [rt(s(156)), "idle"]], expr=[[0, "joy"], [rt(s(156)), "sad"]], look=0.5)],
     [lambda t0: fc("cd", rt(s(155)), 0, -700, 160),
      lambda t0: bb("Mbote !", rt(s(152)), "amani", 60, -150),
      lambda t0: {"type": "sym", "kind": "cross", "x": -190, "y": -560, "in": rt(s(157)), "size": 90},
      lambda t0: tag("LINGALA", rt(s(161)), y=-620, size=48, color="#a8e6ff")],
     fx=[lambda t0: {"type": "ring", "at": rt(s(155)), "x": 0, "y": -660}], setOpts=DISC(SKY), trans="whip", lift=330)
# Dans certaines familles algériennes, les parents limitent l'usage de l'arabe algérien, la darija, ou du tamazight.
shot(162, 178, "disc", DUOA,
     [lambda t0: A("karim", 200, 340, pose=[[0, "idle"], [rt(s(168)), "cross"], [rt(s(174)), "explain"]], expr=[[0, "neutral"], [rt(s(168)), "annoyed"]], look=-0.5),
      lambda t0: A("kid2", -190, 340, age="kid", pose=[[0, "idle"], [rt(s(171)), "raiseWave"], [rt(s(176)), "shrug"]], expr=[[0, "neutral"], [rt(s(171)), "happy"], [rt(s(176)), "confused"]], look=0.5)],
     [lambda t0: fc("dz", rt(s(165)), 0, -700, 160),
      lambda t0: tag("DARIJA", rt(s(174)), x=-190, y=-640, size=44, color="#9be7a8"),
      lambda t0: bb("Azul !", rt(s(177)), "kid2", 60, -150),
      lambda t0: tag("TAMAZIGHT", rt(s(177)), x=180, y=-640, size=40, color="#ffd23f"),
      lambda t0: ic("chartdown", rt(s(168)), 230, -400, 80)],
     fx=[lambda t0: {"type": "ring", "at": rt(s(165)), "x": 0, "y": -660}], setOpts=DISC(MINT), lift=330)
# Et dans certaines familles marocaines, des enfants grandissent en parlant peu la darija ou l'amazighe.
shot(178, 193, "disc", DUOA,
     [lambda t0: A("mere_karim", 200, 340, pose=[[0, "idle"], [rt(s(186)), "explain"]], expr=[[0, "sweet"], [rt(s(188)), "worried"]], look=-0.5, talk=[[rt(s(186)), rt(s(188))]]),
      lambda t0: A("kid3", -190, 340, age="kid", pose=[[0, "idle"], [rt(s(188)), "shrug"]], expr=[[0, "happy"], [rt(s(188)), "confused"]], look=0.5)],
     [lambda t0: fc("ma", rt(s(182)), 0, -700, 160),
      lambda t0: ic("stairs", rt(s(185)), -230, -600, 90),
      lambda t0: bb("Labas ?", rt(s(186)), "mere_karim", -60, -170, out=rt(s(190))),
      lambda t0: {"type": "sym", "kind": "?", "x": -190, "y": -540, "in": rt(s(188)), "size": 90},
      lambda t0: tag("DARIJA", rt(s(190)), x=-190, y=-680, size=40, color="#9be7a8"),
      lambda t0: tag("AMAZIGHE", rt(s(192)), x=190, y=-680, size=40, color="#ffd23f")],
     fx=[lambda t0: {"type": "ring", "at": rt(s(182)), "x": 0, "y": -660}], setOpts=DISC(ROSE), lift=330)

# ---------------- RAISON 3 : les habitudes ----------------
shot(193, 197, "disc", JOM, [lambda t0: MAMA(pose=[[0, "pointUp"], [rt(s(196)), "shrug"]], expr=[[0, "neutral"], [rt(s(196)), "awkward"]])],
     [num(3, who="grace"), lambda t0: tag("LES HABITUDES", rt(s(195)), y=-720, size=54), lambda t0: ic("loop", rt(s(196)), 200, -560, 110)],
     fx=[{"type": "ring", "at": 0.12, "x": -175, "y": -420}, speed()], setOpts=DISC(LAV), trans="whip", lift=300)
# Quand toute la scolarité, les activités et les amitiés se déroulent en français,
shot(197, 210, "disc", push(view(0, 60, 1100), view(0, 50, 1000)),
     [lambda t0: KID(pose=[[0, "pointL"], [rt(s(202)), "point"], [rt(s(205)), "cheer"], [rt(s(208)), "hips"]], expr=[[0, "happy"], [rt(s(205)), "joy"]],
                     look=[[0, -0.6], [rt(s(202)), 0.6], [rt(s(205)), 0]], hop=[[rt(s(205)), rt(s(205)) + 0.5]])],
     [lambda t0: ic("school", rt(s(200)), -180, -400, 90), lambda t0: tag("ÉCOLE", rt(s(200)), x=-180, y=-290, size=36, color="#a8e6ff"),
      lambda t0: ic("ball", rt(s(202)), 180, -400, 80), lambda t0: tag("ACTIVITÉS", rt(s(202)), x=180, y=-290, size=36, color="#ffd23f"),
      lambda t0: ic("handshake", rt(s(205)), 0, -540, 80), lambda t0: tag("AMIS", rt(s(205)), y=-440, size=36, color="#ffc4dc"),
      lambda t0: fc("fr", rt(s(209)), 0, -660, 120)],
     setOpts=DISC(PEACH), lift=300)
# cette langue finit par prendre toute la place, à la maison.
shot(210, 221, "living", push(view(0, -40, 1300), view(0, -50, 1180)),
     [lambda t0: KID(-200, 340, pose=[[0, "explain"], [rt(s(214)), "waveBoth"]], expr=[[0, "happy"], [rt(s(214)), "joy"]], look=0.6, talk=[[0.2, 1.5]]),
      lambda t0: MAMA(220, 340, pose=[[0, "idle"], [rt(s(216)), "shrug"], [rt(s(219)), "cross"]], expr=[[0, "neutral"], [rt(s(216)), "awkward"], [rt(s(219)), "sad"]], look=-0.6)],
     [lambda t0: bb("Salut maman !", rt(s(210)), "amani", 60, -150, out=rt(s(215))),
      lambda t0: fc("fr", rt(s(213)), -200, -650, 120), lambda t0: fc("fr", rt(s(214)), 0, -700, 140), lambda t0: fc("fr", rt(s(215)), 200, -650, 120),
      lambda t0: low("TOUTE LA PLACE", rt(s(215)), size=50, y=300, color="#ffd23f")],
     fx=[lambda t0: {"type": "punch", "at": rt(s(217)), "amt": 0.05}], setOpts={}, lift=300)

# Mais avec le temps, certains enfants peuvent comprendre difficilement la langue de leurs grands-parents
shot(221, 235, "disc", DUOA,
     [lambda t0: KID(-190, 340, pose=[[0, "idle"], [rt(s(228)), "shrug"], [rt(s(233)), "face"]], expr=[[0, "happy"], [rt(s(228)), "confused"], [rt(s(233)), "awkward"]], look=0.5),
      lambda t0: A("maman_jo", 200, 340, path=[[0, [800, 340]], [1.0, [200, 340]]], pose=[[0, "waveBoth"], [rt(s(226)), "explain"], [rt(s(232)), "sad"]],
                   expr=[[0, "joy"], [rt(s(226)), "sweet"], [rt(s(232)), "sad"]], look=-0.5, talk=[[1.0, 2.4]])],
     [{"type": "bigclock", "x": 0, "y": -720, "r": 55, "speed": 4, "z": 9e5, "in": 0.2},
      lambda t0: bb("Mbote mwana na ngai !", rt(s(225)), "maman_jo", -60, -170, size=34),
      lambda t0: {"type": "sym", "kind": "?", "x": -190, "y": -540, "in": rt(s(228)), "size": 100, "float": 10},
      lambda t0: tag("LES GRANDS-PARENTS", rt(s(233)), y=-660, size=44, color="#ffc4dc")],
     setOpts=DISC(VAN), lift=330)
# et se sentir éloignés d'une partie de leur culture.
shot(235, 244, "spot", push(view(0, 0, 1350), view(0, -10, 1100)),
     [lambda t0: KID(0, 340, path=[[0, [-150, 340]], [1.6, [120, 340]]], pose=[[0, "idle"], [rt(s(238)), "cross"]], expr=[[0, "sad"], [rt(s(238)), "teary"]], look=-0.5)],
     [lambda t0: ic("tree", rt(s(236)), -200, -600, 110, out=rt(s(243)) + 0.4),
      lambda t0: ic("africa", rt(s(240)), -200, -350, 80),
      lambda t0: tag("ÉLOIGNÉS DE LEUR CULTURE", rt(s(238)), y=-760, size=44, color="#ff8f8f")],
     fx=[{"type": "vignette", "color": "rgba(20,20,60,0.35)"}, lambda t0: {"type": "ring", "at": rt(s(238)), "x": 0, "y": -500}],
     setOpts={"x": 0}, lift=300)

# ---------------- QUESTION FINALE ----------------
shot(244, 250, "burst", NEURO,
     [lambda t0: A("neuro", 0, 80, pose=[[0, "pointUp"], [rt(s(246)), "think"]], expr=[[0, "smug"], [rt(s(246)), "confused"]], look=0.2, talk=[[0.1, 1.0]])],
     [lambda t0: tag("ALORS ?", rt(s(244)), y=-500, color="#ffd23f", size=60),
      lambda t0: fc("fr", rt(s(247)), -140, -330, 110)], setOpts=BURST, trans="whip")
shot(250, None, "disc", push(view(0, 0, 1500), view(0, 0, 1380)),
     [lambda t0: KID(0, 345, pose=[[0, "idle"], [rt(s(251)), "waveBoth"], [rt(s(262)), "cheer"]], expr=[[0, "neutral"], [rt(s(251)), "happy"], [rt(s(262)), "joy"]],
                     hop=[[rt(s(262)), rt(s(262)) + 0.5]]),
      lambda t0: MAMA(-270, 330, pose=[[0, "idle"], [rt(s(254)), "explain"]], expr="sweet", look=0.4, talk=[[rt(s(254)), rt(s(256))]]),
      lambda t0: A("maman_jo", 270, 330, path=[[0.2, [800, 330]], [1.2, [270, 330]]], pose=[[0, "idle"], [rt(s(262)), "waveBoth"]], expr=[[0, "sweet"], [rt(s(262)), "joy"]], look=-0.4)],
     [lambda t0: tag("TRANSMETTRE ?", rt(s(251)), y=-690, color="#9be7a8", size=54),
      lambda t0: bb("Mbote !", rt(s(255)), "amani", 60, -150),
      lambda t0: ic("tree", rt(s(262)), -200, -520, 90),
      lambda t0: {"type": "sym", "kind": "heart", "x": 200, "y": -540, "in": rt(s(262)), "size": 90, "float": 10},
      lambda t0: tag("LE LIEN AVEC SES ORIGINES", rt(s(262)), y=-410, size=40, color="#ffd23f")],
     fx=[lambda t0: {"type": "confetti", "from": rt(s(262)), "n": 35}], setOpts=DISC(MINT), trans="whip", lift=170)

KEY = [6, 7, 15, 19, 23, 26, 32, 42, 48, 54, 64, 71, 75, 78, 85, 88, 91, 98, 102, 108, 113, 116, 121, 126, 130, 141, 147, 150, 155, 161, 165, 174, 177, 182, 190, 192, 196, 200, 202, 205, 209, 217, 220, 229, 234, 238, 243, 247, 251, 255, 262, 265]

for i in range(1, len(SHOTS)):
    SHOTS[i - 1]["t1"] = SHOTS[i]["t0"]
SHOTS[-1]["t1"] = DUR
tl = {"duration": DUR, "cast": cast, "shots": SHOTS, "cutPop": 0.045,
      "captions": captions(V.w, DUR, keywords=KEY), "captionStyle": {"y": 0.635, "size": 68, "outline": 9, "hl": "#ffd23f"}}
json.dump(tl, open(os.path.join(HERE, "work", "timeline.json"), "w"), ensure_ascii=False, indent=0)
print(f"{len(SHOTS)} shots, {len(tl['captions'])} captions, {DUR}s; avg shot {DUR / len(SHOTS):.2f}s")
