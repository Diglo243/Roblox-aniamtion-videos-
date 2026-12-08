# « Goku » — Recap 2D (DA : assets/brand/da_recap2d/DA.md) — top 10 manga n°1
# Each shot starts on raw word index "w" of input/words.json.

TITLE = "Envoyé pour détruire la Terre… il l'a sauvée 🌍"
HASHTAGS = ["#dragonball", "#goku", "#manga", "#histoire"]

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

WORD_FIX = {14: "", 15: "détruire", 17: "planète.", 18: "", 38: "Saiyan,", 141: "Tortue", 142: "Géniale.", 173: "Freezer,",
            180: "Krilin.", 188: "Super", 192: "Cell,", 206: "'au-delà,", 207: "", 208: "", 219: "Terre.", 225: "Terre"}

SHOTS = [
    # --- hook
    dict(w=0, bg="space", bgo={"ey": 1450, "es": 0.9}, props=[dict(type="pod", x=-100, y=500, s=0.7, vx=260, vy=160, trail=True, baby=True)], label=L("BÉBÉ", "lieu")),
    dict(w=10, bg="space", bgo={"earth": False}, props=[dict(type="pod", x=540, y=950, s=2.2, baby=True)], label=L("UNE SEULE MISSION", "danger"), cam=CAMIN),
    dict(w=15, bg="space", bgo={"ey": 1000, "es": 1.15, "target": True, "red": True}, stamp=ST("DÉTRUIRE", 0.3)),
    dict(w=19, bg="mountain", bgo={"crater": True}, label=L("UN ACCIDENT", "lieu"), cam={"z0": 1.0, "z1": 1.12, "fy": 1400}),
    dict(w=25, bg="mountain", bgo={"tod": "sunset"}, actors=[A("goku", 540, "hips", "smirk", s=0.9)], label=L("SON GOKU", "lieu", size=48), cam={"z0": 1.12, "z1": 1.0}),
    dict(w=27, bg="spotlight", actors=[A("goku_kid", 540, "stand", "neutral", s=1.1, look=0.3)], label=L("KAKAROT", "danger", size=48), cam=CAMIN),
    dict(w=35, bg="space", bgo={"ey": 1700, "es": 0.8}, actors=[A("raditz", 250, "cross", "smirk", s=0.62, shadow=True, eyes="#FF2B2B"), A("raditz", 830, "cross", "smirk", s=0.62, shadow=True, eyes="#FF2B2B", flip=True),
                                                                A("raditz", 540, "hips", "smirk", s=0.72, shadow=True, eyes="#FF2B2B")], label=L("LES SAIYANS", "danger")),
    # --- grandpa
    dict(w=47, bg="mountain", bgo={"hut": True}, actors=[A("grandpa", 380, "hold", "happy", s=0.85)], props=[dict(type="baby", x=505, y=1210, front=True)], label=L("UN VIEIL HOMME", "lieu")),
    dict(w=57, bg="mountain", bgo={"hut": True, "tod": "sunset"}, actors=[A("grandpa", 340, "stand", "happy", s=0.82, look=0.5), A("goku_kid", 700, "open", "joy", s=1.0, look=-0.5)], label=L("SON PETIT-FILS", "rose")),
    dict(w=64, bg="mountain", actors=[A("goku_kid", 540, "shock", "shock", s=0.9, y=1500, sym="!!!")], shake={"at": 0.5, "amp": 26}, stamp=ST("BOUM", 0.5), cam=CAMIN),
    dict(w=72, bg="mountain", actors=[A("goku_kid", 540, "stand", "worried", s=2.4, y=2115, noGround=True, sym="?", symAt=0.3, symDx=230)], cam=CAMCU),
    dict(w=77, bg="spotlight", actors=[A("goku_kid", 540, "think", "think", s=1.1, sym="?")], label=L("MISSION OUBLIÉE", "positif")),
    dict(w=82, bg="mountain", bgo={"tod": "sunset"}, fx=["sparkle"], actors=[A("goku_kid", 540, "open", "joy", s=1.15)], label=L("LE PLUS GENTIL", "positif"), cam=CAMIN),
    # --- secret / moon
    dict(w=90, bg="mountain", bgo={"tod": "night"}, actors=[A("goku_kid", 540, "sad", "worried", s=1.1, look=0.6)], label=L("UN SECRET", "autre")),
    dict(w=95, bg="mountain", bgo={"tod": "night", "moon": True}, label=L("PLEINE LUNE", "lieu", y=0.55), cam={"z0": 1.0, "z1": 1.12, "fy": 420}),
    dict(w=100, bg="red", props=[dict(type="ape", x=540, y=1700, s=1.0)], stamp=ST("SINGE GÉANT", 0.45, y=0.14), shake={"at": 0.45, "amp": 24}),
    dict(w=106, bg="mountain", bgo={"tod": "night", "moon": True, "hut": True}, props=[dict(type="ape", x=330, y=1900, s=0.75, col="#0A0608")], cam=CAMIN),
    dict(w=112, bg="mountain", bgo={"tod": "night"}, props=[dict(type="grave", x=540, y=1500, s=1.2, ball=True)], label=L("SON GRAND-PÈRE", "danger"), fx=["rain"]),
    # --- training
    dict(w=118, bg="spotlight", actors=[A("goku_kid", 540, "sad", "sad", s=1.0, sit=True)], label=L("SEUL", "danger")),
    dict(w=119, bg="mountain", actors=[A("goku_kid", 540, "fists", "determined", s=1.1)], label=L("UNE OBSESSION", "lieu"), cam=CAMIN),
    dict(w=125, bg="mountain", bgo={"tod": "sunset"}, actors=[MS("goku", "determined", pose="fists")], stamp=ST("PLUS FORT", 0.3), cam=CAMCU),
    dict(w=128, bg="gold", props=[dict(type="dragon_balls")], label=L("LES DRAGON BALLS", "lieu", y=0.18)),
    dict(w=136, bg="kame", actors=[A("roshi", 330, "stand", "smirk", s=0.8), A("goku_kid", 740, "fists", "determined", s=0.95, flip=True)], label=L("TORTUE GÉNIALE", "positif")),
    # --- Raditz
    dict(w=143, bg="wasteland", bgo={"crater": True}, actors=[A("raditz", 540, "cross", "smirk", s=0.85, at=0.25, enter="up")], label=L("RADITZ", "danger", size=48)),
    dict(w=151, bg="red", actors=[CU("raditz", "smirk", look=-0.2)], label=L("SON FRÈRE", "danger"), cam=CAMCU),
    dict(w=156, bg="wasteland", actors=[A("goku", 540, "shock", "shock", s=0.9)], stamp=ST("PAS HUMAIN", 0.25), shake={"at": 0.25, "amp": 16}),
    dict(w=161, bg="wasteland", actors=[A("gohan_kid", 540, "sad", "cry", s=1.15)], label=L("SON FILS", "rose")),
    dict(w=165, bg="wasteland", actors=[A("goku", 380, "fists", "rage", s=0.82), A("raditz", 720, "shock", "shock", s=0.85, flip=True)], props=[dict(type="beam", x=1200, x2=-100, y=1050, at0=0.6, front=True)],
         label=L("SACRIFICE", "danger"), shake={"at": 0.7, "amp": 22}),
    dict(w=168, bg="afterlife", actors=[A("goku", 540, "stand", "neutral", s=0.85, halo=True)], label=L("MORT", "danger")),
    dict(w=170, bg="wasteland", actors=[A("goku", 540, "hips", "smirk", s=0.9, at=0.1, enter="up")], flash=True, label=L("DE RETOUR", "positif")),
    # --- Freezer / SSJ
    dict(w=172, bg="namek", actors=[A("freezer", 540, "cross", "smirk", s=0.85)], label=L("FREEZER", "autre", size=48)),
    dict(w=174, bg="namek", actors=[A("freezer", 300, "point", "smirk", s=0.75), A("krilin", 760, "shock", "shock", s=1.0, flip=True)], label=L("KRILIN", "danger"), shake={"at": 1.0, "amp": 14}),
    dict(w=181, bg="red", fx=["embers"], actors=[CU("goku", "rage")], shake={"at": 0.2, "amp": 10, "dur": 1.5}, cam=CAMCU),
    dict(w=187, bg="gold", fx=["sparkle"], actors=[A("goku_ssj", 540, "fists", "rage", s=0.95)], stamp=ST("SUPER SAIYAN", 0.2, y=0.13), flash=True, shake={"at": 0.2, "amp": 20}),
    # --- Cell / afterlife
    dict(w=190, bg="wasteland", bgo={"arena": True}, actors=[A("cell", 540, "cross", "smirk", s=0.88)], label=L("CELL", "positif", size=48)),
    dict(w=193, bg="spotlight", actors=[A("goku_ssj", 540, "pray", "determined", s=0.9)], label=L("UNE 2E FOIS", "danger")),
    dict(w=199, bg="afterlife", actors=[A("goku", 540, "hips", "happy", s=0.88, halo=True)], label=L("L'AU-DELÀ", "lieu")),
    dict(w=209, bg="space", bgo={"ey": 1000, "es": 0.9}, props=[dict(type="villains_ring")], label=L("LES ENNEMIS", "danger", y=0.12)),
    dict(w=214, bg="spotlight", actors=[A("goku", 540, "think", "think", s=0.88, halo=True)], cam=CAMIN),
    # --- ending
    dict(w=220, bg="mountain", bgo={"tod": "sunset"}, fx=["sparkle"], actors=[A("goku", 540, "open", "joy", s=0.9)], label=L("HÉROS", "positif")),
    dict(w=226, bg="space", bgo={"ey": 1000, "es": 1.05}, label=L("SAUVÉE ENCORE ET ENCORE", "positif", y=0.2), cam=CAMIN),
    dict(w=231, bg="mountain", actors=[A("goku", 540, "stand", "happy", s=0.9, look=0.4)], label=L("PAS LA GLOIRE", "lieu")),
    dict(w=239, bg="space", bgo={"ey": 1450, "es": 0.9}, props=[dict(type="pod", x=-100, y=500, s=0.7, vx=260, vy=160, trail=True, baby=True)]),
    dict(w=246, bg="space", bgo={"ey": 1350, "es": 1.0}, actors=[A("goku", 540, "hips", "smirk", s=0.8, y=1180, noGround=True)], label=L("SON PROTECTEUR", "positif", y=0.1), cam={"z0": 1.1, "z1": 1.0}),
    dict(w=252, bg="mountain", bgo={"tod": "night", "moon": True}, actors=[A("goku", 540, "think", "think", s=0.85, look=0.4)], outro=True, vig=0.5),
]

THUMB_PROMPT = """Vertical 9:16 TikTok cover, 1080x1920. Flat 2D chibi cartoon style, big head small body, thick dark-brown outlines, bold saturated colors, clean vector shading.
Close-up of an original chibi interpretation of Goku (Dragon Ball): spiky black hair, orange and blue martial-arts gi, determined clenched-teeth expression,
the right half of his hair turning glowing golden Super Saiyan with a yellow energy aura. Behind him, planet Earth in deep space with a red target crosshair on it.
Large bold French text at the top, white with thick black outline: "ENVOYÉ POUR DÉTRUIRE" and below in yellow "LA TERRE".
High contrast, dramatic lighting, simple background, keep the bottom 20% free of important elements. No watermark, no extra text."""
