# « Pinochet » — direction plan par plan, calée sur la voix off ElevenLabs (input/voiceover.mp3).
# Mise en page (retours du client) : sous-titres petits à y = 1300 (au-dessus de l'interface TikTok), LIFT remonte la scène,
# personnages grands, pieds au-dessus des sous-titres, étiquettes sous l'en-tête ; pas de musique ; effets très en dessous de la voix.
# Répression : jamais montrée — portraits de disparus (« ¿DÓNDE ESTÁN? »), voitures banalisées, couvre-feu, bougies.
# Chiffres affichés : uniquement des faits établis (plébiscite du 5 octobre 1988 : NON 56 %, SÍ 44 %).
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from cast import CAST  # noqa: E402

SERIES = "ROULETTE DE L'HISTOIRE · PINOCHET"
LANG = "fr"
MUSIC = {"off": True}
SFX_GAIN_DB = -14
CAP_STYLE = {"size": 66, "y": 1300}
LIFT = 240
RED = ["Augusto", "Pinochet", "Chili", "cuit", "renverse", "Allende", "junte", "militaire", "fermé", "suspendus", "arrêtés", "DINA",
       "surveille", "milliers", "disparues", "fuir", "paroles", "graves", "conséquences", "1975", "privatisations", "commerce",
       "l'État", "inégalités", "1982", "crise", "chômage", "manifestations", "rester", "1988", "référendum", "NON", "l'emporte",
       "1990", "Aylwin", "l'armée", "dix-sept", "dictature", "démocratique", "blessures"]

GY = 1460
EXTRAS = ["voisin", "abuela", "etudiant"]


def A(id, x, y=GY, s=1.4, **kw):
    d = dict(id=id, x=x, y=y, s=s); d.update(kw); return d


def cam(z0=1.0, z1=1.05, x0=0, x1=0, y0=0, y1=0, **kw):
    d = {"from": {"z": z0, "x": x0, "y": y0}, "to": {"z": z1, "x": x1, "y": y1}}; d.update(kw); return d


def label(text, t0=0.2, y=335, red=False, size=26, **kw):
    d = dict(type="label", text=text, x=540, y=y, size=size, t0=t0, red=red); d.update(kw); return d


def card(title, sub, x=540, w=460, y=690, **kw):
    d = dict(type="card", x=x, y=y, w=w, h=100, title=title, sub=sub); d.update(kw); return d


DISP = ["disp1", "disp2", "disp3", "disp4"]

