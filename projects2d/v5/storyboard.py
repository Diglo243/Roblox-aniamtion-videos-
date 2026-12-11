"""« Cinq signes qu'un homme prend peu à peu ses distances » — voix Lucie (ElevenLabs).

Lui = celui qui se désengage ; elle = « tu » (la spectatrice). Mêmes personnages toute la vidéo.
Chaque plan commence sur le mot cité ; chaque action / apparition est calée sur le mot qui la nomme.
"""


def build(S):
    him = S.char("lui", "m")
    her = S.char("elle", "f")
    psy = S.figure("psy", "m", height=400, accessory=["glasses"])
    S.music["on"] = False  # pas de musique de fond (voix + bruitages), comme les vidéos précédentes
    S.title("PSYCHOLOGIE", "IL PREND", "SES DISTANCES ?", until=5.5)
    S.emphasize("cinq", "distances", "relation", "dispute", "détails", "journée", "curiosité", "réseaux",
                "mécanique", "désaccords", "danger", "désengager", "projets", "avenir", "distant", "proximité",
                "rien", "franchement", "réciproques")

    # 1 — hook : elle tend la main, il s'éloigne, le fil se tend
    sh = S.shot(None, "stage", cam="medium", spot_x=0, doors=(-640, 560))
    sh.cam(push=0.06)
    a = sh.put(her, x=-170, d=1, pose="reach", emo="hopeful", aF=60, eF=15)
    b = sh.put(him, x=160, d=-1, pose="stand", emo="neutral")
    sh.fx("thread", a=a, b=b, at=0.1, tense_at="peu")
    b.turn(1, at="peu").move(250, at="peu", dur=0.8).move(330, at="distances", dur=0.5).emo("cold", at="distances")
    a.emo("worried", at="distances")

    # 2 — avant de mettre fin à la relation : le fil casse
    sh = S.shot("avant de mettre", "stage", cam="medium_close", trans="cut", spot_x=0, doors=(-640, 560))
    sh.cam(push=0.05, punch=["fin"])
    a = sh.put(her, x=-200, d=1, pose="reach", emo="worried", aF=60, eF=15)
    b = sh.put(him, x=230, d=1, pose="stand", emo="cold")
    sh.fx("thread", a=a, b=b, at=0.0, tension=1.0, break_at="fin")
    a.pose("sad", at=("fin", 0.3), dur=0.4).emo("hurt", at=("fin", 0.3))
    sh.sfx("thud", at="fin", gain=0.6)

    # 3 — le changement ne commence pas toujours par une dispute
    sh = S.shot("Le changement", "living", mood="neutral", cam="medium", trans="black", lamp="floor", power=0.8, window_x=330)
    sh.cam(push=0.05)
    a = sh.put(her, x=-185, d=1, pose="sit_relaxed", emo="content")
    b = sh.put(him, x=175, d=-1, pose="sit_relaxed", emo="neutral")
    sh.ui("card", "ÇA NE COMMENCE PAS PAR", "UNE DISPUTE", at="commence", y=300, size=58, dot=False, strike_at=1.3)

    # 4 — il apparaît dans de petits détails qui méritent ton attention
    sh = S.shot("Il apparaît", "living", mood="neutral", cam="medium_close", trans="cut", lamp="floor", power=0.75, window_x=330)
    b = sh.put(him, x=175, d=-1, pose="sit_phone", emo="neutral")
    a = sh.put(her, x=-185, d=1, pose="sit_relaxed", emo="content")
    sh.cam(on=b, push=0.06, dx=-120)
    b.loop("scroll", at="détails")
    a.turn(1, at="petits").emo("thinking", at="détails")
    a.emote("!", at="attention", dur=0.9)
    sh.ui("label", "PETITS DÉTAILS", at="détails", y=440)

    # 5 — premier signe : il ne s'intéresse plus à ta journée
    sh = S.shot("Premier signe", "living", mood="blue", cam="medium", trans="black", lamp="floor", power=0.5, window_x=330)
    sh.cam(push=0.05)
    sh.ui("card", "PREMIER SIGNE", "TA JOURNÉE", at="signe", y=290, size=58, dot=False, value_color="red")
    a = sh.put(her, x=-185, d=1, pose="sit_point", emo="happy")
    b = sh.put(him, x=175, d=-1, pose="sit_phone", emo="bored")
    a.loop("gesture").talk(at="s'intéresse")
    b.loop("scroll")

    sh = S.shot("il ne s'intéresse", "living", mood="blue", cam="close", trans="cut", lamp="floor", power=0.45, window_x=330)
    b = sh.put(him, x=175, d=-1, pose="sit_phone", emo="bored")
    sh.cam(on=b, push=0.06, ay=900)
    b.loop("scroll")
    b.emote("zzz", at="journée", dur=1.0)

    # 6 — avant, il posait des questions et relançait la conversation (souvenir chaud)
    sh = S.shot("Avant, il posait", "living", mood="warm", cam="medium", trans="fade", tint="past", window_x=330)
    sh.cam(push=0.05)
    sh.ui("pill", "AVANT", at=0.05, y=330)
    a = sh.put(her, x=-185, d=1, pose="sit_point", emo="joy")
    b = sh.put(him, x=175, d=-1, pose="sit_lean", emo="happy")
    sh.bubble(b, "Et ta journée ?", at="questions", until="relançait", dy=-10)
    a.loop("gesture", at="relançait").talk(at="relançait")
    b.loop("nod", at="conversation")
    sh.fx("hearts", on=a, at="conversation", dy=-60)

    # 7 — maintenant, ses réponses sont courtes, polies…
    sh = S.shot("Maintenant", "living", mood="blue", cam="medium_close", trans="black", lamp="floor", power=0.45, window_x=330)
    b = sh.put(him, x=175, d=-1, pose="sit_phone", emo="bored")
    a = sh.put(her, x=-185, d=1, pose="sit_point", emo="hopeful")
    sh.cam(on=b, push=0.06, dx=-100)
    b.loop("scroll")
    sh.bubble(b, "Ok.", at="courtes", until="polies", dy=-10, style="dark")
    sh.bubble(b, "Cool.", at="polies", dy=-10, style="dark")

    # 8 — …mais sans curiosité (jauge sur son visage)
    sh = S.shot("mais sans curiosité", "void", mood="blue", cam="face", trans="cut", spot=False, halo_y=-300)
    b = sh.put(him, x=0, d=1, pose="bust", emo="bored")
    sh.cam(on=b, push=0.06, zoom=2.6, fy=0, ay=1430, reflect=False)
    sh.ui("gauge", "CURIOSITÉ", 0.85, 0.07, at="curiosité", move_t=(0.2, 0.9), y=230, red_at=True)
    b.emo("blank", at="curiosité")

    # 9 — deuxième signe : ses habitudes sur les réseaux changent
    sh = S.shot("Deuxième signe", "stage", cam="medium", trans="black", spot_x=0, doors=(-640, 560))
    sh.cam(push=0.05)
    sh.ui("card", "DEUXIÈME SIGNE", "LES RÉSEAUX", at="signe", y=290, size=58, dot=False, value_color="red")
    b = sh.put(him, x=0, d=1, pose="phone", emo="neutral")

    sh = S.shot("ses habitudes", "stage", cam="medium_close", trans="cut", spot_x=0, doors=(-640, 560))
    b = sh.put(him, x=0, d=1, pose="phone", emo="neutral")
    sh.cam(on=b, push=0.06)
    b.loop("scroll", at="réseaux")
    sh.fx("buzz", on=b, at="changent")

    # 10 — il regarde encore tes stories…
    sh = S.shot("Il regarde", "living", mood="blue", cam="medium", trans="cut", lamp="floor", power=0.45, window_x=330)
    sh.cam(push=0.05)
    a = sh.put(her, x=0, d=1, pose="sit_phone", emo="hopeful")
    sh.ui("notification", "Instagram", "Il a vu ta story", at="stories", y=260)
    a.emo("happy", at="stories")

    # 11 — mais ne réagit presque plus, ne partage plus de vidéos (compteur)
    sh = S.shot("mais ne réagit", "living", mood="blue", cam="medium_close", trans="cut", lamp="floor", power=0.4, window_x=330)
    a = sh.put(her, x=0, d=1, pose="sit_phone", emo="worried")
    sh.cam(on=a, push=0.05)
    sh.ui("counter", "RÉACTIONS", [12, 4, 1], at=0.0, times=[sh.t("réagit"), sh.t("partage"), sh.t("vidéos")], y=250)
    a.emo("sad", at="vidéos")

    # 12 — et prend rarement l'initiative de t'écrire (conversation à sens unique)
    sh = S.shot("et prend rarement", "living", mood="blue", cam="medium", trans="cut", lamp="floor", power=0.4, window_x=330)
    sh.cam(push=0.04, on=60.0)
    a = sh.put(her, x=-260, d=1, pose="sit_phone", emo="sad")
    sh.ui("phone", "Lui", [(0.1, "me", "Coucou !", "white"), (0.7, "me", "Tu fais quoi ce soir ?", "white"),
                            (1.3, "me", "?", "white")], at="rarement", y=230, w=500, h=860, status="vu", x=740)

    # 13 — sa présence devient mécanique
    sh = S.shot("Sa présence", "living", mood="blue", cam="wide", trans="fade", lamp="floor", power=0.45, window_x=330)
    sh.cam(push=0.05)
    a = sh.put(her, x=-185, d=1, pose="sit_point", emo="hopeful")
    b = sh.put(him, x=175, d=-1, pose="sit", emo="blank")
    a.loop("gesture").talk()
    b.loop("nod", at="devient")
    sh.ui("label", "MÉCANIQUE", at="mécanique", y=480)

    # 14 — troisième signe : il ne cherche plus à résoudre les désaccords
    sh = S.shot("Troisième signe", "stage", cam="medium", trans="black", spot_x=0, doors=(-640, 560))
    sh.cam(push=0.05)
    sh.ui("card", "TROISIÈME SIGNE", "LES DÉSACCORDS", at="signe", y=290, size=58, dot=False, value_color="red")
    a = sh.put(her, x=-180, d=1, pose="offer", emo="worried")
    b = sh.put(him, x=170, d=-1, pose="arms_crossed", emo="bored")

    sh = S.shot("il ne cherche", "stage", cam="medium_close", trans="cut", spot_x=0, doors=(-640, 560))
    sh.cam(push=0.06)
    a = sh.put(her, x=-150, d=1, pose="offer", emo="worried")
    b = sh.put(him, x=150, d=-1, pose="arms_crossed", emo="bored")
    sh.fx("scribble", x=0, y=-620, at="désaccords", size=80)
    b.turn(1, at="résoudre")

    # 15 — un couple peut traverser des conflits sans être en danger
    sh = S.shot("Un couple", "living", mood="warm", cam="medium", trans="fade", lamp="floor", power=0.9, window_x=330)
    sh.cam(push=0.05)
    a = sh.put(her, x=-170, d=1, pose="point", emo="annoyed")
    b = sh.put(him, x=170, d=-1, pose="hands_hips", emo="annoyed")
    a.loop("gesture", at="conflits")
    a.pose("hold_hand", at="danger", dur=0.35).emo("content", at="danger")
    b.pose("hold_hand", at="danger", dur=0.35).emo("content", at="danger")
    sh.fx("heart", between=(a, b), at="danger", size=60)

    # 16 — mais si chaque discussion se termine par « comme tu veux »…
    sh = S.shot("Mais si chaque", "living", mood="blue", cam="medium", trans="cut", lamp="floor", power=0.45, window_x=330)
    sh.cam(push=0.06)
    a = sh.put(her, x=-185, d=1, pose="stand", emo="worried")
    b = sh.put(him, x=175, d=-1, pose="sit_phone", emo="bored")
    a.loop("gesture").talk(until="comme")
    b.loop("scroll")
    sh.bubble(b, "Comme tu veux.", at="comme", dy=-10, style="dark")
    b.pose("shrug", at="comme", dur=0.3)

    # 17 — …ou « tu as raison », sans véritable échange
    sh = S.shot("ou", "living", mood="blue", cam="close", trans="cut", lamp="floor", power=0.4, window_x=330)
    b = sh.put(him, x=175, d=-1, pose="sit_phone", emo="bored")
    sh.cam(on=b, push=0.06, ay=900)
    b.loop("scroll")
    sh.bubble(b, "Tu as raison.", at="raison", dy=-10, style="dark")
    b.emo("blank", at="véritable")

    # 18 — il est peut-être en train de se désengager
    sh = S.shot("il est peut-être", "stage", cam="medium", trans="cut", spot_x=0, doors=(-640, 560))
    sh.cam(push=0.06)
    a = sh.put(her, x=-170, d=1, pose="sad", emo="worried")
    b = sh.put(him, x=120, d=1, pose="stand", emo="cold")
    b.move(420, at="train", dur=1.0).fade(0.35, at="désengager", dur=0.5)
    sh.ui("label", "DÉSENGAGEMENT", at="désengager", y=480)

    # 19 — quatrième signe : il ne t'inclut plus dans ses projets
    sh = S.shot("Quatrième signe", "stage", cam="medium", trans="black", spot_x=0, doors=(-640, 560))
    sh.cam(push=0.05)
    sh.ui("card", "QUATRIÈME SIGNE", "SES PROJETS", at="signe", y=290, size=58, dot=False, value_color="red")
    b = sh.put(him, x=160, d=-1, pose="stand", emo="neutral")
    a = sh.put(her, x=-170, d=1, pose="stand", emo="confused")

    sh = S.shot("il ne t'inclut", "stage", cam="medium_close", trans="cut", spot_x=0, doors=(-640, 560))
    sh.cam(push=0.06)
    b = sh.put(him, x=150, d=-1, pose="stand", emo="neutral")
    a = sh.put(her, x=-150, d=1, pose="stand", emo="confused")
    a.fade(0.3, at="t'inclut", dur=0.8)
    b.turn(1, at="projets")

    # 20 — les « on pourrait partir ensemble »…
    sh = S.shot("Les", "terrace", mood="warm", cam="medium", trans="fade", tint="past", bulbs=6)
    sh.cam(push=0.05)
    sh.ui("pill", "AVANT", at=0.05, y=330)
    b = sh.put(him, x=170, d=-1, pose="offer", emo="joy")
    a = sh.put(her, x=-170, d=1, pose="stand", emo="joy")
    sh.bubble(b, "On pourrait partir ensemble !", at="pourrait", dy=-10)
    a.pose("cheer", at="ensemble", dur=0.3)

    # 21 — …deviennent des « je verrai »
    sh = S.shot("deviennent des", "living", mood="blue", cam="medium", trans="cut", lamp="floor", power=0.45, window_x=330)
    sh.cam(push=0.06)
    a = sh.put(her, x=-185, d=1, pose="offer", emo="hopeful")
    b = sh.put(him, x=175, d=-1, pose="sit_phone", emo="bored")
    b.loop("scroll")
    sh.bubble(b, "Je verrai.", at="verrai", dy=-10, style="dark")
    a.pose("sad", at=("verrai", 0.4), dur=0.4).emo("hurt", at=("verrai", 0.4))

    # 22 — il organise son temps sans penser à vous deux
    sh = S.shot("Il organise", "office", mood="neutral", cam="medium", trans="cut", power=0.8)
    sh.cam(push=0.05)
    b = sh.put(him, x=40, d=-1, pose="sit_type", emo="focused")
    b.loop("type")
    a = sh.put(her, x=-430, d=1, pose="stand", emo="sad", alpha=0.45)
    sh.ui("calendar", "SON PLANNING", ["LUN", "MAR", "MER", "JEU", "VEN"], at="temps", y=230, step=0.25)
    a.emote("?", at="deux", dur=0.9)

    # 23 — et tu as l'impression de ne plus avoir de place dans son avenir
    sh = S.shot("et tu as", "void", mood="blue", cam="face", trans="cut", spot=False, halo_y=-300)
    a = sh.put(her, x=0, d=1, pose="bust", emo="sad")
    sh.cam(on=a, push=0.06, zoom=2.8, fy=0, ay=1430, reflect=False)
    sh.ui("card", "TA PLACE", "DANS SON AVENIR", at="place", y=250, size=54, dot=False, strike_at=0.5)
    a.emo("hurt", at="avenir")

    # 24 — cinquième signe : après un moment tendre, il redevient distant
    sh = S.shot("Cinquième signe", "living", mood="warm", cam="medium", trans="black", lamp="floor", power=0.85, window_x=330)
    sh.cam(push=0.05)
    sh.ui("card", "CINQUIÈME SIGNE", "LE CHAUD-FROID", at="signe", y=290, size=58, dot=False, value_color="red")
    a = sh.put(her, x=-120, d=1, pose="hug", emo="love")
    b = sh.put(him, x=110, d=-1, pose="hug", emo="love")
    sh.fx("hearts", on=a, at="tendre", dy=-60)

    sh = S.shot("il redevient", "living", mood="blue", cam="medium", trans="cut", lamp="floor", power=0.5, window_x=330)
    sh.cam(push=0.06)
    a = sh.put(her, x=-120, d=1, pose="hug", emo="love")
    b = sh.put(him, x=110, d=-1, pose="hug", emo="love")
    b.pose("stand", at=0.05, dur=0.3).emo("cold", at=0.05).move(330, at=0.1, dur=0.7)
    a.pose("reach", at="distant", dur=0.3, aF=60, eF=10).emo("hurt", at="distant")

    # 25 — il peut être affectueux, puis se refermer
    sh = S.shot("Il peut être", "living", mood="warm", cam="medium_close", trans="cut", lamp="floor", power=0.85, window_x=330)
    sh.cam(push=0.05)
    a = sh.put(her, x=-110, d=1, pose="sit", emo="content")
    b = sh.put(him, x=110, d=-1, pose="sit_lean", emo="love")
    b.pose("hug", at="affectueux", dur=0.3)
    a.pose("hug", at="affectueux", dur=0.3).emo("love", at="affectueux")
    b.pose("sit", at="refermer", dur=0.3).emo("cold", at="refermer").turn(1, at="refermer")
    a.emo("confused", at=("refermer", 0.3))

    # 26 — reprendre son téléphone et éviter toute proximité
    sh = S.shot("reprendre", "living", mood="blue", cam="medium", trans="cut", lamp="floor", power=0.45, window_x=330)
    sh.cam(push=0.06)
    a = sh.put(her, x=-140, d=1, pose="sit", emo="hopeful")
    b = sh.put(him, x=120, d=-1, pose="sit_phone", emo="bored")
    b.loop("scroll")
    a.pose("reach", at="éviter", dur=0.3, aF=60, eF=10).move(-60, at="éviter", dur=0.4)
    b.move(260, at="proximité", dur=0.4, gait="slide")
    a.pose("sad", at=("proximité", 0.4), dur=0.4).emo("hurt", at=("proximité", 0.4))

    # 27 — attention, un signe isolé ne prouve rien
    sh = S.shot("Attention", "void", mood="red", cam="medium", trans="flash", spot_x=0, halo_x=0)
    sh.cam(push=0.08, punch=["Attention"])
    p = sh.put(psy, x=0, d=1, pose="point_up", emo="focused")
    p.emote("!", at=0.05, dur=0.6)
    sh.ui("label", "ATTENTION", at=0.05, y=480)

    sh = S.shot("un signe isolé", "stage", cam="medium", trans="cut", spot_x=0, doors=(-640, 560))
    sh.cam(push=0.06)
    b = sh.put(him, x=0, d=1, pose="phone", emo="neutral")
    sh.ui("card", "UN SIGNE ISOLÉ", "NE PROUVE RIEN", at="isolé", y=290, size=58, dot=False, value_color="red")

    # 28 — mais si plusieurs changements s'installent (compteur)
    sh = S.shot("Mais si plusieurs", "living", mood="neutral", cam="medium", trans="cut", lamp="floor", power=0.7, window_x=330)
    sh.cam(push=0.06)
    a = sh.put(her, x=-185, d=1, pose="chin", emo="thinking")
    b = sh.put(him, x=175, d=-1, pose="sit_phone", emo="bored")
    b.loop("scroll")
    sh.ui("counter", "SIGNES", [1, 2, 3, 4, 5], at=0.0,
          times=[sh.t("Mais"), sh.t("si"), sh.t("plusieurs"), sh.t("changements"), sh.t("s'installent")], y=250)
    a.emo("worried", at="s'installent")

    # 29 — parle-lui franchement
    sh = S.shot("parle-lui", "living", mood="warm", cam="medium_close", trans="cut", lamp="floor", power=0.9, window_x=330)
    sh.cam(push=0.05)
    a = sh.put(her, x=-185, d=1, pose="sit_point", emo="calm")
    b = sh.put(him, x=175, d=-1, pose="sit", emo="surprised")
    sh.bubble(a, "Il faut qu'on parle.", at="parle-lui", dy=-10)
    b.emo("calm", at="franchement")

    # 30 — tu mérites une relation où les efforts sont réciproques (balance)
    sh = S.shot("Tu mérites", "stage", mood="warm", cam="medium", trans="fade", spot_x=0, doors=(-640, 560))
    sh.cam(push=0.06)
    a = sh.put(her, x=-150, d=1, pose="hold_chest", emo="calm")
    b = sh.put(him, x=170, d=-1, pose="stand", emo="calm")
    sh.ui("balance", "TES EFFORTS", "SES EFFORTS", 14.0, 0.0, at="efforts", y=300, move=(0.2, 1.0))
    a.emo("hopeful", at="réciproques")
    b.pose("offer", at="réciproques", dur=0.3)

    # 31 — lequel de ces signes t'interpelle le plus ?
    sh = S.shot("Lequel", "stage", cam="medium", trans="cut", spot_x=0, doors=(-640, 560))
    sh.cam(push=0.04)
    sh.ui("list", "QUEL SIGNE ?", ["TA JOURNÉE", "LES RÉSEAUX", "LES DÉSACCORDS", "SES PROJETS", "LE CHAUD-FROID"],
          at=0.0, y=160, w=620)
    a = sh.put(her, x=0, d=1, pose="chin", emo="thinking")
    a.emote("?", at="t'interpelle", dur=1.2)
