"""« Diaspora congolaise et nettoyage en France » (DA v2, drapeau RDC en fond) : storyboard 2D synced on the voice-over.
Run: python3 projects/diaspora/story.py  -> projects/diaspora/work/timeline.json"""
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
FL = {"country": "cd"}                                # RD Congo flag behind every shot
FLD = {"country": "cd", "dim": "rgba(20,15,60,0.30)"}  # darker version for the serious / emotional beats
BURSTF = {"country": "cd", "dim": "rgba(25,20,70,0.40)"}
UNI = {"shirt": "#2f6db5", "design": "buttons", "collar": "#7fd0ff", "pants": "#253055", "shoes": "#2b2b3a"}
SUIT = {"shirt": "#ffffff", "design": "buttons", "collar": "#ffd23f", "pants": "#2a2a40", "shoes": "#2b2b3a"}
WIDE = push(view(0, -150, 1500), view(0, -150, 1400))
DUOA = push(view(0, -150, 1350), view(0, -150, 1250))
NEURO = push(view(0, -140, 900), view(0, -140, 820))
NIGHTOFF = {"night": True, "flag": "cd"}


def J(x=0, y=340, **kw):
    return A("jo", x, y, **kw)


def num(n, t_in=0.08, who="jo", dy=-30, dx=-165):
    return {"type": "num", "text": n, "attach": who, "dx": dx, "dy": dy, "in": t_in, "r": 105, "z": 9.6e5}


def low(text, t_in, color="#ffd23f", size=54, y=250, **kw):  # tag placed under the caption in medium shots
    return tag(text, t_in, y=y, color=color, size=size, **kw)


def mop(ex=None, **kw):
    return J(pose="hold", holdItems={"R": "mop"}, app=UNI, **kw)


# Pourquoi beaucoup de Congolais de la diaspora travaillent dans le nettoyage en France ?
shot(0, 13, "flag", MED, [mop(expr="confused", look=0.2)],
     [lambda t0: sym("?", rt(s(0)) + 0.1, 150, -80, 110, attach="jo"),
      lambda t0: low("DIASPORA CONGOLAISE", rt(s(3)), size=50),
      lambda t0: low("LE NETTOYAGE ?", rt(s(10)), color="#a8e6ff", y=360)], setOpts=FL)

# Tu arrives en France avec des rêves plein la tête. Tu imagines un bon salaire, un bureau, une belle carrière
shot(13, 23, "flag", WIDE,
     [lambda t0: J(0, 340, path=[[0, [-520, 340]], [1.6, [-60, 340]]], expr="joy", pose=[[0, "idle"], [1.7, "waveBoth"]])],
     [lambda t0: {"type": "suitcase", "path": [[0, [-400, 340]], [1.6, [60, 340]]], "z": 500},
      lambda t0: {"type": "flagcard", "country": "fr", "x": 230, "y": -560, "in": rt(s(15)), "w": 240},
      lambda t0: tag("BIENVENUE EN FRANCE", rt(s(16)), y=-740, color="#ffd23f", size=50)], setOpts=FL, trans="whip")
shot(23, 33, "flag", MED, [J(pose="think", expr="sweet", look=-0.3)],
     [lambda t0: {"type": "thought", "bulb": True, "attach": "jo", "dx": 140, "dy": -150, "in": 0.2, "w": 200, "h": 150},
      lambda t0: low("BON SALAIRE", rt(s(27)), color="#9be7a8", y=150, trot=-0.05),
      lambda t0: low("UN BUREAU", rt(s(29)), color="#a8e6ff", y=260, trot=0.04),
      lambda t0: low("BELLE CARRIÈRE", rt(s(32)), color="#ffd23f", y=370, trot=-0.03)], setOpts=FL)

# (...) et une vie complètement différente de celle que tu as quittée au Congo.
shot(33, 41, "office", push(view(0, -180, 1350), view(0, -180, 1250)),
     [J(-100, 340, pose="hips", expr="proud", app=SUIT, look=0.3)],
     [{"type": "desk", "x": 220, "y": 420, "w": 380, "z": 9e4},
      lambda t0: {"type": "rays", "attach": "jo", "dy": 0, "in": 0.2, "z": -100, "s": 1.2},
      lambda t0: tag("LA VIE IDÉALE", rt(s(36)), y=-760, color="#ffd23f", size=60)], setOpts={"flag": "cd"}, fx=[MEM])
shot(41, 46, "flag", MED, [J(pose="cross", expr="sweet", look=0.3)],
     [lambda t0: {"type": "flagcard", "country": "cd", "attach": "jo", "dx": 200, "dy": -90, "in": rt(s(44)), "w": 210},
      lambda t0: low("LE CONGO", rt(s(45)), color="#ffd23f")], setOpts=FLD)

