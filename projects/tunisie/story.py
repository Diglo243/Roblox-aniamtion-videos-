"""« Diaspora congolaise et nettoyage en France » (DA v2, drapeau RDC en fond) : storyboard 2D synced on the voice-over.
Run: python3 projects/tunisie/story.py  -> projects/tunisie/work/timeline.json"""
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


GRP = push(view(0, 0, 1500), view(0, 0, 1380))
TN = "tn"


def Y(x=0, y=340, age=None, **kw):
    return A("yassine", x, y, age=age, **kw) if age else A("yassine", x, y, **kw)


def wic(kind, x, y, size, t_in=0.0, **kw):  # icon in world space (on the table)
    d = {"type": "icon", "kind": kind, "x": x, "y": y, "in": t_in, "size": size, "world": True, "z": 450}
    d.update(kw)
    return d


def hosp(baby_expr="sweet", mom_expr="happy", mom_pose="hold"):
    return [A("mere_karim", 60, 262, pose=mom_pose, expr=mom_expr, look=0.3),
            A("yassine", 30, 168, age="baby", s=0.9, expr=baby_expr, app={"age": "baby", "hair": {"style": "babytuft", "color": "#1b1410"}, "shirt": "#ffffff"}, z=305)]


BED = [{"type": "hospitalBed", "x": 150, "y": 300, "z": 200}, {"type": "bedBlanket", "x": 150, "y": 300, "z": 320, "color": "#ffb3b3"}]
WFLAG = {"type": "wallflag", "country": TN, "x": -190, "y": -620, "w": 330, "z": -900}
TABLE = {"type": "table", "x": 0, "y": 470, "w": 820, "h": 200, "cloth": "#ff9ec4", "z": 400}

# ---------------- INTRO : maternité, drapeau tunisien au mur ----------------
# Pourquoi c'est horrible de naître tunisien. Tu nais en Tunisie et dès la maternité
shot(0, 14, "hospital", push(view(-40, -100, 1400), view(-20, -100, 1250)),
     [lambda t0: hosp(baby_expr=[[0, "sleep"], [rt(s(7)), "joy"]], mom_expr=[[0, "sweet"], [rt(s(9)), "joy"]])[0],
      lambda t0: hosp(baby_expr=[[0, "sleep"], [rt(s(7)), "joy"]])[1]],
     [WFLAG] + BED + [lambda t0: tag("NAÎTRE TUNISIEN", rt(s(4)), y=-300, size=52, color="#ff8f8f", trot=-0.04),
      lambda t0: {"type": "sym", "kind": "heart", "x": 200, "y": -250, "in": rt(s(7)), "size": 90, "float": 10},
      lambda t0: tag("LA MATERNITÉ", rt(s(13)), x=-60, y=-330, size=40, color="#a8e6ff")],
     fx=[lambda t0: {"type": "punch", "at": rt(s(7)), "amt": 0.05}], setOpts={"night": False, "noCal": True})
# toute la famille veut savoir à qui tu ressembles.
shot(14, 23, "hospital", push(view(-40, -200, 1750), view(-20, -200, 1620)),
     hosp(mom_expr="happy") + [
      lambda t0: A("papa_tn", -250, 330, path=[[0, [-900, 330]], [0.9, [-250, 330]]], pose=[[0, "idle"], [1.0, "think"]], expr="happy", look=0.6),
      lambda t0: A("mamie_tn", -440, 330, path=[[0.2, [-1100, 330]], [1.1, [-440, 330]]], pose=[[0, "idle"], [1.2, "hips"]], expr="sweet", look=0.6),
      lambda t0: A("tata_tn", 400, 330, path=[[0.3, [1000, 330]], [1.2, [400, 330]]], pose=[[0, "idle"], [1.3, "clap"]], expr="excited", look=-0.6)],
     [WFLAG] + BED + [lambda t0: {"type": "sym", "kind": "?", "x": -250, "y": -300, "in": rt(s(19)), "size": 80, "float": 10},
      lambda t0: {"type": "sym", "kind": "?", "x": -440, "y": -300, "in": rt(s(20)), "size": 80, "float": 10},
      lambda t0: {"type": "sym", "kind": "?", "x": 400, "y": -300, "in": rt(s(21)), "size": 80, "float": 10},
      lambda t0: tag("À QUI IL RESSEMBLE ?", rt(s(19)), y=-800, size=50, color="#ffd23f")], setOpts={"noCal": True})

