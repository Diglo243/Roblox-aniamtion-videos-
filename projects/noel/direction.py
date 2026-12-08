"""« Noël » — Pourquoi c'est horrible de naître le 25 décembre ?
Written in the style of the « naître en … » references (birth, the same let-down every year, the twist,
insert cards: calendar page, clock, gift tag). Brand cast: Nino (hero, from baby to dad), Papy (grandpa in a
Santa suit), Maman Sofia, Papa Bruno, Mamie Rose, Lila (his wife), the aunt and the uncle; Pixel cameo.
python3 projects/noel/direction.py -> direction.json"""
import json
import math
import os

HERE = os.path.dirname(os.path.abspath(__file__))
BRAND = json.load(open(os.path.join(HERE, "..", "..", "assets", "brand", "cast.json"), encoding="utf-8"))


def P(frm, to, look, fov=46, look_to=None, **k):
    c = {"type": "path", "from": [round(v, 2) for v in frm], "to": [round(v, 2) for v in to], "look": [round(v, 2) for v in look], "fov": fov}
    if look_to:
        c["lookTo"] = [round(v, 2) for v in look_to]
    c.update(k)
    return c


def FR(t, W, az=90.0, pitch=8.0, fov=46, ratio=0.6, push=0.08):
    """camera framing a subject of width W at world point t; az: direction towards the camera (90 = +z)"""
    d = W / (ratio * 2 * math.tan(math.radians(fov / 2)) * 0.5625)
    a, p = math.radians(az), math.radians(pitch)
    v = [-math.cos(p) * math.cos(a), math.sin(p), math.cos(p) * math.sin(a)]
    return P([t[i] + v[i] * d for i in range(3)], [t[i] + v[i] * d * (1 - push) for i in range(3)], list(t), fov)


def hy(fl=0.0, sc=1.0):
    return 4.63 * sc + fl


def HEAD(x, z, fl=0.0, sc=1.0, **k):
    return FR([x, hy(fl, sc), z], 1.85 * sc, ratio=k.pop("ratio", 0.6), fov=k.pop("fov", 42), **k)


def BODY(x, z, fl=0.0, sc=1.0, **k):
    h = 5.25 * sc
    return FR([x, fl + h * 0.5, z], max(3.4 * sc, h * 0.5), ratio=k.pop("ratio", 0.55), **k)


def A(id, action="idle", **k):
    return dict(id=id, action=action, **k)


def S(env, actors=(), camera=None, **k):
    d = dict(env=env, actors=list(actors), camera=camera or {"type": "medium"})
    d.update(k)
    return d


def sfx(name, at=0, gain=None):
    e = {"name": name, "at": at}
    if gain is not None:
        e["gain"] = gain
    return e


POP = lambda at=0.05: sfx("pop", at, -24)
DING = lambda at=0.1: sfx("ding", at, -26)
BELL = lambda at=0.1: sfx("ding", at, -27)
WHOOSH = lambda at=0.0: sfx("whoosh", at, -27)
CARD = lambda **o: dict(env="card", actors=[], camera=P([0, 0, 40], [0, 0, 37.5], [0, 0, 0], 50), envOpts=o, time="day", noSplit=True, fx=[])

# ---- places (world coordinates) ----
# xmas_room: stage (0, 2); table centred (0, -2); back-side seats at z = -6.0 (facing camera), x = -4, 0, 4
XR = "xmas_room"
SEAT_Y = -1.0          # head drop of a seated character
TBL = dict(table=3)
MAT = "maternity"      # stage (-3, 2); bed at x=3; crib (-4.5, -3); wall calendar (-6, 8); clock (0, 10.6)
NIGHT = dict(time="night")

