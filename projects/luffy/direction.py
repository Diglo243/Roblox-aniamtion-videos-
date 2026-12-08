# « Luffy » — Recap 2D (DA : assets/brand/da_recap2d/DA.md) — top 10 manga n°2
# Each shot starts on raw word index "w" of input/words.json. Opens on the character's face.

TITLE = "Il a frappé un « dieu »… et ne s'est jamais excusé 👊"
HASHTAGS = ["#onepiece", "#luffy", "#manga", "#histoire"]

G = 1560


def A(c, x=540, pose="stand", expr="neutral", s=0.85, y=None, **kw):
    d = dict(c=c, x=x, y=G if y is None else y, scale=s, pose=pose, expr=expr)
    d.update(kw)
    return d


def CU(c, expr="neutral", x=540, s=1.9, pose="stand", **kw):
    return A(c, x, pose, expr, s, y=780 + 845 * s, noGround=True, **kw)


def MS(c, expr="neutral", x=540, s=1.3, pose="stand", **kw):
    return A(c, x, pose, expr, s, y=840 + 845 * s, noGround=True, **kw)


def L(text, kind="info", **kw):
    return dict(text=text, kind=kind, **kw)


def ST(text, at=0.25, **kw):
    return dict(text=text, at=at, **kw)


CAMIN = {"z0": 1.0, "z1": 1.1}
CAMCU = {"z0": 1.0, "z1": 1.06, "fy": 780}

WORD_FIX = {28: "berrys.", 33: "sait", 34: "", 38: "", 40: "", 41: "D.", 43: "", 47: "taillade", 48: "la", 49: "joue", 50: "",
            57: "Roux.", 71: "y", 92: "dix-sept", 105: "Roi", 137: "démolit", 139: "repaire", 154: "Gouvernement", 155: "Mondial.",
            221: "Gouvernement", 227: "blancs,"}

COMMENTS = [dict(text="IL EST BÊTE", col="#E26D5A"), dict(text="IL GAGNE GRÂCE À SES AMIS", col="#5A8DE2"), dict(text="IL NE TUE PERSONNE", col="#7BC46A")]


def comments(n):
    return [dict(c, at=(-1 if i < n - 1 else 0.15)) for i, c in enumerate(COMMENTS[:n])]


