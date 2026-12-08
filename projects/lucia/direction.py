# « Lucia » — Recap 2D (DA : assets/brand/da_recap2d/DA.md)
# Each shot starts on raw word index "w" of input/words.json.

G = 1560  # ground line


def A(c, x=540, pose="stand", expr="neutral", s=0.85, y=None, **kw):
    """full-body actor"""
    d = dict(c=c, x=x, y=G if y is None else y, scale=s, pose=pose, expr=expr)
    d.update(kw)
    return d


def CU(c, expr="neutral", x=540, s=1.9, pose="stand", **kw):
    """close-up: head centred around y≈760"""
    return A(c, x, pose, expr, s, y=760 + 845 * s, noGround=True, **kw)


def MS(c, expr="neutral", x=540, s=1.3, pose="stand", **kw):
    """medium shot: head around y≈820"""
    return A(c, x, pose, expr, s, y=820 + 845 * s, noGround=True, **kw)


def L(text, kind="info", **kw):
    return dict(text=text, kind=kind, **kw)


def ST(text, at=0.25, **kw):
    return dict(text=text, at=at, **kw)


CAMIN = {"z0": 1.0, "z1": 1.1}
CAMCU = {"z0": 1.0, "z1": 1.06, "fy": 760}

WORD_FIX = {46: "sait", 47: "", 48: "marcher,", 203: "les", 204: "Keys."}

MUSIC = None  # pas de musique de fond (ancien réglage : {"drop_words": [99, 283], "build_word": 177, "hit_words": [224, 297]})
MUSIC_GAIN_DB = -14

