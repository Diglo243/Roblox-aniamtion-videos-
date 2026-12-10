"""« Pourquoi c'est horrible de naître en septembre ? » — adapted shot for shot from the reference (flat 2D engine).
python3 projects/septembre/direction.py -> direction.json + style.json"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "director"))
from flat_kit import *  # noqa

VI = "#9b7be6"
C = cast(
    bebe=dict(baby("#a58bd6"), bowColor="#c9b6f2"),
    maman=dict(LOOKS["maman"], shirt="#2f8f5b", dress=True),
    maman_v=dict(LOOKS["maman"], shirt="#2f8f5b", zip=True, glasses=True),
    soeur=dict(LOOKS["fille"], shirt="#1f6f7f", buttons=True),
    toi6=dict(LOOKS["fille"], shirt=VI, buttons=True),
    toi8=dict(LOOKS["fille"], shirt=VI, pocket=True, hair={"style": "bob", "color": "#6b4226"}),
    toi11=dict(LOOKS["ado_f"], shirt=VI, pocket=True, height=0.8, hair={"style": "bob", "color": "#6b4226"}),
    toi=dict(LOOKS["ado_f"], shirt=VI, pocket=True, hair={"style": "bob", "color": "#6b4226"}),
    toi_adulte=dict(LOOKS["ado_f"], shirt=VI, buttons=True, height=1.0, hair={"style": "bob", "color": "#6b4226"}, hat="sunglasses"),
    maitre=dict(LOOKS["prof"], shirt="#8b5a2b"),
    prof6=dict(LOOKS["mamie"], shirt="#8a8f9a", hair={"style": "bob", "color": "#d8d8d8"}),
    prof1=dict(LOOKS["prof"], skin="#7a4a2c", shirt="#f3ede0", hair={"style": "bun_top", "color": "#1f140c"}, lashes=True),
    k1="pote1", k2="pote2", k3="pote3", k4="garcon",
    enfant1=dict(LOOKS["garcon"], shirt="#4caf50"), enfant2=dict(LOOKS["fille"], shirt="#ffd23f"),
    grandpa=dict(LOOKS["papy"], hat=None, skin="#c98a5a"), grandma=dict(LOOKS["mamie"], skin="#c98a5a"),
    cousin=dict(LOOKS["ado_g"], skin="#a8683a", shirt="#2f8f8f"), soeur_g=dict(LOOKS["ado_f"], shirt="#ff8a65", skin="#c98a5a", hair={"style": "braid", "color": "#6b4226"}),
)
CARD = {"day": "2", "month": "SEPT.", "icon": "sun", "color": "#a58bd6"}
HOSP = {"board": "2 SEPT."}


def hosp(actors, props=(), c=None):
    return S("hospital", actors, [P("bed", 280, 1500, scale=0.8, z=1)] + list(props), c or WIDE, envOpts=HOSP)


def maman_bebe(x=330, emo="calm", **k):
    return [A("maman", x, emotion=emo, pose="hold", **k), A("bebe", x, 1000, scale=0.3, emotion="unimpressed", lying="left", z=12, hands=False)]


def cuisine(actors, props=(), c=None, **k):
    return S("kitchen", actors, [P("table", 540, 1720, w=900, h=380, check="#d9e6d4", z=8)] + list(props), c or WIDE, envOpts={"bunting": False}, **k)


def ecole(actors, c=None):
    return S("school_gate", actors, [], c or WIDE, fx=["leaves"])


def classe(actors, props=(), board="", c=None, wall=None):
    return S("classroom", actors, list(props), c or WIDE, envOpts={"board": board, **({"wall": wall} if wall else {})})


def eleves(main, emo="neutral", y=1650, **k):
    back = [A(i, x, 1300, emotion=k.get("back_emo", "neutral"), z=3) for i, x in (("k1", 200), ("k2", 420), ("k4", 660), ("k3", 880))]
    return back + [A(main, 540, y, emotion=emo, z=6)]


D = {"engine": "flat", "max_shot": 0, "cast": C, "sentences": [
    # 1 Pourquoi c'est horrible de naître en septembre ?
    [S("maternity", [A("bebe", 540, 1180, emotion="unimpressed")],
       [P("crib", 540, 1830, z=2), P("bar", 540, 935, w=1400, color="#a58bd6", z=12), P("crib_front", 540, 1830, z=15, card=CARD)],
       cam((1.7, 1.78), (540, 800)), envOpts={"window": False, "door": False, "wall": "#efe6d2"}),
     dict(hosp(maman_bebe(330) + [A("soeur", 820, emotion="neutral")]), cut="en")],
    # 2 Tu nais le 2 septembre, le jour de la rentrée de ta grande sœur.
    [hosp([A("maman", 380, emotion="calm")], [P("crib", 700, 1500, scale=0.45, z=4), P("crib_front", 700, 1500, scale=0.45, z=6, card=CARD)], c=MED(500, 1000, 1.3)),
     dict(hosp([A("maman", 380, emotion="happy"), A("bebe", 700, 1100, scale=0.45, emotion="unimpressed", z=5)], [P("crib", 700, 1500, scale=0.45, z=4), P("crib_front", 700, 1500, scale=0.45, z=6, card=CARD)], c=MED(500, 1000, 1.3)), cut="le"),
     dict(S("hospital", [A("soeur", 540, emotion="determined", pose="hold", hold={"kind": "rentree"})], [], KID_CU(540, 2.1), envOpts=HOSP), cut="rentrée")],
    # 3 Elle débarque à la maternité, cartable sur le dos : « C'était ma rentrée à moi ! »
    [hosp(maman_bebe(330) + [A("soeur", 820, emotion="angry", action="walk", hold="bag")]),
     dict(hosp(maman_bebe(330) + [A("soeur", 820, emotion="angry", pose="hips")]), cut="cartable"),
     dict(S("hospital", [A("soeur", 540, emotion="angry", talk=True, pose="hold", hold={"kind": "rentree"})], [], KID_CU(540, 2.1), envOpts=HOSP), cut="c'était")],
    # 4 Ta mère, toi dans les bras, lui rend son cahier de liaison signé : « Comme ça, c'est fait. »
    [hosp(maman_bebe(420, "calm") + [A("soeur", 800, emotion="angry")], c=MED(560, 1000, 1.35)),
     dict(hosp(maman_bebe(420, "happy", handItem={"kind": "cahier", "scale": 0.6}) + [A("soeur", 800, emotion="angry")], c=MED(560, 1000, 1.35)), cut="lui"),
     dict(hosp(maman_bebe(420, "smirk", talk=True) + [A("soeur", 800, emotion="annoyed", pose="hold", hold={"kind": "cahier", "signed": True, "scale": 0.7})], c=MED(560, 1000, 1.35)), cut="comme")],
    # 5 Depuis, chaque fin d'août, ta mère fait la rentrée et ton anniversaire dans le même caddie.
    [S("shop", [A("maman", 280, emotion="neutral"), A("toi6", 520, emotion="happy")], [P("caddie", 780, 1500, z=4)]),
     dict(S("shop", [A("toi6", 380, 1500, emotion="happy", z=3), A("maman", 680, 1500, emotion="smirk", z=3)], [P("table", 540, 1700, w=1300, h=420, color="#f4f4f4", z=8), P("gift", 300, 1300, z=9), P("book", 720, 1250, z=9)]), cut="fait"),
     dict(S("plain", [], [P("caddie", 540, 1500, scale=2.0)], envOpts={"color": "#d9dde2"}), cut="dans")],
    # 6 À 6 ans, ta rentrée de CP tombe le 2.
    [ecole([A("maman", 160, emotion="neutral", z=4), A("toi6", 380, emotion="sad", hold="bag", z=6), A("k1", 600, emotion="happy", z=5), A("k3", 800, emotion="joy", z=5)]),
     dict(ecole([A("maman", 160, emotion="neutral", z=4), A("toi6", 380, emotion="sad", z=6), A("k1", 600, emotion="happy", z=5), A("k3", 800, emotion="joy", z=5)]), cut="tombe")],
    # 7 Devant l'école, les autres sont contents, toi, tu pleures.
    [ecole([A("k1", 300, emotion="joy", z=4), A("k2", 540, emotion="joy", z=5), A("k3", 780, emotion="laugh", z=4)], c=MED(540, 1150, 1.4)),
     dict(ecole([A("toi6", 540, emotion="cry")], c=KID_CU(540, 2.2)), cut="toi")],
    # 8 La maîtresse te console : « C'est normal, ma grande, le premier jour. »
    [ecole([A("maitre", 380, emotion="happy", pose="reach"), A("toi6", 640, emotion="tearful")]),
     dict(S("plain", [], [ARM((-200, 900), (560, 1000), sleeve="#8b5a2b", thick=160, skin="#7a4a2c"), ARM((1300, 1300), (640, 1040), sleeve=VI, thick=130)], envOpts={"color": "#e8dcc6"}), cut="c'est"),
     dict(ecole([A("maitre", 380, emotion="happy", talk=True), A("toi6", 640, emotion="tearful")]), cut="le")],
    # 9 À 8 ans, ton cadeau sort du sac de la rentrée : un taille-crayon.
    [cuisine([A("toi8", 380, 1450, emotion="happy", z=4), A("maman_v", 700, 1450, emotion="calm", z=4)]),
     dict(cuisine([A("toi8", 380, 1450, emotion="happy", z=4), A("maman_v", 700, 1450, emotion="happy", pose="hold", hold="bag", z=4)]), cut="sac"),
     dict(S("plain", [], [ARM((300, 2400), (480, 1150), sleeve="#f3c9a0", thick=150), ARM((800, 2400), (640, 1150), sleeve="#f3c9a0", thick=150), P("sharpener", 560, 1050, scale=1.6, z=20), P("cake", 860, 900, scale=0.8, candles=3)], envOpts={"color": "#eaf0ea"}), cut="un")],
    # 10 Ta mère : « Il te manquait ça dans ta trousse. »
    [cuisine([A("toi8", 380, 1450, emotion="unimpressed", z=4), A("maman_v", 700, 1450, emotion="happy", talk=True, pose="hips", z=4)], c=MED(540, 950, 1.35)),
     dict(cuisine([A("toi8", 380, 1450, emotion="annoyed", z=4), A("maman_v", 700, 1450, emotion="smirk", talk=True, z=4)], c=MED(540, 950, 1.35)), cut="ça")],
    # 11 Chaque été, tu cherches le 2 sur le calendrier : un samedi, ou pile la rentrée.
    [cuisine([A("toi11", 540, emotion="happy")], [P("calendar", 230, 700, scale=0.5, start=5, circle=2)]),
     dict(cuisine([A("toi11", 540, emotion="neutral", pose="point")], [P("calendar", 230, 700, scale=0.5, start=5, circle=2)]), cut="le"),
     dict(S("plain", [], [P("calendar", 540, 900, scale=1.5, start=5, circle=2), ARM((1300, 1900), (760, 1000), sleeve=VI)], envOpts={"color": "#e8eee6"}), cut="un"),
     dict(S("plain", [], [P("calendar", 540, 900, scale=1.5, start=0, circle=2), ARM((1300, 1900), (520, 980), sleeve=VI)], envOpts={"color": "#e8eee6"}), cut="pile")],
    # 12 En sixième, le 2 tombe un lundi : pile la rentrée.
    [S("plain", [], [P("calendar", 540, 900, scale=1.5, start=0, circle=2)], envOpts={"color": "#e8eee6"}),
     dict(S("plain", [], [P("calendar", 540, 900, scale=1.5, start=0, circle=2), ARM((-300, 2000), (520, 980), sleeve="#2f8f5b")], envOpts={"color": "#e8eee6"}), cut="un"),
     dict(cuisine([A("toi11", 540, emotion="annoyed")], c=CU(540, 900, 1.9)), cut="pile")],
    # 13 À l'appel, la prof lit ta date : « C'est aujourd'hui ? »
    [classe([A("prof6", 540, 1350, emotion="neutral", pose="hold", hold={"kind": "receipt", "lines": ["APPEL"], "h": 300}, z=2)] + [A(i, x, 1900, z=8) for i, x in (("k2", 280), ("toi11", 540), ("k3", 800))], [P("desk", 540, 1550, w=500, z=4)]),
     dict(classe([A("prof6", 540, emotion="surprised", talk=True, pose="hold", hold={"kind": "receipt", "lines": ["APPEL"], "h": 300})], [P("desk", 540, 1700, w=700, z=12)], c=CU(540, 820, 1.7)), cut="c'est")],
    # 14 Ta nouvelle classe se met à chanter joyeux anniversaire, tu deviens toute rouge.
    [classe(eleves("toi11", "surprised", back_emo="joy"), [P("desk", 540, 1800, w=520, z=8)], wall="#f6e9b8", c=WIDE),
     dict(classe(eleves("toi11", "neutral", back_emo="laugh"), [P("desk", 540, 1800, w=520, z=8)], wall="#f6e9b8", c=MED(540, 1200, 1.3)) | {"fx": ["notes"]}, cut="à"),
     dict(classe([A("toi11", 540, emotion="love")], [P("desk", 540, 1700, w=600, z=8)], wall="#f6e9b8", c=CU(540, 900, 1.9)), cut="tu")],
    # 15 En première, encore pile la rentrée.
    [classe(eleves("toi", "annoyed"), [P("desk", 540, 1800, w=520, z=8)], wall="#e6e6ea")],
    # 16 À l'appel, la prof lit ta date : « C'est aujourd'hui ? »
    [classe([A("prof1", 540, 1350, emotion="neutral", pose="hold", hold={"kind": "receipt", "lines": ["APPEL"], "h": 300}, z=2)] + [A(i, x, 1900, z=8) for i, x in (("k2", 280), ("toi", 540), ("k3", 800))], [P("desk", 540, 1550, w=500, z=4)], wall="#e6e6ea"),
     dict(classe([A("prof1", 540, emotion="happy", talk=True, pose="hold", hold={"kind": "receipt", "lines": ["APPEL"], "h": 300})], [P("desk", 540, 1700, w=700, z=12)], wall="#e6e6ea", c=CU(540, 820, 1.7)), cut="c'est")],
    # 17 Toi : « Non. »
    [classe([A("toi", 540, emotion="unimpressed", talk=True)], [P("desk", 540, 1700, w=700, z=8)], wall="#e6e6ea", c=CU(540, 820, 1.7))],
    # 18 Et personne ne chante.
    [classe(eleves("toi", "neutral"), [P("desk", 540, 1800, w=520, z=8)], wall="#e6e6ea")],
    # 19 À 17 ans, ta mère t'envoie seule aux courses de la rentrée avec sa carte.
    [cuisine([A("toi", 360, 1450, emotion="neutral", z=4), A("maman_v", 700, 1450, emotion="calm", z=4)]),
     dict(cuisine([A("toi", 360, 1450, emotion="neutral", z=4), A("maman_v", 700, 1450, emotion="happy", pose="reach", z=4)]), cut="de"),
     dict(S("shop", [], [ARM((700, 2400), (560, 1350), sleeve=VI, item={"kind": "idcard", "date": "CB", "dy": -120}), P("headphones", 860, 900, scale=0.8)]), cut="avec")],
    # 20 Le soir, elle lit le ticket : colle, cahier, et un casque audio.
    [cuisine([A("maman_v", 540, 1450, emotion="neutral", pose="hold", hold={"kind": "receipt", "h": 300})], time="night", c=MED(540, 1000, 1.4)),
     dict(S("plain", [], [ARM((-200, 2400), (330, 1300), sleeve="#2f8f5b", thick=170), P("receipt", 520, 900, scale=1.6, hl=0)], envOpts={"color": "#e8eee6"}), cut="colle"),
     dict(S("plain", [], [ARM((-200, 2400), (330, 1300), sleeve="#2f8f5b", thick=170), P("receipt", 520, 900, scale=1.6, hl=2)], envOpts={"color": "#e8eee6"}), cut="et")],
    # 21a Toi : « Mon cadeau.
    [cuisine([A("toi", 540, 1450, emotion="happy", talk=True, pose="hold", hold="headphones")], c=MED(540, 1000, 1.4), time="night")],
    # 21b Comme ça, c'est fait. »
    [cuisine([A("toi", 540, 1450, emotion="smirk", talk=True, pose="hold", hold="headphones")], c=MED(540, 1000, 1.5), time="night")],
    # 22 Elle reprend sa carte en souriant, et te laisse le casque.
    [cuisine([A("toi", 380, 1450, emotion="happy", pose="hold", hold="headphones", z=4), A("maman_v", 680, 1450, emotion="joy", pose="wave", handItem={"kind": "idcard", "date": "CB", "scale": 0.5, "y": -40}, z=4)], time="night"),
     dict(cuisine([A("toi", 380, 1450, emotion="joy", pose="hold", hold="headphones", z=4), A("maman_v", 680, 1450, emotion="proud", z=4)], time="night"), cut="et")],
    # 23 Pourtant, en septembre, les anniversaires ne tombent presque jamais pendant les vacances.
    [S("bokeh", [], [P("calendar", 340, 900, scale=0.7, start=3), P("calendar", 760, 900, scale=0.7, start=1, circle=2)]),
     dict(S("bokeh", [], [P("calendar", 340, 900, scale=0.7, start=3), P("calendar", 760, 900, scale=0.7, start=1, circle=2)], cam((1.2, 1.25), (540, 900))), cut="ne")],
    # 24 Pour tes bougies, tes proches sont rentrés.
    [cuisine([A("maman_v", 540, 1450, emotion="happy")], [P("cake", 540, 1340, scale=0.6, z=9)], c=MED(540, 1000, 1.35)),
     dict(cuisine([A("maman_v", 540, 1450, emotion="joy")], [P("cake", 540, 1340, scale=0.6, z=9)], c=MED(540, 1000, 1.35)), cut="sont")],
    # 25 À tes 18 ans, casque au cou, tu ouvres la porte : ta sœur, tes cousins, tes grands-parents, tout bronzés.
    [S("livingroom", [A("toi", 540, emotion="neutral", pose="relaxed")], [], WIDE),
     dict(S("livingroom", [A("toi", 540, emotion="surprised", pose="reach")], [], WIDE), cut="tu"),
     dict(S("livingroom", [A("soeur_g", 220, emotion="joy", pose="wave", z=4), A("cousin", 420, emotion="joy", z=4), A("grandma", 620, emotion="joy", z=4), A("grandpa", 840, emotion="joy", pose="cheer", z=4), A("toi", 540, 1700, emotion="joy", z=8)], [], WIDE, fx=["confetti"]), cut="ta"),
     dict(S("livingroom", [A("grandma", 380, emotion="laugh", hat="straw", z=4), A("grandpa", 700, emotion="laugh", pose="cheer", z=4)], [], MED(540, 950, 1.3), fx=["confetti"]), cut="tout")],
    # 26 Des années plus tard, la rentrée de tes enfants tombe le 2.
    [cuisine([A("toi_adulte", 540, 1450, emotion="neutral", z=3), A("enfant1", 380, 1500, emotion="happy", hold="bag", z=6), A("enfant2", 700, 1500, emotion="happy", z=6)]),
     dict(cuisine([A("toi_adulte", 540, 1450, emotion="sleep", z=3), A("enfant1", 380, 1500, emotion="joy", z=6), A("enfant2", 700, 1500, emotion="joy", z=6)]), cut="tombe")],
    # 27 Tu cours partout.
    [cuisine([A("toi_adulte", 540, 1450, emotion="determined", action="run", pose="hold", hold={"kind": "book", "scale": 1.3})])],
    # 28 Le soir, devant ton gâteau, tu signes leur cahier de liaison, et tu t'entends dire : « Comme ça, c'est fait. »
    [cuisine([A("toi_adulte", 540, 1450, emotion="neutral", z=3)], [P("cake", 300, 1350, scale=0.5, z=9), P("cahier", 700, 1330, scale=0.6, rot=80, z=9)], time="night", c=MED(540, 1000, 1.5)),
     dict(cuisine([A("toi_adulte", 540, 1450, emotion="neutral", pose="hold", hold={"kind": "cahier", "signed": True, "scale": 0.8}, z=3)], [P("cake", 300, 1350, scale=0.5, z=9)], time="night", c=MED(540, 1000, 1.5)), cut="tu"),
     dict(cuisine([A("toi_adulte", 540, 1450, emotion="smirk", talk=True, pose="hold", hold={"kind": "cahier", "signed": True, "scale": 0.8}, z=3)], [P("cake", 300, 1350, scale=0.5, z=9)], time="night", c=CU(540, 800, 1.9)), cut="comme")],
    # 29 Et toi, ton anniversaire, c'est le combien ?
    [cuisine([A("toi_adulte", 540, 1450, emotion="happy", z=3)], [P("cake", 360, 1350, scale=0.5, z=9)], time="night", c=MED(540, 1000, 1.4))],
]}
write(os.path.dirname(os.path.abspath(__file__)), D)
