"""« Vivre des problèmes avant qu'ils arrivent » (anxiété anticipatoire) : storyboard 2D synced on the voice-over.
Run: python3 projects/anticipe/story.py  -> projects/anticipe/work/timeline.json"""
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
    d = {"type": "tag", "text": text, "x": x, "y": y, "in": t_in, "size": size, "color": color}
    d.update(kw)
    return d


def sym(kind, t_in, dx=150, dy=-90, size=110, **kw):
    d = {"type": "sym", "kind": kind, "attach": "nino", "dx": dx, "dy": dy, "in": t_in, "size": size}
    d.update(kw)
    return d


def nth(text, t_in, dx=110, dy=-180, size=44, w=300, h=170):
    return {"type": "thought", "text": text, "attach": "nino", "dx": dx, "dy": dy, "in": t_in, "size": size, "w": w, "h": h, "z": 9e5}


# 1. Tu savais que les psychologues ont étudié pourquoi ton cerveau peut parfois te faire vivre
#    des problèmes qui ne se sont même pas encore produits ?
shot(0, 4, "bedroom", MC, [N(pose="think", expr="worried", look=-0.3)], [lambda t0: sym("?", 0.3)], setOpts=ROOM, blur=5)
shot(4, 8, "office", OC, [A("psy", -170, 340, pose="pointUp", expr="proud", holdItems={"L": "clipboard"}, look=0.3)],
     [board(["CERVEAU"], brain=True, size=56), lambda t0: {"type": "sym", "kind": "sparkle", "x": -40, "y": -330, "in": rt(s(6)), "size": 70}], trans="whip")
shot(8, 17, "plain", MED, [lambda t0: N(pose=[[0, "idle"], [rt(s(13)), "face"]], expr=[[0, "neutral"], [rt(s(13)), "desperate"]])],
     [lambda t0: nth("PROBLÈMES !", rt(s(16)), 0, -230, 48, 360, 180), lambda t0: sym("scribble", rt(s(14)), -190, -40, 80)],
     fx=[lambda t0: {"type": "shake", "from": rt(s(16)), "to": 9, "amt": 3}], setOpts=PLAIN)
shot(17, 25, "plain", push(view(0, -150, 1500), view(0, -150, 1380)), [],
     [{"type": "bigclock", "x": 0, "y": -230, "r": 300, "speed": 1},
      lambda t0: {"type": "text", "text": "PAS ENCORE !", "x": 0, "y": 230, "in": rt(s(22)), "size": 110, "color": "#ffd23f"}],
     setOpts=PLAIN2)

# 2. Tu as un examen demain, un rendez-vous important ou une conversation difficile à avoir.
shot(25, 30, "office", MC, [N(pose="hold", holdItems=BOOK, expr="neutral", look=0.1)],
     [lambda t0: tag("EXAMEN DEMAIN", rt(s(28)), color="#a8e6ff")], blur=5, trans="whip")
shot(30, 33, "living", MED, [N(pose="hold", holdItems={"L": "clipboard"}, expr="awkward")],
     [tag("RENDEZ-VOUS", 0.05, y=-270, color="#ffc4dc")], blur=5)
shot(33, 39, "living", DUO,
     [N(-200, 340, pose="idle", expr="awkward", look=0.7), lambda t0: A("papa", 200, 330, pose="cross", expr="annoyed", look=-0.7, talk=talk(35, 36))],
     [lambda t0: {"type": "bubble", "text": "Il faut qu'on parle.", "attach": "papa", "dx": -60, "dy": -170, "in": rt(s(35)), "size": 40, "z": 9e5}], blur=4)

# 3. Pourtant, au lieu d'attendre que cela arrive, tu commences déjà à imaginer tout ce qui pourrait mal se passer.
shot(39, 46, "bedroom", MED, [N(pose="hold", holdItems={"R": "mug"}, expr="neutral")],
     [{"type": "bigclock", "x": 230, "y": -480, "r": 110, "speed": 1, "z": 9e5}], setOpts=ROOM, blur=4, trans="whip")
