"""« Pourquoi c'est horrible de vivre à Nice ? » — shot list, cued on the spoken words.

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
NICE = dict(name="nice")
NBEACH = dict(name="nice", beach=True)
ROAD = dict(name="road", sun=True)
BEACH = dict(name="beach")
CAL = dict(name="calanque")
STUDIO = dict(name="studio")
PHONE = dict(name="phone", s=.4, dy=-10)
HOT = dict(kind="tint", color="rgba(255,150,40,.16)", t0=0)


def drive(id, x=0, ground=300, color="#ffd23f", track=(), z=30, keys=None, ap=None):
    """a character seated INSIDE a side-view car: back layer, driver, front layer (door hides the legs)"""
    kw = dict(keys=keys) if keys else {}
    a = A(id, x, ground - 215, 1.15, sit=1, z=z, track=track)
    if ap: a["ap"] = ap
    return [P("carSide", x, ground, 1.0, z=z - 1, color=color, layer="back", **kw), a,
            P("carSide", x, ground, 1.0, z=z + 1, color=color, layer="front", **kw)]


def car_seat(x=0, y=None, track=(), color="#ffd23f", **kw):
    return drive("toi_ete", x, 300, color, track, **kw)


def CARCAM(x=0, z=1.05, amt=1.05):
    return [dict(t=0, x=x, y=-520, z=z), dict(t="@end", x=x, y=-520, z=round(z * amt, 3))]


def phone_insert(text, color="#e8f4ff", tc="#2a4fa8", ts=84):
    return P("phone", 0, -640, 1.0, pop=0, screen=color, text=text, tc=tc, ts=ts, w=620, h=1100, ty=-120)


def direction():
    S = []
    H = "toi_ete"
    SH = dict(glasses="#2b2b30")
    BAGH = dict(name="beachBag", s=.45)

    # 0 Pourquoi c'est horrible de vivre à Nice.
    S.append([
        dict(set=NICE, dof=4,
             cam=push("med", 0, 60, 1.15, amt=1.1), punch=[dict(t="@Nice", amt=.1)],
             items=[A(H, 0, 60, 1.15, track=[dict(t=0, expr="annoyed"), dict(t="@horrible", act="facepalm", side="R"), dict(t="@Nice", sym="sweat")])],
             ui=[tag("NICE", t0="@Nice", y=250, size=130, tilt=-4)], sfx=[sfx("pop", "@Nice")]),
    ])

    # 1 T'as 20 ans et tu viens de t'installer à Nice.
    S.append([
        dict(set=dict(name="gare", sign="NICE VILLE"),
             cam=[dict(t=0, x=-300, y=-520, z=1.05), dict(t="@end", x=-60, y=-520, z=1.12)],
             items=[A(H, -1000, 60, 1.15, holdR=dict(name="suitcase", s=.6), track=[dict(t=0, expr="joy"), dict(t=0, to=-60, dur=1.4, gait="walk"), dict(t="@installer", act="wave", side="L")])],
             ui=[tag("20 ANS", t0="@ans", y=230, size=100, tilt=-3), tag("BIENVENUE À NICE", t0="@installer", y=340, size=72, tilt=3)],
             sfx=[sfx("steps", 0, -26), sfx("pop", "@ans"), sfx("pop", "@installer")]),
    ])

    # 2 Tu descends du train et tu découvres la mer turquoise, les palmiers et la célèbre promenade des Anglais.
    S.append([
        dict(set=dict(name="gare", sign="NICE VILLE"),
             cam=push("full", 0, 60, 1.15, amt=1.05, zk=1.0),
             items=[A(H, -600, 60, 1.15, holdR=dict(name="suitcase", s=.6), track=[dict(t=0, expr="happy"), dict(t=0, to=0, dur=.9, gait="walk"), dict(t=.9, act="lookAround")])],
             ui=[tag("DESCENTE DU TRAIN", t0=.1, y=230, size=70, tilt=-3)], sfx=[sfx("pop", .1)]),
        dict(cut="mer", set=dict(name="nice", palms=False, chairs=False), dof=0,
             cam=[dict(t=0, x=300, y=-900, z=.7), dict(t="@end", x=500, y=-900, z=.74)],
             ui=[tag("LA MER TURQUOISE", t0=0, y=230, size=80, tilt=-3)], sfx=[sfx("waves", 0, -24)]),
        dict(cut="palmiers", set=NICE, dof=0,
             cam=static(-400, -900, .78, 1.06),
             ui=[tag("LES PALMIERS", t0=0, y=230, size=90, tilt=3)], sfx=[sfx("pop", 0)]),
        dict(cut="célèbre", set=NICE, dof=0,
             cam=[dict(t=0, x=-300, y=-540, z=.88), dict(t="@end", x=200, y=-540, z=.92)],
             items=[A("t2", -900, 60, 1.15, track=[dict(t=0, expr="happy"), dict(t=0, to=-400, dur=2.4, gait="walk")]),
                    A("collegue2", 700, 60, 1.15, track=[dict(t=0, expr="joy"), dict(t=0, to=200, dur=2.4, gait="walk")]),
                    A("t5", 200, 120, 1.15, z=5, track=[dict(t=0, expr="joy"), dict(t=0, to=900, dur=2.4, gait="run")])],
             ui=[tag("LA PROMENADE DES ANGLAIS", t0="@promenade", y=230, size=62, tilt=-3)], sfx=[sfx("sparkle", "@promenade")]),
    ])

    # 3 Tu regardes les montagnes au loin.
    S.append([
        dict(set=NICE, dof=3,
             cam=[dict(t=0, x=-500, y=-700, z=.85), dict(t="@end", x=-700, y=-800, z=.9)],
             items=[A(H, -300, 60, 1.15, back=True, track=[dict(t=0, expr="happy")])],
             ui=[tag("LES MONTAGNES", t0="@montagnes", y=230, size=86, tilt=-3)], sfx=[sfx("pop", "@montagnes")]),
    ])

    # 4 Il fait beau.
    S.append([
        dict(set=NICE, dof=5,
             cam=push("med", 0, 60, 1.15, amt=1.1),
             items=[A(H, 0, 60, 1.15, ap=SH, track=[dict(t=0, expr="joy"), dict(t=0, act="stretch")])],
             ui=[tag("IL FAIT BEAU", t0="@beau", y=250, size=96, tilt=-3)], sfx=[sfx("sparkle", "@beau")]),
    ])

    # 5 Les gens sont en terrasse.
    S.append([
        dict(set=NICE, dof=0,
             cam=static(0, -560, .9, 1.06),
             items=[A("t1", -420, 140, 1.15, sit=1, track=[dict(t=0, expr="joy"), dict(t=0, act="laugh")]), A("t3", -150, 140, 1.15, sit=1, track=[dict(t=0, expr="happy"), dict(t=0, talk=1.2)]),
                    A("papa", 200, 140, 1.15, sit=1, track=[dict(t=0, expr="laugh"), dict(t=0, act="laugh")]), A("maman", 460, 140, 1.15, sit=1, track=[dict(t=0, expr="happy"), dict(t=0, act="eat", side="L")]),
                    P("table", -280, 250, 1.0, w=600, h=220, cloth="#2f7fd8", z=300), P("table", 330, 250, 1.0, w=600, h=220, cloth="#2f7fd8", z=300)],
             ui=[tag("EN TERRASSE", t0="@terrasse", y=230, size=90, tilt=3)], sfx=[sfx("pop", "@terrasse")]),
    ])

    # 6 Tu te dis que tu viens probablement de prendre la meilleure décision de ta vie.
    S.append([
        dict(set=NICE, dof=5,
             cam=push("med", 0, 60, 1.15, amt=1.1),
             items=[A(H, 0, 60, 1.15, ap=SH, track=[dict(t=0, expr="love"), dict(t="@meilleure", act="cheer", expr="joy"), dict(t="@meilleure", hop=34)])],
             fx=[dict(kind="confetti", t0="@meilleure")],
             ui=[tag("MEILLEURE DÉCISION", t0="@meilleure", y=250, size=74, tilt=-3)], sfx=[sfx("sparkle", "@meilleure")]),
    ])

    # 7 Premier problème, le logement.
    S.append([
        dict(set=dict(name="plain", color="#e8433b", rays="#ffffff"), dof=0,
             cam=push("med", 0, 60, 1.15, amt=1.1),
             items=[A(H, 0, 60, 1.15, track=[dict(t=0, expr="worried"), dict(t="@logement", act="scared", sym="sweat")])],
             ui=[tag("PROBLÈME N°1", t0="@Premier", y=230, size=90, tilt=-3), tag("LE LOGEMENT", t0="@logement", y=350, size=80, tilt=3)],
             sfx=[sfx("pop", "@Premier"), sfx("boom", "@logement")]),
    ])

    # 8 Tu trouves un appartement à 900 euros par mois.
    S.append([
        dict(set=PLAIN("#d7ecfb", "#c3e2f8"), dof=0,
             cam=static(0, -560, 1.0, 1.06),
             items=[phone_insert("APPART\nNICE\n\n900 € / MOIS")],
             ui=[tag("900 € !", t0="@euros", y=1420, size=110, tilt=-4)], sfx=[sfx("pop", 0), sfx("boom", "@euros")]),
    ])

    # 9 Tu visites.  10 22 mètres carrés.
    S.append([
        dict(set=STUDIO,
             cam=push("full", 0, 60, 1.15, amt=1.05, zk=1.0),
             items=[A(H, -450, 60, 1.15, track=[dict(t=0, expr="happy"), dict(t=0, to=0, dur=.5, gait="walk")])],
             ui=[tag("LA VISITE", t0=0, y=230, size=90, tilt=-3)], sfx=[sfx("pop", 0)]),
    ])
    S.append([
        dict(set=STUDIO, dof=5,
             cam=push("med", 0, 60, 1.15, amt=1.1), shake=[dict(t="@mètres", amt=6, dur=.3)],
             items=[A(H, 0, 60, 1.15, track=[dict(t=0, expr="shock"), dict(t=0, act="lookAround")])],
             ui=[tag("22 m²", t0=0, y=250, size=130, tilt=3)], sfx=[sfx("boom", 0)]),
    ])

    # 11 Une cuisine tellement petite que tu peux toucher le frigo depuis ton lit.
    S.append([
        dict(set=STUDIO, dof=0,
             cam=static(150, -470, 1.2, 1.06),
             items=[P("bedSide", -120, 60, 1.0, z=5), P("fridge", 430, 60, .9, z=4),
                    A(H, -150, -10, 1.15, sit=1, z=10, track=[dict(t=0, expr="neutral"), dict(t="@toucher", act="reach", side="L", look=.6), dict(t="@frigo", expr="smug")])],
             ui=[tag("CUISINE MINI", t0="@cuisine", y=230, size=90, tilt=-3), tag("LE FRIGO DEPUIS LE LIT", t0="@frigo", y=340, size=62, tilt=3)],
             sfx=[sfx("pop", "@cuisine"), sfx("pop", "@frigo")]),
    ])

    # 12 Mais l'agent immobilier te rappelle que tu es à Nice.
    S.append([
        dict(set=STUDIO, dof=6,
             cam=push("med", 0, 60, 1.15, amt=1.08),
             items=[A("collegue", 0, 60, 1.15, track=[dict(t=0, expr="smug"), dict(t="@rappelle", act="present", side="L"), dict(t="@rappelle", talk=1.4), dict(t="@Nice", sym="stars")])],
             ui=[tag("L'AGENT IMMOBILIER", t0="@agent", y=1460, size=66, tilt=-3), bubble("Vous êtes\nà Nice !", "@rappelle", 560, 470, 64)],
             sfx=[sfx("pop", "@agent"), sfx("sparkle", "@Nice")]),
    ])

    # 13 Comme si ça expliquait tout.
    S.append([
        dict(set=STUDIO, dof=6,
             cam=push("cu", 0, 60, 1.15, amt=1.12),
             items=[A(H, 0, 60, 1.15, track=[dict(t=0, expr="annoyed"), dict(t=.3, act="facepalm", side="R")])],
             ui=[tag("…ÇA EXPLIQUE TOUT ?", t0="@expliquait", y=300, size=70, tilt=-3)], sfx=[sfx("pop", "@expliquait")]),
    ])

    # 14 Le lendemain, tu veux aller à la plage.
    S.append([
        dict(set=NICE,
             cam=push("full", 0, 60, 1.15, amt=1.05, zk=1.0),
             items=[A(H, 0, 60, 1.15, ap=SH, track=[dict(t=0, expr="joy"), dict(t="@plage", act="armsUp"), dict(t="@plage", hop=30)])],
             ui=[tag("LE LENDEMAIN", t0=.05, y=230, size=86, tilt=-3), tag("LA PLAGE !", t0="@plage", y=340, size=90, tilt=3)],
             sfx=[sfx("pop", .05), sfx("waves", 0, -26), sfx("pop", "@plage")]),
    ])

    # 15 Tu prends ta serviette, tes lunettes et ta crème solaire.
    S.append([
        dict(set=PLAIN("#ffe9a8", "#ffdc85"), dof=0,
             cam=static(0, -560, 1.0, 1.05),
             items=[P("towel", 0, -320, 1.6, rot=-4, color="#2f7fd8", pop="@serviette"), P("shades", -230, -830, 1.3, rot=-10, pop="@lunettes"), P("sunscreen", 250, -760, 2.6, pop="@crème")],
             ui=[tag("SERVIETTE", t0="@serviette", y=1420, size=80, tilt=-3), tag("LUNETTES", t0="@lunettes", x=270, y=210, size=64, tilt=-4), tag("CRÈME", t0="@crème", x=790, y=210, size=70, tilt=4)],
             sfx=[sfx("pop", "@serviette"), sfx("pop", "@lunettes"), sfx("pop", "@crème")]),
    ])

    # 16 Tu arrives sur la promenade.
    S.append([
        dict(set=NICE,
             cam=push("full", 0, 60, 1.15, amt=1.04, zk=1.0),
             items=[A(H, -600, 60, 1.15, ap=SH, holdR=BAGH, track=[dict(t=0, expr="happy"), dict(t=0, to=0, dur=.8, gait="walk")])],
             ui=[tag("LA PROMENADE", t0="@promenade", y=230, size=90, tilt=-3)], sfx=[sfx("steps", 0, -26), sfx("pop", "@promenade")]),
    ])

    def BATHERS(y=0, z=8):
        cast = [("t1", -620), ("t4", -330), ("collegue2", 330), ("t5", 620), ("t3", -900), ("papa", 900)]
        exprs = ["happy", "laugh", "sleepy", "happy", "neutral", "joy"]
        return [A(n, x, y, 1.15, z=z, track=[dict(t=0, expr=e, look=(.4 if x < 0 else -.4))]) for (n, x), e in zip(cast, exprs)]
    CROWD = [P("parasol", -560, -60, .9, z=5, color="#2f7fd8"), P("parasol", 560, -60, .9, z=5, color="#ffd23f")] + BATHERS(60)
    # 17 Il y a déjà des centaines de personnes.
    S.append([
        dict(set=NBEACH,
             cam=push("full", 0, 60, 1.15, amt=1.04, zk=.78),
             items=CROWD + [A(H, 0, 160, 1.15, z=50, ap=SH, holdR=BAGH, track=[dict(t=0, expr="shock"), dict(t="@centaines", sym="sweat")])],
             ui=[tag("DES CENTAINES", t0="@centaines", y=230, size=90, tilt=-3)], sfx=[sfx("boom", "@centaines")]),
    ])

    # 18 Tu cherches un endroit pour t'installer.
    S.append([
        dict(set=NBEACH, dof=4,
             cam=[dict(t=0, x=-300, y=-560, z=.95), dict(t="@end", x=300, y=-560, z=1.0)],
             items=CROWD + [A(H, -500, 160, 1.15, z=50, ap=SH, holdR=BAGH, track=[dict(t=0, expr="worried"), dict(t=0, to=400, dur=1.2, gait="walk"), dict(t=.2, act="lookAround")])],
             ui=[tag("UNE PLACE ?", t0="@endroit", y=230, size=96, tilt=3)], sfx=[sfx("pop", "@endroit")]),
    ])

    # 19 Tu finis coincé entre une famille de touristes et un monsieur qui écoute de la musique sans écouteurs.
    S.append([
        dict(set=NBEACH,
             cam=push("full", 0, 60, 1.15, amt=1.04, zk=.82),
             items=[P("towel", 0, 120, 1.0, z=2, color="#2f7fd8"),
                    A("papa", -560, 60, 1.15, ap=dict(hat=dict(type="cap", color="#e8433b")), holdR=dict(name="camera", s=.5), track=[dict(t=0, expr="joy", look=.6), dict(t=0, act="show", side="R")]),
                    A("maman", -330, 60, 1.15, track=[dict(t=0, expr="laugh", look=.6), dict(t=0, talk=3)]),
                    A("k4", -430, 160, 1.25, z=12, track=[dict(t=0, expr="laugh"), dict(t=0, act="jump")]),
                    A("proprio", 400, 60, 1.15, ap=SH, track=[dict(t=0, expr="joy", look=-.4), dict(t="@musique", act="dance")]),
                    P("speaker", 620, 60, 1.0, z=14, pop="@musique"),
                    A(H, 0, 60, 1.15, ap=SH, z=10, track=[dict(t=0, expr="embarrassed"), dict(t=0, act="hands", rx=-40, ry=-330, lx=40, ly=-330), dict(t="@écouteurs", expr="pain")])],
             ui=[tag("COINCÉ", t0="@coincé", y=230, size=100, tilt=-3), tag("TOURISTES", t0="@touristes", x=300, y=340, size=70, tilt=3), tag("SANS ÉCOUTEURS", t0="@écouteurs", x=720, y=340, size=58, tilt=-3)],
             sfx=[sfx("pop", "@coincé"), sfx("pop", "@touristes"), sfx("pop", "@écouteurs")]),
    ])

    # 20 Tu décides de prendre ta voiture pour aller ailleurs.
    S.append([
        dict(set=ROAD, cam=CARCAM(0, 1.05),
             items=car_seat(0, track=[dict(t=0, expr="determined"), dict(t="@ailleurs", act="wave", side="L")]),
             ui=[tag("LA VOITURE", t0="@voiture", y=230, size=96, tilt=-3)], sfx=[sfx("engine", "@voiture", -26), sfx("pop", "@voiture")]),
    ])

    # 21 Erreur.
    S.append([
        dict(set=dict(name="plain", color="#e8433b", rays="#ffffff"), dof=0,
             cam=push("cu", 0, 60, 1.15, amt=1.15), shake=[dict(t=0, amt=10, dur=.3)],
             items=[A(H, 0, 60, 1.15, track=[dict(t=0, expr="shock"), dict(t=0, sym="!")])],
             ui=[tag("ERREUR", t0=0, y=300, size=130, tilt=-5)], sfx=[sfx("boom", 0)]),
    ])

    TRAFFIC = drive("t4", -1350, color="#4fa3e0", track=[dict(t=0, expr="annoyed")]) + drive("collegue2", 1350, color="#58b368", track=[dict(t=0, expr="sleepy")])
    # 22 Les embouteillages commencent.
    S.append([
        dict(set=ROAD,
             cam=[dict(t=0, x=0, y=-520, z=.8), dict(t="@end", x=0, y=-520, z=.72)],
             items=TRAFFIC + drive("t1", -2700, color="#a77bd8") + drive("t5", 2700, color="#ff7a6b") +
                   car_seat(0, track=[dict(t=0, expr="annoyed"), dict(t="@embouteillages", act="facepalm", side="R")]),
             ui=[tag("EMBOUTEILLAGES", t0="@embouteillages", y=230, size=80, tilt=-3)], sfx=[sfx("engine", 0, -26), sfx("pop", "@embouteillages")]),
    ])

    MOVE = lambda a, b, t0, t1: [dict(t=t0, x=a), dict(t=t1, x=b, ease="inout")]
    # 23 Tu avances de trois mètres.
    S.append([
        dict(set=ROAD, cam=[dict(t=0, x=0, y=-520, z=1.0), dict(t="@end", x=150, y=-520, z=1.0)],
             items=drive("t4", -1350, color="#4fa3e0", track=[dict(t=0, expr="annoyed")]) +
                   drive(H, -150, 300, "#ffd23f", [dict(t=0, expr="determined"), dict(t=0, to=150, dur=.9, gait="slide")], keys=MOVE(-150, 150, 0, .9)),
             ui=[tag("+3 MÈTRES", t0="@mètres", y=230, size=100, tilt=-3)], sfx=[sfx("engine", 0, -24), sfx("pop", "@mètres")]),
    ])
    # 24 Tu t'arrêtes.
    S.append([
        dict(set=ROAD, cam=CARCAM(150, 1.15),
             items=car_seat(150, track=[dict(t=0, expr="annoyed"), dict(t=0, sym="anger")]),
             ui=[tag("STOP.", t0=0, y=230, size=120, tilt=3)], sfx=[sfx("pop", 0)]),
    ])
    # 25 Tu avances encore de deux mètres.
    S.append([
        dict(set=ROAD, cam=[dict(t=0, x=150, y=-520, z=1.0), dict(t="@end", x=300, y=-520, z=1.0)],
             items=drive("collegue2", 1500, color="#58b368", track=[dict(t=0, expr="sleepy")]) +
                   drive(H, 150, 300, "#ffd23f", [dict(t=0, expr="pain"), dict(t=0, to=350, dur=.8, gait="slide")], keys=MOVE(150, 350, 0, .8)),
             ui=[tag("+2 MÈTRES", t0="@mètres", y=230, size=100, tilt=-3)], sfx=[sfx("engine", 0, -24), sfx("pop", "@mètres")]),
    ])

    # 26 Pendant ce temps, ton GPS t'annonce que tu arriveras dans 45 minutes.
    S.append([
        dict(set=ROAD, dof=6, cam=[dict(t=0, x=0, y=-470, z=1.7), dict(t="@GPS", x=0, y=-470, z=1.8)],
             items=car_seat(0, track=[dict(t=0, expr="sleepy"), dict(t=0, act="facepalm", side="R")]),
             sfx=[sfx("pop", "@GPS")]),
        dict(cut="annonce", set=PLAIN("#dff5e3", "#c8ecd0"), dof=0,
             cam=static(0, -560, 1.0, 1.06),
             items=[phone_insert("GPS\n\nARRIVÉE\nDANS 45 MIN", color="#effbf1", tc="#2f8f4a")],
             ui=[tag("45 MINUTES", t0="@minutes", y=1420, size=100, tilt=-3)], sfx=[sfx("ding", 0), sfx("boom", "@minutes")]),
    ])

    TBL = [P("table", 0, 230, 1.0, w=1100, h=240, cloth="#2f7fd8", z=300)]
    # 27 À midi, tu veux manger dans un restaurant avec vue sur la mer.
    S.append([
        dict(set=dict(name="nice", palms=False, chairs=False), dof=0,
             cam=static(-100, -520, 1.0, 1.06),
             items=[A(H, -900, 60, 1.15, ap=SH, track=[dict(t=0, expr="love"), dict(t=0, to=-150, dur=1.2, gait="walk"), dict(t="@mer", act="present", side="L")]),
                    A("serveur", 330, 60, 1.15, track=[dict(t=0, expr="happy"), dict(t="@restaurant", act="present", side="R")])],
             ui=[tag("MIDI", t0=.05, y=230, size=100, tilt=-3), tag("VUE SUR LA MER", t0="@vue", y=340, size=80, tilt=3)],
             sfx=[sfx("pop", .05), sfx("waves", 0, -26), sfx("sparkle", "@mer")]),
    ])

    # 28 Tu commandes tranquillement.
    S.append([
        dict(set=dict(name="nice", palms=False, chairs=False), dof=5,
             cam=push("med", 0, 90, 1.15, amt=1.08, sit=True),
             items=TBL + [A(H, 0, 90, 1.15, sit=1, ap=SH, holdR=dict(name="book", s=1.1, color="#2f7fd8"), track=[dict(t=0, expr="happy"), dict(t=0, act="show", side="R"), dict(t=.2, talk=1.0)])],
             ui=[tag("TRANQUILLE", t0="@tranquillement", y=250, size=90, tilt=-3)], sfx=[sfx("pop", "@tranquillement")]),
    ])

    # 29 Puis l'addition arrive.
    S.append([
        dict(set=dict(name="plain", color="#e8433b", rays="#ffffff"), dof=0,
             cam=static(0, -560, 1.0, 1.06), shake=[dict(t="@arrive", amt=10, dur=.3)],
             items=[P("bill", 0, -720, 1.4, items=[["SALADE", "26 €"], ["POISSON", "44 €"], ["EAU", "9 €"]], total="79 €", pop=0)],
             ui=[tag("L'ADDITION", t0="@addition", y=1470, size=96, tilt=-4)], sfx=[sfx("boom", "@arrive")]),
    ])

    # 30 Tu regardes le montant.
    S.append([
        dict(set=dict(name="nice", palms=False, chairs=False), dof=6,
             cam=push("cu", 0, 90, 1.15, amt=1.15, sit=True),
             items=TBL + [A(H, 0, 90, 1.15, sit=1, track=[dict(t=0, expr="shock"), dict(t=0, sym="sweat"), dict(t="@montant", shiver=1.0)])],
             ui=[tag("79 € ?!", t0="@montant", y=300, size=110, tilt=-4)], sfx=[sfx("boom", "@montant")]),
    ])

    # 31 Tu comprends pourquoi les poissons ne paient pas de loyer : eux au moins profitent gratuitement de la Méditerranée.
    FISH = [P("fish", x, y, k, z=5, color=c, flip=f, ph=i, shades=(i == 1), keys=[dict(t=0, x=x - (120 if not f else -120)), dict(t="@end", x=x + (120 if not f else -120), ease="linear")])
            for i, (x, y, k, c, f) in enumerate([(-250, -1050, 1.0, "#ff9a3c", False), (220, -760, 1.3, "#ffd23f", True), (-200, -430, .9, "#ff7a6b", False)])]
    S.append([
        dict(set=dict(name="plain", color="#2ec4c9", dots="#6fd8db"), dof=0,
             cam=static(0, -700, 1.0, 1.05),
             items=FISH,
             ui=[tag("LES POISSONS", t0="@poissons", y=230, size=90, tilt=-3), tag("LOYER : 0 €", t0="@loyer", y=1440, size=100, tilt=3)],
             sfx=[sfx("pop", "@poissons"), sfx("cash", "@loyer")]),
        dict(cut="eux", set=dict(name="plain", color="#2ec4c9", dots="#6fd8db"), dof=0,
             cam=static(0, -700, 1.15, 1.05),
             items=FISH,
             ui=[tag("LA MÉDITERRANÉE", t0="@Méditerranée", y=230, size=80, tilt=-3), tag("GRATUIT", t0="@gratuitement", y=1440, size=110, tilt=3)],
             sfx=[sfx("pop", "@gratuitement"), sfx("waves", "@Méditerranée", -24)]),
    ])

    LILLE = dict(name="lyon", winter=True, bridge=False, basX=4000)
    # 32 Ton cousin de Lille t'envoie une photo.
    S.append([
        dict(set=LILLE, dof=5, fx=[dict(kind="snow", t0=0, n=40, alpha=.7)],
             cam=push("med", 0, 60, 1.15, amt=1.08),
             items=[A("cousin", 0, 60, 1.15, holdL=PHONE, track=[dict(t=0, expr="happy"), dict(t=0, act="show", side="L")])],
             ui=[tag("TON COUSIN DE LILLE", t0="@cousin", y=230, size=70, tilt=-3)], sfx=[sfx("pop", "@cousin"), sfx("shutter", "@photo")]),
    ])

    # 33 Il porte un manteau et se plaint du froid.
    S.append([
        dict(set=LILLE, dof=5, fx=[dict(kind="snow", t0=0, n=40, alpha=.7)],
             cam=push("med", 0, 60, 1.15, amt=1.1),
             items=[A("cousin", 0, 60, 1.15, track=[dict(t=0, expr="sad"), dict(t=0, act="hug"), dict(t=0, shiver=1.0), dict(t="@plaint", talk=1.2)])],
             ui=[tag("UN MANTEAU", t0="@manteau", y=230, size=86, tilt=-3), bubble("J'ai froid !", "@plaint", 560, 520, 64)],
             sfx=[sfx("wind", 0, -26), sfx("pop", "@manteau")]),
    ])

    # 34 Toi, tu transpires simplement en attendant le bus.
    S.append([
        dict(set=dict(name="road", stop=-400, sun=True), fx=[HOT],
             cam=push("full", -150, 60, 1.15, amt=1.05, zk=1.0),
             items=[A(H, -150, 60, 1.15, track=[dict(t=0, expr="pain"), dict(t=0, sym="sweat"), dict(t="@transpires", shiver=.8), dict(t="@bus", look=.8)])],
             ui=[tag("TOI", t0=0, y=230, size=100, tilt=-3), tag("EN ATTENDANT LE BUS", t0="@attendant", y=340, size=66, tilt=3)],
             sfx=[sfx("pop", 0), sfx("pop", "@attendant")]),
    ])

    # 35 Et pourtant, chaque matin, quand tu aperçois la mer, tu oublies presque toutes tes galères.
    S.append([
        dict(set=NICE, dof=3,
             cam=[dict(t=0, x=0, y=-560, z=1.0), dict(t="@oublies", x=0, y=-560, z=1.12)],
             items=[A(H, 0, 60, 1.15, track=[dict(t=0, expr="love"), dict(t="@mer", act="hug"), dict(t="@oublies", sym="stars")])],
             fx=[dict(kind="hearts", t0="@mer")],
             ui=[tag("CHAQUE MATIN", t0="@matin", y=230, size=86, tilt=-3), tag("TU OUBLIES TOUT", t0="@oublies", y=340, size=76, tilt=3)],
             sfx=[sfx("waves", 0, -24), sfx("sparkle", "@mer")]),
    ])

    # 36 Presque.
    S.append([
        dict(set=NICE, dof=7,
             cam=push("cu", 0, 60, 1.15, amt=1.15), punch=[dict(t=0, amt=.08)],
             items=[A(H, 0, 60, 1.15, track=[dict(t=0, expr="worried"), dict(t=0, sym="sweat")])],
             ui=[tag("PRESQUE.", t0=0, y=300, size=120, tilt=-4)], sfx=[sfx("boom", 0, -24)]),
    ])

    # 37 Parce que ton propriétaire vient de t'envoyer le nouveau montant du loyer.
    S.append([
        dict(set=STUDIO, dof=6,
             cam=push("med", 0, 60, 1.15, amt=1.08),
             items=[A("proprio", 0, 60, 1.15, holdL=PHONE, track=[dict(t=0, expr="smug"), dict(t=0, act="show", side="L")])],
             ui=[tag("TON PROPRIÉTAIRE", t0="@propriétaire", y=230, size=80, tilt=-3)], sfx=[sfx("pop", "@propriétaire")]),
        dict(cut="nouveau", set=dict(name="plain", color="#e8433b", rays="#ffffff"), dof=0,
             cam=static(0, -560, 1.0, 1.06), shake=[dict(t="@loyer", amt=12, dur=.35)],
             items=[phone_insert("NOUVEAU\nLOYER :\n\n1 050 €", color="#fff1f1", tc="#e8433b")],
             ui=[tag("+150 € !", t0="@loyer", y=1430, size=110, tilt=-4)], sfx=[sfx("ding", 0), sfx("boom", "@loyer")]),
    ])

    # 38 Et toi, tu pourrais vivre à Nice ?
    S.append([
        dict(set=dict(name="plain", color="#2ec4c9", dots="#6fd8db"), dof=0,
             cam=push("med", 0, 60, 1.15, amt=1.06),
             items=[A(H, 0, 60, 1.15, track=[dict(t=0, expr="happy"), dict(t=0, talk=.6), dict(t="@vivre", act="point", side="L", look=.3)])],
             ui=[tag("ET TOI ?", t0=.05, y=230, size=96, tilt=-3), tag("VIVRE À NICE ?", t0="@vivre", y=340, size=80, tilt=3)],
             sfx=[sfx("pop", .05), sfx("pop", "@vivre")]),
    ])
    return S
