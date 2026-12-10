"""« Diaspora congolaise et nettoyage en France » (DA v2, drapeau RDC en fond) : storyboard 2D synced on the voice-over.
Run: python3 projects/algerie/story.py  -> projects/algerie/work/timeline.json"""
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
    return A("karim", x, y, **kw)


def num(n, t_in=0.08, who="karim", dy=-30, dx=-175):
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



def K(x=0, y=340, **kw):
    return A("karim", x, y, **kw)


def ks(kind, t_in, dx=160, dy=-80, size=110, **kw):
    return sym(kind, t_in, dx, dy, size, attach="karim", **kw)


def coins_to(t_in, p0, p1, n=3, size=80, gap=0.22):
    return [lambda t0, i=i: fly("coin", t_in + i * gap, p0, [p1[0] + (i - 1) * 50, p1[1] + (i % 2) * 30], 0.6, size, out=t_in + i * gap + 0.7) for i in range(n)]


# ---------------- INTRO : drapeau algérien accroché au mur ----------------
# Pourquoi les Algériens vivant en France investissent-ils autant dans leur pays d'origine ?
shot(0, 12, "living", push(view(40, -60, 1300), view(40, -70, 1150)),
     [lambda t0: K(0, 340, path=[[0, [420, 340]], [1.4, [40, 340]]], holdItems={"R": "phone"},
                   pose=[[0, "phoneLook"], [rt(s(6)), "think"], [rt(s(10)), "pointUp"]], expr=[[0, "neutral"], [rt(s(6)), "confused"], [rt(s(10)), "happy"]],
                   look=[[0, -0.4], [1.5, 0.0], [rt(s(10)), -0.5]])],
     [{"type": "wallflag", "country": "dz", "x": 40, "y": -600, "w": 500, "z": -900},
      lambda t0: ic("coin", rt(s(6)), -200, -170, 100),
      lambda t0: ic("house", rt(s(10)), 250, -170, 110),
      lambda t0: low("ALGÉRIENS DE FRANCE", rt(s(2)), size=48, y=270, trot=-0.04),
      lambda t0: low("INVESTIR AU PAYS ?", rt(s(7)), color="#9be7a8", y=380, trot=0.04)],
     fx=[lambda t0: {"type": "punch", "at": rt(s(10)), "amt": 0.06}])

# Tu vis en France, tu travailles, tu économises et tu fais attention à tes dépenses.
shot(12, 27, "disc", JOM,
     [lambda t0: K(pose=[[0, "idle"], [rt(s(17)), "explain"], [rt(s(19)), "hold"], [rt(s(23)), "think"]], holdItems=[[0, None], [rt(s(19)), {"R": "phone"}]],
                   expr=[[0, "happy"], [rt(s(19)), "proud"], [rt(s(23)), "neutral"]], look=[[0, 0], [rt(s(15)), 0.5], [rt(s(19)), -0.5], [rt(s(25)), 0.3]])],
     [lambda t0: {"type": "flagcard", "country": "fr", "x": 200, "y": -420, "in": rt(s(15)), "w": 150, "float": 8},
      lambda t0: ic("briefcase", rt(s(17)), -200, -560, 110),
      lambda t0: ic("piggy", rt(s(19)), -200, -330, 120),
      lambda t0: ic("wallet", rt(s(25)), 200, -620, 100), lambda t0: tag("ATTENTION AUX DÉPENSES", rt(s(23)), y=330, size=40, color="#a8e6ff")],
     setOpts=DISC(SKY), trans="whip", lift=300)
# Pourtant, une partie de l'argent que tu gagnes chaque mois est destinée à un projet en Algérie.
shot(27, 44, "disc", WIDE,
     [lambda t0: K(-200, 340, pose=[[0, "idle"], [rt(s(31)), "holdOut"], [rt(s(41)), "point"]], holdItems=[[0, None], [rt(s(31)), {"R": "bills"}]],
                   expr=[[0, "neutral"], [rt(s(31)), "happy"], [rt(s(41)), "proud"]], look=0.6)],
     [lambda t0: {"type": "days", "x": 0, "y": -760, "n": 6, "gap": 90, "tickFrom": rt(s(35)), "tickEvery": 0.18, "in": rt(s(35)) - 0.1},
      lambda t0: {"type": "flagcard", "country": "dz", "x": 250, "y": -460, "in": rt(s(42)), "w": 200, "float": 10},
      lambda t0: ic("pin", rt(s(43)), 250, -250, 110),
      lambda t0: tag("PROJET EN ALGÉRIE", rt(s(43)), y=-860, color="#9be7a8", size=50)]
     + coins_to(rt(s(32)), [-120, -260], [250, -300]) + coins_to(rt(s(36)), [-120, -260], [250, -300]),
     setOpts=DISC(VAN), lift=250)
