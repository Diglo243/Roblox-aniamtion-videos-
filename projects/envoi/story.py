"""« Diaspora congolaise et nettoyage en France » (DA v2, drapeau RDC en fond) : storyboard 2D synced on the voice-over.
Run: python3 projects/envoi/story.py  -> projects/envoi/work/timeline.json"""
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


def js(kind, t_in, dx=160, dy=-80, size=110, **kw):
    return sym(kind, t_in, dx, dy, size, attach="jo", **kw)


# ---------------- INTRO : drapeau français au mur ----------------
# Pourquoi les Africains de France envoient-ils autant d'argent au pays ?
shot(0, 10, "living", push(view(40, -60, 1300), view(40, -70, 1150)),
     [lambda t0: PAPA(40, 340, path=[[0, [420, 340]], [1.0, [40, 340]]], holdItems={"R": "phone"},
                      pose=[[0, "phoneLook"], [rt(s(5)), "holdUp"], [rt(s(8)), "shrug"]], expr=[[0, "neutral"], [rt(s(5)), "happy"], [rt(s(8)), "awkward"]],
                      look=[[0, -0.4], [1.1, 0.3], [rt(s(8)), -0.3]])],
     [{"type": "wallflag", "country": "fr", "x": 40, "y": -500, "w": 440, "z": -900},
      lambda t0: fly("send", rt(s(5)), [80, -250], [280, -180], 0.5, 90),
      lambda t0: ic("africa", rt(s(8)), 260, -150, 90),
      lambda t0: low("AUTANT D'ARGENT", rt(s(6)), size=50, y=270, trot=-0.04),
      lambda t0: low("AU PAYS ?", rt(s(8)), color="#9be7a8", y=380, trot=0.04)]
     + coins_to(rt(s(6)), [-80, -200], [-220, -170]),
     fx=[lambda t0: {"type": "punch", "at": rt(s(9)), "amt": 0.06}])

# Tu vis en France, tu travailles tous les mois et tu reçois ton salaire.
shot(10, 24, "disc", JOM,
     [lambda t0: PAPA(pose=[[0, "idle"], [rt(s(15)), "explain"], [rt(s(21)), "holdUp"]], holdItems=[[0, None], [rt(s(21)), {"R": "bills"}]],
                      expr=[[0, "happy"], [rt(s(15)), "tired"], [rt(s(21)), "joy"]], look=[[0, 0], [rt(s(13)), 0.5], [rt(s(15)), -0.5], [rt(s(21)), 0]],
                      hop=[[rt(s(23)), rt(s(23)) + 0.5]])],
     [lambda t0: fc("fr", rt(s(13)), 200, -620),
      lambda t0: ic("briefcase", rt(s(15)), -200, -600, 110),
      lambda t0: ic("calendar", rt(s(17)), -200, -330, 100),
      lambda t0: ic("wallet", rt(s(21)), 200, -330, 100),
      lambda t0: tag("LE SALAIRE !", rt(s(23)), y=330, size=48, color="#9be7a8")],
     fx=[lambda t0: {"type": "confetti", "from": rt(s(23)), "n": 25}], setOpts=DISC(SKY), trans="whip", lift=300)
# Mais avant même de penser à tes propres projets,
shot(24, 33, "disc", JOC,
     [lambda t0: PAPA(pose=[[0, "think"], [rt(s(29)), "hips"]], expr=[[0, "neutral"], [rt(s(29)), "sweet"]], look=[[0, 0.3], [rt(s(31)), -0.3]])],
     [lambda t0: {"type": "thought", "text": "Mes projets...", "attach": "jo", "dx": 150, "dy": -190, "in": rt(s(27)), "size": 38, "w": 300, "h": 170, "z": 9e5},
      lambda t0: ic("house", rt(s(31)), -150, -470, 100), lambda t0: ic("plane", rt(s(32)), -150, -300, 80)],
     setOpts=DISC(VAN), lift=330)
