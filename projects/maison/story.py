"""« Patient dehors, irritable à la maison » (DA v2) : storyboard 2D synced on the voice-over.
Run: python3 projects/maison/story.py  -> projects/maison/work/timeline.json"""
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


# 1. Tu savais que si tu arrives à supporter les gens toute la journée, mais que tu perds patience dès que tu
#    rentres chez toi, ce n'est pas forcément parce que tu aimes moins ta famille ?
shot(0, 7, "disc", PUSHC, [N(pose=[[0, "idle"], [0.3, "pointUp"]], expr="smug", look=0.2)],
     [lambda t0: sym("?", rt(s(3)), 160, -90, 120)], setOpts=DISC(LAV))
shot(7, 13, "playground", push(view(0, -180, 1450), view(0, -180, 1330)),
     [N(0, 360, pose="idle", expr="happy"), A("lea", -260, 320, pose="explain", expr="joy", talk=[[0, 2]], look=0.6),
      A("max", 260, 320, pose="explain", expr="laugh", talk=[[0.4, 2.5]], look=-0.6), A("sami", -420, 270, pose="wave", expr="happy", look=0.6)],
     [gauge([[0, 1.0]]), lambda t0: bub("bla bla", 0.3, "lea", 0, -160, 36), lambda t0: bub("et là...", 1.0, "max", 0, -160, 36)],
     setOpts=SCHOOL, trans="whip")
shot(13, 24, "living", push(view(0, -300, 1450), frame(0, 340, "adult", "medium", 1.0, 0.3)),
     [lambda t0: N(0, 340, path=[[0, [-520, 340]], [1.4, [0, 340]]], expr=[[0, "neutral"], [rt(s(17)), "annoyed"], [rt(s(21)), "angry"]],
                   pose=[[0, "idle"], [rt(s(21)), "fist"]], tremble=[[rt(s(21)), 9]])],
     [lambda t0: gauge([[0, 1.0], [rt(s(16)), 1.0], [rt(s(21)), 0.08]]),
      lambda t0: sym("anger", rt(s(21)), -150, -60, 100)],
     fx=[lambda t0: {"type": "punch", "at": rt(s(21)), "amt": 0.07}], setOpts=EVE)
shot(24, 28, "disc", MED, [N(pose="shrug", expr="confused")],
     [lambda t0: tag("PAS FORCÉMENT", rt(s(26)), color="#ffd23f")], setOpts=DISC(SKY), trans="whip")
shot(28, 35, "disc", push(view(0, -380, 1300), view(0, -380, 1200)),
     [H("maman", -150, -360), H("papa", 150, -360), H("nino", 0, -170, expr="sweet")],
     [{"type": "sym", "kind": "heart", "x": 0, "y": -300, "z": -1000, "in": 0.1, "size": 980, "world": True},
      lambda t0: tag("TA FAMILLE", rt(s(34)), y=40, color="#ffc4dc", size=60)], setOpts=DISC(ROSE))

# 2. Caca a 15 ans. Au collège, il plaisante avec ses amis et ne répond pas quand quelqu'un l'énerve.
shot(35, 39, "disc", MED, [N(pose=[[0, "idle"], [0.2, "wave"]], expr="joy")],
     [lambda t0: tag("15 ANS", rt(s(37)), x=-140, y=-300, color="#ffd23f", size=62, trot=-0.1)], setOpts=DISC(MINT), trans="whip")
shot(39, 46, "playground", push(frame2(-230, 230, 340, "adult", "two", 1.0, 0.3), frame2(-230, 230, 340, "adult", "two", 0.93, 0.3)),
     [N(0, 360, pose="laugh", expr="laugh"), A("lea", -240, 330, pose="laugh", expr="laugh", look=0.6), A("sami", 240, 330, pose="clap", expr="joy", look=-0.6)],
     [lambda t0: {"type": "haha", "text": "HA HA HA", "x": 0, "y": -300, "in": rt(s(42)), "size": 90}], setOpts=SCHOOL)
