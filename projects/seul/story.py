"""« Aimer être seul » (Tu savais que…) : storyboard 2D synced on the voice-over.
Run: python3 projects/seul/story.py  -> projects/seul/work/timeline.json"""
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


# 1. Tu savais que les psychologues ont découvert que certaines personnes qui préfèrent rester seules
#    ne sont pas forcément timides, antisociales ou malheureuses ?
shot(0, 4, "bedroom", push(frame(0, 340, "adult", "medium"), frame(0, 340, "adult", "close")),
     [N(pose="hold", holdItems=BOOK, expr="sweet", look=0.1)], setOpts=ROOM, blur=4)

shot(4, 8, "office", push(view(0, -40, 1300), view(0, -40, 1220)),
     [A("psy", -170, 340, pose="pointUp", expr="proud", holdItems={"L": "clipboard"}, look=0.3)],
     [{"type": "whiteboard", "x": 150, "y": -60, "z": -10, "w": 400, "h": 400, "lines": ["PSYCHO"], "size": 58, "brain": True},
      lambda t0: {"type": "sym", "kind": "sparkle", "x": -20, "y": -360, "in": rt(s(6)), "size": 70}], trans="whip")

shot(8, 14, "living", push(view(0, -280, 1500), view(0, -280, 1400)),
     [N(-250, 340, pose="hold", holdItems=BOOK, expr="sweet", look=-0.2),
      lambda t0: A("lila", 120, 300, pose="explain", expr="joy", talk=[[0, 0.9]], look=0.7),
      lambda t0: A("max", 330, 290, pose="laugh", expr="laugh", look=-0.6),
      lambda t0: A("sami", 230, 230, pose="clap", expr="happy", talk=[[0.9, 1.8]], look=-0.4)],
     [{"type": "sym", "kind": "heart", "x": -250, "y": -270, "in": 0.8, "size": 60}])

shot(14, 18, "living", frame(0, 340, "adult", "close"),
     [N(expr=[[0, "neutral"], [0.4, "smug"]], look=0, pose="idle")], blur=6)

shot(18, 22, "living", push(frame(0, 340, "adult", "medium", 1.0, 0.34), frame(0, 340, "adult", "medium", 0.95, 0.34)),
     [N(pose=[[0, "idle"], [0.3, "shrug"]], expr=[[0, "confused"], [1.25, "smug"]])],
     [lambda t0: {"type": "tag", "text": "TIMIDE ?", "x": -100, "y": -330, "size": 58, "in": rt(s(18)), "trot": -0.1, "xAt": rt(s(21)) + 0.4 - rt(s(18))},
      lambda t0: {"type": "tag", "text": "ANTISOCIAL ?", "x": 90, "y": -210, "size": 58, "in": rt(s(19)), "trot": 0.08, "color": "#a8e6ff", "xAt": rt(s(21)) + 0.5 - rt(s(19))},
      lambda t0: {"type": "tag", "text": "MALHEUREUX ?", "x": -40, "y": -90, "size": 58, "in": rt(s(21)), "trot": -0.05, "color": "#ffc4dc", "xAt": 0.6}],
     blur=5)

# 2. En réalité, certaines personnes apprécient tellement leur tranquillité qu'elles peuvent passer
#    plusieurs heures seules sans ressentir le moindre besoin de parler à quelqu'un.
shot(22, 26, "bedroom", push(frame(0, 340, "adult", "full"), frame(0, 340, "adult", "medium")),
     [N(pose="hold", holdItems={"R": "mug"}, expr="proud")], setOpts=ROOM, blur=2)

shot(26, 31, "bedroom", push(frame(0, 340, "adult", "close"), frame(0, 340, "adult", "close", 0.92)),
     [N(pose="hold", holdItems={"R": "mug"}, expr="sweet", tilt=0.1)],
     [{"type": "sym", "kind": "heart", "x": -200, "y": -280, "in": 0.3, "size": 60},
      {"type": "sym", "kind": "sparkle", "x": 210, "y": -330, "in": 0.6, "size": 60},
      lambda t0: {"type": "text", "text": "tranquillité", "x": 0, "y": -420, "in": rt(s(29)), "size": 80, "color": "#a8e6ff"}], setOpts=ROOM, blur=6)

