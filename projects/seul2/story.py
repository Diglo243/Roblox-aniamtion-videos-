"""« Aimer être seul, partie 2 » (Tu savais que…) : storyboard 2D synced on the voice-over.
Run: python3 projects/seul2/story.py  -> projects/seul2/work/timeline.json"""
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


def board(lines, t_write=None, brain=False, size=54, strike=None):
    d = {"type": "whiteboard", "x": 150, "y": -60, "z": -10, "w": 400, "h": 400, "lines": lines, "size": size, "brain": brain}
    if t_write is not None:
        d["writeAt"] = t_write
    if strike is not None:
        d["strike"] = strike
    return d


GROUP = [("lila", -230, 320), ("max", 230, 320), ("sami", -110, 240), ("kid3", 120, 230)]


def crowd(expr="joy", talking=False, poses=("explain", "laugh", "clap", "waveBoth")):
    out = []
    for i, (g, x, y) in enumerate(GROUP):
        kw = {"talk": [[0.2 * i, 20]]} if talking else {}
        out.append(A(g, x, y, pose=poses[i % len(poses)], expr=expr, look=0.6 if x < 0 else -0.6, **kw))
    return out


TWO = lambda d: [[0, frame2(-230, 230, 340, "adult", "two", 1.0, 0.3)], [d, frame2(-230, 230, 340, "adult", "two", 0.92, 0.3)]]
DUO = lambda d: [[0, frame2(-200, 200, 340, "adult", "two")], [d, frame2(-200, 200, 340, "adult", "two", 0.93)]]
MED = lambda d: [[0, frame(0, 340, "adult", "medium", 1.0, 0.3)], [d, frame(0, 340, "adult", "medium", 0.94, 0.3)]]
MC = lambda d: [[0, frame(0, 340, "adult", "medium")], [d, frame(0, 340, "adult", "close")]]

# 1. Tu savais que les psychologues ont découvert que certaines personnes qui préfèrent rester seules
#    ne sont pas forcément timides, antisociales ou malheureuses ?
shot(0, 4, "bedroom", MC, [N(pose="hold", holdItems=BOOK, expr="sweet", look=0.1)], setOpts=ROOM, blur=4)
shot(4, 8, "office", OC, [A("psy", -170, 340, pose="pointUp", expr="proud", holdItems={"L": "clipboard"}, look=0.3)],
     [board(["PSYCHO"], brain=True, size=58), lambda t0: {"type": "sym", "kind": "sparkle", "x": -40, "y": -330, "in": rt(s(6)), "size": 70}], trans="whip")
shot(8, 14, "living", push(view(0, -280, 1500), view(0, -280, 1400)),
     [N(-250, 340, pose="hold", holdItems=BOOK, expr="sweet", look=-0.2),
      A("lila", 120, 300, pose="explain", expr="joy", talk=[[0, 0.9]], look=0.7), A("max", 330, 290, pose="laugh", expr="laugh", look=-0.6),
      A("sami", 230, 230, pose="clap", expr="happy", talk=[[0.9, 1.8]], look=-0.4)],
     [{"type": "sym", "kind": "heart", "x": -250, "y": -270, "in": 0.8, "size": 60}])
shot(14, 18, "living", frame(0, 340, "adult", "close"), [N(expr=[[0, "neutral"], [0.4, "smug"]], pose="idle")], blur=6)
shot(18, 22, "living", push(frame(0, 340, "adult", "medium", 1.0, 0.34), frame(0, 340, "adult", "medium", 0.95, 0.34)),
     [N(pose=[[0, "idle"], [0.3, "shrug"]], expr=[[0, "confused"], [1.25, "smug"]])],
     [lambda t0: {"type": "tag", "text": "TIMIDE ?", "x": -100, "y": -330, "size": 58, "in": rt(s(18)), "trot": -0.1, "xAt": rt(s(21)) + 0.4 - rt(s(18))},
      lambda t0: {"type": "tag", "text": "ANTISOCIAL ?", "x": 90, "y": -210, "size": 58, "in": rt(s(19)), "trot": 0.08, "color": "#a8e6ff", "xAt": rt(s(21)) + 0.5 - rt(s(19))},
      lambda t0: {"type": "tag", "text": "MALHEUREUX ?", "x": -40, "y": -90, "size": 58, "in": rt(s(21)), "trot": -0.05, "color": "#ffc4dc", "xAt": 0.6}], blur=5)