# tu sais déjà qu'une partie de cet argent doit partir au pays.
shot(33, 45, "disc", WIDE,
     [lambda t0: PAPA(-110, 340, pose=[[0, "idle"], [rt(s(37)), "holdOut"], [rt(s(42)), "shrug"]], holdItems=[[0, None], [rt(s(37)), {"R": "bills"}]],
                      expr=[[0, "neutral"], [rt(s(37)), "awkward"], [rt(s(42)), "sad"]], look=0.6)],
     [lambda t0: ic("wallet", rt(s(36)), -130, -560, 100),
      lambda t0: ic("africa", rt(s(42)), 260, -430, 120),
      lambda t0: tag("UNE PARTIE PART AU PAYS", rt(s(41)), y=-800, color="#ffd23f", size=44)]
     + coins_to(rt(s(40)), [-110, -500], [260, -440], 4, 75),
     setOpts=DISC(PEACH), lift=250)
# Un parent a besoin d'aide, un frère doit payer ses études ou une urgence familiale vient de tomber.
shot(45, 63, "disc", GRP,
     [lambda t0: PAPA(0, 345, pose=[[0, "idle"], [rt(s(49)), "point"], [rt(s(53)), "pointL"], [rt(s(60)), "face"]],
                      expr=[[0, "neutral"], [rt(s(49)), "sweet"], [rt(s(60)), "shock"]], look=[[0, -0.5], [rt(s(51)), 0.5], [rt(s(58)), 0]], tremble=[[rt(s(60)), rt(s(60)) + 0.6]]),
      lambda t0: A("maman_jo", -280, 330, path=[[rt(s(45)) - 0.3, [-800, 330]], [rt(s(45)) + 0.6, [-280, 330]]], pose=[[0, "idle"], [rt(s(48)), "holdOut"]], expr=[[0, "sweet"], [rt(s(48)), "worried"]], look=0.5),
      lambda t0: A("sami", 280, 330, path=[[rt(s(50)) - 0.3, [800, 330]], [rt(s(50)) + 0.6, [280, 330]]], pose=[[0, "idle"], [rt(s(54)), "holdUp"]], holdItems=[[0, None], [rt(s(54)), {"R": "diploma"}]],
                expr=[[0, "happy"], [rt(s(55)), "excited"]], look=-0.5)],
     [lambda t0: ic("heart", rt(s(48)), -280, -480, 70), lambda t0: tag("UN PARENT", rt(s(46)), x=-280, y=-600, size=36, color="#ffc4dc"),
      lambda t0: ic("cap", rt(s(55)), 280, -480, 80), lambda t0: tag("UN FRÈRE", rt(s(51)), x=280, y=-600, size=36, color="#a8e6ff"),
      lambda t0: ic("medkit", rt(s(58)), 0, -620, 100), lambda t0: tag("URGENCE !", rt(s(59)), y=-760, size=52, color="#ff8f8f")],
     fx=[lambda t0: {"type": "ring", "at": rt(s(58)), "x": 0, "y": -560}, lambda t0: {"type": "shake", "from": rt(s(62)), "to": rt(s(62)) + 0.3, "amt": 5}],
     setOpts=DISC(LAV), lift=170)

# Et pour beaucoup de personnes issues de la diaspora africaine, cette situation fait partie du quotidien.
shot(63, 79, "disc", GRP,
     [lambda t0: PAPA(0, 345, pose=[[0, "idle"], [rt(s(73)), "phoneLook"]], holdItems=[[0, None], [rt(s(73)), {"R": "phone"}]], expr="neutral"),
      lambda t0: MAMA(-270, 330, path=[[0, [-800, 330]], [1.0, [-270, 330]]], pose=[[0, "idle"], [rt(s(73)), "phoneLook"]], holdItems=[[0, None], [rt(s(73)), {"R": "phone"}]], expr="neutral", look=0.4),
      lambda t0: A("karim", 270, 330, path=[[0.2, [800, 330]], [1.2, [270, 330]]], pose=[[0, "idle"], [rt(s(73)), "phoneLook"]], holdItems=[[0, None], [rt(s(73)), {"R": "phone"}]], expr="neutral", look=-0.4)],
     [lambda t0: ic("africa", rt(s(71)), 0, -600, 110), lambda t0: tag("DIASPORA AFRICAINE", rt(s(71)), y=-760, size=48, color="#ffd23f"),
      lambda t0: fly("send", rt(s(75)), [-270, -330], [-100, -800], 0.6, 70), lambda t0: fly("send", rt(s(76)), [0, -350], [0, -820], 0.6, 70),
      lambda t0: fly("send", rt(s(77)), [270, -330], [100, -800], 0.6, 70),
      lambda t0: low("AU QUOTIDIEN", rt(s(78)), size=48, y=330, color="#a8e6ff")],
     setOpts=DISC(VAN), trans="whip", lift=170)