shot(46, 53, "playground", DUO,
     [lambda t0: N(-200, 340, pose="idle", expr=[[0, "neutral"], [rt(s(50)), "deadpan"]], look=0.6),
      lambda t0: A("max", 200, 330, pose="point", expr="smug", look=-0.6, flip=True, talk=talk(47, 49))],
     [lambda t0: bub("T'es trop nul !", rt(s(47)), "max", -40, -170, 40),
      lambda t0: gauge([[0, 1.0], [rt(s(51)), 1.0], [rt(s(53)), 0.7]], dx=-160),
      lambda t0: {"type": "sym", "kind": "!", "attach": "nino", "dx": -140, "dy": -230, "in": 9e9}], setOpts=SCHOOL)

# 3. Mais le soir, sa mère lui demande de ranger son sac. Il soupire, répond sèchement et s'enferme dans sa chambre.
#    Pourtant, quelques minutes plus tôt, il riait.
shot(53, 56, "living", push(view(0, -170, 1350), view(0, -170, 1250)),
     [A("maman", 150, 330, pose="hips", expr="neutral", look=-0.4)],
     [{"type": "backpack", "x": -220, "y": 360, "color": "#ff5d8f"}], setOpts=EVE, trans="whip")
shot(56, 64, "living", DUO,
     [N(-200, 340, pose="phoneLook", holdItems={"R": "phone"}, expr="neutral", look=0.3),
      lambda t0: A("maman", 200, 330, pose=[[0, "hips"], [rt(s(60)), "pointL"]], expr="annoyed", look=-0.6, talk=talk(58, 63))],
     [{"type": "backpack", "x": 20, "y": 400, "color": "#ff5d8f", "z": 9e4},
      lambda t0: bub("Range ton sac !", rt(s(61)), "maman", -60, -170, 40)], setOpts=EVE)
shot(64, 68, "living", PUSHC, [lambda t0: N(pose=[[0, "idle"], [rt(s(66)), "cross"]], expr=[[0, "deadpan"], [rt(s(66)), "angry"]], talk=talk(66, 67))],
     [lambda t0: bub("C'est bon !", rt(s(66)), "nino", 40, -170, 46), lambda t0: sym("anger", rt(s(67)), -150, -60, 100),
      gauge([[0, 0.3]], dx=-175)], setOpts=EVE, blur=4)
shot(68, 73, "bedroom", push(view(0, -380, 1350), view(0, -380, 1250)), [],
     [lambda t0: {"type": "door", "x": 0, "y": 0, "slamAt": rt(s(69)) + 0.15},
      lambda t0: {"type": "text", "text": "BAM !", "x": 0, "y": -720, "in": rt(s(69)) + 0.15, "size": 150, "color": "#ff5252", "trot": -0.08}],
     fx=[lambda t0: {"type": "shake", "from": rt(s(69)) + 0.15, "to": rt(s(69)) + 0.6, "amt": 10}, lambda t0: {"type": "ring", "at": rt(s(69)) + 0.15, "x": 0, "y": -400}],
     setOpts={"night": True})
shot(73, 80, "playground", push(frame2(-230, 230, 340, "adult", "two", 1.0, 0.3), frame2(-230, 230, 340, "adult", "two", 0.93, 0.3)),
     [N(0, 360, pose="laugh", expr="laugh"), A("lea", -240, 330, pose="laugh", expr="laugh", look=0.6), A("sami", 240, 330, pose="clap", expr="joy", look=-0.6)],
     [lambda t0: tag("5 MIN AVANT", rt(s(74)), y=-330, color="#a8e6ff")], fx=[FLASH], setOpts=SCHOOL, trans="whip")

# 4. Alors pourquoi cette différence ?
shot(80, 84, "burst", push(view(0, -260, 900), view(0, -260, 820)), [A("neuro", 0, 80, pose="shrug", expr="confused", look=0.2)],
     [{"type": "sym", "kind": "?", "x": -250, "y": -430, "in": 0.2, "size": 120}, {"type": "sym", "kind": "?", "x": 260, "y": -470, "in": 0.5, "size": 90}],
     setOpts={"color": "#23205a"}, trans="whip")