SHOTS = [
    # --- hook: face first
    dict(w=0, bg="sea", bgo={"tod": "sunset"}, actors=[CU("luffy", "smirk")], label=L("LUFFY", "lieu", size=56, y=0.1), cam=CAMCU),
    dict(w=5, bg="auction", actors=[A("luffy", 250, "point", "rage", s=0.72), A("noble", 840, "shock", "shock", s=0.72, flip=True, at=0.0)],
         props=[dict(type="rubber_fist", x=500, y=1080, x2=740, y2=960, at0=0.1, front=True)], stamp=ST("BAM !", 0.3, y=0.14), shake={"at": 0.3, "amp": 26}),
    dict(w=9, bg="auction", bgo={"crowd": False}, actors=[CU("noble", "smirk")], label=L("UN « DIEU »", "autre", y=0.1), cam=CAMCU),
    dict(w=11, bg="auction", actors=[A("luffy", 540, "hips", "smirk", s=0.8, y=1450)], label=L("DES CENTAINES DE TÉMOINS", "lieu"), cam={"z0": 1.12, "z1": 1.0}),
    dict(w=16, bg="spotlight", actors=[MS("luffy", "joy", pose="hips")], stamp=ST("AUCUN REGRET", 0.3, y=0.12), cam=CAMCU),
    dict(w=22, bg="dark", fx=["sparkle"], props=[dict(type="wanted", x=540, y=880, s=1.15)], cam=CAMIN),
    dict(w=29, bg="sea", actors=[A("luffy", 540, "shock", "shock", s=0.85, y=1600, sym="!!!", symAt=0.3)], props=[dict(type="water", y=1180, front=True)],
         label=L("IL NE SAIT PAS NAGER", "danger", y=0.12)),
    dict(w=39, bg="gold", fx=["sparkle"], props=[dict(type="jolly", x=300, y=250, s=0.9)], actors=[A("luffy", 540, "open", "joy", s=0.9, y=1620)],
         label=L("MONKEY D. LUFFY", "lieu", size=52, y=0.08), flash=True),
    # --- childhood / Shanks
    dict(w=44, bg="beach", actors=[A("luffy_kid", 540, "fists", "determined", s=1.15, exprAt=[1.0, "cry"])], label=L("ENFANT", "lieu"), cam=CAMIN),
    dict(w=51, bg="interior", actors=[A("shanks", 330, "hips", "smirk", s=0.82), A("luffy_kid", 760, "fists", "determined", s=1.0, flip=True)], label=L("UN PIRATE", "autre")),
    dict(w=55, bg="sea", bgo={"tod": "sunset"}, actors=[CU("shanks", "smirk")], label=L("SHANKS LE ROUX", "lieu", size=48, y=0.1), cam=CAMCU),
    dict(w=58, bg="sea", bgo={"tod": "storm"}, props=[dict(type="seaking", x=760, y=820, s=1.0), dict(type="water", y=1300, front=True)],
         actors=[A("luffy_kid", 260, "shock", "cry", s=1.0, y=1560)], label=L("UN MONSTRE MARIN", "danger", y=0.1), shake={"at": 0.2, "amp": 18}),
    dict(w=67, bg="sea", bgo={"tod": "storm"}, actors=[A("shanks", 620, "stand", "cold", s=0.9), A("luffy_kid", 280, "sad", "cry", s=0.95)], label=L("SAUVÉ", "positif"), flash=True),
    dict(w=70, bg="red", actors=[MS("shanks_onearm", "happy")], label=L("SON BRAS", "danger", y=0.1), shake={"at": 0.5, "amp": 16}, cam=CAMCU),
    dict(w=75, bg="gold", fx=["sparkle"], props=[dict(type="strawhat", x=540, y=900, s=1.25)], label=L("SON CHAPEAU DE PAILLE", "lieu", y=0.18), cam=CAMIN),
    dict(w=82, bg="beach", actors=[A("shanks_onearm", 330, "stand", "happy", s=0.82, look=0.5), A("luffy_kid_hat", 740, "sad", "cry", s=1.05, look=-0.5)], label=L("UNE PROMESSE", "rose")),
    # --- departure / dream
    dict(w=91, bg="sea", props=[dict(type="rowboat", x=420, y=1330, s=1.0, vx=60, front=True)], actors=[A("luffy", 420, "hips", "joy", s=0.62, y=1300, sit=True, walk=0)],
         label=L("17 ANS", "lieu", size=52), cam={"z0": 1.0, "z1": 1.08, "fy": 1200}),
    dict(w=101, bg="gold", props=[dict(type="jolly", x=280, y=230, s=1.0)], actors=[A("luffy", 540, "open", "joy", s=0.95, y=1650)], stamp=ST("ROI DES PIRATES", 0.35, y=0.12, size=80)),
    # --- fans
    dict(w=108, bg="spotlight", fx=["hearts"], actors=[A("luffy", 540, "hips", "joy", s=1.0)], label=L("SES FANS", "positif", size=48)),
    dict(w=115, bg="sea", bgo={"tod": "sunset"}, actors=[A("nami", 230, "stand", "happy", s=0.7, y=1480), A("robin", 850, "stand", "happy", s=0.7, y=1480), A("luffy", 540, "hips", "determined", s=0.92)],
         stamp=ST("JAMAIS", 0.3, y=0.13)),
    dict(w=120, bg="arlong", actors=[MS("nami", "cry")], label=L("NAMI", "rose", size=48, y=0.1), cam=CAMCU),
    dict(w=129, bg="arlong", actors=[A("nami_hat", 380, "sad", "cry", s=0.9), A("luffy_nohat", 760, "stand", "neutral", s=0.9, back=True)], label=L("SON CHAPEAU", "lieu")),
    dict(w=136, bg="arlong", bgo={"ruin": True}, actors=[A("luffy_nohat", 540, "fists", "rage", s=0.85, y=1720)], stamp=ST("DÉTRUIT", 0.35, y=0.12), shake={"at": 0.1, "amp": 24, "dur": 0.8}),
    dict(w=142, bg="tower", actors=[MS("robin", "cry")], label=L("« JE VEUX VIVRE ! »", "rose", y=0.1), cam=CAMCU),
    dict(w=149, bg="red", fx=["embers"], props=[dict(type="govflag", x=290, y=330, s=1.0, burn=True)], actors=[A("luffy", 540, "fists", "rage", s=0.9, y=1700)],
         stamp=ST("LA GUERRE", 0.5, y=0.09)),
    # --- haters
    dict(w=156, bg="red", props=[dict(type="crowd", chars=["marine", "noble", "arlong", "kaido"], n=5, y=1350, s=0.55, eyes="#FF2B2B")], label=L("SES HATERS", "danger", size=52, y=0.2)),
    dict(w=162, bg="dark", props=[dict(type="comments", items=comments(1), y=330)], actors=[A("luffy", 540, "think", "think", s=0.8, sym="?", symAt=0.4, y=1740)], cam=CAMIN),
    dict(w=168, bg="dark", props=[dict(type="comments", items=comments(2), y=330)], actors=[A("luffy", 540, "stand", "worried", s=0.8, y=1740)]),
    dict(w=175, bg="dark", props=[dict(type="comments", items=comments(3), y=330)], actors=[A("luffy", 540, "cross", "cold", s=0.8, y=1740)]),
    # --- Marineford
    dict(w=181, bg="war", fx=["embers"], props=[dict(type="crowd", chars=["marine"], n=6, y=1500, s=0.5)], label=L("MARINEFORD", "lieu", size=52), cam=CAMIN),
    dict(w=188, bg="war", actors=[MS("ace", "happy")], label=L("SON FRÈRE ACE", "rose", y=0.1), cam=CAMCU),
    dict(w=191, bg="war", fx=["embers"], props=[dict(type="lava_fist", x=1150, y=-100, x2=700, y2=1050, at0=0.0)],
         actors=[A("luffy", 470, "sad", "cry", s=0.9, sit=True), A("ace", 900, "stand", "love", s=0.72, y=1480, rot=-1.5708, noGround=True)],
         label=L("MORT DANS SES BRAS", "danger", y=0.12), vig=0.65),
    # --- Wano / Nika
    dict(w=195, bg="sea", bgo={"tod": "sunset", "island": True}, actors=[A("luffy", 540, "hips", "smirk", s=0.92)], label=L("2 ANS PLUS TARD", "lieu", size=48)),
    dict(w=199, bg="oni", actors=[A("kaido", 730, "cross", "rage", s=0.95, y=1640), A("luffy", 250, "fists", "determined", s=0.66, y=1640)],
         props=[dict(type="vs", x=520, y=560, front=True)], label=L("KAIDO", "danger", size=52, y=0.1)),
    dict(w=202, bg="gold", actors=[CU("luffy_nohat", "shock")], stamp=ST("LA VÉRITÉ", 0.2, y=0.12), flash=True, cam=CAMCU),
    dict(w=205, bg="dark", props=[dict(type="fruit", x=540, y=900, s=1.4, cross=True, crossAt=0.9)], label=L("PAS DU CAOUTCHOUC", "danger", y=0.18)),
    dict(w=212, bg="gold", fx=["sparkle"], actors=[A("luffy_g5", 540, "open", "joy", s=0.95, y=1640)], stamp=ST("NIKA", 0.15, y=0.12, size=130), flash=True, shake={"at": 0.15, "amp": 22}),
    dict(w=217, bg="dark", props=[dict(type="govflag", x=290, y=330, s=1.0)], actors=[A("luffy_g5", 540, "stand", "neutral", s=0.85, y=1650, shadow=True, eyes="#FFFFFF")],
         label=L("CACHÉ DEPUIS 800 ANS", "autre", y=0.1)),
    dict(w=226, bg="gold", fx=["sparkle"], actors=[CU("luffy_g5", "joy")], label=L("CHEVEUX BLANCS", "info", y=0.08), label2=L("RIRE GÉANT", "lieu", y=0.14, at=0.9), cam=CAMCU),
    # --- debate / CTA
    dict(w=230, bg="gold", fx=["hearts"], actors=[A("luffy_g5", 540, "open", "joy", s=0.95, y=1640)], label=L("GÉNIAL", "positif", size=60, y=0.12)),
    dict(w=235, bg="dark", props=[dict(type="comments", items=[dict(text="C'EST RIDICULE", col="#E26D5A", at=0.1)], y=330)], actors=[A("luffy_g5", 540, "stand", "joy", s=0.85, y=1650)],
         label=L("RIDICULE", "danger", size=52, y=0.3)),
    dict(w=241, bg="spotlight", actors=[A("luffy", 540, "think", "think", s=1.0, sym="?")], label=L("EN COMMENTAIRE", "info")),
    dict(w=246, bg="sea", bgo={"tod": "sunset"}, actors=[A("luffy", 540, "hips", "joy", s=0.92)], outro={"l1": "GÉNIE", "l2": "OU IDIOT ?"}, vig=0.5),
]

THUMB_PROMPT = """Vertical 9:16 TikTok cover, 1080x1920. Flat 2D chibi cartoon style, big head small body, thick dark-brown outlines, bold saturated colors, clean vector shading.
Close-up of an original chibi interpretation of Luffy (One Piece): straw hat with a red band, messy black hair, small stitched scar under his left eye, red open vest,
furious expression, throwing a stretched rubber punch straight at an arrogant noble wearing a glass bubble helmet who is flying backwards in shock, yellow impact burst.
Behind them, a parchment WANTED poster with "3.000.000.000" in red. Red theater curtains in the background.
Large bold French text at the top, white with thick black outline: "IL A FRAPPÉ" and below in yellow "UN DIEU".
High contrast, dramatic lighting, keep the bottom 20% free of important elements. No watermark, no extra text."""
