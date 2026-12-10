"""« Pourquoi c'est horrible d'être gaucher ? » — flat 2D series style, voice-over ElevenLabs.
python3 projects/gaucher/direction.py -> direction.json + style.json"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "director"))
from flat_kit import *  # noqa

ROUGE = "#e0533b"
HAIR_T = {"style": "side", "color": "#c98a4b"}
C = cast(
    toi3=dict(LOOKS["garcon"], shirt=ROUGE, height=0.72, hair=HAIR_T),
    toi6=dict(LOOKS["garcon"], shirt=ROUGE, height=0.85, hair=HAIR_T),
    toi10=dict(LOOKS["garcon"], shirt=ROUGE, height=1.05, hair=HAIR_T),
    toi13=dict(LOOKS["ado_g"], shirt=ROUGE, height=0.88, hair=HAIR_T),
    toi17=dict(LOOKS["ado_g"], shirt="#ffffff", pants="#ffffff", height=1.0, hair=HAIR_T, collar=True),
    mamie=dict(LOOKS["mamie"], shirt="#a58bd6"),
    prof="prof", pote1="pote1", pote2="pote2", pote3="pote3",
    voisin=dict(LOOKS["garcon"], shirt="#4caf50", height=0.85, hair={"style": "buzz", "color": "#2a1a10"}),
    musique=dict(LOOKS["papy"], hat=None, glasses=True, shirt="#2f3445", beard=True),
    ado1=dict(LOOKS["ado_f"], shirt="#7bd389"), ado2=dict(LOOKS["ado_g"], shirt="#3a6fb0"),
    adversaire=dict(LOOKS["ado_g"], shirt="#ffd23f", pants="#3a3f55", height=1.0, hair={"style": "buzz", "color": "#2a1a10"}),
    coach=dict(LOOKS["papa"], print=None, shirt="#2f5d4a", hat="cap", hatColor="#ffffff"),
)
TITRE = {"kind": "sign", "x": 540, "y": 330, "w": 900, "h": 300, "text": "Pourquoi c'est horrible\nd'être gaucher ?",
         "color": "#fffaf0", "textColor": "#3a2a22", "border": "#3a2a22", "size": 80}
SKIN = "#f0c29a"
GAUCHE = ((-160, 2300), (430, 1120))
DROITE = ((1240, 2300), (650, 1120))


def main(side, sleeve=ROUGE, item=None, bg="kitchen", label=None, labelColor="#3a6fb0", extra=(), **k):
    frm, to = GAUCHE if side == "g" else DROITE
    props = list(extra) + [ARM(frm, to, sleeve=sleeve, item=item, thick=k.pop("thick", 170), skin=k.pop("skin", SKIN))]
    if label:
        props.append(P("sign", 540, 520, text=label, w=620, size=90, color=labelColor, z=20))
    return S(bg, [], props, cam((1.0, 1.05)), **k)


def cuisine(actors, props=(), c=None, **k):
    return S("kitchen", actors, list(props), c or WIDE, **k)


def classe(actors, props=(), c=None, **k):
    return S("classroom", actors, list(props), c or WIDE, envOpts={"board": k.pop("board", "Écriture")}, **k)


def court(actors, props=(), c=None, **k):
    return S("tennis", actors, list(props), c or WIDE, **k)


CUILLERE = {"kind": "spoon", "food": "#f2c14e", "rot": 0, "dy": -300, "scale": 2.0}

D = {"engine": "flat", "max_shot": 0, "cast": C, "sentences": [
    # 1 À 3 ans, tu prends ta cuillère de la main gauche.
    [cuisine([A("toi3", 540, emotion="happy")], c=KID_CU(540, 1.7), overlay=[TITRE]),
     dict(main("g", item=CUILLERE, label="GAUCHE"), cut="de")],
    # 2 Ta grand-mère te la remet dans la main droite.
    [cuisine([A("mamie", 700, emotion="annoyed", pose="point"), A("toi3", 330, emotion="surprised")]),
     dict(main("d", item=CUILLERE, label="DROITE", labelColor=ROUGE), cut="droite")],
    # 3 Tu la reprends de la main gauche.
    [cuisine([A("toi3", 540, emotion="smirk")], c=KID_CU(540, 2.1)),
     dict(main("g", item=CUILLERE, label="GAUCHE"), cut="main")],
    # 4 Elle soupire : « Il est têtu, ce petit. »
    [cuisine([A("mamie", 540, emotion="annoyed", talk=True, pose="hips")], c=CU(540, 780, 1.9))],
    # 5 En CP, tu apprends à écrire.
    [classe([A("pote1", 200, emotion="calm", z=4), A("toi6", 540, emotion="determined", z=4), A("pote3", 880, emotion="calm", z=4)],
            [P("desk", 540, 1560, w=1200, z=8)])],
    # 6 Ta main glisse sur l'encre.
    [main("g", bg="classroom", extra=[P("spiral", 560, 1000, text="Bonjour", scale=1.2, z=2)])],
    # 7 À la fin de la journée, ta main est toute bleue.
    [classe([A("toi6", 540, emotion="shock")], c=KID_CU(540, 2.0)),
     dict(main("g", bg="classroom", skin="#6f8fd8", label="!!", labelColor="#2f4a8a"), cut="main")],
    # 8 Les ciseaux de l'école ne coupent pas.
    [main("g", bg="classroom", item={"kind": "scissors", "dy": -260, "scale": 1.8, "bent": True}, extra=[P("paper", 560, 900, w=520, h=360, torn=True, rot=0.1)])],
    # 9 La maîtresse dit que c'est toi qui ne sais pas couper.
    [classe([A("prof", 700, emotion="unimpressed", talk=True, pose="point"), A("toi6", 300, emotion="sad")]),
     dict(classe([A("toi6", 540, emotion="cry")], c=KID_CU(540, 2.1)), cut="qui")],
    # 10 À la cantine, tu te cognes le coude avec ton voisin.
    [S("cantine", [A("toi6", 420, emotion="happy"), A("voisin", 660, emotion="happy")], [P("table", 540, 1640, w=1200, h=300, z=14)], MED(540, 1050, 1.3)),
     dict(S("cantine", [A("toi6", 460, emotion="shock", action="shake"), A("voisin", 620, emotion="angry", action="shake")], [P("table", 540, 1640, w=1200, h=300, z=14), P("symbol", 540, 820, text="BAM !", size=130, color=ROUGE, z=20)], MED(540, 1050, 1.3), flash=True), cut="cognes")],
    # 11 À chaque repas, pendant cinq ans.
    [S("bokeh", [], [P("sign", 540, 900, text="Pendant 5 ans", w=760, size=86)])],
    # 12 À 10 ans, tu veux apprendre la guitare.
    [S("shop", [A("toi10", 330, emotion="joy", pose="point")], [P("guitar", 780, 1300, scale=0.8, z=3)])],
    # 13 La guitare du magasin est pour les droitiers.
    [S("shop", [], [P("guitar", 540, 1200, scale=1.2), P("sign", 540, 480, text="DROITIERS", w=640, size=90, color=ROUGE, z=20)], cam((1.0, 1.06)))],
    # 14 Le prof te dit : « Tu n'as qu'à jouer à l'envers. »
    [S("shop", [A("musique", 540, emotion="smirk", talk=True, action="shrug")], [], CU(540, 780, 1.9)),
     dict(S("shop", [A("toi10", 540, emotion="unimpressed")], [P("guitar", 540, 1320, scale=0.55, rot=3.14, z=12)], KID_CU(540, 1.8)), cut="jouer")],
    # 15 Au collège, les tables ont la tablette à droite.
    [S("classroom", [], [P("schooldesk", 460, 1500, scale=1.5), P("sign", 760, 500, text="→ À DROITE", w=560, size=76, color=ROUGE, z=20)], cam((1.0, 1.06)), envOpts={"board": ""})],
    # 16 Tu écris tordu pendant quatre ans.
    [S("classroom", [A("toi13", 460, emotion="annoyed", rot=0.25)], [P("schooldesk", 460, 1500, scale=1.0, z=12)], MED(540, 1050, 1.3), envOpts={"board": "Collège"})],
    # 17 Les cahiers à spirale te rentrent dans le poignet.
    [main("g", bg="classroom", extra=[P("spiral", 600, 1060, text="Leçon 4", scale=1.3, z=2)]),
     dict(S("classroom", [A("toi13", 540, emotion="cry")], [P("symbol", 680, 640, text="AÏE !", size=110, color=ROUGE, z=20)], CU(540, 820, 1.8)), cut="dans")],
    # 18 Et tout le monde te demande : « Mais comment tu fais ? »
    [S("school_gate", [A("ado1", 200, emotion="surprised", talk=True), A("toi13", 540, emotion="unimpressed"), A("ado2", 880, emotion="surprised", talk=True)]),
     dict(S("school_gate", [A("ado1", 540, emotion="surprised", talk=True, action="gesture")], [P("bubble", 540, 560, text="Mais comment tu fais ?", w=560, h=150, z=20)], CU(540, 800, 1.7)), cut="mais")],
    # 19 À 17 ans, tu fais du tennis.
    [court([A("toi17", 540, emotion="determined", handItem={"kind": "racket", "scale": 0.55})])],
    # 20 Au premier match, ton adversaire est perdu.
    [court([A("adversaire", 540, emotion="worried", action="shrug")], c=MED(540, 1000, 1.35))],
    # 21 Il ne sait pas où renvoyer la balle.
    [court([A("adversaire", 540, emotion="shock", pose="armsup")], [P("tball", 780, 640, z=20, scale=1.4), P("symbol", 300, 600, text="?", size=160, color="#3a6fb0", z=20)], CU(540, 820, 1.6))],
    # 22 Tu gagnes.
    [court([A("toi17", 540, emotion="joy", action="cheer")], c=MED(540, 1000, 1.3), fx=["confetti"])],
    # 23 Puis tu gagnes encore.
    [court([A("toi17", 540, emotion="proud", action="cheer")], [P("counter", 540, 420, text="6-0", z=20)], c=MED(540, 1000, 1.3), fx=["confetti"])],
    # 24 À la fin de la saison, tu es champion du club.
    [S("bokeh", [], [P("trophy", 540, 1300, scale=1.8), P("sign", 540, 560, text="CHAMPION DU CLUB", w=860, size=80, color="#d9a62e")], fx=["sparkle"])],
    # 25 Sur le podium, on te tend la coupe.
    [court([A("ado2", 240, 1660 - 260, emotion="happy", z=6), A("toi17", 540, 1660 - 380, emotion="joy", z=6), A("adversaire", 840, 1660 - 180, emotion="happy", z=6)], [P("podium", 540, 1660, z=8)], fx=["sparkle"]),
     dict(main("d", sleeve="#2f5d4a", bg="tennis", item={"kind": "trophy", "dy": -40, "scale": 1.6}), cut="tend")],
    # 26 Tu la prends de la main gauche.
    [main("g", sleeve="#ffffff", bg="tennis", item={"kind": "trophy", "dy": -40, "scale": 1.6}, label="GAUCHE", fx=["sparkle"])],
    # 27 Au premier rang, ta grand-mère applaudit.
    [court([A("mamie", 540, emotion="joy", action="cheer")], c=MED(540, 1000, 1.3), fx=["hearts"])],
    # 28 Elle dit : « J'ai toujours su qu'il était doué, ce petit. »
    [court([A("mamie", 540, emotion="proud", talk=True, action="nod")], c=CU(540, 780, 1.9)),
     dict(court([A("toi17", 540, emotion="laugh")], c=CU(540, 800, 1.9)), cut="doué")],
    # 29 Et toi, tu es gaucher, ou tu connais un gaucher ?
    [court([A("toi17", 380, emotion="joy", pose="hug"), A("mamie", 680, emotion="joy", pose="hug")], [P("trophy", 540, 1520, scale=0.7, z=14)], c=MED(540, 1050, 1.25), fx=["confetti"])],
]}
write(os.path.dirname(os.path.abspath(__file__)), D)
