"""« Pourquoi c'est horrible d'être l'aîné ? » — flat 2D series style, voice-over ElevenLabs.
python3 projects/aine/direction.py -> direction.json + style.json"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "director"))
from flat_kit import *  # noqa

BLEU = "#3a6fb0"     # the eldest always wears blue
VERT = "#4caf50"     # the little brother always wears green
C = cast(
    bebe=baby("#7bd389", bow=False),
    maman=dict(LOOKS["maman"], shirt="#c0476b", hair={"style": "bob", "color": "#6b4226"}, hat="bun"),
    maman_lit=dict(LOOKS["maman"], shirt="#dfe9f0", hair={"style": "bob", "color": "#6b4226"}, hat="bun"),
    papa=dict(LOOKS["papa"], print=None, shirt="#e9a03b", sleeves="short"),
    toi4=dict(LOOKS["garcon"], shirt=BLEU),
    toi10=dict(LOOKS["garcon"], shirt=BLEU, height=1.12),
    toi13=dict(LOOKS["ado_g"], shirt=BLEU, height=0.85, print="stripes"),
    toi15=dict(LOOKS["ado_g"], shirt=BLEU, height=0.95, zip=True),
    toi18=dict(LOOKS["ado_g"], shirt=BLEU, height=1.0, zip=True),
    toi_marie=dict(LOOKS["ado_g"], shirt="#2f3445", height=1.0, tie="#c0476b", collarColor="#ffffff", pants="#2f3445", shoes="#222"),
    frere2=dict(LOOKS["garcon"], shirt=VERT, height=0.7, hair={"style": "curly", "color": "#4a2e1a"}),
    frere4=dict(LOOKS["garcon"], shirt=VERT, height=0.85, hair={"style": "curly", "color": "#4a2e1a"}),
    frere6=dict(LOOKS["garcon"], shirt=VERT, hair={"style": "curly", "color": "#4a2e1a"}),
    frere12=dict(LOOKS["garcon"], shirt=BLEU, print="stripes", height=1.18, hair={"style": "curly", "color": "#4a2e1a"}),
    frere15=dict(LOOKS["ado_g"], shirt=VERT, height=0.95, hair={"style": "curly", "color": "#4a2e1a"}, hat="cap", hatColor="#ffd23f"),
    frere18=dict(LOOKS["ado_g"], shirt=VERT, height=1.0, hair={"style": "curly", "color": "#4a2e1a"}),
    frere_adulte=dict(LOOKS["ado_g"], shirt="#4a5568", height=1.02, tie=VERT, collarColor="#ffffff", pants="#4a5568", shoes="#222", hair={"style": "curly", "color": "#4a2e1a"}),
    mariee=dict(LOOKS["ado_f"], shirt="#ffffff", dress=True, height=0.98, veil=True, pants="#f3c9a0", shoes="#ffffff", hair={"style": "bun_top", "color": "#8a5a2b"}),
    invite1=dict(LOOKS["mamie"], shirt="#a58bd6"), invite2=dict(LOOKS["papy"], hat=None, shirt="#8fa9c9"),
    invite3=dict(LOOKS["ado_f"], skin="#7a4a2c", shirt="#ffd23f", hair={"style": "braid", "color": "#1f140c"}),
    invite4=dict(LOOKS["ado_g"], shirt="#e0533b", glasses=True),
    moniteur=dict(LOOKS["papy"], hat=None, glasses=True, shirt="#8a8f9a"),
)
TITRE = {"kind": "sign", "x": 540, "y": 330, "w": 900, "h": 300, "text": "Pourquoi c'est horrible\nd'être l'aîné ?", "color": "#fffaf0", "textColor": "#3a2a22", "border": "#3a2a22", "size": 84}
NIGHT = dict(time="night")


def mater(actors, c=None, **k):
    return S("hospital", actors, [P("bed", 300, 1500, scale=0.85, z=1)], c or WIDE, envOpts={"board": "Bienvenue !"}, **k)


def salon(actors, props=(), c=None, **k):
    return S("livingroom", actors, list(props), c or WIDE, **k)


def chambre(actors, props=(), c=None, **k):
    return S("bedroom", actors, list(props), c or WIDE, **k)


def parc(actors, props=(), c=None, still=False, **k):
    return S("driveway", actors, [P("swing", 720, 1480, z=3, still=still)] + list(props), c or WIDE, **k)


def mariage(actors, props=(), c=None, **k):
    return S("livingroom", actors, [P("table", 540, 1820, w=1300, h=420, color="#ffffff", z=12), P("cake", 540, 1400, scale=0.6, tiers=2, color="#fff5e6", icing="#f9e2c8", candles=0, z=13)] + list(props),
             c or WIDE, envOpts={"bunting": True, "wall": "#f3e8dc"}, **k)


CRAC = lambda x=760, y=700: P("symbol", x, y, text="CRAC !", size=110, color="#e0533b", z=20)

D = {"engine": "flat", "max_shot": 0, "cast": C, "sentences": [
    # 1 Tu as 4 ans quand ton petit frère arrive à la maternité.
    [S("maternity", [A("bebe", 540, 1180, emotion="sleep")],
       [P("crib", 540, 1830, z=2), P("bar", 540, 935, w=1400, color="#7bd389", z=12), P("crib_front", 540, 1830, z=15, card={"day": "1", "month": "FRÈRE", "color": "#7bd389", "icon": False})],
       cam((1.7, 1.78), (540, 800)), envOpts={"window": False, "door": False, "wall": "#e6efe0"}, overlay=[TITRE]),
     dict(mater([A("maman_lit", 330, emotion="calm", pose="hold"), A("bebe", 330, 1000, scale=0.3, emotion="sleep", lying="left", z=12, hands=False), A("toi4", 740, emotion="surprised")]), cut="arrive")],
    # 2 Ta mère te le montre et elle te dit : « Maintenant, tu es grand. »
    [mater([A("maman_lit", 400, emotion="happy", pose="hold"), A("bebe", 400, 1000, scale=0.3, emotion="sleep", lying="left", z=12, hands=False), A("toi4", 740, emotion="neutral")], c=MED(560, 1050, 1.3)),
     dict(mater([A("maman_lit", 540, emotion="happy", talk=True, pose="hold"), A("bebe", 540, 1000, scale=0.3, emotion="calm", lying="left", z=12, hands=False)], c=CU(540, 780, 1.8)), cut="maintenant")],
    # 3 Tu as 4 ans.
    [mater([A("toi4", 540, emotion="unimpressed")], c=KID_CU(540, 2.3))],
    # 4 Le soir même, ta chambre devient la chambre du bébé, et toi, tu dors dans le bureau.
    [chambre([A("toi4", 300, emotion="happy")], [P("frame", 820, 500)], **NIGHT),
     dict(chambre([A("bebe", 700, 1100, scale=0.45, emotion="sleep", z=5), A("toi4", 300, emotion="shock")], [P("crib", 700, 1500, scale=0.45, z=4), P("crib_front", 700, 1500, scale=0.45, z=6), P("balloon", 950, 1450, color="#7bd389")], **NIGHT), cut="devient"),
     dict(S("mairie", [A("toi4", 540, 1500, emotion="sleep", z=3)], [P("desk", 540, 1700, w=700, z=8), P("plant", 900, 1450, z=2)], MED(540, 1150, 1.3), fx=["zzz"], **NIGHT), cut="et")],
    # 5 À 6 ans, il casse ton jouet préféré.
    [salon([A("toi4", 300, emotion="happy", pose="hold", hold="robot"), A("frere2", 720, emotion="happy")]),
     dict(salon([A("toi4", 300, emotion="shock"), A("frere2", 720, emotion="joy", pose="hold", hold={"kind": "robot", "broken": True})], [CRAC()], flash=True), cut="casse")],
    # 6 Ta mère te dit : « Il est petit, il ne fait pas exprès. »
    [salon([A("maman", 540, emotion="calm", talk=True, pose="hips")], c=CU(540, 780, 1.8)),
     dict(salon([A("toi4", 540, emotion="angry", pose="cross")], c=KID_CU(540, 2.2)), cut="il")],
    # 7 À 8 ans, il casse ta console.
    [salon([A("toi10", 300, emotion="happy", pose="hold", hold="console"), A("frere4", 720, emotion="smirk")], [P("tv", 540, 1000, scale=0.8, z=1)]),
     dict(salon([A("toi10", 300, emotion="shock"), A("frere4", 720, emotion="joy", pose="hold", hold={"kind": "console", "rot": 30})], [CRAC(), P("tv", 540, 1000, scale=0.8, z=1, screen="#222")], flash=True), cut="casse")],
    # 8 Ta mère te dit : « Tu n'avais qu'à la ranger. »
    [salon([A("maman", 540, emotion="annoyed", talk=True, pose="point")], c=CU(540, 780, 1.8)),
     dict(salon([A("toi10", 540, emotion="angry")], c=KID_CU(540, 2.0)), cut="tu")],
    # 9 À 10 ans, tu le gardes le mercredi après-midi.
    [S("kitchen", [], [P("daycard", 540, 900, top="MERCREDI", day="14 h", bottom="TU LE GARDES", color="#3a6fb0")]),
     dict(parc([A("toi10", 300, emotion="unimpressed", pose="cross"), A("frere6", 720, 1090, emotion="joy", scale=0.9, z=6)]), cut="le")],
    # 10 Il tombe de la balançoire.
    [parc([A("toi10", 300, emotion="neutral"), A("frere6", 720, 1090, emotion="joy", scale=0.9, z=6, action="cheer")]),
     dict(parc([A("toi10", 300, emotion="shock"), A("frere6", 760, 1500, emotion="cry", rot=80, noShadow=True, z=6)], still=True, flash=True), cut="la")],
    # 11 C'est toi qui es puni.
    [salon([A("toi10", 540, emotion="cry")], [P("symbol", 540, 640, text="PUNI", size=120)], c=KID_CU(540, 1.9), **NIGHT)],
    # 12 Au collège, tu portes des vêtements neufs.
    [S("school_gate", [A("toi13", 540, emotion="proud", pose="hips")], [], MED(540, 1050, 1.3), fx=["sparkle"])],
    # 13 Un an plus tard, il porte les mêmes.
    [S("bokeh", [], [P("sign", 540, 900, text="Un an plus tard", w=760, size=86)]),
     dict(S("school_gate", [A("frere12", 540, emotion="smirk", pose="hips")], [], MED(540, 1050, 1.3)), cut="il")],
    # 14 Et toi, tu n'as plus le droit de les salir.
    [salon([A("toi15", 360, emotion="annoyed"), A("maman", 720, emotion="angry", talk=True, pose="point")])],
    # 15 À 15 ans, tu veux sortir le samedi soir.
    [salon([A("toi15", 540, emotion="happy", pose="wave")], c=MED(540, 950, 1.35), **NIGHT)],
    # 16 Tes parents disent non.
    [salon([A("papa", 330, emotion="annoyed", pose="cross", talk=True), A("maman", 720, emotion="annoyed", pose="cross", talk=True)], **NIGHT)],
    # 17 À 15 ans, il veut sortir le samedi soir.
    [salon([A("frere15", 540, emotion="happy", pose="wave")], c=MED(540, 950, 1.35), **NIGHT)],
    # 18 Tes parents disent : « Amuse-toi bien. »
    [salon([A("papa", 330, emotion="joy", pose="wave", talk=True), A("maman", 720, emotion="happy", pose="wave", talk=True)], **NIGHT)],
    # 19 Tu leur demandes pourquoi.
    [salon([A("toi18", 540, emotion="angry", action="shrug", talk=True)], c=CU(540, 780, 1.8), **NIGHT)],
    # 20 Ton père répond : « Avec toi, on apprenait. »
    [salon([A("papa", 540, emotion="smirk", talk=True, action="gesture")], c=CU(540, 780, 1.8), **NIGHT)],
    # 21 À 18 ans, tu passes ton permis.
    [S("driveway", [A("toi18", 760, emotion="determined", z=5), A("moniteur", 960, emotion="neutral", z=4)], [P("car", 360, 1360, bikes=False, trunk=False, color="#e0533b", z=2)])],
    # 22 Tu le rates deux fois.
    [S("kitchen", [], [P("poster", 540, 950, title="PERMIS", text="✗  ✗", titleColor="#3a6fb0")]),
     dict(S("driveway", [A("toi18", 540, emotion="cry")], [P("car", 360, 1360, bikes=False, trunk=False, color="#e0533b", z=2)], CU(540, 780, 1.8)), cut="deux")],
    # 23 Ton frère, lui, l'a du premier coup.
    [S("driveway", [A("frere18", 540, emotion="joy", pose="wave", handItem={"kind": "poster", "title": "PERMIS", "text": "✓", "titleColor": "#3a6fb0", "scale": 0.35, "y": -120})], [P("car", 360, 1360, bikes=False, trunk=False, color="#7bd389", z=2)], fx=["confetti"])],
    # 24 Avec tes conseils.
    [S("driveway", [A("toi18", 330, emotion="happy", action="gesture", talk=True), A("frere18", 740, emotion="neutral")], [P("car", 540, 1360, bikes=False, trunk=False, color="#7bd389", z=1)])],
    # 25 Et tout le monde lui dit bravo.
    [salon([A("papa", 170, emotion="joy", action="cheer", z=4), A("maman", 380, emotion="joy", action="cheer", z=4), A("frere18", 620, emotion="proud", z=5), A("toi18", 900, emotion="unimpressed", pose="cross", z=4)], fx=["confetti"])],
    # 26 À 20 ans, tu quittes la maison avec tes cartons.
    [S("driveway", [A("toi18", 540, emotion="sad", pose="hold", hold={"kind": "carton", "text": "MES AFFAIRES", "scale": 0.8})], [P("carton", 220, 1560, z=6), P("carton", 900, 1560, z=6), P("carton", 900, 1340, scale=0.8, z=6)])],
    # 27 Ton frère récupère ta chambre le jour même.
    [chambre([A("frere18", 540, emotion="joy", action="cheer")], [P("speaker", 900, 1460, scale=0.45, z=2)], fx=["notes"])],
    # 28 Des années plus tard, tu te maries.
    [S("bokeh", [], [P("sign", 540, 900, text="Des années plus tard", w=820, size=80)]),
     dict(mariage([A("toi_marie", 380, 1600, emotion="joy", z=8), A("mariee", 680, 1600, emotion="joy", z=8)], fx=["hearts"]), cut="tu")],
    # 29 Au moment des discours, ton petit frère se lève avec une feuille qui tremble.
    [mariage([A("invite1", 140, 1500, emotion="happy", z=6), A("toi_marie", 380, 1600, emotion="happy", z=8), A("mariee", 680, 1600, emotion="happy", z=8), A("invite2", 930, 1500, emotion="happy", z=6)]),
     dict(mariage([A("frere_adulte", 540, 1560, emotion="worried", pose="hold", hold={"kind": "receipt", "lines": ["Discours"], "h": 300, "rot": 0}, z=8)], c=MED(540, 1050, 1.3)), cut="ton"),
     dict(S("plain", [], [ARM((-100, 2400), (400, 1300), sleeve="#4a5568", thick=170), P("receipt", 560, 900, scale=1.5, lines=["Discours", "pour mon", "grand frère"], hl=0)], cam((1.0, 1.0), shake=5), envOpts={"color": "#f3e8dc"}), cut="qui")],
    # 30 Il dit : « Tout ce que je sais, c'est lui qui me l'a appris. »
    [mariage([A("frere_adulte", 540, 1560, emotion="tearful", talk=True, pose="hold", hold={"kind": "receipt", "lines": ["Discours"], "h": 300}, z=8)], c=CU(540, 900, 1.6)),
     dict(mariage([A("toi_marie", 540, 1600, emotion="surprised", z=8)], c=CU(540, 900, 1.7)), cut="c'est")],
    # 31 Même à faire des bêtises.
    [mariage([A("frere_adulte", 540, 1560, emotion="smirk", talk=True, pose="hold", hold={"kind": "receipt", "lines": ["Discours"], "h": 300}, z=8)], c=CU(540, 900, 1.6))],
    # 32 Toute la salle éclate de rire, puis tout le monde pleure.
    [mariage([A("invite1", 140, 1500, emotion="laugh", action="shake", z=6), A("invite3", 360, 1500, emotion="laugh", action="shake", z=6), A("invite4", 640, 1500, emotion="laugh", action="shake", z=6), A("invite2", 900, 1500, emotion="laugh", action="shake", z=6)]),
     dict(mariage([A("invite1", 140, 1500, emotion="cry", z=6), A("invite3", 360, 1500, emotion="cry", z=6), A("invite4", 640, 1500, emotion="tearful", z=6), A("invite2", 900, 1500, emotion="cry", z=6)]), cut="puis")],
    # 33 Toi aussi.
    [mariage([A("toi_marie", 540, 1600, emotion="cry", pose="wipe", z=8)], c=CU(540, 900, 1.7))],
    # 34 Et toi, tu es l'aîné, le petit dernier, ou celui du milieu ?
    [mariage([A("toi_marie", 380, 1600, emotion="joy", pose="hug", z=8), A("frere_adulte", 680, 1600, emotion="joy", pose="hug", z=8)], c=MED(540, 1050, 1.25), fx=["hearts"])],
]}
write(os.path.dirname(os.path.abspath(__file__)), D)