# Un terrain, une maison, un appartement ou même un petit commerce.
shot(44, 55, "disc", JOM,
     [lambda t0: K(pose=[[0, "pointL"], [rt(s(47)), "point"], [rt(s(49)), "pointL"], [rt(s(54)), "cheer"]], expr="joy",
                   look=[[0, -0.6], [rt(s(47)), 0.6], [rt(s(49)), -0.6], [rt(s(54)), 0]], hop=[[rt(s(54)), rt(s(54)) + 0.5]])],
     [lambda t0: ic("plot", rt(s(45)), -200, -600, 120), lambda t0: tag("TERRAIN", rt(s(45)), x=-200, y=-470, size=40, color="#ffd23f"),
      lambda t0: ic("house", rt(s(47)), 200, -600, 120), lambda t0: tag("MAISON", rt(s(47)), x=200, y=-470, size=40, color="#ffc4dc"),
      lambda t0: ic("building", rt(s(49)), -200, -330, 110), lambda t0: tag("APPARTEMENT", rt(s(49)), x=-200, y=-200, size=40, color="#a8e6ff"),
      lambda t0: ic("shop", rt(s(53)), 200, -330, 110), lambda t0: tag("COMMERCE", rt(s(54)), x=200, y=-200, size=40, color="#9be7a8")],
     fx=[lambda t0: {"type": "punch", "at": rt(s(54)), "amt": 0.05}], setOpts=DISC(PEACH), lift=300)

# Et cette situation concerne certains Algériens installés en France,
shot(55, 64, "disc", push(view(0, 0, 1500), view(0, 0, 1380)),
     [K(0, 345, pose=[[0, "idle"], [0.9, "hips"]], expr="happy"),
      lambda t0: A("prof", -270, 330, path=[[0, [-800, 330]], [1.0, [-270, 330]]], pose=[[0, "idle"], [1.1, "wave"]], app={"glasses": False, "shirt": "#2e9e4f", "design": "plaid"}, expr="happy", look=0.4),
      lambda t0: A("mere_karim", 270, 330, path=[[0.2, [800, 330]], [1.2, [270, 330]]], pose=[[0, "idle"], [1.3, "cross"]], expr="sweet", look=-0.4)],
     [lambda t0: tag("CERTAINS ALGÉRIENS", rt(s(59)), y=-780, color="#9be7a8", size=54),
      lambda t0: {"type": "flagcard", "country": "fr", "x": 0, "y": -620, "in": rt(s(62)), "w": 150, "float": 8}],
     fx=[lambda t0: {"type": "ring", "at": rt(s(60)), "x": 0, "y": -500}], setOpts=DISC(MINT), trans="whip", lift=170)
# qui préfèrent construire quelque chose dans leur pays d'origine
shot(64, 73, "disc", JOM,
     [lambda t0: K(pose=[[0, "think"], [rt(s(66)), "holdUp"], [rt(s(70)), "hips"]], holdItems={"R": "phone"}, expr=[[0, "neutral"], [rt(s(66)), "happy"], [rt(s(70)), "proud"]], look=[[0, 0], [rt(s(66)), 0.5]])],
     [lambda t0: ic("crane", rt(s(66)), 200, -600, 140),
      lambda t0: fly("house", rt(s(68)), [200, -1000], [-180, -560], 0.5, 120),
      lambda t0: tag("CONSTRUIRE", rt(s(66)), y=-760, color="#ffd23f", size=54)], setOpts=DISC(VAN), lift=300)
