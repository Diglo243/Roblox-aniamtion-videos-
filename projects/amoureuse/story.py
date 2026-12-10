"""« 5 signes qu'elle tombe amoureuse » (DA v2) : storyboard 2D synced on the voice-over.
Run: python3 projects/amoureuse/story.py  -> projects/amoureuse/work/timeline.json"""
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




BURST = {"color": "#23205a"}
HEAD = push(view(0, -330, 1000), view(0, -330, 920))
DUO2 = push(view(0, 40, 1200), view(0, 40, 1100))
CHATCAM = push(view(0, -420, 1150), view(0, -420, 1080))


def Lea(x=0, y=340, **kw):
    return A("lea", x, y, **kw)


def num(n, t_in=0.08, who="lea", dy=-30, dx=-165):
    return {"type": "num", "text": n, "attach": who, "dx": dx, "dy": dy, "in": t_in, "r": 105, "z": 9.6e5}


def heart(t_in, who="lea", dx=115, dy=-60, size=90):
    return {"type": "sym", "kind": "heart", "attach": who, "dx": dx, "dy": dy, "in": t_in, "size": size}


def chat(msgs, **kw):
    d = {"type": "chat", "x": 0, "y": -40, "w": 440, "h": 780, "name": "Léa", "msgs": msgs}
    d.update(kw)
    return d


# INTRO — Les 5 signes qu'une fille commence à tomber amoureuse de toi sans même s'en rendre compte.
#         Et crois-moi, le cinquième est souvent le plus révélateur.
shot(0, 11, "disc", DUO2,
     [N(-165, 340, pose="idle", expr="happy", look=0.6), lambda t0: Lea(165, 340, pose="cross", expr="sweet", look=-0.6)],
     [lambda t0: tag("5 SIGNES", rt(s(1)), y=-420, size=72, color="#ffd23f", trot=-0.06), lambda t0: heart(rt(s(8)))], setOpts=DISC(ROSE))
shot(11, 16, "disc", HEAD, [H("lea", 0, -380, expr="confused", look=0.3)],
     [{"type": "sym", "kind": "?", "x": 220, "y": -560, "in": 0.1, "size": 110},
      lambda t0: tag("SANS S'EN RENDRE COMPTE", rt(s(13)), y=-690, color="#c7a6ff", size=50)], setOpts=DISC(LAV), trans="whip")
shot(16, 25, "burst", push(view(0, -260, 900), view(0, -260, 820)), [A("neuro", 0, 80, pose="pointUp", expr="smug", look=0.2)],
     [lambda t0: {"type": "num", "text": 5, "x": 150, "y": -470, "in": rt(s(19)), "r": 95, "z": 9.6e5},
      lambda t0: tag("LE PLUS RÉVÉLATEUR", rt(s(23)), y=-620, color="#ffd23f", size=54)],
     fx=[lambda t0: {"type": "ring", "at": rt(s(24)), "x": 150, "y": -470}], setOpts=BURST, trans="whip")

# 1. Elle trouve des prétextes pour te parler.
shot(25, 33, "disc", MED, [Lea(pose="phone", holdItems={"R": "phone"}, expr="happy")],
     [num(1), lambda t0: tag("DES PRÉTEXTES", rt(s(29)), y=250, color="#ffd23f")], setOpts=DISC(VAN), trans="whip")
shot(33, 48, "disc", CHATCAM, [],
     [lambda t0: chat([[rt(s(36)), "L", "", "video"], [rt(s(40)), "L", "T'as fait l'exo ?"], [rt(s(45)), "L", "Au fait, pour hier…"]], typingFrom=0.2)],
     setOpts=DISC(SKY))
shot(48, 56, "disc", MED, [N(pose="phoneLook", holdItems={"R": "phone"}, expr="confused")],
     [lambda t0: sym("?", rt(s(51)), 150, -90, 110), lambda t0: tag("RIEN DE SPÉCIAL", rt(s(53)), color="#c7a6ff")], setOpts=DISC(MINT))