# Ton père dit que tu as son nez.
shot(23, 31, "disc", JOC,
     [lambda t0: A("papa_tn", 0, 340, pose=[[0, "explain"], [rt(s(28)), "face"], [rt(s(30)), "hips"]], expr=[[0, "happy"], [rt(s(28)), "proud"], [rt(s(30)), "smug"]],
                   look=[[0, 0], [rt(s(30)), 0.4]], talk=[[0.2, 1.6]])],
     [lambda t0: sym("!", rt(s(30)), 160, -120, 100, attach="papa_tn"),
      lambda t0: low("SON NEZ !", rt(s(30)), size=54, y=260, color="#ffd23f")],
     fx=[lambda t0: {"type": "punch", "at": rt(s(30)), "amt": 0.05}], setOpts=DISC(SKY), trans="whip", lift=330)
# Ta grand-mère répond que non, tu as surtout le caractère de ta mère.
shot(31, 44, "disc", DUOA,
     [lambda t0: A("mamie_tn", -190, 340, pose=[[0, "hips"], [rt(s(35)), "cross"], [rt(s(39)), "point"]], expr=[[0, "neutral"], [rt(s(35)), "annoyed"], [rt(s(39)), "smug"]], look=0.6, talk=[[rt(s(33)), rt(s(43))]]),
      lambda t0: A("mere_karim", 200, 340, pose=[[0, "idle"], [rt(s(41)), "hips"]], expr=[[0, "neutral"], [rt(s(41)), "smug"]], look=-0.6)],
     [lambda t0: bb("Non !", rt(s(35)), "mamie_tn", 60, -170, out=rt(s(38))),
      lambda t0: ic("bolt", rt(s(40)), 200, -560, 90),
      lambda t0: tag("LE CARACTÈRE DE MAMAN", rt(s(40)), y=-760, size=44, color="#ffc4dc")],
     fx=[lambda t0: {"type": "ring", "at": rt(s(35)), "x": -190, "y": -420}], setOpts=DISC(ROSE), lift=330)

# ---------------- 4 ANS : le repas ----------------
# À 4 ans, tu comprends déjà qu'un repas de famille ne dure jamais une heure.
shot(44, 59, "living", push(view(0, -40, 1350), view(0, -60, 1220)),
     [lambda t0: A("papa_tn", -260, 330, pose=[[0, "explain"], [rt(s(54)), "laugh"]], expr=[[0, "happy"], [rt(s(54)), "laugh"]], look=0.5, talk=[[0.5, 3.0]]),
      lambda t0: A("tata_tn", 260, 330, pose=[[0, "explain"], [rt(s(53)), "laugh"]], expr=[[0, "joy"], [rt(s(53)), "laugh"]], look=-0.5, talk=[[1.0, 3.5]]),
      lambda t0: Y(0, 360, "kid", pose=[[0, "idle"], [rt(s(55)), "face"]], expr=[[0, "neutral"], [rt(s(55)), "tired"]], look=[[0, -0.5], [rt(s(51)), 0.5], [rt(s(55)), 0]])],
     [TABLE, wic("couscous", -200, 280, 140), wic("salad", 200, 285, 110),
      {"type": "bigclock", "x": 0, "y": -560, "r": 60, "speed": 14, "z": 9e5, "in": 0.2},
      lambda t0: tag("À 4 ANS", rt(s(45)), y=-720, size=58, color="#ffd23f"),
      lambda t0: low("JAMAIS 1 HEURE", rt(s(56)), size=48, y=330, color="#ff8f8f")],
     fx=[lambda t0: {"type": "punch", "at": rt(s(56)), "amt": 0.05}], setOpts={}, trans="whip")
