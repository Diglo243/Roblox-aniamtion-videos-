"""« Pourquoi c'est horrible d'être gaucher ? » — shot list, cued on the spoken words.

Every sentence of the script is a list of shots. A shot starts on the word given in "cut"
(the first shot of a sentence starts with the sentence). Inside a shot, every time may be a
number (seconds from the shot start) or a word cue: "@word", "@word#2", "@word.end", "@word+0.2".
Screen orientation: the hero faces the camera, so HIS LEFT HAND IS ON SCREEN RIGHT (side "L").
"""

# ------------------------------------------------------------------ cast
HERO = dict(gender="m", skin="light", hair=dict(style="swept", color="#6b3e26"),
            top=dict(style="hoodie", color="#2fb59a"), bottom=dict(style="pants", color="#3d4a73"), shoes="#f3f1ec")
CAST = {
    "toi": HERO,
    "toi_kid": dict(HERO, kid=True, top=dict(style="tee", color="#2fb59a", sleeve="short", logo="star"), bottom=dict(style="shorts", color="#3f6fb0")),
    "toi_adult": dict(HERO, top=dict(style="jacket", color="#2fb59a", inner="#ffffff"), bottom=dict(style="pants", color="#45506e")),
    "maitresse": dict(gender="f", skin="medium", hair=dict(style="bun_top", color="#5a3825"), glasses="#7a4a2a",
                      top=dict(style="sweater", color="#f48fb1"), bottom=dict(style="skirt", color="#7b5fd6"), shoes="#c0392b"),
    "papa": dict(gender="m", skin="light", hair=dict(style="short", color="#4a3020"), beard="stubble",
                 top=dict(style="shirt", color="#3fae4a", check=True), bottom=dict(color="#4a4f5c"), shoes="#5a3825"),
    "prof": dict(gender="m", skin="tan", hair=dict(style="bald_sides", color="#9a9a9a"), mustache=True, glasses="#333333",
                 top=dict(style="blazer", color="#8b5a2b", inner="#ffffff", tie="#c0392b"), bottom=dict(color="#4a4f5c"), shoes="#3a2a1a"),
    "voisin": dict(gender="m", skin="brown", hair=dict(style="curly", color="#2b1d14"),
                   top=dict(style="tee", color="#e8433b", sleeve="short"), bottom=dict(color="#d9c7a3"), shoes="#ffffff"),
    "prof_guitare": dict(gender="m", skin="light", hair=dict(style="long", color="#d9a441"), hat=dict(type="beanie", color="#7b5fd6"),
                         top=dict(style="tee", color="#2b2b30", sleeve="short", logo="star"), bottom=dict(color="#3d4a73")),
    "guitariste": dict(gender="f", skin="dark", hair=dict(style="ponytail", color="#2b1d14", tie="#ffd23f"),
                       top=dict(style="vneck", color="#a77bd8"), bottom=dict(color="#2b2b30")),
    "collegue": dict(gender="m", skin="light", hair=dict(style="short", color="#e0b84a"), glasses="#2b2b30",
                     top=dict(style="blazer", color="#3a4a7a", inner="#dfefff", tie="#e8433b"), bottom=dict(color="#3a4a7a"), shoes="#2b2b30"),
    "leonard": dict(gender="m", skin="light", hair=dict(style="long", color="#e8e8e8"), beard="full", hat=dict(type="beret", color="#b03a3a"),
                    top=dict(style="coat", color="#7a3b2e", inner="#d9b98a"), bottom=dict(color="#5a3825"), shoes="#5a3825"),
    # classmates
    "k1": dict(gender="f", kid=True, skin="tan", hair=dict(style="buns", color="#5a3825"), top=dict(style="tee", color="#ff7a6b", sleeve="short"), bottom=dict(style="skirt", color="#4fa3e0")),
    "k2": dict(gender="m", kid=True, skin="dark", hair=dict(style="curly", color="#1d140e"), top=dict(style="tee", color="#ffd23f", sleeve="short"), bottom=dict(style="shorts", color="#3d4a73")),
    "k3": dict(gender="f", kid=True, skin="light", hair=dict(style="braids", color="#d9a441"), top=dict(style="sweater", color="#a77bd8"), bottom=dict(color="#3d4a73")),
    "k4": dict(gender="m", kid=True, skin="medium", hair=dict(style="spiky", color="#3b2a20"), top=dict(style="tee", color="#58b368", sleeve="short"), bottom=dict(style="shorts", color="#8b5a2b")),
    "t1": dict(gender="f", skin="medium", hair=dict(style="long", color="#3b2a20"), top=dict(style="sweater", color="#ff9f80"), bottom=dict(color="#3d4a73")),
    "t2": dict(gender="m", skin="light", hair=dict(style="spiky", color="#d9a441"), top=dict(style="hoodie", color="#4fa3e0"), bottom=dict(color="#2b2b30")),
    "t3": dict(gender="f", skin="brown", hair=dict(style="buns", color="#1d140e"), top=dict(style="tee", color="#ffd23f", sleeve="short"), bottom=dict(color="#3f6fb0")),
    "t4": dict(gender="m", skin="tan", hair=dict(style="short", color="#1d140e"), top=dict(style="sweater", color="#e8433b"), bottom=dict(color="#45506e")),
    "t5": dict(gender="f", skin="light", hair=dict(style="bob", color="#a0522d"), top=dict(style="vneck", color="#58b368"), bottom=dict(color="#2b2b30")),
}

# subtitles: style of references 2 & 3 (white bold sentence-case, 1–2 words, over the chest)
SUBS = dict(size=64, weight=700, y=0.615, outline=7, shadow=10, max_words=2, max_chars=14, pop=True, punct=True)

SKINS = {"light": "#f6cfa8"}
TEAL = "#2fb59a"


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


def head_y(y, s, kid):
    return y - (407 if kid else 530) * s


def frame(kind, x, y=60, s=1.15, kid=False, dx=0, dy=0, zk=1.0, sit=False):
    hs = .9 if kid else 1
    if sit: y += 120 * s * (.74 if kid else 1)
    hy = head_y(y, s, kid)
    hc = (513 if kid else 660) * s
    if kind == "wide":
        z = .8; cy = y - 520
    elif kind == "full":
        z = .56 * 1920 / hc; cy = y - hc / 2 + 40 / z
    elif kind == "med":
        z = .30 * 1920 / (236 * s * hs); cy = hy + .12 * 1920 / z
    elif kind == "cu":
        z = .44 * 1920 / (236 * s * hs); cy = hy + .07 * 1920 / z
    else:
        raise ValueError(kind)
    z *= zk
    return dict(x=x + dx, y=cy + dy, z=round(z, 4))


def push(kind, x, y=60, s=1.15, kid=False, amt=1.08, dur="@end", dx=0, dy=0, x2=None, ease="inout", zk=1.0, sit=False):
    a = frame(kind, x, y, s, kid, dx, dy, zk, sit)
    b = dict(a); b["z"] = round(a["z"] * amt, 4)
    if x2 is not None: b["x"] = x2
    return [dict(t=0, **a), dict(t=dur, ease=ease, **b)]


def move(kind1, kind2, x, y=60, s=1.15, kid=False, t1="@end", x2=None, ease="inout", dx=0, dy=0):
    a = frame(kind1, x, y, s, kid, dx, dy); b = frame(kind2, x if x2 is None else x2, y, s, kid, dx, dy)
    return [dict(t=0, **a), dict(t=t1, ease=ease, **b)]