shot(46, 58, "bedroom", push(frame(0, 340, "adult", "medium", 1.0, 0.3), frame(0, 340, "adult", "close", 1.0, 0.3)),
     [lambda t0: N(pose="think", expr=[[0, "neutral"], [rt(s(54)), "worried"]], look=-0.3)],
     [lambda t0: nth("et si... ?", rt(s(50))), lambda t0: sym("scribble", rt(s(55)), -170, -60, 80)],
     setOpts=ROOM, blur=5)

# 4. Tu imagines l'échec, les mauvaises nouvelles, les réactions des autres.
shot(58, 61, "plain", push(view(0, -200, 1300), view(0, -200, 1200)), [],
     [{"type": "whiteboard", "x": 0, "y": 0, "w": 520, "h": 560, "lines": ["EXAMEN", "0/20"], "size": 90, "writeAts": [0, 0.3]},
      {"type": "sym", "kind": "anger", "x": 230, "y": -560, "in": 0.5, "size": 90}],
     fx=[{"type": "punch", "at": 0.35, "amt": 0.08}], setOpts=PLAIN, trans="whip")
shot(61, 64, "bedroom", MED, [N(pose="phoneLook", holdItems={"R": "phone"}, expr="shock")],
     [{"type": "bubble", "text": "Mauvaise nouvelle...", "attach": "nino", "dx": 60, "dy": -170, "in": 0.1, "size": 40, "z": 9e5}],
     setOpts=ROOM, blur=5)
shot(64, 68, "living", push(frame2(-230, 230, 340, "adult", "two", 1.0, 0.3), frame2(-230, 230, 340, "adult", "two", 0.92, 0.3)),
     [N(0, 360, pose="idle", expr="awkward")] + [A(g, x, y, pose="laugh", expr="laugh", look=0.6 if x < 0 else -0.6) for (g, x, y) in GROUP],
     [lambda t0: {"type": "haha", "text": "HA HA !", "x": -170, "y": -380, "in": 0.2, "size": 90}], fx=[FLASH], blur=3)

# 5. Et parfois, tu finis par ressentir du stress pour une situation qui n'existe même pas encore.
shot(68, 76, "plain", MC, [lambda t0: N(pose=[[0, "idle"], [rt(s(74)), "fist"]], expr=[[0, "worried"], [rt(s(74)), "desperate"]], tremble=[[rt(s(75)), 9]])],
     [lambda t0: tag("STRESS", rt(s(75)), color="#ff8f8f", size=70, trot=-0.08)],
     fx=[lambda t0: {"type": "shake", "from": rt(s(75)), "to": 9, "amt": 5}, lambda t0: {"type": "punch", "at": rt(s(75)), "amt": 0.08},
         lambda t0: {"type": "ring", "at": rt(s(75)), "x": 0, "y": -380}], setOpts=PLAIN)
shot(76, 84, "plain", MED, [N(pose="think", expr="desperate", look=-0.2)],
     [lambda t0: nth("0/20", 0.1, size=56, w=260, h=160),
      lambda t0: tag("ÇA N'EXISTE PAS !", rt(s(80)), y=-90, color="#9be7a8", size=50, trot=0.05)], setOpts=PLAIN)

# 6. En psychologie, ce mécanisme est notamment appelé anxiété anticipatoire.
shot(84, 93, "office", OC, [A("psy", -170, 340, pose="point", expr="proud", holdItems={"L": "clipboard"}, look=0.6)],
     [lambda t0: board(["ANXIÉTÉ", "", "ANTICIPATOIRE"], None, size=40, ats=[rt(s(91)), 0, rt(s(92))])], trans="whip")

