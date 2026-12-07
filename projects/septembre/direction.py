"""« Pourquoi c'est horrible de naître en septembre ? » — shot-for-shot adaptation of the reference
(flat-cartoon TikTok) in the channel's Roblox 3D style. "Toi" is Lila at every age (purple hoodie, as in
the reference), Maman Sofia is the mother; the big sister, teachers and classmates are extras.
Timing comes from input/captions.tsv (exact captions).
python3 projects/septembre/direction.py -> direction.json"""
import json
import math
import os

HERE = os.path.dirname(os.path.abspath(__file__))
BRAND = json.load(open(os.path.join(HERE, "..", "..", "assets", "brand", "cast.json"), encoding="utf-8"))


def P(frm, to, look, fov=46, look_to=None, **k):
    c = {"type": "path", "from": frm, "to": to, "look": look, "fov": fov}
    if look_to:
        c["lookTo"] = look_to
    c.update(k)
    return c


def FR(t, W, az=90.0, pitch=8.0, fov=46, ratio=0.6, push=0.08):
    """camera framing a subject of width W; az: direction towards the camera (90 = +z)"""
    d = W / (ratio * 2 * math.tan(math.radians(fov / 2)) * 0.5625)
    a, p = math.radians(az), math.radians(pitch)
    v = [-math.cos(p) * math.cos(a), math.sin(p), math.cos(p) * math.sin(a)]
    return P([round(t[i] + v[i] * d, 2) for i in range(3)], [round(t[i] + v[i] * d * (1 - push), 2) for i in range(3)], list(t), fov)


def HEAD(x, z, sc=1.0, fl=0.0, **k):
    return FR([x, 4.63 * sc + fl, z], 1.85 * sc, ratio=k.pop("ratio", 0.6), fov=k.pop("fov", 42), **k)


def BODY(x, z, sc=1.0, fl=0.0, **k):
    h = 5.25 * sc
    return FR([x, fl + h * 0.5, z], max(3.4 * sc, h * 0.5), ratio=k.pop("ratio", 0.55), **k)


def TOP(x, z, h=26, fov=40, push=0.12, ry=0.0):
    """straight top-down view (picture 'up' = -z)"""
    return P([x, h, z + 1.2], [x, h * (1 - push), z + 1.2 * (1 - push)], [x, 0, z], fov)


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




# --------------------------------------------------------------------------- sets
MO = {"date": ["2", "SEPT."], "dateColor": "#7b3fe4", "calendar": True, "sunflowers": True, "blanket": "#b69be6", "wall": "#f4ead8"}
MAT = dict(envOpts=MO)
BABY = A("toi_bebe", "sit", pos=[-2.6, -0.2], emotion="smug")
BABY_CU = P([-2.6, 5.0, 7.6], [-2.6, 5.0, 7.1], [-2.6, 4.5, 0], 40)
MAT_WIDE = P([-3, 6.2, 22], [-3, 6.0, 20.5], [-3, 4.4, 0], 50)
SIGN = lambda x, z, y=1.55: {"kind": "big_text", "text": "MA RENTRÉE", "pos": [x, z + 0.95], "y": y, "w": 2.1, "bg": "#1b1b1b", "color": "#ffffff"}
SIS = lambda act="idle", emo="angry", x=3.2, z=1.4, **k: A("soeur_6", act, pos=[x, z], emotion=emo, backpack="#1f6f7a", **k)
MOM_ARMS = lambda emo="neutral", x=-6.2, z=1.2, **k: [A("maman_sofia", "carry", pos=[x, z], facing=0.35, emotion=emo, **k),
                                                       A("toi_bebe", "idle", pos=[x + 0.5, z + 1.0], float=2.3, facing=1.2, emotion="sleep")]
