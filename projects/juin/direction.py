"""« Pourquoi c'est horrible de naître en juin ? » — adapted shot for shot from the reference (flat 2D engine).
python3 projects/juin/direction.py -> direction.json + style.json"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "director"))
from flat_kit import *  # noqa

OR = "#ff6a2a"
C = cast(
    bebe=baby("#f08a2c"),
    papa=dict(LOOKS["papa"], print=None, sleeves="short", buttons=True),
    maman=dict(LOOKS["maman"], shirt="#2f8f5b", buttons=True, hair={"style": "bob", "color": "#6b4226"}, hat="bun"),
    toi4=dict(LOOKS["fille"], shirt=OR),
    toi7=dict(LOOKS["fille"], shirt=OR, buttons=True, collarColor="#ffffff"),
    toi15=dict(LOOKS["ado_f"], shirt=OR, hair={"style": "long", "color": "#6b4226"}),
    toi=dict(LOOKS["ado_f"], shirt=OR, buttons=True, height=1.0, hair={"style": "long", "color": "#6b4226"}),
    mec=dict(LOOKS["ado_g"], shirt="#ffd23f", hat="cap", hatColor="#2f3f7a", sleeves="short", height=1.0),
    trombone=dict(LOOKS["papy"], shirt="#a9c6e2", sleeves="short"),
    rayures=dict(LOOKS["papy"], hat=None, print="stripes", shirt="#3a5fa8", glasses=False),
    accordeon=dict(LOOKS["prof"], shirt="#2f8f5b", height=1.0),
    maitresse=dict(LOOKS["prof"], shirt="#8b5a2b"),
    chanteur=dict(LOOKS["ado_g"], shirt="#ffffff", sleeves="short", hat="beanie", hatColor="#d8b98a", height=1.0, pants="#d8c49a"),
    amie=dict(LOOKS["ado_f"], skin="#7a4a2c", shirt="#2f8f5b", hair={"style": "braid", "color": "#1f140c"}),
    crush=dict(LOOKS["ado_g"], skin="#7a4a2c", shirt="#3a6fb0", hat="beanie", hatColor="#2b2b33", hair={"style": "short", "color": "#1f140c"}),
    patron=dict(LOOKS["papy"], hat=None, glasses=False, shirt="#5f6b80"),
    client=dict(LOOKS["papy"], hat=None, glasses=True, print="stripes", shirt="#4f6b9a"),
    dame=dict(LOOKS["mamie"], shirt="#5f7290", buttons=True, hair={"style": "bob", "color": "#c0582a"}, glasses=True),
    p1="pote1", p2="pote2", p3="pote3", p4="garcon", p5=dict(LOOKS["garcon"], shirt="#ffd23f", hair={"style": "short", "color": "#e0b35a"}),
    c1=dict(LOOKS["ado_g"], shirt="#6c8fb8", glasses=True), c2=dict(LOOKS["ado_f"], shirt="#a0426a", hair={"style": "ponytail", "color": "#e0b35a"}),
    c3=dict(LOOKS["ado_g"], shirt="#7a8a3a", hair={"style": "curly", "color": "#a0522d"}),
)
NIGHT = dict(time="night")
NOTES = ["notes"]
CROWD = lambda y=1900, **k: P("crowd", 540, y, z=20, **dict({"rows": 2, "hands": True}, **k))


def fete(actors, props=(), c=None, crowd=True, **k):
    return S("concert", actors, [CROWD()] if crowd else [] + list(props), c or WIDE, fx=k.pop("fx", NOTES), **dict(NIGHT, **k)) if not props else \
        S("concert", actors, ([CROWD()] if crowd else []) + list(props), c or WIDE, fx=k.pop("fx", NOTES), **dict(NIGHT, **k))


def classe(actors, board="21 juin ?", c=None, kids=False, **k):
    ks = [A("p1", 220, 1820, z=12), A("p3", 400, 1820, z=12), A("p2", 580, 1820, z=12), A("p4", 760, 1820, z=12), A("p5", 940, 1820, z=12)] if kids else []
    return S("classroom", list(actors) + ks, [], c or WIDE, envOpts={"board": board}, **k)


def scene(actors, props=(), c=None):
    return S("concert", actors, [P("stage", 540, 1420, w=1300, z=3), CROWD(1900, rows=3)] + list(props), c or WIDE, fx=NOTES, **NIGHT)


def bar(actors, props=(), c=None):
    return S("bar", actors, [P("shot", 140, 1340, z=14), P("shot", 980, 1340, z=14)] + list(props), c or WIDE)


def kebab(actors, props=(), c=None, crowd=0, fx=None):
    pr = [P("speaker", 160, 1560, scale=0.55, z=8)] + list(props)
    if crowd:
        pr.append(CROWD(1950, rows=crowd, jump=True))
    return S("kebab", actors, pr, c or WIDE, fx=fx or [], **NIGHT)


def mairie(actors, props=(), c=None):
    return S("counter_front", actors, list(props), c or WIDE)


FORM = lambda v="", typing=False, **k: P("form", 540, 960, z=15, value=v, typing=typing, **k)
cal = lambda day, bottom, top="DIMANCHE": S("diner", [], [P("daycard", 540, 900, day=day, bottom=bottom, top=top)])

D = {"engine": "flat", "max_shot": 0, "cast": C, "sentences": [
    # 1
    [baby_hook("21", "JUIN", emotion="sleep"),
     dict(baby_room("21", "JUIN", others=[A("maman", 160, emotion="calm"), A("papa", 780, emotion="sleep")], camera=WIDE, time="night", envOpts={"night": True}), cut="naître")],
    # 2 Tu nais le 21 juin, le soir de la fête de la musique.
    [baby_hook("21", "JUIN", emotion="unimpressed"),
     dict(S("maternity_out", [], [CROWD(1950, rows=3, hands=True, jump=True)], WIDE, fx=NOTES), cut="le"),
     dict(S("maternity_out", [], [CROWD(1950, rows=3, hands=True, jump=True)], cam((1.2, 1.25), (540, 1100)), fx=NOTES), cut="musique")],
    # 3 Et sous la fenêtre de la maternité, un mec met du Christophe Maé à fond sur son enceinte.
    [S("maternity_out", [A("mec", 760, 2100, emotion="joy", pose="cheer", scale=0.8)], [P("speaker", 240, 2000, scale=0.5, z=12)], cam((1.3, 1.35), (540, 1150)), fx=NOTES),
     dict(fete([A("mec", 640, emotion="joy", action="cheer")], [P("speaker", 260, 1500, scale=0.7, z=8)], crowd=False), cut="un"),
     dict(fete([], [P("speaker", 540, 1500, scale=1.4, z=8)], crowd=False, c=cam((1.0, 1.0), shake=4)), cut="Maé")],
    # 4 Ton père ouvre la fenêtre, te prend dans ses bras et il te dit : « Écoute, toute cette musique, c'est pour toi. »
    [S("maternity", [A("maman", 200, emotion="calm"), A("papa", 620, emotion="happy", pose="point")], [], WIDE, envOpts={"night": True, "winX": 600, "door": False}, fx=["notes"], time="night"),
     dict(S("maternity", [A("papa", 540, emotion="calm", pose="hold"), A("bebe", 540, 1020, scale=0.32, emotion="unimpressed", z=12, hands=False)], [], MED(540, 1050, 1.3), envOpts={"night": True, "winX": 600, "door": False}, time="night"), cut="te"),
     dict(S("maternity", [A("papa", 540, emotion="happy", talk=True, pose="hold"), A("bebe", 540, 1020, scale=0.32, emotion="annoyed", z=12, hands=False)], [], CU(540, 800, 1.7), envOpts={"night": True, "winX": 600, "door": False}, time="night", fx=NOTES), cut="écoute")],
    # 5 Ça le fait rire.
    [S("maternity", [A("papa", 540, emotion="laugh", action="shake", pose="hold"), A("bebe", 540, 1020, scale=0.32, emotion="unimpressed", z=12, hands=False)], [], MED(540, 1050, 1.3), envOpts={"night": True, "winX": 600, "door": False}, time="night")],
    # 6 Alors chaque année, il te met sur ses épaules dans la rue, et il te dit que tous ces gens sont venus pour ton anniversaire.
    [fete([A("papa", 540, emotion="happy"), A("toi4", 540, 1010, emotion="joy", z=11, legs=False, action="cheer")], c=WIDE),
     dict(fete([A("papa", 540, emotion="happy", talk=True), A("toi4", 540, 1010, emotion="surprised", z=11, legs=False)], c=MED(540, 900, 1.4)), cut="et"),
     dict(fete([A("papa", 540, emotion="joy", pose="cheer"), A("toi4", 540, 1010, emotion="joy", z=11, legs=False, action="cheer")], [CROWD(1950, rows=4, hands=True, jump=True)], fx=["notes", "confetti"]), cut="sont")],
    # 7 À 4 ans, tu le crois, et tu vas dire merci aux musiciens un par un.
    [fete([A("toi4", 540, emotion="happy")], crowd=False, c=KID_CU(540, 2.1)),
     dict(fete([A("toi4", 260, emotion="happy", pose="wave"), A("rayures", 700, emotion="happy", pose="mic", handItem="microphone")], crowd=False), cut="et"),
     dict(fete([A("toi4", 260, emotion="happy", pose="point"), A("accordeon", 700, emotion="calm", pose="hold", hold="accordion")], crowd=False), cut="un")],
    # 8 Le monsieur au trombone, qui semble bourré, te répond : « De rien. »
    [fete([A("toi4", 240, emotion="neutral"), A("trombone", 720, emotion="sleep", pose="mic", handItem={"kind": "trombone", "rot": -10, "scale": 0.8})], crowd=False),
     dict(fete([A("trombone", 540, emotion="sleep", talk=True, tilt=6)], crowd=False, c=CU(540, 740, 2.0)), cut="te")],
    # 9 Tu y crois jusqu'au CE1.
    [classe([A("toi7", 540, 1500, emotion="happy")], board="CE1", c=WIDE) | {"props": [P("desk", 540, 1600, z=12)]}],
    # 10 Le jour où la maîtresse demande à la classe ce qu'on fête le 21 juin.
    [classe([A("maitresse", 540, emotion="neutral")]),
     dict(classe([A("maitresse", 540, emotion="neutral", pose="pointl", talk=True)]), cut="ce")],
    # 11 Pour une fois, tu connais la réponse.
    [classe([A("toi7", 540, emotion="happy")], board="", c=KID_CU(540, 2.2))],
    # 12 Tu lèves le doigt et tu dis : « Moi ! »
    [classe([A("toi7", 540, 1500, emotion="happy", pose="wave")], board="21 juin ?") | {"props": [P("desk", 540, 1600, z=12)]},
     dict(classe([A("toi7", 540, emotion="joy", talk=True)], board="", c=KID_CU(540, 2.2), flash=True), cut="moi")],
    # 13 Tu expliques à tout le monde que c'est ton anniversaire, et que c'est pour ça que toute la France joue de la musique.
    [classe([A("toi7", 540, 1080, emotion="happy", action="gesture", talk=True, scale=0.9)], board="21 juin", kids=True),
     dict(classe([A("toi7", 540, 1080, emotion="joy", pose="cheer", talk=True, scale=0.9)], board="21 juin", kids=True), cut="et"),
     dict(S("classroom", [], [P("map", 540, 900, scale=1.2)], envOpts={"board": ""}), cut="joue")],
    # 14 Toute la classe se moque de toi, et la maîtresse te dit que la fête de la musique, ça existe depuis 1982.
    [classe([A("toi7", 540, 1080, emotion="sad", scale=0.9)] + [A(k, x, 1820, emotion="laugh", action="shake", z=12) for k, x in (("p1", 220), ("p3", 400), ("p2", 580), ("p4", 760), ("p5", 940))], board="21 juin"),
     dict(classe([A("maitresse", 620, emotion="unimpressed", pose="pointl", talk=True)], board="Depuis 1982"), cut="et"),
     dict(classe([A("toi7", 540, emotion="tearful")], board="", c=KID_CU(540, 2.2)), cut="1982")],
    # 15 Le soir, tu demandes à ton père pourquoi il t'a menti, et il te dit que les musiciens ont juste commencé en avance, pour s'entraîner.
    [S("diner", [A("toi7", 300, emotion="angry", pose="hips"), A("papa", 680, emotion="neutral")], [P("desk", 540, 1700, w=900, z=12)], time="night"),
     dict(S("diner", [A("papa", 540, emotion="happy", talk=True)], [], CU(540, 760, 1.9)), cut="et"),
     dict(S("diner", [A("papa", 540, emotion="smirk", talk=True, action="gesture")], [], CU(540, 760, 2.1)), cut="en")],
    # 16 Du coup, tu veux une vraie fête d'anniversaire.
    [S("livingroom", [A("toi7", 540, emotion="determined", pose="hips")], [], KID_CU(540, 2.1))],
    # 17 Pour tes 8 ans, tu invites 12 copains le soir du 21 juin.
    [S("livingroom", [], [P("table", 540, 1800, w=1200, h=500, stripes="#f7e0b0", z=3)]),
     dict(S("livingroom", [], [P("table", 540, 1800, w=1200, h=500, stripes="#f7e0b0", z=3)] + [P("invite", 220 + (i % 4) * 215, 700 + (i // 4) * 170, z=5) for i in range(12)]), cut="12")],
    # 18 Mais ce soir-là, ils vont tous au concert avec leurs parents.
    [fete([A("p3", 140, emotion="joy", z=5), A("c2", 330, emotion="happy", z=4), A("p1", 520, emotion="joy", z=5), A("c1", 720, emotion="happy", z=4), A("p5", 900, emotion="joy", z=5)], crowd=False),
     dict(fete([A("p3", 140, emotion="joy", action="cheer", z=5), A("c2", 330, emotion="happy", z=4), A("p1", 520, emotion="joy", action="cheer", z=5), A("c1", 720, emotion="happy", z=4), A("p5", 900, emotion="joy", action="cheer", z=5)], crowd=False), cut="avec")],
    # 19 Il n'y en a qu'un qui vient, parce que sa mère joue de l'accordéon devant chez toi.
    [S("livingroom", [A("toi7", 360, emotion="unimpressed", hat="party"), A("p4", 680, emotion="neutral")], [], time="night") | {"actors": [A("toi7", 360, emotion="unimpressed"), A("p4", 680, emotion="neutral")]},
     dict(fete([A("accordeon", 540, emotion="calm", pose="hold", hold="accordion")], crowd=False), cut="parce")],
    # 20 2 ans plus tard, ta mère décide de fêter ton anniversaire le dimanche d'avant, pour être tranquille.
    [S("diner", [A("maman", 540, emotion="neutral")], [P("desk", 540, 1700, w=900, z=12)]),
     dict(S("diner", [A("maman", 540, emotion="happy", talk=True, action="gesture")], [P("desk", 540, 1700, w=900, z=12)]), cut="décide"),
     dict(S("diner", [A("maman", 540, emotion="calm")], [], CU(540, 760, 2.0)), cut="pour")],
    # 21 Sauf que ce dimanche-là, c'est la fête des pères.
    [cal("20", "FÊTE DES PÈRES"), dict(S("diner", [], [P("daycard", 540, 900, day="20", bottom="FÊTE DES PÈRES")], cam((1.25, 1.3), (540, 900))), cut="c'est")],
    # 22 Sur le gâteau, c'est écrit « Bonne fête papa », et en dessous, en tout petit, « et joyeux anniversaire ».
    [S("kitchen", [], [P("table", 540, 1800, w=1200, h=500, stripes="#f7e0b0", z=3), P("cake", 540, 1300, scale=1.8, z=4, tiers=2, color="#f6b8c8", icing="#fde3ea", candles=5, label="Bonne fête papa")]),
     dict(S("plain", [], [P("sign", 540, 900, w=900, h=420, text="Bonne fête papa", color="#f9d3dc", textColor="#b5304a", border="#f9d3dc", size=110), P("sign", 540, 1150, w=600, h=80, text="et joyeux anniversaire", color="#f9d3dc", textColor="#b5304a", border="#f9d3dc", size=40)], envOpts={"color": "#f9d3dc"}), cut="et")],
    # 23 Il y a 10 bougies, ton père t'aide à souffler, et il en éteint 8.
    [S("kitchen", [A("toi7", 330, 1500, emotion="happy", z=4), A("papa", 700, 1500, emotion="neutral", z=4)], [P("table", 540, 1800, w=1200, h=500, stripes="#f7e0b0", z=8), P("cake", 520, 1300, scale=0.9, z=9, tiers=2, color="#f6b8c8", icing="#fde3ea", candles=10)]),
     dict(S("kitchen", [A("toi7", 330, 1500, emotion="unimpressed", z=4), A("papa", 700, 1500, emotion="proud", z=4)], [P("table", 540, 1800, w=1200, h=500, stripes="#f7e0b0", z=8), P("cake", 520, 1300, scale=0.9, z=9, tiers=2, color="#f6b8c8", icing="#fde3ea", candles=10, out=True)]), cut="et")],
    # 24 Au collège, tu comptes plus sur ta famille, mais sur tes potes.
    [S("bokeh", [], [], cam((1.0, 1.0), shake=10)),
     dict(S("classroom", [A("amie", 260, emotion="happy"), A("toi15", 540, emotion="happy"), A("c2", 820, emotion="happy")], [], envOpts={"board": ""}), cut="ta"),
     dict(S("classroom", [A("amie", 260, emotion="joy", pose="hug"), A("toi15", 540, emotion="joy", pose="hug"), A("c2", 820, emotion="joy")], [], envOpts={"board": ""}), cut="mais")],
    # 25 Le soir de tes 15 ans, ...
    [scene([A("chanteur", 540, 1160, emotion="happy", pose="mic", handItem="microphone", scale=0.8)]),
     dict(fete([A("c1", 170, emotion="happy", z=4), A("amie", 400, emotion="happy", z=5), A("toi15", 620, emotion="happy", z=6), A("crush", 860, emotion="happy", z=5)], crowd=True), cut="avec"),
     dict(fete([A("crush", 540, emotion="happy")], crowd=False, c=CU(540, 780, 1.9)), cut="qui"),
     dict(fete([A("toi15", 540, emotion="happy")], crowd=False, c=CU(540, 780, 1.9)), cut="tu"),
     dict(fete([A("toi15", 540, emotion="calm")], crowd=False, c=CU(540, 780, 2.0)), cut="pour")],
    # 26 23 h 30, personne n'y a pensé.
    [fete([], [P("phone", 540, 950, scale=1.3, time="23:30", date="21 juin", lines=["", "", "0 message"], z=12)], crowd=False)],
    # 27 Alors tu le dis à ta meilleure amie, et elle crie au chanteur que t'as 15 ans aujourd'hui.
    [fete([A("toi15", 350, emotion="sad", talk=True), A("amie", 720, emotion="neutral")], crowd=False),
     dict(fete([A("toi15", 350, emotion="worried"), A("amie", 720, emotion="shock")], crowd=False), cut="et"),
     dict(fete([A("amie", 540, emotion="joy", pose="cheer", talk=True)], crowd=False, c=MED(540, 950, 1.4)), cut="15")],
    # 28 Le chanteur te fait monter sur scène ... « Cette chanson, c'est pour toi. »
    [scene([A("toi15", 380, 1160, emotion="worried", scale=0.85), A("chanteur", 700, 1160, emotion="happy", pose="pointl", scale=0.85)]),
     dict(S("concert", [A(k, x, y, emotion="laugh", z=z) for k, x, y, z in (("c2", 160, 1300, 3), ("c1", 400, 1300, 3), ("c3", 640, 1300, 3), ("p5", 880, 1300, 3), ("p1", 260, 1550, 5), ("p2", 520, 1550, 5), ("p3", 780, 1550, 5))], [], WIDE, **NIGHT), cut="devant"),
     dict(scene([A("chanteur", 540, 1420, emotion="happy", pose="mic", handItem="microphone", talk=True)], c=CU(540, 760, 1.8)), cut="cette")],
    # 29 Il chante du Christophe Maé, il te tend le micro, et tu connais pas les paroles.
    [scene([A("toi15", 380, 1160, emotion="neutral", scale=0.85), A("chanteur", 700, 1160, emotion="calm", pose="mic", handItem="microphone", talk=True, scale=0.85)]),
     dict(scene([A("toi15", 380, 1160, emotion="worried", scale=0.85), A("chanteur", 700, 1160, emotion="happy", pose="pointl", scale=0.85)]), cut="il"),
     dict(scene([A("toi15", 540, 1420, emotion="worried", pose="mic", handItem="microphone")], c=CU(540, 780, 1.9)), cut="et")],
    # 30 Tu restes là à faire « lalala », pendant que le garçon qui te plaît te filme.
    [scene([A("toi15", 540, 1160, emotion="annoyed", pose="mic", handItem="microphone", talk=True, scale=0.85)]),
     dict(fete([A("crush", 340, emotion="happy", pose="phone", handItem=PHONE(scale=0.3)), A("toi15", 820, 1160, emotion="annoyed", pose="mic", handItem="microphone", scale=0.6)], crowd=False), cut="pendant")],
    # 31 Il poste la vidéo avec écrit : « La meuf connaît même pas les paroles. »
    [S("cantine", [], [P("video_post", 540, 900, scale=1.4, lines=[])], envOpts={"kids": False}),
     dict(S("cantine", [], [P("video_post", 540, 900, scale=1.4, lines=["La meuf connaît", "même pas", "les paroles"])], envOpts={"kids": False}), cut="la")],
    # 32 Le lendemain, à la cantine, quand tu passes, la table du fond se met à chanter « lalala ».
    [S("cantine", [A("toi15", 300, emotion="neutral", pose="hold", hold="plate"), A("toi15", 800, emotion="neutral", pose="hold", hold="plate")], [], WIDE) | {"actors": [A("toi15", 540, action="walk", emotion="neutral")]},
     dict(S("cantine", [A(k, x, 1500, emotion="laugh", talk=True, z=4) for k, x in (("c2", 170), ("amie", 420), ("c3", 660), ("c1", 900))], [P("table", 540, 1700, w=1300, h=380, color="#cfd6dc", z=8)], WIDE, fx=NOTES, envOpts={"kids": False}), cut="la")],
    # 33 Tu te jures de plus jamais dire à personne que c'est ton anniversaire.
    [S("cantine", [A("toi15", 540, emotion="angry")], [], CU(540, 780, 1.9)),
     dict(S("cantine", [A("toi15", 540, emotion="determined")], [], CU(540, 780, 2.2)), cut="dire")],
    # 34 Le jour de tes 18 ans, t'as une épreuve du bac, et ta mère te dit que ton cadeau, on verra après les résultats.
    [S("classroom", [A("toi", 540, emotion="annoyed", pose="hold")], [P("desk", 540, 1650, w=600, z=12)], envOpts={"board": "BAC"}),
     dict(S("diner", [A("maman", 540, emotion="happy", talk=True)], [P("desk", 540, 1700, w=900, z=12)]), cut="et"),
     dict(S("diner", [A("maman", 540, emotion="smirk", talk=True, pose="cross")], []), cut="on")],
    # 35 2 semaines plus tard, t'as ton bac, et elle te dit : « Ben voilà, ton cadeau, c'est ton bac ! »
    [S("diner", [A("toi", 540, emotion="joy", pose="wave", handItem={"kind": "poster", "title": "BAC", "text": "✓", "scale": 0.35, "y": -120})]),
     dict(S("diner", [A("maman", 540, emotion="happy", talk=True, action="shrug")], [], CU(540, 760, 1.9)), cut="ben"),
     dict(S("diner", [A("toi", 540, emotion="unimpressed")], [], CU(540, 760, 2.0)), cut="c'est")],
    # 36 À 22 ans, t'as un loyer à payer, donc le soir du 21 juin, tu travailles dans un bar.
    [S("kitchen", [], [P("poster", 540, 950, title="LOYER", text="720 €")]),
     dict(bar([A("toi", 540, 1280, emotion="annoyed", z=2)]), cut="donc")],
    # 37 À chaque tournée, un client te jure que c'est son anniversaire pour avoir un shot gratuit.
    [bar([A("toi", 330, 1280, emotion="annoyed", z=2), A("rayures", 760, 1280, emotion="joy", pose="fist", z=2)]),
     dict(bar([A("toi", 330, 1280, emotion="annoyed", z=2), A("client", 760, 1280, emotion="joy", pose="fist", talk=True, z=2)]), cut="un"),
     dict(bar([A("toi", 330, 1280, emotion="unimpressed", z=2), A("client", 760, 1280, emotion="smirk", pose="fist", handItem="shot", z=2)]), cut="pour")],
    # 38 À minuit, toi aussi tu veux ton shot, alors tu dis à ton patron ... « Toi aussi ? »
    [S("bar", [], [P("bigclock", 540, 800, h=12, m=0, scale=1.3)]),
     dict(bar([A("toi", 300, 1280, emotion="happy", pose="fist", handItem="shot", talk=True, z=2), A("patron", 760, 1280, emotion="neutral", z=2)]), cut="alors"),
     dict(bar([A("toi", 540, emotion="joy", pose="fist", handItem="shot", talk=True)], c=CU(540, 760, 1.8)), cut="c'est"),
     dict(bar([A("patron", 540, emotion="smirk", talk=True)], c=CU(540, 760, 1.9)), cut="et")],
    # 39 Tu lui montres ta carte d'identité, et il te dit qu'elle est bien faite.
    [bar([A("toi", 540, 1280, emotion="determined", pose="wave", handItem={"kind": "idcard", "y": -60, "scale": 0.7}, z=2)], c=MED(540, 950, 1.3)),
     dict(bar([A("patron", 540, emotion="smirk", talk=True, pose="mic", handItem={"kind": "idcard", "scale": 0.6, "y": -60})], c=CU(540, 760, 1.9)), cut="et")],
    # 40 L'année de tes 26 ans, le 21 juin tombe un dimanche : ...
    [S("kitchen", [], [P("daycard", 540, 900, day="21", bottom="JUIN")]),
     dict(S("kitchen", [], [P("tags", 540, 720, items=["ANNIVERSAIRE"])]), cut="ton"),
     dict(S("kitchen", [], [P("tags", 540, 720, items=["ANNIVERSAIRE", "FÊTE DE LA MUSIQUE"])]), cut="la"),
     dict(S("kitchen", [], [P("tags", 540, 720, items=["ANNIVERSAIRE", "FÊTE DE LA MUSIQUE", "FÊTE DES PÈRES"])]), cut="et")],
    # 41 Ta mère t'appelle : elle a réservé un restaurant ... un autre jour.
    [S("livingroom", [A("toi", 540, emotion="neutral", pose="phone", handItem=PHONE(scale=0.25))]),
     dict(S("diner", [A("maman", 540, emotion="happy", talk=True, pose="phone", handItem=PHONE(scale=0.25))]), cut="elle"),
     dict(S("livingroom", [A("toi", 540, emotion="unimpressed", pose="phone", handItem=PHONE(scale=0.25))], [], CU(540, 760, 1.9)), cut="si")],
    # 42 Tu lui dis que non.
    [S("livingroom", [A("toi", 540, emotion="annoyed", talk=True, pose="phone", handItem=PHONE(scale=0.25))], [], CU(540, 760, 2.1))],
    # 43 Alors, puisque personne te fête, tu vas à la mairie t'inscrire à la fête de la musique comme si t'étais un groupe.
    [S("driveway", [A("toi", 540, emotion="determined")], [P("car", 300, 1360, z=2)], CU(540, 760, 1.7)),
     dict(mairie([A("toi", 300, 1300, emotion="determined"), A("dame", 760, 1300, emotion="unimpressed")]), cut="tu")],
    # 44 À « nom du groupe », tu écris « Joyeux anniversaire ».
    [mairie([], [FORM("")]), dict(mairie([], [FORM("Joyeux anniversaire", typing=True)]), cut="tu")],
    # 45 La dame te demande combien de chansons t'as prévues, et tu lui dis : « Une seule. »
    [mairie([A("dame", 540, emotion="unimpressed", talk=True)], c=CU(540, 760, 1.9)),
     dict(mairie([A("toi", 540, emotion="happy", talk=True)], c=CU(540, 760, 1.9)), cut="et")],
    # 46 Elle te demande combien de temps ça dure, et tu lui dis : « 3 heures. »
    [mairie([A("dame", 540, emotion="annoyed", talk=True)], c=CU(540, 760, 1.9)),
     dict(mairie([A("toi", 540, emotion="smirk", talk=True)], c=CU(540, 760, 1.9)), cut="et")],
    # 47 Elle te donne la dernière place qui reste, devant le kebab.
    [mairie([], [FORM("Joyeux anniversaire", label="Emplacement : devant le kebab")]),
     dict(kebab([A("toi", 760, emotion="unimpressed")]), cut="devant")],
    # 48 Le soir du 21, après le restaurant, tu branches une enceinte devant le kebab.
    [kebab([A("toi", 760, emotion="neutral")]), dict(kebab([A("toi", 760, emotion="determined", pose="point")]), cut="tu")],
    # 49 Tu chantes « Joyeux anniversaire » au micro, et quand c'est fini, tu recommences.
    [kebab([A("toi", 700, emotion="joy", pose="mic", handItem="microphone", talk=True)], fx=NOTES),
     dict(kebab([A("toi", 700, emotion="calm", pose="mic", handItem="microphone", talk=True)], fx=NOTES), cut="tu")],
    # 50 Au bout de 10 minutes, un mec bourré te demande de mettre du Christophe Maé, et tu lui dis non.
    [kebab([A("toi", 700, emotion="neutral", pose="mic", handItem="microphone")], c=MED(640, 1000, 1.3)),
     dict(kebab([A("mec", 320, emotion="sleep", tilt=8, talk=True), A("toi", 760, emotion="annoyed", pose="mic", handItem="microphone")]), cut="un"),
     dict(kebab([A("toi", 540, emotion="annoyed", talk=True, action="shake")], c=CU(540, 760, 1.9)), cut="et")],
    # 51 Une heure après, il revient avec ses potes, et il chante avec toi, parce que « Joyeux anniversaire », ...
    [kebab([A("mec", 200, emotion="joy", z=5), A("client", 420, emotion="happy", z=4), A("toi", 640, emotion="neutral", pose="mic", handItem="microphone", z=6), A("rayures", 880, emotion="happy", z=4)]),
     dict(kebab([A("mec", 200, emotion="joy", action="cheer", z=5), A("client", 420, emotion="laugh", talk=True, z=4), A("toi", 640, emotion="joy", pose="mic", handItem="microphone", talk=True, z=6), A("rayures", 880, emotion="calm", talk=True, z=4)], fx=NOTES), cut="et"),
     dict(kebab([A("toi", 540, 1250, emotion="joy", pose="mic", handItem="microphone", talk=True, scale=0.8)], crowd=3, fx=NOTES), cut="parce")],
    # 52 À minuit, il y a 150 personnes.
    [kebab([A("toi", 540, 1150, emotion="joy", pose="mic", handItem="microphone", scale=0.6)], [P("counter", 540, 120, z=25)], crowd=5, c=cam((1.0, 1.0)))],
    # 53 Au moment du prénom, personne sait comment tu t'appelles.
    [kebab([A("toi", 540, emotion="neutral", pose="mic", handItem="microphone")], c=CU(540, 760, 1.8)),
     dict(kebab([A("toi", 540, emotion="worried", pose="mic", handItem="microphone")], c=CU(540, 760, 1.9)), cut="comment")],
    # 54 Alors le mec crie « la meuf », et tout le monde chante « Joyeux anniversaire la meuf ».
    [kebab([A("mec", 540, 1300, emotion="joy", pose="cheer", talk=True)], crowd=2),
     dict(kebab([A("toi", 540, 1200, emotion="happy", pose="mic", handItem="microphone", scale=0.6)], crowd=5, fx=["confetti"]), cut="et"),
     dict(kebab([A("toi", 540, emotion="joy", pose="mic", handItem="microphone")], c=CU(540, 760, 1.8), fx=["confetti"]), cut="joyeux")],
    # 55 Ton père arrive, il te regarde, et il te crie à l'oreille : « Tu vois, je te l'avais dit que c'était pour toi. »
    [kebab([A("papa", 330, 1500, emotion="happy"), A("toi", 700, 1500, emotion="happy", pose="mic", handItem="microphone")], crowd=2),
     dict(kebab([A("papa", 400, 1500, emotion="joy", pose="hug", talk=True), A("toi", 680, 1500, emotion="surprised", pose="mic", handItem="microphone")], crowd=2, c=MED(540, 950, 1.35)), cut="et"),
     dict(kebab([A("papa", 400, 1500, emotion="laugh", pose="cheer", talk=True), A("toi", 680, 1500, emotion="joy", pose="mic", handItem="microphone")], crowd=2, c=MED(540, 950, 1.35), fx=["confetti"]), cut="tu")],
    # 56 Papa, il chante « la meuf ».
    [kebab([A("toi", 540, emotion="happy")], c=CU(540, 760, 1.9), fx=["confetti"])],
    # 57 Et toi, t'es de quel mois ?
    [kebab([A("toi", 540, 1200, emotion="joy", pose="mic", handItem="microphone", scale=0.6)], crowd=3, fx=["confetti", "notes"])],
]}
write(os.path.dirname(os.path.abspath(__file__)), D)
