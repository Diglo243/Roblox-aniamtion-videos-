"""« Pourquoi c'est horrible de naître algérien ? » — style FLAT (références « naître ivoirien / camerounais »).

Règles : 1 plan = 1 phrase (les phrases longues sont coupées à une virgule), chaque image pope sur
le mot qui la nomme, le drapeau du pays prononcé est derrière, fondus au blanc entre les parties.
"""

FEET = 1300
HERO = dict(skin="c", shirt="#2FA35A", pants="#2B2F4A", hair="short")
MOM = dict(skin="c", shirt="#E8508A", hair="hijab", hijab="#E8508A", stripes="#F6C544", dress=True, emblem=False)
FR = dict(skin="e", shirt="#1D3F94", hair="short", hairColor="#7A4A2E")
CROWD = [dict(skin="b", shirt="#2FA35A", hair="hijab", hijab="#2FA35A", emblem=False),
         dict(skin="c", shirt="#FFFFFF", hair="braids", kid=True),
         dict(skin="c", shirt="#D21034", hair="short", kid=True),
         dict(skin="b", shirt="#FFFFFF", hair="long", kid=True),
         dict(skin="a", shirt="#2FA35A", hair="short", beard=True)]
YEL, RED, WHITE = "#F7CF45", "#E0313D", "#FFFFFF"


def crowd(s, at=None, y=FEET, cheer=True, **kw):
    xs = [130, 330, 540, 750, 950]
    for i, (x, lk) in enumerate(zip(xs, CROWD)):
        s.chibi(x, y + (20 if lk.get("kid") else 0), 0.92, None if at is None else (at, i * 0.06) if isinstance(at, str) else at,
                look=lk, expr="happy", pose="cheer" if cheer else "idle", bounce=cheer, seed=i, **kw)


def wall_flag(s, country, at=None, y=430, w=440):
    return s.prop("flag", 540, y, w / 400, at, country=country, w=400, h=266)