STORE = dict(envOpts={})
GATE = dict(envOpts={"label": "ÉCOLE", "bench": [9, 3]})
CAL = lambda day=2, sd=4, month="SEPTEMBRE": {"kind": "calendar", "pos": [-6, -11.8], "y": 4.8, "w": 3.6, "day": day, "month": month, "startDow": sd}
CALCAM = P([-6, 6.4, 3.5], [-6, 6.4, 2.5], [-6, 5.6, -11.8], 40)
SEATED = lambda x, W=3.0, az=90, ratio=0.55: FR([x, 5.0, -3.8], W, az=az, pitch=9, fov=42, ratio=ratio)
CAKE = {"kind": "cake_big", "pos": [1.3, 0.2], "y": 3.0, "candles": 4, "scale": 0.45}
STORE_PAY = P([-7.6, 5.6, 14.6], [-7.6, 5.6, 14.0], [-7.6, 4.4, 4], 48)
CLASS = dict(envOpts={"wall": "#f2e6c4"})
LYCEE = dict(envOpts={"wall": "#e3e8ee", "white": True})
KIDS6 = [dict(n=6, area=[-6, -3, 6, 2], action=["idle", "wave", "celebrate"], emotion=["happy", "joy"], facing=0, spread=0.3, kids=1.0)]


def pupils(prefix, rows=(-1, 6), cols=(-10, -3.5, 3.5, 10), skip=(), act="sit", emo=None, sc=0.8):
    out = []
    for zi, z in enumerate(rows):
        for xi, x in enumerate(cols):
            if (zi, xi) in skip:
                continue
            out.append(A(f"{prefix}{zi}{xi}", act if not isinstance(act, list) else act[(zi + xi) % len(act)], pos=[x, z], facing=math.pi, scale=sc,
                         **({"emotion": emo if not isinstance(emo, list) else emo[(zi * 2 + xi) % len(emo)]} if emo else {})))
    return out


BOARD_SIDE = lambda x, y, z, W, **k: FR([x, y, z], W, az=-90, **k)        # camera at the blackboard, looking at the pupils' faces