shot(31, 36, "plain", push(view(0, -150, 1500), view(0, -150, 1380)), [],
     [{"type": "bigclock", "x": 0, "y": -230, "r": 300, "speed": 7},
      lambda t0: {"type": "text", "text": "+ 5 H", "x": 0, "y": 230, "in": rt(s(34)), "size": 140, "color": "#ffd23f"}],
     setOpts={"color": "#bfe3ff", "pattern": "dots"})

shot(36, 45, "bedroom", push(frame2(-250, 90, 340, "adult", "two"), frame2(-250, 90, 340, "adult", "two", 0.94)),
     [N(90, 340, pose="hold", holdItems=BOOK, expr=[[0, "sweet"], [1.1, "deadpan"], [2.0, "sweet"]], look=[[0, 0], [1.0, -0.8], [1.8, 0]])],
     [{"type": "table", "x": -250, "y": 380, "w": 230, "h": 230, "top": "#f2e2c6"}, {"type": "phonebuzz", "x": -250, "y": 150, "z": 390, "count": 12},
      lambda t0: {"type": "bubble", "text": "Tu fais quoi ?", "x": -250, "y": -60, "in": rt(s(39)), "size": 44, "z": 9e5},
      lambda t0: {"type": "bubble", "text": "Allôôô ?", "x": -180, "y": -230, "in": rt(s(42)), "size": 44, "z": 9e5}],
     setOpts=ROOM, blur=2)

# 3. Mais le plus surprenant, c'est que ces personnes ne détestent pas forcément les autres.
#    Elles préfèrent simplement choisir quand elles veulent être entourées.
shot(45, 49, "office", frame(0, 340, "adult", "close"),
     [A("psy", 0, 340, pose=[[0, "idle"], [0.15, "face"]], expr="surprised")],
     [{"type": "sym", "kind": "!", "attach": "psy", "dx": 140, "dy": -60, "in": 0.15, "size": 100},
      {"type": "rays", "attach": "psy", "dy": 0, "in": 0.15, "z": 100, "s": 1.2}],
     fx=[{"type": "punch", "at": 0.15, "amt": 0.1}], blur=6, trans="whip")

shot(49, 59, "living", push(frame2(-240, 240, 340, "adult", "two", 1.0, 0.3), frame2(-240, 240, 340, "adult", "two", 0.92, 0.3)),
     [N(0, 350, pose=[[0, "idle"], [0.6, "waveBoth"]], expr="joy"),
      A("lila", -240, 320, pose="wave", expr="joy", look=0.6), A("sami", 240, 320, pose="cheer", expr="joy", look=-0.6)],
     [{"type": "sym", "kind": "heart", "x": 0, "y": -330, "in": 1.2, "size": 80}], setOpts=PARTY, blur=3)

shot(59, 68, "bedroom", push(frame(0, 340, "adult", "medium", 1.0, 0.24), frame(0, 340, "adult", "medium", 0.94, 0.24)),
     [lambda t0: N(pose="hold", expr=[[0, "annoyed"], [rt(s(65)), "joy"]],
                   holdItems=[[0, {"both": {"kind": "sign", "text": "PAS DISPO", "color": "#ff9a9a"}}], [rt(s(65)), {"both": {"kind": "sign", "text": "DISPO !", "color": "#9be7a8"}}]],
                   hop=[[rt(s(65)), rt(s(65)) + 0.4]])],
     setOpts=ROOM, blur=4)

# 4. Certaines aiment lire, réfléchir, écouter de la musique ou simplement profiter du silence.
shot(68, 71, "bedroom", frame(0, 340, "adult", "close"),
     [N(pose="hold", holdItems=BOOK, expr="happy", look=0.1)],
     [{"type": "sym", "kind": "sparkle", "x": 190, "y": -260, "in": 0.3, "size": 60}], setOpts=ROOM, blur=6, trans="whip")

