"""« Pourquoi elle devient silencieuse quand elle se sent ignorée ? » — test de la série.

Chaque plan commence sur le mot cité ; chaque action / apparition est calée sur le mot qui la nomme.
"""


def build(S):
    her = S.char("elle", "f")
    him = S.char("lui", "m")
    psy = S.figure("psy", "m", height=400, accessory=["glasses"])
    S.title("PSYCHOLOGIE", "POURQUOI ELLE DEVIENT", "SILENCIEUSE ?")
    S.emphasize("silencieuse", "ignorée", "téléphone", "arrête", "protection", "stress", "silence", "reconstruire", "vraiment")

    # 1 — hook : elle cherche son attention, il est sur son téléphone
    sh = S.shot(None, "stage", cam="medium", spot_x=-40, doors=(-640, 560))
    sh.cam(push=0.06)
    a = sh.put(her, x=-185, d=1, pose="stand", emo="hopeful")
    b = sh.put(him, x=165, d=-1, pose="phone", emo="bored")
    b.loop("scroll")
    a.pose("reach", at="silencieuse", dur=0.35).emo("worried", at="silencieuse")
    a.pose("sad", at="ignorée", dur=0.4).emo("hurt", at="ignorée")
    a.emote("?", at="ignorée", dur=0.9)

    # 2 — souvenir : au début elle raconte tout
    sh = S.shot("Au début", "living", mood="warm", cam="medium", trans="black", tint="past", window_x=330)
    sh.cam(push=0.05)
    sh.ui("pill", "AU DÉBUT", at=0.05, y=330)
    a = sh.put(her, x=-185, d=1, pose="sit_point", emo="joy")
    b = sh.put(him, x=175, d=-1, pose="sit_lean", emo="happy")
    a.loop("gesture", at=0.1).talk(at=0.1, until="tout")
    b.loop("nod", at="raconte")
    b.emote("hearts", at="raconte", dur=1.4)

    # 3 — sa journée / ses rêves / ses petites victoires (accumulation)
    sh = S.shot("Sa journée", "living", mood="warm", cam="medium_close", tint="past", window_x=330)
    sh.cam(push=0.04, dx=-40)
    a = sh.put(her, x=-185, d=1, pose="sit_point", emo="laugh")
    b = sh.put(him, x=175, d=-1, pose="sit_lean", emo="happy")
    a.loop("gesture").talk(until="victoires")
    a.emo("joy", at="rêves").pose("sit", at="victoires", dur=0.3, aF=150, eF=30, aB=-60, eB=-40)
    b.loop("laugh", at="victoires")
    b.emo("laugh", at="victoires")
    sh.ui("card", "", "SA JOURNÉE", at="journée", y=300, size=46, mono=True, dot=False)
    sh.ui("card", "", "SES RÊVES", at="rêves", y=440, size=46, dot=False)
    sh.ui("card", "", "SES PETITES VICTOIRES", at="victoires", y=580, size=46, dot=False, value_color="red")

    # 4 — un soir : retour au présent, froid
    sh = S.shot("Puis un soir", "living", mood="blue", cam="wide", trans="black", lamp="floor", power=0.55, window_x=330)
    sh.cam(push=0.05)
    sh.ui("pill", "UN SOIR", at=0.1, y=330)
    b = sh.put(him, x=170, d=-1, pose="sit_phone", emo="bored")
    b.loop("scroll")
    a = sh.put(her, x=-520, d=1, pose="stand", emo="happy")
    a.move(-200, at=0.05, dur=0.95)

    # 5 — elle te parle…
    sh = S.shot("elle te parle", "living", mood="neutral", cam="medium", lamp="floor", power=0.75, window_x=330)
    sh.cam(push=0.06)
    a = sh.put(her, x=-190, d=1, pose="stand", emo="joy")
    b = sh.put(him, x=170, d=-1, pose="sit_phone", emo="bored")
    b.loop("scroll")
    a.loop("gesture").pose("offer", at=0.0, dur=0.3)
    sh.bubble(a, "Tu sais ce qui m'est arrivé ?", at=0.05, dy=-10)

    # 6 — et toi, tu regardes ton téléphone (gros plan, lueur bleue)
    sh = S.shot("et toi", "living", mood="blue", cam="close", lamp="floor", power=0.3, window_x=330)
    b = sh.put(him, x=170, d=-1, pose="sit_phone", emo="bored")
    sh.cam(on=b, push=0.07, punch=["téléphone"])
    b.loop("scroll").emo("blank", at="regardes")
    sh.ui("notification", "Instagram", "12 nouvelles vidéos", at="téléphone", y=330)

    # 7 — elle essaie encore
    sh = S.shot("Elle essaie encore", "living", mood="neutral", cam="medium", lamp="floor", power=0.7, window_x=330)
    sh.cam(push=0.05, dx=-30)
    a = sh.put(her, x=-140, d=1, pose="stand", emo="worried")
    b = sh.put(him, x=170, d=-1, pose="sit_phone", emo="bored")
    b.loop("scroll")
    a.pose("reach", at="essaie", dur=0.3, aF=70, eF=20)
    a.emote("?", at="encore", dur=0.8)

    # 8 — une fois, deux fois, trois fois (compteur)
    sh = S.shot("Une fois", "living", mood="neutral", cam="medium", trans="cut", lamp="floor", power=0.7, window_x=330)
    sh.cam(push=0.08, dx=-30)
    tw = [sh.t("Une"), sh.t("Deux"), sh.t("Trois")]
    sh.ui("counter", "TENTATIVES", [1, 2, 3], at=0.0, times=tw, y=240)
    a = sh.put(her, x=-140, d=1, pose="reach", emo="pleading", aF=70, eF=20)
    b = sh.put(him, x=170, d=-1, pose="sit_phone", emo="bored")
    b.loop("scroll")
    sh.bubble(a, "hé…", at="Une", until="Deux", dy=-10)
    a.pose("point", at="Deux", dur=0.2).emo("worried", at="Deux")
    sh.bubble(a, "tu m'écoutes ?", at="Deux", until="Trois", dy=-10)
    a.pose("hands_hips", at="Trois", dur=0.25).emo("hurt", at="Trois")
    sh.bubble(a, "allô ?", at="Trois", dy=-10, style="red")
    sh.sfx("tick", at="Deux")
    sh.sfx("tick", at="Trois")

    # 9 — et un jour, elle arrête
    sh = S.shot("Et un jour", "living", mood="blue", cam="wide", lamp="floor", power=0.35, window_x=330)
    sh.cam(push=0.04)
    a = sh.put(her, x=-160, d=1, pose="stand", emo="sad")
    b = sh.put(him, x=170, d=-1, pose="sit_phone", emo="bored")
    b.loop("scroll")
    a.pose("dejected", at="jour", dur=0.5).emo("cold", at="arrête")
    a.move(-560, at="arrête", dur=1.4)

    # 10 — les psychologues appellent ça… le retrait émotionnel
    sh = S.shot("Les psychologues", "void", mood="neutral", cam="medium", spot_x=60, halo_x=60)
    sh.cam(push=0.06)
    p = sh.put(psy, x=-260, d=1, pose="point", emo="focused", prop=None)
    p.hold("paper", at=0.0).pose("point", at="appellent", dur=0.3)
    a = sh.put(her, x=110, d=-1, pose="arms_crossed", emo="cold")
    sh.ui("label", "LE RETRAIT ÉMOTIONNEL", at="retrait", y=520)
    sh.fx("rings", on=a, at="retrait", until="retrait", dy=0)

    # 11 — ce n'est pas de l'indifférence…
    sh = S.shot("Ce n'est pas", "stage", cam="medium", spot_x=40, doors=(-640,))
    sh.cam(push=0.05)
    a = sh.put(her, x=80, d=-1, pose="arms_crossed", emo="cold")
    b = sh.put(him, x=-200, d=1, pose="stand", emo="confused")
    b.pose("reach", at="pas", dur=0.4)
    sh.ui("card", "CE N'EST PAS DE", "L'INDIFFÉRENCE", at="pas", y=330, size=58, strike_at=0.9, dot=False)

    # 12 — c'est de la protection (bouclier)
    sh = S.shot("C'est de la protection", "stage", cam="medium", trans="cut", spot_x=40, doors=(-640,))
    sh.cam(push=0.03, punch=["protection"])
    a = sh.put(her, x=80, d=-1, pose="hold_chest", emo="hurt")
    b = sh.put(him, x=-200, d=1, pose="reach", emo="worried")
    sh.fx("shield", on=a, at="protection")
    b.pose("stop_hand", at=("protection", 0.15), dur=0.2).emo("surprised", at=("protection", 0.15))
    b.move(-260, at=("protection", 0.15), dur=0.3, gait="slide")
    sh.ui("label", "PROTECTION", at="protection", y=440)

    # 13 — son cerveau a compris que parler ne servait plus à rien (gros plan + jauge)
    sh = S.shot("Son cerveau", "void", mood="blue", cam="face", spot=False, halo_y=-300)
    a = sh.put(her, x=0, d=1, pose="bust", emo="sad")
    sh.cam(on=a, push=0.05, zoom=2.8, fy=0, ay=1430, reflect=False)
    a.emo("tired", at="compris").emo("blank", at="rien")
    sh.ui("gauge", "ENVIE DE PARLER", 0.85, 0.06, at="cerveau", move_t=(0.9, 2.6), y=250, red_at=True)

    # 14 — alors le stress s'accumule, en silence
    sh = S.shot("Alors le stress", "void", mood="dark", cam="medium", spot_x=0, power=0.7)
    sh.cam(push=0.07)
    a = sh.put(her, x=0, d=1, pose="sad", emo="stressed")
    sh.fx("cloud", on=a, at="stress", rain=0.8, w=440, dy=-300)
    sh.fx("papers", x=0, at="s'accumule", n=9, spread=330)
    a.pose("head_hands", at="silence", dur=0.4).emo("anxious", at="silence")
    sh.fx("scribble", on=a, at="silence", size=70, dy=-150)

    # 15 — il y a trois mois (souvenir chaud)
    sh = S.shot("Il y a trois mois", "living", mood="warm", cam="wide", trans="black", tint="past",
                window=False, door_x=380, door_light="warm", door_open_at=0.6, sofa_x=-260, sofa_w=520)
    sh.cam(push=0.05)
    sh.ui("pill", "IL Y A 3 MOIS", at=0.05, y=330)
    a = sh.put(her, x=60, d=1, pose="stand", emo="hopeful")
    b = sh.put(him, x=380, d=-1, pose="stand", emo="happy", alpha=0.0)
    b.fade(1.0, at=0.7, dur=0.3).move(220, at=0.8, dur=0.7)
    a.pose("cheer", at="t'attendait", dur=0.3).emo("joy", at="t'attendait")
    a.move(130, at="chaque", dur=0.5)
    a.pose("hug", at="porte", dur=0.3).emo("love", at="porte")
    b.pose("hug", at="porte", dur=0.3).emo("love", at="porte")
    sh.fx("hearts", on=a, at="porte", dy=-80)

    # 16 — aujourd'hui, elle ne lève même plus les yeux
    sh = S.shot("Aujourd'hui", "living", mood="blue", cam="wide", trans="black",
                window=False, door_x=380, door_light="blue", door_open=1.0, sofa_x=-260, sofa_w=520, lamp="floor", lamp_x=-700, power=0.35)
    sh.cam(push=0.06, dx=-40)
    sh.ui("pill", "AUJOURD'HUI", at=0.05, y=330)
    a = sh.put(her, x=-260, d=1, pose="sit_phone", emo="blank")
    a.loop("scroll")
    b = sh.put(him, x=330, d=-1, pose="wave", emo="happy")
    b.loop("wave", until="lève")
    b.pose("stand", at="même", dur=0.4).emo("confused", at="même")
    b.emote("?", at="yeux", dur=1.0)

    # 17 — mais la bonne nouvelle : ce lien peut se reconstruire (fil rouge)
    sh = S.shot("Mais la bonne nouvelle", "stage", cam="medium", trans="fade", spot_x=0, doors=(-640, 560))
    sh.cam(push=0.06)
    a = sh.put(her, x=-230, d=1, pose="hold_hand", emo="sad")
    b = sh.put(him, x=230, d=-1, pose="hold_hand", emo="sad")
    sh.fx("thread", a=a, b=b, at="lien", tension=0.0)
    a.pose("reach", at="reconstruire", dur=0.4).emo("hopeful", at="reconstruire").move(-150, at="reconstruire", dur=0.6)
    b.pose("reach", at="reconstruire", dur=0.4).emo("hopeful", at="reconstruire").move(150, at="reconstruire", dur=0.6)

    # 18 — pose ton téléphone
    sh = S.shot("Pose ton téléphone", "living", mood="warm", cam="medium_close", lamp="floor", power=0.8, window_x=330)
    b = sh.put(him, x=60, d=-1, pose="phone", emo="focused")
    sh.cam(on=b, push=0.05)
    b.pose("relaxed", at="téléphone", dur=0.4).hold("", at=("téléphone", 0.25)).emo("neutral", at="téléphone")
    sh.sfx("thud", at=("téléphone", 0.25), gain=0.5)

    # 19 — regarde-la
    sh = S.shot("Regarde-la", "living", mood="warm", cam="medium", trans="cut", lamp="floor", power=0.9, window_x=330)
    sh.cam(push=0.06)
    a = sh.put(her, x=-160, d=1, pose="sit_phone", emo="sad", hand="")
    b = sh.put(him, x=200, d=-1, pose="stand", emo="calm")
    a.pose("sit", at=0.4, dur=0.4).emo("surprised", at=0.5).emo("shy", at=0.9)
    a.emote("rays", at=0.45, dur=0.7)
    b.move(110, at=0.1, dur=0.6)

    # 20 — et écoute vraiment
    sh = S.shot("Et écoute", "living", mood="warm", cam="medium", lamp="floor", power=1.0, window_x=330)
    sh.cam(push=0.05)
    a = sh.put(her, x=-185, d=1, pose="sit_point", emo="joy")
    b = sh.put(him, x=175, d=-1, pose="sit_lean", emo="happy")
    a.loop("gesture").talk(until="vraiment")
    b.loop("nod", at="vraiment")
    sh.fx("hearts", on=b, at="vraiment", dy=-60)

    # 21 — envoie ça à quelqu'un
    sh = S.shot("Envoie ça", "living", mood="warm", cam="wide", lamp="floor", power=0.9, window_x=330)
    sh.cam(push=0.04)
    sh.ui("share", "ENVOYER À", ["Léa", "Thomas", "Maman"], pick=1, pick_at=1.0, y=180)
    a = sh.put(her, x=-150, d=1, pose="sit", emo="love")
    b = sh.put(him, x=150, d=-1, pose="sit_lean", emo="love")
