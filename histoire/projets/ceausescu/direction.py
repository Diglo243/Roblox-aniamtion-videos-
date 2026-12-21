# « Ceaușescu » — direction plan par plan, calée sur la voix off ElevenLabs (input/voiceover.mp3).
# Mise en page (retours du client) : sous-titres petits à y = 1300 (au-dessus de l'interface TikTok), LIFT remonte la scène,
# personnages grands, pieds au-dessus des sous-titres, étiquettes sous l'en-tête ; pas de musique ; effets très en dessous de la voix.
# Exécution du 25 décembre 1989 : jamais montrée (salle vide, tampon, fondu au noir).
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from cast import CAST  # noqa: E402

SERIES = "ROULETTE DE L'HISTOIRE · CEAUȘESCU"
LANG = "fr"
MUSIC = {"off": True}
SFX_GAIN_DB = -14
CAP_STYLE = {"size": 66, "y": 1300}
LIFT = 240
RED = ["Nicolae", "Ceaușescu", "Roumanie", "cuit", "Parti", "communiste", "pouvoir", "culte", "partout", "Securitate", "surveille",
       "informateurs", "1980", "dette", "d'austérité", "rationnée", "limitée", "chauffage", "froid", "l'énergie", "queue", "repas",
       "prive", "palais", "Parlement", "colère", "Timișoara", "manifestations", "fuir", "arrêté", "exécutés", "expéditif",
       "vingt-quatre", "s'effondre", "dictature"]

GY = 1460
EXTRAS = ["voisin", "grandmere", "manif1"]


def A(id, x, y=GY, s=1.4, **kw):
    d = dict(id=id, x=x, y=y, s=s); d.update(kw); return d


def cam(z0=1.0, z1=1.05, x0=0, x1=0, y0=0, y1=0, **kw):
    d = {"from": {"z": z0, "x": x0, "y": y0}, "to": {"z": z1, "x": x1, "y": y1}}; d.update(kw); return d


def label(text, t0=0.2, y=335, red=False, size=26, **kw):
    d = dict(type="label", text=text, x=540, y=y, size=size, t0=t0, red=red); d.update(kw); return d


def card(title, sub, x=540, w=460, y=690, **kw):
    d = dict(type="card", x=x, y=y, w=w, h=100, title=title, sub=sub); d.update(kw); return d


