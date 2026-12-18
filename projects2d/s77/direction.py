"""« Pourquoi c'est horrible de vivre en Seine-et-Marne ? » — shot list, cued on the spoken words.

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
    ROWS = lambda st: [["07:12", "PARIS EST", st], ["07:27", "PARIS EST", "À L'HEURE"], ["07:42", "PARIS EST", "À L'HEURE"]]
    TRAIN = lambda t0, t1, x0=-2800, x1=2800, ease="linear": P("metroTrain", 0, -60, 1.0, z=20, full=True, keys=[dict(t=t0, x=x0), dict(t=t1, x=x1, ease=ease)])
    J = dict(name="jardin")
    GREEN = dict(name="plain", color="#bfe6a8", dots="#aedc94")
    NIGHTP = dict(name="plain", color="#2b2f5c", dots="#3a3f72")
    BLUE = PLAIN("#d7ecfb", "#c3e2f8")
    TREES = [P("tree", x, 60, k, z=z) for x, k, z in [(-620, 1.1, 2), (600, 1.2, 2), (-260, .8, 1), (300, .85, 1)]]
    FOREST = [P("tree", x, 60, k, z=z) for x, k, z in [(-700, 1.3, 2), (680, 1.25, 2), (-380, .9, 1), (380, .95, 1), (-100, .7, 0), (150, .75, 0)]]
    PARIS = dict(name="paris", towerX=290, towerK=.42)
    STATION = dict(name="metro", sign="LIGNE P")

    # 0 Pourquoi c'est horrible de vivre en Seine-et-Marne ?
    S.append([
        dict(set=J, dof=4, cam=push("med", 0, 60, 1.15, amt=1.1), punch=[dict(t="@vivre", amt=.1)],
             items=[A("toi", 0, 60, 1.15, track=[dict(t=0, expr="annoyed"), dict(t="@horrible", act="facepalm", side="R"), dict(t="@vivre", sym="sweat")])],
             ui=[tag("SEINE-ET-MARNE", t0="@vivre", y=250, size=96, tilt=-4)], sfx=[sfx("pop", "@vivre")]),
    ])
    # 1 Au début, tu te dis que le 77, c'est parfait.
    S.append([
        dict(set=J, dof=5, cam=push("med", 0, 60, 1.15, amt=1.1),
             items=[A("toi", 0, 60, 1.15, track=[dict(t=0, expr="smug"), dict(t="@77", act="proud", expr="proud"), dict(t="@parfait", sym="stars")])],
             ui=[tag("LE 77", t0="@77", y=250, size=120, tilt=-3), tag("PARFAIT", t0="@parfait", y=370, size=96, tilt=3)],
             sfx=[sfx("pop", "@77"), sfx("sparkle", "@parfait")]),
    ])
    # 2 Tu veux de l'espace, un peu de verdure, moins de bruit…
    S.append([
        dict(set=GREEN, cam=push("full", 0, 60, 1.15, amt=1.05, zk=.9),
             items=[A("toi_ete", 0, 60, 1.15, track=[dict(t=0, expr="joy"), dict(t=0, act="armsUp")])],
             ui=[tag("DE L'ESPACE", t0="@espace", y=230, size=100, tilt=-3)], sfx=[sfx("pop", "@espace")]),
        dict(cut="verdure", set=GREEN, cam=push("full", 0, 60, 1.15, amt=1.05, zk=.8),
             items=TREES + [A("toi_ete", 0, 90, 1.15, z=10, track=[dict(t=0, expr="love"), dict(t=0, act="present", side="R")])],
             ui=[tag("DE LA VERDURE", t0=0, y=230, size=96, tilt=3)], sfx=[sfx("pop", 0), sfx("birds", 0, -24)]),
        dict(cut="moins", set=PLAIN("#e6ddfa", "#d8ccf5"), dof=0, cam=push("med", 0, 60, 1.15, amt=1.1),
             items=[A("toi_ete", 0, 60, 1.15, track=[dict(t=0, expr="sleepy"), dict(t=0, act="crossArms"), dict(t=.2, sym="notes")])],
             ui=[tag("MOINS DE BRUIT", t0=0, y=250, size=96, tilt=-3)], sfx=[sfx("pop", 0)]),
    ])
    # 3 Tu trouves une maison avec un jardin et tu te vois déjà profiter tranquillement de ta vie.
    S.append([
        dict(set=J, dof=0, cam=static(0, -900, .7, 1.06),
             ui=[tag("UNE MAISON", t0="@maison", y=230, size=100, tilt=-3), tag("+ UN JARDIN", t0="@jardin", y=340, size=96, tilt=3)],
             sfx=[sfx("pop", "@maison"), sfx("pop", "@jardin")]),
        dict(cut="vois", set=J, dof=5, cam=push("med", 0, 60, 1.15, amt=1.1),
             items=[A("toi_ete", 0, 60, 1.15, track=[dict(t=0, expr="love"), dict(t=0, act="stretch"), dict(t="@tranquillement", sym="notes")])],
             ui=[tag("LA BELLE VIE", t0="@profiter", y=250, size=100, tilt=-3)], sfx=[sfx("birds", 0, -24), sfx("sparkle", "@profiter")]),
    ])
    # 4 Le premier soir, tu t'installes.
    S.append([
        dict(set=dict(name="living"), dof=4, cam=push("full", 0, 60, 1.15, amt=1.05, zk=1.0),
             items=[A("toi", -500, 60, 1.15, holdR=dict(name="box", s=.5, text="CARTONS"), track=[dict(t=0, expr="joy"), dict(t=0, to=0, dur=.8, gait="walk")])],
             ui=[tag("PREMIER SOIR", t0="@premier", y=230, size=96, tilt=-3)], sfx=[sfx("steps", 0, -26), sfx("pop", "@premier")]),
    ])
    # 5 Tu regardes par la fenêtre.
    S.append([
        dict(set=NIGHTP, dof=0, fx=[dict(kind="stars", t0=0)], cam=static(0, -620, 1.3, 1.06),
             items=[P("window", -235, -1060, 1.0, z=1, sky="#1d2148"), A("toi", 170, 60, 1.15, z=10, track=[dict(t=0, expr="happy"), dict(t=0, look=-.6, lookY=-.6)])],
             ui=[tag("LA FENÊTRE", t0="@fenêtre", y=250, size=96, tilt=-3)], sfx=[sfx("pop", "@fenêtre")]),
    ])
    # 6 Pas de klaxons, pas de voisins qui crient…
    S.append([
        dict(set=BLUE, dof=0, cam=static(0, -600, 1.0, 1.06),
             items=[P("car", 0, -400, 1.3, pop=0, color="#e8433b")],
             ui=[tag("PAS DE KLAXONS", t0=0, y=1440, size=90, tilt=-3), tag("❌", t0="@klaxons", y=330, size=160, tilt=0)],
             sfx=[sfx("pop", 0), sfx("boom", "@klaxons")]),
        dict(cut="voisins", set=dict(name="banlieue", night=True), dof=0, cam=push("full", 0, 60, 1.15, amt=1.05, zk=.85),
             items=[A("t4", -260, 60, 1.15, track=[dict(t=0, expr="furious"), dict(t=0, act="point", side="R"), dict(t=0, talk=1.5)]),
                    A("mamie", 260, 60, 1.15, track=[dict(t=0, expr="angry"), dict(t=0, act="hips"), dict(t=0, talk=1.5)])],
             ui=[tag("PAS DE VOISINS QUI CRIENT", t0=0, y=1440, size=64, tilt=3), tag("❌", t0="@crient", y=330, size=160, tilt=0)],
             sfx=[sfx("pop", 0), sfx("boom", "@crient")]),
    ])
    # 7 Le bonheur.
    S.append([
        dict(set=PLAIN("#ffd9e6", "#ffc4d6"), dof=0, cam=push("med", 0, 60, 1.15, amt=1.1),
             items=[A("toi", 0, 60, 1.15, track=[dict(t=0, expr="love"), dict(t=0, act="hug"), dict(t=0, sym="heart")])],
             ui=[tag("LE BONHEUR", t0=0, y=250, size=110, tilt=-3)], sfx=[sfx("sparkle", 0)]),
    ])
    # 8 Puis arrive le lundi matin.
    S.append([
        dict(set=NIGHTP, dof=0, shake=[dict(t="@lundi", amt=10, dur=.6)], cam=static(0, -600, 1.0, 1.08),
             items=[P("alarmClock", 0, -700, 1.4, pop=0, time="06:00")],
             ui=[tag("LUNDI MATIN", t0="@lundi", y=1440, size=100, tilt=-3)], sfx=[sfx("alarm", "@lundi"), sfx("boom", "@lundi")]),
    ])
    # 9 Tu dois aller travailler à Paris.
    S.append([
        dict(set=PARIS, cam=[dict(t=0, x=0, y=-560, z=.95), dict(t="@end", x=0, y=-560, z=1.0)],
             items=[A("toi", -620, 60, 1.15, track=[dict(t=0, expr="sleepy"), dict(t=0, to=-230, dur=1.0, gait="walk")])],
             ui=[tag("TRAVAIL À PARIS", t0="@Paris", y=230, size=90, tilt=-3)], sfx=[sfx("pop", "@Paris")]),
    ])
    # 10 Tu regardes ton trajet sur ton téléphone : une heure et quelques.
    S.append([
        dict(set=J, dof=5, cam=push("med", 0, 60, 1.15, amt=1.1),
             items=[A("toi", 0, 60, 1.15, holdL=PHONE, track=[dict(t=0, expr="neutral"), dict(t=0, act="show", side="L")])],
             sfx=[sfx("pop", .1)]),
        dict(cut="une", set=PLAIN("#dff5e3", "#c8ecd0"), dof=0, cam=static(0, -560, 1.0, 1.06),
             items=[phone_insert("TRAJET\nPARIS\n\n1 H 12", color="#effbf1", tc="#2f8f4a")],
             ui=[tag("1 HEURE ET QUELQUES", t0="@quelques", y=1420, size=72, tilt=-3)], sfx=[sfx("pop", 0), sfx("ding", "@quelques")]),
    ])
    # 11 Tu te dis que ça va aller.
    S.append([
        dict(set=J, dof=5, cam=push("med", 0, 60, 1.15, amt=1.1),
             items=[A("toi", 0, 60, 1.15, track=[dict(t=0, expr="smug"), dict(t=.2, act="nod")])],
             ui=[tag("ÇA VA ALLER", t0="@aller", y=250, size=100, tilt=-3)], sfx=[sfx("pop", "@aller")]),
    ])
    # 12 Sauf que ton train est retardé.
    S.append([
        dict(set=PLAIN("#c9d1dc", "#b8c1ce"), dof=0, cam=static(0, -600, 1.0, 1.05), shake=[dict(t="@retardé", amt=10, dur=.3)],
             items=[P("trainBoard", 0, -720, 1.0, rows=ROWS("À L'HEURE"), pop=0), P("trainBoard", 0, -720, 1.0, rows=ROWS("RETARDÉ"), blink=True, pop="@retardé", z=5)],
             ui=[tag("RETARDÉ", t0="@retardé", y=1430, size=120, tilt=-4)], sfx=[sfx("ding", 0), sfx("boom", "@retardé")]),
    ])
    # 13 Tu rates ta correspondance.
    S.append([
        dict(set=STATION, cam=push("full", 0, 60, 1.15, amt=1.04, zk=.85),
             items=[TRAIN(0, 1.3, 0, 2800, "in"), A("toi", -900, 150, 1.15, z=200, track=[dict(t=0, expr="shock"), dict(t=0, to=-100, dur=.8, gait="run"), dict(t=.8, act="shock", sym="!")])],
             ui=[tag("CORRESPONDANCE RATÉE", t0="@correspondance", y=230, size=70, tilt=-3)], sfx=[sfx("whoosh", 0, -20), sfx("boom", "@correspondance")]),
    ])
    # 14 Et maintenant, ton trajet ressemble à une saison complète d'une série.
    S.append([
        dict(set=dict(name="wagon"), dof=5, cam=push("med", 0, 60, 1.15, amt=1.1),
             items=[A("toi", 0, 60, 1.15, track=[dict(t=0, expr="sleepy"), dict(t=.3, sym="zzz")])],
             ui=[tag("TON TRAJET…", t0="@trajet", y=250, size=96, tilt=-3)], sfx=[sfx("pop", "@trajet")]),
        dict(cut="saison", set=NIGHTP, dof=0, cam=static(0, -600, 1.0, 1.06),
             items=[P("tvScreen", 0, -820, 1.0, pop=0, pk=dict(ep=[[0, 1], ["@end", 10]]))],
             ui=[tag("UNE SAISON COMPLÈTE", t0=.05, y=1440, size=80, tilt=-3)], sfx=[sfx("pop", .05), sfx("riser", 0, -24)]),
    ])
    # 15 Tu rentres enfin chez toi, mais tu dois encore passer au supermarché.
    S.append([
        dict(set=J, cam=push("full", 0, 60, 1.15, amt=1.05, zk=1.0),
             items=[A("toi", -700, 60, 1.15, track=[dict(t=0, expr="sleepy"), dict(t=0, to=0, dur=1.2, gait="walk"), dict(t="@encore", expr="annoyed", act="facepalm", side="R")])],
             ui=[tag("ENFIN CHEZ TOI", t0="@rentres", y=230, size=90, tilt=-3)], sfx=[sfx("pop", "@rentres")]),
        dict(cut="passer", set=dict(name="market"), dof=5, cam=push("med", 0, 60, 1.15, amt=1.1),
             items=[A("toi", 0, 60, 1.15, track=[dict(t=0, expr="annoyed"), dict(t=0, act="crossArms")])],
             ui=[tag("LE SUPERMARCHÉ", t0=0, y=250, size=90, tilt=3)], sfx=[sfx("pop", 0)]),
    ])
    # 16 Problème : tout est loin.
    S.append([
        dict(set=dict(name="plain", color="#e8433b", rays="#ffffff"), dof=0, cam=push("med", 0, 60, 1.15, amt=1.1),
             items=[A("toi", 0, 60, 1.15, track=[dict(t=0, expr="shock"), dict(t="@loin", act="facepalm", side="R")])],
             ui=[tag("PROBLÈME", t0=.05, y=250, size=110, tilt=-3), tag("TOUT EST LOIN", t0="@loin", y=370, size=96, tilt=3)],
             sfx=[sfx("boom", .05), sfx("pop", "@loin")]),
    ])
    # 17 La boulangerie, les magasins, le médecin…
    PINS = [[-250, 380, "TOI", "#2fb59a"], [250, -380, "BOULANGERIE", "#e8433b"], [-250, -300, "MAGASINS", "#4fa3e0"], [260, 120, "MÉDECIN", "#a77bd8"]]
    S.append([
        dict(set=BLUE, dof=0, cam=static(0, -600, 1.0, 1.06),
             items=[P("mapPins", 0, -640, 1.0, pop=0, pins=PINS, pk=dict(n=[[0, 1], ["@boulangerie", 1], ["@boulangerie+0.3", 2], ["@magasins", 2], ["@magasins+0.3", 3], ["@médecin", 3], ["@médecin+0.3", 4]]))],
             ui=[tag("TOUT EST LOIN", t0="@médecin", y=1440, size=96, tilt=-3)], sfx=[sfx("pop", "@boulangerie"), sfx("pop", "@magasins"), sfx("pop", "@médecin")]),
    ])
    # 18 Même acheter du pain peut nécessiter une organisation militaire.
    S.append([
        dict(set=dict(name="plain", color="#6b7a3a", dots="#5d6b30"), dof=0, cam=push("med", 0, 60, 1.15, amt=1.12), punch=[dict(t="@militaire", amt=.08)],
             items=[A("toi", 0, 60, 1.15, ap=dict(hat=dict(type="beret", color="#3d4a22")), holdR=dict(name="baguette", s=.8), track=[dict(t=0, expr="determined"), dict(t="@militaire", act="proud")])],
             ui=[tag("DU PAIN", t0="@pain", y=250, size=100, tilt=-3), tag("ORGANISATION MILITAIRE", t0="@militaire", y=1440, size=66, tilt=3)],
             sfx=[sfx("pop", "@pain"), sfx("boom", "@militaire")]),
    ])
    # 19 Tu proposes à tes amis de venir te voir.
    S.append([
        dict(set=J, dof=5, cam=push("med", 0, 60, 1.15, amt=1.1),
             items=[A("toi", 0, 60, 1.15, holdL=PHONE, track=[dict(t=0, expr="joy"), dict(t=0, act="show", side="L")])],
             ui=[bubble("Venez me voir\nce week-end !", "@proposes", 560, 470, 56), tag("TES AMIS", t0="@amis", y=1460, size=90, tilt=-3)],
             sfx=[sfx("pop", "@proposes"), sfx("ding", "@amis")]),
    ])
    FRIENDS = lambda tr1, tr2, **kw: [A("t2", -230, 60, 1.15, track=tr1, **kw), A("collegue2", 230, 60, 1.15, track=tr2, **kw)]
    # 20 Ils te répondent : « C'est trop loin. »
    S.append([
        dict(set=PARIS, dof=4, cam=push("full", 0, 60, 1.15, amt=1.06, zk=.95),
             items=FRIENDS([dict(t=0, expr="annoyed"), dict(t="@répondent", act="shakeHead"), dict(t="@répondent", talk=1.0)], [dict(t=0, expr="annoyed"), dict(t="@répondent", act="crossArms")]),
             ui=[bubble("C'est trop loin !", "@répondent", 540, 470, 64)], sfx=[sfx("pop", "@répondent")]),
    ])
    # 21 Pourtant, ils habitent à Paris.
    S.append([
        dict(set=PARIS, dof=4, cam=[dict(t=0, x=0, y=-560, z=.9), dict(t="@end", x=0, y=-560, z=.98)],
             items=FRIENDS([dict(t=0, expr="smug"), dict(t=0, act="crossArms")], [dict(t=0, expr="smug"), dict(t=0, act="hips")]),
             ui=[tag("ILS HABITENT À PARIS", t0="@habitent", y=230, size=76, tilt=-3)], sfx=[sfx("pop", "@habitent")]),
    ])
    # 22 Apparemment, traverser deux arrondissements, ça va.
    S.append([
        dict(set=dict(name="road"), cam=[dict(t=0, x=-300, y=-560, z=.9), dict(t="@end", x=300, y=-560, z=.95)],
             items=[A("t2", -900, 60, 1.15, track=[dict(t=0, expr="joy"), dict(t=0, to=300, dur=2.0, gait="walk")]),
                    A("collegue2", -1150, 60, 1.15, track=[dict(t=0, expr="joy"), dict(t=0, to=50, dur=2.0, gait="walk")])],
             ui=[tag("2 ARRONDISSEMENTS", t0="@arrondissements", y=230, size=80, tilt=-3), tag("ÇA VA ✅", t0="@va", y=340, size=96, tilt=3)],
             sfx=[sfx("steps", 0, -26), sfx("pop", "@arrondissements"), sfx("ding", "@va")]),
    ])
    # 23 Mais venir dans le 77, c'est un voyage international.
    S.append([
        dict(set=dict(name="airport"), dof=4, cam=push("full", 0, 60, 1.15, amt=1.06, zk=.95), punch=[dict(t="@international", amt=.08)],
             items=FRIENDS([dict(t=0, expr="worried"), dict(t="@international", act="holdUp", side="L")], [dict(t=0, expr="worried"), dict(t="@international", sym="sweat")],
                           holdR=dict(name="suitcase", s=.6), holdL=dict(name="passport", s=.9)),
             ui=[tag("LE 77 ?", t0="@77", y=230, size=110, tilt=-3), tag("VOYAGE INTERNATIONAL", t0="@international", y=340, size=70, tilt=3)],
             sfx=[sfx("pop", "@77"), sfx("boom", "@international")]),
    ])
    # 24 Heureusement, tu as la forêt de Fontainebleau, des espaces verts et de jolis coins pour respirer.
    S.append([
        dict(set=GREEN, cam=push("full", 0, 60, 1.15, amt=1.05, zk=.8),
             items=FOREST + [A("toi_ete", 0, 90, 1.15, z=10, track=[dict(t=0, expr="joy"), dict(t="@forêt", act="armsUp")])],
             ui=[tag("HEUREUSEMENT…", t0=.05, y=230, size=90, tilt=-3), tag("FONTAINEBLEAU", t0="@Fontainebleau", y=340, size=90, tilt=3)],
             sfx=[sfx("pop", .05), sfx("birds", "@forêt", -22), sfx("pop", "@Fontainebleau")]),
        dict(cut="jolis", set=J, dof=5, cam=push("med", 0, 60, 1.15, amt=1.1),
             items=[A("toi_ete", 0, 60, 1.15, track=[dict(t=0, expr="love"), dict(t="@respirer", act="stretch", sym="notes")])],
             ui=[tag("RESPIRER", t0="@respirer", y=250, size=110, tilt=-3)], sfx=[sfx("sparkle", "@respirer")]),
    ])
    # 25 Mais le dimanche soir, quand tu prépares ton réveil pour repartir dans les transports, tu comprends que ton jardin ne compensera jamais ton trajet.
    S.append([
        dict(set=NIGHTP, dof=0, cam=static(0, -600, 1.0, 1.08),
             items=[P("alarmClock", 0, -700, 1.4, pop=0, ring=False, time="05:45")],
             ui=[tag("DIMANCHE SOIR", t0="@dimanche", y=1440, size=100, tilt=-3)], sfx=[sfx("pop", "@dimanche"), sfx("ding", "@réveil")]),
        dict(cut="repartir", set=dict(name="wagon"), dof=5, cam=push("med", 0, 60, 1.15, amt=1.1),
             items=[A("toi", 0, 60, 1.15, track=[dict(t=0, expr="sad"), dict(t=0, sym="sweat")])],
             ui=[tag("LES TRANSPORTS", t0="@transports", y=250, size=96, tilt=-3)], sfx=[sfx("pop", "@transports")]),
        dict(cut="comprends", set=J, dof=5, cam=push("med", 0, 60, 1.15, amt=1.12),
             items=[A("toi", 0, 60, 1.15, track=[dict(t=0, expr="sad"), dict(t="@compensera", act="facepalm", side="R", expr="cry")])],
             ui=[tag("TON JARDIN", t0="@jardin", y=250, size=100, tilt=-3), tag("NE COMPENSERA JAMAIS", t0="@compensera", y=370, size=74, tilt=3)],
             sfx=[sfx("pop", "@jardin"), sfx("boom", "@compensera")]),
    ])
    # 26 Et toi, tu pourrais vivre dans le 77, ou tu préfères rester près de tout ?
    S.append([
        dict(set=dict(name="plain", color="#2a4fa8", dots="#3a62c2"), dof=0, cam=push("med", 0, 60, 1.15, amt=1.06),
             items=[A("toi", 0, 60, 1.15, track=[dict(t=0, expr="happy"), dict(t=0, talk=.6), dict(t="@vivre", act="point", side="L", look=.3), dict(t="@préfères", act="shrug")])],
             ui=[tag("ET TOI ?", t0=.05, y=230, size=96, tilt=-3), tag("LE 77…", t0="@77", y=340, size=90, tilt=3), tag("OU PRÈS DE TOUT ?", t0="@rester", y=450, size=76, tilt=-3)],
             sfx=[sfx("pop", .05), sfx("pop", "@77"), sfx("pop", "@rester")]),
    ])
    return S
