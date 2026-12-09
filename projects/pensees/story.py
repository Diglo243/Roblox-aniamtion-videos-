"""« Penser sans arrêt la nuit » (rumination) : storyboard 2D synced on the voice-over.
Run: python3 projects/pensees/story.py  -> projects/pensees/work/timeline.json"""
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

# 1. Tu savais que les psychologues ont étudié pourquoi certaines personnes n'arrivent pas à arrêter de penser,
#    même lorsqu'elles sont épuisées ?
shot(0, 4, "bedroom", BC, [BEDNINO(expr="tired", look=0.3)], BED + [scrib(HEADX + 60, HEADY - 220, 0.3, 80)], fx=DARK, setOpts=NIGHT)
shot(4, 10, "office", OC, [A("psy", -170, 340, pose="pointUp", expr="proud", holdItems={"L": "clipboard"}, look=0.3)],
     [board(["CERVEAU"], brain=True, size=56), lambda t0: {"type": "sym", "kind": "sparkle", "x": -40, "y": -330, "in": rt(s(6)), "size": 70}], trans="whip")
shot(10, 16, "bedroom", BW, [BEDNINO(expr=[[0, "neutral"], [1.0, "worried"]])],
     BED + [lambda t0: th("?", 300, -620, rt(s(10)), 70, 180, 140), lambda t0: th("!", 600, -760, rt(s(12)), 70, 180, 140),
            lambda t0: th("...", 880, -600, rt(s(14)), 70, 200, 140), lambda t0: th("et si ?", 560, -800, rt(s(15)), 44, 240, 140)],
     fx=DARK, setOpts=NIGHT)
shot(16, 20, "bedroom", MED, [N(pose=[[0, "idle"], [0.3, "relaxed"]], expr="tired")],
     [lambda t0: {"type": "battery", "attach": "nino", "dy": -190, "level": [[0, 0.2], [cut(20) - t0, 0.05]], "z": 9e5}], setOpts=NIGHT, fx=DARK, blur=4)

# 2. Tu te couches, tu fermes les yeux… et ton cerveau ressort tout ce que tu voulais oublier.
shot(20, 27, "bedroom", BW, [lambda t0: BEDNINO(expr=[[0, "tired"], [rt(s(24)), "sleep"]])], BED,
     fx=DARK, setOpts=NIGHT, trans="whip")
shot(27, 37, "bedroom", BC, [lambda t0: BEDNINO(expr=[[0, "sleep"], [rt(s(29)), "shock"]])],
     BED + [lambda t0: {"type": "sym", "kind": "!", "x": HEADX + 130, "y": HEADY - 230, "in": rt(s(29)), "size": 110, "z": 2e4},
            lambda t0: scrib(HEADX - 80, HEADY - 250, rt(s(33)), 80), lambda t0: scrib(HEADX + 240, HEADY - 160, rt(s(35)), 70)],
     fx=DARK + [lambda t0: {"type": "punch", "at": rt(s(29)), "amt": 0.1}], setOpts=NIGHT)

# 3. Une conversation de la journée. Une erreur que tu regrettes. Une réponse que tu aurais aimé donner.
shot(37, 42, "living", DUO,
     [lambda t0: N(-200, 340, pose="explain", expr="awkward", talk=talk(38, 39), look=0.7),
      A("lila", 200, 330, pose="cross", expr="confused", look=-0.7)],
     [lambda t0: {"type": "bubble", "text": "Euh... ouais ?", "attach": "nino", "dx": 60, "dy": -170, "in": rt(s(38)), "size": 42, "z": 9e5}],
     fx=[FLASH], blur=4, trans="whip")
shot(42, 47, "living", MC, [lambda t0: N(pose=[[0, "idle"], [rt(s(43)), "face"]], expr=[[0, "neutral"], [rt(s(43)), "awkward"]])],
     [lambda t0: {"type": "sym", "kind": "!?", "attach": "nino", "dx": 160, "dy": -80, "in": rt(s(43)), "size": 100},
      lambda t0: {"type": "tag", "text": "OUPS", "x": -120, "y": -330, "in": rt(s(46)), "size": 60, "color": "#ffc4dc", "trot": -0.1}],
     fx=[FLASH], blur=5)
shot(47, 54, "bedroom", BC, [BEDNINO(expr="annoyed", look=0.4)],
     BED + [lambda t0: th("J'aurais dû\ndire ça !", HEADX + 180, HEADY - 250, rt(s(48)), 40, 330, 190)], fx=DARK, setOpts=NIGHT)

