"""« Combien de temps tiens-tu sans salaire ? » — vidéo 1 : ZÉRO JOUR. Plan par plan, calé sur la voix off."""

TAGS = ["0 JOUR", "1 SEMAINE", "1 MOIS", "6 MOIS", "2 ANS", "10 ANS", "TOUTE LA VIE"]
SONIA = dict(skin="b", shirt="#4AA69F", hair="bun", hairColor="#1E1714")
KARIM = dict(skin="c", shirt="#F99B42", hair="short", hairColor="#2A1D16")
KID = dict(skin="b", shirt="#8E6BC4", hair="short")
GREYS = [dict(skin="d", shirt="#A9A9AE", hair=h) for h in ("short", "bun", "bald", "long", "curly", "pony")]


def couple(s, x1=400, x2=690, y=1570, e1="neutral", e2="neutral", sc=1.2, **kw):
    s.char(x1, y, sc, look=KARIM, expr=e1, seed=2, **kw)
    s.char(x2, y, sc * 0.95, look=SONIA, expr=e2, seed=5, **kw)


def build(p):
    PY = p.shot  # noqa
    from math import inf  # noqa

    # 1 — HOOK : la pyramide, la caméra descend jusqu'en bas
    s = p.shot("Combien", "pyramid", bgOpts={"tags": TAGS, "highlight": 1},
               cam=[{"t": 0, "x": 540, "y": 600, "z": 0.75}, {"t": "Zéro", "x": 540, "y": 2650, "z": 0.75},
                    {"t": "end", "x": 540, "y": 2780, "z": 1.25, "ease": "out"}])
    s.add("title", 0.05, text="Combien de temps\ntiens-tu sans salaire ?", y=330, size=74, anim="pop")
    s.add("title", "Zéro", text="ZÉRO JOUR", y=760, size=150, color="#FFD21F", sfx="ding", gain=-24)
    s.prop("hourglass", 540, 1290, 0.9, "Zéro", screen=True)

    # 2 — pas un seul euro de côté
    s = p.shot("Cette classe", "interior", bgOpts={"frame": True})
    couple(s, e1="worried", e2="worried")
    s.prop("piggy", 540, 1040, 1.2, "euro", text="0 €")
    s.prop("redx", 540, 990, 1.3, "côté")
    s.add("banner", "seul", text="pas un seul euro de côté", color="red", y=300, rot=-2)

    # 3 — le salaire tombe le 1er… le 10, il est parti
    s = p.shot("Le salaire tombe", "interior", bgOpts={"wall": "#EFE6D2", "window": False})
    s.prop("calendar", 300, 900, 1.6, "premier", head="mois", text="1", until="dix", anim="pop")
    s.prop("calendar", 300, 900, 1.6, "dix", head="mois", text="10")
    s.prop("envelope", 760, 760, 1.2, "tombe", text="salaire", anim="drop", until="parti", sfx="cash", gain=-26)
    s.add("stamp", "parti", text="déjà parti", x=760, y=640, rot=-10)
    s.char(540, 1570, 1.15, look=SONIA, expr="sad", seed=5)

    # 4 — les dépenses
    s = p.shot("Le loyer", "interior", bgOpts={"window": False, "wall": "#DEEEDB"})
    s.add("banner", 0.0, text="tout part", color="navy", y=230, rot=2)
    grid = [("house", 270, 640, 0.75, "loyer", "loyer"), ("bolt", 800, 640, 1.0, "l'électricité", "électricité"),
            ("foodbag", 270, 1040, 1.3, "courses", "courses"), ("phone", 800, 1060, 1.0, "téléphone", "téléphone"),
            ("car", 540, 1420, 1.0, "crédit", "crédit auto")]
    for name, x, y, sc, cue, lab in grid:
        kw = {"big": False} if name == "phone" else {}
        s.prop(name, x, y, sc, cue, **kw)
        s.add("label", cue, text=lab, x=x, y=y + 50, size=40)

    # 5 — contrats précaires
    s = p.shot("Ils travaillent", "street_day")
    s.char(540, 1560, 1.25, look=KARIM, expr="tired", seed=2)
    s.prop("digital", 540, 1060, 1.2, "travaillent", text="05:30")
    s.add("banner", "partiel", text="temps partiel", color="orange", y=260, rot=-2)
    s.add("banner", "intérim", text="intérim", color="blue", y=360, rot=2)
    s.add("banner", "horaires", text="horaires décalés", color="purple", y=460, rot=-1)

    # 6 — les métiers
    s = p.shot("caissier", "street_day", zoom=(1.0, 1.03))
    jobs = [("caissier", dict(skin="c", shirt="#E0453A", hair="short"), "caissier"),
            ("d'entretien", dict(skin="a", shirt="#5EA0E0", hair="bun"), "agent d'entretien"),
            ("livreur", dict(skin="b", shirt="#2E8B57", hair="cap", hairColor="#2E8B57"), "livreur"),
            ("aide", dict(skin="d", shirt="#F5A6B8", hair="long", hairColor="#6B4A2E"), "aide à domicile"),
            ("préparateur", dict(skin="b", shirt="#F2C542", hair="short", vest="#F28C28"), "préparateur")]
    for i, (cue, look, lab) in enumerate(jobs):
        x, y = 120 + i * 210, 1470
        s.char(x, y, 0.74, cue, look=look, seed=len(lab))
        s.add("label", cue, text=lab, x=x, y=y - 350 - (64 if i % 2 else 0), size=34)

    # 7 — petit appartement
    s = p.shot("Ils louent", "street_day")
    s.prop("hlm", 540, 1270, 1.0)
    s.add("banner", "petit", text="un petit appartement", color="green", y=250, rot=-2)
    for i, (x, lk, sc) in enumerate([(300, KARIM, 0.8), (450, SONIA, 0.76), (600, KID, 0.55), (720, dict(KID, shirt="#E0453A", hair="pony"), 0.5)]):
        s.char(x, 1440, sc, "trop" if i >= 2 else None, look=lk, expr="worried", seed=i)
    s.add("title", "trop", text="trop petit !", color="#FF5A4E", y=560, size=90)

    # 8 — à découvert
    s = p.shot("Le compte bancaire", "interior", bgOpts={"window": False, "wall": "#E6E1D3"})
    s.prop("phone", 540, 1380, 1.4, 0.0, big=True, screen="#F4F6FA", icons=[{"text": "MON COMPTE", "size": 38}])
    s.add("badge", "découvert", text="-127 €", x=540, y=820, size=90, color="#FF5A4E")
    s.add("title", "découvert", text="à découvert", color="#FF5A4E", y=330, size=100)

    # 9 — frais, agios, crédits
    s = p.shot("Les frais", "interior", bgOpts={"window": False, "wall": "#E6E1D3"})
    s.prop("phone", 540, 1500, 1.4, big=True, screen="#F4F6FA",
           icons=[{"text": "FRAIS -8 €", "size": 40, "textColor": "#C8372D"}, {"text": "AGIOS -12 €", "size": 40, "textColor": "#C8372D"},
                  {"text": "CRÉDIT -50 €", "size": 40, "textColor": "#C8372D"}])
    s.add("badge", "frais", text="FRAIS", x=200, y=500, size=48, bg="#C8372D")
    s.add("badge", "agios", text="AGIOS", x=880, y=620, size=48, bg="#C8372D")
    s.add("badge", "crédits", text="CRÉDIT EN LIGNE", x=540, y=300, size=48, bg="#C8372D")

    # 10 — payer en plusieurs fois
    s = p.shot("Et quand", "interior", bgOpts={"window": False})
    s.add("banner", "plusieurs", text="payé en plusieurs fois", color="red", y=260, rot=-2)
    for name, x, y, sc, cue in [("fridge", 220, 1400, 1.35, "frigo"), ("phone", 540, 1250, 1.5, "téléphone"), ("foodbag", 860, 1380, 1.9, "courses")]:
        s.prop(name, x, y, sc, cue)
        s.add("badge", cue, text="4X", x=x, y=y - (580 if name == "fridge" else 400), size=56, bg="#1F1F24", color="#FFD21F")

    # 11 — compter chaque article
    s = p.shot("Ils font", "interior", bgOpts={"wall": "#EFE6D2", "window": False})
    s.char(540, 1570, 1.25, look=SONIA, expr="worried", hold="bag", seed=5)
    for i, (t, x, y) in enumerate([("1,20 €", 230, 640), ("2,49 €", 540, 520), ("0,99 €", 850, 640)]):
        s.add("badge", ["comptant", "chaque", "article"][i], text=t, x=x, y=y, size=58)
    s.add("label", "panier", text="chaque article compte", x=540, y=860, size=46, color="#FFD21F")

    # 12 — le frigo se remplit… et se vide
    s = p.shot("Le frigo se remplit", "interior", bgOpts={"window": False})
    s.prop("fridgeOpen", 540, 1450, 1.6, empty="vide")
    s.add("banner", "paie", text="jour de paie", color="green", y=260, rot=-2, until="vide")
    s.add("banner", "vide", text="fin de semaine", color="red", y=260, rot=2)

    # 13 — pas de vacances
    s = p.shot("Pas de vacances", "beach")
    s.prop("parasol", 540, 1500, 1.4)
    s.prop("redx", 540, 1050, 1.6, "vacances")
    s.add("title", "vacances", text="pas de vacances", color="#FF5A4E", y=420, size=100)

    # 14 — restaurant une fois par an
    s = p.shot("Le restaurant", "interior", bgOpts={"wall": "#F4E3D0", "frame": True})
    s.prop("cake", 540, 1250, 1.3, "anniversaire")
    s.prop("plate", 540, 1420, 1.2)
    s.add("banner", "fois", text="une fois par an", color="purple", y=280, rot=-2)
    s.prop("calendar", 860, 900, 1.1, "an", head="an", text="1")

    # 15 — vu de l'extérieur
    s = p.shot("Vu de l'extérieur", "street_day")
    s.add("banner", 0.0, text="vu de l'extérieur…", color="green", y=230, rot=-2)
    s.char(540, 1560, 1.2, look=KARIM, expr="happy", seed=2)
    for name, x, y, sc, cue in [("briefcase", 220, 1000, 1.1, "travail"), ("phone", 540, 1000, 1.0, "téléphone"), ("house", 860, 1020, 0.7, "logement")]:
        s.prop(name, x, y, sc, cue)
        s.prop("check", x + 90, y - 140, 1.0, cue, sfx="none")

    # 16 — ils marchent sur un fil
    s = p.shot("Mais en réalité", "night_sky", flash=True)
    s.prop("rope", 540, 1250, 1.0)
    s.char(540, 1250, 1.45, look=KARIM, expr="worried", pose="cheer", sway=7, seed=2, symbol="sweat")
    s.add("title", "fil", text="sur un fil", color="#FFD21F", y=420, size=110)

    # 17 — machine à laver en panne
    s = p.shot("Une machine", "interior", bgOpts={"window": False})
    s.prop("washer", 330, 1450, 1.5)
    s.char(750, 1570, 1.15, look=SONIA, expr="shock", seed=5)
    s.add("stamp", "panne", text="en panne", x=330, y=1050, rot=-12)
    s.add("title", "crise", text="crise", color="#FF5A4E", y=420, size=130)

    # 18 — l'amende
    s = p.shot("Une amende", "interior", bgOpts={"window": False, "wall": "#E6E1D3"})
    s.prop("envelope", 540, 900, 1.5, "amende", text="amende", anim="drop", sfx="thud", gain=-24)
    s.prop("calendar", 540, 1430, 1.3, "retard", head="loyer", text="+30")
    s.add("stamp", "retard", text="en retard", x=540, y=1120, rot=8)

    # 19 — arrêt maladie
    s = p.shot("Une semaine", "interior", bgOpts={"wall": "#E8EEF4", "window": False})
    s.prop("bed", 420, 1450, 1.5)
    s.char(840, 1570, 1.05, look=KARIM, expr="tired", symbol="sweat", seed=2)
    s.prop("thermo", 420, 1150, 1.0, "maladie")
    s.add("banner", "d'arrêt", text="arrêt maladie", color="blue", y=280, rot=-2)
    s.add("title", "suffit", text="la paie ne suffit plus", color="#FF5A4E", y=520, size=74)

    # 20 — un jour = des dettes
    s = p.shot("Un jour sans", "interior", bgOpts={"window": False, "wall": "#F2E6E0"})
    s.prop("bars", 540, 1380, 1.0, "dettes", values=[1, 2, 3, 4, 5], colors=["#E0453A", "#D23B31"], bw=120, gap=50, stagger=0.15, labels=["J1", "J2", "J3", "J4", "J5"])
    s.add("title", "dettes", text="+ de dettes", color="#FF5A4E", y=420, size=110)

    # 21 — « il suffit de mieux gérer »
    s = p.shot("Beaucoup disent", "street_day")
    for i, (x, y) in enumerate([(160, 1480), (340, 1520), (740, 1520), (920, 1480)]):
        s.char(x, y, 0.85, look=GREYS[i], grey=True, pose="pointL" if x > 540 else "point", seed=i, flip=False)
    s.char(540, 1600, 1.05, look=SONIA, expr="sad", seed=5)
    s.add("bubble", "mieux", text="gère mieux ton budget !", x=540, y=620, size=46)

    # 22 — les données
    s = p.shot("Les données", "chalk")
    s.prop("chalkboard", 540, 1150, 1.4, title="les données", bars=[0.4, 0.7, 0.55, 0.9, 0.6], magnifier=True)
    s.add("title", "autre", text="disent autre chose", color="#FFD21F", y=300, size=80)

    # 23 — tout part dans l'essentiel
    s = p.shot("Quand presque", "interior", bgOpts={"window": False})
    s.prop("pie", 540, 1300, 1.3, "revenu", frac=0.95)
    s.add("label", "l'essentiel", text="essentiel", x=540, y=950, size=60)
    s.add("title", "rien", text="rien à gérer", color="#FF5A4E", y=360, size=100)

    # 24 — des millions en France
    s = p.shot("Et ce n'est", "night_sky")
    s.prop("franceMap", 540, 1250, 1.5, "France")
    for i, (x, y) in enumerate([(430, 800), (620, 900), (520, 1100), (700, 1250), (380, 1300), (560, 1420), (470, 1000)]):
        s.prop("pin", x, y, 0.8, ("millions", i * 0.07), sfx="none" if i else "blips")
    s.add("badge", "millions", text="DES MILLIONS", x=540, y=380, size=80, color="#FFD21F")
    s.add("title", "rouge", text="dans le rouge", color="#FF5A4E", y=560, size=90)

    # 25 — pour monter
    s = p.shot("Ici pour monter", "pyramid", bgOpts={"tags": TAGS, "highlight": 1},
               cam=[{"t": 0, "x": 540, "y": 2780, "z": 1.25}, {"t": "end", "x": 540, "y": 2600, "z": 1.05}])
    s.add("banner", "monter", text="pour monter", color="green", y=300, rot=-2)
    s.add("title", "difficile", text="le plus difficile", color="#FFD21F", y=470, size=90)

    # 26 — mettre de côté 10 €
    s = p.shot("réussir", "interior", bgOpts={"frame": True})
    s.prop("piggy", 540, 1250, 1.4)
    s.prop("coin", 520, 990, 1.1, "dix", text="10", anim="drop", until=("avant", 0.3), sfx="cash", gain=-24)
    s.char(860, 1570, 1.05, look=SONIA, expr="happy", seed=5)
    s.add("title", "dix", text="même 10 €", color="#FFD21F", y=380, size=110)
    s.add("label", "avant", text="avant que le mois prenne tout", x=540, y=560, size=40)

    # 27 — CTA
    s = p.shot("Peu y arrivent", "pyramid", bgOpts={"tags": TAGS, "highlight": 2},
               cam=[{"t": 0, "x": 540, "y": 2700, "z": 1.0}, {"t": "Abonne-toi", "x": 540, "y": 2450, "z": 0.95}])
    s.add("title", 0.0, text="peu y arrivent", color="#FFFFFF", y=330, size=90)
    s.add("button", "Abonne-toi", x=540, y=980, click="prochaine")