# Mais quelques mois plus tard, tu te retrouves parfois à nettoyer des bureaux, des immeubles ou des centres commerciaux.
shot(46, 56, "office", push(view(0, -180, 1350), view(0, -180, 1250)),
     [lambda t0: J(0, 340, pose="hold", holdItems={"R": "mop"}, app=UNI, expr="tired", path=[[0, [-140, 340]], [rt(cut(56)), [120, 340]]], pathEase="linear", look=0.2)],
     [{"type": "bucket", "x": 260, "y": 360, "z": 900},
      lambda t0: tag("QUELQUES MOIS PLUS TARD", rt(s(47)), y=-760, color="#ffd23f", size=48),
      lambda t0: tag("NETTOYAGE", rt(s(56)) - 0.6, y=-640, color="#a8e6ff", size=54)], setOpts=NIGHTOFF, fx=DARK[:0], trans="whip")
shot(56, 65, "flag", MED, [mop(expr="neutral", look=-0.2)],
     [{"type": "bucket", "x": 230, "y": 360, "z": 900, "world": True},
      lambda t0: low("BUREAUX", rt(s(58)), color="#a8e6ff", y=150, trot=-0.05),
      lambda t0: low("IMMEUBLES", rt(s(60)), color="#c7a6ff", y=260, trot=0.04),
      lambda t0: low("CENTRES COMMERCIAUX", rt(s(63)), color="#ffd23f", y=370, size=46, trot=-0.03)], setOpts=FL)

# Et tu n'es pas seul. Beaucoup de Congolais connaissent cette réalité.
shot(65, 76, "flag", push(view(0, -150, 1500), view(0, -150, 1400)),
     [J(-270, 345, pose="cross", expr="neutral", app=UNI, look=0.3), A("grace", -90, 330, pose="hold", holdItems={"R": "mop"}, app=UNI, expr="tired"),
      A("prof", 90, 330, pose="idle", app=dict(UNI, glasses=False), expr="neutral"), A("sami", 270, 345, pose="hold", holdItems={"R": "mop"}, app=dict(UNI, age="adult"), expr="deadpan", look=-0.3)],
     [lambda t0: tag("TU N'ES PAS SEUL", rt(s(66)), y=-760, color="#ffd23f", size=56),
      lambda t0: tag("UNE RÉALITÉ", rt(s(74)), y=-640, color="#a8e6ff", size=52)], setOpts=FL)

# Mais pourquoi ce secteur attire-t-il autant de personnes de la diaspora congolaise ?
shot(76, 88, "flag", NEURO, [A("neuro", 0, 80, pose="shrug", expr="confused", look=0.2)],
     [{"type": "sym", "kind": "?", "x": -260, "y": -330, "in": 0.2, "size": 120},
      lambda t0: tag("POURQUOI CE SECTEUR ?", rt(s(79)), y=-500, color="#ffd23f", size=50)], setOpts=BURSTF, trans="whip")

# Première raison : l'accès à l'emploi. (...) recrutent sans exiger de longues expériences ou des diplômes français.
shot(88, 93, "flag", MED, [J(pose="pointUp", expr="happy")],
     [num(1), lambda t0: low("L'ACCÈS À L'EMPLOI", rt(s(90)), size=52)],
     fx=[lambda t0: {"type": "ring", "at": 0.12, "x": -165, "y": -380}], setOpts=FL, trans="whip")
shot(93, 108, "office", DUOA,
     [lambda t0: A("maman", -180, 340, pose="hold", holdItems={"L": "clipboard"}, expr="happy", look=0.6, talk=[[rt(s(98)), rt(e(99))]]),
      J(180, 340, pose="idle", expr="neutral", look=-0.6)],
     [lambda t0: bub("On recrute !", rt(s(98)), "maman", 40, -170, 40),
      lambda t0: tag("EXPÉRIENCE", rt(s(102)), x=-150, y=-720, color="#ffc4dc", size=46, xAt=0.5),
      lambda t0: tag("DIPLÔME FRANÇAIS", rt(s(106)), x=120, y=-600, color="#a8e6ff", size=46, xAt=0.5)], setOpts={"flag": "cd"})
# Pour quelqu'un qui vient d'arriver, cela peut représenter une première porte d'entrée sur le marché du travail.
shot(108, 125, "flag", WIDE,
     [lambda t0: J(0, 340, path=[[0, [-360, 340]], [rt(s(118)), [-360, 340]], [rt(s(122)), [-60, 340]]], pose=[[0, "idle"], [rt(s(118)), "idle"]], expr=[[0, "neutral"], [rt(s(118)), "joy"]], app=UNI)],
     [lambda t0: {"type": "door", "x": 180, "y": 340, "z": -50, "openAt": rt(s(118)), "color": "#7b3fe4"},
      lambda t0: tag("1ʳᵉ PORTE D'ENTRÉE", rt(s(117)), y=-820, color="#ffd23f", size=52),
      lambda t0: tag("LE TRAVAIL", rt(s(124)), y=-700, color="#9be7a8", size=50)], setOpts=FL)