sentences = [
    # 0  Pourquoi c'est horrible de naître le 25 décembre ?
    [S(MAT, [A("maman_sofia", "sit", pos=[3, -9], emotion="love", prop="baby"), A("papa_bruno", "wave", pos=[8, -6], facing=-0.6, emotion="joy")],
       P([-2, 8.5, 10], [-1.5, 8, 8.5], [1.5, 5, -7], 50), envOpts={"tree": True}, fx=["snow"], w=1.4, pets=[{"kind": "pixel", "pos": [-6.5, 3], "facing": 0.6}], **NIGHT),
     dict(CARD(kind="calendar", top="NOËL", day="25", month="DÉCEMBRE", holly=True, bg="#f3c6c6", pattern="snow"), cut="25", w=1.0, sfx=[POP()])],
    # 1  Tu nais à minuit pile, pendant la messe de Noël.
    [dict(CARD(kind="clock", text="00:00", sub="NUIT DE NOËL", bg="#1d2b5a", pattern="snow"), w=1.0, sfx=[BELL(0.1)]),
     S("house_ext", [], P([18, 6, 40], [14, 7, 34], [0, 7, -6], 54), cut="pendant", fx=["snow"], worldProps=[{"kind": "snowman", "pos": [9, 2]}, {"kind": "garland", "pos": [0, -9.6], "w": 20, "y": 9}], w=1.2,
       sfx=[BELL(0.2), BELL(0.9)], **NIGHT)],
    # 2  Ton grand-père entre dans la chambre déguisé en Père Noël et il te pose dans la hotte.
    [S(MAT, [A("papy", "walk", pos=[-11, 6], dir=1.3, speed=0.5, facing=1.3, emotion="joy")], P([0, 6, 16], [-1, 6, 14], [-10, 4.5, 6], 48, look_to=[-8, 4.5, 6]), envOpts={"tree": True}, w=1.4, **NIGHT),
     S(MAT, [A("papy", "laugh", pos=[-4, 2], emotion="joy")], HEAD(-4, 2, az=90, ratio=0.5), envOpts={"tree": True}, cut="degu", w=1.1, sfx=[sfx("sparkle", 0.1, -26)], fx=["sparkles"], **NIGHT),
     S(MAT, [A("papy", "celebrate", pos=[-4, 2], emotion="joy", prop="hotte", facing=2.6)], FR([-4, 4.6, 0.6], 6.5, az=110, pitch=10, ratio=0.75), envOpts={"tree": True}, cut="pose", w=1.3, sfx=[POP(0.2)], **NIGHT)],
    # 3  C'est mon plus beau cadeau.
    [S(MAT, [A("papy", "talk", pos=[-4, 2], emotion="happy", facing=0.3, symbol="heart")], HEAD(-4, 2, az=95, ratio=0.45), envOpts={"tree": True}, fx=["hearts"], noSplit=True, **NIGHT)],
    # 4  Depuis, chaque année, tu as un seul paquet, avec écrit dessus : Noël et anniversaire.
    [S(XR, [A("nino", "sit_sad", pos=[0, -6], scale=0.72, emotion="sad")], P([10, 9, 16], [8, 8.5, 13], [-4, 4, -8], 52), envOpts={"fire": True}, w=1.2, **NIGHT),
     S(XR, [A("nino", "idle", pos=[0, 0], scale=0.72, prop="gift", emotion="sad")], HEAD(0, 0, sc=0.72, az=90, ratio=0.5), cut="tu", w=1.3, **NIGHT),
     dict(CARD(kind="tag", l1="NOËL", l2="+ ANNIVERSAIRE", bg="#cfe8d4", pattern="dots"), cut="avec", w=1.6, sfx=[POP()])],
    # 5  À 5 ans, ta bougie est plantée dans la bûche et toute la famille chante Il est né le divin enfant.
    [S(XR, [], P([0, 6.2, 8.0], [0, 5.9, 6.2], [0, 4.7, -2], 44), envOpts=TBL, worldProps=[{"kind": "buche", "pos": [0, -2], "candles": 1, "scale": 1.3}], noSplit=True, w=1.4, sfx=[sfx("sparkle", 0.3, -28)], **NIGHT),
     S(XR, [A("mamie_rose", "sit_talk", pos=[-4, -6]), A("papa_bruno", "sit_talk", pos=[4, -6]), A("nino", "sit", pos=[0, -6], scale=0.72, emotion="happy")],
       P([0, 9, 16], [0, 8.6, 14], [0, 4, -5], 50), envOpts=TBL, worldProps=[{"kind": "buche", "pos": [0, -2], "candles": 1}],
       crowd=[dict(n=4, area=[-10, -7.5, 10, -7], action=["talk", "laugh", "talk"], facing=0, spread=0.3, symbols=["note"], old=0.3)], fx=["sparkles"], cut="toute", w=1.6, **NIGHT),
     S(XR, [A("maman_sofia", "talk", pos=[-2.5, 0], symbol="note"), A("papy", "talk", pos=[2.5, 0], emotion="joy", symbol="note")], FR([0, 4.6, 0], 9, az=90, ratio=0.85), cut="il", w=1.5,
       sfx=[sfx("sparkle", 0.1, -28)], **NIGHT)],
    # 6  Toi, tu crois que la chanson parle de toi.
    [S(XR, [A("nino", "celebrate", pos=[0, 0], scale=0.72, emotion="joy", symbol="star")], HEAD(0, 0, sc=0.72, az=90, ratio=0.5), fx=["sparkles"], w=1.0, **NIGHT),
     S(XR, [A("nino", "dance", pos=[0, 0], scale=0.72, emotion="joy")], BODY(0, 0, sc=0.72, az=70, ratio=0.5), fx=["confetti"], cut="parle", w=1.0, **NIGHT)],
    # 7  En CE2, tu veux inviter ta classe, mais tout le monde est au ski.
    [S("classroom", [A("nino", "give", pos=[0, 2], scale=0.8, prop="invite", emotion="happy")], P([6, 6, 18], [5, 6, 16], [0, 3.6, 4], 50),
       crowd=[dict(n=7, area=[-11, -10, 11, -2], action=["idle", "look_around"], facing=0, spread=0.6, kids=1.0)], w=1.6),
     S("ski", [], P([6, 6, 26], [4, 7, 22], [0, 6, -20], 55), cut="mais", fx=["snow"],
       crowd=[dict(n=12, area=[-14, -30, 14, 4], action=["celebrate", "jump", "wave", "run"], facing=0, spread=1.4, kids=1.0, emotion="joy")], w=1.6, sfx=[WHOOSH(0.1)])],
    # 8  Ta seule invitée, c'est ta tante, qui t'offre un pull de Noël.
    [S(XR, [A("nino", "sit_sad", pos=[0, -6], scale=0.8, emotion="sad"), A("tante", "sit", pos=[4, -6], emotion="happy")], P([0, 10, 17], [0, 9.6, 15], [1, 4, -5], 52), envOpts=TBL, w=1.3,
       sfx=[sfx("wind", 0, -32)], **NIGHT),
     S(XR, [A("tante", "give", pos=[2, 0], facing=-0.6, prop="sweater", emotion="joy"), A("nino", "idle", pos=[-2, 0], scale=0.8, facing=0.6)], FR([0, 4.2, 0], 8, az=90, ratio=0.8), cut="qui", w=1.0, **NIGHT),
     S(XR, [A("nino_pull", "sad", pos=[0, 0], scale=0.8, emotion="sad", symbol="sweat")], HEAD(0, 0, sc=0.8, az=90, ratio=0.5), cut="pull", w=1.0, sfx=[POP(0.1)], **NIGHT)],
    # 9  À 16 ans, tu demandes une vraie fête en juin.
    [S("kitchen", [A("nino", "talk", pos=[-2, 0], scale=0.92, facing=0.7, emotion="happy"), A("maman_sofia", "idle", pos=[2, 0], facing=-0.7)], FR([0, 4.4, 0], 8.5, az=90, ratio=0.8), envOpts={"noTable": True}, w=1.5),
     dict(CARD(kind="calendar", top="JUIN", day="25", month="JUIN", bg="#fff1b8", pattern="dots", head="#ff9800"), cut="juin", w=1.0, sfx=[POP()])],
    # 10 Ta mère te dit : en juin, ce n'est pas ton anniversaire.
    [S("kitchen", [A("maman_sofia", "point", pos=[0, 0], emotion="smug")], HEAD(0, 0, az=95, ratio=0.5), envOpts={"noTable": True}, w=1.2),
     dict(CARD(kind="calendar", top="JUIN", day="25", month="JUIN", bg="#fff1b8", pattern="dots", head="#ff9800", cross=0.15), cut="ce", w=1.2, sfx=[sfx("crack", 0.2, -27)])],
    # 11 À 20 ans, tu fais un gâteau rien que pour toi.
    [S(XR, [A("nino", "celebrate", pos=[0, -6], emotion="joy")], P([0, 7, 9], [0, 6.6, 7.5], [0, 4, -5], 48), envOpts=dict(table=1), worldProps=[{"kind": "bday_cake", "pos": [0, -1.4], "candles": 5}], w=1.2, **NIGHT),
     S(XR, [], P([0, 7.4, 6.0], [0, 6.8, 4.6], [0, 4.0, -1.4], 44), envOpts=dict(table=1), worldProps=[{"kind": "bday_cake", "pos": [0, -1.4], "candles": 5}], cut="rien", w=1.0, fx=["sparkles"], **NIGHT)],
    # 12 Ton oncle souffle tes bougies en croyant que c'est un jeu.
    [S(XR, [A("oncle", "laugh", pos=[2.4, -2.6], facing=-1.2, emotion="joy")], FR([1.2, 4.4, -2.0], 6, az=70, pitch=6, ratio=0.75), envOpts=dict(table=1),
       worldProps=[{"kind": "bday_cake", "pos": [0, -1.4], "candles": 5, "outAt": 0.45}], fx=["smoke"], w=1.3, sfx=[WHOOSH(0.4)], **NIGHT),
     S(XR, [A("nino", "shocked", pos=[0, 0], symbol="!?")], HEAD(0, 0, az=90, ratio=0.55), cut="en", fx=["shake"], w=1.0, **NIGHT)],
    # 13 Pourtant, le 25 décembre, c'est le seul jour de l'année où toute ta famille est là, sans exception.
    [S("house_ext", [], P([-14, 5, 36], [-10, 6, 30], [0, 7, -6], 52), fx=["snow"], worldProps=[{"kind": "snowman", "pos": [-9, 2]}, {"kind": "garland", "pos": [0, -9.6], "w": 20, "y": 9}], w=1.0,
       sfx=[sfx("sparkle", 0.1, -28)], **NIGHT),
     S(XR, [A("mamie_rose", "sit_talk", pos=[-4, -6], emotion="joy"), A("papy", "sit_talk", pos=[0, -6], emotion="joy"), A("maman_sofia", "sit_talk", pos=[4, -6], emotion="happy")],
       P([0, 11, 20], [0, 10, 17], [0, 4, -4], 54), envOpts=TBL, worldProps=[{"kind": "buche", "pos": [0, -2], "candles": 1}],
       crowd=[dict(n=5, area=[-12, -10, 12, -8], action=["talk", "laugh", "wave"], facing=0, spread=0.4, old=0.3, emotion="joy")], cut="c'est", w=1.3, **NIGHT),
     S(XR, [A("papa_bruno", "laugh", pos=[-3, 0], emotion="joy"), A("tante", "laugh", pos=[0, -0.5], emotion="joy"), A("oncle", "laugh", pos=[3, 0], emotion="joy")],
       FR([0, 4.4, -0.4], 11, az=90, ratio=0.9), cut="toute", w=1.4, fx=["confetti"], **NIGHT),
     S(XR, [A("mamie_rose", "hug", pos=[-1.3, 0], facing=0.8, emotion="love"), A("nino", "hug", pos=[1.3, 0], facing=-0.8, emotion="happy")], FR([0, 4.2, 0], 6.5, az=90, ratio=0.8),
       cut="sans", fx=["hearts"], w=1.0, pets=[{"kind": "pixel", "pos": [3.5, 1.5], "facing": -0.4}], **NIGHT)],
    # 14 À 30 ans, c'est toi qui reçois tout le monde.
    [S("house_ext", [A("nino", "wave", pos=[0, -2], facing=0, emotion="joy")], P([28, 11, 24], [24, 10, 21], [0, 4, 2], 50), fx=["snow"],
       crowd=[dict(n=8, area=[-5, 4, 5, 13], action="walk", dir=3.14, speed=0.25, facing=3.14, spread=0.3, props=["gift"], emotion="joy")],
       worldProps=[{"kind": "snowman", "pos": [-9, 2]}, {"kind": "garland", "pos": [0, -9.6], "w": 20, "y": 9}], **NIGHT)],
    # 15 Et au dessert, ta femme perd les eaux.
    [S(XR, [A("lila", "sit", pos=[0, -6], emotion="happy"), A("nino", "sit_talk", pos=[4, -6], emotion="happy")], P([2, 7.4, 8], [2, 7, 6.5], [1.5, 4, -5], 48), envOpts=TBL,
       worldProps=[{"kind": "buche", "pos": [0, -2], "candles": 1}], w=1.0, **NIGHT),
     S(XR, [A("lila", "shocked", pos=[-1.5, 0], emotion="shocked", symbol="!"), A("nino", "scared", pos=[1.8, 0], emotion="shocked")], FR([0, 4.2, 0], 8, az=90, ratio=0.8),
       worldProps=[{"kind": "puddle", "pos": [-1.5, 1.2], "grow": [0.3, 2.4]}], cut="perd", fx=["flash", "shake"], w=1.1, sfx=[sfx("boom", 0.05, -28)], **NIGHT)],
    # 16 Ton fils naît le 25 décembre.
    [S(MAT, [A("lila", "sit", pos=[3, -9], emotion="love", prop="baby")], P([-2, 8.5, 10], [-1.5, 8, 8.5], [2, 5, -7], 50), envOpts={"tree": True}, fx=["snow"], w=1.0, **NIGHT),
     dict(CARD(kind="calendar", top="NOËL", day="25", month="DÉCEMBRE", holly=True, bg="#f3c6c6", pattern="snow"), cut="25", w=1.0, sfx=[POP()])],
    # 17 Tu le prends dans tes bras et tu lui dis : bienvenue au club.
    [S(MAT, [A("nino", "idle", pos=[-3, 2], prop="baby", emotion="love")], BODY(-3, 2, az=80, ratio=0.5), envOpts={"tree": True}, fx=["hearts"], w=1.4, **NIGHT),
     S(MAT, [A("nino", "talk", pos=[-3, 2], prop="baby", emotion="smug"), A("papy", "laugh", pos=[-6.5, -1], facing=0.5, emotion="joy")], HEAD(-3, 2, az=85, ratio=0.5),
       envOpts={"tree": True}, cut="bienvenue", w=1.3, sfx=[DING(0.3)], **NIGHT)],
    # 18 Et toi, t'es né quel jour ?
    [S(XR, [A("nino", "point_cam", pos=[0, 0], emotion="happy", symbol="?")], HEAD(0, 0, az=90, ratio=0.55), noSplit=True, pets=[{"kind": "pixel", "pos": [3, 1.5], "facing": -0.5}], **NIGHT)],
]

