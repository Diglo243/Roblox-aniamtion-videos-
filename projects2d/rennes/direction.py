"""« Pourquoi c'est horrible de vivre à Rennes ? » — shot list, cued on the spoken words."""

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
    RNS = dict(name="rennes")
    RNSR = dict(name="rennes", rain=True)
    RNSN = dict(name="rennes", night=True)
    RNSS = dict(name="rennes", sun=True, sunX=500)
    RAIN = [dict(kind="rain", t0=0, n=120, slant=25)]
    BAR = dict(name="cafe", sign="BAR")
    GARE = dict(name="metro", sign="LIGNE A")
    ROAD = dict(name="road", stop=-500)
    BAG = dict(name="shopBag", s=.55)
    GREY = PLAIN("#c9d1dc", "#b8c1ce")
    MOVE = lambda a, b, t0, t1: [dict(t=t0, x=a), dict(t=t1, x=b, ease="inout")]
    TABLE = lambda pv=0: [P("table", 0, 250, 1.0, w=1200, h=220, cloth="#2a4fa8", z=300),
                          P("drink", -300, 50, .8, z=301, color="#ffd23f", pop=pv), P("drink", 300, 50, .8, z=301, color="#e8433b", pop=pv)]
    WALKERS = [A(n, x, 60, 1.15, z=5 + i, track=[dict(t=0, expr=e), dict(t=0, to=x + d, dur=3.0, gait="walk")]) for i, (n, x, d, e) in enumerate(
        [("t1", -700, 250, "happy"), ("t2", 650, -250, "joy"), ("t3", -250, 200, "laugh"), ("collegue2", 300, -200, "happy")])]
    QUEUE = [A(n, x, 60, 1.15, z=5 + i, track=[dict(t=0, expr=e), dict(t=0, look=-.5)]) for i, (n, x, e) in enumerate(
        [("t1", -760, "determined"), ("t4", -460, "annoyed"), ("collegue2", -160, "worried"), ("t5", 140, "annoyed")])]
    TRAFFIC = drive("t4", -1550, color="#4fa3e0", track=[dict(t=0, expr="annoyed")]) + drive("collegue2", 1550, color="#58b368", track=[dict(t=0, expr="sleepy")])

    # 0 Pourquoi c'est horrible de vivre à Rennes ?
    S.append([
        dict(set=RNS, dof=4, cam=push("med", 0, 60, 1.15, amt=1.1), punch=[dict(t="@Rennes", amt=.1)],
             items=[A("toi", 0, 60, 1.15, track=[dict(t=0, expr="annoyed"), dict(t="@horrible", act="facepalm", side="R"), dict(t="@Rennes", sym="sweat")])],
             ui=[tag("RENNES", t0="@Rennes", y=250, size=130, tilt=-4)], sfx=[sfx("pop", "@Rennes")]),
    ])
    # 1 Au début, tu arrives à Rennes et tu te dis que tu as trouvé la ville idéale.
    S.append([
        dict(set=RNS, cam=push("full", 0, 60, 1.15, amt=1.05),
             items=[A("toi", -480, 60, 1.15, holdR=dict(name="suitcase", s=.6), track=[dict(t=0, expr="happy"), dict(t=0, to=0, dur=1.0, gait="walk"), dict(t="@idéale", expr="love", act="hug", sym="heart")])],
             ui=[tag("LA VILLE IDÉALE", t0="@idéale", y=230, size=96, tilt=-3)], sfx=[sfx("steps", 0, -26), sfx("sparkle", "@idéale")]),
    ])
    # 2 Une ambiance étudiante, des rues animées, des terrasses et une taille parfaite pour se déplacer.
    S.append([
        dict(set=RNS, cam=push("full", 0, 60, 1.15, amt=1.04, zk=.75), items=WALKERS,
             ui=[tag("AMBIANCE ÉTUDIANTE", t0="@étudiante", y=230, size=86, tilt=-3)], sfx=[sfx("pop", "@étudiante"), sfx("steps", 0, -28)]),
        dict(cut="rues", set=RNS, dof=0, cam=[dict(t=0, x=-700, y=-1000, z=.72), dict(t="@end", x=-400, y=-1000, z=.76)],
             ui=[tag("DES RUES ANIMÉES", t0=0, y=230, size=90, tilt=3)], sfx=[sfx("pop", 0)]),
        dict(cut="terrasses", set=BAR, cam=push("full", 0, 120, 1.15, amt=1.06, zk=.95, sit=True),
             items=[A("t2", -330, 120, 1.15, sit=1, z=5, track=[dict(t=0, expr="joy"), dict(t=0, act="laugh")]), A("t3", 330, 120, 1.15, sit=1, z=5, track=[dict(t=0, expr="happy"), dict(t=0, talk=1.2)])] + TABLE(),
             ui=[tag("DES TERRASSES", t0=0, y=230, size=96, tilt=-3)], sfx=[sfx("pop", 0), sfx("ding", .2, -24)]),
        dict(cut="taille", set=RNS, cam=[dict(t=0, x=-200, y=-430, z=1.0), dict(t="@end", x=200, y=-430, z=1.05)],
             items=[A("toi", -400, 60, 1.15, track=[dict(t=0, expr="joy"), dict(t=0, to=400, dur=1.6, gait="walk")])],
             ui=[tag("TAILLE PARFAITE", t0="@parfaite", y=230, size=96, tilt=3)], sfx=[sfx("steps", 0, -24), sfx("sparkle", "@parfaite")]),
    ])
    # 3 Tu t'installes, tu découvres le centre historique et tu commences à apprécier la vie rennaise.
    S.append([
        dict(set=dict(name="living"), dof=4, cam=push("full", 0, 60, 1.15, amt=1.05),
             items=[A("toi", -500, 60, 1.15, holdR=dict(name="box", s=.5, text="CARTONS"), track=[dict(t=0, expr="joy"), dict(t=0, to=0, dur=.8, gait="walk")])],
             ui=[tag("TU T'INSTALLES", t0=.05, y=230, size=96, tilt=-3)], sfx=[sfx("steps", 0, -26), sfx("pop", .05)]),
        dict(cut="découvres", set=RNS, cam=push("full", 0, 60, 1.15, amt=1.05, zk=.8),
             items=[A("toi", 0, 60, 1.15, track=[dict(t=0, expr="shock"), dict(t=0, lookY=-.6), dict(t="@historique", expr="love", sym="stars")])],
             ui=[tag("LE CENTRE HISTORIQUE", t0="@centre", y=230, size=80, tilt=3)], sfx=[sfx("pop", "@centre")]),
        dict(cut="commences", set=RNS, dof=5, cam=push("med", 0, 60, 1.15, amt=1.1),
             items=[A("toi", 0, 60, 1.15, track=[dict(t=0, expr="happy"), dict(t="@rennaise", act="armsUp", expr="joy", sym="heart")])],
             ui=[tag("LA VIE RENNAISE", t0="@rennaise", y=250, size=96, tilt=-3)], sfx=[sfx("sparkle", "@rennaise")]),
    ])
    # 4 Tu te dis même que tu pourrais rester ici toute ta vie.
    S.append([
        dict(set=RNS, dof=5, cam=push("med", 0, 60, 1.15, amt=1.1),
             items=[A("toi", 0, 60, 1.15, track=[dict(t=0, expr="love"), dict(t="@rester", act="hug"), dict(t="@vie", sym="heart")])],
             ui=[tag("TOUTE TA VIE", t0="@toute", y=250, size=110, tilt=-3)], sfx=[sfx("sparkle", "@toute")]),
    ])
    # 5 Puis tu découvres les loyers.
    S.append([
        dict(set=dict(name="plain", color="#e8433b", rays="#ffffff"), dof=0, cam=static(0, -560, 1.0, 1.06), shake=[dict(t="@loyers", amt=10, dur=.35)],
             items=[phone_insert("LOYER T2\nRENNES\n\n€€€€", color="#fff0f0", tc="#e8433b", ts=84)],
             ui=[tag("LES LOYERS", t0="@loyers", y=1430, size=110, tilt=-3)], sfx=[sfx("pop", 0), sfx("boom", "@loyers")]),
    ])
    # 6 Tu pensais faire des économies en quittant Paris, mais trouver un appartement bien placé devient presque une compétition.
    S.append([
        dict(set=RNS, dof=5, cam=push("med", 0, 60, 1.15, amt=1.1),
             items=[A("toi", 0, 60, 1.15, track=[dict(t=0, expr="smug"), dict(t="@économies", act="crossArms", sym="stars")])],
             ui=[tag("DES ÉCONOMIES ?", t0="@économies", y=250, size=96, tilt=-3)], sfx=[sfx("cash", "@économies")]),
        dict(cut="trouver", set=RNS, cam=push("full", 0, 60, 1.15, amt=1.04, zk=.68),
             items=QUEUE + [A("toi", 440, 60, 1.15, z=30, track=[dict(t=0, expr="happy"), dict(t="@compétition", expr="shock", sym="!")])],
             ui=[tag("UN APPART BIEN PLACÉ", t0="@appartement", y=230, size=80, tilt=-3), tag("UNE COMPÉTITION", t0="@compétition", y=340, size=96, tilt=3)],
             sfx=[sfx("pop", "@appartement"), sfx("boom", "@compétition")]),
    ])
    # 7 Le matin, tu prends le métro.
    S.append([
        dict(set=GARE, cam=push("full", 0, 60, 1.15, amt=1.05),
             items=[A("toi", -400, 60, 1.15, track=[dict(t=0, expr="sleepy"), dict(t=0, to=0, dur=.9, gait="walk")])],
             ui=[tag("LE MATIN", t0=.05, y=230, size=100, tilt=-3), tag("LE MÉTRO", t0="@métro", y=345, size=100, tilt=3)],
             sfx=[sfx("steps", 0, -26), sfx("pop", .05), sfx("pop", "@métro")]),
    ])
    # 8 Deux lignes seulement, ça paraît simple.
    S.append([
        dict(set=GARE, dof=5, cam=push("med", 0, 60, 1.15, amt=1.1),
             items=[A("toi", 0, 60, 1.15, track=[dict(t=0, expr="happy"), dict(t="@Deux", act="pointUp", side="R"), dict(t="@simple", act="thumbsUp", side="R", sym="stars")])],
             ui=[tag("DEUX LIGNES", t0="@Deux", y=250, size=110, tilt=-3), tag("SIMPLE !", t0="@simple", y=1440, size=110, tilt=3)],
             sfx=[sfx("pop", "@Deux"), sfx("sparkle", "@simple")]),
    ])
    # 9 Mais quand une perturbation arrive, tu découvres à quel point toute ta journée peut dépendre d'un seul trajet.
    S.append([
        dict(set=dict(name="plain", color="#e8433b", rays="#ffffff"), dof=0, cam=static(0, -600, 1.0, 1.06), shake=[dict(t="@perturbation", amt=10, dur=.35)],
             items=[P("trainBoard", 0, -720, 1.0, pop=0, blink=True, rows=[["LIGNE A", "J.F. KENNEDY", "PERTURBÉ"], ["LIGNE A", "LA POTERIE", "PERTURBÉ"], ["LIGNE B", "CESSON", "À L'HEURE"]])],
             ui=[tag("PERTURBATION", t0="@perturbation", y=1430, size=110, tilt=-3)], sfx=[sfx("ding", 0), sfx("boom", "@perturbation")]),
        dict(cut="découvres", set=GARE, dof=5, cam=push("med", 0, 60, 1.15, amt=1.12),
             items=[A("toi", 0, 60, 1.15, track=[dict(t=0, expr="worried"), dict(t="@journée", expr="cry")])],
             ui=[tag("TOUTE TA JOURNÉE", t0="@journée", y=250, size=96, tilt=-3), tag("UN SEUL TRAJET", t0="@seul", y=385, size=96, tilt=3)],
             sfx=[sfx("pop", "@journée"), sfx("boom", "@seul")]),
    ])
    # 10 Tu décides alors de prendre le bus.
    S.append([
        dict(set=ROAD, cam=push("full", -300, 60, 1.15, amt=1.04, zk=.82),
             items=[P("bus", 0, 440, .85, z=80, line="C1", color="#e8433b", keys=[dict(t=0, x=2600), dict(t="@décides+0.4", x=350, ease="out")]),
                    A("toi", -450, 60, 1.15, z=10, track=[dict(t=0, expr="determined"), dict(t="@bus", act="wave", side="R", expr="joy")])],
             ui=[tag("LE BUS", t0="@bus", y=230, size=110, tilt=-3)], sfx=[sfx("engine", 0, -24), sfx("pop", "@bus")]),
    ])
    # 11 Sauf que tu dois surveiller les horaires, les correspondances et les embouteillages.
    S.append([
        dict(set=ROAD, dof=5, cam=push("med", -300, 60, 1.15, amt=1.1),
             items=[A("toi", -300, 60, 1.15, holdL=PHONE, track=[dict(t=0, expr="worried"), dict(t=0, act="show", side="L"), dict(t="@correspondances", sym="sweat")])],
             ui=[tag("LES HORAIRES", t0="@horaires", y=250, size=96, tilt=-3), tag("LES CORRESPONDANCES", t0="@correspondances", y=360, size=80, tilt=3)],
             sfx=[sfx("pop", "@horaires"), sfx("pop", "@correspondances")]),
        dict(cut="embouteillages", set=ROAD, cam=[dict(t=0, x=0, y=-520, z=.78), dict(t="@end", x=0, y=-520, z=.72)],
             items=TRAFFIC + [P("bus", 0, 440, .85, z=30, line="C1", color="#e8433b")],
             ui=[tag("LES EMBOUTEILLAGES", t0=0, y=230, size=84, tilt=-3)], sfx=[sfx("engine", 0, -24), sfx("boom", 0)]),
    ])
    # 12 Finalement, tu pars de chez toi beaucoup plus tôt que prévu.
    S.append([
        dict(set=dict(name="plain", color="#2b2f5c", dots="#363b70"), dof=0, cam=static(0, -600, 1.0, 1.08), shake=[dict(t="@tôt", amt=8, dur=.4)],
             items=[P("alarmClock", 0, -700, 1.4, pop=0, time="05:30")],
             ui=[tag("BEAUCOUP PLUS TÔT", t0="@tôt", y=1430, size=90, tilt=-3)], sfx=[sfx("alarm", "@pars", -20), sfx("boom", "@tôt")]),
    ])
    # 13 Le vendredi soir, tu veux profiter de la vie étudiante.
    S.append([
        dict(set=RNSN, dof=4, fx=[dict(kind="stars", t0=0)], cam=push("full", 0, 60, 1.15, amt=1.06),
             items=[A("toi", 0, 60, 1.15, track=[dict(t=0, expr="joy"), dict(t="@profiter", act="armsUp", hop=18)])],
             ui=[tag("VENDREDI SOIR", t0=.05, y=230, size=100, tilt=-3), tag("LA VIE ÉTUDIANTE", t0="@étudiante", y=345, size=90, tilt=3)],
             sfx=[sfx("pop", .05), sfx("sparkle", "@étudiante")]),
    ])
    # 14 Tu rejoins tes amis dans le centre, tu passes par la rue Saint-Michel et tu trouves une ambiance incroyable.
    S.append([
        dict(set=RNSN, cam=push("full", 0, 60, 1.15, amt=1.05, zk=.85),
             items=[A("t2", -330, 60, 1.15, track=[dict(t=0, expr="joy"), dict(t="@amis", act="wave", side="L")]), A("t3", 330, 60, 1.15, track=[dict(t=0, expr="joy"), dict(t="@amis", act="wave", side="R")]),
                    A("toi", -900, 60, 1.15, z=10, track=[dict(t=0, expr="joy"), dict(t=0, to=0, dur=.9, gait="walk")])],
             ui=[tag("TES AMIS", t0="@amis", y=230, size=110, tilt=-3)], sfx=[sfx("steps", 0, -26), sfx("pop", "@amis")]),
        dict(cut="passes", set=RNSN, cam=push("full", 0, 60, 1.15, amt=1.04, zk=.75),
             items=[A(n, x, 60, 1.15, z=5 + i, track=[dict(t=0, expr="joy"), dict(t=0, act="laugh" if i % 2 else "armsUp")]) for i, (n, x) in enumerate([("t1", -620), ("t4", -330), ("collegue2", 330), ("t5", 620)])] +
                   [A("toi", 0, 160, 1.15, z=40, track=[dict(t=0, expr="joy"), dict(t="@rue", act="armsUp")])],
             ui=[tag("RUE SAINT-MICHEL", t0="@rue", y=230, size=96, tilt=3)], sfx=[sfx("cheer", "@rue", -24), sfx("pop", "@rue")]),
        dict(cut="trouves", set=BAR, fx=[dict(kind="confetti", t0="@incroyable")], cam=push("full", 0, 120, 1.15, amt=1.06, zk=.95, sit=True),
             items=[A("t2", -330, 120, 1.15, sit=1, z=5, track=[dict(t=0, expr="joy"), dict(t=0, act="laugh")]), A("toi", 330, 120, 1.15, sit=1, z=5, track=[dict(t=0, expr="joy"), dict(t="@incroyable", act="armsUp")])] + TABLE(),
             ui=[tag("AMBIANCE INCROYABLE", t0="@ambiance", y=230, size=86, tilt=-3)], sfx=[sfx("pop", "@ambiance"), sfx("cheer", "@incroyable", -24)]),
    ])
    # 15 Mais le samedi matin, quand tu dois faire tes courses, tu découvres que ton budget a mystérieusement disparu pendant la soirée.
    S.append([
        dict(set=dict(name="market"), dof=5, cam=push("med", 0, 60, 1.15, amt=1.1),
             items=[A("toi", 0, 60, 1.15, holdR=BAG, ap=dict(messyHair=True), track=[dict(t=0, expr="sleepy"), dict(t="@courses", sym="zzz")])],
             ui=[tag("SAMEDI MATIN", t0="@samedi", y=250, size=100, tilt=-3), tag("LES COURSES", t0="@courses", y=360, size=96, tilt=3)],
             sfx=[sfx("pop", "@samedi"), sfx("pop", "@courses")]),
        dict(cut="découvres", set=PLAIN("#f3e3c9", "#ead2ae"), dof=0, cam=static(0, -600, 1.0, 1.06),
             items=[P("bill", 0, -720, 1.35, pop=0, title="TA SOIRÉE", items=[["VERRES", "€€€"], ["KEBAB", "€€"], ["TAXI", "€€"]], total="0 €", totalLabel="RESTE",
                      pk=dict(showTotal=[[0, 0], ["@disparu", 0], ["@disparu+0.05", 1]]))],
             ui=[tag("BUDGET DISPARU", t0="@disparu", y=1460, size=96, tilt=-3)], sfx=[sfx("cash", "@budget"), sfx("boom", "@disparu")]),
    ])
    # 16 Et évidemment, tu voulais profiter du soleil pour sortir.
    S.append([
        dict(set=RNSS, cam=push("full", 0, 60, 1.15, amt=1.05),
             items=[A("toi_ete", -420, 60, 1.15, track=[dict(t=0, expr="joy"), dict(t=0, to=-60, dur=.8, gait="walk"), dict(t="@soleil", act="armsUp")])],
             ui=[tag("DU SOLEIL !", t0="@soleil", y=230, size=110, tilt=-3)], sfx=[sfx("steps", 0, -26), sfx("sparkle", "@soleil")]),
    ])
    # 17 Mais en Bretagne, tu apprends vite à ne jamais faire confiance au ciel.
    S.append([
        dict(set=RNSR, fx=RAIN + [dict(kind="flash", t0="@Bretagne", dur=.3)], cam=push("full", 0, 60, 1.15, amt=1.06), shake=[dict(t="@Bretagne", amt=10, dur=.3)],
             items=[A("toi_ete", 0, 60, 1.15, track=[dict(t=0, expr="joy"), dict(t="@Bretagne", expr="shock", act="hands", rx=-60, ry=-600, lx=60, ly=-600, shiver=.8, sym="sweat")])],
             ui=[tag("EN BRETAGNE", t0="@Bretagne", y=230, size=100, tilt=-3), tag("JAMAIS CONFIANCE AU CIEL", t0="@confiance", y=345, size=70, tilt=3)],
             sfx=[sfx("rain", 0, -18), sfx("rumble", "@Bretagne"), sfx("pop", "@confiance")]),
    ])
    # 18 Tu pars avec une veste, même quand il fait beau.
    S.append([
        dict(set=RNSS, dof=4, cam=push("full", 0, 60, 1.15, amt=1.06),
             items=[A("toi_veste", 0, 60, 1.15, track=[dict(t=0, expr="determined"), dict(t="@veste", act="proud"), dict(t="@beau", expr="smug", sym="sweat")])],
             ui=[tag("AVEC UNE VESTE", t0="@veste", y=230, size=96, tilt=-3), tag("MÊME QUAND IL FAIT BEAU", t0="@beau", y=345, size=72, tilt=3)],
             sfx=[sfx("pop", "@veste"), sfx("pop", "@beau")]),
    ])
    # 19 Finalement, Rennes est agréable… à condition d'avoir un logement, un budget et une météo qui coopèrent.
    S.append([
        dict(set=RNS, dof=5, cam=push("med", 0, 60, 1.15, amt=1.08),
             items=[A("toi", 0, 60, 1.15, track=[dict(t=0, expr="happy"), dict(t="@agréable", expr="smug", sym="stars")])],
             ui=[tag("AGRÉABLE…", t0="@agréable", y=250, size=110, tilt=-3)], sfx=[sfx("pop", "@agréable")]),
        dict(cut="condition", set=dict(name="plain", color="#2f7f5a", dots="#3a8f68"), dof=0, cam=push("med", 0, 60, 1.15, amt=1.08),
             items=[A("toi", 0, 60, 1.15, track=[dict(t=0, expr="smug"), dict(t="@logement", act="present", side="R"), dict(t="@budget", act="present", side="L"), dict(t="@météo", act="crossArms", sym="sweat")])],
             ui=[tag("UN LOGEMENT", t0="@logement", y=230, size=96, tilt=-3), tag("UN BUDGET", t0="@budget", y=340, size=96, tilt=3), tag("UNE MÉTÉO QUI COOPÈRE", t0="@météo", y=1460, size=76, tilt=-3)],
             sfx=[sfx("pop", "@logement"), sfx("cash", "@budget"), sfx("boom", "@météo")]),
    ])
    # 20 Et toi, tu pourrais vivre à Rennes ou tu préfères une ville avec plus de soleil ?
    S.append([
        dict(set=dict(name="plain", color="#2a4fa8", dots="#3a62c2"), dof=0, cam=push("med", 0, 60, 1.15, amt=1.06),
             items=[A("toi", 0, 60, 1.15, track=[dict(t=0, expr="happy"), dict(t=0, talk=.6), dict(t="@vivre", act="point", side="L", look=.3), dict(t="@préfères", act="shrug")])],
             ui=[tag("ET TOI ?", t0=.05, y=230, size=96, tilt=-3), tag("VIVRE À RENNES ?", t0="@vivre", y=340, size=86, tilt=3), tag("OU PLUS DE SOLEIL ?", t0="@préfères", y=450, size=80, tilt=-3)],
             sfx=[sfx("pop", .05), sfx("pop", "@vivre"), sfx("pop", "@préfères")]),
    ])
    return S