# Tu demandes juste un peu de pâtes, on te sert du couscous,
shot(59, 71, "disc", push(view(0, 80, 900), view(0, 70, 820)),
     [lambda t0: Y(0, 340, "kid", pose=[[0, "idle"], [rt(s(60)), "think"], [rt(s(68)), "face"]], expr=[[0, "neutral"], [rt(s(60)), "sweet"], [rt(s(68)), "shock"]],
                   look=[[0, 0.3], [rt(s(68)), -0.3]], tremble=[[rt(s(70)), rt(s(70)) + 0.5]])],
     [lambda t0: {"type": "thought", "text": "Un peu de pâtes...", "attach": "yassine", "dx": 140, "dy": -170, "in": rt(s(61)), "size": 34, "w": 300, "h": 160, "z": 9e5, "out": rt(s(68))},
      lambda t0: ic("pasta", rt(s(64)), 150, -330, 80, out=rt(s(68))),
      lambda t0: fly("couscous", rt(s(68)), [700, -300], [-130, -300], 0.4, 140),
      lambda t0: low("DU COUSCOUS", rt(s(70)), size=50, y=300, color="#ffd23f")],
     fx=[lambda t0: {"type": "shake", "from": rt(s(70)), "to": rt(s(70)) + 0.3, "amt": 5}], setOpts=DISC(VAN), lift=300)
# puis quelqu'un ajoute de la salade méchouia.
shot(71, 78, "disc", push(view(0, 80, 900), view(0, 70, 820)),
     [lambda t0: Y(0, 340, "kid", pose=[[0, "face"], [rt(s(76)), "shrug"]], expr=[[0, "shock"], [rt(s(76)), "desperate"]], look=[[0, -0.3], [rt(s(76)), 0.4]])],
     [ic("couscous", 0.0, -130, -300, 140),
      lambda t0: fly("salad", rt(s(73)), [-700, -500], [130, -330], 0.4, 120),
      lambda t0: tag("+ MÉCHOUIA", rt(s(76)), y=-560, size=54, color="#ff8f8f")],
     fx=[lambda t0: {"type": "ring", "at": rt(s(76)), "x": 130, "y": -300}], setOpts=DISC(PEACH), lift=300)
# Tu dis que tu n'as plus faim. Ta tante te répond : goûte seulement.
shot(78, 91, "disc", DUOA,
     [lambda t0: Y(-170, 340, "kid", pose=[[0, "cross"], [rt(s(89)), "face"]], expr=[[0, "annoyed"], [rt(s(89)), "desperate"]], look=0.6, talk=[[rt(s(79)), rt(s(84))]]),
      lambda t0: A("tata_tn", 200, 340, pose=[[0, "idle"], [rt(s(86)), "holdOut"]], expr=[[0, "sweet"], [rt(s(86)), "smug"]], look=-0.6, talk=[[rt(s(88)), rt(s(90))]])],
     [lambda t0: bb("J'ai plus faim !", rt(s(80)), "yassine", 60, -150, out=rt(s(87))),
      lambda t0: bb("Goûte seulement !", rt(s(88)), "tata_tn", -60, -170),
      lambda t0: fly("couscous", rt(s(87)), [200, -300], [40, -360], 0.4, 100)],
     fx=[lambda t0: {"type": "punch", "at": rt(s(89)), "amt": 0.05}], setOpts=DISC(MINT), lift=330)

# ---------------- L'ÉCOLE : les langues ----------------
shot(91, 101, "classroom", push(view(0, -40, 1300), view(0, -50, 1180)),
     [lambda t0: Y(0, 340, "kid", pose=[[0, "raise"], [rt(s(96)), "pointL"], [rt(s(97)), "point"], [rt(s(100)), "cheer"]], expr=[[0, "happy"], [rt(s(100)), "joy"]],
                   look=[[0, 0], [rt(s(96)), -0.6], [rt(s(97)), 0.6], [rt(s(100)), 0]], hop=[[rt(s(100)), rt(s(100)) + 0.5]])],
     [lambda t0: ic("abc", rt(s(94)), 0, -620, 100),
      lambda t0: tag("FRANÇAIS", rt(s(96)), x=-200, y=-450, size=40, color="#a8e6ff"),
      lambda t0: tag("ARABE", rt(s(97)), x=200, y=-450, size=40, color="#9be7a8"),
      lambda t0: tag("ANGLAIS", rt(s(100)), y=-330, size=40, color="#ffc4dc")],
     setOpts={}, trans="whip", lift=200)