# Même à des milliers de kilomètres, les responsabilités familiales ne disparaissent pas.
shot(79, 91, "disc", JOM,
     [lambda t0: PAPA(pose=[[0, "pointL"], [rt(s(86)), "cross"], [rt(s(89)), "shrug"]], expr=[[0, "neutral"], [rt(s(86)), "tired"], [rt(s(89)), "awkward"]],
                      look=[[0, -0.5], [rt(s(86)), 0.3]])],
     [lambda t0: fly("plane", rt(s(80)), [700, -650], [-700, -600], 1.6, 110),
      lambda t0: tag("DES MILLIERS DE KM", rt(s(82)), y=-780, size=46, color="#ffd23f"),
      lambda t0: ic("family", rt(s(86)), -200, -420, 110), lambda t0: ic("weight", rt(s(87)), 200, -420, 110),
      lambda t0: low("RESPONSABILITÉS", rt(s(87)), size=46, y=330, color="#ff8f8f")],
     fx=[lambda t0: {"type": "punch", "at": rt(s(89)), "amt": 0.05}], setOpts=DISC(MINT), lift=300)

# Mais pourquoi envoyer de l'argent au pays devient-il parfois une obligation aussi importante ?
shot(91, 104, "burst", NEURO,
     [lambda t0: A("neuro", 0, 80, pose=[[0, "shrug"], [rt(s(95)), "think"], [rt(s(101)), "pointUp"]], expr=[[0, "confused"], [rt(s(101)), "smug"]],
                   look=[[0, 0.3], [rt(s(95)), -0.3]], talk=[[0.1, 0.9]])],
     [{"type": "sym", "kind": "?", "x": -150, "y": -330, "in": 0.2, "size": 100, "float": 16},
      lambda t0: ic("send", rt(s(95)), 150, -330, 80),
      lambda t0: tag("UNE OBLIGATION ?", rt(s(101)), y=-500, color="#ffd23f", size=54)], setOpts=BURST, trans="whip")

# ---------------- RAISON 1 : la solidarité familiale ----------------
shot(104, 109, "disc", JOM, [lambda t0: PAPA(pose=[[0, "pointUp"], [rt(s(107)), "explain"]], expr=[[0, "neutral"], [rt(s(107)), "sweet"]])],
     [num(1, who="jo"), lambda t0: tag("LA SOLIDARITÉ FAMILIALE", rt(s(106)), y=-720, size=44), lambda t0: ic("handshake", rt(s(107)), 200, -560, 110)],
     fx=[{"type": "ring", "at": 0.12, "x": -175, "y": -420}, speed()], setOpts=DISC(ROSE), trans="whip", lift=300)
# Dans certaines familles, celui qui travaille à l'étranger est considéré comme une personne capable de soutenir les autres.
shot(109, 127, "disc", GRP,
     [lambda t0: PAPA(0, 345, pose=[[0, "idle"], [rt(s(118)), "hips"], [rt(s(124)), "cheer"]], expr=[[0, "neutral"], [rt(s(118)), "proud"], [rt(s(124)), "awkward"]],
                      hop=[[rt(s(124)), rt(s(124)) + 0.5]]),
      lambda t0: A("maman_jo", -280, 330, pose=[[0, "idle"], [rt(s(118)), "clap"]], expr=[[0, "sweet"], [rt(s(118)), "joy"]], look=0.5),
      lambda t0: A("sami", 280, 330, pose=[[0, "idle"], [rt(s(119)), "point"]], expr=[[0, "happy"], [rt(s(119)), "excited"]], look=-0.5)],
     [lambda t0: ic("plane", rt(s(115)), 0, -720, 90),
      lambda t0: {"type": "rays", "attach": "jo", "dy": 0, "in": rt(s(118)), "z": -100, "s": 1.2},
      lambda t0: ic("shield", rt(s(122)), 0, -560, 100),
      lambda t0: tag("CELUI QUI SOUTIENT", rt(s(124)), y=-800, size=48, color="#9be7a8")],
     fx=[lambda t0: {"type": "ring", "at": rt(s(118)), "x": 0, "y": -400}], setOpts=DISC(PEACH), lift=170)
