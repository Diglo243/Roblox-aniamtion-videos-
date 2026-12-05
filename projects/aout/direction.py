"""« Pourquoi c'est horrible de naître en août » — shot-for-shot adaptation of the reference, brand cast:
the heroine is Lila at every age (bebe 0.5, enfant 0.72, ado 0.88, lila 1.0), Papa Bruno, Maman Sofia, Mamie Rose.
python3 projects/aout/direction.py -> direction.json"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "_bday"))
from dirlib import A, S, P, FR, HEAD, BUST, BODY, WIDE, PHONE, INSERT, POP, DING, WHOOSH, SPARK, sfx, hy, write  # noqa: E402

MAT = dict(envOpts={"date": "12 août"})
CRIB = (-1.5, 1.4)
BABY = lambda emo="sleep", **k: A("bebe", "idle", pos=list(CRIB), float=2.0, emotion=emo, facing=0.2, **k)  # noqa: E731
DAD_M = lambda action="idle", **k: A("papa_bruno", action, pos=[3.2, 0.6], facing=-0.5, **k)  # noqa: E731
BABY_CU = FR([CRIB[0], hy(0.5, 2.0) - 0.4, CRIB[1]], 3.2, az=90, pitch=4, ratio=0.85, fov=40)
MAT_WIDE = P([1, 8.5, 22], [1, 8.3, 20.5], [0.5, 5.2, 0], 48)
WIN = P([0, 13, 22], [0, 13.2, 20.5], [0, 13, -10], 50)
SKY = P([0, 6, 30], [0, 6.5, 28], [0, 22, -40], 55)
HOUSE = dict(envOpts={"open": True})
SALON = dict(envOpts={"table": True, "candles": 6, "balloons": True})
POOL = dict(envOpts={"candles": 9})

sentences = [
    # 0 Pourquoi c'est horrible de naître en août ?                     ref: baby CU with « 12 AOÛT » card, dad next to the crib
    [S("maternite", [BABY("sleep"), DAD_M()], BABY_CU, w=1.2, **MAT),
     S("maternite", [BABY("sleep"), DAD_M("idle", prop="suitcase_hand")], MAT_WIDE, cut="de", w=1.0, **MAT)],
    # 1 Tu nais le douze août, en plein mois des départs.               ref: wide, baby wakes up grumpy, night window
    [S("maternite", [BABY("smug"), DAD_M()], BABY_CU, w=1.2, **MAT),
     S("fenetre_nuit", [], WIN, cut="en", w=1.2, time="night", envOpts={"stars": 0})],
    # 2 Ton père débarque à la maternité en tongs, avec la valise des vacances.   ref: dad arrives, then the suitcase + swim ring
    [S("maternite", [BABY("neutral"), A("papa_bruno", "walk", pos=[8, 1.5], dir=-1.57, speed=0.5, prop="suitcase_hand")], MAT_WIDE, w=1.9, **MAT),
     S("maternite", [A("papa_bruno", "idle", pos=[3.2, 0.6], prop="suitcase_hand")], FR([3.6, 1.6, 1.4], 5.2, az=90, pitch=10, ratio=0.75), cut="avec", w=1.1, **MAT)],
    # 3 Il te regarde, puis la valise : On part quand même le quatorze ?    ref: dad bust over the crib, eyes going baby -> suitcase
    [S("maternite", [BABY("smug"), DAD_M("look_down", emotion="happy", prop="suitcase_hand")], FR([1.0, 4.4, 0.8], 7.5, az=95, pitch=4, ratio=0.85), w=1.4, **MAT),
     S("maternite", [BABY("shocked"), DAD_M("talk", emotion="happy", prop="suitcase_hand", bubble="On part quand même le 14 ?", bubbleAt=0.05, bubbleSize=4.6)], BUST(3.2, 0.6, az=100), cut="on", w=1.6, **MAT,
       sfx=[POP(0.1)])],
    # 4 Il la range sous ton berceau.                                    ref: wide, the suitcase slides under the crib
    [S("maternite", [BABY("angry"), DAD_M("kneel")], MAT_WIDE, worldProps=[{"kind": "suitcase", "pos": [-1.5, 1.6], "scale": 0.55, "ring": "#ffd23f"}], **MAT)],
    # 5 Dehors, cette nuit-là, il pleut des étoiles filantes.          ref: window at night, then the meteor shower
    [S("fenetre_nuit", [], WIN, time="night", envOpts={"stars": 1}, w=1.3),
     S("fenetre_nuit", [], P([0, 12, 16], [0, 13, 13], [0, 16, -30], 50), time="night", envOpts={"stars": 9}, cut="il", w=1.4, sfx=[SPARK(0.2), SPARK(0.8)])],
    # 6 Tes parents ne lèvent pas les yeux.                             ref: mum in bed, dad busy with the bags, nobody looks at the window
    [S("maternite", [A("maman_sofia", "phone", pos=[-11, -1], facing=0.6, prop="phone"), A("papa_bruno", "carry", pos=[4.5, 1.5], facing=-0.7, prop="suitcase_hand"), BABY("neutral")],
       P([-2, 9, 23], [-2, 9, 21.5], [-3, 5, 0], 50), envOpts={"date": "12 août", "day": False})],
    # 7 Ton père part chaque année le quatorze, veille du quinze août.  ref: the packed car in front of the house, dad and kid
    [S("maison_depart", [A("papa_bruno", "point", pos=[-2, 2], facing=-0.4, emotion="happy"), A("enfant", "idle", pos=[1.5, 3], facing=-0.3, emotion="tired")],
       P([2, 7.5, 26], [1.5, 7.2, 23.5], [-3, 4.5, 0], 50), **HOUSE)],
    # 8 Sa phrase : Presque un Français sur deux part en août.          ref: dad bust in front of the car, then close-up
    [S("maison_depart", [A("papa_bruno", "talk", pos=[-2, 2], facing=0.1, emotion="happy")], BUST(-2, 2, az=95), w=1.3, **HOUSE),
     S("maison_depart", [A("papa_bruno", "point", pos=[-2, 2], facing=0.1, emotion="happy", bubble="1 Français sur 2 part en août !", bubbleAt=0.05, bubbleSize=4.8)], HEAD(-2, 2, az=80), cut="presque",
       w=1.6, **HOUSE, sfx=[POP(0.1)])],
    # 9 On va pas rester dans l'autre moitié.                          ref: dad + kid by the car
    [S("maison_depart", [A("papa_bruno", "celebrate", pos=[-2, 2], facing=0.2, emotion="joy"), A("enfant", "sad", pos=[1.5, 3], facing=-0.3)], FR([-0.3, 3.6, 2.5], 9.5, az=92, ratio=0.85), **HOUSE)],
    # 10 À six ans, pour que tes copains soient là, ta fête a lieu fin juin.   ref: the kids around the cake (wide), the party
    [S("salon_fete", [A("enfant", "idle", pos=[0, -0.5], emotion="happy"), A("enfant1", "celebrate", pos=[-3, -0.3]), A("enfant2", "wave", pos=[3, -0.3], emotion="joy"),
                      A("maman_sofia", "idle", pos=[-6.5, -2], facing=0.4, emotion="happy")], P([0, 8.5, 22], [0, 8.2, 19.5], [0, 4.2, 0], 48), w=1.4, **SALON,
       worldProps=[{"kind": "board_text", "text": "JUIN", "pos": [-7, -6.4], "y": 7, "w": 3, "h": 1.6, "bg": "#e8433a", "size": 110}]),
     S("salon_fete", [A("enfant", "idle", pos=[0, -0.5], emotion="neutral"), A("enfant1", "jump", pos=[-3, -0.3]), A("enfant2", "dance", pos=[3, -0.3], emotion="joy")],
       FR([0, 4, 0], 10, az=90, pitch=8, ratio=0.9), cut="ta", w=1.4, **SALON, fx=["confetti"])],
    # 11 Tu souffles six bougies sans avoir six ans.                    ref: close-up behind the cake, unimpressed
    [S("salon_fete", [A("enfant", "idle", pos=[0, -0.5], emotion="tired")], FR([0, 3.6, 0.6], 4.4, az=90, pitch=6, ratio=0.75, fov=40), **SALON)],
    # 12 En CE2, c'est chez ta grand-mère, au bord de sa piscine.       ref: grandma's table by the pool
    [S("piscine", [A("mamie_rose", "wave", pos=[-3.5, 0.2], emotion="happy"), A("enfant", "idle", pos=[0, 0.8], emotion="neutral"), A("papi", "idle", pos=[3.5, 0.2], emotion="happy")],
       P([3, 9, 26], [2.5, 8.6, 23], [0, 3.6, 2], 50), **POOL)],
    # 13 Le plus jeune invité, après toi, est à la retraite.            ref: the old guests around the kid
    [S("piscine", [A("mamie_rose", "laugh", pos=[-3.5, 0.2]), A("enfant", "idle", pos=[0, 0.8], emotion="tired"), A("papi", "laugh", pos=[3.5, 0.2]),
                   A("vieux1", "idle", pos=[-6.5, -0.5], emotion="happy"), A("vieux2", "idle", pos=[6.5, -0.5], emotion="happy")], FR([0, 4.4, 0.5], 14, az=90, pitch=8, ratio=0.95), w=1.2, **POOL),
     S("piscine", [A("mamie_rose", "talk", pos=[-3.5, 0.2]), A("enfant", "idle", pos=[0, 0.8], emotion="tired")], FR([-1.7, 4.2, 0.5], 6.5, az=90, pitch=4, ratio=0.9), cut="est", w=1.0, **POOL)],
    # 14 Ta grand-mère : Tu vois, t'as plein d'amis.                    ref: grandma + kid close
    [S("piscine", [A("mamie_rose", "talk", pos=[-3.5, 0.2], facing=0.5, emotion="happy", bubble="Tu vois, t'as plein d'amis !", bubbleAt=0.25, bubbleSize=4.4), A("enfant", "idle", pos=[0, 0.8], emotion="tired")],
       FR([-1.7, 4.4, 0.5], 7, az=88, pitch=4, ratio=0.9), **POOL, sfx=[POP(0.3)])],
    # 15 En troisième, tu invites quatorze personnes.                   ref: invitations
    [S("insert", [], INSERT, envOpts={"kind": "flyers", "bg": "#e9dcc4"}, sfx=[POP(0.2), POP(0.5)])],
    # 16 Cinq viennent, et vous dansez quand même.                      ref: the few friends dancing in the living room
    [S("salon_fete", [A("ado", "wave", pos=[0, 1], emotion="happy"), A("pote1", "idle", pos=[-3, 0.5]), A("pote2", "idle", pos=[3, 0.5])], FR([0, 4, 1], 10, az=90, ratio=0.9), w=1.0,
       envOpts={"rug": True, "balloons": True}),
     S("salon_fete", [A("ado", "dance", pos=[0, 1], emotion="joy"), A("pote1", "dance", pos=[-3, 0.5]), A("pote2", "dance", pos=[3, 0.5], emotion="joy"), A("amie", "dance", pos=[-5.5, -1]),
                      A("pote3", "dance", pos=[5.5, -1])], FR([0, 4, 0], 13, az=90, pitch=8, ratio=0.95), cut="et", w=1.6, envOpts={"rug": True, "balloons": True}, fx=["confetti"], sfx=[sfx("cheer", 0, -30)])],
    # 17 Les neuf autres t'écrivent le lendemain.                       ref: the phone full of excuses
    [S("phone2", [], PHONE, envOpts={"mode": "chat", "name": "9 messages", "text": "dsl j'ai pas pu venir|bon anniv' quand même 🎂", "sleeve": "#7b3fe4"}, sfx=[POP(0.2), POP(0.45), POP(0.7)])],
    # 18 Au lycée, tu fêtes le 31, pour avoir tes potes.                 ref: mum brings the cake, friends on the couch
    [S("salon_fete", [A("maman_sofia", "give", pos=[-4, 1.5], facing=0.6, prop="gateau", emotion="happy"), A("pote1", "sit", pos=[0, -3.8]), A("pote3", "sit", pos=[3, -3.8]), A("ado", "idle", pos=[5.5, 0.5], facing=-0.4)],
       P([0, 8, 21], [0, 7.8, 19], [0, 4, -1], 48), w=1.1, time="night", envOpts={"sofa": True, "rug": True, "nightWin": True}),
     S("salon_fete", [A("pote1", "sit", pos=[0, -3.8]), A("pote3", "sit", pos=[3, -3.8], emotion="tired"), A("pote2", "sit", pos=[-3, -3.8])], FR([0, 3.6, -3.5], 10, az=90, pitch=6, ratio=0.95), cut="pour",
       w=1.0, time="night", envOpts={"sofa": True, "rug": True, "nightWin": True})],
    # 19 Ils ont la flemme.                                              ref: slumped friends
    [S("salon_fete", [A("pote1", "sit_sad", pos=[0, -3.8], emotion="tired"), A("pote3", "sit_sad", pos=[3, -3.8], emotion="tired", symbol="zzz"), A("pote2", "sit", pos=[-3, -3.8], emotion="tired", prop="phone")],
       FR([0, 3.6, -3.5], 9, az=90, pitch=4, ratio=0.95), time="night", envOpts={"sofa": True, "rug": True, "nightWin": True})],
    # 20 Même ta grand-mère : Je viendrai pour la rentrée de ta cousine.  ref: grandma in her sun hat on the phone
    [S("piscine", [A("mamie_rose", "phone", pos=[0, -2], prop="phone", emotion="happy")], FR([0, 4.6, -2], 7, az=90, pitch=6, ratio=0.8), envOpts={"table": False, "lounger": True}, w=1.3),
     S("piscine", [A("mamie_rose", "talk", pos=[0, -2], prop="phone", emotion="happy", bubble="Je viendrai pour la rentrée de ta cousine", bubbleAt=0.05, bubbleSize=5.6)], HEAD(0, -2, az=95),
       envOpts={"table": False, "lounger": True}, cut="pour", w=1.4, sfx=[POP(0.1)])],
    # 21 C'est plus important.                                           ref: the teen, disappointed
    [S("salon_fete", [A("ado", "sad", pos=[0, 0], emotion="sad")], BUST(0, 0, sc=0.88), envOpts={"bunting": False})],
    # 22 Elle t'envoie un vocal chanté faux.                             ref: phone with the voice message
    [S("phone2", [], PHONE, envOpts={"mode": "vocal", "name": "Mamie", "sleeve": "#7b3fe4"}, sfx=[sfx("ding", 0.2, -27)])],
    # 23 Le 26 décembre, c'est l'anniversaire de ton père.               ref: family around dad and his cake (winter)
    [S("salon_fete", [A("papa_bruno", "idle", pos=[0, -0.5], emotion="happy"), A("maman_sofia", "idle", pos=[-3.5, -1], emotion="happy"), A("mamie_rose", "idle", pos=[-6.5, -1.5]),
                      A("ado", "idle", pos=[3.5, -1])], P([0, 7.5, 20], [0, 7.3, 18], [0, 4.4, 0], 48), w=1.0, time="night",
       envOpts={"table": True, "candles": 5, "cakeColor": "#7a4028", "rug": True, "nightWin": True, "cloth": "check"}, worldProps=[{"kind": "garland", "pos": [0, -5.8], "y": 13, "w": 26}]),
     S("salon_fete", [A("papa_bruno", "idle", pos=[0, -0.5], emotion="happy"), A("maman_sofia", "idle", pos=[-3.5, -1], emotion="happy")], FR([-1, 4.4, 0], 9, az=90, ratio=0.9), cut="c'est", w=1.2,
       time="night", envOpts={"table": True, "candles": 5, "rug": True, "nightWin": True, "cloth": "check"})],
    # 24 À 17 ans, tu poses une valise devant son gâteau.                ref: the teen puts a suitcase on the table
    [S("salon_fete", [A("papa_bruno", "idle", pos=[0, -0.5], emotion="happy"), A("ado", "give", pos=[3.5, 0], facing=-0.6, emotion="smug")], FR([1.5, 4.2, 0.5], 8.5, az=90, ratio=0.9), w=0.9,
       time="night", envOpts={"table": True, "candles": 5, "rug": True, "nightWin": True, "cloth": "check"}),
     S("salon_fete", [A("papa_bruno", "shocked", pos=[0, -0.5]), A("ado", "point", pos=[3.5, 0], facing=-0.6, emotion="smug")], FR([1, 4.0, 1], 7.5, az=80, ratio=0.9), cut="une", w=1.1, time="night",
       envOpts={"table": True, "candles": 5, "rug": True, "nightWin": True, "cloth": "check"}, worldProps=[{"kind": "suitcase", "pos": [2.3, 2.6], "y": 3.2, "scale": 0.45, "ring": "#ffd23f"}])],
    # 25 On part quand même demain ?                                     ref: the teen says it
    [S("salon_fete", [A("ado", "talk", pos=[3.5, 0], facing=-0.4, emotion="smug", bubble="On part quand même demain ?", bubbleAt=0.05, bubbleSize=4.6)], HEAD(3.5, 0, sc=0.88, az=100), time="night",
       envOpts={"table": True, "candles": 5, "rug": True, "nightWin": True, "cloth": "check"}, sfx=[POP(0.1)])],
    # 26 La famille éclate de rire.                                      ref: everybody laughs
    [S("salon_fete", [A("papa_bruno", "idle", pos=[0, -0.5], emotion="tired"), A("maman_sofia", "laugh", pos=[-3.5, -1]), A("mamie_rose", "laugh", pos=[-6.5, -1.5]), A("ado", "laugh", pos=[3.5, 0])],
       P([0, 7.5, 20], [0, 7.3, 18], [0, 4.4, 0], 48), time="night", envOpts={"table": True, "candles": 5, "rug": True, "nightWin": True, "cloth": "check"},
       worldProps=[{"kind": "suitcase", "pos": [2.3, 2.6], "y": 3.2, "scale": 0.45, "ring": "#ffd23f"}], sfx=[sfx("cheer", 0, -30)])],
    # 27 Lui, un peu moins.                                              ref: dad's close-up
    [S("salon_fete", [A("papa_bruno", "idle", pos=[0, -0.5], emotion="tired", symbol="sweat")], HEAD(0, -0.5, az=90), time="night",
       envOpts={"table": True, "candles": 5, "rug": True, "nightWin": True, "cloth": "check"})],
    # 28 À 18 ans, même tes parents partent avant le douze, en te laissant le barbecue.   ref: parents leave with the bags, Lila keeps the barbecue
    [S("maison_depart", [A("papa_bruno", "wave", pos=[-4, 1.5], facing=0.3, prop="suitcase_hand", emotion="happy"), A("maman_sofia", "wave", pos=[-1, 2], facing=0.2, emotion="happy"),
                         A("lila", "idle", pos=[3, 3], facing=-0.3, emotion="neutral")], P([1, 7.5, 25], [0.8, 7.3, 23], [-1, 4.4, 0], 50), w=1.4, **HOUSE),
     S("maison_depart", [A("lila", "idle", pos=[3, 3], facing=-0.2, emotion="tired")], BUST(3, 3, az=95), cut="en", w=1.6, envOpts={"open": True, "bbq": True})],
    # 29 Pourtant, la nuit de ton anniversaire, c'est la plus grosse pluie d'étoiles filantes de l'été.   ref: the sky over the roofs fills with shooting stars
    [S("ciel_etoiles", [], SKY, time="night", envOpts={"stars": 4}, w=1.2),
     S("ciel_etoiles", [], P([0, 20, 30], [0, 24, 26], [0, 50, -60], 55), time="night", envOpts={"stars": 18}, cut="pluie", w=1.4, sfx=[SPARK(0.1), SPARK(0.6)])],
    # 30 Et pour tous les nés d'août, le ciel en fait tomber presque tout le mois.   ref: the rooftops under the stars
    [S("ciel_etoiles", [], P([-6, 8, 34], [6, 8, 34], [0, 26, -40], 55), time="night", envOpts={"stars": 14})],
    # 31 Tes potes allument le barbecue, et vous finissez allongés sur la terrasse.   ref: friends at the barbecue, then everyone lying down
    [S("ciel_etoiles", [A("pote1", "idle", pos=[-4.5, 0.5], emotion="happy"), A("lila", "idle", pos=[-1.5, 1], emotion="happy"), A("pote2", "wave", pos=[3, 0.5], emotion="joy"),
                        A("pote3", "idle", pos=[5.5, -0.5], emotion="happy")], P([0, 7, 22], [0, 7, 20], [0, 5, -2], 50), time="night", envOpts={"terrace": True, "bbqX": 0.8, "stars": 6}, w=1.6, fx=["smoke"]),
     S("terrasse_top", [A("lila", "lie", pos=[0, 0.5], emotion="happy"), A("pote2", "lie", pos=[-4.6, 0.5], emotion="happy"), A("pote1", "lie", pos=[4.6, 0.5], emotion="happy")],
       P([0, 26, 1.5], [0, 23, 1.2], [0, 0, 0.6], 55), time="night", envOpts={"towels": [[0, "#3d7bd9"], [-4.6, "#e8433a"], [4.6, "#7bd389"]]}, cut="et", w=1.6)],
    # 32 Ton téléphone vibre : tes parents, une photo floue du ciel.     ref: the phone buzzes on the chest, the blurry photo
    [S("phone2", [], PHONE, envOpts={"dark": True, "buzz": True, "hand": False, "backdrop": "#7b3fe4", "bg": "#5a2fc0"}, w=1.2, sfx=[sfx("engine", 0, -32)]),
     S("phone2", [], PHONE, envOpts={"mode": "photo_sky", "name": "Papa ☀️", "text": "Ici aussi il en tombe ✨", "sleeve": "#ffd23f", "bg": "#1a2148"}, cut="tes", w=1.4, sfx=[DING(0.1)])],
    # 33 Ici aussi, il en tombe.                                          ref: the parents lying under the same sky, far away
    [S("terrasse_top", [A("papa_bruno", "lie", pos=[-2.3, 0.5], emotion="happy", prop="phone"), A("maman_sofia", "lie", pos=[2.3, 0.5], emotion="happy")], P([0, 26, 1.5], [0, 24, 1.2], [0, 0, 0.6], 55),
       time="night", envOpts={"towels": [[-2.3, "#ffd23f"], [2.3, "#e8433a"]]}, fx=["stars"])],
    # 34 Toi : Enfin, on lève les yeux ensemble.                          ref: Lila on her towel, smiling at the phone
    [S("terrasse_top", [A("lila", "lie", pos=[0, 0.5], emotion="happy", prop="phone")], P([0, 17, -1.5], [0, 16, -1.8], [0, 0, -2.6], 50), time="night", envOpts={"towels": [[0, "#3d7bd9"]]})],
    # 35 Et toi, c'est le combien ?                                       ref: closer
    [S("terrasse_top", [A("lila", "lie", pos=[0, 0.5], emotion="joy", prop="phone")], P([0, 14, -2.6], [0, 13, -2.8], [0, 0, -3.6], 50), time="night", envOpts={"towels": [[0, "#3d7bd9"]]},
       pets=[{"kind": "pixel", "pos": [2.8, 3.4], "facing": -0.6}])],
    # 36 Quelqu'un ici est né le même jour ?                              ref: last close-up
    [S("terrasse_top", [A("lila", "lie", pos=[0, 0.5], emotion="happy", prop="phone", symbol="?")], P([0, 11, -3.4], [0, 10, -3.6], [0, 0, -4.4], 46), time="night", envOpts={"towels": [[0, "#3d7bd9"]]},
       fx=["sparkles"], pets=[{"kind": "pixel", "pos": [2.8, 3.4], "facing": -0.6}])],
]

write(HERE, sentences, cast_extra={
    "vieux1": {"name": "Invité", "gender": "m", "appearance": {"gender": "m", "skin": "#eab98f", "shirt": "#9fc9e8", "shirtDesign": "none", "sleeves": "short", "pants": "#4e4e4e", "shoes": "#6d4c41",
                                                         "hair": {"style": "bald", "color": "#d9d9d9"}, "accessory": "glasses", "mustache": True, "scale": 1}},
    "vieux2": {"name": "Invitée", "gender": "f", "appearance": {"gender": "f", "skin": "#f5cfa9", "shirt": "#c7b2ec", "shirtDesign": "dress", "sleeves": "long", "pants": "#6b5a8a", "shoes": "#ffffff",
                                                          "hair": {"style": "bob", "color": "#e0e0e0"}, "accessory": "glasses", "scale": 1}},
})