# Mais à la maison, tu mélanges tout dans la même phrase.
shot(101, 112, "disc", push(view(0, 80, 900), view(0, 70, 820)),
     [lambda t0: Y(0, 340, "kid", pose=[[0, "explain"], [rt(s(106)), "shrug"], [rt(s(110)), "laugh"]], expr=[[0, "happy"], [rt(s(106)), "smug"], [rt(s(110)), "laugh"]], talk=[[0.2, 2.6]])],
     [lambda t0: bb("Labes ? Okay, chnowa ?", rt(s(104)), "yassine", 60, -150, size=34),
      lambda t0: ic("speech", rt(s(106)), -150, -330, 80), lambda t0: ic("speech", rt(s(107)), 150, -330, 80, color="#c7a6ff"),
      lambda t0: low("TOUT MÉLANGÉ", rt(s(107)), size=50, y=300, color="#ffd23f")],
     setOpts=DISC(LAV), lift=300)
# Ton père te reprend, puis il fait pareil au téléphone.
shot(112, 122, "disc", DUOA,
     [lambda t0: A("papa_tn", 190, 340, holdItems=[[0, None], [rt(s(117)), {"R": "phone"}]], pose=[[0, "point"], [rt(s(117)), "phone"], [rt(s(120)), "laugh"]],
                   expr=[[0, "annoyed"], [rt(s(117)), "happy"], [rt(s(120)), "laugh"]], look=-0.6, talk=[[0.2, 1.0], [rt(s(118)), rt(s(121)) + 0.5]]),
      lambda t0: Y(-190, 340, "kid", pose=[[0, "idle"], [rt(s(118)), "hips"]], expr=[[0, "sad"], [rt(s(118)), "deadpan"]], look=0.6)],
     [lambda t0: bb("Parle bien !", rt(s(113)), "papa_tn", -60, -170, out=rt(s(117))),
      lambda t0: bb("Allô ! Labes, okay !", rt(s(118)), "papa_tn", -60, -170, size=34),
      lambda t0: tag("PAREIL !", rt(s(119)), y=-760, size=56, color="#ff8f8f")],
     fx=[lambda t0: {"type": "punch", "at": rt(s(119)), "amt": 0.05}], setOpts=DISC(SKY), lift=330)

# ---------------- 12 ANS : le match ----------------
shot(122, 138, "living", push(view(0, -40, 1350), view(0, -60, 1220)),
     [lambda t0: Y(-220, 360, "preteen", pose=[[0, "idle"], [rt(s(128)), "fist"], [rt(s(134)), "cross"]], expr=[[0, "excited"], [rt(s(134)), "worried"]], look=0.4),
      lambda t0: A("papa_tn", 220, 340, pose=[[0, "idle"], [rt(s(130)), "fist"], [rt(s(134)), "face"]], expr=[[0, "excited"], [rt(s(134)), "worried"]], look=-0.4)],
     [lambda t0: ic("tv", rt(s(126)), 0, -430, 110),
      lambda t0: fc(TN, rt(s(130)), 200, -600, 120),
      lambda t0: tag("À 12 ANS", rt(s(123)), y=-640, size=54, color="#ffd23f"),
      lambda t0: tag("AIGLES DE CARTHAGE", rt(s(132)), y=-320, size=40, color="#ff8f8f"),
      lambda t0: low("SILENCE...", rt(s(136)), size=50, y=300, color="#a8e6ff")],
     fx=[lambda t0: {"type": "vignette", "color": "rgba(20,20,60,0.0)"}], setOpts={}, trans="whip", lift=0)
