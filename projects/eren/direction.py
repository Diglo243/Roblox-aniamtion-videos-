# « Eren » — Recap 2D (DA : assets/brand/da_recap2d/DA.md) — top 10 manga (L'Attaque des Titans)
# Each shot starts on raw word index "w" of input/words.json. Opens on the character's face.
# Animation rules (DA): every shot has an action (acts / to / poseAt / exprAt / enter / on).

TITLE = "Il voulait libérer l'humanité… il est devenu son cauchemar 🧱"
HASHTAGS = ["#attaquedestitans", "#eren", "#manga", "#histoire"]

THUMB_PROMPT = """Vertical 9:16 TikTok cover, 1080x1920. Flat 2D chibi cartoon style, thick dark-brown outlines, bold saturated colors, clean vector shading.
Tight close-up of the face of an original chibi interpretation of Eren (Attack on Titan): messy dark-brown hair swept to the sides so the forehead is clearly visible, intense green eyes, furious determined look,
short brown military jacket over a white shirt with leather harness straps across the chest, green cape on the shoulders. The face fills most of the frame.
Only text: his name "EREN" in the middle of his forehead, engraved into the skin like a carved mark, bold white uppercase letters with a subtle engraved/embossed look and a thin dark outline, clearly readable, centered between the eyebrows and the hairline.
No big title, no text above or behind his head. Simple soft blurred background of a giant stone wall at sunset. No watermark, no other text."""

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
HUMANS = dict(type="crowd", chars=["villager_m", "villager_f", "kid_a", "villager_o", "kid_b"], n=5, y=1600, s=0.6, color=True, expr="worried")

WORD_FIX = {22: "Jäger.", 23: "", 24: "", 56: "mur Maria", 138: "Paradis.", 158: "Marley", 182: "Grand", 183: "Terrassement."}

