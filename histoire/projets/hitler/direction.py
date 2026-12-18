# « Hitler » — direction plan par plan, calée sur la voix off ElevenLabs (input/voiceover.mp3).
# Règles de mise en page (retours du 18/12) :
#   * sous-titres petits, dans une bande réservée (y ≈ 1520–1625) SOUS les pieds des personnages ;
#   * personnages grands (échelle 1,3–1,6), pieds à y ≤ 1460 ;
#   * étiquettes / cartes en HAUT (y ≥ 360), jamais sur un visage ni dans la bande des sous-titres ;
#   * pas de musique, effets sonores très en dessous de la voix.
# Symboles : aucun drapeau à croix gammée ; drapeaux noir-rouge-or (Weimar) puis noir-blanc-rouge (1933–1935).

SERIES = "ROULETTE DE L'HISTOIRE · HITLER"
LANG = "fr"
MUSIC = {"off": True}
SFX_GAIN_DB = -14
CAP_STYLE = {"size": 66, "y": 1300}
LIFT = 240  # the whole scene is raised so captions sit high and visible, under the feet
RED = ["Hitler", "parti", "chancelier", "feu", "opposants", "libertés", "Parlement", "censurés", "interdits", "propagande", "blague",
       "dangereux", "Nuremberg", "Juifs", "voisin", "seconde", "Jeunesses", "violences", "guerre", "restrictions", "rationnés",
       "bombardements", "génocide", "assassinés", "dévastée", "suicide", "capitule", "dictature", "monde"]

GY = 1460  # ground line for feet (keeps every body above the caption band)

YOU = dict(skin="light", hair="short", hairColor="#6b4a2e", hat="kepka", hatC="#5f6168", blush=True)
CAST = {
    "hitler": dict(skin="light", hair="side", hairColor="#3a2a20", mustache="toothbrush", mustacheC="#2e221a", outfit="suit", color="#8a7550",
                   tieC="#3a2a1c", pants="#5e4e36", boots=True, shoes="#231f1d"),
    "toi": dict(YOU, outfit="jacket", color="#55606e", shirtC="#e8e2d2", pants="#3b3f48"),
    "femme": dict(skin="light", female=True, hair="bob", hairColor="#6b4a2e", outfit="dress", color="#7a5a8a", apronC="#ece3cf", blush=True),
    "fils": dict(kid=True, hair="messy", hairColor="#c9a14a", outfit="shirt", color="#efe9dc", pants="#3b3f48", blush=True),
    "fils_hj": dict(kid=True, hair="messy", hairColor="#c9a14a", outfit="pioneer", color="#a08a5a", scarfC="#1d1d1d", pants="#232323", blush=True),
    "garcon2": dict(kid=True, hair="short", hairColor="#4a3424", outfit="pioneer", color="#a08a5a", scarfC="#1d1d1d", pants="#232323"),
    "garcon3": dict(kid=True, hair="side", hairColor="#8a5a30", outfit="pioneer", color="#a08a5a", scarfC="#1d1d1d", pants="#232323"),
    "eleve": dict(kid=True, female=True, hair="bob", hairColor="#8a5a30", outfit="dress", color="#4f6f9a", apronC="#ece3cf"),
    "voisin": dict(skin="light", hair="thin", hairColor="#8a8580", beard=True, glasses=True, outfit="suit", color="#3a3f4f", tieC="#5a2a2a", hat="fedora", hatC="#2f2c2a"),
    "voisine": dict(skin="light", female=True, hair="bun", hairColor="#8a8580", outfit="dress", color="#4a5a6a", apronC="#d9d2c2"),
    "sa1": dict(skin="light", hair="short", outfit="army", color="#8a6d45", pants="#3a2e24", boots=True, hat="army", hatC="#8a6d45", bandC="#5a3e28", badge="round"),
    "sa2": dict(skin="tan", hair="short", outfit="army", color="#86683f", pants="#3a2e24", boots=True, hat="army", hatC="#86683f", bandC="#5a3e28", badge="round", stubble=True),
    "agent": dict(skin="pale", hair="short", outfit="coat", color="#1f1d1c", pants="#1f1d1c", boots=True, hat="fedora", hatC="#1a1918"),
    "soldat1": dict(skin="light", hair="short", outfit="army", color="#6b6f5a", pants="#55594a", boots=True, hat="helmet"),
    "soldat2": dict(skin="tan", hair="short", outfit="army", color="#676b56", pants="#55594a", boots=True, hat="helmet", stubble=True),
    "depute1": dict(skin="light", hair="bald", hairColor="#6b5a4a", outfit="suit", color="#2f3440", glasses=True),
    "depute2": dict(skin="tan", hair="side", hairColor="#2b2523", outfit="suit", color="#3e3a36", mustache=True, mustacheC="#2b2523"),
    "prof": dict(skin="light", hair="thin", hairColor="#6b5a4a", outfit="suit", color="#4a4438", glasses=True),
    "biblio": dict(skin="light", female=True, hair="bun", hairColor="#4a3424", glasses=True, outfit="dress", color="#5a6b5a", apronC="#e3dccb"),
    "ami": dict(skin="tan", hair="side", hairColor="#2b2523", outfit="jacket", color="#6b5a48", pants="#3b3f48", hat="fedora", hatC="#4b4a48"),
    "passant1": dict(skin="light", hair="short", outfit="coat", color="#3e4450", pants="#2f3138", hat="fedora", hatC="#3a3633"),
    "passante1": dict(skin="fair", female=True, hair="bob", hairColor="#2b2523", outfit="coat", color="#6b3a3a"),
    # anonymous roulette candidates (not real people)
    "anon1": dict(skin="light", hair="short", outfit="army", color="#5d6b45", pants="#4b5737", hat="army", medals=4, mustache=True, mustacheC="#5a4a3a"),
    "anon2": dict(skin="tan", hair="bald", outfit="suit", color="#2d2d33", tieC="#6b1f22", glasses=True),
    "anon3": dict(skin="olive", hair="short", outfit="army", color="#6b6440", hat="helmet", beard=True),
    "anon4": dict(skin="fair", hair="side", outfit="suit", color="#3a3f4f", hat="fedora", mustache=True),
}
EXTRAS = ["passant1", "passante1", "ami", "depute1", "depute2", "voisine"]


