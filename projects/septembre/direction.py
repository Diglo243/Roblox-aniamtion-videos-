"""« Pourquoi c'est horrible de naître en septembre » — shot-for-shot adaptation of the reference, brand cast:
the heroine is Lila at every age (bebe 0.5, enfant 0.72, ado 0.88, lila 1.0), Maman Sofia, her big sister (soeur / soeur_ado).
python3 projects/septembre/direction.py -> direction.json"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "_bday"))
from dirlib import A, S, P, FR, HEAD, BUST, BODY, WIDE, PHONE, INSERT, POP, DING, WHOOSH, SPARK, sfx, hy, write  # noqa: E402

MAT = dict(envOpts={"date": "2 sept.", "day": True})
CRIB = (-1.5, 1.4)
BABY = lambda emo="sleep", **k: A("bebe", "idle", pos=list(CRIB), float=2.0, emotion=emo, facing=0.2, **k)  # noqa: E731
MUM_M = lambda action="idle", **k: A("maman_sofia", action, **{"pos": [-5.2, 0.8], "facing": 0.5, **k})  # noqa: E731
SIS = lambda action="idle", **k: A("soeur", action, **{"pos": [3.4, 1.4], "facing": -0.5, "backpack": "#2e9e4f", **k})  # noqa: E731
BABY_CU = FR([CRIB[0], hy(0.5, 2.0) - 0.4, CRIB[1]], 3.2, az=90, pitch=4, ratio=0.85, fov=40)
MAT_WIDE = P([-0.5, 8.5, 22], [-0.5, 8.3, 20.5], [-1, 5.0, 0], 48)

KIT = lambda **k: dict(envOpts={"calendar": "2", **k})  # noqa: E731
KIT_N = lambda **k: dict(time="night", envOpts={"calendar": "2", **k})  # noqa: E731
CALCAM = P([0, 7, 33], [0, 7, 31], [0, 7, 0], 50)
CAL = lambda **k: S("insert", [], CALCAM, envOpts={"kind": "calendar", "bg": "#f2ecdf", "sleeve": "#7b3fe4", **k})  # noqa: E731
SCHOOL = dict(envOpts={"sign": "ÉCOLE"})
CLASS = dict(envOpts={"pupils": True, "deskZ": -2.2})
TEACH = (0, -4.2)
PUPIL = (0, 7.4)
# pupils at their desks (they face the board, i.e. the teacher's camera)
PUPILS = lambda emo="happy", act="sit", skip=(): [A(f"eleve{i}", act, pos=[x, z], facing=3.14, emotion=emo)  # noqa: E731
                                                  for i, (x, z) in enumerate([(-7, 7.4), (7, 7.4), (-7, 13.4), (0, 13.4), (7, 13.4)]) if i not in skip]
FROM_BOARD = P([0, 8.5, -5.2], [0, 8.2, -4.0], [0, 3.6, 10], 50)
HERO_DESK = lambda who="ado", sc=0.88: P([0, 6.6, 1.2], [0, 6.4, 1.9], [0, 4.3, 7.6], 40)  # noqa: E731
CHECKOUT = dict(envOpts={"items": 9})

sentences = [
    # 0 Pourquoi c'est horrible de naître en septembre ?                ref: baby CU with « 2 SEPT. » card, then mum + crib
    [S("maternite", [BABY("angry"), MUM_M()], BABY_CU, w=1.2, **MAT),
     S("maternite", [BABY("angry"), MUM_M("idle", emotion="happy")], MAT_WIDE, cut="de", w=1.0, **MAT)],
    # 1 Tu nais le deux septembre, le jour de la rentrée de ta grande sœur.   ref: mum at the crib, then the big sister with her « MA RENTRÉE » slate
    [S("maternite", [BABY("neutral"), MUM_M("look_down", emotion="love")], FR([-3.2, 4.4, 1], 7.5, az=92, pitch=6, ratio=0.85), w=1.2, **MAT),
     S("maternite", [SIS("idle", emotion="angry", prop="slate")], BODY(3.4, 1.4, sc=0.8, az=92), cut="le", w=1.3, **MAT)],
    # 2 Elle débarque à la maternité, cartable sur le dos : C'était ma rentrée à moi !   ref: sister walks in with her school bag, angry
    [S("maternite", [BABY("neutral"), MUM_M(), A("soeur", "walk", pos=[8, 2], dir=-1.57, speed=0.55, backpack="#2e9e4f", emotion="angry")], MAT_WIDE, w=1.3, **MAT),
     S("maternite", [SIS("angry", emotion="angry", prop="slate", bubble="C'était MA rentrée à moi !", bubbleAt=0.05, bubbleSize=4.4)], BUST(3.4, 1.4, sc=0.8, az=96),
       cut="c'était", w=1.4, **MAT, sfx=[POP(0.1)])],
    # 3 Ta mère, toi dans les bras, lui rend son cahier de liaison signé : Comme ça, c'est fait.   ref: mum hands the signed notebook back
    [S("maternite", [BABY("smug"), MUM_M("give", facing=0.9, prop="cahier", emotion="happy"), SIS("idle", emotion="sad")], FR([-1, 4.2, 1], 11, az=90, pitch=6, ratio=0.95), w=1.5, **MAT),
     S("maternite", [MUM_M("talk", facing=0.4, prop="cahier", emotion="smug", bubble="Comme ça, c'est fait.", bubbleAt=0.05, bubbleSize=4.2)], BUST(-5.2, 0.8, az=88), cut="comme", w=1.0,
       **MAT, sfx=[POP(0.1)])],
    # 4 Depuis, chaque fin d'août, ta mère fait la rentrée et ton anniversaire dans le même caddie.   ref: checkout, then top view of the trolley
    [S("caisse", [A("maman_sofia", "idle", pos=[-3, 6.5], facing=-0.2, emotion="neutral"), A("enfant", "idle", pos=[1, 7.2], facing=-0.3, emotion="happy"), A("dame", "idle", pos=[0, -1.2], facing=0.0, emotion="neutral")],
       P([2, 7.5, 24], [1.6, 7.3, 22], [-1, 4.2, 3], 50), w=1.6, **CHECKOUT, worldProps=[{"kind": "caddie", "pos": [-6.5, 7.2], "facing": 1.57, "items": 8}]),
     S("caisse", [], P([-6.5, 14, 9.5], [-6.5, 12.5, 8.6], [-6.5, 1.5, 7.2], 50), cut="ton", w=1.2, **CHECKOUT,
       worldProps=[{"kind": "caddie", "pos": [-6.5, 7.2], "facing": 1.57, "items": 8}, {"kind": "gear", "pos": [-6.2, 7.6], "y": 2.4}])],
    # 5 À six ans, ta rentrée de CP tombe le deux.                         ref: in front of the school, mum + the kid with her school bag
    [S("ecole", [A("maman_sofia", "idle", pos=[-2.2, 2], facing=0.2, emotion="happy"), A("enfant", "idle", pos=[0.8, 2.6], facing=0.1, backpack="#7b3fe4", emotion="neutral")],
       P([0, 7, 22], [0, 7, 20], [0, 4.6, 0], 50), **SCHOOL)],
    # 6 Devant l'école, les autres sont contents.                          ref: the other kids, happy
    [S("ecole", [A("enfant1", "wave", pos=[-2.2, 1], emotion="joy", backpack="#e8433a"), A("enfant2", "celebrate", pos=[1, 1.6], emotion="joy", backpack="#3d7bd9"),
                 A("enfant3", "jump", pos=[3.8, 0.6], emotion="happy", backpack="#ffd23f")], FR([0.8, 3.0, 1], 9, az=92, pitch=6, ratio=0.9), **SCHOOL)],
    # 7 Toi, tu pleures.                                                    ref: Lila in tears
    [S("ecole", [A("enfant", "cry", pos=[0.8, 2.6], facing=0.1, backpack="#7b3fe4")], BUST(0.8, 2.6, sc=0.72, az=90), **SCHOOL)],
    # 8 La maîtresse te console : C'est normal, ma grande, le premier jour.   ref: the teacher's hand, then the teacher with Lila
    [S("ecole", [A("maitresse", "idle", pos=[-1.6, 2], facing=0.6, emotion="happy"), A("enfant", "cry", pos=[0.8, 2.6], facing=-0.4, backpack="#7b3fe4")],
       FR([-0.4, 3.8, 2.3], 7.5, az=90, pitch=4, ratio=0.9), w=1.0, **SCHOOL),
     S("ecole", [A("maitresse", "talk", pos=[-1.6, 2], facing=0.6, emotion="happy", bubble="C'est normal, ma grande, le premier jour.", bubbleAt=0.05, bubbleSize=5.2),
                 A("enfant", "sad", pos=[0.8, 2.6], facing=-0.4, backpack="#7b3fe4")], FR([-0.4, 4.2, 2.3], 7, az=100, pitch=4, ratio=0.9), cut="c'est", w=1.6, **SCHOOL, sfx=[POP(0.1)])],
    # 9 À huit ans, ton cadeau sort du sac de la rentrée : un taille-crayon.   ref: kitchen, cake with 8 candles, mum hands the gift
    [S("cuisine", [A("enfant", "idle", pos=[-1.5, -0.4], emotion="happy"), A("maman_sofia", "give", pos=[2.5, -0.5], facing=-0.5, emotion="happy", prop="sharpener")],
       FR([0.5, 4.0, 1], 9, az=90, pitch=6, ratio=0.9), w=1.6, **KIT(cake=True, candles=8, cakeX=1.6)),
     S("cuisine", [A("enfant", "hold_up", pos=[-1.5, -0.4], emotion="tired", prop="sharpener")], BUST(-1.5, -0.6, sc=0.72, az=90), cut="un", w=1.0, **KIT(cake=True, candles=8, cakeX=1.6),
       fx=["sparkles"], sfx=[DING(0.15)])],
    # 10 Ta mère : Il te manquait ça dans ta trousse.                       ref: mum, proud
    [S("cuisine", [A("maman_sofia", "talk", pos=[2.5, -0.5], facing=-0.3, emotion="happy", bubble="Il te manquait ça dans ta trousse !", bubbleAt=0.05, bubbleSize=4.8),
                   A("enfant", "idle", pos=[-1.5, -0.4], emotion="tired", prop="sharpener")], FR([0.5, 4.2, 1], 8, az=95, pitch=4, ratio=0.9), **KIT(cake=True, candles=8, cakeX=1.6), sfx=[POP(0.1)])],
    # 11 Chaque été, tu cherches le deux sur le calendrier : un samedi, ou pile la rentrée ?   ref: the kid at the wall calendar, then the finger on the 2
    [S("cuisine", [A("enfant", "think", pos=[0, -2], emotion="think", symbol="?")], BUST(0, -2, sc=0.72, az=90), w=1.2, **KIT(table=False)),
     CAL(day=2, offset=1, fx=-1.0, fy=10.7) | dict(cut="un", w=1.6, sfx=[POP(0.2)])],
    # 12 En sixième, le deux tombe un lundi : pile la rentrée.            ref: calendar (2 = Monday), then the preteen, fed up
    [CAL(day=2, offset=-1, fx=-5.5, fy=10.7) | dict(w=1.4, sfx=[DING(0.3)]),
     S("cuisine", [A("ado", "idle", pos=[0, -2], emotion="tired", backpack="#7b3fe4")], BUST(0, -2, sc=0.88, az=90), cut="pile", w=1.0, **KIT(table=False))],
    # 13 À l'appel, la prof lit ta date : C'est aujourd'hui ?               ref: class seen from the back, then the teacher reading her list
    [S("classe", [A("prof", "idle", pos=list(TEACH), emotion="neutral", prop="clipboard")] + PUPILS("neutral") + [A("ado", "sit", pos=list(PUPIL), facing=3.14, emotion="neutral")],
       P([0, 13, 24], [0, 12.6, 22.5], [0, 4, -3], 50), w=1.0, **CLASS),
     S("classe", [A("prof", "talk", pos=list(TEACH), emotion="happy", prop="clipboard", bubble="C'est aujourd'hui ?", bubbleAt=0.05, bubbleSize=4.0)],
       BUST(TEACH[0], TEACH[1], az=90), cut="c'est", w=1.0, envOpts={"deskZ": -2.2}, sfx=[POP(0.1)])],
    # 14 Ta nouvelle classe se met à chanter joyeux anniversaire.          ref: the pupils singing, seen from the board
    [S("classe", PUPILS("joy", "sit_talk") + [A("ado", "sit", pos=list(PUPIL), facing=3.14, emotion="shocked")], FROM_BOARD, **CLASS,
       fx=["confetti"], sfx=[sfx("cheer", 0, -28)])],
    # 15 Tu deviens toute rouge.                                             ref: close-up, blushing
    [S("classe", [A("ado", "sit", pos=list(PUPIL), facing=3.14, emotion="love", symbol="sweat")] + PUPILS("joy", "sit_talk"), HERO_DESK(), **CLASS)],
    # 16 En première : encore pile la rentrée.                               ref: older class, the teen at her desk
    [S("classe", PUPILS("neutral") + [A("ado", "sit", pos=list(PUPIL), facing=3.14, emotion="tired")], FROM_BOARD, envOpts={"pupils": True, "deskZ": -2.2, "wall": "#dfe9f3"})],
    # 17 À l'appel, la prof lit ta date : C'est aujourd'hui ?               ref: another teacher, same question
    [S("classe", [A("maitresse", "idle", pos=list(TEACH), emotion="neutral", prop="clipboard")], BUST(TEACH[0], TEACH[1], az=90), w=1.0, envOpts={"deskZ": -2.2, "wall": "#dfe9f3"}),
     S("classe", [A("maitresse", "talk", pos=list(TEACH), emotion="happy", prop="clipboard", bubble="C'est aujourd'hui ?", bubbleAt=0.05, bubbleSize=4.0)], HEAD(TEACH[0], TEACH[1], az=90),
       cut="c'est", w=1.0, envOpts={"deskZ": -2.2, "wall": "#dfe9f3"}, sfx=[POP(0.1)])],
    # 18 Toi : Non.                                                          ref: the teen, flat
    [S("classe", [A("ado", "sit_talk", pos=list(PUPIL), facing=3.14, emotion="smug", bubble="Non.", bubbleAt=0.0, bubbleSize=2.6)], HERO_DESK(),
       envOpts={"pupils": True, "deskZ": -2.2, "wall": "#dfe9f3"}, sfx=[POP(0.0)])],
    # 19 Et personne ne chante.                                              ref: the silent class
    [S("classe", PUPILS("neutral") + [A("ado", "sit", pos=list(PUPIL), facing=3.14, emotion="neutral")], FROM_BOARD, envOpts={"pupils": True, "deskZ": -2.2, "wall": "#dfe9f3"},
       sfx=[sfx("wind", 0, -32)])],
    # 20 À 17 ans, ta mère t'envoie seule aux courses de la rentrée, avec sa carte.   ref: mum hands her card at the table, then the card at the checkout
    [S("cuisine", [A("maman_sofia", "give", pos=[2.5, -0.5], facing=-0.5, emotion="happy", prop="card"), A("ado", "idle", pos=[-1.5, -0.4], facing=0.3, emotion="happy")],
       FR([0.5, 4.3, 1], 9, az=90, pitch=6, ratio=0.9), w=1.7, **KIT()),
     S("caisse", [A("ado", "give", pos=[3.5, 5.8], facing=2.6, prop="card"), A("dame", "idle", pos=[3, -1.2], emotion="happy")], FR([3.2, 4.4, 2.5], 9, az=40, pitch=10, ratio=0.9),
       cut="avec", w=1.0, **CHECKOUT, sfx=[sfx("cash", 0.3, -28)])],
    # 21 Le soir, elle lit le ticket : cahiers, colle, et un casque audio.   ref: mum at the table reading the long receipt
    [S("cuisine", [A("maman_sofia", "idle", pos=[1.2, -0.4], emotion="think", prop="receipt")], BUST(1.2, -0.4, az=90), w=1.0, **KIT_N()),
     S("insert", [], INSERT, envOpts={"kind": "card", "title": "CAHIERS|COLLE|CASQUE AUDIO", "sub": "TOTAL : 92,40 €", "paper": "#ffffff", "ink": "#333333", "size": 80, "bg": "#2e9e4f"},
       cut="cahiers", w=1.6, sfx=[POP(0.1), POP(0.5), DING(0.9)])],
    # 22 Toi : Mon cadeau.                                                   ref: the teen with the headphones box
    [S("cuisine", [A("ado", "hold_up", pos=[1.2, -0.4], emotion="smug", prop="headphones", bubble="Mon cadeau.", bubbleAt=0.0, bubbleSize=3.2)], BUST(1.2, -0.4, sc=0.88, az=90), **KIT_N(), sfx=[POP(0.0)])],
    # 23 Comme ça, c'est fait.                                               ref: same, smug
    [S("cuisine", [A("ado", "idle", pos=[1.2, -0.4], emotion="smug", prop="headphones", bubble="Comme ça, c'est fait.", bubbleAt=0.0, bubbleSize=4.0)], HEAD(1.2, -0.4, sc=0.88, az=90),
       **KIT_N(), sfx=[POP(0.0)])],
    # 24 Elle reprend sa carte en souriant, et te laisse le casque.          ref: mum smiles, takes her card back
    [S("cuisine", [A("maman_sofia", "laugh", pos=[-3.2, -0.6], facing=0.4, prop="card"), A("ado", "idle", pos=[1, -0.6], facing=-0.3, emotion="happy", prop="headphones")],
       FR([-1, 4.3, 1], 9, az=90, pitch=6, ratio=0.9), **KIT_N(), fx=["hearts"])],
    # 25 Pourtant, en septembre, les anniversaires ne tombent presque jamais pendant les vacances.   ref: the calendar insert
    [CAL(day=2, offset=1, finger=False, bg="#f6d7e6") | dict(w=1.0),
     S("insert", [], INSERT, envOpts={"kind": "card", "title": "PAS EN|VACANCES", "sub": "tout le monde est rentré", "paper": "#ffe2a8", "ink": "#2e6d4a", "bg": "#f6d7e6"},
       cut="les", w=1.6, sfx=[POP(0.1)])],
    # 26 Pour tes bougies, tes proches sont rentrés.                          ref: Lila at the table with her cake
    [S("cuisine", [A("ado", "idle", pos=[1.2, -0.4], emotion="happy", prop="headphones"), A("maman_sofia", "celebrate", pos=[-3.6, -0.8], emotion="joy")], FR([-1, 4.2, 1], 9.5, az=90, ratio=0.9),
       **KIT_N(cake=True, candles=7, cakeX=-1.6))],
    # 27 À tes 18 ans, casque au cou, tu ouvres la porte : ta sœur, tes cousins, tes grands-parents, tout bronzés.   ref: Lila at the door, the tanned family outside
    [S("entree", [A("lila", "walk", pos=[1.5, 1.5], dir=3.14, speed=0.35, prop="headphones")], P([4, 7.8, 18], [3.6, 7.6, 16.5], [0, 5, -6], 50), w=1.2),
     S("entree", [A("lila", "idle", pos=[3.2, -3.4], facing=3.6, prop="headphones"), A("soeur_ado", "wave", pos=[-2.4, -10.5], emotion="joy"), A("cousin", "celebrate", pos=[0, -12], emotion="joy"),
                  A("cousine", "wave", pos=[2.4, -10.8], emotion="happy"), A("mamie_rose", "wave", pos=[-1.6, -14.5], emotion="happy"), A("papi", "idle", pos=[1.8, -14.8], emotion="happy")],
       P([-1.0, 7.0, 9], [-1.0, 6.9, 7.5], [0, 4.5, -10], 50), cut="ta", w=2.4, sfx=[sfx("cheer", 0, -30)])],
    # 28 Des années plus tard, la rentrée de tes enfants tombe le deux.     ref: Lila, now a mum, with her two kids and their school bags
    [S("cuisine", [A("lila", "idle", pos=[0, -2.4], emotion="neutral"), A("enfant1", "idle", pos=[-2.6, -1], facing=0.3, backpack="#e8433a", emotion="happy"),
                   A("enfant2", "idle", pos=[2.6, -1], facing=-0.3, backpack="#3d7bd9", emotion="happy")], FR([0, 4.2, -1.4], 10, az=90, ratio=0.9), **KIT(table=False))],
    # 29 Tu cours partout.                                                   ref: Lila running with a pile of notebooks
    [S("cuisine", [A("lila", "run", pos=[-4, -1], dir=0, speed=0.7, emotion="scared", prop="cahier", symbol="sweat")], P([0, 7.5, 24], [0, 7.5, 23], [0, 4.6, -1], 52), **KIT(table=False),
       fx=["speed"], sfx=[WHOOSH(0)])],
    # 30 Le soir, devant ton gâteau, tu signes leurs cahiers de liaison.    ref: Lila at the table, cake + notebooks
    [S("cuisine", [A("lila", "idle", pos=[1.2, -0.4], emotion="tired", prop="cahier")], FR([-0.4, 4.3, 0.6], 8, az=90, pitch=12, ratio=0.85), **KIT_N(cake=True, candles=9, cakeX=-2.4))],
    # 31 Tu t'entends dire : Comme ça, c'est fait.                          ref: Lila realises she sounds like her mum
    [S("cuisine", [A("lila", "talk", pos=[1.2, -0.4], emotion="smug", prop="cahier")], BUST(1.2, -0.4, az=90), w=1.0, **KIT_N(cake=True, candles=9, cakeX=-2.4)),
     S("cuisine", [A("lila", "talk", pos=[1.2, -0.4], emotion="shocked", prop="cahier", bubble="Comme ça, c'est fait.", bubbleAt=0.0, bubbleSize=4.0)], HEAD(1.2, -0.4, az=90),
       cut="comme", w=1.2, **KIT_N(cake=True, candles=9, cakeX=-2.4), fx=["punch"], sfx=[POP(0.0)])],
    # 32 Et toi, ton anniversaire, c'est le combien ?                        ref: Lila smiles to camera
    [S("cuisine", [A("lila", "talk", pos=[1.2, -0.4], emotion="happy")], BUST(1.2, -0.4, az=90, push=0.12), **KIT_N(cake=True, candles=9, cakeX=-2.4), fx=["sparkles"], pets=[{"kind": "pixel", "pos": [5.5, -1.5], "facing": -0.6}])],
]

ELEVE = lambda shirt, skin, hair, style, g="m": {"name": "Élève", "gender": g, "appearance": {  # noqa: E731
    "gender": g, "skin": skin, "shirt": shirt, "shirtDesign": "none", "sleeves": "short", "pants": "#3a4a6a", "shoes": "#ffffff",
    "hair": {"style": style, "color": hair}, "scale": 0.86}}
write(HERE, sentences, cast_extra={
    "eleve0": ELEVE("#e8433a", "#f2c9a0", "#3b2a1a", "short"),
    "eleve1": ELEVE("#3fbf5f", "#8d5a3b", "#1a1a1a", "buns", "f"),
    "eleve2": ELEVE("#3d7bd9", "#f5cfa9", "#e0b04a", "ponytail", "f"),
    "eleve3": ELEVE("#f0a03c", "#c68d62", "#2a1a10", "curly"),
    "eleve4": ELEVE("#9b7fd6", "#f2c9a0", "#7a3b1a", "spiky"),
})
