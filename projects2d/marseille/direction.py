"""« Pourquoi c'est horrible de vivre à Marseille ? » — shot list, cued on the spoken words.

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
PORT = dict(name="port")
ROAD = dict(name="road", sun=True)
BEACH = dict(name="beach")
CAL = dict(name="calanque")
STUDIO = dict(name="studio")
PHONE = dict(name="phone", s=.4, dy=-10)
HOT = dict(kind="tint", color="rgba(255,150,40,.16)", t0=0)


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

    # 0 Pourquoi c'est horrible de vivre à Marseille ?
    S.append([
        dict(set=PORT, dof=4,
             cam=push("med", 0, 60, 1.15, amt=1.1),
             punch=[dict(t="@Marseille", amt=.1)], fx=[HOT],
             items=[A("toi_ete", 0, 60, 1.15, track=[dict(t=0, expr="pain"), dict(t="@horrible", act="facepalm", side="R"), dict(t="@Marseille", sym="sweat")])],
             ui=[tag("MARSEILLE", t0="@Marseille", y=250, size=110, tilt=-4)], sfx=[sfx("pop", "@Marseille")]),
    ])

    # 1 T'as 20 ans et tu viens de débarquer à Marseille.
    S.append([
        dict(set=PORT,
             cam=[dict(t=0, x=-150, y=-500, z=1.0), dict(t="@end", x=0, y=-500, z=1.08)],
             items=[A("toi_ete", -900, 60, 1.15, holdR=dict(name="suitcase", s=.6), track=[dict(t=0, expr="joy"), dict(t=0, to=-20, dur=1.6, gait="walk"), dict(t="@débarquer", act="wave", side="L")])],
             ui=[tag("20 ANS", t0="@ans", y=230, size=100, tilt=-3)], sfx=[sfx("steps", 0, -26), sfx("pop", "@ans")]),
    ])

    # 2 Tu vois la mer, le soleil, les palmiers et les petits bateaux dans le port.
    S.append([
        dict(set=PORT, dof=0,
             cam=[dict(t=0, x=0, y=-600, z=.6), dict(t="@soleil", x=600, y=-1500, z=.62, ease="inout")],
             ui=[tag("LA MER", t0="@mer", y=230, size=90, tilt=-3), tag("LE SOLEIL", t0="@soleil", y=340, size=84, tilt=3)],
             sfx=[sfx("pop", "@mer"), sfx("sparkle", "@soleil")]),
        dict(cut="palmiers", set=PORT, dof=0,
             cam=static(1250, -900, .9, 1.06),
             ui=[tag("LES PALMIERS", t0=0, y=230, size=84, tilt=-3)], sfx=[sfx("pop", 0)]),
        dict(cut="petits", set=PORT, dof=0,
             cam=[dict(t=0, x=-500, y=-650, z=1.0), dict(t="@end", x=300, y=-650, z=1.0)],
             ui=[tag("LES BATEAUX", t0="@bateaux", y=230, size=84, tilt=3)], sfx=[sfx("pop", "@bateaux")]),
    ])

    # 3 Tu te dis que t'as trouvé le paradis.
    S.append([
        dict(set=PORT, dof=6,
             cam=push("cu", 0, 60, 1.15, amt=1.1),
             items=[A("toi_ete", 0, 60, 1.15, track=[dict(t=0, expr="love"), dict(t="@paradis", sym="stars")])],
             fx=[dict(kind="hearts", t0="@paradis")],
             ui=[tag("LE PARADIS", t0="@paradis", y=300, size=96, tilt=-4)], sfx=[sfx("sparkle", "@paradis")]),
    ])

    # 4 Tu vas vivre au soleil toute l'année.
    S.append([
        dict(set=PORT, dof=3,
             cam=push("full", 0, 60, 1.15, amt=1.06, zk=.85),
             items=[A("toi_ete", 0, 60, 1.15, ap=dict(glasses="#2b2b30"), track=[dict(t=0, expr="joy"), dict(t=0, act="cheer"), dict(t="@année", hop=36)])],
             ui=[tag("SOLEIL TOUTE L'ANNÉE", t0="@soleil", y=230, size=66, tilt=-3)], sfx=[sfx("pop", "@soleil")]),
    ])

    # 5 Sauf que ton premier appartement est au quatrième étage sans ascenseur.
    S.append([
        dict(set=ROAD,
             cam=push("full", 150, 60, 1.15, amt=1.06, zk=1.0),
             items=[A("toi_ete", 150, 60, 1.15, holdR=dict(name="suitcase", s=.6), track=[dict(t=0, expr="happy"), dict(t="@premier", expr="worried", lookY=-.9), dict(t="@appartement", act="pointUp", side="L")])],
             sfx=[sfx("pop", "@appartement")]),
        dict(cut="quatrième", set=ROAD, dof=0,
             cam=static(-400, -760, .66, 1.0),
             ui=[UI("circle", t0="@quatrième+.1", x=593, y=758, rx=52, ry=62), UI("arrow", t0="@quatrième", x=655, y=758, dir=180, len=200),
                 tag("4e ÉTAGE", t0="@quatrième", y=330, size=110, tilt=-3)],
             sfx=[sfx("pop", "@quatrième")]),
        dict(cut="sans", set=PLAIN("#ffe0c7", "#ffcfa6"), dof=0,
             cam=push("med", 0, 60, 1.15, amt=1.1),
             items=[A("toi_ete", 0, 60, 1.15, holdR=dict(name="suitcase", s=.6), track=[dict(t=0, expr="pain"), dict(t=0, shiver=.8), dict(t=0, sym="sweat")])],
             ui=[tag("SANS ASCENSEUR", t0="@ascenseur", y=250, size=80, tilt=3)], sfx=[sfx("boom", "@ascenseur")]),
    ])

    # 6 Il fait 35 degrés.
    S.append([
        dict(set=dict(name="plain", color="#ff8a2a", rays="#ffd23f"), dof=0,
             cam=static(0, -560, 1.0, 1.08), shake=[dict(t="@degrés", amt=8, dur=.3)],
             items=[P("thermo", -150, -120, 1.0, text="35°", pk=dict(v=[[0, .3], ["@degrés", .86, "out"]]))],
             sfx=[sfx("riser", 0, -20)]),
    ])

    # 7 Ton ventilateur brasse de l'air chaud depuis trois heures.
    S.append([
        dict(set=STUDIO, fx=[HOT],
             cam=push("full", 0, 60, 1.15, amt=1.05, zk=.85),
             items=[P("fan", -330, 60, 1.0, z=50, speed=18),
                    A("toi_ete", 220, 60, 1.15, track=[dict(t=0, expr="pain", look=-.6), dict(t=0, sym="sweat"), dict(t="@chaud", act="hands", rx=-120, ry=-430, lx=-60, ly=-300)])],
             ui=[tag("AIR CHAUD", t0="@chaud", y=230, size=90, tilt=-3), tag("DEPUIS 3 H", t0="@heures", y=340, size=72, tilt=3)],
             sfx=[sfx("wind", 0, -26), sfx("pop", "@chaud"), sfx("pop", "@heures")]),
    ])

    # 8 Et ton propriétaire trouve que 850 euros pour 30 mètres carrés, c'est un prix raisonnable.
    S.append([
        dict(set=STUDIO, dof=6,
             cam=push("med", 0, 60, 1.15, amt=1.08),
             items=[A("proprio", 0, 60, 1.15, track=[dict(t=0, expr="smug"), dict(t="@trouve", act="present", side="L"), dict(t="@trouve", talk=3.0)])],
             ui=[bubble("850 € pour 30 m²…", "@euros", 560, 470, 58), tag("850 €", t0="@euros", y=1450, size=100, tilt=-4)],
             sfx=[sfx("pop", "@euros")]),
        dict(cut="prix", set=STUDIO, dof=6,
             cam=push("med", 0, 60, 1.15, amt=1.1),
             items=[A("proprio", 0, 60, 1.15, track=[dict(t=0, expr="proud"), dict(t=0, act="crossArms"), dict(t=0, talk=.8)])],
             ui=[bubble("C'est\nraisonnable.", 0, 560, 470, 62), tag("RAISONNABLE ?!", t0="@raisonnable", y=1450, size=84, tilt=3)],
             sfx=[sfx("boom", "@raisonnable")]),
    ])

    # 9 Le lendemain, tu dois aller travailler.
    S.append([
        dict(set=ROAD,
             cam=push("full", 0, 60, 1.15, amt=1.05, zk=1.0),
             items=[A("toi_ete", -500, 60, 1.15, track=[dict(t=0, expr="sleepy"), dict(t=0, to=0, dur=1.0, gait="walk")])],
             ui=[tag("LE LENDEMAIN", t0=.05, y=230, size=86, tilt=-3)], sfx=[sfx("pop", .05)]),
    ])

    # 10 Tu prends ta voiture.
    S.append([
        dict(set=ROAD,
             cam=CARCAM(0, 1.0),
             items=car_seat(0, track=[dict(t=0, expr="happy"), dict(t=0, act="hands", rx=140, ry=-330, lx=220, ly=-330)]),
             sfx=[sfx("engine", 0, -24)]),
    ])

    # 11 Erreur monumentale.
    S.append([
        dict(set=dict(name="plain", color="#e8433b", rays="#ffffff"), dof=0,
             cam=push("med", 0, 60, 1.15, amt=1.1), punch=[dict(t="@monumentale", amt=.1)],
             items=[A("toi_ete", 0, 60, 1.15, track=[dict(t=0, expr="shock"), dict(t="@monumentale", act="facepalm", side="R")])],
             ui=[tag("ERREUR", t0="@Erreur", y=230, size=110, tilt=-4), tag("MONUMENTALE", t0="@monumentale", y=350, size=84, tilt=3)],
             sfx=[sfx("boom", "@monumentale")]),
    ])

    TRAFFIC = [P("car", -900, 260, 1.0, z=20, k=1.2, color="#4fa3e0"), P("car", 900, 260, 1.0, z=20, k=1.2, color="#58b368")]
    TRAFFIC = drive("t4", -1350, color="#4fa3e0", track=[dict(t=0, expr="annoyed")]) + drive("collegue2", 1350, color="#58b368", track=[dict(t=0, expr="sleepy")])
    HERO_DRIVE = lambda tr: car_seat(0, track=tr)
    # 12 Tu restes bloqué dans les embouteillages.
    S.append([
        dict(set=ROAD,
             cam=[dict(t=0, x=0, y=-520, z=.8), dict(t="@end", x=0, y=-520, z=.72)],
             items=TRAFFIC + drive("t1", -2700, color="#a77bd8") + drive("t5", 2700, color="#ff7a6b") +
                   HERO_DRIVE([dict(t=0, expr="annoyed"), dict(t="@bloqué", sym="sweat"), dict(t="@embouteillages", act="facepalm", side="R")]),
             ui=[tag("EMBOUTEILLAGES", t0="@embouteillages", y=230, size=80, tilt=-3)], sfx=[sfx("pop", "@embouteillages")]),
    ])

    # 13 Un scooter te dépasse par la droite.
    S.append([
        dict(set=ROAD,
             cam=CARCAM(0, .95),
             items=TRAFFIC + HERO_DRIVE([dict(t=0, expr="annoyed"), dict(t="@dépasse", expr="shock", look=.8)]) +
                   [P("scooter", -1700, 560, 1.0, z=62, rider=False, lines=True, keys=[dict(t=.1, x=-1700), dict(t=1.4, x=1800, ease="linear")]),
                    A("t2", -1700, 470, 1.15, z=61, sit=1, ap=dict(hat=dict(type="cap", color="#ffd23f")), track=[dict(t=0, expr="smug"), dict(t=.1, to=1800, dur=1.3, gait="slide", ease="linear")])],
             ui=[tag("PAR LA DROITE", t0="@droite", y=230, size=84, tilt=-3)], sfx=[sfx("whoosh", "@scooter", -18), sfx("engine", "@scooter", -26)]),
    ])

    # 14 Un autre klaxonne derrière toi.
    S.append([
        dict(set=ROAD,
             cam=CARCAM(-500, .85), shake=[dict(t="@klaxonne", amt=8, dur=.4)],
             items=drive("t4", -1350, color="#4fa3e0", track=[dict(t=0, expr="angry"), dict(t="@klaxonne", act="slam")]) +
                   HERO_DRIVE([dict(t=0, expr="annoyed"), dict(t="@klaxonne", expr="angry", look=-.8, sym="anger")]),
             ui=[tag("TUUUUT !", t0="@klaxonne", x=300, y=360, size=96, tilt=-6)],
             sfx=[sfx("alarm", "@klaxonne", -24)]),
    ])

    # 15 Et quelqu'un vient de se garer en double file devant ton pare-brise.
    PK = [dict(t=0, x=2400), dict(t="@garer", x=2400), dict(t="@double", x=1380, ease="out")]
    S.append([
        dict(set=ROAD,
             cam=CARCAM(550, .8),
             items=HERO_DRIVE([dict(t=0, expr="neutral", look=.6), dict(t="@garer", expr="shock"), dict(t="@pare", expr="furious", sym="anger")]) +
                   [P("carSide", 2400, 300, 1.0, z=40, color="#e8433b", layer="back", keys=PK),
                    A("t5", 2400, 85, 1.15, z=41, sit=1, track=[dict(t=0, expr="smug"), dict(t="@garer", to=1380, dur=1.0, gait="slide", ease="out")]),
                    P("carSide", 2400, 300, 1.0, z=42, color="#e8433b", layer="front", keys=PK)],
             ui=[tag("DOUBLE FILE", t0="@double", y=230, size=90, tilt=-3)], sfx=[sfx("whoosh", "@garer"), sfx("pop", "@double")]),
    ])

    # 16 Bienvenue à Marseille.
    S.append([
        dict(set=ROAD, dof=6,
             cam=[dict(t=0, x=0, y=-470, z=1.7), dict(t="@end", x=0, y=-470, z=1.85)],
             items=HERO_DRIVE([dict(t=0, expr="smug"), dict(t=0, act="facepalm", side="R")]),
             ui=[tag("BIENVENUE À MARSEILLE", t0="@Bienvenue", y=300, size=64, tilt=-3)], sfx=[sfx("pop", "@Bienvenue")]),
    ])

    # 17 Tu décides alors de prendre les transports.
    S.append([
        dict(set=dict(name="road", stop=-400),
             cam=push("full", -150, 60, 1.15, amt=1.05, zk=.95),
             items=[A("toi_ete", 450, 60, 1.15, track=[dict(t=0, expr="determined"), dict(t=0, to=-100, dur=1.0, gait="walk")])],
             ui=[tag("LES TRANSPORTS", t0="@transports", y=230, size=80, tilt=-3)], sfx=[sfx("pop", "@transports")]),
    ])

    # 18 Le bus arrive avec du retard.
    S.append([
        dict(set=dict(name="road", stop=-400),
             cam=[dict(t=0, x=-50, y=-470, z=1.15), dict(t="@end", x=-50, y=-470, z=1.2)],
             items=[A("toi_ete", -280, 60, 1.15, z=90, track=[dict(t=0, expr="sleepy", look=.7), dict(t="@retard", expr="annoyed")]),
                    A("t1", -560, 60, 1.15, z=89, track=[dict(t=0, expr="sleepy", look=.7)]),
                    P("bus", 0, 440, .85, z=80, keys=[dict(t=0, x=2600), dict(t="@retard", x=520, ease="out")])],
             ui=[tag("EN RETARD", t0="@retard", y=230, size=90, tilt=-3)], sfx=[sfx("engine", 0, -26), sfx("pop", "@retard")]),
    ])

    # 19 Le métro est rempli.
    PACK = [A("t1", -330, 60, 1.15, track=[dict(t=0, expr="annoyed")]), A("t4", 330, 60, 1.15, track=[dict(t=0, expr="pain")]),
            A("collegue", -170, 90, 1.15, z=-5, track=[dict(t=0, expr="sleepy")]), A("t5", 170, 90, 1.15, z=-5, track=[dict(t=0, expr="pain")])]
    S.append([
        dict(set=dict(name="wagon"), fx=[HOT],
             cam=push("full", 0, 60, 1.15, amt=1.06, zk=.9),
             items=PACK + [A("toi_ete", 0, 70, 1.15, z=10, track=[dict(t=0, expr="pain"), dict(t=0, act="hands", rx=-30, ry=-330, lx=30, ly=-330), dict(t="@rempli", sym="sweat")])],
             ui=[tag("REMPLI", t0="@rempli", y=230, size=110, tilt=-4)], sfx=[sfx("pop", "@rempli")]),
    ])

    # 20 Et quand tu arrives enfin à destination, tu as déjà perdu une partie de ta journée.
    S.append([
        dict(set=dict(name="office"),
             cam=push("full", 0, 60, 1.15, amt=1.05, zk=.85),
             items=[A("toi_ete", -700, 60, 1.15, track=[dict(t=0, expr="pain"), dict(t=0, to=0, dur=1.0, gait="walk"), dict(t="@destination", sym="sweat")])],
             ui=[tag("ENFIN ARRIVÉ", t0="@enfin", y=230, size=84, tilt=-3)], sfx=[sfx("pop", "@enfin")]),
        dict(cut="perdu", set=PLAIN("#d7ecfb", "#c3e2f8"), dof=0,
             cam=static(0, -560, 1.0, 1.06),
             items=[P("stopwatch", 0, -620, 2.6, pk=dict(a=[[0, 0], ["@journée.end", 2.4, "linear"]]))],
             ui=[tag("JOURNÉE PERDUE", t0="@journée", y=1400, size=84, tilt=-3)], sfx=[sfx("pop", "@journée")]),
    ])

    # 21 Le week-end, tu veux profiter de la plage.
    S.append([
        dict(set=BEACH,
             cam=push("full", 0, 60, 1.15, amt=1.05, zk=.85),
             items=[A("toi_ete", 0, 60, 1.15, ap=dict(glasses="#2b2b30"), track=[dict(t=0, expr="joy"), dict(t=0, act="armsUp"), dict(t="@plage", hop=34)])],
             ui=[tag("WEEK-END", t0=.05, y=230, size=96, tilt=-3), tag("LA PLAGE", t0="@plage", y=340, size=84, tilt=3)], sfx=[sfx("pop", .05), sfx("waves", 0, -26)]),
    ])

    # 22 Tu prépares ton sac, tes lunettes et ta serviette.
    S.append([
        dict(set=PLAIN("#ffe9a8", "#ffdc85"), dof=0,
             cam=static(0, -560, 1.0, 1.05),
             items=[P("beachBag", -230, -960, 1.3, pop="@sac"), P("shades", 230, -830, 1.3, rot=-10, pop="@lunettes"), P("towel", 0, -320, 1.6, rot=-4, pop="@serviette")],
             ui=[tag("SAC", t0="@sac", x=270, y=210, size=72, tilt=-4), tag("LUNETTES", t0="@lunettes", x=790, y=210, size=64, tilt=4), tag("SERVIETTE", t0="@serviette", y=1420, size=80, tilt=-3)],
             sfx=[sfx("pop", "@sac"), sfx("pop", "@lunettes"), sfx("pop", "@serviette")]),
    ])

    # 23 Tu arrives sur le sable.
    S.append([
        dict(set=BEACH,
             cam=push("full", 0, 60, 1.15, amt=1.04, zk=1.0),
             items=[A("toi_ete", -600, 60, 1.15, ap=dict(glasses="#2b2b30"), holdR=dict(name="beachBag", s=.45), track=[dict(t=0, expr="happy"), dict(t=0, to=0, dur=.8, gait="walk")])],
             sfx=[sfx("steps", 0, -26)]),
    ])

    def BATHERS(y=0, z=8):
        cast = [("t1", -620), ("t4", -330), ("collegue2", 330), ("t5", 620), ("t3", -900), ("papa", 900)]
        exprs = ["happy", "laugh", "sleepy", "happy", "neutral", "joy"]
        return [A(n, x, y, 1.15, z=z, track=[dict(t=0, expr=e, look=(.4 if x < 0 else -.4))]) for (n, x), e in zip(cast, exprs)]
    BEACH_CROWD = [P("parasol", -560, -60, .9, z=5, color="#e8433b"), P("parasol", 560, -60, .9, z=5, color="#ffd23f")] + BATHERS(60)
    # 24 Il n'y a plus de place.
    S.append([
        dict(set=BEACH,
             cam=push("full", 0, 60, 1.15, amt=1.04, zk=.78),
             items=BEACH_CROWD + [A("toi_ete", 0, 160, 1.15, z=50, ap=dict(glasses="#2b2b30"), holdR=dict(name="beachBag", s=.45), track=[dict(t=0, expr="shock"), dict(t="@place", sym="sweat")])],
             ui=[tag("PLUS DE PLACE", t0="@place", y=230, size=90, tilt=-3)], sfx=[sfx("boom", "@place")]),
    ])

    # 25 Tu poses ta serviette entre deux familles, un ballon et un enfant qui court depuis vingt minutes.
    S.append([
        dict(set=BEACH,
             cam=push("full", 0, 60, 1.15, amt=1.04, zk=.82),
             items=[P("towel", 0, 120, 1.0, z=2, color="#4fa3e0"),
                    A("papa", -560, 60, 1.15, track=[dict(t=0, expr="annoyed", look=.6)]), A("maman", -300, 60, 1.15, track=[dict(t=0, expr="neutral", look=.6)]),
                    A("t4", 300, 60, 1.15, track=[dict(t=0, expr="laugh", look=-.6)]), A("t5", 560, 60, 1.15, track=[dict(t=0, expr="happy", look=-.6)]),
                    A("toi_ete", 0, 60, 1.15, ap=dict(glasses="#2b2b30"), track=[dict(t=0, expr="embarrassed"), dict(t=0, act="hands", rx=-40, ry=-330, lx=40, ly=-330)]),
                    P("beachBall", 0, -700, 1.0, z=60, pop="@ballon", spin=6, keys=[dict(t="@ballon", x=-250, y=-520), dict(t="@enfant", x=200, y=-860), dict(t="@minutes", x=-150, y=-600)]),
                    A("k4", 0, 260, 1.25, z=70, track=[dict(t=0, alpha=0), dict(t="@enfant", alpha=1), dict(t="@enfant", expr="laugh", x=-1200, to=1200, dur=1.6, gait="run")])],
             ui=[tag("2 FAMILLES", t0="@familles", y=230, size=80, tilt=-3), tag("UN BALLON", t0="@ballon", y=330, size=72, tilt=3), tag("20 MIN", t0="@minutes", y=430, size=80, tilt=-3)],
             sfx=[sfx("pop", "@familles"), sfx("pop", "@ballon"), sfx("steps", "@enfant", -24), sfx("pop", "@minutes")]),
    ])

    # 26 Pourtant, tu décides de découvrir les calanques.
    S.append([
        dict(set=dict(name="calanque", path=True),
             cam=push("full", -1000, 60, 1.15, amt=1.04, zk=1.0),
             items=[A("toi_ete", -1500, 60, 1.15, ap=dict(glasses="#2b2b30"), holdR=dict(name="beachBag", s=.45), track=[dict(t=0, expr="determined"), dict(t=0, to=-1050, dur=1.2, gait="walk")])],
             ui=[tag("LES CALANQUES", t0="@calanques", y=230, size=84, tilt=-3)], sfx=[sfx("pop", "@calanques"), sfx("birds", 0, -28)]),
    ])

    # 27 L'eau est turquoise.  28 Le paysage est magnifique.
    S.append([
        dict(set=CAL, dof=0,
             cam=[dict(t=0, x=0, y=-500, z=.7), dict(t="@end", x=0, y=-700, z=.62)],
             ui=[tag("TURQUOISE", t0="@turquoise", y=230, size=100, tilt=-3)], sfx=[sfx("sparkle", "@turquoise"), sfx("waves", 0, -28)]),
    ])
    S.append([
        dict(set=CAL, dof=0,
             cam=[dict(t=0, x=0, y=-900, z=.55), dict(t="@end", x=0, y=-900, z=.6)], fx=[dict(kind="stars", t0=0)],
             ui=[tag("MAGNIFIQUE", t0="@magnifique", y=230, size=100, tilt=3)], sfx=[sfx("sparkle", "@magnifique")]),
    ])

    # 29 Tu prends une photo.
    S.append([
        dict(set=CAL, dof=3,
             cam=static(-420, -560, .72, 1.06),
             items=[A("toi_ete", -650, 60, 1.15, holdR=PHONE, back=True, track=[dict(t=0, expr="happy"), dict(t=0, act="holdUp", side="R")])],
             fx=[dict(kind="flash", t0="@photo")], sfx=[sfx("shutter", "@photo", -18)]),
    ])

    # 30 Puis tu réalises que tu dois remonter tout le chemin sous un soleil brûlant.
    S.append([
        dict(set=dict(name="calanque", path=True, sunX=-200, sunY=-1500), fx=[HOT],
             cam=[dict(t=0, x=-950, y=-300, z=1.25), dict(t="@end", x=-1100, y=-350, z=1.2)],
             items=[A("toi_ete", -900, 300, 1.15, ap=dict(glasses="#2b2b30"), track=[dict(t=0, expr="shock", lookY=-.7), dict(t="@remonter", expr="pain", sym="sweat"), dict(t="@remonter", to=-1150, dur=2.0, gait="walk")])],
             ui=[tag("LA REMONTÉE", t0="@remonter", y=230, size=90, tilt=-3), tag("SOLEIL BRÛLANT", t0="@brûlant", y=340, size=72, tilt=3)],
             sfx=[sfx("pop", "@remonter"), sfx("pop", "@brûlant")]),
    ])

    # 31 Même tes jambes regrettent cette excursion.
    S.append([
        dict(set=dict(name="calanque", path=True), dof=6, fx=[HOT],
             cam=push("cu", 0, 60, 1.15, amt=1.1),
             items=[A("toi_ete", 0, 60, 1.15, track=[dict(t=0, expr="cry"), dict(t=0, shiver=1.0), dict(t=0, sym="sweat")])],
             ui=[tag("MES JAMBES…", t0="@jambes", y=300, size=90, tilt=-4)], sfx=[sfx("pop", "@jambes")]),
    ])

    RAIN = dict(name="paris", sky="#9aa6b8", mid=True)
    # 32 Ton cousin parisien t'appelle.
    S.append([
        dict(set=RAIN, fx=[dict(kind="rain", t0=0)],
             cam=push("med", 0, 60, 1.15, amt=1.08),
             items=[A("cousin", 0, 60, 1.15, holdR=PHONE, track=[dict(t=0, expr="smug"), dict(t=0, act="hand", side="R", x=-200, y=-500)])],
             ui=[tag("TON COUSIN PARISIEN", t0="@cousin", y=250, size=64, tilt=-3)], sfx=[sfx("pop", "@cousin")]),
    ])

    # 33 Il te dit qu'il fait 18 degrés chez lui et qu'il pleut depuis trois jours.
    S.append([
        dict(set=RAIN, fx=[dict(kind="rain", t0=0)], dof=6,
             cam=push("med", 0, 60, 1.15, amt=1.08),
             items=[A("cousin", 0, 60, 1.15, holdR=PHONE, track=[dict(t=0, expr="sad"), dict(t=0, act="hand", side="R", x=-200, y=-500), dict(t=0, talk=3.0)])],
             ui=[bubble("Ici il fait 18°…", "@dit", 560, 470, 56), tag("18°", t0="@degrés", y=1430, size=120, tilt=-4), tag("PLUIE : 3 JOURS", t0="@pleut", y=250, size=72, tilt=3)],
             sfx=[sfx("pop", "@degrés"), sfx("pop", "@pleut")]),
    ])

    # 34 Toi, tu regardes ton écran, allongé sur ton canapé à 38 degrés.
    S.append([
        dict(set=dict(name="living", sofaX=0), fx=[HOT],
             cam=push("full", 0, 60, 1.15, amt=1.05, zk=.85),
             items=[A("toi_ete", -60, 60, 1.15, holdR=PHONE, track=[dict(t=0, expr="pain"), dict(t=0, act="show", side="R"), dict(t="@canapé", sym="sweat")]),
                    P("fan", 450, 60, 1.0, z=50, speed=18), P("thermo", -430, 160, .6, z=60, text="38°", pk=dict(v=[[0, .4], ["@degrés", .92, "out"]]))],
             sfx=[sfx("boom", "@degrés")]),
    ])

    # 35 Mais le pire, c'est que malgré les embouteillages, la chaleur et les galères, tu commences à aimer cette ville.
    S.append([
        dict(set=dict(name="plain", color="#2a3a6e", rays="#ffffff"), dof=0,
             cam=push("med", 0, 60, 1.15, amt=1.08),
             items=[A("toi_ete", 0, 60, 1.15, track=[dict(t=0, expr="worried"), dict(t="@embouteillages", sym="sweat"), dict(t="@galères", act="shrug")])],
             ui=[tag("LE PIRE…", t0="@pire", y=230, size=90, tilt=-3), tag("BOUCHONS", t0="@embouteillages", x=300, y=1450, size=60, tilt=-5),
                 tag("CHALEUR", t0="@chaleur", x=780, y=1450, size=60, tilt=5), tag("GALÈRES", t0="@galères", y=1580, size=60, tilt=-3)],
             sfx=[sfx("pop", "@pire"), sfx("pop", "@embouteillages"), sfx("pop", "@chaleur"), sfx("pop", "@galères")]),
        dict(cut="commences", set=PORT, dof=4,
             cam=push("med", 0, 60, 1.15, amt=1.1),
             items=[A("toi_ete", 0, 60, 1.15, track=[dict(t=0, expr="love"), dict(t="@aimer", act="hug")])],
             fx=[dict(kind="hearts", t0="@aimer")],
             ui=[tag("TU L'AIMES", t0="@aimer", y=250, size=96, tilt=-3)], sfx=[sfx("sparkle", "@aimer")]),
    ])

    # 36 Et quand quelqu'un critique Marseille, tu deviens soudain son plus grand défenseur.
    S.append([
        dict(set=PORT, dof=5,
             cam=push("med", -300, 60, 1.15, amt=1.08),
             items=[A("t2", -300, 60, 1.15, track=[dict(t=0, expr="smug", look=.6), dict(t="@critique", act="shrug"), dict(t="@critique", talk=1.0)])],
             ui=[bubble("Marseille,\nc'est nul !", "@critique", 560, 470, 60)]),
        dict(cut="deviens", set=dict(name="plain", color="#2fa7d8", rays="#ffffff"), dof=0,
             cam=push("med", 0, 60, 1.15, amt=1.1), punch=[dict(t="@défenseur", amt=.1)],
             items=[A("toi_ete", 0, 60, 1.15, track=[dict(t=0, expr="furious"), dict(t=0, act="point", side="R"), dict(t="@défenseur", sym="anger")])],
             ui=[tag("DÉFENSEUR", t0="@défenseur", y=250, size=100, tilt=-4), tag("DE MARSEILLE", t0="@défenseur+.15", y=370, size=76, tilt=3)],
             sfx=[sfx("boom", "@défenseur")]),
    ])

    # 37 Et toi, tu pourrais vivre à Marseille ?
    S.append([
        dict(set=dict(name="plain", color=TEAL, dots="#46c4aa"), dof=0,
             cam=push("med", 0, 60, 1.15, amt=1.06),
             items=[A("toi_ete", 0, 60, 1.15, track=[dict(t=0, expr="happy"), dict(t=0, talk=.6), dict(t="@vivre", act="point", side="L", look=.3)])],
             ui=[tag("ET TOI ?", t0=.05, y=230, size=96, tilt=-3), tag("VIVRE À MARSEILLE ?", t0="@vivre", y=340, size=64, tilt=3)],
             sfx=[sfx("pop", .05), sfx("pop", "@vivre")]),
    ])
    return S