# 2. En réalité, certaines personnes apprécient tellement leur tranquillité qu'elles peuvent passer une journée
#    entière sans chercher la compagnie des autres. Cela ne signifie pas qu'elles détestent les gens.
shot(22, 26, "bedroom", push(frame(0, 340, "adult", "full"), frame(0, 340, "adult", "medium")),
     [N(pose="hold", holdItems={"R": "mug"}, expr="proud")], setOpts=ROOM, blur=2, trans="whip")
shot(26, 31, "bedroom", push(frame(0, 340, "adult", "close"), frame(0, 340, "adult", "close", 0.92)),
     [N(pose="hold", holdItems={"R": "mug"}, expr="sweet", tilt=0.1)],
     [{"type": "sym", "kind": "heart", "x": -200, "y": -280, "in": 0.3, "size": 60},
      lambda t0: {"type": "text", "text": "tranquillité", "x": 0, "y": -420, "in": rt(s(29)), "size": 80, "color": "#a8e6ff"}], setOpts=ROOM, blur=6)
shot(31, 36, "plain", push(view(0, -150, 1500), view(0, -150, 1380)), [],
     [{"type": "bigclock", "x": 0, "y": -230, "r": 300, "speed": 9},
      lambda t0: {"type": "text", "text": "1 JOURNÉE", "x": 0, "y": 230, "in": rt(s(34)), "size": 120, "color": "#ffd23f"}],
     setOpts={"color": "#bfe3ff", "pattern": "dots"})
shot(36, 42, "bedroom", push(frame2(-250, 90, 340, "adult", "two"), frame2(-250, 90, 340, "adult", "two", 0.94)),
     [N(90, 340, pose="hold", holdItems=BOOK, expr=[[0, "sweet"], [0.8, "deadpan"], [1.5, "sweet"]], look=[[0, 0], [0.7, -0.8], [1.4, 0]])],
     [{"type": "table", "x": -250, "y": 380, "w": 230, "h": 230, "top": "#f2e2c6"}, {"type": "phonebuzz", "x": -250, "y": 150, "z": 390, "count": 7},
      lambda t0: {"type": "bubble", "text": "On sort ?", "x": -250, "y": -60, "in": rt(s(37)), "size": 44, "z": 9e5}], setOpts=ROOM, blur=2)
shot(42, 50, "living", DUO,
     [N(-200, 340, pose=[[0, "idle"], [0.4, "waveBoth"]], expr="joy", look=0.6), A("lila", 200, 330, pose="wave", expr="joy", look=-0.6)],
     [lambda t0: {"type": "tag", "text": "DÉTESTER LES GENS ?", "x": 0, "y": -250, "in": rt(s(46)), "size": 48, "color": "#ffc4dc", "xAt": 0.55},
      {"type": "sym", "kind": "heart", "x": 0, "y": -120, "in": 1.0, "size": 80}], blur=3)

# 3. Le plus surprenant, c'est qu'elles peuvent être sociables, rire avec leurs amis et aimer les sorties.
#    Pourtant, après plusieurs heures entourées, elles ressentent parfois le besoin de retrouver le calme,
#    comme si elles devaient recharger leurs batteries.
shot(50, 53, "office", frame(0, 340, "adult", "close"),
     [A("psy", 0, 340, pose=[[0, "idle"], [0.15, "face"]], expr="surprised")],
     [{"type": "sym", "kind": "!", "attach": "psy", "dx": 140, "dy": -60, "in": 0.15, "size": 100},
      {"type": "rays", "attach": "psy", "dy": 0, "in": 0.15, "z": 100, "s": 1.2}],
     fx=[{"type": "punch", "at": 0.15, "amt": 0.1}], blur=6, trans="whip")
