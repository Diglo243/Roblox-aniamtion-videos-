"""« Pourquoi c'est horrible de naître en août ? » — shot-for-shot adaptation of the reference
(flat-cartoon TikTok) in the channel's Roblox 3D style. "Toi" is Lila at every age; Papa Bruno,
Maman Sofia and Mamie Rose play the family. Timing comes from input/captions.tsv (exact captions).
python3 projects/aout/direction.py -> direction.json"""
import json
import math
import os

HERE = os.path.dirname(os.path.abspath(__file__))
BRAND = json.load(open(os.path.join(HERE, "..", "..", "assets", "brand", "cast.json"), encoding="utf-8"))


def P(frm, to, look, fov=46, look_to=None, **k):
    c = {"type": "path", "from": frm, "to": to, "look": look, "fov": fov}
    if look_to:
        c["lookTo"] = look_to
    c.update(k)
    return c


def FR(t, W, az=90.0, pitch=8.0, fov=46, ratio=0.6, push=0.08):
    """camera framing a subject of width W; az: direction towards the camera (90 = +z)"""
    d = W / (ratio * 2 * math.tan(math.radians(fov / 2)) * 0.5625)
    a, p = math.radians(az), math.radians(pitch)
    v = [-math.cos(p) * math.cos(a), math.sin(p), math.cos(p) * math.sin(a)]
    return P([round(t[i] + v[i] * d, 2) for i in range(3)], [round(t[i] + v[i] * d * (1 - push), 2) for i in range(3)], list(t), fov)


def HEAD(x, z, sc=1.0, fl=0.0, **k):
    return FR([x, 4.63 * sc + fl, z], 1.85 * sc, ratio=k.pop("ratio", 0.6), fov=k.pop("fov", 42), **k)


def BODY(x, z, sc=1.0, fl=0.0, **k):
    h = 5.25 * sc
    return FR([x, fl + h * 0.5, z], max(3.4 * sc, h * 0.5), ratio=k.pop("ratio", 0.55), **k)


def TOP(x, z, h=26, fov=40, push=0.12, ry=0.0):
    """straight top-down view (picture 'up' = -z)"""
    return P([x, h, z + 1.2], [x, h * (1 - push), z + 1.2 * (1 - push)], [x, 0, z], fov)


def A(id, action="idle", **k):
    return dict(id=id, action=action, **k)


def S(env, actors=(), camera=None, **k):
    d = dict(env=env, actors=list(actors), camera=camera or {"type": "medium"})
    d.update(k)
    return d


def sfx(name, at=0, gain=None):
    e = {"name": name, "at": at}
    if gain is not None:
        e["gain"] = gain
    return e


POP = lambda at=0.1: sfx("pop", at, -24)
WHOOSH = lambda at=0.0: sfx("whoosh", at, -27)

# --------------------------------------------------------------------------- sets
MAT = dict(envOpts={"date": ["12", "AOÛT"], "dateColor": "#ff7a1a", "blanket": "#ff9a3c"})
MATN = dict(envOpts={"date": ["12", "AOÛT"], "dateColor": "#ff7a1a", "blanket": "#ff9a3c", "windowNight": True}, time="night")
BABY = A("toi_bebe", "sit", pos=[-2.6, -0.2], emotion="sleep")
BABY_CU = P([-2.6, 5.0, 7.6], [-2.6, 5.0, 7.1], [-2.6, 4.5, 0], 40)          # the baby behind the date card
MAT_WIDE = P([0.5, 6.2, 23], [0.5, 6.0, 21.5], [0.5, 4.6, 0], 46)
WIN = dict(envOpts={"street": True, "meteors": 0}, time="night")
WIN_CAM = P([0, 9.5, 27], [0, 9.8, 25], [0, 12, 0], 50)
SKY_CAM = P([0, 9, 24], [0, 9, 23], [0, 40, -100], 52, look_to=[0, 55, -100])
DRIVE = dict(envOpts={"van": True, "open": True, "gear": True}, time="day")
DRIVE_WIDE = P([-3, 7, 30], [-3, 7, 28], [-4, 5, 0], 50)
PARTY = dict(envOpts={"date": ["12", "AOÛT"], "carpet": False, "balloons": [-12, 4], "gifts": [8, 4]})
POOL = dict(envOpts={"table": True, "candles": 9})
TERR = dict(time="night")
TOWELS_T = [[0, 2, 0, "#2e5fb8"], [-8, 3, 0.6, "#e26d5a"], [8, 3, -0.6, "#3fa06a"], [-4.5, 12, 0, "#2e5fb8"], [4.5, 12, 0, "#2e5fb8"]]
TOWELS = [[-4.5, 12, 0, "#2e5fb8"], [4.5, 12, 0, "#2e5fb8"], [0, 2, 0, "#2e5fb8"], [-8, 3, 0.6, "#e26d5a"], [8, 3, -0.6, "#3fa06a"]]

