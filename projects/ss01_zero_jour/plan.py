"""« Combien de temps tiens-tu sans salaire ? » — vidéo 1 : ZÉRO JOUR.

Grammaire copiée de la référence : caméra fixe, personnages en bas (pieds ~1720), éléments qui
popent un par un au-dessus d'eux puis rétrécissent jusqu'à 0 (s.clear) avant le groupe suivant.
"""

FEET = 1720
MOM = dict(skin="b", shirt="#F08A70", pants="#4B3F8C", hair="long", hairColor="#1A1412")
KID = dict(skin="b", shirt="#F2C542", pants="#4B3F8C", hair="bun", hairColor="#1A1412")
DAD = dict(skin="a", shirt="#57A55A", pants="#3E3A7A", hair="short", hairColor="#1A1412")
GREYS = [dict(skin="d", hair=h) for h in ("short", "long", "bald", "curly")]
RED, YEL, WHITE = "#E8382E", "#FFD21F", "#FFFFFF"


def family(s, x=230, kid=True, e1="worried", e2="worried", **kw):
    s.char(x, FEET, 1.0, look=MOM, expr=e1, seed=5, **kw)
    if kid:
        s.char(x + 230, FEET, 0.68, look=KID, expr=e2, seed=3, **kw)


def head(s, cue, small, big=None, y=560, big_col=RED, size=100):
    """Reference text block: small white line + big coloured line under it."""
    out = [s.add("label", cue, text=small, x=540, y=y, size=46)]
    if big:
        out.append(s.add("title", (cue, 0.25), text=big, y=y + 120, size=size, color=big_col))
    return out