shot(56, 65, "disc", PUSHC, [lambda t0: N(pose="phoneLook", holdItems={"R": "phone"}, expr=[[0, "neutral"], [rt(s(58)), "happy"]])],
     [lambda t0: sym("heart", rt(s(58)), 160, -80, 100), lambda t0: tag("TOUJOURS UNE RAISON", rt(s(60)), color="#ffc4dc")], setOpts=DISC(ROSE))

# 2. Elle remarque les petits détails.
shot(65, 71, "disc", MED, [Lea(pose="think", expr="proud", look=0.3)],
     [num(2), lambda t0: tag("LES PETITS DÉTAILS", rt(s(69)), y=250, color="#ffd23f"),
      lambda t0: {"type": "sym", "kind": "sparkle", "attach": "lea", "dx": 170, "dy": 40, "in": rt(s(70)), "size": 80}], setOpts=DISC(SKY), trans="whip")
shot(71, 80, "disc", PUSHC, [N(pose="hips", expr="proud")],
     [lambda t0: sym("sparkle", rt(s(73)), 140, -200, 90), lambda t0: tag("NOUVELLE COUPE", rt(s(74)), color="#ffd23f"),
      lambda t0: sym("drop", rt(s(79)), -150, -60, 70)], setOpts=DISC(VAN))
shot(80, 88, "disc", MED, [N(pose="idle", expr="joy", look=-0.2)],
     [lambda t0: sym("note", rt(s(82)), 150, -120, 100), lambda t0: sym("note", rt(s(84)), -160, -60, 80),
      lambda t0: tag("TA CHANSON", rt(s(84)), color="#a8e6ff")], setOpts=DISC(MINT))
shot(88, 96, "playground", DUO2,
     [lambda t0: N(-165, 340, pose="idle", expr=[[0, "neutral"], [rt(s(94)), "surprised"]], look=0.6),
      lambda t0: Lea(165, 340, pose="explain", expr="happy", look=-0.6, talk=[[rt(s(92)), rt(s(95)) + 0.4]])],
     [lambda t0: tag("3 JOURS PLUS TARD", rt(s(88)) + 0.1, y=-420, color="#ffd23f", size=50),
      lambda t0: bub("Et ton problème, ça va ?", rt(s(92)), "lea", -60, -170, 36)], setOpts=SCHOOL, trans="whip")
shot(96, 102, "burst", push(view(0, -260, 900), view(0, -260, 820)), [A("neuro", 0, 80, pose="shrug", expr="smug", look=0.2)],
     [lambda t0: tag("PAS UN HASARD", rt(s(100)), y=-620, color="#ffd23f", size=56)], setOpts=BURST)
shot(102, 111, "disc", DUO2,
     [lambda t0: N(-165, 340, pose="explain", expr="happy", look=0.6, talk=[[0.1, rt(e(110))]]), Lea(165, 340, pose="cross", expr="sweet", look=-0.6)],
     [lambda t0: heart(rt(s(104))), lambda t0: tag("ELLE FAIT ATTENTION", rt(s(104)) + 0.1, y=-420, color="#ffc4dc", size=50)], setOpts=DISC(ROSE))

# 3. Elle partage spontanément ses journées avec toi.
shot(111, 119, "disc", MED, [lambda t0: Lea(pose=[[0, "idle"], [rt(s(114)), "cheer"]], expr="excited", hop=[[rt(s(114)), rt(s(114)) + 0.5]])],
     [num(3), lambda t0: tag("ELLE TE RACONTE TOUT", rt(s(115)), y=250, color="#ffd23f")], setOpts=DISC(PEACH), trans="whip")
shot(119, 130, "disc", CHATCAM, [],
     [lambda t0: chat([[rt(s(120)), "L", "J'ai eu 18 !!! 🎉"], [rt(s(123)), "L", "Mdrr écoute ça"], [rt(s(128)), "L", "Journée horrible…"]], typingFrom=0.1)],
     setOpts=DISC(LAV))
shot(130, 141, "playground", DUO2,
     [N(-165, 340, pose="idle", expr="joy", look=0.6), lambda t0: Lea(165, 340, pose="explain", expr="laugh", look=-0.6, talk=[[0.1, rt(e(140))]])],
     [lambda t0: bub("Et là, tu sais quoi ?!", rt(s(133)), "lea", -60, -170, 36)], setOpts=SCHOOL)