sentences = [
    # 0 Pourquoi c'est horrible de naître en août ?          ref: baby close-up (12 AOÛT card) / father at the bassinet with the suitcase
    [S("maternity", [BABY], BABY_CU, **MAT, w=1.0),
     S("maternity", [BABY, A("papa_bruno", "idle", pos=[1.6, 0.9], prop="trolley", facing=-0.25)], MAT_WIDE, **MAT, cut="naître", w=1.3)],
    # 1 Tu nais le douze août, en plein mois des départs.     ref: baby close-up (eyes open) / night window, cars leaving
    [S("maternity", [A("toi_bebe", "sit", pos=[-2.6, -0.2], emotion="smug")], BABY_CU, **MAT, w=1.0),
     S("night_window", [], WIN_CAM, **WIN, cut="en", w=1.4, sfx=[sfx("engine", 0.1, -30)])],
    # 2 Ton père débarque à la maternité en tongs, avec la valise des vacances.   ref: wide / legs + suitcase + buoy
    [S("maternity", [BABY, A("papa_bruno", "walk", pos=[3.5, 1.2], dir=-0.9, speed=0.6, prop="trolley")], MAT_WIDE, **MAT, w=1.6),
     S("maternity", [A("papa_bruno", "idle", pos=[1.6, 0.9], prop="trolley", facing=-0.1)], P([1.6, 2.4, 12.5], [1.6, 2.4, 12.0], [1.6, 2.2, 0.9], 42),
       worldProps=[{"kind": "buoy", "pos": [3.8, 0.6], "y": 1.3, "rx": 0, "color": "#ffd23f"}], **MAT, cut="avec", w=1.6)],
    # 3 Il te regarde, puis la valise : On part quand même le quatorze ?
    [S("maternity", [BABY, A("papa_bruno", "look_down", pos=[1.7, 0.9], prop="trolley", facing=-0.5)], P([-0.6, 5.8, 15], [-0.6, 5.8, 14], [-0.6, 5.0, 0], 44), **MAT, w=1.6),
     S("maternity", [BABY, A("papa_bruno", "talk", pos=[1.7, 0.9], prop="trolley", facing=-0.2, emotion="happy")], P([-0.6, 6.2, 13], [-0.6, 6.2, 12], [-0.2, 5.6, 0], 44), **MAT, cut="on", w=1.6)],
    # 4 Il la range sous ton berceau.
    [S("maternity", [BABY, A("papa_bruno", "kneel", pos=[0.4, 1.6], facing=-0.7, prop="trolley")], MAT_WIDE, **MAT)],
    # 5 Dehors, cette nuit-là, il pleut des étoiles filantes.  ref: window, then tilt up to the shooting stars
    [S("night_window", [], WIN_CAM, envOpts={"meteors": 3}, time="night", w=1.4),
     S("night_window", [], SKY_CAM, envOpts={"meteors": 5, "period": 1.6}, time="night", cut="il", w=1.3, sfx=[sfx("sparkle", 0.3, -26)])],
    # 6 Tes parents ne lèvent pas les yeux.                     ref: mother + father busy with a map, baby between them
    [S("maternity", [A("toi_bebe", "sit", pos=[-2.6, -0.2], emotion="neutral"), A("maman_sofia", "look_down", pos=[-5.9, 1.2], prop="phone", facing=0.3),
                     A("papa_bruno", "look_down", pos=[1.8, 0.9], prop="paper_a", facing=-0.3)], P([-2.2, 6, 23], [-2.2, 6, 22], [-2.2, 4.4, 0], 50), **MATN)],
    # 7 Ton père part chaque année le quatorze, veille du quinze août.   ref: father + kid in front of the packed van / neighbours
    [S("driveway", [A("papa_bruno", "idle", pos=[-4, 4], facing=0, prop="trolley"), A("toi_6", "idle", pos=[-1.2, 4.6], facing=-0.2)], DRIVE_WIDE, **DRIVE, w=1.7),
     S("town_street", [], P([0, 6, 22], [0, 6, 21], [0, 4.5, 0], 50), crowd=[dict(n=3, area=[-4, -1, 4, 1], action=["idle", "wave"], facing=0, spread=0.3)], cut="veille", w=1.0)],
    # 8 Sa phrase : Presque un Français sur deux part en août.
    [S("driveway", [A("papa_bruno", "talk", pos=[-4, 4], facing=0, emotion="happy")], BODY(-4, 4, az=88, ratio=0.5), **DRIVE, w=1.6),
     S("driveway", [A("papa_bruno", "point", pos=[-4, 4], facing=0.3, emotion="smug")], HEAD(-4, 4, sc=1.05, az=85, ratio=0.45), **DRIVE, cut="sur", w=1.0)],
    # 9 On va pas rester dans l'autre moitié.
    [S("driveway", [A("papa_bruno", "talk", pos=[-4, 4], facing=0, emotion="happy"), A("toi_6", "idle", pos=[-1.2, 4.6], facing=-0.2, emotion="sad")], DRIVE_WIDE, **DRIVE)],
    # 10 À six ans, pour que tes copains soient là, ta fête a lieu fin juin.   ref: party table / balloons + gift bags
    [S("party_room", [A("toi_6", "sit", pos=[-2, -0.5], emotion="happy"), A("copain_a", "sit", pos=[2, -0.5], scale=0.72), A("copine_b", "sit", pos=[5, -0.5], scale=0.72),
                      A("maman_sofia", "idle", pos=[-7, -1.5], facing=0.5, emotion="happy")], P([0, 6.5, 19], [0, 6.5, 17.5], [0, 4.0, 0], 48), **PARTY, w=1.6),
     S("party_room", [], P([-4, 8.6, 4], [-4, 8.6, 3], [-4, 8.6, -12], 40), worldProps=[{"kind": "calendar", "pos": [-4, -12.2], "y": 6.5, "month": "JUIN", "day": 28, "startDow": 0}],
       envOpts={"date": ["28", "JUIN"], "balloons": [-4, 5], "gifts": [3, 4], "table": True, "cake": False}, cut="ta", w=1.2)],
    # 11 Tu souffles six bougies sans avoir six ans.            ref: close-up behind the cake
    [S("party_room", [A("toi_6", "idle", pos=[0, -5.4], float=2.9, emotion="happy")], P([0, 6.6, 6.5], [0, 6.6, 6.0], [0, 6.0, -4], 42),
       envOpts={"date": ["28", "JUIN"], "blowAt": 0.55, "candles": 6, "tableZ": -2.5}, noSplit=True)],
    # 12 En CE2, c'est chez ta grand-mère, au bord de sa piscine.
    [S("pool_garden", [A("mamie_rose", "idle", pos=[-3, -4.5], float=1.4, emotion="happy"), A("toi_8", "idle", pos=[0, -4.5], float=1.4, emotion="neutral"),
                       A("vieux_a", "idle", pos=[3, -4.5], float=1.4), A("vieille_b", "idle", pos=[-6, -4.5], float=1.4)], P([0, 7, 17], [0, 7, 16], [0, 5.8, -4], 48), **POOL)],
    # 13 Le plus jeune invité, après toi, est à la retraite.
    [S("pool_garden", [A("mamie_rose", "idle", pos=[-3, -4.5], float=1.4, emotion="happy"), A("toi_8", "idle", pos=[0, -4.5], float=1.4, emotion="sad"),
                       A("vieux_a", "idle", pos=[3, -4.5], float=1.4, emotion="happy"), A("vieille_b", "idle", pos=[-6, -4.5], float=1.4)], FR([-1.5, 6.3, -4.5], 9, az=92, pitch=6, ratio=0.85), **POOL)],
    # 14 Ta grand-mère : Tu vois, t'as plein d'amis.
    [S("pool_garden", [A("mamie_rose", "talk", pos=[-3, -4.5], float=1.4, emotion="happy", facing=0.4), A("toi_8", "idle", pos=[0, -4.5], float=1.4, emotion="neutral")],
       FR([-1.5, 6.6, -4.5], 6, az=90, pitch=6, ratio=0.8), **POOL)],
    # 15 En troisième, tu invites quatorze personnes.          ref: phone, contacts ticking to 14
    [S("phone_hand", [], P([0, 7, 28], [0, 7, 26.5], [0, 6.5, 0], 46), envOpts={"mode": "contacts", "count": 14, "at": [0.1, 0.85], "room": "#cfe6e0"}, sfx=[POP(0.3), POP(0.8)])],
    # 16 Cinq viennent, et vous dansez quand même.
    [S("party_room", [A("toi_14", "dance", pos=[0, 2], emotion="happy"), A("pote_a", "dance", pos=[-3.5, 1.5], scale=0.9), A("pote_b", "idle", pos=[3.5, 1.5], scale=0.9),
                      A("pote_c", "dance", pos=[-6.5, 0.5], scale=0.9), A("pote_d", "idle", pos=[6.5, 0.5], scale=0.9)], P([0, 6, 26], [0, 6, 24], [0, 4, 0], 48),
       envOpts={"table": False, "balloons": [-12, -6]}, w=1.0),
     S("party_room", [A("toi_14", "dance", pos=[0, 2], emotion="joy"), A("pote_a", "jump", pos=[-3.5, 1.5], scale=0.9), A("pote_b", "dance", pos=[3.5, 1.5], scale=0.9),
                      A("pote_c", "celebrate", pos=[-6.5, 0.5], scale=0.9), A("pote_d", "dance", pos=[6.5, 0.5], scale=0.9)], P([0, 5, 20], [0, 5, 19], [0, 4, 0], 48),
       envOpts={"table": False, "balloons": [-12, -6]}, cut="quand", w=0.8, sfx=[sfx("cheer", 0, -30)])],
    # 17 Les neuf autres t'écrivent le lendemain.
    [S("phone_hand", [], P([0, 7, 28], [0, 7, 26.5], [0, 6.5, 0], 46), envOpts={"mode": "chat", "room": "#cfe6e0", "lines": ["Joyeux anniv !", "Bon anniv ma belle 🎉", "JOYEUX ANNIVERSAIRE", "Dsl j'étais pas là", "Bon anniv (en retard)"]}, sfx=[POP(0.2), POP(0.6), POP(1.0)])],
    # 18 Au lycée, tu fêtes le 31, pour avoir tes potes.         ref: you serve, friends on the couch
    [S("party_room", [A("toi", "give", pos=[-4.5, 3], facing=0.6, prop="cake", emotion="happy"), A("pote_a", "sit", pos=[0, -6]), A("pote_b", "sit", pos=[3.5, -6]), A("pote_c", "sit", pos=[-3.5, -6])],
       P([-2, 6.5, 22], [-2, 6.5, 20.5], [-1, 4.2, -3], 48), envOpts={"table": False, "couch": [0, -7], "date": ["31", "AOÛT"], "lamp": True}, time="night")],
    # 19 Ils ont la flemme.
    [S("party_room", [A("pote_a", "sit_sad", pos=[0, -6], emotion="tired"), A("pote_b", "sit_sad", pos=[3.5, -6], emotion="tired"), A("pote_c", "sit_sad", pos=[-3.5, -6], emotion="sleep")],
       FR([0, 5.0, -5.8], 10, az=90, pitch=5, ratio=0.85), envOpts={"table": False, "couch": [0, -7], "lamp": True}, time="night")],
    # 20 Même ta grand-mère : Je viendrai pour la rentrée de ta cousine.
    [S("pool_garden", [A("mamie_rose", "idle", pos=[0, 2], prop="phone", emotion="neutral")], P([0, 6, 16], [0, 6, 15], [0, 4.5, 2], 46), envOpts={"table": False, "deckchair": [0, 2]}, w=1.0),
     S("pool_garden", [A("mamie_rose", "sit_talk", pos=[0, 2], prop="phone", emotion="happy")], P([0, 6.5, 10.5], [0, 6.5, 10], [0, 5.6, 2], 42), envOpts={"table": False, "deckchair": [0, 2]}, cut="pour", w=1.2)],
    # 21 C'est plus important.
    [S("party_room", [A("toi", "phone", pos=[0, 0], prop="phone", emotion="sad")], HEAD(0, 0, ratio=0.4, az=88), envOpts={"table": False, "couch": [0, -7], "lamp": True}, time="night")],
    # 22 Elle t'envoie un vocal, chanté faux.
    [S("phone_hand", [], P([0, 7, 28], [0, 7, 26.5], [0, 6.5, 0], 46), envOpts={"mode": "vocal", "room": "#cfe6e0", "notes": True}, sfx=[POP(0.15)])],
    # 23 Le 26 décembre, c'est l'anniversaire de ton père.    ref: the whole family around the father's cake (Christmas carpet)
    [S("party_room", [A("papa_bruno", "sit", pos=[0, -4.6], emotion="joy"), A("mamie_rose", "idle", pos=[-5, -5], emotion="happy"), A("maman_sofia", "idle", pos=[4, -5], emotion="happy"),
                      A("oncle", "idle", pos=[-2.5, -6]), A("tante", "idle", pos=[2.5, -6])], P([0, 7.5, 15], [0, 7.5, 14], [0, 5.4, -4], 48),
       envOpts={"carpet": True, "date": ["26", "DÉC."], "dateColor": "#c62828", "tableZ": -1.5, "cloth": "white", "candles": 5}, time="night", w=1.0),
     S("party_room", [A("papa_bruno", "sit", pos=[0, -4.6], emotion="joy"), A("mamie_rose", "idle", pos=[-5, -5], emotion="happy"), A("maman_sofia", "idle", pos=[4, -5], emotion="happy")],
       P([0, 7, 11], [0, 7, 10.3], [0, 5.6, -4], 46), envOpts={"carpet": True, "date": ["26", "DÉC."], "dateColor": "#c62828", "tableZ": -1.5, "cloth": "white", "candles": 5}, time="night", cut="l'anniversaire", w=1.3)],
    # 24 À 17 ans, tu poses une valise devant son gâteau.
    [S("party_room", [A("papa_bruno", "sit", pos=[0, -4.6], emotion="happy"), A("maman_sofia", "idle", pos=[4, -5]), A("toi", "idle", pos=[3, 1], prop="trolley", facing=-0.4)],
       P([1.5, 8.5, 19], [1.5, 8.5, 17.5], [1.5, 5.0, -3], 48), envOpts={"carpet": True, "date": ["26", "DÉC."], "dateColor": "#c62828", "tableZ": -1.5, "cloth": "white", "candles": 5}, time="night", w=1.2),
     S("party_room", [A("toi", "idle", pos=[1.2, 0.8], prop="trolley", facing=-0.3, emotion="smug")], P([2.2, 4.6, 14], [2.2, 4.6, 13.2], [1.0, 3.8, 0], 44),
       envOpts={"carpet": True, "date": ["26", "DÉC."], "dateColor": "#c62828", "tableZ": -1.5, "cloth": "white", "candles": 5}, time="night", cut="devant", w=1.0)],
    # 25 On part quand même demain ?
    [S("party_room", [A("toi", "talk", pos=[1.2, 0.8], prop="trolley", facing=0, emotion="smug")], HEAD(1.2, 0.8, ratio=0.5),
       envOpts={"carpet": True, "date": ["26", "DÉC."], "dateColor": "#c62828", "tableZ": -1.5, "cloth": "white"}, time="night")],
    # 26 La famille éclate de rire.
    [S("party_room", [A("papa_bruno", "sit", pos=[0, -4.6], emotion="neutral"), A("mamie_rose", "laugh", pos=[-5, -5], emotion="joy"), A("maman_sofia", "laugh", pos=[4, -5], emotion="joy"),
                      A("oncle", "laugh", pos=[-2.5, -6], emotion="joy"), A("tante", "laugh", pos=[2.5, -6], emotion="joy"), A("toi", "laugh", pos=[6.5, -2], emotion="joy", prop="trolley")],
       P([0, 7.5, 15], [0, 7.5, 14], [0, 5.4, -4], 48), envOpts={"carpet": True, "date": ["26", "DÉC."], "dateColor": "#c62828", "tableZ": -1.5, "cloth": "white", "candles": 5}, time="night", sfx=[sfx("laugh", 0.1, -26)])],
    # 27 Lui, un peu moins.
    [S("party_room", [A("papa_bruno", "sit", pos=[0, -4.6], emotion="sad"), A("maman_sofia", "laugh", pos=[4, -5], emotion="joy")], FR([0.6, 4.9, -4.6], 3.6, az=84, pitch=16, fov=42, ratio=0.6),
       envOpts={"carpet": True, "date": ["26", "DÉC."], "dateColor": "#c62828", "tableZ": -1.5, "cloth": "white", "candles": 5}, time="night")],
    # 28 À 18 ans, même tes parents partent avant le douze, en te laissant le barbecue.
    [S("driveway", [A("papa_bruno", "idle", pos=[-3, 4], prop="trolley", emotion="happy"), A("maman_sofia", "idle", pos=[-6.5, 3.5], emotion="happy"), A("toi", "idle", pos=[1, 5], emotion="sad", facing=-0.3)],
       DRIVE_WIDE, envOpts={"van": True, "open": True, "gear": False, "bbq": True, "bike": True}, w=1.8),
     S("driveway", [A("papa_bruno", "point", pos=[-3, 4], facing=0.6, emotion="happy"), A("toi", "idle", pos=[2, 9], facing=3.14, emotion="sad")], P([3, 6.5, 19], [3, 6.5, 18], [-1, 4.5, 2], 46),
       envOpts={"van": True, "open": True, "gear": False, "bbq": True, "bike": True}, cut="en", w=1.4)],
    # 29 Pourtant, la nuit de ton anniversaire, c'est la plus grosse pluie d'étoiles filantes de l'été.
    [S("terrace_night", [], P([0, 4, 30], [0, 4.5, 28], [0, 22, -60], 54, look_to=[0, 30, -60]), envOpts={"meteors": 12, "period": 1.2, "bbq": True, "lit": False}, **TERR, noSplit=True,
       sfx=[sfx("sparkle", 0.6, -26), sfx("sparkle", 2.2, -26)])],
    # 30 Et pour tous les nés d'août, le ciel en fait tomber presque tout le mois.
    [S("star_town", [], P([0, 22, 40], [0, 26, 38], [0, 18, -60], 56), envOpts={"meteors": 10}, time="night", w=1.0),
     S("star_town", [], P([0, 14, 30], [0, 18, 28], [0, 34, -100], 60), envOpts={"meteors": 14, "period": 1.2}, time="night", cut="le", w=1.6)],
    # 31 Tes potes allument le barbecue, et vous finissez allongés sur la terrasse.
    [S("terrace_night", [A("toi", "idle", pos=[1.2, 0], emotion="happy"), A("pote_a", "idle", pos=[-2.2, -0.6]), A("pote_b", "idle", pos=[4.4, -0.4]), A("pote_c", "idle", pos=[7.2, -1])],
       P([2.5, 6, 21], [2.5, 6, 19.5], [2.5, 4, -2], 46), envOpts={"bbq": True, "lit": True, "bbqX": 4, "bbqZ": 2.5, "meteors": 3}, **TERR, w=1.4),
     S("terrace_night", [A("pote_a", "lie", pos=[-4.5, 2]), A("pote_b", "lie", pos=[4.5, 2]), A("toi", "lie", pos=[0, -8], emotion="happy"), A("pote_c", "lie", pos=[-8, -7]), A("pote_d", "lie", pos=[8, -7])],
       TOP(0, 5, h=34, fov=44), envOpts={"bbq": False, "towels": TOWELS, "plates": [0, 9]}, **TERR, cut="vous", w=1.7)],
    # 32 Ton téléphone vibre : tes parents, une photo floue du ciel.
    [S("phone_hand", [], P([0, 7, 28], [0, 7, 26.5], [0, 6.5, 0], 46), envOpts={"mode": "notif", "title": "Papa & Maman", "text": "📷 Photo", "room": "#ff8a1f", "buzz": True}, w=1.0,
       sfx=[sfx("ding", 0.1, -24)]),
     S("phone_hand", [], P([0, 7, 28], [0, 7, 26.5], [0, 6.5, 0], 46), envOpts={"mode": "photo", "hands": 2, "room": "#1a2550"}, cut="une", w=1.4)],
    # 33 Ici aussi, il en tombe.                               ref: your parents lying on their loungers, far away
    [S("terrace_night", [A("maman_sofia", "lie", pos=[-2.3, 2]), A("papa_bruno", "lie", pos=[2.3, 2])], TOP(0, 3.5, h=22, fov=44),
       envOpts={"bbq": False, "towels": [[-2.3, 6, 0, "#e26d5a"], [2.3, 6, 0, "#2e9e4f"]], "meteors": 2}, **TERR)],
    # 34 Toi : Enfin, on lève les yeux ensemble.
    [S("terrace_night", [A("toi", "lie", pos=[0, -8], prop="phone", emotion="happy"), A("pote_c", "lie", pos=[-8, -7]), A("pote_d", "lie", pos=[8, -7])],
       P([0, 24, 0.2], [0, 15, -0.4], [0, 0, -1.0], 42), envOpts={"bbq": False, "towels": TOWELS_T, "plates": [0, 9]}, **TERR, noSplit=True)],
    # 35 Et toi, c'est le combien ?
    [S("terrace_night", [A("toi", "lie", pos=[0, -8], prop="phone", emotion="happy"), A("pote_c", "lie", pos=[-8, -7]), A("pote_d", "lie", pos=[8, -7])],
       TOP(0, -1.0, h=22, fov=42), envOpts={"bbq": False, "towels": TOWELS_T, "plates": [0, 9]}, **TERR)],
    # 36 Quelqu'un ici est né le même jour ?
    [S("terrace_night", [A("toi", "lie", pos=[0, -8], prop="phone", emotion="joy")], TOP(0, -1.0, h=15, fov=42, push=0.1),
       envOpts={"bbq": False, "towels": TOWELS_T, "plates": [0, 9]}, **TERR, noSplit=True)],
]


