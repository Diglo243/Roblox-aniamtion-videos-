"""« Pourquoi c'est horrible de vivre à Lille ? » — shot list, cued on the spoken words."""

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
    LIL = dict(name="lille")
    LILR = dict(name="lille", rain=True)
    LILN = dict(name="lille", night=True)
    RAIN = [dict(kind="rain", t0=0, n=120, slant=25)]
    UMB = dict(name="umbrella", s=.9, color="#2a4fa8")
    UMBI = dict(name="umbrella", s=.9, color="#2a4fa8", inv=1)
    FRIES = dict(name="fries", s=.45)
    ESTAMINET = dict(name="cafe", sign="ESTAMINET")
    ROAD = dict(name="road")
    MOVE = lambda a, b, t0, t1: [dict(t=t0, x=a), dict(t=t1, x=b, ease="inout")]
    TABLE = lambda pv=0: [P("table", 0, 250, 1.0, w=1200, h=220, cloth="#c8553d", z=300),
                          P("drink", -300, 50, .8, z=301, color="#ffd23f", pop=pv), P("drink", 300, 50, .8, z=301, color="#ffd23f", pop=pv)]
    WALKERS = [A(n, x, 60, 1.15, z=5 + i, track=[dict(t=0, expr=e), dict(t=0, to=x + d, dur=3.0, gait="walk")]) for i, (n, x, d, e) in enumerate(
        [("t1", -700, 250, "happy"), ("t4", 650, -250, "joy"), ("t5", -250, 200, "happy"), ("collegue2", 300, -200, "laugh")])]
    CROWD = [A(n, x, y, 1.15, z=20 + i, track=[dict(t=0, expr=ex), dict(t=0, act=a)]) for i, (n, x, y, ex, a) in enumerate(
        [("t1", -560, 70, "annoyed", "crossArms"), ("t4", -190, 90, "sleepy", "idle"), ("collegue2", 190, 70, "annoyed", "idle"), ("t5", 560, 90, "sleepy", "crossArms"),
         ("t2", -380, 150, "neutral", "idle"), ("mamie", 380, 150, "annoyed", "idle")])]
    PACK = [A("t1", -330, 60, 1.15, track=[dict(t=0, expr="annoyed")]), A("t4", 330, 60, 1.15, track=[dict(t=0, expr="pain")]),
            A("collegue", -170, 90, 1.15, z=-5, track=[dict(t=0, expr="sleepy")]), A("t5", 170, 90, 1.15, z=-5, track=[dict(t=0, expr="pain")])]

    # 0 Pourquoi c'est horrible de vivre à Lille ?
    S.append([
        dict(set=LIL, dof=4, cam=push("med", 0, 60, 1.15, amt=1.1), punch=[dict(t="@Lille", amt=.1)],
             items=[A("toi", 0, 60, 1.15, track=[dict(t=0, expr="annoyed"), dict(t="@horrible", act="facepalm", side="R"), dict(t="@Lille", sym="sweat")])],
             ui=[tag("LILLE", t0="@Lille", y=250, size=130, tilt=-4)], sfx=[sfx("pop", "@Lille")]),
    ])
    # 1 Au début, tu arrives à Lille et tu trouves la ville incroyable.
    S.append([
        dict(set=LIL, cam=push("full", 0, 60, 1.15, amt=1.05),
             items=[A("toi", -480, 60, 1.15, holdR=dict(name="suitcase", s=.6), track=[dict(t=0, expr="happy"), dict(t=0, to=0, dur=1.0, gait="walk"), dict(t="@incroyable", expr="love", act="hug", sym="heart")])],
             ui=[tag("INCROYABLE", t0="@incroyable", y=230, size=110, tilt=-3)], sfx=[sfx("steps", 0, -26), sfx("sparkle", "@incroyable")]),
    ])
    # 2 Les rues animées, les façades colorées, les petites places…
    S.append([
        dict(set=LIL, cam=push("full", 0, 60, 1.15, amt=1.04, zk=.75), items=WALKERS,
             ui=[tag("LES RUES ANIMÉES", t0=0, y=230, size=90, tilt=-3)], sfx=[sfx("pop", 0), sfx("steps", 0, -28)]),
        dict(cut="façades", set=LIL, dof=0, cam=[dict(t=0, x=-700, y=-1050, z=.72), dict(t="@end", x=-400, y=-1050, z=.76)],
             ui=[tag("LES FAÇADES COLORÉES", t0=0, y=230, size=80, tilt=3)], sfx=[sfx("pop", 0)]),
        dict(cut="petites", set=ESTAMINET, cam=push("full", 0, 120, 1.15, amt=1.06, zk=.95, sit=True),
             items=[A("t2", -330, 120, 1.15, sit=1, z=5, track=[dict(t=0, expr="joy"), dict(t=0, act="laugh")]), A("t3", 330, 120, 1.15, sit=1, z=5, track=[dict(t=0, expr="happy"), dict(t=0, talk=1.5)])] + TABLE(),
             ui=[tag("LES PETITES PLACES", t0=0, y=230, size=90, tilt=-3)], sfx=[sfx("pop", 0)]),
    ])
    # 3 Tu te dis que tu vas adorer cette ambiance du Nord.
    S.append([
        dict(set=LIL, dof=5, cam=push("med", 0, 60, 1.15, amt=1.1),
             items=[A("toi", 0, 60, 1.15, track=[dict(t=0, expr="happy"), dict(t="@adorer", act="armsUp", expr="joy"), dict(t="@Nord", sym="stars")])],
             ui=[tag("L'AMBIANCE DU NORD", t0="@ambiance", y=250, size=86, tilt=-3)], sfx=[sfx("sparkle", "@ambiance")]),
    ])
    # 4 Tu t'installes, tu découvres les restaurants, les bars et les spécialités locales.
    S.append([
        dict(set=dict(name="living"), dof=4, cam=push("full", 0, 60, 1.15, amt=1.05),
             items=[A("toi", -500, 60, 1.15, holdR=dict(name="box", s=.5, text="CARTONS"), track=[dict(t=0, expr="joy"), dict(t=0, to=0, dur=.8, gait="walk")])],
             ui=[tag("TU T'INSTALLES", t0=.05, y=230, size=96, tilt=-3)], sfx=[sfx("steps", 0, -26), sfx("pop", .05)]),
        dict(cut="découvres", set=ESTAMINET, cam=push("full", 0, 60, 1.15, amt=1.06, zk=.9),
             items=[A("toi", 0, 60, 1.15, track=[dict(t=0, expr="love"), dict(t="@restaurants", act="present", side="R"), dict(t="@bars", act="present", side="L"), dict(t="@spécialités", act="armsUp", sym="heart")])],
             ui=[tag("LES RESTAURANTS", t0="@restaurants", y=230, size=86, tilt=-3), tag("LES BARS", t0="@bars", y=340, size=96, tilt=3), tag("LES SPÉCIALITÉS", t0="@spécialités", y=1440, size=86, tilt=-3)],
             sfx=[sfx("pop", "@restaurants"), sfx("pop", "@bars"), sfx("sparkle", "@spécialités")]),
    ])
    # 5 Tu goûtes une carbonnade flamande et tu comprends pourquoi les habitants sont aussi fiers de leur cuisine.
    S.append([
        dict(set=ESTAMINET, dof=0, cam=static(0, -400, 1.05, 1.08),
             items=[A("toi", 0, 120, 1.15, sit=1, z=5, track=[dict(t=0, expr="happy"), dict(t="@carbonnade", expr="love", sym="heart")]),
                    P("table", 0, 250, 1.0, w=1200, h=220, cloth="#c8553d", z=300), P("carbonnade", 0, 120, 1.0, z=310, pop="@goûtes")],
             ui=[tag("CARBONNADE", t0="@carbonnade", y=230, size=110, tilt=-3), tag("FLAMANDE", t0="@flamande", y=345, size=100, tilt=3)],
             sfx=[sfx("pop", "@goûtes"), sfx("sparkle", "@carbonnade")]),
        dict(cut="comprends", set=LIL, cam=push("full", 0, 60, 1.15, amt=1.05, zk=.85),
             items=[A("t4", -330, 60, 1.15, z=5, track=[dict(t=0, expr="proud"), dict(t="@fiers", act="hips")]), A("mamie", 330, 60, 1.15, z=5, track=[dict(t=0, expr="proud"), dict(t="@fiers", act="crossArms")]),
                    A("toi", 0, 140, 1.15, z=20, track=[dict(t=0, expr="happy"), dict(t="@cuisine", act="thumbsUp", side="R")])],
             ui=[tag("FIERS DE LEUR CUISINE", t0="@fiers", y=230, size=80, tilt=-3)], sfx=[sfx("pop", "@fiers"), sfx("cheer", "@cuisine", -26)]),
    ])
    # 6 Mais très vite, tu découvres le véritable patron de la ville : la météo.
    S.append([
        dict(set=LIL, dof=5, cam=push("med", 0, 60, 1.15, amt=1.08),
             items=[A("toi", 0, 60, 1.15, track=[dict(t=0, expr="happy"), dict(t="@vite", expr="worried", look=-.3)])],
             ui=[tag("MAIS TRÈS VITE…", t0=.05, y=250, size=96, tilt=-3)], sfx=[sfx("riser", 0, -24)]),
        dict(cut="véritable", set=LILR, fx=[dict(kind="flash", t0="@météo", dur=.3)], cam=push("full", 0, 60, 1.15, amt=1.08, zk=.95), shake=[dict(t="@météo", amt=12, dur=.4)],
             items=[A("toi", 0, 60, 1.15, track=[dict(t=0, expr="worried"), dict(t="@météo", expr="shock", act="shock", sym="!")])],
             ui=[tag("LE VRAI PATRON", t0="@patron", y=230, size=96, tilt=-3), tag("LA MÉTÉO", t0="@météo", y=345, size=120, tilt=3)],
             sfx=[sfx("pop", "@patron"), sfx("rumble", "@météo"), sfx("boom", "@météo")]),
    ])
    # 7 Tu sors avec du soleil.
    S.append([
        dict(set=LIL, cam=push("full", 0, 60, 1.15, amt=1.05),
             items=[P("sun", 280, -880, 1.0, pop="@soleil"), A("toi", -420, 60, 1.15, track=[dict(t=0, expr="joy"), dict(t=0, to=-60, dur=.8, gait="walk"), dict(t="@soleil", act="armsUp")])],
             ui=[tag("DU SOLEIL !", t0="@soleil", y=230, size=110, tilt=-3)], sfx=[sfx("steps", 0, -26), sfx("sparkle", "@soleil")]),
    ])
    # 8 Dix minutes plus tard, il pleut.
    S.append([
        dict(set=LILR, fx=RAIN, cam=push("full", 0, 60, 1.15, amt=1.06),
             items=[A("toi", 0, 60, 1.15, track=[dict(t=0, expr="shock"), dict(t="@pleut", act="hands", rx=-60, ry=-600, lx=60, ly=-600, shiver=.8, sym="sweat")])],
             ui=[tag("10 MIN PLUS TARD", t0=.05, y=230, size=96, tilt=-3), tag("IL PLEUT", t0="@pleut", y=345, size=110, tilt=3)],
             sfx=[sfx("rain", 0, -18), sfx("pop", .05), sfx("boom", "@pleut")]),
    ])
    # 9 Tu prends ton parapluie.
    S.append([
        dict(set=LILR, fx=RAIN, dof=4, cam=push("full", 0, 60, 1.15, amt=1.06, zk=.9),
             items=[A("toi", 0, 60, 1.15, track=[dict(t=0, expr="annoyed"), dict(t="@parapluie", hold=dict(R=UMB), expr="proud", sym="stars")])],
             ui=[tag("LE PARAPLUIE", t0="@parapluie", y=230, size=100, tilt=-3)], sfx=[sfx("rain", 0, -20), sfx("pop", "@parapluie")]),
    ])
    # 10 Le vent décide de le retourner.
    S.append([
        dict(set=LILR, fx=RAIN + [dict(kind="lines", t0="@vent")], cam=push("full", 0, 60, 1.15, amt=1.06, zk=.72), shake=[dict(t="@retourner", amt=14, dur=.4)],
             items=[A("toi", 0, 60, 1.15, holdR=UMB, track=[dict(t=0, expr="proud"), dict(t="@vent", expr="shock", shiver=1.2), dict(t="@retourner", hold=dict(R=UMBI), sym="!")])],
             ui=[tag("LE VENT", t0="@vent", y=1440, size=110, tilt=-3)], sfx=[sfx("wind", "@vent", -18), sfx("crack", "@retourner")]),
    ])
    # 11 Félicitations, tu viens de perdre ton seul équipement de survie.
    S.append([
        dict(set=LILR, fx=RAIN, dof=5, cam=push("full", 0, 60, 1.15, amt=1.12, zk=.78),
             items=[A("toi", 0, 60, 1.15, holdR=UMBI, track=[dict(t=0, expr="sad"), dict(t="@perdre", expr="cry")])],
             ui=[tag("FÉLICITATIONS", t0=.05, y=1420, size=100, tilt=-3), tag("ÉQUIPEMENT DE SURVIE", t0="@équipement", y=1535, size=76, tilt=3), tag("PERDU", t0="@survie", y=1645, size=100, tilt=-3)],
             sfx=[sfx("cheer", .05, -28), sfx("rain", 0, -22), sfx("boom", "@survie")]),
    ])
    # 12 Le matin, tu prends le métro.
    S.append([
        dict(set=dict(name="metro", sign="MÉTRO"), cam=push("full", 0, 60, 1.15, amt=1.05),
             items=[A("toi", -400, 60, 1.15, track=[dict(t=0, expr="sleepy"), dict(t=0, to=0, dur=.9, gait="walk")])],
             ui=[tag("LE MATIN", t0=.05, y=230, size=100, tilt=-3), tag("LE MÉTRO", t0="@métro", y=345, size=100, tilt=3)],
             sfx=[sfx("steps", 0, -26), sfx("pop", .05), sfx("pop", "@métro")]),
    ])
    # 13 Tu crois pouvoir voyager tranquillement, mais aux heures de pointe, tu découvres que tout Lille a eu exactement la même idée que toi.
    S.append([
        dict(set=dict(name="metro", sign="MÉTRO"), dof=5, cam=push("med", 0, 60, 1.15, amt=1.08),
             items=[A("toi", 0, 60, 1.15, track=[dict(t=0, expr="happy"), dict(t="@tranquillement", sym="notes")])],
             ui=[tag("TRANQUILLEMENT", t0="@tranquillement", y=250, size=90, tilt=-3)], sfx=[sfx("pop", "@tranquillement")]),
        dict(cut="heures", set=dict(name="metro", sign="MÉTRO"), cam=[dict(t=0, x=0, y=-560, z=.86), dict(t="@end", x=0, y=-560, z=.92)],
             items=CROWD + [A("toi", 0, 330, 1.15, z=60, track=[dict(t=0, expr="happy"), dict(t="@pointe", expr="shock", sym="!")])],
             ui=[tag("HEURES DE POINTE", t0="@pointe", y=250, size=90, tilt=-3)], sfx=[sfx("boom", "@pointe")]),
        dict(cut="tout", set=dict(name="wagon"), cam=push("full", 0, 60, 1.15, amt=1.06, zk=.95), shake=[dict(t="@même", amt=8, dur=.4)],
             items=PACK + [A("toi", 0, 70, 1.15, z=10, track=[dict(t=0, expr="pain"), dict(t=0, act="hands", rx=-30, ry=-330, lx=30, ly=-330), dict(t="@même", shiver=.8, sym="sweat")])],
             ui=[tag("TOUT LILLE", t0=.05, y=230, size=110, tilt=-3), tag("LA MÊME IDÉE", t0="@même", y=345, size=96, tilt=3)],
             sfx=[sfx("pop", .05), sfx("boom", "@même")]),
    ])
    # 14 Tu veux prendre ta voiture ?
    S.append([
        dict(set=LIL, cam=[dict(t=0, x=-300, y=-520, z=1.0), dict(t="@end", x=0, y=-520, z=1.02)],
             items=drive("toi", -300, 300, "#ffd23f", [dict(t=0, expr="determined"), dict(t="@voiture", sym="stars")], keys=MOVE(-300, 0, 0, .8)),
             ui=[tag("LA VOITURE ?", t0="@voiture", y=230, size=110, tilt=-3)], sfx=[sfx("engine", 0, -24), sfx("pop", "@voiture")]),
    ])
    # 15 Mauvaise surprise.
    S.append([
        dict(set=LIL, cam=CARCAM(0, 1.2, 1.08), shake=[dict(t="@surprise", amt=10, dur=.3)],
             items=drive("toi", 0, 300, "#ffd23f", [dict(t=0, expr="shock"), dict(t="@surprise", sym="!")]),
             ui=[tag("MAUVAISE SURPRISE", t0=.05, y=230, size=90, tilt=-3)], sfx=[sfx("boom", "@surprise")]),
    ])
    # 16 Entre la circulation, les travaux et les difficultés pour trouver une place, tu finis par regretter d'avoir quitté ton canapé.
    TRAFFIC = drive("t4", -1350, color="#4fa3e0", track=[dict(t=0, expr="annoyed")]) + drive("collegue2", 1350, color="#58b368", track=[dict(t=0, expr="sleepy")])
    S.append([
        dict(set=ROAD, cam=[dict(t=0, x=0, y=-520, z=.8), dict(t="@end", x=0, y=-520, z=.74)],
             items=TRAFFIC + drive("toi", 0, 300, "#ffd23f", [dict(t=0, expr="annoyed"), dict(t="@circulation", act="facepalm", side="R")]),
             ui=[tag("LA CIRCULATION", t0="@circulation", y=230, size=90, tilt=-3)], sfx=[sfx("engine", 0, -26), sfx("pop", "@circulation")]),
        dict(cut="travaux", set=LIL, cam=push("full", 0, 60, 1.15, amt=1.05, zk=.85),
             items=[P("roadworks", 0, 120, 1.0, z=60, text="TRAVAUX", pop=0), A("t5", 0, 60, 1.15, z=5, track=[dict(t=0, expr="annoyed"), dict(t=.1, sym="anger")])],
             ui=[tag("LES TRAVAUX", t0=0, y=230, size=100, tilt=3)], sfx=[sfx("boom", 0)]),
        dict(cut="difficultés", set=LIL, cam=push("full", 0, 60, 1.15, amt=1.05, zk=.9),
             items=[P("parkSign", 330, 60, 1.0, z=5, pop=0, pk=dict(full=[[0, 0], ["@place", 0], ["@place+0.05", 1]])),
                    A("toi", -250, 60, 1.15, z=10, track=[dict(t=0, expr="worried", look=.4), dict(t="@place", expr="shock", sym="!")])],
             ui=[tag("UNE PLACE ?", t0="@trouver", y=230, size=100, tilt=-3)], sfx=[sfx("pop", "@trouver"), sfx("boom", "@place")]),
        dict(cut="regretter", set=LIL, cam=CARCAM(0, 1.15),
             items=drive("toi", 0, 300, "#ffd23f", [dict(t=0, expr="sad"), dict(t="@canapé", expr="cry")]),
             ui=[bubble("Mon canapé…", "@quitté", 560, 560, 60)], sfx=[sfx("pop", "@quitté")]),
    ])
    # 17 Le week-end, tu décides de faire un tour dans le Vieux-Lille.
    S.append([
        dict(set=LIL, dof=4, cam=push("full", 0, 60, 1.15, amt=1.06),
             items=[A("toi", 0, 60, 1.15, track=[dict(t=0, expr="joy"), dict(t=0, act="stretch"), dict(t="@tour", act="armsUp", hop=18)])],
             ui=[tag("LE WEEK-END", t0=.05, y=230, size=100, tilt=-3), tag("LE VIEUX-LILLE", t0="@tour", y=345, size=96, tilt=3)],
             sfx=[sfx("pop", .05), sfx("pop", "@tour")]),
    ])
    # 18 Tu profites des rues pavées, des boutiques et des terrasses.
    S.append([
        dict(set=LIL, cam=[dict(t=0, x=-200, y=-300, z=.9), dict(t="@end", x=200, y=-300, z=.95)],
             items=[A("toi", -500, 60, 1.15, track=[dict(t=0, expr="happy"), dict(t=0, to=400, dur=2.0, gait="walk")])],
             ui=[tag("LES RUES PAVÉES", t0="@rues", y=230, size=96, tilt=-3)], sfx=[sfx("steps", 0, -24), sfx("pop", "@rues")]),
        dict(cut="boutiques", set=LIL, dof=4, cam=push("full", 0, 60, 1.15, amt=1.06),
             items=[A("toi", 0, 60, 1.15, holdR=dict(name="shopBag", s=.55), holdL=dict(name="shopBag", s=.5, color="#58b368"), track=[dict(t=0, expr="joy"), dict(t=.1, hop=20, sym="stars")])],
             ui=[tag("LES BOUTIQUES", t0=0, y=230, size=96, tilt=3)], sfx=[sfx("cash", .1)]),
        dict(cut="terrasses", set=ESTAMINET, cam=push("full", 0, 120, 1.15, amt=1.06, zk=.95, sit=True),
             items=[A("t2", -330, 120, 1.15, sit=1, z=5, track=[dict(t=0, expr="joy"), dict(t=0, act="laugh")]), A("toi", 330, 120, 1.15, sit=1, z=5, track=[dict(t=0, expr="joy"), dict(t=0, talk=1.2)])] + TABLE(),
             ui=[tag("LES TERRASSES", t0=0, y=230, size=96, tilt=-3)], sfx=[sfx("pop", 0), sfx("ding", .2, -24)]),
    ])
    # 19 Mais dès que tu veux rentrer, tu réalises que ton budget est déjà parti dans les restaurants et les petites sorties.
    S.append([
        dict(set=LILN, dof=4, fx=[dict(kind="stars", t0=0)], cam=push("med", 0, 60, 1.15, amt=1.1),
             items=[A("toi", 0, 60, 1.15, holdR=dict(name="shopBag", s=.55), track=[dict(t=0, expr="happy"), dict(t="@réalises", expr="shock", sym="!")])],
             ui=[tag("EN RENTRANT…", t0="@rentrer", y=250, size=96, tilt=-3)], sfx=[sfx("pop", "@rentrer"), sfx("boom", "@réalises")]),
        dict(cut="budget", set=PLAIN("#f3e3c9", "#ead2ae"), dof=0, cam=static(0, -600, 1.0, 1.06),
             items=[P("bill", 0, -720, 1.35, pop=0, title="TON BUDGET", items=[["RESTOS", "€€€"], ["BIÈRES", "€€"], ["SORTIES", "€€€"]], total="0 €", totalLabel="RESTE",
                      pk=dict(n=[[0, 0], ["@restaurants", 1], ["@petites", 3]], showTotal=[[0, 0], ["@sorties", 0], ["@sorties+0.05", 1]]))],
             ui=[tag("DÉJÀ PARTI", t0="@parti", y=1460, size=100, tilt=-3)], sfx=[sfx("cash", "@restaurants"), sfx("cash", "@petites"), sfx("boom", "@sorties")]),
    ])
    # 20 Et quand tu annonces à tes proches que tu vas passer quelques jours dans le Nord, certains te demandent encore si tu comptes vraiment y trouver du soleil.
    S.append([
        dict(set=dict(name="living"), dof=5, cam=push("med", 0, 60, 1.15, amt=1.1),
             items=[A("toi", 0, 60, 1.15, holdL=PHONE, track=[dict(t=0, expr="joy"), dict(t=0, act="show", side="L")])],
             ui=[bubble("Je passe quelques\njours dans le Nord !", "@annonces", 560, 470, 52)], sfx=[sfx("pop", "@annonces")]),
        dict(cut="certains", set=dict(name="jardin"), cam=push("full", 0, 60, 1.15, amt=1.05, zk=.85),
             items=[A("papa", -300, 60, 1.15, track=[dict(t=0, expr="smug"), dict(t="@soleil", act="laugh")]), A("mamie", 300, 60, 1.15, track=[dict(t=0, expr="confused"), dict(t="@demandent", talk=1.6)])],
             ui=[bubble("Du soleil ?\nDans le Nord ?", "@demandent", 640, 520, 56), tag("DU SOLEIL ?", t0="@soleil", y=1440, size=100, tilt=-3)],
             sfx=[sfx("pop", "@demandent"), sfx("pop", "@soleil")]),
    ])
    # 21 Finalement, tu comprends que vivre à Lille, c'est apprendre à aimer la pluie, les foules et les frites… parfois en même temps.
    S.append([
        dict(set=LIL, dof=5, cam=push("med", 0, 60, 1.15, amt=1.08),
             items=[A("toi", 0, 60, 1.15, track=[dict(t=0, expr="sad"), dict(t="@apprendre", act="shrug", expr="smug")])],
             ui=[tag("APPRENDRE À AIMER…", t0="@apprendre", y=250, size=86, tilt=-3)], sfx=[sfx("pop", "@apprendre")]),
        dict(cut="pluie", set=LILR, fx=RAIN, cam=push("full", 0, 60, 1.15, amt=1.06, zk=.8),
             items=[A(n, x, 60, 1.15, z=5, holdR=UMB if i % 2 else None, track=[dict(t=0, expr="annoyed")]) for i, (n, x) in enumerate([("t1", -620), ("t4", -330), ("collegue2", 330), ("t5", 620)])] +
                   [A("toi", 0, 160, 1.15, z=40, holdR=UMBI, holdL=FRIES, track=[dict(t=0, expr="sad"), dict(t="@frites", expr="smug", sym="heart"), dict(t="@temps", act="shrug")])],
             ui=[tag("LA PLUIE", t0=.05, y=230, size=96, tilt=-3), tag("LES FOULES", t0="@foules", y=340, size=96, tilt=3), tag("LES FRITES", t0="@frites", y=450, size=96, tilt=-3),
                 tag("EN MÊME TEMPS", t0="@même", y=1460, size=96, tilt=3)],
             sfx=[sfx("rain", 0, -20), sfx("pop", .05), sfx("pop", "@foules"), sfx("pop", "@frites"), sfx("boom", "@même")]),
    ])
    # 22 Et toi, tu pourrais vivre à Lille ou la météo te ferait fuir ?
    S.append([
        dict(set=dict(name="plain", color="#2a4fa8", dots="#3a62c2"), dof=0, cam=push("med", 0, 60, 1.15, amt=1.06),
             items=[A("toi", 0, 60, 1.15, track=[dict(t=0, expr="happy"), dict(t=0, talk=.6), dict(t="@vivre", act="point", side="L", look=.3), dict(t="@météo", act="shrug")])],
             ui=[tag("ET TOI ?", t0=.05, y=230, size=96, tilt=-3), tag("VIVRE À LILLE ?", t0="@vivre", y=340, size=86, tilt=3), tag("OU LA MÉTÉO… ?", t0="@météo", y=450, size=80, tilt=-3)],
             sfx=[sfx("pop", .05), sfx("pop", "@vivre"), sfx("pop", "@météo")]),
    ])
    return S