shot(71, 72, "bedroom", frame(0, 340, "adult", "close", 1.0, 0.3),
     [N(pose="think", expr="neutral", look=-0.4, tilt=-0.08)],
     [{"type": "thought", "bulb": True, "attach": "nino", "dx": 150, "dy": -120, "in": 0.05, "w": 200, "h": 150}], setOpts=ROOM, blur=6)

shot(72, 77, "bedroom", push(frame(0, 340, "adult", "medium"), frame(0, 340, "adult", "close")),
     [N(pose="idle", expr="proud", groove=True, app={"hat": "headphones"})],
     [{"type": "sym", "kind": "note", "x": -200, "y": -300, "in": 0.2, "size": 70},
      {"type": "sym", "kind": "note", "x": 220, "y": -380, "in": 0.5, "size": 60, "color": "#ff5d8f"},
      {"type": "sym", "kind": "note", "x": 170, "y": -150, "in": 0.9, "size": 50, "color": "#3e6fb5"}], setOpts=ROOM, blur=5)

shot(77, 81, "bedroom", push(view(0, -280, 1550), view(20, -320, 1350)),
     [N(80, 330, pose="hold", holdItems={"R": "mug"}, expr="proud")],
     [lambda t0: {"type": "text", "text": "chut...", "x": 80, "y": -330, "in": rt(s(79)), "size": 70, "color": "#ffffff"}],
     fx=[{"type": "vignette", "color": "rgba(30,20,70,0.35)"}], setOpts=ROOM)

# 5. Et contrairement aux idées reçues, elles peuvent parfaitement apprécier les conversations
#    et avoir une vie sociale épanouie.
shot(81, 86, "office", push(view(0, -40, 1300), view(0, -40, 1220)),
     [A("psy", -170, 340, pose="point", expr="smug", look=0.6)],
     [lambda t0: {"type": "whiteboard", "x": 150, "y": -60, "z": -10, "w": 400, "h": 400, "lines": ["IDÉES", "REÇUES"], "size": 64, "strike": rt(s(85)) + 0.1}],
     trans="whip")

shot(86, 92, "living", push(frame2(-200, 200, 340, "adult", "two"), frame2(-200, 200, 340, "adult", "two", 0.93)),
     [lambda t0: N(-200, 340, pose="explain", expr="joy", talk=talk(86, 88), look=0.7),
      lambda t0: A("lila", 200, 330, pose=[[0, "idle"], [rt(s(89)), "explain"]], expr="joy", talk=talk(89, 91), look=-0.7)],
     [lambda t0: {"type": "bubble", "text": "bla bla", "x": -230, "y": -330, "in": rt(s(87)), "size": 44, "z": 9e5, "tail": "right"},
      lambda t0: {"type": "bubble", "text": "haha !", "x": 230, "y": -330, "in": rt(s(90)), "size": 44, "z": 9e5, "tail": "left"}],
     setOpts={"party": False}, blur=4)

shot(92, 98, "living", push(view(0, -300, 1550), view(0, -290, 1430)),
     [N(0, 350, pose="cheer", expr="laugh"), A("lila", -260, 300, pose="clap", expr="laugh"), A("max", 270, 300, pose="laugh", expr="laugh"),
      A("sami", -430, 250, pose="waveBoth", expr="joy"), A("kid3", 440, 240, pose="cheer", expr="joy")],
     fx=[{"type": "confetti", "from": 0.2}], setOpts=PARTY)

# 6. Mais il existe une différence importante : aimer être seul n'est pas la même chose
#    que s'isoler parce qu'on souffre ou qu'on a peur des autres.
shot(98, 104, "office", push(view(0, -40, 1300), view(0, -40, 1220)),
     [A("psy", -170, 340, pose="pointUp", expr="neutral", look=0.3)],
     [lambda t0: {"type": "whiteboard", "x": 150, "y": -60, "z": -10, "w": 400, "h": 400, "lines": ["ÊTRE SEUL", "VS", "S'ISOLER"], "size": 54, "writeAt": rt(s(101))}],
     trans="whip")

