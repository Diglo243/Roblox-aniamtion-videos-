"""« Le souvenir gênant qui revient » (DA v2) : storyboard 2D synced on the voice-over.
Run: python3 projects/souvenir/story.py  -> projects/souvenir/work/timeline.json"""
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



CLASS = {}
MEM = {"type": "memory"}
BURST = {"color": "#23205a"}


def teacher(x=-230, **kw):
    return A("prof_classe", x, 340, **kw)


def laughers(xs=(-150, 0, 150), y=-480, expr="laugh"):
    return [H(i, x, y, expr=expr) for i, x in zip(("max", "lila", "kid2"), xs)]


# 1. Tu savais que si tu repenses encore à une humiliation vécue il y a des années, ce n'est pas forcément
#    parce que tu n'arrives pas à tourner la page ?
shot(0, 9, "disc", PUSHC, [N(pose="think", expr="worried", look=-0.3)],
     [lambda t0: sym("?", rt(s(3)), 160, -90, 120), lambda t0: sym("scribble", rt(s(7)), -170, -60, 80)], setOpts=DISC(LAV))
shot(9, 16, "burst", push(view(0, -330, 1200), view(0, -330, 1100)),
     [H("nino", 0, -330, expr="awkward")] + [H(i, x, y, expr="laugh") for i, x, y in (("max", -260, -610), ("lila", 0, -680), ("kid2", 260, -610))],
     [lambda t0: tag("IL Y A DES ANNÉES", rt(s(14)), y=-90, color="#ffd23f", size=64)], fx=[MEM], setOpts=BURST, trans="whip")
shot(16, 23, "disc", MED, [N(pose="shrug", expr="confused")],
     [lambda t0: tag("PAS FORCÉMENT", rt(s(19)), color="#ffd23f")], setOpts=DISC(SKY), trans="whip")
shot(23, 29, "disc", PUSHC, [N(pose="hold", holdItems={"both": "book"}, expr="sweet")],
     [lambda t0: tag("TOURNER LA PAGE", rt(s(26)), color="#c7a6ff", xAt=rt(s(28)) + 0.25 - rt(s(26)))], setOpts=DISC(MINT))

# 2. Imagine Yanis. En classe, il répond à une question. Il se trompe. Quelques élèves rient.
#    La sonnerie retentit, tout le monde passe à autre chose. Mais pas lui.
shot(29, 31, "disc", MED, [N(pose=[[0, "idle"], [0.2, "wave"]], expr="joy")],
     [lambda t0: tag("YANIS", rt(s(30)), x=-130, y=-300, color="#ffd23f", size=66, trot=-0.1)], setOpts=DISC(VAN), trans="whip")
shot(31, 38, "classroom", push(view(0, -330, 1500), view(0, -330, 1400)),
     [lambda t0: teacher(-260, pose="point", expr="happy", look=0.6), lambda t0: N(200, 340, pose=[[0, "idle"], [rt(s(33)), "raise"]], expr="happy", talk=talk(34, 37), look=-0.5)],
     [{"type": "desk", "x": 200, "y": 420, "w": 360, "z": 9e4},
      lambda t0: bub("C'est 54 !", rt(s(34)), "nino", -40, -170, 42)], setOpts=CLASS)
shot(38, 41, "classroom", push(view(0, -330, 1500), view(0, -330, 1400)),
     [teacher(-260, pose="cross", expr="annoyed", look=0.6), N(200, 340, pose="idle", expr="awkward", look=-0.5)],
     [{"type": "desk", "x": 200, "y": 420, "w": 360, "z": 9e4},
      lambda t0: {"type": "sym", "kind": "cross", "x": 0, "y": -620, "in": rt(s(40)), "size": 200}],
     fx=[lambda t0: {"type": "punch", "at": rt(s(40)), "amt": 0.06}], setOpts=CLASS)
shot(41, 44, "classroom", push(frame2(-230, 230, 340, "adult", "two", 1.0, 0.3), frame2(-230, 230, 340, "adult", "two", 0.93, 0.3)),
     [A("max", -240, 330, pose="laugh", expr="laugh", look=0.6), A("lila", 0, 345, pose="laugh", expr="laugh"), A("kid2", 240, 330, pose="point", expr="laugh", look=-0.6, app={"age": "preteen"})],
     [lambda t0: {"type": "haha", "text": "HA HA HA", "x": 0, "y": -330, "in": rt(s(43)), "size": 90}], setOpts=CLASS)
shot(44, 47, "classroom", push(view(0, -70, 1150), view(0, -70, 1050)), [N(0, 340, pose="face", expr="shock")],
     [lambda t0: {"type": "text", "text": "DRIIING !", "x": 0, "y": -430, "in": rt(s(45)), "size": 120, "color": "#ffd23f", "trot": -0.06}],
     fx=[lambda t0: {"type": "shake", "from": rt(s(45)), "to": rt(s(47)), "amt": 6}], setOpts=dict(CLASS, boardX=-120))