shot(53, 58, "living", DUO,
     [lambda t0: N(-200, 340, pose="explain", expr="joy", talk=talk(55, 57), look=0.7),
      lambda t0: A("sami", 200, 330, pose="idle", expr="happy", look=-0.7)],
     [lambda t0: {"type": "bubble", "text": "Salut !", "attach": "nino", "dx": 60, "dy": -170, "in": rt(s(55)), "size": 44, "z": 9e5, "tail": "right"}], blur=4)
shot(58, 62, "living", TWO, [N(0, 360, pose="laugh", expr="laugh")] + crowd("laugh", poses=("laugh", "laugh", "clap", "laugh")),
     [lambda t0: {"type": "haha", "text": "HA HA !", "x": -170, "y": -380, "in": rt(s(58)), "size": 90}], setOpts=PARTY, blur=3)
shot(62, 66, "playground", push(view(0, -280, 1400), view(0, -280, 1300)),
     [lambda t0: N(0, 340, path=[[0, [-380, 340]], [t0 and (cut(66) - t0) + 0.2, [-40, 340]]], pathEase="linear", expr="joy"),
      lambda t0: A("lila", 0, 320, path=[[0, [-160, 320]], [(cut(66) - t0) + 0.2, [180, 320]]], pathEase="linear", expr="joy"),
      lambda t0: A("sami", 0, 300, path=[[0, [-560, 300]], [(cut(66) - t0) + 0.2, [-240, 300]]], pathEase="linear", expr="happy")],
     setOpts={"sign": "CINÉMA"})
shot(66, 71, "living", TWO,
     [N(0, 360, pose="idle", expr=[[0, "happy"], [1.0, "awkward"]])] + crowd(talking=True),
     [lambda t0: {"type": "battery", "attach": "nino", "dy": -190, "level": [[0, 1.0], [cut(71) - t0, 0.45]], "z": 9e5},
      lambda t0: {"type": "bubble", "text": "bla bla", "x": -200, "y": -360, "in": 0.3, "size": 40, "z": 9e5},
      lambda t0: {"type": "bubble", "text": "et là...", "x": 210, "y": -380, "in": 0.9, "size": 40, "z": 9e5}], setOpts=PARTY, blur=3)
shot(71, 80, "living", TWO,
     [lambda t0: N(0, 360, pose=[[0, "idle"], [rt(s(77)), "face"]], expr=[[0, "deadpan"], [rt(s(77)), "annoyed"]])] + crowd(talking=True),
     [lambda t0: {"type": "battery", "attach": "nino", "dy": -190, "level": [[0, 0.45], [cut(80) - t0, 0.08]], "z": 9e5},
      lambda t0: {"type": "bubble", "text": "bla bla bla", "x": 150, "y": -540, "in": 0.2, "size": 40, "z": 9e5},
      lambda t0: {"type": "thought", "text": "calme...", "size": 46, "attach": "nino", "dx": 170, "dy": -40, "in": rt(s(79)), "w": 240, "h": 140}],
     setOpts=PARTY, blur=3)
shot(80, 87, "bedroom", MED,
     [N(pose="hold", holdItems={"R": "mug"}, expr="proud")],
     [lambda t0: {"type": "battery", "attach": "nino", "dy": -190, "charging": True, "level": [[0, 0.08], [cut(87) - t0, 1.0]], "z": 9e5},
      lambda t0: {"type": "sym", "kind": "sparkle", "x": 220, "y": -200, "in": rt(s(85)), "size": 60}], setOpts=ROOM, blur=4, trans="whip")