# 5. En 2024, des chercheurs ont étudié le stress de 310 adolescents. Pendant dix jours, ils ont demandé aux jeunes
#    de noter leurs expériences avec leurs camarades, puis les tensions à la maison.
shot(84, 90, "lab", push(view(0, -320, 1450), view(0, -320, 1350)),
     [A("psy", -200, 340, pose="hold", expr="happy", holdItems={"L": "clipboard"}, look=0.5),
      lambda t0: A("prof", 200, 340, pose="explain", expr="proud", look=-0.5, talk=[[0, 2]])],
     [lambda t0: tag("2024", rt(s(85)), y=-560, size=70, color="#ffd23f")], trans="whip")
shot(90, 95, "disc", push(view(0, -300, 1450), view(0, -300, 1350)), [],
     [{"type": "crowdgrid", "x": 0, "y": -330, "cols": 11, "rows": 12, "gap": 78, "revealDur": 1.2, "z": -5},
      lambda t0: {"type": "text", "text": "310 ADOS", "x": 0, "y": 230, "in": rt(s(93)), "size": 120, "color": "#ffd23f"}], setOpts=DISC(SKY))
shot(95, 104, "disc", MED, [N(pose="hold", holdItems={"L": "clipboard"}, expr="neutral", look=0.2)],
     [lambda t0: {"type": "days", "x": 0, "y": -420, "n": 10, "gap": 88, "tickFrom": rt(s(96)), "tickEvery": 0.17, "s": 0.75, "z": 9e5},
      lambda t0: tag("10 JOURS", rt(s(97)), y=-300, color="#ffd23f")], setOpts=DISC(VAN))
shot(104, 110, "disc", push(view(0, -330, 1300), view(0, -330, 1220)),
     [H("lea", -170, -420, expr="joy"), H("sami", 170, -420, expr="happy"), H("max", 0, -150, expr="smug")],
     [lambda t0: tag("LES AMIS", rt(s(108)), y=60, color="#a8e6ff", size=60)], setOpts=DISC(MINT))
shot(110, 116, "disc", push(view(0, -330, 1300), view(0, -330, 1220)),
     [H("maman", -170, -420, expr="annoyed"), H("papa", 170, -420, expr="angry"), H("nino", 0, -150, expr="angry")],
     [lambda t0: tag("LA MAISON", rt(s(114)), y=60, color="#ffc4dc", size=60),
      lambda t0: {"type": "sym", "kind": "anger", "x": 260, "y": -620, "in": rt(s(112)), "size": 90}], setOpts=DISC(PEACH))

# 6. Le résultat montre que les journées difficiles avec les amis étaient associées à davantage de tensions familiales
#    le même jour. Ce lien était plus marqué chez les adolescents qui avaient tendance à cacher leurs émotions.
shot(116, 123, "lab", push(view(0, -320, 1450), view(0, -320, 1350)),
     [A("prof", -170, 340, pose="point", expr="proud", look=0.6, talk=[[0, 1.5]])],
     [lambda t0: board(["JOURNÉE", "DIFFICILE"], None, size=48, ats=[rt(s(121)), rt(s(122))])], trans="whip")
shot(123, 136, "lab", push(view(0, -320, 1450), view(0, -320, 1350)),
     [lambda t0: A("prof", -170, 340, pose=[[0, "point"], [rt(s(131)), "pointUp"]], expr="proud", look=0.6)],
     [lambda t0: board(["JOURNÉE", "DIFFICILE", "+ TENSIONS"], None, size=48, ats=[0, 0, rt(s(131))]),
      lambda t0: {"type": "sym", "kind": "bolt", "x": 150, "y": -520, "in": rt(s(132)), "size": 90}])
shot(136, 144, "burst", push(view(0, -260, 900), view(0, -260, 820)),
     [A("neuro", 0, 80, pose="explain", expr="surprised", talk=[[0.2, 2.5]])],
     [lambda t0: {"type": "sym", "kind": "!", "x": 250, "y": -460, "in": rt(s(140)), "size": 110}], setOpts={"color": "#2a1f5c"})