shot(47, 54, "playground", push(view(0, -180, 1450), view(0, -180, 1330)),
     [lambda t0, g=g, x=x: A(g, 0, 330, path=[[0, [x, 330]], [cut(54) - t0, [x + 620, 330]]], pathEase="linear", expr="joy", talk=[[0.2, 2]] if g == "lila" else None)
      for g, x in (("max", -250), ("lila", -480), ("kid2", -700))],
     [lambda t0: bub("On mange quoi ?", 0.4, "lila", 0, -160, 36)], setOpts={"sign": "COLLÈGE"})
shot(54, 57, "spot", push(frame(0, 340, "adult", "full"), frame(0, 340, "adult", "medium", 1.0, 0.3)), [N(pose="cross", expr="sad")],
     [lambda t0: sym("drop", rt(s(56)), 150, -60, 70)], setOpts={"x": 0})

# 3. Le soir, il repense à la scène. Des années plus tard, une simple phrase lui rappelle ce moment. Il revoit les visages.
shot(57, 64, "bedroom", BC, [BEDNINO(expr="worried", look=0.3)],
     BED + [lambda t0: th("HA HA HA", HEADX + 180, HEADY - 250, rt(s(60)), 40, 300, 170)], fx=DARK, setOpts=NIGHT, trans="whip")
shot(64, 68, "disc", MED, [N(pose="hold", holdItems={"R": "mug"}, expr="neutral")],
     [lambda t0: tag("+5 ANS", rt(s(65)), x=-130, y=-300, color="#ffd23f", size=66, trot=-0.1)], setOpts=DISC(PEACH), trans="whip")
shot(68, 75, "living", DUO,
     [lambda t0: N(-200, 340, pose="hold", holdItems={"R": "mug"}, expr=[[0, "happy"], [rt(s(72)), "shock"]], look=0.6, tremble=[[rt(s(72)), 9]]),
      lambda t0: A("lea", 200, 330, pose="explain", expr="laugh", look=-0.6, talk=talk(68, 71))],
     [lambda t0: bub("Tu te trompes !", rt(s(69)), "lea", -60, -170, 40),
      lambda t0: {"type": "sym", "kind": "!", "attach": "nino", "dx": 130, "dy": -80, "in": rt(s(72)), "size": 100}],
     fx=[lambda t0: {"type": "punch", "at": rt(s(72)), "amt": 0.07}, lambda t0: {"type": "ring", "at": rt(s(72)), "x": -200, "y": -400}])
shot(75, 79, "burst", push(view(0, -330, 1200), view(0, -330, 1080)),
     [H("nino", 0, -330, expr="shock")] + [H(i, x, y, expr="laugh") for i, x, y in (("max", -260, -610), ("lila", 0, -680), ("kid2", 260, -610))],
     [], fx=[MEM], setOpts=BURST)

# 4. Pourquoi son cerveau conserve-t-il longtemps un souvenir gênant ?
shot(79, 87, "burst", push(view(0, -260, 900), view(0, -260, 820)), [A("neuro", 0, 80, pose="shrug", expr="confused", look=0.2)],
     [{"type": "sym", "kind": "?", "x": -270, "y": -380, "in": 0.2, "size": 120},
      lambda t0: tag("SOUVENIR GÊNANT", rt(s(85)), y=-620, color="#ffc4dc", size=56)], setOpts=BURST, trans="whip")

# 5. Des recherches sur la rumination montrent que repenser à un événement négatif peut le faire paraître plus proche
#    dans le temps. En 2015, trois études (...) ont observé ce phénomène après des événements liés à la colère,
#    à la culpabilité ou à la tristesse.
shot(87, 94, "lab", push(view(0, -320, 1450), view(0, -320, 1350)),
     [A("psy", -170, 340, pose="point", expr="proud", holdItems={"L": "clipboard"}, look=0.6)],
     [lambda t0: board(["RUMINATION"], None, size=46, ats=[rt(s(91))])], trans="whip")
shot(94, 99, "disc", MED, [N(pose="think", expr="worried", look=-0.3)],
     [lambda t0: sym("loop", 0.2, 150, -110, 130), lambda t0: nth("encore...", rt(s(97)))], setOpts=DISC(LAV))
shot(99, 108, "disc", push(view(0, -250, 1300), view(0, -250, 1200)), [],
     [lambda t0: {"type": "timeline", "x": 0, "y": -250, "w": 560, "pos": [[0, 0.05], [rt(s(103)), 0.12], [rt(s(107)), 0.85]], "left": "5 ANS"},
      lambda t0: {"type": "text", "text": "PLUS PROCHE", "x": 0, "y": -620, "in": rt(s(104)), "size": 90, "color": "#ffd23f"}], setOpts=DISC(SKY))
