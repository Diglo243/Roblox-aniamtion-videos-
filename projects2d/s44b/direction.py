"""« Pourquoi c'est horrible de vivre en Loire-Atlantique ? » — shot list, cued on the spoken words."""

TEAL = "#2fb59a"
HAIR = dict(style="swept", color="#6b3e26")
HERO = dict(gender="m", skin="light", hair=HAIR, top=dict(style="hoodie", color=TEAL), bottom=dict(style="pants", color="#3d4a73"), shoes="#f3f1ec")
CAST = {
    "toi_kid": dict(HERO, kid=True, top=dict(style="tee", color=TEAL, sleeve="short", logo="star"), bottom=dict(style="shorts", color="#3f6fb0")),
    "toi": HERO,
    "toi_veste": dict(HERO, top=dict(style="coat", color="#2f6b5a", inner="#ffffff")),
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


def direction():
    S = []
    NTS = dict(name="nantes", crane=True)
    NTSW = dict(name="nantes", castle=True, crane=True)
    BEACH = dict(name="beach")
    HW = dict(name="road", highway=True)
    ROAD = dict(name="road", stop=-500)
    GREY = PLAIN("#c9d1dc", "#b8c1ce")
    BAG = dict(name="shopBag", s=.55)
    MOVE = lambda a, b, t0, t1: [dict(t=t0, x=a), dict(t=t1, x=b, ease="inout")]
    TREES = [P("tree", x, 60, k, z=z) for x, k, z in [(-620, 1.1, 2), (600, 1.2, 2), (-260, .8, 1), (300, .85, 1)]]
    TRAFFIC = drive("t4", -1350, color="#4fa3e0", track=[dict(t=0, expr="annoyed")]) + drive("collegue2", 1350, color="#58b368", track=[dict(t=0, expr="sleepy")])
    BATH = [A(n, x, 60, 1.15, z=8, track=[dict(t=0, expr=e, look=(.4 if x < 0 else -.4))]) for (n, x), e in zip(
        [("t1", -620), ("t4", -330), ("collegue2", 330), ("t5", 620), ("t3", -900), ("papa", 900)], ["happy", "laugh", "sleepy", "happy", "neutral", "joy"])]
    PARASOLS = [P("parasol", -560, -60, .9, z=5, color="#2f7fd8"), P("parasol", 560, -60, .9, z=5, color="#ffd23f")]

    # 0 Pourquoi c'est horrible de vivre en Loire-Atlantique ?
    S.append([
        dict(set=NTS, dof=4, cam=push("med", 0, 60, 1.15, amt=1.1), punch=[dict(t="@en+0.2", amt=.1)],
             items=[A("toi", 0, 60, 1.15, track=[dict(t=0, expr="annoyed"), dict(t="@horrible", act="facepalm", side="R"), dict(t="@en+0.2", sym="sweat")])],
             ui=[tag("LOIRE-ATLANTIQUE", t0="@en+0.15", y=250, size=96, tilt=-4)], sfx=[sfx("pop", "@en+0.15")]),
    ])
    # 1 Au début, tu arrives dans le 44 et tu te dis que tu as trouvé le bon équilibre.
    S.append([
        dict(set=NTS, cam=push("full", 0, 60, 1.15, amt=1.05),
             items=[A("toi", -480, 60, 1.15, holdR=dict(name="suitcase", s=.6), track=[dict(t=0, expr="happy"), dict(t=0, to=0, dur=1.0, gait="walk"), dict(t="@équilibre", expr="love", act="hug", sym="heart")])],
             ui=[tag("LE 44", t0="@44", y=230, size=120, tilt=-3), tag("LE BON ÉQUILIBRE", t0="@équilibre", y=345, size=90, tilt=3)],
             sfx=[sfx("steps", 0, -26), sfx("pop", "@44"), sfx("sparkle", "@équilibre")]),
    ])
    # 2 Tu as l'océan pas très loin, des villes dynamiques, des paysages magnifiques…
    S.append([
        dict(set=BEACH, cam=push("full", 0, 60, 1.15, amt=1.05),
             items=[A("toi_ete", 0, 60, 1.15, track=[dict(t=0, expr="joy"), dict(t=.3, act="armsUp")])],
             ui=[tag("L'OCÉAN", t0=.1, y=230, size=120, tilt=-3)], sfx=[sfx("waves", 0, -22), sfx("pop", .1)]),
        dict(cut="villes", set=NTSW, dof=0, cam=[dict(t=0, x=-700, y=-950, z=.72), dict(t="@end", x=-300, y=-950, z=.76)],
             ui=[tag("VILLES DYNAMIQUES", t0=0, y=230, size=90, tilt=3)], sfx=[sfx("pop", 0)]),
        dict(cut="paysages", set=HW, dof=0, cam=[dict(t=0, x=-400, y=-800, z=.75), dict(t="@end", x=0, y=-800, z=.8)], items=TREES,
             ui=[tag("PAYSAGES MAGNIFIQUES", t0=0, y=230, size=80, tilt=-3)], sfx=[sfx("birds", 0, -24), sfx("sparkle", "@magnifiques")]),
    ])
    # 3 Tu imagines déjà tes week-ends au bord de la mer.
    S.append([
        dict(set=BEACH, dof=4, cam=push("med", 0, 60, 1.15, amt=1.1),
             items=[A("toi_ete", 0, 60, 1.15, track=[dict(t=0, expr="love"), dict(t="@imagines", sym="notes"), dict(t="@mer", act="stretch")])],
             ui=[tag("TES WEEK-ENDS", t0="@imagines", y=250, size=96, tilt=-3), tag("AU BORD DE LA MER", t0="@mer", y=360, size=86, tilt=3)],
             sfx=[sfx("waves", 0, -24), sfx("pop", "@imagines"), sfx("sparkle", "@mer")]),
    ])
    # 4 Tu t'installes, tu découvres les marchés, les petites communes et les spécialités locales.
    S.append([
        dict(set=dict(name="living"), dof=4, cam=push("full", 0, 60, 1.15, amt=1.05),
             items=[A("toi", -500, 60, 1.15, holdR=dict(name="box", s=.5, text="CARTONS"), track=[dict(t=0, expr="joy"), dict(t=0, to=0, dur=.8, gait="walk")])],
             ui=[tag("TU T'INSTALLES", t0=.05, y=230, size=96, tilt=-3)], sfx=[sfx("steps", 0, -26), sfx("pop", .05)]),
        dict(cut="découvres", set=NTS, cam=push("full", 0, 60, 1.15, amt=1.05, zk=.85),
             items=[A("serveur", 250, 60, 1.15, z=5, track=[dict(t=0, expr="joy"), dict(t=0, act="present", side="L")]),
                    P("table", 250, 250, 1.0, w=700, h=220, cloth="#58b368", z=300), P("tomato", 120, 40, .7, z=310), P("carrot", 300, 40, .7, z=310), P("tomato", 420, 40, .6, z=310),
                    A("toi", -330, 60, 1.15, holdR=BAG, z=20, track=[dict(t=0, expr="love"), dict(t="@marchés", sym="heart")])],
             ui=[tag("LES MARCHÉS", t0="@marchés", y=230, size=100, tilt=3)], sfx=[sfx("pop", "@marchés")]),
        dict(cut="petites", set=dict(name="jardin"), cam=push("full", 0, 60, 1.15, amt=1.05, zk=.9),
             items=[A("toi", -250, 60, 1.15, track=[dict(t=0, expr="happy"), dict(t=0, to=80, dur=1.0, gait="walk")])],
             ui=[tag("LES PETITES COMMUNES", t0=0, y=230, size=84, tilt=-3)], sfx=[sfx("steps", 0, -26), sfx("pop", 0)]),
        dict(cut="spécialités", set=dict(name="cafe", sign="CRÊPERIE"), dof=0, cam=static(0, -400, 1.05, 1.08),
             items=[A("toi", 0, 120, 1.15, sit=1, z=5, track=[dict(t=0, expr="love"), dict(t=.2, sym="heart")]),
                    P("table", 0, 250, 1.0, w=1200, h=220, cloth="#2a4fa8", z=300), P("galette", 0, 120, 1.0, z=310, pop=0)],
             ui=[tag("LES SPÉCIALITÉS", t0=0, y=230, size=96, tilt=3)], sfx=[sfx("pop", 0), sfx("sparkle", .3)]),
    ])
    # 5 Tu te dis que la vie va être beaucoup plus tranquille.
    S.append([
        dict(set=dict(name="jardin"), dof=5, cam=push("med", 0, 60, 1.15, amt=1.1),
             items=[A("toi", 0, 60, 1.15, track=[dict(t=0, expr="love"), dict(t=0, act="stretch"), dict(t="@tranquille", sym="notes")])],
             ui=[tag("PLUS TRANQUILLE", t0="@tranquille", y=250, size=100, tilt=-3)], sfx=[sfx("birds", 0, -26), sfx("sparkle", "@tranquille")]),
    ])
    # 6 Mais très vite, tu découvres que vivre près de Nantes ne signifie pas forcément vivre à côté de tout.
    S.append([
        dict(set=NTS, dof=5, cam=push("med", 0, 60, 1.15, amt=1.08),
             items=[A("toi", 0, 60, 1.15, track=[dict(t=0, expr="happy"), dict(t="@vite", expr="worried", look=-.3)])],
             ui=[tag("MAIS TRÈS VITE…", t0=.05, y=250, size=96, tilt=-3)], sfx=[sfx("riser", 0, -24)]),
        dict(cut="près", set=PLAIN("#d7ecfb", "#c3e2f8"), dof=0, cam=static(0, -600, 1.0, 1.06),
             items=[P("mapPins", 0, -640, 1.0, pop=0, pins=[[-230, 420, "TOI", "#2fb59a"], [180, -380, "NANTES", "#e8433b"], [-220, -150, "TRAVAIL", "#4fa3e0"], [240, 50, "COMMERCES", "#a77bd8"]],
                      pk=dict(n=[[0, 1], ["@Nantes", 2], ["@signifie", 3], ["@tout", 4]]))],
             ui=[tag("PRÈS DE NANTES", t0="@Nantes", y=300, size=96, tilt=-3), tag("PAS À CÔTÉ DE TOUT", t0="@forcément", y=1440, size=86, tilt=3)],
             sfx=[sfx("pop", "@Nantes"), sfx("pop", "@signifie"), sfx("boom", "@forcément")]),
    ])
    # 7 Tu dois aller travailler.
    S.append([
        dict(set=dict(name="banlieue", sign="44", signX=-4000), cam=push("full", 0, 60, 1.15, amt=1.05),
             items=[A("toi_adult", -400, 60, 1.15, holdR=dict(name="schoolbag", s=.5), track=[dict(t=0, expr="sleepy"), dict(t=0, to=0, dur=.8, gait="walk")])],
             ui=[tag("LE TRAVAIL", t0="@travailler", y=230, size=110, tilt=-3)], sfx=[sfx("steps", 0, -26), sfx("pop", "@travailler")]),
    ])
    # 8 Tu prends la voiture, tu regardes ton GPS et tu vois déjà les ralentissements.
    S.append([
        dict(set=ROAD, cam=[dict(t=0, x=-300, y=-520, z=1.0), dict(t="@end", x=0, y=-520, z=1.02)],
             items=drive("toi_adult", -300, 300, "#ffd23f", [dict(t=0, expr="determined"), dict(t="@voiture", sym="stars")], keys=MOVE(-300, 0, 0, .8)),
             ui=[tag("LA VOITURE", t0="@voiture", y=230, size=110, tilt=-3)], sfx=[sfx("engine", 0, -24), sfx("pop", "@voiture")]),
        dict(cut="GPS", set=dict(name="plain", color="#ff9a3c", rays="#ffd9b0"), dof=0, cam=static(0, -560, 1.0, 1.06), shake=[dict(t="@ralentissements", amt=8, dur=.3)],
             items=[phone_insert("GPS\n\nBOUCHONS\n+25 MIN", color="#fff4e6", tc="#e8433b", ts=84)],
             ui=[tag("DÉJÀ DES RALENTISSEMENTS", t0="@ralentissements", y=1430, size=70, tilt=-3)], sfx=[sfx("ding", 0), sfx("boom", "@ralentissements")]),
    ])
    # 9 Tu pensais arriver rapidement, mais tu passes une partie de ton trajet à regarder les feux arrière des autres voitures.
    S.append([
        dict(set=ROAD, cam=CARCAM(0, 1.15),
             items=drive("toi_adult", 0, 300, "#ffd23f", [dict(t=0, expr="smug"), dict(t="@rapidement", sym="stars")]),
             ui=[tag("RAPIDEMENT ?", t0="@rapidement", y=230, size=100, tilt=-3)], sfx=[sfx("whoosh", "@rapidement", -22)]),
        dict(cut="passes", set=ROAD, cam=[dict(t=0, x=0, y=-520, z=.8), dict(t="@end", x=0, y=-520, z=.72)],
             items=TRAFFIC + drive("t1", -2700, color="#a77bd8") + drive("t5", 2700, color="#ff7a6b") +
                   drive("toi_adult", 0, 300, "#ffd23f", [dict(t=0, expr="annoyed"), dict(t="@feux", act="facepalm", side="R")]),
             ui=[tag("LES FEUX ARRIÈRE", t0="@feux", y=230, size=96, tilt=3), tag("DES AUTRES", t0="@autres", y=340, size=96, tilt=-3)],
             sfx=[sfx("engine", 0, -26), sfx("pop", "@feux"), sfx("pop", "@autres")]),
    ])
    # 10 Tu décides alors de prendre les transports.
    S.append([
        dict(set=ROAD, cam=push("full", -300, 60, 1.15, amt=1.05, zk=.95),
             items=[A("toi_adult", -400, 60, 1.15, z=10, track=[dict(t=0, expr="determined"), dict(t=0, to=-450, dur=.4, gait="walk"), dict(t="@transports", act="proud")])],
             ui=[tag("LES TRANSPORTS", t0="@transports", y=230, size=100, tilt=-3)], sfx=[sfx("pop", "@transports")]),
    ])
    # 11 Sauf que selon ta commune, les horaires ne correspondent pas toujours à ton emploi du temps.
    S.append([
        dict(set=GREY, dof=0, cam=static(0, -600, 1.0, 1.05),
             items=[P("trainBoard", 0, -720, 1.0, pop=0, blink=True, rows=[["06:12", "NANTES", "BUS"], ["08:47", "NANTES", "BUS"], ["17:05", "TA COMMUNE", "DERNIER"]])],
             ui=[tag("SELON TA COMMUNE", t0="@selon", y=300, size=90, tilt=-3), tag("LES HORAIRES", t0="@horaires", y=1430, size=100, tilt=3)],
             sfx=[sfx("pop", "@selon"), sfx("ding", "@horaires")]),
        dict(cut="correspondent", set=ROAD, dof=5, cam=push("med", -400, 60, 1.15, amt=1.1),
             items=[A("toi_adult", -400, 60, 1.15, holdL=PHONE, track=[dict(t=0, expr="confused"), dict(t=0, act="show", side="L"), dict(t="@emploi", sym="?")])],
             ui=[tag("TON EMPLOI DU TEMPS", t0="@emploi", y=250, size=84, tilt=-3)], sfx=[sfx("pop", "@emploi")]),
    ])
    # 12 Tu rates une correspondance et tu dois revoir toute ton organisation.
    S.append([
        dict(set=ROAD, cam=push("full", -300, 60, 1.15, amt=1.04, zk=.82),
             items=[P("bus", 0, 440, .85, z=80, line="44", color="#2fb59a", keys=[dict(t=0, x=500), dict(t="@correspondance", x=2800, ease="in")]),
                    A("toi_adult", -450, 60, 1.15, z=10, track=[dict(t=0, expr="shock"), dict(t=0, act="wave", side="R"), dict(t="@correspondance", sym="!")])],
             ui=[tag("CORRESPONDANCE RATÉE", t0="@correspondance", y=230, size=80, tilt=-3)], sfx=[sfx("engine", 0, -22), sfx("whoosh", "@correspondance", -20), sfx("boom", "@correspondance")]),
        dict(cut="revoir", set=PLAIN("#ffe2c4", "#ffd3a8"), dof=0, cam=push("med", 0, 60, 1.15, amt=1.1), shake=[dict(t="@organisation", amt=8, dur=.3)],
             items=[A("toi_adult", 0, 60, 1.15, ap=dict(messyHair=True), track=[dict(t=0, expr="pain"), dict(t=0, act="explain"), dict(t="@organisation", sym="sweat")])],
             ui=[tag("TOUTE TON ORGANISATION", t0="@organisation", y=250, size=76, tilt=-3)], sfx=[sfx("boom", "@organisation")]),
    ])
    # 13 Le week-end, tu veux aller à La Baule ou à Pornic.
    S.append([
        dict(set=dict(name="road", sun=True), cam=[dict(t=0, x=-300, y=-520, z=1.0), dict(t="@end", x=300, y=-520, z=1.0)],
             items=drive("toi_ete", -300, 300, "#ffd23f", [dict(t=0, expr="joy"), dict(t="@Baule", act="wave", side="L")], keys=MOVE(-300, 300, 0, 2.0)),
             ui=[tag("LE WEEK-END", t0=.05, y=230, size=100, tilt=-3), tag("LA BAULE", t0="@Baule", y=340, size=100, tilt=3), tag("OU PORNIC", t0="@Pornic", y=450, size=96, tilt=-3)],
             sfx=[sfx("engine", 0, -24), sfx("pop", .05), sfx("pop", "@Baule"), sfx("pop", "@Pornic")]),
    ])
    # 14 Tu imagines une promenade tranquille face à l'océan.
    S.append([
        dict(set=BEACH, cam=push("full", 0, 60, 1.15, amt=1.05),
             items=[A("toi_ete", -420, 60, 1.15, track=[dict(t=0, expr="love"), dict(t=0, to=120, dur=2.0, gait="walk"), dict(t="@tranquille", sym="notes")])],
             ui=[tag("PROMENADE TRANQUILLE", t0="@promenade", y=230, size=80, tilt=-3), tag("FACE À L'OCÉAN", t0="@face", y=340, size=96, tilt=3)],
             sfx=[sfx("waves", 0, -22), sfx("pop", "@promenade"), sfx("pop", "@face")]),
    ])
    # 15 Sauf que dès qu'il fait beau, tout le monde semble avoir eu exactement la même idée.
    S.append([
        dict(set=BEACH, cam=push("full", 0, 60, 1.15, amt=1.04, zk=.78),
             items=PARASOLS + BATH + [A("toi_ete", 0, 160, 1.15, z=50, track=[dict(t=0, expr="joy"), dict(t="@monde", expr="shock", act="shock", sym="!")])],
             ui=[tag("DÈS QU'IL FAIT BEAU", t0="@beau", y=230, size=86, tilt=-3), tag("TOUT LE MONDE", t0="@monde", y=340, size=96, tilt=3), tag("LA MÊME IDÉE", t0="@même", y=450, size=90, tilt=-3)],
             sfx=[sfx("waves", 0, -26), sfx("pop", "@beau"), sfx("boom", "@monde"), sfx("pop", "@même")]),
    ])
    # 16 Tu passes plus de temps à chercher une place qu'à profiter de la plage.
    S.append([
        dict(set=dict(name="road", sun=True), cam=[dict(t=0, x=100, y=-560, z=.9), dict(t="@end", x=100, y=-560, z=.95)],
             items=[P("parkSign", 520, 60, 1.0, z=5, pop=0, pk=dict(full=[[0, 0], ["@place", 0], ["@place+0.05", 1]]))] +
                   drive("toi_ete", -200, 300, "#ffd23f", [dict(t=0, expr="worried", look=.4), dict(t="@place", expr="shock", sym="!")], z=40),
             ui=[tag("CHERCHER UNE PLACE", t0="@chercher", y=230, size=86, tilt=-3)], sfx=[sfx("engine", 0, -26), sfx("pop", "@chercher"), sfx("boom", "@place")]),
        dict(cut="profiter", set=BEACH, dof=4, cam=push("med", 0, 60, 1.15, amt=1.1),
             items=[A("toi_ete", 0, 60, 1.15, track=[dict(t=0, expr="sad"), dict(t="@plage", expr="cry")])],
             ui=[tag("LA PLAGE ?", t0="@plage", y=250, size=110, tilt=-3)], sfx=[sfx("waves", 0, -26), sfx("pop", "@plage")]),
    ])
    # 17 Et quand tu rentres, tu découvres que ton linge n'a toujours pas séché à cause de l'humidité.
    S.append([
        dict(set=dict(name="jardin"), fx=[dict(kind="tint", color="rgba(90,110,140,.28)", t0=0)], cam=push("full", 0, 60, 1.15, amt=1.05, zk=.85),
             items=[P("laundry", 230, 60, 1.0, z=5),
                    A("toi", -380, 60, 1.15, z=20, track=[dict(t=0, expr="happy"), dict(t=0, to=-320, dur=.5, gait="walk"), dict(t="@linge", act="point", side="R", look=.5), dict(t="@séché", expr="shock", sym="!"), dict(t="@cause", expr="annoyed", act="crossArms", sym="anger")])],
             ui=[tag("TON LINGE", t0="@linge", y=230, size=100, tilt=-3), tag("TOUJOURS PAS SÉCHÉ", t0="@séché", y=340, size=86, tilt=3), tag("L'HUMIDITÉ", t0="@cause", y=1460, size=110, tilt=-3)],
             sfx=[sfx("pop", "@linge"), sfx("boom", "@séché"), sfx("pop", "@cause")]),
    ])
    # 18 Finalement, tu as l'océan, la campagne et des villes agréables… mais tu dois parfois choisir entre profiter de tout ça et réussir à te déplacer.
    S.append([
        dict(set=BEACH, dof=4, cam=push("full", 0, 60, 1.15, amt=1.06),
             items=[A("toi_ete", 0, 60, 1.15, track=[dict(t=0, expr="happy"), dict(t=.4, act="present", side="R")])],
             ui=[tag("L'OCÉAN", t0=.5, y=230, size=110, tilt=-3)], sfx=[sfx("waves", 0, -26), sfx("pop", .5)]),
        dict(cut="campagne", set=HW, dof=0, cam=[dict(t=0, x=-300, y=-800, z=.78), dict(t="@end", x=0, y=-800, z=.82)], items=TREES,
             ui=[tag("LA CAMPAGNE", t0=0, y=230, size=100, tilt=3)], sfx=[sfx("birds", 0, -24), sfx("pop", 0)]),
        dict(cut="villes", set=NTSW, dof=0, cam=[dict(t=0, x=300, y=-950, z=.72), dict(t="@end", x=0, y=-950, z=.76)],
             ui=[tag("DES VILLES AGRÉABLES", t0=0, y=230, size=80, tilt=-3)], sfx=[sfx("pop", 0)]),
        dict(cut="choisir", set=dict(name="plain", color="#2f7f5a", dots="#3a8f68"), dof=0, cam=push("med", 0, 60, 1.15, amt=1.08),
             items=[A("toi", 0, 60, 1.15, track=[dict(t=0, expr="confused"), dict(t="@profiter", act="present", side="R"), dict(t="@réussir", act="present", side="L", sym="sweat")])],
             ui=[tag("CHOISIR", t0=.05, y=230, size=110, tilt=-3), tag("PROFITER", t0="@profiter", y=340, size=100, tilt=3), tag("OU TE DÉPLACER", t0="@réussir", y=1460, size=90, tilt=-3)],
             sfx=[sfx("pop", .05), sfx("pop", "@profiter"), sfx("boom", "@réussir")]),
    ])
    # 19 Alors, toi, tu pourrais vivre dans le 44 ou tu préfères rester ailleurs ?
    S.append([
        dict(set=dict(name="plain", color="#2a4fa8", dots="#3a62c2"), dof=0, cam=push("med", 0, 60, 1.15, amt=1.06),
             items=[A("toi", 0, 60, 1.15, track=[dict(t=0, expr="happy"), dict(t=0, talk=.6), dict(t="@vivre", act="point", side="L", look=.3), dict(t="@préfères", act="shrug")])],
             ui=[tag("ET TOI ?", t0=.05, y=230, size=96, tilt=-3), tag("VIVRE DANS LE 44 ?", t0="@vivre", y=340, size=84, tilt=3), tag("OU AILLEURS ?", t0="@préfères", y=450, size=86, tilt=-3)],
             sfx=[sfx("pop", .05), sfx("pop", "@vivre"), sfx("pop", "@préfères")]),
    ])
    return S
