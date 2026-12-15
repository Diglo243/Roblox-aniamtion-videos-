"""« Pourquoi c'est horrible de vivre à Toulouse ? » — shot list, cued on the spoken words.

Same conventions as projects2d/gaucher/direction.py.
"""

TEAL = "#2fb59a"
HAIR = dict(style="swept", color="#6b3e26")
HERO = dict(gender="m", skin="light", hair=HAIR, top=dict(style="hoodie", color=TEAL), bottom=dict(style="pants", color="#3d4a73"), shoes="#f3f1ec")
CAST = {
    "toi_kid": dict(HERO, kid=True, top=dict(style="tee", color=TEAL, sleeve="short", logo="star"), bottom=dict(style="shorts", color="#3f6fb0")),
    "toi": HERO,
    "toi_adult": dict(HERO, top=dict(style="jacket", color=TEAL, inner="#ffffff"), bottom=dict(style="pants", color="#45506e")),
    "maitresse": dict(gender="f", skin="medium", hair=dict(style="bun_top", color="#5a3825"), glasses="#7a4a2a",
                      top=dict(style="sweater", color="#f48fb1"), bottom=dict(style="skirt", color="#7b5fd6"), shoes="#c0392b"),
    "serveur": dict(gender="m", skin="tan", hair=dict(style="short", color="#1d140e"), beard="full", hat=dict(type="cap", color="#2f3a33"),
                    top=dict(style="apron", color="#2f3a33", inner="#ffffff"), bottom=dict(color="#2b2b30")),
    "surveillant": dict(gender="m", skin="light", hair=dict(style="bald_sides", color="#b0b0b0"), glasses="#333333", mustache=True,
                        top=dict(style="sweater", color="#7a8f5a"), bottom=dict(color="#4a4f5c"), shoes="#3a2a1a"),
    "officier": dict(gender="f", skin="brown", hair=dict(style="bun_top", color="#1d140e"), glasses="#2b2b30",
                     top=dict(style="blazer", color="#2a4fa8", inner="#ffffff", tie="#e8433b"), bottom=dict(style="skirt", color="#2a3a6e")),
    "procureur": dict(gender="m", skin="light", hair=dict(style="short", color="#9a9a9a"), glasses="#2b2b30",
                      top=dict(style="coat", color="#1f1f24", inner="#ffffff"), bottom=dict(color="#1f1f24"), shoes="#1f1f24"),
    "papa": dict(gender="m", skin="light", hair=dict(style="short", color="#4a3020"), beard="stubble",
                 top=dict(style="shirt", color="#3fae4a", check=True), bottom=dict(color="#4a4f5c"), shoes="#5a3825"),
    "maman": dict(gender="f", skin="light", hair=dict(style="long", color="#a0522d"), earrings="#ffd23f",
                  top=dict(style="vneck", color="#ff7a6b"), bottom=dict(color="#3d4a73")),
    "agent": dict(gender="f", skin="medium", hair=dict(style="bun_top", color="#3b2a20"), hat=dict(type="beret", color="#2a3a6e"),
                  top=dict(style="blazer", color="#2a3a6e", inner="#ffffff", tie="#ffd23f"), bottom=dict(style="skirt", color="#2a3a6e")),
    "k1": dict(gender="f", kid=True, skin="tan", hair=dict(style="buns", color="#5a3825"), top=dict(style="tee", color="#ff7a6b", sleeve="short"), bottom=dict(style="skirt", color="#4fa3e0")),
    "k2": dict(gender="m", kid=True, skin="dark", hair=dict(style="curly", color="#1d140e"), top=dict(style="tee", color="#ffd23f", sleeve="short"), bottom=dict(style="shorts", color="#3d4a73")),
    "k3": dict(gender="f", kid=True, skin="light", hair=dict(style="braids", color="#d9a441"), top=dict(style="sweater", color="#a77bd8"), bottom=dict(color="#3d4a73")),
    "k4": dict(gender="m", kid=True, skin="medium", hair=dict(style="spiky", color="#3b2a20"), top=dict(style="tee", color="#58b368", sleeve="short"), bottom=dict(style="shorts", color="#8b5a2b")),
    "c1": dict(gender="m", kid=True, tall=1.12, skin="dark", hair=dict(style="curly", color="#1d140e"), top=dict(style="tee", color="#ffd23f", sleeve="short"), bottom=dict(color="#3d4a73")),
    "c2": dict(gender="f", kid=True, tall=1.12, skin="light", hair=dict(style="braids", color="#d9a441"), top=dict(style="sweater", color="#a77bd8"), bottom=dict(color="#3d4a73")),
    "c3": dict(gender="m", kid=True, tall=1.12, skin="medium", hair=dict(style="spiky", color="#3b2a20"), top=dict(style="tee", color="#58b368", sleeve="short"), bottom=dict(style="shorts", color="#8b5a2b")),
    "toi_teen": dict(HERO, kid=True, tall=1.12),
    "prof": dict(gender="m", skin="tan", hair=dict(style="bald_sides", color="#9a9a9a"), mustache=True, glasses="#333333",
                 top=dict(style="blazer", color="#8b5a2b", inner="#ffffff", tie="#c0392b"), bottom=dict(color="#4a4f5c"), shoes="#3a2a1a"),
    "toi_small": dict(HERO, kid=True, tall=1.0),
    "big1": dict(gender="m", kid=True, tall=1.3, skin="dark", hair=dict(style="curly", color="#1d140e"), top=dict(style="tee", color="#ffd23f", sleeve="short"), bottom=dict(style="shorts", color="#3d4a73")),
    "big2": dict(gender="f", kid=True, tall=1.3, skin="light", hair=dict(style="ponytail", color="#d9a441", tie="#ff7a6b"), top=dict(style="tee", color="#a77bd8", sleeve="short"), bottom=dict(style="shorts", color="#3d4a73")),
    "coach": dict(gender="m", skin="tan", hair=dict(style="short", color="#1d140e"), hat=dict(type="cap", color="#e8433b"),
                  top=dict(style="jacket", color="#e8433b", inner="#ffffff"), bottom=dict(color="#2b2b30"), shoes="#ffffff"),
    "pere_noel": dict(gender="m", skin="light", hair=dict(style="short", color="#f3f3f3"), beard="full", mustache=True, hat=dict(type="santa", color="#e8433b"),
                      top=dict(style="coat", color="#e8433b", inner="#ffffff"), bottom=dict(color="#e8433b"), shoes="#2b2b30"),
    "collegue": dict(gender="m", skin="light", hair=dict(style="short", color="#e0b84a"), glasses="#2b2b30",
                     top=dict(style="blazer", color="#3a4a7a", inner="#dfefff", tie="#e8433b"), bottom=dict(color="#3a4a7a"), shoes="#2b2b30"),
    "collegue2": dict(gender="f", skin="brown", hair=dict(style="curly_long", color="#1d140e"),
                      top=dict(style="sweater", color="#58b368"), bottom=dict(color="#3d4a73")),
    "t3": dict(gender="f", skin="brown", hair=dict(style="buns", color="#1d140e"), top=dict(style="tee", color="#ffd23f", sleeve="short"), bottom=dict(color="#3f6fb0")),
    "mamie": dict(gender="f", skin="light", hair=dict(style="bun_top", color="#e8e8e8"), glasses="#7a4a2a", top=dict(style="sweater", color="#a77bd8"), bottom=dict(style="skirt", color="#5a3825")),
    "t4": dict(gender="m", skin="tan", hair=dict(style="short", color="#1d140e"), top=dict(style="sweater", color="#e8433b"), bottom=dict(color="#45506e")),
    "t5": dict(gender="f", skin="light", hair=dict(style="bob", color="#a0522d"), top=dict(style="vneck", color="#58b368"), bottom=dict(color="#2b2b30")),
    "t1": dict(gender="f", skin="medium", hair=dict(style="long", color="#3b2a20"), top=dict(style="sweater", color="#ff9f80"), bottom=dict(color="#3d4a73")),
    "leo": dict(gender="m", kid=True, tall=1.32, skin="light", hair=dict(style="short", color="#6b3e26"), top=dict(style="tee", color="#e8433b", sleeve="short", logo="stripe"), bottom=dict(style="shorts", color="#3d4a73")),
    "emma": dict(gender="f", kid=True, tall=1.16, skin="light", hair=dict(style="ponytail", color="#6b3e26", tie="#ffd23f"), top=dict(style="tee", color="#a77bd8", sleeve="short"), bottom=dict(style="skirt", color="#4fa3e0")),
    "leo_teen": dict(gender="m", skin="light", hair=dict(style="short", color="#6b3e26"), top=dict(style="hoodie", color="#e8433b"), bottom=dict(color="#2b2b30")),
    "emma_teen": dict(gender="f", skin="light", hair=dict(style="ponytail", color="#6b3e26", tie="#ffd23f"), top=dict(style="sweater", color="#a77bd8"), bottom=dict(color="#3d4a73")),
    "proprio": dict(gender="m", skin="light", hair=dict(style="bald_sides", color="#9a9a9a"), glasses="#2b2b30", mustache=True,
                    top=dict(style="sweater", color="#8b5a2b"), bottom=dict(color="#4a4f5c"), shoes="#3a2a1a"),
    "toi_ete": dict(HERO, top=dict(style="tee", color=TEAL, sleeve="short"), bottom=dict(style="shorts", color="#3d4a73")),
    "cousin": dict(gender="m", skin="light", hair=dict(style="short", color="#3b2a20"), glasses="#2b2b30",
                   top=dict(style="coat", color="#3a4a7a", inner="#dfefff"), bottom=dict(color="#2b2b30"), shoes="#2b2b30"),
    "toi_hiver": dict(HERO, top=dict(style="coat", color="#2f6b5a", inner="#ffffff"), hat=dict(type="beanie", color="#e8433b"), bottom=dict(style="pants", color="#3d4a73")),
    "ami": dict(gender="m", skin="brown", hair=dict(style="curly", color="#1d140e"), glasses="#2b2b30", hat=dict(type="cap", color="#ffd23f"),
                top=dict(style="tee", color="#ff7a6b", sleeve="short"), bottom=dict(style="shorts", color="#4fa3e0")),
    "t2": dict(gender="m", skin="light", hair=dict(style="spiky", color="#d9a441"), top=dict(style="hoodie", color="#4fa3e0"), bottom=dict(color="#2b2b30")),
}