# plutôt que de consacrer toutes leurs économies à leur vie française.
shot(73, 84, "disc", JOM,
     [lambda t0: K(pose=[[0, "explain"], [rt(s(79)), "shrug"]], expr=[[0, "neutral"], [rt(s(79)), "awkward"]], look=[[0, 0], [rt(s(76)), -0.6], [rt(s(80)), 0.6], [rt(s(82)), -0.6]])],
     [lambda t0: {"type": "flagcard", "country": "fr", "x": -210, "y": -560, "in": 0.1, "w": 170, "float": 8},
      lambda t0: {"type": "flagcard", "country": "dz", "x": 210, "y": -560, "in": 0.3, "w": 170, "float": 8},
      lambda t0: tag("VIE FRANÇAISE", rt(s(82)), x=-210, y=-420, size=36, color="#a8e6ff"),
      lambda t0: ic("piggy", rt(s(79)), 210, -330, 100)]
     + coins_to(rt(s(77)), [-210, -400], [210, -420], 4, 70),
     setOpts=DISC(LAV), lift=300)

# Mais qu'est-ce qui explique cette volonté d'investir à des milliers de kilomètres de chez soi ?
shot(84, 99, "burst", NEURO,
     [lambda t0: A("neuro", 0, 80, pose=[[0, "shrug"], [rt(s(87)), "think"], [rt(s(95)), "pointUp"]], expr=[[0, "confused"], [rt(s(95)), "smug"]],
                   look=[[0, 0.3], [rt(s(87)), -0.3]], talk=[[0.1, 0.9]])],
     [{"type": "sym", "kind": "?", "x": -150, "y": -330, "in": 0.2, "size": 100, "float": 16},
      lambda t0: fly("plane", rt(s(93)), [-700, -520], [700, -600], 1.4, 120),
      lambda t0: ic("pin", rt(s(95)), 150, -330, 90),
      lambda t0: tag("DES MILLIERS DE KM", rt(s(94)), y=-500, color="#ffd23f", size=50)], setOpts=BURST, trans="whip")

# ---------------- RAISON 1 : les racines ----------------
shot(99, 104, "disc", JOM, [lambda t0: K(pose=[[0, "pointUp"], [rt(s(102)), "explain"]], expr="happy")],
     [num(1), lambda t0: tag("L'ATTACHEMENT AUX RACINES", rt(s(101)), y=-720, size=46), lambda t0: ks("heart", rt(s(103)), 160, -90, 100)],
     fx=[{"type": "ring", "at": 0.12, "x": -175, "y": -420}, speed()], setOpts=DISC(ROSE), trans="whip", lift=300)
# Même après plusieurs années en France, certains gardent un lien très fort avec leur ville, leur famille et leur environnement d'origine.
shot(104, 125, "disc", DUOA,
     [lambda t0: K(-190, 340, path=[[0, [-560, 340]], [1.2, [-190, 340]]], pose=[[0, "idle"], [rt(s(113)), "waveBoth"], [rt(s(120)), "cheer"]],
                   expr=[[0, "neutral"], [rt(s(113)), "joy"]], look=0.6, hop=[[rt(s(120)), rt(s(120)) + 0.5]]),
      lambda t0: A("mere_karim", 200, 340, pose=[[0, "idle"], [rt(s(113)), "waveBoth"], [rt(s(121)), "hips"]], expr=[[0, "sweet"], [rt(s(113)), "joy"]], look=-0.6)],
     [lambda t0: {"type": "days", "x": 0, "y": -880, "n": 6, "gap": 90, "tickFrom": rt(s(106)), "tickEvery": 0.15, "in": rt(s(105))},
      lambda t0: tag("UN LIEN TRÈS FORT", rt(s(113)), y=-740, color="#ffc4dc", size=50),
      lambda t0: ic("house", rt(s(118)), -230, -560, 100), lambda t0: tag("SA VILLE", rt(s(118)), x=-230, y=-450, size=36, color="#a8e6ff"),
      lambda t0: ic("family", rt(s(120)), 230, -560, 100), lambda t0: tag("SA FAMILLE", rt(s(120)), x=230, y=-450, size=36, color="#ffd23f"),
      lambda t0: {"type": "sym", "kind": "heart", "x": 0, "y": -330, "in": rt(s(115)), "size": 110, "float": 10}], setOpts=DISC(PEACH), lift=330)