def static(x, y, z):
    return [dict(t=0, x=x, y=y, z=z), dict(t="@end", x=x, y=y, z=z * 1.05)]


W = dict(name="whoosh", gain=-26)
POP = dict(name="pop", gain=-20)


def sfx(name, t=0, gain=-22):
    return dict(name=name, t=t, gain=gain)


# ------------------------------------------------------------------ shots
def direction():
    S = []
    kid = dict(kid=True)

    # 0 « Pourquoi c'est horrible d'être gaucher ? » — HOOK: the stained hand, the label
    S.append([
        dict(set=dict(name="classroom", board="Dictée"), dof=7,
             cam=[dict(t=0, x=0, y=-430, z=1.9), dict(t="@horrible", x=20, y=-450, z=2.15, ease="out"), dict(t="@end", x=40, y=-450, z=2.3)],
             punch=[dict(t="@horrible", amt=.1)],
             items=[A("toi", 0, 60, 1.15, ap=dict(inkL=True, handL="#7f9be6"),
                      track=[dict(t=0, expr="annoyed"), dict(t=0, act="show", side="L"), dict(t="@horrible", expr="pain"),
                             dict(t="@gaucher", expr="cry", act="shrug")]),
                    P("desk", 0, 140, 1.3, z=300)],
             ui=[tag("GAUCHER", t0="@gaucher", y=380, size=86)],
             sfx=[sfx("pop", "@gaucher", -18)]),
    ])

    # 1 En maternelle, la maîtresse te met le crayon dans la main droite.
    S.append([
        dict(set=dict(name="kinder", board="Lundi"),
             cam=[dict(t=0, x=-80, y=-700, z=.72), dict(t="@end", x=-40, y=-560, z=1.05, ease="inout")],
             items=[A("toi_kid", 0, 70, 1.25, sit=1, holdL=dict(name="crayon", color="#e8433b"), track=[dict(t=0, act="write", side="L"), dict(t=0, expr="joy")]),
                    P("desk", 0, 130, 1.05, z=300), P("paper", 30, -95, .7, z=310, content="lines", progress=.5),
                    A("k1", -560, 70, 1.25, sit=1, track=[dict(t=0, act="write", side="R"), dict(t=0, expr="focus")]), P("desk", -560, 130, 1.05, z=300),
                    A("k2", 560, 70, 1.25, sit=1, track=[dict(t=0, act="talk"), dict(t=0, expr="happy"), dict(t=0, look=-.6)]), P("desk", 560, 130, 1.05, z=300)],
             ui=[tag("MATERNELLE", t0=.15, y=230)], sfx=[sfx("pop", .15, -20)]),
        dict(cut="maîtresse", set=dict(name="kinder", board="Lundi"),
             cam=[dict(t=0, x=120, y=-560, z=1.15), dict(t="@end", x=60, y=-560, z=1.3)],
             items=[A("toi_kid", 0, 70, 1.25, sit=1, holdL=dict(name="crayon", color="#e8433b"),
                      track=[dict(t=0, act="write", side="L"), dict(t=0, expr="joy"), dict(t="@met", act="idle", expr="surprise", look=.7),
                             dict(t="@crayon", hold=dict(L=None, R=dict(name="crayon", color="#e8433b"))), dict(t="@crayon", act="show", side="R", expr="confused")]),
                    P("desk", 0, 130, 1.05, z=300),
                    A("maitresse", 620, 60, 1.25, track=[dict(t=0, to=280, dur=.7, gait="walk"), dict(t=0, expr="determined"),
                                                          dict(t="@met", act="reach", side="R", x=230, y=-330), dict(t="@crayon+.3", act="point", side="R", up=True, look=-.4), dict(t="@main", talk=1.2)])],
             sfx=[sfx("steps", 0, -26)]),
        dict(cut="main", set=dict(name="kinder"), dof=8,
             cam=push("med", 0, 70, 1.25, kid=True, amt=1.12, sit=True),
             items=[A("toi_kid", 0, 70, 1.25, sit=1, holdR=dict(name="crayon", color="#e8433b"),
                      track=[dict(t=0, act="write", side="R"), dict(t=0, expr="worried"), dict(t=0, shiver=1.2)]),
                    P("desk", 0, 130, 1.05, z=300)],
             ui=[UI("arrow", t0="@droite", x=250, y=1420, dir=0, len=150), tag("DROITE", t0="@droite", x=260, y=1560, size=62, tilt=-6)]),
    ])

    # 2 Dès qu'elle se retourne, tu le reprends de la main gauche.
    S.append([
        dict(set=dict(name="kinder", board="Lundi"),
             cam=[dict(t=0, x=200, y=-600, z=.95), dict(t="@end", x=150, y=-600, z=1.0)],
             items=[A("toi_kid", 0, 70, 1.25, sit=1, holdR=dict(name="crayon", color="#e8433b"),
                      track=[dict(t=0, act="write", side="R"), dict(t=0, expr="worried"), dict(t="@retourne", expr="smug", look=.8, act="idle")]),
                    P("desk", 0, 130, 1.05, z=300),
                    A("maitresse", 280, 60, 1.25, track=[dict(t=0, expr="determined"), dict(t="@retourne", back=True), dict(t="@retourne+.15", to=700, dur=1.2, gait="walk")])]),
        dict(cut="tu", set=dict(name="kinder"), dof=6,
             cam=push("med", 0, 70, 1.25, kid=True, amt=1.15, sit=True),
             punch=[dict(t="@gauche", amt=.12)],
             items=[A("toi_kid", 0, 70, 1.25, sit=1, holdR=dict(name="crayon", color="#e8433b"),
                      track=[dict(t=0, expr="smug", look=.5), dict(t=0, act="hands", rx=-30, ry=-300, lx=30, ly=-300, **{"in": .25}),
                             dict(t="@reprends+.1", hold=dict(R=None, L=dict(name="crayon", color="#e8433b"))),
                             dict(t="@main", act="write", side="L"), dict(t="@gauche", expr="joy", sym="stars")]),
                    P("desk", 0, 130, 1.05, z=300)],
             sfx=[sfx("pop", "@gauche", -20)]),
    ])

    # 3 Au bout d'une semaine, elle abandonne et elle écrit « gaucher » sur ton cahier, comme une maladie.
    S.append([
        dict(set=dict(name="kinder", board="Vendredi"),
             cam=static(150, -600, .95),
             items=[A("toi_kid", 0, 70, 1.25, sit=1, holdL=dict(name="crayon", color="#e8433b"),
                      track=[dict(t=0, act="write", side="L"), dict(t=0, expr="focus")]),
                    P("desk", 0, 130, 1.05, z=300),
                    A("maitresse", 300, 60, 1.25, track=[dict(t=0, expr="worried"), dict(t=0, act="facepalm", side="R"), dict(t=0, sym="sweat", symDur=1.5)])],
             ui=[tag("1 SEMAINE PLUS TARD", t0=.05, y=230, size=56)], sfx=[sfx("pop", .05, -20)]),
        dict(cut="abandonne", set=dict(name="kinder"), dof=6,
             cam=push("med", 300, 60, 1.25, amt=1.1),
             items=[A("maitresse", 300, 60, 1.25, track=[dict(t=0, expr="sad"), dict(t=0, act="shrug"), dict(t="@écrit-.2", act="idle")])]),
        dict(cut="écrit", set=dict(name="desktop"),
             cam=static(0, -560, 1.0),
             items=[P("notebook", 0, -600, 2.6, w=260, h=330, color="#4fa3e0", text="GAUCHER", ts=44, tc="#e23b3b", pk=dict(textN=[["@gaucher", 0], ["@sur", 1, "linear"]])),
                    P("armTop", 160, -620, 1, z=50, x0=260, y0=900, sleeve="#f48fb1", skin="#e9b384", hold="pencil", hs=2.2, holdSpec=dict(rot=200, color="#e8433b"),
                      keys=[dict(t="@gaucher", x=-120, y=-640), dict(t="@sur", x=180, y=-640, ease="linear"), dict(t="@cahier", x=260, y=-500)])],
             sfx=[sfx("steps", "@gaucher", -30)]),
        dict(cut="comme", set=dict(name="kinder"),
             cam=push("full", 150, 60, 1.25, amt=1.08, dy=-40),
             items=[A("toi_kid", 0, 70, 1.25, track=[dict(t=0, expr="confused", look=.6), dict(t="@maladie", sym="?")]),
                    A("maitresse", 360, 60, 1.25, track=[dict(t=0, expr="disgust", look=-.6), dict(t=0, act="give", side="R", dur0=.5)],
                      holdR=dict(name="notebook", s=.5, dy=-40, text="GAUCHER", ts=36, color="#4fa3e0"))],
             fx=[dict(kind="tint", color="rgba(120,200,90,.12)", t0="@maladie")]),
    ])

    # 4 Au CP, les ciseaux de la classe ne coupent rien dans ta main.
    S.append([
        dict(set=dict(name="classroom", board="CP"),
             cam=[dict(t=0, x=0, y=-760, z=.8), dict(t="@end", x=0, y=-620, z=1.0)],
             items=[A("toi_kid", 0, 80, 1.35, sit=1, holdL="scissors", holdR=dict(name="paper", s=.6, dy=-60),
                      track=[dict(t=0, act="cut", side="L"), dict(t=0, expr="focus")]),
                    P("desk", 0, 140, 1.15, z=300),
                    A("k3", -560, 80, 1.35, sit=1, track=[dict(t=0, act="cut", side="R"), dict(t=0, expr="happy")], holdR="scissors", holdL=dict(name="paper", s=.6, dy=-60)),
                    P("desk", -560, 140, 1.15, z=300),
                    A("k4", 560, 80, 1.35, sit=1, track=[dict(t=0, act="cut", side="R"), dict(t=0, expr="happy")], holdR="scissors", holdL=dict(name="paper", s=.6, dy=-60)),
                    P("desk", 560, 140, 1.15, z=300)],
             ui=[tag("CP", t0=.1, y=230, size=90)], sfx=[sfx("pop", .1, -20)]),
        dict(cut="ciseaux", set=dict(name="desktop", color="#e8b47a"),
             cam=static(0, -560, 1.0),
             items=[P("paper", 0, -520, 2.4, content="blank", rot=-4, pk=dict(rot=[[0, -4], ["@coupent", -4], ["@rien", 8, "elastic"]])),
                    P("armTop", 220, -700, 1, z=50, x0=-420, y0=800, sleeve=TEAL, hold="scissors", hs=2.6, hdx=40, hdy=-120, holdSpec=dict(rot=-120, snip=True),
                      keys=[dict(t=0, x=-150, y=-720), dict(t="@rien", x=-90, y=-700), dict(t="@end", x=-130, y=-720)])],
             ui=[UI("sym", sym="?", t0="@rien", x=760, y=520)],
             sfx=[sfx("shutter", "@coupent", -22), sfx("shutter", "@rien", -22)]),
        dict(cut="dans", set=dict(name="classroom", board="CP"), dof=7,
             cam=push("med", 0, 80, 1.35, kid=True, amt=1.12, sit=True),
             items=[A("toi_kid", 0, 80, 1.35, sit=1, holdL="scissors", holdR=dict(name="paper", s=.6, dy=-60),
                      track=[dict(t=0, act="cut", side="L"), dict(t=0, expr="furious"), dict(t=0, sym="anger")]),
                    P("desk", 0, 140, 1.15, z=300)]),
    ])

    # 5 Alors tu déchires ton papier, et ton bonhomme de neige ressemble à une patate.
    S.append([
        dict(set=dict(name="classroom", board="CP"), dof=6,
             cam=push("med", 0, 80, 1.35, kid=True, amt=1.1, sit=True),
             shake=[dict(t="@déchires+.25", dur=.3, amp=14)],
             items=[A("toi_kid", 0, 80, 1.35, sit=1,
                      track=[dict(t=0, expr="determined"), dict(t=0, act="tear", at=.45),
                             dict(t=0, hold=dict(R=dict(name="paper", s=.55, dx=-30, dy=-40, content="snowman"))),
                             dict(t="@déchires+.4", hold=dict(R=dict(name="paper", s=.5, dy=-40, content="torn", rot=-20), L=dict(name="paper", s=.5, dy=-40, content="torn", rot=200))),
                             dict(t="@déchires+.45", expr="joy")]),
                    P("desk", 0, 140, 1.15, z=300)],
             sfx=[sfx("crack", "@déchires+.3", -24)]),
        dict(cut="bonhomme", set=dict(name="plain", color="#bfe3f7", dots="#a6d6f2"),
             cam=static(0, -560, 1.0),
             ui=[UI("prop", name="paper", t0=0, t1="@patate", x=540, y=900, s=2.6, content="snowman"),
                 UI("prop", name="paper", t0="@patate", x=540, y=900, s=2.8, content="potato", rot=-3),
                 tag("BONHOMME DE NEIGE ?", t0=.05, t1="@patate", y=330, size=50),
                 tag("PATATE", t0="@patate", y=330, size=84, color="#c98b4a")],
             punch=[dict(t="@patate", amt=.14)], sfx=[sfx("pop", "@patate", -18)]),
    ])

    # 6 Ton père l'accroche quand même sur le frigo.
    S.append([
        dict(set=dict(name="kitchen"),
             cam=[dict(t=0, x=-150, y=-640, z=.9), dict(t="@frigo", x=300, y=-700, z=1.0), dict(t="@end", x=330, y=-720, z=1.05)],
             items=[P("fridge", 520, 40, 1.15, z=20),
                    P("paper", 480, -470, .8, z=30, content="potato", t0="@quand", rot=-4, pop="@quand"),
                    A("papa", -300, 70, 1.2, holdR=dict(name="paper", s=.5, dy=-40, content="potato"),
                      track=[dict(t=0, expr="happy"), dict(t=0, act="show", side="R"), dict(t=0, to=200, dur=1.0, gait="walk"),
                             dict(t="@l'accroche", act="hangUp", side="L", look=.7), dict(t="@l'accroche", hold=dict(R=None, L=dict(name="paper", s=.5, dy=-40, content="potato"))),
                             dict(t="@quand", hold=dict(L=None)), dict(t="@même", act="proud", look=-.3)]),
                    A("toi_kid", -560, 80, 1.25, track=[dict(t=0, expr="joy"), dict(t=0, to=-60, dur=1.1, gait="walk"), dict(t="@même", act="cheer")])],
             sfx=[sfx("knock", "@quand", -24)]),
    ])

    # 7 « Il est beau ton… caillou ? »
    S.append([
        dict(set=dict(name="kitchen"), dof=4,
             cam=push("full", 200, 70, 1.2, amt=1.08, dx=40),
             items=[P("fridge", 520, 40, 1.15, z=20), P("paper", 480, -470, .8, z=30, content="potato", rot=-4),
                    A("papa", 200, 70, 1.2, track=[dict(t=0, expr="talk", look=.6), dict(t=0, act="point", side="L", look=.6), dict(t=0, talk=1.2)]),
                    A("toi_kid", -150, 80, 1.25, track=[dict(t=0, expr="proud"), dict(t=0, act="hips")])],
             ui=[UI("bubble", text="Il est beau ton…", t0=.05, x=600, y=430, size=54, tailX=60)]),
        dict(cut="caillou", set=dict(name="kitchen"), dof=8,
             cam=push("cu", -150, 80, 1.25, kid=True, amt=1.1),
             items=[A("toi_kid", -150, 80, 1.25, track=[dict(t=0, expr="proud"), dict(t=.25, expr="annoyed"), dict(t=.3, sym="?!")])],
             ui=[UI("bubble", text="…caillou ?", t0=0, x=600, y=470, size=56, tailDir=1, tailX=120)],
             sfx=[sfx("pop", .3, -20)]),
    ])

    # 8 Au collège, tu écris au stylo plume.
    S.append([
        dict(set=dict(name="classroom", board="Dictée"),
             cam=[dict(t=0, x=0, y=-760, z=.78), dict(t="@end", x=60, y=-600, z=1.0)],
             items=[A("prof", -420, -40, 1.05, track=[dict(t=0, expr="talk"), dict(t=0, act="explain"), dict(t=0, talk=3)]),
                    A("t1", -560, 160, 1.2, sit=1, track=[dict(t=0, act="write", side="R"), dict(t=0, expr="focus")]), P("desk", -560, 220, 1.1, z=400),
                    A("toi", 60, 160, 1.2, sit=1, holdL="fountainPen", track=[dict(t=0, act="write", side="L"), dict(t=0, expr="focus")]), P("desk", 60, 220, 1.1, z=400),
                    A("t2", 620, 160, 1.2, sit=1, track=[dict(t=0, act="write", side="R"), dict(t=0, expr="neutral")]), P("desk", 620, 220, 1.1, z=400)],
             ui=[tag("COLLÈGE", t0=.1, y=230)], sfx=[sfx("pop", .1, -20)]),
        dict(cut="stylo", set=dict(name="desktop"),
             cam=[dict(t=0, x=0, y=-560, z=1.25), dict(t="@end", x=0, y=-560, z=1.35)],
             items=[P("paper", 0, -560, 2.7, content="lines", pk=dict(progress=[[0, .05], ["@end", .14, "linear"]])),
                    P("armTop", -130, -760, 1, z=50, x0=-380, y0=900, sleeve=TEAL, hold="fountainPen", hs=2.2, hdx=60, hdy=-70, holdSpec=dict(rot=210),
                      keys=[dict(t=0, x=-170, y=-790), dict(t="@end", x=60, y=-790, ease="linear")])]),
    ])

    # 9 À chaque ligne, ta main passe sur l'encre fraîche.
    S.append([
        dict(set=dict(name="desktop"),
             cam=[dict(t=0, x=0, y=-560, z=1.05), dict(t="@end", x=60, y=-520, z=1.2)],
             items=[P("paper", 0, -560, 2.7, content="lines", pk=dict(progress=[[0, .15], ["@end", .45, "linear"]], smudge=[[0, .1], ["@end", .7, "linear"]])),
                    P("armTop", -150, -700, 1, z=50, x0=-380, y0=900, sleeve=TEAL, hold="fountainPen", hs=2.2, hdx=60, hdy=-70, holdSpec=dict(rot=210),
                      pk=dict(ink=[[0, 0], ["@end", .8]]),
                      keys=[dict(t=0, x=-200, y=-700), dict(t="@ligne", x=230, y=-700, ease="linear"), dict(t="@ligne+.15", x=-200, y=-640),
                            dict(t="@passe", x=230, y=-640, ease="linear"), dict(t="@passe+.15", x=-200, y=-580), dict(t="@end", x=230, y=-580, ease="linear")])],
             ui=[UI("circle", t0="@encre", x=600, y=880, rx=230, ry=140)]),
    ])

    # 10 À la fin du cours, ta copie est floue et ta main est toute bleue.
    S.append([
        dict(set=dict(name="classroom", board="Dictée"),
             cam=static(60, -660, .9),
             items=[A("t1", -560, 160, 1.2, track=[dict(t=0, sit=1), dict(t="@fin", sit=0), dict(t="@cours", to=-900, dur=.8, gait="run")]), P("desk", -560, 220, 1.1, z=400),
                    A("toi", 60, 160, 1.2, sit=1, holdL="fountainPen", track=[dict(t=0, act="write", side="L"), dict(t=0, expr="focus"), dict(t="@fin", expr="surprise", act="idle", look=-.6)]), P("desk", 60, 220, 1.1, z=400),
                    A("t2", 620, 160, 1.2, track=[dict(t=0, sit=1), dict(t="@fin", sit=0), dict(t="@cours", to=1000, dur=.8, gait="run")]), P("desk", 620, 220, 1.1, z=400)],
             sfx=[sfx("ding", 0, -22)]),
        dict(cut="copie", set=dict(name="plain", color="#e0a96b"),
             cam=static(0, -560, 1.0),
             ui=[UI("prop", name="paper", t0=0, x=540, y=900, s=3.0, content="smudge", pk=dict(blur=[[0, 0], ["@floue", 3.5]]))]),
        dict(cut="main", set=dict(name="classroom", board="Dictée"), dof=7,
             cam=push("med", 60, 160, 1.2, amt=1.15, sit=True),
             punch=[dict(t="@bleue", amt=.12)],
             items=[A("toi", 60, 160, 1.2, sit=1, ap=dict(inkL=True, handL="#5f84e0"),
                      track=[dict(t=0, expr="shock"), dict(t=0, act="holdUp", side="L"), dict(t="@bleue", sym="!")]),
                    P("desk", 60, 220, 1.1, z=400)],
             ui=[tag("BLEUE", t0="@bleue", x=760, y=380, size=80, color="#5f84e0")]),
    ])

    # 11 Le prof te rend ta dictée avec écrit : « illisible ».
    S.append([
        dict(set=dict(name="classroom", board="Dictée"),
             cam=[dict(t=0, x=240, y=-430, z=1.15), dict(t="@end", x=200, y=-440, z=1.22)],
             items=[A("toi", 60, 160, 1.2, sit=1, ap=dict(inkL=True), track=[dict(t=0, expr="worried", look=.7), dict(t="@dictée", hold=dict(L=dict(name="paper", s=.45, dy=-60, content="smudge"))), dict(t="@dictée", act="show", side="L")]),
                    P("desk", 60, 220, 1.1, z=400),
                    A("prof", 700, 100, 1.15, holdR=dict(name="paper", s=.45, dy=-60, content="smudge"),
                      track=[dict(t=0, expr="annoyed"), dict(t=0, to=380, dur=.7, gait="walk"), dict(t="@rend", act="give", side="R"), dict(t="@dictée", hold=dict(R=None)), dict(t="@dictée+.2", act="crossArms")])]),
        dict(cut="écrit", set=dict(name="plain", color="#e0a96b"),
             cam=static(0, -560, 1.0), shake=[dict(t="@illisible+.15", dur=.35, amp=20)],
             ui=[UI("prop", name="paper", t0=0, x=540, y=900, s=3.0, content="smudge", stamp="ILLISIBLE", pk=dict(stampK=[[0, 0], ["@illisible", 0], ["@illisible+.18", 1, "out"]]))],
             sfx=[sfx("knock", "@illisible+.12", -16)]),
    ])

    # 12 À la cantine, tu t'assois toujours au bout de la table.
    S.append([
        dict(set=dict(name="cantine"),
             cam=[dict(t=0, x=-300, y=-640, z=.8), dict(t="@end", x=-500, y=-620, z=.95)],
             items=[A("t3", 0, 40, 1.15, sit=1, track=[dict(t=0, act="eat", side="R"), dict(t=0, expr="happy")]),
                    A("t4", 330, 40, 1.15, sit=1, track=[dict(t=0, act="talk"), dict(t=0, expr="laugh")]),
                    A("toi", -1100, 70, 1.15, holdR=dict(name="tray", s=.7, dx=-50, dy=-30),
                      track=[dict(t=0, expr="happy"), dict(t=0, act="holdFront"), dict(t=0, to=-720, dur=1.0, gait="walk"), dict(t="@toujours", sit=1)]),
                    P("table", -100, 150, 1.0, z=500, w=1500, h=240, cloth="#ff7a6b")],
             ui=[tag("CANTINE", t0=.1, y=230)], sfx=[sfx("pop", .1, -20)]),
        dict(cut="bout", set=dict(name="cantine"), dof=5,
             cam=push("med", -700, 40, 1.15, amt=1.08, dx=60, sit=True),
             items=[A("toi", -720, 40, 1.15, sit=1, holdL="spoon", track=[dict(t=0, act="eat", side="L"), dict(t=0, expr="happy")]),
                    A("t3", -160, 40, 1.15, sit=1, track=[dict(t=0, act="eat", side="R"), dict(t=0, expr="happy")]),
                    P("table", -100, 150, 1.0, z=500, w=1500, h=240, cloth="#ff7a6b"), P("tray", -720, -75, .8, z=510, compote=False)],
             ui=[UI("arrow", t0="@bout", x=700, y=760, dir=180, len=160)]),
    ])

    # 13 Le jour où tu t'assois au milieu, ton coude cogne ton voisin à chaque bouchée.
    S.append([
        dict(set=dict(name="cantine"),
             cam=static(0, -620, .85),
             items=[A("t3", -380, 40, 1.15, sit=1, track=[dict(t=0, act="eat", side="R"), dict(t=0, expr="happy")]),
                    A("toi", -1000, 70, 1.15, holdR=dict(name="tray", s=.7, dx=-50, dy=-30),
                      track=[dict(t=0, expr="happy"), dict(t=0, act="holdFront"), dict(t=0, to=0, dur=.9, gait="walk"), dict(t="@milieu", sit=1), dict(t="@milieu", hold=dict(R=None))]),
                    A("voisin", 380, 40, 1.15, sit=1, holdR="spoon", track=[dict(t=0, act="eat", side="R"), dict(t=0, expr="happy")]),
                    P("table", 0, 150, 1.0, z=500, w=1600, h=240, cloth="#ff7a6b"), P("tray", 0, -75, .8, z=510, t0="@milieu", compote=False), P("tray", 380, -75, .8, z=510)],
             ui=[tag("AU MILIEU", t0="@milieu", y=230)]),
        dict(cut="coude", set=dict(name="cantine"), dof=5,
             cam=push("med", 190, 40, 1.15, amt=1.06, zk=.78, sit=True),
             shake=[dict(t="@cogne", dur=.25, amp=10), dict(t="@chaque", dur=.25, amp=10), dict(t="@bouchée", dur=.25, amp=10)],
             items=[A("toi", 0, 40, 1.15, sit=1, holdL="spoon", track=[dict(t=0, act="elbow", side="L", f=1.25), dict(t=0, expr="happy")]),
                    A("voisin", 400, 40, 1.15, sit=1, holdR="spoon",
                      track=[dict(t=0, expr="happy"), dict(t="@cogne", hop=40, expr="surprise", sym="pow", symDur=.5), dict(t="@chaque", hop=40, expr="annoyed", sym="pow", symDur=.5),
                             dict(t="@bouchée", hop=40, expr="angry", sym="anger"), dict(t=0, act="eat", side="R", f=.6)]),
                    P("table", 0, 150, 1.0, z=500, w=1600, h=240, cloth="#ff7a6b"), P("tray", 0, -75, .8, z=510, compote=False), P("tray", 400, -75, .8, z=510)],
             sfx=[sfx("knock", "@cogne", -22), sfx("knock", "@chaque", -22), sfx("knock", "@bouchée", -22)]),
    ])

    # 14 Il renverse sa compote sur son pantalon, et toute la cantine croit qu'il s'est fait pipi dessus.
    S.append([
        dict(set=dict(name="cantine"), dof=5,
             cam=push("med", 400, 40, 1.15, amt=1.1, sit=True),
             items=[A("voisin", 400, 40, 1.15, sit=1, holdR=dict(name="compote", s=.8, dy=-30),
                      track=[dict(t=0, expr="angry"), dict(t=0, act="show", side="R"), dict(t="@renverse", hop=40, expr="shock"),
                             dict(t="@renverse+.1", hold=dict(R=dict(name="compote", s=.8, dy=-30, rot=150)))]),
                    A("toi", 0, 40, 1.15, sit=1, track=[dict(t=0, expr="worried", look=.7)]),
                    P("table", 0, 150, 1.0, z=500, w=1600, h=240, cloth="#ff7a6b"), P("tray", 400, -75, .8, z=510, compote=False)],
             sfx=[sfx("pop", "@renverse+.1", -18)]),
        dict(cut="sur", set=dict(name="cantine"), dof=3,
             cam=push("full", 0, 60, 1.15, amt=1.06),
             punch=[dict(t="@pantalon", amt=.1)],
             items=[A("voisin", 0, 60, 1.15, track=[dict(t=0, expr="shock"), dict(t=0, act="shock"), dict(t="@pantalon", expr="scared", sym="!")]),
                    P("splat", 0, -150, 1.0, z=200, t0="@pantalon", size=.9, pop="@pantalon", color="#e7c65a")],
             sfx=[sfx("pop", "@pantalon", -16)]),
        dict(cut="toute", set=dict(name="cantine"),
             cam=static(0, -660, .78),
             items=[A("voisin", 0, 60, 1.15, ap=dict(), track=[dict(t=0, expr="embarrassed"), dict(t=0, act="hands", rx=-40, ry=-230, lx=40, ly=-230)]),
                    P("splat", 0, -170, 1.0, z=200, size=1.0, color="#e7c65a"),
                    A("t1", -560, 120, 1.1, track=[dict(t=0, expr="laugh"), dict(t=0, act="point", side="L"), dict(t="@croit", act="laugh")]),
                    A("t2", -300, 200, 1.1, track=[dict(t=0, expr="shock"), dict(t="@croit", expr="laugh", act="point", side="L")]),
                    A("t3", 330, 200, 1.1, track=[dict(t=0, expr="laugh"), dict(t=0, act="point", side="R")]),
                    A("t4", 580, 120, 1.1, track=[dict(t=0, expr="laugh"), dict(t=0, act="laugh")]),
                    A("t5", 820, 160, 1.1, track=[dict(t=0, expr="shock"), dict(t=0, act="scared")])],
             ui=[tag("PIPI ?!", t0="@pipi", y=330, size=80, color="#ffd23f")],
             sfx=[sfx("cheer", "@toute", -30)]),
    ])

    # 15 À seize ans, tu prends des cours de guitare.
    S.append([
        dict(set=dict(name="musicroom"),
             cam=[dict(t=0, x=-200, y=-640, z=.85), dict(t="@end", x=0, y=-620, z=.95)],
             items=[A("toi", -900, 60, 1.2, track=[dict(t=0, expr="happy"), dict(t=0, to=-300, dur=.9, gait="walk"), dict(t="@cours", act="wave", side="L", expr="joy")]),
                    A("prof_guitare", 330, 60, 1.2, chest=dict(name="guitar", color="#e06b2d"), track=[dict(t=0, act="strum", side="R"), dict(t=0, expr="joy"), dict(t="@guitare", sym="notes")])],
             ui=[tag("16 ANS", t0=.1, y=230, size=80)], fx=[dict(kind="notes", t0=0, n=14)], sfx=[sfx("pop", .1, -20)]),
    ])

    # 16 Le prof n'a que des guitares de droitier, alors tu joues à l'envers.
    S.append([
        dict(set=dict(name="musicroom"), dof=5,
             cam=push("full", 100, 60, 1.2, amt=1.06),
             items=[A("prof_guitare", 330, 60, 1.2, holdR=dict(name="guitar", s=.7, dx=80, dy=150, color="#4fa3e0"),
                      track=[dict(t=0, expr="talk"), dict(t=0, talk=1.0), dict(t=0, act="give", side="R")]),
                    A("toi", -200, 60, 1.2, track=[dict(t=0, expr="happy"), dict(t="@droitier", expr="worried", sym="sweat")])],
             ui=[tag("DROITIER", t0="@droitier", x=740, y=520, size=58)]),
        dict(cut="alors", set=dict(name="musicroom"), dof=6,
             cam=push("med", 0, 60, 1.2, amt=1.12, dy=60),
             items=[A("toi", 0, 60, 1.2, chest=dict(name="guitar", color="#4fa3e0", lefty=True, upside=True),
                      track=[dict(t=0, expr="focus"), dict(t=0, act="strum", side="L"), dict(t="@l'envers", sym="notes")])],
             ui=[tag("À L'ENVERS", t0="@l'envers", y=330, size=66, rot=0)], fx=[dict(kind="notes", t0="@joues", n=10)]),
    ])

    # 17 Au concert de fin d'année, ton manche cogne celui du guitariste d'à côté, en plein solo.
    S.append([
        dict(set=dict(name="stage", banner="CONCERT DE FIN D'ANNÉE", spots=[-260, 260]),
             cam=[dict(t=0, x=0, y=-820, z=.68), dict(t="@end", x=0, y=-660, z=.85)],
             items=[A("toi", -260, 60, 1.15, chest=dict(name="guitar", color="#4fa3e0", lefty=True), track=[dict(t=0, act="strum", side="L"), dict(t=0, expr="joy")]),
                    A("guitariste", 260, 60, 1.15, chest=dict(name="guitar", color="#e04b5a"), track=[dict(t=0, act="strum", side="R"), dict(t=0, expr="joy")])],
             fx=[dict(kind="notes", t0=0, n=12)], sfx=[sfx("cheer", 0, -30)]),
        dict(cut="manche", set=dict(name="stage", banner="CONCERT DE FIN D'ANNÉE", audience=False, spots=[-200, 200]), dof=5,
             cam=push("med", 0, 60, 1.15, amt=1.06, zk=.85),
             shake=[dict(t="@cogne", dur=.4, amp=24)], punch=[dict(t="@cogne", amt=.15)],
             items=[A("toi", -220, 60, 1.15, chest=dict(name="guitar", color="#4fa3e0", lefty=True),
                      track=[dict(t=0, act="strum", side="L"), dict(t=0, expr="joy"), dict(t=0, to=-150, dur="@cogne", ease="in", gait="slide"),
                             dict(t="@cogne", expr="shock", hop=30), dict(t="@cogne+.1", to=-200, dur=.25, gait="slide")]),
                    A("guitariste", 220, 60, 1.15, chest=dict(name="guitar", color="#e04b5a"),
                      track=[dict(t=0, act="strum", side="R"), dict(t=0, expr="joy"), dict(t="@cogne", expr="shock", hop=30), dict(t="@cogne+.1", to=270, dur=.25, gait="slide")])],
             ui=[UI("sym", sym="pow", t0="@cogne", x=540, y=820)],
             sfx=[sfx("crack", "@cogne", -18)]),
        dict(cut="plein", set=dict(name="stage", banner="CONCERT DE FIN D'ANNÉE", spots=[250]), dof=8,
             cam=push("cu", 270, 60, 1.15, amt=1.08),
             items=[A("guitariste", 270, 60, 1.15, chest=dict(name="guitar", color="#e04b5a"), track=[dict(t=0, expr="furious", look=-.7), dict(t=0, sym="anger")])],
             fx=[dict(kind="vignette", color="rgba(120,0,0,.35)")]),
    ])

    # 18 Au boulot, la souris de l'ordinateur est à droite.
    S.append([
        dict(set=dict(name="office"),
             cam=[dict(t=0, x=0, y=-700, z=.8), dict(t="@souris", x=0, y=-560, z=1.0)],
             items=[A("toi_adult", -800, 60, 1.15, track=[dict(t=0, expr="happy"), dict(t=0, to=0, dur=1.1, gait="walk"), dict(t="@souris", sit=1)]),
                    P("officeDesk", 0, 140, 1.15, z=400), P("computer", 300, -32, 1.0, z=410), P("keyboard", -20, -40, 1.0, z=420),
                    P("mouse", -260, -50, .9, z=420, cableDir=60)],
             ui=[tag("BOULOT", t0=.1, y=230)], sfx=[sfx("pop", .1, -20)]),
        dict(cut="l'ordinateur", set=dict(name="office"), dof=6,
             cam=[dict(t=0, x=-80, y=-80, z=1.45), dict(t="@end", x=-110, y=-80, z=1.6)],
             items=[P("officeDesk", 0, 140, 1.15, z=400), P("computer", 300, -32, 1.0, z=410), P("keyboard", -20, -40, 1.0, z=420),
                    P("mouse", -260, -50, .9, z=420, cableDir=60)],
             ui=[UI("circle", t0="@droite", x=300, y=1000, rx=150, ry=120), tag("À DROITE", t0="@droite", x=320, y=760, size=60)]),
    ])

    # 19 Chaque matin, tu la mets à gauche.
    S.append([
        dict(set=dict(name="office"), dof=4,
             cam=push("full", 0, 60, 1.15, amt=1.06, dy=40, sit=True),
             items=[A("toi_adult", 0, 60, 1.15, sit=1,
                      track=[dict(t=0, expr="determined"), dict(t=0, act="hand", side="L", x=-200, y=-250, **{"in": .4}), dict(t="@mets-.2", hold=dict(L=dict(name="mouse", s=.6, dy=10, cable=False))),
                             dict(t="@mets", act="hand", side="L", x=175, y=-250, **{"in": .45}), dict(t="@gauche", hold=dict(L=None)), dict(t="@gauche", expr="proud")]),
                    P("officeDesk", 0, 140, 1.15, z=400), P("computer", 300, -32, 1.0, z=410), P("keyboard", -20, -40, 1.0, z=420),
                    P("mouse", -260, -50, .9, z=420, t1="@mets-.2", cableDir=60), P("mouse", 200, -50, .9, z=420, t0="@gauche", cableDir=-60)],
             ui=[tag("8H00", t0=.05, x=540, y=230, size=64, color="#ff9f40")]),
    ])

    # 20 Chaque soir, ton collègue la remet à droite.
    S.append([
        dict(set=dict(name="office", night=True), dof=4,
             cam=push("full", 0, 60, 1.15, amt=1.06, dy=40, sit=True),
             items=[A("collegue", 0, 60, 1.15, sit=1,
                      track=[dict(t=0, expr="annoyed"), dict(t="@collègue", act="hand", side="R", x=175, y=-250, **{"in": .4}), dict(t="@remet-.15", hold=dict(R=dict(name="mouse", s=.6, dy=10, cable=False))),
                             dict(t="@remet", act="hand", side="R", x=-220, y=-250, **{"in": .45}), dict(t="@droite", hold=dict(R=None)), dict(t="@droite", expr="smug")]),
                    P("officeDesk", 0, 140, 1.15, z=400), P("computer", 300, -32, 1.0, z=410, screen="#3a4f8a"), P("keyboard", -20, -40, 1.0, z=420),
                    P("mouse", 200, -50, .9, z=420, t1="@remet-.15", cableDir=-60), P("mouse", -260, -50, .9, z=420, t0="@droite", cableDir=60)],
             ui=[tag("18H00", t0=.05, x=540, y=230, size=64, color="#8fb9ff")], fx=[dict(kind="tint", color="rgba(30,40,110,.18)")]),
    ])

    # 21 Un jour, tu colles une étiquette dessus : « propriété d'un gaucher ».
    S.append([
        dict(set=dict(name="office"), dof=5,
             cam=push("med", 0, 60, 1.15, amt=1.08, sit=True),
             items=[A("toi_adult", 0, 60, 1.15, sit=1, holdL=dict(name="label", s=.35, dy=-30, text="", w=200, h=70),
                      track=[dict(t=0, expr="smug"), dict(t=0, act="show", side="L"), dict(t="@colles", act="press", side="L", x=-190, y=-250), dict(t="@étiquette", hold=dict(L=None))]),
                    P("officeDesk", 0, 140, 1.15, z=400), P("computer", 300, -32, 1.0, z=410), P("keyboard", -20, -40, 1.0, z=420),
                    P("mouse", -260, -50, .9, z=420, cableDir=60)]),
        dict(cut="propriété", set=dict(name="plain", color="#dff0e3", dots="#c9e6d1"),
             cam=static(0, -560, 1.0),
             ui=[UI("prop", name="mouse", t0=0, x=540, y=720, s=6.0, rot=-8, label="PROPRIÉTÉ\nD'UN GAUCHER", cableDir=60)],
             punch=[dict(t=0, amt=.1)], sfx=[sfx("pop", 0, -18)]),
    ])

    # 22 Le lendemain, il a collé la sienne : « propriété de l'entreprise ».
    S.append([
        dict(set=dict(name="office"), dof=3,
             cam=push("full", 0, 60, 1.15, amt=1.08, dy=60),
             items=[A("toi_adult", -700, 60, 1.15, track=[dict(t=0, expr="happy"), dict(t=0, to=-120, dur=.7, gait="walk"), dict(t="@collé", expr="shock", sym="!"), dict(t="@collé", act="shock")]),
                    A("collegue", 600, 60, 1.15, holdR=dict(name="mug", s=.7, dy=20, color="#4fa3e0"), track=[dict(t=0, expr="smug", look=-.7), dict(t=0, act="show", side="R")]),
                    P("officeDesk", 0, 140, 1.15, z=400), P("computer", 300, -32, 1.0, z=410), P("keyboard", -20, -40, 1.0, z=420),
                    P("mouse", -260, -50, .9, z=420, cableDir=60, label="…", labelRot=-6)],
             ui=[tag("LE LENDEMAIN", t0=.05, y=230, size=56)]),
        dict(cut="propriété", set=dict(name="plain", color="#dfe6f7", dots="#c9d4ee"),
             cam=static(0, -560, 1.0), shake=[dict(t=.12, dur=.3, amp=14)],
             ui=[UI("prop", name="mouse", t0=0, x=540, y=720, s=6.0, rot=-8, label="PROPRIÉTÉ\nD'UN GAUCHER", label2="PROPRIÉTÉ DE\nL'ENTREPRISE", cableDir=60,
                    pk=dict(label2K=[[0, 0], [.15, 1, "linear"]]))],
             sfx=[sfx("knock", .12, -18)]),
    ])

    # 23 Et puis tu apprends qu'environ une personne sur dix est gauchère.
    S.append([
        dict(set=dict(name="office"), dof=5,
             cam=push("med", 0, 60, 1.15, amt=1.1, sit=True),
             items=[A("toi_adult", 0, 60, 1.15, sit=1, track=[dict(t=0, expr="neutral"), dict(t=0, act="typing"), dict(t="@apprends", act="idle", expr="surprise", sym="idea")]),
                    P("officeDesk", 0, 140, 1.15, z=400), P("keyboard", -20, -40, 1.0, z=420)]),
        dict(cut="personne", set=dict(name="plain", color="#2a3a6e", rays="#ffffff"),
             cam=static(0, -560, 1.0),
             ui=[UI("prop", name="peopleGrid", t0=0, x=540, y=1000, s=1.2, t0p=0, hlAt="@dix", highlight=7),
                 UI("text", text="1 SUR 10", t0="@dix", x=540, y=420, size=120, color="#ff8a2a")],
             sfx=[sfx("sparkle", "@dix", -22)]),
    ])

    # 24 Que Léonard de Vinci écrivait à l'envers, comme dans un miroir.
    S.append([
        dict(set=dict(name="studio"),
             cam=[dict(t=0, **frame("full", 0, 60, 1.2, sit=True, dy=60)), dict(t="@end", **frame("med", 0, 60, 1.2, sit=True, zk=.9))],
             items=[A("leonard", 0, 60, 1.2, sit=1, holdL="quill", track=[dict(t=0, expr="focus"), dict(t=0, act="write", side="L")]),
                    P("table", 0, 150, 1.0, z=400, w=900, top="#8b5a2b", **{"color": "#a8774a"}), P("parchment", 150, -40, .32, z=410, rot=-80)],
             ui=[tag("LÉONARD DE VINCI", t0=.1, y=230, size=58)], fx=[dict(kind="tint", color="rgba(255,190,90,.12)")]),
        dict(cut="comme", set=dict(name="plain", color="#c9a27a"),
             cam=static(0, -560, 1.0),
             ui=[UI("prop", name="parchment", t0=0, x=540, y=820, s=1.5, pk=dict(flipK=[[0, 0], ["@miroir", 0], ["@miroir+.45", 1, "inout"]])),
                 tag("MIROIR", t0="@miroir+.4", y=330, size=70)],
             sfx=[sfx("whoosh", "@miroir", -22)]),
    ])

    # 25 Et qu'il existe une journée des gauchers, le treize août.
    S.append([
        dict(set=dict(name="office"), dof=4,
             cam=push("full", 0, 60, 1.15, amt=1.08),
             items=[A("toi_adult", 0, 60, 1.15, track=[dict(t=0, expr="surprise"), dict(t="@journée", expr="joy", act="cheer")])],
             fx=[dict(kind="confetti", t0="@journée", n=50)]),
        dict(cut="treize", set=dict(name="plain", color="#ff8a2a", rays="#ffffff"),
             cam=static(0, -560, 1.0),
             ui=[UI("prop", name="calendar", t0=0, x=540, y=760, s=1.55, day="13", top="AOÛT", sub="JOURNÉE DES GAUCHERS")],
             fx=[dict(kind="confetti", t0=0, n=60)], sfx=[sfx("sparkle", 0, -20)]),
    ])

    # 26 Alors le treize août, tu apportes un gâteau au bureau.
    S.append([
        dict(set=dict(name="office"),
             cam=[dict(t=0, x=-300, y=-620, z=.85), dict(t="@bureau", x=0, y=-600, z=.95), dict(t="@end", x=0, y=-600, z=1.0)],
             items=[A("toi_adult", -900, 60, 1.15, holdR=dict(name="cake", s=.45, dx=-60, dy=-10, text="13"),
                      track=[dict(t=0, expr="joy"), dict(t=0, act="holdFront", y=-290, w=60), dict(t=0, to=-170, dur=1.3, gait="walk"), dict(t="@bureau", act="hands", rx=-40, ry=-250, lx=40, ly=-250), dict(t="@bureau+.25", hold=dict(R=None)), dict(t="@bureau+.3", act="proud")]),
                    A("collegue", 400, 60, 1.15, sit=1, track=[dict(t=0, act="typing"), dict(t=0, expr="neutral"), dict(t="@gâteau", look=-.8, expr="surprise")]),
                    P("officeDesk", 120, 140, 1.15, z=400), P("cake", -150, -40, .5, z=410, t0="@bureau+.25", text="13"),
                    P("computer", 400, -32, 1.0, z=405)],
             ui=[tag("13 AOÛT", t0=.05, y=230, size=70)]),
    ])

    # 27 Ton collègue te demande ce qu'on fête.
    S.append([
        dict(set=dict(name="office"), dof=6,
             cam=push("med", 360, 60, 1.15, amt=1.08, dy=40),
             items=[A("collegue", 360, 60, 1.15, track=[dict(t=0, expr="confused", look=-.7), dict(t=0, act="shrug"), dict(t="@demande", talk=1.2)]),
                    P("officeDesk", 120, 140, 1.15, z=400), P("cake", -150, -40, .5, z=410, text="13")],
             ui=[UI("bubble", text="On fête quoi ?", t0="@demande", x=520, y=560, size=56)]),
    ])

    # 28 Tu lui tends un couteau pour gaucher.
    S.append([
        dict(set=dict(name="office"), dof=4,
             cam=push("full", 60, 60, 1.15, amt=1.06, dy=40, zk=.85),
             items=[A("toi_adult", -260, 60, 1.15, holdL=dict(name="knife", s=.8, rot=-90, tag="G"),
                      track=[dict(t=0, expr="smug"), dict(t="@tends", act="give", side="L")]),
                    A("collegue", 380, 60, 1.15, track=[dict(t=0, expr="confused", look=-.7), dict(t="@couteau", sym="?")]),
                    P("officeDesk", 60, 140, 1.15, z=400), P("cake", 60, -40, .5, z=410, text="13")]),
        dict(cut="pour", set=dict(name="plain", color="#ffe0e8", dots="#ffc9d6"),
             cam=static(0, -560, 1.0),
             ui=[UI("prop", name="knife", t0=0, x=500, y=760, s=3.2, rot=-60, tag="G"), tag("POUR GAUCHER", t0=.1, y=1380, size=64)],
             sfx=[sfx("sparkle", 0, -24)]),
    ])

    # 29 Il galère cinq minutes, et il finit par écraser le gâteau.
    S.append([
        dict(set=dict(name="office"), dof=5,
             cam=push("med", 60, 60, 1.15, amt=1.08, dy=120, zk=.8),
             items=[A("collegue", 60, 60, 1.15, holdR=dict(name="knife", s=.8, rot=-90, tag="G"),
                      track=[dict(t=0, expr="focus"), dict(t=0, act="saw", side="R"), dict(t="@cinq", expr="furious", sym="sweat")]),
                    P("officeDesk", 60, 140, 1.15, z=400), P("cake", 60, -40, .5, z=410, text="13")],
             ui=[tag("5 MINUTES PLUS TARD", t0="@cinq", y=230, size=54)]),
        dict(cut="écraser", set=dict(name="office"), dof=4,
             cam=push("full", 60, 60, 1.15, amt=1.06, dy=60),
             shake=[dict(t="@écraser+.15", dur=.4, amp=26)], punch=[dict(t="@écraser+.15", amt=.12)],
             items=[A("collegue", 60, 60, 1.15, track=[dict(t=0, expr="furious"), dict(t=0, act="slam", f=1.4)]),
                    A("toi_adult", -480, 60, 1.15, track=[dict(t=0, expr="neutral", look=.7), dict(t="@écraser+.15", expr="shock", act="shock")]),
                    P("officeDesk", 60, 140, 1.15, z=400),
                    P("cake", 60, -40, .5, z=410, text="13", pk=dict(squash=[[0, 0], ["@écraser+.1", 0], ["@écraser+.2", 1, "out"]]))],
             fx=[dict(kind="flash", t0="@écraser+.15", dur=.2, amt=.5)], sfx=[sfx("boom", "@écraser+.15", -22)]),
    ])

    # 30 Et là, tu lui dis : « Bienvenue dans ma vie. »
    S.append([
        dict(set=dict(name="office"), dof=4,
             cam=push("full", 0, 60, 1.15, amt=1.06, dy=40, zk=.85),
             items=[A("collegue", 300, 60, 1.15, holdR=dict(name="knife", s=.8, rot=-90, tag="G"), track=[dict(t=0, expr="cry")]),
                    A("toi_adult", -280, 60, 1.15, track=[dict(t=0, expr="smug", look=.6), dict(t="@dis", act="hips"), dict(t="@dis", talk=1.5)]),
                    P("officeDesk", 60, 140, 1.15, z=400), P("cake", 60, -40, .5, z=410, text="13", squash=1)]),
        dict(cut="Bienvenue", set=dict(name="office"), dof=8,
             cam=push("cu", 0, 60, 1.15, amt=1.1),
             items=[A("toi_adult", 0, 60, 1.15, track=[dict(t=0, expr="smug", look=.3), dict(t=0, talk=1.0), dict(t=0, act="talk", side="L")])],
             ui=[UI("bubble", text="Bienvenue\ndans ma vie.", t0=0, x=560, y=520, size=58)]),
    ])

    # 31 Et toi, t'es gaucher ou droitier ?
    S.append([
        dict(set=dict(name="plain", color="#2fb59a", dots="#46c4aa"), dof=0,
             cam=push("med", 0, 60, 1.15, amt=1.06, dy=40, zk=.85),
             items=[A("toi_adult", 0, 60, 1.15, track=[dict(t=0, expr="happy"), dict(t=0, talk=.6), dict(t="@gaucher", act="raiseHand", side="L", expr="joy"),
                                                          dict(t="@droitier", act="raiseHand", side="R", expr="surprise")])],
             ui=[tag("GAUCHER", t0="@gaucher", x=800, y=420, size=58, tilt=6), tag("DROITIER", t0="@droitier", x=280, y=420, size=58, tilt=-6)],
             sfx=[sfx("pop", "@gaucher", -18), sfx("pop", "@droitier", -18)]),
    ])
    return S
