"""« Pourquoi c'est horrible d'être le plus grand de la classe ? » — shot list, cued on the spoken words.

Same conventions as projects2d/gaucher/direction.py: one list of shots per script sentence, a shot starts on its
"cut" word, times are seconds from the shot start or word cues ("@word", "@word#2", "@word.end", "@word+0.2").
The hero ("toi", teal) is always drawn taller than everyone else with the rig's `tall` factor.
"""

# ------------------------------------------------------------------ cast
TEAL = "#2fb59a"
HAIR = dict(style="swept", color="#6b3e26")
KID_TALL, TEEN_TALL = 1.4, 1.3
CAST = {
    # the hero at 6, 9 and 15 — always the tallest
    "toi6": dict(gender="m", kid=True, tall=KID_TALL, skin="light", hair=HAIR,
                 top=dict(style="tee", color=TEAL, sleeve="short", logo="star"), bottom=dict(style="shorts", color="#3f6fb0"), shoes="#f3f1ec"),
    "toi6s": dict(gender="m", kid=True, skin="light", hair=HAIR,
                  top=dict(style="tee", color=TEAL, sleeve="short", logo="star"), bottom=dict(style="shorts", color="#3f6fb0"), shoes="#f3f1ec"),
    "toi9": dict(gender="m", kid=True, tall=1.5, skin="light", hair=HAIR,
                 top=dict(style="hoodie", color=TEAL), bottom=dict(style="pants", color="#3d4a73"), shoes="#f3f1ec"),
    "toi": dict(gender="m", tall=TEEN_TALL, skin="light", hair=HAIR,
                top=dict(style="hoodie", color=TEAL), bottom=dict(style="pants", color="#3d4a73"), shoes="#f3f1ec"),
    "maitresse": dict(gender="f", skin="medium", hair=dict(style="bun_top", color="#5a3825"), glasses="#7a4a2a",
                      top=dict(style="sweater", color="#f48fb1"), bottom=dict(style="skirt", color="#7b5fd6"), shoes="#c0392b"),
    "prof": dict(gender="m", skin="tan", hair=dict(style="bald_sides", color="#9a9a9a"), mustache=True, glasses="#333333",
                 top=dict(style="blazer", color="#8b5a2b", inner="#ffffff", tie="#c0392b"), bottom=dict(color="#4a4f5c"), shoes="#3a2a1a"),
    "photographe": dict(gender="m", skin="brown", hair=dict(style="short", color="#2b1d14"), beard="stubble", hat=dict(type="cap", color="#e8433b"),
                        top=dict(style="vneck", color="#ffd23f"), bottom=dict(color="#45506e")),
    "dame": dict(gender="f", skin="light", hair=dict(style="bob", color="#a0522d"), earrings="#ffd23f",
                 top=dict(style="blazer", color="#a77bd8", inner="#ffffff"), bottom=dict(style="skirt", color="#45506e"), shoes="#2b2b30"),
    # classmates (CP, then 9 years old)
    "k1": dict(gender="f", kid=True, skin="tan", hair=dict(style="buns", color="#5a3825"), top=dict(style="tee", color="#ff7a6b", sleeve="short"), bottom=dict(style="skirt", color="#4fa3e0")),
    "k2": dict(gender="m", kid=True, skin="dark", hair=dict(style="curly", color="#1d140e"), top=dict(style="tee", color="#ffd23f", sleeve="short"), bottom=dict(style="shorts", color="#3d4a73")),
    "k3": dict(gender="f", kid=True, skin="light", hair=dict(style="braids", color="#d9a441"), top=dict(style="sweater", color="#a77bd8"), bottom=dict(color="#3d4a73")),
    "k4": dict(gender="m", kid=True, skin="medium", hair=dict(style="spiky", color="#3b2a20"), top=dict(style="tee", color="#58b368", sleeve="short"), bottom=dict(style="shorts", color="#8b5a2b")),
    "k5": dict(gender="f", kid=True, skin="brown", hair=dict(style="ponytail", color="#1d140e", tie="#ff7a6b"), top=dict(style="tee", color="#4fa3e0", sleeve="short"), bottom=dict(style="skirt", color="#ffd23f")),
    # collège classmates (a bit taller than kids, still far below the hero)
    "c1": dict(gender="m", kid=True, tall=1.12, skin="dark", hair=dict(style="curly", color="#1d140e"), top=dict(style="tee", color="#ffd23f", sleeve="short"), bottom=dict(color="#3d4a73")),
    "c2": dict(gender="f", kid=True, tall=1.12, skin="light", hair=dict(style="braids", color="#d9a441"), top=dict(style="sweater", color="#a77bd8"), bottom=dict(color="#3d4a73")),
    "c3": dict(gender="m", kid=True, tall=1.12, skin="medium", hair=dict(style="spiky", color="#3b2a20"), top=dict(style="tee", color="#58b368", sleeve="short"), bottom=dict(style="shorts", color="#8b5a2b")),
    "c4": dict(gender="f", kid=True, tall=1.12, skin="tan", hair=dict(style="buns", color="#5a3825"), top=dict(style="tee", color="#ff7a6b", sleeve="short"), bottom=dict(color="#4fa3e0")),
    # lycée
    "t1": dict(gender="f", skin="medium", hair=dict(style="long", color="#3b2a20"), top=dict(style="sweater", color="#ff9f80"), bottom=dict(color="#3d4a73")),
    "t2": dict(gender="m", skin="light", hair=dict(style="spiky", color="#d9a441"), top=dict(style="jacket", color="#4fa3e0", inner="#ffffff"), bottom=dict(color="#2b2b30")),
    "t3": dict(gender="f", skin="brown", hair=dict(style="buns", color="#1d140e"), top=dict(style="tee", color="#ffd23f", sleeve="short"), bottom=dict(color="#3f6fb0")),
    "t4": dict(gender="m", skin="tan", hair=dict(style="short", color="#1d140e"), top=dict(style="sweater", color="#e8433b"), bottom=dict(color="#45506e")),
}