shot(104, 113, "bedroom", push(frame(0, 340, "adult", "medium", 1.0, 0.3), frame(0, 340, "adult", "medium", 0.95, 0.3)),
     [N(pose="hold", holdItems=BOOK, expr="happy")],
     [lambda t0: {"type": "tag", "text": "BIEN DANS SA BULLE", "x": 0, "y": -330, "in": rt(s(105)), "size": 54, "color": "#9be7a8"}],
     setOpts=ROOM, blur=4)

shot(113, 123, "bedroom", push(frame(0, 340, "adult", "medium"), frame(0, 340, "adult", "close")),
     [lambda t0: A("sami", 0, 340, pose=[[0, "cross"], [rt(s(120)), "face"]], expr=[[0, "sad"], [rt(s(116)), "teary"], [rt(s(120)), "shock"]], look=-0.3)],
     [lambda t0: {"type": "sym", "kind": "!", "attach": "sami", "dx": 140, "dy": -60, "in": rt(s(120)), "size": 90}],
     fx=[{"type": "vignette", "color": "rgba(10,10,50,0.55)"}, lambda t0: {"type": "shake", "from": rt(s(120)), "to": rt(s(120)) + 0.35, "amt": 8}],
     setOpts=FRIEND_DARK, blur=4)

# 7. En psychologie, on sait notamment que les personnes introverties peuvent trouver les interactions
#    sociales plus fatigantes et avoir besoin de moments de calme pour récupérer.
shot(123, 132, "office", push(view(0, -40, 1300), view(0, -40, 1220)),
     [A("psy", -170, 340, pose="point", expr="proud", holdItems={"L": "clipboard"}, look=0.6)],
     [lambda t0: {"type": "whiteboard", "x": 150, "y": -60, "z": -10, "w": 400, "h": 400, "lines": ["", "", "INTROVERTI"], "size": 50, "brain": True, "writeAt": rt(s(125))}],
     trans="whip")

shot(132, 139, "living", push(frame2(-230, 230, 340, "adult", "two", 1.0, 0.3), frame2(-230, 230, 340, "adult", "two", 0.92, 0.3)),
     [lambda t0: N(0, 360, pose=[[0, "idle"], [rt(s(137)), "face"]], expr=[[0, "happy"], [rt(s(135)), "awkward"], [rt(s(137)), "deadpan"]]),
      A("lila", -230, 320, pose="explain", expr="joy", talk=[[0, 9]], look=0.7), A("max", 230, 320, pose="explain", expr="laugh", talk=[[0.3, 9]], look=-0.7),
      A("sami", -110, 240, pose="clap", expr="joy", talk=[[0.6, 9]]), A("kid3", 120, 230, pose="waveBoth", expr="joy", talk=[[0.2, 9]])],
     [lambda t0: {"type": "battery", "attach": "nino", "dy": -190, "level": [[0, 1.0], [rt(s(138)) + 0.3, 0.1]], "z": 9e5},
      lambda t0: {"type": "bubble", "text": "bla bla", "x": -200, "y": -360, "in": rt(s(134)), "size": 40, "z": 9e5},
      lambda t0: {"type": "bubble", "text": "et là...", "x": 210, "y": -380, "in": rt(s(135)), "size": 40, "z": 9e5},
      lambda t0: {"type": "bubble", "text": "bla bla bla", "x": 120, "y": -520, "in": rt(s(136)), "size": 40, "z": 9e5}],
     setOpts=PARTY, blur=3)

shot(139, 148, "bedroom", push(frame(0, 340, "adult", "medium", 1.0, 0.3), frame(0, 340, "adult", "medium", 0.94, 0.3)),
     [N(pose="hold", holdItems={"R": "mug"}, expr="proud")],
     [lambda t0: {"type": "battery", "attach": "nino", "dy": -190, "charging": True, "level": [[0, 0.1], [rt(s(147)) + 0.4, 1.0]], "z": 9e5},
      lambda t0: {"type": "sym", "kind": "sparkle", "x": 220, "y": -200, "in": rt(s(147)), "size": 60}], setOpts=ROOM, blur=4)