# Deuxième raison : les diplômes. Certains arrivent avec des études universitaires,
shot(125, 129, "flag", MED, [J(pose="pointUp", expr="neutral")],
     [num(2), lambda t0: low("LES DIPLÔMES", rt(s(127)))], fx=[lambda t0: {"type": "ring", "at": 0.12, "x": -165, "y": -380}], setOpts=FL, trans="whip")
shot(129, 135, "flag", PUSHC, [J(pose="holdUp", holdItems={"R": "diploma"}, expr="proud", app=SUIT)],
     [lambda t0: sym("sparkle", rt(s(133)), 150, -120, 90, attach="jo"),
      lambda t0: low("ÉTUDES UNIVERSITAIRES", rt(s(133)), size=48)], setOpts=FL)
# mais découvrent que leurs qualifications ne sont pas toujours immédiatement reconnues.
shot(135, 146, "office", DUOA,
     [A("maman", -180, 340, pose="hold", holdItems={"L": "clipboard"}, expr="annoyed", look=0.6),
      lambda t0: J(180, 340, pose="hold", holdItems={"R": "diploma"}, app=SUIT, expr=[[0, "happy"], [rt(s(145)), "sad"]], look=-0.6)],
     [lambda t0: tag("QUALIFICATIONS", rt(s(139)), y=-700, color="#ffd23f", size=50, xAt=rt(s(145)) - rt(s(139))),
      lambda t0: tag("NON RECONNUES", rt(s(145)), y=-580, color="#ff8f8f", size=46)], setOpts={"flag": "cd"})
# Alors, en attendant de trouver mieux, ils acceptent des emplois qui ne correspondent pas à leur formation.
shot(146, 152, "flag", MED, [J(pose="think", expr="worried", app=UNI, look=0.3)],
     [lambda t0: nth("Bac + 5...", 0.2, 120, -200, 44, 300, 170) | {"attach": "jo"},
      lambda t0: low("EN ATTENDANT MIEUX", rt(s(148)), color="#a8e6ff", size=50)], setOpts=FLD)
shot(152, 163, "office", push(view(0, -180, 1350), view(0, -180, 1250)),
     [lambda t0: J(0, 340, pose="hold", holdItems={"R": "mop"}, app=UNI, expr="tired", path=[[0, [120, 340]], [rt(cut(163)), [-120, 340]]], pathEase="linear", look=-0.2)],
     [{"type": "bucket", "x": -280, "y": 360, "z": 900},
      lambda t0: tag("≠ SA FORMATION", rt(s(161)), y=-700, color="#ff8f8f", size=56)], setOpts=NIGHTOFF)

# Troisième raison : les responsabilités. Le loyer, les transports, les factures
shot(163, 167, "flag", MED, [J(pose="pointUp", expr="worried")],
     [num(3), lambda t0: low("LES RESPONSABILITÉS", rt(s(165)), size=50)], fx=[lambda t0: {"type": "ring", "at": 0.12, "x": -165, "y": -380}], setOpts=FL, trans="whip")
shot(167, 173, "flag", MED, [lambda t0: J(pose="face", expr="shock", app=UNI, tremble=[[rt(s(172)), 9]])],
     [lambda t0: low("LOYER", rt(s(168)), color="#ffc4dc", y=150, trot=-0.05),
      lambda t0: low("TRANSPORTS", rt(s(170)), color="#a8e6ff", y=260, trot=0.04),
      lambda t0: low("FACTURES", rt(s(172)), color="#ffd23f", y=370, trot=-0.03)], setOpts=FL)
# et parfois l'argent envoyé à la famille au Congo ne peuvent pas attendre.
shot(173, 182, "flag", DUOA,
     [J(-180, 340, pose="holdOut", holdItems={"R": "bills"}, app=UNI, expr="sweet", look=0.6),
      lambda t0: A("maman_jo", 180, 340, pose=[[0, "idle"], [rt(s(179)), "cheer"]], expr="joy", look=-0.6, hop=[[rt(s(179)), rt(s(179)) + 0.5]])],
     [lambda t0: {"type": "sym", "kind": "heart", "attach": "maman_jo", "dx": 130, "dy": -60, "in": rt(s(179)), "size": 90},
      lambda t0: tag("LA FAMILLE AU CONGO", rt(s(179)), y=-720, color="#ffd23f", size=50)], setOpts=FL)
shot(182, 186, "flag", MED, [J(pose="cross", expr="worried", app=UNI, look=0.2)],
     [{"type": "bigclock", "attach": "jo", "dx": 190, "dy": -60, "r": 85, "speed": 8, "z": 9e5},
      lambda t0: low("ÇA N'ATTEND PAS", rt(s(184)), color="#ff8f8f")], setOpts=FL)