shot(141, 153, "disc", push(view(0, -150, 1500), view(0, -150, 1380)),
     [N(-165, 340, pose="hips", expr="proud", look=0.6), Lea(165, 340, pose="idle", expr="sweet", look=-0.6)],
     [{"type": "days", "x": 0, "y": -760, "n": 7, "gap": 90, "tickFrom": 0.3, "tickEvery": 0.35, "in": 0.1},
      lambda t0: heart(rt(s(146)), "nino", 150, -60, 90),
      lambda t0: tag("PERSONNE IMPORTANTE", rt(s(148)), y=-590, color="#ffd23f", size=50)], setOpts=DISC(MINT))

# 4. Elle cherche ton avis.
shot(153, 158, "disc", MED, [Lea(pose="hold", holdItems={"R": "phone"}, expr="confused", look=0.2)],
     [num(4), lambda t0: tag("TON AVIS", rt(s(156)), y=250, color="#ffd23f", size=62)], setOpts=DISC(SKY), trans="whip")
shot(158, 174, "living", DUO2,
     [N(-165, 340, pose="think", expr="neutral", look=0.6), lambda t0: Lea(165, 340, pose="explain", expr="happy", look=-0.6, talk=[[0.1, rt(e(173))]])],
     [lambda t0: dict(bub("T'en penses quoi ?", rt(s(160)), "lea", -60, -170, 36), out=rt(s(165)) - 0.1),
      lambda t0: tag("UN CHOIX", rt(s(166)), x=-150, y=-480, color="#ffd23f", size=48, trot=-0.06),
      lambda t0: tag("UN PROJET", rt(s(168)), x=150, y=-400, color="#9be7a8", size=48, trot=0.05),
      lambda t0: tag("TA VIE PERSO", rt(s(172)), x=0, y=-320, color="#ffc4dc", size=48)])
shot(174, 186, "disc", PUSHC, [N(pose="think", expr="proud", look=-0.3)],
     [{"type": "thought", "bulb": True, "attach": "nino", "dx": 130, "dy": -150, "in": 0.3, "w": 200, "h": 150},
      lambda t0: tag("TON REGARD COMPTE", rt(s(182)), color="#ffc4dc")], setOpts=DISC(VAN))

# 5. Elle devient complètement naturelle en ta présence.
shot(186, 194, "disc", MED, [lambda t0: Lea(pose=[[0, "idle"], [rt(s(189)), "waveBoth"]], expr="joy", hop=[[rt(s(190)), rt(s(190)) + 0.5]])],
     [num(5), lambda t0: tag("100 % NATURELLE", rt(s(189)), y=250, color="#ffd23f")],
     fx=[lambda t0: {"type": "ring", "at": 0.12, "x": 0, "y": -520}, lambda t0: {"type": "punch", "at": rt(s(190)), "amt": 0.05}],
     setOpts=DISC(ROSE), trans="whip")
shot(194, 207, "playground", DUO2,
     [lambda t0: N(-165, 340, pose=[[0, "idle"], [rt(s(200)), "laugh"]], expr=[[0, "awkward"], [rt(s(200)), "laugh"]], look=0.6),
      lambda t0: Lea(165, 340, pose="point", expr="laugh", look=-0.6, talk=[[rt(s(196)), rt(e(199))]])],
     [lambda t0: dict(bub("T'es trop nul 😝", rt(s(197)), "lea", -60, -170, 36), out=rt(s(201)) - 0.1),
      lambda t0: {"type": "haha", "text": "HI HI", "x": 0, "y": -330, "in": rt(s(201)), "size": 80},
      lambda t0: tag("ZÉRO FAUX-SEMBLANT", rt(s(204)), y=-420, color="#9be7a8", size=50)], setOpts=SCHOOL)