def look(base, **over):
    a = json.loads(json.dumps(BRAND[base]["appearance"]))
    a.update(over)
    return a


lila = "lila"
cast = {
    "toi_bebe": {"name": "Toi (bébé)", "gender": "f", "appearance": look(lila, scale=0.55, hair={"style": "bald", "color": "#1b1b1b"}, accessory="none", bow="#ff7a1a",
                                                                       shirt="#ff9a3c", shirtDesign="none", pants="#ff9a3c", dress=False, shoes="#ff9a3c", sleeves="long")},
    "toi_6": {"name": "Toi (6 ans)", "gender": "f", "appearance": look(lila, scale=0.68, accessory="none", shirt="#ff8a1f")},
    "toi_8": {"name": "Toi (CE2)", "gender": "f", "appearance": look(lila, scale=0.74, accessory="none", shirt="#ff8a1f")},
    "toi_14": {"name": "Toi (3e)", "gender": "f", "appearance": look(lila, scale=0.9, shirt="#ff8a1f", shirtDesign="hoodie", sleeves="long", dress=False)},
    "toi": {"name": "Toi", "gender": "f", "appearance": look(lila, shirt="#ff8a1f", shirtDesign="hoodie", sleeves="long", dress=False, pants="#2b4a8b")},
    "papa_bruno": {"name": BRAND["papa_bruno"]["name"], "gender": "m", "appearance": BRAND["papa_bruno"]["appearance"]},
    "maman_sofia": {"name": BRAND["maman_sofia"]["name"], "gender": "f", "appearance": BRAND["maman_sofia"]["appearance"]},
    "mamie_rose": {"name": BRAND["mamie_rose"]["name"], "gender": "f", "appearance": BRAND["mamie_rose"]["appearance"]},
    "copain_a": {"name": "Copain", "gender": "m"}, "copine_b": {"name": "Copine", "gender": "f"},
    "pote_a": {"name": "Pote", "gender": "f"}, "pote_b": {"name": "Pote", "gender": "m"}, "pote_c": {"name": "Pote", "gender": "m"}, "pote_d": {"name": "Pote", "gender": "f"},
    "vieux_a": {"name": "Invité", "gender": "m", "role": "old"}, "vieille_b": {"name": "Invitée", "gender": "f", "role": "old", "appearance": {"gender": "f", "skin": "#f0c9a8", "shirt": "#9fc6e8", "shirtDesign": "cardigan", "trim": "#ffffff",
                  "sleeves": "long", "pants": "#6f7fa8", "dress": True, "shoes": "#5b4a3a", "hair": {"style": "bun", "color": "#c9c9c9"}, "accessory": "glasses", "scale": 0.95}},
    "oncle": {"name": "Oncle", "gender": "m"}, "tante": {"name": "Tante", "gender": "f"},
}
# the voice-over is the reference's own soundtrack (already mixed with its sound design): no extra sfx
for plan in sentences:
    for sh in plan:
        sh.pop("sfx", None)
out = {"cast": cast, "defaults": {"time": "day"}, "max_shot": 2.4, "sentences": sentences}
json.dump(out, open(os.path.join(HERE, "direction.json"), "w"), indent=1, ensure_ascii=False)
json.dump(cast, open(os.path.join(HERE, "cast.json"), "w"), indent=1, ensure_ascii=False)
print(len(sentences), "sentences,", sum(len(p) for p in sentences), "shots")