nino = json.loads(json.dumps(BRAND["nino"]["appearance"]))
pull = dict(nino, shirt="#c62828", shirtDesign="xmas", sleeves="long")
cast = {
    "nino": {"name": "Nino", "gender": "m", "appearance": nino},
    "nino_pull": {"name": "Nino", "gender": "m", "appearance": pull},
    "papy": {"name": "Papy", "gender": "m", "appearance": {"gender": "m", "skin": "#f2c9a0", "shirt": "#d32f2f", "shirtDesign": "santa", "sleeves": "long", "pants": "#d32f2f",
                                                          "shoes": "#1b1b1b", "hair": {"style": "bald", "color": "#f5f5f5"}, "beard": True, "santaHat": True, "accessory": "glasses", "scale": 1.05}},
    "tante": {"name": "Tante", "gender": "f", "appearance": {"gender": "f", "skin": "#e8b98c", "shirt": "#26a69a", "shirtDesign": "none", "sleeves": "long", "pants": "#4a148c", "dress": True,
                                                            "shoes": "#4a148c", "hair": {"style": "curly", "color": "#b5651d"}, "accessory": "glasses", "scale": 1}},
    "oncle": {"name": "Oncle", "gender": "m", "appearance": {"gender": "m", "skin": "#c98a5a", "shirt": "#1e88e5", "shirtDesign": "xmas", "sleeves": "long", "pants": "#37474f",
                                                            "shoes": "#3e2723", "hair": {"style": "short", "color": "#1b1b1b"}, "beard": True, "accessory": "none", "scale": 1.08}},
}
for k in ("lila", "mamie_rose", "papa_bruno", "maman_sofia"):
    cast[k] = {"name": BRAND[k]["name"], "gender": BRAND[k].get("gender", "m"), "appearance": BRAND[k]["appearance"]}

out = {"cast": cast, "defaults": {"time": "night"}, "max_shot": 1.7, "sentences": sentences}
json.dump(out, open(os.path.join(HERE, "direction.json"), "w"), indent=1, ensure_ascii=False)
json.dump({k: v for k, v in cast.items()}, open(os.path.join(HERE, "cast.json"), "w"), indent=1, ensure_ascii=False)
print(len(sentences), "sentences,", sum(len(p) for p in sentences), "shots")