SUBS = dict(size=64, weight=700, y=0.615, outline=7, shadow=10, max_words=2, max_chars=14, pop=True, punct=True)

# ------------------------------------------------------------------ helpers
def A(id, x, y=60, s=1.15, z=None, track=(), **kw):
    d = dict(kind="actor", id=id, x=x, y=y, s=s, track=list(track)); d.update(kw)
    if z is not None: d["z"] = z
    return d


def P(name, x, y, s=1, z=None, **kw):
    d = dict(kind="prop", name=name, x=x, y=y, s=s); d.update(kw)
    if z is not None: d["z"] = z
    return d


def UI(kind, **kw):
    d = dict(kind=kind); d.update(kw); return d


def tag(text, t0=0.0, x=540, y=230, **kw):
    return UI("tag", text=text, t0=t0, x=x, y=y, **kw)


def bubble(text, t0, x, y, size=54, **kw):
    return UI("bubble", text=text, t0=t0, x=x, y=y, size=size, **kw)


def headc(kid, tall):
    bs = (.74 if kid else 1) * tall; hh = .9 if kid else 1
    return 432 * bs + 110 * hh - 12, hh


def frame(kind, x, y=60, s=1.15, kid=False, tall=1.0, dx=0, dy=0, zk=1.0, sit=False):
    hcen, hh = headc(kid, tall)
    if sit: y += 120 * s * (.74 if kid else 1) * tall
    hy = y - hcen * s
    hc = (hcen + 125 * hh) * s
    if kind == "wide":
        z = .8; cy = y - 520
    elif kind == "full":
        z = .56 * 1920 / hc; cy = y - hc / 2 + 40 / z
    elif kind == "med":
        z = .30 * 1920 / (236 * s * hh); cy = hy + .12 * 1920 / z
    elif kind == "cu":
        z = .44 * 1920 / (236 * s * hh); cy = hy + .07 * 1920 / z
    else:
        raise ValueError(kind)
    z *= zk
    return dict(x=x + dx, y=cy + dy, z=round(z, 4))