# 7. C'est lorsque tu ressens de l'inquiétude face à un événement futur, souvent parce que ton esprit se concentre
#    davantage sur les risques possibles que sur les différentes issues.
shot(93, 104, "plain", push(frame(0, 340, "adult", "medium", 1.0, 0.3), frame(0, 340, "adult", "close", 1.0, 0.3)),
     [lambda t0: N(pose="cross", expr=[[0, "neutral"], [rt(s(98)), "worried"]], look=0.3)],
     [lambda t0: tag("FUTUR ->", rt(s(103)), x=0, y=-330, color="#a8e6ff")], setOpts=PLAIN2)
shot(104, 112, "plain", MED, [N(pose="think", expr="worried", look=-0.3)],
     [lambda t0: sym("loop", 0.3, 150, -110, 130), lambda t0: sym("loop", 0.7, -160, -60, 90, color="#ff8fb8")], setOpts=PLAIN)
shot(112, 116, "plain", MED, [N(pose="face", expr="desperate", tremble=[[0, 9]])],
     [lambda t0: tag("RISQUE !", rt(s(113)), x=-130, y=-290, color="#ff8f8f", trot=-0.1),
      lambda t0: tag("DANGER !", rt(s(114)), x=140, y=-180, color="#ff8f8f", trot=0.08),
      lambda t0: tag("ÉCHEC !", rt(s(115)), x=-60, y=-70, color="#ff8f8f", trot=-0.05)],
     fx=[{"type": "shake", "from": 0.1, "to": 9, "amt": 3}], setOpts=PLAIN)
shot(116, 121, "plain", MED, [N(pose="shrug", expr="confused")],
     [lambda t0: tag("ÇA PASSE", rt(s(119)), x=-130, y=-290, color="#9be7a8", trot=-0.1),
      lambda t0: tag("ÇA VA", rt(s(119)) + 0.2, x=150, y=-180, color="#9be7a8", trot=0.08),
      lambda t0: tag("SUPER !", rt(s(120)), x=-40, y=-70, color="#9be7a8", trot=-0.05)], setOpts=CALM, trans="whip")

# 8. Ton cerveau essaie de te préparer à ce qui pourrait arriver.
#    Mais lorsqu'il imagine constamment le pire, cette préparation peut devenir une source de souffrance.
shot(121, 126, "office", OC, [A("psy", -170, 340, pose="pointUp", expr="happy", look=0.3)],
     [board(["CERVEAU"], brain=True, size=56)], trans="whip")
shot(126, 132, "bedroom", MED, [lambda t0: N(pose=[[0, "idle"], [0.3, "hips"]], expr="proud")],
     [{"type": "rays", "attach": "nino", "dy": 0, "in": 0.3, "z": 100, "s": 1.2}, lambda t0: tag("PRÊT !", rt(s(130)), color="#9be7a8")],
     setOpts=ROOM, blur=4)
shot(132, 138, "plain", MC, [lambda t0: N(pose=[[0, "idle"], [rt(s(135)), "face"]], expr="desperate", tremble=[[rt(s(135)), 9]])],
     [lambda t0: nth("LE PIRE", rt(s(137)), size=50, w=300, h=170),
      lambda t0: sym("scribble", rt(s(134)), -180, -60, 80), lambda t0: sym("scribble", rt(s(135)), -120, -200, 70)],
     fx=[{"type": "vignette", "color": "rgba(20,10,60,0.45)"}], setOpts=PLAIN)
shot(138, 146, "bedroom", MED, [N(pose="cross", expr="sad", look=-0.2)],
     [lambda t0: {"type": "battery", "attach": "nino", "dy": -190, "level": [[0, 0.5], [cut(146) - t0, 0.08]], "z": 9e5},
      lambda t0: tag("SOUFFRANCE", rt(s(145)), y=-90, color="#b9c3cf")],
     fx=DARK, setOpts=FRIEND_DARK, blur=4)

