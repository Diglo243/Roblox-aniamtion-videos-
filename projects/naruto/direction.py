# « Naruto » — Recap 2D (DA : assets/brand/da_recap2d/DA.md) — top 10 manga n°3
# Each shot starts on raw word index "w" of input/words.json. Opens on the character's face.
# Animation rules (DA): every shot has an action (acts / to / poseAt / exprAt / enter / on).

TITLE = "Tout le village le détestait… puis il est devenu leur héros 🦊"
HASHTAGS = ["#naruto", "#narutouzumaki", "#manga", "#histoire"]

THUMB_PROMPT = """Vertical 9:16 TikTok cover, 1080x1920. Flat 2D chibi cartoon style, thick dark-brown outlines, bold saturated colors, clean vector shading.
Tight close-up of the face of an original chibi interpretation of Naruto: spiky bright-blond hair, blue ninja headband with a metal plate,
three whisker marks on each cheek, bright blue eyes, determined look, orange and black jacket. The face fills most of the frame.
Only text: his name "NARUTO" in the middle of his forehead, engraved into the metal plate of his headband in place of the usual symbol, bold white uppercase letters with a subtle engraved/embossed look and a thin dark outline, clearly readable, centered between the eyebrows and the hairline.
No big title, no text above or behind his head. Simple soft blurred village background at sunset. No watermark, no other text."""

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
ANGRY = dict(type="crowd", chars=["villager_m", "villager_f", "villager_o", "villager_m"], n=5, y=1620, s=0.6, color=True, expr="angry", pose=["point", "cross", "fists"])
CHEER = dict(type="crowd", chars=["villager_m", "villager_f", "kid_a", "villager_o", "kid_b"], n=5, y=1650, s=0.6, color=True, expr="joy", pose=["open", "fistup", "wave"], jump=True)

WORD_FIX = {9: "amour,", 45: "Hokage,", 56: "queues", 113: "Hokage.", 149: "Jiraiya", 170: "le", 171: "ramener,", 186: "Konoha,",
            214: "Il", 215: "participe", 219: "4e", 223: "retrouve", 227: "combat", 246: "7e", 247: "Hokage."}