shot(108, 121, "lab", push(view(0, -320, 1450), view(0, -320, 1350)),
     [A("psy", -200, 340, pose="hold", expr="happy", holdItems={"L": "clipboard"}, look=0.5), lambda t0: A("prof", 200, 340, pose="explain", expr="proud", look=-0.5, talk=[[0, 3]])],
     [lambda t0: tag("2015", rt(s(109)), y=-560, size=70, color="#ffd23f"),
      lambda t0: tag("3 ÉTUDES", rt(s(111)), y=-460, size=56, color="#a8e6ff")])
shot(121, 128, "lab", push(view(0, -320, 1450), view(0, -320, 1350)),
     [A("prof", -170, 340, pose="point", expr="proud", look=0.6)],
     [lambda t0: board(["COLÈRE", "CULPABILITÉ", "TRISTESSE"], None, size=40, ats=[rt(s(131)) - 2.2, rt(s(134)) - 2.6, rt(s(138)) - 3.4])])
shot(128, 133, "disc", push(view(0, -330, 1000), view(0, -330, 920)), [H("nino", 0, -380, expr="angry", tremble=[[0, 9]])],
     [lambda t0: tag("COLÈRE", rt(s(131)), y=-690, color="#ff8f8f", size=62), {"type": "sym", "kind": "anger", "x": 200, "y": -560, "in": 0.2, "size": 100}],
     setOpts=DISC(PEACH), trans="whip")
shot(133, 135, "disc", push(view(0, -330, 1000), view(0, -330, 920)), [H("nino", 0, -380, expr="awkward")],
     [tag("CULPABILITÉ", 0.05, y=-690, color="#c7a6ff", size=56)], setOpts=DISC(LAV))
shot(135, 139, "disc", push(view(0, -330, 1000), view(0, -330, 920)), [H("nino", 0, -380, expr="teary")],
     [lambda t0: tag("TRISTESSE", rt(s(138)), y=-690, color="#a8e6ff", size=60), {"type": "sym", "kind": "drop", "x": -200, "y": -560, "in": 0.2, "size": 80}],
     setOpts=DISC(SKY))

# 6. À force de revisiter une scène, tu ne fais pas que t'en souvenir : tu lui redonnes une place dans ton présent.
shot(139, 152, "living", push(view(0, -80, 1150), view(-30, -80, 1050)),
     [N(-170, 340, pose="cross", expr="tired", look=0.7)],
     [{"type": "screen", "x": 160, "y": -330, "w": 400, "h": 280, "z": -5}, lambda t0: sym("loop", rt(s(142)), 150, -110, 110)],
     setOpts=EVE, trans="whip")
shot(152, 160, "disc", PUSHC, [N(pose="idle", expr="worried", look=0.3)],
     [lambda t0: nth("HA HA HA", 0.2, 120, -200, 50, 340, 180), lambda t0: tag("TON PRÉSENT", rt(s(158)), color="#ffd23f")], setOpts=DISC(ROSE))

# 7. Une humiliation touche aussi à la manière dont tu imagines être vu par les autres. Ton esprit rejoue la scène,
#    comme s'il cherchait une réponse parfaite ou un moyen d'éviter que cela recommence.
shot(160, 175, "spot", push(view(0, -100, 1350), view(0, -100, 1250)),
     [N(pose="cross", expr="awkward")] + [H(i, x, y, expr="deadpan") for i, x, y in (("max", -280, -620), ("lila", 280, -620), ("kid2", -380, -340), ("sami", 380, -340))],
     [lambda t0: tag("LE REGARD DES AUTRES", rt(s(170)), y=-470, color="#c7a6ff", size=46)], setOpts={"x": 0}, trans="whip")
shot(175, 180, "classroom", push(view(0, -330, 1500), view(0, -330, 1400)),
     [teacher(-260, pose="cross", expr="annoyed", look=0.6), N(200, 340, pose="idle", expr="awkward", look=-0.5)],
     [{"type": "desk", "x": 200, "y": 420, "w": 360, "z": 9e4}, {"type": "sym", "kind": "loop", "x": 0, "y": -650, "in": 0.2, "size": 140}],
     fx=[MEM], setOpts=CLASS)
shot(180, 186, "disc", MED, [N(pose="think", expr="neutral", look=-0.3)],
     [{"type": "thought", "bulb": True, "attach": "nino", "dx": 130, "dy": -150, "in": 0.2, "w": 200, "h": 150},
      lambda t0: tag("LA RÉPONSE PARFAITE", rt(s(184)), color="#ffd23f", size=48)], setOpts=DISC(VAN))