# Même ton oncle, qui ne connaît pas les règles, donne des conseils à l'arbitre.
shot(138, 152, "disc", JOC,
     [lambda t0: A("oncle_tn", 0, 340, pose=[[0, "idle"], [rt(s(143)), "shrug"], [rt(s(147)), "point"], [rt(s(150)), "fist"]], expr=[[0, "neutral"], [rt(s(143)), "confused"], [rt(s(147)), "angry"]],
                   look=[[0, 0], [rt(s(147)), 0.5]], talk=[[rt(s(147)), rt(s(151)) + 0.6]], tremble=[[rt(s(150)), rt(s(150)) + 0.5]])],
     [lambda t0: sym("?", rt(s(144)), 160, -120, 90, attach="oncle_tn", out=rt(s(147))),
      lambda t0: tag("LES RÈGLES ?", rt(s(145)), y=-560, size=46, color="#c7a6ff"),
      lambda t0: bb("Arbitre ! Siffle !", rt(s(148)), "oncle_tn", 60, -170),
      lambda t0: ic("tv", rt(s(149)), -150, -430, 90)],
     fx=[lambda t0: {"type": "shake", "from": rt(s(150)), "to": rt(s(150)) + 0.3, "amt": 5}], setOpts=DISC(MINT), lift=330)
# Quand la Tunisie gagne, tout le quartier le sait.
shot(152, 161, "playground", GRP,
     [lambda t0: Y(0, 345, "preteen", pose=[[0, "cheer"], [rt(s(157)), "waveBoth"]], expr="joy", hop=[[rt(s(155)), rt(s(155)) + 0.5], [rt(s(159)), rt(s(159)) + 0.5]]),
      lambda t0: A("oncle_tn", -280, 330, pose="cheer", expr="joy", hop=[[rt(s(156)), rt(s(156)) + 0.5]]),
      lambda t0: A("tata_tn", 280, 330, pose=[[0, "clap"], [rt(s(158)), "cheer"]], expr="joy", hop=[[rt(s(158)), rt(s(158)) + 0.5]])],
     [lambda t0: fc(TN, rt(s(154)), 0, -620, 170),
      lambda t0: tag("VICTOIRE !", rt(s(155)), y=-780, size=60, color="#9be7a8"),
      lambda t0: low("TOUT LE QUARTIER", rt(s(158)), size=46, y=330, color="#ffd23f")],
     fx=[lambda t0: {"type": "confetti", "from": rt(s(155)), "n": 60}, lambda t0: {"type": "ring", "at": rt(s(155)), "x": 0, "y": -560}],
     setOpts={}, lift=170)
# Quand elle perd, personne ne veut parler pendant le dîner.
shot(161, 171, "living", push(view(0, -40, 1350), view(0, -60, 1220)),
     [lambda t0: A("papa_tn", -260, 330, pose=[[0, "cross"], [rt(s(166)), "face"]], expr=[[0, "sad"], [rt(s(166)), "teary"]], look=0.3),
      lambda t0: A("oncle_tn", 260, 330, pose=[[0, "face"], [rt(s(167)), "cross"]], expr=[[0, "desperate"], [rt(s(167)), "sad"]], look=-0.3),
      lambda t0: Y(0, 360, "preteen", pose=[[0, "idle"], [rt(s(165)), "shrug"]], expr=[[0, "sad"], [rt(s(165)), "awkward"]], look=[[0, -0.4], [rt(s(167)), 0.4]])],
     [TABLE, wic("couscous", -200, 280, 140), wic("salad", 200, 285, 110),
      lambda t0: tag("DÉFAITE...", rt(s(163)), y=-560, size=56, color="#a8e6ff"),
      lambda t0: low("PERSONNE NE PARLE", rt(s(166)), size=44, y=330, color="#c7a6ff")],
     fx=[{"type": "vignette", "color": "rgba(20,20,60,0.4)"}], setOpts={})

# ---------------- 17 ANS : le départ ----------------
shot(171, 183, "disc", JOM,
     [lambda t0: Y(0, 340, "teen", pose=[[0, "idle"], [rt(s(175)), "pointUp"], [rt(s(179)), "hips"]], expr=[[0, "neutral"], [rt(s(175)), "excited"], [rt(s(179)), "proud"]],
                   look=[[0, 0], [rt(s(179)), 0.4]], talk=[[rt(s(174)), rt(s(182))]])],
     [lambda t0: tag("À 17 ANS", rt(s(172)), y=-760, size=58, color="#ffd23f"),
      lambda t0: ic("cap", rt(s(180)), -200, -500, 100),
      lambda t0: fly("plane", rt(s(181)), [-700, -620], [200, -560], 0.7, 110),
      lambda t0: low("ÉTUDIER À L'ÉTRANGER", rt(s(181)), size=42, y=330, color="#a8e6ff")],
     fx=[lambda t0: {"type": "punch", "at": rt(s(182)), "amt": 0.05}], setOpts=DISC(SKY), trans="whip", lift=300)