# 8. Alors, voici une question : si tu pouvais choisir entre passer toute une journée avec tes amis
#    ou rester tranquillement seul chez toi, que choisirais-tu ?
shot(148, 152, "living", frame(0, 340, "adult", "close", 1.0, 0.3),
     [N(pose=[[0, "idle"], [0.2, "pointUp"]], expr="smug")],
     [lambda t0: {"type": "sym", "kind": "?", "attach": "nino", "dx": 150, "dy": -90, "in": rt(s(151)), "size": 120}],
     fx=[lambda t0: {"type": "punch", "at": rt(s(151)), "amt": 0.08}], setOpts=PARTY, blur=6, trans="whip")

shot(152, 164, "living", push(view(0, -300, 1550), view(0, -300, 1420)),
     [N(0, 350, pose="waveBoth", expr="joy"), A("lila", -260, 300, pose="cheer", expr="joy"), A("max", 270, 300, pose="waveBoth", expr="joy"),
      A("sami", -430, 250, pose="clap", expr="joy"), A("kid3", 440, 240, pose="cheer", expr="joy")],
     [lambda t0: {"type": "tag", "text": "AVEC TES AMIS", "x": 0, "y": -560, "in": rt(s(161)), "size": 64, "color": "#ffc4dc"}],
     fx=[{"type": "confetti", "from": 0}], setOpts=PARTY)

shot(164, 170, "bedroom", push(frame(0, 340, "adult", "medium", 1.0, 0.3), frame(0, 340, "adult", "close", 1.0, 0.3)),
     [N(pose="hold", holdItems=BOOK, expr="proud", app={"hat": "headphones"})],
     [lambda t0: {"type": "tag", "text": "SEUL CHEZ TOI", "x": 0, "y": -330, "in": rt(s(165)), "size": 60, "color": "#a8e6ff"}], setOpts=ROOM, blur=5)

shot(170, 172, "plain", push(view(0, -150, 1450), view(0, -150, 1330)), [],
     [{"type": "tag", "text": "AVEC TES AMIS", "x": 0, "y": -520, "in": 0.0, "size": 84, "color": "#ffc4dc", "trot": -0.06},
      {"type": "text", "text": "OU", "x": 0, "y": -170, "in": 0.2, "size": 110, "color": "#ffd23f"},
      {"type": "tag", "text": "SEUL CHEZ TOI", "x": 0, "y": 160, "in": 0.4, "size": 84, "color": "#a8e6ff", "trot": 0.05},
      {"type": "sym", "kind": "?", "x": 300, "y": -330, "in": 0.6, "size": 120}],
     setOpts={"color": "#ffe9b8", "pattern": "dots"})

# 9. Parce que parfois, apprécier sa propre compagnie est simplement une façon différente de profiter de la vie.
shot(172, 179, "bedroom", push(frame(0, 340, "adult", "medium"), frame(0, 340, "adult", "close")),
     [N(pose="cross", expr="sweet", tilt=0.08)],
     [{"type": "sym", "kind": "heart", "x": -210, "y": -260, "in": 0.5, "size": 70},
      {"type": "sym", "kind": "heart", "x": 200, "y": -360, "in": 0.9, "size": 56}], setOpts=ROOM, blur=5)

shot(179, None, "bedroom", push(frame(80, 330, "adult", "medium"), frame(80, 330, "adult", "full")),
     [N(80, 330, pose="hold", holdItems={"R": "mug"}, expr="joy", look=-0.2)],
     [{"type": "sym", "kind": "sparkle", "x": 250, "y": -330, "in": 0.6, "size": 70},
      {"type": "sym", "kind": "heart", "x": -110, "y": -300, "in": 1.2, "size": 70}], setOpts=ROOM)

for i in range(1, len(SHOTS)):
    SHOTS[i - 1]["t1"] = SHOTS[i]["t0"]
SHOTS[-1]["t1"] = DUR
tl = {"duration": DUR, "cast": cast, "shots": SHOTS, "captions": captions(V.w, DUR), "captionStyle": {"y": 0.635, "size": 68, "outline": 9}}
json.dump(tl, open(os.path.join(HERE, "work", "timeline.json"), "w"), ensure_ascii=False, indent=0)
print(f"{len(SHOTS)} shots, {len(tl['captions'])} captions, {DUR}s; avg shot {DUR / len(SHOTS):.2f}s")