def push(kind, x, y=60, s=1.15, amt=1.08, dur="@end", x2=None, ease="inout", **kw):
    a = frame(kind, x, y, s, **kw)
    b = dict(a); b["z"] = round(a["z"] * amt, 4)
    if x2 is not None: b["x"] = x2
    return [dict(t=0, **a), dict(t=dur, ease=ease, **b)]


def static(x, y, z, amt=1.05):
    return [dict(t=0, x=x, y=y, z=z), dict(t="@end", x=x, y=y, z=round(z * amt, 4))]


def sfx(name, t=0, gain=-22):
    return dict(name=name, t=t, gain=gain)


KID = dict(kid=True)


def kids_row(names, xs, y=90, s=1.25, look=0.0, extra=None, desks=True):
    out = []
    for n, x in zip(names, xs):
        tr = [dict(t=0, expr="neutral", look=look)]
        if extra and n in extra: tr += extra[n]
        out.append(A(n, x, y, s, sit=1, track=tr))
        if desks: out.append(P("desk", x, y + 60, 1.05, z=300))
    return out


def insert(color="#ffe9a8", dots="#ffdc85"):
    return dict(name="plain", color=color, dots=dots)


def party_props(x=0, cake_text=None):
    return [P("table", x, 150, 1.0, w=900, h=240, cloth="#ffb3c1", z=300), P("cake", x, -90, .8, z=310, text=cake_text),
            P("gift", x - 320, -90, .9, z=305, color="#4fa3e0"), P("gift", x + 320, -90, .7, z=305, color="#58b368", ribbon="#ff7a6b"),
            P("balloons", x - 560, -40, 1.0, z=5), P("balloons", x + 560, -40, 1.0, z=5, colors=["#ffd23f", "#a77bd8", "#ff7a6b"])]





SFX_GAIN = -12   # demande : effets nettement sous la voix
SFX_DUCK = True  # et compressés pendant que la voix parle

PLAIN = insert
TLS = dict(name="toulouse")
TERR = dict(name="toulouse", terrace=True)
HEATSET = dict(name="toulouse", heat=True)
HOT = dict(kind="tint", color="rgba(255,150,40,.16)", t0=0)
STUDIO = dict(name="studio")
METRO = dict(name="metro", sign="MÉTRO A")
WAGON = dict(name="wagon")
PHONE = dict(name="phone", s=.4, dy=-10)


def phone_insert(text, color="#e8f4ff", tc="#2a4fa8", ts=84):
    return P("phone", 0, -640, 1.0, pop=0, screen=color, text=text, tc=tc, ts=ts, w=620, h=1100, ty=-120)


def ride(x=0, ground=60, track=(), color="#e8433b", who="toi"):
    """hero riding a bike (bike behind the rider so the legs reach the pedals)"""
    return [P("bike", x, ground, 1.0, z=29, color=color), A(who, x - 50, ground - 250, 1.15, sit=1, z=30, track=list(track))]