# 4. En psychologie, cela peut notamment être lié à l'introversion. Les personnes introverties ont souvent tendance à
#    préférer les conversations profondes, les petits groupes et les activités individuelles plutôt que les environnements bruyants.
#    Cela ne veut pas dire qu'elles manquent de confiance ou qu'elles ne savent pas communiquer.
shot(87, 96, "office", OC, [A("psy", -170, 340, pose="point", expr="proud", holdItems={"L": "clipboard"}, look=0.6)],
     [lambda t0: board(["", "", "INTROVERSION"], rt(s(91)), brain=True, size=44)], trans="whip")
shot(96, 103, "bedroom", frame(0, 340, "adult", "close", 1.0, 0.3),
     [N(pose="think", expr="neutral", look=-0.4, tilt=-0.08)],
     [{"type": "thought", "bulb": True, "attach": "nino", "dx": 150, "dy": -120, "in": 0.4, "w": 200, "h": 150}], setOpts=ROOM, blur=6)
shot(103, 107, "living", DUO,
     [lambda t0: N(-200, 340, pose="explain", expr="happy", talk=talk(104, 105), look=0.7),
      lambda t0: A("lila", 200, 330, pose="think", expr="happy", look=-0.7)],
     [lambda t0: {"type": "bubble", "text": "Et toi, tu rêves\nde quoi ?", "attach": "nino", "dx": 90, "dy": -170, "in": rt(s(104)), "size": 40, "z": 9e5, "tail": "right"}], blur=4)
shot(107, 110, "living", push(frame2(-230, 230, 340, "adult", "two", 1.0, 0.3), frame2(-230, 230, 340, "adult", "two", 0.94, 0.3)),
     [N(0, 360, pose="hold", holdItems={"R": "mug"}, expr="joy"), A("lila", -230, 320, pose="hold", holdItems={"R": "mug"}, expr="happy", look=0.5),
      A("sami", 230, 320, pose="hold", holdItems={"R": "mug"}, expr="happy", look=-0.5)],
     [{"type": "tag", "text": "PETIT GROUPE", "x": 0, "y": -400, "in": 0.2, "size": 54, "color": "#9be7a8"}])
shot(110, 114, "bedroom", MC, [N(pose="hold", holdItems=BOOK, expr="proud", groove=True, app={"hat": "headphones"})],
     [{"type": "sym", "kind": "note", "x": -200, "y": -300, "in": 0.2, "size": 70},
      {"type": "sym", "kind": "note", "x": 220, "y": -380, "in": 0.5, "size": 60, "color": "#ff5d8f"}], setOpts=ROOM, blur=5)
shot(114, 119, "living", TWO,
     [lambda t0: N(0, 360, pose=[[0, "idle"], [0.2, "face"]], expr="annoyed")] + crowd("laugh", poses=("cheer", "waveBoth", "cheer", "clap")),
     [{"type": "text", "text": "BOUM BOUM", "x": 0, "y": -560, "in": 0.1, "size": 100, "color": "#ff5d8f", "trot": -0.08},
      {"type": "sym", "kind": "note", "x": -260, "y": -300, "in": 0.2, "size": 70}, {"type": "sym", "kind": "note", "x": 260, "y": -360, "in": 0.4, "size": 70}],
     fx=[{"type": "confetti", "from": 0}, {"type": "shake", "from": 0.1, "to": 9, "amt": 5}], setOpts=PARTY, blur=3)
shot(119, 128, "living", MED, [N(pose=[[0, "idle"], [0.3, "hips"]], expr="proud")],
     [{"type": "rays", "attach": "nino", "dy": 0, "in": 0.3, "z": 100, "s": 1.2},
      lambda t0: {"type": "tag", "text": "CONFIANCE", "x": 0, "y": -330, "in": rt(s(127)), "size": 58, "color": "#9be7a8"}], blur=5)
shot(128, 134, "living", DUO,
     [lambda t0: N(-200, 340, pose="explain", expr="joy", talk=talk(129, 133), look=0.7), A("sami", 200, 330, pose="idle", expr="happy", look=-0.7)],
     [lambda t0: {"type": "bubble", "text": "Je t'explique !", "attach": "nino", "dx": 80, "dy": -170, "in": rt(s(130)), "size": 42, "z": 9e5, "tail": "right"}], blur=4)