# 4. Puis tu imagines demain, tu prévois ce qui pourrait mal se passer, et tu recommences à réfléchir.
shot(54, 58, "bedroom", BW, [BEDNINO(expr="worried", look=0.4)],
     BED + [lambda t0: th("DEMAIN ?", 620, -620, rt(s(57)), 54, 380, 200)], fx=DARK, setOpts=NIGHT, trans="whip")
shot(58, 66, "plain", MED, [N(pose=[[0, "idle"], [0.4, "face"]], expr="desperate")],
     [lambda t0: {"type": "tag", "text": "EN RETARD ?", "x": -130, "y": -350, "in": rt(s(60)), "size": 52, "trot": -0.1},
      lambda t0: {"type": "tag", "text": "LA HONTE ?", "x": 140, "y": -230, "in": rt(s(62)), "size": 52, "color": "#ffc4dc", "trot": 0.08},
      lambda t0: {"type": "tag", "text": "RATÉ ?", "x": -60, "y": -110, "in": rt(s(64)), "size": 52, "color": "#a8e6ff", "trot": -0.05}],
     fx=[{"type": "shake", "from": 0.2, "to": 9, "amt": 3}], setOpts={"color": "#b9a8e6", "pattern": "dots"})
shot(66, 71, "bedroom", BC, [BEDNINO(expr="tired", look=0.2)],
     BED + [lambda t0: {"type": "sym", "kind": "loop", "x": HEADX + 120, "y": HEADY - 250, "in": rt(s(68)), "size": 120, "z": 2e4}], fx=DARK, setOpts=NIGHT)

# 5. En psychologie, ce phénomène peut prendre la forme de la rumination mentale.
#    C'est lorsque ton esprit revient sans cesse sur les mêmes pensées négatives.
shot(71, 83, "office", OC, [A("psy", -170, 340, pose="point", expr="proud", holdItems={"L": "clipboard"}, look=0.6)],
     [lambda t0: board(["RUMINATION", "", "MENTALE"], None, size=48, ats=[rt(s(81)), 0, rt(s(82))])], trans="whip")
shot(83, 88, "plain", MED, [N(pose="think", expr="worried", look=-0.3)],
     [lambda t0: {"type": "sym", "kind": "loop", "attach": "nino", "dx": 150, "dy": -110, "in": 0.3, "size": 130},
      lambda t0: {"type": "sym", "kind": "loop", "attach": "nino", "dx": -160, "dy": -60, "in": 0.6, "size": 90, "color": "#ff8fb8"}],
     setOpts={"color": "#b9a8e6", "pattern": "dots"})
shot(88, 95, "bedroom", BW, [BEDNINO(expr="worried", look=0.4)],
     BED + [lambda t0: th("l'erreur...", 430, -600, rt(s(88)), 38, 260, 150), lambda t0: th("l'erreur...", 820, -700, rt(s(91)), 38, 260, 150),
            lambda t0: th("l'erreur...", 580, -790, rt(s(93)), 38, 260, 150), lambda t0: scrib(300, -880, rt(s(94)), 80)],
     fx=DARK, setOpts=NIGHT)

# 6. Le soir, cela peut devenir envahissant. Pendant la journée, ton attention est occupée par les cours,
#    le travail, les messages. Mais lorsque tout devient silencieux, les inquiétudes mises de côté
#    peuvent reprendre toute la place.
shot(95, 101, "bedroom", BW, [BEDNINO(expr="desperate", look=0.2)],
     BED + [lambda t0, x=x, y=y, i=i, sz=sz: scrib(x, y, rt(s(i)), sz) for (x, y, i, sz) in
            [(330, -620, 96, 90), (700, -680, 97, 110), (500, -880, 98, 100), (900, -900, 99, 90), (300, -760, 100, 110), (960, -760, 100, 90)]],
     fx=DARK + [{"type": "shake", "from": 1.0, "to": 9, "amt": 3}], setOpts=NIGHT)
shot(101, 108, "playground", push(view(0, -280, 1400), view(0, -280, 1300)),
     [lambda t0: N(0, 340, path=[[0, [-380, 340]], [(cut(108) - t0) + 0.2, [-40, 340]]], pathEase="linear", expr="happy"),
      lambda t0: A("lila", 0, 320, path=[[0, [-160, 320]], [(cut(108) - t0) + 0.2, [180, 320]]], pathEase="linear", expr="joy"),
      lambda t0: A("sami", 0, 300, path=[[0, [-560, 300]], [(cut(108) - t0) + 0.2, [-240, 300]]], pathEase="linear", expr="happy")],
     setOpts={}, trans="whip")