def direction():
    S = []
    GARE = dict(name="gare", sign="TOULOUSE MATABIAU")
    BAG = dict(name="schoolbag", s=.5, text="")

    # 0 Pourquoi c'est horrible de vivre à Toulouse.
    S.append([
        dict(set=dict(name="toulouse", capitole=True), dof=4,
             cam=push("med", 0, 60, 1.15, amt=1.1),
             punch=[dict(t="@Toulouse", amt=.1)],
             items=[A("toi", 0, 60, 1.15, track=[dict(t=0, expr="annoyed"), dict(t="@horrible", act="facepalm", side="R"), dict(t="@Toulouse", sym="sweat")])],
             ui=[tag("TOULOUSE", t0="@Toulouse", y=250, size=120, tilt=-4)], sfx=[sfx("pop", "@Toulouse")]),
    ])

    # 1 T'as 19 ans et tu viens de débarquer à Toulouse pour tes études.
    S.append([
        dict(set=GARE,
             cam=[dict(t=0, x=-300, y=-520, z=1.05), dict(t="@end", x=-60, y=-520, z=1.12)],
             items=[A("toi", -1000, 60, 1.15, holdR=dict(name="suitcase", s=.6), track=[dict(t=0, expr="joy"), dict(t=0, to=-60, dur=1.6, gait="walk"), dict(t="@études", act="cheer")])],
             ui=[tag("19 ANS", t0="@ans", y=230, size=100, tilt=-3), tag("LES ÉTUDES", t0="@études", y=340, size=80, tilt=3)],
             sfx=[sfx("steps", 0, -26), sfx("pop", "@ans"), sfx("pop", "@études")]),
    ])

    # 2 Tu descends du train et tu découvres les bâtiments roses, les terrasses et les jolies rues du centre-ville.
    S.append([
        dict(set=GARE,
             cam=push("full", 0, 60, 1.15, amt=1.05, zk=1.0),
             items=[A("toi", -650, 60, 1.15, holdR=dict(name="suitcase", s=.6), track=[dict(t=0, expr="happy"), dict(t=0, to=0, dur=1.0, gait="walk"), dict(t=1.0, act="lookAround")])],
             ui=[tag("DESCENTE DU TRAIN", t0=.1, y=230, size=70, tilt=-3)], sfx=[sfx("pop", .1)]),
        dict(cut="bâtiments", set=TLS, dof=0,
             cam=[dict(t=0, x=-700, y=-900, z=.72), dict(t="@end", x=-200, y=-900, z=.76)],
             ui=[tag("LES BÂTIMENTS ROSES", t0=0, y=230, size=72, tilt=-3)], sfx=[sfx("sparkle", 0)]),
        dict(cut="terrasses", set=TERR, dof=0,
             cam=static(-400, -640, .82, 1.06),
             items=[A("t1", -620, 140, 1.15, sit=1, track=[dict(t=0, expr="joy"), dict(t=0, act="laugh")]), A("t3", -200, 140, 1.15, sit=1, track=[dict(t=0, expr="happy"), dict(t=0, talk=2)]),
                    A("papa", 300, 140, 1.15, sit=1, track=[dict(t=0, expr="laugh"), dict(t=0, act="laugh")]),
                    P("table", -400, 250, 1.0, w=700, h=220, cloth="#2fb59a", z=300), P("drink", -560, 50, .8, z=301, color="#ff9a3c"), P("drink", -260, 50, .8, z=301, color="#ffd23f")],
             ui=[tag("LES TERRASSES", t0=0, y=230, size=82, tilt=3)], sfx=[sfx("pop", 0)]),
        dict(cut="jolies", set=dict(name="toulouse", capitole=True), dof=0,
             cam=[dict(t=0, x=0, y=-800, z=.66), dict(t="@end", x=0, y=-760, z=.72)],
             items=[A("t2", -700, 60, 1.15, track=[dict(t=0, expr="happy"), dict(t=0, to=-200, dur=2.0, gait="walk")]), A("collegue2", 800, 60, 1.15, track=[dict(t=0, expr="happy"), dict(t=0, to=400, dur=2.0, gait="walk")])],
             ui=[tag("LES JOLIES RUES", t0=0, y=230, size=80, tilt=-3)], sfx=[sfx("pop", 0)]),
    ])

    # 3 Tu regardes autour de toi.
    S.append([
        dict(set=TLS, dof=5,
             cam=push("med", 0, 60, 1.15, amt=1.1),
             items=[A("toi", 0, 60, 1.15, track=[dict(t=0, expr="surprise"), dict(t=0, act="lookAround")])],
             sfx=[sfx("whoosh", 0, -24)]),
    ])

    # 4 Il fait beau, les gens sont dehors et tout semble tranquille.
    S.append([
        dict(set=TERR,
             cam=push("full", 0, 60, 1.15, amt=1.05, zk=.85),
             items=[A("t2", -800, 60, 1.15, z=5, track=[dict(t=0, expr="happy"), dict(t=0, to=-450, dur=2.5, gait="walk")]),
                    A("t5", 750, 60, 1.15, z=5, track=[dict(t=0, expr="joy"), dict(t=0, act="wave", side="R")]),
                    A("toi", 0, 90, 1.15, z=20, track=[dict(t=0, expr="joy"), dict(t="@tranquille", act="stretch")])],
             ui=[tag("IL FAIT BEAU", t0="@beau", y=230, size=86, tilt=-3), tag("TOUT EST TRANQUILLE", t0="@tranquille", y=340, size=66, tilt=3)],
             sfx=[sfx("birds", 0, -26), sfx("pop", "@beau"), sfx("pop", "@tranquille")]),
    ])

    # 5 Tu te dis que tu vas passer les meilleures années de ta vie.
    S.append([
        dict(set=TLS, dof=5,
             cam=push("med", 0, 60, 1.15, amt=1.1),
             items=[A("toi", 0, 60, 1.15, track=[dict(t=0, expr="love"), dict(t="@meilleures", act="cheer", expr="joy"), dict(t="@meilleures", hop=34)])],
             fx=[dict(kind="confetti", t0="@meilleures")],
             ui=[tag("LES MEILLEURES ANNÉES", t0="@meilleures", y=250, size=66, tilt=-3)], sfx=[sfx("sparkle", "@meilleures")]),
    ])

    # 6 Premier problème, ton appartement.
    S.append([
        dict(set=dict(name="plain", color="#e8433b", rays="#ffffff"), dof=0,
             cam=push("med", 0, 60, 1.15, amt=1.1),
             items=[A("toi", 0, 60, 1.15, track=[dict(t=0, expr="worried"), dict(t="@appartement", act="scared", sym="sweat")])],
             ui=[tag("PROBLÈME N°1", t0="@Premier", y=230, size=90, tilt=-3), tag("L'APPARTEMENT", t0="@appartement", y=350, size=76, tilt=3)],
             sfx=[sfx("pop", "@Premier"), sfx("boom", "@appartement")]),
    ])

    # 7 Tu trouves un studio à 650 euros par mois.
    S.append([
        dict(set=PLAIN("#d7ecfb", "#c3e2f8"), dof=0,
             cam=static(0, -560, 1.0, 1.06),
             items=[phone_insert("STUDIO\nTOULOUSE\n\n650 € / MOIS")],
             ui=[tag("650 € !", t0="@euros", y=1420, size=110, tilt=-4)], sfx=[sfx("pop", 0), sfx("boom", "@euros")]),
    ])

    # 8 25 mètres carrés, une cuisine minuscule et une fenêtre qui donne directement sur la cour du voisin.
    S.append([
        dict(set=STUDIO,
             cam=push("full", 0, 60, 1.15, amt=1.05, zk=1.0),
             items=[A("toi", -250, 60, 1.15, track=[dict(t=0, expr="shock"), dict(t=0, act="lookAround")])],
             ui=[tag("25 m²", t0=0, y=250, size=120, tilt=3)], sfx=[sfx("boom", 0)]),
        dict(cut="cuisine", set=STUDIO, dof=0,
             cam=static(850, -560, 1.0, 1.06),
             items=[A("toi", 1100, 60, 1.15, track=[dict(t=0, expr="shock"), dict(t=0, act="point", side="R", look=-.4), dict(t=.2, sym="sweat")])],
             ui=[tag("CUISINE MINUSCULE", t0=0, y=230, size=72, tilt=-3)], sfx=[sfx("pop", 0)]),
        dict(cut="fenêtre", set=PLAIN("#f2e6d8", "#ead9c4"), dof=0,
             cam=static(0, -600, 1.0, 1.05),
             items=[P("cityWindow", 0, -620, 2.2, pop=0)],
             ui=[tag("VUE SUR…", t0=0, y=230, size=90, tilt=-3), tag("LA COUR DU VOISIN", t0="@cour", y=1440, size=74, tilt=3)],
             sfx=[sfx("pop", 0), sfx("boom", "@voisin")]),
    ])

    # 9 Mais bon, tu te dis que c'est le prix de la liberté.
    S.append([
        dict(set=STUDIO, dof=6,
             cam=push("med", 0, 60, 1.15, amt=1.08),
             items=[A("toi", 0, 60, 1.15, track=[dict(t=0, expr="embarrassed"), dict(t=0, act="shrug"), dict(t="@liberté", act="armsUp", expr="joy")])],
             ui=[tag("LE PRIX DE LA LIBERTÉ", t0="@prix", y=250, size=64, tilt=-3)], sfx=[sfx("sparkle", "@liberté")]),
    ])

    # 10 Le lendemain, tu dois aller en cours.
    S.append([
        dict(set=TLS,
             cam=push("full", 0, 60, 1.15, amt=1.05, zk=1.0),
             items=[A("toi", -700, 60, 1.15, holdR=BAG, track=[dict(t=0, expr="sleepy"), dict(t=0, to=150, dur=1.6, gait="walk")])],
             ui=[tag("LE LENDEMAIN", t0=.05, y=230, size=86, tilt=-3), tag("EN COURS", t0="@cours", y=340, size=80, tilt=3)],
             sfx=[sfx("pop", .05), sfx("pop", "@cours")]),
    ])

    # 11 Tu prends le métro.
    S.append([
        dict(set=METRO,
             cam=push("full", 0, 60, 1.15, amt=1.05, zk=1.0),
             items=[A("toi", -330, 60, 1.15, holdR=BAG, track=[dict(t=0, expr="neutral"), dict(t=0, to=0, dur=.6, gait="walk")])],
             ui=[tag("LE MÉTRO", t0="@métro", y=230, size=90, tilt=-3)], sfx=[sfx("pop", "@métro")]),
    ])

    # 12 Il est 8 heures du matin.
    S.append([
        dict(set=dict(name="metro", sign="MÉTRO A", clock="08:00"), dof=0,
             cam=static(670, -1445, 1.6, 1.08),
             ui=[tag("8 H DU MATIN", t0="@heures", y=1420, size=90, tilt=-3)], sfx=[sfx("pop", "@heures")]),
    ])

    # 13 Tout le monde se dirige vers la même station.
    WALKERS = [A(n, x0, 60, 1.15, z=i, track=[dict(t=0, expr=e), dict(t=0, to=x0 + 900, dur=1.7, gait="walk")]) for i, (n, x0, e) in enumerate(
        [("t1", -1300, "sleepy"), ("t4", -1000, "annoyed"), ("collegue2", -700, "sleepy"), ("t5", -400, "neutral"), ("papa", -100, "annoyed")])]
    S.append([
        dict(set=METRO,
             cam=push("full", 0, 60, 1.15, amt=1.05, zk=.8),
             items=WALKERS + [A("toi", 200, 120, 1.15, z=20, holdR=BAG, track=[dict(t=0, expr="shock", look=-.6), dict(t="@même", sym="sweat")])],
             ui=[tag("TOUT LE MONDE", t0="@Tout", y=230, size=86, tilt=-3), tag("LA MÊME STATION", t0="@même", y=340, size=72, tilt=3)],
             sfx=[sfx("steps", 0, -24), sfx("pop", "@Tout"), sfx("pop", "@même")]),
    ])

    TRAIN = lambda t0, t1: P("metroTrain", 0, -60, 1.0, z=20, full=True, keys=[dict(t=t0, x=-2800), dict(t=t1, x=2800, ease="linear")])
    # 14 Tu attends une rame, puis une autre.
    S.append([
        dict(set=METRO,
             cam=push("full", 0, 60, 1.15, amt=1.04, zk=.75),
             items=[TRAIN(0, "@puis"), TRAIN("@puis", "@end"), A("toi", 0, 150, 1.15, z=200, holdR=BAG, track=[dict(t=0, expr="annoyed"), dict(t="@puis", expr="angry", sym="anger")])],
             ui=[tag("RAME 1 : PLEINE", t0=.1, y=230, size=72, tilt=-3), tag("RAME 2 : PLEINE", t0="@autre", y=340, size=72, tilt=3)],
             sfx=[sfx("whoosh", 0, -20), sfx("whoosh", "@puis", -20)]),
    ])

    # 15 Finalement, tu arrives tellement serré que ton sac à dos appartient officiellement à trois inconnus.
    PACK = [A("t1", -330, 60, 1.15, track=[dict(t=0, expr="annoyed")]), A("t4", 330, 60, 1.15, track=[dict(t=0, expr="pain")]),
            A("collegue", -170, 90, 1.15, z=-5, track=[dict(t=0, expr="sleepy")]), A("t5", 170, 90, 1.15, z=-5, track=[dict(t=0, expr="pain")])]
    S.append([
        dict(set=WAGON,
             cam=push("full", 0, 60, 1.15, amt=1.06, zk=.95), shake=[dict(t="@serré", amt=6, dur=.4)],
             items=PACK + [A("toi", 0, 70, 1.15, z=10, track=[dict(t=0, expr="pain"), dict(t=0, act="hands", rx=-30, ry=-330, lx=30, ly=-330), dict(t="@serré", sym="sweat")])],
             ui=[tag("TELLEMENT SERRÉ", t0="@serré", y=230, size=80, tilt=-3)], sfx=[sfx("pop", "@serré")]),
        dict(cut="sac", set=WAGON, dof=0,
             cam=static(0, -560, .95, 1.05),
             items=[A("t1", -360, 60, 1.15, z=1, track=[dict(t=0, expr="smug"), dict(t=0, act="reach", side="L")]),
                    A("t4", 360, 60, 1.15, z=1, track=[dict(t=0, expr="smug"), dict(t=0, act="reach", side="R")]),
                    A("collegue2", 0, 120, 1.15, z=2, track=[dict(t=0, expr="smug"), dict(t=0, act="holdUp", side="R")]),
                    P("schoolbag", 0, -1000, 1.2, z=30, text="", pop=0)],
             ui=[tag("TON SAC À DOS", t0=0, y=230, size=80, tilt=3), tag("3 INCONNUS", t0="@trois", y=1440, size=96, tilt=-3)],
             sfx=[sfx("pop", 0), sfx("boom", "@inconnus")]),
    ])

    # 16 Tu décides de prendre ton vélo le lendemain.
    S.append([
        dict(set=TLS,
             cam=[dict(t=0, x=-200, y=-430, z=1.0), dict(t="@end", x=200, y=-430, z=1.05)],
             items=[P("bike", 0, 60, 1.0, z=29, keys=[dict(t=0, x=-200), dict(t="@end", x=200)]),
                    A("toi_ete", -250, -190, 1.15, sit=1, z=30, track=[dict(t=0, expr="joy"), dict(t=0, act="hands", rx=160, ry=-330, lx=220, ly=-330), dict(t=0, to=150, dur=1.8, gait="slide")])],
             ui=[tag("LE VÉLO", t0="@vélo", y=230, size=100, tilt=-3)], sfx=[sfx("pop", "@vélo")]),
    ])

    # 17 Mais le soleil tape déjà fort.
    S.append([
        dict(set=dict(name="plain", color="#ff8a2a", rays="#ffd23f"), dof=0,
             cam=static(0, -560, 1.0, 1.1), shake=[dict(t="@tape", amt=8, dur=.3)],
             items=[P("sun", 0, -640, 2.4, pop=0)],
             ui=[tag("LE SOLEIL TAPE", t0="@soleil", y=1440, size=86, tilt=-3)], sfx=[sfx("riser", 0, -20), sfx("boom", "@tape")]),
    ])

    # 18 Tu pédales pendant vingt minutes et tu arrives en cours complètement trempé de sueur.
    S.append([
        dict(set=HEATSET, dof=4, fx=[HOT],
             cam=[dict(t=0, x=-50, y=-500, z=1.25), dict(t="@arrives", x=-50, y=-500, z=1.35)],
             items=[P("bike", 0, 60, 1.0, z=29), A("toi_ete", -50, -190, 1.15, sit=1, z=30, track=[dict(t=0, expr="pain"), dict(t=0, act="hands", rx=160, ry=-330, lx=220, ly=-330), dict(t=0, sym="sweat"), dict(t="@minutes", shiver=1.0)])],
             ui=[tag("20 MINUTES", t0="@minutes", y=230, size=90, tilt=-3)], sfx=[sfx("pop", "@minutes")]),
        dict(cut="arrives", set=dict(name="classroom"), dof=5, fx=[HOT],
             cam=push("med", 0, 60, 1.15, amt=1.1),
             items=[A("toi_ete", 0, 60, 1.15, holdR=BAG, track=[dict(t=0, expr="pain"), dict(t=0, sym="sweat"), dict(t=0, shiver=.8), dict(t="@trempé", act="facepalm", side="L")])],
             ui=[tag("TREMPÉ DE SUEUR", t0="@trempé", y=250, size=76, tilt=3)], sfx=[sfx("boom", "@trempé")]),
    ])

    # 19 Et ce n'est que le mois de juin.
    S.append([
        dict(set=PLAIN("#ffe9a8", "#ffdc85"), dof=0,
             cam=static(0, -560, 1.0, 1.08),
             items=[P("calendar", 0, -640, 2.0, top="JUIN", day="15", pop=0)],
             ui=[tag("SEULEMENT JUIN ?!", t0="@juin", y=1440, size=86, tilt=-3)], sfx=[sfx("pop", 0), sfx("boom", "@juin")]),
    ])

    # 20 L'été arrive vraiment.
    S.append([
        dict(set=HEATSET, fx=[HOT],
             cam=[dict(t=0, x=0, y=-1100, z=.62), dict(t="@end", x=0, y=-900, z=.68)],
             ui=[tag("L'ÉTÉ", t0="@été", y=230, size=120, tilt=-3)], sfx=[sfx("riser", 0, -22)]),
    ])

    # 21 Il fait 38 degrés.
    S.append([
        dict(set=dict(name="plain", color="#ff8a2a", rays="#ffd23f"), dof=0,
             cam=static(0, -560, 1.0, 1.08), shake=[dict(t="@degrés", amt=8, dur=.3)],
             items=[P("thermo", -150, -120, 1.0, text="38°", pk=dict(v=[[0, .3], ["@degrés", .92, "out"]]))],
             sfx=[sfx("riser", 0, -20)]),
    ])

    # 22 Ton appartement devient un four.
    S.append([
        dict(set=STUDIO, fx=[HOT, dict(kind="tint", color="rgba(255,80,20,.12)", t0="@four")],
             cam=push("full", 0, 60, 1.15, amt=1.06, zk=1.0),
             items=[A("toi_ete", 0, 60, 1.15, track=[dict(t=0, expr="pain"), dict(t=0, sym="sweat"), dict(t="@four", shiver=1.0, expr="cry")])],
             ui=[tag("UN FOUR", t0="@four", y=230, size=110, tilt=-3)], sfx=[sfx("boom", "@four")]),
    ])

    # 23 Tu ouvres les fenêtres, mais l'air chaud entre comme s'il payait lui aussi le loyer.
    S.append([
        dict(set=STUDIO, fx=[HOT],
             cam=[dict(t=0, x=0, y=-640, z=1.3), dict(t="@air", x=0, y=-660, z=1.38)],
             items=[A("toi_ete", 0, 60, 1.15, back=True, track=[dict(t=0, expr="happy"), dict(t=0, act="armsUp")])],
             ui=[tag("J'OUVRE !", t0="@ouvres", y=1440, size=90, tilt=-3)], sfx=[sfx("creak", "@ouvres")]),
        dict(cut="air", set=STUDIO, dof=5, fx=[HOT, dict(kind="lines", t0=0)],
             cam=push("med", 0, 60, 1.15, amt=1.1),
             items=[A("toi_ete", 0, 60, 1.15, track=[dict(t=0, expr="shock"), dict(t=0, sym="sweat"), dict(t="@payait", act="hands", rx=-120, ry=-430, lx=-60, ly=-300), dict(t="@loyer", expr="annoyed")])],
             ui=[tag("L'AIR CHAUD", t0=0, y=230, size=90, tilt=-3), tag("PAIE LE LOYER ?", t0="@loyer", y=340, size=80, tilt=3)],
             sfx=[sfx("wind", 0, -22), sfx("pop", "@loyer")]),
    ])

    # 24 Le week-end, tu veux sortir avec tes amis.
    S.append([
        dict(set=TLS,
             cam=push("full", 0, 60, 1.15, amt=1.05, zk=.85),
             items=[A("t2", -700, 60, 1.15, track=[dict(t=0, expr="joy"), dict(t=0, to=-450, dur=1.2, gait="walk"), dict(t="@amis", act="wave", side="L")]),
                    A("t3", 750, 60, 1.15, track=[dict(t=0, expr="happy"), dict(t=0, to=450, dur=1.2, gait="walk")]),
                    A("toi_ete", 0, 90, 1.15, z=20, track=[dict(t=0, expr="joy"), dict(t="@sortir", act="cheer")])],
             ui=[tag("LE WEEK-END", t0=.05, y=230, size=90, tilt=-3)], sfx=[sfx("pop", .05), sfx("cheer", "@amis", -26)]),
    ])

    TABLE = lambda pv=0: [P("table", 0, 250, 1.0, w=1200, h=220, cloth="#2fb59a", z=300),
                     P("drink", -300, 50, .8, z=301, color="#ff9a3c", pop=pv), P("drink", 0, 50, .8, z=301, color="#ffd23f", pop=pv), P("drink", 300, 50, .8, z=301, color="#e8433b", pop=pv)]
    FRIENDS = lambda e="joy": [A("t2", -330, 120, 1.15, sit=1, z=5, track=[dict(t=0, expr=e), dict(t=0, act="laugh")]), A("t3", 330, 120, 1.15, sit=1, z=5, track=[dict(t=0, expr=e), dict(t=0, talk=1.5)])]
    # 25 Vous allez boire un verre sur une terrasse.
    S.append([
        dict(set=TERR,
             cam=push("full", 0, 120, 1.15, amt=1.06, zk=.95, sit=True),
             items=FRIENDS() + [A("toi_ete", 0, 120, 1.15, sit=1, z=10, track=[dict(t=0, expr="joy"), dict(t="@verre", act="cheer")])] + TABLE("@verre"),
             ui=[tag("UN VERRE EN TERRASSE", t0="@terrasse", y=230, size=66, tilt=-3)], sfx=[sfx("pop", "@verre"), sfx("ding", "@terrasse", -24)]),
    ])

    # 26 Tu commandes tranquillement.
    S.append([
        dict(set=TERR, dof=5,
             cam=static(230, -520, 1.0, 1.06),
             items=[A("serveur", 520, 60, 1.15, track=[dict(t=0, expr="happy"), dict(t=0, act="write", side="R")]),
                    A("toi_ete", 0, 120, 1.15, sit=1, z=10, track=[dict(t=0, expr="happy"), dict(t=0, act="explain", side="L", look=.5), dict(t=0, talk=1.0)])],
             ui=[tag("TRANQUILLE", t0="@tranquillement", y=230, size=90, tilt=-3)], sfx=[sfx("pop", "@tranquillement")]),
    ])

    # 27 Puis l'addition arrive.
    S.append([
        dict(set=dict(name="plain", color="#e8433b", rays="#ffffff"), dof=0,
             cam=static(0, -560, 1.0, 1.06), shake=[dict(t="@arrive", amt=10, dur=.3)],
             items=[P("bill", 0, -720, 1.4, items=[["3 VERRES", "27 €"], ["TAPAS", "14 €"], ["CAFÉ", "3 €"]], total="44 €", pop=0)],
             ui=[tag("L'ADDITION", t0="@addition", y=1470, size=96, tilt=-4)], sfx=[sfx("boom", "@arrive")]),
    ])

    # 28 Tu regardes ton compte bancaire et tu te rappelles que tu dois encore payer les courses.
    S.append([
        dict(set=PLAIN("#ffe0e0", "#ffcccc"), dof=0,
             cam=static(0, -560, 1.0, 1.06),
             items=[phone_insert("MA BANQUE\n\nSOLDE :\n12,40 €", color="#fff1f1", tc="#e8433b")],
             ui=[tag("TON COMPTE", t0="@compte", y=1420, size=90, tilt=-3)], sfx=[sfx("pop", 0), sfx("boom", "@bancaire")]),
        dict(cut="rappelles", set=TERR, dof=6,
             cam=push("med", 0, 120, 1.15, amt=1.1, sit=True),
             items=[A("toi_ete", 0, 120, 1.15, sit=1, z=10, track=[dict(t=0, expr="worried"), dict(t="@courses", act="facepalm", side="R", expr="pain"), dict(t="@courses", sym="sweat")])] + TABLE(),
             ui=[tag("ET LES COURSES…", t0="@courses", y=250, size=80, tilt=3)], sfx=[sfx("pop", "@courses")]),
    ])

    LILLE = dict(name="lyon", winter=True, bridge=False, basX=4000)
    # 29 Ton cousin de Lille t'appelle.
    S.append([
        dict(set=LILLE, dof=5, fx=[dict(kind="rain", t0=0, n=30)],
             cam=push("med", 0, 60, 1.15, amt=1.08),
             items=[A("cousin", 0, 60, 1.15, holdL=PHONE, track=[dict(t=0, expr="happy"), dict(t=0, act="show", side="L"), dict(t="@appelle", talk=.8)])],
             ui=[tag("TON COUSIN DE LILLE", t0="@cousin", y=230, size=70, tilt=-3)], sfx=[sfx("ding", "@appelle")]),
    ])

    # 30 Il te dit qu'il fait 17 degrés chez lui.
    S.append([
        dict(set=dict(name="plain", color="#7fbde8", rays="#bfe6fb"), dof=0,
             cam=static(0, -560, 1.0, 1.08),
             items=[P("thermo", -150, -120, 1.0, text="17°", pk=dict(v=[[0, .1], ["@degrés", .45, "out"]]))],
             ui=[tag("CHEZ LUI", t0="@chez", y=1440, size=90, tilt=3)], sfx=[sfx("pop", "@degrés"), sfx("pop", "@chez")]),
    ])

    # 31 Toi, tu es devant ton ventilateur, avec une bouteille d'eau froide sur la tête.
    S.append([
        dict(set=STUDIO, fx=[HOT],
             cam=push("full", 0, 60, 1.15, amt=1.06, zk=1.0),
             items=[P("fan", -380, 60, 1.0, z=50, speed=18),
                    A("toi_ete", 120, 60, 1.15, track=[dict(t=0, expr="pain", look=-.6), dict(t=0, sym="sweat"), dict(t="@bouteille", expr="sleepy")]),
                    P("waterBottle", -60, -735, 1.0, z=60, rot=90, drops=True, pop="@bouteille")],
             ui=[tag("LE VENTILATEUR", t0="@ventilateur", y=1440, size=80, tilt=-3), tag("EAU FROIDE SUR LA TÊTE", t0="@tête", y=1560, size=60, tilt=3)],
             sfx=[sfx("wind", 0, -26), sfx("pop", "@ventilateur"), sfx("pop", "@bouteille")]),
    ])

    # 32 Mais malgré tout, tu commences à aimer Toulouse.
    S.append([
        dict(set=dict(name="toulouse", capitole=True), dof=3,
             cam=push("full", 0, 60, 1.15, amt=1.06, zk=1.0),
             items=[A("toi_ete", 0, 60, 1.15, track=[dict(t=0, expr="love"), dict(t="@aimer", act="hug")])],
             fx=[dict(kind="hearts", t0="@aimer")],
             ui=[tag("TU AIMES TOULOUSE", t0="@aimer", y=230, size=80, tilt=-3)], sfx=[sfx("sparkle", "@aimer")]),
    ])

    # 33 Tu connais les rues, les habitudes et même les raccourcis.
    S.append([
        dict(set=TLS,
             cam=[dict(t=0, x=-300, y=-480, z=1.15), dict(t="@end", x=300, y=-480, z=1.2)],
             items=[A("toi_ete", -700, 60, 1.15, track=[dict(t=0, expr="smug"), dict(t=0, to=600, dur=2.7, gait="walk")])],
             ui=[tag("LES RUES", t0="@rues", y=230, size=90, tilt=-3), tag("LES HABITUDES", t0="@habitudes", y=340, size=80, tilt=3), tag("LES RACCOURCIS", t0="@raccourcis", y=450, size=76, tilt=-3)],
             sfx=[sfx("pop", "@rues"), sfx("pop", "@habitudes"), sfx("pop", "@raccourcis")]),
    ])

    # 34 Et maintenant, quand quelqu'un critique ta ville, tu la défends immédiatement.
    S.append([
        dict(set=TLS, dof=5,
             cam=push("med", 0, 60, 1.15, amt=1.08),
             items=[A("collegue", 0, 60, 1.15, track=[dict(t=0, expr="smug"), dict(t="@critique", act="explain"), dict(t="@critique", talk=1.2)])],
             ui=[bubble("Toulouse ?\nBof…", "@critique", 560, 470, 60)]),
        dict(cut="défends", set=TLS, dof=5,
             cam=push("med", 0, 60, 1.15, amt=1.12), punch=[dict(t="@immédiatement", amt=.08)],
             items=[A("toi_ete", 0, 60, 1.15, track=[dict(t=0, expr="furious"), dict(t=0, act="point", side="R"), dict(t=0, sym="anger")])],
             ui=[tag("DÉFENSEUR DE TOULOUSE", t0="@immédiatement", y=250, size=64, tilt=-3)], sfx=[sfx("boom", "@immédiatement")]),
    ])

    # 35 Et toi, tu pourrais vivre à Toulouse ?
    S.append([
        dict(set=dict(name="plain", color="#e8907a", dots="#f0a48c"), dof=0,
             cam=push("med", 0, 60, 1.15, amt=1.06),
             items=[A("toi_ete", 0, 60, 1.15, track=[dict(t=0, expr="happy"), dict(t=0, talk=.6), dict(t="@vivre", act="point", side="L", look=.3)])],
             ui=[tag("ET TOI ?", t0=.05, y=230, size=96, tilt=-3), tag("VIVRE À TOULOUSE ?", t0="@vivre", y=340, size=70, tilt=3)],
             sfx=[sfx("pop", .05), sfx("pop", "@vivre")]),
    ])
    return S