# 5. Mais voici une distinction importante : aimer être seul et souffrir de solitude sont deux choses différentes.
#    Une personne peut choisir de rester seule parce qu'elle apprécie sa tranquillité.
#    Une autre peut se sentir isolée alors qu'elle aimerait avoir davantage de liens avec les autres.
shot(134, 139, "office", OC, [A("psy", -170, 340, pose="pointUp", expr="neutral", look=0.3)],
     [lambda t0: board(["ÊTRE SEUL", "VS", "SOLITUDE"], rt(s(136)), size=54)], trans="whip")
shot(139, 143, "bedroom", MED, [N(pose="hold", holdItems=BOOK, expr="happy")],
     [lambda t0: {"type": "tag", "text": "BIEN DANS SA BULLE", "x": 0, "y": -330, "in": rt(s(140)), "size": 54, "color": "#9be7a8"}], setOpts=ROOM, blur=4)
shot(143, 150, "bedroom", MC,
     [lambda t0: A("sami", 0, 340, pose="cross", expr=[[0, "sad"], [rt(s(145)), "teary"]], look=-0.3)],
     fx=[{"type": "vignette", "color": "rgba(10,10,50,0.55)"}], setOpts=FRIEND_DARK, blur=4)
shot(150, 157, "bedroom", push(frame(0, 340, "adult", "full"), frame(0, 340, "adult", "medium", 1.0, 0.3)),
     [N(0, 340, pose="hold", holdItems=BOOK, expr="proud")],
     [lambda t0: {"type": "tag", "text": "CHOISI", "x": 0, "y": -330, "in": rt(s(153)), "size": 60, "color": "#9be7a8"}], setOpts=ROOM)
shot(157, 162, "bedroom", frame(0, 340, "adult", "close"), [N(pose="hold", holdItems={"R": "mug"}, expr="sweet", tilt=0.08)],
     [{"type": "sym", "kind": "heart", "x": -200, "y": -280, "in": 0.3, "size": 60}, {"type": "sym", "kind": "sparkle", "x": 210, "y": -330, "in": 0.6, "size": 60}],
     setOpts=ROOM, blur=6)
shot(162, 168, "bedroom", push(frame(0, 340, "adult", "full"), frame(0, 340, "adult", "medium", 1.0, 0.3)),
     [A("sami", 0, 340, pose="cross", expr="sad", look=0.4)],
     [lambda t0: {"type": "tag", "text": "ISOLÉ", "x": 0, "y": -330, "in": rt(s(167)), "size": 60, "color": "#b9c3cf"}],
     fx=[{"type": "vignette", "color": "rgba(10,10,50,0.5)"}], setOpts=FRIEND_DARK, trans="whip")
shot(168, 178, "bedroom", push(frame(0, 340, "adult", "medium", 1.0, 0.3), frame(0, 340, "adult", "close", 1.0, 0.3)),
     [A("sami", 0, 340, pose="phoneLook", holdItems={"R": "phone"}, expr="sad", look=0.1)],
     [lambda t0: {"type": "thought", "text": "des amis ?", "size": 40, "attach": "sami", "dx": 150, "dy": -130, "in": rt(s(171)), "w": 260, "h": 140},
      lambda t0: {"type": "sym", "kind": "heart", "x": 150, "y": -470, "in": rt(s(174)), "size": 50}],
     fx=[{"type": "vignette", "color": "rgba(10,10,50,0.45)"}], setOpts=FRIEND_DARK, blur=4)

# 6. Parfois, ceux qui parlent le moins ont simplement besoin de plus de temps avant de se sentir à l'aise avec quelqu'un.
shot(178, 184, "living", TWO, [N(0, 360, pose="hold", holdItems={"R": "mug"}, expr="sweet")] + crowd("joy", talking=True),
     [lambda t0: {"type": "bubble", "text": "...", "attach": "nino", "dx": 0, "dy": -170, "in": rt(s(183)), "size": 50, "z": 9e5}], blur=3, trans="whip")