sentences = [
    # 0 Pourquoi c'est horrible de naître en septembre ?        ref: baby close-up (2 SEPT. card) / mother at the bassinet
    [S("maternity", [BABY], BABY_CU, **MAT, w=1.0),
     S("maternity", [A("toi_bebe", "sit", pos=[-2.6, -0.2], emotion="neutral"), A("maman_sofia", "look_down", pos=[-6.2, 0.4], facing=0.6, emotion="happy")], MAT_WIDE, **MAT, cut="naître", w=1.4)],
    # 1 Tu nais le deux septembre, le jour de la rentrée de ta grande sœur.   ref: mother + sister arriving / sister with her sign
    [S("maternity", [A("toi_bebe", "sit", pos=[-2.6, -0.2], emotion="neutral"), A("maman_sofia", "look_down", pos=[-6.2, 0.4], facing=0.6, emotion="happy"), SIS("walk", "neutral", 5, 2, dir=-1.2, speed=0.4)],
       MAT_WIDE, **MAT, w=1.3),
     S("maternity", [SIS("idle", "angry", 0, 3)], BODY(0, 3, sc=0.68, az=90, ratio=0.55), worldProps=[SIGN(0, 3)], **MAT, cut="le", w=1.7)],
    # 2 Elle débarque à la maternité, cartable sur le dos : C'était ma rentrée à moi !
    [S("maternity", MOM_ARMS("happy") + [SIS("idle", "angry", -2.4, 2.6)], P([-4.5, 5.2, 19], [-4.5, 5.2, 18], [-4.5, 3.8, 0], 46), worldProps=[SIGN(-2.4, 2.6)], **MAT, w=2.6),
     S("maternity", [SIS("talk", "angry", 0, 3)], HEAD(0, 3, sc=0.68, ratio=0.4), worldProps=[SIGN(0, 3)], **MAT, cut="c'était", w=1.5)],
    # 3 Ta mère, toi dans les bras, lui rend son cahier de liaison signé : Comme ça, c'est fait.
    [S("maternity", MOM_ARMS("smug") + [SIS("idle", "neutral", -2.4, 2.6, prop="notebook")], P([-4.5, 5.2, 19], [-4.5, 5.2, 18], [-4.5, 3.8, 0], 46), **MAT, w=3.0),
     S("maternity", [SIS("idle", "angry", 0, 3, prop="notebook")], BODY(0, 3, sc=0.68, az=90, ratio=0.5), **MAT, cut="comme", w=1.2)],
    # 4 Depuis, chaque fin d'août, ta mère fait la rentrée et ton anniversaire dans le même caddie.   ref: aisle / checkout / top view of the trolley
    [S("store", [A("maman_sofia", "walk", pos=[-1.5, 0], dir=0, speed=0, emotion="neutral"), A("toi_6", "idle", pos=[0.8, 0.6], emotion="happy", backpack="#7b3fe4")],
       P([0, 6, 12], [0, 6, 11], [0, 4.2, 0], 50), worldProps=[{"kind": "cart", "pos": [2.6, 3], "facing": 0}], **STORE, w=1.2),
     S("store", [A("maman_sofia", "idle", pos=[-7.2, 5], facing=-0.3, emotion="neutral", prop="bag"), A("toi_6", "idle", pos=[-4.8, 5.4], facing=-0.2, emotion="happy")], P([-6.4, 5.6, 14.6], [-6.4, 5.6, 14.2], [-6.6, 4.0, 4], 52), **STORE, cut="fait", w=2.0),
     S("store", [], TOP(2.6, 3, h=12, fov=44), worldProps=[{"kind": "cart", "pos": [2.6, 3], "facing": 0, "items": ["notebook", "pencils", "notebook", "cake", "pencils", "notebook"]}], **STORE, cut="même", w=0.9)],
    # 5 À six ans, ta rentrée de CP tombe le deux.
    [S("school_gate", [A("toi_6", "idle", pos=[-1, 2], emotion="sad", backpack="#7b3fe4"), A("maman_sofia", "idle", pos=[-3.5, 1.2], emotion="happy")],
       P([0, 6.5, 30], [0, 6.5, 28], [0, 4.5, 0], 50), crowd=KIDS6, **GATE)],
    # 6 Devant l'école, les autres sont contents.
    [S("school_gate", [], P([0, 4.5, 21], [0, 4.5, 20], [0, 3.4, 0], 46), crowd=[dict(n=5, area=[-4, -1, 4, 1.5], action=["celebrate", "wave", "jump"], emotion="joy", facing=0, spread=0.2, kids=1.0)], **GATE)],
    # 7 Toi, tu pleures.
    [S("school_gate", [A("toi_6", "cry", pos=[0, 2], emotion="cry", backpack="#7b3fe4")], HEAD(0, 2, sc=0.68, ratio=0.45), **GATE)],
    # 8 La maîtresse te console : C'est normal, ma grande, le premier jour.
    [S("school_gate", [A("maitresse", "give", pos=[-1.6, 1.6], facing=0.8, emotion="happy"), A("toi_6", "sad", pos=[0.4, 2], emotion="cry", backpack="#7b3fe4")],
       FR([-0.6, 3.2, 1.8], 5.5, az=90, pitch=4, ratio=0.7), **GATE, w=1.2),
     S("school_gate", [A("maitresse", "talk", pos=[-1.6, 1.6], facing=0.5, emotion="happy"), A("toi_6", "sad", pos=[0.4, 2], emotion="sad", backpack="#7b3fe4")],
       FR([-0.6, 3.6, 1.8], 7.5, az=90, pitch=4, ratio=0.75), **GATE, cut="c'est", w=1.6)],
    # 9 À huit ans, ton cadeau sort du sac de la rentrée : un taille-crayon.
    [S("kitchen_why", [A("toi_8", "sit", pos=[-2.5, -3.8], emotion="happy"), A("maman_sofia", "idle", pos=[2.2, -6.5], prop="bag", emotion="happy")], P([0, 6.2, 17], [0, 6.2, 15.5], [0, 4.3, -3], 46),
       worldProps=[CAL()], w=2.2),
     S("kitchen_why", [A("toi_8", "sit", pos=[-2.5, -3.8], prop="sharpener", emotion="neutral")], FR([-2.5, 4.1, -3.6], 2.6, az=90, pitch=4, fov=42, ratio=0.55), cut="un", w=0.8)],
    # 10 Ta mère : Il te manquait ça dans ta trousse.
    [S("kitchen_why", [A("toi_8", "sit", pos=[-2.5, -3.8], prop="sharpener", emotion="smug"), A("maman_sofia", "talk", pos=[0.2, -6], facing=-0.4, emotion="happy")],
       FR([-1.2, 4.6, -4.5], 7, az=90, pitch=6, ratio=0.75))],
    # 11 Chaque été, tu cherches le deux sur le calendrier : un samedi, ou pile la rentrée ?
    [S("kitchen_why", [A("toi_12", "point", pos=[-3.2, -8], facing=-0.5, emotion="think")], P([-3, 6, 3], [-3, 6, 2], [-4.5, 5.2, -10], 46), worldProps=[CAL(2, 4)], envOpts={"table": False}, w=2.0),
     S("kitchen_why", [], CALCAM, worldProps=[CAL(2, 4)], cut="un", w=1.6)],
    # 12 En sixième, le deux tombe un lundi : pile la rentrée.
    [S("kitchen_why", [], CALCAM, worldProps=[CAL(2, 6)], w=1.8),
     S("kitchen_why", [A("toi_12", "idle", pos=[-3.2, -8], facing=0.1, emotion="tired")], HEAD(-3.2, -8, sc=0.85, ratio=0.5), worldProps=[CAL(2, 6)], envOpts={"table": False}, cut="pile", w=0.8)],
    # 13 À l'appel, la prof lit ta date : C'est aujourd'hui ?     ref: from behind the pupils / the teacher at her desk
    [S("class_why", pupils("e", act="sit") + [A("prof", "idle", pos=[0, -11.6], prop="paper_a", emotion="neutral")],
       P([0, 8, 10], [0, 8, 9], [0, 4.4, -9], 48), **CLASS, w=1.7),
     S("class_why", [A("prof", "talk", pos=[0, -11.6], prop="paper_a", emotion="happy")], FR([0, 5.2, -11.6], 7, az=90, pitch=6, ratio=0.8), **CLASS, cut="c'est", w=1.0)],
    # 14 Ta nouvelle classe se met à chanter joyeux anniversaire.
    [S("class_why", [A("toi_12", "sit", pos=[0, -1], facing=math.pi, emotion="neutral")] + pupils("e", rows=(-1, 6), cols=(-6.5, 6.5, -2.5, 2.5), skip={(0, 2), (0, 3)}, act=["celebrate", "wave", "sit"], emo=["joy", "happy"]),
       BOARD_SIDE(0, 4.2, 1.5, 15, pitch=8, ratio=0.95), worldProps=[], envOpts={"wall": "#f2e6c4", "cols": [-6.5, -2.5, 2.5, 6.5]})],
    # 15 Tu deviens toute rouge.
    [S("class_why", [A("toi_12", "sit", pos=[0, -1], facing=math.pi, emotion="love")], BOARD_SIDE(0, 4.4, -1, 2.6, ratio=0.55), envOpts={"wall": "#f2e6c4", "cols": [-6.5, -2.5, 2.5, 6.5]})],
    # 16 En première : encore pile la rentrée.
    [S("class_why", [A("toi", "sit", pos=[0, -1], facing=math.pi, emotion="tired")] + pupils("l", rows=(-1, 6), cols=(-6.5, 6.5, -2.5, 2.5), skip={(0, 2), (0, 3)}, act="sit", sc=1.0),
       BOARD_SIDE(0, 5, 2, 15, pitch=8, ratio=0.95), envOpts={"wall": "#e3e8ee", "white": True, "cols": [-6.5, -2.5, 2.5, 6.5]})],
    # 17 À l'appel, la prof lit ta date : C'est aujourd'hui ?
    [S("class_why", pupils("l", act="sit", sc=1.0) + [A("prof2", "idle", pos=[0, -11.6], prop="paper_a")], P([0, 8, 10], [0, 8, 9], [0, 4.4, -9], 48), **LYCEE, w=1.7),
     S("class_why", [A("prof2", "talk", pos=[0, -11.6], prop="paper_a", emotion="happy")], FR([0, 5.2, -11.6], 6, az=90, pitch=6, ratio=0.8), **LYCEE, cut="c'est", w=1.0)],
    # 18 Toi : Non.
    [S("class_why", [A("toi", "sit", pos=[0, -1], facing=math.pi, emotion="tired")], BOARD_SIDE(0, 5.4, -1, 3.2, ratio=0.55), envOpts={"wall": "#e3e8ee", "white": True, "cols": [-6.5, -2.5, 2.5, 6.5]})],
    # 19 Et personne ne chante.
    [S("class_why", [A("toi", "sit", pos=[0, -1], facing=math.pi, emotion="neutral"), A("prof2", "idle", pos=[-8, -9], facing=math.pi * 0.85, prop="paper_a")]
       + pupils("l", rows=(-1, 6), cols=(-6.5, 6.5, -2.5, 2.5), skip={(0, 2), (0, 3)}, act="sit", sc=1.0),
       P([-4, 9, -14], [-3.5, 9, -13], [0, 4.5, 2], 52), envOpts={"wall": "#e3e8ee", "white": True, "cols": [-6.5, -2.5, 2.5, 6.5]})],
    # 20 À 17 ans, ta mère t'envoie seule aux courses de la rentrée, avec sa carte.
    [S("kitchen_why", [A("toi", "sit", pos=[-2.5, -3.8], emotion="neutral"), A("maman_sofia", "give", pos=[0.4, -6.2], facing=-0.5, prop="card", emotion="smug")],
       FR([-1.2, 5.0, -4.5], 8, az=90, pitch=6, ratio=0.8), w=2.6),
     S("store", [A("toi", "give", pos=[-7.4, 5], facing=-0.6, prop="card", emotion="neutral")], STORE_PAY, **STORE, cut="carte", w=0.6)],
    # 21 Le soir, elle lit le ticket : colle, cahiers, et un casque audio.
    [S("kitchen_why", [A("maman_sofia", "sit", pos=[-2.5, -3.8], prop="receipt", emotion="think")], SEATED(-2.5, W=6, ratio=0.7), time="night", w=1.3),
     S("kitchen_why", [A("maman_sofia", "sit", pos=[-2.5, -3.8], prop="receipt", emotion="shocked")], SEATED(-2.5), time="night", cut="colle", w=1.6)],
    # 22 Toi : Mon cadeau.
    [S("kitchen_why", [A("toi", "sit", pos=[2.5, -3.8], prop="gift_small", emotion="happy")], SEATED(2.5), time="night")],
    # 23 Comme ça, c'est fait.
    [S("kitchen_why", [A("toi", "sit", pos=[2.5, -3.8], prop="gift_small", emotion="smug")], SEATED(2.5, az=80, ratio=0.5), time="night")],
    # 24 Elle reprend sa carte en souriant, et te laisse le casque.
    [S("kitchen_why", [A("toi", "sit", pos=[2.5, -3.8], emotion="happy", headphones="neck"), A("maman_sofia", "sit", pos=[-2.5, -3.8], prop="card", emotion="happy")],
       FR([0, 4.8, -3.8], 9, az=90, pitch=6, ratio=0.85), time="night")],
    # 25 Pourtant, en septembre, les anniversaires ne tombent presque jamais pendant les vacances.   ref: two calendars side by side
    [S("party_room", [], P([0, 7.6, 5.5], [0, 7.6, 4.5], [0, 7.2, -12], 56),
       worldProps=[{"kind": "calendar", "pos": [-2.6, -12.2], "y": 6.3, "month": "AOÛT", "day": 15, "startDow": 4},
                   {"kind": "calendar", "pos": [2.6, -12.2], "y": 6.3, "month": "SEPTEMBRE", "day": 2, "startDow": 0}],
       envOpts={"table": False, "bunting": False, "panel": False, "wall": "#f6d9d9"}, noSplit=True)],
    # 26 Pour tes bougies, tes proches sont rentrés.
    [S("party_room", [A("maman_sofia", "idle", pos=[1.6, -5.6], emotion="happy")], FR([0, 5.2, -4.5], 8, az=90, pitch=10, ratio=0.75),
       envOpts={"tableZ": -2.5, "cakeX": -2.0, "candles": 18, "cake": True, "balloons": [-9, -6]})],
    # 27 À tes 18 ans, casque au cou, tu ouvres la porte : ta sœur, tes cousins, tes grands-parents, tout bronzés.
    [S("driveway", [A("toi", "idle", pos=[-3, -12.8], headphones="neck", emotion="happy")], P([-3, 5.5, 4], [-3, 5.5, 2], [-3, 4.4, -13], 46),
       envOpts={"van": False, "gear": False, "house": "#f2dc9e"}, w=2.6),
     S("party_room", [A("toi", "idle", pos=[-3.5, 8], facing=math.pi, headphones="neck"), A("soeur", "celebrate", pos=[-1, -1], emotion="joy"),
                      A("cousin_a", "wave", pos=[2.2, -2], emotion="joy"), A("cousine_b", "celebrate", pos=[5, -1.5], emotion="happy"),
                      A("mamie_rose", "wave", pos=[-4.5, -4], emotion="joy"), A("papy", "idle", pos=[0.8, -5], emotion="happy")],
       P([-1, 6.5, 20], [-1, 6.5, 18.5], [0.5, 4.4, -2], 50), envOpts={"table": False, "balloons": [10, -6], "plant": True}, cut="ta", w=2.8)],
    # 28 Des années plus tard, la rentrée de tes enfants tombe le deux.
    [S("kitchen_why", [A("toi", "idle", pos=[0, -6.5], emotion="neutral"), A("enfant_a", "idle", pos=[-1.8, 4.2], backpack="#3fa06a", emotion="happy"),
                   A("enfant_b", "idle", pos=[1.6, 4.5], backpack="#f2c14e", emotion="happy")], P([0, 5.5, 19], [0, 5.5, 17.5], [0, 4, -1], 46))],
    # 29 Tu cours partout.
    [S("kitchen_why", [A("toi", "run", pos=[0, 5], dir=0.0, speed=0, prop="notebook", emotion="scared")], BODY(0, 5, az=90, ratio=0.5))],
    # 30 Le soir, devant ton gâteau, tu signes leurs cahiers de liaison.
    [S("kitchen_why", [A("toi", "sit", pos=[2.5, -3.8], prop="notebook", emotion="tired")], SEATED(2.5, W=4.2, ratio=0.6), worldProps=[CAKE], time="night")],
    # 31 Tu t'entends dire : Comme ça, c'est fait.
    [S("kitchen_why", [A("toi", "sit", pos=[2.5, -3.8], prop="notebook", emotion="smug")], SEATED(2.5, az=95, ratio=0.5), worldProps=[CAKE], time="night")],
    # 32 Et toi, ton anniversaire, c'est le combien ?
    [S("kitchen_why", [A("toi", "sit", pos=[2.5, -3.8], emotion="happy")], SEATED(2.5, ratio=0.5), worldProps=[CAKE], time="night", noSplit=True)],
]