shot(144, 151, "spot", push(frame(0, 340, "adult", "full"), frame(0, 340, "adult", "medium", 1.0, 0.3)),
     [N(pose="idle", expr="awkward")],
     [lambda t0: nth("GRRR !", rt(s(146)), 150, -190, 50, 280, 160), lambda t0: sym("anger", rt(s(147)), 220, -300, 70),
      lambda t0: tag("CACHER SES ÉMOTIONS", rt(s(148)), y=-60, color="#c7a6ff", size=48)], setOpts={"x": 0})

# 7. Autrement dit, Caca a peut-être passé la journée à ravaler sa frustration après une dispute ou une moquerie.
#    En rentrant, une remarque de sa mère devient la goutte de trop.
shot(151, 160, "disc", push(frame(0, 340, "adult", "full"), frame(0, 340, "adult", "medium", 1.0, 0.3)),
     [N(pose="idle", expr="tired")],
     [{"type": "sym", "kind": "cloud", "attach": "nino", "dx": 0, "dy": -230, "in": 0.3, "size": 120},
      lambda t0: gauge([[0, 0.9], [cut(160) - t0, 0.45]])], setOpts=DISC(LAV), trans="whip")
shot(160, 163, "disc", PUSHC, [N(pose="idle", expr="blow")],
     [lambda t0: tag("RAVALER", rt(s(160)) + 0.3, color="#ffc4dc")], setOpts=DISC(PEACH), blur=3)
shot(163, 169, "playground", DUO,
     [lambda t0: N(-200, 340, pose="idle", expr=[[0, "sad"], [rt(s(167)), "awkward"]], look=0.6),
      lambda t0: A("max", 200, 330, pose=[[0, "fist"], [rt(s(167)), "laugh"]], expr=[[0, "angry"], [rt(s(167)), "laugh"]], look=-0.6, flip=True)],
     [lambda t0: bub("Dégage !", rt(s(164)), "max", -40, -170, 40),
      lambda t0: {"type": "haha", "text": "HA HA !", "x": 200, "y": -520, "in": rt(s(168)), "size": 80}], setOpts=SCHOOL)
shot(169, 177, "living", DUO,
     [N(-200, 340, pose="cross", expr="tired", look=0.6),
      lambda t0: A("maman", 200, 330, pose="pointL", expr="annoyed", look=-0.6, talk=talk(171, 175))],
     [lambda t0: bub("Ton sac !", rt(s(171)), "maman", -60, -170, 42), gauge([[0, 0.25]], dx=-175)], setOpts=EVE, trans="whip")
shot(177, 181, "disc", push(view(0, -300, 1100), view(0, -300, 1000)), [],
     [lambda t0: {"type": "glass", "x": 0, "y": -80, "level": [[0, 0.93], [rt(s(178)) + 0.45, 0.93], [rt(s(179)) + 0.2, 1.3]], "dropAt": rt(s(178)), "z": 9e4},
      lambda t0: {"type": "text", "text": "LA GOUTTE DE TROP", "x": 0, "y": 120, "in": rt(s(179)), "size": 70, "color": "#ffd23f"}],
     fx=[lambda t0: {"type": "punch", "at": rt(s(179)) + 0.1, "amt": 0.08}, lambda t0: {"type": "ring", "at": rt(s(179)) + 0.1, "x": 0, "y": -380}],
     setOpts=DISC("#23205a", disc="#34307a"))

# 8. Mais attention : cela n'excuse pas de parler durement à ses proches. Tous les adolescents ne réagissent pas ainsi.
#    Cela montre surtout que le stress ne disparaît pas forcément quand on change d'endroit.
shot(181, 183, "lab", frame(0, 340, "adult", "close"), [A("psy", 0, 340, pose="pointUp", expr="neutral")],
     [{"type": "sym", "kind": "!", "attach": "psy", "dx": 150, "dy": -60, "in": 0.1, "size": 100}], blur=6, trans="whip")
shot(183, 192, "living", DUO,
     [lambda t0: N(-200, 340, pose="fist", expr="angry", talk=talk(185, 188), look=0.6),
      lambda t0: A("maman", 200, 330, pose="idle", expr=[[0, "surprised"], [rt(s(188)), "sad"]], look=-0.6)],
     [lambda t0: bub("Laisse-moi !", rt(s(185)), "nino", 60, -170, 42),
      lambda t0: {"type": "sym", "kind": "cross", "x": 0, "y": -120, "in": rt(s(189)), "size": 220}], setOpts=EVE)
