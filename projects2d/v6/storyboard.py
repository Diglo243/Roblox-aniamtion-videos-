"""« Pourquoi un homme qui t'aime devient-il froid quand il est stressé ? » — voix Lucie (ElevenLabs).

Lui = l'homme stressé ; elle = « tu » (la spectatrice). Mêmes personnages toute la vidéo.
Chaque plan commence sur le mot cité ; chaque action / apparition est calée sur le mot qui la nomme.
"""


def build(S):
    him = S.char("lui", "m")
    her = S.char("elle", "f")
    psy = S.figure("psy", "m", height=400, accessory=["glasses"])
    friend = S.figure("amie", "f", height=400)
    S.music["on"] = False  # pas de musique de fond (voix + bruitages), comme les vidéos précédentes
    S.title("PSYCHOLOGIE", "POURQUOI IL DEVIENT", "FROID ?", until=4.15)
    S.emphasize("froid", "silencieux", "stress", "affectueux", "absent", "n'existais", "sentiments", "explication",
                "submergée", "différemment", "pression", "compartimenter", "tête", "fort", "boucle", "seul",
                "contrôle", "confiance", "protéger", "attention", "justifier")

    # 1 — hook : elle tend la main, il se ferme
    sh = S.shot(None, "stage", cam="medium", spot_x=0, doors=(-640, 560))
    sh.cam(push=0.06)
    a = sh.put(her, x=-170, d=1, pose="reach", emo="hopeful", aF=60, eF=15)
    b = sh.put(him, x=160, d=-1, pose="stand", emo="neutral")

    sh = S.shot("devient-il", "stage", cam="medium_close", trans="cut", spot_x=0, doors=(-640, 560))
    sh.cam(push=0.06, punch=["froid"])
    a = sh.put(her, x=-170, d=1, pose="reach", emo="hopeful", aF=60, eF=15)
    b = sh.put(him, x=160, d=-1, pose="stand", emo="neutral")
    b.pose("arms_crossed", at="froid", dur=0.3).emo("cold", at="froid").turn(1, at="silencieux")
    a.pose("sad", at="silencieux", dur=0.4).emo("hurt", at="silencieux")

    # 2 — dès qu'il traverse une période de stress
    sh = S.shot("dès qu'il", "office", mood="dark", cam="medium_close", trans="cut", power=0.6)
    b = sh.put(him, x=40, d=-1, pose="sit_type", emo="stressed")
    sh.cam(on=b, push=0.07, shake=[("stress", 1.0, 0.5)])
    b.loop("type")
    sh.fx("cloud", on=b, at="période", rain=0.6, w=420, dy=-260, lightning=[0.6])
    sh.sfx("thunder", at="stress")

    # 3 — un jour, il est attentionné, affectueux (souvenir chaud)
    sh = S.shot("Un jour", "living", mood="warm", cam="medium", trans="black", tint="past", window_x=330)
    sh.cam(push=0.05)
    sh.ui("pill", "UN JOUR", at=0.05, y=330)
    a = sh.put(her, x=-170, d=1, pose="stand", emo="happy")
    b = sh.put(him, x=200, d=-1, pose="offer", emo="love")
    b.hold("bouquet", at=0.0)
    a.pose("cheer", at="attentionné", dur=0.3).emo("joy", at="attentionné")
    b.move(80, at="affectueux", dur=0.5).hold("", at="affectueux").pose("hug", at="affectueux", dur=0.3)
    a.move(-60, at="affectueux", dur=0.5).pose("hug", at="affectueux", dur=0.3).emo("love", at="affectueux")
    sh.fx("hearts", on=a, at="affectueux", dy=-60)

    # 4 — et parle même de votre avenir
    sh = S.shot("et parle", "terrace", mood="warm", cam="medium", trans="cut", tint="past", bulbs=6)
    sh.cam(push=0.05)
    a = sh.put(her, x=-170, d=1, pose="stand", emo="love")
    b = sh.put(him, x=170, d=-1, pose="point_up", emo="joy")
    sh.bubble(b, "Un jour, on aura notre maison.", at="parle", dy=-10)
    a.pose("hold_chest", at="avenir", dur=0.3)

    # 5 — le lendemain, il répond à peine à tes messages (téléphone)
    sh = S.shot("Le lendemain", "living", mood="blue", cam="medium", trans="black", lamp="floor", power=0.45, window_x=330)
    sh.cam(push=0.04, on=60.0)
    sh.ui("pill", "LE LENDEMAIN", at=0.05, y=200)
    a = sh.put(her, x=-260, d=1, pose="sit_phone", emo="hopeful")
    sh.ui("phone", "Lui", [(0.1, "me", "Ça va mon cœur ?", "white"), (0.8, "me", "Tu rentres à quelle heure ?", "white"),
                            (1.5, "them", "ok", "dark")], at="répond", y=300, w=500, h=820, status="vu", x=740)
    a.emo("sad", at="messages")

    # 6 — et semble complètement absent, comme si tu n'existais plus
    sh = S.shot("et semble", "living", mood="blue", cam="medium", trans="cut", lamp="floor", power=0.4, window_x=330)
    sh.cam(push=0.06)
    b = sh.put(him, x=175, d=-1, pose="sit", emo="blank")
    a = sh.put(her, x=-120, d=1, pose="wave", emo="worried")
    a.loop("wave", until="absent")
    sh.fx("dust", at="absent", x0=-300, x1=400, y0=-800, y1=0)

    sh = S.shot("comme si", "living", mood="blue", cam="medium_close", trans="cut", lamp="floor", power=0.4, window_x=330)
    sh.cam(push=0.06)
    b = sh.put(him, x=175, d=-1, pose="sit", emo="blank")
    a = sh.put(her, x=-120, d=1, pose="sad", emo="hurt")
    a.fade(0.3, at="n'existais", dur=0.6)

    # 7 — beaucoup de femmes pensent qu'il perd ses sentiments
    sh = S.shot("Beaucoup", "void", mood="blue", cam="face", trans="fade", spot=False, halo_y=-300)
    a = sh.put(her, x=0, d=1, pose="bust", emo="worried")
    sh.cam(on=a, push=0.06, zoom=2.8, fy=0, ay=1430, reflect=False)
    sh.ui("gauge", "SES SENTIMENTS ?", 0.85, 0.15, at="perd", move_t=(0.1, 0.9), y=230, red_at=True)
    a.emo("anxious", at="immédiatement").emo("sad", at="sentiments")

    # 8 — pourtant, la psychologie propose une autre explication
    sh = S.shot("Pourtant", "void", mood="neutral", cam="medium", trans="cut", spot_x=0, halo_x=0)
    sh.cam(push=0.06)
    p = sh.put(psy, x=0, d=1, pose="point_up", emo="focused")
    p.hold("paper", at=0.0)
    sh.ui("label", "UNE AUTRE EXPLICATION", at="explication", y=470)

    # 9 — lorsqu'une femme est submergée par ses émotions
    sh = S.shot("Lorsqu'une femme", "void", mood="dark", cam="medium", trans="black", spot_x=0, power=0.7)
    sh.cam(push=0.07)
    a = sh.put(her, x=0, d=1, pose="sad", emo="stressed")
    sh.fx("cloud", on=a, at="submergée", rain=0.9, w=420, dy=-280)
    a.pose("head_hands", at="émotions", dur=0.4).emo("cry", at="émotions")

    # 10 — elle cherche à parler, se confier, se sentir soutenue (liste)
    sh = S.shot("elle cherche", "terrace", mood="warm", cam="medium", trans="cut", bulbs=6)
    sh.cam(push=0.05, on=0.0)
    a = sh.put(her, x=-170, d=1, pose="point", emo="sad")
    f = sh.put(friend, x=180, d=-1, pose="stand", emo="calm")
    a.loop("gesture", at="parler").talk(at="parler", until="soutenue")
    f.loop("nod", at="confier")
    tw = [sh.t("parler"), sh.t("confier"), sh.t("soutenue")]
    sh.ui("list", "ELLE A BESOIN DE", ["PARLER", "SE CONFIER", "SE SENTIR SOUTENUE"], at=0.0, times=tw,
          ranks=False, y=220, w=700)
    a.pose("hug", at="soutenue", dur=0.3).emo("calm", at="soutenue").move(-40, at="soutenue", dur=0.3)
    f.pose("hug", at="soutenue", dur=0.3).move(70, at="soutenue", dur=0.3)

    # 11 — mais certains hommes réagissent différemment
    sh = S.shot("Mais certains", "stage", cam="medium", trans="fade", spot_x=0, doors=(-640, 560))
    sh.cam(push=0.06)
    b = sh.put(him, x=0, d=1, pose="stand", emo="stressed")
    b.turn(-1, at="différemment").pose("arms_crossed", at="différemment", dur=0.3)
    sh.ui("pill", "LUI", at="hommes", y=330)
    b.emote("!", at="différemment", dur=0.9)

    # 12 — face à une forte pression
    sh = S.shot("Face", "office", mood="dark", cam="medium", trans="cut", power=0.6)
    sh.cam(push=0.08, shake=[("pression", 1.0, 0.4)])
    b = sh.put(him, x=40, d=-1, pose="sit_type", emo="stressed")
    b.loop("type")
    sh.fx("papers", x=-40, at="pression", n=9, spread=380, labels=("URGENT", "!", "$$$", ""))

    # 13 — ils compartimentent leurs émotions
    sh = S.shot("ils ont tendance", "void", mood="blue", cam="face", trans="cut", spot=False, halo_y=-300)
    b = sh.put(him, x=0, d=1, pose="bust", emo="focused")
    sh.cam(on=b, push=0.06, zoom=2.6, fy=0, ay=1430, reflect=False)
    sh.ui("card", "SES ÉMOTIONS", "COMPARTIMENTÉES", at="compartimenter", y=250, size=54, dot=False, value_color="red")
    b.emo("cold", at="émotions")

    # 14 — et se concentrer uniquement sur le problème à résoudre
    sh = S.shot("et à se concentrer", "office", mood="dark", cam="medium_close", trans="cut", power=0.7)
    b = sh.put(him, x=40, d=-1, pose="sit_type", emo="focused")
    sh.cam(on=b, push=0.06)
    b.loop("type")
    sh.ui("label", "UN SEUL PROBLÈME", at="problème", y=420)
    sh.fx("scribble", on=b, at="uniquement", size=70, dy=-150, untangle_at="résoudre")

    # 15 — si tu reconnais ton partenaire dans cette description
    sh = S.shot("Si tu reconnais", "living", mood="neutral", cam="medium", trans="fade", lamp="floor", power=0.7, window_x=330)
    sh.cam(push=0.05)
    a = sh.put(her, x=-185, d=1, pose="chin", emo="thinking")
    b = sh.put(him, x=175, d=-1, pose="sit_phone", emo="stressed")
    b.loop("scroll")
    a.emote("!", at="description", dur=0.8)
    a.emo("surprised", at="description")

    # 16 — écoute bien ce qui peut se passer dans sa tête
    sh = S.shot("écoute bien", "void", mood="dark", cam="face", trans="cut", spot=False, halo_y=-300)
    b = sh.put(him, x=0, d=1, pose="bust", emo="stressed")
    sh.cam(on=b, push=0.08, zoom=2.6, fy=0, ay=1430, reflect=False)
    sh.ui("pill", "DANS SA TÊTE", at="tête", y=300)
    sh.fx("rings", on=b, at="passer", dy=-60)

    # 17 — il ne prend pas ses distances parce qu'il ne t'aime plus
    sh = S.shot("Il ne prend", "stage", cam="medium", trans="fade", spot_x=0, doors=(-640, 560))
    sh.cam(push=0.06)
    a = sh.put(her, x=-170, d=1, pose="stand", emo="worried")
    b = sh.put(him, x=150, d=1, pose="stand", emo="stressed")
    b.move(300, at="distances", dur=0.7)
    sh.ui("card", "PAS PARCE QU'IL", "NE T'AIME PLUS", at="parce", y=290, size=58, dot=False, strike_at=0.7)
    sh.fx("heart", on=b, at="t'aime", size=70, dy=-120)

    # 18 — il a appris qu'un homme doit toujours rester fort
    sh = S.shot("Il peut simplement", "stage", cam="medium", trans="cut", spot_x=0, doors=(-640, 560))
    sh.cam(push=0.06)
    b = sh.put(him, x=60, d=1, pose="stand", emo="focused")
    a = sh.put(her, x=-220, d=1, pose="stand", emo="content", alpha=0.0)
    b.pose("fists", at="fort", dur=0.3).emo("focused", at="fort")
    sh.fx("shield", on=b, at="fort", r=290)
    sh.ui("label", "RESTER FORT", at="fort", y=470)

    sh = S.shot("devant", "stage", mood="warm", cam="medium_close", trans="cut", spot_x=0, doors=(-640, 560))
    sh.cam(push=0.06)
    b = sh.put(him, x=110, d=-1, pose="fists", emo="focused")
    a = sh.put(her, x=-160, d=1, pose="stand", emo="content", alpha=0.0)
    a.fade(1.0, at="femme", dur=0.4)
    b.pose("hands_hips", at="aime", dur=0.3)
    sh.fx("heart", between=(a, b), at="aime", size=50)

    # 19 — alors, dans son esprit, les mêmes pensées tournent en boucle
    sh = S.shot("Alors, dans", "void", mood="dark", cam="medium", trans="black", spot_x=0, power=0.6)
    sh.cam(push=0.07)
    b = sh.put(him, x=0, d=1, pose="think", emo="stressed")

    sh = S.shot("les mêmes", "void", mood="dark", cam="medium_close", trans="cut", spot_x=0, power=0.6)
    b = sh.put(him, x=0, d=1, pose="think", emo="stressed")
    sh.cam(on=b, push=0.07)
    sh.fx("scribble", on=b, at="pensées", size=80, dy=-160)
    sh.fx("rings", on=b, at="boucle", dy=-160)
    b.pose("head_hands", at="boucle", dur=0.4)

    # 20 — « je dois d'abord régler ce problème »
    sh = S.shot("Je dois", "office", mood="dark", cam="medium_close", trans="cut", power=0.6)
    b = sh.put(him, x=40, d=-1, pose="sit_type", emo="focused")
    sh.cam(on=b, push=0.05)
    b.loop("type")
    sh.bubble(b, "Je dois d'abord régler ce problème.", at="Je", dy=-10, style="thought", talk=False)

    # 21 — « je ne veux pas lui imposer mes difficultés »
    sh = S.shot("Je ne veux", "living", mood="neutral", cam="medium", trans="cut", lamp="floor", power=0.7, window_x=330)
    sh.cam(push=0.05)
    a = sh.put(her, x=-185, d=1, pose="sit_relaxed", emo="content")
    b = sh.put(him, x=230, d=-1, pose="stand", emo="worried")
    sh.bubble(b, "Je ne veux pas lui imposer mes difficultés.", at="Je", dy=-10, style="thought", talk=False)
    b.pose("hold_chest", at="difficultés", dur=0.3)

    # 22 — « si je montre mes faiblesses, elle risque de me voir différemment »
    sh = S.shot("Si je montre", "void", mood="blue", cam="face", trans="cut", spot=False, halo_y=-300)
    b = sh.put(him, x=0, d=1, pose="bust", emo="anxious")
    sh.cam(on=b, push=0.06, zoom=2.6, fy=0, ay=1430, reflect=False)
    sh.bubble(b, "Si je montre mes faiblesses…", at="Si", dy=-10, style="thought", talk=False)
    b.emote("sweat", at="faiblesses", dur=1.4)
    b.emo("sad", at="différemment")

    # 23 — il préfère affronter ses problèmes seul, s'isoler quelque temps
    sh = S.shot("Il préfère", "street", mood="blue", cam="wide", trans="fade")
    sh.cam(push=0.05)
    b = sh.put(him, x=-420, d=1, pose="stand", emo="tired")
    b.move(80, at=0.0, dur=2.0)
    sh.ui("label", "SEUL", at="seul", y=480)

    sh = S.shot("s'isoler", "void", mood="blue", cam="medium", trans="cut", spot_x=0, power=0.5)
    sh.cam(push=0.06)
    b = sh.put(him, x=0, d=1, pose="dejected", emo="tired")
    sh.fx("shield", on=b, at="s'isoler", r=290)
    sh.ui("calendar", "QUELQUE TEMPS", ["J1", "J2", "J3"], at="quelque", y=220, step=0.3)

    # 24 — et revenir lorsqu'il pense avoir retrouvé le contrôle
    sh = S.shot("et revenir", "living", mood="warm", cam="medium", trans="cut", lamp="floor", power=0.85, window_x=330)
    sh.cam(push=0.05)
    a = sh.put(her, x=-185, d=1, pose="sit_relaxed", emo="worried")
    b = sh.put(him, x=520, d=-1, pose="stand", emo="calm")
    b.move(200, at="revenir", dur=0.6)

    sh = S.shot("lorsqu'il", "living", mood="warm", cam="medium_close", trans="cut", lamp="floor", power=0.85, window_x=330)
    sh.cam(push=0.05)
    a = sh.put(her, x=-185, d=1, pose="sit_relaxed", emo="surprised")
    b = sh.put(him, x=200, d=-1, pose="stand", emo="calm")
    b.pose("wave", at="pense", dur=0.3).emo("happy", at="contrôle")
    sh.ui("gauge", "CONTRÔLE", 0.2, 0.9, at="retrouvé", move_t=(0.1, 1.0), y=200)
    a.emo("content", at="situation")

    # 25 — ce n'est pas qu'il ne te fait pas confiance
    sh = S.shot("Ce n'est pas", "stage", cam="medium", trans="fade", spot_x=0, doors=(-640, 560))
    sh.cam(push=0.06)
    a = sh.put(her, x=-170, d=1, pose="arms_crossed", emo="hurt")
    b = sh.put(him, x=170, d=-1, pose="stand", emo="worried")
    sh.ui("card", "CE N'EST PAS", "UN MANQUE DE CONFIANCE", at="nécessairement", y=290, size=54, dot=False, strike_at=1.1)
    b.pose("offer", at="confiance", dur=0.3)

    # 26 — parfois, il essaie de te protéger de ce qu'il traverse
    sh = S.shot("Parfois", "stage", mood="warm", cam="medium", trans="cut", spot_x=0, doors=(-640, 560))
    sh.cam(push=0.06)
    a = sh.put(her, x=-150, d=1, pose="stand", emo="calm")
    b = sh.put(him, x=150, d=-1, pose="stand", emo="stressed")
    sh.fx("shield", on=a, at="protéger", r=280)
    sh.ui("label", "TE PROTÉGER", at="protéger", y=470)

    sh = S.shot("de ce qu'il", "stage", mood="warm", cam="medium_close", trans="cut", spot_x=0, doors=(-640, 560))
    b = sh.put(him, x=120, d=-1, pose="stand", emo="stressed")
    a = sh.put(her, x=-150, d=1, pose="stand", emo="calm")
    sh.cam(on=b, push=0.06)
    sh.fx("cloud", on=b, at="traverse", w=360, rain=0.7, dy=-260, lightning=[0.4])

    # 27 — mais attention
    sh = S.shot("Mais attention", "void", mood="red", cam="medium", trans="flash", spot_x=0, halo_x=0)
    sh.cam(push=0.08, punch=["attention"])
    p = sh.put(psy, x=0, d=1, pose="point_up", emo="focused")
    p.emote("!", at="attention", dur=0.6)
    sh.ui("label", "ATTENTION", at="attention", y=480)

    # 28 — le stress peut expliquer le silence, pas justifier une absence de communication permanente
    sh = S.shot("le stress peut", "living", mood="warm", cam="medium", trans="cut", lamp="floor", power=0.85, window_x=330)
    sh.cam(push=0.05)
    a = sh.put(her, x=-185, d=1, pose="hands_hips", emo="annoyed")
    b = sh.put(him, x=175, d=-1, pose="sit_slump", emo="tired")
    sh.ui("card", "LE STRESS PEUT EXPLIQUER", "LE SILENCE", at="expliquer", y=230, size=50, dot=False)
    b.emote("zzz", at="silence", dur=0.9)

    sh = S.shot("pas justifier", "living", mood="warm", cam="medium", trans="cut", lamp="floor", power=0.85, window_x=330)
    sh.cam(push=0.06)
    a = sh.put(her, x=-185, d=1, pose="hands_hips", emo="annoyed")
    b = sh.put(him, x=175, d=-1, pose="sit_slump", emo="tired")
    sh.ui("card", "PAS JUSTIFIER", "UNE ABSENCE PERMANENTE", at="justifier", y=290, size=50, dot=False, value_color="red")
    a.pose("stop_hand", at="justifier", dur=0.25)
    b.pose("sit_point", at="communication", dur=0.3).emo("calm", at="communication")
    a.pose("sit", at="permanente", dur=0.4).emo("calm", at="permanente")
