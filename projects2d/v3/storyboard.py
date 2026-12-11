"""« Pourquoi certains hommes deviennent-ils soudainement distants ? » — voix Lucie (ElevenLabs), même texte que v2.

Chaque plan commence sur le mot cité ; chaque action / apparition est calée sur le mot qui la nomme.
Lui = personnage principal (homme), elle = sa partenaire. Mêmes personnages pendant toute la vidéo.
"""


def build(S):
    him = S.char("lui", "m")
    her = S.char("elle", "f")
    psy = S.figure("psy", "m", height=400, accessory=["glasses"])
    friend = S.figure("amie", "f", height=400)
    S.music["on"] = False  # demande : pas de musique de fond (voix + bruitages seulement)
    S.title("PSYCHOLOGIE", "POURQUOI IL DEVIENT", "DISTANT ?", until=5.3)
    S.emphasize("distants", "partenaire", "pression", "froidement", "rien", "douter", "évident", "soutien",
                "opposée", "seul", "silence", "faiblesses", "poids", "comprendre", "solitude", "aimer",
                "n'excuse", "communiquer", "doute")

    # 1 — hook : il s'éloigne d'elle
    sh = S.shot(None, "stage", cam="medium", spot_x=0, doors=(-640, 560))
    sh.cam(push=0.06, punch=["distants"])
    a = sh.put(her, x=-150, d=1, pose="reach", emo="hopeful", aF=60, eF=20)
    b = sh.put(him, x=140, d=-1, pose="stand", emo="neutral")
    b.turn(1, at="soudainement").move(330, at="soudainement", dur=0.7).emo("blank", at="soudainement")
    a.pose("sad", at="distants", dur=0.4).emo("hurt", at="distants")
    a.emote("?", at="distants", dur=0.9)

    # 2 — …alors qu'ils tiennent réellement à leur partenaire (le cœur est toujours là)
    sh = S.shot("alors", "stage", cam="medium_close", trans="cut", spot_x=0, doors=(-640, 560))
    b = sh.put(him, x=200, d=1, pose="stand", emo="sad")
    a = sh.put(her, x=-170, d=1, pose="sad", emo="hurt")
    sh.cam(push=0.05, dx=40)
    b.turn(-1, at="tiennent").pose("hold_chest", at="tiennent", dur=0.35).emo("worried", at="tiennent")
    sh.fx("heart", on=b, at="réellement", size=70, dy=-120)

    # 3 — un jour, il cherche ta présence (souvenir chaud)
    sh = S.shot("Un jour", "living", mood="warm", cam="wide", trans="black", tint="past", window_x=330)
    sh.cam(push=0.05)
    sh.ui("pill", "AVANT", at=0.05, y=330)
    a = sh.put(her, x=-200, d=1, pose="sit_relaxed", emo="happy")
    b = sh.put(him, x=520, d=-1, pose="stand", emo="happy")
    b.move(190, at="cherche", dur=0.8).pose("sit_lean", at="présence", dur=0.4)
    a.emo("joy", at="présence")

    # 4 — te raconte ses problèmes
    sh = S.shot("te raconte", "living", mood="warm", cam="medium_close", tint="past", window_x=330)
    sh.cam(push=0.05)
    a = sh.put(her, x=-185, d=1, pose="sit_lean", emo="content")
    b = sh.put(him, x=175, d=-1, pose="sit_point", emo="worried")
    b.loop("gesture").talk(until="problèmes")
    a.loop("nod", at="problèmes")
    sh.bubble(b, "Faut que je te raconte…", at="raconte", dy=-10)

    # 5 — et veut passer chaque minute avec toi
    sh = S.shot("et veut passer", "living", mood="warm", cam="medium", tint="past", window_x=330)
    sh.cam(push=0.06)
    a = sh.put(her, x=-120, d=1, pose="sit", emo="love")
    b = sh.put(him, x=110, d=-1, pose="sit_lean", emo="love")
    a.pose("hug", at="minute", dur=0.3)
    b.pose("hug", at="minute", dur=0.3)
    sh.ui("clock", "18:00", "23:59", 1.0, at="chaque", y=330)
    sh.fx("hearts", on=a, at="toi", dy=-80)

    # 6 — mais dès que la pression monte (bureau, orage)
    sh = S.shot("Mais dès que", "office", mood="dark", cam="medium", trans="black", power=0.6)
    sh.cam(push=0.08, shake=[("monte", 1.0, 0.5)])
    b = sh.put(him, x=40, d=-1, pose="sit_type", emo="stressed")
    b.loop("type")
    sh.fx("cloud", on=b, at="pression", rain=0.6, w=460, dy=-280, lightning=[0.48, 1.3])
    sh.fx("papers", x=-40, at="monte", n=8, spread=380, labels=("URGENT", "!", "$$$", ""))
    sh.sfx("thunder", at="monte")

    # 7 — tout change
    sh = S.shot("tout change", "void", mood="red", cam="close", trans="flash", spot=False)
    b = sh.put(him, x=0, d=1, pose="bust", emo="neutral")
    sh.cam(on=b, push=0.1, punch=["change"], zoom=2.6, fy=0, ay=1430, reflect=False)
    b.emo("cold", at="change")
    sh.ui("redpulse", at=0.0)

    # 8 — il répond froidement
    sh = S.shot("Il répond", "living", mood="blue", cam="medium", lamp="floor", power=0.45, window_x=330)
    sh.cam(push=0.05)
    a = sh.put(her, x=-190, d=1, pose="offer", emo="happy")
    b = sh.put(him, x=175, d=-1, pose="sit_phone", emo="cold")
    b.loop("scroll")
    sh.bubble(a, "Ça va, mon cœur ?", at=0.0, until="froidement", dy=-10)
    sh.bubble(b, "Mm.", at="froidement", dy=-10, style="dark")
    a.emo("hurt", at=("froidement", 0.4)).pose("sad", at=("froidement", 0.4), dur=0.4)

    # 9 — s'isole
    sh = S.shot("s'isole", "living", mood="blue", cam="wide", trans="cut", lamp="floor", power=0.4,
                window=False, door_x=420, door_light="blue", door_open=1.0)
    sh.cam(push=0.04, dx=60)
    a = sh.put(her, x=-260, d=1, pose="sad", emo="sad")
    b = sh.put(him, x=40, d=1, pose="stand", emo="blank")
    b.move(420, at="s'isole", dur=0.95)
    a.pose("reach", at="s'isole", dur=0.3, aF=60, eF=10)

    # 10 — et semble complètement ailleurs (gros plan, regard vide)
    sh = S.shot("complètement", "void", mood="blue", cam="face", spot=False, halo_y=-300)
    b = sh.put(him, x=0, d=1, pose="bust", emo="blank")
    sh.cam(on=b, push=0.05, zoom=2.6, fy=0, ay=1430, reflect=False)
    sh.fx("scribble", on=b, at="ailleurs", size=60, dy=-120)

    # 11 — tu lui demandes ce qui ne va pas
    sh = S.shot("Tu lui demandes", "kitchen", mood="neutral", cam="medium", trans="fade", power=0.8, counter=False)
    sh.cam(push=0.05)
    a = sh.put(her, x=-200, d=1, pose="stand", emo="worried")
    b = sh.put(him, x=180, d=-1, pose="hold_cup", emo="tired")
    a.pose("offer", at="demandes", dur=0.3)
    sh.bubble(a, "Qu'est-ce qui ne va pas ?", at="demandes", until="mais", dy=-10)

    # 12 — « Rien, je suis juste fatigué »
    sh = S.shot("mais il répète", "kitchen", mood="neutral", cam="medium_close", trans="cut", power=0.8, counter=False)
    b = sh.put(him, x=120, d=-1, pose="hold_cup", emo="tired")
    a = sh.put(her, x=-220, d=1, pose="stand", emo="worried")
    sh.cam(on=b, push=0.05)
    sh.bubble(b, "Rien, je suis juste fatigué.", at="Rien", dy=-10, style="dark")
    b.pose("shrug", at="Rien", dur=0.3).emo("tired", at="Rien")
    b.emote("zzz", at="fatigué", dur=1.0)

    # 13 — alors tu commences à douter de ses sentiments
    sh = S.shot("Alors, tu commences", "void", mood="blue", cam="face", spot=False, halo_y=-300)
    a = sh.put(her, x=0, d=1, pose="bust", emo="worried")
    sh.cam(on=a, push=0.06, zoom=2.8, fy=0, ay=1430, reflect=False)
    sh.ui("gauge", "CONFIANCE", 0.82, 0.18, at="douter", move_t=(0.2, 1.4), y=230, red_at=True)
    a.emo("anxious", at="douter").emo("sad", at="sentiments")

    # 14 — pourtant, ce comportement peut cacher quelque chose…
    sh = S.shot("Pourtant", "stage", cam="medium", trans="black", spot_x=0, power=0.35, doors=(-640, 560))
    sh.cam(push=0.08)
    b = sh.put(him, x=0, d=1, pose="arms_crossed", emo="cold")
    sh.fx("spotlight", on=b, at="cacher", power=1.0)
    b.emo("sad", at="cacher").pose("bow_head", at="cacher", dur=0.5)

    # 14b — …de beaucoup moins évident
    sh = S.shot("beaucoup", "stage", cam="medium_close", trans="cut", spot_x=0, power=0.35, doors=(-640, 560))
    b = sh.put(him, x=0, d=1, pose="bow_head", emo="sad")
    sh.cam(on=b, push=0.06, punch=["évident"])
    sh.ui("label", "MOINS ÉVIDENT", at="évident", y=470)
    b.emote("?!", at="évident", dur=1.0)

    # 15 — certaines personnes gèrent le stress en recherchant du soutien
    sh = S.shot("Certaines personnes", "terrace", mood="warm", cam="medium", trans="fade", bulbs=6)
    sh.cam(push=0.05)
    sh.ui("pill", "TYPE 1", at=0.05, y=300)
    a = sh.put(her, x=-170, d=1, pose="stand", emo="stressed")
    f = sh.put(friend, x=180, d=-1, pose="stand", emo="calm")
    sh.cam(on=0.0)
    sh.fx("cloud", on=a, at="stress", w=300, dy=-260)
    a.move(-40, at="recherchant", dur=0.6).pose("hug", at="soutien", dur=0.3).emo("calm", at="soutien")
    f.move(70, at="recherchant", dur=0.6).pose("hug", at="soutien", dur=0.3)
    sh.ui("label", "LE SOUTIEN", at="soutien", y=480)

    # 16 — besoin de parler, d'être écoutées, de partager leurs émotions
    sh = S.shot("Elles ont besoin", "terrace", mood="warm", cam="medium_close", trans="cut", bulbs=6, table=True)
    sh.cam(push=0.05)
    a = sh.put(her, x=-250, d=1, pose="sit_point", emo="happy")
    f = sh.put(friend, x=250, d=-1, pose="sit_lean", emo="content")
    sh.cam(on=0.0)
    a.loop("gesture").talk(at="parler", until="émotions")
    f.loop("nod", at="écoutées")
    tw = [sh.t("parler"), sh.t("écoutées"), sh.t("partager")]
    sh.ui("list", "BESOIN DE", ["PARLER", "ÊTRE ÉCOUTÉE", "PARTAGER"], at=0.0, times=tw, ranks=False, y=230, w=600)

    # 17 — d'autres adoptent une stratégie opposée
    sh = S.shot("D'autres", "stage", cam="medium", trans="slide", spot_x=0, doors=(-640, 560))
    sh.cam(push=0.06)
    sh.ui("pill", "TYPE 2", at=0.05, y=300)
    b = sh.put(him, x=0, d=1, pose="stand", emo="stressed")
    b.turn(-1, at="opposée").move(-120, at="opposée", dur=0.6).pose("arms_crossed", at="opposée", dur=0.4)
    sh.ui("label", "STRATÉGIE OPPOSÉE", at="opposée", y=480)

    # 18 — elles se replient sur elles-mêmes (seul, bouclier)
    sh = S.shot("Elles se replient", "bedroom", mood="blue", cam="medium", trans="fade", power=0.4)
    sh.cam(push=0.07)
    b = sh.put(him, x=0, d=1, pose="sit_hands_face", emo="stressed")
    sh.fx("shield", on=b, at="replient", r=300)
    sh.fx("scribble", on=b, at="résoudre", size=80, dy=-170, untangle_at="problèmes")

    # 19 — avant de retrouver une certaine tranquillité
    sh = S.shot("avant de retrouver", "bedroom", mood="blue", cam="medium_close", trans="cut", power=0.55, string=True)
    sh.cam(push=0.05)
    b = sh.put(him, x=0, d=1, pose="sit_hands_face", emo="tired")
    b.pose("sit_relaxed", at="retrouver", dur=0.6).emo("calm", at="tranquillité")
    sh.fx("stars", at="tranquillité")
    sh.fx("dust", at="retrouver", x0=-400, x1=400, y0=-900, y1=0)

    # 20 — ce mécanisme peut être lié à…
    sh = S.shot("Ce mécanisme", "void", mood="neutral", cam="medium", trans="black", spot_x=-140, halo_x=-140)
    sh.cam(push=0.05)
    p = sh.put(psy, x=-260, d=1, pose="point", emo="focused")
    p.hold("paper", at=0.0).pose("point_up", at="lié", dur=0.3)
    b = sh.put(him, x=200, d=-1, pose="stand", emo="thinking")
    sh.ui("label", "CE MÉCANISME", at="mécanisme", y=420)

    # 21 — leur éducation, leurs expériences passées, leur difficulté à exprimer leurs émotions
    sh = S.shot("éducation", "void", mood="neutral", cam="medium", trans="cut", spot_x=0)
    sh.cam(push=0.05, dx=0)
    b = sh.put(him, x=0, d=1, pose="stand", emo="thinking")
    b.emo("sad", at="passées").pose("hold_chest", at="difficulté", dur=0.3).emo("hurt", at="difficulté")
    sh.ui("card", "", "SON ÉDUCATION", at="éducation", y=260, size=46, dot=False)
    sh.ui("card", "", "SES EXPÉRIENCES PASSÉES", at="expériences", y=400, size=46, dot=False)
    sh.ui("card", "", "EXPRIMER SES ÉMOTIONS", at="difficulté", y=540, size=46, dot=False, value_color="red")

    # 22 — et parfois, derrière ce silence, une pensée revient
    sh = S.shot("Et parfois", "void", mood="dark", cam="face", trans="black", spot=False, halo_y=-300)
    b = sh.put(him, x=0, d=1, pose="bust", emo="sad")
    sh.cam(on=b, push=0.06, zoom=2.6, fy=0, ay=1430, reflect=False)

    # 22b — une pensée revient constamment
    sh = S.shot("une pensée", "void", mood="dark", cam="medium", trans="cut", spot_x=0, power=0.6)
    sh.cam(push=0.07)
    b = sh.put(him, x=0, d=1, pose="think", emo="thinking")
    sh.fx("scribble", on=b, at="revient", size=70, dy=-150)
    b.emo("stressed", at="constamment")

    # 23 — « je dois régler mes problèmes avant de pouvoir être pleinement présent »
    sh = S.shot("Je dois", "office", mood="dark", cam="medium_close", trans="fade", power=0.5)
    sh.cam(push=0.05)
    b = sh.put(him, x=40, d=-1, pose="sit_type", emo="focused")
    b.loop("type")
    sh.bubble(b, "Je dois d'abord régler mes problèmes.", at="Je", dy=-10, style="thought", talk=False)
    sh.fx("papers", x=-40, at="problèmes", n=7, spread=340, labels=("!", "$$$", "", ""))

    # 24 — il peut même craindre de montrer ses faiblesses, de décevoir sa partenaire
    sh = S.shot("Il peut même craindre", "stage", cam="medium", trans="fade", spot_x=0, doors=(-640, 560))
    sh.cam(push=0.06)
    b = sh.put(him, x=150, d=-1, pose="stand", emo="anxious")
    a = sh.put(her, x=-200, d=1, pose="stand", emo="neutral", alpha=0.0)
    b.emote("sweat", at="craindre", dur=1.4)
    tw = [sh.t("faiblesses"), sh.t("décevoir")]
    sh.ui("list", "IL A PEUR DE", ["MONTRER SES FAIBLESSES", "LA DÉCEVOIR"], at="faiblesses", times=[0.0, tw[1] - tw[0]],
          ranks=False, y=250, w=760, highlight=1)
    a.fade(1.0, at="décevoir", dur=0.3).pose("sad", at="décevoir", dur=0.3).emo("hurt", at="décevoir")
    b.pose("head_hands", at="décevoir", dur=0.35)

    # 25 — ou de devenir un poids supplémentaire dans sa vie
    sh = S.shot("ou de devenir", "void", mood="neutral", cam="medium", trans="cut", spot_x=0)
    sh.cam(push=0.05)
    sh.ui("balance", "UN POIDS", "SA VIE", 0.0, 16.0, at="poids", y=330, move=(0.1, 0.9))
    b = sh.put(him, x=0, d=1, pose="dejected", emo="sad")

    # 26 — mais voici ce qu'il faut comprendre
    sh = S.shot("Mais voici", "void", mood="neutral", cam="medium", trans="flash", spot_x=40, halo_x=40)
    sh.cam(push=0.08)
    p = sh.put(psy, x=0, d=1, pose="point_up", emo="focused")
    p.emote("!", at="comprendre", dur=1.0)
    sh.ui("pill", "À RETENIR", at="comprendre", y=420)

    # 27 — avoir besoin de solitude…
    sh = S.shot("Avoir besoin", "street", mood="blue", cam="wide", trans="fade")
    sh.cam(push=0.05)
    b = sh.put(him, x=-420, d=1, pose="stand", emo="calm")
    b.move(0, at=0.0, dur=1.6)
    sh.ui("label", "SOLITUDE", at="solitude", y=480)

    # 28 — …ne signifie pas forcément ne plus aimer quelqu'un (le cœur bat toujours)
    sh = S.shot("ne signifie", "stage", mood="warm", cam="medium", trans="cut", spot_x=0, doors=(-640, 560))
    sh.cam(push=0.06)
    b = sh.put(him, x=170, d=-1, pose="stand", emo="calm")
    a = sh.put(her, x=-170, d=1, pose="stand", emo="worried")
    sh.fx("heart", on=b, at="aimer", size=80, dy=-120)
    b.pose("hold_chest", at="aimer", dur=0.3).emo("love", at="aimer")
    a.emo("hopeful", at="quelqu'un")

    # 29 — cependant, le stress n'excuse pas tout
    sh = S.shot("Cependant", "stage", mood="red", cam="medium", trans="black", spot_x=0, doors=(-640, 560))
    sh.cam(push=0.07, punch=["n'excuse"])
    a = sh.put(her, x=-150, d=1, pose="hands_hips", emo="annoyed")
    b = sh.put(him, x=170, d=-1, pose="sit_slump", emo="tired")
    sh.ui("card", "LE STRESS", "N'EXCUSE PAS TOUT", at="stress", y=300, size=54, dot=False, value_color="red")
    a.pose("stop_hand", at="n'excuse", dur=0.25).emo("angry", at="n'excuse")

    # 30 — aimer quelqu'un, c'est aussi apprendre à communiquer, même dans une période difficile
    sh = S.shot("Aimer quelqu'un", "living", mood="warm", cam="medium", trans="fade", lamp="floor", power=0.9, window_x=330)
    sh.cam(push=0.05)
    a = sh.put(her, x=-185, d=1, pose="sit_lean", emo="content")
    b = sh.put(him, x=175, d=-1, pose="sit_point", emo="calm")
    b.loop("gesture", at="communiquer").talk(at="communiquer", until="période")
    sh.fx("thread", a=a, b=b, at="communiquer", tension=0.0)

    # 30b — même lorsqu'on traverse une période difficile
    sh = S.shot("même lorsqu'on", "living", mood="blue", cam="medium_close", trans="cut", lamp="floor", power=0.6, window_x=330)
    sh.cam(push=0.06)
    a = sh.put(her, x=-150, d=1, pose="sit", emo="worried")
    b = sh.put(him, x=150, d=-1, pose="sit_slump", emo="tired")
    sh.fx("cloud", x=0, y=-720, at="traverse", w=380, rain=0.5)
    a.pose("hold_hand", at="période", dur=0.35).emo("calm", at="difficile")
    b.pose("hold_hand", at="période", dur=0.35).emo("hopeful", at="difficile")

    # 31 — parce que la personne qui t'aime ne doit pas forcément tout te raconter immédiatement…
    sh = S.shot("Parce que", "living", mood="warm", cam="medium_close", trans="cut", lamp="floor", power=0.9, window_x=330)
    sh.cam(push=0.05)
    a = sh.put(her, x=-185, d=1, pose="sit", emo="calm")
    b = sh.put(him, x=175, d=-1, pose="sit_lean", emo="shy")
    sh.bubble(b, "Laisse-moi un peu de temps.", at="raconter", until="mais", dy=-10)
    a.loop("nod", at="immédiatement")

    # 32 — …mais elle ne devrait pas te laisser constamment dans le doute
    sh = S.shot("mais elle", "living", mood="blue", cam="medium", trans="fade", lamp="floor", power=0.5, window_x=330)
    sh.cam(push=0.07)
    a = sh.put(her, x=-185, d=1, pose="sit", emo="worried")
    b = sh.put(him, x=175, d=-1, pose="sit_lean", emo="calm")
    a.emote("?", at="laisser", dur=0.8)
    a.emote("?!", at="doute", dur=1.2)
    a.emo("anxious", at="doute")
    sh.ui("label", "LE DOUTE", at="doute", y=480)