def build(p):
    p.style = "flat"
    p.cap_y = 1440

    # 1 — « Pourquoi c'est horrible de naître algérien ? » (drapeau derrière, confettis, foule)
    s = p.shot("Pourquoi", "f_party", bgOpts={"country": "dz"}, confetti=True,
               cam=[{"t": 0, "x": 540, "y": 960, "z": 1.0}, {"t": "end", "x": 540, "y": 1000, "z": 1.1, "ease": "linear"}])
    crowd(s)

    # 2 — « Tu nais dans le plus grand pays d'Afrique, »
    s = p.shot("Tu nais", "f_map", fade=0.3)
    s.prop("flag", 560, 560, 0.6, "nais", country="dz", w=400, h=266)
    s.add("ftitle", "plus grand", text="N°1", y=1120, size=150, color=YEL)
    s.add("ftitle", "grand", text="EN AFRIQUE", y=1250, size=80, color=WHITE)

    # 3 — « avec du gaz, du pétrole et mille deux cents kilomètres de côte. »
    s = p.shot("avec du gaz", "f_port", bgOpts={"night": False, "ground": "sand"})
    s.prop("gas", 230, 1250, 1.0, "gaz")
    s.prop("derrick", 820, 1250, 1.0, "pétrole")
    s.prop("pill", 540, 600, 1.0, "mille", text="1 200 KM DE CÔTE", size=66)
    s.chibi(530, FEET + 60, 0.9, "pétrole", look=HERO, expr="happy", pose="cheer")

    # 4 — « Et pourtant, tout commence par l'attente. »
    s = p.shot("Et pourtant tout", "f_room")
    s.chibi(380, FEET, 1.0, look=HERO, expr="neutral", until="l'attente")
    s.chibi(380, FEET, 1.0, "l'attente", look=HERO, expr="worried", symbol="sweat", anim="none")
    s.prop("clock", 760, 980, 1.0, "commence")
    s.prop("fbubble", 380, 690, 1.0, "l'attente", text="...", size=60)

    # 5 — « Le salaire minimum, c'est vingt-quatre mille dinars par mois. »
    s = p.shot("Le salaire minimum", "f_room", bgOpts={"wall": "#FBEFD9", "wall2": "#F3E1C2", "floor": "#EBDCC6", "window": False})
    s.chibi(300, FEET, 1.0, look=HERO, expr="neutral", hold="bill")
    s.prop("card", 640, 640, 1.0, "salaire", title="SALAIRE MINIMUM", text="?", size=110)
    s.prop("card", 640, 640, 1.0, "vingt-quatre", title="SALAIRE MINIMUM", text="24 000 DA", size=96, anim="none")
    s.prop("banknote", 760, 1060, 1.0, "dinars")
    s.prop("pill", 640, 830, 1.0, ("dinars", 0.2), text="PAR MOIS", size=44)

    # 6 — « À la banque, un euro vaut cent cinquante dinars. »
    s = p.shot("À la banque", "f_street")
    s.prop("bank", 700, 1000, 1.1, "banque")
    s.chibi(260, FEET, 1.0, look=HERO, expr="neutral")
    s.prop("coin", 420, 620, 1.2, "euro", text="1 €")
    s.prop("pill", 700, 560, 1.0, "cent", text="= 150 DA", size=64, bg="#FFFFFF")

    # 7 — « Mais dans la rue, au square, il en faut presque le double. »
    s = p.shot("Mais dans la rue", "f_street", bgOpts={"sky": "#FCE2CC"})
    s.chibi(300, FEET, 1.0, look=HERO, expr="shock")
    s.chibi(760, FEET, 1.0, "square", look=dict(skin="b", shirt="#F2994A", hair="cap", capColor="#2B4C8C", beard=True), expr="happy", hold="bill")
    s.prop("pill", 760, 520, 1.0, "square", text="LE SQUARE", size=50, bg="#FFFFFF")
    s.prop("pill", 540, 680, 1.0, "faut", text="1 € = 280 DA", size=64, bg=YEL)
    s.add("ftitle", "presque", text="x2", y=860, size=130, color=RED)

    # 8 — « Ton mois de travail vaut donc moins de cent euros. »
    s = p.shot("Ton mois de travail", "f_room", bgOpts={"window": False})
    s.chibi(320, FEET, 1.0, look=HERO, expr="neutral", until="moins")
    s.chibi(320, FEET, 1.0, "moins", look=HERO, expr="sad", symbol="tears", anim="none")
    s.prop("calendar", 760, 880, 1.0, "mois", head="1 MOIS", text="30")
    s.prop("card", 540, 520, 1.0, "moins", title="TON SALAIRE", text="< 100 €", size=110, color=RED)

    # 9 — « Et ce travail, encore faut-il le trouver : presque un jeune sur trois est au chômage. »
    s = p.shot("Et ce travail", "f_street")
    s.chibi(540, FEET, 1.0, look=HERO, expr="worried", hold="paper", out=("jeune", -0.25))
    s.prop("fbubble", 540, 690, 1.0, "trouver", text="UN TRAVAIL ?", size=50, out=("jeune", -0.25))
    for i, (x, lk) in enumerate([(220, dict(skin="b", shirt="#4FB3E8", hair="afro")), (540, dict(skin="c", shirt="#F2994A", hair="hijab", hijab="#B07CF2", emblem=False)),
                                 (860, dict(skin="a", shirt="#9AA5B1", hair="short"))]):
        s.chibi(x, FEET, 0.85, ("jeune", i * 0.12), look=lk, expr="happy" if i < 2 else "sad")
    s.add("ftitle", ("jeune", 0.1), text="1 JEUNE SUR 3", y=560, size=96, color=YEL)
    s.prop("pill", 860, 760, 1.0, "chômage", text="AU CHÔMAGE", size=46, bg=RED, color=WHITE)

    # 10 — « Alors beaucoup de diplômés attendent, ou se débrouillent au noir. »
    s = p.shot("Alors beaucoup", "f_room", bgOpts={"window": False})
    s.chibi(320, FEET, 1.0, look=dict(HERO, shirt="#4FB3E8"), expr="neutral")
    s.prop("diploma", 320, 640, 1.2, "diplômés")
    s.prop("clock", 780, 900, 0.9, "attendent")
    s.prop("pill", 760, 560, 1.0, "débrouillent", text="AU NOIR", size=60, bg="#2B2140", color=WHITE)

    # 11 — « Tu veux voyager ? »
    s = p.shot("Tu veux voyager", "f_room", fade=0.3)
    s.chibi(380, FEET, 1.0, look=HERO, expr="happy", pose="wave")
    s.prop("suitcase", 760, FEET, 1.0, 0.05)
    s.prop("globe", 760, 760, 1.0, 0.1)

    # 12 — « Ton passeport t'ouvre environ cinquante-cinq destinations sans visa préalable. »
    s = p.shot("Ton passeport", "f_room", bgOpts={"window": False})
    s.chibi(260, FEET, 1.0, look=HERO, expr="neutral", hold="passport")
    s.prop("passport", 700, 1000, 1.25, "passeport")
    s.prop("card", 700, 380, 1.0, "cinquante-cinq", title="SANS VISA", text="55 PAYS", size=96)

    # 13 — « Un Français, lui, en a près de cent quatre-vingt-dix. » (drapeau français derrière)
    s = p.shot("Un Français", "f_room", bgOpts={"window": False, "frame": False})
    wall_flag(s, "fr", 0.0, y=300, w=380)
    s.chibi(540, FEET, 1.0, look=FR, expr="happy", pose="cheer")
    s.prop("card", 540, 640, 1.0, "cent", title="SANS VISA", text="190 PAYS", size=96, color="#1D3F94")

    # 14 — « Pour venir en France, tu prends rendez-vous, tu payes le dossier, tu attends des semaines. »
    s = p.shot("Pour venir", "f_office", bgOpts={"sign": "VISA FRANCE"})
    s.prop("flag", 540, 110, 0.6, "France", country="fr", w=400, h=266)
    s.prop("queue", 120, FEET + 20, 1.0, "rendez-vous", n=5)
    s.chibi(860, FEET, 0.9, look=HERO, expr="neutral", hold="bill", at="payes")
    s.prop("pill", 860, 790, 1.0, ("payes", 0.15), text="DOSSIER PAYÉ", size=44)
    s.prop("calendar", 540, 830, 0.9, "attends", head="SEMAINES", text="?")

    # 15 — « Et plus d'une demande sur trois est refusée. »
    s = p.shot("Et plus d'une", "f_office", bgOpts={"sign": "VISA FRANCE"})
    s.chibi(300, FEET, 1.0, look=HERO, expr="worried", hold="passport")
    s.add("ftitle", "demande", text="1 SUR 3", y=500, size=130, color=YEL)
    s.prop("passport", 760, 1050, 0.9, "demande")
    s.prop("stamp", 760, 900, 1.0, "refusée", text="REFUSÉ", size=70)

    # 16 — « L'argent du visa, lui, n'est jamais remboursé. »
    s = p.shot("L'argent du visa", "f_office", bgOpts={"sign": "VISA FRANCE"})
    s.chibi(300, FEET, 1.0, look=HERO, expr="angry")
    s.prop("banknote", 740, 900, 1.2, "L'argent", text="€")
    s.prop("stamp", 740, 640, 1.0, "jamais", text="NON REMBOURSÉ", size=52, rot=-8)

    # 17 — « Alors certains tentent la mer, au péril de leur vie. »
    s = p.shot("Alors certains", "f_sea")
    s.prop("boat", 540, 1250, 1.8, "mer")
    for i, x in enumerate([390, 540, 690]):
        s.chibi(x, 1110, 0.65, ("mer", 0.1 + i * 0.08), look=dict(skin="bca"[i], shirt=["#4FB3E8", "#F2994A", "#9AA5B1"][i], hair="short"), expr="worried")

    # 18 — « Et pourtant, ceux qui partent n'oublient jamais. »
    s = p.shot("Et pourtant ceux", "f_room", fade=0.3)
    s.chibi(380, FEET, 1.0, look=HERO, expr="neutral", hold="suitcase", until="n'oublient")
    s.chibi(380, FEET, 1.0, "n'oublient", look=HERO, expr="happy", hold="suitcase", anim="none", symbol="hearts")
    s.prop("heartBig", 780, 820, 1.2, "n'oublient")

    # 19 — « Près de neuf cent mille personnes nées en Algérie vivent aujourd'hui en France. »
    s = p.shot("Près de neuf", "f_room", bgOpts={"window": False, "frame": False})
    s.prop("flag", 290, 260, 0.8, "Algérie", country="dz", w=400, h=266)
    s.prop("flag", 790, 260, 0.8, "vivent", country="fr", w=400, h=266)
    s.prop("card", 540, 600, 1.0, "neuf", title="NÉS EN ALGÉRIE", text="900 000", size=110)
    crowd(s, at="personnes", cheer=False)

    # 20 — « Chaque été, les bateaux pour Alger et Oran sont pleins. »
    s = p.shot("Chaque été", "f_port", bgOpts={"night": False})
    s.prop("flag", 540, 330, 0.75, "Alger", country="dz", w=400, h=266)
    s.prop("ferry", 540, 1150, 1.0, "bateaux")
    s.prop("pill", 300, 560, 1.0, "Alger", text="ALGER", size=60, bg="#FFFFFF")
    s.prop("pill", 780, 560, 1.0, "Oran", text="ORAN", size=60, bg="#FFFFFF")
    s.add("ftitle", "pleins", text="COMPLET", y=1650, size=110, color=RED)

    # 21 — « Parce que naître algérien, c'est difficile, mais c'est aussi une fierté qu'on ne perd jamais. »
    s = p.shot("Parce que", "f_party", bgOpts={"country": "dz"}, fade=0.3)
    s.chibi(540, FEET, 1.0, look=HERO, expr="neutral", until="fierté")
    crowd(s, at="fierté")
    s.add("ftitle", "fierté", text="FIERTÉ", y=1640, size=120, color=YEL)

    # 22 — « Quel pays je fais ensuite ? Dis-le en commentaire. »
    s = p.shot("Quel pays", "f_room")
    s.chibi(380, FEET, 1.0, look=HERO, expr="happy", pose="point")
    s.prop("globe", 760, 900, 1.0, "pays")
    s.prop("fbubble", 380, 680, 1.0, "pays", text="QUEL PAYS ?", size=50)
    s.prop("pill", 760, 520, 1.0, "commentaire", text="EN COMMENTAIRE", size=46)

    # 23 — « Abonne-toi pour la suite. »
    s = p.shot("Abonne-toi", "f_party", bgOpts={"country": "dz"}, confetti=True)
    s.chibi(540, FEET, 1.0, look=HERO, expr="happy", pose="wave")
    s.add("button", "Abonne-toi", x=540, y=1650, click="suite")