SUBS = dict(size=64, weight=700, y=0.615, outline=7, shadow=10, max_words=2, max_chars=14, pop=True, punct=True)

KIDTALL = {"toi6": KID_TALL, "toi9": 1.5, "c1": 1.12, "c2": 1.12, "c3": 1.12, "c4": 1.12}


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


KID = dict(kid=True, tall=KID_TALL)   # framing helpers for the 6-year-old hero
KID9 = dict(kid=True, tall=1.5)
TEEN = dict(tall=TEEN_TALL)


def line_up(names, x0, step, y=70, s=1.25, look_at=None, extra=None):
    out = []
    for i, n in enumerate(names):
        x = x0 + i * step
        tr = [dict(t=0, expr="happy")]
        if look_at is not None:
            tr.append(dict(t=0, look=.7 if look_at > x else -.7, lookY=-.5))
        if extra and n in extra: tr += extra[n]
        out.append(A(n, x, y, s, track=tr))
    return out


# ------------------------------------------------------------------ shots
def direction():
    S = []

    # 0 Pourquoi c'est horrible d'être le plus grand de la classe ?  — HOOK: tilt up from the kids to the hero
    S.append([
        dict(set=dict(name="classroom", board="CP"), dof=0,
             cam=[dict(t=0, x=0, y=-330, z=1.35), dict(t="@grand", x=0, y=-700, z=1.05, ease="inout")],
             items=line_up(["k1", "k2"], -560, 240, look_at=0) + line_up(["k4", "k5"], 320, 240, look_at=0) +
                   [A("toi6", 0, 70, 1.25, track=[dict(t=0, expr="annoyed"), dict(t="@horrible", expr="sad"), dict(t="@horrible", act="shrug")])],
             sfx=[sfx("whoosh", 0, -26)]),
        dict(cut="grand", set=dict(name="classroom", board="CP"), dof=5,
             cam=push("full", 0, 70, 1.25, amt=1.1, **KID),
             punch=[dict(t=0, amt=.1)],
             items=line_up(["k1", "k2"], -560, 240, look_at=0) + line_up(["k4", "k5"], 320, 240, look_at=0) +
                   [A("toi6", 0, 70, 1.25, track=[dict(t=0, expr="sad"), dict(t=0, act="hips"), dict(t="@classe", sym="sweat")])],
             ui=[tag("LE PLUS GRAND", t0=0, y=230, size=80)], sfx=[sfx("pop", 0, -18)]),
    ])

    # 1 À 6 ans, tu entres en CP.
    S.append([
        dict(set=dict(name="classroom", board="CP"),
             cam=[dict(t=0, x=-200, y=-640, z=.82), dict(t="@end", x=-60, y=-620, z=.9)],
             items=[A("toi6", -900, 70, 1.25, track=[dict(t=0, expr="joy"), dict(t=0, to=-200, dur=1.1, gait="walk"), dict(t="@CP", act="wave", side="L")]),
                    A("k1", 300, 90, 1.25, sit=1, track=[dict(t=0, look=-.8), dict(t="@entres", sym="!")]), P("desk", 300, 150, 1.05, z=300),
                    A("k2", 760, 90, 1.25, sit=1, track=[dict(t=0, look=-.8), dict(t="@CP", expr="surprise")]), P("desk", 760, 150, 1.05, z=300)],
             ui=[tag("6 ANS", t0=.05, y=230, size=90)], sfx=[sfx("pop", .05, -20), sfx("steps", 0, -28)]),
    ])

    # 2 Tu es déjà plus grand que presque tous les autres enfants.
    S.append([
        dict(set=dict(name="classroom", board="CP"), dof=5,
             cam=push("med", 0, 70, 1.25, amt=1.08, **KID),
             items=[A("toi6", 0, 70, 1.25, track=[dict(t=0, expr="surprise"), dict(t="@grand", act="pointUp", side="L"), dict(t="@grand", expr="proud")])],
             sfx=[sfx("pop", "@grand", -22)]),
        dict(cut="presque", set=dict(name="classroom", board="CP"),
             cam=[dict(t=0, x=-420, y=-560, z=.95), dict(t="@end", x=300, y=-600, z=.95, ease="inout")],
             items=line_up(["k1", "k2", "k3"], -820, 230, look_at=500) +
                   [A("k4", -130, 70, 1.25, track=[dict(t=0, expr="determined"), dict(t="@presque+.2", hop=1), dict(t=0, act="armsUp")]),
                    A("k5", 110, 70, 1.25, track=[dict(t=0, expr="happy", look=.7, lookY=-.5)]),
                    A("toi6", 440, 70, 1.25, track=[dict(t=0, expr="smug", look=-.5), dict(t=0, act="hips")])],
             ui=[UI("arrow", t0="@tous", x=900, y=560, dir=180, len=130)]),
    ])

    # 3 Au début, tu ne comprends pas.
    S.append([
        dict(set=dict(name="classroom", board="CP"), dof=8,
             cam=push("cu", 0, 70, 1.25, amt=1.1, **KID),
             items=[A("toi6", 0, 70, 1.25, track=[dict(t=0, expr="confused"), dict(t=0, act="lookAround"), dict(t="@comprends", sym="?"), dict(t="@comprends", act="think", side="R")])]),
    ])

    # 4 Tu penses que c'est normal.
    S.append([
        dict(set=dict(name="classroom", board="CP"), dof=6,
             cam=push("med", 0, 70, 1.25, amt=1.06, **KID),
             items=[A("toi6", 0, 70, 1.25, track=[dict(t=0, expr="happy"), dict(t=0, act="shrug"), dict(t="@normal", expr="joy")])],
             ui=[tag("NORMAL", t0="@normal", y=380, size=70, tilt=-5)]),
    ])

    # 5 Mais très vite, tu deviens le repère de la classe.
    S.append([
        dict(set=dict(name="classroom", board="CP"),
             cam=[dict(t=0, x=0, y=-620, z=.8), dict(t="@end", x=0, y=-620, z=.86)],
             items=[A("toi6", 0, 70, 1.25, track=[dict(t=0, expr="neutral"), dict(t="@deviens", expr="surprise")]),
                    A("k1", -900, 70, 1.25, track=[dict(t=0, expr="joy"), dict(t=0, to=-330, dur=.8, gait="run"), dict(t=.8, act="point", side="L", up=True)]),
                    A("k2", 950, 70, 1.25, track=[dict(t=0, expr="joy"), dict(t=.1, to=330, dur=.8, gait="run"), dict(t=.9, act="point", side="R", up=True)]),
                    A("k5", -1100, 90, 1.25, track=[dict(t=0, expr="happy"), dict(t=.2, to=-560, dur=.9, gait="run"), dict(t=1.1, act="wave", side="L")])],
             sfx=[sfx("steps", 0, -26)]),
        dict(cut="repère", set=dict(name="classroom", board="CP"), dof=4,
             cam=push("full", 0, 70, 1.25, amt=1.08, **KID),
             items=[A("toi6", 0, 70, 1.25, track=[dict(t=0, expr="confused"), dict(t=0, act="shrug")]),
                    A("k1", -330, 70, 1.25, track=[dict(t=0, expr="joy"), dict(t=0, act="point", side="L", up=True)]),
                    A("k2", 330, 70, 1.25, track=[dict(t=0, expr="joy"), dict(t=0, act="point", side="R", up=True)])],
             ui=[UI("arrow", t0=0, x=540, y=300, dir=90, len=120), tag("LE REPÈRE", t0=0, y=200, size=72)],
             sfx=[sfx("pop", 0, -18)]),
    ])

    # 6 Quand la maîtresse cherche quelqu'un pour attraper un livre en haut de l'armoire, c'est toi.
    S.append([
        dict(set=dict(name="classroom", board="Lecture"),
             cam=[dict(t=0, x=150, y=-700, z=.78), dict(t="@end", x=150, y=-700, z=.84)],
             items=[P("armoire", 520, 60, .78, z=10),
                    A("maitresse", 120, 60, 1.25, track=[dict(t=0, expr="worried"), dict(t=0, act="lookAround"), dict(t="@attraper", act="pointUp", side="L")]),
                    A("k2", -420, 90, 1.25, sit=1, track=[dict(t=0, expr="neutral")]), P("desk", -420, 150, 1.05, z=300)]),
        dict(cut="haut", set=dict(name="classroom", board="Lecture"), dof=0,
             cam=static(520, -620, 1.3, 1.08),
             items=[P("armoire", 520, 60, .78, z=10)],
             ui=[UI("circle", t0="@armoire", x=585, y=840, rx=170, ry=100)]),
        dict(cut="c'est", set=dict(name="classroom", board="Lecture"),
             cam=[dict(t=0, x=260, y=-660, z=.9), dict(t="@end+.4", x=300, y=-660, z=.96)],
             items=[P("armoire", 520, 60, .78, z=10, pk=dict(book=[[0, 1], ["@toi+.25", 0]])),
                    A("toi6", 270, 70, 1.25, track=[dict(t=0, expr="annoyed"), dict(t=0, act="reach", side="L", x=200, y=-600),
                                                   dict(t="@toi+.25", hold=dict(L=dict(name="book", s=.8))), dict(t="@toi+.3", act="show", side="L")]),
                    A("maitresse", -120, 60, 1.25, track=[dict(t=0, expr="joy"), dict(t=0, act="point", side="L"), dict(t="@toi+.3", act="clap")])],
             sfx=[sfx("pop", "@toi+.25", -20)]),
    ])

    # 7 Quand il faut déplacer une table, c'est encore toi.
    S.append([
        dict(set=dict(name="classroom", board="Lecture"), dof=3,
             cam=push("full", 100, 60, 1.25, amt=1.06),
             items=[A("maitresse", 280, 60, 1.25, track=[dict(t=0, expr="determined"), dict(t=0, act="point", side="R"), dict(t="@table", look=-.6)]),
                    P("desk", -140, 150, 1.1, z=300)],
             ui=[UI("arrow", t0="@table", x=360, y=1100, dir=0, len=120)]),
        dict(cut="c'est", set=dict(name="classroom", board="Lecture"),
             cam=[dict(t=0, x=-100, y=-620, z=.82), dict(t="@end+.3", x=200, y=-620, z=.86)],
             items=[A("toi6", -500, 70, 1.25, track=[dict(t=0, expr="annoyed"), dict(t=0, act="holdFront", y=-330, w=120), dict(t=0, to=420, dur=1.6, gait="walk"),
                                                    dict(t="@encore", sym="sweat")]),
                    P("desk", -500, -150, 1.0, z=200, keys=[dict(t=0, x=-500, y=-150), dict(t=1.6, x=420, y=-150, ease="linear")]),
                    A("k1", -820, 90, 1.25, sit=1, track=[dict(t=0, expr="happy", look=.8)]),
                    A("k4", 820, 90, 1.25, sit=1, track=[dict(t=0, expr="happy", look=-.8), dict(t=0, act="clap")])],
             ui=[tag("ENCORE TOI", t0="@encore", y=230, size=72)], sfx=[sfx("pop", "@encore", -20)]),
    ])

    # 8 Et pendant les photos de classe, tu connais déjà ta place : tout au fond, debout, juste à côté du mur.
    S.append([
        dict(set=dict(name="schoolyard"), dof=3,
             cam=push("med", -100, 60, 1.2, amt=1.08, dy=60),
             items=[P("camera", -100, 60, 1.2, z=200),
                    A("photographe", 120, 60, 1.2, z=150, track=[dict(t=0, expr="joy"), dict(t=0, act="press", side="L", x=150, y=-420), dict(t=0, look=-.3)])],
             fx=[dict(kind="flash", t0="@photos", dur=.25, amt=.8)], sfx=[sfx("pop", "@photos", -16)]),
        dict(cut="tu", set=dict(name="schoolyard"),
             cam=[dict(t=0, x=-100, y=-640, z=.82), dict(t="@end", x=200, y=-640, z=.86)],
             items=[A("toi6", -450, 70, 1.25, track=[dict(t=0, expr="sad"), dict(t=0, back=True), dict(t=0, to=560, dur=1.4, gait="walk")]),
                    P("bench", -200, 160, 1.0, z=150),
                    A("k1", -500, 150, 1.0, sit=1, track=[dict(t=0, expr="joy")]), A("k2", -200, 150, 1.0, sit=1, track=[dict(t=0, expr="joy")]),
                    A("k5", 100, 150, 1.0, sit=1, track=[dict(t=0, expr="happy")])]),
        dict(cut="tout", set=dict(name="schoolyard"), dof=0,
             cam=[dict(t=0, x=60, y=-640, z=.95), dict(t="@mur", x=400, y=-700, z=1.05, ease="inout"), dict(t="@end", x=420, y=-700, z=1.08)],
             items=[A("k3", -380, 40, 1.15, track=[dict(t=0, expr="joy")]), A("k4", -120, 40, 1.15, track=[dict(t=0, expr="happy")]),
                    A("toi6", 600, 40, 1.15, track=[dict(t=0, expr="annoyed"), dict(t="@debout", act="crossArms"), dict(t="@mur", look=.6)]),
                    P("bench", -100, 170, 1.0, z=150),
                    A("k1", -440, 170, 1.0, sit=1, track=[dict(t=0, expr="joy")]), A("k2", -160, 170, 1.0, sit=1, track=[dict(t=0, expr="laugh")]),
                    A("k5", 130, 170, 1.0, sit=1, track=[dict(t=0, expr="happy")])],
             ui=[tag("AU FOND", t0="@fond", x=300, y=330, size=58, tilt=-5), tag("DEBOUT", t0="@debout", x=620, y=420, size=58, tilt=5),
                 UI("arrow", t0="@mur", x=1000, y=700, dir=180, len=110)],
             fx=[dict(kind="flash", t0="@end-.15", dur=.2, amt=.7)], sfx=[sfx("pop", "@fond", -22), sfx("pop", "@debout", -22)]),
    ])

    # 9 À 9 ans, les autres commencent à te donner des surnoms.
    S.append([
        dict(set=dict(name="schoolyard", wallX=1300),
             cam=[dict(t=0, x=0, y=-700, z=.78), dict(t="@end", x=60, y=-700, z=.84)],
             items=[A("toi9", 380, 60, 1.25, track=[dict(t=0, expr="neutral"), dict(t="@surnoms", look=-.7, expr="worried")]),
                    A("k1", -560, 70, 1.25, track=[dict(t=0, expr="smug", look=.7), dict(t=0, act="talk", side="R")]),
                    A("k2", -260, 70, 1.25, track=[dict(t=0, expr="laugh", look=-.7), dict(t="@donner", act="laugh")])],
             ui=[tag("9 ANS", t0=.05, y=230, size=90)], sfx=[sfx("pop", .05, -20)]),
        dict(cut="surnoms", set=dict(name="schoolyard", wallX=1300), dof=5,
             cam=push("med", -400, 70, 1.25, amt=1.08, kid=True, dx=0),
             items=[A("k1", -560, 70, 1.25, track=[dict(t=0, expr="smug", look=.8), dict(t=0, act="point", side="L")]),
                    A("k2", -260, 70, 1.25, track=[dict(t=0, expr="laugh", look=.7), dict(t=0, act="laugh")])]),
    ])

    # 10 « Hé, le géant ! »
    S.append([
        dict(set=dict(name="schoolyard", wallX=1300),
             cam=[dict(t=0, x=20, y=-600, z=.86), dict(t="@géant", x=20, y=-640, z=.92, ease="out")],
             punch=[dict(t="@géant", amt=.12)],
             items=[A("k2", -330, 70, 1.25, track=[dict(t=0, expr="laugh", look=.8, lookY=-.5), dict(t=0, act="pointUp", side="L"), dict(t=0, talk=1.0)]),
                    A("toi9", 380, 60, 1.25, track=[dict(t=0, expr="surprise", look=-.6), dict(t="@géant", sym="!")])],
             ui=[bubble("Hé, le géant !", 0, 330, 520, 62)], sfx=[sfx("pop", "@géant", -18)]),
    ])

    # 11 Tu rigoles, mais tu aimerais bien passer inaperçu de temps en temps.
    S.append([
        dict(set=dict(name="schoolyard", wallX=1300), dof=5,
             cam=push("med", 0, 60, 1.25, amt=1.08, **KID9),
             items=[A("toi9", 0, 60, 1.25, track=[dict(t=0, expr="laugh"), dict(t=0, act="laugh")])]),
        dict(cut="mais", set=dict(name="schoolyard", wallX=1300),
             cam=[dict(t=0, x=100, y=-620, z=.9), dict(t="@end", x=100, y=-620, z=.96)],
             items=[P("plant", 120, 70, 1.6, z=400, scale=1.6),
                    A("toi9", 120, 40, 1.25, track=[dict(t=0, expr="worried"), dict(t="@passer", act="sneak"), dict(t="@passer", squash=.86), dict(t="@inaperçu", sym="sweat"),
                                                   dict(t="@inaperçu", look=-.5)]),
                    A("k1", -560, 70, 1.25, track=[dict(t=0, expr="laugh", look=.8), dict(t="@inaperçu", act="point", side="L")]),
                    A("k2", -280, 70, 1.25, track=[dict(t=0, expr="smug", look=.8), dict(t="@temps", act="wave", side="L")])],
             ui=[tag("INAPERÇU ?", t0="@inaperçu", y=230, size=70)], sfx=[sfx("pop", "@inaperçu", -20)]),
    ])

    # 12 Au collège, ça devient encore pire.
    S.append([
        dict(set=dict(name="classroom", board="6e B", wall="#e0ecfa", wainscot="#9dc3e6"),
             cam=[dict(t=0, x=0, y=-640, z=.8), dict(t="@end", x=0, y=-640, z=.86)],
             items=[A("c1", -560, 90, 1.25, sit=1, track=[dict(t=0, expr="neutral", look=.5)]), P("desk", -560, 150, 1.05, z=300),
                    A("toi", 0, 90, 1.3, sit=1, track=[dict(t=0, expr="neutral"), dict(t="@pire", expr="annoyed")]), P("desk", 0, 150, 1.05, z=300),
                    A("c2", 560, 90, 1.25, sit=1, track=[dict(t=0, expr="neutral", look=-.5)]), P("desk", 560, 150, 1.05, z=300)],
             ui=[tag("COLLÈGE", t0=.05, y=230, size=86)], sfx=[sfx("pop", .05, -20)]),
        dict(cut="pire", set=dict(name="classroom", board="6e B", wall="#e0ecfa", wainscot="#9dc3e6"), dof=5,
             cam=push("med", 0, 90, 1.3, amt=1.12, sit=True, **TEEN),
             shake=[dict(t=0, dur=.3, amp=18)], punch=[dict(t=0, amt=.1)],
             items=[A("toi", 0, 90, 1.3, sit=1, track=[dict(t=0, expr="annoyed"), dict(t=0, act="crossArms"), dict(t=.1, sym="anger")]), P("desk", 0, 150, 1.05, z=300)],
             sfx=[sfx("boom", 0, -26)]),
    ])

    # 13 Les professeurs pensent que tu es plus âgé que les autres.
    S.append([
        dict(set=dict(name="classroom", board="6e B", wall="#e0ecfa", wainscot="#9dc3e6"), dof=5,
             cam=push("med", 200, 60, 1.2, amt=1.08),
             items=[A("prof", 200, 60, 1.2, track=[dict(t=0, expr="confused", look=-.6), dict(t="@pensent", act="think", side="R")])],
             ui=[bubble("Il redouble\ncombien de fois ?", "@pensent", 420, 480, 46)]),
        dict(cut="plus", set=dict(name="classroom", board="6e B", wall="#e0ecfa", wainscot="#9dc3e6"),
             cam=[dict(t=0, x=0, y=-560, z=.95), dict(t="@end", x=0, y=-580, z=1.0)],
             items=[A("c3", -400, 90, 1.25, sit=1, track=[dict(t=0, expr="happy")]), P("desk", -400, 150, 1.05, z=300),
                    A("toi", 200, 90, 1.3, sit=1, track=[dict(t=0, expr="annoyed"), dict(t="@âgé", sym="sweat")]), P("desk", 200, 150, 1.05, z=300),
                    A("c4", 620, 90, 1.25, sit=1, track=[dict(t=0, expr="happy")]), P("desk", 620, 150, 1.05, z=300)],
             ui=[tag("11 ANS", t0="@âgé", x=170, y=1020, size=54, tilt=-4), tag("18 ANS ?", t0="@âgé", x=600, y=300, size=64, tilt=5)],
             sfx=[sfx("pop", "@âgé", -20)]),
    ])

    # 14 Certains te demandent même si tu es dans la bonne classe.
    S.append([
        dict(set=dict(name="classroom", board="6e B", wall="#e0ecfa", wainscot="#9dc3e6"),
             cam=push("full", 0, 60, 1.15, amt=1.06, zk=.8, **TEEN),
             items=[A("prof", -300, 60, 1.05, track=[dict(t=0, expr="confused", look=.7), dict(t=0, act="talk", side="L"), dict(t="@demandent", talk=1.6)]),
                    A("toi", 280, 60, 1.15, track=[dict(t=0, expr="neutral", look=-.6), dict(t="@classe", act="facepalm", side="L"), dict(t="@classe", expr="annoyed")])],
             ui=[bubble("Tu es sûr\nd'être en 6e ?", "@demandent", 330, 470, 50)]),
    ])

    # 15 Et quand tu joues au foot, on te met systématiquement en défense.
    S.append([
        dict(set=dict(name="field"),
             cam=[dict(t=0, x=0, y=-640, z=.8), dict(t="@end", x=0, y=-640, z=.86)],
             items=[A("c1", -560, 70, 1.25, track=[dict(t=0, expr="joy"), dict(t=0, act="cheer")]),
                    A("c3", -250, 70, 1.25, track=[dict(t=0, expr="joy"), dict(t=0, hop=1)]),
                    A("toi", 300, 60, 1.15, track=[dict(t=0, expr="joy"), dict(t=0, act="armsUp")]),
                    P("ball", -20, 20, 1.0, z=500, keys=[dict(t=0, x=-600, y=10, rot=0), dict(t="@foot", x=-20, y=20, rot=360, ease="out")])],
             ui=[tag("FOOT", t0="@foot", y=230, size=90)], sfx=[sfx("pop", "@foot", -20)]),
        dict(cut="on", set=dict(name="field"), dof=4,
             cam=push("med", -150, 70, 1.25, amt=1.08, kid=True, tall=1.12),
             items=[A("c1", -150, 70, 1.25, track=[dict(t=0, expr="determined", look=.7), dict(t=0, act="point", side="L"), dict(t=0, talk=1.4)])],
             ui=[bubble("Toi, en défense !", 0, 560, 470, 56)]),
        dict(cut="défense", set=dict(name="field"),
             cam=push("full", 0, 60, 1.15, amt=1.06, zk=.85, **TEEN),
             items=[P("goal", 0, 40, 1.0, z=10),
                    A("toi", 0, 60, 1.15, track=[dict(t=0, expr="annoyed"), dict(t=0, act="crossArms"), dict(t=.4, sym="zzz")])],
             ui=[tag("DÉFENSE", t0=0, y=230, size=86)], sfx=[sfx("pop", 0, -18)]),
    ])

    # 16 Apparemment, ta taille est devenue ton seul talent officiel.
    S.append([
        dict(set=dict(name="plain", color="#ffcf3a", rays="#ffffff"), dof=0,
             cam=push("full", 0, 60, 1.0, amt=1.08, zk=.9, **TEEN),
             items=[A("toi", 0, 60, 1.0, holdL=dict(name="trophy", s=.9, dy=40),
                      track=[dict(t=0, expr="annoyed"), dict(t=0, act="hand", side="L", x=240, y=-400), dict(t="@talent", expr="smug")])],
             ui=[tag("TALENT OFFICIEL :", t0="@talent", y=230, size=58), tag("ÊTRE GRAND", t0="@officiel", y=330, size=72, tilt=-4)],
             fx=[dict(kind="confetti", t0="@talent", n=40)], sfx=[sfx("sparkle", "@talent", -22)]),
    ])

    # 17 Au lycée, tu espères enfin être comme tout le monde.
    S.append([
        dict(set=dict(name="hallway", sign="LYCÉE"),
             cam=[dict(t=0, x=-200, y=-700, z=.78), dict(t="@end", x=0, y=-700, z=.84)],
             items=[A("toi", -900, 60, 1.0, track=[dict(t=0, expr="joy"), dict(t=0, to=-60, dur=1.2, gait="walk"), dict(t="@espères", act="hands", rx=-30, ry=-330, lx=30, ly=-330),
                                                 dict(t="@espères", sym="heart")]),
                    A("t1", 480, 60, 1.0, track=[dict(t=0, expr="happy", look=.5)]), A("t3", 800, 60, 1.0, track=[dict(t=0, expr="joy", look=-.5), dict(t=0, act="talk")])],
             ui=[tag("LYCÉE", t0=.05, y=230, size=90)], sfx=[sfx("pop", .05, -20)]),
        dict(cut="comme", set=dict(name="plain", color="#ffd9e6", dots="#ffc2d6"), dof=0,
             cam=[dict(t=0, x=0, y=-560, z=.9), dict(t="@end", x=0, y=-560, z=.96)],
             items=[A("t2", -420, 60, 1.0, track=[dict(t=0, expr="joy")]),
                    A("toi", 0, 60, 1.0, ap=dict(tall=1.0), track=[dict(t=0, expr="love"), dict(t=0, act="hug")]),
                    A("t1", 420, 60, 1.0, track=[dict(t=0, expr="joy")])],
             fx=[dict(kind="hearts", t0=0)], sfx=[sfx("sparkle", 0, -24)]),
    ])

    # 18 Mais non.  — he walks into the door frame
    S.append([
        dict(set=dict(name="hallway", sign="LYCÉE"), dof=0,
             cam=push("full", 0, 60, 1.0, amt=1.06, zk=.9, **TEEN),
             shake=[dict(t=.12, dur=.35, amp=26)], punch=[dict(t=.12, amt=.14)],
             items=[P("doorway", 0, 60, 1.0, z=10, h=700, inside="#4a5e7a"),
                    A("toi", 0, 60, 1.0, track=[dict(t=0, expr="joy"), dict(t=.12, expr="pain", sym="pow"), dict(t=.12, act="facepalm", side="R"), dict(t=.12, squash=.94)]),
                    P("doorway", 0, 60, 1.0, z=900, h=700, beamOnly=True)],
             sfx=[sfx("boom", .12, -18)]),
    ])

    # 19 Dans les couloirs, on te prend encore pour un terminale alors que tu es en seconde.
    S.append([
        dict(set=dict(name="hallway"),
             cam=[dict(t=0, x=0, y=-600, z=.9), dict(t="@end", x=60, y=-600, z=.95)],
             items=[A("t2", -330, 60, 1.0, track=[dict(t=0, expr="joy", look=.7), dict(t="@prend", act="wave", side="L"), dict(t="@prend", talk=1.4)]),
                    A("toi", 300, 60, 1.0, track=[dict(t=0, expr="neutral", look=-.6), dict(t="@terminale", expr="confused", sym="?")])],
             ui=[bubble("Salut !\nT'es en terminale ?", "@prend", 330, 460, 48), tag("TERMINALE ?", t0="@terminale", y=230, size=66)]),
        dict(cut="alors", set=dict(name="hallway"), dof=6,
             cam=push("med", 0, 60, 1.0, amt=1.1, **TEEN),
             items=[A("toi", 0, 60, 1.0, track=[dict(t=0, expr="annoyed"), dict(t="@seconde", act="hand", side="L", x=30, y=-330, hand="point"), dict(t="@seconde", talk=.6)])],
             ui=[tag("SECONDE", t0="@seconde", y=300, size=80, tilt=-4)], sfx=[sfx("pop", "@seconde", -20)]),
    ])

    # 20 Et le pire, c'est quand quelqu'un te demande ton âge, puis répond :
    S.append([
        dict(set=dict(name="plain", color="#e8433b", rays="#ffffff"), dof=0,
             cam=push("med", 0, 60, 1.0, amt=1.1, **TEEN),
             items=[A("toi", 0, 60, 1.0, track=[dict(t=0, expr="worried"), dict(t=0, shiver=1.0)])],
             ui=[tag("LE PIRE", t0=.05, y=260, size=96)], sfx=[sfx("boom", .05, -24)]),
        dict(cut="quand", set=dict(name="hallway"),
             cam=push("full", 0, 60, 1.0, amt=1.06, zk=.82, **TEEN),
             items=[A("dame", -300, 60, 1.05, track=[dict(t=0, expr="happy", look=.7), dict(t="@demande", act="talk", side="L"), dict(t="@demande", talk=1.2)]),
                    A("toi", 280, 60, 1.0, track=[dict(t=0, expr="neutral", look=-.6), dict(t="@puis", talk=.6)])],
             ui=[bubble("Tu as quel âge ?", "@demande", 330, 480, 52), bubble("15 ans.", "@puis", 760, 420, 56)]),
    ])

    # 21 « Ah bon ?
    S.append([
        dict(set=dict(name="hallway"), dof=8,
             cam=push("cu", -300, 60, 1.05, amt=1.12),
             items=[A("dame", -300, 60, 1.05, track=[dict(t=0, expr="shock", look=.5), dict(t=0, act="shock"), dict(t=0, talk=.5), dict(t=0, sym="!")])],
             ui=[bubble("Ah bon ?", 0, 560, 500, 64)], sfx=[sfx("pop", 0, -20)]),
    ])

    # 22 Je te donnais 20 ans ! »
    S.append([
        dict(set=dict(name="hallway"),
             cam=push("full", 0, 60, 1.0, amt=1.06, zk=.82, **TEEN),
             punch=[dict(t="@20", amt=.12)],
             items=[A("dame", -300, 60, 1.05, track=[dict(t=0, expr="laugh", look=.7), dict(t=0, act="point", side="L"), dict(t=0, talk=.9)]),
                    A("toi", 280, 60, 1.0, track=[dict(t=0, expr="annoyed", look=-.6), dict(t="@20", expr="shock", sym="sweat")])],
             ui=[tag("20 ANS ?!", t0="@20", y=300, size=110, tilt=-5)], sfx=[sfx("boom", "@20", -22)]),
    ])

    # 23 Tu voulais juste grandir tranquillement.  — the growth chart, marks climbing, the kid shooting up
    S.append([
        dict(set=dict(name="kitchen"), dof=0,
             cam=[dict(t=0, x=60, y=-640, z=.9), dict(t="@end", x=60, y=-660, z=.94)],
             items=[P("toise", 260, -120, 1.0, z=5, h=1300, pk=dict(progress=[[0, .15], ["@grandir", .15], ["@tranquillement.end", 1, "inout"]])),
                    A("toi6s", 60, 60, 1.25, track=[dict(t=0, expr="happy"), dict(t="@grandir", s=1.6, dur=1.2), dict(t="@tranquillement", expr="shock")])],
             sfx=[sfx("whoosh", "@grandir", -24)]),
    ])

    # 24 Maintenant, tu dois expliquer ton âge avant même de dire bonjour.
    S.append([
        dict(set=dict(name="hallway"),
             cam=push("full", 0, 60, 1.0, amt=1.06, zk=.82, **TEEN),
             items=[A("t4", -320, 60, 1.0, track=[dict(t=0, expr="happy", look=.7), dict(t=0, to=-260, dur=.6, gait="walk")]),
                    A("toi", 280, 60, 1.0, holdR=dict(name="sign", s=.9, text="J'AI\n15 ANS", ts=58),
                      track=[dict(t=0, expr="annoyed", look=-.6), dict(t="@expliquer", act="hand", side="R", x=-250, y=-470)])]),
        dict(cut="avant", set=dict(name="hallway"), dof=6,
             cam=push("med", 0, 60, 1.0, amt=1.06, zk=.62, dx=-210, dy=-60, **TEEN),
             items=[A("toi", 0, 60, 1.0, holdR=dict(name="sign", s=.9, text="J'AI\n15 ANS", ts=58),
                      track=[dict(t=0, expr="annoyed"), dict(t=0, act="hand", side="R", x=-250, y=-470), dict(t="@bonjour", act="wave", side="L"), dict(t="@bonjour", expr="happy"),
                             dict(t="@bonjour", talk=.6)])],
             ui=[bubble("…bonjour.", "@bonjour", 820, 520, 52)]),
    ])

    # 25 Et toi, tu étais le plus grand de ta classe ?
    S.append([
        dict(set=dict(name="plain", color=TEAL, dots="#46c4aa"), dof=0,
             cam=push("full", 0, 60, 1.0, amt=1.06, zk=.85, **TEEN),
             items=[A("toi", 0, 60, 1.0, track=[dict(t=0, expr="happy"), dict(t=0, talk=.6), dict(t="@grand", act="raiseHand", side="L", expr="joy")])],
             ui=[tag("LE PLUS GRAND ?", t0="@grand", y=230, size=72)],
             sfx=[sfx("pop", "@grand", -18)]),
    ])
    return S
