# « Saddam Hussein » — direction plan par plan, calée sur la voix off ElevenLabs (input/voiceover.mp3).
# Mise en page (retours du client) :
#   * sous-titres petits (66 px) à y = 1300, au-dessus de l'interface TikTok ; LIFT remonte toute la scène ;
#   * personnages grands (1,25–1,45), pieds au-dessus des sous-titres ; étiquettes juste sous l'en-tête ;
#   * pas de musique ; effets sonores très en dessous de la voix ;
#   * Halabja / Anfal : traitement sobre, aucune victime montrée (brume, village vide, bougies).
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from cast import CAST  # noqa: E402

SERIES = "ROULETTE DE L'HISTOIRE · SADDAM"
LANG = "fr"
MUSIC = {"off": True}
SFX_GAIN_DB = -14
CAP_STYLE = {"size": 66, "y": 1300}
LIFT = 240
RED = ["Saddam", "Hussein", "Irak", "président", "pouvoir", "opposants", "arrêtés", "contrôlés", "paroles", "critiquer", "rapporter",
       "envahit", "l'Iran", "guerre", "front", "conflit", "huit", "Anfal", "Kurdes", "Halabja", "chimique", "paix", "Koweït",
       "coalition", "vaincu", "sanctions", "réprimés", "libertés", "limitées", "invasion", "États-Unis", "tombe", "capturé",
       "vingt-quatre", "fin", "millions", "dictature", "chute"]

GY = 1460
EXTRAS = ["voisin", "marchand", "grandmere"]


def A(id, x, y=GY, s=1.4, **kw):
    d = dict(id=id, x=x, y=y, s=s); d.update(kw); return d


def cam(z0=1.0, z1=1.05, x0=0, x1=0, y0=0, y1=0, **kw):
    d = {"from": {"z": z0, "x": x0, "y": y0}, "to": {"z": z1, "x": x1, "y": y1}}; d.update(kw); return d


def label(text, t0=0.2, y=335, red=False, size=26):
    return dict(type="label", text=text, x=540, y=y, size=size, t0=t0, red=red)


def card(title, sub, x=540, w=460, **kw):
    d = dict(type="card", x=x, y=630, w=w, h=100, title=title, sub=sub); d.update(kw); return d