# Son salaire ne sert donc pas uniquement à construire sa propre vie.
shot(127, 139, "disc", WIDE,
     [lambda t0: PAPA(-110, 340, pose=[[0, "holdOut"], [rt(s(132)), "shrug"], [rt(s(136)), "pointL"]], holdItems=[[0, {"R": "bills"}], [rt(s(132)), None]],
                      expr=[[0, "neutral"], [rt(s(132)), "awkward"], [rt(s(136)), "sad"]], look=[[0, 0.6], [rt(s(136)), -0.3]])],
     [lambda t0: ic("family", rt(s(129)), 250, -520, 110),
      lambda t0: ic("house", rt(s(135)), -200, -620, 100),
      lambda t0: tag("PAS SEULEMENT POUR LUI", rt(s(133)), y=-820, size=44, color="#ffd23f")]
     + coins_to(rt(s(129)), [-110, -400], [250, -500], 4, 70),
     setOpts=DISC(SKY), lift=250)

# ---------------- RAISON 2 : les attentes ----------------
shot(139, 143, "disc", JOM, [lambda t0: PAPA(pose=[[0, "pointUp"], [rt(s(142)), "shrug"]], expr=[[0, "neutral"], [rt(s(142)), "awkward"]])],
     [num(2, who="jo"), lambda t0: tag("LES ATTENTES", rt(s(141)), y=-720, size=54), lambda t0: ic("family", rt(s(142)), 200, -560, 110)],
     fx=[{"type": "ring", "at": 0.12, "x": -175, "y": -420}, speed()], setOpts=DISC(VAN), trans="whip", lift=300)
# Lorsqu'une personne part en France, ses proches peuvent imaginer qu'elle gagne forcément beaucoup d'argent.
shot(143, 157, "disc", DUOA,
     [lambda t0: A("maman_jo", -190, 340, pose=[[0, "wave"], [rt(s(151)), "think"], [rt(s(154)), "cheer"]], expr=[[0, "sweet"], [rt(s(151)), "happy"], [rt(s(154)), "excited"]], look=[[0, 0.3], [rt(s(151)), 0.6]]),
      lambda t0: A("sami", 200, 340, pose=[[0, "wave"], [rt(s(151)), "think"], [rt(s(155)), "cheer"]], expr=[[0, "happy"], [rt(s(155)), "joy"]], look=-0.6,
                hop=[[rt(s(155)), rt(s(155)) + 0.5]])],
     [lambda t0: fly("plane", rt(s(144)), [-700, -800], [700, -820], 1.4, 100),
      lambda t0: fc("fr", rt(s(147)), 0, -780, 130),
      lambda t0: {"type": "thought", "text": "Il est riche !", "attach": "sami", "dx": -60, "dy": -200, "in": rt(s(152)), "size": 38, "w": 300, "h": 160, "z": 9e5},
      lambda t0: ic("tower", rt(s(154)), -220, -620, 90), lambda t0: ic("coin", rt(s(155)), 0, -560, 90), lambda t0: ic("mall", rt(s(156)), 220, -640, 90)],
     fx=[lambda t0: {"type": "confetti", "from": rt(s(155)), "n": 30}], setOpts=DISC(MINT), lift=330)
# Ils ne voient pas toujours le prix du loyer, les factures, les transports et les dépenses quotidiennes.
shot(157, 174, "disc", JOM,
     [lambda t0: PAPA(pose=[[0, "explain"], [rt(s(165)), "pointL"], [rt(s(167)), "point"], [rt(s(169)), "pointL"], [rt(s(172)), "face"]],
                      expr=[[0, "neutral"], [rt(s(165)), "tired"], [rt(s(172)), "desperate"]],
                      look=[[0, 0], [rt(s(165)), -0.6], [rt(s(167)), 0.6], [rt(s(169)), -0.6], [rt(s(172)), 0.6]], tremble=[[rt(s(172)), rt(s(172)) + 0.7]])],
     [lambda t0: ic("house", rt(s(165)), -200, -600, 100), lambda t0: tag("LOYER", rt(s(165)), x=-200, y=-470, size=38, color="#ffd23f"),
      lambda t0: ic("bill", rt(s(167)), 200, -600, 100), lambda t0: tag("FACTURES", rt(s(167)), x=200, y=-470, size=38, color="#ff8f8f"),
      lambda t0: ic("bus", rt(s(169)), -200, -330, 90), lambda t0: tag("TRANSPORTS", rt(s(169)), x=-200, y=-200, size=36, color="#a8e6ff"),
      lambda t0: ic("cart", rt(s(172)), 200, -330, 90), lambda t0: tag("DÉPENSES", rt(s(172)), x=200, y=-200, size=36, color="#c7a6ff")],
     fx=[lambda t0: {"type": "shake", "from": rt(s(173)), "to": rt(s(173)) + 0.3, "amt": 5}], setOpts=DISC(LAV), lift=300)