SHOTS = [
    # --- hook
    dict(w=0, bg="cell", bgo={"tally": 30}, actors=[A("lucia_prison", 380, "sad", "sad", sit=True, look=0.4)], label=L("DES ANNÉES", "lieu"), cam=CAMIN),
    dict(w=10, bg="interior", actors=[A("mother", 300, "sad", "worried", s=0.72), A("father", 560, "cross", "sad", s=0.72), A("lucia", 820, "open", "determined", s=0.8, flip=True)],
         label=L("SA FAMILLE", "rose")),
    dict(w=14, bg="prison_ext", bgo={"open": True}, actors=[A("lucia_prison", 540, "hold", "neutral", s=0.5, y=1470, at=0.6, enter="up")], label=L("LIBÉRÉE", "positif"), cam={"z0": 1.0, "z1": 1.15, "fy": 1200}),
    dict(w=22, bg="sunset_city", actors=[MS("lucia", "determined", look=-0.3)], cam=CAMCU, whoosh=True),
    dict(w=28, bg="red", actors=[CU("lucia", "cold", look=0.0)], stamp=ST("INCONTRÔLABLE", 0.5, size=78), shake={"at": 0.5, "amp": 14}),
    dict(w=34, bg="sunset_city", actors=[A("lucia", 540, "hips", "smirk", s=0.9)], label=L("LUCIA CAMINOS", "lieu", size=44), cam={"z0": 1.12, "z1": 1.0}),
    # --- childhood
    dict(w=36, bg="gym", actors=[A("father", 340, "fists", "angry", s=0.8, flip=True), A("lucia_kid", 760, "fists", "determined", s=1.0, gloves=True)], label=L("SON PÈRE")),
    dict(w=43, bg="gym", actors=[A("lucia_kid", 540, "fists", "determined", s=1.9, y=1880, noGround=True, gloves=True)], label=L("DÈS SES PREMIERS PAS", "lieu"), cam=CAMCU),
    dict(w=49, bg="night_city", fx=["rain"], actors=[A("lucia_kid", 200, "sad", "sad", s=1.0, walk=1.0)], cam={"z0": 1.0, "z1": 1.08}),
    dict(w=54, bg="night_city", fx=["rain"], actors=[A("goon", 260, "cross", "neutral", s=0.75, shadow=True, eyes="#FFFFFF"), A("goon", 820, "cross", "neutral", s=0.75, shadow=True, eyes="#FFFFFF", flip=True),
                                                    A("lucia_kid", 540, "sad", "worried", s=1.0, sym="?")], label=L("PAS FACILE", "danger")),
    dict(w=59, bg="interior", bgo={"couch": True}, actors=[A("lucia_kid", 540, "think", "think", s=1.05, look=0.5)], cam=CAMIN),
    dict(w=63, bg="spotlight", props=[dict(type="gift", x=540, y=900, s=1.1, xAt=0.7)], actors=[A("lucia_kid", 760, "sad", "sad", s=0.9, look=-0.6)], label=L("PERSONNE", "danger"), sfx=[("crack", 0.7, -18)]),
    # --- prison
    dict(w=70, bg="night_city", fx=["police"], props=[dict(type="car", x=820, y=1500, s=0.9, police=True, flip=True)], actors=[A("lucia", 380, "shock", "shock", s=0.85)],
         label=L("L'AFFAIRE", "danger"), sfx=[("alarm", 0.0, -24)]),
    dict(w=79, bg="cell", actors=[A("lucia_prison", 540, "pray", "shock", s=0.9)], props=[dict(type="bars", front=True, slam=True, at=0.35)], shake={"at": 0.6, "amp": 26},
         stamp=ST("ENFERMÉE", 0.62), sfx=[("crack", 0.55, -14)]),
    dict(w=84, bg="prison_ext", bgo={"night": True}, label=L("PÉNITENTIER DE LEONIDA", "lieu", size=38), cam={"z0": 1.0, "z1": 1.12, "fy": 1100}),
    dict(w=88, bg="interior", bgo={"window": False}, props=[dict(type="frame", x=540, y=860, s=1.15, n=3, candles=True)], label=L("SA FAMILLE", "rose", y=0.16), cam={"z0": 1.0, "z1": 1.08, "fy": 860}),
    dict(w=93, bg="cell", bgo={"tally": 45, "night": True}, actors=[A("lucia_prison", 420, "sad", "cry", sit=True)], label=L("SA LIBERTÉ", "danger"), cam=CAMIN),
    dict(w=99, bg="gold", fx=["sparkle"], actors=[MS("lucia_prison", "happy", look=0.2)], label=L("LA CHANCE", "positif"), sfx=[("sparkle", 0.1, -16)], cam=CAMCU),
    dict(w=104, bg="prison_ext", bgo={"open": True}, actors=[A("lucia", 540, "hold", "smirk", s=0.62, y=1520, walk=0.0, at=0.3, enter="up")], props=[dict(type="bag", x=640, y=1530)],
         label=L("ENFIN DEHORS", "positif"), cam={"z0": 1.0, "z1": 1.12, "fy": 1250}),
    dict(w=109, bg="red", actors=[CU("lucia", "cold", look=0.35)], label=L("PLUS LA MÊME", "danger"), cam=CAMCU),
    dict(w=117, bg="spotlight", actors=[A("lucia", 540, "think", "think", s=0.85, look=-0.4)], label=L("UNE CHOSE"), cam=CAMIN),
    dict(w=122, bg="night_city", fx=["money"], actors=[A("boss", 270, "cross", "smirk", s=0.75), A("boss", 810, "hips", "smirk", s=0.75, flip=True)], label=L("CE MONDE", "autre")),
    dict(w=125, bg="night_city", bgo={"houses": True}, actors=[A("lucia", 540, "sad", "worried", s=0.85)], stamp=ST("HONNÊTE = PAUVRE", 0.9, size=70), cam=CAMIN),
    # --- dream / mother
    dict(w=132, bg="villa", fx=["sparkle"], label=L("SON PLUS GRAND RÊVE", "lieu"), cam={"z0": 1.0, "z1": 1.1, "fy": 1100}),
    dict(w=136, bg="villa", fx=["money"], actors=[A("mother", 400, "open", "joy", s=0.8), A("lucia", 740, "hips", "happy", s=0.8)], label=L("SA MÈRE", "rose"), sfx=[("cash", 0.3, -18)]),
    dict(w=146, bg="interior", fx=["hearts"], actors=[MS("mother", "love", s=1.4)], cam=CAMCU),
    dict(w=151, bg="liberty", fx=["snow"], actors=[A("mother", 400, "stand", "sad", s=0.8, walk=0.25), A("lucia_kid", 640, "stand", "sad", s=1.0, walk=0.25)], label=L("LIBERTY CITY", "lieu")),
    dict(w=157, bg="interior", props=[dict(type="clock", x=780, y=560)], actors=[A("lucia", 420, "cross", "determined", s=0.88)], label=L("FINI D'ATTENDRE", "danger"), cam=CAMIN),
    dict(w=163, bg="interior", bgo={"window": False, "lamp": False}, props=[dict(type="door", x=540, y=1500, knock=True)], label=L("LA CHANCE ?", "positif", y=0.2), sfx=[("knock", 0.2, -16)]),
    dict(w=170, bg="sunset_city", actors=[MS("lucia", "determined", pose="fistup", s=1.25)], stamp=ST("SON DESTIN", 0.75), cam=CAMCU),
    # --- Jason
    dict(w=177, bg="sunset_city", actors=[A("lucia", 300, "hips", "smirk", s=0.8), A("jason", 790, "stand", "smirk", s=0.84, flip=True, at=0.2, enter="right")], whoosh=True),
    dict(w=183, bg="sunset_city", actors=[MS("jason", "smirk", look=-0.2)], label=L("JASON DUVAL", "lieu", size=44), cam=CAMCU),
    dict(w=185, bg="military", actors=[A("jason_army", 540, "hips", "cold", s=0.88)], label=L("ANCIEN MILITAIRE", "positif"), cam=CAMIN),
    dict(w=188, bg="night_city", actors=[A("goon", 220, "cross", "neutral", s=0.8, shadow=True, eyes="#FF3B3B"), A("boss", 860, "cross", "neutral", s=0.8, shadow=True, eyes="#FF3B3B", flip=True),
                                         A("jason_kid", 540, "sad", "worried", s=1.0, look=-0.5)], label=L("AU MILIEU DES CRIMINELS", "danger", size=38)),
    dict(w=195, bg="dark", props=[dict(type="table", x=540, y=1420)], actors=[A("boss", 330, "cross", "smirk", s=0.7), A("goon", 770, "cross", "cold", s=0.7, flip=True), A("jason", 540, "stand", "cold", s=0.62, y=1640)],
         label=L("DES TRAFIQUANTS", "danger")),
    dict(w=202, bg="beach", props=[dict(type="boat", x=300, y=1300, vx=90)], label=L("LES KEYS", "lieu"), cam={"z0": 1.0, "z1": 1.08, "fy": 1250}),
    dict(w=205, bg="beach", fx=["hearts"], actors=[A("lucia", 410, "stand", "love", s=0.8, look=0.6), A("jason", 670, "stand", "happy", s=0.84, flip=True, look=-0.6)], label=L("LES DEUX", "rose")),
    dict(w=209, bg="sunset_city", bgo={"houses": False}, props=[dict(type="newhouse", x=540, y=1330, s=0.9)], actors=[A("lucia", 300, "open", "joy", s=0.72), A("jason", 790, "hips", "happy", s=0.75, flip=True)],
         label=L("UNE NOUVELLE VIE", "positif")),
    # --- the job goes wrong
    dict(w=217, bg="bank_night", actors=[A("jason_mask", 400, "stand", "neutral", s=0.78), A("lucia_mask", 680, "stand", "neutral", s=0.74)], label=L("UNE OPÉRATION FACILE"), cam=CAMIN),
    dict(w=224, bg="bank_night", bgo={"alarm": True}, fx=["shards"], actors=[A("jason_mask", 380, "shock", "shock", s=0.78), A("lucia_mask", 700, "shock", "shock", s=0.74)], stamp=ST("ÇA TOURNE MAL", 0.2, size=80),
         shake={"at": 0.2, "amp": 28, "dur": 0.5}, sfx=[("alarm", 0.1, -20)]),
    dict(w=226, bg="red", actors=[A("goon", 140, "cross", "neutral", s=0.7, shadow=True, eyes="#FF3B3B"), A("boss", 940, "cross", "neutral", s=0.7, shadow=True, eyes="#FF3B3B", flip=True),
                                  A("lucia", 400, "fists", "angry", s=0.8), A("jason", 690, "fists", "angry", s=0.84, flip=True)], label=L("SOUDAIN", "danger")),
    dict(w=233, bg="board", props=[dict(type="photo_wall")], label=L("CONSPIRATION", "danger", y=0.12), cam={"z0": 1.0, "z1": 1.1, "fy": 900}),
    dict(w=237, bg="map", bgo={"spread": True, "pins": [dict(x=680, y=760, text="LEONIDA", col="#FFD21F", at=0)]}, label=L("TOUT L'ÉTAT", "danger", y=0.82)),
    dict(w=246, bg="night_city", bgo={"lamp": False}, props=[dict(type="car", x=-150, y=1500, s=1.3, col="#E0B23A", lights=True, vx=420)], sfx=[("engine", 0.0, -22)], label=L("LEUR SEULE CHANCE", "lieu"), cam={"z0": 1.0, "z1": 1.06}),
    dict(w=254, bg="sunset_city", actors=[MS("lucia", "determined", x=330, s=1.15, look=0.7), MS("jason", "determined", x=760, s=1.2, flip=True, look=-0.7)], label=L("CONFIANCE", "positif"), cam=CAMCU),
    dict(w=260, bg="night_city", props=[dict(type="goon_crowd", y=1600, n=6, s=0.6, dollar=True, eyes="#5DD35A")], label=L("TOUT LE MONDE VEUT QUELQUE CHOSE", "autre", size=34)),
    dict(w=271, bg="gold", props=[dict(type="heart", x=540, y=640, s=0.9)], actors=[A("lucia", 380, "stand", "love", s=0.78, look=0.6), A("jason", 700, "stand", "happy", s=0.82, flip=True, look=-0.6)], label=L("FORCE", "positif", y=0.12)),
    dict(w=279, bg="red", props=[dict(type="heart", x=540, y=820, s=1.1, broken=True, breakAt=0.35, glow=False)], stamp=ST("FAIBLESSE", 0.45), sfx=[("crack", 0.35, -14)]),
    # --- ending
    dict(w=283, bg="beach", actors=[A("lucia", 540, "stand", "neutral", s=0.85, back=True)], label=L("LIBRE ?", "lieu"), cam={"z0": 1.0, "z1": 1.1, "fy": 1100}),
    dict(w=292, bg="dark", actors=[CU("lucia", "worried", look=-0.3)], cam=CAMCU),
    dict(w=297, bg="sunset_city", props=[dict(type="shadow_bars", front=True)], actors=[A("lucia", 540, "sad", "sad", s=0.88)], label=L("SANS BARREAUX", "danger"), cam={"z0": 1.12, "z1": 1.0}),
    dict(w=305, bg="night_city", actors=[A("lucia", 540, "think", "think", s=0.85, look=0.4)], outro=True, vig=0.5),
]
