"""« Pourquoi c'est horrible de vivre dans le 93 ? » — shot list, cued on the spoken words.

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
    ROWS = lambda st: [["07:42", "PARIS NORD", st], ["07:57", "PARIS NORD", "À L'HEURE"], ["08:12", "CHÂTELET", "À L'HEURE"]]
    TRAIN = lambda t0, t1, x0=-2800, x1=2800, ease="linear": P("metroTrain", 0, -60, 1.0, z=20, full=True, keys=[dict(t=t0, x=x0), dict(t=t1, x=x1, ease=ease)])

    # 0 Pourquoi c'est horrible de vivre dans le 93.
    S.append([
        dict(set=dict(name="banlieue", sign="93", signSize=150), dof=4,
             cam=push("med", 0, 60, 1.15, amt=1.1),
             punch=[dict(t="@93", amt=.1)],
             items=[A("toi", 0, 60, 1.15, track=[dict(t=0, expr="annoyed"), dict(t="@horrible", act="facepalm", side="R"), dict(t="@93", sym="sweat")])],
             ui=[tag("LE 93", t0="@93", y=250, size=130, tilt=-4)], sfx=[sfx("pop", "@93")]),
    ])

    # 1 T'as 19 ans et tu viens d'emménager en Seine-Saint-Denis.
    S.append([
        dict(set=dict(name="banlieue", sign="SEINE-ST-DENIS", signX=-380, signSize=54),
             cam=[dict(t=0, x=150, y=-540, z=1.05), dict(t="@end", x=-100, y=-540, z=1.12)],
             items=[A("toi", 900, 60, 1.15, holdR=dict(name="box", s=.5, text="CARTONS"), track=[dict(t=0, expr="joy"), dict(t=0, to=150, dur=1.5, gait="walk"), dict(t="@Seine", act="wave", side="L")])],
             ui=[tag("19 ANS", t0="@ans", y=230, size=100, tilt=-3), tag("EMMÉNAGEMENT", t0="@emménager", y=340, size=76, tilt=3)],
             sfx=[sfx("steps", 0, -26), sfx("pop", "@ans"), sfx("pop", "@emménager")]),
    ])

    # 2 Tes parents t'ont trouvé un appartement à 650 euros par mois.
    S.append([
        dict(set=dict(name="living"), dof=5,
             cam=push("full", 0, 60, 1.15, amt=1.06, zk=.9),
             items=[A("papa", -260, 60, 1.15, track=[dict(t=0, expr="proud"), dict(t="@trouvé", act="present", side="R")]),
                    A("maman", 260, 60, 1.15, track=[dict(t=0, expr="happy"), dict(t="@trouvé", act="clap")])],
             ui=[tag("TES PARENTS", t0="@parents", y=230, size=86, tilt=-3)], sfx=[sfx("pop", "@parents")]),
        dict(cut="appartement", set=PLAIN("#d7ecfb", "#c3e2f8"), dof=0,
             cam=static(0, -560, 1.0, 1.06),
             items=[phone_insert("APPART\n93\n\n650 € / MOIS")],
             ui=[tag("650 € !", t0="@euros", y=1420, size=110, tilt=-4)], sfx=[sfx("pop", 0), sfx("boom", "@euros")]),
    ])

    # 3 Tu regardes les photos.
    S.append([
        dict(set=dict(name="living"), dof=5,
             cam=push("med", 0, 60, 1.15, amt=1.1),
             items=[A("toi", 0, 60, 1.15, holdR=PHONE, track=[dict(t=0, expr="happy"), dict(t=0, act="show", side="R"), dict(t="@photos", expr="love")])],
             ui=[tag("LES PHOTOS", t0="@photos", y=250, size=90, tilt=-3)], sfx=[sfx("shutter", "@photos")]),
    ])

    # 4 Un salon, une chambre, une cuisine.
    S.append([
        dict(set=dict(name="living"), dof=0, cam=static(0, -700, .8, 1.06),
             ui=[tag("UN SALON", t0=0, y=230, size=96, tilt=-3)], sfx=[sfx("pop", 0)]),
        dict(cut="chambre", set=STUDIO, dof=0, cam=static(-500, -620, .9, 1.06),
             ui=[tag("UNE CHAMBRE", t0=0, y=230, size=96, tilt=3)], sfx=[sfx("pop", 0)]),
        dict(cut="cuisine", set=dict(name="kitchen"), dof=0, cam=static(0, -700, .8, 1.06),
             ui=[tag("UNE CUISINE", t0=0, y=230, size=96, tilt=-3)], sfx=[sfx("pop", 0)]),
    ])

    # 5 Tu te dis que franchement, t'as fait une bonne affaire.
    S.append([
        dict(set=dict(name="living"), dof=5,
             cam=push("med", 0, 60, 1.15, amt=1.1),
             items=[A("toi", 0, 60, 1.15, track=[dict(t=0, expr="smug"), dict(t="@bonne", act="proud", expr="proud"), dict(t="@affaire", sym="stars")])],
             ui=[tag("BONNE AFFAIRE", t0="@bonne", y=250, size=96, tilt=-3)], sfx=[sfx("cash", "@affaire")]),
    ])

    # 6 Premier matin, tu dois aller travailler à Paris.
    S.append([
        dict(set=BAN,
             cam=push("full", 0, 60, 1.15, amt=1.05, zk=1.0),
             items=[A("toi", -700, 60, 1.15, track=[dict(t=0, expr="determined"), dict(t=0, to=150, dur=1.7, gait="walk")])],
             ui=[tag("PREMIER MATIN", t0=.05, y=230, size=86, tilt=-3), tag("DIRECTION PARIS", t0="@Paris", y=340, size=76, tilt=3)],
             sfx=[sfx("pop", .05), sfx("pop", "@Paris")]),
    ])

    # 7 Tu regardes ton téléphone.
    S.append([
        dict(set=BAN, dof=5,
             cam=push("med", 0, 60, 1.15, amt=1.1),
             items=[A("toi", 0, 60, 1.15, holdR=PHONE, track=[dict(t=0, expr="neutral"), dict(t=0, act="show", side="R")])],
             sfx=[sfx("pop", .1)]),
    ])

    # 8 Le trajet annonce 35 minutes.
    S.append([
        dict(set=PLAIN("#dff5e3", "#c8ecd0"), dof=0,
             cam=static(0, -560, 1.0, 1.06),
             items=[phone_insert("TRAJET\nPARIS\n\n35 MIN", color="#effbf1", tc="#2f8f4a")],
             ui=[tag("35 MINUTES", t0="@minutes", y=1420, size=96, tilt=-3)], sfx=[sfx("pop", 0), sfx("ding", "@minutes")]),
    ])

    # 9 Tu souris.
    S.append([
        dict(set=BAN, dof=7,
             cam=push("cu", 0, 60, 1.15, amt=1.12),
             items=[A("toi", 0, 60, 1.15, track=[dict(t=0, expr="joy"), dict(t=0, sym="stars")])],
             sfx=[sfx("sparkle", 0)]),
    ])

    # 10 Tu ne sais pas encore ce qui t'attend.
    S.append([
        dict(set=dict(name="plain", color="#2b2f5c", dots="#3a3f72"), dof=0, fx=[dict(kind="vignette", t0=0)],
             cam=push("med", 0, 60, 1.15, amt=1.12),
             items=[A("toi", 0, 60, 1.15, track=[dict(t=0, expr="happy"), dict(t=0, act="hips")])],
             ui=[tag("CE QUI T'ATTEND…", t0="@attend", y=250, size=80, tilt=-3)], sfx=[sfx("rumble", 0, -22)]),
    ])

    # 11 Tu arrives à la station.
    S.append([
        dict(set=METRO,
             cam=push("full", 0, 60, 1.15, amt=1.05, zk=1.0),
             items=[A("toi", -260, 60, 1.15, track=[dict(t=0, expr="happy"), dict(t=0, to=0, dur=.8, gait="walk")])],
             ui=[tag("LA STATION", t0="@station", y=230, size=90, tilt=-3)], sfx=[sfx("pop", "@station")]),
    ])

    # 12 Ton train est annoncé avec 8 minutes de retard.
    S.append([
        dict(set=PLAIN("#c9d1dc", "#b8c1ce"), dof=0,
             cam=static(0, -600, 1.0, 1.05),
             items=[P("trainBoard", 0, -720, 1.0, rows=ROWS("+8 MIN"), blink=True, pop=0)],
             ui=[tag("8 MIN DE RETARD", t0="@retard", y=1430, size=84, tilt=-3)], sfx=[sfx("ding", 0), sfx("pop", "@retard")]),
    ])
    # 13 Puis 12.
    S.append([
        dict(set=PLAIN("#c9d1dc", "#b8c1ce"), dof=0,
             cam=static(0, -600, 1.08, 1.05), shake=[dict(t=.05, amt=6, dur=.2)],
             items=[P("trainBoard", 0, -720, 1.0, rows=ROWS("+12 MIN"), blink=True)],
             ui=[tag("12 MIN !", t0=.05, y=1430, size=100, tilt=3)], sfx=[sfx("pop", .05)]),
    ])
    # 14 Puis finalement, il est supprimé.
    S.append([
        dict(set=dict(name="plain", color="#e8433b", rays="#ffffff"), dof=0,
             cam=static(0, -600, 1.0, 1.06), shake=[dict(t="@supprimé", amt=12, dur=.35)],
             items=[P("trainBoard", 0, -720, 1.0, rows=ROWS("+12 MIN"), blink=True, pk=dict(hi=[[0, 0]])),
                    P("trainBoard", 0, -720, 1.0, rows=ROWS("SUPPRIMÉ"), blink=True, pop="@supprimé", z=5)],
             ui=[tag("SUPPRIMÉ", t0="@supprimé", y=1430, size=120, tilt=-4)], sfx=[sfx("boom", "@supprimé")]),
    ])

    PLATFORM = lambda e="sleepy": [A(n, x, 60, 1.15, z=5 + i, track=[dict(t=0, expr=ex), dict(t=0, act=a)]) for i, (n, x, ex, a) in enumerate(
        [("t1", -560, e, "crossArms"), ("t4", -280, "neutral", "idle"), ("collegue2", 280, e, "idle"), ("t5", 560, "neutral", "crossArms")])]
    # 15 Tu regardes les autres voyageurs.
    S.append([
        dict(set=METRO,
             cam=push("full", 0, 60, 1.15, amt=1.05, zk=.8),
             items=PLATFORM("neutral") + [A("toi", 0, 120, 1.15, z=20, track=[dict(t=0, expr="shock"), dict(t=0, act="lookAround")])],
             ui=[tag("LES VOYAGEURS", t0="@voyageurs", y=230, size=86, tilt=-3)], sfx=[sfx("pop", "@voyageurs")]),
    ])
    # 16 Personne ne réagit.
    S.append([
        dict(set=METRO, dof=0,
             cam=push("full", 0, 60, 1.15, amt=1.06, zk=.95),
             items=PLATFORM(),
             ui=[tag("PERSONNE NE RÉAGIT", t0="@Personne", y=230, size=70, tilt=3)], sfx=[sfx("pop", "@Personne")]),
    ])
    # 17 On dirait que tout le monde avait déjà accepté son destin.
    S.append([
        dict(set=METRO, dof=5,
             cam=push("med", 0, 60, 1.15, amt=1.1),
             items=[A("toi", 0, 60, 1.15, track=[dict(t=0, expr="confused"), dict(t="@destin", expr="shock", sym="sweat")])],
             ui=[tag("ILS ONT ACCEPTÉ", t0="@accepté", y=230, size=80, tilt=-3), tag("LEUR DESTIN", t0="@destin", y=340, size=86, tilt=3)],
             sfx=[sfx("pop", "@accepté"), sfx("boom", "@destin")]),
    ])

    # 18 Tu finis par monter dans le train suivant.
    S.append([
        dict(set=METRO,
             cam=push("full", 0, 60, 1.15, amt=1.04, zk=.85),
             items=[TRAIN(0, 1.0, -2800, 0, "out"), A("toi", 0, 150, 1.15, z=200, track=[dict(t=0, expr="determined"), dict(t=1.0, to=0, dur=.1)])],
             ui=[tag("LE TRAIN SUIVANT", t0="@suivant", y=230, size=80, tilt=-3)], sfx=[sfx("whoosh", 0, -20), sfx("pop", "@suivant")]),
    ])

    PACK = [A("t1", -330, 60, 1.15, track=[dict(t=0, expr="annoyed")]), A("t4", 330, 60, 1.15, track=[dict(t=0, expr="pain")]),
            A("collegue", -170, 90, 1.15, z=-5, track=[dict(t=0, expr="sleepy")]), A("t5", 170, 90, 1.15, z=-5, track=[dict(t=0, expr="pain")])]
    # 19 Il est tellement rempli que tu ne peux même pas sortir ton téléphone.
    S.append([
        dict(set=WAGON,
             cam=push("full", 0, 60, 1.15, amt=1.06, zk=.95), shake=[dict(t="@rempli", amt=6, dur=.4)],
             items=PACK + [A("toi", 0, 70, 1.15, z=10, track=[dict(t=0, expr="pain"), dict(t=0, act="hands", rx=-30, ry=-330, lx=30, ly=-330), dict(t="@sortir", shiver=.8, sym="sweat")])],
             ui=[tag("REMPLI", t0="@rempli", y=230, size=100, tilt=-3), tag("TÉLÉPHONE IMPOSSIBLE", t0="@téléphone", y=340, size=64, tilt=3)],
             sfx=[sfx("pop", "@rempli"), sfx("pop", "@téléphone")]),
    ])

    # 20 Tu arrives à Paris avec une seule envie : rentrer chez toi.
    S.append([
        dict(set=dict(name="paris", towerX=290, towerK=.42),
             cam=[dict(t=0, x=0, y=-560, z=.95), dict(t="@end", x=0, y=-560, z=1.0)],
             items=[A("toi", -620, 60, 1.15, track=[dict(t=0, expr="pain"), dict(t=0, to=-230, dur=1.0, gait="walk"), dict(t="@rentrer", expr="cry")])],
             ui=[tag("PARIS", t0="@Paris", y=230, size=100, tilt=-3), bubble("Je veux\nrentrer…", "@rentrer", 330, 640, 58)],
             sfx=[sfx("pop", "@Paris"), sfx("pop", "@rentrer")]),
    ])

    # 21 Mais le soir, c'est encore une autre histoire.
    S.append([
        dict(set=NIGHT,
             cam=[dict(t=0, x=0, y=-1200, z=.6), dict(t="@end", x=0, y=-1000, z=.66)],
             ui=[tag("LE SOIR", t0="@soir", y=230, size=110, tilt=-3)], sfx=[sfx("pop", "@soir")]),
    ])
    # 22 Tu rentres à 19 heures.
    S.append([
        dict(set=NIGHT,
             cam=push("full", 0, 60, 1.15, amt=1.05, zk=1.0),
             items=[A("toi", -700, 60, 1.15, track=[dict(t=0, expr="sleepy"), dict(t=0, to=100, dur=1.0, gait="walk")])],
             ui=[tag("19 H", t0="@heures", y=230, size=110, tilt=-3)], sfx=[sfx("pop", "@heures")]),
    ])
    # 23 Tu dois faire les courses.
    S.append([
        dict(set=NIGHT, dof=5,
             cam=push("med", 0, 60, 1.15, amt=1.1),
             items=[A("toi", 0, 60, 1.15, track=[dict(t=0, expr="sleepy"), dict(t="@courses", act="facepalm", side="R", expr="annoyed")])],
             ui=[tag("LES COURSES", t0="@courses", y=250, size=96, tilt=-3)], sfx=[sfx("pop", "@courses")]),
    ])
    # 24 Le supermarché est à 15 minutes à pied.
    S.append([
        dict(set=dict(name="banlieue", night=True, shop=True, shopX=500),
             cam=[dict(t=0, x=-250, y=-620, z=1.0), dict(t="@end", x=50, y=-620, z=1.05)],
             items=[A("toi", -700, 60, 1.15, track=[dict(t=0, expr="annoyed"), dict(t=0, to=0, dur=1.8, gait="walk")]),
                    P("stopwatch", 60, -1080, 1.3, pk=dict(a=[[0, 0], ["@end", .25]]), pop="@minutes")],
             ui=[tag("15 MIN À PIED", t0="@minutes", y=230, size=90, tilt=-3)], sfx=[sfx("pop", "@supermarché"), sfx("pop", "@minutes")]),
    ])
    # 25 Tu prends deux sacs.
    S.append([
        dict(set=dict(name="banlieue", night=True, shop=True, shopX=0, trees=False), dof=5,
             cam=push("full", 0, 60, 1.15, amt=1.06, zk=1.0),
             items=[A("toi", 0, 60, 1.15, holdR=BAG, holdL=BAG, track=[dict(t=0, expr="happy"), dict(t="@sacs", hop=24)])],
             ui=[tag("2 SACS", t0="@sacs", y=230, size=110, tilt=-3)], sfx=[sfx("pop", "@sacs")]),
    ])
    # 26 Au retour, tu regrettes immédiatement d'avoir acheté autant de choses.
    S.append([
        dict(set=NIGHT,
             cam=[dict(t=0, x=0, y=-430, z=1.05), dict(t="@end", x=250, y=-430, z=1.12)],
             items=[A("toi", -350, 60, 1.15, holdR=BAG, holdL=BAG, track=[dict(t=0, expr="pain"), dict(t=0, to=300, dur=3.2, gait="walk"), dict(t=0, sym="sweat"), dict(t="@regrettes", shiver=.8)])],
             ui=[tag("LE RETOUR", t0="@retour", y=230, size=90, tilt=-3), tag("TROP DE COURSES", t0="@autant", y=340, size=76, tilt=3)],
             sfx=[sfx("steps", 0, -26), sfx("pop", "@retour"), sfx("boom", "@autant")]),
    ])

    OFFICE = dict(name="office")
    COLL = lambda tr: A("collegue", 0, 60, 1.15, track=tr)
    # 27 Ton collègue parisien te demande où tu habites.
    S.append([
        dict(set=OFFICE, dof=5,
             cam=push("med", 0, 60, 1.15, amt=1.08),
             items=[COLL([dict(t=0, expr="happy"), dict(t="@demande", act="explain"), dict(t="@demande", talk=1.2)])],
             ui=[tag("TON COLLÈGUE PARISIEN", t0="@collègue", y=1460, size=64, tilt=-3), bubble("Tu habites où ?", "@demande", 560, 470, 60)],
             sfx=[sfx("pop", "@collègue")]),
    ])
    # 28 Tu réponds : en Seine-Saint-Denis.
    S.append([
        dict(set=OFFICE, dof=5,
             cam=push("med", 0, 60, 1.15, amt=1.08),
             items=[A("toi", 0, 60, 1.15, track=[dict(t=0, expr="happy"), dict(t="@Seine", act="present", side="L"), dict(t="@Seine", talk=1.2)])],
             ui=[bubble("En Seine-\nSaint-Denis !", "@Seine", 560, 470, 60)], sfx=[sfx("pop", "@Seine")]),
    ])
    # 29 Il te regarde comme si tu venais de lui annoncer que tu habitais sur une autre planète.
    S.append([
        dict(set=OFFICE, dof=6,
             cam=push("cu", 0, 60, 1.15, amt=1.15), punch=[dict(t=.2, amt=.08)],
             items=[COLL([dict(t=0, expr="shock"), dict(t=0, act="shock"), dict(t=.2, sym="!")])],
             sfx=[sfx("boom", .2)]),
        dict(cut="autre", set=dict(name="plain", color="#2b2f5c", dots="#4a4f8a"), dof=0, fx=[dict(kind="stars", t0=0)],
             cam=static(0, -600, 1.0, 1.08),
             items=[P("planet", 0, -700, 1.0, pop=0, color="#a46be0")],
             ui=[tag("UNE AUTRE PLANÈTE", t0="@planète", y=1440, size=80, tilt=-3)], sfx=[sfx("whoosh", 0), sfx("pop", "@planète")]),
    ])
    # 30 Il te demande si tu as peur de rentrer le soir.
    S.append([
        dict(set=OFFICE, dof=5,
             cam=push("med", 0, 60, 1.15, amt=1.08),
             items=[COLL([dict(t=0, expr="worried"), dict(t=0, act="hands", rx=-40, ry=-330, lx=40, ly=-330), dict(t="@peur", talk=1.4)])],
             ui=[bubble("T'as pas peur\nde rentrer le soir ?", "@demande", 560, 470, 54)], sfx=[sfx("pop", "@demande")]),
    ])
    # 31 Tu lui demandes s'il a déjà mis les pieds dans ton quartier.
    S.append([
        dict(set=OFFICE, dof=5,
             cam=push("med", 0, 60, 1.15, amt=1.1),
             items=[A("toi", 0, 60, 1.15, track=[dict(t=0, expr="smug"), dict(t=0, act="crossArms"), dict(t="@demandes", talk=1.6)])],
             ui=[bubble("T'es déjà venu\ndans mon quartier ?", "@demandes", 560, 470, 54)], sfx=[sfx("pop", "@demandes"), sfx("ding", "@quartier", -24)]),
    ])

    # 32 Et le pire, c'est quand tu dois expliquer où tu habites.
    S.append([
        dict(set=dict(name="plain", color="#e8433b", rays="#ffffff"), dof=0,
             cam=push("med", 0, 60, 1.15, amt=1.1),
             items=[A("toi", 0, 60, 1.15, track=[dict(t=0, expr="annoyed"), dict(t="@expliquer", act="facepalm", side="R")])],
             ui=[tag("LE PIRE", t0="@pire", y=230, size=110, tilt=-3), tag("EXPLIQUER OÙ T'HABITES", t0="@expliquer", y=350, size=62, tilt=3)],
             sfx=[sfx("boom", "@pire"), sfx("pop", "@expliquer")]),
    ])
    # 33 Tu ne dis même plus le nom de ta ville.
    S.append([
        dict(set=OFFICE, dof=5,
             cam=push("med", 0, 60, 1.15, amt=1.1),
             items=[A("toi", 0, 60, 1.15, track=[dict(t=0, expr="embarrassed"), dict(t=0, act="shakeHead")])],
             ui=[tag("LE NOM DE TA VILLE ?", t0="@nom", y=250, size=72, tilt=-3), tag("❌", t0="@ville", y=380, size=110, tilt=0)],
             sfx=[sfx("pop", "@nom"), sfx("boom", "@ville")]),
    ])
    # 34 Tu dis simplement : à côté de Paris.
    S.append([
        dict(set=OFFICE, dof=5,
             cam=push("med", 0, 60, 1.15, amt=1.1),
             items=[A("toi", 0, 60, 1.15, track=[dict(t=0, expr="embarrassed"), dict(t="@côté", act="point", side="L", look=.4), dict(t="@côté", talk=1.0)])],
             ui=[bubble("À côté\nde Paris !", "@côté", 560, 470, 64)], sfx=[sfx("pop", "@côté")]),
    ])

    # 35 Pourtant, tu connais tes commerçants, tes voisins et tes petites habitudes.
    S.append([
        dict(set=dict(name="cafe", sign="BOULANGERIE"), dof=5,
             cam=push("full", 0, 60, 1.15, amt=1.05, zk=.95),
             items=[A("serveur", 230, 60, 1.15, track=[dict(t=0, expr="joy"), dict(t=0, act="wave", side="L")]),
                    A("toi", -230, 60, 1.15, track=[dict(t=0, expr="joy"), dict(t=0, act="wave", side="R")])],
             ui=[tag("TES COMMERÇANTS", t0="@commerçants", y=230, size=80, tilt=-3)], sfx=[sfx("pop", "@commerçants")]),
        dict(cut="voisins", set=BAN,
             cam=push("full", 0, 60, 1.15, amt=1.05, zk=.85),
             items=[A("t2", -560, 60, 1.15, track=[dict(t=0, expr="joy"), dict(t=0, act="wave", side="L")]), A("mamie", 560, 60, 1.15, track=[dict(t=0, expr="happy"), dict(t=0, act="wave", side="R")]),
                    A("toi", 0, 90, 1.15, z=10, track=[dict(t=0, expr="joy"), dict(t=0, act="armsUp")])],
             ui=[tag("TES VOISINS", t0=0, y=230, size=90, tilt=3)], sfx=[sfx("pop", 0)]),
        dict(cut="petites", set=BAN, dof=5,
             cam=push("med", 0, 60, 1.15, amt=1.1),
             items=[A("toi", 0, 60, 1.15, holdR=dict(name="coffee", s=.5), track=[dict(t=0, expr="love"), dict(t=0, act="holdUp", side="R")])],
             ui=[tag("TES HABITUDES", t0="@habitudes", y=250, size=86, tilt=-3)], sfx=[sfx("sparkle", "@habitudes")]),
    ])

    # 36 Et quand quelqu'un critique le 93 sans jamais y avoir vécu, tu commences à défendre ton département.
    S.append([
        dict(set=OFFICE, dof=5,
             cam=push("med", 0, 60, 1.15, amt=1.08),
             items=[COLL([dict(t=0, expr="smug"), dict(t="@critique", act="explain"), dict(t="@critique", talk=2.0)])],
             ui=[bubble("Le 93 ?\nJ'y suis jamais allé,\nmais bon…", "@critique", 560, 470, 50)], sfx=[sfx("pop", "@critique")]),
        dict(cut="commences", set=dict(name="banlieue", sign="93", signSize=150), dof=5,
             cam=push("med", 0, 60, 1.15, amt=1.12), punch=[dict(t="@défendre", amt=.08)],
             items=[A("toi", 0, 60, 1.15, track=[dict(t=0, expr="furious"), dict(t=0, act="point", side="R"), dict(t=0, sym="anger")])],
             ui=[tag("DÉFENSEUR DU 93", t0="@défendre", y=250, size=80, tilt=-3)], sfx=[sfx("boom", "@défendre")]),
    ])

    # 37 Et toi, tu pourrais vivre dans le 93 ?
    S.append([
        dict(set=dict(name="plain", color="#2a4fa8", dots="#3a62c2"), dof=0,
             cam=push("med", 0, 60, 1.15, amt=1.06),
             items=[A("toi", 0, 60, 1.15, track=[dict(t=0, expr="happy"), dict(t=0, talk=.6), dict(t="@vivre", act="point", side="L", look=.3)])],
             ui=[tag("ET TOI ?", t0=.05, y=230, size=96, tilt=-3), tag("VIVRE DANS LE 93 ?", t0="@vivre", y=340, size=72, tilt=3)],
             sfx=[sfx("pop", .05), sfx("pop", "@vivre")]),
    ])
    return S
