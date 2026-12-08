# « Itachi » — Recap 2D (DA : assets/brand/da_recap2d/DA.md) — top 10 manga (Naruto)
# Each shot starts on raw word index "w" of input/words.json. Opens on the character's face.
# Animation rules (DA): every shot has an action (acts / to / poseAt / exprAt / enter / on).

TITLE = "Il a massacré son clan… pour une raison terrible 🩸"
HASHTAGS = ["#naruto", "#itachi", "#manga", "#histoire"]

THUMB_PROMPT = """Vertical 9:16 TikTok cover, 1080x1920. Flat 2D chibi cartoon style, thick dark-brown outlines, bold saturated colors, clean vector shading.
Tight close-up of the face of an original chibi interpretation of Itachi (Naruto): long straight black hair parted in the middle, glowing red eyes with three black dots,
soft lines under the eyes, calm sad expression, blue ninja headband with a scratched metal plate, black high-collar cloak with red clouds. The face fills most of the frame.
Only text: his name "ITACHI" in the middle of his forehead, engraved into the metal plate of his headband in place of the usual symbol, bold white uppercase letters with a subtle engraved/embossed look and a thin dark outline, clearly readable, centered between the eyebrows and the hairline.
No big title, no text above or behind his head. Simple soft blurred background: night sky with a big red moon and a few black crows. No watermark, no other text."""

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


def act(t, at=0.2, dur=0.5, **kw):
    return dict(type=t, at=at, dur=dur, **kw)


CAMIN = {"z0": 1.0, "z1": 1.1}
CAMCU = {"z0": 1.0, "z1": 1.06, "fy": 780}
NIGHT = {"tod": "night", "redmoon": True}
CROWS = dict(type="crows", y=420, h=400, n=8)


def falling(at0):
    return [A("clan_m", 200, "stand", "shock", s=0.7, acts=[act("fall", at0, 0.5, dir=-1)]), A("clan_f", 880, "stand", "shock", s=0.7, flip=True, acts=[act("fall", at0 + 0.35, 0.5)]),
            A("clan_m", 380, "stand", "shock", s=0.6, y=1380, acts=[act("fall", at0 + 0.7, 0.5, dir=-1)])]


WORD_FIX = {61: "Konoha", 88: "Konoha,", 94: "membres", 135: "l'Akatsuki", 136: "", 162: "'affrontent", 163: "", 164: "enfin,"}

