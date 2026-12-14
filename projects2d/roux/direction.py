"""« Pourquoi c'est horrible d'être roux ? » — shot list, cued on the spoken words.

Same conventions as projects2d/gaucher/direction.py.
"""

TEAL = "#2fb59a"
HAIR = dict(style="swept", color="#e0702a")
GINGER = "#e0702a"
HERO = dict(gender="m", skin="light", freckles=True, hair=HAIR, top=dict(style="hoodie", color=TEAL), bottom=dict(style="pants", color="#3d4a73"), shoes="#f3f1ec")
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


RED = dict(burn=1)


def direction():
    S = []
    MAT = dict(name="kinder", board="Bonjour !")
    YARD = dict(name="schoolyard", wallX=1300)
    HALL = dict(name="hallway", sign="LYCÉE")

    # 0 Pourquoi c'est horrible d'être roux ?
    S.append([
        dict(set=dict(name="plain", color="#ff8a2a", rays="#ffffff"), dof=0,
             cam=push("med", 0, 60, 1.15, amt=1.12),
             punch=[dict(t="@roux", amt=.12)],
             items=[A("toi", 0, 60, 1.15, track=[dict(t=0, expr="annoyed"), dict(t="@horrible", act="facepalm", side="R"), dict(t="@roux", sym="sweat")])],
             ui=[tag("ROUX", t0="@roux", y=260, size=120, tilt=-4), UI("arrow", t0="@roux", x=830, y=520, dir=150, len=110)],
             sfx=[sfx("pop", "@roux", -18)]),
    ])

    # 1 À la maternelle, tu arrives avec tes cheveux roux.
    S.append([
        dict(set=MAT,
             cam=[dict(t=0, x=-150, y=-640, z=.8), dict(t="@end", x=0, y=-640, z=.86)],
             items=[A("toi_kid", -900, 60, 1.25, track=[dict(t=0, expr="joy"), dict(t=0, to=-150, dur=1.1, gait="walk"), dict(t="@roux", act="wave", side="L")]),
                    A("k1", 330, 90, 1.25, sit=1, track=[dict(t=0, look=-.8), dict(t="@cheveux", sym="!")]), P("desk", 330, 150, 1.05, z=300),
                    A("k2", 760, 90, 1.25, sit=1, track=[dict(t=0, look=-.8), dict(t="@roux", expr="surprise", sym="!")]), P("desk", 760, 150, 1.05, z=300)],
             ui=[tag("MATERNELLE", t0=.05, y=230, size=80)], sfx=[sfx("pop", .05, -20), sfx("steps", 0, -28)]),
    ])

    # 2 La maîtresse te demande si tu as mis de la peinture dessus.
    S.append([
        dict(set=MAT,
             cam=push("full", 100, 60, 1.25, amt=1.05, zk=.82),
             items=[A("toi_kid", -230, 60, 1.25, track=[dict(t=0, expr="confused", look=.7)]),
                    A("maitresse", 330, 60, 1.25, track=[dict(t=0, expr="confused", look=-.6), dict(t=0, act="point", side="R"), dict(t="@demande", talk=1.6)]),
                    P("paintPot", -600, 60, 1.0, z=200, pop="@peinture")],
             ui=[bubble("Tu as mis\nde la peinture ?", "@demande", 600, 430, 54)], sfx=[sfx("pop", "@peinture", -20)]),
    ])

    # 3 Elle demande si tes parents sont roux.
    S.append([
        dict(set=MAT, dof=6,
             cam=push("med", 330, 60, 1.25, amt=1.08),
             items=[A("maitresse", 330, 60, 1.25, track=[dict(t=0, expr="focus", look=-.6), dict(t=0, act="think", side="R"), dict(t=0, talk=1.0)])],
             ui=[bubble("Tes parents\nsont roux ?", 0, 560, 460, 58)]),
        dict(cut="sont", set=dict(name="plain", color="#ffe0c7", dots="#ffcfa6"), dof=0,
             cam=push("full", 0, 60, 1.15, amt=1.05, zk=.8),
             items=[A("papa", -260, 60, 1.15, ap=dict(hair=dict(style="short", color=GINGER), freckles=True), track=[dict(t=0, expr="joy"), dict(t=0, act="wave", side="R")]),
                    A("maman", 260, 60, 1.15, ap=dict(hair=dict(style="long", color=GINGER), freckles=True), track=[dict(t=0, expr="joy"), dict(t=0, act="wave", side="L")])],
             ui=[tag("ROUX !", t0="@roux", y=230, size=96)], sfx=[sfx("pop", "@roux", -20)]),
    ])

    # 4 Tu comprends que tes cheveux sont devenus un sujet de réunion.
    S.append([
        dict(set=dict(name="classroom", board="RÉUNION :\nCHEVEUX ROUX", boardSize=56),
             cam=[dict(t=0, x=0, y=-660, z=.8), dict(t="@end", x=0, y=-660, z=.86)],
             items=[A("maitresse", -520, 90, 1.15, sit=1, track=[dict(t=0, expr="focus", look=.6), dict(t=0, act="think", side="L")]),
                    A("prof", 520, 90, 1.15, sit=1, track=[dict(t=0, expr="confused", look=-.6), dict(t="@sujet", act="explain")]),
                    A("toi_kid", 0, 60, 1.25, track=[dict(t=0, expr="embarrassed"), dict(t="@réunion", sym="sweat")]),
                    P("table", 0, 190, 1.0, w=1400, h=240, cloth="#9dc3e6", z=300)],
             ui=[tag("SUJET DE RÉUNION", t0="@réunion", y=230, size=66)], sfx=[sfx("pop", "@réunion", -20)]),
    ])

    # 5 À l'école primaire, quelqu'un te surnomme Carotte.
    S.append([
        dict(set=YARD,
             cam=push("full", 0, 60, 1.25, amt=1.05, kid=True, zk=.8),
             items=[A("toi_kid", 300, 60, 1.25, track=[dict(t=0, expr="neutral", look=-.6), dict(t="@Carotte", expr="annoyed")]),
                    A("k2", -300, 60, 1.25, track=[dict(t=0, expr="smug", look=.7), dict(t="@surnomme", act="point", side="L"), dict(t="@surnomme", talk=1.2), dict(t="@Carotte", expr="laugh")])],
             ui=[tag("PRIMAIRE", t0=.05, y=230, size=86), bubble("Carotte !", "@Carotte", 330, 480, 66)], sfx=[sfx("pop", .05, -20)]),
        dict(cut="Carotte", set=dict(name="plain", color="#ffe0c7", dots="#ffcfa6"), dof=0,
             cam=static(0, -560, 1.0, 1.08),
             items=[P("carrot", 0, -560, 1.5, rot=-20, pop=0)], ui=[tag("CAROTTE", t0=0, y=1400, size=96, tilt=-4)], sfx=[sfx("pop", 0, -18)]),
    ])

    # 6 Tu lui demandes pourquoi.
    S.append([
        dict(set=YARD, dof=6,
             cam=push("med", 300, 60, 1.25, amt=1.08, kid=True),
             items=[A("toi_kid", 300, 60, 1.25, track=[dict(t=0, expr="annoyed", look=-.5), dict(t=0, act="hips"), dict(t=0, talk=.8)])],
             ui=[bubble("Pourquoi ?", 0, 600, 520, 66)]),
    ])

    # 7 Puis il recommence.
    S.append([
        dict(set=YARD, dof=6,
             cam=push("med", -300, 60, 1.25, amt=1.1, kid=True),
             items=[A("k2", -300, 60, 1.25, track=[dict(t=0, expr="laugh", look=.6), dict(t=0, act="laugh"), dict(t=0, talk=1.0)])],
             ui=[bubble("Carotte !\nCarotte !", 0, 540, 470, 62)]),
    ])

    # 8 Alors tu lui dis que tu pourrais aussi lui trouver un surnom.
    S.append([
        dict(set=YARD,
             cam=push("full", 0, 60, 1.25, amt=1.06, kid=True, zk=.8),
             items=[A("toi_kid", 300, 60, 1.25, track=[dict(t=0, expr="smug", look=-.6), dict(t=0, act="point", side="R"), dict(t="@dis", talk=1.8)]),
                    A("k2", -300, 60, 1.25, track=[dict(t=0, expr="laugh", look=.6), dict(t="@surnom", expr="worried", sym="sweat")])],
             ui=[bubble("Moi aussi je peux\nt'en trouver un…", "@dis", 700, 450, 48)]),
    ])

    # 9 Étrangement, il préfère arrêter.
    S.append([
        dict(set=YARD, dof=7,
             cam=push("cu", -300, 60, 1.25, amt=1.12, kid=True),
             items=[A("k2", -300, 60, 1.25, track=[dict(t=0, expr="scared"), dict(t=0, act="hands", rx=-30, ry=-430, lx=30, ly=-430), dict(t=0, shiver=1.0)])],
             ui=[tag("STOP", t0="@arrêter", y=300, size=110, tilt=-5)], sfx=[sfx("pop", "@arrêter", -18)]),
    ])

    # 10 Au collège, la photo de classe approche.
    S.append([
        dict(set=YARD,
             cam=[dict(t=0, x=0, y=-640, z=.8), dict(t="@end", x=0, y=-640, z=.86)],
             items=[P("camera", -450, 60, 1.2, z=200),
                    A("toi", 300, 60, 1.15, track=[dict(t=0, expr="worried"), dict(t="@approche", look=-.6)]),
                    A("c1", 650, 60, 1.25, track=[dict(t=0, expr="joy")])],
             ui=[tag("COLLÈGE", t0=.05, y=230, size=86), tag("PHOTO DE CLASSE", t0="@photo", y=330, size=56, tilt=-3)], sfx=[sfx("pop", .05, -20)]),
    ])

    # 11 Le soleil tape dans la cour et tout le monde cherche l'ombre.
    S.append([
        dict(set=YARD,
             cam=[dict(t=0, x=0, y=-1100, z=.8), dict(t="@cour", x=0, y=-640, z=.8, ease="inout"), dict(t="@end", x=100, y=-640, z=.84)],
             items=[P("sun", 0, -1750, 1.2, z=-5),
                    P("tree", 500, 60, 1.0, z=10),
                    A("c1", -700, 60, 1.25, track=[dict(t=0, expr="pain"), dict(t="@cherche", to=380, dur=.9, gait="run")]),
                    A("c2", -400, 60, 1.25, track=[dict(t=0, expr="pain"), dict(t="@cherche+.1", to=620, dur=.9, gait="run")])],
             fx=[dict(kind="tint", color="rgba(255,190,60,.15)", t0=0)], sfx=[sfx("whoosh", "@cherche", -24)]),
    ])

    # 12 Toi aussi, parce que ta peau claire peut être plus sensible aux rayons ultraviolets.
    S.append([
        dict(set=YARD,
             cam=push("full", 400, 60, 1.15, amt=1.05, zk=.78),
             items=[P("tree", 500, 60, 1.0, z=10),
                    A("toi", -400, 60, 1.15, track=[dict(t=0, expr="worried"), dict(t=0, to=280, dur=.9, gait="run"), dict(t="@peau", sym="sweat")]),
                    A("c1", 520, 60, 1.25, track=[dict(t=0, expr="happy")]), A("c2", 740, 60, 1.25, track=[dict(t=0, expr="happy")])],
             ui=[tag("TOI AUSSI", t0=0, y=230, size=80)]),
        dict(cut="sensible", set=dict(name="plain", color="#ffcf3a", rays="#ffffff"), dof=0,
             cam=static(0, -560, 1.0, 1.08),
             items=[P("sun", 0, -700, 1.6)],
             ui=[tag("RAYONS UV", t0="@ultraviolets", y=1380, size=90, tilt=-3)], sfx=[sfx("boom", "@ultraviolets", -24)]),
    ])

    # 13 Tu sors la crème solaire.
    S.append([
        dict(set=YARD, dof=6,
             cam=push("med", 0, 60, 1.15, amt=1.08),
             items=[A("toi", 0, 60, 1.15, holdL=dict(name="sunscreen", s=.9, dy=60), track=[dict(t=0, expr="determined"), dict(t="@sors", act="holdUp", side="L")])],
             ui=[tag("SPF 50", t0="@crème", x=780, y=380, size=80, tilt=6)], sfx=[sfx("sparkle", "@crème", -22)]),
    ])

    # 14 Un camarade te demande si tu pars à la plage.
    S.append([
        dict(set=YARD,
             cam=push("full", 0, 60, 1.15, amt=1.05, zk=.8),
             items=[A("toi", 280, 60, 1.15, holdL=dict(name="sunscreen", s=.8, dy=60), track=[dict(t=0, expr="focus"), dict(t=0, act="rub", side="L")]),
                    A("c1", -300, 60, 1.25, track=[dict(t=0, expr="laugh", look=.7), dict(t="@demande", act="point", side="L"), dict(t="@demande", talk=1.4)])],
             ui=[bubble("Tu pars\nà la plage ?", "@demande", 330, 470, 56)]),
    ])

    # 15 Non, tu essaies de ne pas finir rouge comme une tomate.
    S.append([
        dict(set=YARD, dof=7,
             cam=push("med", 0, 60, 1.15, amt=1.08),
             items=[A("toi", 0, 60, 1.15, track=[dict(t=0, expr="annoyed"), dict(t=0, act="shakeHead"), dict(t=0, talk=.5)])],
             ui=[bubble("Non.", 0, 600, 500, 72)]),
        dict(cut="rouge", set=dict(name="plain", color="#ffd6d0", dots="#ffc0b8"), dof=0,
             cam=push("full", 0, 60, 1.15, amt=1.06, zk=.9),
             punch=[dict(t="@tomate", amt=.1)],
             items=[A("toi", -200, 60, 1.15, ap=RED, track=[dict(t=0, expr="pain"), dict(t=0, sym="sweat")]),
                    P("tomato", 260, -520, 1.0, pop="@tomate")],
             ui=[tag("TOMATE", t0="@tomate", y=260, size=100, tilt=-4)], sfx=[sfx("pop", "@tomate", -18)]),
    ])

    # 16 Et ce n'est pas une légende : les cheveux roux sont souvent liés à des variantes du gène MC1R, qui influencent la pigmentation.
    S.append([
        dict(set=dict(name="plain", color="#2a3a6e", rays="#ffffff"), dof=0,
             cam=push("med", 0, 60, 1.15, amt=1.08),
             items=[A("toi", 0, 60, 1.15, track=[dict(t=0, expr="focus"), dict(t="@légende", act="pointUp", side="L")])],
             ui=[tag("PAS UNE LÉGENDE", t0="@légende", y=260, size=72)], sfx=[sfx("pop", "@légende", -20)]),
        dict(cut="les", set=dict(name="plain", color="#14183a", dots="#262c5e"), dof=0,
             cam=static(0, -560, 1.0, 1.08),
             items=[P("dna", 0, -620, 1.0, pk=dict(hl=[[0, -999], ["@gène", -999], ["@gène+.01", 0]]))],
             ui=[tag("GÈNE MC1R", t0="@gène", y=1380, size=90, tilt=-3), tag("PIGMENTATION", t0="@pigmentation", y=260, size=72)],
             sfx=[sfx("pop", "@gène", -20), sfx("pop", "@pigmentation", -20)]),
    ])

    # 17 Certaines personnes rousses sont aussi plus sensibles au soleil.
    S.append([
        dict(set=dict(name="plain", color="#ffcf3a", rays="#ffffff"), dof=0,
             cam=push("full", 0, 60, 1.15, amt=1.05, zk=.8),
             items=[P("sun", 0, -1350, .9),
                    A("maman", -330, 60, 1.15, ap=dict(hair=dict(style="long", color=GINGER), freckles=True), track=[dict(t=0, expr="pain"), dict(t=0, act="hand", side="R", x=-60, y=-560, hand="open")]),
                    A("toi_adult", 0, 60, 1.15, track=[dict(t=0, expr="pain"), dict(t=0, sym="sweat")]),
                    A("papa", 330, 60, 1.15, ap=dict(hair=dict(style="short", color=GINGER), freckles=True), track=[dict(t=0, expr="pain"), dict(t=0, act="hand", side="L", x=60, y=-560, hand="open")])],
             ui=[tag("PLUS SENSIBLES", t0="@sensibles", y=330, size=72)], sfx=[sfx("pop", "@sensibles", -20)]),
    ])

    # 18 La protection solaire reste importante.
    S.append([
        dict(set=dict(name="plain", color="#bfe6fb", dots="#a8dcf7"), dof=0,
             cam=push("full", 0, 60, 1.15, amt=1.06, zk=.85),
             items=[A("toi_adult", 0, 60, 1.15, ap=dict(hat=dict(type="cap", color="#4fa3e0")), holdL=dict(name="sunscreen", s=.8, dy=60),
                      track=[dict(t=0, expr="joy"), dict(t=0, act="holdUp", side="L"), dict(t="@importante", sym="stars")])],
             ui=[tag("PROTECTION SOLAIRE", t0="@protection", y=230, size=62), tag("IMPORTANTE", t0="@importante", y=330, size=72, tilt=-4)],
             sfx=[sfx("sparkle", "@importante", -22)]),
    ])

    # 19 Au lycée, quelqu'un te demande encore si tu connais une teinture rousse.
    S.append([
        dict(set=HALL,
             cam=push("full", 0, 60, 1.15, amt=1.05, zk=.8),
             items=[A("t2", -300, 60, 1.15, holdL=dict(name="dyeBox", s=.55, dy=80), track=[dict(t=0, expr="smug", look=.7), dict(t="@demande", act="show", side="L"), dict(t="@demande", talk=2.0)]),
                    A("toi", 300, 60, 1.15, track=[dict(t=0, expr="neutral", look=-.6), dict(t="@teinture", expr="annoyed")])],
             ui=[tag("LYCÉE", t0=.05, y=230, size=90), bubble("Tu connais une\nteinture rousse ?", "@demande", 340, 470, 50)], sfx=[sfx("pop", .05, -20)]),
    ])

    # 20 Tu réponds que oui : elle s'appelle ta famille.
    S.append([
        dict(set=HALL, dof=6,
             cam=push("med", 0, 60, 1.15, amt=1.08),
             items=[A("toi", 0, 60, 1.15, track=[dict(t=0, expr="smug"), dict(t=0, act="hips"), dict(t=0, talk=1.6)])],
             ui=[bubble("Oui :\nma famille.", "@oui", 600, 480, 64)]),
        dict(cut="famille", set=dict(name="plain", color="#ffe0c7", dots="#ffcfa6"), dof=0,
             cam=push("full", 0, 60, 1.1, amt=1.05, zk=.72),
             items=[A("papa", -420, 60, 1.1, ap=dict(hair=dict(style="short", color=GINGER), freckles=True, beard=None), track=[dict(t=0, expr="joy"), dict(t=0, act="wave", side="R")]),
                    A("mamie", -130, 60, 1.0, ap=dict(hair=dict(style="bun_top", color="#c4561f"), freckles=True), track=[dict(t=0, expr="joy")]),
                    A("toi_kid", 150, 60, 1.25, track=[dict(t=0, expr="joy"), dict(t=0, act="armsUp")]),
                    A("maman", 420, 60, 1.1, ap=dict(hair=dict(style="long", color=GINGER), freckles=True), track=[dict(t=0, expr="joy"), dict(t=0, act="wave", side="L")])],
             ui=[tag("MA FAMILLE", t0=0, y=230, size=86)], sfx=[sfx("sparkle", 0, -20)]),
    ])

    # 21 Il ne sait plus quoi dire.
    S.append([
        dict(set=HALL, dof=8,
             cam=push("cu", -300, 60, 1.15, amt=1.12),
             items=[A("t2", -300, 60, 1.15, track=[dict(t=0, expr="shock"), dict(t=.1, sym="sweat")])],
             ui=[bubble("…", 0, 600, 480, 80)]),
    ])

    # 22 À l'âge adulte, on te demande si tu comptes changer de couleur.
    S.append([
        dict(set=dict(name="office"),
             cam=push("full", 0, 60, 1.15, amt=1.05, zk=.8),
             items=[A("collegue2", -300, 60, 1.15, track=[dict(t=0, expr="confused", look=.7), dict(t="@demande", act="point", side="L"), dict(t="@demande", talk=1.6)]),
                    A("toi_adult", 300, 60, 1.15, track=[dict(t=0, expr="neutral", look=-.6)])],
             ui=[tag("ADULTE", t0=.05, y=230, size=90), bubble("Tu vas changer\nde couleur ?", "@demande", 340, 470, 52)], sfx=[sfx("pop", .05, -20)]),
    ])

    # 23 Tu réponds que non.
    S.append([
        dict(set=dict(name="office"), dof=7,
             cam=push("med", 300, 60, 1.15, amt=1.08),
             items=[A("toi_adult", 300, 60, 1.15, track=[dict(t=0, expr="smug"), dict(t=0, act="shakeHead"), dict(t=0, talk=.5)])],
             ui=[bubble("Non.", 0, 600, 500, 72)]),
    ])

    # 24 Après toutes ces années à expliquer tes cheveux, tu as trouvé la meilleure réponse : « Ils étaient là avant tes questions. »
    S.append([
        dict(set=dict(name="office"), dof=6,
             cam=push("med", 300, 60, 1.15, amt=1.08),
             items=[A("toi_adult", 300, 60, 1.15, track=[dict(t=0, expr="focus"), dict(t=0, act="think", side="R"), dict(t="@trouvé", expr="joy", sym="idea"), dict(t="@trouvé", act="pointUp", side="L")])],
             ui=[tag("LA MEILLEURE RÉPONSE", t0="@meilleure", y=230, size=58)], sfx=[sfx("sparkle", "@trouvé", -22)]),
        dict(cut="Ils", set=dict(name="plain", color="#ff8a2a", rays="#ffffff"), dof=0,
             cam=push("med", 0, 60, 1.15, amt=1.1),
             punch=[dict(t="@questions", amt=.1)],
             items=[A("toi_adult", 0, 60, 1.15, track=[dict(t=0, expr="smug"), dict(t=0, act="proud"), dict(t=0, talk=2.0), dict(t="@questions+.2", sym="stars")])],
             ui=[bubble("Ils étaient là\navant tes questions.", 0, 540, 450, 56)], sfx=[sfx("boom", "@questions", -24)]),
    ])

    # 25 Et toi, on t'a déjà donné un surnom à cause de tes cheveux ?
    S.append([
        dict(set=dict(name="plain", color=TEAL, dots="#46c4aa"), dof=0,
             cam=push("med", 0, 60, 1.15, amt=1.06),
             items=[A("toi_adult", 0, 60, 1.15, track=[dict(t=0, expr="happy"), dict(t=0, talk=.6), dict(t="@surnom", act="point", side="L", look=.3)])],
             ui=[tag("ET TOI ?", t0=.05, y=230, size=90), tag("TON SURNOM ?", t0="@surnom", y=340, size=62, tilt=-4)],
             sfx=[sfx("pop", .05, -18), sfx("pop", "@surnom", -18)]),
    ])
    return S