SHOTS = [
    # ------------------------------------------------------------ intro
    dict(at="L'un de ces", bg="roulette", noHeader=True, handheld=False, cam=cam(1.0, 1.03),
         roulette=dict(noDots=True, cards=["anon1", "anon2", "pino_shades", "anon3", "anon4"], winner=2, name="PINOCHET", spin="@lequel:end", turns=2)),
    dict(at="Augusto Pinochet", bg="red", noHeader=True, trans="glitch", cam=cam(1.0, 1.04),
         reveal=dict(id="pino_shades", name="PINOCHET", first="AUGUSTO", last="PINOCHET", **{"from": "AU CHILI"}, lock=0.5, flag="chile", y=1210, s=1.15, flagY=170, nameY=370)),
    dict(at="Tu es absolument", date="1973", place="CHILI", bg="home_cl", trans="punch", cam=cam(1.0, 1.1),
         actors=[A("toi", 540, s=1.5, face="worried", action="idle", acts=[["@cuit", {"face": "shocked", "action": "hands_head"}]])],
         fx=[dict(type="shake", t="@cuit", d=0.3, amp=6)], sfx=[["@cuit", "hit", -22]]),
    # ------------------------------------------------------------ 11 septembre 1973
    dict(at="Santiago", date="11 SEPTEMBRE 1973", place="SANTIAGO", bg="santiago", bgOpts={"flag": True}, trans="whip",
         cam=cam(1.0, 1.0, y0=-260, y1=0, ease="out3"),
         actors=[A("voisin", 200, 1440, 0.75, path=[[0, 100, 1440], [2.4, 380, 1440]]), A("abuela", 880, 1440, 0.72, path=[[0, 980, 1440], [2.4, 720, 1440]])]),
    dict(at="Tu vis avec", bg="home_cl", bgOpts={"radio": True}, trans="punch", cam=cam(1.0, 1.05),
         actors=[A("femme", 230, s=1.3, face="happy", action="wave", acts=[[0.8, {"action": "idle"}], ["@renverse", {"face": "shocked", "turn": -0.5, "lookX": -1}]]),
                 A("toi", 540, s=1.45, face="happy", action="idle", acts=[["@renverse", {"face": "shocked", "action": "hands_head"}]]),
                 A("fils", 850, s=1.35, face="joy", action="cheer", acts=[["@renverse", {"face": "scared", "action": "cower"}]])],
         props=[dict(type="reticle", x=540, y=GY - 1.45 * 430, w=1.45 * 290, h=1.45 * 290, label="TOI", t0=0.1, t1="@l'armée")]),
    dict(at="le président Salvador", place="PALAIS DE LA MONEDA", bg="santiago", bgOpts={"moneda": True, "jets": 0.0, "smoke": 1.2, "grey": True}, trans="flash", cam=cam(1.0, 1.06),
         props=[dict(type="tankCl", x0=-300, x1=170, y=1300, s=0.7, t0=0, dur=2.0), dict(type="portrait", id="allende", x=840, y=640, w=200, h=250, t0="@Allende", gray=True, face="worried")],
         overlay=[label("COUP D'ÉTAT", 0.1, red=True)], sfx=[[0.1, "whoosh", -22], [1.2, "boom", -26]]),
    dict(at="Le général Augusto", date="1973", place="CHILI", bg="red", bgOpts={"c1": "#5a1010", "c2": "#7a1616"}, trans="whip", cam=cam(1.0, 1.06),
         actors=[A("navy", 140, s=1.1, face="stern", action="idle", turn=0.3), A("pino_shades", 400, s=1.3, face="stern", action="idle", acts=[["@pouvoir", {"action": "fist", "face": "smug"}]]),
                 A("air", 670, s=1.1, face="stern", action="salute"), A("carab", 940, s=1.1, face="stern", action="idle", turn=-0.3)],
         props=[dict(type="reticle", x=400, y=GY - 1.3 * 430, w=1.3 * 290, h=1.3 * 290, label="PINOCHET", t0="@Pinochet")],
         overlay=[label("JUNTE MILITAIRE", "@junte", red=True)], sfx=[["@junte", "drumroll", -24, 1.2]]),
    dict(at="Le Congrès est fermé", bg="santiago", bgOpts={"congreso": True, "closed": "@fermé", "grey": True}, trans="cut", cam=cam(1.0, 1.06),
         actors=[A("soldat1", 110, s=1.2, face="stern", action="idle", turn=0.4), A("soldat2", 970, s=1.2, face="stern", action="idle", turn=-0.4)],
         sfx=[["@fermé", "thud", -20]]),
    dict(at="les partis politiques", bg="paper", trans="drop", cam=cam(1.0, 1.04),
         props=[dict(type="doc", x=540, y=1010, w=640, h=820, head="JUNTE MILITAIRE · 1973", title="PARTIS POLITIQUES", titleSize=50,
                     rows=["ACTIVITÉ INTERDITE", "RÉUNIONS INTERDITES", "PRESSE CONTRÔLÉE"], rowSize=32, rowH=78, rowStep=0.25,
                     stamp=dict(text="SUSPENDUS", t0="@suspendus", rot=-8, size=62, dy=320))]),
    dict(at="et le pays passe", bg="santiago", bgOpts={"night": True}, trans="cut", cam=cam(1.0, 1.05),
         actors=[A("soldat1", 0, s=1.3, path=[[0, -100], [2.4, 330]], moveAction="march", face="stern"), A("soldat2", 0, s=1.3, path=[[0, -320], [2.4, 110]], moveAction="march", face="stern")],
         props=[dict(type="armyTruck", x0=1500, x1=760, y=1330, s=0.9, t0=0, dur=2.2, dir=-1)],
         overlay=[label("COUVRE-FEU · CONTRÔLE MILITAIRE", "@contrôle", red=True)], sfx=[[0, "car", -26, 2.0]]),
    # ------------------------------------------------------------ répression
    dict(at="Très vite", date="1973 – 1977", place="CHILI", bg="santiago", bgOpts={"night": True}, trans="fade", cam=cam(1.0, 1.06),
         actors=[A("soldat1", 360, s=1.3, face="stern", action="point"), A("etudiant", 680, s=1.35, face="scared", action="hand_up", turn=-0.3)],
         overlay=[label("OPPOSANTS ARRÊTÉS", "@arrêtés", red=True)], sfx=[["@arrêtés", "thud", -20]]),
    dict(at="La police politique", bg="santiago", bgOpts={"night": True}, trans="cut", cam=cam(1.0, 1.06),
         actors=[A("dina1", 230, s=1.35, face="smug", action="write", item="pen"), A("toi", 1250, s=1.35, path=[[0, 1250], [2.6, 760]], moveAction="walk", face="worried",
                 acts=[["@surveille", {"turn": -0.6, "lookX": -1, "face": "scared"}]])],
         props=[dict(type="falcon", x=420, y=1330, s=0.85, col="#2a2b2e"), dict(type="reticle", x=760, y=GY - 1.35 * 430, w=1.35 * 290, h=1.35 * 290, label="SURVEILLÉ", t0="@surveille")],
         overlay=[label("DINA · POLICE POLITIQUE", "@DINA", red=True)]),
    dict(at="Des milliers de personnes", bg="memorial", bgOpts={"candles": 10, "candleY": 960}, trans="fade", quiet=True, cam=cam(1.0, 1.05),
         props=[dict(type="missing", x=540, y=820, ids=DISP, w=210, h=270, gap=30, t0="@personnes", step=0.35, text="¿DÓNDE ESTÁN?", textT="@disparues", size=50)],
         overlay=[label("DES MILLIERS DE VICTIMES", "@milliers", red=True)], sfx=[["@disparues", "heartbeat", -26, 2.0]]),
    dict(at="D'autres doivent fuir", bg="airport", bgOpts={"luggage": True, "depart": "@pays"}, trans="cut", cam=cam(1.0, 1.05),
         actors=[A("femme", 300, s=1.3, face="sad", action="carry", item="sack"), A("toi", 560, s=1.35, face="sad", action="idle", turn=0.4, lookX=0.6)],
         overlay=[label("EXIL", "@fuir", red=True)], sfx=[["@pays", "whoosh", -24]]),
    # ------------------------------------------------------------ peur
    dict(at="Tu apprends", bg="home_cl", bgOpts={"night": True, "radio": True}, trans="whip", cam=cam(1.0, 1.06),
         actors=[A("toi", 620, s=1.4, face="worried", action="stop", turn=0.3, lookX=0.6), A("fils", 880, s=1.25, face="neutral", action="talk", talk=True, turn=-0.4)],
         props=[dict(type="bubble", text="CHUT !", x=460, y=640, t0="@paroles", size=46)]),
    dict(at="Une opinion politique", bg="home_cl", bgOpts={"night": True}, trans="cut", cam=cam(1.0, 1.08),
         actors=[A("toi", 540, s=1.5, face="neutral", action="read", item="paper", acts=[["@graves", {"face": "scared", "action": "tremble"}]])],
         props=[dict(type="symbol", kind="!", x=820, y=660, t0="@graves")], fx=[dict(type="darken", t="@graves", to=0.25, d=0.6)]),
    # ------------------------------------------------------------ économie
    dict(at="Mais le régime", bg="santiago", bgOpts={"grey": True}, trans="fade", cam=cam(1.0, 1.05),
         actors=[A("pino", 330, s=1.35, face="smug", action="point"), A("eco", 0, s=1.3, path=[[0, 1250], [1.8, 760]], moveAction="walk", face="happy", action="hold_up", item="book")],
         overlay=[label("L'ÉCONOMIE AUSSI", "@seulement", red=True)]),
    dict(at="À partir de 1975", date="1975", place="CHILI", bg="paper", trans="drop", cam=cam(1.0, 1.04),
         props=[dict(type="doc", x=540, y=1010, w=640, h=820, head="CHILI · 1975", title="RÉFORMES ÉCONOMIQUES", titleSize=46,
                     rows=["PRIVATISATIONS", "OUVERTURE AU COMMERCE", "MOINS D'ÉTAT"], rowSize=34, rowH=80,
                     rowTs=["@privatisations", "@ouverture", "@réduction"])],
         sfx=[["@privatisations", "pop", -22], ["@ouverture", "pop", -22], ["@réduction", "pop", -22]]),
    dict(at="Certains secteurs", date="1976 – 1981", bg="port_cl", bgOpts={"ship": 0}, trans="whip", cam=cam(1.0, 1.05),
         actors=[A("riche", 330, s=1.35, face="joy", action="cheer"), A("eco", 720, s=1.3, face="happy", action="applaud")],
         overlay=[label("CROISSANCE POUR CERTAINS", 0.3)]),
    dict(at="mais les inégalités", bg="poblacion", trans="cut", cam=cam(1.0, 1.05),
         actors=[A("ouvriere", 280, s=1.3, face="sad", action="idle"), A("abuela", 540, s=1.25, face="sad", action="hold", item="bowl"), A("fils", 800, s=1.25, face="sad", action="idle")],
         overlay=[label("INÉGALITÉS", "@inégalités", red=True)]),
    dict(at="Puis, en 1982", date="1982", place="CHILI", bg="dark", trans="fade", cam=cam(1.0, 1.04),
         overlay=[dict(type="title", lines=[dict(text="1982", y=640, size=170, color="#f2ead8"), dict(text="CRISE", y=820, size=110, color="#ff3b3f", dt=0.3)], t0="@1982")],
         sfx=[["@crise", "boom", -26]]),
    dict(at="Le chômage augmente", bg="paper", trans="cut", cam=cam(1.0, 1.04),
         props=[dict(type="chartUp", x=540, y=900, w=600, h=400, title="CHÔMAGE ▲", ticks=["1980", "1981", "1982", "1983"], t0=0, dur=1.4)]),
    dict(at="et les manifestations", date="1983", bg="poblacion", bgOpts={"banner": "PAN, TRABAJO, JUSTICIA, LIBERTAD", "smoke": True}, trans="whip", cam=cam(1.0, 1.05),
         actors=[A("ouvriere", 230, s=1.3, face="angry", action="hold_up", item="pot"), A("etudiant", 540, s=1.35, face="angry", action="fist"), A("voisin", 850, s=1.3, face="angry", action="hold_up", item="pot")],
         overlay=[label("CACEROLAZOS", "@multiplient", red=True)], sfx=[[0.2, "murmur", -24, 2.0]]),
    # ------------------------------------------------------------ plébiscite
    dict(at="Et malgré tout", date="1980 – 1988", bg="office", bgOpts={"flag": False, "wall": "#3f4a5a"}, trans="punch", cam=cam(1.0, 1.08),
         actors=[A("pino_pres", 540, s=1.45, face="smug", action="hold_up", acts=[["@rester", {"action": "fist", "face": "evil"}]])],
         overlay=[label("IL VEUT RESTER AU POUVOIR", "@rester", red=True)], sfx=[["@rester", "hit", -24]]),
    dict(at="En 1988", date="5 OCTOBRE 1988", place="CHILI", bg="vote", bgOpts={"flag": True}, trans="whip", cam=cam(1.0, 1.05),
         actors=[A("toi", 360, s=1.4, face="neutral", action="hold_up", item="ballot", acts=[["@prolonger", {"action": "idle", "face": "happy"}]])],
         props=[dict(type="ballotBox", x=760, y=1300, s=1.0, drop="@prolonger")],
         overlay=[label("PLÉBISCITE : SÍ OU NO ?", "@référendum", red=True)], sfx=[["@prolonger", "paper", -22]]),
    dict(at="L'opposition fait campagne", bg="santiago", bgOpts={"flag": True}, trans="cut", cam=cam(1.0, 1.05),
         actors=[A("ouvriere", 220, s=1.15, face="joy", action="cheer"), A("etudiant", 540, s=1.1, face="joy", action="wave"), A("femme", 860, s=1.15, face="happy", action="applaud")],
         props=[dict(type="rainbowNo", x=540, y=760, s=0.85, t0="@NON")],
         overlay=[label("CAMPAGNE DU « NON »", "@campagne", red=True)], sfx=[["@NON", "pop", -22]]),
    dict(at="Le résultat tombe", bg="home_cl", bgOpts={"night": True, "tv": "pino_pres", "tvAction": "idle"}, trans="cut", cam=cam(1.0, 1.05),
         actors=[A("femme", 560, s=1.05, face="worried", action="idle", acts=[["@l'emporte", {"face": "joy", "action": "cheer"}]]),
                 A("toi", 780, s=1.1, face="worried", action="idle", acts=[["@l'emporte", {"face": "joy", "action": "cheer"}]]),
                 A("fils", 970, s=0.95, face="neutral", action="idle", acts=[["@l'emporte", {"face": "joy", "action": "cheer"}]])],
         props=[dict(type="bars", x=540, y=600, bh=80, w=640, items=[dict(label="NO", v=55.99, c="#2e7dd1"), dict(label="SÍ", v=44.01, c="#8a8a8a")], t0="@NON", dur=1.2)],
         sfx=[["@l'emporte", "riser", -26, 1.0]]),
    # ------------------------------------------------------------ 1990
    dict(at="En mars 1990", date="11 MARS 1990", place="VALPARAÍSO", bg="congreso_v", trans="fade", cam=cam(1.0, 1.05),
         actors=[A("pino_old", 330, s=1.3, face="bored", action="idle", acts=[["@quitte", {"turn": -0.6}]], path=[[0, 330], ["@quitte", 330], ["@Patricio", 40]], moveAction="walk"),
                 A("aylwin", 760, s=1.35, face="happy", action="idle", acts=[["@Aylwin", {"action": "wave", "face": "joy"}]])],
         overlay=[label("PATRICIO AYLWIN, PRÉSIDENT", "@Aylwin", red=True)], sfx=[["@Aylwin", "murmur", -26, 1.5]]),
    dict(at="Mais attention", date="1990 – 1998", place="CHILI", bg="santiago", bgOpts={"grey": True}, trans="punch", cam=cam(1.0, 1.06),
         actors=[A("soldat1", 160, s=1.2, face="stern", action="salute"), A("pino_old", 540, s=1.4, face="smug", action="idle", acts=[["@l'armée", {"action": "point_up"}]]), A("soldat2", 920, s=1.2, face="stern", action="salute")],
         props=[card("COMMANDANT EN CHEF", "DE L'ARMÉE JUSQU'EN 1998", y=660, w=560, t0="@l'armée")],
         overlay=[label("TOUJOURS INFLUENT", "@influence", red=True)]),
    # ------------------------------------------------------------ conclusion
    dict(at="Après près de dix-sept", date="1973 – 1990", place="CHILI", bg="santiago", trans="fade", cam=cam(1.0, 1.05),
         props=[card("1973", "COUP D'ÉTAT", x=290, w=330, t0=0.1), dict(type="arrow", x0=480, y0=690, x1=590, y1=690, t0="@dix-sept"),
                card("1990", "DÉMOCRATIE", x=790, w=330, t0="@retrouve", border="#2e7dd1", color="#8fc1ff"),
                dict(type="counter", x=540, y=930, to=17, label="PRÈS DE … ANS", t0="@dix-sept", dur=0.9, w=420, h=170)]),
    dict(at="le Chili retrouve", bg="santiago", bgOpts={"flag": True}, trans="cut", cam=cam(1.0, 1.05),
         actors=[A("femme", 240, s=1.3, face="happy", action="applaud"), A("toi", 540, s=1.4, face="joy", action="cheer"), A("fils", 840, s=1.3, face="joy", action="cheer")],
         overlay=[label("RETOUR DE LA DÉMOCRATIE", "@démocratique", red=True)]),
    dict(at="Mais les blessures", bg="memorial", bgOpts={"candles": 12, "candleY": 960}, trans="fade", quiet=True,
         cam=dict(keys=[[0, {"z": 1.0, "x": 0, "y": 0}], [6.0, {"z": 1.06, "x": 0, "y": 0}]], ease="io"),
         actors=[A("femme", 300, s=1.3, face="sad", action="mourn"), A("toi", 560, s=1.35, face="sad", action="idle"), A("abuela", 820, s=1.25, face="sad", action="mourn")],
         overlay=[label("MÉMOIRE", "@blessures", red=True)],
         fx=[dict(type="darken", t="@société:end", to=0.45, d=0.6)]),
]
