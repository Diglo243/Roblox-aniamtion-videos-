"""« Pourquoi c'est horrible de naître en août ? » — adapted shot for shot from the reference (flat 2D engine).
python3 projects/aout/direction.py -> direction.json + style.json"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "director"))
from flat_kit import *  # noqa

ORANGE = "#ff7a1a"
C = cast(
    bebe=baby("#f08a2c"),
    papa=LOOKS["papa"],
    papa_maison=LOOKS["papa"],
    maman=dict(LOOKS["maman"], shirt="#8a2f4a", hair={"style": "bob", "color": "#6b4226"}, hat="bun"),
    toi6=dict(LOOKS["fille"], shirt=ORANGE),
    toi8=dict(LOOKS["fille"], shirt=ORANGE, hair={"style": "ponytail", "color": "#6b4226"}),
    toi15=dict(LOOKS["ado_f"], shirt=ORANGE, hair={"style": "long", "color": "#6b4226"}),
    toi18=dict(LOOKS["ado_f"], shirt=ORANGE, sleeves="short", hair={"style": "bob", "color": "#6b4226"}, hat="bun"),
    mamie=dict(LOOKS["mamie"], shirt="#f3ede0", print="heart"),
    mamie_plage=dict(LOOKS["mamie"], shirt="#f3ede0", hat="straw"),
    vieux1=dict(LOOKS["papy"], hat=None), vieux2=dict(LOOKS["mamie"], shirt="#b7a6e0", hair={"style": "curly", "color": "#c9c3d6"}),
    vieux3=dict(LOOKS["papy"], hat="cap", hatColor="#2f3445", shirt="#ffffff"),
    p1="pote1", p2="pote2", p3="pote3", p4=dict(LOOKS["garcon"], shirt="#ffffff"),
    a1=dict(LOOKS["ado_g"], skin="#7a4a2c", shirt="#3a3f55", hair={"style": "afro", "color": "#1f140c"}),
    a2=dict(LOOKS["ado_g"], shirt="#6c8fb8", glasses=True, hair={"style": "short", "color": "#e0b35a"}),
    a3=dict(LOOKS["ado_f"], skin="#7a4a2c", shirt="#ffd23f", hair={"style": "braid", "color": "#1f140c"}),
    a4=dict(LOOKS["ado_g"], shirt="#f3ede0", hair={"style": "side", "color": "#8a5a2b"}),
    tonton=dict(LOOKS["papy"], hat=None, shirt="#8fa9c9", glasses=True, hair={"style": "bald", "color": "#5a4a3a"}),
)
CARD = {"day": "12", "month": "AOÛT"}
NIGHT_ROOM = dict(envOpts={"night": True, "winX": -60})


def room(*others, baby_emotion="unimpressed", extra=(), cam_=None):
    return baby_room("12", "AOÛT", others=list(others), extra_props=[P("lavender", 160, 690, z=1), P("fan", 980, 1320, z=1)] + list(extra),
                     emotion=baby_emotion, camera=cam_ or WIDE, time="night", **NIGHT_ROOM)


VALISE = P("suitcase", 960, 1490, z=11)
window = S("night_window", fx=[])
street = lambda actors, props=(), c=None: S("driveway", actors, [P("car", 360, 1360, z=2), P("suitcase", 120, 1560, scale=0.7, z=3), P("lifebuoy", 300, 1620, scale=0.7, z=3)] + list(props), c or WIDE)
party_kitchen = lambda actors, props=(), c=None, **k: S("kitchen", actors, [P("table", 540, 1700, w=1000, h=420, stripes="#cfe3f2", z=12)] + list(props), c or WIDE, **k)
pool = lambda actors, c=None, **k: S("pool", actors, [P("table", 540, 1440, w=1100, h=260, check="#e0533b", z=12), P("cake", 540, 1200, scale=0.7, z=13, tiers=1, candles=8, color="#fbf3e6", icing="#f6d2dc")], c or WIDE, envOpts={"poolY": 1440}, **k)
teens = [A("a3", 250, emotion="joy", action="cheer", z=5), A("toi15", 460, emotion="joy", action="cheer", z=6), A("a1", 680, emotion="laugh", action="cheer", z=5), A("a2", 880, emotion="joy", z=4)]
xmas_fam = lambda emo_papa="happy", toi_pose="down", extra=(), c=None: S("livingroom_xmas", [
    A("mamie", 150, emotion="happy", z=4), A("tonton", 360, emotion="happy", z=4), A("papa_maison", 580, emotion=emo_papa, z=5),
    A("toi18", 860, emotion="smirk", pose=toi_pose, z=6)], [P("table", 520, 1520, w=640, h=300, z=10), P("cake", 520, 1230, scale=0.6, z=11, candles=5)] + list(extra), c or WIDE, time="night")
terrace = lambda c=None, phone=False, emo="calm": S("terrace", [
    A("toi18", 540, 1560, emotion=emo, pose="hold", hold=PHONE(scale=0.28, screen="#1c2a5a" if not phone else "#2b3d72"), noShadow=True, z=6),
    A("a1", 160, 380, rot=200, noShadow=True, emotion="calm", z=5), A("a3", 920, 330, rot=160, noShadow=True, emotion="joy", z=5),
    A("a2", 330, 140, rot=180, noShadow=True, emotion="calm", z=5)],
    [P("towel", 540, 1680, w=420, h=1000, z=2), P("plate", 540, 420, z=3), P("plate", 380, 520, scale=0.6, z=3), P("plate", 720, 500, scale=0.6, z=3)],
    c or cam((1.0, 1.06), (540, 1000)), envOpts={"night": True})

D = {"engine": "flat", "max_shot": 0, "cast": C, "sentences": [
    # 1 Pourquoi c'est horrible de naître en août ?
    [baby_hook("12", "AOÛT", emotion="sleep"),
     dict(room(A("papa", 700, emotion="sleep"), extra=[VALISE]), cut="naître")],
    # 2 Tu nais le 12 août, en plein mois des départs.
    [baby_hook("12", "AOÛT", emotion="unimpressed"),
     dict(S("night_window"), cut="en")],
    # 3 Ton père débarque à la maternité en tongs, avec la valise des vacances.
    [room(A("papa", 700, emotion="neutral", action="walk"), extra=[VALISE]),
     dict(room(A("papa", 700, emotion="neutral"), extra=[VALISE], cam_=MED(700, 1150, 1.4)), cut="en"),
     dict(S("maternity", [A("papa", 540, 2100, emotion="neutral", pose="relaxed", handItem={"kind": "suitcase", "x": 0, "y": 360, "scale": 1.2})],
            [P("lifebuoy", 700, 1250, scale=0.8, z=12)], cam((1.6, 1.66), (540, 1250)), time="night", envOpts={"night": True}), cut="avec")],
    # 4 Il te regarde, puis la valise : « On part quand même le 14 ? »
    [room(A("papa", 660, emotion="neutral", tilt=-8), extra=[VALISE], cam_=MED(560, 1000, 1.35)),
     dict(room(A("papa", 660, emotion="neutral", tilt=8), extra=[VALISE], cam_=MED(560, 1000, 1.35)), cut="puis"),
     dict(room(A("papa", 660, emotion="happy", talk=True), extra=[VALISE], cam_=MED(560, 1000, 1.35)), cut="on")],
    # 5 Il la range sous ton berceau.
    [room(A("papa", 620, emotion="happy", pose="hold", hold={"kind": "suitcase", "scale": 0.6}), baby_emotion="annoyed"),
     dict(room(A("papa", 700, emotion="calm"), extra=[P("suitcase", 330, 1430, rot=90, scale=0.55, z=3)], baby_emotion="annoyed"), cut="berceau")],
    # 6 Dehors, cette nuit-là, il pleut des étoiles filantes.
    [S("night_window"), dict(S("night_sky"), cut="il")],
    # 7 Tes parents ne lèvent pas les yeux.
    [room(A("maman", 120, emotion="neutral", pose="hold", hold={"kind": "bag", "scale": 0.6}), A("papa", 760, emotion="neutral", pose="hold", hold={"kind": "map", "scale": 0.5}), cam_=MED(520, 1050, 1.2))],
    # 8 Ton père part chaque année le 14, veille du 15 août.
    [street([A("papa", 640, emotion="happy", pose="relaxed"), A("toi6", 860, emotion="neutral")], c=cam((1.0, 1.05), (540, 1000))),
     dict(street([A("papa", 640, emotion="happy", pose="wave"), A("toi6", 860, emotion="unimpressed")]), cut="veille")],
    # 9 Sa phrase : « Presque un Français sur deux part en août, on va pas rester dans l'autre moitié. »
    [S("driveway", [A("vieux1", 300, emotion="neutral"), A("vieux2", 620, emotion="neutral")], [P("car", 1100, 1360, z=2)]),
     dict(street([A("papa", 640, emotion="happy", talk=True, action="gesture")], c=MED(560, 1000, 1.5)), cut="presque"),
     dict(street([A("papa", 600, emotion="smirk", talk=True, pose="point")], c=CU(560, 740, 2.1)), cut="part"),
     dict(street([A("papa", 640, emotion="happy", talk=True, pose="point"), A("toi6", 860, emotion="unimpressed")]), cut="on")],
    # 10 À 6 ans, pour que tes copains soient là, ta fête a lieu fin juin.
    [party_kitchen([A("maman", 170, emotion="happy", z=4), A("toi6", 420, 1360, emotion="joy", z=5), A("p2", 620, 1360, emotion="happy", z=5), A("p3", 820, 1360, emotion="happy", z=5)],
                   [P("cake", 420, 1290, scale=0.6, z=13, candles=6)], envOpts={"bunting": True}),
     dict(party_kitchen([], [P("cake", 540, 1290, scale=0.6, z=13, out=True), P("balloon", 250, 1800, color="#e0533b", z=14), P("balloon", 540, 1820, color="#ffd23f", z=14), P("balloon", 820, 1800, color="#4fc3f7", z=14)], fx=["confetti"]), cut="ta")],
    # 11 Tu souffles 6 bougies sans avoir 6 ans.
    [party_kitchen([A("toi6", 540, 1300, emotion="surprised", z=5)], [P("cake", 540, 1290, scale=0.75, z=13, candles=6)], c=KID_CU(540, 2.0)),
     dict(party_kitchen([A("toi6", 540, 1300, emotion="unimpressed", z=5)], [P("cake", 540, 1290, scale=0.75, z=13, candles=6, out=True)], c=KID_CU(540, 2.0)), cut="sans")],
    # 12 En CE2, c'est chez ta grand-mère, au bord de sa piscine.
    [pool([A("vieux2", 120, 1300, emotion="happy", z=4), A("mamie", 330, 1300, emotion="happy", z=5), A("toi8", 540, 1300, emotion="neutral", z=6), A("vieux3", 760, 1300, emotion="neutral", z=5), A("vieux1", 960, 1300, emotion="calm", z=4)]),
     dict(pool([A("vieux2", 120, 1300, emotion="happy", z=4), A("mamie", 330, 1300, emotion="happy", z=5), A("toi8", 540, 1300, emotion="neutral", z=6), A("vieux3", 760, 1300, emotion="neutral", z=5), A("vieux1", 960, 1300, emotion="calm", z=4)], c=cam((1.15, 1.2), (540, 1150))), cut="au")],
    # 13 Le plus jeune invité après toi est à la retraite.
    [pool([A("mamie", 300, 1300, emotion="happy", z=5), A("toi8", 540, 1300, emotion="unimpressed", z=6), A("vieux3", 780, 1300, emotion="neutral", z=5)], c=cam((1.4, 1.45), (540, 1050))),
     dict(pool([A("vieux3", 540, 1300, emotion="sleep", z=5)], c=CU(540, 820, 1.9)), cut="à")],
    # 14 Ta grand-mère : « Tu vois, t'as plein d'amis. »
    [pool([A("mamie", 340, 1300, emotion="happy", talk=True, z=5), A("toi8", 600, 1300, emotion="joy", z=6)], c=cam((1.6, 1.65), (470, 960))),
     dict(pool([A("mamie", 340, 1300, emotion="happy", talk=True, pose="hug", z=5), A("toi8", 600, 1300, emotion="unimpressed", z=6)], c=cam((1.9, 1.95), (450, 880))), cut="t'as")],
    # 15 En 3e, tu invites 14 personnes.
    [S("bedroom", [], [ARM((900, 2300), (700, 1500), sleeve=ORANGE, item=PHONE(scale=1.4, lines=["Invités : 0"], dx=-260, dy=-640))]),
     dict(S("bedroom", [], [ARM((900, 2300), (700, 1500), sleeve=ORANGE, item=PHONE(scale=1.4, time="14", lines=["invités"], dx=-260, dy=-640))]), cut="personnes")],
    # 16 5 viennent, et vous dansez quand même.
    [S("livingroom", [A("a3", 200, emotion="happy", z=4), A("toi15", 400, emotion="happy", z=5), A("a1", 600, emotion="neutral", z=4), A("a4", 800, emotion="neutral", z=4)], time="night"),
     dict(S("livingroom", [A("a3", 200, emotion="joy", action="cheer", z=4), A("toi15", 400, emotion="joy", action="cheer", z=5), A("a1", 600, emotion="laugh", action="jump", z=4), A("a4", 800, emotion="joy", action="cheer", z=4)], time="night", fx=["notes"]), cut="et")],
    # 17 Les 9 autres t'écrivent le lendemain.
    [S("plain", [], [ARM((900, 2300), (720, 1500), sleeve=ORANGE, item={"kind": "phone", "scale": 1.4, "dx": -280, "dy": -660, "msgs": [{"t": "joyeux anniv !!"}, {"t": "bon anniv ma belle"}, {"t": "JOYEUX ANNIVERSAIRE"}, {"t": "dsl j'étais pas là"}, {"t": "bon anniv !"}]})], envOpts={"color": "#eef0f3"})],
    # 18 Au lycée, tu fêtes le 31 pour avoir tes potes.
    [S("livingroom", [A("toi15", 260, emotion="happy", pose="hold", hold={"kind": "plate", "food": "#e0533b"}, z=6)], [P("sofa", 680, 1520, z=3)], time="night", envOpts={"bunting": True}),
     dict(S("livingroom", [A("toi15", 260, emotion="happy", z=6), A("a1", 600, 1250, emotion="neutral", sit=True, z=5), A("a2", 800, 1250, emotion="neutral", sit=True, z=5)], [P("sofa", 680, 1520, z=4)], time="night"), cut="pour")],
    # 19 Ils ont la flemme.
    [S("livingroom", [A("a1", 420, 1250, emotion="sleep", sit=True, z=5), A("a2", 680, 1250, emotion="unimpressed", sit=True, pose="phone", handItem=PHONE(scale=0.25), z=5)], [P("sofa", 540, 1520, z=4)], MED(540, 1050, 1.35), time="night", fx=["zzz"])],
    # 20 Même ta grand-mère : « Je viendrai pour la rentrée de ta cousine, c'est plus important. »
    [S("pool", [A("mamie_plage", 540, 1450, emotion="calm", pose="phone", handItem=PHONE(scale=0.25))], [P("deckchair", 540, 1500, z=2)], cam((1.2, 1.24), (540, 1000)), envOpts={"poolY": 1700, "parasol": False}),
     dict(S("pool", [A("mamie_plage", 540, 1450, emotion="happy", talk=True, pose="phone", handItem=PHONE(scale=0.25))], [P("deckchair", 540, 1500, z=2)], CU(540, 780, 1.9), envOpts={"poolY": 1700, "parasol": False}), cut="je"),
     dict(S("livingroom", [A("toi15", 540, emotion="tearful", pose="phone", handItem=PHONE(scale=0.25))], camera=CU(540, 780, 1.9), time="night"), cut="c'est")],
    # 21 Elle t'envoie un vocal chanté faux.
    [S("bedroom", [], [ARM((900, 2300), (700, 1500), sleeve=ORANGE, item=PHONE(scale=1.4, msgs=[{"t": "▶ vocal  0:12"}], dx=-260, dy=-640))]),
     dict(S("bedroom", [], [ARM((900, 2300), (700, 1500), sleeve=ORANGE, item=PHONE(scale=1.4, msgs=[{"t": "▶ vocal  0:12"}], dx=-260, dy=-640))], camera=cam((1.0, 1.0), shake=6), fx=["notes"]), cut="faux")],
    # 22 Le 26 décembre, c'est l'anniversaire de ton père.
    [xmas_fam(), dict(xmas_fam(emo_papa="joy", c=cam((1.3, 1.35), (560, 1000))), cut="c'est")],
    # 23 À 17 ans, tu poses une valise devant son gâteau : « On part quand même demain ? »
    [xmas_fam(toi_pose="hold", extra=[]),
     dict(xmas_fam(extra=[P("suitcase", 700, 1360, scale=0.7, z=12)], c=cam((1.5, 1.55), (600, 950))), cut="tu"),
     dict(xmas_fam(emo_papa="unimpressed", extra=[P("suitcase", 700, 1360, scale=0.7, z=12)], c=cam((1.8, 1.85), (650, 850))), cut="on")],
    # 24 La famille éclate de rire.
    [S("livingroom_xmas", [A("mamie", 150, emotion="laugh", action="shake", z=4), A("tonton", 360, emotion="laugh", action="shake", z=4), A("papa_maison", 580, emotion="unimpressed", z=5), A("toi18", 860, emotion="laugh", action="shake", z=6)],
       [P("table", 520, 1520, w=640, h=300, z=10), P("suitcase", 520, 1360, scale=0.7, z=12)], time="night")],
    # 25 Lui, un peu moins.
    [S("livingroom_xmas", [A("papa_maison", 540, emotion="annoyed")], [P("table", 520, 1600, w=700, h=300, z=10), P("suitcase", 640, 1440, scale=0.7, z=12)], CU(540, 760, 1.8), time="night")],
    # 26 À 18 ans, même tes parents partent avant le 12, en te laissant le barbecue.
    [street([A("maman", 860, emotion="happy", z=5), A("papa", 640, emotion="happy", pose="wave", z=6), A("toi18", 420, emotion="unimpressed", z=7)], [P("barbecue", 980, 1560, z=8)]),
     dict(street([A("papa", 640, emotion="happy", pose="wave")], [P("barbecue", 980, 1560, z=8)], c=MED(620, 1000, 1.4)), cut="partent"),
     dict(street([A("papa", 640, emotion="calm", pose="point")], [P("barbecue", 920, 1560, z=8)], c=MED(700, 1050, 1.3)), cut="en")],
    # 27 Pourtant, la nuit de ton anniversaire, c'est la plus grosse pluie d'étoiles filantes de l'été.
    [S("backyard_night", [], [P("barbecue", 800, 1500)]), dict(S("night_sky", fx=["sparkle"]), cut="c'est"), dict(S("night_town"), cut="filantes")],
    # 28 Et pour tous les nés d'août, le ciel en fait tomber presque tout le mois.
    [S("night_town"), dict(S("night_sky"), cut="le"), dict(S("night_town", camera=cam((1.1, 1.15), (540, 1100))), cut="presque")],
    # 29 Tes potes allument le barbecue, et vous finissez allongés sur la terrasse.
    [S("backyard_night", [A("a3", 220, emotion="joy", z=5), A("toi18", 440, emotion="joy", z=6), A("a2", 660, emotion="happy", z=5)], [P("barbecue", 880, 1500, lit=True, z=7)]),
     dict(terrace(), cut="et")],
    # 30 Téléphone vibre.
    [S("plain", [], [ARM((300, 2400), (540, 1750), sleeve=ORANGE, thick=160, item=PHONE(scale=1.5, dx=0, dy=-700, screen="#11182e"))], cam((1.0, 1.0), shake=5), envOpts={"color": "#f39a3c", "dots": False})],
    # 31 Tes parents, une photo floue du ciel : « Ici aussi, il en tombe. »
    [S("night_sky", [], [ARM((200, 2400), (330, 1500), sleeve="#f0c29a", thick=150), ARM((880, 2400), (750, 1500), sleeve="#f0c29a", thick=150), P("phone", 540, 1050, scale=0.9, z=19, screen="#11182e")]),
     dict(S("night_sky", [], [ARM((200, 2400), (330, 1500), sleeve="#f0c29a", thick=150), ARM((880, 2400), (750, 1500), sleeve="#f0c29a", thick=150), P("phone", 540, 1050, scale=0.9, z=19, screen="#3a4f8f", lines=["✦  ✦", "photo floue"])]), cut="floue"),
     dict(S("terrace", [A("maman", 420, 1500, emotion="happy", noShadow=True), A("papa", 660, 1500, emotion="happy", noShadow=True, pose="hold", hold=PHONE(scale=0.25))], [P("towel", 540, 1640, w=640, h=1050, z=2, color="#7bd389")], envOpts={"night": True}), cut="ici")],
    # 32 Toi : « Enfin, on lève les yeux ensemble. »
    [terrace(phone=True, emo="happy"), dict(terrace(phone=True, emo="joy", c=cam((1.5, 1.55), (540, 1150))), cut="on")],
    # 33 Et toi, c'est le combien ?
    [terrace(phone=True, emo="happy", c=cam((1.2, 1.25), (540, 1100)))],
    # 34 Quelqu'un ici est né le même jour ?
    [terrace(phone=True, emo="joy", c=cam((1.6, 1.66), (540, 1150)))],
]}
write(os.path.dirname(os.path.abspath(__file__)), D)
