"""« Pourquoi c'est horrible d'être le petit dernier ? » — shot list, cued on the spoken words.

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




HOME = dict(name="living")
PLAIN = insert


def direction():
    S = []

    # 0 Pourquoi c'est horrible d'être le petit dernier ?
    S.append([
        dict(set=dict(name="plain", color="#ff8a2a", rays="#ffffff"), dof=0,
             cam=push("full", -40, 60, 1.25, amt=1.08, kid=True, tall=1.32, zk=.68),
             punch=[dict(t="@dernier", amt=.12)],
             items=[A("leo", -380, 60, 1.25, track=[dict(t=0, expr="smug"), dict(t=0, act="crossArms")]),
                    A("emma", -60, 60, 1.25, track=[dict(t=0, expr="smug"), dict(t=0, act="hips")]),
                    A("toi_kid", 300, 60, 1.25, track=[dict(t=0, expr="annoyed", look=-.5), dict(t="@horrible", sym="sweat"), dict(t="@dernier", act="facepalm", side="L")])],
             ui=[tag("PETIT DERNIER", t0="@petit", y=230, size=88, tilt=-4), UI("arrow", t0="@dernier", x=760, y=560, dir=120, len=110)],
             sfx=[sfx("pop", "@petit", -18)]),
    ])

    # 1 Tu nais dans une famille où tout le monde est déjà installé.
    S.append([
        dict(set=HOME,
             cam=[dict(t=0, x=0, y=-640, z=.8), dict(t="@end", x=60, y=-640, z=.86)],
             items=[A("papa", -560, 60, 1.15, track=[dict(t=0, expr="happy"), dict(t=0, act="crossArms")]),
                    A("maman", -240, 60, 1.15, holdR=dict(name="baby", s=.7, dx=-60, dy=-20), track=[dict(t=0, expr="joy", look=-.3), dict(t=0, act="holdFront", y=-320, w=60)]),
                    A("emma", 200, 60, 1.25, track=[dict(t=0, expr="neutral"), dict(t="@installé", act="hips")]),
                    A("leo", 500, 60, 1.25, track=[dict(t=0, expr="smug"), dict(t="@installé", act="crossArms")])],
             ui=[tag("DÉJÀ INSTALLÉS", t0="@installé", y=230, size=72)], sfx=[sfx("pop", "@installé", -20)]),
    ])

    # 2 Tes parents ont déjà tout acheté, tout organisé et surtout tout compris.
    S.append([
        dict(set=HOME,
             cam=push("full", 0, 60, 1.15, amt=1.06, zk=.82),
             items=[A("papa", -260, 60, 1.15, track=[dict(t=0, expr="proud"), dict(t="@acheté", act="present", side="L"), dict(t="@organisé", act="crossArms")]),
                    A("maman", 260, 60, 1.15, track=[dict(t=0, expr="proud"), dict(t="@organisé", act="hips"), dict(t="@compris", act="pointUp", side="R", sym="idea")]),
                    P("box", -330, 260, .8, z=300, text="BÉBÉ", pop="@acheté"), P("box", 330, 260, .75, z=300, text="JOUETS", pop="@acheté+.15")],
             ui=[tag("TOUT ACHETÉ", t0="@acheté", y=230, size=64, tilt=-3), tag("TOUT ORGANISÉ", t0="@organisé", y=330, size=64, tilt=3),
                 tag("TOUT COMPRIS", t0="@compris", y=430, size=64, tilt=-3)],
             sfx=[sfx("pop", "@acheté", -20), sfx("pop", "@organisé", -20), sfx("pop", "@compris", -20)]),
    ])

    # 3 Résultat, tu récupères les affaires de tes frères et sœurs.
    S.append([
        dict(set=HOME,
             cam=push("full", 0, 60, 1.25, amt=1.06, kid=True, tall=1.32, zk=.82),
             items=[A("leo", -380, 60, 1.25, track=[dict(t=0, expr="smug", look=.6), dict(t="@récupères", act="give", side="L")]),
                    A("emma", -80, 60, 1.25, track=[dict(t=0, expr="laugh", look=.6), dict(t="@sœurs", act="point", side="L")]),
                    A("toi_kid", 330, 60, 1.25, track=[dict(t=0, expr="confused", look=-.6), dict(t="@affaires", expr="annoyed")]),
                    P("box", 160, 60, .9, z=300, text="LÉO", pop="@affaires"), P("box", 500, 60, .75, z=310, text="EMMA", pop="@sœurs")],
             ui=[tag("RÉCUP'", t0="@récupères", y=230, size=96, tilt=-4)], sfx=[sfx("whoosh", "@récupères", -24), sfx("pop", "@affaires", -20)]),
    ])

    # 4 Ton premier vêtement a déjà connu deux propriétaires avant toi.
    S.append([
        dict(set=PLAIN("#d7ecfb", "#c3e2f8"), dof=0,
             cam=static(0, -560, 1.0, 1.08),
             items=[P("tshirt", 0, -600, 2.0, pop=0, pk=dict(n=[[0, 0], ["@premier", 0], ["@premier+.01", 1], ["@deux", 1], ["@deux+.01", 2], ["@toi", 2], ["@toi+.01", 3]]),
                      names=["LÉO", "EMMA", "TOI"])],
             ui=[tag("3e PROPRIÉTAIRE", t0="@toi", y=1400, size=74, tilt=-3)], sfx=[sfx("pop", "@deux", -20), sfx("pop", "@toi", -18)]),
    ])

    # 5 À la maternelle, tu arrives avec un cartable qui appartenait à ton grand frère.
    S.append([
        dict(set=dict(name="kinder", board="Bonjour !"),
             cam=[dict(t=0, x=-150, y=-640, z=.8), dict(t="@end", x=0, y=-640, z=.86)],
             items=[A("toi_kid", -900, 60, 1.25, holdR=dict(name="schoolbag", s=.55, text="LÉO"), track=[dict(t=0, expr="joy"), dict(t=0, to=-120, dur=1.3, gait="walk"), dict(t="@cartable", act="show", side="R")]),
                    A("k1", 330, 90, 1.25, sit=1, track=[dict(t=0, look=-.8), dict(t="@frère", expr="laugh")]), P("desk", 330, 150, 1.05, z=300),
                    A("k4", 760, 90, 1.25, sit=1, track=[dict(t=0, look=-.8), dict(t="@frère", expr="surprise", sym="!")]), P("desk", 760, 150, 1.05, z=300)],
             ui=[tag("MATERNELLE", t0=.05, y=230, size=80)], sfx=[sfx("pop", .05, -20), sfx("steps", 0, -28)]),
    ])

    # 6 Il y a encore son prénom écrit dessus.
    S.append([
        dict(set=PLAIN("#ffe0c7", "#ffcfa6"), dof=0,
             cam=static(0, -560, 1.0, 1.08),
             items=[P("schoolbag", 0, -900, 2.0, text="LÉO", ts=48)],
             ui=[UI("circle", t0="@prénom", x=540, y=690, r=230), tag("SON PRÉNOM", t0="@prénom", y=1400, size=80, tilt=-3)],
             sfx=[sfx("pop", "@prénom", -20)]),
    ])

    # 7 Tu essaies de le cacher avec une étiquette.
    S.append([
        dict(set=PLAIN("#ffe0c7", "#ffcfa6"), dof=0,
             cam=static(0, -560, 1.05, 1.06),
             items=[P("schoolbag", 0, -900, 2.0, text="LÉO", ts=48, sticker2="MOI", pk=dict(sticker=[[0, 0], ["@cacher", 0], ["@étiquette", 1, "back"]]))],
             ui=[tag("ÉTIQUETTE", t0="@étiquette", y=1400, size=80, tilt=3)], sfx=[sfx("whoosh", "@cacher", -24), sfx("pop", "@étiquette", -20)]),
    ])

    # 8 Mais même ton cartable refuse de reconnaître ton identité.
    S.append([
        dict(set=PLAIN("#ffe0c7", "#ffcfa6"), dof=0,
             cam=static(0, -560, 1.05, 1.06), shake=[dict(t="@refuse", amt=10, dur=.3)],
             items=[P("schoolbag", 0, -900, 2.0, text="LÉO", ts=48, sticker2="MOI", pk=dict(sticker=[[0, 1], ["@refuse", 1], ["@refuse+.35", -.3, "in"]]))],
             ui=[tag("REFUSÉ", t0="@refuse+.2", y=1400, size=90, tilt=-4)], sfx=[sfx("whoosh", "@refuse", -22)]),
        dict(cut="reconnaître", set=dict(name="kinder", board="Bonjour !"), dof=7,
             cam=push("cu", 0, 60, 1.25, amt=1.12, kid=True),
             items=[A("toi_kid", 0, 60, 1.25, track=[dict(t=0, expr="annoyed"), dict(t="@identité", act="facepalm", side="R"), dict(t="@identité", sym="sweat")])],
             ui=[tag("IDENTITÉ ?", t0="@identité", y=300, size=90, tilt=-4)], sfx=[sfx("pop", "@identité", -20)]),
    ])

    # 9 À l'école primaire, tu demandes un nouveau jouet à tes parents.
    S.append([
        dict(set=HOME,
             cam=push("full", 0, 60, 1.15, amt=1.06, zk=.8),
             items=[A("toi_kid", -300, 60, 1.25, track=[dict(t=0, expr="love", look=.7), dict(t="@demandes", act="hands", rx=-40, ry=-380, lx=40, ly=-380), dict(t="@demandes", talk=1.6)]),
                    A("papa", 180, 60, 1.15, track=[dict(t=0, expr="neutral", look=-.6)]),
                    A("maman", 460, 60, 1.15, track=[dict(t=0, expr="neutral", look=-.6)])],
             ui=[tag("PRIMAIRE", t0=.05, y=230, size=86), bubble("Je peux avoir\nun nouveau jouet ?", "@demandes", 330, 460, 48)], sfx=[sfx("pop", .05, -20)]),
    ])

    # 10 Ils te répondent : « Mais ton frère avait exactement le même ! »
    S.append([
        dict(set=HOME, dof=6,
             cam=push("med", 300, 60, 1.15, amt=1.08, dx=-60),
             items=[A("maman", 300, 60, 1.15, track=[dict(t=0, expr="smug", look=-.5), dict(t=0, talk=2.4), dict(t="@frère", act="point", side="R")]),
                    P("toy", 40, -250, 1.0, z=400, pop="@même", k=1.3)],
             ui=[bubble("Mais ton frère avait\nexactement le même !", 0, 600, 440, 48)], sfx=[sfx("pop", "@même", -20)]),
    ])

    # 11 Tu leur expliques que tu n'es pas ton frère.
    S.append([
        dict(set=HOME, dof=6,
             cam=push("med", -300, 60, 1.25, amt=1.1, kid=True),
             items=[A("toi_kid", -300, 60, 1.25, track=[dict(t=0, expr="angry"), dict(t=0, act="explain"), dict(t=0, talk=1.6)])],
             ui=[bubble("Je ne suis pas\nmon frère !", 0, 560, 500, 56)]),
    ])

    # 12 Ils te regardent comme si tu venais de demander une voiture.
    S.append([
        dict(set=HOME,
             cam=push("full", 320, 60, 1.15, amt=1.06, zk=.85),
             items=[A("papa", 180, 60, 1.15, track=[dict(t=0, expr="shock", look=-.6), dict(t="@regardent", sym="!")]),
                    A("maman", 460, 60, 1.15, track=[dict(t=0, expr="shock", look=-.6), dict(t="@regardent+.1", sym="!")])]),
        dict(cut="voiture", set=dict(name="plain", color="#ffd23f", rays="#ffffff"), dof=0,
             cam=static(0, -560, 1.0, 1.08), punch=[dict(t=0, amt=.1)],
             items=[P("car", 0, -400, 1.0, k=1.4, pop=0)],
             ui=[tag("UNE VOITURE ?!", t0=0, y=300, size=88, tilt=-4)], sfx=[sfx("boom", 0, -24)]),
    ])

    # 13 Au collège, tes frères et sœurs racontent leurs anciennes bêtises.
    TBL = [P("table", 0, 230, 1.0, w=1300, h=240, cloth="#ffe9a8", z=300)]
    S.append([
        dict(set=dict(name="kitchen"),
             cam=[dict(t=0, x=0, y=-640, z=.8), dict(t="@end", x=0, y=-640, z=.86)],
             items=[A("leo_teen", -440, 90, 1.15, sit=1, track=[dict(t=0, expr="laugh", look=.5), dict(t="@racontent", act="explain"), dict(t="@racontent", talk=2.0)]),
                    A("emma_teen", -130, 90, 1.15, sit=1, track=[dict(t=0, expr="laugh", look=-.5), dict(t="@bêtises", act="laugh")]),
                    A("toi_teen", 220, 90, 1.15, sit=1, track=[dict(t=0, expr="neutral", look=-.6)]),
                    A("maman", 520, 90, 1.15, sit=1, track=[dict(t=0, expr="happy", look=-.6)])] + TBL,
             ui=[tag("COLLÈGE", t0=.05, y=230, size=86), tag("ANCIENNES BÊTISES", t0="@bêtises", y=330, size=58, tilt=-3)], sfx=[sfx("pop", .05, -20)]),
    ])

    # 14 Tout le monde rigole.
    S.append([
        dict(set=dict(name="kitchen"), shake=[dict(t=.1, amt=6, dur=.5)],
             cam=[dict(t=0, x=0, y=-640, z=.86), dict(t="@end", x=0, y=-640, z=.92)],
             items=[A("leo_teen", -440, 90, 1.15, sit=1, track=[dict(t=0, expr="laugh"), dict(t=0, act="laugh")]),
                    A("emma_teen", -130, 90, 1.15, sit=1, track=[dict(t=0, expr="laugh"), dict(t=0, act="laugh")]),
                    A("toi_teen", 220, 90, 1.15, sit=1, track=[dict(t=0, expr="happy"), dict(t=0, act="laugh")]),
                    A("maman", 520, 90, 1.15, sit=1, track=[dict(t=0, expr="laugh"), dict(t=0, act="laugh")])] + TBL,
             ui=[tag("MDR", t0=.05, y=230, size=96, tilt=-4)], sfx=[sfx("pop", .05, -20)]),
    ])

    # 15 Puis ta mère ajoute : « Toi, tu es encore pire ! »
    S.append([
        dict(set=dict(name="kitchen"), dof=6,
             cam=push("med", 520, 90, 1.15, amt=1.08, sit=True, dx=-80),
             items=[A("maman", 520, 90, 1.15, sit=1, track=[dict(t=0, expr="smug", look=-.6), dict(t="@Toi", act="point", side="R"), dict(t="@ajoute", talk=1.8)])] + TBL,
             ui=[bubble("Toi, tu es\nencore pire !", "@Toi", 560, 440, 60)]),
    ])

    # 16 Tu n'as même pas participé à l'histoire, mais tu viens de recevoir la condamnation.
    S.append([
        dict(set=dict(name="kitchen"), dof=6,
             cam=push("med", 220, 90, 1.15, amt=1.08, sit=True),
             items=[A("toi_teen", 220, 90, 1.15, sit=1, track=[dict(t=0, expr="shock"), dict(t="@participé", expr="confused", act="shrug"), dict(t="@participé", sym="?")])] + TBL,
             ui=[tag("PAS PARTICIPÉ", t0="@participé", y=260, size=72, tilt=3)], sfx=[sfx("pop", "@participé", -20)]),
        dict(cut="recevoir", set=dict(name="plain", color="#e8433b", rays="#ffffff"), dof=0,
             cam=static(0, -560, 1.0, 1.06), shake=[dict(t="@condamnation", amt=14, dur=.35)],
             items=[P("gavel", 120, -380, 1.8, keys=[dict(t=0, rot=-70), dict(t="@condamnation", rot=-70), dict(t="@condamnation+.15", rot=-5, ease="in")])],
             ui=[tag("COUPABLE", t0="@condamnation", y=1400, size=110, tilt=-5)], sfx=[sfx("boom", "@condamnation", -20)]),
    ])

    # 17 Et les chercheurs se sont longtemps intéressés à l'ordre de naissance dans les familles.
    STAIRS = [P("stairs", 0, 60, 1.3, z=100),
              A("leo", -390, -408, 1.3, track=[dict(t=0, expr="proud"), dict(t=0, act="hips")]),
              A("emma", 0, -252, 1.3, track=[dict(t=0, expr="happy")]),
              A("toi_kid", 390, -96, 1.3, track=[dict(t=0, expr="worried"), dict(t=1.2, look=-.5)])]
    S.append([
        dict(set=dict(name="plain", color="#2a3a6e", rays="#ffffff"), dof=0,
             cam=push("med", 0, 60, 1.15, amt=1.08),
             items=[A("toi_adult", 0, 60, 1.15, ap=dict(glasses="#2b2b30"), track=[dict(t=0, expr="focus"), dict(t="@chercheurs", act="pointUp", side="L"), dict(t="@intéressés", act="think", side="R")])],
             ui=[tag("LES CHERCHEURS", t0="@chercheurs", y=260, size=72)], sfx=[sfx("pop", "@chercheurs", -20)]),
        dict(cut="ordre", set=dict(name="plain", color="#14183a", dots="#262c5e"), dof=0,
             cam=static(0, -560, .74, 1.06),
             items=STAIRS,
             ui=[tag("ORDRE DE NAISSANCE", t0="@ordre", y=230, size=64)], sfx=[sfx("pop", "@ordre", -20)]),
    ])

    # 18 Certaines études observent des différences entre aînés et cadets, mais le rang dans la fratrie ne détermine pas à lui seul la personnalité.
    S.append([
        dict(set=dict(name="plain", color="#14183a", dots="#262c5e"), dof=0,
             cam=[dict(t=0, x=0, y=-560, z=.78), dict(t="@cadets.end", x=0, y=-560, z=.84)],
             items=STAIRS,
             ui=[tag("DIFFÉRENCES", t0="@différences", y=230, size=80), tag("AÎNÉS", t0="@aînés", x=270, y=1480, size=60, tilt=-4), tag("CADETS", t0="@cadets", x=810, y=1480, size=60, tilt=4)],
             sfx=[sfx("pop", "@différences", -20), sfx("pop", "@aînés", -22), sfx("pop", "@cadets", -22)]),
        dict(cut="mais", set=dict(name="plain", color="#2a3a6e", rays="#ffffff"), dof=0,
             cam=push("med", 0, 60, 1.15, amt=1.1),
             items=[A("toi_adult", 0, 60, 1.15, ap=dict(glasses="#2b2b30"), track=[dict(t=0, expr="focus"), dict(t="@détermine", act="shakeHead"), dict(t="@seul", act="explain")])],
             ui=[tag("PAS À LUI SEUL", t0="@détermine", y=260, size=72, tilt=-3), tag("PERSONNALITÉ", t0="@personnalité", y=370, size=66, tilt=3)],
             sfx=[sfx("pop", "@détermine", -20), sfx("pop", "@personnalité", -20)]),
    ])

    # 19 L'éducation et l'environnement familial comptent aussi énormément.
    S.append([
        dict(set=HOME,
             cam=push("full", 0, 60, 1.15, amt=1.06, zk=.78),
             items=[A("papa", -480, 60, 1.15, track=[dict(t=0, expr="joy"), dict(t=0, act="hug")]),
                    A("leo", -170, 60, 1.25, track=[dict(t=0, expr="joy"), dict(t=0, act="armsUp")]),
                    A("toi_kid", 90, 60, 1.25, track=[dict(t=0, expr="joy"), dict(t=0, act="cheer")]),
                    A("emma", 330, 60, 1.25, track=[dict(t=0, expr="joy"), dict(t=0, act="armsUp")]),
                    A("maman", 600, 60, 1.15, track=[dict(t=0, expr="joy"), dict(t=0, act="hug")])],
             fx=[dict(kind="hearts", t0="@énormément")],
             ui=[tag("ÉDUCATION", t0="@éducation", y=230, size=80, tilt=-3), tag("ENVIRONNEMENT", t0="@environnement", y=330, size=70, tilt=3)],
             sfx=[sfx("pop", "@éducation", -20), sfx("pop", "@environnement", -20), sfx("sparkle", "@énormément", -22)]),
    ])

    # 20 À l'adolescence, tu veux sortir avec tes amis.
    S.append([
        dict(set=HOME,
             cam=push("full", 0, 60, 1.15, amt=1.06, zk=.8),
             items=[A("toi_teen", -300, 60, 1.15, track=[dict(t=0, expr="joy", look=.6), dict(t="@sortir", act="wave", side="R"), dict(t="@sortir", talk=1.2)]),
                    A("papa", 180, 60, 1.15, track=[dict(t=0, expr="neutral", look=-.6)]),
                    A("maman", 460, 60, 1.15, track=[dict(t=0, expr="neutral", look=-.6)])],
             ui=[tag("ADOLESCENCE", t0=.05, y=230, size=80), bubble("Je peux sortir\navec mes amis ?", "@sortir", 330, 470, 50)], sfx=[sfx("pop", .05, -20)]),
    ])

    # 21 Tes parents refusent immédiatement.
    S.append([
        dict(set=HOME, dof=6,
             cam=push("med", 320, 60, 1.15, amt=1.1, zk=.75),
             items=[A("papa", 180, 60, 1.15, track=[dict(t=0, expr="angry", look=-.4), dict(t=0, act="crossArms"), dict(t=0, talk=.4)]),
                    A("maman", 460, 60, 1.15, track=[dict(t=0, expr="angry", look=-.4), dict(t=.1, act="crossArms"), dict(t=.1, talk=.4)])],
             ui=[bubble("NON.", 0, 540, 420, 80), tag("REFUSÉ", t0="@immédiatement", y=1450, size=90, tilt=-4)], sfx=[sfx("boom", "@immédiatement", -24)]),
    ])

    # 22 Tu demandes pourquoi ton grand frère avait le droit à ton âge.
    S.append([
        dict(set=HOME, dof=6,
             cam=push("med", -300, 60, 1.15, amt=1.08),
             items=[A("toi_teen", -300, 60, 1.15, track=[dict(t=0, expr="angry"), dict(t=0, act="explain"), dict(t=0, talk=2.2)])],
             ui=[bubble("Pourquoi Léo\navait le droit ?", 0, 560, 460, 56), tag("À TON ÂGE", t0="@âge", y=1450, size=76, tilt=3)], sfx=[sfx("pop", "@âge", -20)]),
    ])

    # 23 Ils répondent : « Parce que lui, c'était différent. »
    S.append([
        dict(set=HOME,
             cam=push("full", 320, 60, 1.15, amt=1.06, zk=.85),
             items=[A("papa", 180, 60, 1.15, track=[dict(t=0, expr="smug", look=-.5), dict(t="@Parce", act="explain"), dict(t="@Parce", talk=1.8)]),
                    A("maman", 460, 60, 1.15, track=[dict(t=0, expr="smug", look=-.5), dict(t="@différent", act="nod")])],
             ui=[bubble("Parce que lui,\nc'était différent.", "@Parce", 540, 440, 54)]),
    ])

    # 24 Tu comprends que dans cette famille, les règles changent selon la personne.
    S.append([
        dict(set=HOME, dof=7,
             cam=push("cu", -300, 60, 1.15, amt=1.1),
             items=[A("toi_teen", -300, 60, 1.15, track=[dict(t=0, expr="annoyed"), dict(t="@comprends", sym="sweat")])]),
        dict(cut="règles", set=PLAIN("#ffe9a8", "#ffdc85"), dof=0,
             cam=static(0, -560, 1.0, 1.06),
             items=[P("board", 0, -620, 1.3, w=600, h=420, pop=0, text="RÈGLES\nLÉO : OUI\nTOI : NON", ts=64)],
             ui=[tag("SELON LA PERSONNE", t0="@personne", y=1400, size=64, tilt=-3)], sfx=[sfx("pop", 0, -20), sfx("pop", "@personne", -20)]),
    ])

    # 25 À l'âge adulte, tu retrouves un vieil album photo.
    S.append([
        dict(set=HOME,
             cam=push("full", 0, 60, 1.15, amt=1.06, zk=.85),
             items=[A("toi_adult", 0, 60, 1.15, holdR=dict(name="book", s=1.1, color="#8b5a2b", dy=-10),
                      track=[dict(t=0, expr="neutral"), dict(t="@retrouves", act="show", side="R"), dict(t="@album", expr="joy", sym="!")]),
                    P("box", -520, 60, 1.0, z=200, text="SOUVENIRS")],
             ui=[tag("ADULTE", t0=.05, y=230, size=90), tag("VIEIL ALBUM", t0="@album", y=330, size=64, tilt=-3)], sfx=[sfx("pop", .05, -20), sfx("pop", "@album", -20)]),
    ])

    # 26 Tu cherches une photo de toi bébé.  27 Il y en a trois.
    S.append([
        dict(set=dict(name="desktop"), dof=0,
             cam=static(0, -560, 1.0, 1.05),
             items=[P("album", 0, -620, 1.15, n=3, k=0, title="TOI")],
             ui=[tag("TOI BÉBÉ ?", t0="@bébé", y=1420, size=76, tilt=-3)], sfx=[sfx("whoosh", 0, -24)]),
    ])
    S.append([
        dict(set=dict(name="desktop"), dof=0,
             cam=static(0, -560, 1.0, 1.04),
             items=[P("album", 0, -620, 1.15, n=3, title="TOI", pk=dict(k=[[0, 0], [.25, 1, "linear"]]))],
             ui=[tag("3 PHOTOS", t0="@trois", y=1420, size=90, tilt=-3)], sfx=[sfx("pop", "@trois", -18)]),
    ])

    # 28 Pour ton frère, il y en a cinquante.
    S.append([
        dict(set=dict(name="desktop"), dof=0,
             cam=static(0, -560, 1.0, 1.06),
             items=[P("album", 0, -620, 1.15, n=50, title="LÉO", seed=9, pk=dict(k=[[0, 0], ["@cinquante.end", 1, "linear"]]))],
             ui=[tag("50 PHOTOS", t0="@cinquante", y=1420, size=100, tilt=4)], sfx=[sfx("sparkle", "@frère", -22), sfx("boom", "@cinquante", -24)]),
    ])

    # 29 Même ton enfance a été mise en économie.
    S.append([
        dict(set=HOME, dof=7,
             cam=push("cu", 0, 60, 1.15, amt=1.12),
             items=[A("toi_adult", 0, 60, 1.15, track=[dict(t=0, expr="sad"), dict(t="@économie", act="facepalm", side="R"), dict(t="@économie", sym="sweat")])],
             ui=[tag("MODE ÉCONOMIE", t0="@économie", y=300, size=84, tilt=-4)], sfx=[sfx("pop", "@économie", -18)]),
    ])

    # 30 Et toi, t'es l'aîné, celui du milieu ou le petit dernier ?
    S.append([
        dict(set=dict(name="plain", color=TEAL, dots="#46c4aa"), dof=0,
             cam=push("med", 0, 60, 1.15, amt=1.06),
             items=[A("toi_adult", 0, 60, 1.15, track=[dict(t=0, expr="happy"), dict(t=0, talk=.6), dict(t="@petit", act="point", side="L", look=.3)])],
             ui=[tag("L'AÎNÉ ?", t0="@aîné", y=230, size=80, tilt=-3), tag("DU MILIEU ?", t0="@milieu", y=330, size=72, tilt=3),
                 tag("PETIT DERNIER ?", t0="@petit", y=430, size=66, tilt=-3)],
             sfx=[sfx("pop", "@aîné", -18), sfx("pop", "@milieu", -18), sfx("pop", "@petit", -18)]),
    ])
    return S