# Il faut travailler, même si ce n'était pas le métier imaginé au départ.
shot(186, 199, "flag", PUSHC, [lambda t0: J(pose=[[0, "fist"], [rt(s(193)), "cross"]], holdItems=None, expr=[[0, "angry"], [rt(s(193)), "sad"]], app=UNI)],
     [lambda t0: low("IL FAUT TRAVAILLER", rt(s(187)), size=50),
      lambda t0: tag("LE MÉTIER RÊVÉ", rt(s(195)), y=360, color="#c7a6ff", size=46, xAt=rt(s(198)) - rt(s(195)))], setOpts=FL)

# Et le plus important, c'est que derrière chaque uniforme, il y a parfois un diplômé, un ancien commerçant
# ou quelqu'un qui avait complètement imaginé sa vie autrement.
shot(199, 208, "flag", push(frame(0, 340, "adult", "medium", 1.0, 0.3), frame(0, 340, "adult", "close", 1.0, 0.3)), [J(pose="idle", expr="neutral", app=UNI)],
     [lambda t0: low("DERRIÈRE L'UNIFORME", rt(s(205)), size=50)], setOpts=FLD, trans="whip")
shot(208, 214, "flag", MED, [J(pose="holdUp", holdItems={"R": "diploma"}, expr="proud", app=SUIT)],
     [lambda t0: low("UN DIPLÔMÉ", rt(s(213)))], fx=[MEM], setOpts=FL)
shot(214, 217, "flag", MED, [A("prof", 0, 340, pose="holdOut", holdItems={"R": "bills"}, app={"glasses": False, "shirt": "#ff7a1a", "design": "plaid", "collar": None}, expr="proud")],
     [lambda t0: low("UN COMMERÇANT", rt(s(215)))], fx=[MEM], setOpts=FL)
shot(217, 226, "flag", PUSHC, [J(pose="cross", expr="sweet", app=UNI, look=0.2)],
     [lambda t0: nth("Une autre vie...", rt(s(221)), 120, -200, 42, 330, 170) | {"attach": "jo"},
      lambda t0: low("SA VIE AUTREMENT", rt(s(224)), color="#c7a6ff", size=50)], setOpts=FLD)

# Mais dis-moi : est-ce que travailler dans le nettoyage en France représente un échec pour un immigré africain,
# ou simplement une étape pour construire son avenir ?
shot(226, 236, "flag", NEURO, [A("neuro", 0, 80, pose="pointUp", expr="smug", look=0.2, talk=[[0.1, 1.2]])],
     [lambda t0: tag("DIS-MOI", rt(s(227)), y=-500, color="#ffd23f", size=60)], setOpts=BURSTF, trans="whip")
shot(236, 243, "flag", MED, [J(pose="hold", holdItems={"R": "mop"}, app=UNI, expr="sad")],
     [lambda t0: sym("cross", rt(s(238)), 160, -80, 110, attach="jo"), lambda t0: low("UN ÉCHEC ?", rt(s(238)), color="#ff8f8f", size=60)], setOpts=FLD)
shot(243, None, "flag", PUSHC, [lambda t0: J(pose=[[0, "idle"], [rt(s(246)), "hips"]], app=UNI, expr=[[0, "neutral"], [rt(s(246)), "proud"]])],
     [lambda t0: {"type": "rays", "attach": "jo", "dy": 0, "in": rt(s(246)), "z": -100, "s": 1.2},
      lambda t0: sym("check", rt(s(246)), 160, -80, 110, attach="jo"),
      lambda t0: low("UNE ÉTAPE ?", rt(s(246)), color="#9be7a8", size=60)], setOpts=FL)

KEY = [3, 10, 12, 19, 27, 29, 32, 45, 56, 58, 60, 64, 69, 75, 79, 92, 103, 106, 118, 124, 128, 134, 145, 151, 162, 166, 168, 170, 172, 179, 185, 188, 195, 207, 213, 216, 225, 233, 238, 246, 250]

for i in range(1, len(SHOTS)):
    SHOTS[i - 1]["t1"] = SHOTS[i]["t0"]
SHOTS[-1]["t1"] = DUR
tl = {"duration": DUR, "cast": cast, "shots": SHOTS, "cutPop": 0.045,
      "captions": captions(V.w, DUR, keywords=KEY), "captionStyle": {"y": 0.635, "size": 68, "outline": 9, "hl": "#ffd23f"}}
json.dump(tl, open(os.path.join(HERE, "work", "timeline.json"), "w"), ensure_ascii=False, indent=0)
print(f"{len(SHOTS)} shots, {len(tl['captions'])} captions, {DUR}s; avg shot {DUR / len(SHOTS):.2f}s")