shot(108, 111, "office", MC, [N(pose="hold", holdItems=BOOK, expr="neutral", look=0.1)],
     [{"type": "tag", "text": "LES COURS", "x": 0, "y": -330, "in": 0.1, "size": 56, "color": "#a8e6ff"}], blur=5)
shot(111, 113, "office", MED, [N(pose="hold", holdItems={"L": "clipboard"}, expr="deadpan", look=0.2)],
     [{"type": "tag", "text": "LE TRAVAIL", "x": 0, "y": -330, "in": 0.05, "size": 56, "color": "#9be7a8"}], blur=5)
shot(113, 115, "living", MC, [N(pose="phoneLook", holdItems={"R": "phone"}, expr="surprised")],
     [{"type": "tag", "text": "LES MESSAGES", "x": 0, "y": -330, "in": 0.05, "size": 56, "color": "#ffc4dc"}], blur=5)
shot(115, 120, "bedroom", BW, [BEDNINO(expr="sleep")], BED, fx=DARK, setOpts=NIGHT, trans="whip")
shot(120, 130, "bedroom", push(view(620, -160, 1150), view(560, -190, 950)), [lambda t0: BEDNINO(expr=[[0, "sleep"], [rt(s(121)), "worried"]])],
     BED + [lambda t0: th("et si... ?", 640, -420, rt(s(121)), 46, 300, 160),
            lambda t0: {"type": "thought", "text": "ET SI ÇA RATE ?", "x": 560, "y": -520, "in": rt(s(126)), "size": 44, "w": 470, "h": 220, "z": 2.1e4},
            lambda t0: scrib(330, -560, rt(s(125)), 70), lambda t0: scrib(820, -540, rt(s(127)), 80)],
     fx=DARK, setOpts=NIGHT)

# 7. Le problème, c'est que réfléchir davantage ne signifie pas toujours trouver une meilleure réponse.
shot(130, 137, "office", OC, [A("psy", -170, 340, pose="explain", expr="neutral", look=0.6)],
     [lambda t0: board(["RÉFLÉCHIR +", "≠", "SOLUTION"], None, size=48, ats=[rt(s(134)), rt(s(136)), rt(s(140)) - 0.2])], trans="whip")
shot(137, 144, "bedroom", MC, [N(pose="think", expr="confused", look=-0.3)],
     [lambda t0: {"type": "sym", "kind": "?", "attach": "nino", "dx": 150, "dy": -90, "in": rt(s(140)), "size": 110},
      lambda t0: {"type": "sym", "kind": "?", "attach": "nino", "dx": -150, "dy": -40, "in": rt(s(142)), "size": 80}],
     setOpts=NIGHT, fx=DARK, blur=5)

# 8. Parfois, tu rejoues la même situation, en espérant obtenir une conclusion différente.
shot(144, 150, "living", DUO,
     [lambda t0: N(-200, 340, pose="explain", expr="awkward", talk=talk(145, 147), look=0.7),
      A("lila", 200, 330, pose="cross", expr="confused", look=-0.7)],
     [lambda t0: {"type": "bubble", "text": "Euh... ouais ?", "attach": "nino", "dx": 60, "dy": -170, "in": 0.1, "size": 42, "z": 9e5},
      lambda t0: {"type": "sym", "kind": "loop", "x": 0, "y": -420, "in": rt(s(146)), "size": 120}],
     fx=[FLASH], blur=4, trans="whip")
shot(150, 156, "bedroom", BC, [BEDNINO(expr="worried", look=0.4)],
     BED + [lambda t0: th("Et si j'avais\ndit autre chose ?", HEADX + 190, HEADY - 250, rt(s(151)), 36, 380, 200)], fx=DARK, setOpts=NIGHT)

# 9. Et plus tu essaies de forcer ton cerveau à arrêter, plus tu risques de rester concentré sur ces pensées.
shot(156, 166, "plain", MC, [lambda t0: N(pose=[[0, "idle"], [rt(s(159)), "face"]], expr=[[0, "annoyed"], [rt(s(161)), "angry"]])],
     [lambda t0: {"type": "text", "text": "STOP !", "x": 0, "y": -400, "in": rt(s(165)), "size": 140, "color": "#ff5252", "trot": -0.08}],
     fx=[lambda t0: {"type": "punch", "at": rt(s(165)), "amt": 0.1}, lambda t0: {"type": "shake", "from": rt(s(161)), "to": 9, "amt": 4}],
     setOpts={"color": "#b9a8e6", "pattern": "dots"})