SHOTS = [
    # --- hook: face first
    dict(w=0, bg="walls", bgo={"tod": "sunset"}, actors=[CU("eren", "determined", acts=[act("nod", 0.6, 0.5)])], label=L("EREN", "lieu", size=56, y=0.1), cam=CAMCU),
    dict(w=2, bg="walls", bgo={"red": True}, props=[dict(type="titan", x=760, y=700, s=0.75, kind="smile", rise=True)],
         actors=[A("eren", 300, "fists", "rage", s=0.85, y=1700, acts=[act("stomp", 0.5, 0.4)])], stamp=ST("DÉTRUIRE", 0.5, y=0.12)),
    dict(w=6, bg="walls", props=[dict(type="wings", x=540, y=520, s=1.1)], actors=[A("eren", 540, "stand", "determined", s=0.9, y=1650, acts=[act("raise", 0.4, 0.4)])],
         label=L("LIBÉRER L'HUMANITÉ", "positif", y=0.1)),
    dict(w=10, bg="red", props=[dict(type="crowd", chars=["scout", "villager_m", "grisha", "villager_f"], n=6, y=1650, s=0.55, eyes="#FF2B2B")],
         actors=[A("eren_dark", 540, "stand", "cold", s=0.85, y=1450, enter="up")], label=L("L'ENNEMI DU MONDE", "danger", y=0.12)),
    dict(w=21, bg="walls", bgo={"tod": "sunset"}, actors=[MS("eren", "smirk", acts=[act("nod", 0.3, 0.5)])], label=L("EREN JÄGER", "lieu", size=50, y=0.1), cam=CAMCU),
    # --- childhood
    dict(w=25, bg="walls", actors=[A("eren_kid", 120, "stand", "happy", s=1.0, to=dict(x=600, at=0.0, dur=1.0))], label=L("SON ENFANCE", "rose")),
    dict(w=31, bg="walls", actors=[A("eren_kid", 540, "stand", "worried", s=0.7, y=1700, look=0.3)], label=L("TROIS IMMENSES MURS", "lieu", y=0.12), cam={"z0": 1.25, "z1": 1.0, "fy": 1500}),
    dict(w=35, bg="sea", bgo={"tod": "sunset"}, actors=[A("eren_kid", 540, "open", "joy", s=1.1, acts=[act("jump", 0.4, 0.45)])], label=L("LE MONDE EXTÉRIEUR", "positif", y=0.12)),
    dict(w=42, bg="walls", actors=[A("mikasa_kid", 230, "stand", "happy", s=1.0, enter="left"), A("eren_kid", 540, "hips", "joy", s=1.0), A("armin_kid", 850, "stand", "happy", s=1.0, enter="right")],
         label=L("MIKASA", "rose", x=-250, y=0.36), label2=L("ARMIN", "info", x=280, y=0.36, at=0.8)),
    # --- wall breach / mother
    dict(w=48, bg="walls", props=[dict(type="titan", x=540, y=420, s=0.9, kind="colossal", rise=True, clipY=380)], label=L("TITAN COLOSSAL", "danger", y=0.62), shake={"at": 0.5, "amp": 16, "dur": 0.8}),
    dict(w=54, bg="walls", bgo={"breach": True}, fx=["dust"], props=[dict(type="titan", x=540, y=420, s=0.9, kind="colossal", clipY=380)], stamp=ST("MUR MARIA", 0.2, y=0.62), shake={"at": 0.0, "amp": 28, "dur": 0.9}),
    dict(w=57, bg="walls", bgo={"breach": True, "red": True}, props=[dict(type="titan", x=760, y=700, s=0.8, kind="smile")],
         actors=[A("carla", 740, "shock", "shock", s=0.42, y=1120, noGround=True, acts=[act("jump", 0.3, 0.5, h=60)]), A("eren_kid", 260, "reach", "shock", s=1.05, exprAt=[0.9, "cry"])], label=L("SA MÈRE", "danger", y=0.1), vig=0.6),
    dict(w=66, bg="red", fx=["embers"], actors=[A("eren_kid", 540, "stand", "cry", s=2.4, y=2115, noGround=True, exprAt=[1.0, "rage"])], label=L("UNE PROMESSE", "danger", y=0.1), cam=CAMCU),
    dict(w=73, bg="red", fx=["embers"], actors=[A("eren_kid", 540, "fists", "rage", s=1.2, acts=[act("stomp", 0.3, 0.5), act("jump", 1.1, 0.4)])], stamp=ST("TOUS LES TUER", 0.4, y=0.12)),
    # --- survey corps / titan power
    dict(w=81, bg="walls", props=[dict(type="wings", x=540, y=500, s=0.9)], actors=[A("eren", 540, "hips", "determined", s=0.9, y=1650, enter="up")], label=L("BATAILLON D'EXPLORATION", "positif", y=0.1)),
    dict(w=88, bg="walls", bgo={"tod": "sunset"}, props=[dict(type="titan", x=540, y=760, s=0.9, kind="eren", rise=True, at=0.6)],
         actors=[A("eren", 540, "fists", "rage", s=0.75, y=1750, acts=[act("jump", 0.3, 0.3)])], flash=True, stamp=ST("TITAN", 1.0, y=0.62, size=110), shake={"at": 0.6, "amp": 24, "dur": 0.7}),
    # --- truth
    dict(w=102, bg="spotlight", actors=[A("eren", 540, "stand", "shock", s=1.0)], label=L("LA VÉRITÉ", "autre", size=52)),
    dict(w=109, bg="dark", props=[dict(type="titan", x=540, y=620, s=0.9, kind="smile", alpha=0.85)], label=L("PAS DES MONSTRES", "danger", y=0.1), cam=CAMIN),
    dict(w=117, bg="spotlight", props=[HUMANS], label=L("DES HUMAINS", "autre", size=52, y=0.15), cam={"z0": 1.1, "z1": 1.0}),
    dict(w=122, bg="world", bgo={"arrows": True}, label=L("UN MONDE QUI LES DÉTESTE", "danger", y=0.1), cam={"z0": 1.15, "z1": 1.0, "fy": 950}),
    dict(w=139, bg="interior", bgo={"window": False}, actors=[A("grisha", 330, "hold", "sad", s=0.85, look=0.5, acts=[act("nod", 0.6, 0.5)]), A("eren", 760, "stand", "shock", s=0.85, look=-0.5)],
         props=[dict(type="seal", x=545, y=1260, s=0.3, col="#7FFFB0", at=0.8, front=True)], label=L("SON PÈRE", "lieu")),
    dict(w=150, bg="gold", fx=["sparkle"], actors=[A("eren_dark", 540, "fists", "determined", s=0.95, acts=[act("stomp", 0.3, 0.4)])], label=L("CHANGER L'HISTOIRE", "lieu", y=0.12)),
    # --- Marley / rumbling
    dict(w=155, bg="night_city", actors=[A("eren_dark", 500, "stand", "cold", s=0.85, back=True, to=dict(x=1200, at=0.2, dur=1.4))], label=L("MARLEY", "lieu", size=52)),
    dict(w=163, bg="night_city", fx=["embers"], props=[dict(type="titan", x=540, y=760, s=1.0, kind="eren", rise=True)], stamp=ST("L'ATTAQUE", 0.6, y=0.12), shake={"at": 0.2, "amp": 22, "dur": 0.9}, flash=True),
    dict(w=171, bg="dark", fx=["sparkle"], props=[dict(type="dotlines")], actors=[A("eren_dark", 540, "stand", "cold", s=1.0, acts=[act("raise", 0.3, 0.5)])], label=L("TITAN FONDATEUR", "autre", y=0.12), flash=True),
    dict(w=179, bg="rumble", props=[dict(type="titan_march", rows=3, speed=0.08)], stamp=ST("LE GRAND TERRASSEMENT", 0.3, y=0.12, size=64), shake={"at": 0.0, "amp": 10, "dur": 1.4}),
    dict(w=184, bg="rumble", fx=["dust"], props=[dict(type="titan_march", rows=3, speed=0.15)], label=L("DES MILLIONS DE TITANS", "danger", y=0.12), shake={"at": 0.0, "amp": 8, "dur": 3.0}),
    # --- friends / end
    dict(w=194, bg="wasteland", actors=[A("armin", 300, "fists", "determined", s=0.8, enter="left"), A("mikasa", 560, "fists", "determined", s=0.8, enter="up"), A("scout", 820, "fists", "determined", s=0.8, enter="right")],
         label=L("CONTRE LUI", "danger", size=52, y=0.12)),
    dict(w=204, bg="walls", bgo={"tod": "sunset"}, actors=[MS("mikasa", "sad", exprAt=[1.2, "cry"])], label=L("TUER LEUR AMI", "danger", y=0.1), cam=CAMCU),
    dict(w=217, bg="red", actors=[A("mikasa", 540, "fists", "cry", s=0.95, acts=[act("stomp", 0.6, 0.4)])], label=L("LA FIN DU VOYAGE", "danger", y=0.12), flash=True),
    dict(w=224, bg="mountain", bgo={"tod": "sunset"}, props=[dict(type="grave", x=700, y=1500, s=1.0)],
         actors=[A("mikasa", 330, "sad", "sad", s=0.8, look=0.6, exprAt=[1.6, "cry"], acts=[act("nod", 0.5, 0.6)], to=dict(x=420, at=2.4, dur=0.8))], label=L("SANS JAMAIS ÊTRE LIBRE", "danger", y=0.12)),
    dict(w=236, bg="sea", bgo={"tod": "sunset"}, actors=[A("eren_kid", 120, "open", "joy", s=1.0, to=dict(x=620, at=0.0, dur=1.3))], label=L("VIVRE LIBRE", "positif", y=0.12)),
    dict(w=244, bg="red", fx=["embers"], actors=[A("eren_dark", 540, "stand", "cold", s=0.95, acts=[act("nod", 0.6, 0.5)])], label=L("SON RÊVE", "lieu", y=0.12)),
    dict(w=249, bg="rumble", props=[dict(type="titan_march", rows=3, speed=0.1)], actors=[CU("eren_dark", "cold")], stamp=ST("LE CAUCHEMAR DU MONDE", 0.4, y=0.1, size=64), cam=CAMCU),
    dict(w=257, bg="spotlight", actors=[A("eren", 540, "think", "think", s=0.95, sym="?", acts=[act("nod", 1.2, 0.5)])], outro=True, vig=0.5),
]