def build(p):
    # Règle : 1 plan = 1 phrase ; chaque image pope sur le mot qu'elle illustre ; les textes sont
    # calés sur le DÉBUT de l'idée ; rien n'apparaît avant d'être dit (voir REGLES_SYNCHRO.md).

    # 1 — « Combien de temps tiens-tu sans salaire ? Zéro jour ! »
    s = p.shot("Combien", "pyramid", nocap=True,
               cam=[{"t": 0, "x": 540, "y": 1500, "z": 2.1}, {"t": 0.45, "x": 540, "y": 960, "z": 1.0, "ease": "out"},
                    {"t": ("Zéro", -0.05), "x": 540, "y": 960, "z": 1.0},
                    {"t": ("Zéro", 0.3), "x": 540, "y": 1640, "z": 2.5, "ease": "out"}])
    s.add("title", 0.0, text="COMBIEN DE TEMPS", y=640, size=92, until=("Zéro", 0.25))
    s.add("title", "tiens-tu", text="TIENS-TU SANS", y=745, size=92, until=("Zéro", 0.25))
    s.add("title", "salaire", text="SALAIRE ?", y=850, size=92, until=("Zéro", 0.25))
    s.add("title", ("Zéro", 0.25), text="ZÉRO", y=480, size=150, color=YEL)
    s.add("title", "jour", text="JOUR !", y=640, size=150, color=RED)

    # 2 — « Cette classe n'a pas un seul euro de côté. »
    s = p.shot("Cette classe", "room", bgOpts={"rug": True, "rugX": 330})
    family(s)
    head(s, "pas", "PAS UN SEUL", "EURO DE CÔTÉ")
    s.prop("piggy", 760, 1150, 1.3, "seul", text="0 €")
    s.prop("redx", 760, 1090, 1.4, ("euro", 0.15))

    # 3 — « Le salaire tombe le premier du mois, et le dix, il est déjà parti. »
    s = p.shot("Le salaire tombe", "room", bgOpts={"frame": False, "plant": False})
    s.char(230, FEET, 1.0, look=MOM, expr="happy", seed=5, until="déjà")
    s.char(230, FEET, 1.0, "déjà", look=MOM, expr="shock", seed=5, anim="none")
    s.prop("envelope", 790, 1400, 1.2, "salaire", text="salaire", anim="drop", out="parti", sfx="cash", gain=-26)
    s.prop("calendar", 790, 1000, 1.2, "premier", head="mois", text="1", until="dix")
    s.prop("calendar", 790, 1000, 1.2, "dix", head="mois", text="10", anim="stamp")
    s.add("title", "déjà", text="DÉJÀ PARTI !", y=520, size=110, color=RED)

    # 4 — « Le loyer, l'électricité, les courses, le téléphone, le crédit de la voiture. »
    s = p.shot("Le loyer", "planks", bgOpts={"window": False, "bulb": False})
    family(s, x=170, e1="sad", e2="sad")
    for (name, x, y, sc, cue, lab, kw) in [("house", 420, 640, 0.6, "loyer", "loyer", {}),
                                           ("bolt", 800, 640, 0.85, "l'électricité", "électricité", {}),
                                           ("foodbag", 420, 1010, 1.1, "courses", "courses", {}),
                                           ("phone", 800, 1010, 0.8, "téléphone", "téléphone", {"big": False}),
                                           ("car", 800, 1330, 0.8, "crédit", "crédit auto", {})]:
        s.prop(name, x, y, sc, cue, **kw)
        s.add("label", cue, text=lab, x=x, y=y + 46, size=36)

    # 5 — « Ils travaillent, mais souvent à temps partiel, en intérim ou en horaires décalés : »
    s = p.shot("Ils travaillent", "city")
    s.char(260, FEET, 1.0, look=DAD, expr="tired", hold="briefcase", seed=2)
    s.add("banner", "temps", text="temps partiel", color="orange", y=460, size=40)
    s.add("banner", "intérim", text="intérim", color="blue", y=580, size=40)
    s.add("banner", "horaires", text="horaires décalés", color="purple", y=700, size=40)

    # 6 — « caissier, agent d'entretien, livreur, aide à domicile, préparateur de commandes. »
    s = p.shot("caissier", "city")
    jobs = [("caissier", dict(skin="c", shirt="#E0453A", hair="short"), "caissier"),
            ("agent", dict(skin="a", shirt="#5EA0E0", hair="bun"), "entretien"),
            ("livreur", dict(skin="b", shirt="#2E8B57", hair="cap", hairColor="#2E8B57"), "livreur"),
            ("aide", dict(skin="d", shirt="#F5A6B8", hair="long", hairColor="#6B4A2E"), "aide à domicile"),
            ("préparateur", dict(skin="b", shirt="#F2C542", hair="short", vest="#F28C28"), "préparateur")]
    for i, (cue, look, lab) in enumerate(jobs):
        x = 120 + i * 210
        s.char(x, FEET, 0.6, cue, look=look, seed=len(lab))
        s.add("badge", cue, text=lab.upper(), x=x, y=FEET - 390 - (70 if i % 2 else 0), size=26, bg="#27365E")

    # 7 — « Ils louent un petit appartement, parfois trop petit pour toute la famille. »
    s = p.shot("Ils louent", "city")
    s.char(150, FEET, 0.95, look=DAD, expr="neutral", seed=2)
    s.char(340, FEET, 0.92, look=MOM, expr="neutral", seed=5)
    s.add("label", "petit", text="UN PETIT APPARTEMENT", x=540, y=420, size=46)
    s.prop("hlm", 800, 1500, 0.8, "appartement")
    s.add("title", "trop", text="TROP PETIT !", y=540, size=100, color=RED)
    s.char(500, FEET, 0.62, "toute", look=KID, expr="worried", seed=3)
    s.char(620, FEET, 0.56, ("toute", 0.15), look=dict(KID, shirt="#5EA0E0", hair="short"), expr="shock", seed=4)

    # 8 — « Le compte bancaire vit à découvert. »
    s = p.shot("Le compte bancaire", "room", bgOpts={"plant": False})
    s.char(230, FEET, 1.0, look=MOM, expr="worried", seed=5)
    s.prop("phone", 740, 1560, 1.15, "compte", big=True, screen="#F4F6FA", icons=[{"text": "MON COMPTE", "size": 36}])
    s.add("title", "vit", text="À DÉCOUVERT", y=480, size=110, color=RED)
    s.add("badge", ("vit", 0.2), text="-127 €", x=740, y=1080, size=80, bg="#fff", color=RED)

    # 9 — « Les frais bancaires, les agios, les petits crédits en ligne pour finir le mois. »
    s = p.shot("Les frais", "room", bgOpts={"plant": False})
    s.char(230, FEET, 1.0, look=MOM, expr="worried", hold="phone", pose="phone", seed=5)
    for i, (cue, txt) in enumerate([("frais", "FRAIS BANCAIRES"), ("agios", "AGIOS"), ("petits", "PETITS CRÉDITS")]):
        s.add("badge", cue, text=txt, x=700, y=650 + i * 150, size=46, bg=RED)
    s.add("banner", "pour finir", text="pour finir le mois", color="navy", y=400, size=40)

    # 10 — « Et quand ça ne suffit plus, on paie en plusieurs fois : le frigo, le téléphone, même les courses. »
    s = p.shot("Et quand", "room", bgOpts={"frame": False, "plant": False})
    s.char(540, FEET, 1.0, look=MOM, expr="worried", seed=5, out=("frigo", -0.2))
    s.add("label", "suffit", text="ÇA NE SUFFIT PLUS", x=540, y=900, size=56, color=WHITE, out=("frigo", -0.2))
    head(s, "paie", "ON PAIE EN", "PLUSIEURS FOIS", y=380)
    for name, x, y, sc, cue, kw in [("fridge", 220, 1700, 1.15, "frigo", {}), ("phone", 540, 1500, 1.1, "le téléphone", {"big": False}),
                                    ("foodbag", 860, 1650, 1.6, "même", {})]:
        s.prop(name, x, y, sc, cue, **kw)
        s.add("badge", (cue, 0.15), text="4X", x=x, y=(1000 if name == "fridge" else 1080), size=56, bg="#1F1F24", color=YEL)

    # 11 — « Ils font les courses en comptant chaque article dans le panier. »
    s = p.shot("Ils font", "planks", bgOpts={"bulb": False})
    s.char(230, FEET, 1.0, look=MOM, expr="worried", hold="bag", seed=5)
    for i, (t, x, y, cue) in enumerate([("1,20 €", 560, 900, "comptant"), ("2,49 €", 840, 820, "chaque"), ("0,99 €", 720, 1080, "article")]):
        s.add("badge", cue, text=t, x=x, y=y, size=58, bg="#fff", color="#1F1F24")
    s.add("title", "chaque", text="CHAQUE ARTICLE", y=520, size=96, color=YEL)

    # 12 — « Le frigo se remplit le jour de la paie et se vide avant la fin de la semaine. »
    s = p.shot("Le frigo se remplit", "room", bgOpts={"frame": False, "plant": False})
    s.prop("fridgeOpen", 740, 1720, 1.25, "frigo", empty="vide")
    s.char(230, FEET, 1.0, look=MOM, expr="happy", seed=5, until="vide")
    s.char(230, FEET, 1.0, "vide", look=MOM, expr="sad", seed=5, anim="none")
    s.add("banner", "jour", text="jour de paie", color="green", y=420, size=40, out="vide")
    s.add("banner", "vide", text="avant la fin de la semaine", color="red", y=420, size=40)

    # 13 — « Pas de vacances. » (plan court : un seul élément fort, dès le début)
    s = p.shot("Pas de vacances", "beach")
    s.prop("parasol", 740, 1600, 1.2)
    s.prop("redx", 740, 1250, 1.5, 0.1)
    s.char(230, FEET, 1.0, look=MOM, expr="sad", seed=5)
    s.add("title", 0.05, text="PAS DE VACANCES", y=480, size=100, color=RED)

    # 14 — « Le restaurant, c'est pour un anniversaire, une fois par an. »
    s = p.shot("Le restaurant", "room", bgOpts={"plant": False})
    family(s, e1="happy", e2="happy")
    s.prop("plate", 780, 1420, 1.0, "restaurant")
    s.prop("cake", 780, 1380, 1.0, "anniversaire")
    s.add("banner", "une fois", text="une fois par an", color="purple", y=420, size=40)
    s.prop("calendar", 800, 900, 0.9, ("une fois", 0.2), head="an", text="1")

    # 15 — « Vu de l'extérieur, on dirait qu'ils ont tout : un travail, un téléphone, un logement. »
    s = p.shot("Vu de l'extérieur", "city")
    s.add("banner", 0.05, text="vu de l'extérieur", color="green", y=420, size=40)
    s.char(230, FEET, 1.0, look=DAD, expr="happy", seed=2)
    for name, x, y, sc, cue in [("briefcase", 700, 760, 0.9, "travail"), ("phone", 700, 1060, 0.7, "un téléphone"),
                                ("house", 700, 1360, 0.55, ("logement", -0.3))]:
        s.prop(name, x, y, sc, cue, **({"big": False} if name == "phone" else {}))
        s.prop("check", x + 190, y - 30, 0.8, (cue, 0.12) if isinstance(cue, str) else (cue[0], cue[1] + 0.12), sfx="none")

    # 16 — « Mais en réalité, ils marchent sur un fil. »
    s = p.shot("Mais en réalité", "night_sky")
    s.prop("rope", 540, 1400, 1.0)
    s.char(540, 1400, 1.0, look=DAD, expr="worried", pose="cheer", sway=7, seed=2, symbol="sweat")
    s.add("title", "marchent", text="SUR UN FIL", y=480, size=120, color=YEL)

    # 17 — « Une machine à laver qui tombe en panne, c'est une crise. »
    s = p.shot("Une machine", "room", bgOpts={"plant": False})
    s.prop("washer", 740, 1720, 1.4, "machine")
    s.char(230, FEET, 1.0, look=MOM, expr="neutral", seed=5, until="panne")
    s.char(230, FEET, 1.0, "panne", look=MOM, expr="shock", seed=5, anim="none")
    s.add("stamp", "panne", text="en panne", x=740, y=1250, rot=-12)
    s.add("title", "c'est", text="CRISE !", y=480, size=130, color=RED)

    # 18 — « Une amende, c'est un mois de retard sur le loyer. »
    s = p.shot("Une amende", "planks", bgOpts={"bulb": False, "window": False})
    s.char(230, FEET, 1.0, look=DAD, expr="shock", seed=2)
    s.prop("envelope", 600, 1000, 0.95, "amende", text="amende", anim="drop", sfx="thud", gain=-24)
    s.prop("calendar", 870, 1350, 1.0, "mois", head="loyer", text="+30")
    head(s, "mois", "UN MOIS DE", "RETARD", y=420)

    # 19 — « Une semaine d'arrêt maladie, et la paie ne suffit plus. »
    s = p.shot("Une semaine", "room", bgOpts={"frame": False})
    s.char(230, FEET, 1.0, look=DAD, expr="tired", symbol="sweat", seed=2)
    s.add("banner", "d'arrêt", text="arrêt maladie", color="blue", y=420, size=40)
    s.prop("bed", 720, 1700, 2.0, "d'arrêt")
    s.prop("thermo", 740, 1350, 1.0, "maladie")
    s.add("title", "paie", text="LA PAIE NE SUFFIT PLUS", y=560, size=70, color=RED)

    # 20 — « Un jour sans salaire, c'est un jour de dettes en plus. »
    s = p.shot("Un jour sans", "planks", bgOpts={"window": False})
    s.char(200, FEET, 1.0, look=DAD, expr="sad", seed=2)
    s.add("label", "jour", text="UN JOUR SANS SALAIRE", x=540, y=420, size=46)
    s.add("title", "c'est", text="+ DE DETTES", y=540, size=110, color=RED)
    s.prop("bars", 690, 1440, 1.15, "c'est", values=[1, 2, 3, 4, 5], colors=[RED, "#D23B31"], bw=90, gap=30, stagger=0.15,
           labels=["J1", "J2", "J3", "J4", "J5"])

    # 21 — « Beaucoup disent qu'il suffit de mieux gérer son budget. »
    s = p.shot("Beaucoup disent", "city")
    for i, x in enumerate([130, 320, 760, 950]):
        s.char(x, FEET - 30, 0.72, ("Beaucoup", 0.05 + i * 0.1), look=GREYS[i], grey=True, pose="pointL" if x > 540 else "point", seed=i)
    s.char(540, FEET, 0.9, look=MOM, expr="sad", seed=5)
    s.add("bubble", "suffit", text="gère mieux ton budget !", x=540, y=620, size=44)

    # 22 — « Les données disent autre chose. »
    s = p.shot("Les données", "classroom", bgOpts={"board": False})
    s.prop("chalkboard", 540, 1150, 1.3, 0.05, title="les données", bars=[0.4, 0.7, 0.55, 0.9, 0.6], magnifier=True)
    s.add("title", "disent", text="DISENT AUTRE CHOSE", y=1350, size=74, color=YEL)

    # 23 — « Quand presque tout le revenu part dans l'essentiel, il n'y a rien à gérer. »
    s = p.shot("Quand presque", "planks", bgOpts={"window": False, "bulb": False})
    s.char(200, FEET, 1.0, look=MOM, expr="neutral", seed=5, until="rien")
    s.char(200, FEET, 1.0, "rien", look=MOM, expr="sad", seed=5, anim="none")
    s.prop("pie", 700, 1250, 1.0, "revenu", frac=0.95)
    s.add("label", "l'essentiel", text="essentiel", x=700, y=1340, size=46)
    s.add("title", "il n'y", text="RIEN À GÉRER", y=520, size=110, color=RED)

    # 24 — « Et ce n'est pas une minorité : en France, des millions de personnes finissent le mois dans le rouge. »
    s = p.shot("Et ce n'est", "night_sky")
    s.add("title", "pas une", text="PAS UNE MINORITÉ", y=860, size=90, color=WHITE, out=("France", -0.15))
    s.prop("franceMap", 540, 1450, 1.4, "France")
    for i, (x, y) in enumerate([(430, 1000), (620, 1100), (520, 1300), (700, 1450), (380, 1500), (560, 1620), (470, 1200)]):
        s.prop("pin", x, y, 0.7, ("millions", i * 0.08), sfx="none" if i else "blips")
    s.add("badge", "millions", text="DES MILLIONS", x=540, y=420, size=80, color=YEL)
    s.add("title", "finissent", text="DANS LE ROUGE", y=580, size=90, color=RED)

    # 25 — « Ici, pour monter, il faut une seule chose, et c'est la plus difficile : »
    s = p.shot("Ici pour monter", "pyramid", bgOpts={"highlight": 1},
               cam=[{"t": 0, "x": 540, "y": 1640, "z": 2.5}, {"t": 0.45, "x": 540, "y": 960, "z": 1.0, "ease": "out"}])
    s.prop("arrow", 960, 1780, 0.9, "monter", rot=-45, color=YEL, screen=True)
    s.add("label", "une seule", text="UNE SEULE CHOSE", x=540, y=420, size=50)
    s.add("title", "c'est la", text="LA PLUS DIFFICILE", y=540, size=86, color=YEL)

    # 26 — « réussir à mettre de côté, même dix euros, avant que le mois ne prenne tout. »
    s = p.shot("réussir", "room")
    s.char(230, FEET, 1.0, look=MOM, expr="happy", seed=5, until="avant")
    s.char(230, FEET, 1.0, "avant", look=MOM, expr="worried", seed=5, anim="none")
    s.prop("piggy", 740, 1400, 1.3, "mettre")
    head(s, "même", "MÊME", "10 €", y=420, big_col=YEL, size=130)
    s.prop("coin", 720, 1050, 1.0, "dix", text="10", anim="drop", until=("avant", 0.3), sfx="cash", gain=-24)

    # 27 — « Peu y arrivent. Abonne-toi pour la prochaine classe. »
    s = p.shot("Peu y arrivent", "pyramid", bgOpts={"highlight": 2})
    s.add("title", 0.05, text="PEU Y ARRIVENT", y=420, size=90, color=WHITE)
    s.add("button", "Abonne-toi", x=540, y=1260, click="prochaine")
    s.add("label", "pour la prochaine", text="POUR LA PROCHAINE CLASSE", x=540, y=1130, size=44)
    s.prop("arrow", 960, 1800, 0.8, "classe", rot=-45, color=YEL, screen=True)
