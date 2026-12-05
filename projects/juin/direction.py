"""« Pourquoi c'est horrible de naître en juin » — shot-for-shot adaptation of the reference, brand cast:
the heroine is Lila at every age (bebe 0.5, enfant 0.72, ado 0.88, lila 1.0), Papa Bruno, Maman Sofia.
python3 projects/juin/direction.py -> direction.json"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "_bday"))
from dirlib import A, S, P, FR, HEAD, BUST, BODY, WIDE, PHONE, INSERT, POP, DING, WHOOSH, SPARK, sfx, hy, write  # noqa: E402

N = dict(time="night")
MAT = dict(time="night", envOpts={"date": "21 juin"})
CRIB = (-1.5, 1.4)
BABY = lambda emo="sleep", **k: A("bebe", "idle", **{"pos": list(CRIB), "float": 2.0, "emotion": emo, "facing": 0.2, **k})  # noqa: E731
BABY_CU = FR([CRIB[0], hy(0.5, 2.0) - 0.4, CRIB[1]], 3.2, az=90, pitch=4, ratio=0.85, fov=40)
CROWD = lambda area=(-16, 5, 16, 14), n=110: {"kind": "crowd_wall", "area": list(area), "n": n}  # noqa: E731
STREET = dict(time="night", envOpts={"speaker": [8, 1]})
CONCERT = dict(time="night", envOpts={"stageZ": -3})
ON_STAGE = 3.0
CANTEEN = dict(envOpts={"rows": 2, "z0": -1})
BAR = dict(time="night", envOpts={"shots": 6, "counterZ": 0.5})
TOWN = dict(envOpts={"counterZ": 0})
KEBAB = dict(time="night", envOpts={"speakerX": -4.5})
KEB_WIDE = P([0, 19, 36], [0, 18.5, 34], [0, 4.5, 0], 48)
CLASS = dict(envOpts={"pupils": True, "deskZ": -2.2, "board": "21 juin ?"})
PUPILS = lambda emo="happy", act="sit", **k: [A(f"eleve{i}", act, pos=[x, z], facing=3.14, emotion=emo, **k)  # noqa: E731
                                             for i, (x, z) in enumerate([(-7, 7.4), (7, 7.4), (-7, 13.4), (0, 13.4), (7, 13.4)])]
FROM_BOARD = P([0, 8.5, -5.2], [0, 8.2, -4.0], [0, 3.6, 10], 50)
HERO_DESK = P([0, 6.0, 1.6], [0, 5.9, 2.2], [0, 3.6, 7.6], 40)
CARD = lambda title, sub="", **k: S("insert", [], INSERT, envOpts={"kind": "card", "title": title, "sub": sub, **k})  # noqa: E731

sentences = [
    # 0 Pourquoi c'est horrible de naître en juin.                       ref: baby CU with « 21 JUIN »
    [S("maternite", [BABY("sleep")], BABY_CU, **MAT)],
    # 1 Tu nais le 21 juin, le soir de la fête de la musique.            ref: grumpy baby, then the maternity at night, street party below
    [S("maternite", [BABY("angry")], BABY_CU, w=1.0, **MAT),
     S("maternite_ext", [], P([0, 9, 34], [0, 10, 31], [0, 13, -5], 50), cut="le", w=1.6, **N, worldProps=[CROWD((-18, 6, 18, 16), 130)], fx=["sparkles"])],
    # 2 Et sous la fenêtre de la maternité, un mec met du Christophe Maé à fond sur son enceinte.   ref: the lit window, then the guy with his speaker
    [S("maternite_ext", [], P([5, 15, 16], [5, 15.5, 14.5], [5, 16, -5], 46), w=1.3, **N),
     S("maternite_ext", [A("bourre", "dance", pos=[1, 3], emotion="joy")], FR([2.5, 3.6, 3], 9, az=90, pitch=4, ratio=0.9), cut="un", w=1.2, **N,
       worldProps=[{"kind": "speaker", "pos": [4.5, 3], "scale": 1.4}], fx=["shake"], sfx=[sfx("boom", 0, -30)]),
     S("maternite_ext", [A("bourre", "dance", pos=[1, 3], emotion="joy")], FR([4.5, 3.0, 3], 4.6, az=80, pitch=2, ratio=0.85), cut="à", w=0.8, **N,
       worldProps=[{"kind": "speaker", "pos": [4.5, 3], "scale": 1.4}], fx=["shake"])],
    # 3 Ton père ouvre la fenêtre, te prend dans ses bras, et il te dit : Écoute, toute cette musique, c'est pour toi.   ref: dad at the window, baby in his arms
    [S("maternite", [A("papa_bruno", "walk", pos=[4, 2], dir=3.14, speed=0.4), A("maman_sofia", "lie", pos=[-13, -1], emotion="sleep")], P([-1, 8.5, 22], [-1, 8.3, 20.5], [-2, 6, 0], 48), w=1.0, **MAT),
     S("maternite", [A("papa_bruno", "hug", pos=[-6.5, -3], facing=0, emotion="happy"), A("bebe", "idle", pos=[-6.5, -1.4], float=2.4, emotion="neutral")],
       FR([-6.5, 5, -2.5], 6.5, az=90, pitch=4, ratio=0.85), cut="te", w=1.0, **MAT),
     S("maternite", [A("papa_bruno", "hug", pos=[-6.5, -3], facing=0, emotion="joy", bubble="Écoute, toute cette musique, c'est pour toi !", bubbleAt=0.05, bubbleSize=5.0),
                     A("bebe", "idle", pos=[-6.5, -1.4], float=2.4, emotion="shocked")], FR([-6.5, 5.6, -2.5], 4.6, az=90, pitch=2, ratio=0.8), cut="écoute", w=1.6, **MAT, sfx=[POP(0.1)])],
    # 4 Ça le fait rire, alors chaque année, il te met sur ses épaules dans la rue, et il te dit que tous ces gens sont venus pour ton anniversaire.   ref: dad laughing, then the kid on his shoulders in the crowd
    [S("maternite", [A("papa_bruno", "laugh", pos=[-6.5, -3], facing=0), A("bebe", "idle", pos=[-6.5, -1.4], float=2.4, emotion="happy")], FR([-6.5, 5.2, -2.5], 6, az=90, ratio=0.85), w=0.8, **MAT),
     S("rue_musique", [A("papa_bruno", "idle", pos=[0, 2], emotion="happy"), A("enfant", "celebrate", pos=[0, 2.2], float=4.6, emotion="joy")], P([0, 8, 24], [0, 8.4, 22], [0, 6.5, 0], 50),
       cut="alors", w=1.5, **STREET, worldProps=[CROWD((-16, 5.5, 16, 12), 80)]),
     S("rue_musique", [A("papa_bruno", "talk", pos=[0, 2], emotion="happy", bubble="Tous ces gens sont venus pour ton anniversaire !", bubbleAt=0.05, bubbleSize=5.4),
                       A("enfant", "celebrate", pos=[0, 2.2], float=4.6, emotion="joy")], FR([0, 6.5, 2], 8, az=90, pitch=4, ratio=0.85), cut="et", w=1.7, **STREET, fx=["confetti"], sfx=[POP(0.1)])],
    # 5 À quatre ans, tu le crois, et tu vas dire merci aux musiciens, un par un.   ref: the kid in the street, then thanking the accordion player
    [S("rue_musique", [A("enfant", "idle", pos=[0, 2], emotion="joy")], BUST(0, 2, sc=0.72, az=90), w=1.0, **STREET),
     S("rue_musique", [A("enfant", "wave", pos=[-1.5, 2.5], facing=0.8, emotion="happy"), A("accordeon", "idle", pos=[1.8, 1.5], facing=-0.5, prop="accordion", emotion="happy")],
       FR([0.2, 3.6, 2], 8.5, az=90, ratio=0.9), cut="et", w=1.6, **STREET, sfx=[sfx("pop", 0.4, -28)])],
    # 6 Le monsieur au trombone, qui semble bourré, te répond de rien.    ref: the kid and the trombone player, then his sleepy face
    [S("rue_musique", [A("enfant", "wave", pos=[-1.5, 2.5], facing=0.8, emotion="happy"), A("trombone", "idle", pos=[1.8, 1.5], facing=-0.5, prop="trombone", emotion="tired")],
       FR([0.2, 4, 2], 8.5, az=90, ratio=0.9), w=1.2, **STREET),
     S("rue_musique", [A("trombone", "talk", pos=[1.8, 1.5], facing=-0.3, prop="trombone", emotion="sleep", symbol="zzz", bubble="De rien…", bubbleAt=0.1, bubbleSize=2.8)], HEAD(1.8, 1.5, az=95),
       cut="te", w=1.0, **STREET, sfx=[POP(0.15)])],
    # 7 Tu y crois jusqu'au CE1, le jour où la maîtresse demande à la classe ce qu'on fête le 21 juin.   ref: classroom, teacher under « 21 juin ? »
    [S("classe", [A("maitresse", "idle", pos=[-7, -3.6], emotion="neutral")], P([-4, 9, 20], [-4, 8.8, 18.5], [-3, 6, -4], 50), w=1.0, envOpts={"deskZ": -2.2, "board": "21 juin ?"}),
     S("classe", [A("maitresse", "talk", pos=[-7, -3.6], facing=0.3, emotion="happy", bubble="Qu'est-ce qu'on fête le 21 juin ?", bubbleAt=0.05, bubbleSize=4.8)], BUST(-7, -3.6, az=88),
       cut="le", w=1.6, envOpts={"deskZ": -2.2, "board": "21 juin ?"}, sfx=[POP(0.1)])],
    # 8 Pour une fois, tu connais la réponse, tu lèves le doigt, et tu dis : Moi.   ref: the kid proud, hand up, « Moi. »
    [S("classe", [A("enfant", "sit", pos=[0, 7.4], facing=3.14, emotion="smug")] + PUPILS("neutral"), HERO_DESK, w=1.3, **CLASS),
     S("classe", [A("enfant", "hold_up", pos=[0, 7.4], facing=3.14, emotion="joy")] + PUPILS("neutral"), FROM_BOARD, cut="tu", w=1.0, **CLASS),
     S("classe", [A("enfant", "hold_up", pos=[0, 7.4], facing=3.14, emotion="joy", bubble="Moi !", bubbleAt=0.0, bubbleSize=2.6)], HERO_DESK, cut="moi", w=0.7, **CLASS, fx=["punch"], sfx=[POP(0.0)])],
    # 9 Tu expliques à tout le monde que c'est ton anniversaire, et que c'est pour ça que toute la France joue de la musique.   ref: the kid at the board, then the France map
    [S("classe", [A("enfant", "talk", pos=[4, -3.2], emotion="joy", bubble="C'est mon anniversaire !", bubbleAt=0.05, bubbleSize=4.0)], BODY(4, -3.2, sc=0.72, az=90), w=1.4,
       envOpts={"desk": False, "board": "21 juin ?"}, sfx=[POP(0.1)]),
     CARD("TOUTE LA|FRANCE|JOUE POUR|MOI", "♪ ♪ ♪", paper="#d9eefc", ink="#1e3a8a", size=96) | dict(cut="et", w=1.6, sfx=[SPARK(0.2)])],
    # 10 Toute la classe se moque de toi, et la maîtresse te dit que la fête de la musique, ça existe depuis 1982.   ref: the class laughing, then « Depuis 1982 »
    [S("classe", PUPILS("laugh", "sit_talk") + [A("enfant", "sit", pos=[0, 7.4], facing=3.14, emotion="sad")], FROM_BOARD, w=1.3, **CLASS, sfx=[sfx("cheer", 0, -30)]),
     S("classe", [A("maitresse", "point", pos=[-7, -3.6], facing=0.6, emotion="smug")], P([-4, 9, 20], [-4, 8.8, 18.5], [-3, 6, -4], 50), cut="et", w=1.0, envOpts={"deskZ": -2.2, "board": "Depuis 1982"}),
     S("classe", [A("enfant", "sad", pos=[4, -3.2], emotion="sad")], BUST(4, -3.2, sc=0.72, az=90), cut="1982", w=0.8, envOpts={"desk": False, "board": "Depuis 1982"})],
    # 11 Le soir, tu demandes à ton père pourquoi il t'a menti, et il te dit que les musiciens ont juste commencé en avance, pour s'entraîner.   ref: the kid upset, dad grinning
    [S("salon_fete", [A("enfant", "angry", pos=[-2, 1], facing=0.6, emotion="angry"), A("papa_bruno", "idle", pos=[2, 0.5], facing=-0.6, emotion="happy")], FR([0, 4, 1], 9, az=90, ratio=0.9), w=1.3,
       time="night", envOpts={"rug": True, "nightWin": True, "bunting": False}),
     S("salon_fete", [A("papa_bruno", "talk", pos=[2, 0.5], facing=-0.3, emotion="smug", bubble="Ils ont commencé en avance, pour s'entraîner !", bubbleAt=0.05, bubbleSize=5.0)], BUST(2, 0.5, az=95),
       cut="et", w=1.6, time="night", envOpts={"rug": True, "nightWin": True, "bunting": False}, sfx=[POP(0.1)])],
    # 12 Du coup, tu veux une vraie fête d'anniversaire.                   ref: the kid, determined
    [S("salon_fete", [A("enfant", "idle", pos=[-2, 1], emotion="angry", symbol="anger")], BUST(-2, 1, sc=0.72, az=90, push=0.12), time="night", envOpts={"rug": True, "nightWin": True, "bunting": False})],
    # 13 Pour tes huit ans, tu invites douze copains le soir du 21 juin, mais ce soir-là, ils vont tous aux concerts avec leurs parents.   ref: the invitations, then the friends leaving with their parents
    [S("insert", [], INSERT, envOpts={"kind": "flyers", "bg": "#e9dcc4"}, w=1.5, sfx=[POP(0.2), POP(0.5)]),
     S("rue_musique", [A("enfant1", "walk", pos=[-6, 3], dir=0, speed=0.35, emotion="joy"), A("enfant2", "walk", pos=[-3, 2.5], dir=0, speed=0.35, emotion="happy"),
                       A("enfant3", "walk", pos=[0, 3], dir=0, speed=0.35, emotion="joy"), A("cousin", "walk", pos=[-1.5, 0.5], dir=0, speed=0.35), A("cousine", "walk", pos=[-4.5, 0.5], dir=0, speed=0.35)],
       P([0, 7.5, 24], [1, 7.5, 22], [-1, 4.5, 0], 50), cut="mais", w=1.6, **STREET)],
    # 14 Il n'y en a qu'un qui vient, parce que sa mère joue de l'accordéon devant chez toi.   ref: one friend at the party, then his mum with the accordion
    [S("salon_fete", [A("enfant", "idle", pos=[-1.4, 0.5], emotion="sad"), A("enfant1", "idle", pos=[1.4, 0.5], emotion="happy")], FR([0, 3.6, 0.5], 7.5, az=90, ratio=0.9), w=1.2,
       time="night", envOpts={"rug": True, "balloons": True, "nightWin": True}),
     S("rue_musique", [A("accordeon", "dance", pos=[0, 2], prop="accordion", emotion="joy")], BUST(0, 2, az=90), cut="parce", w=1.4, **STREET, sfx=[SPARK(0.2)])],
    # 15 Deux ans plus tard, ta mère décide de fêter ton anniversaire le dimanche d'avant, pour être tranquille.   ref: mum, pleased with her plan
    [S("cuisine", [A("maman_sofia", "idle", pos=[0, -1.5], emotion="happy")], BODY(0, -1.5, az=90), w=1.4, envOpts={"table": False, "calendar": "20"}),
     S("cuisine", [A("maman_sofia", "idle", pos=[0, -1.5], emotion="smug", symbol="idea")], HEAD(0, -1.5, az=90), cut="pour", w=0.8, envOpts={"table": False, "calendar": "20"}, sfx=[DING(0.1)])],
    # 16 Sauf que c'est la fête des pères.                                  ref: « DIMANCHE 20 — FÊTE DES PÈRES »
    [CARD("DIMANCHE|20", "FÊTE DES PÈRES", paper="#ffffff", ink="#e8433a", size=150) | dict(sfx=[DING(0.1)])],
    # 17 Sur le gâteau, c'est écrit Bonne fête papa, et en dessous, en tout petit, et joyeux anniversaire.   ref: the cake, then the tiny text
    [S("salon_fete", [], P([0, 7.5, 13], [0, 7.2, 12], [0, 4.4, 2.5], 36), w=1.4, time="night", envOpts={"table": True, "cake": False, "rug": True, "nightWin": True},
       worldProps=[{"kind": "cake", "pos": [0, 2.5], "y": 3.2, "s": 1.0, "candles": 10, "lit": False, "color": "#f8bbd0", "icing": "#ffffff", "text": "Bonne fête papa|et joyeux anniversaire"}]),
     CARD("Bonne fête|papa", "et joyeux anniversaire", paper="#f8d4e4", ink="#a8234e", size=110, subSize=22) | dict(cut="et", w=1.6)],
    # 18 Il y a dix bougies, ton père t'aide à souffler, et il en éteint huit.   ref: dad + the kid behind the cake, then the cake with 2 candles left
    [S("salon_fete", [A("enfant", "idle", pos=[-3.2, -1.2], emotion="happy"), A("papa_bruno", "idle", pos=[1.8, -2.6], facing=-0.4, emotion="joy")], FR([-0.6, 4.4, -0.5], 10, az=90, pitch=12, ratio=0.9),
       w=1.4, time="night", envOpts={"table": True, "cake": False, "rug": True, "nightWin": True},
       worldProps=[{"kind": "cake", "pos": [0, 2.5], "y": 3.2, "s": 1.1, "candles": 10, "color": "#f8bbd0", "icing": "#ffffff", "text": "Bonne fête papa|et joyeux anniversaire"}]),
     S("salon_fete", [A("enfant", "shocked", pos=[-3.2, -1.2]), A("papa_bruno", "laugh", pos=[1.8, -2.6], facing=-0.4)], P([0, 7.5, 14], [0, 7.2, 12.5], [0, 4.6, 1], 40), cut="et", w=1.4,
       time="night", envOpts={"table": True, "cake": False, "rug": True, "nightWin": True}, fx=["smoke"],
       worldProps=[{"kind": "cake", "pos": [0, 2.5], "y": 3.2, "s": 1.1, "candles": 10, "lit": [2, 7], "color": "#f8bbd0", "icing": "#ffffff", "text": "Bonne fête papa|et joyeux anniversaire"}])],
    # 19 Au collège, tu comptes plus sur ta famille, mais sur tes potes.    ref: the teen with her friends
    [S("rue_musique", [A("ado", "idle", pos=[0, 2], emotion="happy"), A("amie", "wave", pos=[-2.6, 1.5], emotion="joy"), A("pote1", "idle", pos=[2.6, 1.5], emotion="happy")],
       FR([0, 4, 1.8], 10, az=90, ratio=0.9), **STREET)],
    # 20 Le soir de tes quinze ans, tu vas au concert sur la place avec tes potes et le garçon qui te plaît, et tu dis rien, pour voir si quelqu'un y pense.   ref: the concert, the crush, Lila keeping quiet
    [S("scene_concert", [A("chanteur", "dance", pos=[0, -3], float=ON_STAGE, prop="mic", emotion="joy")], P([0, 13, 32], [0, 13, 29], [0, 7, -3], 50), w=1.3, **CONCERT,
       worldProps=[CROWD((-14, 6, 14, 14), 90)]),
     S("scene_concert", [A("ado", "idle", pos=[0, 9], facing=0, emotion="happy"), A("amie", "dance", pos=[-2.6, 9.5], facing=0.2), A("pote1", "dance", pos=[2.6, 9.5], facing=-0.2),
                         A("crush", "idle", pos=[5, 9.2], facing=-0.4, emotion="happy")], FR([1.2, 4, 9.2], 11, az=90, ratio=0.9), cut="avec", w=1.4, **CONCERT),
     S("scene_concert", [A("crush", "idle", pos=[5, 9.2], facing=-0.2, emotion="happy")], BUST(5, 9.2, az=95), cut="et", w=0.9, **CONCERT),
     S("scene_concert", [A("ado", "idle", pos=[0, 9], facing=0, emotion="smug")], BUST(0, 9, sc=0.88, az=90), cut="et", w=1.3, **CONCERT)],
    # 21 À 23 heures trente, personne n'y a pensé, alors tu le dis à ta meilleure amie, et elle crie au chanteur que t'as quinze ans aujourd'hui.   ref: Lila sad, then the friend screaming at the stage
    [S("scene_concert", [A("ado", "sad", pos=[0, 9], facing=0, emotion="sad", symbol="clock")], BUST(0, 9, sc=0.88, az=90), w=1.5, **CONCERT),
     S("scene_concert", [A("ado", "talk", pos=[0, 9], facing=-0.6, emotion="sad"), A("amie", "idle", pos=[-2.4, 9.3], facing=0.6, emotion="shocked")], FR([-1.2, 4, 9.2], 7.5, az=90, ratio=0.9),
       cut="alors", w=1.1, **CONCERT),
     S("scene_concert", [A("amie", "point", pos=[-2.4, 9.3], facing=3.14, emotion="scream", bubble="ELLE A 15 ANS AUJOURD'HUI !", bubbleAt=0.05, bubbleSize=4.8)], FR([-2.4, 4.2, 9.3], 6, az=110, pitch=4, ratio=0.85),
       cut="et", w=1.4, **CONCERT, sfx=[POP(0.1)])],
    # 22 Le chanteur te fait monter sur scène, devant la moitié de ton collège, et il dit au micro : Cette chanson, c'est pour toi.   ref: on stage, the crowd of classmates, the singer
    [S("scene_concert", [A("chanteur", "point", pos=[-3, -3], float=ON_STAGE, facing=0.4, prop="mic", emotion="joy"), A("ado", "walk", pos=[4, -2], float=ON_STAGE, dir=3.14, speed=0.4, emotion="shocked")],
       P([0, 13, 28], [0, 13, 26], [0, 7, -3], 50), w=1.2, **CONCERT, worldProps=[CROWD((-14, 6, 14, 13), 70)]),
     S("scene_concert", [], P([0, 15, -5], [0, 15.2, -4], [0, 3, 16], 55), cut="devant", w=1.2, **CONCERT, worldProps=[CROWD((-16, 7, 16, 22), 140)]),
     S("scene_concert", [A("chanteur", "talk", pos=[-3, -3], float=ON_STAGE, facing=0.2, prop="mic", emotion="love", bubble="Cette chanson, c'est pour toi !", bubbleAt=0.05, bubbleSize=4.4)],
       BUST(-3, -3, fl=ON_STAGE, az=90), cut="et", w=1.4, **CONCERT, sfx=[POP(0.1)])],
    # 23 Il chante du Christophe Maé, il te tend le micro, et tu connais pas les paroles.   ref: singer sings, hands her the mic, she freezes
    [S("scene_concert", [A("chanteur", "dance", pos=[-3, -3], float=ON_STAGE, prop="mic", emotion="joy", symbol="note"), A("ado", "idle", pos=[0.5, -2.5], float=ON_STAGE, emotion="happy")],
       FR([-1.2, 4 + ON_STAGE, -2.8], 8.5, az=90, ratio=0.9), w=1.1, **CONCERT),
     S("scene_concert", [A("chanteur", "give", pos=[-3, -3], float=ON_STAGE, facing=0.8, prop="mic", emotion="happy"), A("ado", "idle", pos=[0.5, -2.5], float=ON_STAGE, facing=-0.6, emotion="shocked")],
       FR([-1.2, 4 + ON_STAGE, -2.8], 7.5, az=95, ratio=0.9), cut="il", w=1.0, **CONCERT),
     S("scene_concert", [A("ado", "hold_up", pos=[0.5, -2.5], float=ON_STAGE, prop="mic", emotion="scared", symbol="sweat")], BUST(0.5, -2.5, sc=0.88, fl=ON_STAGE, az=90), cut="et", w=1.1, **CONCERT)],
    # 24 Tu restes là à faire lalala, pendant que le garçon qui te plaît te filme.   ref: « lalala », then the crush filming with his phone
    [S("scene_concert", [A("ado", "talk", pos=[0.5, -2.5], float=ON_STAGE, prop="mic", emotion="scared", bubble="La la la…", bubbleAt=0.05, bubbleSize=3.2)], BUST(0.5, -2.5, sc=0.88, fl=ON_STAGE, az=90),
       w=1.1, **CONCERT, sfx=[POP(0.1)]),
     S("scene_concert", [A("crush", "phone", pos=[3, 9], facing=3.14, prop="phone", emotion="smug"), A("ado", "talk", pos=[0.5, -2.5], float=ON_STAGE, prop="mic", emotion="scared")],
       P([6.5, 7, 15], [6, 7, 14], [1, 6, -3], 50), cut="pendant", w=1.4, **CONCERT)],
    # 25 Il poste la vidéo avec écrit : La meuf connaît même pas les paroles.   ref: the posted video on the phone
    [S("phone2", [], PHONE, envOpts={"mode": "video", "name": "@theo", "caption": "La meuf connaît même pas les paroles 💀", "sleeve": "#3d7bd9", "bg": "#2b1b4a"}, sfx=[DING(0.1), POP(0.8)])],
    # 26 Le lendemain, à la cantine, quand tu passes, la table du fond se met à chanter lalala.   ref: Lila walks by with her tray, the back table sings
    [S("cantine", [A("ado", "walk", pos=[0, 10], dir=1.57, speed=0.35, emotion="neutral", prop="gateau")], P([0, 7.5, 26], [0, 7.5, 24.5], [0, 4.5, 6], 50), w=1.5, **CANTEEN),
     S("cantine", [A(who, "laugh", pos=[x, -3.6], emotion="laugh", **({"symbol": "note"} if i % 2 == 0 else {})) for i, (who, x) in enumerate([("pote1", -6), ("amie", -2), ("pote2", 2), ("pote3", 6)])],
       FR([0, 4.4, -2.5], 13, az=90, pitch=10, ratio=0.95), cut="la", w=1.5, **CANTEEN, sfx=[sfx("cheer", 0, -32)])],
    # 27 Alors tu te jures de plus jamais dire à personne que c'est ton anniversaire.   ref: close-up, determined
    [S("cantine", [A("ado", "idle", pos=[0, 10], emotion="angry", symbol="anger")], BUST(0, 10, sc=0.88, az=90, push=0.12), **CANTEEN)],
    # 28 Le jour de tes 18 ans, t'as une épreuve du bac, et ta mère te dit que ton cadeau, on verra après les résultats.   ref: exam room « BAC », then mum
    [S("examen", [A("lila", "idle", pos=[0, 0.4], emotion="tired", prop="cahier")], FR([0, 4.5, 1], 10, az=90, pitch=10, ratio=0.9), w=1.3, envOpts={"board": "BAC"}),
     S("cuisine", [A("maman_sofia", "talk", pos=[0, -1.5], emotion="happy", bubble="Ton cadeau ? On verra après les résultats.", bubbleAt=0.05, bubbleSize=4.8)], BUST(0, -1.5, az=90),
       cut="et", w=1.6, envOpts={"table": False}, sfx=[POP(0.1)])],
    # 29 Deux semaines plus tard, t'as ton bac, et elle te dit : Ben voilà, ton cadeau, c'est ton bac !   ref: Lila with her diploma, mum delighted
    [S("cuisine", [A("lila", "celebrate", pos=[0, -1.5], emotion="joy", prop="flyer")], BODY(0, -1.5, az=90), w=1.3, envOpts={"table": False}, fx=["confetti"], sfx=[sfx("cheer", 0, -30)]),
     S("cuisine", [A("maman_sofia", "talk", pos=[0, -1.5], emotion="joy", bubble="Ben voilà, ton cadeau, c'est ton bac !", bubbleAt=0.05, bubbleSize=4.6)], BUST(0, -1.5, az=90), cut="ben", w=1.2,
       envOpts={"table": False}, sfx=[POP(0.1)]),
     S("cuisine", [A("lila", "idle", pos=[0, -1.5], emotion="tired", prop="flyer")], HEAD(0, -1.5, az=90), cut="c'est", w=0.6, envOpts={"table": False})],
    # 30 À 22 ans, t'as un loyer à payer, donc le soir du 21 juin, tu travailles dans un bar.   ref: « LOYER 720 € », then Lila behind the bar
    [CARD("LOYER|720 €", "à payer avant le 5", paper="#ffffff", ink="#e8433a", size=130) | dict(w=1.2, sfx=[sfx("cash", 0.1, -28)]),
     S("bar", [A("lila", "idle", pos=[0, -1.6], emotion="tired")], FR([0, 5.0, -1], 9, az=90, pitch=16, ratio=0.9), cut="donc", w=1.4, **BAR)],
    # 31 À chaque tournée, un client te jure que c'est son anniversaire, pour avoir un shot gratuit.   ref: customers swearing it's their birthday
    [S("bar", [A("lila", "idle", pos=[-2, -1.6], emotion="tired"), A("client", "talk", pos=[2.2, 3], facing=2.6, emotion="happy", bubble="C'est mon anniversaire !", bubbleAt=0.05, bubbleSize=4)],
       FR([0, 4.8, 0.8], 10, az=75, pitch=14, ratio=0.9), w=1.4, **BAR, sfx=[POP(0.1)]),
     S("bar", [A("lila", "idle", pos=[-2, -1.6], emotion="tired"), A("papi", "talk", pos=[2.2, 3], facing=2.6, emotion="joy", bubble="C'est mon anniv' !", bubbleAt=0.05, bubbleSize=3.6)],
       FR([0, 4.8, 0.8], 10, az=105, pitch=14, ratio=0.9), cut="pour", w=1.0, **BAR, sfx=[POP(0.1)])],
    # 32 À minuit, toi aussi, tu veux ton shot, alors tu dis à ton patron que c'est vraiment ton anniversaire, et il te répond : Toi aussi ?   ref: clock, Lila to the boss, the boss unimpressed
    [S("bar", [A("lila", "idle", pos=[-2, -1.6], emotion="happy", prop="shot", symbol="clock")], BUST(-2, -1.6, az=90, pitch=14), w=1.1, **BAR),
     S("bar", [A("lila", "talk", pos=[-2, -1.6], facing=0.7, emotion="happy", prop="shot"), A("patron", "idle", pos=[2, -1.8], facing=-0.7, emotion="neutral")], FR([0, 5.0, -1.4], 8.5, az=90, pitch=14, ratio=0.9),
       cut="alors", w=1.6, **BAR),
     S("bar", [A("patron", "talk", pos=[2, -1.8], facing=-0.2, emotion="smug", bubble="Toi aussi ?", bubbleAt=0.05, bubbleSize=3.2)], HEAD(2, -1.8, az=90, pitch=14), cut="et", w=0.9, **BAR, sfx=[POP(0.1)])],
    # 33 Tu lui montres ta carte d'identité, et il te dit qu'elle est bien faite.   ref: Lila shows her ID, the boss mocks it
    [S("bar", [A("lila", "hold_up", pos=[-2, -1.6], facing=0.5, emotion="angry", prop="idcard")], BUST(-2, -1.6, az=88, pitch=14), w=1.0, **BAR),
     S("bar", [A("patron", "laugh", pos=[2, -1.8], facing=-0.2, bubble="Elle est bien faite !", bubbleAt=0.05, bubbleSize=3.8)], BUST(2, -1.8, az=92, pitch=14), cut="et", w=1.1, **BAR, sfx=[POP(0.1)])],
    # 34 L'année de tes 26 ans, le 21 juin tombe un dimanche : ton anniversaire, la fête de la musique et la fête des pères, le même jour.   ref: the calendar day with the three events
    [CARD("DIMANCHE|21 JUIN", "", paper="#ffffff", ink="#e8433a", size=120) | dict(w=1.2, sfx=[DING(0.1)]),
     CARD("ANNIVERSAIRE|+ MUSIQUE|+ FÊTE|DES PÈRES", "le même jour", paper="#ffe2a8", ink="#7b3fe4", size=90) | dict(cut="ton", w=1.6, sfx=[POP(0.1), POP(0.5), POP(0.9)])],
    # 35 Ta mère t'appelle : elle a réservé un restaurant pour ton père, et elle te demande si ça te dérange de fêter ton anniversaire un autre jour.   ref: the call, Lila on the phone
    [S("phone2", [], PHONE, envOpts={"mode": "call", "name": "Maman ❤️", "sleeve": "#ff8a2a", "bg": "#ffe2c8"}, w=1.0, sfx=[sfx("ding", 0, -28)]),
     S("cuisine", [A("lila", "phone", pos=[0, -1.5], emotion="neutral", prop="phone")], BUST(0, -1.5, az=90), cut="elle", w=1.4, envOpts={"table": False}),
     S("cuisine", [A("lila", "phone", pos=[0, -1.5], emotion="sad", prop="phone")], HEAD(0, -1.5, az=90), cut="et", w=1.4, envOpts={"table": False})],
    # 36 Tu lui dis que non.                                                 ref: « non… »
    [S("cuisine", [A("lila", "phone", pos=[0, -1.5], emotion="sad", prop="phone", bubble="Non, non…", bubbleAt=0.0, bubbleSize=3.0)], HEAD(0, -1.5, az=95), envOpts={"table": False}, sfx=[POP(0.0)])],
    # 37 Alors, puisque personne te fête, tu vas à la mairie t'inscrire à la fête de la musique, comme si t'étais un groupe.   ref: Lila, determined, then the town-hall desk
    [S("cuisine", [A("lila", "idle", pos=[0, -1.5], emotion="angry", symbol="idea")], BUST(0, -1.5, az=90, push=0.12), w=1.2, envOpts={"table": False}, sfx=[DING(0.1)]),
     S("mairie", [A("lila", "idle", pos=[-3, 3.4], facing=2.6, emotion="smug"), A("dame", "idle", pos=[0, -2], emotion="neutral")], P([3, 8, 22], [3, 7.8, 20.5], [-0.5, 4.6, 0], 50), cut="tu", w=1.8, **TOWN)],
    # 38 À nom du groupe, tu écris Joyeux anniversaire.                       ref: the form « Joyeux anniversaire »
    [S("mairie", [], P([0, 9, 2.2], [0, 8.2, 1.9], [0, 3.2, 0.2], 40), envOpts={"counterZ": 0, "formText": "Joyeux anniversaire"}, sfx=[sfx("shutter", 0.2, -30)])],
    # 39 La dame te demande combien de chansons t'as prévues, et tu lui dis : une seule.   ref: the clerk, then Lila « une seule »
    [S("mairie", [A("dame", "talk", pos=[0, -2], emotion="neutral", bubble="Combien de chansons ?", bubbleAt=0.05, bubbleSize=3.8)], BUST(0, -2, az=90), w=1.6, **TOWN, sfx=[POP(0.1)]),
     S("mairie", [A("lila", "talk", pos=[-3, 3.4], facing=2.6, emotion="smug", bubble="Une seule.", bubbleAt=0.0, bubbleSize=3.0)], BUST(-3, 3.4, az=60), cut="une", w=0.9, **TOWN, sfx=[POP(0.0)])],
    # 40 Elle te demande combien de temps ça dure, et tu lui dis trois heures.   ref: the clerk, then Lila « trois heures »
    [S("mairie", [A("dame", "talk", pos=[0, -2], emotion="neutral", bubble="Ça dure combien de temps ?", bubbleAt=0.05, bubbleSize=4.2)], BUST(0, -2, az=90), w=1.4, **TOWN, sfx=[POP(0.1)]),
     S("mairie", [A("lila", "talk", pos=[-3, 3.4], facing=2.6, emotion="smug", bubble="Trois heures.", bubbleAt=0.0, bubbleSize=3.2), A("dame", "shocked", pos=[0, -2])],
       P([3, 8, 18], [3, 7.8, 17], [-1, 4.6, 0], 48), cut="trois", w=1.0, **TOWN, sfx=[POP(0.0)])],
    # 41 Elle te donne la dernière place qui reste : devant le kebab.        ref: the clerk hands the spot, then the kebab front
    [S("mairie", [A("dame", "give", pos=[0, -2], emotion="smug", prop="flyer")], BUST(0, -2, az=90), w=1.4, **TOWN),
     S("kebab", [], P([0, 9, 28], [0, 9.5, 25], [0, 8, -4], 50), cut="devant", w=1.0, **KEBAB)],
    # 42 Le soir du 21, après le restaurant, tu branches une enceinte devant le kebab, tu chantes Joyeux anniversaire au micro, et quand c'est fini, tu recommences.   ref: setting up, singing, again
    [S("kebab", [A("lila", "kneel", pos=[-2.4, 1], facing=-0.6, emotion="happy")], FR([-3.4, 3, 1], 8, az=90, pitch=6, ratio=0.9), w=1.6, **KEBAB),
     S("kebab", [A("lila", "talk", pos=[0, 1.5], emotion="joy", prop="mic", symbol="note")], BODY(0, 1.5, az=90), cut="tu", w=1.4, **KEBAB, sfx=[SPARK(0.2)]),
     S("kebab", [A("lila", "talk", pos=[0, 1.5], emotion="smug", prop="mic", symbol="note")], BUST(0, 1.5, az=90), cut="et", w=1.2, **KEBAB)],
    # 43 Au bout de dix minutes, un mec bourré te demande de mettre du Christophe Maé, et tu lui dis non.   ref: the drunk guy asks, Lila « non »
    [S("kebab", [A("bourre", "talk", pos=[3, 3], facing=-0.8, emotion="joy", bubble="Mets du Christophe Maé !", bubbleAt=0.1, bubbleSize=4.2), A("lila", "idle", pos=[0, 1.5], facing=0.5, prop="mic")],
       FR([1.5, 4.2, 2.2], 8.5, az=90, ratio=0.9), w=2.0, **KEBAB, sfx=[POP(0.15)]),
     S("kebab", [A("lila", "talk", pos=[0, 1.5], facing=0.4, emotion="smug", prop="mic", bubble="Non.", bubbleAt=0.0, bubbleSize=2.4)], HEAD(0, 1.5, az=90), cut="et", w=0.8, **KEBAB, sfx=[POP(0.0)])],
    # 44 Une heure après, il revient avec ses potes, et ils chantent avec toi, parce que Joyeux anniversaire, au moins, tout le monde connaît les paroles.   ref: the guy + friends singing along, then a growing crowd
    [S("kebab", [A("lila", "talk", pos=[0, 1.5], prop="mic", emotion="happy"), A("bourre", "dance", pos=[-3, 2.5], emotion="joy"), A("pote2", "dance", pos=[3, 2.5], emotion="joy"),
                 A("pote3", "dance", pos=[5.5, 3], emotion="joy")], FR([1, 4, 2.2], 12, az=90, ratio=0.95), w=1.6, **KEBAB, sfx=[sfx("cheer", 0, -30)]),
     S("kebab", [A("lila", "talk", pos=[0, 1.5], prop="mic", emotion="joy", symbol="note")], KEB_WIDE, cut="parce", w=1.6, **KEBAB, worldProps=[CROWD((-14, 6, 14, 13), 60)])],
    # 45 À minuit, il y a cent cinquante personnes.                         ref: the huge crowd in front of the kebab
    [S("kebab", [A("lila", "celebrate", pos=[0, 1.5], prop="mic", emotion="joy")], P([0, 21, 38], [0, 20, 35], [0, 4, 0], 50), **KEBAB, worldProps=[CROWD((-18, 6, 18, 16), 150)], fx=["confetti"],
       sfx=[sfx("cheer", 0, -26)])],
    # 46 Au moment du prénom, personne sait comment tu t'appelles, alors le mec crie : La meuf, et tout le monde chante : Joyeux anniversaire, la meuf.   ref: Lila waiting, the guy shouts, everybody sings
    [S("kebab", [A("lila", "idle", pos=[0, 1.5], prop="mic", emotion="think", symbol="?")], BUST(0, 1.5, az=90), w=1.5, **KEBAB),
     S("kebab", [A("bourre", "point", pos=[3, 4], facing=-0.5, emotion="scream", bubble="LA MEUF !", bubbleAt=0.05, bubbleSize=3.2)], BUST(3, 4, az=95), cut="alors", w=1.1, **KEBAB, fx=["punch"], sfx=[POP(0.05)]),
     S("kebab", [A("lila", "celebrate", pos=[0, 1.5], prop="mic", emotion="joy")], KEB_WIDE, cut="et", w=1.8, **KEBAB, worldProps=[CROWD((-18, 6, 18, 16), 150)], fx=["confetti"],
       sfx=[sfx("cheer", 0, -26)])],
    # 47 Ton père arrive, il te regarde, et il te crie à l'oreille : Tu vois, je te l'avais dit, que c'était pour toi !   ref: dad pushes through, shouts in her ear
    [S("kebab", [A("papa_bruno", "walk", pos=[5, 3.5], dir=-2.6, speed=0.35, emotion="joy"), A("lila", "idle", pos=[0, 1.5], prop="mic", emotion="happy")], FR([1.5, 4, 2], 10, az=90, ratio=0.9),
       w=1.2, **KEBAB),
     S("kebab", [A("papa_bruno", "talk", pos=[1.8, 2.3], facing=-1.2, emotion="joy", bubble="Tu vois ? Je te l'avais dit, c'était pour toi !", bubbleAt=0.05, bubbleSize=5.0),
                 A("lila", "idle", pos=[0, 1.5], facing=0.4, prop="mic", emotion="happy")], FR([0.9, 4.6, 2], 7, az=90, ratio=0.9), cut="tu", w=1.8, **KEBAB, sfx=[POP(0.1)])],
    # 48 Papa, ils chantent la meuf.                                         ref: Lila deadpan
    [S("kebab", [A("lila", "talk", pos=[0, 1.5], facing=0.3, prop="mic", emotion="tired", bubble="Papa… ils chantent « la meuf ».", bubbleAt=0.0, bubbleSize=4.4)], HEAD(0, 1.5, az=90), **KEBAB, sfx=[POP(0.0)])],
    # 49 Et toi, t'es de quel mois ?                                          ref: Lila and the crowd, final wide
    [S("kebab", [A("lila", "wave", pos=[0, 1.5], prop="mic", emotion="joy"), A("papa_bruno", "celebrate", pos=[2.6, 2.3], emotion="joy")], P([0, 16, 34], [0, 15, 31], [0.5, 4.5, 0], 48), **KEBAB,
       worldProps=[CROWD((-18, 7, 18, 16), 150)], fx=["confetti"], pets=[{"kind": "pixel", "pos": [-3, 3], "facing": 0.5}])],
]

ELEVE = lambda shirt, skin, hair, style, g="m", sc=0.72: {"name": "Élève", "gender": g, "appearance": {  # noqa: E731
    "gender": g, "skin": skin, "shirt": shirt, "shirtDesign": "none", "sleeves": "short", "pants": "#3a4a6a", "shoes": "#ffffff",
    "hair": {"style": style, "color": hair}, "scale": sc}}
write(HERE, sentences, cast_extra={
    "eleve0": ELEVE("#e8433a", "#f2c9a0", "#3b2a1a", "short"),
    "eleve1": ELEVE("#3fbf5f", "#8d5a3b", "#1a1a1a", "buns", "f"),
    "eleve2": ELEVE("#3d7bd9", "#f5cfa9", "#e0b04a", "ponytail", "f"),
    "eleve3": ELEVE("#f0a03c", "#c68d62", "#2a1a10", "curly"),
    "eleve4": ELEVE("#9b7fd6", "#f2c9a0", "#7a3b1a", "spiky"),
    "accordeon": {"name": "Accordéoniste", "gender": "f", "appearance": {"gender": "f", "skin": "#f2c9a0", "shirt": "#2e9e4f", "shirtDesign": "none", "sleeves": "long", "pants": "#3a3a4a",
                                                                         "shoes": "#6d4c41", "hair": {"style": "bun", "color": "#7a4b2a"}, "scale": 1}},
})
