"""« Pourquoi c'est horrible de vivre en Essonne ? » — shot list, cued on the spoken words."""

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
METRO = dict(name="metro", sign="RER D")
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
    BAG = dict(name="shopBag", s=.55)
    ROWS = lambda st, st2="À L'HEURE": [["07:12", "PARIS GDL", st], ["07:27", "PARIS GDL", st2], ["07:42", "PARIS GDL", st2]]
    GARE = dict(name="metro", sign="RER D")
    B91 = dict(name="banlieue", sign="91", signSize=150)
    BANM = dict(name="banlieue", sign="91", signX=-4000)
    NIGHT = dict(name="banlieue", night=True, sign="91", signX=-4000)
    GREEN = dict(name="plain", color="#bfe6a8", dots="#aedc94")
    TREES = [P("tree", x, 60, k, z=z) for x, k, z in [(-620, 1.1, 2), (600, 1.2, 2), (-260, .8, 1), (300, .85, 1)]]
    BOARD = lambda rows, pop=0, **kw: P("trainBoard", 0, -720, 1.0, rows=rows, blink=True, pop=pop, **kw)
    GREY = PLAIN("#c9d1dc", "#b8c1ce")
    PARIS = dict(name="paris", towerX=290, towerK=.42)
    HW = dict(name="road", highway=True)
    MOVE = lambda a, b, t0, t1: [dict(t=t0, x=a), dict(t=t1, x=b, ease="inout")]
    A6 = lambda x=0, pop=0, z=5, k=1.0: P("roadSign", x, 60, k, z=z, pop=pop, badge="A6", lines=[["PARIS", "25"], ["ÉVRY", "8"]])
    CROWD = [A(n, x, y, 1.15, z=20 + i, track=[dict(t=0, expr=ex), dict(t=0, act=a)]) for i, (n, x, y, ex, a) in enumerate(
        [("t1", -560, 70, "sleepy", "crossArms"), ("t4", -190, 90, "sleepy", "idle"), ("collegue2", 190, 70, "annoyed", "idle"), ("t5", 560, 90, "sleepy", "crossArms"),
         ("t2", -380, 150, "neutral", "idle"), ("mamie", 380, 150, "sleepy", "idle")])]
    TRAFFIC = drive("t4", -1350, color="#4fa3e0", track=[dict(t=0, expr="annoyed")]) + drive("collegue2", 1350, color="#58b368", track=[dict(t=0, expr="sleepy")])

    # 0 Pourquoi c'est horrible de vivre en Essonne ?
    S.append([
        dict(set=B91, dof=4, cam=push("med", 0, 60, 1.15, amt=1.1), punch=[dict(t="@Essonne", amt=.1)],
             items=[A("toi", 0, 60, 1.15, track=[dict(t=0, expr="annoyed"), dict(t="@horrible", act="facepalm", side="R"), dict(t="@Essonne", sym="sweat")])],
             ui=[tag("L'ESSONNE", t0="@Essonne", y=250, size=120, tilt=-4)], sfx=[sfx("pop", "@Essonne")]),
    ])
    # 1 Au début, tu te dis que le 91, c'est le bon compromis.
    S.append([
        dict(set=dict(name="banlieue", sign="91", signSize=150, signX=-300), cam=[dict(t=0, x=0, y=-800, z=.78), dict(t="@end", x=0, y=-700, z=.86)],
             items=[A("toi", 100, 60, 1.15, track=[dict(t=0, expr="smug"), dict(t="@91", act="pointUp", side="R"), dict(t="@compromis", act="proud", expr="proud", sym="stars")])],
             ui=[tag("LE 91", t0="@91", y=230, size=120, tilt=-3), tag("LE BON COMPROMIS", t0="@compromis", y=350, size=84, tilt=3)],
             sfx=[sfx("pop", "@91"), sfx("sparkle", "@compromis")]),
    ])
    # 2 Tu veux un logement un peu plus spacieux, des espaces verts et surtout éviter les prix de Paris.
    S.append([
        dict(set=dict(name="living"), dof=4, cam=push("full", 0, 60, 1.15, amt=1.06),
             items=[A("toi", 0, 60, 1.15, track=[dict(t=0, expr="joy"), dict(t="@spacieux", act="armsUp", hop=16)])],
             ui=[tag("PLUS SPACIEUX", t0="@spacieux", y=230, size=100, tilt=-3)], sfx=[sfx("pop", "@spacieux")]),
        dict(cut="espaces", set=GREEN, cam=push("full", 0, 60, 1.15, amt=1.05, zk=.85),
             items=TREES + [A("toi", -300, 60, 1.15, z=20, track=[dict(t=0, expr="love"), dict(t=0, to=100, dur=1.0, gait="walk")])],
             ui=[tag("DES ESPACES VERTS", t0=0, y=230, size=90, tilt=3)], sfx=[sfx("birds", 0, -24), sfx("pop", 0)]),
        dict(cut="éviter", set=PLAIN("#fdeaea", "#f8d6d6"), dof=0, cam=static(0, -560, 1.0, 1.06),
             items=[phone_insert("APPART\nPARISIEN\n\n€€€€€", color="#fff0f0", tc="#e8433b")],
             ui=[tag("❌", t0="@prix", y=330, size=170, tilt=0), tag("ÉVITER LES PRIX DE PARIS", t0="@prix", y=1430, size=70, tilt=-3)],
             sfx=[sfx("pop", 0), sfx("boom", "@prix")]),
    ])
    # 3 Tu t'installes et tu penses avoir trouvé la tranquillité.
    S.append([
        dict(set=dict(name="living"), dof=4, cam=push("full", 0, 60, 1.15, amt=1.05),
             items=[A("toi", -500, 60, 1.15, holdR=dict(name="box", s=.5, text="CARTONS"), track=[dict(t=0, expr="joy"), dict(t=0, to=0, dur=.8, gait="walk")])],
             ui=[tag("TU T'INSTALLES", t0=.05, y=230, size=96, tilt=-3)], sfx=[sfx("steps", 0, -26), sfx("pop", .05)]),
        dict(cut="penses", set=dict(name="living"), dof=5, cam=push("full", 0, 90, 1.15, amt=1.08, sit=True),
             items=[A("toi", 0, 90, 1.15, sit=1, track=[dict(t=0, expr="love"), dict(t=0, act="crossArms"), dict(t="@tranquillité", sym="notes")])],
             ui=[tag("LA TRANQUILLITÉ", t0="@tranquillité", y=230, size=96, tilt=3)], sfx=[sfx("sparkle", "@tranquillité")]),
    ])
    # 4 Tu découvres les petits commerces, les parcs et les villes tranquilles.
    S.append([
        dict(set=dict(name="cafe", sign="BOULANGERIE"), dof=4, cam=push("med", 0, 60, 1.15, amt=1.1),
             items=[A("toi", 0, 60, 1.15, holdR=dict(name="baguette", s=.6), track=[dict(t=0, expr="joy"), dict(t="@commerces", sym="heart")])],
             ui=[tag("PETITS COMMERCES", t0="@commerces", y=250, size=90, tilt=-3)], sfx=[sfx("pop", "@commerces")]),
        dict(cut="parcs", set=GREEN, cam=push("full", 0, 60, 1.15, amt=1.05, zk=.85),
             items=TREES + [A("toi", 0, 60, 1.15, z=20, track=[dict(t=0, expr="joy"), dict(t=0, act="stretch")])],
             ui=[tag("LES PARCS", t0=0, y=230, size=100, tilt=3)], sfx=[sfx("birds", 0, -24), sfx("pop", 0)]),
        dict(cut="villes", set=dict(name="jardin"), cam=push("full", 0, 60, 1.15, amt=1.05, zk=.9),
             items=[A("toi", -250, 60, 1.15, track=[dict(t=0, expr="love"), dict(t=0, to=80, dur=1.0, gait="walk"), dict(t="@tranquilles", sym="notes")])],
             ui=[tag("VILLES TRANQUILLES", t0="@tranquilles", y=230, size=90, tilt=-3)], sfx=[sfx("steps", 0, -26), sfx("pop", "@tranquilles")]),
    ])
    # 5 Tu te dis que finalement, tu n'as pas besoin de vivre dans la capitale pour être heureux.
    S.append([
        dict(set=dict(name="jardin"), dof=5, cam=push("med", 0, 60, 1.15, amt=1.1),
             items=[A("toi", 0, 60, 1.15, track=[dict(t=0, expr="smug"), dict(t="@besoin", act="crossArms"), dict(t="@heureux", act="armsUp", expr="joy", sym="heart")])],
             ui=[tag("PAS BESOIN DE PARIS", t0="@capitale", y=250, size=84, tilt=-3), tag("HEUREUX", t0="@heureux", y=1440, size=110, tilt=3)],
             sfx=[sfx("pop", "@capitale"), sfx("sparkle", "@heureux")]),
    ])
    # 6 Puis arrive le lundi matin.
    S.append([
        dict(set=dict(name="plain", color="#e8433b", rays="#ffffff"), dof=0, cam=static(0, -600, 1.0, 1.08), shake=[dict(t="@lundi", amt=10, dur=.5)],
             items=[P("alarmClock", 0, -700, 1.4, pop=0, time="06:00")],
             ui=[tag("LUNDI MATIN", t0="@lundi", y=1430, size=110, tilt=-3)], sfx=[sfx("riser", 0, -24), sfx("alarm", "@lundi", -18)]),
    ])
    # 7 Tu dois rejoindre Paris.
    S.append([
        dict(set=PARIS, cam=[dict(t=0, x=0, y=-560, z=.95), dict(t="@end", x=0, y=-560, z=1.0)],
             items=[A("toi", -500, 60, 1.15, track=[dict(t=0, expr="sleepy"), dict(t=0, to=-200, dur=.8, gait="walk")])],
             ui=[tag("DIRECTION PARIS", t0="@rejoindre", y=230, size=90, tilt=-3)], sfx=[sfx("steps", 0, -26), sfx("pop", "@rejoindre")]),
    ])
    # 8 Tu regardes ton trajet : RER, correspondance, métro…
    S.append([
        dict(set=PLAIN("#fff3c4", "#ffe9a0"), dof=0, cam=static(0, -600, 1.0, 1.06),
             items=[P("mapPins", 0, -640, 1.0, pop=0, pins=[[-250, 380, "TOI", "#2fb59a"], [200, 180, "RER D", "#2f8f4a"], [-220, -80, "CORRESP.", "#e8433b"], [220, -360, "MÉTRO", "#4fa3e0"]],
                      pk=dict(n=[[0, 1], ["@RER", 2], ["@correspondance", 3], ["@métro", 4]]))],
             ui=[tag("TON TRAJET", t0="@trajet", y=300, size=100, tilt=-3), tag("RER", t0="@RER", y=1420, size=96, tilt=3), tag("CORRESPONDANCE", t0="@correspondance", y=1530, size=80, tilt=-3), tag("MÉTRO…", t0="@métro", y=1640, size=90, tilt=3)],
             sfx=[sfx("pop", "@trajet"), sfx("pop", "@RER"), sfx("pop", "@correspondance"), sfx("pop", "@métro")]),
    ])
    # 9 Tu prévois large parce que tu sais qu'un simple incident peut complètement bouleverser ton programme.
    S.append([
        dict(set=GARE, dof=5, cam=push("med", 0, 60, 1.15, amt=1.1),
             items=[A("toi", 0, 60, 1.15, holdL=PHONE, track=[dict(t=0, expr="worried"), dict(t=0, act="show", side="L"), dict(t="@large", sym="sweat")])],
             ui=[tag("TU PRÉVOIS LARGE", t0="@large", y=250, size=90, tilt=-3)], sfx=[sfx("pop", "@large")]),
        dict(cut="simple", set=dict(name="plain", color="#e8433b", rays="#ffffff"), dof=0, cam=static(0, -600, 1.0, 1.06), shake=[dict(t="@bouleverser", amt=10, dur=.4)],
             items=[BOARD(ROWS("INCIDENT", "INCIDENT"))],
             ui=[tag("UN SIMPLE INCIDENT", t0="@incident", y=1430, size=80, tilt=-3), tag("PROGRAMME BOULEVERSÉ", t0="@bouleverser", y=1540, size=74, tilt=3)],
             sfx=[sfx("boom", "@incident"), sfx("boom", "@bouleverser")]),
    ])
    # 10 Et quand ton train est annoncé avec du retard, tu ne t'énerves même plus.
    S.append([
        dict(set=GREY, dof=0, cam=static(0, -600, 1.0, 1.05), shake=[dict(t="@retard", amt=6, dur=.25)],
             items=[BOARD([["07:12", "PARIS GDL", "RETARD"], ["07:27", "PARIS GDL", "À L'HEURE"], ["07:42", "PARIS GDL", "À L'HEURE"]])],
             ui=[tag("RETARD", t0="@retard", y=1430, size=120, tilt=-4)], sfx=[sfx("ding", 0), sfx("boom", "@retard")]),
        dict(cut="même", set=GARE, dof=5, cam=push("med", 0, 60, 1.15, amt=1.1),
             items=[A("toi", 0, 60, 1.15, track=[dict(t=0, expr="sleepy"), dict(t=0, act="crossArms")])],
             ui=[tag("MÊME PLUS ÉNERVÉ", t0=.05, y=250, size=90, tilt=-3)], sfx=[sfx("pop", .05)]),
    ])
    # 11 Tu regardes simplement les autres voyageurs avec ce regard qui dit : « Encore une fois… »
    S.append([
        dict(set=GARE, cam=[dict(t=0, x=0, y=-560, z=.86), dict(t="@end", x=0, y=-560, z=.92)],
             items=CROWD + [A("toi", 0, 330, 1.15, z=60, track=[dict(t=0, expr="sleepy"), dict(t="@voyageurs", look=-.5), dict(t="@avec", look=.5)])],
             ui=[tag("LES AUTRES VOYAGEURS", t0="@voyageurs", y=250, size=80, tilt=-3)], sfx=[sfx("pop", "@voyageurs")]),
        dict(cut="ce", set=GARE, dof=4, cam=push("full", 0, 60, 1.15, amt=1.08, zk=1.15),
             items=[A("toi", -190, 60, 1.15, z=5, track=[dict(t=0, expr="sleepy", look=.5)]), A("t4", 190, 60, 1.15, z=5, track=[dict(t=0, expr="sleepy", look=-.5), dict(t="@Encore", act="shrug")])],
             ui=[bubble("Encore une fois…", "@Encore", 540, 470, 62)], sfx=[sfx("pop", "@Encore")]),
    ])
    # 12 Tu décides de prendre la voiture.
    S.append([
        dict(set=BANM, cam=[dict(t=0, x=-300, y=-520, z=1.0), dict(t="@end", x=0, y=-520, z=1.02)],
             items=drive("toi", -300, 300, "#ffd23f", [dict(t=0, expr="determined"), dict(t="@voiture", sym="stars")], keys=MOVE(-300, 0, 0, .9)),
             ui=[tag("LA VOITURE", t0="@voiture", y=230, size=110, tilt=-3)], sfx=[sfx("engine", 0, -24), sfx("pop", "@voiture")]),
    ])
    # 13 Direction l'autoroute A6.
    S.append([
        dict(set=HW, cam=[dict(t=0, x=0, y=-620, z=.8), dict(t="@end", x=0, y=-620, z=.84)],
             items=[A6(230, 0)] + drive("toi", -1800, 300, "#ffd23f", [dict(t=0, expr="determined"), dict(t="@A6", act="wave", side="L")], keys=MOVE(-1800, -300, 0, 1.0), z=40),
             ui=[tag("AUTOROUTE A6", t0="@A6", y=230, size=100, tilt=-3)], sfx=[sfx("engine", 0, -22), sfx("whoosh", 0, -22), sfx("pop", "@A6")]),
    ])
    # 14 Mais entre les ralentissements et les bouchons, tu avances tellement lentement que tu commences à connaître chaque panneau par cœur.
    S.append([
        dict(set=HW, cam=[dict(t=0, x=0, y=-520, z=.8), dict(t="@end", x=0, y=-520, z=.72)],
             items=TRAFFIC + drive("t1", -2700, color="#a77bd8") + drive("t5", 2700, color="#ff7a6b") +
                   drive("toi", 0, 300, "#ffd23f", [dict(t=0, expr="annoyed"), dict(t="@bouchons", act="facepalm", side="R")]),
             ui=[tag("RALENTISSEMENTS", t0="@ralentissements", y=230, size=86, tilt=-3), tag("BOUCHONS", t0="@bouchons", y=340, size=110, tilt=3)],
             sfx=[sfx("engine", 0, -26), sfx("pop", "@ralentissements"), sfx("boom", "@bouchons")]),
        dict(cut="avances", set=HW, cam=CARCAM(0, 1.15),
             items=drive("toi", 0, 300, "#ffd23f", [dict(t=0, expr="sleepy"), dict(t="@lentement", sym="zzz")]),
             ui=[tag("TELLEMENT LENTEMENT…", t0="@lentement", y=230, size=72, tilt=-3)], sfx=[sfx("pop", "@lentement")]),
        dict(cut="connaître", set=HW, cam=[dict(t=0, x=60, y=-620, z=.78), dict(t="@end", x=60, y=-620, z=.84)],
             items=[A6(320, 0, 5, 1.0)] + drive("toi", -260, 300, "#ffd23f", [dict(t=0, expr="smug"), dict(t=0, talk=1.6), dict(t="@cœur", sym="stars")], z=40),
             ui=[tag("PAR CŒUR", t0="@panneau", y=1460, size=110, tilt=-3)], sfx=[sfx("pop", "@panneau")]),
    ])
    # 15 Tu veux retrouver tes amis ?
    S.append([
        dict(set=BANM, dof=5, cam=push("med", 0, 60, 1.15, amt=1.1),
             items=[A("toi", 0, 60, 1.15, holdL=PHONE, track=[dict(t=0, expr="joy"), dict(t=0, act="show", side="L")])],
             ui=[tag("TES AMIS ?", t0="@amis", y=250, size=110, tilt=-3)], sfx=[sfx("pop", "@amis")]),
    ])
    # 16 Facile !
    S.append([
        dict(set=dict(name="plain", color="#ffd23f", rays="#fff3b0"), dof=0, cam=push("med", 0, 60, 1.15, amt=1.1),
             items=[A("toi", 0, 60, 1.15, track=[dict(t=0, expr="joy"), dict(t=0, act="thumbsUp", side="R", sym="stars")])],
             ui=[tag("FACILE !", t0=0, y=250, size=130, tilt=-4)], sfx=[sfx("sparkle", 0)]),
    ])
    # 17 Enfin, seulement si tu habites dans la même partie du département.
    S.append([
        dict(set=BANM, dof=5, cam=push("med", 0, 60, 1.15, amt=1.1),
             items=[A("toi", 0, 60, 1.15, track=[dict(t=0, expr="joy"), dict(t="@Enfin", expr="worried"), dict(t="@même", act="shrug", sym="sweat")])],
             ui=[tag("ENFIN…", t0="@Enfin", y=250, size=110, tilt=-3), tag("MÊME PARTIE DU 91", t0="@même", y=1440, size=86, tilt=3)],
             sfx=[sfx("pop", "@Enfin"), sfx("pop", "@même")]),
    ])
    # 18 Parce qu'entre Massy, Évry-Courcouronnes, Étampes et les communes du sud, organiser une soirée peut vite devenir une véritable opération logistique.
    S.append([
        dict(set=PLAIN("#d7ecfb", "#c3e2f8"), dof=0, cam=static(0, -600, 1.0, 1.06),
             items=[P("mapPins", 0, -640, 1.0, pop=0, pins=[[-200, -380, "MASSY", "#e8433b"], [220, -80, "ÉVRY", "#4fa3e0"], [-220, 40, "ÉTAMPES", "#a77bd8"], [200, 430, "SUD", "#2f8f4a"]],
                      pk=dict(n=[[0, 0], ["@Massy", 1], ["@Massy+0.6", 2], ["@Étampes", 3], ["@communes", 4]]))],
             ui=[tag("UNE SOIRÉE ?", t0="@organiser", y=300, size=96, tilt=-3)], sfx=[sfx("pop", "@Massy"), sfx("pop", "@Massy+0.6"), sfx("pop", "@Étampes"), sfx("pop", "@communes"), sfx("pop", "@organiser")]),
        dict(cut="véritable", set=PLAIN("#ffe2c4", "#ffd3a8"), dof=0, cam=push("med", 0, 60, 1.15, amt=1.1), shake=[dict(t="@logistique", amt=8, dur=.3)],
             items=[A("toi", 0, 60, 1.15, ap=dict(messyHair=True), track=[dict(t=0, expr="pain"), dict(t=0, act="explain"), dict(t="@logistique", sym="sweat")])],
             ui=[tag("OPÉRATION", t0="@opération", y=230, size=110, tilt=-3), tag("LOGISTIQUE", t0="@logistique", y=345, size=110, tilt=3)],
             sfx=[sfx("pop", "@opération"), sfx("boom", "@logistique")]),
    ])
    # 19 Et quand tu veux simplement sortir sans prendre les transports ni la voiture, tu réalises que tout dépend énormément de ta commune.
    S.append([
        dict(set=NIGHT, cam=push("full", 0, 60, 1.15, amt=1.05),
             items=[A("toi", -500, 60, 1.15, track=[dict(t=0, expr="joy"), dict(t=0, to=0, dur=.9, gait="walk")])],
             ui=[tag("SANS TRANSPORTS", t0="@transports", y=230, size=90, tilt=-3), tag("NI VOITURE", t0="@voiture", y=340, size=96, tilt=3)],
             sfx=[sfx("steps", 0, -26), sfx("pop", "@transports"), sfx("pop", "@voiture")]),
        dict(cut="réalises", set=NIGHT, dof=5, cam=push("med", 0, 60, 1.15, amt=1.1),
             items=[A("toi", 0, 60, 1.15, track=[dict(t=0, expr="shock"), dict(t=0, sym="!"), dict(t="@commune", expr="worried", act="shrug")])],
             ui=[tag("ÇA DÉPEND", t0="@dépend", y=250, size=110, tilt=-3), tag("DE TA COMMUNE", t0="@commune", y=360, size=90, tilt=3)],
             sfx=[sfx("boom", "@dépend"), sfx("pop", "@commune")]),
    ])
    # 20 Mais bon, tu as de la verdure, de l'espace et parfois beaucoup plus de calme qu'à Paris.
    S.append([
        dict(set=GREEN, dof=0, cam=push("full", 0, 60, 1.15, amt=1.06, zk=.85),
             items=TREES + [A("toi", 0, 60, 1.15, z=20, track=[dict(t=0, expr="happy"), dict(t="@verdure", act="armsUp"), dict(t="@calme", act="stretch", expr="love", sym="notes")])],
             ui=[tag("LA VERDURE", t0="@verdure", y=230, size=100, tilt=-3), tag("L'ESPACE", t0="@et", y=340, size=100, tilt=3), tag("LE CALME", t0="@calme", y=450, size=100, tilt=-3)],
             sfx=[sfx("birds", 0, -24), sfx("pop", "@verdure"), sfx("pop", "@et"), sfx("sparkle", "@calme")]),
    ])
    # 21 Alors, toi, tu pourrais vivre dans le 91 ou les trajets te feraient abandonner dès la première semaine ?
    S.append([
        dict(set=dict(name="plain", color="#2a4fa8", dots="#3a62c2"), dof=0, cam=push("med", 0, 60, 1.15, amt=1.06),
             items=[A("toi", 0, 60, 1.15, track=[dict(t=0, expr="happy"), dict(t=0, talk=.6), dict(t="@vivre", act="point", side="L", look=.3), dict(t="@trajets", act="shrug")])],
             ui=[tag("ET TOI ?", t0=.05, y=230, size=96, tilt=-3), tag("VIVRE DANS LE 91 ?", t0="@vivre", y=340, size=84, tilt=3), tag("OU LES TRAJETS… ?", t0="@trajets", y=450, size=80, tilt=-3)],
             sfx=[sfx("pop", .05), sfx("pop", "@vivre"), sfx("pop", "@trajets")]),
    ])
    return S