shot(166, 175, "bedroom", push(view(690, -140, 1420), view(540, -190, 900)), [BEDNINO(expr="desperate", look=0.2)],
     BED + [lambda t0, x=x, y=y, i=i, sz=sz: scrib(x, y, rt(s(i)), sz) for (x, y, i, sz) in
            [(330, -560, 167, 80), (760, -600, 168, 100), (560, -740, 170, 90), (880, -720, 171, 80), (380, -740, 173, 90)]]
     + [lambda t0: {"type": "sym", "kind": "loop", "x": 600, "y": -560, "in": rt(s(174)), "size": 110, "z": 2.1e4}],
     fx=DARK, setOpts=NIGHT)

# 10. Tu peux noter ce qui te préoccupe, puis distinguer ce que tu peux régler maintenant de ce qui devra attendre demain.
shot(175, 182, "bedroom", OC, [N(-170, 340, pose="point", expr="neutral", look=0.6, holdItems={"L": "clipboard"})],
     [lambda t0: board(["l'exam", "Lila", "demain"], None, size=50, ats=[rt(s(177)), rt(s(178)) + 0.3, rt(s(181))])],
     setOpts=ROOM, trans="whip")
shot(182, 196, "bedroom", OC, [lambda t0: N(-170, 340, pose=[[0, "point"], [rt(s(190)), "pointUp"]], expr=[[0, "neutral"], [rt(s(189)), "happy"], [rt(s(194)), "proud"]], look=0.6, holdItems={"L": "clipboard"})],
     [lambda t0: board(["MAINTENANT", "", "DEMAIN"], None, size=52, ats=[rt(s(188)), 0, rt(s(194))]),
      lambda t0: {"type": "sym", "kind": "sparkle", "x": 330, "y": -440, "in": rt(s(189)) + 0.3, "size": 60}],
     setOpts=ROOM)

# 11. Si ces pensées perturbent souvent ton sommeil ou ton quotidien, en parler à une personne de confiance peut vraiment aider.
shot(196, 206, "bedroom", BW, [BEDNINO(expr="tired", look=0.3)],
     BED + [{"type": "bigclock", "x": 660, "y": -640, "r": 150, "speed": 6, "z": 2e4},
            lambda t0: {"type": "tag", "text": "SOMMEIL", "x": 660, "y": -450, "in": rt(s(202)), "size": 56, "color": "#a8e6ff", "xAt": rt(s(203)) + 0.3, "z": 2.1e4}],
     fx=DARK, setOpts=NIGHT, trans="whip")
shot(206, 216, "living", DUO,
     [lambda t0: N(-200, 340, pose="explain", expr=[[0, "sad"], [rt(s(213)), "happy"]], talk=talk(206, 210), look=0.7),
      lambda t0: A("sami", 200, 330, pose=[[0, "idle"], [rt(s(212)), "explain"]], expr=[[0, "happy"], [rt(s(213)), "sweet"]], look=-0.7)],
     [lambda t0: {"type": "tag", "text": "EN PARLER", "x": 0, "y": -360, "in": rt(s(207)), "size": 54, "color": "#9be7a8"},
      lambda t0: {"type": "sym", "kind": "heart", "x": 0, "y": -170, "in": rt(s(214)), "size": 80}], blur=4)

# 12. Alors, quand tu poses ta tête sur l'oreiller, est-ce que ton cerveau se met lui aussi à repenser à toute ta journée ?
shot(216, 224, "bedroom", BW, [lambda t0: BEDNINO(expr=[[0, "tired"], [rt(s(222)), "sleep"]])], BED, fx=DARK, setOpts=NIGHT, trans="whip")
shot(224, None, "bedroom", BC, [lambda t0: BEDNINO(expr=[[0, "sleep"], [rt(s(227)), "surprised"]], look=0.3)],
     BED + [lambda t0: th("la journée...", HEADX + 170, HEADY - 250, rt(s(233)), 40, 300, 170),
            lambda t0: {"type": "sym", "kind": "?", "x": HEADX - 120, "y": HEADY - 230, "in": rt(s(237)), "size": 110, "z": 2e4}],
     fx=DARK, setOpts=NIGHT)

for i in range(1, len(SHOTS)):
    SHOTS[i - 1]["t1"] = SHOTS[i]["t0"]
SHOTS[-1]["t1"] = DUR
tl = {"duration": DUR, "cast": cast, "shots": SHOTS, "captions": captions(V.w, DUR), "captionStyle": {"y": 0.635, "size": 68, "outline": 9}}
json.dump(tl, open(os.path.join(HERE, "work", "timeline.json"), "w"), ensure_ascii=False, indent=0)
print(f"{len(SHOTS)} shots, {len(tl['captions'])} captions, {DUR}s; avg shot {DUR / len(SHOTS):.2f}s")
