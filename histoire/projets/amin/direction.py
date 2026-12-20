# « Idi Amin » — direction plan par plan, calée sur la voix off ElevenLabs (input/voiceover.mp3).
# Mise en page (retours du client) : sous-titres petits à y = 1300 (au-dessus de l'interface TikTok), LIFT remonte la scène,
# personnages grands, pieds au-dessus des sous-titres, étiquettes sous l'en-tête ; pas de musique ; effets très en dessous de la voix.
# Violences : jamais montrées (portes, disparitions sur photo, bougies).
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from cast import CAST  # noqa: E402

SERIES = "ROULETTE DE L'HISTOIRE · IDI AMIN"
LANG = "fr"
MUSIC = {"off": True}
SFX_GAIN_DB = -14
CAP_STYLE = {"size": 66, "y": 1300}
LIFT = 240
RED = ["Idi", "Amin", "Ouganda", "Mauvais", "calcul", "renverse", "Obote", "pouvoir", "changement", "disparaissent", "soldats", "omniprésents",
       "danger", "l'expulsion", "asiatique", "partir", "générations", "abandonner", "proches", "pénuries", "désordre", "répression",
       "arrêtent", "visés", "victimes", "morts", "Tanzanie", "guerre", "Kampala", "s'effondre", "fuit", "dictature", "peur", "violences", "l'effondrement"]

GY = 1460
EXTRAS = ["voisin", "marchande", "ami"]


def A(id, x, y=GY, s=1.4, **kw):
    d = dict(id=id, x=x, y=y, s=s); d.update(kw); return d


def cam(z0=1.0, z1=1.05, x0=0, x1=0, y0=0, y1=0, **kw):
    d = {"from": {"z": z0, "x": x0, "y": y0}, "to": {"z": z1, "x": x1, "y": y1}}; d.update(kw); return d


def label(text, t0=0.2, y=335, red=False, size=26, **kw):
    d = dict(type="label", text=text, x=540, y=y, size=size, t0=t0, red=red); d.update(kw); return d


def card(title, sub, x=540, w=460, y=630, **kw):
    d = dict(type="card", x=x, y=y, w=w, h=100, title=title, sub=sub); d.update(kw); return d