shot(192, 199, "disc", push(view(0, -170, 1650), view(0, -170, 1550)),
     [A("lea", -310, 330, pose="hips", expr="happy"), A("sami", -110, 330, pose="idle", expr="sweet"),
      A("kid3", 110, 330, pose="wave", expr="joy", app={"age": "preteen"}), A("max", 310, 330, pose="cross", expr="smug")],
     [lambda t0: tag("PAS TOUS !", rt(s(196)), y=-420, color="#9be7a8", size=60)], setOpts=DISC(MINT), trans="whip")
shot(199, 205, "burst", push(view(0, -260, 900), view(0, -260, 820)),
     [A("neuro", 0, 80, pose="explain", expr="neutral", talk=[[0.2, 2.5]])],
     [lambda t0: {"type": "sym", "kind": "cloud", "x": 240, "y": -470, "in": rt(s(204)), "size": 110}], setOpts={"color": "#23205a"})
shot(205, 213, "disc", push(view(0, -170, 1500), view(0, -170, 1450)),
     [lambda t0: N(0, 340, path=[[0, [-420, 340]], [cut(213) - t0, [380, 340]]], pathEase="linear", expr="tired")],
     [{"type": "sym", "kind": "cloud", "attach": "nino", "dx": 0, "dy": -230, "in": 0.1, "size": 120},
      lambda t0: tag("COLLÈGE", 0.1, x=-250, y=-480, color="#a8e6ff"), lambda t0: tag("MAISON", rt(s(211)), x=250, y=-480, color="#ffc4dc")],
     setOpts=DISC(SKY))

# 9. Alors, si tu es parfois plus irritable à la maison qu'à l'extérieur, demande-toi si tu n'as pas accumulé
#    trop de choses pendant ta journée.
shot(213, 225, "living", push(frame(0, 340, "adult", "medium", 1.0, 0.3), frame(0, 340, "adult", "close", 1.0, 0.3)),
     [lambda t0: N(pose=[[0, "idle"], [rt(s(219)), "cross"]], expr=[[0, "neutral"], [rt(s(219)), "annoyed"]])],
     [lambda t0: gauge([[0, 0.8], [rt(s(219)), 0.8], [rt(s(222)), 0.2]], dx=-175), lambda t0: sym("anger", rt(s(220)), 160, -90, 100)],
     setOpts=EVE, trans="whip")
shot(225, None, "disc", push(view(0, -170, 1300), view(0, -170, 1200)),
     [N(-170, 340, pose="think", expr="worried", look=0.6)],
     [lambda t0: {"type": "glass", "x": 200, "y": 340, "level": [[0, 0.3], [cut(236) - t0, 0.98]], "z": 9e4},
      lambda t0: {"type": "sym", "kind": "drop", "x": 200, "y": -120, "in": rt(s(230)), "size": 80},
      lambda t0: {"type": "sym", "kind": "?", "x": -20, "y": -330, "in": rt(s(236)), "size": 120}], setOpts=DISC(LAV))

KEY = [7, 17, 21, 34, 35, 37, 40, 45, 52, 57, 63, 67, 72, 79, 83, 85, 87, 91, 93, 97, 109, 112, 115, 117, 122, 131, 132, 148, 150, 162, 165, 168, 172, 178, 180, 182, 188, 191, 204, 212, 219, 230, 233]

for i in range(1, len(SHOTS)):
    SHOTS[i - 1]["t1"] = SHOTS[i]["t0"]
SHOTS[-1]["t1"] = DUR
tl = {"duration": DUR, "cast": cast, "shots": SHOTS, "cutPop": 0.045,
      "captions": captions(V.w, DUR, keywords=KEY), "captionStyle": {"y": 0.635, "size": 68, "outline": 9, "hl": "#ffd23f"}}
json.dump(tl, open(os.path.join(HERE, "work", "timeline.json"), "w"), ensure_ascii=False, indent=0)
print(f"{len(SHOTS)} shots, {len(tl['captions'])} captions, {DUR}s; avg shot {DUR / len(SHOTS):.2f}s")