# ---------------- RAISON 3 : la pression de réussir ----------------
shot(174, 180, "disc", JOM, [lambda t0: PAPA(pose=[[0, "pointUp"], [rt(s(177)), "cross"]], expr=[[0, "neutral"], [rt(s(177)), "worried"]])],
     [num(3, who="jo"), lambda t0: tag("LA PRESSION DE RÉUSSIR", rt(s(176)), y=-720, size=46), lambda t0: ic("weight", rt(s(177)), 200, -560, 110)],
     fx=[{"type": "ring", "at": 0.12, "x": -175, "y": -420}, speed()], setOpts=DISC(PEACH), trans="whip", lift=300)
# Après avoir quitté son pays, certains ressentent le besoin de prouver que leur départ a servi à quelque chose.
shot(180, 199, "disc", JOC,
     [lambda t0: PAPA(pose=[[0, "idle"], [rt(s(185)), "think"], [rt(s(190)), "fist"], [rt(s(196)), "hips"]], expr=[[0, "sad"], [rt(s(185)), "worried"], [rt(s(190)), "proud"]],
                      look=[[0, -0.4], [rt(s(190)), 0.3]])],
     [lambda t0: fly("plane", rt(s(181)), [-700, -620], [700, -660], 1.3, 100),
      lambda t0: {"type": "thought", "text": "Je dois réussir !", "attach": "jo", "dx": 150, "dy": -190, "in": rt(s(188)), "size": 36, "w": 310, "h": 170, "z": 9e5},
      lambda t0: ic("stairs", rt(s(193)), -150, -470, 100),
      lambda t0: low("PROUVER", rt(s(190)), size=52, y=260, color="#ffd23f")],
     fx=[lambda t0: {"type": "punch", "at": rt(s(190)), "amt": 0.05}], setOpts=DISC(SKY), lift=330)
# Aider la famille devient alors une manière de montrer qu'ils n'ont pas oublié leurs origines.
shot(199, 214, "disc", JOM,
     [lambda t0: PAPA(holdItems={"R": "phone"}, pose=[[0, "holdUp"], [rt(s(207)), "phoneLook"], [rt(s(211)), "hips"]], expr=[[0, "happy"], [rt(s(207)), "sweet"], [rt(s(211)), "proud"]],
                      look=[[0, 0.5], [rt(s(211)), -0.3]])],
     [lambda t0: fly("send", rt(s(200)), [0, -300], [200, -600], 0.6, 100),
      lambda t0: ic("family", rt(s(201)), 200, -600, 110),
      lambda t0: ic("heart", rt(s(207)), -200, -600, 80),
      lambda t0: ic("africa", rt(s(212)), -200, -360, 100),
      lambda t0: tag("PAS OUBLIÉ SES ORIGINES", rt(s(211)), y=330, size=42, color="#9be7a8")],
     setOpts=DISC(ROSE), lift=300)

# Mais parfois, à force d'aider tout le monde, certains finissent par repousser leurs propres projets
shot(214, 229, "spot", push(view(0, 20, 1350), view(0, 0, 1050)),
     [lambda t0: PAPA(pose=[[0, "holdOut"], [rt(s(222)), "idle"], [rt(s(225)), "shrug"]], holdItems=[[0, {"R": "bills"}], [rt(s(222)), None]],
                      expr=[[0, "tired"], [rt(s(222)), "sad"], [rt(s(225)), "teary"]], look=[[0, 0], [rt(s(225)), -0.5]])],
     [lambda t0: fly("house", rt(s(226)), [-150, -560], [-700, -620], 1.2, 100),
      lambda t0: fly("plane", rt(s(227)), [150, -560], [700, -620], 1.2, 90),
      lambda t0: tag("PROJETS REPOUSSÉS", rt(s(225)), y=-780, size=48, color="#ff8f8f")]
     + coins_to(rt(s(218)), [0, -380], [0, -900], 3, 70),
     fx=[{"type": "vignette", "color": "rgba(20,20,60,0.35)"}], setOpts={"x": 0}, trans="whip", lift=300)