SHOTS = [
    # ------------------------------------------------------------ intro
    dict(at="L'un de ces", bg="roulette", noHeader=True, handheld=False, cam=cam(1.0, 1.03),
         roulette=dict(noDots=True, cards=["anon1", "amin", "anon2", "anon3", "anon4"], winner=1, name="IDI AMIN", spin="@lequel:end", turns=2)),
    dict(at="Idi Amin, en Ouganda", bg="red", noHeader=True, trans="glitch", cam=cam(1.0, 1.04),
         reveal=dict(id="amin", name="IDI AMIN", first="IDI", last="AMIN", **{"from": "EN OUGANDA"}, lock=0.5, flag="uganda", y=1210, s=1.05, flagY=170, nameY=370)),
    dict(at="Tu pensais", date="1971", place="OUGANDA", bg="home_uganda", bgOpts={"radio": "off"}, trans="punch", cam=cam(1.0, 1.08),
         actors=[A("toi", 540, s=1.5, face="happy", action="shrug", acts=[["@Mauvais", {"face": "shocked", "action": "hands_head"}]])],
         fx=[dict(type="shake", t="@Mauvais", d=0.3, amp=6)], sfx=[["@Mauvais", "hit", -22]]),
    # ------------------------------------------------------------ 1971
    dict(at="Kampala", date="JANVIER 1971", place="KAMPALA", bg="kampala", bgOpts={"flag": "uganda"}, trans="whip",
         cam=cam(1.0, 1.0, y0=-260, y1=0, ease="out3"),
         actors=[A("marchande", 200, 1440, 0.75, path=[[0, 100, 1440], [3.0, 380, 1440]]), A("voisin", 880, 1440, 0.72, path=[[0, 980, 1440], [3.0, 720, 1440]])]),
    dict(at="Tu vis avec", bg="home_uganda", bgOpts={"radio": True}, trans="punch", cam=cam(1.0, 1.05),
         actors=[A("femme", 230, s=1.3, face="happy", action="wave", acts=[[1.0, {"action": "idle"}]]),
                 A("toi", 540, s=1.45, face="happy", action="idle"), A("fils", 850, s=1.35, face="joy", action="cheer")],
         props=[dict(type="reticle", x=540, y=GY - 1.45 * 430, w=1.45 * 290, h=1.45 * 290, label="TOI", t0=0.1)]),
    dict(at="quand l'armée", date="25 JANVIER 1971", place="KAMPALA", bg="kampala", trans="flash", cam=cam(1.0, 1.05),
         actors=[A("soldat1", 0, s=1.3, path=[[0, -100], [2.6, 330]], moveAction="march", autoTurn=False, face="stern"),
                 A("soldat2", 0, s=1.3, path=[[0, 240], [2.6, 720]], moveAction="march", autoTurn=False, face="stern")],
         props=[card("MILTON OBOTE", "PRÉSIDENT", w=480, t0="@président", cross="@Obote:end")],
         fx=[dict(type="shake", t="@renverse", d=0.3, amp=6)], sfx=[["@renverse", "thud", -20]]),
    dict(at="Le général", bg="kampala", bgOpts={"flag": "uganda", "palms": False}, trans="whip", cam=cam(1.0, 1.06, y0=40, y1=40),
         actors=[A("amin", 540, 1400, 1.05, face="smug", action="wave", acts=[["@pouvoir", {"action": "fist", "face": "joy"}]])],
         props=[dict(type="crowdBacks", y=1450, rows=2, dy=80, agitate=True, colors=["#2a2220", "#3a2e28", "#e9e4d8"])],
         overlay=[label("GÉNÉRAL IDI AMIN", "@pouvoir", red=True)]),
    dict(at="Au début", bg="kampala", trans="cut", cam=cam(1.0, 1.05),
         actors=[A("femme", 240, s=1.25, face="joy", action="applaud"), A("toi", 540, s=1.3, face="joy", action="cheer"), A("ami", 850, s=1.25, face="happy", action="wave")],
         props=[dict(type="bubble", text="ENFIN DU\nCHANGEMENT ?", x=540, y=650, t0="@espèrent", size=40)]),
    dict(at="Mais cette impression", bg="kampala", bgOpts={"grey": True}, trans="cut", cam=cam(1.04, 1.0, ease="out3"),
         actors=[A("femme", 240, s=1.3, face="worried", action="idle", turn=0.3), A("toi", 540, s=1.45, face="worried", action="idle", acts=[["@pas", {"face": "sad"}]]), A("ami", 850, s=1.35, face="worried", action="shrug")],
         fx=[dict(type="darken", t="@dure", to=0.2, d=0.6)]),
    # ------------------------------------------------------------ terreur
    dict(at="Très vite", date="1971 – 1972", place="OUGANDA", bg="desk", trans="drop", cam=cam(1.0, 1.05),
         props=[dict(type="photo", x=540, y=940, w=760, h=560, t0=0, rot=-3,
                     people=[dict(id="prof", x=-270), dict(id="obote", x=-90), dict(id="fonction", x=90), dict(id="etudiant", x=270)],
                     erase=dict(idx=1, t0="@disparaissent", dur=0.9))],
         overlay=[label("OPPOSANTS", "@opposants", red=True)]),
    dict(at="Les soldats", bg="kampala", bgOpts={"checkpoint": True}, trans="whip", cam=cam(1.0, 1.05),
         actors=[A("soldat1", 230, s=1.35, face="stern", action="stop"), A("toi", 560, s=1.35, face="scared", action="hand_up", turn=-0.3), A("soldat2", 880, s=1.35, face="stern", action="idle", turn=-0.4, lookX=-1.0)],
         overlay=[label("BARRAGE", "@omniprésents", red=True)]),
    dict(at="et critiquer", bg="home_uganda", bgOpts={"night": True, "radio": "off"}, trans="cut", cam=cam(1.0, 1.08),
         actors=[A("ami", 300, s=1.35, face="angry", action="talk", talk=True, turn=0.4), A("toi", 780, s=1.4, face="scared", action="stop", turn=-0.4)],
         props=[dict(type="symbol", kind="!", x=880, y=560, t0="@danger")], fx=[dict(type="redflash", t="@danger")]),
    # ------------------------------------------------------------ expulsion des Asiatiques (1972)
    dict(at="En août 1972", date="4 AOÛT 1972", place="OUGANDA", bg="paper", trans="punch", cam=cam(1.0, 1.04),
         props=[dict(type="calendar", x=540, y=860, head="AOÛT 1972", to=4, size=200, t0=0, w=480, h=540, sub="ANNONCE D'EXPULSION")]),
    dict(at="Amin annonce", bg="kampala", bgOpts={"flag": "uganda", "palms": False}, trans="whip", cam=cam(1.0, 1.06),
         actors=[A("amin", 540, s=1.25, face="angry", action="point", talk=True)],
         overlay=[label("EXPULSION DES ASIATIQUES", "@l'expulsion", red=True)]),
    dict(at="Des dizaines de milliers", date="AOÛT – NOVEMBRE 1972", place="AÉROPORT D'ENTEBBE", bg="airport", bgOpts={"luggage": True}, trans="whip", cam=cam(1.0, 1.05),
         actors=[A("commercante", 0, s=1.2, path=[[0, 120], [4.0, 330]], face="sad", action="walk"), A("enfant_a", 0, s=1.2, path=[[0, -40], [4.0, 180]], face="cry", action="walk"),
                 A("commercant", 0, s=1.25, path=[[0, 360], [4.0, 560]], face="sad", action="walk")],
         props=[dict(type="counter", x=540, y=700, to=90, label="DÉLAI POUR PARTIR", suffix=" JOURS", t0="@mois", dur=0.8, w=480, h=170)]),
    dict(at="y compris", date="1972", place="KAMPALA", bg="duka", trans="cut", cam=cam(1.0, 1.05),
         actors=[A("grand_a", 250, s=1.35, face="sad", action="mourn"), A("commercante", 560, s=1.3, face="cry", action="cry"), A("enfant_a", 830, s=1.3, face="sad", action="idle", turn=-0.4)],
         overlay=[label("INSTALLÉES DEPUIS DES GÉNÉRATIONS", "@générations", size=24)]),
    dict(at="Imagine ton", bg="duka", trans="whip", cam=cam(1.0, 1.06),
         actors=[A("commercant", 560, s=1.45, face="happy", action="wave")],
         props=[dict(type="reticle", x=560, y=GY - 1.45 * 430, w=1.45 * 290, h=1.45 * 290, label="TON COMMERÇANT", t0="@commerçant")]),
    dict(at="ton voisin", bg="duka", trans="cut", cam=cam(1.0, 1.05),
         actors=[A("grand_a", 300, s=1.4, face="happy", action="wave"), A("collegue", 780, s=1.4, face="neutral", action="idle", acts=[["@collègue", {"action": "wave", "face": "happy"}]])],
         overlay=[label("TON VOISIN", 0.05, t1="@collègue"), label("TON COLLÈGUE", "@collègue")]),
    dict(at="qui doit soudain", bg="duka", bgOpts={"closed": True, "tag": "FERMÉ"}, trans="cut", cam=cam(1.0, 1.06),
         actors=[A("commercant", 0, s=1.35, path=[[0, 700], [3.0, 1250]], face="sad", action="walk", item="sack"),
                 A("commercante", 0, s=1.3, path=[[0, 450], [3.0, 1000]], face="cry", action="walk")],
         props=[dict(type="suitcases", x=160, y=1440, n=2, dx=150, t0=0.1, s=1.0)], sfx=[["@abandonner", "creak", -22]]),
    dict(at="Le régime distribue", date="1972 – 1973", place="OUGANDA", bg="duka", bgOpts={"newSign": "@commerces"}, trans="whip", cam=cam(1.0, 1.05),
         actors=[A("soldat2", 300, s=1.35, face="smug", action="idle", acts=[["@proches", {"action": "point"}]]), A("agent1", 780, s=1.35, face="smug", action="cheer")],
         overlay=[label("DONNÉS À SES PROCHES", "@proches", red=True)]),
    dict(at="Mais l'économie", bg="duka", bgOpts={"empty": True, "grey": True}, trans="cut", cam=cam(1.0, 1.05),
         actors=[A("femme", 260, s=1.3, face="sad", action="hold", item="bowl"), A("marchande", 560, s=1.3, face="worried", action="shrug"), A("toi", 840, s=1.4, face="angry", action="hands_head", acts=[["@désordre", {"action": "panic", "face": "shocked"}]])],
         overlay=[label("PÉNURIES", "@pénuries", red=True)]),
    # ------------------------------------------------------------ répression
    dict(at="Et pendant ce temps", date="1971 – 1979", place="OUGANDA", bg="kampala", bgOpts={"night": True, "palms": False}, trans="fade", cam=cam(1.0, 1.05),
         actors=[A("agent1", 0, s=1.3, path=[[0, -120], [2.2, 330]], moveAction="walk", face="smug"), A("agent2", 0, s=1.3, path=[[0, 200], [2.2, 700]], moveAction="walk", face="stern")],
         overlay=[label("RÉPRESSION", "@répression", red=True)]),
    dict(at="Les services de sécurité", bg="home_uganda", bgOpts={"night": True}, trans="cut", cam=cam(1.0, 1.05),
         propsBack=[dict(type="door", x=600, y=1180, w=240, h=480, col="#5a3e28")],
         actors=[A("agent2", 300, s=1.4, face="evil", action="knock"), A("voisin", 780, s=1.3, face="scared", action="cower")],
         overlay=[label("SERVICES DE SÉCURITÉ", "@services", red=True)], sfx=[["@arrêtent", "knock", -18]]),
    dict(at="Des enseignants", place="UNIVERSITÉ MAKERERE · KAMPALA", bg="campus", trans="whip", cam=cam(1.0, 1.05),
         actors=[A("prof", 280, s=1.4, face="scared", action="tremble"), A("etudiant", 620, s=1.35, face="scared", action="hands_head"), A("agent1", 920, s=1.2, face="smug", action="idle", turn=-0.6, lookX=-1.0)],
         overlay=[label("ENSEIGNANTS", "@enseignants", t1="@étudiants"), label("ÉTUDIANTS", "@étudiants")]),
    dict(at="des fonctionnaires", place="KAMPALA", bg="kampala", bgOpts={"grey": True}, trans="cut", cam=cam(1.0, 1.05),
         actors=[A("fonction", 360, s=1.4, face="scared", action="hold", item="paper"), A("agent2", 800, s=1.3, face="evil", action="point")],
         overlay=[label("FONCTIONNAIRES", 0.05, t1="@même"), label("RESPONSABLES RELIGIEUX", "@responsables", red=True)]),
    dict(at="religieux sont", bg="church", bgOpts={"grey": True}, trans="cut", cam=cam(1.0, 1.05),
         actors=[A("pretre", 540, s=1.4, face="sad", action="mourn")]),
    dict(at="Les estimations", bg="memorial", bgOpts={"candles": 0}, trans="fade", quiet=True, cam=cam(1.0, 1.04),
         props=[dict(type="candles", x=540, y=1150, n=7, dx=140, s=1.0, t0=0, step=0.25)],
         overlay=[dict(type="title", lines=[dict(text="VICTIMES", y=470, size=90, color="#f2ead8", stroke=0)], t0=0.1),
                  dict(type="title", lines=[dict(text="DES DIZAINES DE MILLIERS", y=590, size=50, color="#cfc6b6", stroke=0)], t0="@dizaines"),
                  dict(type="title", lines=[dict(text="VOIRE DES CENTAINES DE MILLIERS", y=670, size=46, color="#ff8a8a", stroke=0)], t0="@centaines")]),
    # ------------------------------------------------------------ guerre avec la Tanzanie
    dict(at="Puis, en 1978", date="OCTOBRE 1978", place="KAGERA · TANZANIE", bg="paper", trans="punch", cam=cam(1.0, 1.04),
         props=[dict(type="mapEA", x=540, y=860, w=700, t0=0, kagera="@attaque", arrows=[dict(**{"from": [32.6, 0.3], "to": [31.2, -1.5]}, t0="@attaque")])]),
    dict(at="Une guerre éclate", bg="savanna", bgOpts={"explode": True}, trans="flash", cam=cam(1.0, 1.06),
         actors=[A("soldat1", 0, s=1.35, path=[[0, -100], [1.8, 320]], moveAction="march", autoTurn=False, face="stern"),
                 A("soldat2", 0, s=1.35, path=[[0, 250], [1.8, 700]], moveAction="march", autoTurn=False, face="stern")],
         overlay=[label("GUERRE OUGANDA-TANZANIE", "@guerre", red=True)], fx=[dict(type="shake", t="@éclate", d=0.4, amp=8)], sfx=[["@éclate", "boom", -20]]),
    dict(at="Les forces tanzaniennes", date="1979", place="OUGANDA", bg="savanna", bgOpts={"tanks": "right", "dusk": True}, trans="whip", cam=cam(1.0, 1.05),
         actors=[A("tanz1", 0, s=1.3, path=[[0, -100], [2.8, 280]], moveAction="march", autoTurn=False, face="stern"),
                 A("rebelle", 0, s=1.3, path=[[0, 200], [2.8, 560]], moveAction="march", autoTurn=False, face="stern"),
                 A("tanz2", 0, s=1.3, path=[[0, 500], [2.8, 860]], moveAction="march", autoTurn=False, face="stern")],
         overlay=[label("TANZANIENS + OPPOSANTS OUGANDAIS", "@opposants", size=24)]),
    dict(at="et finissent", bg="paper", trans="cut", cam=cam(1.0, 1.04),
         props=[dict(type="mapEA", x=540, y=860, w=700, t0=0, arrows=[dict(**{"from": [31.6, -1.9]}, to=[32.5, 0.1], t0="@atteindre", color="#2f6f4f")], target="uganda", hl="@Kampala")]),
    # ------------------------------------------------------------ chute
    dict(at="Le 11 avril", date="11 AVRIL 1979", place="KAMPALA", bg="paper", trans="punch", cam=cam(1.0, 1.04),
         props=[dict(type="calendar", x=540, y=860, head="AVRIL 1979", to=11, size=200, t0=0, w=480, h=540, sub="CHUTE DE KAMPALA")]),
    dict(at="son régime", bg="kampala", bgOpts={"portrait": "amin_portrait"}, trans="whip", cam=cam(1.0, 1.05),
         actors=[A("femme", 170, s=1.2, face="joy", action="applaud"), A("toi", 370, s=1.3, face="joy", action="cheer"), A("fils", 930, s=1.2, face="joy", action="cheer")],
         overlay=[dict(type="stamp", text="RÉGIME TOMBÉ", x=640, y=540, rot=-8, size=44, t0="@s'effondre")]),
    dict(at="Amin fuit", bg="kampala", bgOpts={"palms": True}, trans="cut", cam=cam(1.0, 1.04),
         props=[dict(type="plane", x0=300, x1=1500, y0=760, y1=420, t0=0, dur=2.4, s=0.45, stairs=False)],
         overlay=[label("AMIN EN EXIL", "@fuit", red=True)], sfx=[["@fuit", "whoosh", -20]]),
    # ------------------------------------------------------------ conclusion
    dict(at="Après huit", date="1971 – 1979", place="OUGANDA", bg="kampala", bgOpts={"grey": True, "smoke": True}, trans="fade", cam=cam(1.0, 1.05),
         props=[card("1971", "COUP D'ÉTAT", x=290, w=330, y=690, t0=0.1), dict(type="arrow", x0=480, y0=690, x1=590, y1=690, t0="@huit"),
                card("1979", "FIN DU RÉGIME", x=790, w=330, y=690, t0="@dictature", border="#c8262b", color="#ff5a5a"),
                dict(type="counter", x=540, y=930, to=8, label="ANNÉES DE DICTATURE", t0="@huit", dur=0.7, w=420, h=170)]),
    dict(at="l'Ouganda doit", bg="kampala", bgOpts={"grey": True, "smoke": True}, trans="cut",
         cam=dict(keys=[[0, {"z": 1.0, "x": 0, "y": 0}], [5.0, {"z": 1.06, "x": 0, "y": 0}]], ease="io"),
         actors=[A("femme", 230, s=1.3, face="sad", action="idle", turn=0.3), A("toi", 540, s=1.4, face="sad", action="carry", acts=[["@institutions", {"action": "idle", "lookY": -0.6}]]), A("fille", 840, s=1.3, face="sad", action="idle", turn=-0.3)],
         props=[card("PEUR", "", x=200, w=280, y=690, t0="@peur"), card("VIOLENCES", "", x=540, w=300, y=690, t0="@violences"), card("INSTITUTIONS", "EFFONDRÉES", x=880, w=300, y=690, t0="@l'effondrement", border="#c8262b", color="#ff5a5a")],
         fx=[dict(type="darken", t="@institutions:end", to=0.35, d=0.6)]),
]