SHOTS = [
    # ------------------------------------------------------------ intro
    dict(at="L'un de ces", bg="roulette", noHeader=True, handheld=False, cam=cam(1.0, 1.03),
         roulette=dict(noDots=True, cards=["anon1", "ceau", "anon2", "anon3", "anon4"], winner=1, name="CEAUȘESCU", spin="@lequel:end", turns=2)),
    dict(at="Nicolae Ceaușescu", bg="red", noHeader=True, trans="glitch", cam=cam(1.0, 1.04),
         reveal=dict(id="ceau", name="CEAUȘESCU", first="NICOLAE", last="CEAUȘESCU", **{"from": "EN ROUMANIE"}, lock=0.5, flag="romania", y=1210, s=1.15, flagY=170, nameY=370)),
    dict(at="Tu es absolument", date="1965", place="ROUMANIE", bg="flat_ro", bgOpts={"night": False}, trans="punch", cam=cam(1.0, 1.1),
         actors=[A("toi", 540, s=1.5, face="worried", action="idle", acts=[["@cuit", {"face": "shocked", "action": "hands_head"}]])],
         fx=[dict(type="shake", t="@cuit", d=0.3, amp=6)], sfx=[["@cuit", "hit", -22]]),
    # ------------------------------------------------------------ 1965
    dict(at="Bucarest", date="1965", place="BUCAREST", bg="bucharest", bgOpts={"flag": "romania"}, trans="whip",
         cam=cam(1.0, 1.0, y0=-260, y1=0, ease="out3"),
         actors=[A("voisin", 200, 1440, 0.75, path=[[0, 100, 1440], [2.4, 380, 1440]]), A("grandmere", 880, 1440, 0.72, path=[[0, 980, 1440], [2.4, 720, 1440]])]),
    dict(at="Tu vis avec", bg="flat_ro", bgOpts={"night": False}, trans="punch", cam=cam(1.0, 1.05),
         actors=[A("femme", 230, s=1.3, face="happy", action="wave", acts=[[0.8, {"action": "idle"}]]), A("toi", 540, s=1.45, face="happy", action="idle"), A("fils", 850, s=1.35, face="joy", action="cheer")],
         props=[dict(type="reticle", x=540, y=GY - 1.45 * 430, w=1.45 * 290, h=1.45 * 290, label="TOI", t0=0.1)]),
    dict(at="lorsque Ceaușescu", date="MARS 1965", place="BUCAREST", bg="bucharest", bgOpts={"flag": "romania"}, trans="flash", cam=cam(1.0, 1.06, y0=40, y1=40),
         actors=[A("ceau", 540, 1360, 1.15, face="smug", action="wave", acts=[["@communiste", {"action": "fist", "face": "joy"}]])],
         props=[dict(type="crowdBacks", y=1400, rows=2, dy=70, agitate=True, colors=["#3a3532", "#4a4440", "#5a5048"])],
         overlay=[label("CHEF DU PARTI COMMUNISTE", "@tête", red=True)]),
    dict(at="Au fil des années", date="1965 – 1974", place="ROUMANIE", bg="red", bgOpts={"c1": "#5a0e10", "c2": "#6e1416"}, trans="whip", cam=cam(1.0, 1.06),
         actors=[A("ceau", 540, s=1.3, face="smug", action="hold_up", acts=[["@mains", {"action": "fist", "face": "evil"}]])],
         props=[dict(type="card", x=210, y=900, w=280, h=100, title="PARTI", t0="@concentre"), dict(type="card", x=870, y=1010, w=280, h=100, title="ÉTAT", t0="@pouvoir"),
                dict(type="card", x=210, y=1130, w=280, h=100, title="ARMÉE", t0="@entre")],
         sfx=[["@concentre", "pop", -20], ["@pouvoir", "pop", -20], ["@entre", "pop", -20]]),
    dict(at="et développe", bg="bucharest", bgOpts={"mural": "ceau_portrait"}, trans="cut", cam=cam(1.0, 1.06),
         actors=[A("femme", 200, s=1.25, face="bored", action="applaud"), A("toi", 880, s=1.3, face="bored", action="applaud")],
         overlay=[label("CULTE DE LA PERSONNALITÉ", "@culte", red=True)], sfx=[["@culte", "murmur", -24, 2.0]]),
    dict(at="Son visage", bg="desk", trans="drop", cam=cam(1.0, 1.05),
         props=[dict(type="scinteia", id="ceau_portrait", x=540, y=1010, w=620, h=820, t0=0)],
         overlay=[label("PARTOUT", "@partout", red=True)]),
    dict(at="les bâtiments", bg="office", bgOpts={"portrait": "ceau_portrait", "flag": False, "wall": "#5a3a3a"}, trans="cut", cam=cam(1.0, 1.06),
         actors=[A("milicien", 300, s=1.35, face="stern", action="salute"), A("vendeuse", 780, s=1.3, face="bored", action="idle", turn=-0.3, lookY=-0.6)]),
    dict(at="et les cérémonies", bg="bucharest", bgOpts={"mural": "ceau_portrait", "flag": "romania"}, trans="cut", cam=cam(1.04, 1.0, ease="out3"),
         props=[dict(type="crowdBacks", y=1400, rows=2, dy=70, agitate=True, colors=["#8e1418", "#3a3532", "#e9e4d8"])],
         sfx=[["@cérémonies", "murmur", -24, 2.0]]),
    # ------------------------------------------------------------ Securitate
    dict(at="Mais derrière", date="1965 – 1989", place="ROUMANIE", bg="bucharest", bgOpts={"mural": "ceau_portrait", "grey": True}, trans="fade", cam=cam(1.0, 1.08),
         actors=[A("secu1", 0, s=1.35, path=[[0, 1250], [2.4, 820]], moveAction="walk", face="stern"), A("toi", 260, s=1.35, face="worried", action="idle", acts=[["@politique", {"turn": 0.6, "lookX": 1.0, "face": "scared"}]])],
         fx=[dict(type="darken", t="@police", to=0.25, d=0.6)]),
    dict(at="la Securitate", bg="listening", trans="cut", cam=cam(1.0, 1.06),
         actors=[A("secu2", 300, s=1.35, face="smug", action="phone")],
         props=[dict(type="table", x=720, y=1200, w=420), dict(type="recorder", x=720, y=1200, s=0.8, on=0.2)],
         overlay=[label("SECURITATE", 0.1, red=True)]),
    dict(at="Tu fais attention", bg="flat_ro", bgOpts={"night": True, "tv": "ceau_portrait"}, trans="whip", cam=cam(1.0, 1.06),
         actors=[A("toi", 620, s=1.4, face="worried", action="stop", turn=0.3, lookX=0.6), A("fils", 880, s=1.25, face="neutral", action="talk", talk=True, turn=-0.4)],
         props=[dict(type="bubble", text="CHUT !", x=460, y=620, t0="@dis", size=46)]),
    dict(at="Car les informateurs", bg="bucharest", bgOpts={"night": True}, trans="cut", cam=cam(1.0, 1.06),
         actors=[A("voisin", 360, s=1.4, face="smug", action="write", item="pen"), A("manif3", 820, s=1.3, face="neutral", action="idle", turn=-0.3)],
         props=[dict(type="reticle", x=360, y=GY - 1.4 * 430, w=1.4 * 290, h=1.4 * 290, label="INFORMATEUR ?", t0="@informateurs")]),
    # ------------------------------------------------------------ années 1980
    dict(at="Puis arrivent", date="1980 – 1989", place="ROUMANIE", bg="dark", trans="fade", cam=cam(1.0, 1.04),
         overlay=[dict(type="title", lines=[dict(text="ANNÉES", y=620, size=90, color="#f2ead8"), dict(text="1980", y=760, size=170, color="#ff3b3f", dt=0.3)], t0="@années")]),
    dict(at="Pour rembourser", bg="paper", trans="drop", cam=cam(1.0, 1.04),
         props=[dict(type="doc", x=540, y=1010, w=640, h=820, head="ROUMANIE · ANNÉES 1980", title="DETTE EXTÉRIEURE", titleSize=52,
                     rows=["EXPORTER LA NOURRITURE", "RÉDUIRE LES IMPORTATIONS", "ÉCONOMISER L'ÉNERGIE"], rowSize=32, rowH=78, rowStep=0.25,
                     stamp=dict(text="AUSTÉRITÉ", t0="@d'austérité", rot=-8, size=62, dy=320))]),
    dict(at="La nourriture", bg="paper", trans="cut", cam=cam(1.0, 1.04),
         props=[dict(type="doc", x=540, y=1010, w=640, h=820, head="CARTELĂ", title="RATIONNEMENT", titleSize=56,
                     rows=[["PAIN", "LIMITÉ"], ["HUILE", "LIMITÉ"], ["SUCRE", "LIMITÉ"], ["FARINE", "LIMITÉ"]], rowSize=34, rowH=76, rowStep=0.12)]),
    dict(at="L'électricité", bg="flat_ro", bgOpts={"night": True, "bulb": "@limitée", "candle": True}, trans="cut", cam=cam(1.0, 1.05),
         actors=[A("femme", 300, s=1.35, face="worried", action="idle", lookY=-0.8, acts=[["@limitée", {"face": "sad"}]]), A("toi", 720, s=1.4, face="neutral", action="read", item="paper", acts=[["@limitée", {"action": "shrug", "face": "angry"}]])],
         sfx=[["@limitée", "tick", -20]]),
    dict(at="Le chauffage", date="HIVERS 1980", bg="flat_ro", bgOpts={"night": True, "cold": True, "bulb": 0, "candle": True, "breath": [[355, 790, 0], [590, 760, 0.4], [835, 840, 0.7]]}, trans="cut", cam=cam(1.0, 1.05),
         actors=[A("femme_froid", 300, s=1.3, face="sad", action="tremble"), A("toi_froid", 540, s=1.35, face="sad", action="tremble"), A("fils_froid", 800, s=1.3, face="cry", action="tremble")],
         sfx=[[0, "wind", -22, 2.5]]),
    dict(at="Imagine rentrer", bg="flat_ro", bgOpts={"night": True, "cold": True, "bulb": 0, "candle": True, "breath": [[590, 760, 0]]}, trans="whip", cam=cam(1.0, 1.06),
         actors=[A("toi_froid", 0, s=1.4, path=[[0, 1250], [1.6, 540]], moveAction="walk", face="shocked", action="tremble", acts=[["@supporter", {"face": "sad"}]])],
         overlay=[label("PÉTROLE · GAZ · CHARBON", "@l'énergie", red=True)]),
    dict(at="Dans les magasins", bg="shop_ro", trans="whip", cam=cam(1.0, 1.05),
         actors=[A("vendeuse", 700, s=1.35, face="bored", action="shrug", acts=[["@trouver", {"action": "shrug"}]]), A("grandmere", 300, s=1.3, face="sad", action="idle", turn=0.4, lookX=0.8)],
         overlay=[dict(type="stamp", text="ÉPUISÉ", x=540, y=500, rot=-8, size=60, t0="@difficiles")]),
    dict(at="Tu fais la queue", bg="bucharest", bgOpts={"snow": True, "grey": True}, trans="cut", cam=cam(1.0, 1.05),
         actors=[A("voisin", 150, s=1.2, face="bored", action="idle", turn=0.6), A("grandmere", 360, s=1.2, face="sad", action="idle", turn=0.6), A("femme_froid", 570, s=1.25, face="worried", action="idle", turn=0.6),
                 A("toi_froid", 800, s=1.35, face="worried", action="tremble", turn=0.6, acts=[["@repas", {"action": "shrug", "face": "sad", "turn": 0}]])],
         overlay=[label("FILE D'ATTENTE", "@queue")]),
    dict(at="Et pendant que", bg="flat_ro", bgOpts={"night": True, "cold": True, "bulb": 0, "candle": True}, trans="fade", cam=cam(1.0, 1.05),
         actors=[A("femme_froid", 280, s=1.3, face="sad", action="hold", item="bowl"), A("fils_froid", 780, s=1.3, face="sad", action="hold", item="bowl")]),
    dict(at="le régime poursuit", date="1984 – 1989", place="BUCAREST", bg="bucharest", bgOpts={"grey": True, "palace": False}, trans="whip", cam=cam(1.0, 1.05),
         props=[dict(type="palace", x=540, y=1160, s=0.62, grow=0.1, dur=4.5, cranes=True)],
         overlay=[label("PALAIS DU PARLEMENT", "@palais", red=True)], sfx=[[0.3, "riser", -24, 3.0]]),
    # ------------------------------------------------------------ décembre 1989
    dict(at="En décembre 1989", date="16 DÉCEMBRE 1989", place="TIMIȘOARA", bg="paper", trans="punch", cam=cam(1.0, 1.04),
         props=[dict(type="calendar", x=540, y=860, head="DÉCEMBRE 1989", to=16, size=200, t0=0, w=480, h=540, sub="RÉVOLTE À TIMIȘOARA")]),
    dict(at="la colère éclate", bg="timisoara", trans="flash", cam=cam(1.0, 1.06),
         actors=[A("manif1", 280, s=1.3, face="angry", action="fist"), A("manif2", 560, s=1.25, face="angry", action="cheer"), A("manif3", 840, s=1.3, face="angry", action="fist")],
         overlay=[label("TIMIȘOARA", "@Timișoara", red=True)], sfx=[["@colère", "murmur", -22, 2.0]]),
    dict(at="Les manifestations", date="21 DÉCEMBRE 1989", place="BUCAREST", bg="bucharest", bgOpts={"cc": True, "grey": True}, trans="whip", cam=cam(1.0, 1.05),
         actors=[A("manif1", 230, s=1.25, face="angry", action="fist"), A("toi_froid", 540, s=1.3, face="angry", action="cheer"), A("manif2", 840, s=1.2, face="angry", action="fist")],
         props=[dict(type="tricolor", flag="romania_hole", x=640, y=780, w=160, t0="@Bucarest")]),
    dict(at="Le 22 décembre", date="22 DÉCEMBRE 1989", place="BUCAREST", bg="bucharest", bgOpts={"cc": True, "grey": True}, trans="cut", cam=cam(1.0, 1.04),
         actors=[A("ceau_old", 540, 1180, 0.55, face="shocked", action="wave", acts=[["@pouvoir", {"action": "panic"}]])],
         props=[dict(type="crowdBacks", y=1400, rows=2, dy=70, agitate=True, colors=["#3a3532", "#4a4440", "#6b3a3a"]),
                dict(type="heli", x0=540, x1=1500, y0=500, y1=260, t0="@fuir", dur=2.2, s=0.55)],
         overlay=[label("IL PERD LE POUVOIR", "@pouvoir", red=True)], sfx=[["@fuir", "whoosh", -20]]),
    dict(at="Il est arrêté", place="TÂRGOVIȘTE", bg="trial", trans="cut", cam=cam(1.0, 1.05),
         actors=[A("soldat1", 150, s=1.25, face="stern", action="idle", turn=0.4), A("ceau_old", 420, s=1.3, face="shocked", action="idle"), A("elena", 660, s=1.25, face="angry", action="idle"),
                 A("soldat2", 920, s=1.25, face="stern", action="idle", turn=-0.4)],
         overlay=[label("ARRÊTÉS", "@arrêté", red=True)], sfx=[["@arrêté", "thud", -20]]),
    dict(at="Le 25 décembre", date="25 DÉCEMBRE 1989", place="TÂRGOVIȘTE", bg="trial", trans="fade", quiet=True, cam=cam(1.0, 1.04),
         overlay=[dict(type="stamp", text="PROCÈS EXPÉDITIF", x=540, y=640, rot=-6, size=52, t0="@procès"), dict(type="label", text="EXÉCUTÉS", x=540, y=335, size=30, t0="@exécutés", red=True)],
         fx=[dict(type="darken", t="@expéditif:end", to=0.7, d=0.8)]),
    # ------------------------------------------------------------ conclusion
    dict(at="Après vingt-quatre", date="1965 – 1989", place="ROUMANIE", bg="bucharest", bgOpts={"snow": True}, trans="fade", cam=cam(1.0, 1.05),
         props=[card("1965", "CHEF DU PARTI", x=290, w=330, t0=0.1), dict(type="arrow", x0=480, y0=690, x1=590, y1=690, t0="@vingt-quatre"),
                card("1989", "CHUTE", x=790, w=330, t0="@s'effondre", border="#c8262b", color="#ff5a5a"),
                dict(type="counter", x=540, y=930, to=24, label="ANS DE POUVOIR", t0="@vingt-quatre", dur=0.9, w=420, h=170)]),
    dict(at="Et les Roumains", bg="bucharest", bgOpts={"snow": True, "flag": "romania_hole"}, trans="cut", cam=cam(1.0, 1.05),
         actors=[A("femme_froid", 240, s=1.3, face="happy", action="applaud"), A("toi_froid", 540, s=1.4, face="joy", action="cheer"), A("fils_froid", 840, s=1.3, face="joy", action="cheer")],
         overlay=[label("FIN DE LA DICTATURE", "@fin", red=True)]),
    dict(at="qui avait contrôlé", bg="flat_ro", bgOpts={"night": False}, trans="cut",
         cam=dict(keys=[[0, {"z": 1.0, "x": 0, "y": 0}], [4.0, {"z": 1.06, "x": 0, "y": 0}]], ease="io"),
         actors=[A("femme", 260, s=1.3, face="happy", action="idle", turn=0.4, lookX=0.6), A("toi", 560, s=1.3, face="happy", action="talk", talk=True), A("fils", 840, s=1.3, face="joy", action="idle", turn=-0.4)],
         props=[dict(type="bubble", text="ON PEUT\nPARLER…", x=560, y=690, t0="@gestes", size=40)],
         fx=[dict(type="darken", t="@ordinaires:end", to=0.35, d=0.6)]),
]