shot(184, 191, "plain", push(view(0, -150, 1500), view(0, -150, 1380)), [],
     [{"type": "bigclock", "x": 0, "y": -230, "r": 300, "speed": 2},
      lambda t0: {"type": "text", "text": "+ DE TEMPS", "x": 0, "y": 230, "in": rt(s(188)), "size": 110, "color": "#ffd23f"}],
     setOpts={"color": "#ffe9b8", "pattern": "dots"})
shot(191, 199, "living", DUO,
     [lambda t0: N(-200, 340, pose=[[0, "idle"], [rt(s(195)), "laugh"]], expr=[[0, "awkward"], [rt(s(195)), "laugh"]], look=0.7),
      lambda t0: A("lila", 200, 330, pose=[[0, "explain"], [rt(s(195)), "laugh"]], expr=[[0, "happy"], [rt(s(195)), "laugh"]], talk=talk(191, 194), look=-0.7)],
     [lambda t0: {"type": "sym", "kind": "heart", "x": 0, "y": -340, "in": rt(s(196)), "size": 80}], blur=4)

# 7. Alors, sois honnête : quand tu as une journée entièrement libre, préfères-tu retrouver tes amis
#    ou profiter tranquillement de ta propre compagnie ?
shot(199, 202, "living", frame(0, 340, "adult", "close", 1.0, 0.3), [N(pose=[[0, "idle"], [0.2, "pointUp"]], expr="smug")],
     [lambda t0: {"type": "sym", "kind": "?", "attach": "nino", "dx": 150, "dy": -90, "in": rt(s(201)), "size": 120}],
     fx=[lambda t0: {"type": "punch", "at": rt(s(201)), "amt": 0.08}], setOpts=PARTY, blur=6, trans="whip")
shot(202, 212, "living", push(view(0, -300, 1550), view(0, -300, 1420)),
     [N(0, 350, pose="waveBoth", expr="joy"), A("lila", -260, 300, pose="cheer", expr="joy"), A("max", 270, 300, pose="waveBoth", expr="joy"),
      A("sami", -430, 250, pose="clap", expr="joy"), A("kid3", 440, 240, pose="cheer", expr="joy")],
     [lambda t0: {"type": "tag", "text": "TES AMIS", "x": 0, "y": -560, "in": rt(s(210)), "size": 70, "color": "#ffc4dc"}],
     fx=[{"type": "confetti", "from": 0}], setOpts=PARTY)
shot(212, None, "bedroom", push(frame(0, 340, "adult", "medium", 1.0, 0.3), frame(0, 340, "adult", "close", 1.0, 0.3)),
     [N(pose="hold", holdItems=BOOK, expr="proud", app={"hat": "headphones"})],
     [lambda t0: {"type": "tag", "text": "TA PROPRE COMPAGNIE", "attach": "nino", "dy": -190, "in": rt(s(214)), "size": 50, "color": "#a8e6ff"},
      lambda t0: {"type": "sym", "kind": "?", "x": 200, "y": -130, "in": rt(s(219)) + 0.2, "size": 120}], setOpts=ROOM, blur=5)

for i in range(1, len(SHOTS)):
    SHOTS[i - 1]["t1"] = SHOTS[i]["t0"]
SHOTS[-1]["t1"] = DUR
tl = {"duration": DUR, "cast": cast, "shots": SHOTS, "captions": captions(V.w, DUR), "captionStyle": {"y": 0.635, "size": 68, "outline": 9}}
json.dump(tl, open(os.path.join(HERE, "work", "timeline.json"), "w"), ensure_ascii=False, indent=0)
print(f"{len(SHOTS)} shots, {len(tl['captions'])} captions, {DUR}s; avg shot {DUR / len(SHOTS):.2f}s")