# et ont du mal à économiser pour leur avenir.
shot(229, 238, "disc", JOM,
     [lambda t0: PAPA(pose=[[0, "face"], [rt(s(234)), "shrug"]], expr=[[0, "worried"], [rt(s(234)), "desperate"]], look=[[0, -0.5], [rt(s(236)), 0.5]],
                      tremble=[[rt(s(234)), rt(s(234)) + 0.6]])],
     [lambda t0: ic("piggy", rt(s(233)), -200, -560, 120), lambda t0: {"type": "sym", "kind": "cross", "x": -200, "y": -600, "in": rt(s(235)), "size": 100},
      lambda t0: ic("stairs", rt(s(237)), 200, -560, 100), lambda t0: js("?", rt(s(237)), 160, -90, 100),
      lambda t0: tag("ÉCONOMISER ?", rt(s(234)), y=-780, size=52, color="#ff8f8f")],
     fx=[lambda t0: {"type": "ring", "at": rt(s(235)), "x": -200, "y": -520}], setOpts=DISC(LAV), lift=300)

# ---------------- QUESTION FINALE ----------------
shot(238, 249, "burst", NEURO,
     [lambda t0: A("neuro", 0, 80, pose=[[0, "pointUp"], [rt(s(242)), "think"], [rt(s(247)), "point"]], expr=[[0, "smug"], [rt(s(242)), "confused"]], look=0.2, talk=[[0.1, 1.0]])],
     [lambda t0: tag("ALORS ?", rt(s(238)), y=-500, color="#ffd23f", size=60),
      lambda t0: fc("fr", rt(s(241)), -140, -330, 110),
      lambda t0: ic("weight", rt(s(247)), 150, -330, 80)], setOpts=BURST, trans="whip")
shot(249, None, "disc", WIDE,
     [lambda t0: PAPA(-110, 340, pose=[[0, "holdOut"], [rt(s(254)), "think"], [rt(s(259)), "shrug"]], holdItems=[[0, {"R": "bills"}], [rt(s(254)), None]],
                      expr=[[0, "neutral"], [rt(s(254)), "worried"], [rt(s(259)), "awkward"]], look=0.6, tremble=[[rt(s(260)), rt(s(260)) + 0.5]]),
      lambda t0: A("maman_jo", 220, 340, path=[[0, [800, 340]], [1.0, [220, 340]]], pose=[[0, "idle"], [rt(s(250)), "waveBoth"]], expr="sweet", look=-0.6)],
     [lambda t0: ic("africa", rt(s(252)), 220, -560, 100),
      lambda t0: ic("weight", rt(s(256)), -200, -560, 100),
      lambda t0: js("?", rt(s(260)), 160, -90, 110),
      lambda t0: tag("MÊME QUAND C'EST DIFFICILE ?", rt(s(258)), y=-780, size=40, color="#ff8f8f")]
     + coins_to(rt(s(249)), [-110, -380], [220, -480]),
     fx=[lambda t0: {"type": "vignette", "color": "rgba(20,20,60,0.25)"}], setOpts=DISC(PEACH), lift=250)

KEY = [7, 9, 13, 23, 32, 40, 44, 49, 51, 55, 58, 72, 78, 84, 87, 95, 101, 103, 107, 108, 116, 124, 128, 138, 142, 147, 156, 165, 167, 169, 173, 177, 179, 190, 193, 201, 213, 218, 225, 228, 234, 237, 241, 248, 250, 260]

for i in range(1, len(SHOTS)):
    SHOTS[i - 1]["t1"] = SHOTS[i]["t0"]
SHOTS[-1]["t1"] = DUR
tl = {"duration": DUR, "cast": cast, "shots": SHOTS, "cutPop": 0.045,
      "captions": captions(V.w, DUR, keywords=KEY), "captionStyle": {"y": 0.635, "size": 68, "outline": 9, "hl": "#ffd23f"}}
json.dump(tl, open(os.path.join(HERE, "work", "timeline.json"), "w"), ensure_ascii=False, indent=0)
print(f"{len(SHOTS)} shots, {len(tl['captions'])} captions, {DUR}s; avg shot {DUR / len(SHOTS):.2f}s")