# 9. Le plus surprenant, c'est que tu peux passer des heures à chercher des solutions à des problèmes
#    qui ne se produiront peut-être jamais.
shot(146, 153, "office", frame(0, 340, "adult", "close"),
     [A("psy", 0, 340, pose=[[0, "idle"], [0.15, "face"]], expr="surprised")],
     [{"type": "sym", "kind": "!", "attach": "psy", "dx": 140, "dy": -60, "in": 0.15, "size": 100},
      {"type": "rays", "attach": "psy", "dy": 0, "in": 0.15, "z": 100, "s": 1.2}],
     fx=[{"type": "punch", "at": 0.15, "amt": 0.1}, {"type": "ring", "at": 0.15, "x": 0, "y": -420}], blur=6, trans="whip")
shot(153, 163, "bedroom", push(frame(-100, 340, "adult", "full"), frame(-100, 340, "adult", "medium", 1.0, 0.3)),
     [N(-100, 340, pose="think", expr="worried", holdItems={"L": "clipboard"}, look=0.3)],
     [{"type": "bigclock", "x": 140, "y": -330, "r": 85, "speed": 10, "z": 9e5},
      lambda t0: tag("DES HEURES", rt(s(155)), x=-100, y=-300, color="#ffd23f")], setOpts=ROOM, blur=3)
shot(163, 169, "plain", MED, [N(pose="shrug", expr="deadpan")],
     [lambda t0: tag("JAMAIS ARRIVÉ", rt(s(166)), color="#b9c3cf", xAt=rt(s(168)) + 0.2)], setOpts=PLAIN2)

# 10. Tu réfléchis, tu anticipes, tu vérifies chaque détail… mais tu ne te sens toujours pas rassuré.
shot(169, 171, "bedroom", MC, [N(pose="think", expr="neutral", look=-0.3)],
     [{"type": "thought", "bulb": True, "attach": "nino", "dx": 150, "dy": -120, "in": 0.1, "w": 200, "h": 150}], setOpts=ROOM, blur=5, trans="whip")
shot(171, 173, "bedroom", MC, [N(pose="pointUp", expr="worried", look=0.3)], [lambda t0: nth("et si... ?", 0.1)], setOpts=ROOM, blur=5)
shot(173, 177, "bedroom", MC, [N(pose="hold", holdItems={"L": "clipboard"}, expr="neutral", look=0.1)],
     [lambda t0: sym("sparkle", rt(s(175)), 170, -60, 60), lambda t0: sym("sparkle", rt(s(176)), -170, -100, 50)], setOpts=ROOM, blur=5)
shot(177, 185, "bedroom", push(frame(0, 340, "adult", "medium", 1.0, 0.3), frame(0, 340, "adult", "close", 1.0, 0.3)),
     [lambda t0: N(pose="cross", expr=[[0, "neutral"], [rt(s(182)), "worried"]])],
     [lambda t0: sym("?", rt(s(184)), 160, -90, 100)], setOpts=ROOM, blur=5)

# 11. Et même lorsque tout se passe finalement bien, une nouvelle inquiétude peut rapidement prendre la place de la précédente.
shot(185, 193, "plain", push(frame(0, 340, "adult", "full"), frame(0, 340, "adult", "medium", 1.0, 0.3)),
     [lambda t0: N(pose=[[0, "idle"], [rt(s(191)), "cheer"]], expr=[[0, "neutral"], [rt(s(191)), "joy"]], hop=[[rt(s(192)), rt(s(192)) + 0.4]])],
     [lambda t0: tag("18/20", rt(s(191)), color="#9be7a8", size=70)],
     fx=[lambda t0: {"type": "confetti", "from": rt(s(191))}], setOpts=CALM, trans="whip")
shot(193, 204, "plain", push(frame(0, 340, "adult", "medium", 1.0, 0.3), frame(0, 340, "adult", "close", 1.0, 0.3)),
     [lambda t0: N(pose=[[0, "cheer"], [rt(s(195)), "idle"], [rt(s(198)), "face"]], expr=[[0, "joy"], [rt(s(195)), "surprised"], [rt(s(198)), "worried"]])],
     [lambda t0: nth("et demain ?", rt(s(195))), lambda t0: sym("scribble", rt(s(200)), -170, -60, 80)],
     fx=[lambda t0: {"type": "punch", "at": rt(s(195)), "amt": 0.08}, lambda t0: {"type": "ring", "at": rt(s(195)), "x": 0, "y": -420}], setOpts=PLAIN)

