"""« Pourquoi c'est horrible de vivre dans le 94 ? » — shot list, cued on the spoken words.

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
METRO = dict(name="metro", sign="RER B")
WAGON = dict(name="wagon")
PHONE = dict(name="phone", s=.4, dy=-10)


def phone_insert(text, color="#e8f4ff", tc="#2a4fa8", ts=84):
    return P("phone", 0, -640, 1.0, pop=0, screen=color, text=text, tc=tc, ts=ts, w=620, h=1100, ty=-120)


def ride(x=0, ground=60, track=(), color="#e8433b", who="toi"):
    """hero riding a bike (bike behind the rider so the legs reach the pedals)"""
    return [P("bike", x, ground, 1.0, z=29, color=color), A(who, x - 50, ground - 250, 1.15, sit=1, z=30, track=list(track))]


def direction():
    S = []
    BAG = dict(name="shopBag", s=.55)
    ROWS = lambda st: [["07:52", "PARIS", st], ["08:04", "CHÂTELET", "À L'HEURE"], ["08:16", "GARE DE LYON", "À L'HEURE"]]
    TRAIN = lambda t0, t1, x0=-2800, x1=2800, ease="linear": P("metroTrain", 0, -60, 1.0, z=20, full=True, keys=[dict(t=t0, x=x0), dict(t=t1, x=x1, ease=ease)])
    RER = dict(name="metro", sign="RER D")
    BAN94 = dict(name="banlieue", sign="CRÉTEIL", signSize=100, signX=-330)
    BANM = dict(name="banlieue", sign="CRÉTEIL", signX=-4000)
    RAIN = dict(kind="rain", t0=0, n=110, slant=20)
    OFFICE = dict(name="office")
    COLL = lambda tr: A("collegue", 0, 60, 1.15, track=tr)

    # 0 Pourquoi c'est horrible de vivre dans le 94.
    S.append([
        dict(set=dict(name="banlieue", sign="94", signSize=150), dof=4,
             cam=push("med", 0, 60, 1.15, amt=1.1),
             punch=[dict(t="@94", amt=.1)],
             items=[A("toi", 0, 60, 1.15, track=[dict(t=0, expr="annoyed"), dict(t="@horrible", act="facepalm", side="R"), dict(t="@94", sym="sweat")])],
             ui=[tag("LE 94", t0="@94", y=250, size=130, tilt=-4)], sfx=[sfx("pop", "@94")]),
    ])
    # 1 T'as 21 ans et tu viens d'emménager dans le Val-de-Marne.
    S.append([
        dict(set=dict(name="banlieue", sign="VAL-DE-MARNE", signX=-200, signSize=46),
             cam=[dict(t=0, x=150, y=-540, z=1.05), dict(t="@end", x=-100, y=-540, z=1.12)],
             items=[A("toi", 900, 60, 1.15, holdR=dict(name="box", s=.5, text="CARTONS"), track=[dict(t=0, expr="joy"), dict(t=0, to=150, dur=1.5, gait="walk"), dict(t="@viens", act="wave", side="L")])],
             ui=[tag("21 ANS", t0="@ans", y=230, size=100, tilt=-3), tag("EMMÉNAGEMENT", t0="@viens", y=340, size=76, tilt=3)],
             sfx=[sfx("steps", 0, -26), sfx("pop", "@ans"), sfx("pop", "@viens")]),
    ])
    # 2 Tu as trouvé un appartement à Créteil.
    S.append([
        dict(set=BAN94,
             cam=[dict(t=0, x=0, y=-900, z=.72), dict(t="@end", x=0, y=-760, z=.8)],
             items=[A("toi", 0, 60, 1.15, track=[dict(t=0, expr="joy"), dict(t="@appartement", act="pointUp", side="R"), dict(t="@Créteil", hop=24)])],
             ui=[tag("UN APPART", t0="@appartement", y=230, size=96, tilt=-3), tag("À CRÉTEIL", t0="@Créteil", y=340, size=86, tilt=3)],
             sfx=[sfx("pop", "@appartement"), sfx("ding", "@Créteil")]),
    ])
    # 3 Tes parents sont rassurés.
    S.append([
        dict(set=dict(name="living"), dof=5,
             cam=push("full", 0, 60, 1.15, amt=1.06, zk=.9),
             items=[A("papa", -260, 60, 1.15, track=[dict(t=0, expr="worried"), dict(t="@rassurés", expr="happy", act="clap")]),
                    A("maman", 260, 60, 1.15, track=[dict(t=0, expr="worried"), dict(t="@rassurés", expr="joy", act="hug")])],
             ui=[tag("PARENTS RASSURÉS", t0="@sont", y=230, size=80, tilt=-3)], sfx=[sfx("sparkle", "@rassurés")]),
    ])
    # 4 Tu es proche de Paris, tu as des commerces à côté et ton loyer est légèrement moins cher que dans la capitale.
    S.append([
        dict(set=dict(name="paris", towerX=290, towerK=.42),
             cam=[dict(t=0, x=0, y=-560, z=.95), dict(t="@end", x=0, y=-560, z=1.0)],
             items=[A("toi", -230, 60, 1.15, track=[dict(t=0, expr="joy"), dict(t="@Paris", act="present", side="R")])],
             ui=[tag("PROCHE DE PARIS", t0="@proche", y=230, size=86, tilt=-3)], sfx=[sfx("pop", "@proche")]),
        dict(cut="commerces", set=dict(name="cafe", sign="BOULANGERIE"), dof=5,
             cam=push("full", 0, 60, 1.15, amt=1.05, zk=.95),
             items=[A("serveur", 230, 60, 1.15, track=[dict(t=0, expr="joy"), dict(t=0, act="wave", side="L")]),
                    A("toi", -230, 60, 1.15, track=[dict(t=0, expr="joy"), dict(t=0, act="wave", side="R")])],
             ui=[tag("DES COMMERCES", t0=0, y=230, size=86, tilt=3)], sfx=[sfx("pop", 0)]),
        dict(cut="loyer", set=PLAIN("#dff5e3", "#c8ecd0"), dof=0,
             cam=static(0, -560, 1.0, 1.06),
             items=[phone_insert("LOYER\n\nPARIS : €€€\n94 : €€", color="#effbf1", tc="#2f8f4a", ts=80)],
             ui=[tag("UN PEU MOINS CHER", t0="@moins", y=1430, size=80, tilt=-3)], sfx=[sfx("pop", 0), sfx("cash", "@moins")]),
    ])
    # 5 Tu te dis que tu as trouvé le bon compromis.
    S.append([
        dict(set=BANM, dof=5,
             cam=push("med", 0, 60, 1.15, amt=1.1),
             items=[A("toi", 0, 60, 1.15, track=[dict(t=0, expr="smug"), dict(t="@bon", act="proud", expr="proud"), dict(t="@compromis", sym="stars")])],
             ui=[tag("LE BON COMPROMIS", t0="@bon", y=250, size=84, tilt=-3)], sfx=[sfx("sparkle", "@compromis")]),
    ])
    # 6 Premier matin, tu dois aller travailler à Paris.
    S.append([
        dict(set=BANM,
             cam=push("full", 0, 60, 1.15, amt=1.05, zk=1.0),
             items=[A("toi", -700, 60, 1.15, track=[dict(t=0, expr="determined"), dict(t=0, to=150, dur=1.7, gait="walk")])],
             ui=[tag("PREMIER MATIN", t0=.05, y=230, size=86, tilt=-3), tag("DIRECTION PARIS", t0="@Paris", y=340, size=76, tilt=3)],
             sfx=[sfx("pop", .05), sfx("pop", "@Paris")]),
    ])
    # 7 Tu regardes ton téléphone.
    S.append([
        dict(set=BANM, dof=5,
             cam=push("med", 0, 60, 1.15, amt=1.1),
             items=[A("toi", 0, 60, 1.15, holdL=PHONE, track=[dict(t=0, expr="neutral"), dict(t=0, act="show", side="L")])],
             sfx=[sfx("pop", .1)]),
    ])
    # 8 Le trajet annonce 30 minutes.
    S.append([
        dict(set=PLAIN("#dff5e3", "#c8ecd0"), dof=0,
             cam=static(0, -560, 1.0, 1.06),
             items=[phone_insert("TRAJET\nPARIS\n\n30 MIN", color="#effbf1", tc="#2f8f4a")],
             ui=[tag("30 MINUTES", t0="@minutes", y=1420, size=96, tilt=-3)], sfx=[sfx("pop", 0), sfx("ding", "@minutes")]),
    ])
    # 9 Tu prends ton café et tu pars tranquillement.
    S.append([
        dict(set=BAN94,
             cam=[dict(t=0, x=-200, y=-560, z=1.0), dict(t="@end", x=200, y=-560, z=1.05)],
             items=[A("toi", -300, 60, 1.15, holdR=dict(name="coffee", s=.5), track=[dict(t=0, expr="happy"), dict(t="@pars", to=450, dur=1.6, gait="walk"), dict(t="@tranquillement", sym="notes")])],
             ui=[tag("TRANQUILLE", t0="@tranquillement", y=230, size=96, tilt=-3)], sfx=[sfx("pop", "@café"), sfx("pop", "@tranquillement")]),
    ])
    # 10 Tu arrives à la station.
    S.append([
        dict(set=RER,
             cam=push("full", 0, 60, 1.15, amt=1.05, zk=1.0),
             items=[A("toi", -260, 60, 1.15, track=[dict(t=0, expr="happy"), dict(t=0, to=0, dur=.8, gait="walk")])],
             ui=[tag("LA STATION", t0="@station", y=230, size=90, tilt=-3)], sfx=[sfx("pop", "@station")]),
    ])
    # 11 Il y a déjà une foule devant les portiques.
    CROWD = [A(n, x, y, 1.15, z=20 + i, track=[dict(t=0, expr=ex), dict(t=0, act=a)]) for i, (n, x, y, ex, a) in enumerate(
        [("t1", -560, 70, "annoyed", "crossArms"), ("t4", -190, 90, "sleepy", "idle"), ("collegue2", 190, 70, "annoyed", "idle"), ("t5", 560, 90, "sleepy", "crossArms"),
         ("t2", -380, 150, "neutral", "idle"), ("mamie", 380, 150, "annoyed", "idle")])]
    S.append([
        dict(set=RER,
             cam=[dict(t=0, x=0, y=-560, z=.86), dict(t="@end", x=0, y=-560, z=.92)],
             items=[P("gates", 0, 160, 1.0, z=50)] + CROWD + [A("toi", 0, 330, 1.15, z=60, track=[dict(t=0, expr="happy"), dict(t="@foule", expr="shock", sym="!")])],
             ui=[tag("UNE FOULE", t0="@foule", y=250, size=100, tilt=-3), tag("DEVANT LES PORTIQUES", t0="@portiques", y=360, size=66, tilt=3)],
             sfx=[sfx("boom", "@foule"), sfx("pop", "@portiques")]),
    ])
    # 12 Tu passes enfin.
    S.append([
        dict(set=RER, dof=4,
             cam=push("full", 0, 60, 1.15, amt=1.05, zk=1.0),
             items=[P("gates", 0, 60, 1.0, z=10, n=3, open=1, pk=dict(swing=[[0, 0], [.3, 1]])),
                    A("toi", -500, 60, 1.15, z=5, track=[dict(t=0, expr="determined"), dict(t=.1, to=200, dur=.75, gait="walk"), dict(t="@enfin", expr="joy")])],
             ui=[tag("ENFIN !", t0="@enfin", y=230, size=110, tilt=-3)], sfx=[sfx("ding", .1), sfx("pop", "@enfin")]),
    ])
    # 13 Puis tu découvres que ton RER est retardé.
    S.append([
        dict(set=PLAIN("#c9d1dc", "#b8c1ce"), dof=0,
             cam=static(0, -600, 1.0, 1.05), shake=[dict(t="@retardé", amt=10, dur=.3)],
             items=[P("trainBoard", 0, -720, 1.0, rows=ROWS("À L'HEURE"), pop=0),
                    P("trainBoard", 0, -720, 1.0, rows=ROWS("RETARDÉ"), blink=True, pop="@retardé", z=5)],
             ui=[tag("RETARDÉ", t0="@retardé", y=1430, size=120, tilt=-4)], sfx=[sfx("ding", 0), sfx("boom", "@retardé")]),
    ])
    # 14 Tu regardes le panneau.
    S.append([
        dict(set=RER, dof=5,
             cam=push("med", 0, 60, 1.15, amt=1.1),
             items=[A("toi", 0, 60, 1.15, track=[dict(t=0, expr="annoyed"), dict(t=0, lookY=-.7, look=.4), dict(t=.3, act="crossArms")])],
             sfx=[sfx("pop", .1)]),
    ])
    # 15 Encore 10 minutes.
    S.append([
        dict(set=PLAIN("#c9d1dc", "#b8c1ce"), dof=0,
             cam=static(0, -600, 1.08, 1.05), shake=[dict(t=.05, amt=6, dur=.2)],
             items=[P("trainBoard", 0, -720, 1.0, rows=ROWS("+10 MIN"), blink=True, pop=0)],
             ui=[tag("ENCORE 10 MIN", t0=.05, y=1430, size=100, tilt=3)], sfx=[sfx("pop", .05)]),
    ])
    PLATFORM = [A(n, x, 60, 1.15, z=5 + i, track=[dict(t=0, expr=ex), dict(t=0, act=a)]) for i, (n, x, ex, a) in enumerate(
        [("t1", -560, "sleepy", "crossArms"), ("t4", -280, "sad", "idle"), ("collegue2", 280, "sleepy", "idle"), ("t5", 560, "sad", "crossArms")])]
    # 16 Tu regardes les autres voyageurs.
    S.append([
        dict(set=RER,
             cam=push("full", 0, 60, 1.15, amt=1.05, zk=.8),
             items=PLATFORM + [A("toi", 0, 120, 1.15, z=20, track=[dict(t=0, expr="confused"), dict(t=0, act="lookAround")])],
             ui=[tag("LES VOYAGEURS", t0="@voyageurs", y=230, size=86, tilt=-3)], sfx=[sfx("pop", "@voyageurs")]),
    ])
    # 17 Certains ont déjà le regard de personnes qui ont perdu tout espoir.
    GLOOM = dict(kind="vignette", t0=0)
    S.append([
        dict(set=RER, dof=6, fx=[GLOOM],
             cam=push("cu", 0, 60, 1.15, amt=1.12),
             items=[A("t4", 0, 60, 1.15, track=[dict(t=0, expr="sleepy"), dict(t=0, act="idle")])],
             ui=[tag("LE REGARD…", t0="@regard", y=250, size=96, tilt=-3)], sfx=[sfx("pop", "@regard")]),
        dict(cut="personnes", set=RER, dof=6, fx=[GLOOM],
             cam=push("cu", 0, 60, 1.15, amt=1.12),
             items=[A("collegue2", 0, 60, 1.15, track=[dict(t=0, expr="sad"), dict(t="@espoir", sym="sweat")])],
             ui=[tag("PLUS AUCUN ESPOIR", t0="@perdu", y=250, size=80, tilt=3)], sfx=[sfx("rumble", "@perdu", -22)]),
    ])
    # 18 Finalement, le train arrive.
    S.append([
        dict(set=RER,
             cam=push("full", 0, 60, 1.15, amt=1.04, zk=.85),
             items=[TRAIN(0, 1.1, -2800, 0, "out"), A("toi", 0, 150, 1.15, z=200, track=[dict(t=0, expr="sleepy"), dict(t="@arrive", expr="joy", act="armsUp")])],
             ui=[tag("LE TRAIN ARRIVE", t0="@arrive", y=230, size=84, tilt=-3)], sfx=[sfx("whoosh", 0, -20), sfx("pop", "@arrive")]),
    ])
    # 19 Tu montes.
    S.append([
        dict(set=dict(name="wagon"), dof=4,
             cam=push("full", 0, 60, 1.15, amt=1.06, zk=1.0),
             items=[A("toi", -600, 60, 1.15, track=[dict(t=0, expr="determined"), dict(t=0, to=0, dur=.4, gait="run")])],
             sfx=[sfx("whoosh", 0, -22)]),
    ])
    PACK = [A("t1", -330, 60, 1.15, track=[dict(t=0, expr="annoyed")]), A("t4", 330, 60, 1.15, track=[dict(t=0, expr="pain")]),
            A("collegue", -170, 90, 1.15, z=-5, track=[dict(t=0, expr="sleepy")]), A("t5", 170, 90, 1.15, z=-5, track=[dict(t=0, expr="pain")])]
    # 20 Il est tellement rempli que tu dois attendre que quelqu'un descende pour pouvoir respirer correctement.
    S.append([
        dict(set=dict(name="wagon"),
             cam=push("full", 0, 60, 1.15, amt=1.06, zk=.95), shake=[dict(t="@rempli", amt=6, dur=.4)],
             items=PACK + [A("toi", 0, 70, 1.15, z=10, track=[dict(t=0, expr="pain"), dict(t=0, act="hands", rx=-30, ry=-330, lx=30, ly=-330), dict(t="@rempli", shiver=.8, sym="sweat")])],
             ui=[tag("REMPLI", t0="@rempli", y=230, size=110, tilt=-3)], sfx=[sfx("pop", "@rempli")]),
        dict(cut="descende", set=dict(name="wagon"),
             cam=push("full", 0, 60, 1.15, amt=1.05, zk=.95),
             items=[A("t1", -330, 60, 1.15, track=[dict(t=0, expr="annoyed")]), A("collegue", -170, 90, 1.15, z=-5, track=[dict(t=0, expr="sleepy")]),
                    A("t5", 170, 90, 1.15, z=-5, track=[dict(t=0, expr="pain")]),
                    A("t4", 330, 60, 1.15, track=[dict(t=0, expr="neutral"), dict(t=.1, to=1100, dur=.8, gait="walk")]),
                    A("toi", 0, 70, 1.15, z=10, track=[dict(t=0, expr="pain"), dict(t="@respirer", expr="happy", act="stretch")])],
             ui=[tag("ENFIN RESPIRER", t0="@respirer", y=230, size=90, tilt=3)], sfx=[sfx("whoosh", .1, -22), sfx("sparkle", "@respirer")]),
    ])
    # 21 Et quand tu arrives à Paris, tu dois encore marcher jusqu'à ton travail.
    S.append([
        dict(set=dict(name="paris", towerX=290, towerK=.42),
             cam=[dict(t=0, x=0, y=-560, z=.95), dict(t="@end", x=0, y=-560, z=1.0)],
             items=[A("toi", -620, 60, 1.15, track=[dict(t=0, expr="sleepy"), dict(t=0, to=-230, dur=1.0, gait="walk")])],
             ui=[tag("PARIS", t0="@Paris", y=230, size=100, tilt=-3)], sfx=[sfx("pop", "@Paris")]),
        dict(cut="marcher", set=dict(name="road"),
             cam=[dict(t=0, x=-300, y=-560, z=1.0), dict(t="@end", x=300, y=-560, z=1.05)],
             items=[A("toi", -700, 60, 1.15, track=[dict(t=0, expr="pain"), dict(t=0, to=600, dur=2.4, gait="walk"), dict(t=.3, sym="sweat")])],
             ui=[tag("ENCORE MARCHER", t0=0, y=230, size=90, tilt=3)], sfx=[sfx("steps", 0, -26), sfx("pop", 0)]),
    ])
    NIGHT = dict(name="banlieue", night=True)
    # 22 Le soir, tu rentres chez toi.
    S.append([
        dict(set=NIGHT,
             cam=push("full", 0, 60, 1.15, amt=1.05, zk=1.0),
             items=[A("toi", -700, 60, 1.15, track=[dict(t=0, expr="sleepy"), dict(t=0, to=100, dur=1.2, gait="walk")])],
             ui=[tag("LE SOIR", t0="@soir", y=230, size=110, tilt=-3)], sfx=[sfx("pop", "@soir")]),
    ])
    # 23 Tu veux simplement acheter quelques courses.
    S.append([
        dict(set=dict(name="living"), dof=5,
             cam=push("med", 0, 60, 1.15, amt=1.1),
             items=[A("toi", 0, 60, 1.15, track=[dict(t=0, expr="neutral"), dict(t="@acheter", act="think", sym="idea")])],
             ui=[tag("QUELQUES COURSES", t0="@courses", y=250, size=84, tilt=-3)], sfx=[sfx("pop", "@courses")]),
    ])
    # 24 Tu prends ton sac et tu sors.
    S.append([
        dict(set=dict(name="living"), dof=4,
             cam=push("full", 0, 60, 1.15, amt=1.05, zk=1.0),
             items=[A("toi", 0, 60, 1.15, holdR=BAG, track=[dict(t=0, expr="happy"), dict(t="@sac", hop=20), dict(t="@sors", to=900, dur=.9, gait="walk")])],
             ui=[tag("TON SAC", t0="@sac", y=230, size=96, tilt=-3)], sfx=[sfx("pop", "@sac"), sfx("whoosh", "@sors", -22)]),
    ])
    # 25 Mais il commence à pleuvoir.
    S.append([
        dict(set=NIGHT, dof=5, fx=[dict(kind="rain", t0="@pleuvoir", n=110, slant=20)],
             cam=push("med", 0, 60, 1.15, amt=1.1),
             items=[A("toi", 0, 60, 1.15, holdR=BAG, track=[dict(t=0, expr="happy"), dict(t="@pleuvoir", expr="shock", lookY=-.8, sym="!")])],
             ui=[tag("LA PLUIE", t0="@pleuvoir", y=250, size=110, tilt=-3)], sfx=[sfx("rain", "@pleuvoir", -20), sfx("boom", "@pleuvoir")]),
    ])
    # 26 Tu accélères.
    S.append([
        dict(set=NIGHT, fx=[RAIN, dict(kind="lines", t0=0)],
             cam=[dict(t=0, x=-300, y=-560, z=1.0), dict(t="@end", x=300, y=-560, z=1.05)],
             items=[A("toi", -900, 60, 1.15, holdR=BAG, track=[dict(t=0, expr="determined"), dict(t=0, to=700, dur=.9, gait="run"), dict(t=0, sym="sweat")])],
             ui=[tag("ACCÉLÈRE !", t0=.05, y=230, size=100, tilt=-3)], sfx=[sfx("whoosh", 0, -20), sfx("pop", .05)]),
    ])
    # 27 Tu arrives au supermarché complètement trempé.
    S.append([
        dict(set=dict(name="market"), dof=5, fx=[dict(kind="tint", color="rgba(60,120,200,.12)", t0="@trempé")],
             cam=push("med", 0, 60, 1.15, amt=1.12),
             items=[A("toi", 0, 60, 1.15, holdR=BAG, ap=dict(messyHair=True), track=[dict(t=0, expr="pain"), dict(t=0, sym="sweat"), dict(t="@trempé", shiver=1.0, expr="cry")])],
             ui=[tag("SUPERMARCHÉ", t0="@supermarché", y=250, size=90, tilt=-3), tag("TREMPÉ", t0="@trempé", y=360, size=110, tilt=3)],
             sfx=[sfx("pop", "@supermarché"), sfx("boom", "@trempé")]),
    ])
    # 28 Ton collègue parisien te demande pourquoi tu ne déménages pas directement dans Paris.
    S.append([
        dict(set=OFFICE, dof=5,
             cam=push("med", 0, 60, 1.15, amt=1.08),
             items=[COLL([dict(t=0, expr="happy"), dict(t="@demande", act="explain"), dict(t="@demande", talk=2.4)])],
             ui=[tag("TON COLLÈGUE PARISIEN", t0="@collègue", y=1460, size=64, tilt=-3), bubble("Pourquoi tu viens\npas à Paris ?", "@pourquoi", 560, 470, 56)],
             sfx=[sfx("pop", "@collègue"), sfx("pop", "@pourquoi")]),
    ])
    # 29 Tu lui expliques que les loyers sont beaucoup trop chers.
    S.append([
        dict(set=OFFICE, dof=5,
             cam=push("med", 0, 60, 1.15, amt=1.08),
             items=[A("toi", 0, 60, 1.15, track=[dict(t=0, expr="annoyed"), dict(t="@expliques", act="explain"), dict(t="@expliques", talk=1.8)])],
             ui=[bubble("Les loyers sont\nbeaucoup trop chers !", "@loyers", 560, 470, 54)], sfx=[sfx("pop", "@loyers"), sfx("cash", "@chers", -24)]),
    ])
    # 30 Il te répond qu'il paie seulement 1 400 euros pour son studio.
    S.append([
        dict(set=OFFICE, dof=5,
             cam=push("med", 0, 60, 1.15, amt=1.08),
             items=[COLL([dict(t=0, expr="smug"), dict(t="@paie", act="proud"), dict(t="@paie", talk=1.4)])],
             ui=[bubble("Je paie SEULEMENT\n1 400 € !", "@paie", 560, 470, 56)], sfx=[sfx("pop", "@paie")]),
        dict(cut="studio", set=PLAIN("#f3e3c9", "#ead2ae"), dof=0,
             cam=static(0, -600, 1.0, 1.06),
             items=[P("tinyRoom", 0, -380, 1.0, pop=0)],
             ui=[tag("1 400 € LE STUDIO", t0=0, y=1440, size=84, tilt=-3)], sfx=[sfx("boom", 0)]),
    ])
    # 31 Tu lui demandes s'il loue aussi les toilettes à part.
    S.append([
        dict(set=OFFICE, dof=5,
             cam=push("med", 0, 60, 1.15, amt=1.1),
             items=[A("toi", 0, 60, 1.15, track=[dict(t=0, expr="smug"), dict(t=0, act="crossArms"), dict(t="@demandes", talk=1.6)])],
             ui=[bubble("Et les toilettes,\ntu les loues à part ?", "@demandes", 560, 470, 52)], sfx=[sfx("pop", "@demandes")]),
        dict(cut="toilettes", set=PLAIN("#d7ecfb", "#c3e2f8"), dof=0,
             cam=static(0, -600, 1.0, 1.06),
             items=[P("toilet", 0, -200, 2.0, pop=0)],
             ui=[tag("+ 300 € / MOIS", t0=.25, y=1440, size=90, tilt=-3)], sfx=[sfx("pop", 0), sfx("cash", "@part")]),
    ])
    # 32 Le week-end, tu veux profiter de ton temps libre.
    S.append([
        dict(set=BANM, dof=5,
             cam=push("full", 0, 60, 1.15, amt=1.06, zk=1.0),
             items=[A("toi_ete", 0, 60, 1.15, track=[dict(t=0, expr="joy"), dict(t=0, act="stretch"), dict(t="@libre", act="armsUp", sym="stars")])],
             ui=[tag("LE WEEK-END", t0=.05, y=230, size=100, tilt=-3), tag("TEMPS LIBRE", t0="@libre", y=340, size=86, tilt=3)],
             sfx=[sfx("pop", .05), sfx("sparkle", "@libre")]),
    ])
    # 33 Tu prends le métro pour aller voir tes amis.
    S.append([
        dict(set=dict(name="metro", sign="MÉTRO 8"),
             cam=push("full", 0, 60, 1.15, amt=1.04, zk=.85),
             items=[TRAIN(0, 1.1, -2800, 0, "out"), A("toi_ete", 0, 150, 1.15, z=200, track=[dict(t=0, expr="happy"), dict(t="@amis", act="wave", side="R")])],
             ui=[tag("VOIR TES AMIS", t0="@amis", y=230, size=86, tilt=-3)], sfx=[sfx("whoosh", 0, -20), sfx("pop", "@amis")]),
    ])
    # 34 Mais après toute une semaine de transports, tu rêves simplement de rester chez toi.
    S.append([
        dict(set=dict(name="wagon"), dof=5,
             cam=push("med", 0, 60, 1.15, amt=1.1),
             items=[A("toi_ete", 0, 60, 1.15, track=[dict(t=0, expr="sleepy"), dict(t="@semaine", sym="zzz")])],
             ui=[tag("UNE SEMAINE", t0="@semaine", y=250, size=96, tilt=-3), tag("DE TRANSPORTS", t0="@transports", y=360, size=84, tilt=3)],
             sfx=[sfx("pop", "@semaine"), sfx("pop", "@transports")]),
        dict(cut="rêves", set=dict(name="living"), dof=5,
             cam=push("full", 0, 90, 1.15, amt=1.06, zk=1.0, sit=True),
             items=[A("toi_ete", 0, 90, 1.15, sit=1, track=[dict(t=0, expr="love"), dict(t=0, act="crossArms"), dict(t="@rester", sym="heart")])],
             ui=[tag("RESTER CHEZ TOI", t0="@rester", y=230, size=86, tilt=-3)], sfx=[sfx("sparkle", "@rester")]),
    ])
    # 35 Et pourtant, tu commences à aimer ton quartier.
    S.append([
        dict(set=BANM, dof=5,
             cam=push("med", 0, 60, 1.15, amt=1.1),
             items=[A("toi", 0, 60, 1.15, track=[dict(t=0, expr="happy"), dict(t="@aimer", expr="love", act="hug", sym="heart")])],
             ui=[tag("TON QUARTIER", t0="@quartier", y=250, size=96, tilt=-3)], sfx=[sfx("sparkle", "@aimer"), sfx("pop", "@quartier")]),
    ])
    # 36 Tu connais les commerces, les voisins et les petites habitudes.
    S.append([
        dict(set=dict(name="cafe", sign="BOULANGERIE"), dof=5,
             cam=push("full", 0, 60, 1.15, amt=1.05, zk=.95),
             items=[A("serveur", 230, 60, 1.15, track=[dict(t=0, expr="joy"), dict(t=0, act="wave", side="L")]),
                    A("toi", -230, 60, 1.15, track=[dict(t=0, expr="joy"), dict(t=0, act="wave", side="R")])],
             ui=[tag("LES COMMERCES", t0="@commerces", y=230, size=86, tilt=-3)], sfx=[sfx("pop", "@commerces")]),
        dict(cut="voisins", set=BANM,
             cam=push("full", 0, 60, 1.15, amt=1.05, zk=.85),
             items=[A("t2", -560, 60, 1.15, track=[dict(t=0, expr="joy"), dict(t=0, act="wave", side="L")]), A("mamie", 560, 60, 1.15, track=[dict(t=0, expr="happy"), dict(t=0, act="wave", side="R")]),
                    A("toi", 0, 90, 1.15, z=10, track=[dict(t=0, expr="joy"), dict(t=0, act="armsUp")])],
             ui=[tag("LES VOISINS", t0=0, y=230, size=90, tilt=3)], sfx=[sfx("pop", 0)]),
        dict(cut="petites", set=BANM, dof=5,
             cam=push("med", 0, 60, 1.15, amt=1.1),
             items=[A("toi", 0, 60, 1.15, holdR=dict(name="coffee", s=.5), track=[dict(t=0, expr="love"), dict(t=0, act="holdUp", side="R")])],
             ui=[tag("TES HABITUDES", t0="@habitudes", y=250, size=86, tilt=-3)], sfx=[sfx("sparkle", "@habitudes")]),
    ])
    # 37 Mais chaque lundi matin, quand ton réveil sonne, tu te rappelles pourquoi tu voulais habiter plus près du travail.
    S.append([
        dict(set=dict(name="plain", color="#2b2f5c", dots="#3a3f72"), dof=0, shake=[dict(t="@sonne", amt=10, dur=.6)],
             cam=static(0, -600, 1.0, 1.08),
             items=[P("alarmClock", 0, -700, 1.4, pop="@réveil", time="06:00")],
             ui=[tag("LUNDI MATIN", t0="@lundi", y=1440, size=100, tilt=-3)], sfx=[sfx("pop", "@lundi"), sfx("alarm", "@sonne"), sfx("boom", "@sonne")]),
        dict(cut="rappelles", set=dict(name="studio"), dof=5,
             cam=push("med", 0, 60, 1.15, amt=1.12),
             items=[A("toi", 0, 60, 1.15, ap=dict(messyHair=True), track=[dict(t=0, expr="sleepy"), dict(t="@pourquoi", act="facepalm", side="R", expr="pain"), dict(t="@travail", sym="sweat")])],
             ui=[tag("PLUS PRÈS DU TRAVAIL", t0="@près", y=250, size=72, tilt=-3)], sfx=[sfx("pop", "@près")]),
    ])
    # 38 Et toi, tu pourrais vivre dans le 94 ?
    S.append([
        dict(set=dict(name="plain", color="#2a4fa8", dots="#3a62c2"), dof=0,
             cam=push("med", 0, 60, 1.15, amt=1.06),
             items=[A("toi", 0, 60, 1.15, track=[dict(t=0, expr="happy"), dict(t=0, talk=.6), dict(t="@vivre", act="point", side="L", look=.3)])],
             ui=[tag("ET TOI ?", t0=.05, y=230, size=96, tilt=-3), tag("VIVRE DANS LE 94 ?", t0="@vivre", y=340, size=72, tilt=3)],
             sfx=[sfx("pop", .05), sfx("pop", "@vivre")]),
    ])
    return S