SHOTS = [
    # ------------------------------------------------------------ intro
    dict(at="L'un de ces", bg="roulette", noHeader=True, handheld=False, cam=cam(1.0, 1.03),
         roulette=dict(noDots=True, cards=["anon1", "saddam_mil", "anon2", "anon3", "anon4"], winner=1, name="SADDAM", spin="@lequel:end", turns=2)),
    dict(at="Saddam Hussein, en Irak", bg="red", noHeader=True, trans="glitch", cam=cam(1.0, 1.04),
         reveal=dict(id="saddam_mil", name="SADDAM", first="SADDAM", last="HUSSEIN", **{"from": "EN IRAK"}, lock=0.5, flag="iraq", y=1210, s=1.15, flagY=170, nameY=370)),
    dict(at="Prépare-toi", date="1979", place="IRAK", bg="home_iraq", trans="punch", cam=cam(1.0, 1.08),
         actors=[A("toi", 540, s=1.5, face="worried", action="tremble", acts=[["@tranquille", {"face": "shocked", "action": "hands_head"}]])],
         fx=[dict(type="shake", t="@tranquille", d=0.3, amp=6)]),
    # ------------------------------------------------------------ 1979
    dict(at="Bagdad", date="JUILLET 1979", place="BAGDAD", bg="baghdad", bgOpts={"flag": "iraq"}, trans="whip",
         cam=cam(1.0, 1.0, y0=-260, y1=0, ease="out3"),
         actors=[A("ami", 200, 1440, 0.75, path=[[0, 100, 1440], [3.0, 380, 1440]]), A("grandmere", 880, 1440, 0.72, path=[[0, 980, 1440], [3.0, 720, 1440]])]),
    dict(at="Tu vis avec", bg="home_iraq", bgOpts={"tea": True}, trans="punch", cam=cam(1.0, 1.05),
         actors=[A("femme", 230, s=1.3, face="happy", action="wave", acts=[[1.0, {"action": "idle"}]]),
                 A("toi", 540, s=1.45, face="happy", action="idle", acts=[[0.4, {"action": "shrug"}]]),
                 A("fille", 850, s=1.35, face="joy", action="cheer")],
         props=[dict(type="reticle", x=540, y=GY - 1.45 * 430, w=1.45 * 290, h=1.45 * 290, label="TOI", t0=0.1)]),
    dict(at="quand Saddam Hussein", date="16 JUILLET 1979", place="BAGDAD", bg="baghdad", bgOpts={"flag": "iraq", "palms": False}, trans="flash", cam=cam(1.0, 1.06, y0=40, y1=40),
         actors=[A("saddam", 540, 1360, 1.2, face="smug", action="wave", acts=[["@président", {"action": "fist", "face": "evil"}]])],
         props=[dict(type="crowdBacks", y=1420, rows=2, dy=90, agitate=True, colors=["#3a3532", "#4a4440", "#e9e4d8"])],
         overlay=[label("PRÉSIDENT", "@président", red=True)]),
    dict(at="Très vite", bg="red", bgOpts={"c1": "#2a2b22", "c2": "#3a3b2e"}, trans="whip", cam=cam(1.0, 1.06),
         actors=[A("saddam_mil", 540, s=1.3, face="smug", action="hold_up", acts=[["@mains", {"action": "fist", "face": "evil"}]])],
         props=[dict(type="card", x=210, y=900, w=280, h=100, title="PARTI BAAS", t0="@pouvoir"), dict(type="card", x=870, y=1010, w=280, h=100, title="ARMÉE", t0="@concentre"), dict(type="card", x=210, y=1130, w=280, h=100, title="POLICE", t0="@entre")],
         sfx=[["@pouvoir", "pop", -20], ["@concentre", "pop", -20], ["@entre", "pop", -20]]),
    dict(at="Les opposants sont", bg="baghdad", bgOpts={"night": True, "palms": False}, trans="cut", cam=cam(1.0, 1.05),
         actors=[A("agent1", 0, s=1.2, path=[[0, 160], [2.0, 230]], face="stern", action="point"),
                 A("opposant", 0, s=1.25, path=[[0, 500], [2.0, 560]], face="scared", action="hand_up", flip=True),
                 A("agent2", 0, s=1.2, path=[[0, 860], [2.0, 900]], face="stern", action="stop")],
         overlay=[label("ARRÊTÉS", "@arrêtés", red=True)], sfx=[["@arrêtés", "thud", -20]]),
    dict(at="les journaux", bg="desk", trans="drop", cam=cam(1.0, 1.05),
         props=[dict(type="newspaper", x=540, y=990, w=625, h=860, name="AL-THAWRA", head="GLOIRE AU PRÉSIDENT", t0=0, censor="@contrôlés"),
                dict(type="stamp", text="CONTRÔLÉ", x=540, y=1420, rot=-7, size=56, t0="@contrôlés+0.3")]),
    dict(at="et la population", bg="souk", trans="whip", cam=cam(1.0, 1.05),
         actors=[A("marchand", 230, s=1.3, face="worried", action="idle", turn=0.4, lookX=0.8),
                 A("toi", 540, s=1.45, face="worried", action="think", acts=[["@paroles", {"face": "scared", "lookX": 0.9}]]),
                 A("voisin", 860, s=1.3, face="worried", action="idle", turn=-0.4, lookX=-0.8)],
         props=[dict(type="bubble", text="…", x=650, y=560, t0="@paroles", size=60, tail="l")]),
    dict(at="Même dans", bg="teahouse", bgOpts={"portrait": "saddam"}, trans="whip", cam=cam(1.0, 1.06),
         actors=[A("ami", 240, s=1.35, face="joy", action="talk", talk=True, turn=0.4),
                 A("toi", 820, s=1.4, face="happy", action="idle", turn=-0.4, acts=[["@réfléchis", {"face": "worried", "action": "think"}], ["@critiquer", {"face": "scared", "lookX": -0.9, "lookY": -0.5}]])],
         props=[dict(type="bubble", text="LE GOUVER…", x=780, y=560, t0="@critiquer", size=40, tail="r")]),
    dict(at="Car personne", bg="teahouse", bgOpts={"portrait": "saddam"}, trans="cut", cam=cam(1.02, 1.1, x0=60, x1=120, y0=60, y1=80),
         actors=[A("ami", 240, s=1.35, face="neutral", action="idle", turn=0.4), A("toi", 820, s=1.4, face="scared", action="tremble", turn=-0.4),
                 A("mouchard", 520, 1380, 1.0, face="smug", action="read", item="paper", turn=0.6, lookX=1.0, z=-1)],
         props=[dict(type="symbol", kind="?", x=640, y=600, t0="@qui")], fx=[dict(type="redflash", t="@rapporter")]),
    # ------------------------------------------------------------ guerre Iran-Irak
    dict(at="Le 22 septembre", date="22 SEPTEMBRE 1980", place="FRONTIÈRE IRAN-IRAK", bg="paper", trans="punch", cam=cam(1.0, 1.04),
         props=[dict(type="calendar", x=540, y=860, head="SEPTEMBRE 1980", to=22, size=200, t0=0, w=480, h=540, sub="INVASION DE L'IRAN")]),
    dict(at="l'Irak envahit", bg="paper", trans="cut", cam=cam(1.0, 1.04),
         props=[dict(type="map", x=540, y=880, w=820, t0=0, target="iran", arrow="@envahit", hl="@l'Iran")], sfx=[["@envahit", "whoosh", -20]]),
    dict(at="Une guerre terrible", bg="front", bgOpts={"explode": True, "tanks": True}, trans="flash", cam=cam(1.0, 1.06),
         actors=[A("soldat1", 0, s=1.35, path=[[0, -100], [2.2, 320]], moveAction="march", autoTurn=False, face="stern"),
                 A("soldat2", 0, s=1.35, path=[[0, 260], [2.2, 700]], moveAction="march", autoTurn=False, face="stern")],
         overlay=[label("GUERRE IRAN-IRAK", "@guerre", red=True, size=30)], fx=[dict(type="shake", t="@terrible", d=0.4, amp=8)], sfx=[["@terrible", "boom", -20]]),
    dict(at="Tu vois des jeunes", bg="baghdad", bgOpts={"grey": True}, trans="whip", cam=cam(1.0, 1.04),
         actors=[A("jeune1", 0, s=1.3, path=[[0, 380], [2.2, 1250]], moveAction="march", face="sad"),
                 A("jeune2", 0, s=1.3, path=[[0, 620], [2.2, 1450]], moveAction="march", face="worried"),
                 A("grandmere", 190, s=1.3, face="cry", action="wave")]),
    dict(at="les familles", bg="home_iraq", bgOpts={"tv": None}, trans="cut", cam=cam(1.0, 1.05),
         actors=[A("femme", 360, s=1.4, face="worried", action="read", item="letter"), A("fils", 720, s=1.3, face="sad", action="idle", turn=-0.4, lookX=-0.8)],
         props=[dict(type="phone_old", x=880, y=1280, s=1.0, ring="@nouvelles")], sfx=[["@nouvelles", "bell", -24]]),
    dict(at="et l'économie", bg="paper", trans="drop", cam=cam(1.0, 1.04),
         props=[dict(type="doc", x=540, y=1010, w=640, h=820, head="BUDGET DE L'ÉTAT", title="DÉPENSES", titleSize=56,
                     rows=["ÉCOLES", "HÔPITAUX", "ROUTES", "SALAIRES"], rowSize=34, rowH=78, rowStep=0.12,
                     strike={"0": "@progressivement", "1": "@progressivement+0.4", "2": "@absorbée", "3": "@conflit"},
                     stamp=dict(text="TOUT POUR LA GUERRE", t0="@conflit+0.2", rot=-8, size=44, dy=330))]),
    dict(at="Et cette guerre", date="1980 – 1988", bg="front", bgOpts={"explode": False, "dusk": True}, trans="fade", cam=cam(1.0, 1.06),
         actors=[A("soldat1", 220, s=1.15, face="sad", action="idle", turn=0.3), A("soldat2", 860, s=1.15, face="sad", action="idle", turn=-0.3)],
         props=[dict(type="counter", x=540, y=700, to=8, **{"from": 2}, label="GUERRE IRAN-IRAK", suffix=" ANS", t0="@huit", dur=0.8, w=520, h=190)]),
    # ------------------------------------------------------------ Kurdes (sobre)
    dict(at="En 1988", date="1988", place="KURDISTAN IRAKIEN", bg="mountains", trans="fade", cam=cam(1.0, 1.05),
         actors=[A("kurde", 260, s=1.35, face="worried", action="idle", turn=0.3), A("kurde_f", 560, s=1.3, face="scared", action="hold"), A("kurde_k", 840, s=1.3, face="scared", action="idle", turn=-0.3)],
         overlay=[label("CAMPAGNE ANFAL", "@Anfal", red=True)]),
    dict(at="À Halabja", date="16 MARS 1988", place="HALABJA", bg="mountains", bgOpts={"grey": True, "haze": 0.3}, trans="fade", quiet=True, cam=cam(1.0, 1.06, y0=0, y1=-20),
         overlay=[dict(type="label", text="HALABJA", x=540, y=335, size=30, t0=0.2)], sfx=[[0, "wind", -22, 3.5]]),
    dict(at="tue de nombreux", bg="memorial", bgOpts={"candles": 0}, trans="fade", quiet=True, cam=cam(1.0, 1.04),
         props=[dict(type="candles", x=540, y=1150, n=7, dx=140, s=1.0, t0=0, step=0.2)],
         overlay=[dict(type="title", lines=[dict(text="HALABJA", y=560, size=100, color="#f2ead8", stroke=0), dict(text="16 MARS 1988", y=670, size=40, color="#cfc6b6", stroke=0, dt=0.3)], t0=0.1)]),
    # ------------------------------------------------------------ 1988-1991
    dict(at="Tu crois enfin", date="AOÛT 1988", place="BAGDAD", bg="home_iraq", trans="fade", cam=cam(1.0, 1.05),
         actors=[A("toi", 540, s=1.45, face="joy", action="cheer", acts=[["@Pas", {"face": "shocked", "action": "panic"}]])],
         overlay=[label("CESSEZ-LE-FEU", 0.2), dict(type="label", text="PAS VRAIMENT", x=540, y=335, size=30, t0="@Pas", red=True)],
         fx=[dict(type="shake", t="@Pas", d=0.3, amp=8)]),
    dict(at="Le 2 août", date="2 AOÛT 1990", place="KOWEÏT", bg="paper", trans="punch", cam=cam(1.0, 1.04),
         props=[dict(type="map", x=540, y=880, w=820, t0=0, target="kuwait", arrow="@envahit", hl="@Koweït")], sfx=[["@envahit", "whoosh", -20]]),
    dict(at="Une coalition", date="JANVIER 1991", place="GUERRE DU GOLFE", bg="desert", bgOpts={"jets": True, "tanks": "right"}, trans="whip", cam=cam(1.0, 1.06),
         overlay=[label("COALITION INTERNATIONALE", "@coalition", red=True)], sfx=[["@coalition", "whoosh", -20]]),
    dict(at="et l'Irak est vaincu", date="FÉVRIER 1991", bg="desert", bgOpts={"fires": True, "whiteflag": True}, trans="cut", cam=cam(1.0, 1.05),
         actors=[A("soldat1", 0, s=1.3, path=[[0, 700], [3.0, 200]], moveAction="walk", face="sad"), A("soldat2", 0, s=1.3, path=[[0, 1000], [3.0, 520]], moveAction="walk", face="sad")],
         overlay=[label("DÉFAITE", "@vaincu", red=True)]),
    dict(at="Les sanctions", date="1990 – 2003", place="IRAK", bg="paper", trans="drop", cam=cam(1.0, 1.04),
         props=[dict(type="doc", x=540, y=1010, w=640, h=820, head="NATIONS UNIES", title="SANCTIONS", titleSize=64,
                     rows=["IMPORTATIONS", "EXPORTATIONS DE PÉTROLE", "COMMERCE", "TRANSFERTS FINANCIERS"], rowSize=32, rowH=78, rowStep=0.12,
                     stamp=dict(text="EMBARGO", t0="@sanctions+0.3", rot=-8, size=60, dy=330))]),
    dict(at="aggravent ensuite", bg="souk", bgOpts={"empty": True, "prices": 0.2}, trans="whip", cam=cam(1.0, 1.05),
         actors=[A("femme", 300, s=1.35, face="sad", action="hold", item="bowl"), A("fils", 560, s=1.3, face="sad", action="idle"), A("marchand", 850, s=1.3, face="sad", action="shrug")]),
    # ------------------------------------------------------------ dictature continue
    dict(at="Pourtant", date="ANNÉES 1990", place="BAGDAD", bg="baghdad", bgOpts={"mural": "saddam_mil"}, trans="fade", cam=cam(1.0, 1.06),
         actors=[A("saddam_mil", 300, 1380, 1.15, face="smug", action="wave", z=1)],
         overlay=[label("TOUJOURS AU POUVOIR", "@reste", red=True)]),
    dict(at="Les opposants continuent", bg="baghdad", bgOpts={"night": True, "palms": False}, trans="cut", cam=cam(1.0, 1.05),
         actors=[A("agent2", 300, s=1.4, face="evil", action="knock"), A("voisin", 760, s=1.3, face="scared", action="cower")],
         sfx=[["@réprimés", "knock", -18]]),
    dict(at="et les libertés", bg="paper", trans="drop", cam=cam(1.0, 1.04),
         props=[dict(type="doc", x=540, y=1010, w=640, h=820, head="IRAK · 1979–2003", title="LIBERTÉS", titleSize=60,
                     rows=["EXPRESSION", "PRESSE", "RÉUNION", "VOTE LIBRE"], rowSize=34, rowH=78, rowStep=0.1,
                     strike={"0": "@libertés", "1": "@restent", "2": "@fortement", "3": "@limitées"},
                     stamp=dict(text="LIMITÉES", t0="@limitées:end-0.1", rot=-8, size=56, dy=330))]),
    # ------------------------------------------------------------ 2003
    dict(at="Puis, en mars", date="20 MARS 2003", place="IRAK", bg="paper", trans="punch", cam=cam(1.0, 1.04),
         props=[dict(type="calendar", x=540, y=860, head="MARS 2003", to=20, size=200, t0=0, w=480, h=540, sub="INVASION DE L'IRAK")]),
    dict(at="une invasion", bg="desert", bgOpts={"tanks": "left", "jets": True}, trans="whip", cam=cam(1.0, 1.06),
         actors=[A("us1", 0, s=1.35, path=[[0, -80], [2.6, 330]], moveAction="march", autoTurn=False, face="stern"),
                 A("us2", 0, s=1.35, path=[[0, 260], [2.6, 700]], moveAction="march", autoTurn=False, face="stern")],
         overlay=[label("ÉTATS-UNIS", "@États-Unis", red=True), dict(type="stamp", text="RÉGIME RENVERSÉ", x=540, y=1130, rot=-6, size=46, t0="@renverse")]),
    dict(at="Bagdad tombe", date="9 AVRIL 2003", place="BAGDAD · PLACE FIRDOS", bg="firdos", bgOpts={"fall": "@tombe", "rope": True}, trans="cut", cam=cam(1.0, 1.04),
         actors=[A("ami", 140, s=1.0, face="shocked", action="hands_head", z=1), A("toi", 930, s=1.05, face="shocked", action="point_up", z=1)],
         fx=[dict(type="shake", t="@avril", d=0.5, amp=10)], sfx=[["@avril", "thud", -16]]),
    dict(at="Saddam Hussein est capturé", date="13 DÉCEMBRE 2003", place="PRÈS DE TIKRIT", bg="dark", trans="cut", cam=cam(1.0, 1.05),
         props=[dict(type="portrait", id="saddam_cap", x=540, y=860, w=440, h=560, gray=True, face="sad", frame="#5a5854", bg="#4a4842")],
         overlay=[dict(type="stamp", text="CAPTURÉ", x=540, y=1000, rot=-6, size=60, t0="@capturé")]),
    dict(at="Après vingt-quatre", date="1979 – 2003", place="IRAK", bg="firdos", bgOpts={"empty": True}, trans="fade", cam=cam(1.0, 1.05),
         props=[card("1979", "PRÉSIDENT", x=290, w=330, t0=0.1, y=690), dict(type="arrow", x0=480, y0=690, x1=590, y1=690, t0="@vingt-quatre"),
                card("2003", "FIN DU RÈGNE", x=790, w=330, y=690, t0="@fin", border="#c8262b", color="#ff5a5a"),
                dict(type="counter", x=540, y=900, to=24, label="ANS DE POUVOIR", t0="@vingt-quatre", dur=1.0, w=420, h=170)]),
    # ------------------------------------------------------------ conclusion
    dict(at="Mais pour des millions", date="APRÈS 2003", place="IRAK", bg="baghdad", bgOpts={"grey": True, "smoke": True}, trans="fade", cam=cam(1.0, 1.05),
         actors=[A("femme", 230, s=1.3, face="sad", action="idle", turn=0.3), A("toi", 540, s=1.4, face="sad", action="idle"), A("fille", 840, s=1.3, face="sad", action="idle", turn=-0.3)]),
    dict(at="les conséquences", bg="baghdad", bgOpts={"grey": True, "smoke": True}, trans="cut",
         cam=dict(keys=[[0, {"z": 1.0, "x": 0, "y": 0}], [4.0, {"z": 1.06, "x": 0, "y": 0}]], ease="io"),
         actors=[A("femme", 230, s=1.3, face="sad", action="mourn"), A("toi", 540, s=1.4, face="sad", action="idle", acts=[["@chute", {"lookY": -0.6}]]), A("fille", 840, s=1.3, face="cry", action="cry")],
         props=[card("GUERRES", "1980 – 2003", x=290, w=360, t0="@guerres"), card("DICTATURE", "1979 – 2003", x=790, w=360, t0="@dictature", border="#c8262b", color="#ff5a5a")],
         fx=[dict(type="darken", t="@chute:end", to=0.35, d=0.6)]),
]