def look(base, **over):
    a = json.loads(json.dumps(BRAND[base]["appearance"]))
    a.update(over)
    return a


PURPLE = dict(shirt="#9b7fd4", shirtDesign="hoodie", sleeves="long", dress=False, pants="#2b3a68", accessory="none")
SIS_LOOK = {"gender": "f", "skin": "#f2c9a0", "shirt": "#2e7d4f", "shirtDesign": "cardigan", "trim": "#ffffff", "sleeves": "long", "pants": "#2b4a8b",
            "shoes": "#ffffff", "hair": {"style": "ponytail", "color": "#6b4423"}, "accessory": "none"}
cast = {
    "toi_bebe": {"name": "Toi (bébé)", "gender": "f", "appearance": look("lila", scale=0.55, hair={"style": "bald", "color": "#1b1b1b"}, accessory="none", bow="#9b7fd4",
                                                                       shirt="#b69be6", shirtDesign="none", pants="#b69be6", dress=False, shoes="#b69be6", sleeves="long")},
    "toi_6": {"name": "Toi (CP)", "gender": "f", "appearance": look("lila", scale=0.68, **PURPLE)},
    "toi_8": {"name": "Toi (8 ans)", "gender": "f", "appearance": look("lila", scale=0.74, **PURPLE)},
    "toi_12": {"name": "Toi (6e)", "gender": "f", "appearance": look("lila", scale=0.85, **PURPLE)},
    "toi": {"name": "Toi", "gender": "f", "appearance": look("lila", **PURPLE)},
    "soeur_6": {"name": "Grande sœur (CP)", "gender": "f", "appearance": dict(SIS_LOOK, scale=0.68)},
    "soeur": {"name": "Grande sœur", "gender": "f", "appearance": dict(SIS_LOOK, skin="#d9a272", scale=1.0)},
    "maman_sofia": {"name": BRAND["maman_sofia"]["name"], "gender": "f", "appearance": look("maman_sofia", shirt="#2e9e4f")},
    "mamie_rose": {"name": BRAND["mamie_rose"]["name"], "gender": "f", "appearance": look("mamie_rose", skin="#e0a878")},
    "papy": {"name": "Papy", "gender": "m", "appearance": {"gender": "m", "skin": "#d39a6a", "shirt": "#ffffff", "shirtDesign": "none", "sleeves": "short", "pants": "#c9a77a",
                                                         "shoes": "#5b4a3a", "hair": {"style": "bald", "color": "#cccccc"}, "mustache": True, "accessory": "none", "scale": 1.0}},
    "maitresse": {"name": "Maîtresse", "gender": "f", "appearance": {"gender": "f", "skin": "#8a5a3b", "shirt": "#a0632f", "shirtDesign": "none", "sleeves": "long", "pants": "#3b2f2a",
                                                                   "shoes": "#3e2723", "hair": {"style": "bun", "color": "#1b1b1b"}, "accessory": "none", "scale": 1.0}},
    "prof": {"name": "Prof (6e)", "gender": "f", "role": "old", "appearance": {"gender": "f", "skin": "#f2d3b8", "shirt": "#9e9e9e", "shirtDesign": "cardigan", "trim": "#ffffff", "sleeves": "long",
                                                                            "pants": "#5d5d6b", "dress": True, "shoes": "#3e2723", "hair": {"style": "bob", "color": "#d6d6d6"}, "accessory": "glasses", "scale": 1.0}},
    "prof2": {"name": "Prof (1re)", "gender": "f", "appearance": {"gender": "f", "skin": "#6b4430", "shirt": "#ffffff", "shirtDesign": "none", "sleeves": "long", "pants": "#2b2b3b",
                                                                "shoes": "#1b1b1b", "hair": {"style": "bun", "color": "#1b1b1b"}, "accessory": "none", "scale": 1.0}},
    "cousin_a": {"name": "Cousin", "gender": "m", "appearance": {"gender": "m", "skin": "#c98a5a", "shirt": "#1f8a9e", "shirtDesign": "none", "sleeves": "short", "pants": "#2b2b3b",
                                                               "shoes": "#ffffff", "hair": {"style": "short", "color": "#2b1b10"}, "accessory": "none", "scale": 1.0}},
    "cousine_b": {"name": "Cousine", "gender": "f", "appearance": {"gender": "f", "skin": "#d9a272", "shirt": "#ff8a65", "shirtDesign": "none", "sleeves": "short", "pants": "#f2e6c4",
                                                                 "shoes": "#ffffff", "hair": {"style": "ponytail", "color": "#e2a64a"}, "accessory": "none", "scale": 0.95}},
    "enfant_a": {"name": "Ton fils", "gender": "m", "appearance": {"gender": "m", "skin": "#e8b98c", "shirt": "#3fa06a", "shirtDesign": "none", "sleeves": "long", "pants": "#2b3a68",
                                                                 "shoes": "#ffffff", "hair": {"style": "short", "color": "#6b4423"}, "accessory": "none", "scale": 0.72}},
    "enfant_b": {"name": "Ta fille", "gender": "f", "appearance": {"gender": "f", "skin": "#e8b98c", "shirt": "#f2c14e", "shirtDesign": "none", "sleeves": "long", "pants": "#2b3a68",
                                                                 "shoes": "#ffffff", "hair": {"style": "bob", "color": "#6b4423"}, "accessory": "none", "scale": 0.7}},
}
for plan in sentences:
    for sh in plan:
        sh.pop("sfx", None)          # the reference soundtrack already carries the sound design
        for a in sh["actors"]:
            if a["id"] not in cast and a["id"][0] in "el" and a["id"][1:].isdigit():
                cast[a["id"]] = {"name": "Élève", "gender": "f" if int(a["id"][1:]) % 3 else "m"}
out = {"cast": cast, "defaults": {"time": "day"}, "max_shot": 2.4, "sentences": sentences}
json.dump(out, open(os.path.join(HERE, "direction.json"), "w"), indent=1, ensure_ascii=False)
json.dump(cast, open(os.path.join(HERE, "cast.json"), "w"), indent=1, ensure_ascii=False)
print(len(sentences), "sentences,", sum(len(p) for p in sentences), "shots")