def A(id, x, y=GY, s=1.4, **kw):
    d = dict(id=id, x=x, y=y, s=s); d.update(kw); return d


def cam(z0=1.0, z1=1.05, x0=0, x1=0, y0=0, y1=0, **kw):
    d = {"from": {"z": z0, "x": x0, "y": y0}, "to": {"z": z1, "x": x1, "y": y1}}; d.update(kw); return d


def label(text, t0=0.2, y=335, red=False, size=26):
    return dict(type="label", text=text, x=540, y=y, size=size, t0=t0, red=red)


SHOTS = [
    # ------------------------------------------------------------ intro
    dict(at="L'un de ces", bg="roulette", noHeader=True, handheld=False, cam=cam(1.0, 1.03),
         roulette=dict(noDots=True, cards=["anon1", "hitler", "anon2", "anon3", "anon4"], winner=1, name="HITLER", spin="@lequel:end", turns=2)),
    dict(at="Adolf Hitler", bg="red", noHeader=True, trans="glitch", cam=cam(1.0, 1.04),
         reveal=dict(id="hitler", name="HITLER", first="ADOLF", last="HITLER", **{"from": "EN ALLEMAGNE"}, lock=0.5, flag="empire", y=1210, s=1.15, flagY=170, nameY=370)),
    # ------------------------------------------------------------ 1933
    dict(at="Berlin", date="JANVIER 1933", place="BERLIN", bg="berlin", bgOpts={"flag": "weimar", "grey": True}, trans="whip",
         cam=cam(1.0, 1.0, y0=-260, y1=0, ease="out3"),
         actors=[A("passant1", 200, 1440, 0.75, path=[[0, 120, 1440], [3.5, 420, 1440]]), A("passante1", 880, 1440, 0.75, path=[[0, 960, 1440], [3.5, 700, 1440]])],
         props=[dict(type="snow", n=60)]),
    dict(at="Tu vis avec", bg="apartment", bgOpts={"radio": True, "radioOn": False}, trans="punch", cam=cam(1.0, 1.05),
         actors=[A("femme", 230, s=1.3, face="happy", action="wave", acts=[[1.0, {"action": "idle"}]]),
                 A("toi", 540, s=1.45, face="happy", action="idle", acts=[[0.6, {"action": "shrug"}], [1.4, {"action": "idle"}]]),
                 A("fils", 850, s=1.35, face="joy", action="cheer")],
         props=[dict(type="reticle", x=540, y=GY - 1.45 * 430, w=1.45 * 290, h=1.45 * 290, label="TOI", t0=0.2)]),
    dict(at="Le 30 janvier", date="30 JANVIER 1933", bg="desk", trans="drop", cam=cam(1.0, 1.05),
         props=[dict(type="newspaper", x=540, y=990, w=625, h=860, name="BERLINER ZEITUNG", head="HITLER CHANCELIER", t0=0)]),
    dict(at="Hitler devient", bg="berlin", bgOpts={"night": True, "gate": True}, trans="flash", cam=cam(1.0, 1.06, y0=40, y1=40),
         actors=[A("hitler", 540, 1360, 1.2, face="smug", action="wave", acts=[["@chancelier", {"action": "fist", "face": "evil"}]])],
         props=[dict(type="crowdBacks", y=1420, rows=2, dy=90, agitate=True, colors=["#3a3532", "#4a4440", "#2f2b29"])],
         overlay=[label("CHANCELIER", "@chancelier", red=True)]),
    dict(at="Au début", bg="apartment", bgOpts={"radio": True}, trans="cut", cam=cam(1.0, 1.05, x0=0, x1=30),
         actors=[A("toi", 420, s=1.5, face="bored", action="read", item="paper", acts=[["@simplement", {"action": "shrug", "face": "smug"}]]),
                 A("femme", 820, s=1.3, face="neutral", action="idle", turn=-0.5, lookX=-0.7)],
         props=[dict(type="bubble", text="UN GOUVERNEMENT\nDE PLUS…", x=640, y=560, t0="@nouveau", size=40, tail="l")]),
    dict(at="Mais le 27", date="27 FÉVRIER 1933", place="BERLIN · REICHSTAG", bg="reichstag", bgOpts={"flag": "weimar", "fire": "@feu"}, trans="punch",
         cam=cam(1.0, 1.08), fx=[dict(type="shake", t="@feu", d=0.5, amp=10)], sfx=[["@feu", "boom", -16]]),
    dict(at="Hitler accuse", bg="reichstag", bgOpts={"fire": 0, "flag": "weimar"}, trans="cut", cam=cam(1.0, 1.05),
         actors=[A("hitler", 300, s=1.45, face="angry", action="point", talk=True),
                 A("depute2", 700, s=1.25, face="scared", action="cower"), A("depute1", 930, s=1.2, face="shocked", action="hands_head")],
         overlay=[label("SES OPPOSANTS ACCUSÉS", "@opposants", red=True)]),
    dict(at="et obtient la suspension", bg="paper", trans="drop", cam=cam(1.0, 1.04),
         props=[dict(type="doc", x=540, y=990, w=699, h=860, head="DÉCRET DU 28 FÉVRIER 1933", title="LIBERTÉS", titleSize=60,
                     rows=["LIBERTÉ D'EXPRESSION", "LIBERTÉ DE LA PRESSE", "LIBERTÉ DE RÉUNION", "SECRET DU COURRIER"], rowSize=34, rowH=78, rowStep=0.12,
                     strike={"0": "@suspension", "1": "@suspension+0.35", "2": "@libertés", "3": "@fondamentales"},
                     stamp=dict(text="SUSPENDUES", t0="@fondamentales:end-0.15", rot=-8, size=54, dy=330))]),
    dict(at="Quelques semaines", date="23 MARS 1933", bg="paper", trans="cut", cam=cam(1.04, 1.0, ease="out3"),
         props=[dict(type="calendar", x=540, y=860, head="MARS 1933", to=23, size=200, t0=0, sub="LOI DES PLEINS POUVOIRS", w=480, h=540)]),
    dict(at="il peut gouverner", bg="reichstag", bgOpts={"night": False}, trans="whip", cam=cam(1.0, 1.06),
         actors=[A("hitler", 540, s=1.25, face="smug", action="idle", acts=[["@contrôle", {"action": "stop", "face": "evil"}]])],
         props=[dict(type="card", x=540, y=630, w=440, h=100, title="PARLEMENT", sub="CONTRÔLE", t0=0.1, cross="@contrôle")]),
    # ------------------------------------------------------------ censure & propagande
    dict(at="Les journaux", date="1933", place="ALLEMAGNE", bg="desk", trans="drop", cam=cam(1.0, 1.05),
         props=[dict(type="newspaper", x=540, y=990, w=625, h=860, name="DIE ZEITUNG", head="NACHRICHTEN", t0=0, censor="@censurés"),
                dict(type="stamp", text="CENSURÉ", x=540, y=1420, rot=-7, size=56, t0="@censurés+0.4")]),
    dict(at="les livres interdits", bg="library", bgOpts={"gaps": 0.3}, trans="whip", cam=cam(1.0, 1.05),
         actors=[A("sa1", 330, s=1.4, face="stern", action="hold_up", item="book"), A("biblio", 820, s=1.3, face="sad", action="tremble")],
         props=[dict(type="crate", x=560, y=GY, fill=[0.2, 2.2], text="VERBOTEN")]),
    dict(at="et la radio", bg="apartment", bgOpts={"radio": False}, trans="cut", cam=cam(1.0, 1.06),
         props=[dict(type="table", x=540, y=1040, w=460), dict(type="radio", x=540, y=1040, s=1.3)],
         actors=[A("toi", 200, s=1.35, face="bored", action="idle", turn=0.5, lookX=0.8), A("femme", 880, s=1.25, face="worried", action="idle", turn=-0.5, lookX=-0.8)],
         overlay=[label("PROPAGANDE", "@propagande", red=True)]),
    dict(at="Même raconter", bg="berlin", bgOpts={"gate": False}, trans="whip", cam=cam(1.0, 1.05),
         actors=[A("toi", 330, s=1.45, face="joy", action="talk", talk=True), A("ami", 740, s=1.4, face="joy", action="shrug"),
                 A("agent", 980, 1300, 0.9, face="smug", action="idle", turn=-0.7, lookX=-1.0, z=-1)],
         props=[dict(type="bubble", text="HA HA !", x=760, y=520, t0="@blague", size=48)]),
    dict(at="peut devenir", bg="berlin", bgOpts={"gate": False}, trans="punch", cam=cam(1.05, 1.12, y0=-40, y1=-40),
         actors=[A("agent", 540, s=1.55, face="evil", action="write", item="pen")],
         props=[dict(type="symbol", kind="!", x=850, y=560, t0="@dangereux")], fx=[dict(type="redflash", t="@dangereux")]),
    # ------------------------------------------------------------ 1935
    dict(at="En 1935", date="15 SEPTEMBRE 1935", place="NUREMBERG", bg="paper", trans="drop", cam=cam(1.0, 1.04),
         props=[dict(type="doc", x=540, y=990, w=699, h=860, head="REICHSGESETZBLATT · 1935", title="LOIS DE NUREMBERG", titleSize=58,
                     rows=["CITOYENNETÉ DU REICH", "DROIT DE VOTE", "MARIAGE LIBRE", "FONCTION PUBLIQUE"], rowSize=34, rowH=78, rowStep=0.15,
                     strike={"0": "@excluent", "1": "@excluent+0.4", "2": "@nombreux", "3": "@droits"})]),
    dict(at="Ton voisin", place="BERLIN · TON IMMEUBLE", bg="apartment", bgOpts={"radio": False}, trans="whip", cam=cam(1.0, 1.05),
         propsBack=[dict(type="door", x=600, y=1180, w=240, h=480, col="#6b4a2e")],
         actors=[A("voisin", 700, s=1.45, face="happy", action="wave", acts=[[1.2, {"action": "idle"}]]), A("toi", 260, s=1.4, face="happy", action="wave", turn=0.4, lookX=0.6)],
         overlay=[label("TON VOISIN", 0.2)]),
    dict(at="devient officiellement", bg="apartment", bgOpts={"radio": False}, trans="cut", cam=cam(1.0, 1.04),
         propsBack=[dict(type="door", x=600, y=1180, w=240, h=480, col="#6b4a2e")],
         props=[dict(type="card", x=540, y=630, w=460, h=100, title="CITOYEN DU REICH", sub="1935", t0=0.1, cross="@seconde")],
         actors=[A("voisin", 540, s=1.3, face="sad", action="hold", item="paper")]),
    # ------------------------------------------------------------ école & jeunesse
    dict(at="À l'école", date="1935–1938", place="TON QUARTIER", bg="classroom", bgOpts={"portrait": "hitler", "board": ["NOUVEAU", "PROGRAMME"]}, trans="whip", cam=cam(1.0, 1.05),
         actors=[A("prof", 280, s=1.4, face="stern", action="point_up"), A("fils", 640, s=1.3, face="worried", action="idle", turn=-0.4, lookX=-0.6), A("eleve", 880, s=1.25, face="worried", action="idle", turn=-0.5, lookX=-0.7)]),
    dict(at="Les garçons", bg="berlin", bgOpts={"gate": False}, trans="cut", cam=cam(1.0, 1.04),
         actors=[A("garcon2", 0, s=1.3, path=[[0, -150], [3.2, 300]], moveAction="march", autoTurn=False, face="stern"),
                 A("fils_hj", 0, s=1.35, path=[[0, 150], [3.2, 600]], moveAction="march", autoTurn=False, face="worried"),
                 A("garcon3", 0, s=1.3, path=[[0, 450], [3.2, 900]], moveAction="march", autoTurn=False, face="stern")],
         overlay=[label("JEUNESSES HITLÉRIENNES", "@Jeunesses", red=True)], sfx=[[0, "drumroll", -18, 3.0]]),
    dict(at="En 1938", date="9–10 NOVEMBRE 1938", place="ALLEMAGNE", bg="street_night", bgOpts={"broken": True, "smoke": False}, trans="flash", cam=cam(1.08, 1.0, ease="out3"),
         actors=[A("sa1", 0, 1300, 0.8, path=[[0, 420, 1300], [3.0, -150, 1300]], moveAction="march", face="stern"),
                 A("sa2", 0, 1300, 0.8, path=[[0, 620, 1300], [3.0, 60, 1300]], moveAction="march", face="stern")],
         overlay=[label("NOVEMBRE 1938", "@novembre", red=True)]),
    dict(at="frappent les communautés", bg="street_night", bgOpts={"broken": True, "smoke": True}, trans="cut", cam=cam(1.0, 1.05),
         actors=[A("voisine", 330, s=1.35, face="cry", action="cry"), A("voisin", 720, s=1.45, face="sad", action="mourn")]),
    # ------------------------------------------------------------ guerre
    dict(at="Puis, en septembre", date="1ER SEPTEMBRE 1939", place="ALLEMAGNE", bg="paper", trans="punch", cam=cam(1.0, 1.04),
         props=[dict(type="calendar", x=540, y=860, head="SEPTEMBRE 1939", to=1, size=220, t0=0, w=480, h=540, sub="DÉBUT DE LA GUERRE")]),
    dict(at="la guerre commence", bg="berlin", bgOpts={"gate": True, "grey": True}, trans="flash", cam=cam(1.0, 1.06),
         actors=[A("soldat1", 0, s=1.35, path=[[0, -100], [2.2, 300]], moveAction="march", autoTurn=False, face="stern"),
                 A("soldat2", 0, s=1.35, path=[[0, 220], [2.2, 640]], moveAction="march", autoTurn=False, face="stern")],
         overlay=[label("GUERRE", "@guerre", red=True, size=34)], fx=[dict(type="shake", t="@guerre", d=0.4, amp=8)]),
    dict(at="Les restrictions", bg="paper", trans="drop", cam=cam(1.0, 1.04),
         props=[dict(type="doc", x=540, y=990, w=662, h=860, head="DEUTSCHES REICH · 1939", title="CARTE DE RATIONNEMENT", titleSize=48,
                     rows=[["PAIN", "COUPON"], ["VIANDE", "COUPON"], ["BEURRE", "COUPON"], ["SUCRE", "COUPON"], ["SAVON", "COUPON"]], rowSize=34, rowH=74, rowStep=0.15)]),
    dict(at="les produits", bg="berlin", bgOpts={"gate": False, "grey": True}, trans="cut", cam=cam(1.0, 1.05),
         actors=[A("femme", 260, s=1.35, face="worried", action="hold", item="bowl"), A("voisine", 560, s=1.3, face="sad", action="idle"), A("passant1", 850, s=1.3, face="bored", action="idle")],
         overlay=[dict(type="stamp", text="RATIONNÉ", x=540, y=400, rot=-6, size=52, t0="@rationnés")]),
    dict(at="et les bombardements", date="1940–1945", place="VILLES ALLEMANDES", bg="bombing", trans="whip", cam=cam(1.0, 1.06), fx=[dict(type="shake", t="@bombardements+0.2", d=0.5, amp=8)], sfx=[["@bombardements", "boom", -18]]),
    dict(at="menacent les villes", bg="cellar", bgOpts={"bombs": True}, trans="cut", cam=cam(1.0, 1.05),
         actors=[A("femme", 260, s=1.3, face="scared", action="cower"), A("fils", 540, s=1.3, face="scared", action="hands_head"), A("toi", 820, s=1.4, face="worried", action="tremble", turn=-0.3, lookY=-0.8)],
         fx=[dict(type="shake", t=0.5, d=0.4, amp=6)]),
    # ------------------------------------------------------------ Shoah (sobre, non graphique)
    dict(at="Pendant ce temps", date="1941–1945", place="EUROPE", bg="tracks", trans="fade", quiet=True, cam=cam(1.0, 1.06, y0=0, y1=-30),
         props=[dict(type="train", x0=-500, x1=1700, y=1080, t0=0, dur=6.0, n=5, s=0.55)],
         overlay=[dict(type="label", text="LA SHOAH", x=540, y=380, size=30, t0="@génocide")], sfx=[[0, "wind", -22, 4.0]]),
    dict(at="Six millions", bg="memorial", bgOpts={"candles": 0}, trans="fade", quiet=True, cam=cam(1.0, 1.05),
         props=[dict(type="candles", x=540, y=1150, n=7, dx=140, s=1.0, t0=0, step=0.35)],
         overlay=[dict(type="title", lines=[dict(text="6 000 000", y=560, size=110, color="#f2ead8", stroke=0), dict(text="JUIFS ASSASSINÉS", y=680, size=40, color="#cfc6b6", stroke=0, dt=0.4)], t0=0.1)]),
    # ------------------------------------------------------------ 1945
    dict(at="En 1945", date="1945", place="BERLIN", bg="ruins", bgOpts={"gate": True}, trans="fade", cam=cam(1.12, 1.0, ease="out3"),
         sfx=[[0, "wind", -18, 3.0]]),
    dict(at="Hitler se suicide", date="30 AVRIL 1945", bg="dark", trans="cut", cam=cam(1.0, 1.05),
         props=[dict(type="portrait", id="hitler", x=540, y=860, w=440, h=560, gray=True, face="stern", frame="#5a5854", bg="#4a4842")],
         overlay=[dict(type="stamp", text="30 AVRIL 1945", x=540, y=1000, rot=-6, size=52, t0="@suicide")], fx=[dict(type="darken", t="@suicide", to=0.25, d=0.8)]),
    dict(at="et l'Allemagne capitule", date="8 MAI 1945", place="BERLIN-KARLSHORST", bg="ruins", bgOpts={"whiteflag": True}, trans="whip", cam=cam(1.0, 1.04),
         props=[dict(type="doc", x=540, y=990, w=644, h=860, head="8 MAI 1945", title="CAPITULATION", titleSize=64, rows=["~", "~", "~", "~"], rowStep=0.1, sign="@capitule+0.3",
                     stamp=dict(text="FIN DE LA GUERRE EN EUROPE", t0="@mai", rot=-6, size=38, dy=310))]),
    # ------------------------------------------------------------ conclusion
    dict(at="En douze ans", date="1933 – 1945", place="ALLEMAGNE", bg="ruins", trans="fade", cam=cam(1.0, 1.05),
         actors=[A("femme", 270, s=1.3, face="sad", action="idle", turn=0.3), A("toi", 540, s=1.3, face="sad", action="idle"), A("fils", 810, s=1.3, face="sad", action="idle", turn=-0.3)],
         props=[dict(type="card", x=290, y=630, w=360, h=100, title="DÉMOCRATIE", sub="1933", t0="@démocratie", cross="@dictature"),
                dict(type="arrow", x0=480, y0=630, x1=590, y1=630, t0="@dictature"),
                dict(type="card", x=790, y=630, w=360, h=100, title="DICTATURE", sub="1933–1945", t0="@dictature", border="#c8262b", color="#ff5a5a")]),
    dict(at="puis à une guerre", bg="ruins", bgOpts={"gate": True}, trans="cut",
         cam=dict(keys=[[0, {"z": 1.0, "x": 0, "y": 0}], [3.5, {"z": 1.05, "x": 0, "y": 0}]], ease="io"),
         actors=[A("femme", 270, s=1.3, face="sad", action="mourn"), A("toi", 540, s=1.3, face="sad", action="idle", acts=[["@monde", {"lookY": -0.8}]]), A("fils", 810, s=1.3, face="cry", action="cry")],
         props=[dict(type="card", x=540, y=630, w=620, h=100, title="GUERRE MONDIALE", sub="1939–1945", t0="@guerre", border="#c8262b", color="#ff5a5a")],
         fx=[dict(type="darken", t="@entier:end", to=0.35, d=0.8)]),
]