shot(207, 219, "living", DUO2,
     [N(-165, 340, pose="relaxed", expr="sweet", look=0.6), Lea(165, 340, pose="relaxed", expr="sweet", look=-0.6)],
     [lambda t0: heart(rt(s(208))), lambda t0: heart(rt(s(211)), "nino", 140, -60, 80),
      lambda t0: tag("JUSTE ENSEMBLE", rt(s(216)), y=-420, color="#ffc4dc", size=54)])

# Mais attention, un seul signe ne suffit pas (...) C'est surtout la régularité de son comportement qui compte.
shot(219, 221, "lab", frame(0, 340, "adult", "close"), [A("psy", 0, 340, pose="pointUp", expr="neutral")],
     [{"type": "sym", "kind": "!", "attach": "psy", "dx": 150, "dy": -60, "in": 0.1, "size": 100},
      lambda t0: tag("ATTENTION", rt(s(220)), y=-520, color="#ff8f8f", size=60)],
     fx=[lambda t0: {"type": "ring", "at": rt(s(220)), "x": 0, "y": -420}], blur=6, trans="whip")
shot(221, 231, "disc", MED, [lambda t0: N(pose="shrug", expr="confused")],
     [lambda t0: sym("heart", rt(s(223)), 150, -90, 100), lambda t0: sym("cross", rt(s(226)), 150, -90, 120),
      lambda t0: tag("1 SIGNE ≠ PREUVE", rt(s(228)), color="#ffd23f")], setOpts=DISC(LAV))
shot(231, 240, "disc", push(view(0, -330, 1200), view(0, -330, 1100)), [],
     [{"type": "days", "x": 0, "y": -420, "n": 7, "gap": 88, "tickFrom": 0.4, "tickEvery": 0.4, "in": 0.1},
      lambda t0: {"type": "text", "text": "RÉGULARITÉ", "x": 0, "y": -650, "in": rt(s(234)), "size": 96, "color": "#ffd23f"}], setOpts=DISC(MINT))

# Alors, lequel de ces signes as-tu déjà remarqué ? Raconte en commentaire et abonne-toi pour la prochaine vidéo.
shot(240, 248, "burst", push(view(0, -260, 900), view(0, -260, 820)), [A("neuro", 0, 80, pose="pointUp", expr="smug", look=0.2, talk=[[0.1, 2.0]])],
     [lambda t0: {"type": "sym", "kind": "?", "x": 270, "y": -380, "in": rt(s(241)), "size": 130},
      lambda t0: tag("LEQUEL ?", rt(s(241)), y=-620, color="#ffd23f", size=60)], setOpts=BURST, trans="whip")
shot(248, None, "burst", push(view(0, -260, 900), view(0, -260, 820)),
     [lambda t0: A("neuro", 0, 80, pose=[[0, "point"], [rt(s(252)), "waveBoth"]], expr="joy", hop=[[rt(s(252)), rt(s(252)) + 0.5]])],
     [lambda t0: tag("EN COMMENTAIRE", rt(s(249)), y=-620, color="#c7a6ff", size=52),
      lambda t0: tag("ABONNE-TOI ♥", rt(s(252)), y=-500, color="#ffd23f", size=60)], setOpts=BURST)

KEY = [8, 19, 24, 29, 36, 60, 70, 74, 84, 94, 101, 104, 114, 121, 124, 129, 149, 157, 166, 168, 173, 178, 182, 190, 198, 206, 211, 218, 223, 230, 234, 244, 250, 252]

for i in range(1, len(SHOTS)):
    SHOTS[i - 1]["t1"] = SHOTS[i]["t0"]
SHOTS[-1]["t1"] = DUR
tl = {"duration": DUR, "cast": cast, "shots": SHOTS, "cutPop": 0.045,
      "captions": captions(V.w, DUR, keywords=KEY), "captionStyle": {"y": 0.635, "size": 68, "outline": 9, "hl": "#ffd23f"}}
json.dump(tl, open(os.path.join(HERE, "work", "timeline.json"), "w"), ensure_ascii=False, indent=0)
print(f"{len(SHOTS)} shots, {len(tl['captions'])} captions, {DUR}s; avg shot {DUR / len(SHOTS):.2f}s")
