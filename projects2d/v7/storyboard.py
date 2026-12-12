"""« Warum wird er kalt, wenn er unter Stress steht? » — version allemande de v6, voix Lucie (ElevenLabs).

Er = der gestresste Mann ; sie = « du » (die Zuschauerin). Mêmes personnages que v6.
Chaque plan commence sur le mot cité ; chaque action / apparition est calée sur le mot (allemand) qui la nomme.
"""


def build(S):
    him = S.char("lui", "m")
    her = S.char("elle", "f")
    psy = S.figure("psy", "m", height=400, accessory=["glasses"])
    friend = S.figure("amie", "f", height=400)
    S.music["on"] = False  # pas de musique de fond (voix + bruitages)
    S.title("PSYCHOLOGIE", "WARUM WIRD ER", "KALT ?", until=4.4)
    S.emphasize("kalt", "verschlossen", "Stress", "liebevoll", "abwesend", "existieren", "Gefühle", "Erklärung",
                "überfordert", "anders", "Druck", "auszublenden", "Kopf", "stark", "Gedanken", "allein",
                "Kontrolle", "vertraut", "schützen", "Vorsicht", "rechtfertigen")

    # 1 — hook
    sh = S.shot(None, "stage", cam="medium", spot_x=0, doors=(-640, 560))
    sh.cam(push=0.06)
    a = sh.put(her, x=-170, d=1, pose="reach", emo="hopeful", aF=60, eF=15)
    b = sh.put(him, x=160, d=-1, pose="stand", emo="neutral")

    sh = S.shot("plötzlich", "stage", cam="medium_close", trans="cut", spot_x=0, doors=(-640, 560))
    sh.cam(push=0.06, punch=["kalt"])
    a = sh.put(her, x=-170, d=1, pose="reach", emo="hopeful", aF=60, eF=15)
    b = sh.put(him, x=160, d=-1, pose="stand", emo="neutral")
    b.pose("arms_crossed", at="kalt", dur=0.3).emo("cold", at="kalt").turn(1, at="verschlossen")
    a.pose("sad", at="verschlossen", dur=0.4).emo("hurt", at="verschlossen")

    # 2 — sobald er unter Stress steht
    sh = S.shot("sobald", "office", mood="dark", cam="medium_close", trans="cut", power=0.6)
    b = sh.put(him, x=40, d=-1, pose="sit_type", emo="stressed")
    sh.cam(on=b, push=0.07, shake=[("Stress", 1.0, 0.5)])
    b.loop("type")
    sh.fx("cloud", on=b, at="unter", rain=0.6, w=420, dy=-260, lightning=[0.3])
    sh.sfx("thunder", at="Stress")

    # 3 — eines Tages ist er aufmerksam, liebevoll
    sh = S.shot("Eines Tages", "living", mood="warm", cam="medium", trans="black", tint="past", window_x=330)
    sh.cam(push=0.05)
    sh.ui("pill", "EINES TAGES", at=0.05, y=330)
    a = sh.put(her, x=-170, d=1, pose="stand", emo="happy")
    b = sh.put(him, x=200, d=-1, pose="offer", emo="love")
    b.hold("bouquet", at=0.0)
    a.pose("cheer", at="aufmerksam", dur=0.3).emo("joy", at="aufmerksam")
    b.move(80, at="liebevoll", dur=0.5).hold("", at="liebevoll").pose("hug", at="liebevoll", dur=0.3)
    a.move(-60, at="liebevoll", dur=0.5).pose("hug", at="liebevoll", dur=0.3).emo("love", at="liebevoll")
    sh.fx("hearts", on=a, at="liebevoll", dy=-60)

    # 4 — und spricht sogar über eure gemeinsame Zukunft
    sh = S.shot("und spricht", "terrace", mood="warm", cam="medium", trans="cut", tint="past", bulbs=6)
    sh.cam(push=0.05)
    a = sh.put(her, x=-170, d=1, pose="stand", emo="love")
    b = sh.put(him, x=170, d=-1, pose="point_up", emo="joy")
    sh.bubble(b, "Eines Tages haben wir ein Haus.", at="spricht", dy=-10)
    a.pose("hold_chest", at="Zukunft", dur=0.3)

    # 5 — am nächsten Tag antwortet er kaum noch auf deine Nachrichten
    sh = S.shot("Am nächsten", "living", mood="blue", cam="medium", trans="black", lamp="floor", power=0.45, window_x=330)
    sh.cam(push=0.04, on=60.0)
    sh.ui("pill", "AM NÄCHSTEN TAG", at=0.05, y=200)
    a = sh.put(her, x=-260, d=1, pose="sit_phone", emo="hopeful")
    sh.ui("phone", "Er", [(0.1, "me", "Alles okay, Schatz?", "white"), (0.8, "me", "Wann kommst du heim?", "white"),
                           (1.5, "them", "ok", "dark")], at="antwortet", y=300, w=500, h=820, status="gelesen", x=740)
    a.emo("sad", at="Nachrichten")

    # 6 — und wirkt völlig abwesend
    sh = S.shot("und wirkt", "living", mood="blue", cam="medium", trans="cut", lamp="floor", power=0.4, window_x=330)
    sh.cam(push=0.06)
    b = sh.put(him, x=175, d=-1, pose="sit", emo="blank")
    a = sh.put(her, x=-120, d=1, pose="wave", emo="worried")
    a.loop("wave", until="abwesend")
    sh.fx("dust", at="abwesend", x0=-300, x1=400, y0=-800, y1=0)

    # 6b — als würdest du gar nicht existieren
    sh = S.shot("als würdest", "living", mood="blue", cam="medium_close", trans="cut", lamp="floor", power=0.4, window_x=330)
    sh.cam(push=0.06)
    b = sh.put(him, x=175, d=-1, pose="sit", emo="blank")
    a = sh.put(her, x=-120, d=1, pose="sad", emo="hurt")
    a.fade(0.3, at="existieren", dur=0.6)

    # 7 — viele Frauen denken sofort, dass er seine Gefühle verliert
    sh = S.shot("Viele Frauen", "void", mood="blue", cam="face", trans="fade", spot=False, halo_y=-300)
    a = sh.put(her, x=0, d=1, pose="bust", emo="worried")
    sh.cam(on=a, push=0.06, zoom=2.8, fy=0, ay=1430, reflect=False)
    sh.ui("gauge", "SEINE GEFÜHLE?", 0.85, 0.15, at="Gefühle", move_t=(0.1, 0.9), y=230, red_at=True)
    a.emo("anxious", at="sofort").emo("sad", at="verliert")

    # 8 — doch die Psychologie bietet eine andere Erklärung
    sh = S.shot("Doch die Psychologie", "void", mood="neutral", cam="medium", trans="cut", spot_x=0, halo_x=0)
    sh.cam(push=0.06)
    p = sh.put(psy, x=0, d=1, pose="point_up", emo="focused")
    p.hold("paper", at=0.0)
    sh.ui("label", "EINE ANDERE ERKLÄRUNG", at="Erklärung", y=470)

    # 9 — wenn eine Frau emotional überfordert ist
    sh = S.shot("Wenn eine Frau", "void", mood="dark", cam="medium", trans="black", spot_x=0, power=0.7)
    sh.cam(push=0.07)
    a = sh.put(her, x=0, d=1, pose="sad", emo="stressed")
    sh.fx("cloud", on=a, at="emotional", rain=0.9, w=420, dy=-280)
    a.pose("head_hands", at="überfordert", dur=0.4).emo("cry", at="überfordert")

    # 10 — möchte sie reden, sich anvertrauen, Unterstützung spüren (liste)
    sh = S.shot("möchte sie", "terrace", mood="warm", cam="medium", trans="cut", bulbs=6)
    sh.cam(push=0.05, on=0.0)
    a = sh.put(her, x=-170, d=1, pose="point", emo="sad")
    f = sh.put(friend, x=180, d=-1, pose="stand", emo="calm")
    a.loop("gesture", at="reden").talk(at="reden", until="spüren")
    f.loop("nod", at="anvertrauen")
    tw = [sh.t("reden"), sh.t("anvertrauen"), sh.t("Unterstützung")]
    sh.ui("list", "SIE MÖCHTE", ["REDEN", "SICH ANVERTRAUEN", "UNTERSTÜTZUNG SPÜREN"], at=0.0, times=tw,
          ranks=False, y=220, w=740)
    a.pose("hug", at="spüren", dur=0.3).emo("calm", at="spüren").move(-40, at="spüren", dur=0.3)
    f.pose("hug", at="spüren", dur=0.3).move(70, at="spüren", dur=0.3)

    # 11 — doch manche Männer reagieren anders
    sh = S.shot("Doch manche", "stage", cam="medium", trans="fade", spot_x=0, doors=(-640, 560))
    sh.cam(push=0.06)
    b = sh.put(him, x=0, d=1, pose="stand", emo="stressed")
    b.turn(-1, at="anders").pose("arms_crossed", at="anders", dur=0.3)
    sh.ui("pill", "ER", at="Männer", y=330)
    b.emote("!", at="anders", dur=0.9)

    # 12 — unter starkem Druck
    sh = S.shot("Unter starkem", "office", mood="dark", cam="medium", trans="cut", power=0.6)
    sh.cam(push=0.08, shake=[("Druck", 1.0, 0.4)])
    b = sh.put(him, x=40, d=-1, pose="sit_type", emo="stressed")
    b.loop("type")
    sh.fx("papers", x=-40, at="Druck", n=9, spread=380, labels=("DRINGEND", "!", "€€€", ""))

    # 13 — neigen sie dazu, ihre Gefühle auszublenden
    sh = S.shot("neigen sie", "void", mood="blue", cam="face", trans="cut", spot=False, halo_y=-300)
    b = sh.put(him, x=0, d=1, pose="bust", emo="focused")
    sh.cam(on=b, push=0.06, zoom=2.6, fy=0, ay=1430, reflect=False)
    sh.ui("card", "SEINE GEFÜHLE", "AUSGEBLENDET", at="auszublenden", y=250, size=54, dot=False, value_color="red")
    b.emo("cold", at="Gefühle")

    # 14 — und sich ausschließlich auf die Lösung des Problems zu konzentrieren
    sh = S.shot("und sich ausschließlich", "office", mood="dark", cam="medium_close", trans="cut", power=0.7)
    b = sh.put(him, x=40, d=-1, pose="sit_type", emo="focused")
    sh.cam(on=b, push=0.06)
    b.loop("type")
    sh.ui("label", "NUR DAS PROBLEM", at="Problems", y=420)
    sh.fx("scribble", on=b, at="ausschließlich", size=70, dy=-150, untangle_at="konzentrieren")

    # 15 — wenn du deinen Partner darin wiedererkennst
    sh = S.shot("Wenn du deinen", "living", mood="neutral", cam="medium", trans="fade", lamp="floor", power=0.7, window_x=330)
    sh.cam(push=0.05)
    a = sh.put(her, x=-185, d=1, pose="chin", emo="thinking")
    b = sh.put(him, x=175, d=-1, pose="sit_phone", emo="stressed")
    b.loop("scroll")
    a.emote("!", at="wiedererkennst", dur=0.8)
    a.emo("surprised", at="wiedererkennst")

    # 16 — dann hör genau zu, was in seinem Kopf vorgeht
    sh = S.shot("dann hör", "void", mood="dark", cam="face", trans="cut", spot=False, halo_y=-300)
    b = sh.put(him, x=0, d=1, pose="bust", emo="stressed")
    sh.cam(on=b, push=0.08, zoom=2.6, fy=0, ay=1430, reflect=False)
    sh.ui("pill", "IN SEINEM KOPF", at="Kopf", y=300)
    sh.fx("rings", on=b, at="möglicherweise", dy=-60)

    # 17 — er zieht sich nicht zurück, weil er dich nicht mehr liebt
    sh = S.shot("Er zieht", "stage", cam="medium", trans="fade", spot_x=0, doors=(-640, 560))
    sh.cam(push=0.06)
    a = sh.put(her, x=-170, d=1, pose="stand", emo="worried")
    b = sh.put(him, x=150, d=1, pose="stand", emo="stressed")
    b.move(300, at="zurück", dur=0.7)
    sh.ui("card", "NICHT, WEIL ER DICH", "NICHT MEHR LIEBT", at="weil", y=290, size=58, dot=False, strike_at=0.7)
    sh.fx("heart", on=b, at="liebt", size=70, dy=-120)

    # 18 — dass ein Mann immer stark sein muss
    sh = S.shot("Vielleicht", "stage", cam="medium", trans="cut", spot_x=0, doors=(-640, 560))
    sh.cam(push=0.06)
    b = sh.put(him, x=0, d=1, pose="stand", emo="focused")
    sh.ui("label", "IMMER STARK SEIN", at="Mann", y=470)

    sh = S.shot("vor der Frau", "stage", mood="warm", cam="medium_close", trans="cut", spot_x=0, doors=(-640, 560))
    sh.cam(push=0.06)
    b = sh.put(him, x=110, d=-1, pose="stand", emo="focused")
    a = sh.put(her, x=-160, d=1, pose="stand", emo="content", alpha=0.0)
    a.fade(1.0, at="Frau", dur=0.4)
    sh.fx("heart", between=(a, b), at="liebt", size=50)
    b.pose("fists", at="stark", dur=0.3)
    sh.fx("shield", on=b, at="stark", r=290)

    # 19 — in seinem Kopf kreisen immer wieder dieselben Gedanken
    sh = S.shot("In seinem Kopf", "void", mood="dark", cam="medium", trans="black", spot_x=0, power=0.6)
    sh.cam(push=0.07)
    b = sh.put(him, x=0, d=1, pose="think", emo="stressed")
    sh.fx("rings", on=b, at="kreisen", dy=-160)

    sh = S.shot("immer wieder", "void", mood="dark", cam="medium_close", trans="cut", spot_x=0, power=0.6)
    b = sh.put(him, x=0, d=1, pose="think", emo="stressed")
    sh.cam(on=b, push=0.07)
    sh.fx("scribble", on=b, at="dieselben", size=80, dy=-160)
    b.pose("head_hands", at="Gedanken", dur=0.4)

    # 20 — „Ich muss dieses Problem zuerst lösen."
    sh = S.shot("Ich muss", "office", mood="dark", cam="medium_close", trans="cut", power=0.6)
    b = sh.put(him, x=40, d=-1, pose="sit_type", emo="focused")
    sh.cam(on=b, push=0.05)
    b.loop("type")
    sh.bubble(b, "Ich muss dieses Problem zuerst lösen.", at="Ich", dy=-10, style="thought", talk=False)

    # 21 — „Ich möchte sie nicht mit meinen Schwierigkeiten belasten."
    sh = S.shot("Ich möchte", "living", mood="neutral", cam="medium", trans="cut", lamp="floor", power=0.7, window_x=330)
    sh.cam(push=0.05)
    a = sh.put(her, x=-185, d=1, pose="sit_relaxed", emo="content")
    b = sh.put(him, x=230, d=-1, pose="stand", emo="worried")
    sh.bubble(b, "Ich möchte sie nicht belasten…", at="Ich", dy=-10, style="thought", talk=False)
    b.pose("hold_chest", at="belasten", dur=0.3)

    # 22 — „Wenn ich meine Schwächen zeige, könnte sie mich anders sehen."
    sh = S.shot("Wenn ich meine", "void", mood="blue", cam="face", trans="cut", spot=False, halo_y=-300)
    b = sh.put(him, x=0, d=1, pose="bust", emo="anxious")
    sh.cam(on=b, push=0.06, zoom=2.6, fy=0, ay=1430, reflect=False)
    sh.bubble(b, "Wenn ich meine Schwächen zeige…", at="Wenn", dy=-10, style="thought", talk=False)
    b.emote("sweat", at="Schwächen", dur=1.4)
    b.emo("sad", at="anders")

    # 23 — deshalb zieht er sich zurück, kämpft allein mit seinen Problemen
    sh = S.shot("Deshalb", "street", mood="blue", cam="wide", trans="fade")
    sh.cam(push=0.05)
    b = sh.put(him, x=-420, d=1, pose="stand", emo="tired")
    b.move(80, at=0.0, dur=1.6)

    sh = S.shot("kämpft allein", "void", mood="blue", cam="medium", trans="cut", spot_x=0, power=0.5)
    sh.cam(push=0.06)
    b = sh.put(him, x=0, d=1, pose="dejected", emo="tired")
    sh.fx("shield", on=b, at="allein", r=290)
    sh.ui("label", "ALLEIN", at="allein", y=470)
    sh.fx("papers", x=0, at="Problemen", n=7, spread=330, labels=("!", "?", "", "€€€"))

    # 24 — und versucht, erst dann zu dir zurückzukommen
    sh = S.shot("und versucht", "living", mood="warm", cam="medium", trans="cut", lamp="floor", power=0.85, window_x=330)
    sh.cam(push=0.05)
    a = sh.put(her, x=-185, d=1, pose="sit_relaxed", emo="worried")
    b = sh.put(him, x=520, d=-1, pose="stand", emo="calm")
    b.move(200, at="zurückzukommen", dur=0.6)

    # 24b — wenn er glaubt, die Kontrolle wiedererlangt zu haben
    sh = S.shot("wenn er glaubt", "living", mood="warm", cam="medium_close", trans="cut", lamp="floor", power=0.85, window_x=330)
    sh.cam(push=0.05)
    a = sh.put(her, x=-185, d=1, pose="sit_relaxed", emo="surprised")
    b = sh.put(him, x=200, d=-1, pose="stand", emo="calm")
    b.pose("wave", at="glaubt", dur=0.3).emo("happy", at="wiedererlangt")
    sh.ui("gauge", "KONTROLLE", 0.2, 0.9, at="Kontrolle", move_t=(0.1, 1.0), y=200)
    a.emo("content", at="haben")

    # 25 — das bedeutet nicht, dass er dir nicht vertraut
    sh = S.shot("Das bedeutet", "stage", cam="medium", trans="fade", spot_x=0, doors=(-640, 560))
    sh.cam(push=0.06)
    a = sh.put(her, x=-170, d=1, pose="arms_crossed", emo="hurt")
    b = sh.put(him, x=170, d=-1, pose="stand", emo="worried")
    sh.ui("card", "DAS BEDEUTET NICHT,", "DASS ER DIR NICHT VERTRAUT", at="unbedingt", y=290, size=46, dot=False, strike_at=1.1)
    b.pose("offer", at="vertraut", dur=0.3)

    # 26 — manchmal versucht er, dich vor dem Chaos zu schützen
    sh = S.shot("Manchmal", "stage", mood="warm", cam="medium", trans="cut", spot_x=0, doors=(-640, 560))
    sh.cam(push=0.06)
    a = sh.put(her, x=-150, d=1, pose="stand", emo="calm")
    b = sh.put(him, x=150, d=-1, pose="stand", emo="stressed")
    sh.fx("shield", on=a, at="schützen", r=280)
    sh.ui("label", "DICH SCHÜTZEN", at="schützen", y=470)

    sh = S.shot("das er gerade", "stage", mood="warm", cam="medium_close", trans="cut", spot_x=0, doors=(-640, 560))
    b = sh.put(him, x=120, d=-1, pose="stand", emo="stressed")
    a = sh.put(her, x=-150, d=1, pose="stand", emo="calm")
    sh.cam(on=b, push=0.06)
    sh.fx("cloud", on=b, at="gerade", w=360, rain=0.7, dy=-260, lightning=[0.3])

    # 27 — aber Vorsicht
    sh = S.shot("Aber Vorsicht", "void", mood="red", cam="medium", trans="flash", spot_x=0, halo_x=0)
    sh.cam(push=0.08, punch=["Vorsicht"])
    p = sh.put(psy, x=0, d=1, pose="point_up", emo="focused")
    p.emote("!", at="Vorsicht", dur=0.6)
    sh.ui("label", "VORSICHT", at="Vorsicht", y=480)

    # 28 — Stress kann Schweigen erklären…
    sh = S.shot("Stress kann", "living", mood="warm", cam="medium", trans="cut", lamp="floor", power=0.85, window_x=330)
    sh.cam(push=0.05)
    a = sh.put(her, x=-185, d=1, pose="hands_hips", emo="annoyed")
    b = sh.put(him, x=175, d=-1, pose="sit_slump", emo="tired")
    sh.ui("card", "STRESS KANN ERKLÄREN", "DAS SCHWEIGEN", at="Schweigen", y=230, size=50, dot=False)
    b.emote("zzz", at="Schweigen", dur=0.9)

    # 28b — …aber keine dauerhafte Kommunikationslosigkeit rechtfertigen
    sh = S.shot("aber keine", "living", mood="warm", cam="medium", trans="cut", lamp="floor", power=0.85, window_x=330)
    sh.cam(push=0.06)
    a = sh.put(her, x=-185, d=1, pose="hands_hips", emo="annoyed")
    b = sh.put(him, x=175, d=-1, pose="sit_slump", emo="tired")
    sh.ui("card", "ABER NICHT RECHTFERTIGEN", "DAUERHAFTES SCHWEIGEN", at="dauerhafte", y=290, size=50, dot=False, value_color="red")
    a.pose("stop_hand", at="keine", dur=0.25)
    b.pose("sit_point", at="Kommunikationslosigkeit", dur=0.3).emo("calm", at="rechtfertigen")
    a.pose("sit", at="rechtfertigen", dur=0.4).emo("calm", at="rechtfertigen")
