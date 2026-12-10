"""« Pourquoi c'est horrible d'avoir un prénom difficile ? » — flat 2D series style, voice-over ElevenLabs.
python3 projects/prenom/direction.py -> direction.json + style.json"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "director"))
from flat_kit import *  # noqa

NOM = "Ghyslhan"
ORANGE = "#f08a2c"
HAIR_T = {"style": "curly", "color": "#3a2414"}
C = cast(
    toi7=dict(LOOKS["garcon"], shirt=ORANGE, height=0.85, hair=HAIR_T),
    toi12=dict(LOOKS["garcon"], shirt=ORANGE, height=1.1, hair=HAIR_T),
    toi16=dict(LOOKS["ado_g"], shirt=ORANGE, height=0.98, hair=HAIR_T),
    maman=dict(LOOKS["maman"], shirt="#4fc3f7", sleeves="short", hat="sunglasses"),
    prof="prof", pote1="pote1", pote2="pote2", pote3="pote3",
    dame=dict(LOOKS["mamie"], shirt="#ffffff", apron="#8fc1ea", hat=None),
    coach=dict(LOOKS["papa"], print=None, shirt="#2f5d4a", hat="cap", hatColor="#e0533b"),
    directeur=dict(LOOKS["papy"], hat=None, glasses=True, shirt="#4a5568", tie="#c0392b", collarColor="#ffffff"),
    mamie=dict(LOOKS["mamie"], shirt="#a58bd6"),
    ado1=dict(LOOKS["ado_f"], shirt="#7bd389"), ado2=dict(LOOKS["ado_g"], shirt="#3a6fb0"),
    ado3=dict(LOOKS["ado_f"], skin="#7a4a2c", shirt="#ffd23f", hair={"style": "braid", "color": "#1f140c"}),
)
TITRE = {"kind": "sign", "x": 540, "y": 330, "w": 900, "h": 300, "text": "Pourquoi c'est horrible\nd'avoir un prénom difficile ?",
         "color": "#fffaf0", "textColor": "#3a2a22", "border": "#3a2a22", "size": 72}
APPEL = dict(kind="form", title="L'APPEL", sub="CP – classe de Mme Martin", label="Élève n°12 :", value=NOM)


def classe(actors, c=None, **k):
    return S("classroom", actors, [], c or WIDE, envOpts={"board": "L'appel"}, **k)


def salle(actors, props=(), c=None, **k):
    return S("livingroom", actors, list(props), c or WIDE, envOpts={"bunting": True, "wall": "#e9eef0"}, **k)


def plain(props, color="#f3e8dc", c=None, **k):
    return S("plain", [], list(props), c or cam((1.0, 1.06)), envOpts={"color": color}, **k)


ELEVES = [A("pote1", 180, emotion="surprised", z=9), A("pote2", 420, emotion="shock", z=9), A("pote3", 900, emotion="surprised", z=9)]
PUBLIC = [A("ado1", 130, emotion="laugh", action="shake"), A("ado2", 380, emotion="laugh", action="shake"), A("ado3", 650, emotion="laugh", action="shake"), A("mamie", 920, emotion="worried")]

D = {"engine": "flat", "max_shot": 0, "cast": C, "sentences": [
    # 1 Ton prénom a huit lettres, dont trois qu'on ne prononce pas.
    [classe([A("toi7", 540, emotion="neutral")], c=KID_CU(540, 1.8), overlay=[TITRE]),
     dict(plain([P("sign", 540, 790, text=NOM, w=900, h=260, size=150, color="#fffaf0", textColor="#3a2a22", border="#3a2a22"),
                 P("symbol", 540, 1060, text="8 lettres", size=90, color="#3a6fb0")], overlay=[TITRE]), cut="huit"),
     dict(plain([P("sign", 540, 790, text=NOM, w=900, h=260, size=150, color="#fffaf0", textColor="#3a2a22", border="#3a2a22"),
                 P("symbol", 540, 1060, text="dont 3 muettes", size=90, color="#e0533b")], overlay=[TITRE]), cut="dont")],
    # 2 Ta mère l'a trouvé dans un livre, pendant ses vacances.
    [S("pool", [A("maman", 540, emotion="love", pose="hold", hold={"kind": "book", "color": "#3a6fb0"})], [], fx=["hearts"])],
    # 3 Le premier jour d'école, la maîtresse fait l'appel.
    [classe([A("prof", 300, emotion="happy", pose="hold", hold={"kind": "form", "scale": 0.3, "title": "L'APPEL"})] + ELEVES[:2] + [A("toi7", 860, emotion="neutral", z=9)])],
    # 4 Elle arrive à ton prénom, et elle s'arrête.
    [plain([dict(APPEL, x=540, y=880, scale=1.3)], color="#f1e7c9"),
     dict(classe([A("prof", 540, emotion="shock", pose="hold", hold={"kind": "form", "scale": 0.3, "title": "L'APPEL"})], c=CU(540, 780, 1.8)), cut="et")],
    # 5 Elle te regarde, elle regarde la feuille.
    [classe([A("prof", 540, emotion="unimpressed", pose="hold", hold={"kind": "form", "scale": 0.3, "title": "L'APPEL"}, flip=True)], c=CU(540, 780, 1.8)),
     dict(plain([dict(APPEL, x=540, y=880, scale=1.35)], color="#f1e7c9", c=cam((1.0, 1.12))), cut="la")],
    # 6a Elle dit : « Euh…
    [classe([A("prof", 540, emotion="worried", talk=True, pose="think")], c=CU(540, 780, 1.9))],
    # 6b c'est qui, lui ? »
    [classe([A("prof", 540, emotion="unimpressed", talk=True, pose="point")], c=CU(540, 780, 1.9))],
    # 7 Toute la classe se retourne vers toi.
    [classe(ELEVES + [A("toi7", 660, emotion="worried", z=9)]),
     dict(classe([A("toi7", 540, emotion="worried")], c=KID_CU(540, 2.2)), cut="vers")],
    # 8 À 7 ans, tu cherches ton prénom sur les porte-clés.
    [S("shop", [A("toi7", 300, emotion="happy", pose="reach")], [P("keychains", 760, 1150, scale=0.8, z=4)])],
    # 9 Il y a Lucas, Léa, Hugo, Emma.
    [plain([P("keychains", 540, 1000, scale=1.15)], color="#fbe3ea", c=cam((1.0, 1.1), (540, 900)))],
    # 10 Toi, jamais.
    [S("shop", [A("toi7", 540, emotion="sad")], [], KID_CU(540, 2.2))],
    # 11 À la cantine, on t'appelle par ton nom de famille.
    [S("cantine", [A("toi7", 300, emotion="neutral", pose="hold", hold="plate"), A("dame", 760, emotion="annoyed", talk=True, pose="point")], [P("symbol", 700, 640, text="DUPONT !", size=100, color="#e0533b", z=20)])],
    # 12 Au foot, on t'appelle « le nouveau », depuis trois ans.
    [S("driveway", [A("coach", 760, emotion="happy", talk=True, action="gesture"), A("toi12", 300, emotion="annoyed")], [P("ball", 470, 1600, z=12), P("symbol", 700, 560, text="« LE NOUVEAU ! »", size=80, color="#3a6fb0", z=20)]),
     dict(S("bokeh", [], [P("sign", 540, 900, text="3 ans plus tard", w=760, size=86)]), cut="depuis")],
    # 13 À 12 ans, tu passes ta vie à épeler.
    [S("bedroom", [A("toi12", 540, emotion="annoyed", pose="phone", talk=True)], [], MED(540, 1000, 1.35))],
    # 14 Au téléphone, chez le médecin, à la boulangerie.
    [plain([P("hand_phone", 540, 1050, sleeve=ORANGE, msgs=[{"t": "Votre prénom ?"}, {"t": "G-H-Y-S-L-H-A-N", "me": True}, {"t": "Pardon ??"}], scale=1.05)], color="#fff4cf"),
     dict(S("hospital", [A("toi12", 300, emotion="annoyed", talk=True, action="gesture"), A("prof", 760, emotion="worried", pose="hold", hold={"kind": "form", "scale": 0.3, "title": "PATIENT"})], [P("bed", 300, 1500, scale=0.85, z=1)]), cut="chez"),
     dict(S("shop", [A("toi12", 300, emotion="annoyed", talk=True, action="gesture"), A("dame", 760, emotion="worried")], [P("receipt", 760, 1050, lines=["Commande", "Gislin ?"], h=360, z=12)]), cut="à")],
    # 15a « Non, avec un y.
    [S("shop", [A("toi12", 540, emotion="annoyed", talk=True, pose="point")], [P("symbol", 720, 680, text="Y", size=200, color="#3a6fb0", z=20)], KID_CU(540, 1.9))],
    # 15b Non, l'autre y. »
    [S("shop", [A("toi12", 540, emotion="angry", talk=True, action="shake")], [P("symbol", 360, 680, text="Y", size=200, color="#e0533b", z=20)], KID_CU(540, 1.9))],
    # 16 Sur tes diplômes, il y a une faute.
    [plain([P("diploma", 540, 880, name="Ghislan", typo=True, scale=1.3)], color="#e6efe0")],
    # 17 Sur ton gâteau d'anniversaire aussi.
    [S("kitchen", [], [P("table", 540, 1900, w=1300, h=520, check="#f4c7c7"), P("cake", 540, 1380, scale=2.0, candles=5, label="Joyeux anniv Gislène", z=8),
                       P("symbol", 540, 650, text="?!", size=150, color="#e0533b", z=20)], MED(540, 1150, 1.2))],
    # 18 À 16 ans, tu décides de te faire appeler Max.
    [S("bedroom", [A("toi16", 540, emotion="determined", pose="hips")], [P("sign", 540, 520, text="Appelle-moi MAX", w=760, size=78, color="#3a6fb0", z=20)], MED(540, 1000, 1.3))],
    # 19 Plus simple.
    [S("bedroom", [A("toi16", 540, emotion="smirk", pose="point")], [P("symbol", 820, 600, text="MAX", size=140, color="#3a6fb0", z=20)], CU(540, 800, 1.9))],
    # 20 Mais à la remise des diplômes, le directeur prend le micro.
    [salle([A("directeur", 540, 1440, emotion="happy", z=6)], [P("stage", 540, 1720, w=1200, z=3), P("microphone", 640, 1180, scale=1.4, z=8), P("sign", 540, 330, text="Remise des diplômes", w=880, size=70, z=2)]),
     dict(salle([A("directeur", 540, emotion="proud", pose="mic", talk=True)], [P("sign", 540, 330, text="Remise des diplômes", w=880, size=70, z=2)], c=CU(540, 780, 1.9)), cut="le")],
    # 21 Il lit ton vrai prénom.
    [plain([P("diploma", 540, 880, name=NOM, scale=1.3)], color="#e6efe0", c=cam((1.0, 1.15)))],
    # 22 Il se trompe trois fois.
    [salle([A("directeur", 540, emotion="worried", pose="mic", talk=True)], [P("bubble", 540, 380, text="Gisèle ?", z=20)], c=CU(540, 780, 1.9)),
     dict(salle([A("directeur", 540, emotion="worried", pose="mic", talk=True, action="shake")], [P("bubble", 540, 380, text="Ghislaine ?", z=20)], c=CU(540, 780, 1.9)), cut="trompe"),
     dict(salle([A("directeur", 540, emotion="shock", pose="mic", talk=True)], [P("bubble", 540, 380, text="Guy… Slane ?", z=20)], c=CU(540, 780, 2.05)), cut="trois")],
    # 23 Toute la salle rigole.
    [salle(PUBLIC)],
    # 24 Toi, tu fermes les yeux.
    [salle([A("toi16", 540, emotion="sleep")], c=CU(540, 800, 1.9), fx=[])],
    # 25 Puis, au fond de la salle, ta grand-mère se lève.
    [salle([A("ado1", 130, emotion="surprised"), A("ado2", 380, emotion="surprised"), A("ado3", 650, emotion="surprised"), A("mamie", 920, emotion="determined", action="jump")]),
     dict(salle([A("mamie", 540, emotion="determined", pose="armsup")], c=MED(540, 950, 1.35)), cut="ta")],
    # 26 Elle le dit parfaitement, très fort.
    [salle([A("mamie", 540, emotion="proud", talk=True, pose="mic")], [P("symbol", 540, 560, text=NOM.upper() + " !", size=72, color="#3a6fb0", z=20)], c=cam((1.8, 1.9), (540, 820), shake=5))],
    # 27 Parce que c'était le prénom de son père.
    [S("bokeh", [], [P("photo", 540, 820, scale=2.2, kids=["#8a6a46"], label=NOM + ", 1931", rot=-0.03)])],
    # 28 Ce jour-là, tu arrêtes de t'appeler Max.
    [salle([A("toi16", 540, emotion="tearful")], [P("symbol", 540, 420, text="MAX", size=150, color="#3a6fb0", z=20), P("symbol", 540, 420, text="✗", size=260, color="#e0533b", z=21)], c=CU(540, 800, 1.8)),
     dict(salle([A("toi16", 380, emotion="joy", pose="hug"), A("mamie", 680, emotion="joy", pose="hug")], c=MED(540, 1000, 1.3), fx=["hearts"]), cut="tu")],
    # 29 Et toi, ton prénom, on le prononce bien du premier coup ?
    [salle([A("ado1", 130, emotion="joy", action="cheer"), A("toi16", 380, emotion="joy", action="cheer"), A("mamie", 650, emotion="joy", action="cheer"), A("ado2", 920, emotion="joy", action="cheer")], fx=["confetti"])],
]}
write(os.path.dirname(os.path.abspath(__file__)), D)
