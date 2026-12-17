"""« Pourquoi c'est horrible de vivre dans le 92 ? » — shot list, cued on the spoken words.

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
    BAN = dict(name="banlieue", sky="#9fd8f5")
    DEF = dict(name="defense")
    OFFICE = dict(name="office")
    TRAIN = lambda t0, t1, x0=-2800, x1=2800, ease="linear": P("metroTrain", 0, -60, 1.0, z=20, full=True, keys=[dict(t=t0, x=x0), dict(t=t1, x=x1, ease=ease)])
    BAG = dict(name="shopBag", s=.55)

    # 0 Pourquoi c'est horrible de vivre dans le 92.
    S.append([
        dict(set=dict(name="banlieue", sign="92", signSize=150), dof=4,
             cam=push("med", 0, 60, 1.15, amt=1.1), punch=[dict(t="@92", amt=.1)],
             items=[A("toi", 0, 60, 1.15, track=[dict(t=0, expr="annoyed"), dict(t="@horrible", act="facepalm", side="R"), dict(t="@92", sym="sweat")])],
             ui=[tag("LE 92", t0="@92", y=250, size=130, tilt=-4)], sfx=[sfx("pop", "@92")]),
    ])

    # 1 T'as 23 ans et tu viens de trouver un appartement dans les Hauts-de-Seine.
    S.append([
        dict(set=dict(name="banlieue", sign="HAUTS-DE-SEINE", signX=-380, signSize=50),
             cam=[dict(t=0, x=150, y=-540, z=1.05), dict(t="@end", x=-100, y=-540, z=1.12)],
             items=[A("toi", 900, 60, 1.15, holdR=dict(name="box", s=.5, text="CARTONS"), track=[dict(t=0, expr="joy"), dict(t=0, to=150, dur=1.5, gait="walk"), dict(t="@Hauts", act="wave", side="L")])],
             ui=[tag("23 ANS", t0="@ans", y=230, size=100, tilt=-3), tag("NOUVEL APPART", t0="@appartement", y=340, size=76, tilt=3)],
             sfx=[sfx("steps", 0, -26), sfx("pop", "@ans"), sfx("pop", "@appartement")]),
    ])

    # 2 Tes parents sont contents.
    S.append([
        dict(set=dict(name="living"), dof=5,
             cam=push("full", 0, 60, 1.15, amt=1.06, zk=.95),
             items=[A("papa", -260, 60, 1.15, track=[dict(t=0, expr="proud"), dict(t=0, act="clap")]),
                    A("maman", 260, 60, 1.15, track=[dict(t=0, expr="joy"), dict(t=0, act="cheer")])],
             fx=[dict(kind="confetti", t0="@contents")],
             ui=[tag("TES PARENTS", t0="@parents", y=230, size=86, tilt=-3)], sfx=[sfx("pop", "@parents"), sfx("cheer", "@contents", -26)]),
    ])

    # 3 Tes amis pensent que tu gagnes déjà très bien ta vie.
    S.append([
        dict(set=dict(name="banlieue"), dof=4,
             cam=push("full", 0, 60, 1.15, amt=1.06, zk=.85),
             items=[A("t2", -560, 60, 1.15, track=[dict(t=0, expr="love"), dict(t="@pensent", act="point", side="R")]), A("t3", 560, 60, 1.15, track=[dict(t=0, expr="joy"), dict(t="@gagnes", act="clap")]),
                    A("toi", 0, 90, 1.15, z=10, track=[dict(t=0, expr="embarrassed"), dict(t="@gagnes", act="shrug")])],
             fx=[dict(kind="stars", t0="@gagnes")],
             ui=[tag("TES AMIS", t0="@amis", y=230, size=86, tilt=-3), tag("« IL EST RICHE ! »", t0="@gagnes", y=340, size=76, tilt=3)],
             sfx=[sfx("pop", "@amis"), sfx("cash", "@gagnes")]),
    ])

    # 4 Et toi, tu regardes ton appartement en te disant que tu vas enfin vivre tranquillement près de Paris.
    S.append([
        dict(set=dict(name="studio"),
             cam=push("full", 0, 60, 1.15, amt=1.06, zk=1.0),
             items=[A("toi", 0, 60, 1.15, track=[dict(t=0, expr="happy"), dict(t=0, act="lookAround"), dict(t="@tranquillement", act="stretch", expr="joy")])],
             ui=[tag("ENFIN TRANQUILLE", t0="@tranquillement", y=230, size=80, tilt=-3), tag("PRÈS DE PARIS", t0="@Paris", y=340, size=80, tilt=3)],
             sfx=[sfx("sparkle", "@tranquillement"), sfx("pop", "@Paris")]),
    ])

    # 5 Premier problème, le loyer.
    S.append([
        dict(set=dict(name="plain", color="#e8433b", rays="#ffffff"), dof=0,
             cam=push("med", 0, 60, 1.15, amt=1.1),
             items=[A("toi", 0, 60, 1.15, track=[dict(t=0, expr="worried"), dict(t="@loyer", act="scared", sym="sweat")])],
             ui=[tag("PROBLÈME N°1", t0="@Premier", y=230, size=90, tilt=-3), tag("LE LOYER", t0="@loyer", y=350, size=86, tilt=3)],
             sfx=[sfx("pop", "@Premier"), sfx("boom", "@loyer")]),
    ])

    # 6 Tu paies 1 100 euros pour 28 mètres carrés.
    S.append([
        dict(set=PLAIN("#d7ecfb", "#c3e2f8"), dof=0,
             cam=static(0, -560, 1.0, 1.06),
             items=[phone_insert("LOYER\n1 100 €\n\n28 m²")],
             ui=[tag("1 100 € !", t0="@euros", y=1420, size=110, tilt=-4)], sfx=[sfx("pop", 0), sfx("boom", "@euros"), sfx("pop", "@mètres")]),
    ])

    # 7 La cuisine est minuscule.
    S.append([
        dict(set=dict(name="studio"), dof=0,
             cam=static(850, -560, 1.0, 1.06),
             items=[A("toi", 1100, 60, 1.15, track=[dict(t=0, expr="shock"), dict(t=0, act="point", side="R", look=-.4), dict(t=.2, sym="sweat")])],
             ui=[tag("CUISINE MINUSCULE", t0="@cuisine", y=230, size=72, tilt=-3)], sfx=[sfx("pop", "@cuisine")]),
    ])

    # 8 La chambre ressemble à un placard.
    S.append([
        dict(set=PLAIN("#f2e6d8", "#ead9c4"), dof=0,
             cam=static(0, -600, 1.0, 1.05),
             items=[P("armoire", 0, 20, 1.6, pop=0)],
             ui=[tag("LA CHAMBRE", t0=0, y=230, size=90, tilt=-3), tag("…UN PLACARD ?", t0="@placard", y=1440, size=96, tilt=3)],
             sfx=[sfx("pop", 0), sfx("boom", "@placard")]),
    ])

    # 9 Mais le propriétaire te rappelle que tu es dans le 92.
    S.append([
        dict(set=dict(name="studio"), dof=6,
             cam=push("med", 0, 60, 1.15, amt=1.08),
             items=[A("proprio", 0, 60, 1.15, track=[dict(t=0, expr="smug"), dict(t="@rappelle", act="present", side="L"), dict(t="@rappelle", talk=1.4), dict(t="@92", sym="stars")])],
             ui=[tag("LE PROPRIÉTAIRE", t0="@propriétaire", y=1460, size=70, tilt=-3), bubble("Vous êtes\ndans le 92 !", "@rappelle", 560, 470, 60)],
             sfx=[sfx("pop", "@propriétaire"), sfx("sparkle", "@92")]),
    ])

    # 10 Comme si les mètres carrés coûtaient plus cher parce que le département a deux chiffres.
    S.append([
        dict(set=dict(name="studio"), dof=6,
             cam=push("cu", 0, 60, 1.15, amt=1.12),
             items=[A("toi", 0, 60, 1.15, track=[dict(t=0, expr="annoyed"), dict(t="@cher", act="facepalm", side="R")])],
             ui=[tag("PLUS CHER ?", t0="@cher", y=250, size=96, tilt=-3)], sfx=[sfx("pop", "@cher")]),
        dict(cut="département", set=dict(name="plain", color="#ffd23f", rays="#fff3c4"), dof=0,
             cam=static(0, -600, 1.0, 1.06),
             ui=[tag("92", t0=0, y=760, size=360, tilt=-4), tag("2 CHIFFRES = + CHER ?", t0="@chiffres", y=1440, size=68, tilt=3)],
             sfx=[sfx("boom", 0), sfx("cash", "@chiffres")]),
    ])

    # 11 Le lendemain, tu dois aller travailler à La Défense.
    S.append([
        dict(set=DEF,
             cam=[dict(t=0, x=0, y=-900, z=.62), dict(t="@Défense", x=0, y=-560, z=1.0)],
             items=[A("toi", -600, 60, 1.15, track=[dict(t=0, expr="determined"), dict(t=0, to=0, dur=1.6, gait="walk")])],
             ui=[tag("LE LENDEMAIN", t0=.05, y=230, size=86, tilt=-3), tag("LA DÉFENSE", t0="@Défense", y=340, size=90, tilt=3)],
             sfx=[sfx("pop", .05), sfx("sparkle", "@Défense")]),
    ])

    # 12 Tu prends le métro.
    S.append([
        dict(set=METRO,
             cam=push("full", 0, 60, 1.15, amt=1.05, zk=1.0),
             items=[A("toi", -260, 60, 1.15, track=[dict(t=0, expr="neutral"), dict(t=0, to=0, dur=.6, gait="walk")])],
             ui=[tag("LE MÉTRO", t0="@métro", y=230, size=90, tilt=-3)], sfx=[sfx("pop", "@métro")]),
    ])

    # 13 Tu pensais éviter les embouteillages.
    S.append([
        dict(set=METRO, dof=5,
             cam=push("med", 0, 60, 1.15, amt=1.1),
             items=[A("toi", 0, 60, 1.15, track=[dict(t=0, expr="smug"), dict(t=0, act="think", side="R")])],
             ui=[tag("PAS D'EMBOUTEILLAGES", t0="@éviter", y=250, size=66, tilt=-3)], sfx=[sfx("pop", "@éviter")]),
    ])

    WALKERS = [A(n, x0, 60, 1.15, z=i, track=[dict(t=0, expr=e), dict(t="@département", to=x0 + 900, dur=1.7, gait="walk")]) for i, (n, x0, e) in enumerate(
        [("t1", -1300, "sleepy"), ("t4", -1000, "annoyed"), ("collegue2", -700, "sleepy"), ("t5", -400, "neutral"), ("papa", -100, "annoyed")])]
    # 14 Mais à 8 heures du matin, tout le département semble avoir eu exactement la même idée.
    S.append([
        dict(set=dict(name="metro", sign="LIGNE 1", clock="08:00"), dof=0,
             cam=static(670, -1445, 1.6, 1.06),
             ui=[tag("8 H DU MATIN", t0="@heures", y=1420, size=90, tilt=-3)], sfx=[sfx("pop", "@heures")]),
        dict(cut="tout", set=METRO,
             cam=push("full", 0, 60, 1.15, amt=1.05, zk=.8),
             items=WALKERS + [A("toi", 200, 120, 1.15, z=20, track=[dict(t=0, expr="shock", look=-.6), dict(t="@idée", sym="sweat")])],
             ui=[tag("TOUT LE DÉPARTEMENT", t0=0, y=230, size=72, tilt=-3), tag("LA MÊME IDÉE", t0="@même", y=340, size=80, tilt=3)],
             sfx=[sfx("steps", 0, -24), sfx("pop", 0), sfx("pop", "@même")]),
    ])

    # 15 Tu attends.
    S.append([
        dict(set=METRO, dof=6,
             cam=push("med", 0, 60, 1.15, amt=1.1),
             items=[A("toi", 0, 60, 1.15, track=[dict(t=0, expr="sleepy"), dict(t=0, act="crossArms")])],
             ui=[tag("TU ATTENDS…", t0=0, y=250, size=90, tilt=-3)], sfx=[sfx("pop", 0)]),
    ])
    # 16 Une rame arrive.  17 Elle est pleine.  18 Tu la laisses passer.
    S.append([
        dict(set=METRO,
             cam=push("full", 0, 60, 1.15, amt=1.04, zk=.8),
             items=[TRAIN(0, "@end", -2800, 0, "out"), A("toi", 0, 150, 1.15, z=200, track=[dict(t=0, expr="happy")])],
             sfx=[sfx("whoosh", 0, -20)]),
    ])
    PACKW = [A(n, x, 60, 1.15, z=5 + i, track=[dict(t=0, expr="pain")]) for i, (n, x) in enumerate([("t1", -360), ("t4", -120), ("collegue2", 120), ("t5", 360)])]
    S.append([
        dict(set=WAGON, shake=[dict(t=0, amt=6, dur=.3)],
             cam=push("full", 0, 60, 1.15, amt=1.04, zk=.95),
             items=PACKW,
             ui=[tag("PLEINE", t0=0, y=230, size=110, tilt=-3)], sfx=[sfx("boom", 0)]),
    ])
    S.append([
        dict(set=METRO,
             cam=push("full", 0, 60, 1.15, amt=1.04, zk=.8),
             items=[TRAIN(0, "@end", 0, 2800, "in"), A("toi", 0, 150, 1.15, z=200, track=[dict(t=0, expr="annoyed"), dict(t=0, act="wave", side="R")])],
             ui=[tag("BYE…", t0=0, y=230, size=96, tilt=3)], sfx=[sfx("whoosh", 0, -20)]),
    ])

    # 19 La suivante est encore pire.
    PACK2 = [A(n, x, y, 1.15, z=z, track=[dict(t=0, expr=e)]) for n, x, y, z, e in
             [("t1", -330, 60, 1, "pain"), ("t4", 330, 60, 1, "pain"), ("collegue", -170, 90, 2, "annoyed"), ("t5", 170, 90, 2, "pain"), ("papa", 0, 110, 3, "furious"), ("t3", -480, 110, 3, "cry"), ("t2", 480, 110, 3, "pain")]]
    S.append([
        dict(set=WAGON, shake=[dict(t="@pire", amt=10, dur=.4)],
             cam=push("full", 0, 60, 1.15, amt=1.06, zk=.9),
             items=PACK2,
             ui=[tag("ENCORE PIRE", t0="@pire", y=230, size=100, tilt=-3)], sfx=[sfx("boom", "@pire")]),
    ])

    # 20 Finalement, tu réussis à monter.
    S.append([
        dict(set=WAGON,
             cam=push("full", 0, 60, 1.15, amt=1.06, zk=.95), shake=[dict(t="@monter", amt=6, dur=.3)],
             items=[A("t1", -330, 60, 1.15, track=[dict(t=0, expr="annoyed")]), A("t4", 330, 60, 1.15, track=[dict(t=0, expr="pain")]),
                    A("toi", -900, 70, 1.15, z=10, track=[dict(t=0, expr="determined"), dict(t=0, to=0, dur=.9, gait="walk"), dict(t="@monter", act="cheer", expr="joy")])],
             ui=[tag("TU ES MONTÉ !", t0="@monter", y=230, size=90, tilt=-3)], sfx=[sfx("pop", "@monter")]),
    ])

    # 21 Tu passes ton trajet coincé entre un monsieur qui écoute des vidéos sans écouteurs et une personne qui mange son petit-déjeuner.
    S.append([
        dict(set=WAGON,
             cam=push("full", 0, 60, 1.15, amt=1.05, zk=.95),
             items=[A("proprio", -360, 60, 1.15, holdR=PHONE, track=[dict(t=0, expr="laugh"), dict(t=0, act="show", side="R"), dict(t="@vidéos", act="laugh")]),
                    P("speaker", -620, -300, .6, z=20, pop="@vidéos", color="#2b2b30"),
                    A("t5", 360, 60, 1.15, holdL=dict(name="sandwich", s=.5), track=[dict(t=0, expr="happy"), dict(t="@mange", act="eat", side="L")]),
                    A("toi", 0, 70, 1.15, z=10, track=[dict(t=0, expr="pain"), dict(t=0, act="hands", rx=-30, ry=-330, lx=30, ly=-330), dict(t="@vidéos", look=-.6), dict(t="@mange", look=.6, expr="disgust")])],
             ui=[tag("COINCÉ", t0="@coincé", y=230, size=100, tilt=-3), tag("SANS ÉCOUTEURS", t0="@écouteurs", x=300, y=350, size=58, tilt=3), tag("PETIT-DÉJ", t0="@mange", x=780, y=350, size=66, tilt=-3)],
             sfx=[sfx("pop", "@coincé"), sfx("pop", "@écouteurs"), sfx("pop", "@mange")]),
    ])

    # 22 Tu arrives au bureau avec l'impression d'avoir déjà travaillé trois heures.
    S.append([
        dict(set=OFFICE,
             cam=push("full", 0, 60, 1.15, amt=1.06, zk=1.0),
             items=[A("toi", -500, 60, 1.15, track=[dict(t=0, expr="pain"), dict(t=0, to=0, dur=1.0, gait="walk"), dict(t=0, sym="sweat"), dict(t="@heures", act="facepalm", side="R"), dict(t="@heures", shiver=.6)])],
             ui=[tag("AU BUREAU", t0="@bureau", y=230, size=90, tilt=-3), tag("DÉJÀ 3 H DE BOULOT", t0="@heures", y=340, size=70, tilt=3)],
             sfx=[sfx("pop", "@bureau"), sfx("boom", "@heures")]),
    ])

    # 23 Le soir, tu veux faire quelques courses.
    S.append([
        dict(set=dict(name="banlieue", night=True),
             cam=push("full", 0, 60, 1.15, amt=1.05, zk=1.0),
             items=[A("toi", -700, 60, 1.15, track=[dict(t=0, expr="sleepy"), dict(t=0, to=100, dur=1.2, gait="walk")])],
             ui=[tag("LE SOIR", t0=.05, y=230, size=100, tilt=-3), tag("LES COURSES", t0="@courses", y=340, size=84, tilt=3)],
             sfx=[sfx("pop", .05), sfx("pop", "@courses")]),
    ])

    # 24 Tu entres dans un supermarché.
    S.append([
        dict(set=dict(name="market"),
             cam=push("full", 0, 60, 1.15, amt=1.05, zk=.95),
             items=[A("toi", -650, 60, 1.15, track=[dict(t=0, expr="happy"), dict(t=0, to=0, dur=.9, gait="walk")])],
             ui=[tag("LE SUPERMARCHÉ", t0="@supermarché", y=230, size=80, tilt=-3)], sfx=[sfx("ding", "@supermarché")]),
    ])

    # 25 Tu prends du pain, du lait, des pâtes et quelques fruits.
    GRO = [["PAIN", "2,10 €"], ["LAIT", "1,90 €"], ["PÂTES", "2,40 €"], ["FRUITS", "6,80 €"]]
    S.append([
        dict(set=PLAIN("#ffe9a8", "#ffdc85"), dof=0,
             cam=static(0, -560, 1.0, 1.05),
             items=[P("bill", 0, -700, 1.4, title="TON PANIER", items=GRO, pk=dict(n=[[0, 0], ["@pain", 0], ["@pain+.01", 1], ["@lait", 1], ["@lait+.01", 2], ["@pâtes", 2], ["@pâtes+.01", 3], ["@fruits", 3], ["@fruits+.01", 4]]))],
             sfx=[sfx("pop", "@pain"), sfx("pop", "@lait"), sfx("pop", "@pâtes"), sfx("pop", "@fruits")]),
    ])

    # 26 Tu passes à la caisse.  27 Trente euros.
    S.append([
        dict(set=dict(name="market", checkout=True, amount="..."),
             cam=push("full", 0, 60, 1.15, amt=1.05, zk=.95),
             items=[A("collegue2", 380, -40, 1.15, z=-5, track=[dict(t=0, expr="happy"), dict(t=0, act="typing")]),
                    A("toi", -200, 60, 1.15, holdR=BAG, track=[dict(t=0, expr="happy")])],
             ui=[tag("LA CAISSE", t0="@caisse", y=230, size=96, tilt=-3)], sfx=[sfx("ding", "@caisse")]),
    ])
    S.append([
        dict(set=dict(name="market", checkout=True, amount="30,00 €"), dof=0,
             cam=static(580, -560, 1.9, 1.06), shake=[dict(t=0, amt=10, dur=.3)],
             ui=[tag("30 € !", t0=0, y=1440, size=120, tilt=-4)], sfx=[sfx("cash", 0), sfx("boom", 0)]),
    ])

    # 28 Tu regardes ton ticket.
    S.append([
        dict(set=dict(name="market", checkout=True, amount="30,00 €"), dof=6,
             cam=push("cu", 0, 60, 1.15, amt=1.12),
             items=[A("toi", 0, 60, 1.15, holdR=dict(name="paper", s=.6), track=[dict(t=0, expr="shock"), dict(t=0, act="show", side="R"), dict(t=0, sym="sweat")])],
             ui=[tag("LE TICKET", t0="@ticket", y=300, size=96, tilt=-3)], sfx=[sfx("pop", "@ticket")]),
    ])

    # 29 Tu vérifies si la caissière n'a pas ajouté ton futur appartement dedans.
    S.append([
        dict(set=PLAIN("#ffe9a8", "#ffdc85"), dof=0,
             cam=static(0, -560, 1.0, 1.05),
             items=[P("bill", 0, -850, 1.4, title="TICKET", items=GRO + [["APPART ?", "???"]], total="30 €", pk=dict(n=[[0, 4], ["@appartement", 4], ["@appartement+.01", 5]]))],
             ui=[tag("TON FUTUR APPART ?", t0="@futur", y=1470, size=76, tilt=-3)], sfx=[sfx("pop", "@futur"), sfx("boom", "@appartement")]),
    ])

    # 30 Ton ami qui habite dans le 77 t'appelle.
    S.append([
        dict(set=dict(name="jardin"), dof=5,
             cam=push("med", 0, 60, 1.15, amt=1.08),
             items=[A("ami", 0, 60, 1.15, holdL=PHONE, track=[dict(t=0, expr="happy"), dict(t=0, act="show", side="L"), dict(t="@appelle", talk=.6)])],
             ui=[tag("TON AMI DU 77", t0="@ami", y=230, size=86, tilt=-3)], sfx=[sfx("ding", "@appelle")]),
    ])

    # 31 Il te demande pourquoi tu paies aussi cher pour vivre si près de Paris.
    S.append([
        dict(set=dict(name="jardin"), dof=5,
             cam=push("med", 0, 60, 1.15, amt=1.1),
             items=[A("ami", 0, 60, 1.15, holdL=PHONE, track=[dict(t=0, expr="confused"), dict(t=0, act="show", side="L"), dict(t="@demande", talk=2.4)])],
             ui=[bubble("Pourquoi tu paies\naussi cher ?", "@pourquoi", 560, 470, 56)], sfx=[sfx("pop", "@pourquoi")]),
    ])

    # 32 Tu lui expliques que tu gagnes du temps sur les trajets.
    S.append([
        dict(set=dict(name="studio"), dof=5,
             cam=push("med", 0, 60, 1.15, amt=1.1),
             items=[A("toi", 0, 60, 1.15, holdR=PHONE, track=[dict(t=0, expr="smug"), dict(t=0, act="show", side="R"), dict(t="@expliques", talk=1.8)])],
             ui=[bubble("Je gagne du temps\nsur les trajets !", "@expliques", 560, 470, 54)], sfx=[sfx("pop", "@expliques")]),
    ])

    # 33 Il te répond que lui, au moins, il a un jardin.
    S.append([
        dict(set=dict(name="jardin"), dof=0,
             cam=push("full", 0, 60, 1.15, amt=1.06, zk=1.0),
             items=[A("ami", 0, 60, 1.15, holdL=PHONE, track=[dict(t=0, expr="smug"), dict(t=0, act="show", side="L"), dict(t="@jardin", act="present", side="R", expr="proud")])],
             fx=[dict(kind="stars", t0="@jardin")],
             ui=[tag("LUI, IL A UN JARDIN", t0="@jardin", y=230, size=76, tilt=-3)], sfx=[sfx("birds", 0, -26), sfx("sparkle", "@jardin")]),
    ])

    # 34 Mais malgré tout, tu aimes ton quartier.
    S.append([
        dict(set=BAN, dof=3,
             cam=push("full", 0, 60, 1.15, amt=1.06, zk=1.0),
             items=[A("toi", 0, 60, 1.15, track=[dict(t=0, expr="love"), dict(t="@aimes", act="hug")])],
             fx=[dict(kind="hearts", t0="@aimes")],
             ui=[tag("TON QUARTIER", t0="@quartier", y=230, size=90, tilt=-3)], sfx=[sfx("sparkle", "@aimes")]),
    ])

    # 35 Tu connais les commerces, les rues et les habitudes.
    S.append([
        dict(set=dict(name="cafe", sign="BOULANGERIE"), dof=5,
             cam=push("full", 0, 60, 1.15, amt=1.05, zk=.95),
             items=[A("serveur", 230, 60, 1.15, track=[dict(t=0, expr="joy"), dict(t=0, act="wave", side="L")]), A("toi", -230, 60, 1.15, track=[dict(t=0, expr="joy"), dict(t=0, act="wave", side="R")])],
             ui=[tag("LES COMMERCES", t0="@commerces", y=230, size=84, tilt=-3)], sfx=[sfx("pop", "@commerces")]),
        dict(cut="rues", set=BAN,
             cam=[dict(t=0, x=-300, y=-480, z=1.15), dict(t="@end", x=300, y=-480, z=1.2)],
             items=[A("toi", -700, 60, 1.15, track=[dict(t=0, expr="smug"), dict(t=0, to=600, dur=1.8, gait="walk")])],
             ui=[tag("LES RUES", t0=0, y=230, size=90, tilt=3), tag("LES HABITUDES", t0="@habitudes", y=340, size=80, tilt=-3)],
             sfx=[sfx("pop", 0), sfx("pop", "@habitudes")]),
    ])

    # 36 Et quand quelqu'un te demande où tu habites, tu réponds fièrement : dans le 92.
    S.append([
        dict(set=OFFICE, dof=5,
             cam=push("med", 0, 60, 1.15, amt=1.08),
             items=[A("collegue", 0, 60, 1.15, track=[dict(t=0, expr="happy"), dict(t="@demande", act="explain"), dict(t="@demande", talk=1.0)])],
             ui=[bubble("Tu habites où ?", "@demande", 560, 470, 60)], sfx=[sfx("pop", "@demande")]),
        dict(cut="réponds", set=dict(name="banlieue", sign="92", signSize=150), dof=5,
             cam=push("med", 0, 60, 1.15, amt=1.12), punch=[dict(t="@92", amt=.08)],
             items=[A("toi", 0, 60, 1.15, track=[dict(t=0, expr="proud"), dict(t=0, act="proud"), dict(t="@92", sym="stars")])],
             ui=[bubble("Dans le 92 !", "@92", 560, 470, 70), tag("FIÈREMENT", t0="@fièrement", y=1460, size=86, tilt=-3)],
             sfx=[sfx("pop", "@fièrement"), sfx("sparkle", "@92")]),
    ])

    # 37 Même si ton compte bancaire, lui, aimerait déménager.
    S.append([
        dict(set=PLAIN("#ffe0e0", "#ffcccc"), dof=0,
             cam=static(0, -560, 1.0, 1.06), shake=[dict(t="@déménager", amt=8, dur=.3)],
             items=[phone_insert("MA BANQUE\n\nSOLDE :\n- 42 €", color="#fff1f1", tc="#e8433b")],
             ui=[tag("TON COMPTE", t0="@compte", y=230, size=90, tilt=-3), tag("VEUT DÉMÉNAGER", t0="@déménager", y=1440, size=84, tilt=3)],
             sfx=[sfx("pop", "@compte"), sfx("boom", "@déménager")]),
    ])

    # 38 Et toi, tu pourrais vivre dans les Hauts-de-Seine ?
    S.append([
        dict(set=dict(name="plain", color="#2a4fa8", dots="#3a62c2"), dof=0,
             cam=push("med", 0, 60, 1.15, amt=1.06),
             items=[A("toi", 0, 60, 1.15, track=[dict(t=0, expr="happy"), dict(t=0, talk=.6), dict(t="@vivre", act="point", side="L", look=.3)])],
             ui=[tag("ET TOI ?", t0=.05, y=230, size=96, tilt=-3), tag("VIVRE DANS LE 92 ?", t0="@vivre", y=340, size=72, tilt=3)],
             sfx=[sfx("pop", .05), sfx("pop", "@vivre")]),
    ])
    return S
