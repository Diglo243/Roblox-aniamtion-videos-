"""« Pourquoi c'est horrible d'être né un 29 février ? » — shot list, cued on the spoken words.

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
    MAT = dict(name="kinder", board="Anniversaires")
    PARTY = dict(name="kinder", board="Joyeux anniv !")

    # 0 Pourquoi c'est horrible d'être né un 29 février ?
    S.append([
        dict(set=dict(name="kitchen"), dof=6,
             cam=push("med", 0, 60, 1.15, amt=1.1, dy=60),
             punch=[dict(t="@horrible", amt=.1)],
             items=[A("toi_adult", 0, 60, 1.15, track=[dict(t=0, expr="sad"), dict(t="@horrible", expr="cry"), dict(t=0, act="shrug")]),
                    P("table", 0, 150, 1.0, w=700, h=240, cloth="#ffb3c1", z=300), P("cake", 0, -90, .8, z=310, text="4 ANS")],
             sfx=[sfx("pop", "@horrible", -20)]),
        dict(cut="29", set=insert("#ffe0e8", "#ffc9d6"), dof=0,
             cam=static(0, -600, 1.0),
             items=[P("febCal", 0, -800, 1.05)],
             ui=[UI("circle", t0="@février", x=540, y=1010, rx=110, ry=90), tag("29 FÉVRIER", t0=0, y=230, size=84)],
             sfx=[sfx("pop", 0, -18)]),
    ])

    # 1 Tu viens au monde le 29 février.
    S.append([
        dict(set=dict(name="hospital"),
             cam=push("full", 0, 60, 1.15, amt=1.06, zk=.8),
             items=[A("papa", -280, 60, 1.15, track=[dict(t=0, expr="joy", look=.6), dict(t="@monde", act="cheer")]),
                    A("maman", 230, 60, 1.15, holdR=dict(name="baby", s=.8, dx=60, dy=40), track=[dict(t=0, expr="love", lookY=.3, look=-.3), dict(t=0, act="holdFront", y=-300, w=70)])],
             ui=[tag("29 FÉVRIER", t0="@29", y=230, size=84)], fx=[dict(kind="hearts", t0="@monde")], sfx=[sfx("sparkle", "@monde", -22)]),
    ])

    # 2 Dès ta naissance, ton anniversaire pose déjà problème.
    S.append([
        dict(set=insert("#e3f4f8", "#cfeaf2"), dof=0,
             cam=static(0, -600, 1.0),
             items=[P("baby", 0, -640, 2.6)], fx=[dict(kind="hearts", t0=0)]),
        dict(cut="pose", set=dict(name="hospital"), dof=6,
             cam=push("med", -200, 60, 1.15, amt=1.1),
             items=[A("papa", -200, 60, 1.15, holdL=dict(name="calendar", s=.45, top="FÉV.", day="28"), track=[dict(t=0, expr="confused"), dict(t=0, act="show", side="L"), dict(t="@problème", sym="?")])],
             ui=[tag("PROBLÈME", t0="@problème", y=300, size=80, tilt=-4)], sfx=[sfx("pop", "@problème", -20)]),
    ])

    # 3 Les autres enfants soufflent leurs bougies chaque année.
    S.append([
        dict(set=PARTY,
             cam=[dict(t=0, x=0, y=-620, z=.85), dict(t="@end", x=0, y=-600, z=.92)],
             items=[A("k1", 0, 40, 1.25, track=[dict(t=0, expr="joy"), dict(t="@soufflent", act="hands", rx=-60, ry=-260, lx=60, ly=-260), dict(t="@soufflent", expr="surprise")]),
                    A("k2", -420, 40, 1.25, track=[dict(t=0, expr="joy"), dict(t=0, act="clap")]),
                    A("k3", 420, 40, 1.25, track=[dict(t=0, expr="laugh"), dict(t="@chaque", act="cheer")])] + party_props(0, "6"),
             ui=[tag("CHAQUE ANNÉE", t0="@chaque", y=230, size=72)], fx=[dict(kind="confetti", t0="@chaque", n=40)], sfx=[sfx("sparkle", "@chaque", -22)]),
    ])

    # 4 Toi, tu dois attendre que le calendrier veuille bien te donner une date.
    S.append([
        dict(set=dict(name="kitchen"), dof=5,
             cam=push("full", 0, 60, 1.25, amt=1.08, kid=True, zk=.9),
             items=[A("toi_kid", 0, 60, 1.25, sit=1, track=[dict(t=0, expr="sleepy"), dict(t=0, act="crossArms"), dict(t=.3, sym="zzz", symDur=2)]),
                    P("calendar", 200, -640, .55, z=5, top="FÉV.", day="28")],
             ui=[tag("ATTENDRE…", t0="@attendre", y=230, size=72)]),
        dict(cut="calendrier", set=insert("#e6ecf7", "#d3ddf0"), dof=0,
             cam=static(0, -600, 1.0),
             items=[P("febCal", 0, -700, .95)],
             ui=[tag("2025 : NON", t0="@veuille", x=290, y=1300, size=52, tilt=-4), tag("2026 : NON", t0="@bien", x=780, y=1300, size=52, tilt=4),
                 tag("2027 : NON", t0="@donner", x=290, y=1420, size=52, tilt=3), tag("2028 : OUI !", t0="@date", x=780, y=1420, size=56, tilt=-3)],
             sfx=[sfx("pop", "@veuille", -24), sfx("pop", "@bien", -24), sfx("pop", "@donner", -24), sfx("sparkle", "@date", -22)]),
    ])

    # 5 À la maternelle, la maîtresse demande à chacun sa date d'anniversaire.
    S.append([
        dict(set=MAT,
             cam=[dict(t=0, x=0, y=-640, z=.8), dict(t="@end", x=60, y=-640, z=.86)],
             items=[A("maitresse", 330, 60, 1.25, holdR=dict(name="namelist", s=.36, title="ANNIVERSAIRES", names=["Léa  12/05", "Tom  03/06", "Inès  21/10", "Toi  ?"], dy=70),
                      track=[dict(t=0, expr="happy"), dict(t=0, act="hand", side="R", x=-200, y=-300), dict(t="@demande", talk=1.6)])] +
                   kids_row(["k1", "toi_kid", "k2"], [-620, -260, 100], look=.6),
             ui=[tag("MATERNELLE", t0=.05, y=230, size=80)], sfx=[sfx("pop", .05, -20)]),
    ])

    # 6 Les autres répondent tranquillement.
    S.append([
        dict(set=MAT,
             cam=push("full", -260, 90, 1.25, amt=1.05, kid=True, sit=True, zk=.85),
             items=kids_row(["k1", "k2"], [-520, 0], extra={"k1": [dict(t=0, expr="happy"), dict(t=0, act="raiseHand", side="L"), dict(t=0, talk=.7)],
                                                        "k2": [dict(t=0, expr="joy"), dict(t="@tranquillement", act="raiseHand", side="R"), dict(t="@tranquillement", talk=.7)]}),
             ui=[bubble("12 mai !", 0, 260, 520, 52), bubble("3 juin !", "@tranquillement", 800, 600, 52)]),
    ])

    # 7 Puis vient ton tour.
    S.append([
        dict(set=MAT, dof=8,
             cam=push("med", 0, 90, 1.25, amt=1.15, sit=True, **KID),
             items=[A("toi_kid", 0, 90, 1.25, sit=1, track=[dict(t=0, expr="surprise"), dict(t=0, sym="!")]), P("desk", 0, 150, 1.05, z=300)],
             sfx=[sfx("pop", 0, -20)]),
    ])

    # 8 Tu dis « 29 février ».
    S.append([
        dict(set=MAT, dof=6,
             cam=push("med", 0, 90, 1.25, amt=1.08, sit=True, **KID),
             items=[A("toi_kid", 0, 90, 1.25, sit=1, track=[dict(t=0, expr="proud"), dict(t=0, act="raiseHand", side="L"), dict(t="@29", talk=1.0)]), P("desk", 0, 150, 1.05, z=300)],
             ui=[bubble("29 février !", "@29", 560, 460, 62)]),
    ])

    # 9 Elle regarde le calendrier, puis toi.
    S.append([
        dict(set=MAT,
             cam=push("full", 500, 60, 1.25, amt=1.05, zk=.8),
             items=[A("maitresse", 330, 60, 1.25, track=[dict(t=0, expr="confused", look=.8), dict(t="@calendrier", lookY=-.3)]),
                    P("febCal", 700, -760, .5, z=5)]),
        dict(cut="puis", set=MAT, dof=8,
             cam=push("cu", 330, 60, 1.25, amt=1.15),
             items=[A("maitresse", 330, 60, 1.25, track=[dict(t=0, expr="annoyed", look=.6), dict(t="@toi", look=-.8, expr="confused")])]),
    ])

    # 10 « Mais cette date n'existe pas cette année ! »
    S.append([
        dict(set=MAT, dof=5,
             cam=push("med", 330, 60, 1.25, amt=1.1),
             punch=[dict(t="@existe", amt=.1)],
             items=[A("maitresse", 330, 60, 1.25, track=[dict(t=0, expr="shock"), dict(t=0, act="shock"), dict(t=0, talk=1.6)])],
             ui=[bubble("Cette date n'existe pas\ncette année !", 0, 540, 460, 50), tag("N'EXISTE PAS", t0="@existe", y=230, size=72)],
             sfx=[sfx("boom", "@existe", -24)]),
    ])

    # 11 Félicitations, tu viens de commencer ta vie en étant administrativement invisible.
    S.append([
        dict(set=MAT,
             cam=push("full", -100, 90, 1.25, amt=1.05, kid=True, sit=True, zk=.82),
             items=kids_row(["toi_kid", "k1"], [-260, 200], extra={"toi_kid": [dict(t=0, expr="joy"), dict(t=0, act="cheer")], "k1": [dict(t=0, look=-.6, expr="confused")]}),
             fx=[dict(kind="confetti", t0=0, n=40)], ui=[tag("FÉLICITATIONS…", t0=0, y=230, size=66)], sfx=[sfx("sparkle", 0, -24)]),
        dict(cut="administrativement", set=MAT, dof=4,
             cam=push("full", -100, 90, 1.25, amt=1.08, kid=True, sit=True, zk=.82),
             items=kids_row(["toi_kid", "k1"], [-260, 200], extra={"toi_kid": [dict(t=0, expr="sad"), dict(t="@invisible", alpha=.22)], "k1": [dict(t=0, look=-.6, expr="confused"), dict(t="@invisible", sym="?")]}),
             ui=[tag("INVISIBLE", t0="@invisible", y=230, size=90)], sfx=[sfx("whoosh", "@invisible", -22)]),
    ])

    # 12 À l'école primaire, tes copains fêtent leurs anniversaires avec des gâteaux, des ballons et des cadeaux.
    S.append([
        dict(set=PARTY,
             cam=[dict(t=0, x=0, y=-640, z=.8), dict(t="@end", x=0, y=-620, z=.86)],
             items=[A("k2", 0, 40, 1.25, track=[dict(t=0, expr="joy"), dict(t=0, act="armsUp")]),
                    A("k3", -430, 40, 1.25, track=[dict(t=0, expr="laugh"), dict(t=0, act="clap")]),
                    A("k4", 430, 40, 1.25, track=[dict(t=0, expr="joy"), dict(t=0, act="dance")])] + party_props(0, "8"),
             ui=[tag("PRIMAIRE", t0=.05, y=230, size=86)], fx=[dict(kind="confetti", t0="@fêtent", n=40)], sfx=[sfx("pop", .05, -20)]),
        dict(cut="gâteaux", set=insert("#fff3c4", "#ffe58f"), dof=0,
             cam=static(0, -560, 1.0),
             items=[P("cake", -60, -260, 1.4, text="8", pop=0),
                    P("balloons", -330, -480, .8, pop="@ballons", z=-1), P("gift", 300, -230, 1.1, color="#4fa3e0", pop="@cadeaux")],
             sfx=[sfx("pop", 0, -22), sfx("pop", "@ballons", -22), sfx("pop", "@cadeaux", -22)]),
    ])

    # 13 Toi, tu organises ta fête le 28 février ou le 1er mars.
    S.append([
        dict(set=dict(name="kinder", board="?"),
             cam=push("full", 0, 60, 1.25, amt=1.06, kid=True, zk=.8),
             items=[A("toi_kid", 0, 60, 1.25, track=[dict(t=0, expr="confused"), dict(t="@28", look=-.8, act="point", side="R"), dict(t="@mars", look=.8, act="point", side="L"), dict(t="@mars+.6", act="shrug")]),
                    P("calendar", -240, -760, .55, z=5, top="FÉV.", day="28", pop="@28"), P("calendar", 240, -760, .55, z=5, top="MARS", day="1", color="#58b368", pop="@mars")],
             sfx=[sfx("pop", "@28", -20), sfx("pop", "@mars", -20)]),
    ])

    # 14 Et chaque année, quelqu'un te demande si tu as vraiment grandi depuis la dernière fois.
    S.append([
        dict(set=PARTY,
             cam=push("full", 0, 60, 1.25, amt=1.06, kid=True, zk=.82),
             items=[A("toi_kid", -230, 60, 1.25, track=[dict(t=0, expr="annoyed", look=.6), dict(t="@grandi", sym="anger")]),
                    A("k3", 230, 60, 1.25, track=[dict(t=0, expr="smug", look=-.7), dict(t="@demande", act="hand", side="R", x=-260, y=-420, hand="open"), dict(t="@demande", talk=1.6)])],
             ui=[bubble("T'as vraiment grandi\ndepuis la dernière fois ?", "@demande", 560, 470, 46)]),
    ])

    # 15 Au collège, tu annonces que tu as 12 ans.
    COL = dict(name="classroom", board="5e A", wall="#e0ecfa", wainscot="#9dc3e6")
    S.append([
        dict(set=COL,
             cam=push("full", 0, 60, 1.25, amt=1.06, kid=True, tall=1.12, zk=.8),
             items=[A("toi_teen", 0, 60, 1.25, track=[dict(t=0, expr="proud"), dict(t=0, act="hips"), dict(t="@annonces", talk=1.4)]),
                    A("c1", -470, 60, 1.25, track=[dict(t=0, expr="neutral", look=.7)]), A("c2", 470, 60, 1.25, track=[dict(t=0, expr="happy", look=-.7)])],
             ui=[tag("COLLÈGE", t0=.05, y=230, size=86), tag("12 ANS", t0="@12", y=360, size=80, tilt=-4)], sfx=[sfx("pop", .05, -20), sfx("pop", "@12", -20)]),
    ])

    # 16 Un copain te répond : « Attends, mais tu n'as fêté ton anniversaire que trois fois ! »
    S.append([
        dict(set=COL, dof=5,
             cam=push("med", -300, 60, 1.25, amt=1.08, kid=True, tall=1.12),
             items=[A("c1", -300, 60, 1.25, track=[dict(t=0, expr="confused", look=.6), dict(t="@Attends", act="point", side="L"), dict(t="@Attends", talk=2.4), dict(t="@trois", expr="laugh")])],
             ui=[bubble("Attends… t'as fêté\nton anniv' que 3 fois !", "@Attends", 540, 440, 48), tag("3 FOIS", t0="@trois", y=1380, size=86, tilt=-4)],
             sfx=[sfx("pop", "@trois", -20)]),
        dict(cut="trois", set=COL, dof=6,
             cam=push("med", 0, 60, 1.25, amt=1.1, kid=True, tall=1.12),
             items=[A("toi_teen", 0, 60, 1.25, track=[dict(t=0, expr="embarrassed"), dict(t=0, act="shrug"), dict(t=.1, sym="sweat")])],
             ui=[tag("3 FOIS", t0=0, y=300, size=86, tilt=-4)]),
    ])

    # 17 Toute la classe se met à calculer ton âge.
    S.append([
        dict(set=dict(name="classroom", board="12 ÷ 4 = ?", wall="#e0ecfa", wainscot="#9dc3e6"),
             cam=[dict(t=0, x=0, y=-620, z=.82), dict(t="@end", x=0, y=-620, z=.88)],
             items=kids_row(["c1", "c2", "c3"], [-560, 0, 560], extra={n: [dict(t=0, expr="focus"), dict(t=0, act="think", side="R"), dict(t="@calculer", sym="?")] for n in ["c1", "c2", "c3"]}),
             sfx=[sfx("pop", "@calculer", -22)]),
    ])

    # 18 Même ton professeur de maths finit par participer.
    S.append([
        dict(set=dict(name="classroom", board="12 ÷ 4 = 3", wall="#e0ecfa", wainscot="#9dc3e6"),
             cam=push("full", 200, 60, 1.2, amt=1.06, zk=.8),
             items=[A("prof", 360, 60, 1.2, track=[dict(t=0, expr="focus", look=-.6), dict(t=0, act="pointUp", side="R"), dict(t="@participer", expr="joy", sym="idea")])],
             ui=[tag("PROF DE MATHS", t0="@professeur", y=230, size=66)]),
    ])

    # 19 Et pourtant, ce phénomène est très rare.
    S.append([
        dict(set=dict(name="plain", color="#ffcf3a", rays="#ffffff"), dof=0,
             cam=push("med", 0, 60, 1.25, amt=1.08, kid=True, tall=1.12),
             items=[A("toi_teen", 0, 60, 1.25, track=[dict(t=0, expr="neutral"), dict(t="@rare", expr="proud", act="proud", sym="stars")])],
             ui=[tag("TRÈS RARE", t0="@rare", y=260, size=96)], sfx=[sfx("sparkle", "@rare", -20)]),
    ])

    # 20 Il y a environ une chance sur 1 461 de naître un 29 février.
    S.append([
        dict(set=dict(name="plain", color="#2a3a6e", dots="#34467f"), dof=0,
             cam=static(0, -560, 1.0),
             items=[P("peopleGrid", 0, -560, 1.6, highlight=7, hlAt=1.2, hlColor="#2fb59a")],
             ui=[tag("1 CHANCE", t0="@chance", y=330, size=80), tag("SUR 1 461", t0="@461-.4", y=1380, size=96, tilt=-3)],
             sfx=[sfx("pop", "@chance", -20), sfx("boom", "@461-.4", -26)]),
        dict(cut="naître", set=insert("#ffe0e8", "#ffc9d6"), dof=0,
             cam=static(0, -600, 1.0, 1.08),
             items=[P("febCal", 0, -800, 1.05, leap=True)],
             ui=[UI("circle", t0=.1, x=540, y=1010, rx=110, ry=90)], sfx=[sfx("pop", .1, -20)]),
    ])

    # 21 Cette date existe parce que la Terre met environ 365 jours et un quart pour faire le tour du Soleil.
    S.append([
        dict(set=dict(name="plain", color="#14183a", dots="#262c5e"), dof=0,
             cam=static(0, -560, 1.0),
             items=[P("orbit", 0, -620, 1.15, pk=dict(k=[[0, 0], ["@end", 1.25, "linear"]]))],
             ui=[tag("365 JOURS", t0="@365", y=1380, size=84), tag("+ ¼", t0="@quart", x=820, y=1240, size=90, tilt=6)],
             sfx=[sfx("pop", "@365", -20), sfx("pop", "@quart", -20)]),
        dict(cut="pour", set=dict(name="plain", color="#14183a", dots="#262c5e"), dof=0,
             cam=[dict(t=0, x=0, y=-620, z=1.05), dict(t="@end", x=0, y=-620, z=1.18)],
             items=[P("orbit", 0, -620, 1.15, pk=dict(k=[[0, .6], ["@end", 1.0, "linear"]]))],
             ui=[tag("1 TOUR = 1 AN", t0="@tour", y=1400, size=72)]),
    ])

    # 22 Sans les années bissextiles, notre calendrier finirait par se décaler par rapport aux saisons.
    S.append([
        dict(set=insert("#fff3c4", "#ffe58f"), dof=0,
             cam=static(0, -600, 1.0),
             items=[P("febCal", 0, -680, 1.0, leap=True, year="2028")],
             ui=[tag("ANNÉE BISSEXTILE", t0="@bissextiles", y=1380, size=64)], sfx=[sfx("sparkle", "@bissextiles", -22)]),
        dict(cut="notre", set=dict(name="plain", color="#2a3a6e", dots="#34467f"), dof=0,
             cam=static(0, -560, 1.0),
             items=[P("seasons", 0, -520, 1.3, pk=dict(rot=[[0, 0], ["@décaler", 0], ["@saisons.end", 60, "inout"]]))],
             ui=[tag("DÉCALAGE", t0="@décaler", y=1400, size=90, tilt=-4)], sfx=[sfx("whoosh", "@décaler", -22)]),
    ])

    # 23 À l'âge adulte, tu remplis un formulaire sur Internet.
    HOME = dict(name="office", wall="#fbe7b5")
    S.append([
        dict(set=HOME,
             cam=push("full", 0, 60, 1.15, amt=1.06, zk=.88),
             items=[A("toi_adult", 0, 60, 1.15, sit=1, track=[dict(t=0, expr="happy"), dict(t=0, act="typing")]),
                    P("officeDesk", 0, 150, 1.15, z=400), P("laptop", 0, -20, .7, z=405, title="FORMULAIRE", text="Nom ✓\nPrénom ✓")],
             ui=[tag("ADULTE", t0=.05, y=230, size=90)], sfx=[sfx("pop", .05, -20)]),
    ])

    # 24 Tu sélectionnes ton jour de naissance.
    S.append([
        dict(set=insert("#e6ecf7", "#d3ddf0"), dof=0,
             cam=static(0, -560, 1.0),
             items=[P("laptop", 0, -360, 2.0, title="DATE DE NAISSANCE", text="Jour : …\nMois : Février\nAnnée : 2005", ts=32)]),
    ])

    # 25 Tu cherches le 29 février.
    S.append([
        dict(set=HOME, dof=8,
             cam=push("cu", 0, 60, 1.15, amt=1.1, sit=True),
             items=[A("toi_adult", 0, 60, 1.15, sit=1, track=[dict(t=0, expr="focus"), dict(t=0, act="mouse", side="R"), dict(t="@29", sym="?")])],
             ui=[tag("26… 27… 28…", t0=.1, y=300, size=66), tag("29 ?", t0="@29", y=420, size=90, tilt=-5)], sfx=[sfx("pop", "@29", -20)]),
    ])

    # 26 Mais le site refuse ta date parce que l'année n'est pas bissextile.
    S.append([
        dict(set=insert("#ffe0e0", "#ffc9c9"), dof=0,
             cam=static(0, -560, 1.0),
             shake=[dict(t="@refuse", dur=.35, amp=20)],
             items=[P("laptop", 0, -360, 2.0, title="DATE DE NAISSANCE", text="Jour : 29\nMois : Février", ts=34)],
             ui=[tag("DATE INVALIDE", t0="@refuse", y=1080, size=76, tilt=-3, color="#ffffff"), tag("PAS BISSEXTILE", t0="@bissextile", y=1380, size=60)],
             sfx=[sfx("boom", "@refuse", -20)]),
    ])

    # 27 Tu recommences trois fois.
    S.append([
        dict(set=HOME, dof=6,
             cam=push("med", 0, 60, 1.15, amt=1.12, sit=True),
             items=[A("toi_adult", 0, 60, 1.15, sit=1, track=[dict(t=0, expr="furious"), dict(t=0, act="slam", f=2.2), dict(t=.3, sym="anger")]),
                    P("officeDesk", 0, 150, 1.15, z=400), P("laptop", 0, -20, .7, z=405, title="FORMULAIRE", err="INVALIDE")],
             ui=[tag("x1", t0=0, x=200, y=420, size=70), tag("x2", t0="@trois-.3", x=540, y=380, size=76), tag("x3", t0="@fois", x=880, y=420, size=84)],
             sfx=[sfx("pop", 0, -22), sfx("pop", "@trois-.3", -22), sfx("pop", "@fois", -22)]),
    ])

    # 28 Le site finit par te proposer de choisir une autre date.
    S.append([
        dict(set=insert("#e6ecf7", "#d3ddf0"), dof=0,
             cam=static(0, -560, 1.0),
             items=[P("laptop", 0, -360, 2.0, title="SUGGESTION", text="Choisissez :\n28 février\nou 1er mars", ts=34)],
             ui=[tag("UNE AUTRE DATE ?!", t0="@autre", y=1380, size=66)], sfx=[sfx("pop", "@autre", -20)]),
    ])

    # 29 Comme si tu pouvais négocier ta naissance.
    S.append([
        dict(set=HOME, dof=7,
             cam=push("med", 0, 60, 1.15, amt=1.1, sit=True),
             items=[A("toi_adult", 0, 60, 1.15, sit=1, track=[dict(t=0, expr="annoyed"), dict(t=0, act="explain"), dict(t="@négocier", sym="sweat")])],
             ui=[bubble("Allez… on dit le 29 ?", "@négocier", 560, 460, 52)]),
    ])

    # 30 Et quand arrive enfin une année bissextile, tu organises une énorme fête.
    S.append([
        dict(set=insert("#fff3c4", "#ffe58f"), dof=0,
             cam=static(0, -600, 1.0),
             items=[P("febCal", 0, -680, 1.0, leap=True, year="2028")],
             ui=[tag("ENFIN !", t0="@enfin", y=1380, size=100, tilt=-4)], fx=[dict(kind="confetti", t0="@bissextile", n=50)],
             sfx=[sfx("sparkle", "@enfin", -20)]),
        dict(cut="tu", set=PARTY,
             cam=[dict(t=0, x=0, y=-640, z=.8), dict(t="@end", x=0, y=-620, z=.88)],
             items=[A("toi_adult", 0, 40, 1.15, track=[dict(t=0, expr="joy"), dict(t=0, act="cheer")]),
                    A("t1", -430, 40, 1.15, track=[dict(t=0, expr="laugh"), dict(t=0, act="dance")]),
                    A("t2", 430, 40, 1.15, track=[dict(t=0, expr="joy"), dict(t=0, act="armsUp")])] + party_props(0),
             ui=[tag("ÉNORME FÊTE", t0="@énorme", y=230, size=80)], fx=[dict(kind="confetti", t0=0, n=60)], sfx=[sfx("sparkle", "@énorme", -22)]),
    ])

    # 31 Tes amis arrivent avec un gâteau marqué « Joyeux 4 ans ! ».
    S.append([
        dict(set=PARTY,
             cam=push("full", 0, 60, 1.15, amt=1.05, zk=.8),
             items=[A("toi_adult", -320, 60, 1.15, track=[dict(t=0, expr="joy", look=.7)]),
                    A("t1", 900, 60, 1.15, holdR=dict(name="cake", s=.5, dx=-50, dy=-10, text="4"),
                      track=[dict(t=0, expr="joy", look=-.7), dict(t=0, act="holdFront", y=-290, w=60), dict(t=0, to=280, dur=1.0, gait="walk")])]),
        dict(cut="marqué", set=insert("#ffe0e8", "#ffc9d6"), dof=0,
             cam=static(0, -560, 1.0),
             items=[P("cake", 0, -260, 2.4, text="4 ANS")],
             ui=[tag("JOYEUX 4 ANS !", t0="@Joyeux", y=380, size=86, tilt=-4)], sfx=[sfx("pop", "@Joyeux", -18)]),
    ])

    # 32 Tu as 20 ans, mais personne ne semble vouloir le reconnaître.
    S.append([
        dict(set=PARTY, dof=6,
             cam=push("med", 0, 60, 1.15, amt=1.1),
             items=[A("toi_adult", 0, 60, 1.15, track=[dict(t=0, expr="annoyed"), dict(t=0, act="crossArms"), dict(t="@personne", sym="sweat")])],
             ui=[tag("20 ANS", t0="@20", y=300, size=100, tilt=-4)], sfx=[sfx("pop", "@20", -20)]),
        dict(cut="personne", set=PARTY,
             cam=push("full", 0, 60, 1.15, amt=1.05, zk=.8),
             items=[A("toi_adult", 0, 60, 1.15, track=[dict(t=0, expr="annoyed"), dict(t=0, act="crossArms")]),
                    A("t1", -420, 60, 1.15, track=[dict(t=0, expr="laugh", look=.7), dict(t=0, act="laugh")]),
                    A("t2", 420, 60, 1.15, track=[dict(t=0, expr="laugh", look=-.7), dict(t=0, act="point", side="R")])],
             ui=[bubble("Joyeux 4 ans !", 0, 320, 470, 50)]),
    ])

    # 33 Et toi, tu connais quelqu'un qui est né un 29 février ?
    S.append([
        dict(set=dict(name="plain", color=TEAL, dots="#46c4aa"), dof=0,
             cam=push("med", 0, 60, 1.15, amt=1.06),
             items=[A("toi_adult", 0, 60, 1.15, track=[dict(t=0, expr="happy"), dict(t=0, talk=.6), dict(t="@connais", act="point", side="L", look=.3)])],
             ui=[tag("ET TOI ?", t0=.05, y=230, size=90), tag("NÉ UN 29 FÉVRIER ?", t0="@29", y=340, size=56, tilt=-4)],
             sfx=[sfx("pop", .05, -18), sfx("pop", "@29", -18)]),
    ])
    return S
