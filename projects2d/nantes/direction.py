"""« Pourquoi c'est horrible de vivre à Nantes ? » — shot list, cued on the spoken words.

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
BAN = dict(name="banlieue")
NIGHT = dict(name="banlieue", night=True)
HOT = dict(kind="tint", color="rgba(255,150,40,.16)", t0=0)
STUDIO = dict(name="studio")
METRO = dict(name="metro", sign="LIGNE 1")
WAGON = dict(name="wagon")
PHONE = dict(name="phone", s=.4, dy=-10)


def phone_insert(text, color="#e8f4ff", tc="#2a4fa8", ts=84):
    return P("phone", 0, -640, 1.0, pop=0, screen=color, text=text, tc=tc, ts=ts, w=620, h=1100, ty=-120)


def ride(x=0, ground=60, track=(), color="#e8433b", who="toi"):
    """hero riding a bike (bike behind the rider so the legs reach the pedals)"""
    return [P("bike", x, ground, 1.0, z=29, color=color), A(who, x - 50, ground - 250, 1.15, sit=1, z=30, track=list(track))]


def direction():
    S = []
    NT = dict(name="nantes")
    RAINSET = dict(name="nantes", rain=True)
    RAIN = dict(kind="rain", t0=0, n=90)
    STUDIO = dict(name="studio")
    BAGS = dict(name="schoolbag", s=.5, text="")
    UMB = dict(name="umbrella", s=.9)

    # 0 Pourquoi c'est horrible de vivre à Nantes.
    S.append([
        dict(set=NT, dof=4,
             cam=push("med", 0, 60, 1.15, amt=1.1), punch=[dict(t="@Nantes", amt=.1)],
             items=[A("toi", 0, 60, 1.15, track=[dict(t=0, expr="annoyed"), dict(t="@horrible", act="facepalm", side="R"), dict(t="@Nantes", sym="sweat")])],
             ui=[tag("NANTES", t0="@Nantes", y=250, size=130, tilt=-4)], sfx=[sfx("pop", "@Nantes")]),
    ])

    # 1 T'as 20 ans et tu viens de débarquer à Nantes pour tes études.
    S.append([
        dict(set=dict(name="gare", sign="NANTES"),
             cam=[dict(t=0, x=-300, y=-520, z=1.05), dict(t="@end", x=-60, y=-520, z=1.12)],
             items=[A("toi", -1000, 60, 1.15, holdR=dict(name="suitcase", s=.6), track=[dict(t=0, expr="joy"), dict(t=0, to=-60, dur=1.4, gait="walk"), dict(t="@études", act="cheer")])],
             ui=[tag("20 ANS", t0="@ans", y=230, size=100, tilt=-3), tag("LES ÉTUDES", t0="@études", y=340, size=80, tilt=3)],
             sfx=[sfx("steps", 0, -26), sfx("pop", "@ans"), sfx("pop", "@études")]),
    ])

    # 2 Tu descends du train et tu découvres les jolies rues, les bâtiments historiques et les quais de la Loire.
    S.append([
        dict(set=dict(name="gare", sign="NANTES"),
             cam=push("full", 0, 60, 1.15, amt=1.05, zk=1.0),
             items=[A("toi", -600, 60, 1.15, holdR=dict(name="suitcase", s=.6), track=[dict(t=0, expr="happy"), dict(t=0, to=0, dur=.9, gait="walk"), dict(t=.9, act="lookAround")])],
             ui=[tag("DESCENTE DU TRAIN", t0=.1, y=230, size=70, tilt=-3)], sfx=[sfx("pop", .1)]),
        dict(cut="jolies", set=dict(name="nantes", castle=False, crane=False, facX=-750), dof=0,
             cam=[dict(t=0, x=-300, y=-1000, z=.75), dict(t="@end", x=100, y=-1000, z=.78)],
             items=[A("t2", -500, 60, 1.15, track=[dict(t=0, expr="happy"), dict(t=0, to=-150, dur=1.6, gait="walk")]), A("collegue2", 500, 60, 1.15, track=[dict(t=0, expr="happy"), dict(t=0, to=200, dur=1.6, gait="walk")])],
             ui=[tag("LES JOLIES RUES", t0=0, y=230, size=80, tilt=-3)], sfx=[sfx("pop", 0)]),
        dict(cut="bâtiments", set=NT, dof=0,
             cam=static(-900, -1000, .8, 1.06),
             ui=[tag("BÂTIMENTS HISTORIQUES", t0=0, y=230, size=66, tilt=3)], sfx=[sfx("sparkle", 0)]),
        dict(cut="quais", set=NT, dof=0,
             cam=[dict(t=0, x=200, y=-800, z=.6), dict(t="@end", x=300, y=-800, z=.64)],
             ui=[tag("LES QUAIS DE LA LOIRE", t0="@quais", y=230, size=68, tilt=-3)], sfx=[sfx("pop", "@quais")]),
    ])

    # 3 Tu regardes autour de toi.
    S.append([
        dict(set=NT, dof=5,
             cam=push("med", 0, 60, 1.15, amt=1.1),
             items=[A("toi", 0, 60, 1.15, track=[dict(t=0, expr="surprise"), dict(t=0, act="lookAround")])],
             sfx=[sfx("whoosh", 0, -24)]),
    ])

    # 4 La ville est calme, les terrasses sont remplies et les gens ont l'air détendus.
    S.append([
        dict(set=dict(name="nantes", castle=False), dof=0,
             cam=static(0, -560, .9, 1.06),
             items=[A("t1", -420, 140, 1.15, sit=1, track=[dict(t=0, expr="joy"), dict(t=0, act="laugh")]), A("t3", -150, 140, 1.15, sit=1, track=[dict(t=0, expr="happy"), dict(t=0, talk=1.2)]),
                    A("papa", 200, 140, 1.15, sit=1, track=[dict(t=0, expr="sleepy"), dict(t=0, act="stretch")]), A("maman", 460, 140, 1.15, sit=1, track=[dict(t=0, expr="happy"), dict(t=0, act="eat", side="L")]),
                    P("table", -280, 250, 1.0, w=600, h=220, cloth="#2fb59a", z=300), P("table", 330, 250, 1.0, w=600, h=220, cloth="#2fb59a", z=300)],
             ui=[tag("CALME", t0="@calme", y=230, size=96, tilt=-3), tag("TERRASSES REMPLIES", t0="@terrasses", y=340, size=66, tilt=3), tag("DÉTENDUS", t0="@détendus", y=450, size=80, tilt=-3)],
             sfx=[sfx("pop", "@calme"), sfx("pop", "@terrasses"), sfx("pop", "@détendus")]),
    ])

    # 5 Tu te dis que tu vas enfin vivre dans une ville tranquille.
    S.append([
        dict(set=NT, dof=5,
             cam=push("med", 0, 60, 1.15, amt=1.1),
             items=[A("toi", 0, 60, 1.15, track=[dict(t=0, expr="love"), dict(t="@tranquille", act="stretch", expr="joy"), dict(t="@tranquille", sym="stars")])],
             ui=[tag("VILLE TRANQUILLE", t0="@tranquille", y=250, size=80, tilt=-3)], sfx=[sfx("sparkle", "@tranquille")]),
    ])

    # 6 Premier problème, la météo.
    S.append([
        dict(set=dict(name="plain", color="#e8433b", rays="#ffffff"), dof=0,
             cam=push("med", 0, 60, 1.15, amt=1.1),
             items=[A("toi", 0, 60, 1.15, track=[dict(t=0, expr="worried"), dict(t="@météo", act="scared", sym="sweat")])],
             ui=[tag("PROBLÈME N°1", t0="@Premier", y=230, size=90, tilt=-3), tag("LA MÉTÉO", t0="@météo", y=350, size=90, tilt=3)],
             sfx=[sfx("pop", "@Premier"), sfx("boom", "@météo")]),
    ])

    # 7 Tu sors de chez toi avec un grand soleil.
    S.append([
        dict(set=dict(name="nantes", castle=False),
             cam=push("full", 0, 60, 1.15, amt=1.05, zk=1.0),
             items=[A("toi", -650, 60, 1.15, ap=dict(glasses="#2b2b30"), track=[dict(t=0, expr="joy"), dict(t=0, to=0, dur=1.0, gait="walk"), dict(t="@soleil", act="armsUp")])],
             ui=[tag("GRAND SOLEIL", t0="@soleil", y=230, size=96, tilt=-3)], sfx=[sfx("sparkle", "@soleil")]),
    ])
    # 8 Tu marches pendant cinq minutes.
    S.append([
        dict(set=dict(name="nantes", castle=False),
             cam=[dict(t=0, x=-300, y=-480, z=1.1), dict(t="@end", x=200, y=-480, z=1.15)],
             items=[A("toi", -500, 60, 1.15, ap=dict(glasses="#2b2b30"), track=[dict(t=0, expr="happy"), dict(t=0, to=300, dur=1.3, gait="walk")]),
                    P("stopwatch", 300, -1100, 1.2, pk=dict(a=[[0, 0], ["@end", .4]]), pop=0)],
             ui=[tag("5 MINUTES", t0="@minutes", y=230, size=96, tilt=3)], sfx=[sfx("steps", 0, -26), sfx("pop", "@minutes")]),
    ])
    # 9 Il commence à pleuvoir.
    S.append([
        dict(set=RAINSET, fx=[RAIN],
             cam=push("med", 0, 60, 1.15, amt=1.1), shake=[dict(t="@pleuvoir", amt=6, dur=.3)],
             items=[A("toi", 0, 60, 1.15, ap=dict(glasses="#2b2b30"), track=[dict(t=0, expr="shock", lookY=-.8), dict(t="@pleuvoir", sym="sweat")])],
             ui=[tag("IL PLEUT", t0="@pleuvoir", y=250, size=110, tilt=-3)], sfx=[sfx("boom", "@pleuvoir")]),
    ])
    # 10 Tu rentres chercher ton parapluie.
    S.append([
        dict(set=PLAIN("#d7ecfb", "#c3e2f8"), dof=0,
             cam=static(0, -600, 1.0, 1.06),
             items=[P("umbrella", 0, 100, 1.8, pop="@parapluie", lift=0)],
             ui=[tag("LE PARAPLUIE", t0="@parapluie", y=1440, size=96, tilt=-3)], sfx=[sfx("whoosh", 0, -24), sfx("pop", "@parapluie")]),
    ])
    # 11 Tu ressors.
    S.append([
        dict(set=dict(name="nantes", castle=False), dof=4,
             cam=push("full", 0, 60, 1.15, amt=1.05, zk=1.0),
             items=[A("toi", -400, 60, 1.15, holdR=UMB, track=[dict(t=0, expr="determined"), dict(t=0, to=0, dur=.5, gait="walk")])],
             sfx=[sfx("steps", 0, -24)]),
    ])
    # 12 Le soleil est revenu.
    S.append([
        dict(set=dict(name="nantes", castle=False), dof=5,
             cam=push("med", 0, 60, 1.15, amt=1.1), punch=[dict(t="@revenu", amt=.06)],
             items=[A("toi", 0, 60, 1.15, holdR=UMB, track=[dict(t=0, expr="annoyed"), dict(t="@soleil", lookY=-.8), dict(t="@revenu", sym="anger")])],
             ui=[tag("LE SOLEIL EST REVENU", t0="@soleil", y=250, size=68, tilt=-3)], sfx=[sfx("sparkle", "@soleil")]),
    ])
    # 13 À Nantes, même la météo ne sait pas ce qu'elle veut.
    S.append([
        dict(set=dict(name="plain", color="#9fd8f5", dots="#bfe6fb"), dof=0,
             cam=static(0, -600, 1.0, 1.06),
             items=[P("sun", -230, -900, 1.4, pop="@météo"), P("umbrella", 260, -300, 1.3, pop="@sait", color="#2a4fa8", lift=0)],
             fx=[dict(kind="rain", t0="@sait", n=50)],
             ui=[tag("LA MÉTÉO…", t0="@météo", y=230, size=96, tilt=-3), tag("NE SAIT PAS CE QU'ELLE VEUT", t0="@veut", y=1440, size=56, tilt=3)],
             sfx=[sfx("pop", "@météo"), sfx("pop", "@sait"), sfx("boom", "@veut")]),
    ])

    # 14 Le lendemain, tu dois aller en cours.
    S.append([
        dict(set=NT,
             cam=push("full", 0, 60, 1.15, amt=1.05, zk=1.0),
             items=[A("toi", -700, 60, 1.15, holdR=BAGS, track=[dict(t=0, expr="sleepy"), dict(t=0, to=150, dur=1.4, gait="walk")])],
             ui=[tag("LE LENDEMAIN", t0=.05, y=230, size=86, tilt=-3), tag("EN COURS", t0="@cours", y=340, size=80, tilt=3)],
             sfx=[sfx("pop", .05), sfx("pop", "@cours")]),
    ])
    TRAM = lambda t0, t1, x0, x1, full=False, ease="out": P("tram", 0, 40, .8, z=20, full=full, keys=[dict(t=t0, x=x0), dict(t=t1, x=x1, ease=ease)])
    TRAMSET = dict(name="nantes", castle=False, crane=False)
    # 15 Tu prends le tramway.
    S.append([
        dict(set=TRAMSET,
             cam=push("full", 0, 60, 1.15, amt=1.04, zk=.8),
             items=[TRAM(0, "@tramway", -3000, -3000), TRAM("@tramway", "@end", -3000, 0), A("toi", 0, 160, 1.15, z=200, holdR=BAGS, track=[dict(t=0, expr="happy")])],
             ui=[tag("LE TRAMWAY", t0="@tramway", y=230, size=90, tilt=-3)], sfx=[sfx("whoosh", "@tramway", -20), sfx("ding", "@tramway", -24)]),
    ])
    # 16 Il y a tellement de monde que tu dois attendre le suivant.
    S.append([
        dict(set=TRAMSET,
             cam=push("full", 0, 60, 1.15, amt=1.04, zk=.8),
             items=[TRAM(0, "@attendre", 0, 0, True), TRAM("@attendre", "@end", 0, 3000, True, "in"),
                    A("toi", 0, 160, 1.15, z=200, holdR=BAGS, track=[dict(t=0, expr="shock"), dict(t="@attendre", expr="annoyed", act="wave", side="L")])],
             ui=[tag("TROP DE MONDE", t0="@monde", y=230, size=86, tilt=-3), tag("ATTENDRE LE SUIVANT", t0="@suivant", y=340, size=66, tilt=3)],
             sfx=[sfx("pop", "@monde"), sfx("whoosh", "@attendre", -20)]),
    ])
    # 17 Tu regardes l'heure.
    S.append([
        dict(set=PLAIN("#d7ecfb", "#c3e2f8"), dof=0,
             cam=static(0, -560, 1.0, 1.06),
             items=[phone_insert("08:14\n\nCOURS\nÀ 08:00", ts=84)],
             sfx=[sfx("pop", 0)]),
    ])
    # 18 Tu es déjà en retard.
    S.append([
        dict(set=TRAMSET, dof=6,
             cam=push("cu", 0, 60, 1.15, amt=1.15), shake=[dict(t="@retard", amt=8, dur=.3)],
             items=[A("toi", 0, 60, 1.15, track=[dict(t=0, expr="shock"), dict(t=0, sym="sweat")])],
             ui=[tag("EN RETARD", t0="@retard", y=300, size=110, tilt=-4)], sfx=[sfx("boom", "@retard")]),
    ])
    # 19 Et ton professeur, lui, ne connaît pas les excuses météorologiques.
    S.append([
        dict(set=dict(name="classroom"), dof=5,
             cam=push("med", 0, 60, 1.15, amt=1.08),
             items=[A("prof", 0, 60, 1.15, track=[dict(t=0, expr="angry"), dict(t=0, act="crossArms"), dict(t="@connaît", talk=1.8)])],
             ui=[tag("TON PROF", t0="@professeur", y=1460, size=86, tilt=-3), bubble("La pluie ?\nPas une excuse !", "@connaît", 560, 470, 60)],
             sfx=[sfx("pop", "@professeur"), sfx("pop", "@connaît")]),
    ])

    # 20 Tu décides de prendre ton vélo.
    S.append([
        dict(set=NT,
             cam=[dict(t=0, x=-200, y=-430, z=1.0), dict(t="@end", x=200, y=-430, z=1.05)],
             items=[P("bike", 0, 60, 1.0, z=29, keys=[dict(t=0, x=-200), dict(t="@end", x=200)]),
                    A("toi", -250, -190, 1.15, sit=1, z=30, track=[dict(t=0, expr="joy"), dict(t=0, act="hands", rx=160, ry=-330, lx=220, ly=-330), dict(t=0, to=150, dur=1.4, gait="slide")])],
             ui=[tag("LE VÉLO", t0="@vélo", y=230, size=100, tilt=-3)], sfx=[sfx("pop", "@vélo")]),
    ])
    # 21 Mais entre la pluie, le vent et les rues mouillées, tu arrives à destination avec les cheveux complètement détruits.
    S.append([
        dict(set=RAINSET, fx=[dict(kind="rain", t0=0, n=110, slant=30), dict(kind="lines", t0="@vent")],
             cam=[dict(t=0, x=-50, y=-500, z=1.2), dict(t="@arrives", x=-50, y=-500, z=1.3)],
             items=[P("bike", 0, 60, 1.0, z=29), A("toi", -50, -190, 1.15, sit=1, z=30, track=[dict(t=0, expr="pain"), dict(t=0, act="hands", rx=160, ry=-330, lx=220, ly=-330), dict(t="@vent", shiver=1.0)])],
             ui=[tag("LA PLUIE", t0="@pluie", y=230, size=90, tilt=-3), tag("LE VENT", t0="@vent", y=340, size=86, tilt=3), tag("RUES MOUILLÉES", t0="@mouillées", y=450, size=70, tilt=-3)],
             sfx=[sfx("pop", "@pluie"), sfx("wind", "@vent", -22), sfx("pop", "@mouillées")]),
        dict(cut="arrives", set=dict(name="classroom"), dof=5,
             cam=push("med", 0, 60, 1.15, amt=1.12), punch=[dict(t="@détruits", amt=.08)],
             items=[A("toi", 0, 60, 1.15, ap=dict(messyHair=True), holdR=BAGS, track=[dict(t=0, expr="pain"), dict(t=0, sym="sweat"), dict(t="@détruits", expr="cry")])],
             ui=[tag("CHEVEUX DÉTRUITS", t0="@cheveux", y=230, size=80, tilt=3)], sfx=[sfx("boom", "@détruits")]),
    ])

    WORK = lambda text, t0=0: P("roadworks", 0, 120, 1.0, z=60, text=text, pop=t0)
    # 22 Le week-end, tu veux visiter le centre-ville.
    S.append([
        dict(set=NT,
             cam=push("full", 0, 60, 1.15, amt=1.05, zk=1.0),
             items=[A("toi", -700, 60, 1.15, track=[dict(t=0, expr="joy"), dict(t=0, to=0, dur=1.2, gait="walk"), dict(t="@centre", act="cheer")])],
             ui=[tag("LE WEEK-END", t0=.05, y=230, size=90, tilt=-3), tag("LE CENTRE-VILLE", t0="@centre", y=340, size=80, tilt=3)],
             sfx=[sfx("pop", .05), sfx("pop", "@centre")]),
    ])
    # 23 Tu tombes sur des travaux.
    S.append([
        dict(set=dict(name="nantes", castle=False, crane=False),
             cam=push("full", 0, 60, 1.15, amt=1.05, zk=.95), shake=[dict(t="@travaux", amt=6, dur=.3)],
             items=[A("toi", -200, 0, 1.15, z=10, track=[dict(t=0, expr="happy"), dict(t="@travaux", expr="shock")]), WORK("TRAVAUX", "@travaux")],
             ui=[tag("TRAVAUX", t0="@travaux", y=230, size=110, tilt=-3)], sfx=[sfx("boom", "@travaux")]),
    ])
    # 24 Tu changes de rue.
    S.append([
        dict(set=dict(name="nantes", castle=False, crane=False, facX=-750),
             cam=[dict(t=0, x=300, y=-480, z=1.1), dict(t="@end", x=-200, y=-480, z=1.1)],
             items=[A("toi", 400, 60, 1.15, track=[dict(t=0, expr="determined"), dict(t=0, to=-300, dur=.9, gait="walk")])],
             sfx=[sfx("whoosh", 0, -24)]),
    ])
    # 25 Encore des travaux.
    S.append([
        dict(set=dict(name="nantes", castle=False, crane=False, facX=-750),
             cam=push("full", 0, 60, 1.15, amt=1.05, zk=.95), shake=[dict(t="@travaux", amt=6, dur=.3)],
             items=[A("toi", -200, 0, 1.15, z=10, track=[dict(t=0, expr="annoyed"), dict(t="@travaux", sym="anger")]), WORK("TRAVAUX")],
             ui=[tag("ENCORE !", t0="@Encore", y=230, size=110, tilt=3)], sfx=[sfx("boom", "@travaux")]),
    ])
    # 26 Tu prends un autre chemin.
    S.append([
        dict(set=dict(name="nantes", crane=False),
             cam=[dict(t=0, x=-300, y=-480, z=1.1), dict(t="@end", x=200, y=-480, z=1.1)],
             items=[A("toi", -500, 60, 1.15, track=[dict(t=0, expr="determined"), dict(t=0, to=300, dur=.9, gait="walk")])],
             sfx=[sfx("whoosh", 0, -24)]),
    ])
    # 27 Une nouvelle déviation.
    S.append([
        dict(set=dict(name="nantes", crane=False),
             cam=push("full", 0, 60, 1.15, amt=1.05, zk=.95), shake=[dict(t="@déviation", amt=6, dur=.3)],
             items=[A("toi", -200, 0, 1.15, z=10, track=[dict(t=0, expr="furious"), dict(t=0, sym="anger")]), WORK("DÉVIATION ➜", 0)],
             ui=[tag("DÉVIATION", t0="@déviation", y=230, size=100, tilt=-3)], sfx=[sfx("boom", "@déviation")]),
    ])
    # 28 Tu commences à penser que toute la ville est en chantier depuis ta naissance.
    S.append([
        dict(set=dict(name="nantes", castle=False, crane=False), dof=5,
             cam=push("med", 0, 60, 1.15, amt=1.1),
             items=[A("toi", 0, 60, 1.15, track=[dict(t=0, expr="annoyed"), dict(t="@chantier", act="facepalm", side="R")])],
             ui=[tag("TOUTE LA VILLE", t0="@ville", y=230, size=86, tilt=-3), tag("EN CHANTIER", t0="@chantier", y=340, size=90, tilt=3), tag("DEPUIS TA NAISSANCE", t0="@naissance", y=450, size=66, tilt=-3)],
             sfx=[sfx("pop", "@ville"), sfx("boom", "@chantier"), sfx("pop", "@naissance")]),
    ])

    NICEP = dict(name="beach")
    # 29 Ton cousin de Nice t'envoie une photo.
    S.append([
        dict(set=NICEP, dof=5,
             cam=push("med", 0, 60, 1.15, amt=1.08),
             items=[A("ami", 0, 60, 1.15, holdL=PHONE, track=[dict(t=0, expr="joy"), dict(t=0, act="show", side="L")])],
             ui=[tag("TON COUSIN DE NICE", t0="@cousin", y=230, size=72, tilt=-3)], sfx=[sfx("pop", "@cousin"), sfx("shutter", "@photo")]),
    ])
    # 30 Lui, il est à la plage.
    S.append([
        dict(set=PLAIN("#d7ecfb", "#c3e2f8"), dof=0,
             cam=static(0, -560, 1.0, 1.06),
             items=[P("beachPhone", 0, -640, 1.0, pop=0, caption="Coucou de Nice !")],
             ui=[tag("LA PLAGE", t0="@plage", y=1440, size=96, tilt=-3)], sfx=[sfx("pop", 0), sfx("waves", 0, -26)]),
    ])
    # 31 Il te demande si tu profites du soleil.
    S.append([
        dict(set=NICEP, dof=5,
             cam=push("med", 0, 60, 1.15, amt=1.08),
             items=[A("ami", 0, 60, 1.15, holdL=PHONE, track=[dict(t=0, expr="smug"), dict(t=0, act="show", side="L"), dict(t="@demande", talk=1.4)])],
             ui=[bubble("Tu profites\ndu soleil ?", "@demande", 560, 470, 60)], sfx=[sfx("pop", "@demande")]),
    ])
    # 32 Tu regardes par la fenêtre.
    S.append([
        dict(set=STUDIO,
             cam=[dict(t=0, x=0, y=-640, z=1.4), dict(t="@end", x=0, y=-660, z=1.5)],
             items=[A("toi", 0, 60, 1.15, back=True, track=[dict(t=0, expr="neutral")])]),
    ])
    # 33 Il pleut horizontalement.
    S.append([
        dict(set=PLAIN("#c9d1dc", "#b8c1ce"), dof=0, fx=[dict(kind="rain", t0=0, n=120, slant=60)],
             cam=static(0, -600, 1.0, 1.06), shake=[dict(t="@horizontalement", amt=6, dur=.4)],
             items=[P("rainWindow", 0, -620, 1.5)],
             ui=[tag("IL PLEUT…", t0="@pleut", y=230, size=96, tilt=-3), tag("HORIZONTALEMENT", t0="@horizontalement", y=1440, size=80, tilt=3)],
             sfx=[sfx("wind", 0, -22), sfx("boom", "@horizontalement")]),
    ])

    # 34 Tu décides alors de rester chez toi.
    S.append([
        dict(set=dict(name="living"), dof=5,
             cam=push("full", 0, 90, 1.15, amt=1.06, zk=1.0, sit=True),
             items=[A("toi", 0, 90, 1.15, sit=1, track=[dict(t=0, expr="sleepy"), dict(t=0, act="crossArms")])],
             ui=[tag("RESTER CHEZ TOI", t0="@rester", y=230, size=86, tilt=-3)], sfx=[sfx("pop", "@rester")]),
    ])
    # 35 Tu commandes à manger.
    S.append([
        dict(set=PLAIN("#dff5e3", "#c8ecd0"), dof=0,
             cam=static(0, -560, 1.0, 1.06),
             items=[phone_insert("COMMANDE\n\n1 PIZZA\n12,90 €", color="#effbf1", tc="#2f8f4a")],
             sfx=[sfx("pop", 0), sfx("ding", "@manger")]),
    ])
    # 36 Tu regardes le prix de la livraison.
    S.append([
        dict(set=dict(name="plain", color="#e8433b", rays="#ffffff"), dof=0,
             cam=static(0, -560, 1.0, 1.06), shake=[dict(t="@livraison", amt=10, dur=.3)],
             items=[phone_insert("LIVRAISON :\n\n+ 7,90 €", color="#fff1f1", tc="#e8433b")],
             ui=[tag("LA LIVRAISON", t0="@livraison", y=1430, size=96, tilt=-3)], sfx=[sfx("boom", "@livraison")]),
    ])
    # 37 Même rester enfermé commence à coûter cher.
    S.append([
        dict(set=dict(name="living"), dof=5,
             cam=push("med", 0, 90, 1.15, amt=1.1, sit=True),
             items=[A("toi", 0, 90, 1.15, sit=1, track=[dict(t=0, expr="pain"), dict(t="@cher", act="facepalm", side="R")])],
             ui=[tag("RESTER ENFERMÉ", t0="@enfermé", y=250, size=80, tilt=-3), tag("= CHER", t0="@cher", y=360, size=96, tilt=3)],
             sfx=[sfx("pop", "@enfermé"), sfx("cash", "@cher")]),
    ])

    # 38 Mais après quelques mois, tu connais les rues, les petits commerces et tes endroits préférés.
    S.append([
        dict(set=dict(name="nantes", castle=False),
             cam=[dict(t=0, x=-300, y=-480, z=1.15), dict(t="@end", x=300, y=-480, z=1.2)],
             items=[A("toi", -700, 60, 1.15, track=[dict(t=0, expr="smug"), dict(t=0, to=600, dur=2.0, gait="walk")])],
             ui=[tag("QUELQUES MOIS", t0="@mois", y=230, size=86, tilt=-3), tag("LES RUES", t0="@rues", y=340, size=86, tilt=3)],
             sfx=[sfx("pop", "@mois"), sfx("pop", "@rues")]),
        dict(cut="petits", set=dict(name="cafe", sign="BOULANGERIE"), dof=5,
             cam=push("full", 0, 60, 1.15, amt=1.05, zk=.95),
             items=[A("serveur", 230, 60, 1.15, track=[dict(t=0, expr="joy"), dict(t=0, act="wave", side="L")]), A("toi", -230, 60, 1.15, track=[dict(t=0, expr="joy"), dict(t=0, act="wave", side="R")])],
             ui=[tag("LES PETITS COMMERCES", t0=0, y=230, size=70, tilt=-3)], sfx=[sfx("pop", 0)]),
        dict(cut="endroits", set=NT, dof=3,
             cam=push("full", 0, 60, 1.15, amt=1.06, zk=1.0),
             items=[A("toi", 0, 60, 1.15, track=[dict(t=0, expr="love"), dict(t=0, act="hug")])],
             fx=[dict(kind="hearts", t0=0)],
             ui=[tag("TES ENDROITS PRÉFÉRÉS", t0=0, y=230, size=66, tilt=3)], sfx=[sfx("sparkle", 0)]),
    ])

    # 39 Tu commences même à défendre Nantes.
    S.append([
        dict(set=NT, dof=5,
             cam=push("med", 0, 60, 1.15, amt=1.12), punch=[dict(t="@défendre", amt=.08)],
             items=[A("toi", 0, 60, 1.15, track=[dict(t=0, expr="determined"), dict(t="@défendre", act="point", side="R", expr="furious"), dict(t="@Nantes", sym="anger")])],
             ui=[tag("DÉFENSEUR DE NANTES", t0="@défendre", y=250, size=72, tilt=-3)], sfx=[sfx("boom", "@défendre")]),
    ])

    # 40 Jusqu'au moment où quelqu'un te demande si la météo est toujours comme ça.
    S.append([
        dict(set=RAINSET, dof=5, fx=[RAIN],
             cam=push("med", 0, 60, 1.15, amt=1.08),
             items=[A("collegue", 0, 60, 1.15, holdR=UMB, track=[dict(t=0, expr="confused"), dict(t="@demande", talk=2.0)])],
             ui=[bubble("La météo est\ntoujours comme ça ?", "@demande", 560, 470, 54)], sfx=[sfx("pop", "@demande")]),
        dict(cut="comme", set=RAINSET, dof=6, fx=[RAIN],
             cam=push("cu", 0, 60, 1.15, amt=1.12),
             items=[A("toi", 0, 60, 1.15, ap=dict(messyHair=True), track=[dict(t=0, expr="embarrassed"), dict(t=0, sym="sweat")])],
             ui=[tag("…", t0=0, y=1440, size=130, tilt=0)], sfx=[sfx("pop", 0)]),
    ])

    # 41 Et toi, tu pourrais vivre à Nantes ?
    S.append([
        dict(set=dict(name="plain", color="#2fb59a", dots="#46c4aa"), dof=0,
             cam=push("med", 0, 60, 1.15, amt=1.06),
             items=[A("toi", 0, 60, 1.15, track=[dict(t=0, expr="happy"), dict(t=0, talk=.6), dict(t="@vivre", act="point", side="L", look=.3)])],
             ui=[tag("ET TOI ?", t0=.05, y=230, size=96, tilt=-3), tag("VIVRE À NANTES ?", t0="@vivre", y=340, size=76, tilt=3)],
             sfx=[sfx("pop", .05), sfx("pop", "@vivre")]),
    ])
    return S