SHOTS = [
    # --- hook: face first
    dict(w=0, bg="konoha", bgo=NIGHT, props=[CROWS], actors=[CU("itachi", "cold", acts=[act("nod", 0.7, 0.5)])], label=L("ITACHI", "lieu", size=56, y=0.1), cam=CAMCU),
    dict(w=2, bg="konoha", bgo=NIGHT, actors=falling(0.2) + [A("itachi_anbu", 620, "stand", "cold", s=0.8, back=True)], label=L("SON PROPRE CLAN", "danger", y=0.12), vig=0.6),
    dict(w=6, bg="spotlight", props=[dict(CROWS, y=500)], actors=[A("itachi", 540, "think", "think", s=1.0, exprAt=[1.0, "sad"])], label=L("UN SECRET", "autre", size=52)),
    dict(w=15, bg="konoha", bgo={"tod": "sunset"}, actors=[A("itachi", 330, "stand", "happy", s=0.85, look=0.5), A("sasuke_kid", 740, "open", "joy", s=1.0, look=-0.5, acts=[act("jump", 0.4, 0.45)])],
         label=L("SON PETIT FRÈRE", "rose")),
    dict(w=23, bg="konoha", bgo=NIGHT, props=[CROWS], actors=[MS("itachi", "cold", acts=[act("nod", 0.4, 0.5)])], label=L("ITACHI UCHIHA", "lieu", size=50, y=0.1), cam=CAMCU),
    # --- childhood
    dict(w=25, bg="gold", fx=["sparkle"], actors=[A("itachi_kid", 540, "cross", "determined", s=1.15, acts=[act("nod", 0.8, 0.5)])], label=L("UN GÉNIE", "positif", size=52)),
    dict(w=34, bg="wasteland", fx=["embers"], props=[dict(type="crowd", chars=["clan_m", "anbu", "villager_m"], n=5, y=1450, s=0.5, pose=["fists", "point"])],
         actors=[A("itachi_kid", 540, "stand", "shock", s=1.0, y=1700)], label=L("LA GUERRE", "danger", size=52), shake={"at": 0.6, "amp": 10}),
    dict(w=40, bg="spotlight", vig=0.65, actors=[A("itachi_kid", 540, "sad", "sad", s=1.15, exprAt=[1.4, "cry"], acts=[act("nod", 0.5, 0.6)])], label=L("LA HAINE = SOUFFRANCE", "danger")),
    # --- coup / choice
    dict(w=52, bg="interior", bgo={"window": False}, props=[dict(type="crowd", chars=["clan_m", "clan_f", "clan_m"], n=5, y=1600, s=0.62, color=True, expr="angry", pose=["fists", "point", "cross"])],
         label=L("COUP D'ÉTAT", "danger", size=52, y=0.15), shake={"at": 1.0, "amp": 8}),
    dict(w=62, bg="konoha", actors=[A("elder", 300, "point", "smirk", s=0.85), A("itachi_anbu", 760, "stand", "worried", s=0.85, flip=True)], label=L("CHOISIR", "autre", size=52)),
    dict(w=69, bg="spotlight", actors=[A("itachi_anbu", 540, "think", "think", s=1.0, look=-0.6, poseAt=[0.6, "sad"])],
         label=L("SON CLAN", "danger", x=-250, y=0.36), label2=L("LA PAIX", "positif", x=260, y=0.36, at=0.6)),
    dict(w=75, bg="red", actors=[CU("itachi_anbu", "cold", acts=[act("nod", 0.5, 0.5)])], stamp=ST("MISSION", 0.6, y=0.12), cam=CAMCU),
    dict(w=80, bg="dark", actors=[A("anbu", 250, "cross", "neutral", s=0.8, enter="left"), A("elder", 540, "hips", "smirk", s=0.85), A("anbu", 830, "cross", "neutral", s=0.8, flip=True, enter="right")],
         label=L("ORGANISATION SECRÈTE", "autre", y=0.12)),
    dict(w=89, bg="konoha", bgo=NIGHT, props=[CROWS], actors=falling(0.3) + [A("itachi_anbu", 620, "stand", "cold", s=0.85, enter="right")], label=L("TOUT SON CLAN", "danger", y=0.12), vig=0.65),
    dict(w=98, bg="spotlight", actors=[A("sasuke_kid", 540, "stand", "shock", s=1.2, exprAt=[0.7, "cry"])], label=L("UNE SEULE PERSONNE", "positif")),
    dict(w=104, bg="konoha", bgo=NIGHT, actors=[A("sasuke_kid", 540, "stand", "cry", s=2.4, y=2115, noGround=True)], label=L("SASUKE", "rose", size=52, y=0.1), cam=CAMCU),
    # --- the lie
    dict(w=108, bg="konoha", bgo=NIGHT, actors=[A("itachi", 280, "stand", "cold", s=0.88), A("sasuke_kid", 780, "sad", "cry", s=1.0, flip=True, acts=[act("fall", 0.8, 0.4, dir=1)])],
         label=L("ASSEZ FORT POUR LE TUER", "danger", y=0.12)),
    dict(w=117, bg="red", fx=["embers"], actors=[CU("itachi", "cold")], stamp=ST("SANS CŒUR", 0.7, y=0.12), cam={"z0": 1.0, "z1": 1.12, "fy": 840}),
    dict(w=128, bg="konoha", bgo=NIGHT, props=[CROWS], actors=[A("itachi", 560, "stand", "neutral", s=0.85, back=True, to=dict(x=1250, at=0.3, dur=1.6))], label=L("IL QUITTE LE VILLAGE", "lieu")),
    dict(w=133, bg="dark", actors=[A("pain", 270, "cross", "cold", s=0.8, enter="left"), A("itachi", 540, "stand", "cold", s=0.85, enter="up"), A("obito", 810, "cross", "neutral", s=0.8, flip=True, enter="right")],
         label=L("L'AKATSUKI", "danger", size=52, y=0.12)),
    dict(w=137, bg="dark", props=[dict(type="wanted", x=540, y=900, s=1.1, who="itachi", expr="cold", name="ITACHI UCHIHA", text="CRIMINEL")], cam=CAMIN),
    # --- revenge / death / truth
    dict(w=146, bg="wasteland", fx=["rain"], actors=[A("sasuke", -80, "fists", "rage", s=0.85, to=dict(x=560, at=0.0, dur=1.8))], label=L("LA VENGEANCE", "danger", size=52)),
    dict(w=156, bg="oni", props=[dict(type="vs", x=540, y=520, front=True)],
         actors=[A("itachi", 300, "stand", "cold", s=0.8, acts=[act("punch", 0.8, 0.5)]), A("sasuke", 790, "fists", "rage", s=0.8, flip=True, to=dict(x=700, at=0.3, dur=0.4))], shake={"at": 0.9, "amp": 18}),
    dict(w=165, bg="wasteland", fx=["rain"], actors=[A("itachi", 420, "reach", "happy", s=0.85, acts=[act("fall", 0.6, 0.6, dir=-1)]), A("sasuke", 780, "stand", "shock", s=0.85, flip=True)],
         label=L("IL MEURT", "danger", size=52), vig=0.6),
    dict(w=169, bg="wasteland", fx=["rain"], actors=[A("sasuke", 540, "sad", "sad", s=0.95, acts=[act("nod", 0.6, 0.5)])], label=L("APRÈS SA MORT", "lieu")),
    dict(w=173, bg="dark", actors=[A("obito", 300, "point", "neutral", s=0.85), A("sasuke", 760, "stand", "shock", s=0.85, flip=True, exprAt=[0.9, "cry"])], label=L("OBITO", "autre", size=52, y=0.1),
         stamp=ST("LA VÉRITÉ", 0.9, y=0.62)),
    dict(w=180, bg="konoha", bgo={"tod": "sunset"}, fx=["hearts"], actors=[A("itachi", 330, "stand", "happy", s=0.85, look=0.5, acts=[act("nod", 0.5, 0.5)]), A("sasuke_kid", 740, "open", "joy", s=1.0, look=-0.5)],
         label=L("IL L'AIMAIT", "rose", size=52)),
    dict(w=189, bg="spotlight", props=[dict(CROWS, y=500)], actors=[A("itachi", 540, "sad", "sad", s=1.0, exprAt=[1.8, "happy"], acts=[act("nod", 2.2, 0.5)])], label=L("DÉTESTÉ POUR LUI", "danger")),
    # --- war / last meeting
    dict(w=202, bg="wasteland", fx=["embers"], actors=[A("itachi", 540, "stand", "cold", s=0.9, enter="up")], label=L("GRANDE GUERRE NINJA", "lieu", y=0.12), flash=True),
    dict(w=210, bg="konoha", bgo={"tod": "sunset"}, actors=[A("itachi", 150, "stand", "happy", s=0.85, to=dict(x=420, at=0.2, dur=1.0)), A("sasuke", 780, "stand", "sad", s=0.85, flip=True, exprAt=[1.4, "cry"])],
         label=L("UNE DERNIÈRE FOIS", "rose")),
    dict(w=216, bg="spotlight", actors=[A("itachi", 540, "pray", "sad", s=1.0, acts=[act("nod", 1.8, 0.5)])], label=L("SON NOM", "danger", y=0.12, at=0.5), label2=L("SA FAMILLE", "danger", y=0.19, at=1.9),
         stamp=ST("SON AVENIR", 2.7, y=0.62)),
    dict(w=226, bg="konoha", bgo={"tod": "sunset"}, props=[dict(type="crowd", chars=["villager_m", "villager_f", "villager_o"], n=5, y=1650, s=0.6, color=True, expr="angry", pose=["point", "cross"])],
         actors=[A("itachi", 540, "stand", "sad", s=0.75, y=1300, back=True, to=dict(x=760, at=0.8, dur=1.6))], label=L("UN TRAÎTRE", "danger", size=52, y=0.15)),
    dict(w=236, bg="spotlight", props=[dict(CROWS, y=400)], actors=[A("itachi", 540, "think", "think", s=0.95, sym="?", acts=[act("nod", 1.0, 0.5)])], outro=True, vig=0.5),
]
