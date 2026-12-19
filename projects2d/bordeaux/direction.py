"""« Pourquoi c'est horrible de vivre à Bordeaux ? » — shot list, cued on the spoken words.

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
    BDX = dict(name="nantes", castle=False, crane=False, bourse=True)
    QUAI = dict(name="nantes", castle=False, crane=False, facX=-750)
    NIGHTQ = dict(name="nantes", castle=False, crane=False, bourse=True, sky="#2b2f5c")
    RAINQ = dict(name="nantes", castle=False, crane=False, facX=-750, rain=True)
    TRAM = lambda t0, t1, x0, x1, full=False, ease="out": P("tram", 0, 40, .8, z=20, full=full, line="TRAM A", stripe="#a3195b", keys=[dict(t=t0, x=x0), dict(t=t1, x=x1, ease=ease)])
    ROAD = dict(name="road", sun=True)
    CAFE = dict(name="cafe", sign="BAR À VIN")
    TABLE = lambda pv=0: [P("table", 0, 250, 1.0, w=1200, h=220, cloth="#7b1f3a", z=300),
                          P("drink", -300, 50, .8, z=301, color="#a3195b", pop=pv), P("drink", 0, 50, .8, z=301, color="#ffd23f", pop=pv), P("drink", 300, 50, .8, z=301, color="#a3195b", pop=pv)]
    BIKE = lambda x, tr, keys=None, color="#e8433b": [P("bike", x, 60, 1.0, z=29, color=color, **(dict(keys=keys) if keys else {})), A("toi", x - 50, -190, 1.15, sit=1, z=30, track=[dict(t=0, act="hands", rx=160, ry=-330, lx=220, ly=-330)] + tr)]
    WORK = lambda text, t0=0: P("roadworks", 0, 120, 1.0, z=60, text=text, pop=t0)
    MOVE = lambda a, b, t0, t1: [dict(t=t0, x=a), dict(t=t1, x=b, ease="inout")]

    # 0 Pourquoi c'est horrible de vivre à Bordeaux ?
    S.append([
        dict(set=BDX, dof=4, cam=push("med", 0, 60, 1.15, amt=1.1), punch=[dict(t="@Bordeaux", amt=.1)],
             items=[A("toi", 0, 60, 1.15, track=[dict(t=0, expr="annoyed"), dict(t="@horrible", act="facepalm", side="R"), dict(t="@Bordeaux", sym="sweat")])],
             ui=[tag("BORDEAUX", t0="@Bordeaux", y=250, size=120, tilt=-4)], sfx=[sfx("pop", "@Bordeaux")]),
    ])
    # 1 Au début, tu arrives à Bordeaux et tu tombes sous le charme.
    S.append([
        dict(set=BDX, cam=push("full", 0, 60, 1.15, amt=1.05, zk=1.0),
             items=[A("toi", -480, 60, 1.15, holdR=dict(name="suitcase", s=.6), track=[dict(t=0, expr="happy"), dict(t=0, to=0, dur=1.0, gait="walk"), dict(t="@charme", expr="love", act="hug", sym="heart")])],
             ui=[tag("COUP DE CŒUR", t0="@charme", y=230, size=96, tilt=-3)], sfx=[sfx("steps", 0, -26), sfx("sparkle", "@charme")]),
    ])
    # 2 Les quais, les belles façades, les terrasses…
    S.append([
        dict(set=BDX, dof=0, cam=[dict(t=0, x=-900, y=-850, z=.72), dict(t="@end", x=-600, y=-850, z=.76)],
             ui=[tag("LES QUAIS", t0=0, y=230, size=100, tilt=-3)], sfx=[sfx("pop", 0), sfx("waves", 0, -26)]),
        dict(cut="belles", set=BDX, dof=0, cam=[dict(t=0, x=600, y=-950, z=.7), dict(t="@end", x=800, y=-950, z=.74)],
             ui=[tag("LES BELLES FAÇADES", t0=0, y=230, size=84, tilt=3)], sfx=[sfx("pop", 0)]),
        dict(cut="terrasses", set=CAFE, cam=push("full", 0, 120, 1.15, amt=1.06, zk=.95, sit=True),
             items=[A("t2", -330, 120, 1.15, sit=1, z=5, track=[dict(t=0, expr="joy"), dict(t=0, act="laugh")]), A("t3", 330, 120, 1.15, sit=1, z=5, track=[dict(t=0, expr="happy"), dict(t=0, talk=1.5)])] + TABLE(),
             ui=[tag("LES TERRASSES", t0=0, y=230, size=96, tilt=-3)], sfx=[sfx("pop", 0)]),
    ])
    # 3 Tu te dis que tu vas enfin profiter d'une ville magnifique.
    S.append([
        dict(set=BDX, dof=5, cam=push("med", 0, 60, 1.15, amt=1.1),
             items=[A("toi", 0, 60, 1.15, track=[dict(t=0, expr="happy"), dict(t="@profiter", act="armsUp", expr="joy"), dict(t="@magnifique", sym="stars")])],
             ui=[tag("VILLE MAGNIFIQUE", t0="@magnifique", y=250, size=90, tilt=-3)], sfx=[sfx("sparkle", "@magnifique")]),
    ])
    # 4 Tu trouves un appartement, tu t'installes et tu commences à imaginer tes soirées tranquilles au bord de la Garonne.
    S.append([
        dict(set=dict(name="living"), dof=4, cam=push("full", 0, 60, 1.15, amt=1.05, zk=1.0),
             items=[A("toi", -500, 60, 1.15, holdR=dict(name="box", s=.5, text="CARTONS"), track=[dict(t=0, expr="joy"), dict(t=0, to=0, dur=.9, gait="walk")])],
             ui=[tag("TON APPART", t0="@appartement", y=230, size=100, tilt=-3)], sfx=[sfx("steps", 0, -26), sfx("pop", "@appartement")]),
        dict(cut="commences", set=NIGHTQ, dof=4, fx=[dict(kind="stars", t0=0)], cam=push("med", 0, 60, 1.15, amt=1.1),
             items=[A("toi", 0, 60, 1.15, holdR=dict(name="drink", s=.5, color="#a3195b"), track=[dict(t=0, expr="love"), dict(t="@tranquilles", sym="notes")])],
             ui=[tag("SOIRÉES TRANQUILLES", t0="@soirées", y=250, size=80, tilt=-3), tag("AU BORD DE LA GARONNE", t0="@Garonne", y=1460, size=70, tilt=3)],
             sfx=[sfx("pop", "@soirées"), sfx("waves", 0, -26), sfx("pop", "@Garonne")]),
    ])
    # 5 Puis tu découvres les prix de l'immobilier.
    S.append([
        dict(set=dict(name="plain", color="#e8433b", rays="#ffffff"), dof=0, cam=static(0, -560, 1.0, 1.06), shake=[dict(t="@prix", amt=10, dur=.35)],
             items=[phone_insert("PRIX AU M²\nBORDEAUX\n\n€€€€€", color="#fff0f0", tc="#e8433b", ts=84)],
             ui=[tag("L'IMMOBILIER", t0="@prix", y=1430, size=100, tilt=-3)], sfx=[sfx("pop", 0), sfx("boom", "@prix")]),
    ])
    # 6 Et là, ton rêve bordelais commence à coûter beaucoup plus cher que prévu.
    S.append([
        dict(set=PLAIN("#f3e3c9", "#ead2ae"), dof=0, cam=static(0, -600, 1.0, 1.06),
             items=[P("bill", 0, -720, 1.35, pop=0, title="RÊVE BORDELAIS", items=[["QUAIS", "€€"], ["TERRASSES", "€€€"], ["APPART", "€€€€"]], total="AÏE", totalLabel="TOTAL",
                      pk=dict(showTotal=[[0, 0], ["@cher", 0], ["@cher+0.05", 1]]))],
             ui=[tag("BEAUCOUP PLUS CHER", t0="@cher", y=1460, size=84, tilt=-3)], sfx=[sfx("pop", 0), sfx("cash", "@coûter"), sfx("boom", "@cher")]),
    ])
    # 7 Le matin, tu prends le tram pour aller travailler.
    S.append([
        dict(set=QUAI, cam=push("full", 0, 60, 1.15, amt=1.04, zk=.8),
             items=[TRAM(0, "@tram", -3000, -3000), TRAM("@tram", "@end", -3000, 0), A("toi", 0, 160, 1.15, z=200, track=[dict(t=0, expr="happy")])],
             ui=[tag("LE MATIN", t0=.05, y=230, size=96, tilt=-3), tag("LE TRAM", t0="@tram", y=340, size=96, tilt=3)],
             sfx=[sfx("pop", .05), sfx("whoosh", "@tram", -20), sfx("ding", "@tram", -24)]),
    ])
    # 8 Tu arrives à l'arrêt et tu vois déjà une foule entière qui attend.
    CROWD = [A(n, x, y, 1.15, z=20 + i, track=[dict(t=0, expr=ex), dict(t=0, act=a)]) for i, (n, x, y, ex, a) in enumerate(
        [("t1", -560, 70, "annoyed", "crossArms"), ("t4", -190, 90, "sleepy", "idle"), ("collegue2", 190, 70, "annoyed", "idle"), ("t5", 560, 90, "sleepy", "crossArms"),
         ("t2", -380, 150, "neutral", "idle"), ("mamie", 380, 150, "annoyed", "idle")])]
    S.append([
        dict(set=QUAI, cam=[dict(t=0, x=0, y=-560, z=.86), dict(t="@end", x=0, y=-560, z=.92)],
             items=CROWD + [A("toi", 0, 330, 1.15, z=60, track=[dict(t=0, expr="happy"), dict(t="@foule", expr="shock", sym="!")])],
             ui=[tag("UNE FOULE ENTIÈRE", t0="@foule", y=250, size=86, tilt=-3)], sfx=[sfx("boom", "@foule")]),
    ])
    # 9 Quand le tram arrive, tu comprends que ton espace personnel vient officiellement de disparaître.
    PACK = [A("t1", -330, 60, 1.15, track=[dict(t=0, expr="annoyed")]), A("t4", 330, 60, 1.15, track=[dict(t=0, expr="pain")]),
            A("collegue", -170, 90, 1.15, z=-5, track=[dict(t=0, expr="sleepy")]), A("t5", 170, 90, 1.15, z=-5, track=[dict(t=0, expr="pain")])]
    S.append([
        dict(set=QUAI, cam=push("full", 0, 60, 1.15, amt=1.04, zk=.8),
             items=[TRAM(0, "@arrive", -3000, 0, True), A("toi", 0, 160, 1.15, z=200, track=[dict(t=0, expr="determined")])],
             ui=[tag("LE TRAM ARRIVE", t0="@arrive", y=230, size=90, tilt=-3)], sfx=[sfx("whoosh", 0, -20)]),
        dict(cut="comprends", set=dict(name="wagon"), cam=push("full", 0, 60, 1.15, amt=1.06, zk=.95), shake=[dict(t="@disparaître", amt=8, dur=.4)],
             items=PACK + [A("toi", 0, 70, 1.15, z=10, track=[dict(t=0, expr="pain"), dict(t=0, act="hands", rx=-30, ry=-330, lx=30, ly=-330), dict(t="@disparaître", shiver=.8, sym="sweat")])],
             ui=[tag("ESPACE PERSONNEL", t0="@espace", y=230, size=86, tilt=-3), tag("DISPARU", t0="@disparaître", y=340, size=110, tilt=3)],
             sfx=[sfx("pop", "@espace"), sfx("boom", "@disparaître")]),
    ])
    # 10 Tu décides alors de prendre ton vélo.
    S.append([
        dict(set=BDX, cam=[dict(t=0, x=-200, y=-430, z=1.0), dict(t="@end", x=200, y=-430, z=1.05)],
             items=BIKE(0, [dict(t=0, expr="joy"), dict(t=0, to=150, dur=1.4, gait="slide")], keys=[dict(t=0, x=-200), dict(t="@end", x=200)]),
             ui=[tag("LE VÉLO", t0="@vélo", y=230, size=100, tilt=-3)], sfx=[sfx("pop", "@vélo")]),
    ])
    # 11 Bonne idée… jusqu'à ce que tu doives traverser la ville sous la pluie, entre les travaux et les automobilistes pressés.
    S.append([
        dict(set=BDX, dof=5, cam=push("med", -50, -190, 1.15, amt=1.08, sit=True),
             items=BIKE(0, [dict(t=0, expr="proud"), dict(t="@idée", sym="stars")]),
             ui=[tag("BONNE IDÉE…", t0="@Bonne", y=250, size=100, tilt=-3)], sfx=[sfx("sparkle", "@idée")]),
        dict(cut="traverser", set=RAINQ, fx=[dict(kind="rain", t0=0, n=110, slant=30)],
             cam=[dict(t=0, x=-50, y=-500, z=1.2), dict(t="@end", x=-50, y=-500, z=1.28)],
             items=BIKE(0, [dict(t=0, expr="pain"), dict(t="@pluie", shiver=1.0, sym="sweat")]),
             ui=[tag("SOUS LA PLUIE", t0="@pluie", y=230, size=96, tilt=-3)], sfx=[sfx("rain", 0, -20), sfx("pop", "@pluie")]),
        dict(cut="entre", set=RAINQ, fx=[dict(kind="rain", t0=0, n=110, slant=30)], cam=push("full", 0, 60, 1.15, amt=1.05, zk=.9),
             items=[WORK("TRAVAUX")] + BIKE(-180, [dict(t=0, expr="annoyed"), dict(t="@travaux", sym="anger")]),
             ui=[tag("LES TRAVAUX", t0="@travaux", y=230, size=96, tilt=3)], sfx=[sfx("boom", "@travaux")]),
        dict(cut="automobilistes", set=ROAD, cam=[dict(t=0, x=0, y=-520, z=.85), dict(t="@end", x=0, y=-520, z=.85)], shake=[dict(t=.2, amt=8, dur=.3)],
             items=drive("t4", 0, 300, "#4fa3e0", [dict(t=0, expr="furious"), dict(t=0, sym="anger")], keys=MOVE(-1800, 1800, 0, 1.2)) +
                   [P("bike", 450, 300, 1.0, z=29), A("toi", 400, 50, 1.15, sit=1, z=30, track=[dict(t=0, expr="shock"), dict(t=0, act="hands", rx=160, ry=-330, lx=220, ly=-330), dict(t=.3, sym="!")])],
             ui=[tag("AUTOMOBILISTES PRESSÉS", t0=0, y=230, size=70, tilt=-3)], sfx=[sfx("engine", 0, -22), sfx("whoosh", .2, -20)]),
    ])
    # 12 Le week-end, tu veux changer d'air.
    S.append([
        dict(set=BDX, dof=5, cam=push("full", 0, 60, 1.15, amt=1.06, zk=1.0),
             items=[A("toi_ete", 0, 60, 1.15, track=[dict(t=0, expr="joy"), dict(t=0, act="stretch"), dict(t="@changer", act="armsUp", hop=18)])],
             ui=[tag("LE WEEK-END", t0=.05, y=230, size=100, tilt=-3), tag("CHANGER D'AIR", t0="@changer", y=340, size=90, tilt=3)],
             sfx=[sfx("pop", .05), sfx("pop", "@changer")]),
    ])
    # 13 Tu te dis : direction le bassin d'Arcachon !
    S.append([
        dict(set=ROAD, cam=[dict(t=0, x=-300, y=-520, z=1.0), dict(t="@end", x=300, y=-520, z=1.0)],
             items=drive("toi_ete", -300, 300, "#ffd23f", [dict(t=0, expr="joy"), dict(t=0, to=300, dur=2.0, gait="slide"), dict(t="@bassin", act="wave", side="L")], keys=MOVE(-300, 300, 0, 2.0)),
             ui=[tag("DIRECTION", t0="@direction", y=230, size=96, tilt=-3), tag("ARCACHON !", t0="@bassin", y=340, size=110, tilt=3)],
             sfx=[sfx("engine", 0, -24), sfx("pop", "@direction"), sfx("waves", "@bassin", -24)]),
    ])
    # 14 Sauf que tout le monde a eu exactement la même idée.
    BATH = [A(n, x, 60, 1.15, z=8, track=[dict(t=0, expr=e, look=(.4 if x < 0 else -.4))]) for (n, x), e in zip(
        [("t1", -620), ("t4", -330), ("collegue2", 330), ("t5", 620), ("t3", -900), ("papa", 900)], ["happy", "laugh", "sleepy", "happy", "neutral", "joy"])]
    S.append([
        dict(set=dict(name="beach"), cam=push("full", 0, 60, 1.15, amt=1.04, zk=.78),
             items=[P("parasol", -560, -60, .9, z=5, color="#2f7fd8"), P("parasol", 560, -60, .9, z=5, color="#ffd23f")] + BATH +
                   [A("toi_ete", 0, 160, 1.15, z=50, track=[dict(t=0, expr="joy"), dict(t="@monde", expr="shock", act="shock", sym="!")])],
             ui=[tag("TOUT LE MONDE", t0="@monde", y=230, size=96, tilt=-3), tag("LA MÊME IDÉE", t0="@même", y=340, size=90, tilt=3)],
             sfx=[sfx("boom", "@monde"), sfx("pop", "@même")]),
    ])
    # 15 Tu passes une partie de ta journée dans les transports ou les embouteillages, alors que tu voulais simplement voir la mer.
    TRAFFIC = drive("t4", -1350, color="#4fa3e0", track=[dict(t=0, expr="annoyed")]) + drive("collegue2", 1350, color="#58b368", track=[dict(t=0, expr="sleepy")])
    S.append([
        dict(set=ROAD, cam=[dict(t=0, x=0, y=-520, z=.8), dict(t="@end", x=0, y=-520, z=.72)],
             items=TRAFFIC + drive("t1", -2700, color="#a77bd8") + drive("t5", 2700, color="#ff7a6b") +
                   drive("toi_ete", 0, 300, "#ffd23f", [dict(t=0, expr="annoyed"), dict(t="@embouteillages", act="facepalm", side="R")]),
             ui=[tag("EMBOUTEILLAGES", t0="@embouteillages", y=230, size=90, tilt=-3)], sfx=[sfx("engine", 0, -26), sfx("pop", "@embouteillages")]),
        dict(cut="alors", set=ROAD, cam=CARCAM(0, 1.15),
             items=drive("toi_ete", 0, 300, "#ffd23f", [dict(t=0, expr="sad"), dict(t="@mer", expr="cry")]),
             ui=[bubble("Je voulais juste\nvoir la mer…", "@voulais", 560, 560, 56)], sfx=[sfx("pop", "@voulais")]),
    ])
    # 16 Et quand tu proposes une sortie dans le centre-ville, tes amis répondent qu'ils sont déjà pris.
    S.append([
        dict(set=BDX, dof=5, cam=push("med", 0, 60, 1.15, amt=1.1),
             items=[A("toi", 0, 60, 1.15, holdL=PHONE, track=[dict(t=0, expr="joy"), dict(t=0, act="show", side="L")])],
             ui=[bubble("On sort en ville\nce soir ?", "@proposes", 560, 470, 56)], sfx=[sfx("pop", "@proposes")]),
        dict(cut="amis", set=PLAIN("#d7ecfb", "#c3e2f8"), dof=0, cam=static(0, -560, 1.0, 1.06),
             items=[phone_insert("TES AMIS :\n\nDÉSOLÉ…\nDÉJÀ PRIS", ts=80)],
             ui=[tag("DÉJÀ PRIS", t0="@pris", y=1420, size=100, tilt=-3)], sfx=[sfx("ding", 0), sfx("boom", "@pris")]),
    ])
    # 17 Mais étrangement, ils sont toujours disponibles quand il s'agit de boire un verre en terrasse.
    S.append([
        dict(set=CAFE, cam=push("full", 0, 60, 1.15, amt=1.06, zk=.8),
             items=[A("t2", -330, 120, 1.15, sit=1, z=5, track=[dict(t=0, expr="joy"), dict(t=0, act="laugh")]), A("t3", 330, 120, 1.15, sit=1, z=5, track=[dict(t=0, expr="laugh"), dict(t=0, talk=1.5)])] + TABLE("@verre") +
                   [A("toi", 800, 60, 1.15, z=400, track=[dict(t=0, expr="confused"), dict(t=.2, to=430, dur=.7, gait="walk"), dict(t="@terrasse", expr="angry", sym="anger", act="hips")])],
             ui=[tag("TOUJOURS DISPO", t0="@disponibles", y=230, size=96, tilt=-3), tag("POUR UNE TERRASSE", t0="@terrasse", y=340, size=80, tilt=3)],
             sfx=[sfx("pop", "@disponibles"), sfx("ding", "@verre", -24), sfx("boom", "@terrasse")]),
    ])
    # 18 Finalement, tu comprends que Bordeaux, c'est magnifique… surtout quand tu as de l'argent, du temps et une bonne dose de patience.
    S.append([
        dict(set=BDX, dof=5, cam=push("med", 0, 60, 1.15, amt=1.08),
             items=[A("toi", 0, 60, 1.15, track=[dict(t=0, expr="sad"), dict(t="@magnifique", act="shrug", expr="smug")])],
             ui=[tag("MAGNIFIQUE…", t0="@magnifique", y=250, size=110, tilt=-3)], sfx=[sfx("pop", "@magnifique")]),
        dict(cut="surtout", set=dict(name="plain", color="#7b1f3a", dots="#8f2a49"), dof=0, cam=push("med", 0, 60, 1.15, amt=1.08),
             items=[A("toi", 0, 60, 1.15, track=[dict(t=0, expr="smug"), dict(t="@argent", act="present", side="R"), dict(t="@patience", act="crossArms", sym="sweat")])],
             ui=[tag("DE L'ARGENT", t0="@argent", y=230, size=96, tilt=-3), tag("DU TEMPS", t0="@temps", y=340, size=96, tilt=3), tag("DE LA PATIENCE", t0="@patience", y=1460, size=90, tilt=-3)],
             sfx=[sfx("cash", "@argent"), sfx("pop", "@temps"), sfx("boom", "@patience")]),
    ])
    # 19 Alors, toi, tu pourrais vivre à Bordeaux ou tu préfères simplement y passer un week-end ?
    S.append([
        dict(set=dict(name="plain", color="#2a4fa8", dots="#3a62c2"), dof=0, cam=push("med", 0, 60, 1.15, amt=1.06),
             items=[A("toi", 0, 60, 1.15, track=[dict(t=0, expr="happy"), dict(t=0, talk=.6), dict(t="@vivre", act="point", side="L", look=.3), dict(t="@préfères", act="shrug")])],
             ui=[tag("ET TOI ?", t0=.05, y=230, size=96, tilt=-3), tag("VIVRE À BORDEAUX ?", t0="@vivre", y=340, size=80, tilt=3), tag("OU JUSTE UN WEEK-END ?", t0="@passer", y=450, size=70, tilt=-3)],
             sfx=[sfx("pop", .05), sfx("pop", "@vivre"), sfx("pop", "@passer")]),
    ])
    return S
