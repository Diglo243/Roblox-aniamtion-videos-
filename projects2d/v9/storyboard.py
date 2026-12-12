"""« Les couples qui se taquinent durent plus longtemps » — voix Lucie (ElevenLabs).

Elle et lui = le couple qui se taquine (mêmes personnages toute la vidéo). « Tu » à la fin = elle.
Chaque plan commence sur le mot cité ; chaque action / apparition est calée sur le mot qui la nomme.
"""


def build(S):
    him = S.char("lui", "m")
    her = S.char("elle", "f")
    psy = S.figure("psy", "m", height=400, accessory=["glasses"])
    friend = S.figure("amie", "f", height=400)
    S.music["on"] = False  # pas de musique de fond (voix + bruitages)
    S.title("PSYCHOLOGIE", "LES COUPLES", "QUI SE TAQUINENT", until=2.5)
    S.emphasize("taquinent", "longtemps", "vieux", "garer", "frite", "sérieuse", "chamailler", "complicité",
                "bienveillantes", "sourire", "blesser", "fonctionne", "sécurité", "attaque", "blague", "joie",
                "proximité", "satisfaction", "limite", "rient", "l'humour", "soin")

    # 1 — hook : un couple qui se taquine
    sh = S.shot(None, "living", mood="warm", cam="medium", lamp="floor", power=0.9, window_x=330)
    sh.cam(push=0.06)
    a = sh.put(her, x=-170, d=1, pose="point", emo="mischief")
    b = sh.put(him, x=170, d=-1, pose="hands_hips", emo="smug")
    a.loop("laugh", at="taquinent")
    b.loop("laugh", at=("taquinent", 0.3))

    # 2 — sont souvent ceux qui durent le plus longtemps (compteur d'années)
    sh = S.shot("le plus sont", "terrace", mood="warm", cam="medium", trans="cut", bulbs=6)
    sh.cam(push=0.05)
    a = sh.put(her, x=-120, d=1, pose="hug", emo="love")
    b = sh.put(him, x=110, d=-1, pose="hug", emo="love")
    sh.ui("counter", "ANNÉES ENSEMBLE", [1, 10, 30], at=0.0, times=[sh.t("souvent"), sh.t("durent"), sh.t("longtemps")], y=250)
    sh.fx("hearts", on=a, at="longtemps", dy=-60)

    # 3 — elle le traite de vieux…
    sh = S.shot("Elle le traite", "living", mood="warm", cam="medium", trans="black", lamp="floor", power=0.8, window_x=330)
    sh.cam(push=0.06)
    a = sh.put(her, x=-185, d=1, pose="point", emo="mischief")
    b = sh.put(him, x=175, d=-1, pose="sit_relaxed", emo="tired")
    sh.bubble(a, "T'es vieux !", at="vieux", dy=-10)
    a.loop("laugh", at=("vieux", 0.4))

    # 4 — …parce qu'il s'endort à 21 heures
    sh = S.shot("parce qu'il", "living", mood="blue", cam="close", trans="cut", lamp="floor", power=0.5, window_x=330)
    b = sh.put(him, x=175, d=-1, pose="sit_relaxed", emo="tired")
    sh.cam(on=b, push=0.06, ay=900)
    sh.ui("clock", "20:58", "21:00", 0.5, at="s'endort", y=300)
    b.emo("sleep", at="s'endort").emote("zzz", at="21", dur=1.2)

    # 5 — lui raconte à tout le monde…
    sh = S.shot("Lui raconte", "restaurant", mood="warm", cam="medium", trans="cut", table=False)
    sh.cam(push=0.05, on=0.0)
    b = sh.put(him, x=-140, d=1, pose="point", emo="mischief")
    f = sh.put(friend, x=200, d=-1, pose="stand", emo="happy")
    b.loop("gesture").talk(at="raconte")
    f.loop("laugh", at="monde")

    # 6 — …qu'elle est incapable de se garer correctement
    sh = S.shot("qu'elle est incapable", "street", mood="neutral", cam="medium_close", trans="cut")
    sh.cam(push=0.06)
    a = sh.put(her, x=-150, d=1, pose="hands_hips", emo="annoyed")
    b = sh.put(him, x=160, d=-1, pose="point", emo="smug")
    sh.bubble(b, "Elle ne sait pas se garer !", at="incapable", dy=-10)
    a.emote("anger", at="correctement", dur=0.9)

    # 7 — et ils peuvent même se disputer pour la dernière frite
    sh = S.shot("Et ils peuvent", "restaurant", mood="warm", cam="medium", trans="cut")
    sh.cam(push=0.05)
    a = sh.put(her, x=-200, d=1, pose="sit_eat", emo="suspicious")
    b = sh.put(him, x=200, d=-1, pose="sit_eat", emo="suspicious")
    b.hold("fries", at="disputer")

    sh = S.shot("la dernière frite", "void", mood="warm", cam="medium_close", trans="cut", spot_x=0, halo_x=0)
    b = sh.put(him, x=0, d=1, pose="offer", emo="smug")
    sh.cam(on=b, push=0.08, punch=["frite"])
    b.hold("fries", at=0.0)
    sh.ui("label", "LA DERNIÈRE FRITE", at="frite", y=480)

    # 8 — comme s'il s'agissait d'une affaire extrêmement sérieuse
    sh = S.shot("comme s'il", "stage", mood="red", cam="medium", trans="cut", spot_x=0, doors=(-640, 560))
    sh.cam(push=0.07, shake=[("sérieuse", 1.0, 0.4)])
    a = sh.put(her, x=-170, d=1, pose="accuse", emo="angry")
    b = sh.put(him, x=170, d=-1, pose="fists", emo="angry")
    b.hold("fries", at=0.0)
    sh.ui("card", "AFFAIRE", "EXTRÊMEMENT SÉRIEUSE", at="affaire", y=290, size=56, dot=False, value_color="red")

    # 9 — de l'extérieur, on pourrait croire…
    sh = S.shot("De l'extérieur", "living", mood="neutral", cam="wide", trans="black", lamp="floor", power=0.75, window_x=330)
    sh.cam(push=0.05)
    f = sh.put(friend, x=-380, d=1, pose="chin", emo="confused")
    a = sh.put(her, x=60, d=1, pose="point", emo="annoyed")
    b = sh.put(him, x=320, d=-1, pose="hands_hips", emo="annoyed")
    a.loop("gesture")
    f.emote("?", at="croire", dur=1.0)

    # 10 — …qu'ils passent leur temps à se chamailler
    sh = S.shot("passent leur", "living", mood="neutral", cam="medium_close", trans="cut", lamp="floor", power=0.75, window_x=330)
    sh.cam(push=0.06)
    a = sh.put(her, x=-150, d=1, pose="accuse", emo="annoyed")
    b = sh.put(him, x=150, d=-1, pose="point", emo="annoyed")
    a.loop("angry", at="temps")
    b.loop("angry", at=("temps", 0.2))
    sh.fx("scribble", x=0, y=-640, at="chamailler", size=80)

    # 11 — pourtant, selon la psychologie…
    sh = S.shot("Pourtant", "void", mood="neutral", cam="medium", trans="cut", spot_x=0, halo_x=0)
    sh.cam(push=0.07)
    p = sh.put(psy, x=0, d=1, pose="point_up", emo="focused")
    sh.ui("pill", "PSYCHOLOGIE", at="psychologie", y=330)

    # 12 — ce comportement peut être un signe de complicité
    sh = S.shot("ce comportement", "living", mood="warm", cam="medium", trans="cut", lamp="floor", power=0.9, window_x=330)
    sh.cam(push=0.05)
    a = sh.put(her, x=-170, d=1, pose="point", emo="mischief")
    b = sh.put(him, x=170, d=-1, pose="hands_hips", emo="smug")
    sh.ui("card", "UN SIGNE DE", "COMPLICITÉ", at="signe", y=290, size=58, dot=False, value_color="red")
    a.emo("laugh", at="complicité").loop("laugh", at="complicité")
    b.emo("laugh", at="complicité")

    # 13 — dans une relation amoureuse
    sh = S.shot("dans une relation", "terrace", mood="warm", cam="medium_close", trans="cut", bulbs=6)
    sh.cam(push=0.05)
    a = sh.put(her, x=-120, d=1, pose="hug", emo="love")
    b = sh.put(him, x=110, d=-1, pose="hug", emo="love")
    sh.fx("hearts", on=a, at="amoureuse", dy=-60)

    # 14 — les psychologues parlent de taquineries bienveillantes
    sh = S.shot("Les psychologues", "stage", cam="medium", trans="black", spot_x=0, doors=(-640, 560))
    sh.cam(push=0.05)
    p = sh.put(psy, x=0, d=1, pose="offer", emo="calm")
    sh.ui("card", "TAQUINERIES", "BIENVEILLANTES", at="taquineries", y=290, size=58, dot=False, value_color="red")

    # 15 — cette petite provocation accompagnée d'un sourire
    sh = S.shot("C'est cette", "living", mood="warm", cam="medium_close", trans="cut", lamp="floor", power=0.9, window_x=330)
    sh.cam(push=0.06)
    a = sh.put(her, x=-150, d=1, pose="point", emo="mischief")
    b = sh.put(him, x=150, d=-1, pose="stand", emo="neutral")
    a.move(-90, at="provocation", dur=0.3)
    b.emo("smug", at="sourire")
    a.emo("happy", at="sourire")

    # 16 — qui permet de rire ensemble sans chercher à blesser l'autre
    sh = S.shot("qui permet", "living", mood="warm", cam="medium", trans="cut", lamp="floor", power=0.9, window_x=330)
    sh.cam(push=0.05)
    a = sh.put(her, x=-150, d=1, pose="stand", emo="laugh")
    b = sh.put(him, x=150, d=-1, pose="stand", emo="laugh")
    a.loop("laugh", at="rire")
    b.loop("laugh", at="rire")
    sh.fx("hearts", on=a, at="ensemble", dy=-60)
    sh.fx("heart", between=(a, b), at="blesser", size=60)

    # 17 — et voici pourquoi cela fonctionne
    sh = S.shot("Et voici", "void", mood="red", cam="face", trans="flash", spot=False, halo_y=-300)
    a = sh.put(her, x=0, d=1, pose="bust", emo="mischief")
    sh.cam(on=a, push=0.07, zoom=2.7, fy=0, ay=1430, reflect=False, punch=["fonctionne"])
    a.emote("!", at="fonctionne", dur=0.8)

    # 18 — on plaisante de cette manière avec quelqu'un…
    sh = S.shot("On plaisante", "living", mood="warm", cam="medium", trans="cut", lamp="floor", power=0.85, window_x=330)
    sh.cam(push=0.05)
    a = sh.put(her, x=-150, d=1, pose="sit_point", emo="mischief")
    b = sh.put(him, x=150, d=-1, pose="sit_relaxed", emo="laugh")
    a.loop("gesture").talk(at="plaisante")
    b.loop("laugh", at="manière")

    # 19 — …auprès de qui on se sent en sécurité
    sh = S.shot("auprès de qui", "stage", mood="warm", cam="medium", trans="cut", spot_x=0, doors=(-640, 560))
    sh.cam(push=0.06)
    a = sh.put(her, x=-100, d=1, pose="hug", emo="love")
    b = sh.put(him, x=100, d=-1, pose="hug", emo="calm")
    sh.fx("shield", on=a, at="sent", r=340)
    sh.ui("label", "EN SÉCURITÉ", at="sécurité", y=480)

    # 20 — il sait qu'elle ne prendra pas sa remarque comme une attaque
    sh = S.shot("Il sait", "street", mood="neutral", cam="medium", trans="cut")
    sh.cam(push=0.05)
    a = sh.put(her, x=-160, d=1, pose="stand", emo="neutral")
    b = sh.put(him, x=160, d=-1, pose="point", emo="mischief")
    sh.bubble(b, "Pas mal, ton créneau !", at="remarque", dy=-10)
    a.emo("laugh", at="attaque").pose("hands_hips", at="attaque", dur=0.3)

    # 21 — elle sait qu'il ne va pas remettre leur relation en question…
    sh = S.shot("Elle sait", "living", mood="warm", cam="medium", trans="cut", lamp="floor", power=0.85, window_x=330)
    sh.cam(push=0.05)
    a = sh.put(her, x=-185, d=1, pose="point", emo="mischief")
    b = sh.put(him, x=175, d=-1, pose="sit_relaxed", emo="tired")
    sh.bubble(a, "Bonne nuit, papy !", at="sait", dy=-10)
    b.emo("smug", at="remettre")

    # 22 — …pour une simple blague
    sh = S.shot("pour une simple", "living", mood="warm", cam="close", trans="cut", lamp="floor", power=0.85, window_x=330)
    b = sh.put(him, x=175, d=-1, pose="sit_relaxed", emo="laugh")
    sh.cam(on=b, push=0.06, ay=900)
    b.loop("laugh", at="blague")

    # 23 — et chaque fois qu'ils rient ensemble
    sh = S.shot("Et chaque fois", "terrace", mood="warm", cam="medium", trans="black", bulbs=6)
    sh.cam(push=0.05)
    a = sh.put(her, x=-150, d=1, pose="stand", emo="laugh")
    b = sh.put(him, x=150, d=-1, pose="stand", emo="laugh")
    a.loop("laugh", at="rient")
    b.loop("laugh", at="rient")

    # 24 — ils associent progressivement la présence de l'autre…
    sh = S.shot("ils associent", "living", mood="warm", cam="medium_close", trans="cut", lamp="floor", power=0.9, window_x=330)
    sh.cam(push=0.05)
    a = sh.put(her, x=-150, d=1, pose="sit_relaxed", emo="content")
    b = sh.put(him, x=150, d=-1, pose="sit_relaxed", emo="content")
    sh.fx("thread", a=a, b=b, at="associent")
    a.emo("love", at="présence")
    b.emo("love", at="l'autre")

    # 25 — …à un sentiment de joie et de complicité (jauge)
    sh = S.shot("à un sentiment", "void", mood="warm", cam="face", trans="cut", spot=False, halo_y=-300)
    a = sh.put(her, x=0, d=1, pose="bust", emo="content")
    sh.cam(on=a, push=0.06, zoom=2.6, fy=0, ay=1430, reflect=False)
    sh.ui("gauge", "COMPLICITÉ", 0.15, 0.93, at="sentiment", move_t=(0.2, 1.0), y=230)
    a.emo("joy", at="joie")

    # 26 — certaines recherches suggèrent d'ailleurs…
    sh = S.shot("Certaines recherches", "office", mood="neutral", cam="medium", trans="black", power=0.8)
    sh.cam(push=0.05)
    p = sh.put(psy, x=0, d=1, pose="offer", emo="focused")
    p.hold("paper", at=0.0)
    sh.ui("pill", "RECHERCHES", at="recherches", y=330)

    # 27 — …que les couples qui partagent régulièrement des moments de rire
    sh = S.shot("que les couples", "living", mood="warm", cam="medium", trans="cut", lamp="floor", power=0.9, window_x=330)
    sh.cam(push=0.05)
    a = sh.put(her, x=-150, d=1, pose="sit_relaxed", emo="laugh")
    b = sh.put(him, x=150, d=-1, pose="sit_relaxed", emo="laugh")
    a.loop("laugh", at="rire")
    b.loop("laugh", at="rire")

    # 28 — ressentent davantage de proximité et de satisfaction
    sh = S.shot("ressentent", "stage", mood="warm", cam="medium", trans="cut", spot_x=0, doors=(-640, 560))
    sh.cam(push=0.05)
    a = sh.put(her, x=-110, d=1, pose="hug", emo="love")
    b = sh.put(him, x=100, d=-1, pose="hug", emo="love")
    tw = [sh.t("proximité"), sh.t("satisfaction")]
    sh.ui("list", "QUAND ON RIT ENSEMBLE", ["PLUS DE PROXIMITÉ", "PLUS DE SATISFACTION"], at=0.0, times=tw,
          ranks=False, y=230, w=640)

    sh = S.shot("dans leur relation", "stage", mood="warm", cam="close", trans="cut", spot_x=0, doors=(-640, 560))
    a = sh.put(her, x=-110, d=1, pose="hug", emo="love")
    b = sh.put(him, x=100, d=-1, pose="hug", emo="love")
    sh.cam(on=0.0, push=0.05, ay=1000)
    sh.fx("hearts", on=a, at=0.1, dy=-60)

    # 29 — mais attention, il y a une limite
    sh = S.shot("Mais attention", "void", mood="red", cam="medium", trans="flash", spot_x=0, halo_x=0)
    sh.cam(push=0.08, punch=["attention"])
    p = sh.put(psy, x=0, d=1, pose="stop_hand", emo="focused")
    sh.ui("label", "UNE LIMITE", at="limite", y=480)

    # 30 — une taquinerie n'est affectueuse que lorsque les deux personnes en rient
    sh = S.shot("une taquinerie", "living", mood="warm", cam="medium", trans="cut", lamp="floor", power=0.85, window_x=330)
    sh.cam(push=0.05)
    a = sh.put(her, x=-150, d=1, pose="point", emo="mischief")
    b = sh.put(him, x=150, d=-1, pose="stand", emo="smug")
    sh.ui("card", "UNE TAQUINERIE", "AFFECTUEUSE", at="taquinerie", y=290, size=58, dot=False, value_color="red")

    sh = S.shot("lorsque", "living", mood="warm", cam="medium_close", trans="cut", lamp="floor", power=0.85, window_x=330)
    sh.cam(push=0.05)
    a = sh.put(her, x=-150, d=1, pose="stand", emo="laugh")
    b = sh.put(him, x=150, d=-1, pose="stand", emo="laugh")
    a.loop("laugh", at="rient")
    b.loop("laugh", at="rient")
    sh.ui("label", "LES DEUX RIENT", at="deux", y=480)

    # 31 — si l'une souffre pendant que l'autre se moque
    sh = S.shot("Si l'une", "living", mood="blue", cam="medium", trans="black", lamp="floor", power=0.45, window_x=330)
    sh.cam(push=0.06)
    a = sh.put(her, x=-160, d=1, pose="sad", emo="hurt")
    b = sh.put(him, x=160, d=-1, pose="accuse", emo="laugh")
    b.loop("laugh", at="moque")
    a.pose("cry", at="souffre", dur=0.4).emo("cry", at="souffre")

    # 32 — ce n'est plus de l'humour
    sh = S.shot("ce n'est plus", "void", mood="blue", cam="face", trans="cut", spot=False, halo_y=-300)
    a = sh.put(her, x=0, d=1, pose="bust", emo="hurt")
    sh.cam(on=a, push=0.06, zoom=2.8, fy=0, ay=1430, reflect=False)
    sh.ui("card", "CE N'EST PLUS", "DE L'HUMOUR", at=0.0, y=250, size=56, dot=False, value_color="red")

    # 33 — si ton partenaire te taquine tous les jours…
    sh = S.shot("Alors", "living", mood="warm", cam="medium", trans="fade", lamp="floor", power=0.9, window_x=330)
    sh.cam(push=0.05)
    a = sh.put(her, x=-150, d=1, pose="stand", emo="happy")
    b = sh.put(him, x=150, d=-1, pose="point", emo="mischief")
    b.loop("laugh", at="taquine")
    a.emo("smug", at="jours")

    # 34 — …mais garde toujours la dernière frite pour toi
    sh = S.shot("mais garde", "restaurant", mood="warm", cam="medium_close", trans="cut", table=False)
    sh.cam(push=0.06)
    a = sh.put(her, x=-140, d=1, pose="stand", emo="hopeful")
    b = sh.put(him, x=140, d=-1, pose="stand", emo="smug")
    b.hold("fries", at=0.0).pose("give", at="dernière", dur=0.4)
    a.emo("love", at="toi")
    sh.fx("hearts", on=a, at="toi", dy=-60)

    # 35 — prends soin de cette complicité
    sh = S.shot("prends soin", "terrace", mood="warm", cam="medium", trans="cut", bulbs=6)
    sh.cam(push=0.05)
    a = sh.put(her, x=-110, d=1, pose="hug", emo="love")
    b = sh.put(him, x=100, d=-1, pose="hug", emo="love")
    sh.fx("hearts", on=a, at="soin", dy=-60)
    sh.ui("label", "COMPLICITÉ", at="complicité", y=480)
