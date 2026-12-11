"""« Comment savoir qu'une personne commence à se détacher de toi ? » — voix Lucie (ElevenLabs).

Elle = la personne qui se détache ; lui = « tu » (le spectateur). Mêmes personnages toute la vidéo.
Chaque plan commence sur le mot cité ; chaque action / apparition est calée sur le mot qui la nomme.
"""


def build(S):
    him = S.char("lui", "m")
    her = S.char("elle", "f")
    psy = S.figure("psy", "m", height=400, accessory=["glasses"])
    S.music["on"] = False  # pas de musique de fond (voix + bruitages), comme les vidéos précédentes
    S.title("PSYCHOLOGIE", "ELLE SE DÉTACHE", "DE TOI ?", until=5.2)
    S.emphasize("détacher", "relation", "tout", "maintenant", "curiosité", "attention", "mécaniques", "politesses",
                "s'effacent", "rares", "désaccords", "s'accumuler", "disparais", "distance", "automatiques",
                "attention", "isolé", "répète", "franchement", "mérites")

    # 1 — hook : il tend la main, elle s'éloigne, le fil se tend
    sh = S.shot(None, "stage", cam="medium", spot_x=0, doors=(-640, 560))
    sh.cam(push=0.06)
    b = sh.put(him, x=-170, d=1, pose="reach", emo="hopeful", aF=60, eF=15)
    a = sh.put(her, x=160, d=-1, pose="stand", emo="neutral")
    sh.fx("thread", a=b, b=a, at=0.1, tense_at="détacher")
    a.turn(1, at="détacher").move(330, at="détacher", dur=0.9).emo("cold", at="détacher")
    b.emo("worried", at="détacher")

    # 2 — avant même de mettre fin à la relation : le fil casse
    sh = S.shot("avant même", "stage", cam="medium_close", trans="cut", spot_x=0, doors=(-640, 560))
    sh.cam(push=0.05, punch=["fin"])
    b = sh.put(him, x=-200, d=1, pose="reach", emo="worried", aF=60, eF=15)
    a = sh.put(her, x=230, d=1, pose="stand", emo="cold")
    sh.fx("thread", a=b, b=a, at=0.0, tension=1.0, break_at="fin")
    b.pose("sad", at=("fin", 0.3), dur=0.4).emo("hurt", at=("fin", 0.3))
    sh.sfx("thud", at="fin", gain=0.6)

    # 3 — au début, elle voulait tout savoir (souvenir chaud)
    sh = S.shot("Au début", "living", mood="warm", cam="medium", trans="black", tint="past", window_x=330)
    sh.cam(push=0.05)
    sh.ui("pill", "AU DÉBUT", at=0.05, y=330)
    b = sh.put(him, x=-185, d=1, pose="sit_point", emo="happy")
    a = sh.put(her, x=175, d=-1, pose="sit_lean", emo="joy")
    b.loop("gesture").talk(until="savoir")
    a.emote("hearts", at="tout", dur=1.2)
    a.loop("nod", at="voulait")

    # 4 — tes journées, tes projets, tes petites histoires (cartes qui s'accumulent)
    sh = S.shot("Tes journées", "living", mood="warm", cam="medium_close", tint="past", window_x=330)
    sh.cam(push=0.04)
    b = sh.put(him, x=-185, d=1, pose="sit_point", emo="laugh")
    a = sh.put(her, x=175, d=-1, pose="sit_lean", emo="joy")
    b.loop("gesture").talk(until="histoires")
    a.loop("laugh", at="histoires").emo("laugh", at="histoires")
    sh.ui("card", "", "TES JOURNÉES", at="journées", y=290, size=46, dot=False)
    sh.ui("card", "", "TES PROJETS", at="projets", y=430, size=46, dot=False)
    sh.ui("card", "", "TES PETITES HISTOIRES", at="histoires", y=570, size=46, dot=False, value_color="red")

    # 5 — maintenant, tu racontes quelque chose…
    sh = S.shot("Maintenant", "living", mood="blue", cam="medium", trans="black", lamp="floor", power=0.5, window_x=330)
    sh.cam(push=0.05)
    sh.ui("pill", "MAINTENANT", at=0.05, y=330)
    b = sh.put(him, x=-185, d=1, pose="sit_point", emo="happy")
    a = sh.put(her, x=175, d=-1, pose="sit_phone", emo="bored")
    a.loop("scroll")
    b.loop("gesture", at="racontes").talk(at="racontes")

    # 6 — et elle répond « Ah oui ? »
    sh = S.shot("et elle répond", "living", mood="blue", cam="close", trans="cut", lamp="floor", power=0.4, window_x=330)
    a = sh.put(her, x=175, d=-1, pose="sit_phone", emo="bored")
    sh.cam(on=a, push=0.06, ay=900)
    a.loop("scroll")
    sh.bubble(a, "Ah oui ?", at="Ah", dy=-10, style="dark")

    # 7 — puis elle change de sujet
    sh = S.shot("Puis elle change", "living", mood="blue", cam="medium", trans="cut", lamp="floor", power=0.45, window_x=330)
    sh.cam(push=0.05)
    b = sh.put(him, x=-185, d=1, pose="sit_point", emo="happy")
    a = sh.put(her, x=175, d=-1, pose="sit_phone", emo="bored")
    sh.bubble(a, "Tu as vu ça ?", at="change", dy=-10)
    a.pose("sit_point", at="change", dur=0.3)
    b.pose("sit_slump", at="sujet", dur=0.4).emo("sad", at="sujet")
    b.emote("?", at="sujet", dur=0.9)

    # 8 — ce n'est pas une preuve…
    sh = S.shot("Ce n'est pas", "void", mood="neutral", cam="medium", trans="fade", spot_x=0, halo_x=0)
    sh.cam(push=0.06)
    p = sh.put(psy, x=0, d=1, pose="stop_hand", emo="focused")
    sh.ui("card", "CE N'EST PAS", "UNE PREUVE", at="preuve", y=330, size=58, dot=False)

    # 9 — mais quand la curiosité disparaît durablement (jauge)
    sh = S.shot("mais quand", "void", mood="blue", cam="face", trans="cut", spot=False, halo_y=-300)
    a = sh.put(her, x=0, d=1, pose="bust", emo="content")
    sh.cam(on=a, push=0.06, zoom=2.8, fy=0, ay=1430, reflect=False)
    sh.ui("gauge", "CURIOSITÉ", 0.9, 0.08, at="curiosité", move_t=(0.5, 1.5), y=230, red_at=True)
    a.emo("bored", at="disparaît").emo("blank", at="durablement")

    # 10 — quelque chose mérite ton attention
    sh = S.shot("quelque chose mérite", "stage", cam="medium_close", trans="cut", spot_x=0, doors=(-640, 560))
    b = sh.put(him, x=0, d=1, pose="stand", emo="thinking")
    sh.cam(on=b, push=0.06, punch=["attention"])
    b.pose("surprised", at="attention", dur=0.25).emo("surprised", at="attention")
    b.emote("!", at="attention", dur=1.0)

    # 11 — premier signe : les conversations deviennent mécaniques
    sh = S.shot("Premier signe", "restaurant", mood="warm", cam="medium", trans="black")
    sh.cam(push=0.05)
    sh.ui("card", "PREMIER SIGNE", "MÉCANIQUE", at="signe", y=290, size=58, dot=False, value_color="red")
    b = sh.put(him, x=-250, d=1, pose="sit_point", emo="happy")
    a = sh.put(her, x=250, d=-1, pose="sit", emo="blank")
    b.loop("gesture").talk(at="conversations")
    a.loop("nod", at="mécaniques")

    # 12 — tu portes presque toujours les échanges (graphique)
    sh = S.shot("Tu portes", "restaurant", mood="warm", cam="medium", trans="cut")
    sh.cam(push=0.05)
    b = sh.put(him, x=-250, d=1, pose="sit_point", emo="worried")
    a = sh.put(her, x=250, d=-1, pose="sit", emo="bored")
    b.loop("gesture").talk(until="échanges")
    sh.ui("bars", "QUI PARLE ?", [88, 12], ["TOI", "ELLE"], at="portes", y=230, h=480, w=560, red_last=True, vmax=100, fmt="{} %")

    # 13 — et ses réponses ressemblent à des politesses
    sh = S.shot("et ses réponses", "restaurant", mood="warm", cam="close", trans="cut")
    a = sh.put(her, x=250, d=-1, pose="sit", emo="bored")
    sh.cam(on=a, push=0.06, ay=900)
    sh.bubble(a, "C'est bien.", at="ressemblent", dy=-10, style="dark")
    sh.ui("label", "POLITESSE", at="politesses", y=420)

    # 13b — …qu'à un véritable intérêt
    sh = S.shot("qu'à un véritable", "restaurant", mood="warm", cam="close", trans="cut")
    b = sh.put(him, x=-250, d=1, pose="sit", emo="hopeful")
    sh.cam(on=b, push=0.06, ay=1000)
    b.emo("sad", at="intérêt")
    sh.ui("gauge", "INTÉRÊT", 0.6, 0.1, at="véritable", move_t=(0.2, 0.9), y=150, red_at=True)

    # 14 — deuxième signe : les petites attentions s'effacent
    sh = S.shot("Deuxième signe", "living", mood="neutral", cam="medium", trans="black", lamp="floor", power=0.7, window_x=330)
    sh.cam(push=0.05)
    sh.ui("card", "DEUXIÈME SIGNE", "LES ATTENTIONS", at="signe", y=290, size=58, dot=False, value_color="red")
    b = sh.put(him, x=-160, d=1, pose="stand", emo="hopeful")
    a = sh.put(her, x=170, d=-1, pose="stand", emo="neutral")
    sh.fx("hearts", on=a, at="petites", dy=-60, until="s'effacent")
    b.emo("sad", at="s'effacent")

    # 15 — messages, appels, détails… deviennent rares (téléphone + compteur)
    sh = S.shot("Les messages", "living", mood="blue", cam="medium_close", trans="cut", lamp="floor", power=0.4, window_x=330)
    b = sh.put(him, x=0, d=1, pose="sit_phone", emo="sad")
    sh.cam(on=b, push=0.05)
    tw = [sh.t("messages"), sh.t("appels")]
    sh.ui("counter", "MESSAGES PAR JOUR", [24, 7], at=0.0, times=tw, y=260)
    b.loop("scroll")

    # 15b — et les détails dont elle se souvenait deviennent rares
    sh = S.shot("et les détails", "void", mood="blue", cam="face", trans="cut", spot=False, halo_y=-300)
    b = sh.put(him, x=0, d=1, pose="bust", emo="sad")
    sh.cam(on=b, push=0.06, zoom=2.6, fy=0, ay=1430, reflect=False)
    sh.ui("counter", "MESSAGES PAR JOUR", [7, 1], at=0.0, times=[0.0, sh.t("rares")], y=230)
    b.emo("hurt", at="rares")

    # 16 — troisième signe : elle ne cherche plus à résoudre les désaccords
    sh = S.shot("Troisième signe", "stage", cam="medium", trans="black", spot_x=0, doors=(-640, 560))
    sh.cam(push=0.05)
    sh.ui("card", "TROISIÈME SIGNE", "LES DÉSACCORDS", at="signe", y=290, size=58, dot=False, value_color="red")
    b = sh.put(him, x=-180, d=1, pose="offer", emo="worried")
    a = sh.put(her, x=170, d=-1, pose="arms_crossed", emo="annoyed")
    sh.fx("scribble", x=0, y=-620, at="désaccords", size=80)

    # 17 — avant, elle voulait comprendre ton point de vue
    sh = S.shot("Avant, elle voulait", "living", mood="warm", cam="medium", trans="fade", tint="past", window_x=330)
    sh.cam(push=0.05)
    b = sh.put(him, x=-185, d=1, pose="sit_point", emo="worried")
    a = sh.put(her, x=175, d=-1, pose="sit_lean", emo="content")
    b.loop("gesture").talk()
    a.loop("nod", at="comprendre")
    sh.fx("scribble", x=0, y=-680, at=0.0, size=70, untangle_at="point")

    # 18 — maintenant, elle coupe court, évite la discussion, laisse les problèmes s'accumuler
    sh = S.shot("Maintenant, elle coupe", "living", mood="blue", cam="medium", trans="cut", lamp="floor", power=0.45, window_x=330)
    sh.cam(push=0.06)
    b = sh.put(him, x=-185, d=1, pose="offer", emo="worried")
    a = sh.put(her, x=140, d=-1, pose="stand", emo="annoyed")
    a.pose("stop_hand", at="coupe", dur=0.25)
    a.turn(1, at="évite").move(560, at="évite", dur=1.2).emo("cold", at="évite")

    # 18b — ou laisse les problèmes s'accumuler
    sh = S.shot("ou laisse", "living", mood="blue", cam="medium_close", trans="cut", lamp="floor", power=0.4, window_x=330)
    b = sh.put(him, x=-60, d=1, pose="sad", emo="sad")
    sh.cam(on=b, push=0.06)
    sh.fx("papers", x=-60, at="problèmes", n=9, spread=300, labels=("!", "?", "", "!"))
    b.pose("head_hands", at="s'accumuler", dur=0.4).emo("stressed", at="s'accumuler")

    # 19 — quatrième signe : tu disparais de ses projets (il devient transparent)
    sh = S.shot("Quatrième signe", "stage", cam="medium", trans="black", spot_x=0, doors=(-640, 560))
    sh.cam(push=0.05)
    sh.ui("card", "QUATRIÈME SIGNE", "SES PROJETS", at="signe", y=290, size=58, dot=False, value_color="red")
    a = sh.put(her, x=160, d=-1, pose="stand", emo="neutral")
    b = sh.put(him, x=-170, d=1, pose="stand", emo="confused")
    b.fade(0.25, at="disparais", dur=0.8)
    a.turn(1, at="projets")

    # 20 — elle parle de ses prochaines semaines sans te mentionner…
    sh = S.shot("Elle parle", "living", mood="neutral", cam="medium", trans="cut", lamp="floor", power=0.7, window_x=330)
    sh.cam(push=0.05)
    a = sh.put(her, x=-160, d=1, pose="phone_ear", emo="happy")
    b = sh.put(him, x=190, d=-1, pose="stand", emo="sad", alpha=0.45)
    a.loop("gesture").talk(at="parle", until="mentionner")
    sh.ui("calendar", "SEMAINES", ["S1", "S2", "S3", "S4"], at="semaines", y=230, step=0.35)
    sh.ui("pill", "SANS TOI", at="mentionner", y=500)

    # 20b — et prend des décisions qui vous concernaient autrefois tous les deux
    sh = S.shot("et prend", "office", mood="neutral", cam="medium", trans="cut", power=0.8)
    sh.cam(push=0.05)
    a = sh.put(her, x=40, d=-1, pose="sit_type", emo="focused")
    a.loop("type")
    b = sh.put(him, x=-430, d=1, pose="stand", emo="confused", alpha=0.45)
    b.emote("?", at="décisions", dur=1.0)
    sh.ui("card", "AUTREFOIS", "TOUS LES DEUX", at="autrefois", y=300, size=54, dot=False, strike_at=0.9)

    # 21 — cinquième signe : une distance même ensemble
    sh = S.shot("Cinquième signe", "living", mood="blue", cam="wide", trans="black", lamp="floor", power=0.45,
                window_x=330, sofa_w=820)
    sh.cam(push=0.05)
    sh.ui("card", "CINQUIÈME SIGNE", "LA DISTANCE", at="signe", y=290, size=58, dot=False, value_color="red")
    b = sh.put(him, x=-300, d=1, pose="sit", emo="sad")
    a = sh.put(her, x=300, d=-1, pose="sit_phone", emo="blank")
    a.loop("scroll")
    sh.fx("thread", a=b, b=a, at="distance", tension=1.0)

    # 21b — même lorsque vous êtes ensemble
    sh = S.shot("même lorsque", "living", mood="blue", cam="close", trans="cut", lamp="floor", power=0.4,
                window_x=330, sofa_w=820)
    a = sh.put(her, x=300, d=-1, pose="sit_phone", emo="blank")
    b = sh.put(him, x=-300, d=1, pose="sit", emo="sad")
    sh.cam(on=a, push=0.06, dx=-120)
    a.loop("scroll")
    b.turn(1, at="ensemble")

    # 22 — vous partagez le même espace mais plus votre attention
    sh = S.shot("Vous partagez", "living", mood="blue", cam="medium", trans="cut", lamp="floor", power=0.4,
                window_x=330, sofa_w=820)
    sh.cam(push=0.06)
    b = sh.put(him, x=-260, d=1, pose="sit_phone", emo="blank")
    a = sh.put(her, x=260, d=-1, pose="sit_phone", emo="blank")
    a.loop("scroll")
    b.loop("scroll", at="attention")
    sh.fx("buzz", on=a, at="attention")

    # 23 — les gestes deviennent automatiques ; tu réclames la moindre preuve d'intérêt
    sh = S.shot("Les gestes", "living", mood="blue", cam="medium_close", trans="cut", lamp="floor", power=0.45, window_x=330)
    sh.cam(push=0.05)
    b = sh.put(him, x=-110, d=1, pose="hug", emo="love")
    a = sh.put(her, x=110, d=-1, pose="stand", emo="blank")
    a.pose("hug", at="automatiques", dur=0.5).loop("nod", at="automatiques")

    # 23b — et tu as l'impression de réclamer la moindre preuve d'intérêt
    sh = S.shot("et tu as", "living", mood="blue", cam="medium", trans="cut", lamp="floor", power=0.45, window_x=330)
    sh.cam(push=0.06)
    b = sh.put(him, x=-160, d=1, pose="stand", emo="sad")
    a = sh.put(her, x=170, d=1, pose="phone", emo="blank")
    a.loop("scroll")
    b.pose("reach", at="réclamer", dur=0.3, aF=70, eF=15).emo("pleading", at="réclamer")
    b.emote("?", at="preuve", dur=0.9)

    # 24 — attention !
    sh = S.shot("Attention", "void", mood="red", cam="medium", trans="flash", spot_x=0, halo_x=0)
    sh.cam(push=0.08, punch=["Attention"])
    p = sh.put(psy, x=0, d=1, pose="point_up", emo="focused")
    p.emote("!", at=0.05, dur=0.8)
    sh.ui("label", "ATTENTION", at=0.05, y=480)

    # 25 — la fatigue, le stress, une période difficile peuvent modifier un comportement
    sh = S.shot("La fatigue", "office", mood="dark", cam="medium", trans="fade", power=0.6)
    sh.cam(push=0.05)
    a = sh.put(her, x=40, d=-1, pose="sit_type", emo="tired")
    a.loop("type")
    tw = [sh.t("fatigue"), sh.t("stress"), sh.t("période")]
    sh.ui("list", "ÇA PEUT AUSSI ÊTRE", ["LA FATIGUE", "LE STRESS", "UNE PÉRIODE DIFFICILE"], at=0.0, times=tw,
          ranks=False, y=220, w=700)
    a.emo("stressed", at="stress").pose("sit_hands_face", at="période", dur=0.4)
    sh.fx("cloud", on=a, at="difficile", w=360, rain=0.5, dy=-260)

    # 25b — peuvent aussi modifier un comportement
    sh = S.shot("peuvent", "void", mood="blue", cam="face", trans="cut", spot=False, halo_y=-300)
    a = sh.put(her, x=0, d=1, pose="bust", emo="tired")
    sh.cam(on=a, push=0.06, zoom=2.8, fy=0, ay=1430, reflect=False)
    a.emo("blank", at="comportement")
    sh.ui("label", "COMPORTEMENT MODIFIÉ", at="modifier", y=360)

    # 26 — un signe isolé ne révèle pas les sentiments de quelqu'un
    sh = S.shot("Un signe isolé", "stage", cam="medium", trans="fade", spot_x=0, doors=(-640, 560))
    sh.cam(push=0.06)
    a = sh.put(her, x=0, d=1, pose="stand", emo="calm")
    sh.ui("card", "UN SIGNE ISOLÉ", "≠ SES SENTIMENTS", at="isolé", y=290, size=58, dot=False, value_color="red")
    sh.fx("heart", on=a, at="sentiments", size=70, dy=-120)

    # 27 — observe plutôt ce qui se répète
    sh = S.shot("Observe", "living", mood="neutral", cam="medium", trans="cut", lamp="floor", power=0.7, window_x=330)
    sh.cam(push=0.06)
    b = sh.put(him, x=-200, d=1, pose="chin", emo="thinking")
    a = sh.put(her, x=180, d=-1, pose="sit_phone", emo="blank")
    a.loop("scroll")
    sh.ui("counter", "FOIS CETTE SEMAINE", [1, 2, 3, 4], at=0.0,
          times=[sh.t("Observe"), sh.t("plutôt"), sh.t("qui"), sh.t("répète")], y=250)

    # 28 — puis parle franchement
    sh = S.shot("puis parle", "living", mood="warm", cam="medium_close", trans="cut", lamp="floor", power=0.9, window_x=330)
    sh.cam(push=0.05)
    b = sh.put(him, x=-185, d=1, pose="sit_point", emo="calm")
    a = sh.put(her, x=175, d=-1, pose="sit", emo="surprised")
    sh.bubble(b, "Il faut qu'on parle.", at="parle", dy=-10)
    a.emo("calm", at="franchement")

    # 29 — tu mérites une relation où tu n'as pas à deviner ta place
    sh = S.shot("Tu mérites", "stage", mood="warm", cam="medium", trans="fade", spot_x=0, doors=(-640, 560))
    sh.cam(push=0.07)
    b = sh.put(him, x=0, d=1, pose="hold_chest", emo="calm")
    sh.ui("label", "TU MÉRITES MIEUX", at="mérites", y=470)
    b.emo("hopeful", at="relation")

    # 29b — où tu n'as pas à deviner constamment quelle place tu occupes
    sh = S.shot("où tu", "living", mood="warm", cam="medium", trans="cut", lamp="floor", power=0.9, window_x=330)
    sh.cam(push=0.06)
    b = sh.put(him, x=-185, d=1, pose="sit_relaxed", emo="calm")
    a = sh.put(her, x=175, d=-1, pose="sit_lean", emo="content")
    b.emote("?", at="deviner", dur=0.7)
    a.pose("hold_hand", at="place", dur=0.35).emo("love", at="place")
    b.pose("hold_hand", at="place", dur=0.35).emo("love", at="place")
    sh.fx("hearts", on=b, at="occupes", dy=-60)

    # 30 — partage-le
    sh = S.shot("Partage-le", "living", mood="warm", cam="wide", trans="cut", lamp="floor", power=0.9, window_x=330)
    sh.cam(push=0.04)
    sh.ui("share", "ENVOYER À", ["Léa", "Thomas", "Maman"], pick=1, pick_at=0.4, at=0.0, y=180)
    b = sh.put(him, x=-150, d=1, pose="sit_relaxed", emo="content")