# Posséder une maison en Algérie représente parfois bien plus qu'un simple investissement.
shot(125, 137, "disc", JOC,
     [lambda t0: K(pose=[[0, "idle"], [rt(s(126)), "holdUp"], [rt(s(132)), "hips"]], expr=[[0, "happy"], [rt(s(132)), "sweet"]], look=[[0, 0], [rt(s(127)), 0.4]])],
     [lambda t0: ic("key", rt(s(126)), 200, -470, 110),
      lambda t0: ic("house", rt(s(127)), -200, -470, 110),
      lambda t0: {"type": "flagcard", "country": "dz", "x": -200, "y": -270, "in": rt(s(129)), "w": 120, "float": 6},
      lambda t0: ks("heart", rt(s(132)), 0, -230, 110),
      lambda t0: low("BIEN PLUS QU'UN INVESTISSEMENT", rt(s(132)), size=36, y=260, color="#ffc4dc")], setOpts=DISC(MINT), lift=330)

# ---------------- RAISON 2 : préparer l'avenir ----------------
shot(137, 141, "disc", JOM, [lambda t0: K(pose=[[0, "pointUp"], [rt(s(139)), "think"]], expr="neutral")],
     [num(2), lambda t0: tag("PRÉPARER L'AVENIR", rt(s(139)), y=-720, size=52), lambda t0: ic("stairs", rt(s(140)), 200, -560, 110)],
     fx=[{"type": "ring", "at": 0.12, "x": -175, "y": -420}, speed()], setOpts=DISC(SKY), trans="whip", lift=300)
# Certains imaginent déjà leur retraite en Algérie.
shot(141, 148, "disc", JOC,
     [lambda t0: K(pose=[[0, "think"], [rt(s(145)), "relaxed"]], expr=[[0, "neutral"], [rt(s(145)), "sweet"]], look=0.3)],
     [lambda t0: {"type": "thought", "text": "Ma retraite...", "attach": "karim", "dx": 150, "dy": -190, "in": rt(s(142)), "size": 38, "w": 300, "h": 170, "z": 9e5},
      lambda t0: ic("sunset", rt(s(145)), -200, -470, 120),
      lambda t0: low("LA RETRAITE AU PAYS", rt(s(145)), size=46, y=260, color="#ffd23f")], setOpts=DISC(VAN), lift=330)
# Ils préfèrent donc commencer à construire un patrimoine maintenant, en espérant pouvoir en profiter plus tard.
shot(148, 164, "disc", JOM,
     [lambda t0: K(pose=[[0, "explain"], [rt(s(153)), "holdUp"], [rt(s(161)), "hips"]], holdItems=[[0, None], [rt(s(153)), {"R": "bills"}]],
                   expr=[[0, "neutral"], [rt(s(153)), "happy"], [rt(s(161)), "proud"]], look=[[0, 0], [rt(s(153)), 0.5], [rt(s(161)), 0]])],
     [lambda t0: ic("crane", rt(s(152)), 200, -330, 120),
      lambda t0: fly("plot", rt(s(153)), [200, -1100], [-200, -600], 0.4, 100), lambda t0: fly("house", rt(s(155)), [-200, -1100], [-200, -400], 0.4, 100),
      lambda t0: tag("UN PATRIMOINE", rt(s(155)), y=-760, size=52, color="#9be7a8"),
      {"type": "bigclock", "x": 200, "y": -620, "r": 70, "speed": 4, "z": 9e5, "in": 0.2},
      lambda t0: tag("PLUS TARD", rt(s(162)), y=330, size=46, color="#ffd23f")],
     fx=[lambda t0: {"type": "confetti", "from": rt(s(161)), "n": 40}], setOpts=DISC(MINT), lift=300)

# ---------------- RAISON 3 : les opportunités ----------------
shot(164, 168, "disc", JOM, [lambda t0: K(pose=[[0, "pointUp"], [rt(s(167)), "cheer"]], expr=[[0, "neutral"], [rt(s(167)), "excited"]], hop=[[rt(s(167)), rt(s(167)) + 0.5]])],
     [num(3), lambda t0: tag("LES OPPORTUNITÉS", rt(s(166)), y=-720, size=54), lambda t0: ks("sparkle", rt(s(167)), 160, -120, 90)],
     fx=[{"type": "ring", "at": 0.12, "x": -175, "y": -420}, speed()], setOpts=DISC(VAN), trans="whip", lift=300)
