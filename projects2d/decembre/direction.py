"""« Pourquoi c'est horrible d'être né en décembre ? » — shot list, cued on the spoken words.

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


def direction():
    S = []
    SNOW = dict(kind="snow", t0=0, n=50, alpha=.8)
    PARTY = dict(name="kinder", board="Joyeux anniv !")
    XMAS = dict(name="xmas")

    # 0 Pourquoi c'est horrible d'être né en décembre ?
    S.append([
        dict(set=XMAS, dof=5,
             cam=push("med", 0, 60, 1.15, amt=1.1, dy=60),
             punch=[dict(t="@horrible", amt=.1)],
             items=[A("toi_adult", 0, 60, 1.15, track=[dict(t=0, expr="sad"), dict(t="@horrible", expr="cry"), dict(t=0, act="shrug")]),
                    P("table", 0, 150, 1.0, w=700, h=240, cloth="#e8433b", z=300), P("cake", 0, -90, .7, z=310, text="23/12")],
             ui=[tag("NÉ EN DÉCEMBRE", t0="@décembre", y=230, size=72)], fx=[SNOW], sfx=[sfx("pop", "@décembre", -20)]),
    ])

    # 1 Tu nais le 23 décembre.
    S.append([
        dict(set=dict(name="hospital"),
             cam=push("full", 0, 60, 1.15, amt=1.06, zk=.8),
             items=[A("papa", -280, 60, 1.15, track=[dict(t=0, expr="joy", look=.6), dict(t="@nais", act="cheer")]),
                    A("maman", 230, 60, 1.15, holdR=dict(name="baby", s=.8, dx=60, dy=40, color="#ffd6d6"), track=[dict(t=0, expr="love", lookY=.3, look=-.3), dict(t=0, act="holdFront", y=-300, w=70)])],
             ui=[tag("23 DÉCEMBRE", t0="@23", y=230, size=80)], fx=[dict(kind="hearts", t0=0)], sfx=[sfx("sparkle", "@23", -22)]),
    ])

    # 2 Félicitations, tu viens de perdre la moitié de tes cadeaux avant même d'avoir soufflé ta première bougie.
    S.append([
        dict(set=insert("#e3f4f8", "#cfeaf2"), dof=0,
             cam=static(0, -600, 1.0),
             items=[P("baby", 0, -640, 2.6, color="#ffd6d6")], fx=[dict(kind="confetti", t0=0, n=40)],
             ui=[tag("FÉLICITATIONS…", t0=.05, y=300, size=70)], sfx=[sfx("sparkle", 0, -22)]),
        dict(cut="perdre", set=insert("#ffe0e0", "#ffc9c9"), dof=0,
             cam=static(0, -560, 1.0),
             items=[P("gift", -230, -360, 1.6, color="#4fa3e0"),
                    P("gift", 230, -360, 1.6, color="#58b368", ribbon="#ff7a6b", keys=[dict(t=0, x=230, y=-360, alpha=1), dict(t="@moitié", x=230, y=-360, alpha=1), dict(t="@moitié+.35", x=420, y=-700, alpha=0, ease="in")])],
             ui=[tag("- 50 %", t0="@moitié", y=1380, size=110, tilt=-4)], sfx=[sfx("whoosh", "@moitié", -22)]),
        dict(cut="avant", set=insert("#fff3c4", "#ffe58f"), dof=0,
             cam=static(0, -560, 1.0, 1.08),
             items=[P("baby", -60, -780, 1.8, cry=True, color="#ffd6d6"), P("cake", 120, -250, 1.1, text="1", candles=True)],
             ui=[tag("1ÈRE BOUGIE", t0="@bougie", y=1400, size=70)]),
    ])

    # 3 À la maternelle, les autres enfants fêtent leur anniversaire en classe.
    S.append([
        dict(set=PARTY,
             cam=[dict(t=0, x=0, y=-640, z=.8), dict(t="@end", x=0, y=-620, z=.88)],
             items=[A("k1", 0, 40, 1.25, track=[dict(t=0, expr="joy"), dict(t=0, act="armsUp")]),
                    A("k2", -430, 40, 1.25, track=[dict(t=0, expr="laugh"), dict(t=0, act="clap")]),
                    A("k3", 430, 40, 1.25, track=[dict(t=0, expr="joy"), dict(t=0, act="dance")])] + party_props(0, "5"),
             ui=[tag("MATERNELLE", t0=.05, y=230, size=80)], fx=[dict(kind="confetti", t0="@fêtent", n=40)], sfx=[sfx("pop", .05, -20)]),
    ])

    # 4 Ils arrivent avec des gâteaux, des bonbons et des ballons.
    S.append([
        dict(set=PARTY,
             cam=push("full", 0, 60, 1.25, amt=1.05, kid=True, zk=.8),
             items=[A("k4", -900, 60, 1.25, holdR=dict(name="cake", s=.45, dx=-50, dy=-10, text="5"),
                      track=[dict(t=0, expr="joy"), dict(t=0, act="holdFront", y=-290, w=60), dict(t=0, to=-220, dur=1.0, gait="walk")]),
                    A("k1", 900, 60, 1.25, track=[dict(t=0, expr="joy"), dict(t=0, to=260, dur=1.0, gait="walk"), dict(t="@ballons", act="armsUp")])],
             sfx=[sfx("steps", 0, -28)]),
        dict(cut="bonbons", set=insert("#fff3c4", "#ffe58f"), dof=0,
             cam=static(0, -560, 1.0),
             items=[P("chocoBox", -160, -380, 2.6, pop=0), P("balloons", 280, -120, 1.2, pop="@ballons")],
             sfx=[sfx("pop", 0, -22), sfx("pop", "@ballons", -22)]),
    ])

    # 5 Toi, ton anniversaire tombe pendant les vacances.
    S.append([
        dict(set=dict(name="xmas", tree=False, fireX=900), dof=4,
             cam=push("full", -500, 60, 1.25, amt=1.06, kid=True, zk=.85),
             items=[A("toi_kid", -560, 60, 1.25, track=[dict(t=0, expr="sad", look=-.6), dict(t="@vacances", sym="sweat")]),
                    P("calendar", -250, -700, .5, z=5, top="DÉC.", day="23", color="#3e9c4c")],
             ui=[tag("VACANCES", t0="@vacances", y=230, size=86)], fx=[SNOW]),
    ])

    # 6 La maîtresse te promet qu'on fêtera ça après Noël.
    S.append([
        dict(set=dict(name="kinder", board="Vacances !"), dof=5,
             cam=push("med", 300, 60, 1.25, amt=1.08),
             items=[A("maitresse", 300, 60, 1.25, track=[dict(t=0, expr="joy", look=-.5), dict(t=0, act="wave", side="R"), dict(t="@promet", talk=1.8)])],
             ui=[bubble("On fêtera ça\naprès Noël !", "@promet", 520, 460, 58)]),
    ])

    # 7 Mais quand tout le monde revient, personne ne s'en souvient.
    S.append([
        dict(set=dict(name="kinder", board="Janvier"),
             cam=[dict(t=0, x=0, y=-640, z=.82), dict(t="@end", x=0, y=-640, z=.86)],
             items=[A("k1", -1000, 60, 1.25, track=[dict(t=0, expr="joy"), dict(t=0, to=-450, dur=1.0, gait="run")]),
                    A("k2", 1000, 60, 1.25, track=[dict(t=0, expr="happy"), dict(t=0, to=450, dur=1.0, gait="run")]),
                    A("toi_kid", 0, 60, 1.25, track=[dict(t=0, expr="joy"), dict(t=0, act="armsUp")])],
             ui=[tag("JANVIER", t0=.05, y=230, size=86)]),
        dict(cut="personne", set=dict(name="kinder", board="Janvier"),
             cam=push("full", 0, 60, 1.25, amt=1.06, kid=True, zk=.8),
             items=[A("k1", -420, 60, 1.25, track=[dict(t=0, expr="laugh", look=-.8), dict(t=0, act="talk")]),
                    A("k2", 420, 60, 1.25, track=[dict(t=0, expr="happy", look=.8), dict(t=0, act="talk", side="L")]),
                    A("toi_kid", 0, 60, 1.25, track=[dict(t=0, expr="sad"), dict(t=0, act="raiseHand", side="L"), dict(t="@souvient", sym="?")])],
             ui=[tag("PERSONNE…", t0="@personne", y=300, size=80, tilt=-4)]),
    ])

    # 8 À l'école primaire, tu ouvres tes cadeaux.
    S.append([
        dict(set=XMAS,
             cam=push("full", 0, 60, 1.25, amt=1.06, kid=True, zk=.85),
             items=[A("toi_kid", 0, 60, 1.25, sit=1, track=[dict(t=0, expr="joy"), dict(t="@ouvres", act="tear")]),
                    P("gift", -300, 60, 1.0, color="#4fa3e0", z=200), P("gift", 300, 60, .8, color="#a77bd8", ribbon="#ffd23f", z=200)],
             ui=[tag("PRIMAIRE", t0=.05, y=230, size=86)], sfx=[sfx("pop", .05, -20)]),
    ])

    # 9 Un paquet contient un jouet.
    S.append([
        dict(set=insert("#d6ecff", "#c0e1ff"), dof=0,
             cam=static(0, -560, 1.0),
             items=[P("gift", 0, -200, 1.8, color="#4fa3e0", keys=[dict(t=0, x=0, y=-200, alpha=1), dict(t="@jouet-.2", x=0, y=-200, alpha=1), dict(t="@jouet", x=0, y=200, alpha=0)]),
                    P("toy", 0, -260, 2.2, pop="@jouet")],
             ui=[tag("UN JOUET !", t0="@jouet", y=300, size=80)], sfx=[sfx("pop", "@jouet", -18)]),
    ])

    # 10 L'autre aussi.
    S.append([
        dict(set=insert("#e8dcff", "#d9c8ff"), dof=0,
             cam=static(0, -560, 1.0),
             items=[P("toy", 0, -260, 2.2, color="#e8433b", pop=0)],
             ui=[tag("AUSSI !", t0=0, y=300, size=86)], sfx=[sfx("pop", 0, -18)]),
    ])

    # 11 Puis ta mère arrive avec un troisième paquet.
    S.append([
        dict(set=XMAS,
             cam=push("full", 100, 60, 1.15, amt=1.05, zk=.8),
             items=[A("maman", 900, 60, 1.15, holdR=dict(name="gift", s=.9, dx=-50, dy=40, color="#58b368", ribbon="#e8433b"),
                      track=[dict(t=0, expr="joy", look=-.6), dict(t=0, act="holdFront", y=-290, w=70), dict(t=0, to=300, dur=1.0, gait="walk")]),
                    A("toi_kid", -250, 60, 1.25, sit=1, track=[dict(t=0, expr="surprise", look=.7)])],
             ui=[tag("3E PAQUET", t0="@troisième", y=230, size=72)], sfx=[sfx("pop", "@troisième", -20)]),
    ])

    # 12 Tu souris.
    S.append([
        dict(set=XMAS, dof=8,
             cam=push("cu", 0, 60, 1.25, amt=1.1, kid=True, sit=True),
             items=[A("toi_kid", 0, 60, 1.25, sit=1, track=[dict(t=0, expr="joy"), dict(t=0, sym="stars")])]),
    ])

    # 13 Tu l'ouvres.
    S.append([
        dict(set=XMAS, dof=6,
             cam=push("med", 0, 60, 1.25, amt=1.1, kid=True, sit=True),
             items=[A("toi_kid", 0, 60, 1.25, sit=1, track=[dict(t=0, expr="joy"), dict(t=0, act="tear", at=.1)])],
             sfx=[sfx("whoosh", .1, -24)]),
    ])

    # 14 C'est un seul cadeau avec une étiquette : « Joyeux anniversaire et joyeux Noël ».
    S.append([
        dict(set=insert("#e8f5e9", "#cfeacf"), dof=0,
             cam=[dict(t=0, x=-20, y=-560, z=1.0), dict(t="@étiquette", x=-20, y=-560, z=1.06, ease="inout"), dict(t="@end", x=-20, y=-560, z=1.1)],
             items=[P("giftTag", -260, -420, 1.1, text="Joyeux anniversaire\n& joyeux Noël", ts=34, color="#58b368")],
             ui=[tag("UN SEUL CADEAU", t0="@seul", y=230, size=72)], sfx=[sfx("pop", "@seul", -20)]),
    ])

    # 15 Tu comprends que ton budget vient d'être fusionné.
    S.append([
        dict(set=XMAS, dof=8,
             cam=push("cu", 0, 60, 1.25, amt=1.12, kid=True, sit=True),
             punch=[dict(t="@fusionné", amt=.1)],
             items=[A("toi_kid", 0, 60, 1.25, sit=1, track=[dict(t=0, expr="annoyed"), dict(t="@fusionné", sym="anger")])],
             ui=[tag("🎂 + 🎄 = 1", t0="@budget", y=300, size=70), tag("FUSIONNÉ", t0="@fusionné", y=420, size=96, tilt=-5)],
             sfx=[sfx("boom", "@fusionné", -22)]),
    ])

    # 16 Au collège, tu fais du sport avec ta classe.
    S.append([
        dict(set=dict(name="field"),
             cam=[dict(t=0, x=0, y=-640, z=.8), dict(t="@end", x=0, y=-640, z=.86)],
             items=[A("big1", -500, 70, 1.25, track=[dict(t=0, expr="joy"), dict(t=0, act="armsUp")]),
                    A("toi_small", 0, 70, 1.25, track=[dict(t=0, expr="happy"), dict(t=0, hop=30)]),
                    A("big2", 500, 70, 1.25, track=[dict(t=0, expr="determined"), dict(t=0, act="hips")])],
             ui=[tag("COLLÈGE", t0=.05, y=230, size=86)], sfx=[sfx("pop", .05, -20)]),
    ])

    # 17 Tu es souvent plus jeune que les autres élèves de ton niveau.
    S.append([
        dict(set=dict(name="field"), dof=3,
             cam=push("full", 0, 70, 1.25, amt=1.06, kid=True, tall=1.3, zk=.85),
             items=[A("big1", -330, 70, 1.25, track=[dict(t=0, expr="smug", look=.6)]),
                    A("toi_small", 0, 70, 1.25, track=[dict(t=0, expr="worried"), dict(t="@jeune", sym="sweat")]),
                    A("big2", 330, 70, 1.25, track=[dict(t=0, expr="smug", look=-.6)])],
             ui=[tag("PLUS JEUNE", t0="@jeune", y=230, size=80), UI("arrow", t0="@jeune", x=540, y=640, dir=90, len=120)]),
    ])

    # 18 Certains ont presque un an de plus que toi.
    S.append([
        dict(set=dict(name="field"), dof=4,
             cam=push("full", -150, 70, 1.25, amt=1.06, kid=True, tall=1.3, zk=.85),
             items=[A("big1", -330, 70, 1.25, track=[dict(t=0, expr="proud"), dict(t=0, act="proud")]),
                    A("toi_small", 60, 70, 1.25, track=[dict(t=0, expr="sad", look=-.6, lookY=-.4)])],
             ui=[tag("+ 1 AN", t0="@an", x=330, y=420, size=96, tilt=-5)], sfx=[sfx("pop", "@an", -20)]),
    ])

    # 19 Pourtant, le professeur compare vos performances comme si vous aviez exactement le même âge.
    S.append([
        dict(set=dict(name="field"), dof=5,
             cam=push("med", 0, 60, 1.15, amt=1.08),
             items=[A("coach", 0, 60, 1.15, holdR=dict(name="stopwatch", s=.6, pk=dict(a=[[0, 0], [3, 3]])), track=[dict(t=0, expr="focus"), dict(t=0, act="show", side="R")])]),
        dict(cut="comme", set=dict(name="field"),
             cam=[dict(t=0, x=-300, y=-600, z=.82), dict(t="@end", x=300, y=-600, z=.82, ease="linear")],
             items=[A("big1", -900, 70, 1.25, track=[dict(t=0, expr="joy"), dict(t=0, to=900, dur=2.0, gait="run")]),
                    A("toi_small", -900, 120, 1.25, track=[dict(t=0, expr="pain"), dict(t=0, to=100, dur=2.4, gait="run"), dict(t=.3, sym="sweat", symDur=2)])],
             ui=[tag("MÊME ÂGE ?", t0="@âge", y=230, size=80)]),
    ])

    # 20 Et ce phénomène a même un nom : l'effet d'âge relatif.
    S.append([
        dict(set=dict(name="plain", color="#2a3a6e", rays="#ffffff"), dof=0,
             cam=static(0, -560, 1.0),
             ui=[tag("L'EFFET", t0="@effet", y=760, size=100), tag("D'ÂGE RELATIF", t0="@relatif-.3", y=920, size=90, tilt=-3)],
             sfx=[sfx("boom", "@effet", -22)]),
    ])

    # 21 Dans certains sports, les enfants nés en début d'année sont davantage sélectionnés que ceux nés en fin d'année,
    #    car ils peuvent avoir quelques mois de développement d'avance au moment des sélections.
    S.append([
        dict(set=dict(name="plain", color="#14183a", dots="#262c5e"), dof=0,
             cam=static(0, -560, 1.0),
             items=[P("barChart", 0, -340, 1.0, hl=0, color="#58b368", pk=dict(k=[[0, 0], ["@sélectionnés", 1, "out"]]))],
             ui=[tag("DÉBUT D'ANNÉE", t0="@début", x=330, y=420, size=60, tilt=-4), tag("SÉLECTIONNÉS", t0="@sélectionnés", y=1400, size=72)],
             sfx=[sfx("pop", "@début", -22)]),
        dict(cut="ceux", set=dict(name="plain", color="#14183a", dots="#262c5e"), dof=0,
             cam=static(0, -560, 1.0),
             items=[P("barChart", 0, -340, 1.0, hl=11, color="#58b368")],
             ui=[tag("FIN D'ANNÉE", t0="@fin", x=760, y=620, size=60, tilt=4), UI("arrow", t0="@fin", x=860, y=780, dir=90, len=100)],
             sfx=[sfx("pop", "@fin", -22)]),
        dict(cut="car", set=dict(name="field"),
             cam=push("full", 0, 70, 1.25, amt=1.05, kid=True, tall=1.3, zk=.72),
             items=[A("big1", -300, 70, 1.25, track=[dict(t=0, expr="proud"), dict(t="@sélections", act="cheer")]),
                    A("toi_small", 0, 70, 1.25, track=[dict(t=0, expr="worried"), dict(t="@sélections", expr="sad")]),
                    A("coach", 420, 60, 1.15, track=[dict(t=0, expr="focus", look=-.7), dict(t="@sélections", act="point", side="R")])],
             ui=[tag("JANVIER", t0="@mois", x=200, y=300, size=56, tilt=-4), tag("DÉCEMBRE", t0="@mois+.3", x=560, y=560, size=50, tilt=4)],
             sfx=[sfx("pop", "@sélections", -20)]),
    ])

    # 22 Au lycée, tu veux organiser ton anniversaire.
    S.append([
        dict(set=dict(name="office", wall="#e8e4f7"),
             cam=push("full", 0, 60, 1.15, amt=1.06, zk=.88),
             items=[A("toi", 0, 60, 1.15, sit=1, track=[dict(t=0, expr="joy"), dict(t=0, act="write", side="R")]),
                    P("officeDesk", 0, 150, 1.15, z=400), P("envelope", -150, -60, .7, z=405), P("envelope", 140, -60, .7, z=405, rot=8)],
             ui=[tag("LYCÉE", t0=.05, y=230, size=90)], sfx=[sfx("pop", .05, -20)]),
    ])

    # 23 Tu envoies les invitations.
    S.append([
        dict(set=insert("#d6ecff", "#c0e1ff"), dof=0,
             cam=static(0, -560, 1.0),
             items=[P("envelope", 0, -560, 1.4, keys=[dict(t=0, x=0, y=-560, rot=0), dict(t="@invitations", x=0, y=-560, rot=0), dict(t="@invitations+.6", x=900, y=-1300, rot=30, ease="in")]),
                    P("envelope", -200, -360, 1.2, rot=-10, keys=[dict(t=0, x=-200, y=-360, rot=-10), dict(t="@invitations+.1", x=-200, y=-360, rot=-10), dict(t="@invitations+.7", x=-900, y=-1300, rot=-40, ease="in")]),
                    P("envelope", 220, -300, 1.2, rot=10, keys=[dict(t=0, x=220, y=-300, rot=10), dict(t="@invitations+.2", x=220, y=-300, rot=10), dict(t="@invitations+.8", x=300, y=-1500, rot=20, ease="in")])],
             sfx=[sfx("whoosh", "@invitations", -22)]),
    ])

    # 24 Mais trois amis partent en vacances, deux sont chez leurs grands-parents et les autres préparent Noël.
    S.append([
        dict(set=dict(name="airport"),
             cam=push("full", 0, 60, 1.15, amt=1.05, zk=.78),
             items=[A("t1", -380, 60, 1.15, track=[dict(t=0, expr="joy"), dict(t=0, act="wave", side="R")]),
                    A("t2", 0, 60, 1.15, track=[dict(t=0, expr="joy"), dict(t=0, act="wave", side="L")]),
                    A("t3", 380, 60, 1.15, track=[dict(t=0, expr="laugh"), dict(t=0, act="armsUp")])],
             ui=[tag("3 EN VACANCES", t0="@trois", y=230, size=72)], sfx=[sfx("pop", "@trois", -20)]),
        dict(cut="deux", set=XMAS,
             cam=push("full", 0, 60, 1.15, amt=1.05, zk=.78),
             items=[A("t4", -260, 60, 1.15, track=[dict(t=0, expr="happy"), dict(t=0, act="hug")]),
                    A("mamie", 260, 60, 1.1, track=[dict(t=0, expr="joy"), dict(t=0, act="hug")])],
             ui=[tag("2 CHEZ PAPI-MAMIE", t0="@deux", y=230, size=62)], sfx=[sfx("pop", "@deux", -20)]),
        dict(cut="autres", set=XMAS,
             cam=push("full", -500, 60, 1.15, amt=1.05, zk=.78),
             items=[A("t5", -300, 60, 1.15, track=[dict(t=0, expr="joy"), dict(t=0, act="reach", side="L", x=220, y=-520)]),
                    A("t2", -900, 60, 1.15, track=[dict(t=0, expr="happy"), dict(t=0, act="holdUp", side="R")])],
             ui=[tag("LES AUTRES : NOËL", t0="@Noël-.3", y=230, size=62)], fx=[SNOW], sfx=[sfx("pop", "@Noël-.3", -20)]),
    ])

    # 25 Finalement, tu souffles tes bougies avec tes parents et une boîte de chocolats.
    S.append([
        dict(set=dict(name="kitchen"),
             cam=push("full", 0, 60, 1.15, amt=1.05, zk=.78),
             items=[A("papa", -420, 60, 1.15, sit=1, track=[dict(t=0, expr="happy", look=.6), dict(t="@parents", act="clap")]),
                    A("toi", 0, 60, 1.15, sit=1, track=[dict(t=0, expr="sad"), dict(t="@souffles", act="hands", rx=-60, ry=-260, lx=60, ly=-260)]),
                    A("maman", 420, 60, 1.15, sit=1, track=[dict(t=0, expr="happy", look=-.6), dict(t="@parents", act="clap")]),
                    P("table", 0, 170, 1.0, w=1200, h=240, cloth="#e8433b", z=300), P("cake", -60, -60, .6, z=310, text="16"),
                    P("chocoBox", 260, -60, .8, z=312, pop="@chocolats")],
             sfx=[sfx("pop", "@chocolats", -20)]),
    ])

    # 26 À l'âge adulte, tu demandes à tes collègues de venir fêter ton anniversaire.
    S.append([
        dict(set=dict(name="office"),
             cam=push("full", 0, 60, 1.15, amt=1.05, zk=.78),
             items=[A("toi_adult", -360, 60, 1.15, track=[dict(t=0, expr="joy", look=.7), dict(t=0, act="explain"), dict(t="@demandes", talk=2.0)]),
                    A("collegue", 160, 60, 1.15, track=[dict(t=0, expr="neutral", look=-.7)]),
                    A("collegue2", 480, 60, 1.15, track=[dict(t=0, expr="happy", look=-.7)])],
             ui=[tag("ADULTE", t0=.05, y=230, size=90), bubble("Vous venez fêter\nmon anniv' ?", "@demandes", 300, 460, 48)], sfx=[sfx("pop", .05, -20)]),
    ])

    # 27 Ils te répondent : « On fera ça après les fêtes ! »
    S.append([
        dict(set=dict(name="office"), dof=5,
             cam=push("med", 300, 60, 1.15, amt=1.08, dx=40),
             items=[A("collegue", 160, 60, 1.15, track=[dict(t=0, expr="happy", look=-.5), dict(t=0, act="wave", side="R"), dict(t="@répondent", talk=1.6)]),
                    A("collegue2", 480, 60, 1.15, track=[dict(t=0, expr="joy", look=-.5), dict(t=0, act="talk", side="L")])],
             ui=[bubble("On fera ça\naprès les fêtes !", "@répondent", 540, 430, 56)]),
    ])

    # 28 Tu attends janvier.   29 Puis février.   30 Puis mars.
    for mon, word, col in [("JANV.", "@janvier", "#4fa3e0"), ("FÉV.", "@février", "#a77bd8"), ("MARS", "@mars", "#58b368")]:
        S.append([
            dict(set=insert("#e6ecf7", "#d3ddf0"), dof=0,
                 cam=static(0, -560, 1.0, 1.1),
                 items=[P("calendar", 0, -620, 1.8, top=mon, day="?", color=col, pop=0),
                        A("toi_adult", 330, 60, .9, z=500, track=[dict(t=0, expr="sleepy"), dict(t=0, act="crossArms"), dict(t=.1, sym="zzz")])],
                 sfx=[sfx("pop", 0, -20)]),
        ])

    # 31 Ton anniversaire est devenu un événement reporté sans date officielle.
    S.append([
        dict(set=insert("#ffe0e0", "#ffc9c9"), dof=0,
             cam=static(0, -560, 1.0),
             items=[P("paper", 0, -640, 2.2, content="lines", title="MON ANNIVERSAIRE", stamp="REPORTÉ", stampSize=40, pk=dict(stampK=[[0, 0], ["@reporté", 0], ["@reporté+.15", 1, "out"]]))],
             ui=[tag("SANS DATE", t0="@date", y=1400, size=80, tilt=-3)], shake=[dict(t="@reporté", dur=.25, amp=14)], sfx=[sfx("boom", "@reporté", -22)]),
    ])

    # 32 Et le pire, c'est que chaque année, tu dois encore partager ton gâteau avec le Père Noël.
    S.append([
        dict(set=XMAS,
             cam=push("full", 0, 60, 1.15, amt=1.05, zk=.78),
             items=[A("toi_adult", -330, 60, 1.15, sit=1, track=[dict(t=0, expr="annoyed", look=.6)]),
                    A("pere_noel", 330, 60, 1.2, sit=1, track=[dict(t=0, expr="joy", look=-.5), dict(t="@partager", act="eat", side="R")], holdR=dict(name="spoon")),
                    P("table", 0, 170, 1.0, w=1100, h=240, cloth="#3e9c4c", z=300), P("cake", 0, -60, .6, z=310, text="23/12")],
             ui=[tag("LE PIRE", t0=.05, y=230, size=86)], fx=[SNOW], sfx=[sfx("boom", .05, -24)]),
        dict(cut="Père", set=XMAS, dof=7,
             cam=push("med", 330, 60, 1.2, amt=1.1),
             items=[A("pere_noel", 330, 60, 1.2, track=[dict(t=0, expr="laugh"), dict(t=0, act="laugh")])],
             ui=[bubble("Ho ho ho !", 0, 560, 460, 66)], sfx=[sfx("pop", 0, -20)]),
    ])

    # 33 Même lui a droit à une fête séparée !
    S.append([
        dict(set=dict(name="xmas", treeX=0), dof=0,
             cam=push("full", 0, 60, 1.2, amt=1.05, zk=.75),
             items=[A("pere_noel", 0, 60, 1.2, track=[dict(t=0, expr="joy"), dict(t=0, act="cheer")]),
                    P("balloons", -500, -40, 1.0, z=5), P("balloons", 500, -40, 1.0, z=5, colors=["#ffd23f", "#3e9c4c", "#e8433b"]),
                    A("toi_adult", 820, 60, 1.15, track=[dict(t=0, expr="annoyed", look=-.8), dict(t=0, act="crossArms")])],
             ui=[tag("FÊTE SÉPARÉE", t0="@séparée", y=230, size=80)], fx=[dict(kind="confetti", t0=0, n=50), SNOW], sfx=[sfx("sparkle", 0, -20)]),
    ])

    # 34 Et toi, t'es né en décembre ou tu as eu droit à un anniversaire tranquille ?
    S.append([
        dict(set=dict(name="plain", color=TEAL, dots="#46c4aa"), dof=0,
             cam=push("med", 0, 60, 1.15, amt=1.06),
             items=[A("toi_adult", 0, 60, 1.15, track=[dict(t=0, expr="happy"), dict(t=0, talk=.6), dict(t="@décembre", act="raiseHand", side="L", expr="joy"),
                                                         dict(t="@tranquille", act="raiseHand", side="R", expr="surprise")])],
             ui=[tag("ET TOI ?", t0=.05, y=230, size=90), tag("DÉCEMBRE ?", t0="@décembre", x=800, y=420, size=56, tilt=6), tag("TRANQUILLE ?", t0="@tranquille", x=280, y=420, size=56, tilt=-6)],
             fx=[SNOW], sfx=[sfx("pop", .05, -18), sfx("pop", "@décembre", -18), sfx("pop", "@tranquille", -18)]),
    ])
    return S
