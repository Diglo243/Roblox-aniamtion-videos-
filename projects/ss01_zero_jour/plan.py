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
    # 1 — HOOK : pyramide entière, titre ligne à ligne, puis zoom rapide sur l'étage du bas
    s = p.shot("Combien", "pyramid", nocap=True,
               cam=[{"t": 0, "x": 540, "y": 1500, "z": 2.1}, {"t": 0.45, "x": 540, "y": 960, "z": 1.0, "ease": "out"},
                    {"t": ("Zéro", -0.25), "x": 540, "y": 960, "z": 1.0},
                    {"t": ("Zéro", 0.1), "x": 540, "y": 1640, "z": 2.5, "ease": "out"}])
    s.add("title", 0.0, text="COMBIEN DE TEMPS", y=640, size=92, until=("Zéro", -0.2))
    s.add("title", "tiens-tu", text="TIENS-TU SANS", y=745, size=92, until=("Zéro", -0.2))
    s.add("title", "salaire", text="SALAIRE ?", y=850, size=92, until=("Zéro", -0.2))
    s.add("title", "Zéro", text="ZÉRO", y=480, size=150, color=YEL)
    s.add("title", "jour", text="JOUR !", y=640, size=150, color=RED)

    # 2 — pas un seul euro de côté
    s = p.shot("Cette classe", "room", bgOpts={"rug": True, "rugX": 330})
    family(s)
    s.prop("piggy", 760, 1060, 1.3, "seul", text="0 €")
    s.prop("redx", 760, 1000, 1.4, "euro")
    head(s, "pas", "PAS UN SEUL", "EURO DE CÔTÉ")

    # 3 — le salaire tombe le 1er… le 10 il est parti
    s = p.shot("Le salaire tombe", "room", bgOpts={"frame": False, "plant": False})
    mom = s.char(230, FEET, 1.0, look=MOM, expr="neutral", seed=5, until="déjà")
    s.prop("envelope", 720, 1080, 1.3, "salaire", text="salaire", anim="drop", sfx="cash", gain=-26)
    s.prop("calendar", 820, 760, 1.2, "premier", head="mois", text="1", until="dix")
    s.prop("calendar", 820, 760, 1.2, "dix", head="mois", text="10", anim="stamp")
    s.clear(("déjà", -0.15))
    s.add("title", "déjà", text="DÉJÀ PARTI !", y=760, size=110, color=RED)
    s.char(230, FEET, 1.0, "déjà", look=MOM, expr="shock", seed=5, anim="none")

    # 4 — tout part : loyer, électricité, courses, téléphone, crédit auto
    s = p.shot("Le loyer", "planks", bgOpts={"window": False, "bulb": False})
    family(s, x=170, e1="sad", e2="sad")
    s.add("banner", 0.0, text="tout part", color="red", y=300, size=34)
    for (name, x, y, sc, cue, lab, kw) in [("house", 420, 780, 0.6, "loyer", "loyer", {}),
                                           ("bolt", 800, 780, 0.85, "l'électricité", "électricité", {}),
                                           ("foodbag", 420, 1130, 1.1, "courses", "courses", {}),
                                           ("phone", 800, 1130, 0.8, "téléphone", "téléphone", {"big": False}),
                                           ("car", 800, 1430, 0.8, "crédit", "crédit auto", {})]:
        s.prop(name, x, y, sc, cue, **kw)
        s.add("label", cue, text=lab, x=x, y=y + 46, size=36)

    # 5 — contrats précaires
    s = p.shot("Ils travaillent", "city")
    s.char(260, FEET, 1.0, look=DAD, expr="tired", seed=2)
    s.prop("clock", 760, 1080, 1.1, "travaillent")
    s.add("banner", "partiel", text="temps partiel", color="orange", y=420, size=34)
    s.add("banner", "intérim", text="intérim", color="blue", y=520, size=34)
    s.add("banner", "horaires", text="horaires décalés", color="purple", y=620, size=34)

    # 6 — les métiers (alignés, ils popent un par un)
    s = p.shot("caissier", "city")
    jobs = [("caissier", dict(skin="c", shirt="#E0453A", hair="short"), "caissier"),
            ("d'entretien", dict(skin="a", shirt="#5EA0E0", hair="bun"), "entretien"),
            ("livreur", dict(skin="b", shirt="#2E8B57", hair="cap", hairColor="#2E8B57"), "livreur"),
            ("aide", dict(skin="d", shirt="#F5A6B8", hair="long", hairColor="#6B4A2E"), "aide à domicile"),
            ("préparateur", dict(skin="b", shirt="#F2C542", hair="short", vest="#F28C28"), "préparateur")]
    for i, (cue, look, lab) in enumerate(jobs):
        x = 120 + i * 210
        s.char(x, FEET, 0.6, cue, look=look, seed=len(lab))
        s.add("badge", cue, text=lab.upper(), x=x, y=FEET - 390 - (70 if i % 2 else 0), size=26, bg="#27365E")

    # 7 — petit appartement
    s = p.shot("Ils louent", "city")
    s.prop("hlm", 800, 1500, 0.8, "appartement")
    s.char(150, FEET, 0.95, look=DAD, expr="worried", seed=2)
    s.char(340, FEET, 0.92, look=MOM, expr="worried", seed=5)
    s.char(500, FEET, 0.62, "trop", look=KID, expr="worried", seed=3)
    s.char(620, FEET, 0.56, ("trop", 0.15), look=dict(KID, shirt="#5EA0E0", hair="short"), expr="shock", seed=4)
    s.add("label", "petit", text="UN PETIT APPARTEMENT", x=540, y=420, size=46)
    s.add("title", "trop", text="TROP PETIT !", y=540, size=100, color=RED)

    # 8 — à découvert
    s = p.shot("Le compte bancaire", "room", bgOpts={"window": False, "plant": False})
    s.char(230, FEET, 1.0, look=MOM, expr="shock", seed=5)
    s.prop("phone", 740, 1560, 1.15, 0.0, big=True, screen="#F4F6FA", icons=[{"text": "MON COMPTE", "size": 36}])
    head(s, "découvert", "LE COMPTE VIT", "À DÉCOUVERT", y=400)
    s.add("badge", ("découvert", 0.4), text="-127 €", x=740, y=1080, size=80, bg="#fff", color=RED)

    # 9 — frais, agios, crédits (étiquettes qui s'empilent)
    s = p.shot("Les frais", "room", bgOpts={"window": False, "plant": False})
    s.char(230, FEET, 1.0, look=MOM, expr="worried", seed=5)
    s.add("banner", "finir", text="pour finir le mois", color="navy", y=320, size=34)
    for i, (cue, txt) in enumerate([("frais", "FRAIS BANCAIRES"), ("agios", "AGIOS"), ("crédits", "PETITS CRÉDITS")]):
        s.add("badge", cue, text=txt, x=700, y=650 + i * 150, size=46, bg=RED)

    # 10 — payer en plusieurs fois
    s = p.shot("Et quand", "room", bgOpts={"window": False, "frame": False, "plant": False})
    s.add("banner", "plusieurs", text="en plusieurs fois", color="red", y=320, size=34)
    for name, x, y, sc, cue, kw in [("fridge", 220, 1700, 1.15, "frigo", {}), ("phone", 540, 1500, 1.1, "téléphone", {"big": False}),
                                    ("foodbag", 860, 1650, 1.6, "courses", {})]:
        s.prop(name, x, y, sc, cue, **kw)
        s.add("badge", (cue, 0.15), text="4X", x=x, y=(1000 if name == "fridge" else 1080), size=56, bg="#1F1F24", color=YEL)

    # 11 — compter chaque article
    s = p.shot("Ils font", "planks", bgOpts={"bulb": False})
    s.char(230, FEET, 1.0, look=MOM, expr="worried", hold="bag", seed=5)
    for i, (t, x, y) in enumerate([("1,20 €", 560, 900), ("2,49 €", 840, 820), ("0,99 €", 720, 1080)]):
        s.add("badge", ["comptant", "chaque", "article"][i], text=t, x=x, y=y, size=58, bg="#fff", color="#1F1F24")
    head(s, "panier", "CHAQUE ARTICLE", "COMPTE", y=450, big_col=YEL)

    # 12 — le frigo se remplit… et se vide
    s = p.shot("Le frigo se remplit", "room", bgOpts={"window": False, "frame": False, "plant": False})
    s.prop("fridgeOpen", 740, 1720, 1.25, empty="vide")
    s.char(230, FEET, 1.0, look=MOM, expr="happy", seed=5, until="vide")
    s.char(230, FEET, 1.0, "vide", look=MOM, expr="sad", seed=5, anim="none")
    s.add("banner", "paie", text="jour de paie", color="green", y=320, size=34, out=("vide", -0.2))
    s.add("banner", "vide", text="fin de semaine", color="red", y=320, size=34)

    # 13 — pas de vacances
    s = p.shot("Pas de vacances", "beach")
    s.prop("parasol", 740, 1600, 1.2)
    s.prop("redx", 740, 1250, 1.5, "vacances")
    s.char(230, FEET, 1.0, look=MOM, expr="sad", seed=5)
    head(s, "vacances", "PAS DE", "VACANCES", y=430)

    # 14 — restaurant une fois par an
    s = p.shot("Le restaurant", "room", bgOpts={"window": False, "plant": False})
    family(s, e1="happy", e2="happy")
    s.prop("plate", 780, 1420, 1.0, "anniversaire")
    s.prop("cake", 780, 1380, 1.0, "anniversaire")
    s.add("banner", "fois", text="une fois par an", color="purple", y=320, size=34)
    s.prop("calendar", 800, 900, 0.9, ("fois", 0.3), head="an", text="1")

    # 15 — vu de l'extérieur
    s = p.shot("Vu de l'extérieur", "city")
    s.add("banner", 0.0, text="vu de l'extérieur", color="green", y=320, size=34)
    s.char(230, FEET, 1.0, look=DAD, expr="happy", seed=2)
    for name, x, y, sc, cue in [("briefcase", 700, 720, 0.9, "travail"), ("phone", 700, 1030, 0.7, "téléphone"),
                                ("house", 700, 1340, 0.55, "logement")]:
        s.prop(name, x, y, sc, cue, **({"big": False} if name == "phone" else {}))
        s.prop("check", x + 190, y - 30, 0.8, (cue, 0.12), sfx="none")

    # 16 — ils marchent sur un fil
    s = p.shot("Mais en réalité", "night_sky")
    s.prop("rope", 540, 1400, 1.0)
    s.char(540, 1400, 1.0, look=DAD, expr="worried", pose="cheer", sway=7, seed=2, symbol="sweat")
    head(s, "fil", "ILS MARCHENT", "SUR UN FIL", y=430, big_col=YEL)

    # 17 — machine à laver en panne
    s = p.shot("Une machine", "room", bgOpts={"window": False, "plant": False})
    s.prop("washer", 740, 1720, 1.4, "machine")
    s.char(230, FEET, 1.0, look=MOM, expr="shock", seed=5)
    s.add("stamp", "panne", text="en panne", x=740, y=1250, rot=-12)
    s.add("title", "crise", text="CRISE !", y=560, size=130, color=RED)

    # 18 — l'amende
    s = p.shot("Une amende", "planks", bgOpts={"bulb": False, "window": False})
    s.char(230, FEET, 1.0, look=DAD, expr="shock", seed=2)
    s.prop("envelope", 740, 1000, 1.2, "amende", text="amende", anim="drop", sfx="thud", gain=-24)
    s.clear(("mois", -0.15), keep=s.items[:1])
    s.prop("calendar", 740, 1150, 1.2, "mois", head="loyer", text="+30")
    head(s, "retard", "UN MOIS DE", "RETARD", y=430)

    # 19 — arrêt maladie
    s = p.shot("Une semaine", "room", bgOpts={"frame": False, "window": False})
    s.prop("bed", 720, 1700, 2.0)
    s.char(230, FEET, 1.0, look=DAD, expr="tired", symbol="sweat", seed=2)
    s.prop("thermo", 740, 1350, 1.0, "maladie")
    s.add("banner", "d'arrêt", text="arrêt maladie", color="blue", y=320, size=34)
    s.add("title", "suffit", text="LA PAIE NE SUFFIT PLUS", y=560, size=70, color=RED)

    # 20 — un jour = des dettes
    s = p.shot("Un jour sans", "planks", bgOpts={"window": False})
    s.char(200, FEET, 1.0, look=DAD, expr="sad", seed=2)
    s.prop("bars", 720, 1450, 0.85, "dettes", values=[1, 2, 3, 4, 5], colors=[RED, "#D23B31"], bw=90, gap=30, stagger=0.15,
           labels=["J1", "J2", "J3", "J4", "J5"])
    head(s, "jour", "UN JOUR SANS SALAIRE", "+ DE DETTES", y=430)

    # 21 — « il suffit de mieux gérer »
    s = p.shot("Beaucoup disent", "city")
    for i, x in enumerate([130, 320, 760, 950]):
        s.char(x, FEET - 30, 0.72, ("disent", i * 0.1), look=GREYS[i], grey=True, pose="pointL" if x > 540 else "point", seed=i)
    s.char(540, FEET, 0.9, look=MOM, expr="sad", seed=5)
    s.add("bubble", "mieux", text="gère mieux ton budget !", x=540, y=620, size=44)

    # 22 — les données
    s = p.shot("Les données", "classroom", bgOpts={"board": False})
    s.prop("chalkboard", 540, 1150, 1.3, title="les données", bars=[0.4, 0.7, 0.55, 0.9, 0.6], magnifier=True)
    s.add("title", "autre", text="DISENT AUTRE CHOSE", y=1350, size=74, color=YEL)

    # 23 — tout part dans l'essentiel
    s = p.shot("Quand presque", "planks", bgOpts={"window": False, "bulb": False})
    s.char(200, FEET, 1.0, look=MOM, expr="neutral", seed=5)
    s.prop("pie", 700, 1100, 1.05, "revenu", frac=0.95)
    s.add("label", "l'essentiel", text="essentiel", x=700, y=1200, size=46)
    s.clear(("rien", -0.15), keep=s.items[:1])
    s.add("title", "rien", text="RIEN À GÉRER", y=760, size=110, color=RED)

    # 24 — des millions en France
    s = p.shot("Et ce n'est", "night_sky")
    s.prop("franceMap", 540, 1450, 1.4, "France")
    for i, (x, y) in enumerate([(430, 1000), (620, 1100), (520, 1300), (700, 1450), (380, 1500), (560, 1620), (470, 1200)]):
        s.prop("pin", x, y, 0.7, ("millions", i * 0.08), sfx="none" if i else "blips")
    s.add("badge", "millions", text="DES MILLIONS", x=540, y=420, size=80, color=YEL)
    s.add("label", "rouge", text="dans le rouge", x=540, y=570, size=54, color=RED)

    # 25 — pour monter
    s = p.shot("Ici pour monter", "pyramid", bgOpts={"highlight": 1},
               cam=[{"t": 0, "x": 540, "y": 1640, "z": 2.5}, {"t": 0.45, "x": 540, "y": 960, "z": 1.0, "ease": "out"}])
    s.prop("arrow", 960, 1780, 0.9, "monter", rot=-45, color="#FFD21F", screen=True)
    s.add("banner", "monter", text="pour monter", color="green", y=440, size=36)
    s.add("title", "difficile", text="LE PLUS DIFFICILE", y=560, size=80, color=YEL)

    # 26 — mettre de côté 10 €
    s = p.shot("réussir", "room", bgOpts={"window": False})
    s.prop("piggy", 740, 1400, 1.3)
    s.prop("coin", 720, 1050, 1.0, "dix", text="10", anim="drop", until=("avant", 0.3), sfx="cash", gain=-24)
    s.char(230, FEET, 1.0, look=MOM, expr="happy", seed=5)
    head(s, "même", "MÊME", "10 €", y=430, big_col=YEL, size=130)

    # 27 — CTA
    s = p.shot("Peu y arrivent", "pyramid", bgOpts={"highlight": 2})
    s.add("title", 0.0, text="PEU Y ARRIVENT", y=420, size=90, color=WHITE)
    s.add("label", "prochaine", text="POUR LA PROCHAINE", x=540, y=1130, size=46)
    s.add("button", "Abonne-toi", x=540, y=1260, click="prochaine")
    s.prop("arrow", 960, 1800, 0.8, "classe", rot=-45, color="#FFD21F", screen=True)