# Selon les projets et les régions, certains pensent pouvoir développer une activité commerciale
shot(168, 181, "disc", JOM,
     [lambda t0: K(pose=[[0, "think"], [rt(s(173)), "pointL"], [rt(s(177)), "explain"], [rt(s(180)), "hips"]], expr=[[0, "neutral"], [rt(s(177)), "happy"], [rt(s(180)), "proud"]],
                   look=[[0, 0.3], [rt(s(173)), -0.6], [rt(s(177)), 0.5]])],
     [lambda t0: ic("docs", rt(s(170)), 200, -600, 100),
      lambda t0: ic("pin", rt(s(173)), -200, -600, 110), lambda t0: tag("RÉGIONS", rt(s(173)), x=-200, y=-470, size=38, color="#a8e6ff"),
      lambda t0: fly("shop", rt(s(178)), [700, -330], [200, -330], 0.4, 120), lambda t0: tag("ACTIVITÉ COMMERCIALE", rt(s(180)), y=330, size=42, color="#9be7a8")],
     setOpts=DISC(PEACH), lift=300)
# ou acheter un bien immobilier à un coût différent de celui qu'ils connaissent en France.
shot(181, 196, "disc", JOM,
     [lambda t0: K(pose=[[0, "holdOut"], [rt(s(188)), "think"], [rt(s(193)), "shrug"]], holdItems=[[0, {"R": "bills"}], [rt(s(188)), None]],
                   expr=[[0, "happy"], [rt(s(188)), "neutral"], [rt(s(193)), "smug"]], look=[[0, 0.5], [rt(s(188)), -0.6], [rt(s(193)), 0.6]])],
     [lambda t0: ic("key", rt(s(184)), 0, -640, 100), lambda t0: tag("BIEN IMMOBILIER", rt(s(185)), y=-760, size=46, color="#ffd23f"),
      lambda t0: {"type": "flagcard", "country": "dz", "x": -210, "y": -470, "in": rt(s(188)), "w": 150, "float": 8},
      lambda t0: ic("coin", rt(s(189)), -210, -260, 80),
      lambda t0: {"type": "flagcard", "country": "fr", "x": 210, "y": -470, "in": rt(s(193)), "w": 150, "float": 8},
      lambda t0: ic("coin", rt(s(194)), 170, -260, 80), lambda t0: ic("coin", rt(s(194)) + 0.12, 250, -260, 80), lambda t0: ic("coin", rt(s(194)) + 0.24, 210, -340, 80),
      lambda t0: tag("COÛT DIFFÉRENT", rt(s(189)), y=330, size=46, color="#a8e6ff")], setOpts=DISC(SKY), lift=300)

# ---------------- LES RISQUES ----------------
# Mais investir à distance comporte aussi des risques :
shot(196, 204, "spot", push(view(0, 20, 1350), view(0, 0, 1050)),
     [lambda t0: K(pose=[[0, "idle"], [rt(s(203)), "face"]], expr=[[0, "neutral"], [rt(s(199)), "worried"], [rt(s(203)), "shock"]], tremble=[[rt(s(203)), rt(s(203)) + 0.5]])],
     [lambda t0: fly("plane", rt(s(198)), [-700, -500], [700, -560], 1.2, 100),
      lambda t0: ic("warning", rt(s(203)), 0, -560, 130),
      lambda t0: tag("DES RISQUES", rt(s(203)), y=-780, size=56, color="#ff8f8f")],
     fx=[lambda t0: {"type": "ring", "at": rt(s(203)), "x": 0, "y": -500}, lambda t0: {"type": "shake", "from": rt(s(203)), "to": rt(s(203)) + 0.3, "amt": 5}],
     setOpts={"x": 0}, trans="whip", lift=300)