# Ta mère te demande qui va manger avec elle le dimanche.
shot(183, 194, "disc", JOC,
     [lambda t0: A("mere_karim", 0, 340, pose=[[0, "idle"], [rt(s(186)), "explain"], [rt(s(191)), "face"]], expr=[[0, "worried"], [rt(s(186)), "sad"], [rt(s(191)), "teary"]],
                   look=[[0, 0], [rt(s(189)), 0.4]], talk=[[rt(s(185)), rt(s(193))]], tremble=[[rt(s(193)), rt(s(193)) + 0.5]])],
     [lambda t0: bb("Et le dimanche ?!", rt(s(187)), "mere_karim", 60, -170),
      lambda t0: ic("couscous", rt(s(189)), -150, -430, 100),
      lambda t0: ic("calendar", rt(s(193)), 150, -430, 90),
      lambda t0: low("LE DIMANCHE", rt(s(193)), size=50, y=260, color="#ffc4dc")],
     setOpts=DISC(ROSE), lift=330)
# Ton père parle du prix du billet pour rentrer.
shot(194, 203, "disc", JOC,
     [lambda t0: A("papa_tn", 0, 340, holdItems=[[0, None], [rt(s(197)), {"R": "bills"}]], pose=[[0, "think"], [rt(s(197)), "holdOut"], [rt(s(201)), "shrug"]],
                   expr=[[0, "neutral"], [rt(s(197)), "worried"], [rt(s(201)), "shock"]], look=[[0, 0.3], [rt(s(200)), -0.4]], talk=[[rt(s(196)), rt(s(202))]])],
     [lambda t0: ic("ticket", rt(s(200)), -150, -450, 100),
      lambda t0: low("LE PRIX DU BILLET", rt(s(199)), size=48, y=260, color="#ff8f8f")]
     + coins_to(rt(s(200)), [0, -250], [-150, -450], 3, 60),
     fx=[lambda t0: {"type": "punch", "at": rt(s(201)), "amt": 0.05}], setOpts=DISC(VAN), lift=330)

# ---------------- DES ANNÉES PLUS TARD ----------------
shot(203, 210, "spot", push(view(0, 20, 1350), view(0, 0, 1100)),
     [lambda t0: Y(0, 340, path=[[0, [-250, 340]], [2.0, [60, 340]]], pose=[[0, "idle"], [rt(s(208)), "cross"]], expr=[[0, "neutral"], [rt(s(208)), "sad"]], look=0.3)],
     [lambda t0: tag("DES ANNÉES PLUS TARD", rt(s(204)), y=-760, size=46, color="#c7a6ff"),
      lambda t0: ic("plane", rt(s(208)), -200, -500, 90), lambda t0: ic("pin", rt(s(209)), 200, -500, 90)],
     fx=[{"type": "vignette", "color": "rgba(20,20,60,0.3)"}], setOpts={"x": 0}, trans="whip", lift=300)
# Tu entends quelqu'un parler tunisien dans la rue et tu te retournes.
shot(210, 222, "disc", DUOA,
     [lambda t0: Y(-190, 340, pose=[[0, "idle"], [rt(s(219)), "face"], [rt(s(221)), "waveBoth"]], expr=[[0, "neutral"], [rt(s(219)), "surprised"], [rt(s(221)), "joy"]],
                   look=[[0, -0.6], [rt(s(220)), 0.6]], hop=[[rt(s(221)), rt(s(221)) + 0.5]]),
      lambda t0: A("karim", 220, 340, path=[[0, [700, 340]], [1.0, [220, 340]]], pose=[[0, "phone"], [rt(s(221)), "wave"]], holdItems={"R": "phone"}, expr="happy", look=-0.6,
                   talk=[[rt(s(212)), rt(s(217))]])],
     [lambda t0: bb("Ya kho, labes ?", rt(s(213)), "karim", -60, -170),
      lambda t0: sym("!", rt(s(220)), 150, -120, 100, attach="yassine"),
      lambda t0: tag("DU TUNISIEN !", rt(s(214)), y=-760, size=52, color="#ff8f8f")],
     fx=[lambda t0: {"type": "ring", "at": rt(s(220)), "x": -190, "y": -420}], setOpts=DISC(VAN), lift=330)
