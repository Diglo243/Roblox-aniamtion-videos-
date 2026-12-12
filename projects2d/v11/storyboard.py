"""« La fille qui t'aime le plus panique le plus vite » — voix Lucie (ElevenLabs).

Elle = la petite amie anxieuse ; lui = « tu » (le spectateur). Mêmes personnages toute la vidéo.
Chaque plan commence sur le mot cité ; chaque action / apparition est calée sur le mot qui la nomme.
"""

FACE = dict(push=0.06, zoom=2.7, fy=0, ay=1430, reflect=False)


def build(S):
    him = S.char("lui", "m")
    her = S.char("elle", "f")
    psy = S.figure("psy", "m", height=400, accessory=["glasses"])
    friend = S.figure("amie", "f", height=400)
    S.music["on"] = False  # pas de musique de fond (voix + bruitages)
    S.title("PSYCHOLOGIE", "ELLE T'AIME", "ET PANIQUE ?", until=3.0)
    S.emphasize("profondément", "panique", "localisation", "sous-entendus", "folle", "jalouse", "hypervigilant",
                "papillons", "peur", "intense", "silence", "danger", "mille", "s'attache", "changement",
                "disproportionnée", "volontaire", "l'abandon", "affective", "l'angoisse", "confiance",
                "tranquillité", "prénom")

    # 1 — la fille qui t'aime le plus profondément
    sh = S.shot(None, "terrace", mood="warm", cam="medium", bulbs=6)
    sh.cam(push=0.05)
    a = sh.put(her, x=-110, d=1, pose="hug", emo="love")
    b = sh.put(him, x=100, d=-1, pose="hug", emo="content")
    sh.fx("hearts", on=a, at="t'aime", dy=-60)

    # 2 — est aussi celle qui panique le plus rapidement
    sh = S.shot("est aussi", "stage", mood="red", cam="medium_close", trans="cut", spot_x=0, doors=(-640, 560))
    a = sh.put(her, x=0, d=1, pose="stand", emo="worried")
    sh.cam(on=a, push=0.07, shake=[("panique", 1.0, 0.5)])
    a.pose("head_hands", at="panique", dur=0.25).emo("anxious", at="panique")
    a.emote("sweat", at="rapidement", dur=1.0)

    # 3 — elle vérifie ta localisation
    sh = S.shot("Elle vérifie", "living", mood="blue", cam="medium", trans="black", lamp="floor", power=0.5, window_x=330)
    sh.cam(push=0.05)
    a = sh.put(her, x=0, d=1, pose="sit_phone", emo="suspicious")
    a.loop("scroll")
    sh.ui("notification", "Localisation", "Position de Lui mise à jour", at="localisation", y=260)

    # 4 — relit tes messages à deux heures du matin
    sh = S.shot("relit tes", "living", mood="blue", cam="close", trans="cut", lamp="floor", power=0.3, window_x=330)
    a = sh.put(her, x=0, d=1, pose="sit_phone", emo="tired")
    sh.cam(on=a, push=0.06, ay=900)
    a.loop("scroll", at="messages")
    sh.ui("clock", "01:59", "02:00", 0.3, at="deux", y=300)

    # 5 — pour chercher des sous-entendus
    sh = S.shot("pour chercher", "living", mood="blue", cam="medium", trans="cut", lamp="floor", power=0.3, window_x=330)
    sh.cam(push=0.04, on=60.0)
    a = sh.put(her, x=-260, d=1, pose="sit_phone", emo="suspicious")
    sh.ui("phone", "Lui", [(0.0, "them", "Je rentre tard ce soir.", "white"), (0.3, "them", "Bisous", "white")],
          at=0.0, y=230, w=500, h=860, status="vu", x=740)
    a.emote("?", at="sous-entendus", dur=1.0)

    # 6 — et te demande immédiatement : « C'est qui, elle ? »
    sh = S.shot("et te demande", "living", mood="neutral", cam="medium", trans="cut", lamp="floor", power=0.7, window_x=330)
    sh.cam(push=0.06)
    a = sh.put(her, x=-185, d=1, pose="stand", emo="suspicious")
    b = sh.put(him, x=175, d=-1, pose="sit_phone", emo="neutral")
    b.loop("scroll")
    a.pose("accuse", at="immédiatement", dur=0.25).emo("angry", at="C'est")
    sh.bubble(a, "C'est qui, elle ?", at="C'est", dy=-10)
    b.emo("surprised", at="elle")

    # 7 — lorsqu'un prénom féminin apparaît sur ton téléphone
    sh = S.shot("lorsqu'un prénom", "living", mood="neutral", cam="close", trans="cut", lamp="floor", power=0.7, window_x=330)
    b = sh.put(him, x=175, d=-1, pose="sit_phone", emo="neutral")
    sh.cam(on=b, push=0.06, ay=900)
    sh.ui("notification", "Julie", "Tu as fini le dossier ?", at="prénom", y=260)
    sh.fx("buzz", on=b, at="prénom")
    b.emo("shocked", at="apparaît").emote("sweat", at="téléphone", dur=0.9)

    # 8 — tout le monde la traite de folle ou de jalouse
    sh = S.shot("Tout le monde", "street", mood="neutral", cam="medium", trans="black")
    sh.cam(push=0.05)
    f = sh.put(friend, x=-260, d=1, pose="accuse", emo="annoyed")
    a = sh.put(her, x=200, d=-1, pose="sad", emo="hurt")
    sh.ui("label", "FOLLE ?", at="folle", until="jalouse", y=480)
    sh.ui("label", "JALOUSE ?", at="jalouse", y=480)

    # 9 — pourtant, selon la psychologie
    sh = S.shot("Pourtant", "void", mood="neutral", cam="medium", trans="cut", spot_x=0, halo_x=0)
    sh.cam(push=0.07)
    p = sh.put(psy, x=0, d=1, pose="point_up", emo="focused")
    sh.ui("pill", "PSYCHOLOGIE", at="psychologie", y=330)

    # 10 — ce comportement pourrait être lié à un phénomène…
    sh = S.shot("ce comportement", "living", mood="blue", cam="medium_close", trans="cut", lamp="floor", power=0.45, window_x=330)
    a = sh.put(her, x=0, d=1, pose="sit_phone", emo="anxious")
    sh.cam(on=a, push=0.06)
    a.loop("scroll")

    # 11 — …appelé l'attachement hypervigilant
    sh = S.shot("appelé", "stage", cam="medium", trans="cut", spot_x=0, doors=(-640, 560))
    sh.cam(push=0.06)
    a = sh.put(her, x=0, d=1, pose="stand", emo="anxious")
    sh.ui("card", "L'ATTACHEMENT", "HYPERVIGILANT", at="l'attachement", y=290, size=58, dot=False, value_color="red")
    sh.ui("rings", on=a, at="hypervigilant")

    # 12 — lorsqu'une femme aime profondément son partenaire
    sh = S.shot("Lorsqu'une femme", "living", mood="warm", cam="medium", trans="fade", lamp="floor", power=0.9, window_x=330)
    sh.cam(push=0.05)
    a = sh.put(her, x=-110, d=1, pose="sit", emo="love")
    b = sh.put(him, x=110, d=-1, pose="sit", emo="content")
    a.pose("hug", at="aime", dur=0.3)
    b.pose("hug", at="aime", dur=0.3).emo("love", at="partenaire")

    # 13 — elle ne ressent pas seulement de la tendresse et des papillons
    sh = S.shot("elle ne ressent", "terrace", mood="warm", cam="medium_close", trans="cut", bulbs=6)
    sh.cam(push=0.05)
    a = sh.put(her, x=-110, d=1, pose="hug", emo="love")
    b = sh.put(him, x=100, d=-1, pose="hug", emo="love")
    sh.fx("hearts", on=a, at="tendresse", dy=-60)
    sh.ui("label", "DES PAPILLONS", at="papillons", y=480)

    # 14 — la peur de perdre cette personne…
    sh = S.shot("La peur", "stage", mood="blue", cam="medium", trans="black", spot_x=0, doors=(-640, 560))
    sh.cam(push=0.06)
    a = sh.put(her, x=-170, d=1, pose="reach", emo="worried", aF=60, eF=15)
    b = sh.put(him, x=160, d=-1, pose="stand", emo="neutral")
    sh.fx("thread", a=a, b=b, at=0.0, tense_at="perdre")
    b.turn(1, at="perdre").move(300, at="perdre", dur=0.7).fade(0.4, at="personne", dur=0.4)

    # 15 — …peut également devenir très intense (jauge)
    sh = S.shot("peut également", "void", mood="red", cam="face", trans="cut", spot=False, halo_y=-300)
    a = sh.put(her, x=0, d=1, pose="bust", emo="worried")
    sh.cam(on=a, **FACE)
    sh.ui("gauge", "PEUR DE LE PERDRE", 0.25, 0.97, at="devenir", move_t=(0.1, 0.9), y=230, red_at=True)
    a.emo("anxious", at="intense")

    # 16 — lorsque tu ne réponds pas pendant trois heures
    sh = S.shot("Alors", "living", mood="blue", cam="medium", trans="black", lamp="floor", power=0.45, window_x=330)
    sh.cam(push=0.05)
    a = sh.put(her, x=0, d=1, pose="sit_phone", emo="hopeful")
    sh.ui("clock", "14:00", "17:00", 1.0, at="réponds", y=300)
    a.emo("worried", at="heures")

    # 17 — son cerveau peut interpréter ce silence comme un danger
    sh = S.shot("son cerveau", "stage", mood="red", cam="medium_close", trans="cut", spot_x=0, doors=(-640, 560))
    a = sh.put(her, x=0, d=1, pose="stand", emo="anxious")
    sh.cam(on=a, push=0.07, shake=[("danger", 0.8, 0.4)])
    sh.fx("cloud", on=a, at="cerveau", red=True, w=420, dy=-260, lightning=[2.05])
    sh.ui("label", "DANGER", at="danger", y=480)

    # 18 — pour votre relation
    sh = S.shot("pour votre", "stage", mood="blue", cam="medium", trans="cut", spot_x=0, doors=(-640, 560))
    sh.cam(push=0.06)
    a = sh.put(her, x=-170, d=1, pose="reach", emo="worried", aF=60, eF=15)
    b = sh.put(him, x=170, d=-1, pose="stand", emo="neutral")
    sh.fx("thread", a=a, b=b, at=0.0, tension=0.8)

    # 19 — elle commence à se poser mille questions
    sh = S.shot("Elle commence", "living", mood="blue", cam="medium", trans="cut", lamp="floor", power=0.4, window_x=330)
    sh.cam(push=0.06)
    a = sh.put(her, x=0, d=1, pose="chin", emo="thinking")
    a.emote("?", at="poser", dur=0.6).emote("?!", at="questions", dur=0.9)
    sh.ui("label", "MILLE QUESTIONS", at="mille", y=480)

    # 20 — « Est-ce qu'il s'éloigne ? Est-ce que j'ai fait quelque chose de mal ? »
    sh = S.shot("Est-ce qu'il", "living", mood="blue", cam="medium_close", trans="cut", lamp="floor", power=0.35, window_x=330)
    a = sh.put(her, x=0, d=1, pose="sit_hands_face", emo="anxious")
    sh.cam(on=a, push=0.06)
    tw = [0.0, sh.t("fait")]
    sh.ui("list", "DANS SA TÊTE", ["IL S'ÉLOIGNE ?", "J'AI FAIT QUELQUE CHOSE ?"], at=0.0, times=tw,
          ranks=False, y=230, w=660)

    # 21 — « Est-ce que notre relation est toujours aussi solide ? »
    sh = S.shot("Est-ce que notre", "void", mood="blue", cam="face", trans="cut", spot=False, halo_y=-300)
    a = sh.put(her, x=0, d=1, pose="bust", emo="anxious")
    sh.cam(on=a, **FACE)
    sh.ui("list", "DANS SA TÊTE", ["IL S'ÉLOIGNE ?", "J'AI FAIT QUELQUE CHOSE ?", "SOMMES-NOUS SOLIDES ?"], at=0.0,
          times=[0.0, 0.0, sh.t("solide")], ranks=False, y=170, w=660)

    # 22 — plus elle s'attache…
    sh = S.shot("Plus elle", "living", mood="warm", cam="medium", trans="black", lamp="floor", power=0.85, window_x=330)
    sh.cam(push=0.05)
    a = sh.put(her, x=-110, d=1, pose="sit", emo="love")
    b = sh.put(him, x=110, d=-1, pose="sit_phone", emo="neutral")
    a.pose("hug", at="s'attache", dur=0.3)
    a.emo("suspicious", at="attentive")

    # 23 — …plus elle peut devenir attentive au moindre changement
    sh = S.shot("au moindre", "void", mood="blue", cam="face", trans="cut", spot=False, halo_y=-300)
    a = sh.put(her, x=0, d=1, pose="bust", emo="suspicious")
    sh.cam(on=a, **FACE)
    sh.ui("label", "LE MOINDRE CHANGEMENT", at="moindre", y=300)

    # 24 — un simple retard, une réponse inhabituelle ou une attitude différente
    sh = S.shot("Un simple", "living", mood="blue", cam="medium", trans="cut", lamp="floor", power=0.45, window_x=330)
    sh.cam(push=0.05)
    a = sh.put(her, x=-185, d=1, pose="sit_phone", emo="worried")
    b = sh.put(him, x=175, d=-1, pose="sit_phone", emo="neutral")
    b.loop("scroll")
    sh.ui("list", "ALERTE", ["UN RETARD", "UNE RÉPONSE INHABITUELLE", "UNE ATTITUDE DIFFÉRENTE"], at=0.0,
          times=[sh.t("retard"), sh.t("réponse"), sh.t("attitude")], ranks=False, y=230, w=660)

    # 25 — peuvent déclencher une inquiétude disproportionnée
    sh = S.shot("peuvent alors", "stage", mood="red", cam="medium", trans="cut", spot_x=0, doors=(-640, 560))
    a = sh.put(her, x=0, d=1, pose="stand", emo="anxious")
    sh.cam(on=a, push=0.08, shake=[("disproportionnée", 1.0, 0.5)])
    a.pose("head_hands", at="déclencher", dur=0.25).emo("shocked", at="inquiétude")
    sh.fx("cloud", on=a, at="déclencher", red=True, rain=0.6, w=460, dy=-260, lightning=[1.2])

    # 26 — ce n'est pas forcément un manque de confiance volontaire
    sh = S.shot("Ce n'est pas", "stage", cam="medium", trans="black", spot_x=0, doors=(-640, 560))
    sh.cam(push=0.05)
    p = sh.put(psy, x=0, d=1, pose="offer", emo="calm")
    sh.ui("card", "PAS FORCÉMENT", "UN MANQUE DE CONFIANCE", at="forcément", y=290, size=54, dot=False, value_color="red")

    # 27 — c'est parfois une manière de réagir à la peur de l'abandon
    sh = S.shot("C'est parfois", "void", mood="blue", cam="medium", trans="cut", spot_x=0, halo_x=0)
    sh.cam(push=0.06)
    a = sh.put(her, x=-60, d=1, pose="sad", emo="sad")
    b = sh.put(him, x=260, d=-1, pose="stand", emo="neutral", alpha=0.45)
    b.turn(1, at="l'abandon").fade(0.0, at="l'abandon", dur=0.6)
    sh.ui("label", "PEUR DE L'ABANDON", at="l'abandon", y=480)

    # 28 — et à l'insécurité affective
    sh = S.shot("et à l'insécurité", "void", mood="blue", cam="face", trans="cut", spot=False, halo_y=-300)
    a = sh.put(her, x=0, d=1, pose="bust", emo="hurt")
    sh.cam(on=a, **FACE)
    sh.ui("card", "INSÉCURITÉ", "AFFECTIVE", at="l'insécurité", y=250, size=56, dot=False, value_color="red")

    # 29 — mais attention
    sh = S.shot("Mais attention", "void", mood="red", cam="medium", trans="flash", spot_x=0, halo_x=0)
    sh.cam(push=0.08, punch=["attention"])
    p = sh.put(psy, x=0, d=1, pose="stop_hand", emo="focused")
    sh.ui("label", "ATTENTION", at="attention", y=480)

    # 30 — aimer profondément ne signifie pas vivre dans l'angoisse permanente
    sh = S.shot("ne signifie", "living", mood="blue", cam="medium", trans="cut", lamp="floor", power=0.4, window_x=330)
    sh.cam(push=0.06)
    a = sh.put(her, x=0, d=1, pose="sit_hands_face", emo="anxious")
    sh.ui("card", "AIMER, CE N'EST PAS", "VIVRE DANS L'ANGOISSE", at="signifie", y=290, size=54, dot=False, value_color="red",
          strike_at=1.4)

    # 31 — une relation saine doit aussi apporter…
    sh = S.shot("Une relation saine", "terrace", mood="warm", cam="medium", trans="fade", bulbs=6)
    sh.cam(push=0.05)
    a = sh.put(her, x=-150, d=1, pose="hold_hand", emo="calm")
    b = sh.put(him, x=150, d=-1, pose="hold_hand", emo="calm")
    a.move(-110, at="saine", dur=0.5)
    b.move(110, at="saine", dur=0.5)

    # 32 — …de la confiance et de la tranquillité
    sh = S.shot("la confiance", "terrace", mood="warm", cam="medium_close", trans="cut", bulbs=6)
    sh.cam(push=0.05)
    a = sh.put(her, x=-110, d=1, pose="hug", emo="content")
    b = sh.put(him, x=100, d=-1, pose="hug", emo="content")
    sh.ui("list", "UNE RELATION SAINE", ["CONFIANCE", "TRANQUILLITÉ"], at=0.0,
          times=[sh.t("confiance"), sh.t("tranquillité")], ranks=False, y=230, w=600)

    # 33 — si tu te reconnais dans cette description
    sh = S.shot("Si tu te", "stage", cam="medium", trans="black", spot_x=0, doors=(-640, 560))
    sh.cam(push=0.05)
    a = sh.put(her, x=-160, d=1, pose="chin", emo="thinking")
    b = sh.put(him, x=160, d=-1, pose="stand", emo="calm")
    a.emote("!", at="reconnais", dur=0.8)

    # 34 — abonne-toi
    sh = S.shot("abonne-toi", "void", mood="red", cam="medium", trans="flash", spot_x=0, halo_x=0)
    sh.cam(push=0.08, punch=["abonne-toi"])
    a = sh.put(her, x=0, d=1, pose="point_up", emo="happy")
    sh.ui("pill", "ABONNE-TOI", at=0.05, y=330)

    # 35 — écris le prénom de ton partenaire en commentaire
    sh = S.shot("et écris", "living", mood="warm", cam="medium", trans="cut", lamp="floor", power=0.85, window_x=330)
    sh.cam(push=0.04, on=60.0)
    a = sh.put(her, x=-260, d=1, pose="sit_phone", emo="happy")
    sh.ui("phone", "Commentaires", [(0.3, "me", "Lui", "red")], at="prénom", y=230, w=500, h=860, status="", x=740)

    # 36 — pour lui faire découvrir cette vidéo
    sh = S.shot("pour lui faire", "terrace", mood="warm", cam="medium", trans="cut", bulbs=6)
    sh.cam(push=0.05)
    a = sh.put(her, x=-110, d=1, pose="hug", emo="love")
    b = sh.put(him, x=100, d=-1, pose="hug", emo="love")
    sh.fx("hearts", on=a, at="découvrir", dy=-60)