# travaux mal suivis, problèmes administratifs et difficultés de confiance.
shot(204, 213, "disc", JOM,
     [lambda t0: K(pose=[[0, "face"], [rt(s(207)), "shrug"], [rt(s(210)), "cross"]], expr=[[0, "worried"], [rt(s(207)), "annoyed"], [rt(s(210)), "sad"]],
                   look=[[0, -0.6], [rt(s(207)), 0.6], [rt(s(210)), 0]], tremble=[[rt(s(212)), rt(s(212)) + 0.5]])],
     [lambda t0: ic("crane", rt(s(204)), -200, -600, 110), lambda t0: {"type": "sym", "kind": "cross", "x": -200, "y": -640, "in": rt(s(206)), "size": 100},
      lambda t0: tag("TRAVAUX", rt(s(205)), x=-200, y=-470, size=38, color="#ffd23f"),
      lambda t0: ic("docs", rt(s(207)), 200, -600, 110), lambda t0: tag("ADMINISTRATIF", rt(s(208)), x=200, y=-470, size=38, color="#a8e6ff"),
      lambda t0: ic("handshake", rt(s(210)), 0, -330, 110), lambda t0: {"type": "sym", "kind": "?", "x": 140, "y": -380, "in": rt(s(212)), "size": 90},
      lambda t0: tag("CONFIANCE ?", rt(s(212)), y=330, size=46, color="#ff8f8f")],
     fx=[lambda t0: {"type": "punch", "at": rt(s(212)), "amt": 0.05}], setOpts=DISC(LAV), lift=300)

# ---------------- QUESTION FINALE ----------------
shot(213, 225, "burst", NEURO,
     [lambda t0: A("neuro", 0, 80, pose=[[0, "pointUp"], [rt(s(217)), "think"], [rt(s(222)), "point"]], expr=[[0, "smug"], [rt(s(217)), "confused"]], look=0.2, talk=[[0.1, 1.0]])],
     [lambda t0: tag("ALORS ?", rt(s(213)), y=-500, color="#ffd23f", size=60),
      lambda t0: {"type": "flagcard", "country": "dz", "x": -140, "y": -330, "in": rt(s(217)), "w": 110, "float": 8},
      lambda t0: {"type": "flagcard", "country": "fr", "x": 140, "y": -330, "in": rt(s(222)), "w": 110, "float": 8}], setOpts=BURST, trans="whip")
shot(225, 231, "disc", JOM,
     [lambda t0: K(pose=[[0, "idle"], [rt(s(226)), "cheer"]], expr=[[0, "neutral"], [rt(s(226)), "joy"]], hop=[[rt(s(226)), rt(s(226)) + 0.5]])],
     [lambda t0: {"type": "rays", "attach": "karim", "dy": 0, "in": rt(s(226)), "z": -100, "s": 1.2},
      lambda t0: ic("stairs", rt(s(227)), 200, -600, 130), lambda t0: ks("check", rt(s(227)), -170, -90, 110),
      lambda t0: tag("EXCELLENTE STRATÉGIE ?", rt(s(226)), y=-760, color="#9be7a8", size=48)],
     fx=[lambda t0: {"type": "confetti", "from": rt(s(227)), "n": 40}], setOpts=DISC(MINT), lift=300)
shot(231, None, "disc", JOM,
     [lambda t0: K(pose=[[0, "think"], [rt(s(235)), "shrug"]], expr=[[0, "worried"], [rt(s(235)), "awkward"]], tremble=[[rt(s(236)), rt(s(236)) + 0.5]])],
     [lambda t0: ic("warning", rt(s(234)), -200, -600, 130),
      lambda t0: ks("?", rt(s(236)), 160, -90, 120),
      lambda t0: tag("TROP RISQUÉE ?", rt(s(235)), y=-760, color="#ff8f8f", size=56)],
     fx=[lambda t0: {"type": "vignette", "color": "rgba(20,20,60,0.35)"}], setOpts=DISC(PEACH), lift=300)

KEY = [2, 6, 11, 19, 26, 43, 45, 47, 49, 54, 60, 66, 79, 83, 93, 95, 103, 115, 120, 127, 136, 140, 145, 155, 163, 167, 180, 185, 189, 203, 206, 208, 212, 226, 227, 236]

for i in range(1, len(SHOTS)):
    SHOTS[i - 1]["t1"] = SHOTS[i]["t0"]
SHOTS[-1]["t1"] = DUR
tl = {"duration": DUR, "cast": cast, "shots": SHOTS, "cutPop": 0.045,
      "captions": captions(V.w, DUR, keywords=KEY), "captionStyle": {"y": 0.635, "size": 68, "outline": 9, "hl": "#ffd23f"}}
json.dump(tl, open(os.path.join(HERE, "work", "timeline.json"), "w"), ensure_ascii=False, indent=0)
print(f"{len(SHOTS)} shots, {len(tl['captions'])} captions, {DUR}s; avg shot {DUR / len(SHOTS):.2f}s")