shot(186, 193, "disc", MED, [lambda t0: N(pose=[[0, "idle"], [rt(s(189)), "fist"]], expr=[[0, "neutral"], [rt(s(189)), "angry"]])],
     [lambda t0: tag("PLUS JAMAIS ÇA", rt(s(190)), color="#ff8f8f", size=52)], setOpts=DISC(PEACH))

# 8. Mais voici le piège : les autres ont peut-être oublié cette scène depuis longtemps, alors que toi,
#    tu continues à la regarder comme si elle venait d'arriver.
shot(193, 197, "lab", frame(0, 340, "adult", "close"), [A("psy", 0, 340, pose="pointUp", expr="neutral")],
     [{"type": "sym", "kind": "!", "attach": "psy", "dx": 150, "dy": -60, "in": 0.1, "size": 100}],
     fx=[lambda t0: {"type": "ring", "at": rt(s(196)), "x": 0, "y": -420}], blur=6, trans="whip")
shot(197, 206, "playground", push(frame2(-230, 230, 340, "adult", "two", 1.0, 0.3), frame2(-230, 230, 340, "adult", "two", 0.93, 0.3)),
     [A("max", -240, 330, pose="shrug", expr="confused", look=0.3), A("lila", 0, 345, pose="phoneLook", holdItems={"R": "phone"}, expr="happy"),
      A("kid2", 240, 330, pose="idle", expr="confused", look=-0.3, app={"age": "preteen"})],
     [lambda t0: bub("Quelle scène ?", rt(s(201)), "max", 40, -160, 38), lambda t0: tag("OUBLIÉ", rt(s(205)), y=-430, color="#9be7a8")],
     setOpts={"sign": "COLLÈGE"})
shot(206, 219, "living", push(view(0, -80, 1150), view(-30, -80, 1050)),
     [lambda t0: N(-170, 340, pose="cross", expr=[[0, "tired"], [rt(s(213)), "worried"]], look=0.7)],
     [{"type": "screen", "x": 160, "y": -330, "w": 400, "h": 280, "z": -5},
      lambda t0: tag("COMME HIER", rt(s(217)), x=160, y=-540, color="#ffd23f")], setOpts=EVE)

# 9. La prochaine fois que ce souvenir revient, rappelle-toi qu'un moment gênant ne résume pas qui tu es.
shot(219, 226, "disc", MED, [N(pose="think", expr="neutral", look=-0.3)],
     [lambda t0: nth("HA HA...", rt(s(224)), 120, -200, 44, 280, 160)], setOpts=DISC(LAV), trans="whip")
shot(226, 236, "disc", PUSHC, [lambda t0: N(pose=[[0, "idle"], [rt(s(229)), "hips"]], expr=[[0, "neutral"], [rt(s(229)), "proud"]])],
     [lambda t0: {"type": "rays", "attach": "nino", "dy": 0, "in": rt(s(229)), "z": 100, "s": 1.2},
      lambda t0: tag("1 MOMENT ≠ TOI", rt(s(231)), color="#9be7a8", size=56)], setOpts=DISC(MINT))

# 10. Et toi, quelle situation embarrassante ton cerveau ressort-il encore ?
shot(236, None, "burst", push(view(0, -260, 900), view(0, -260, 820)), [A("neuro", 0, 80, pose="pointUp", expr="smug", look=0.2, talk=[[0.1, 2.5]])],
     [lambda t0: {"type": "sym", "kind": "?", "x": 270, "y": -380, "in": rt(s(238)), "size": 130},
      lambda t0: tag("TON SOUVENIR ?", rt(s(240)), y=-620, color="#ffd23f", size=56)], setOpts=BURST)

KEY = [9, 15, 28, 30, 32, 37, 40, 43, 45, 56, 63, 70, 78, 85, 86, 91, 98, 104, 107, 109, 111, 124, 131, 134, 138, 142, 159, 171, 174, 179, 185, 192, 196, 201, 205, 213, 218, 224, 229, 235, 240]

for i in range(1, len(SHOTS)):
    SHOTS[i - 1]["t1"] = SHOTS[i]["t0"]
SHOTS[-1]["t1"] = DUR
tl = {"duration": DUR, "cast": cast, "shots": SHOTS, "cutPop": 0.045,
      "captions": captions(V.w, DUR, keywords=KEY), "captionStyle": {"y": 0.635, "size": 68, "outline": 9, "hl": "#ffd23f"}}
json.dump(tl, open(os.path.join(HERE, "work", "timeline.json"), "w"), ensure_ascii=False, indent=0)
print(f"{len(SHOTS)} shots, {len(tl['captions'])} captions, {DUR}s; avg shot {DUR / len(SHOTS):.2f}s")
