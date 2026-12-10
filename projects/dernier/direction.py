"""« Pourquoi c'est horrible d'être le petit dernier ? » — flat 2D series style, voice-over ElevenLabs.
python3 projects/dernier/direction.py -> direction.json + style.json"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "director"))
from flat_kit import *  # noqa

JAUNE = "#ffd23f"   # the youngest
ROSE = "#f27aa5"    # big sister
BLEU = "#3a6fb0"    # big brother
VERT = "#4caf50"    # middle brother
HAIR_T = {"style": "short", "color": "#8a5a2b"}
C = cast(
    bebe=baby(JAUNE, bow=False),
    maman=dict(LOOKS["maman"], shirt="#8e6cc4", hair={"style": "bob", "color": "#6b4226"}, hat="bun"),
    maman_lit=dict(LOOKS["maman"], shirt="#dfe9f0", hair={"style": "bob", "color": "#6b4226"}, hat="bun"),
    papa=dict(LOOKS["papa"], print=None, shirt="#e07b4f", sleeves="short"),
    soeur=dict(LOOKS["ado_f"], shirt=ROSE, height=0.92),
    frere=dict(LOOKS["ado_g"], shirt=BLEU, height=0.95),
    frere2=dict(LOOKS["garcon"], shirt=VERT, height=1.15),
    soeur_g=dict(LOOKS["ado_f"], shirt=ROSE, height=1.0),
    frere_g=dict(LOOKS["ado_g"], shirt=BLEU, height=1.04),
    frere2_g=dict(LOOKS["ado_g"], shirt=VERT, height=1.0, hair={"style": "curly", "color": "#3a2414"}),
    toi3=dict(LOOKS["garcon"], shirt=BLEU, height=0.72, hair=HAIR_T, sleeves="long", print="stripes"),
    toi6=dict(LOOKS["garcon"], shirt=JAUNE, height=0.85, hair=HAIR_T, pants=ROSE),
    toi=dict(LOOKS["garcon"], shirt=JAUNE, height=0.95, hair=HAIR_T),
    toi12=dict(LOOKS["garcon"], shirt=JAUNE, height=1.12, hair=HAIR_T),
    toi18=dict(LOOKS["ado_g"], shirt=JAUNE, height=0.98, hair=HAIR_T),
)
TITRE = {"kind": "sign", "x": 540, "y": 330, "w": 900, "h": 300, "text": "Pourquoi c'est horrible\nd'être le petit dernier ?",
         "color": "#fffaf0", "textColor": "#3a2a22", "border": "#3a2a22", "size": 80}
NIGHT = dict(time="night")
TROIS = [A("soeur", 180, emotion="neutral", z=9), A("frere", 900, emotion="neutral", z=9), A("frere2", 700, emotion="happy", z=11)]


def salon(actors, props=(), c=None, **k):
    return S("livingroom", actors, list(props), c or WIDE, **k)


def cuisine(actors, props=(), c=None, **k):
    return S("kitchen", actors, list(props), c or WIDE, **k)


def repas(actors, extra=(), c=None, **k):
    return cuisine(actors, [P("table", 540, 1820, w=1200, h=360, check="#f4c7c7", z=14)] + list(extra), c, **k)


def plain(props, color="#f3e8dc", c=None, **k):
    return S("plain", [], list(props), c or cam((1.0, 1.06)), envOpts={"color": color}, **k)


D = {"engine": "flat", "max_shot": 0, "cast": C, "sentences": [
    # 1 Tu nais, et il y a déjà trois enfants à la maison.
    [S("maternity", [A("bebe", 540, 1180, emotion="calm")],
       [P("crib", 540, 1830, z=2), P("bar", 540, 935, w=1400, color=JAUNE, z=12), P("crib_front", 540, 1830, z=15, card={"day": "4", "month": "ENFANT N°", "color": JAUNE, "icon": False})],
       cam((1.7, 1.78), (540, 800)), envOpts={"window": False, "door": False, "wall": "#f6efd8"}, overlay=[TITRE]),
     dict(S("hospital", [A("maman_lit", 540, emotion="unimpressed", pose="hold"), A("bebe", 540, 1000, scale=0.3, emotion="calm", lying="left", z=12, hands=False)] + TROIS,
            [P("bed", 300, 1500, scale=0.85, z=1)]), cut="trois")],
    # 2 Ta mère te regarde et elle dit : « Bon, on va faire avec. »
    [S("hospital", [A("maman_lit", 540, emotion="unimpressed", pose="hold"), A("bebe", 540, 1000, scale=0.3, emotion="surprised", lying="left", z=12, hands=False)], [], CU(540, 820, 1.7)),
     dict(S("hospital", [A("maman_lit", 540, emotion="annoyed", talk=True, pose="hold"), A("bebe", 540, 1000, scale=0.3, emotion="calm", lying="left", z=12, hands=False)], [], CU(540, 780, 1.9)), cut="bon")],
    # 3a Ta première photo de bébé ?
    [plain([P("photo", 540, 720, scale=1.9, empty=True, label="Bébé ?", rot=-0.04)])],
    # 3b Il n'y en a pas.
    [salon([A("toi", 540, emotion="sad", action="shrug")], c=KID_CU(540, 2.1))],
    # 4 Dans l'album de ta grande sœur, il y a deux cents photos.
    [salon([A("soeur", 540, emotion="proud", pose="hips")], c=MED(540, 950, 1.35)),
     dict(plain([P("album", 540, 640, color=ROSE, label="Ma princesse", scale=1.05), P("counter", 540, 1500, text="200", scale=1.3)], color="#fbe3ea"), cut="il")],
    # 5 Dans le tien, il y a une photo floue, et ton frère est devant.
    [plain([P("album", 540, 700, color=JAUNE, n=1, label="Le petit", scale=1.05)], color="#fff4cf"),
     dict(plain([P("photo", 540, 800, scale=2.3, blur=True, kids=[BLEU, JAUNE], front=0, rot=0.05)]), cut="et")],
    # 6 À 3 ans, tu portes le pull de ton frère.
    [salon([A("toi3", 380, emotion="unimpressed"), A("frere", 760, emotion="neutral")]),
     dict(salon([A("toi3", 540, emotion="unimpressed")], c=KID_CU(540, 2.2)), cut="le")],
    # 7 À 6 ans, tu portes le pantalon de ta sœur.
    [salon([A("toi6", 380, emotion="annoyed"), A("soeur", 760, emotion="laugh")])],
    # 8 À 8 ans, tu as enfin un vélo.
    [S("driveway", [A("toi", 300, emotion="joy", action="cheer")], [P("bike", 720, 1640, still=True, z=6, scale=0.9)], fx=["sparkle"])],
    # 9 Le vieux vélo de tout le monde, sans freins.
    [S("driveway", [], [P("bike", 540, 1500, still=True, old=True, scale=1.3), P("sign", 540, 650, text="SANS FREINS", w=640, size=80, color="#e0533b")]),
     dict(S("street", [A("toi", 200, 1600, emotion="shock", rot=-0.2, z=8)], [P("bike", 300, 1640, old=True, z=6, scale=0.8)], cam((1.0, 1.0), shake=6)), cut="sans")],
    # 10 À table, tu es assis sur le tabouret.
    [repas([A("papa", 160, emotion="happy", z=9), A("soeur", 400, emotion="happy", z=9), A("frere", 650, emotion="happy", z=9), A("maman", 900, emotion="happy", z=9)], [P("chair", 160, 1640, z=8), P("chair", 900, 1640, z=8)]),
     dict(cuisine([A("toi", 540, 1420, emotion="unimpressed", pose="cross", z=9)], [P("stool", 540, 1660, scale=1.25, z=8)], c=MED(540, 1150, 1.3)), cut="tu")],
    # 11a Le dernier morceau de pizza ?
    [repas([A("toi", 540, emotion="happy", z=9)], [P("pizza", 540, 1460, left=0.15, z=16)], c=MED(540, 1200, 1.4))],
    # 11b Quelqu'un l'a déjà pris.
    [repas([A("frere2", 540, emotion="smirk", z=9, handItem={"kind": "pizza", "left": 0.12, "scale": 0.35})], [P("pizza", 540, 1460, left=0, z=16)], c=MED(540, 1150, 1.4))],
    # 12 Quand tu racontes ta journée, personne ne t'écoute.
    [repas([A("toi", 540, emotion="happy", talk=True, action="gesture", z=9)], c=KID_CU(540, 1.9)),
     dict(repas([A("soeur", 180, emotion="unimpressed", pose="phone", z=9), A("frere", 420, emotion="neutral", pose="phone", z=9), A("papa", 660, emotion="sleep", z=9), A("maman", 900, emotion="neutral", pose="phone", z=9)]), cut="personne")],
    # 13 Quand tu te bagarres avec ton frère, c'est toi qu'on croit.
    [salon([A("toi", 400, emotion="angry", action="shake"), A("frere_g", 700, emotion="angry", action="shake")], [P("symbol", 540, 700, text="!!", size=130)]),
     dict(salon([A("toi", 300, emotion="cry", pose="point"), A("maman", 720, emotion="calm", pose="hug")]), cut="c'est")],
    # 14a Il a 15 ans.
    [salon([A("frere_g", 540, emotion="unimpressed", pose="cross")], c=MED(540, 950, 1.35))],
    # 14b Toi, 9.
    [salon([A("toi", 540, emotion="tearful")], c=KID_CU(540, 2.2))],
    # 15 Ta mère lui crie dessus : « C'est un bébé ! »
    [salon([A("maman", 330, emotion="angry", talk=True, pose="point"), A("frere_g", 760, emotion="shock")]),
     dict(salon([A("maman", 540, emotion="angry", talk=True, pose="point")], c=cam((1.9, 1.95), (540, 780), shake=4)), cut="c'est")],
    # 16 Pour une fois, être petit, ça sert.
    [salon([A("toi", 540, emotion="smirk", pose="hips")], c=KID_CU(540, 2.2), fx=["sparkle"])],
    # 17 À 12 ans, ta sœur a eu son téléphone.
    [salon([A("soeur", 540, emotion="joy", pose="hold", hold={"kind": "phone", "scale": 0.3, "screen": "#4f8cff"})], c=MED(540, 950, 1.35), fx=["confetti"])],
    # 18 À 12 ans, toi aussi.
    [salon([A("toi12", 540, emotion="joy", action="cheer")], c=MED(540, 1000, 1.35), fx=["confetti"])],
    # 19 Mais c'est son ancien téléphone, avec l'écran cassé.
    [S("plain", [], [P("hand_phone", 540, 1050, cracked=True, sleeve=JAUNE, screen="#1c2a5a", time="12:00", scale=1.1)], cam((1.0, 1.05)), envOpts={"color": "#f6efd8"})],
    # 20 Le jour de ton anniversaire, tes parents ont l'air fatigués.
    [salon([A("papa", 330, emotion="sleep"), A("maman", 740, emotion="sleep")], [P("balloon", 950, 1500, color=JAUNE)], fx=["zzz"])],
    # 21 Ton père dit : « On a déjà fait trois anniversaires, tu sais. »
    [salon([A("papa", 540, emotion="unimpressed", talk=True, action="gesture")], c=CU(540, 780, 1.9))],
    # 22 Le gâteau, c'est un paquet de gâteaux avec une bougie.
    [cuisine([], [P("table", 540, 1900, w=1300, h=520, check="#f4c7c7"), P("biscuits", 540, 1300, scale=1.5, z=8)], c=MED(540, 1150, 1.2)),
     dict(repas([A("toi12", 540, emotion="unimpressed", z=9)], [P("biscuits", 540, 1500, z=16)], c=MED(540, 1150, 1.35)), cut="avec")],
    # 23 À 18 ans, tous tes frères et sœurs sont partis.
    [S("driveway", [A("soeur_g", 200, emotion="happy", pose="wave"), A("frere_g", 480, emotion="happy", pose="wave"), A("frere2_g", 760, emotion="happy", pose="hold", hold="carton")],
       [P("suitcase", 330, 1640, z=12), P("carton", 950, 1640, z=6)])],
    # 24 La maison est vide.
    [salon([A("toi18", 540, emotion="sad")], [P("sofa", 540, 1640, z=3)], c=cam((1.0, 1.1)))],
    # 25 Tes parents te regardent comme si c'était la première fois.
    [salon([A("papa", 330, emotion="love"), A("maman", 740, emotion="love")], fx=["hearts"]),
     dict(salon([A("toi18", 540, emotion="worried")], c=CU(540, 800, 1.9)), cut="comme")],
    # 26 Ta mère sort l'appareil photo.
    [salon([A("maman", 540, emotion="joy", pose="hold", hold={"kind": "camera", "scale": 0.7})], c=MED(540, 950, 1.35))],
    # 27 Elle prend deux cents photos.
    [salon([A("toi18", 540, emotion="surprised")], [P("counter", 540, 450, text="200", z=20)], c=MED(540, 1000, 1.3), flash=True),
     dict(plain([P("photo", 300, 900, rot=-0.15, kids=[JAUNE]), P("photo", 760, 850, rot=0.12, kids=[JAUNE]), P("photo", 520, 1250, rot=0.03, kids=[JAUNE], scale=1.2), P("photo", 250, 1450, rot=0.2, kids=[JAUNE]), P("photo", 820, 1400, rot=-0.1, kids=[JAUNE])], color="#fff4cf"), cut="deux")],
    # 28 Et toi, enfin, tu es au premier rang.
    [salon([A("papa", 200, emotion="joy", z=6), A("soeur_g", 400, emotion="happy", z=6), A("frere_g", 640, emotion="happy", z=6), A("frere2_g", 880, emotion="happy", z=6), A("toi18", 540, 1760, emotion="joy", pose="cheer", z=12)],
           fx=["sparkle"], flash=True)],
    # 29 Tu es l'aîné, le petit dernier, ou celui du milieu ?
    [salon([A("soeur_g", 170, emotion="happy", action="cheer"), A("frere_g", 400, emotion="happy", action="cheer"), A("toi18", 640, emotion="joy", action="cheer"), A("frere2_g", 890, emotion="happy", action="cheer")], fx=["confetti"])],
]}
write(os.path.dirname(os.path.abspath(__file__)), D)
