"""« Fünf Anzeichen, dass er sich distanziert » — version allemande de v5, voix Lucie (ElevenLabs).

Er = der Mann, der sich zurückzieht ; sie = « du » (die Zuschauerin). Mêmes personnages que v5.
Chaque plan commence sur le mot cité ; chaque action / apparition est calée sur le mot (allemand) qui la nomme.
"""


def build(S):
    him = S.char("lui", "m")
    her = S.char("elle", "f")
    psy = S.figure("psy", "m", height=400, accessory=["glasses"])
    S.music["on"] = False  # pas de musique de fond (voix + bruitages)
    S.title("PSYCHOLOGIE", "ER DISTANZIERT", "SICH ?", until=2.2)
    S.emphasize("Fünf", "distanziert", "beendet", "Streit", "Details", "Alltag", "Interesse", "Medien",
                "Gewohnheit", "Konflikte", "Gefahr", "zurückziehen", "Zukunftspläne", "Zukunft", "Nähe",
                "nichts", "offen", "gleichermaßen")

    # 1 — hook : elle tend la main
    sh = S.shot(None, "stage", cam="medium", spot_x=0, doors=(-640, 560))
    sh.cam(push=0.06)
    a = sh.put(her, x=-170, d=1, pose="reach", emo="hopeful", aF=60, eF=15)
    b = sh.put(him, x=160, d=-1, pose="stand", emo="neutral")
    sh.fx("thread", a=a, b=b, at=0.1)

    # 1b — dass ein Mann sich langsam von dir distanziert
    sh = S.shot("dass ein Mann", "stage", cam="medium", trans="cut", spot_x=0, doors=(-640, 560))
    sh.cam(push=0.05)
    a = sh.put(her, x=-170, d=1, pose="reach", emo="hopeful", aF=60, eF=15)
    b = sh.put(him, x=160, d=-1, pose="stand", emo="neutral")
    sh.fx("thread", a=a, b=b, at=0.0, tense_at="langsam")
    b.turn(1, at="langsam").move(250, at="langsam", dur=0.8).move(330, at="distanziert", dur=0.5).emo("cold", at="distanziert")
    a.emo("worried", at="distanziert")

    # 2 — bevor er die Beziehung tatsächlich beendet : le fil casse
    sh = S.shot("bevor er", "stage", cam="medium_close", trans="cut", spot_x=0, doors=(-640, 560))
    sh.cam(push=0.05, punch=["beendet"])
    a = sh.put(her, x=-200, d=1, pose="reach", emo="worried", aF=60, eF=15)
    b = sh.put(him, x=230, d=1, pose="stand", emo="cold")
    sh.fx("thread", a=a, b=b, at=0.0, tension=1.0, break_at="beendet")
    a.pose("sad", at=("beendet", 0.3), dur=0.4).emo("hurt", at=("beendet", 0.3))
    sh.sfx("thud", at="beendet", gain=0.6)

    # 3 — diese Veränderung beginnt nicht immer mit einem Streit
    sh = S.shot("Diese Veränderung", "living", mood="neutral", cam="medium", trans="black", lamp="floor", power=0.8, window_x=330)
    sh.cam(push=0.05)
    a = sh.put(her, x=-185, d=1, pose="sit_relaxed", emo="content")
    b = sh.put(him, x=175, d=-1, pose="sit_relaxed", emo="neutral")
    sh.ui("card", "ES BEGINNT NICHT MIT", "EINEM STREIT", at="beginnt", y=300, size=58, dot=False, strike_at=1.3)

    # 4 — oft zeigt sie sich in kleinen Details
    sh = S.shot("Oft zeigt", "living", mood="neutral", cam="medium_close", trans="cut", lamp="floor", power=0.75, window_x=330)
    b = sh.put(him, x=175, d=-1, pose="sit_phone", emo="neutral")
    a = sh.put(her, x=-185, d=1, pose="sit_relaxed", emo="content")
    sh.cam(on=b, push=0.06, dx=-120)
    b.loop("scroll", at="Details")
    a.turn(1, at="kleinen").emo("thinking", at="Details")
    sh.ui("label", "KLEINE DETAILS", at="Details", y=440)

    sh = S.shot("auf die du", "living", mood="neutral", cam="close", trans="cut", lamp="floor", power=0.75, window_x=330)
    a = sh.put(her, x=-185, d=1, pose="sit_relaxed", emo="thinking")
    sh.cam(on=a, push=0.06, ay=900)
    a.emote("!", at="achten", dur=0.9)

    # 5 — das erste Anzeichen : dein Alltag
    sh = S.shot("Das erste", "living", mood="blue", cam="medium", trans="black", lamp="floor", power=0.5, window_x=330)
    sh.cam(push=0.05)
    sh.ui("card", "DAS ERSTE ANZEICHEN", "DEIN ALLTAG", at="erste", y=290, size=58, dot=False, value_color="red")
    a = sh.put(her, x=-185, d=1, pose="sit_point", emo="happy")
    b = sh.put(him, x=175, d=-1, pose="sit_phone", emo="bored")
    a.loop("gesture").talk(at="Anzeichen")
    b.loop("scroll")

    sh = S.shot("Er interessiert", "living", mood="blue", cam="close", trans="cut", lamp="floor", power=0.45, window_x=330)
    b = sh.put(him, x=175, d=-1, pose="sit_phone", emo="bored")
    sh.cam(on=b, push=0.06, ay=900)
    b.loop("scroll")
    b.emote("zzz", at="Alltag", dur=1.0)

    # 6 — früher stellte er Fragen (souvenir chaud)
    sh = S.shot("Früher stellte", "living", mood="warm", cam="medium", trans="fade", tint="past", window_x=330)
    sh.cam(push=0.05)
    sh.ui("pill", "FRÜHER", at=0.05, y=330)
    a = sh.put(her, x=-185, d=1, pose="sit_point", emo="joy")
    b = sh.put(him, x=175, d=-1, pose="sit_lean", emo="happy")
    sh.bubble(b, "Und wie war dein Tag?", at="Fragen", until="Gespräche", dy=-10)
    a.loop("gesture", at="führte").talk(at="führte")
    b.loop("nod", at="Gespräche")
    sh.fx("hearts", on=a, at="Gespräche", dy=-60)

    # 7 — jetzt sind seine Antworten kurz, höflich
    sh = S.shot("Jetzt sind", "living", mood="blue", cam="medium_close", trans="black", lamp="floor", power=0.45, window_x=330)
    b = sh.put(him, x=175, d=-1, pose="sit_phone", emo="bored")
    a = sh.put(her, x=-185, d=1, pose="sit_point", emo="hopeful")
    sh.cam(on=b, push=0.06, dx=-100)
    b.loop("scroll")
    sh.bubble(b, "Ok.", at="kurz", until="höflich", dy=-10, style="dark")
    sh.bubble(b, "Cool.", at="höflich", dy=-10, style="dark")

    # 8 — aber ohne echtes Interesse (jauge)
    sh = S.shot("aber ohne echtes", "void", mood="blue", cam="face", trans="cut", spot=False, halo_y=-300)
    b = sh.put(him, x=0, d=1, pose="bust", emo="bored")
    sh.cam(on=b, push=0.06, zoom=2.6, fy=0, ay=1430, reflect=False)
    sh.ui("gauge", "INTERESSE", 0.85, 0.07, at="echtes", move_t=(0.2, 0.9), y=230, red_at=True)
    b.emo("blank", at="Interesse")

    # 9 — das zweite Anzeichen : soziale Medien
    sh = S.shot("Das zweite", "stage", cam="medium", trans="black", spot_x=0, doors=(-640, 560))
    sh.cam(push=0.05)
    sh.ui("card", "DAS ZWEITE ANZEICHEN", "SOZIALE MEDIEN", at="zweite", y=290, size=58, dot=False, value_color="red")
    b = sh.put(him, x=0, d=1, pose="phone", emo="neutral")

    sh = S.shot("Sein Verhalten", "stage", cam="medium_close", trans="cut", spot_x=0, doors=(-640, 560))
    b = sh.put(him, x=0, d=1, pose="phone", emo="neutral")
    sh.cam(on=b, push=0.06)
    b.loop("scroll", at="Medien")
    sh.fx("buzz", on=b, at="verändert")

    # 10 — er schaut sich noch deine Storys an
    sh = S.shot("Er schaut", "living", mood="blue", cam="medium", trans="cut", lamp="floor", power=0.45, window_x=330)
    sh.cam(push=0.05)
    a = sh.put(her, x=0, d=1, pose="sit_phone", emo="hopeful")
    sh.ui("notification", "Instagram", "Er hat deine Story gesehen", at="Storys", y=260)
    a.emo("happy", at="Storys")

    # 11 — reagiert aber kaum noch, schickt keine Videos mehr (compteur)
    sh = S.shot("reagiert aber", "living", mood="blue", cam="medium_close", trans="cut", lamp="floor", power=0.4, window_x=330)
    a = sh.put(her, x=0, d=1, pose="sit_phone", emo="worried")
    sh.cam(on=a, push=0.05)
    sh.ui("counter", "REAKTIONEN", [12, 4, 1], at=0.0, times=[sh.t("reagiert"), sh.t("schickt"), sh.t("Videos")], y=250)
    a.emo("sad", at="Videos")

    # 12 — und schreibt dir nur noch selten von sich aus
    sh = S.shot("und schreibt", "living", mood="blue", cam="medium", trans="cut", lamp="floor", power=0.4, window_x=330)
    sh.cam(push=0.04, on=60.0)
    a = sh.put(her, x=-260, d=1, pose="sit_phone", emo="sad")
    sh.ui("phone", "Er", [(0.1, "me", "Hallo!", "white"), (0.6, "me", "Was machst du heute Abend?", "white"),
                           (1.2, "me", "?", "white")], at="schreibt", y=230, w=500, h=860, status="gelesen", x=740)

    # 13 — seine Aufmerksamkeit wirkt wie eine Gewohnheit
    sh = S.shot("Seine Aufmerksamkeit", "living", mood="blue", cam="wide", trans="fade", lamp="floor", power=0.45, window_x=330)
    sh.cam(push=0.05)
    a = sh.put(her, x=-185, d=1, pose="sit_point", emo="hopeful")
    b = sh.put(him, x=175, d=-1, pose="sit", emo="blank")
    a.loop("gesture").talk()
    b.loop("nod", at="wirkt")
    sh.ui("label", "GEWOHNHEIT", at="Gewohnheit", y=480)

    # 14 — das dritte Anzeichen : Konflikte
    sh = S.shot("Das dritte", "stage", cam="medium", trans="black", spot_x=0, doors=(-640, 560))
    sh.cam(push=0.05)
    sh.ui("card", "DAS DRITTE ANZEICHEN", "KONFLIKTE", at="dritte", y=290, size=58, dot=False, value_color="red")
    a = sh.put(her, x=-180, d=1, pose="offer", emo="worried")
    b = sh.put(him, x=170, d=-1, pose="arms_crossed", emo="bored")

    sh = S.shot("Er versucht", "stage", cam="medium_close", trans="cut", spot_x=0, doors=(-640, 560))
    sh.cam(push=0.06)
    a = sh.put(her, x=-150, d=1, pose="offer", emo="worried")
    b = sh.put(him, x=150, d=-1, pose="arms_crossed", emo="bored")
    sh.fx("scribble", x=0, y=-620, at="Konflikte", size=80)
    b.turn(1, at="lösen")

    # 15 — jedes Paar kann Meinungsverschiedenheiten haben…
    sh = S.shot("Jedes Paar", "living", mood="warm", cam="medium", trans="fade", lamp="floor", power=0.9, window_x=330)
    sh.cam(push=0.05)
    a = sh.put(her, x=-170, d=1, pose="point", emo="annoyed")
    b = sh.put(him, x=170, d=-1, pose="hands_hips", emo="annoyed")
    a.loop("gesture", at="Meinungsverschiedenheiten")

    # 15b — …ohne dass die Beziehung in Gefahr ist
    sh = S.shot("ohne dass die", "living", mood="warm", cam="medium_close", trans="cut", lamp="floor", power=0.9, window_x=330)
    sh.cam(push=0.05)
    a = sh.put(her, x=-150, d=1, pose="point", emo="annoyed")
    b = sh.put(him, x=150, d=-1, pose="hands_hips", emo="annoyed")
    a.pose("hold_hand", at="Beziehung", dur=0.35).emo("content", at="Gefahr")
    b.pose("hold_hand", at="Beziehung", dur=0.35).emo("content", at="Gefahr")
    sh.fx("heart", between=(a, b), at="Gefahr", size=60)

    # 16 — aber wenn jedes Gespräch mit „Wie du willst“ endet
    sh = S.shot("Aber wenn jedes", "living", mood="blue", cam="medium", trans="cut", lamp="floor", power=0.45, window_x=330)
    sh.cam(push=0.06)
    a = sh.put(her, x=-185, d=1, pose="stand", emo="worried")
    b = sh.put(him, x=175, d=-1, pose="sit_phone", emo="bored")
    a.loop("gesture").talk(until="Wie")
    b.loop("scroll")
    sh.bubble(b, "Wie du willst.", at="Wie", dy=-10, style="dark")
    b.pose("shrug", at="Wie", dur=0.3)

    # 17 — oder „Du hast recht“
    sh = S.shot("oder", "living", mood="blue", cam="close", trans="cut", lamp="floor", power=0.4, window_x=330)
    b = sh.put(him, x=175, d=-1, pose="sit_phone", emo="bored")
    sh.cam(on=b, push=0.06, ay=900)
    b.loop("scroll")
    sh.bubble(b, "Du hast recht.", at="hast", dy=-10, style="dark")

    # 18 — ohne dass er wirklich darüber sprechen möchte
    sh = S.shot("ohne dass er", "void", mood="blue", cam="face", trans="cut", spot=False, halo_y=-300)
    b = sh.put(him, x=0, d=1, pose="bust", emo="bored")
    sh.cam(on=b, push=0.06, zoom=2.6, fy=0, ay=1430, reflect=False)
    b.emo("blank", at="wirklich")
    b.turn(-1, at="sprechen")

    # 18b — könnte er sich emotional zurückziehen
    sh = S.shot("könnte er", "stage", cam="medium", trans="cut", spot_x=0, doors=(-640, 560))
    sh.cam(push=0.06)
    a = sh.put(her, x=-170, d=1, pose="sad", emo="worried")
    b = sh.put(him, x=120, d=1, pose="stand", emo="cold")
    b.move(420, at="emotional", dur=1.0).fade(0.35, at="zurückziehen", dur=0.5)
    sh.ui("label", "RÜCKZUG", at="zurückziehen", y=480)

    # 19 — das vierte Anzeichen : Zukunftspläne
    sh = S.shot("Das vierte", "stage", cam="medium", trans="black", spot_x=0, doors=(-640, 560))
    sh.cam(push=0.05)
    sh.ui("card", "DAS VIERTE ANZEICHEN", "ZUKUNFTSPLÄNE", at="vierte", y=290, size=58, dot=False, value_color="red")
    b = sh.put(him, x=160, d=-1, pose="stand", emo="neutral")
    a = sh.put(her, x=-170, d=1, pose="stand", emo="confused")

    sh = S.shot("Er bezieht", "stage", cam="medium_close", trans="cut", spot_x=0, doors=(-640, 560))
    sh.cam(push=0.06)
    b = sh.put(him, x=150, d=-1, pose="stand", emo="neutral")
    a = sh.put(her, x=-150, d=1, pose="stand", emo="confused")
    a.fade(0.3, at="dich", dur=0.8)
    b.turn(1, at="Zukunftspläne")

    # 20 — aus „Wir könnten nächsten Monat zusammen verreisen“…
    sh = S.shot("Aus", "terrace", mood="warm", cam="medium", trans="fade", tint="past", bulbs=6)
    sh.cam(push=0.05)
    sh.ui("pill", "FRÜHER", at=0.05, y=330)
    b = sh.put(him, x=170, d=-1, pose="offer", emo="joy")
    a = sh.put(her, x=-170, d=1, pose="stand", emo="joy")
    sh.bubble(b, "Wir könnten zusammen verreisen!", at="Wir", dy=-10)
    a.pose("cheer", at="verreisen", dur=0.3)

    # 21 — …wird plötzlich „Vielleicht… irgendwann“
    sh = S.shot("wird plötzlich", "living", mood="blue", cam="medium", trans="cut", lamp="floor", power=0.45, window_x=330)
    sh.cam(push=0.06)
    a = sh.put(her, x=-185, d=1, pose="offer", emo="hopeful")
    b = sh.put(him, x=175, d=-1, pose="sit_phone", emo="bored")
    b.loop("scroll")
    sh.bubble(b, "Vielleicht… irgendwann.", at="Vielleicht", dy=-10, style="dark")
    a.pose("sad", at="irgendwann", dur=0.4).emo("hurt", at="irgendwann")

    # 22 — er plant seine Freizeit, ohne dich einzubeziehen
    sh = S.shot("Er plant", "office", mood="neutral", cam="medium", trans="cut", power=0.8)
    sh.cam(push=0.05)
    b = sh.put(him, x=40, d=-1, pose="sit_type", emo="focused")
    b.loop("type")
    a = sh.put(her, x=-430, d=1, pose="stand", emo="sad", alpha=0.45)
    sh.ui("calendar", "SEINE FREIZEIT", ["MO", "DI", "MI", "DO", "FR"], at="Freizeit", y=230, step=0.25)
    a.emote("?", at="einzubeziehen", dur=0.9)

    # 23 — keinen festen Platz mehr in seiner Zukunft
    sh = S.shot("und du hast", "living", mood="blue", cam="medium", trans="cut", lamp="floor", power=0.4, window_x=330)
    sh.cam(push=0.05)
    a = sh.put(her, x=0, d=1, pose="sit", emo="sad")
    a.emo("worried", at="Gefühl")

    sh = S.shot("keinen festen", "void", mood="blue", cam="face", trans="cut", spot=False, halo_y=-300)
    a = sh.put(her, x=0, d=1, pose="bust", emo="sad")
    sh.cam(on=a, push=0.06, zoom=2.8, fy=0, ay=1430, reflect=False)
    sh.ui("card", "DEIN PLATZ", "IN SEINER ZUKUNFT", at="Platz", y=250, size=54, dot=False, strike_at=0.5)
    a.emo("hurt", at="Zukunft")

    # 24 — das fünfte Anzeichen : heiß-kalt
    sh = S.shot("Das fünfte", "living", mood="warm", cam="medium", trans="black", lamp="floor", power=0.85, window_x=330)
    sh.cam(push=0.05)
    sh.ui("card", "DAS FÜNFTE ANZEICHEN", "HEISS-KALT", at="fünfte", y=290, size=58, dot=False, value_color="red")
    a = sh.put(her, x=-120, d=1, pose="hug", emo="love")
    b = sh.put(him, x=110, d=-1, pose="hug", emo="love")

    sh = S.shot("Nach einem", "living", mood="warm", cam="medium", trans="cut", lamp="floor", power=0.7, window_x=330)
    sh.cam(push=0.06)
    a = sh.put(her, x=-120, d=1, pose="hug", emo="love")
    b = sh.put(him, x=110, d=-1, pose="hug", emo="love")
    sh.fx("hearts", on=a, at="liebevollen", dy=-60)
    b.pose("stand", at="wird", dur=0.3).emo("cold", at="wird").move(330, at="wieder", dur=0.7)
    a.pose("reach", at="distanziert", dur=0.3, aF=60, eF=10).emo("hurt", at="distanziert")

    # 25 — er kann zunächst zärtlich sein…
    sh = S.shot("Er kann", "living", mood="warm", cam="medium_close", trans="cut", lamp="floor", power=0.85, window_x=330)
    sh.cam(push=0.05)
    a = sh.put(her, x=-110, d=1, pose="sit", emo="content")
    b = sh.put(him, x=110, d=-1, pose="sit_lean", emo="love")
    b.pose("hug", at="zärtlich", dur=0.3)
    a.pose("hug", at="zärtlich", dur=0.3).emo("love", at="zärtlich")

    # 25b — …sich dann aber plötzlich verschließen
    sh = S.shot("sich dann", "living", mood="blue", cam="medium_close", trans="cut", lamp="floor", power=0.5, window_x=330)
    sh.cam(push=0.06)
    a = sh.put(her, x=-110, d=1, pose="hug", emo="love")
    b = sh.put(him, x=110, d=-1, pose="hug", emo="love")
    b.pose("sit", at="verschließen", dur=0.3).emo("cold", at="verschließen").turn(1, at="verschließen")
    a.pose("sit", at="verschließen", dur=0.3).emo("confused", at=("verschließen", 0.3))

    # 26 — wieder auf sein Handy schauen und jede Nähe vermeiden
    sh = S.shot("wieder auf", "living", mood="blue", cam="medium", trans="cut", lamp="floor", power=0.45, window_x=330)
    sh.cam(push=0.06)
    a = sh.put(her, x=-140, d=1, pose="sit", emo="hopeful")
    b = sh.put(him, x=120, d=-1, pose="sit_phone", emo="bored")
    b.loop("scroll")
    a.pose("reach", at="jede", dur=0.3, aF=60, eF=10).move(-60, at="jede", dur=0.4)
    b.move(260, at="Nähe", dur=0.4, gait="slide")
    a.pose("sad", at="vermeiden", dur=0.4).emo("hurt", at="vermeiden")

    # 27 — Achtung : ein einzelnes Anzeichen beweist noch nichts
    sh = S.shot("Achtung", "void", mood="red", cam="medium", trans="flash", spot_x=0, halo_x=0)
    sh.cam(push=0.08, punch=["Achtung"])
    p = sh.put(psy, x=0, d=1, pose="point_up", emo="focused")
    p.emote("!", at=0.05, dur=0.6)
    sh.ui("label", "ACHTUNG", at=0.05, y=480)

    sh = S.shot("Ein einzelnes", "stage", cam="medium", trans="cut", spot_x=0, doors=(-640, 560))
    sh.cam(push=0.06)
    b = sh.put(him, x=0, d=1, pose="phone", emo="neutral")
    sh.ui("card", "EIN EINZELNES ANZEICHEN", "BEWEIST NICHTS", at="einzelnes", y=290, size=54, dot=False, value_color="red")

    # 28 — aber wenn sich mehrere Veränderungen dauerhaft zeigen (compteur)
    sh = S.shot("Aber wenn sich", "living", mood="neutral", cam="medium", trans="cut", lamp="floor", power=0.7, window_x=330)
    sh.cam(push=0.06)
    a = sh.put(her, x=-185, d=1, pose="chin", emo="thinking")
    b = sh.put(him, x=175, d=-1, pose="sit_phone", emo="bored")
    b.loop("scroll")
    sh.ui("counter", "ANZEICHEN", [1, 2, 3, 4, 5], at=0.0,
          times=[sh.t("Aber"), sh.t("mehrere"), sh.t("Veränderungen"), sh.t("dauerhaft"), sh.t("zeigen")], y=250)
    a.emo("worried", at="zeigen")

    # 29 — solltest du offen mit ihm darüber sprechen
    sh = S.shot("solltest du offen", "living", mood="warm", cam="medium_close", trans="cut", lamp="floor", power=0.9, window_x=330)
    sh.cam(push=0.05)
    a = sh.put(her, x=-185, d=1, pose="sit_point", emo="calm")
    b = sh.put(him, x=175, d=-1, pose="sit", emo="surprised")
    sh.bubble(a, "Wir müssen reden.", at="offen", dy=-10)
    b.emo("calm", at="sprechen")

    # 30 — du verdienst eine Beziehung…
    sh = S.shot("Du verdienst", "void", mood="warm", cam="face", trans="fade", spot=False, halo_y=-300)
    a = sh.put(her, x=0, d=1, pose="bust", emo="calm")
    sh.cam(on=a, push=0.06, zoom=2.8, fy=0, ay=1430, reflect=False)
    a.emo("hopeful", at="Beziehung")

    # 30b — …in der beide Seiten gleichermaßen investieren (balance)
    sh = S.shot("in der beide", "stage", mood="warm", cam="medium", trans="cut", spot_x=0, doors=(-640, 560))
    sh.cam(push=0.06)
    a = sh.put(her, x=-150, d=1, pose="hold_chest", emo="calm")
    b = sh.put(him, x=170, d=-1, pose="stand", emo="calm")
    sh.ui("balance", "DEINE MÜHE", "SEINE MÜHE", 14.0, 0.0, at="Seiten", y=300, move=(0.2, 1.0))
    a.emo("hopeful", at="investieren")
    b.pose("offer", at="investieren", dur=0.3)

    # 31 — welches dieser Anzeichen ist dir schon einmal aufgefallen ?
    sh = S.shot("Welches", "stage", cam="medium", trans="cut", spot_x=0, doors=(-640, 560))
    sh.cam(push=0.04)
    sh.ui("list", "WELCHES ANZEICHEN?", ["DEIN ALLTAG", "SOZIALE MEDIEN", "KONFLIKTE", "ZUKUNFTSPLÄNE", "HEISS-KALT"],
          at=0.0, y=160, w=620)
    a = sh.put(her, x=0, d=1, pose="chin", emo="thinking")
    a.emote("?", at="aufgefallen", dur=1.2)