# Tu appelles ta famille, tu demandes ce qu'il y a à manger,
shot(222, 234, "disc", JOM,
     [lambda t0: Y(0, 340, holdItems={"R": "phone"}, pose=[[0, "phone"], [rt(s(228)), "hips"]], expr=[[0, "joy"], [rt(s(228)), "happy"]],
                   look=[[0, 0.3], [rt(s(228)), -0.3]], talk=[[rt(s(226)), rt(s(233))]])],
     [lambda t0: ic("family", rt(s(225)), -200, -560, 110),
      lambda t0: bb("On mange quoi ?", rt(s(228)), "yassine", 60, -170)],
     setOpts=DISC(PEACH), trans="whip", lift=300)
# et ta mère répond : du couscous, comme d'habitude.
shot(234, 242, "disc", DUOA,
     [lambda t0: A("mere_karim", 200, 340, holdItems={"R": "phone"}, pose=[[0, "phone"], [rt(s(240)), "hips"]], expr=[[0, "sweet"], [rt(s(240)), "smug"]], look=-0.5, talk=[[rt(s(237)), rt(s(241))]]),
      lambda t0: Y(-190, 340, holdItems={"R": "phone"}, pose=[[0, "phone"], [rt(s(240)), "laugh"]], expr=[[0, "happy"], [rt(s(240)), "laugh"]], look=0.5)],
     [lambda t0: bb("Du couscous !", rt(s(238)), "mere_karim", -60, -170),
      lambda t0: fly("couscous", rt(s(239)), [0, -1000], [0, -420], 0.4, 130),
      lambda t0: tag("COMME D'HABITUDE", rt(s(240)), y=-760, size=48, color="#ffd23f")],
     fx=[lambda t0: {"type": "confetti", "from": rt(s(240)), "n": 40}, lambda t0: {"type": "ring", "at": rt(s(239)) + 0.4, "x": 0, "y": -380}], setOpts=DISC(MINT), lift=330)

# Et toi, tu es tunisien ou tu connais quelqu'un qui l'est ?
shot(242, None, "burst", NEURO,
     [lambda t0: A("neuro", 0, 80, pose=[[0, "point"], [rt(s(247)), "think"], [rt(s(250)), "waveBoth"]], expr=[[0, "smug"], [rt(s(247)), "happy"]], look=0.2, talk=[[0.1, 2.4]])],
     [lambda t0: tag("ET TOI ?", rt(s(242)), y=-500, color="#ffd23f", size=64),
      lambda t0: fc(TN, rt(s(246)), -140, -330, 120),
      lambda t0: ic("couscous", rt(s(250)), 150, -330, 80)], setOpts=BURST, trans="whip")

KEY = [2, 5, 9, 13, 22, 30, 35, 40, 43, 46, 58, 65, 70, 77, 84, 90, 96, 97, 100, 106, 111, 119, 121, 124, 128, 132, 137, 140, 146, 151, 155, 160, 163, 170, 173, 182, 189, 193, 200, 202, 206, 209, 214, 221, 233, 239, 241, 246, 252]

for i in range(1, len(SHOTS)):
    SHOTS[i - 1]["t1"] = SHOTS[i]["t0"]
SHOTS[-1]["t1"] = DUR
tl = {"duration": DUR, "cast": cast, "shots": SHOTS, "cutPop": 0.045,
      "captions": captions(V.w, DUR, keywords=KEY), "captionStyle": {"y": 0.635, "size": 68, "outline": 9, "hl": "#ffd23f"}}
json.dump(tl, open(os.path.join(HERE, "work", "timeline.json"), "w"), ensure_ascii=False, indent=0)
print(f"{len(SHOTS)} shots, {len(tl['captions'])} captions, {DUR}s; avg shot {DUR / len(SHOTS):.2f}s")