SHOTS = [
    # --- hook: face first
    dict(w=0, bg="konoha", bgo={"tod": "sunset"}, actors=[CU("naruto", "determined", acts=[act("nod", 0.5, 0.6)])], label=L("NARUTO", "lieu", size=56, y=0.1), cam=CAMCU),
    dict(w=3, bg="spotlight", actors=[A("naruto_kid", 540, "sad", "sad", s=1.15, exprAt=[0.6, "cry"])], label=L("SANS PARENTS", "danger")),
    dict(w=5, bg="konoha", actors=[A("kid_a", 760, "stand", "happy", s=1.0, to=dict(x=1150, at=0.1, dur=1.0)), A("naruto_kid", 300, "reach", "worried", s=1.0)], label=L("SANS AMIS", "danger")),
    dict(w=8, bg="konoha", bgo={"tod": "night"}, fx=["rain"], actors=[A("naruto_kid", 540, "sad", "cry", s=1.05)], label=L("SANS AMOUR", "danger"), cam=CAMIN),
    dict(w=10, bg="konoha", bgo={"tod": "sunset"}, props=[ANGRY], label=L("TOUT UN VILLAGE", "lieu", y=0.2), shake={"at": 1.0, "amp": 8}),
    dict(w=19, bg="konoha", fx=["sparkle"], props=[CHEER], actors=[A("naruto", 540, "stand", "shock", s=0.7, y=1300, exprAt=[0.6, "joy"])], label=L("SON NOM", "positif", y=0.15)),
    dict(w=26, bg="gold", fx=["sparkle"], actors=[A("naruto", 540, "stand", "joy", s=0.95, acts=[act("raise", 0.1, 0.4)])], label=L("NARUTO UZUMAKI", "lieu", size=52, y=0.1), flash=True),
    # --- birth / fox / seal
    dict(w=28, bg="konoha", bgo={"tod": "night"}, props=[dict(type="baby", x=540, y=1150, hair="#F7CF35")], label=L("SA NAISSANCE", "rose"), cam={"z0": 1.0, "z1": 1.2, "fy": 1100}),
    dict(w=33, bg="konoha", bgo={"tod": "night", "red": True}, fx=["embers"], props=[dict(type="fox", x=540, y=560, s=0.75, rise=True)], label=L("UN DÉMON", "danger", y=0.62), shake={"at": 0.3, "amp": 22, "dur": 0.8}),
    dict(w=40, bg="konoha", bgo={"tod": "night"}, actors=[MS("minato", "determined", acts=[act("nod", 0.6, 0.5)])], label=L("MINATO", "lieu", size=48, y=0.08),
         label2=L("4E HOKAGE", "positif", y=0.14, at=0.9), cam=CAMCU),
    dict(w=46, bg="red", props=[dict(type="fox", x=540, y=420, s=0.55, alpha=0.6), dict(type="seal", x=540, y=1050, s=1.1, at=0.3)],
         actors=[A("minato", 540, "pray", "determined", s=0.85, y=1650, poseAt=[0.9, "open"])], label=L("SACRIFICE", "danger", y=0.1), flash=True),
    dict(w=51, bg="dark", fx=["embers"], props=[dict(type="fox", x=540, y=700, s=0.9, rise=True)], label=L("RENARD À 9 QUEUES", "danger", y=0.1), shake={"at": 0.2, "amp": 14}),
    dict(w=57, bg="konoha", bgo={"tod": "night"}, props=[dict(type="baby", x=540, y=1150, hair="#F7CF35"), dict(type="seal", x=540, y=1150, s=0.5, col="#FF7A3A", at=0.2)],
         label=L("DANS SON PROPRE FILS", "danger"), cam={"z0": 1.05, "z1": 1.25, "fy": 1120}),
    # --- lonely childhood
    dict(w=61, bg="spotlight", actors=[A("naruto_kid", 540, "think", "think", s=1.1, sym="?", symAt=0.3, acts=[act("nod", 1.0, 0.6)])], label=L("LA VÉRITÉ ?", "autre")),
    dict(w=68, bg="konoha", props=[ANGRY], actors=[A("naruto_kid", 540, "sad", "sad", s=0.9, y=1300, exprAt=[0.8, "cry"])], label=L("UN MONSTRE", "danger", y=0.15)),
    dict(w=75, bg="konoha", actors=[A("kid_a", 560, "stand", "happy", s=1.0, to=dict(x=1200, at=0.3, dur=1.2)), A("kid_b", 760, "stand", "happy", s=1.0, to=dict(x=1300, at=0.2, dur=1.2)),
                                   A("naruto_kid", 260, "reach", "worried", s=1.0, exprAt=[1.1, "sad"])], label=L("REJETÉ", "danger")),
    dict(w=82, bg="konoha", bgo={"tod": "sunset"}, props=[dict(type="swing", id="sw", x=430, y=1560, len=380, amp=0.12)],
         actors=[A("naruto_kid", 430, "sad", "sad", s=0.95, y=1560 + 190 * 0.95 * 0.66 - 15, sit=True, on="sw", noGround=True)], label=L("COMPLÈTEMENT SEUL", "danger", y=0.15)),
    # --- pranks / dream
    dict(w=87, bg="konoha", actors=[A("naruto_kid", 120, "open", "joy", s=1.0, to=dict(x=820, at=0.0, dur=1.1))], label=L("DES BÊTISES", "autre")),
    dict(w=92, bg="konoha", bgo={"paint": True}, actors=[A("naruto_kid", 540, "wave", "joy", s=0.8, y=1700, acts=[act("jump", 0.9, 0.45)])], label=L("LES MONUMENTS", "lieu", y=0.12), cam={"z0": 1.15, "z1": 1.0, "fy": 700}),
    dict(w=98, bg="spotlight", actors=[A("naruto_kid", 540, "open", "joy", s=1.15, acts=[act("jump", 0.2, 0.45), act("wave", 0.8, 1.0)])], label=L("REGARDEZ-MOI !", "rose")),
    dict(w=105, bg="konoha", bgo={"tod": "sunset"}, actors=[A("naruto_kid", 540, "stand", "determined", s=1.1, y=1650, poseAt=[0.4, "fistup"])], stamp=ST("HOKAGE", 0.6, y=0.12, size=110)),
    # --- Iruka
    dict(w=114, bg="konoha", actors=[A("iruka", 540, "hips", "happy", s=0.95, enter="right")], label=L("IRUKA", "positif", size=52)),
    dict(w=120, bg="interior", bgo={"window": False}, props=[dict(type="counter", y=1330, front=True), dict(type="ramen", x=320, y=1320, s=0.8, front=True), dict(type="ramen", x=760, y=1320, s=0.8, front=True)],
         fx=["hearts"], actors=[A("iruka", 760, "stand", "happy", s=0.85, look=-0.5, acts=[act("nod", 0.4, 0.6)]), A("naruto_kid", 320, "open", "joy", s=1.0, look=0.5)], label=L("RECONNU", "positif")),
    dict(w=129, bg="spotlight", props=[dict(type="fox", x=540, y=650, s=0.6, shadow=True)], actors=[A("naruto_kid", 540, "stand", "happy", s=1.05, exprAt=[0.2, "joy"])], label=L("PAS UN DÉMON", "positif", y=0.12)),
    # --- team 7 / Jiraiya
    dict(w=137, bg="konoha", actors=[A("sasuke", 250, "cross", "cold", s=0.78, enter="left"), A("naruto", 540, "hips", "joy", s=0.8, acts=[act("jump", 1.2, 0.45)]), A("sakura", 830, "stand", "happy", s=0.78, enter="right")],
         label=L("ÉQUIPE 7", "lieu", size=52, y=0.12)),
    dict(w=146, bg="konoha", bgo={"tod": "sunset"}, actors=[A("jiraiya", 330, "hips", "smirk", s=0.82, acts=[act("nod", 0.8, 0.5)]), A("naruto", 760, "fists", "determined", s=0.8, flip=True, acts=[act("jump", 0.3, 0.4)])],
         label=L("JIRAIYA", "positif", size=52, y=0.12)),
    dict(w=154, bg="gold", props=[dict(type="dotlines"), dict(type="rasengan", x=750, y=1080, r=110, at=0.3, front=True)], actors=[A("naruto", 540, "reach", "determined", s=0.95, acts=[act("stomp", 0.3, 0.4)])],
         label=L("SA PUISSANCE", "lieu", y=0.12), shake={"at": 0.3, "amp": 12}),
    # --- Sasuke leaves / promise
    dict(w=161, bg="konoha", bgo={"tod": "night"}, actors=[A("sasuke", 560, "stand", "cold", s=0.85, back=True, to=dict(x=1250, at=0.3, dur=1.4))], label=L("SASUKE S'EN VA", "danger")),
    dict(w=166, bg="konoha", bgo={"tod": "night"}, actors=[CU("naruto", "determined", acts=[act("nod", 0.6, 0.5)])], stamp=ST("PROMIS", 0.7, y=0.12), cam=CAMCU),
    dict(w=172, bg="wasteland", fx=["rain"], actors=[A("naruto", -100, "stand", "determined", s=0.85, to=dict(x=700, at=0.0, dur=2.2))], label=L("DES ANNÉES", "lieu")),
    # --- Pain
    dict(w=183, bg="konoha_ruin", fx=["dust"], actors=[A("pain", 540, "cross", "cold", s=0.9, enter="up")], label=L("PAIN", "danger", size=56), shake={"at": 0.1, "amp": 26, "dur": 0.7}, flash=True),
    dict(w=187, bg="konoha_ruin", actors=[A("naruto_hokage", 540, "hips", "determined", s=0.9, enter="up")], label=L("IL REVIENT", "positif"), flash=True, shake={"at": 0.35, "amp": 18}),
    dict(w=190, bg="konoha_ruin", props=[dict(type="vs", x=540, y=480, front=True)],
         actors=[A("naruto", 300, "fists", "rage", s=0.8, to=dict(x=420, at=0.5, dur=0.3), acts=[act("punch", 0.8, 0.5)]), A("pain", 800, "cross", "cold", s=0.8, flip=True, exprAt=[1.1, "shock"], acts=[act("jump", 1.1, 0.35, h=60)])],
         shake={"at": 1.1, "amp": 20}),
    dict(w=197, bg="konoha_ruin", props=[dict(ANGRY, expr="shock", pose=["shock", "stand"])], actors=[A("naruto", 540, "stand", "neutral", s=0.75, y=1300, back=True, acts=[act("nod", 0.5, 0.5)])],
         label=L("PLUS UN MONSTRE", "positif", y=0.15)),
    dict(w=208, bg="konoha_ruin", fx=["sparkle"], props=[CHEER], actors=[A("naruto", 540, "open", "joy", s=0.75, y=1300)], label=L("LEUR SAUVEUR", "positif", size=52, y=0.15)),
    # --- war / parents / Sasuke
    dict(w=214, bg="wasteland", fx=["embers"], props=[dict(type="crowd", chars=["naruto", "sakura", "iruka", "villager_m"], n=6, y=1500, s=0.5)],
         actors=[A("naruto", 540, "fists", "determined", s=0.8, y=1700, enter="up")], label=L("4E GRANDE GUERRE NINJA", "danger", y=0.12)),
    dict(w=223, bg="afterlife", fx=["hearts"], actors=[A("minato", 270, "stand", "happy", s=0.8, look=0.6), A("kushina", 810, "stand", "cry", s=0.8, look=-0.6),
                                                     A("naruto", 540, "open", "joy", s=0.8, acts=[act("jump", 0.3, 0.45)])], label=L("SES PARENTS", "rose", size=52)),
    dict(w=226, bg="wasteland", props=[dict(type="dotlines")], actors=[A("sasuke", 330, "fists", "determined", s=0.82, enter="left", acts=[act("punch", 1.4, 0.5)]), A("naruto", 750, "fists", "determined", s=0.82, flip=True, enter="right", acts=[act("punch", 1.6, 0.5)])],
         label=L("SAUVER LE MONDE", "positif", y=0.12)),
    # --- ending
    dict(w=236, bg="spotlight", vig=0.7, actors=[A("naruto_kid", 540, "sad", "sad", s=1.1, exprAt=[1.0, "cry"])], label=L("LE GARÇON REJETÉ", "danger")),
    dict(w=243, bg="konoha", bgo={"faces": 5, "newFace": True}, fx=["sparkle"], actors=[A("naruto_hokage", 540, "hips", "smirk", s=0.9, y=1700, acts=[act("nod", 0.9, 0.5)])],
         stamp=ST("7E HOKAGE", 0.35, y=0.62, size=100), flash=True),
    dict(w=248, bg="konoha", bgo={"tod": "sunset"}, actors=[CU("naruto_hokage", "happy", exprAt=[1.0, "joy"])], label=L("RECONNU", "positif", size=52, y=0.1), cam=CAMCU),
    dict(w=253, bg="konoha", bgo={"tod": "sunset", "faces": 5}, fx=["sparkle"], props=[CHEER], actors=[A("naruto_hokage", 540, "stand", "joy", s=0.75, y=1300, acts=[act("raise", 0.3, 0.4)])],
         label=L("LE HÉROS DU VILLAGE", "positif", y=0.12)),
    dict(w=264, bg="spotlight", actors=[A("naruto", 540, "think", "think", s=0.95, sym="?", acts=[act("nod", 1.2, 0.5)])], outro=True, vig=0.5),
]