# 12. Une chose peut aider : distinguer les faits de tes suppositions.
#     Demande-toi ce que tu sais réellement, et ce que tu es simplement en train d'imaginer.
shot(204, 208, "office", frame(0, 340, "adult", "close"), [A("psy", 0, 340, pose="pointUp", expr="happy")],
     [{"type": "sym", "kind": "sparkle", "attach": "psy", "dx": 160, "dy": -60, "in": 0.2, "size": 70}], blur=6, trans="whip")
shot(208, 214, "office", OC, [A("psy", -170, 340, pose="point", expr="proud", holdItems={"L": "clipboard"}, look=0.6)],
     [lambda t0: board(["FAITS", "VS", "SUPPOSITIONS"], None, size=40, ats=[rt(s(210)), rt(s(211)), rt(s(213))])])
shot(214, 221, "plain", MED, [N(pose="think", expr="neutral", look=-0.3)],
     [lambda t0: tag("CE QUE JE SAIS", rt(s(218)), color="#9be7a8")], setOpts=CALM)
shot(221, 229, "plain", MED, [lambda t0: N(pose="shrug", expr=[[0, "confused"], [rt(s(227)), "smug"]])],
     [lambda t0: nth("et si... ?", 0.2), lambda t0: tag("J'IMAGINE", rt(s(228)), y=-90, color="#ffc4dc")], setOpts=PLAIN2)

# 13. Alors, est-ce que tu as déjà gâché une journée entière à t'inquiéter pour quelque chose qui n'est finalement jamais arrivé ?
shot(229, 235, "living", frame(0, 340, "adult", "close", 1.0, 0.3), [N(pose=[[0, "idle"], [0.2, "pointUp"]], expr="smug")],
     [lambda t0: sym("?", rt(s(232)), 150, -90, 120)], blur=6, trans="whip")
shot(235, 241, "bedroom", MED, [N(pose="cross", expr="worried", look=-0.2)],
     [{"type": "bigclock", "x": 220, "y": -520, "r": 110, "speed": 12, "z": 9e5},
      lambda t0: tag("1 JOURNÉE", rt(s(237)), x=-120, y=-280, color="#ffd23f")], setOpts=ROOM, blur=4)
shot(241, None, "plain", MC, [lambda t0: N(pose=[[0, "idle"], [rt(s(246)), "face"]], expr=[[0, "neutral"], [rt(s(246)), "awkward"]])],
     [lambda t0: tag("JAMAIS ARRIVÉ", rt(s(247)), color="#b9c3cf"), lambda t0: sym("?", rt(s(248)) + 0.2, 160, -80, 120)],
     setOpts=PLAIN2)

KEY = [4, 9, 16, 28, 31, 35, 50, 55, 60, 75, 91, 92, 103, 114, 120, 137, 145, 155, 159, 168, 184, 195, 210, 213, 219, 228, 235, 237, 247]

for i in range(1, len(SHOTS)):
    SHOTS[i - 1]["t1"] = SHOTS[i]["t0"]
SHOTS[-1]["t1"] = DUR
tl = {"duration": DUR, "cast": cast, "shots": SHOTS, "cutPop": 0.045,
      "captions": captions(V.w, DUR, keywords=KEY), "captionStyle": {"y": 0.635, "size": 68, "outline": 9, "hl": "#ffd23f"}}
json.dump(tl, open(os.path.join(HERE, "work", "timeline.json"), "w"), ensure_ascii=False, indent=0)
print(f"{len(SHOTS)} shots, {len(tl['captions'])} captions, {DUR}s; avg shot {DUR / len(SHOTS):.2f}s")
