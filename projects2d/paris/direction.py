"""« Pourquoi c'est horrible de vivre à Paris ? » — shot list, cued on the spoken words.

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
PARIS = dict(name="paris")
PARIS_MID = dict(name="paris", mid=True, towerK=.6)
STUDIO = dict(name="studio")
METRO = dict(name="metro")
WAGON = dict(name="wagon")
PHONE = dict(name="phone", s=.4, dy=-10)


def phone_insert(text, color="#e8f4ff", tc="#2a4fa8", face=False, faceCol=None, ts=44, pop=0):
    kw = dict(screen=color, text=text, tc=tc, ts=ts, w=620, h=1100, ty=-120 if not face else 120)
    if face: kw.update(face=True, faceCol=faceCol or tc)
    return P("phone", 0, -640, 1.0, pop=pop, **kw)


def direction():
    S = []

    # 0 Pourquoi c'est horrible de vivre à Paris ?
    S.append([
        dict(set=PARIS, dof=4,
             cam=push("med", 0, 60, 1.15, amt=1.1),
             punch=[dict(t="@Paris", amt=.1)],
             items=[A("toi", 0, 60, 1.15, track=[dict(t=0, expr="annoyed"), dict(t="@horrible", act="facepalm", side="R"), dict(t="@Paris", sym="sweat")])],
             ui=[tag("PARIS", t0="@Paris", y=250, size=120, tilt=-4)], sfx=[sfx("pop", "@Paris")]),
    ])

    # 1 T'as 18 ans et tu débarques à Paris pour commencer ta nouvelle vie.
    S.append([
        dict(set=dict(name="gare"),
             cam=[dict(t=0, x=-200, y=-640, z=.8), dict(t="@end", x=0, y=-640, z=.88)],
             items=[A("toi", -1000, 60, 1.15, holdR=dict(name="suitcase", s=.6), track=[dict(t=0, expr="joy"), dict(t=0, to=-60, dur=1.6, gait="walk"), dict(t="@nouvelle", act="wave", side="L")])],
             ui=[tag("18 ANS", t0="@ans", y=230, size=96, tilt=-3), tag("NOUVELLE VIE", t0="@nouvelle", y=340, size=70, tilt=3)],
             sfx=[sfx("steps", 0, -26), sfx("pop", "@ans"), sfx("pop", "@nouvelle")]),
    ])

    # 2 Tu sors de la gare et tu regardes autour de toi.
    S.append([
        dict(set=PARIS,
             cam=push("full", 0, 60, 1.15, amt=1.05, zk=.8),
             items=[A("toi", -700, 60, 1.15, holdR=dict(name="suitcase", s=.6), track=[dict(t=0, expr="happy"), dict(t=0, to=0, dur=1.0, gait="walk"), dict(t="@regardes", act="lookAround", expr="surprise")])],
             sfx=[sfx("steps", 0, -26)]),
    ])

    # 3 La tour Eiffel, les grands immeubles, les lumières.
    S.append([
        dict(set=dict(name="paris", towerK=1.4), dof=0,
             cam=[dict(t=0, x=0, y=-900, z=.55), dict(t="@end", x=0, y=-1300, z=.6)],
             ui=[tag("LA TOUR EIFFEL", t0="@tour", y=230, size=76)], sfx=[sfx("sparkle", "@tour")]),
        dict(cut="grands", set=PARIS_MID, dof=0,
             cam=[dict(t=0, x=-900, y=-900, z=.6), dict(t="@end", x=900, y=-900, z=.6)],
             ui=[tag("LES IMMEUBLES", t0="@immeubles", y=230, size=76)], sfx=[sfx("whoosh", 0)]),
        dict(cut="lumières", set=dict(name="paris", night=True, mid=True, towerK=.9), dof=0,
             cam=static(0, -1000, .58, 1.08),
             ui=[tag("LES LUMIÈRES", t0=0, y=230, size=76)], fx=[dict(kind="stars", t0=0)], sfx=[sfx("sparkle", 0)]),
    ])

    # 4 Tu te dis que t'as de la chance.
    S.append([
        dict(set=dict(name="paris", night=True, mid=True), dof=6,
             cam=push("cu", 0, 60, 1.15, amt=1.1),
             items=[A("toi", 0, 60, 1.15, track=[dict(t=0, expr="love"), dict(t="@chance", sym="stars")])],
             ui=[tag("QUELLE CHANCE", t0="@chance", y=300, size=80, tilt=-4)], sfx=[sfx("sparkle", "@chance")]),
    ])

    # 5 Tu vas enfin vivre dans la capitale.
    S.append([
        dict(set=PARIS, dof=3,
             cam=push("full", 0, 60, 1.15, amt=1.06, zk=.85),
             items=[A("toi", 0, 60, 1.15, track=[dict(t=0, expr="joy"), dict(t="@enfin", act="cheer"), dict(t="@capitale", hop=40)])],
             fx=[dict(kind="confetti", t0="@capitale")],
             ui=[tag("LA CAPITALE", t0="@capitale", y=230, size=90, tilt=-3)], sfx=[sfx("pop", "@capitale")]),
    ])

    # 6 Premier problème, le logement.
    S.append([
        dict(set=dict(name="plain", color="#e8433b", rays="#ffffff"), dof=0,
             cam=push("med", 0, 60, 1.15, amt=1.1),
             items=[A("toi", 0, 60, 1.15, track=[dict(t=0, expr="worried"), dict(t="@logement", act="scared", sym="sweat")])],
             ui=[tag("PROBLÈME N°1", t0="@Premier", y=230, size=90, tilt=-3), tag("LE LOGEMENT", t0="@logement", y=350, size=80, tilt=3)],
             sfx=[sfx("pop", "@Premier"), sfx("boom", "@logement")]),
    ])

    # 7 Tu trouves une annonce à 750 euros par mois.
    S.append([
        dict(set=PLAIN("#d7ecfb", "#c3e2f8"), dof=0,
             cam=static(0, -560, 1.0, 1.06),
             items=[phone_insert("STUDIO\nPARIS\n\n750 € / MOIS", ts=84)],
             ui=[tag("750 € !", t0="@euros", y=1420, size=110, tilt=-4)], sfx=[sfx("pop", 0), sfx("boom", "@euros")]),
    ])

    # 8 Tu cliques. 12 mètres carrés.
    S.append([
        dict(set=PLAIN("#d7ecfb", "#c3e2f8"), dof=0,
             cam=[dict(t=0, x=0, y=-560, z=1.0), dict(t="@end", x=0, y=-500, z=1.4, ease="in")],
             items=[phone_insert("STUDIO\nPARIS\n\n750 € / MOIS", ts=84)],
             ui=[UI("sym", sym="!", t0="@cliques", x=860, y=380)], sfx=[sfx("pop", "@cliques")]),
        dict(cut="mètres", set=STUDIO,
             cam=push("full", 0, 60, 1.15, amt=1.05, zk=.85),
             items=[A("toi", 0, 60, 1.15, track=[dict(t=0, expr="shock"), dict(t=0, act="hands", rx=-150, ry=-420, lx=150, ly=-420)])],
             ui=[tag("12 m²", t0=0, y=250, size=130, tilt=-4)], sfx=[sfx("boom", 0)]),
    ])

    # 9 Une fenêtre qui donne sur un mur.
    S.append([
        dict(set=STUDIO, dof=0,
             cam=static(0, -1150, 1.6, 1.06),
             ui=[tag("VUE SUR… UN MUR", t0="@mur", y=1450, size=76, tilt=-3), UI("arrow", t0="@fenêtre", x=540, y=500, dir=90, len=150)],
             sfx=[sfx("pop", "@mur")]),
    ])

    # 10 Mais bon, c'est Paris, faut pas être difficile.
    S.append([
        dict(set=STUDIO, dof=6,
             cam=push("med", 0, 60, 1.15, amt=1.08),
             items=[A("toi", 0, 60, 1.15, track=[dict(t=0, expr="embarrassed"), dict(t="@Paris", act="shrug"), dict(t="@difficile", expr="smug")])],
             ui=[tag("C'EST PARIS", t0="@Paris", y=250, size=84, tilt=-3)], sfx=[sfx("pop", "@Paris")]),
    ])

    # 11 Tu visites l'appartement.
    S.append([
        dict(set=PARIS_MID,
             cam=push("full", 0, 60, 1.15, amt=1.05, zk=.8),
             items=[A("toi", -600, 60, 1.15, track=[dict(t=0, expr="happy"), dict(t=0, to=200, dur=.9, gait="walk")])],
             ui=[tag("LA VISITE", t0=.05, y=230, size=86)], sfx=[sfx("steps", 0, -26)]),
    ])

    # 12 Il y a déjà 25 personnes devant toi.
    S.append([
        dict(set=PARIS_MID,
             cam=[dict(t=0, x=500, y=-640, z=.85), dict(t="@personnes", x=-100, y=-640, z=.6, ease="inout")],
             items=[P("crowd", -500, 100, 1.0, z=50, n=25, w=2000, rows=3, phones=True),
                    A("toi", 700, 120, 1.15, z=200, track=[dict(t=0, expr="shock"), dict(t="@personnes", sym="sweat")])],
             ui=[tag("25 PERSONNES", t0="@personnes", y=230, size=88, tilt=-3)], sfx=[sfx("boom", "@personnes")]),
    ])

    # 13 Le propriétaire te demande trois fiches de paie, un garant et ton dossier complet.
    S.append([
        dict(set=STUDIO, dof=6,
             cam=push("med", 0, 60, 1.15, amt=1.08),
             items=[A("proprio", 0, 60, 1.15, track=[dict(t=0, expr="smug"), dict(t="@demande", act="explain"), dict(t="@demande", talk=1.8), dict(t="@trois", act="raiseHand", side="L")])],
             ui=[tag("LE PROPRIO", t0=.05, y=230, size=80), tag("3 FICHES DE PAIE", t0="@fiches", y=340, size=66, tilt=3)],
             sfx=[sfx("pop", "@fiches")]),
        dict(cut="garant", set=PLAIN("#fff3c4", "#ffe58a"), dof=0,
             cam=static(0, -560, .95, 1.06),
             items=[P("dossier", 0, -480, 2.0, pk=dict(n=[[0, 3], ["@garant", 3], ["@garant+.01", 4], ["@dossier", 4], ["@dossier+.01", 5]]))],
             ui=[tag("UN GARANT", t0="@garant", y=230, size=80, tilt=-3), tag("DOSSIER COMPLET", t0="@dossier", y=340, size=70, tilt=3)],
             sfx=[sfx("pop", "@garant"), sfx("pop", "@dossier")]),
    ])

    # 14 Tu lui expliques que tu es étudiant.
    S.append([
        dict(set=STUDIO, dof=6,
             cam=push("med", 0, 60, 1.15, amt=1.08),
             items=[A("toi", 0, 60, 1.15, track=[dict(t=0, expr="embarrassed"), dict(t=0, act="explain"), dict(t=0, talk=1.2)])],
             ui=[bubble("Je suis\nétudiant…", "@expliques", 560, 480, 60)]),
    ])

    # 15 Il te répond qu'il va réfléchir.
    S.append([
        dict(set=STUDIO, dof=6,
             cam=push("med", 0, 60, 1.15, amt=1.08),
             items=[A("proprio", 0, 60, 1.15, track=[dict(t=0, expr="smug"), dict(t=0, act="think", side="R"), dict(t=0, talk=1.2)])],
             ui=[bubble("Je vais\nréfléchir…", "@répond", 560, 480, 60)]),
    ])

    # 16 Spoiler, il ne te rappellera jamais.
    S.append([
        dict(set=STUDIO,
             cam=push("full", 0, 60, 1.15, amt=1.06, zk=.85),
             items=[A("toi", 0, 60, 1.15, holdR=PHONE, track=[dict(t=0, expr="neutral"), dict(t=0, act="show", side="R"), dict(t="@jamais", expr="sleepy")])],
             fx=[dict(kind="zzz", t0="@jamais")],
             ui=[tag("SPOILER", t0=.05, y=230, size=96, tilt=-4), tag("IL RAPPELLERA JAMAIS", t0="@jamais", y=350, size=58, tilt=3)],
             sfx=[sfx("pop", .05), sfx("pop", "@jamais")]),
    ])

    # 17 Finalement, tu trouves un studio à l'autre bout de la ville.
    S.append([
        dict(set=dict(name="paris", towerK=.35, towerX=-500),
             cam=push("full", 0, 60, 1.15, amt=1.05, zk=.8),
             items=[A("toi", -700, 60, 1.15, holdR=dict(name="suitcase", s=.6), track=[dict(t=0, expr="determined"), dict(t=0, to=500, dur=2.2, gait="walk"), dict(t="@bout", sym="sweat")])],
             ui=[tag("À L'AUTRE BOUT", t0="@bout", y=230, size=80, tilt=-3), UI("arrow", t0="@bout", x=280, y=560, dir=-160, len=150)],
             sfx=[sfx("steps", 0, -26), sfx("pop", "@bout")]),
    ])

    # 18 Pour aller en cours, tu prends le métro.
    S.append([
        dict(set=METRO,
             cam=push("full", 0, 60, 1.15, amt=1.05, zk=.8),
             items=[A("toi", -700, 60, 1.15, holdR=dict(name="book", s=.6), track=[dict(t=0, expr="neutral"), dict(t=0, to=0, dur=1.0, gait="walk")])],
             ui=[tag("LE MÉTRO", t0="@métro", y=230, size=90, tilt=-3)], sfx=[sfx("pop", "@métro")]),
    ])

    # 19 Il est 8 heures du matin.
    S.append([
        dict(set=dict(name="metro", clock="08:00"),
             cam=push("full", 200, 60, 1.15, amt=1.05, zk=.75),
             items=[P("crowd", -300, 120, .95, z=100, n=14, w=1500, rows=2, phones=True),
                    A("toi", 620, 140, 1.15, z=200, track=[dict(t=0, expr="sleepy")])],
             ui=[tag("8H DU MATIN", t0="@heures", y=230, size=86, tilt=-3)], sfx=[sfx("pop", "@heures")]),
    ])

    TRAIN = lambda t0, t1, full=True: P("metroTrain", 0, -60, 1.0, z=20, full=full, keys=[dict(t=t0, x=-2800), dict(t=t1, x=2800, ease="linear")])
    # 20 Tu laisses passer une rame.
    S.append([
        dict(set=METRO,
             cam=push("full", 0, 60, 1.15, amt=1.04, zk=.72),
             items=[TRAIN(0, 1.0), A("toi", 0, 150, 1.15, z=200, track=[dict(t=0, expr="annoyed"), dict(t=.3, look=.8), dict(t=.7, look=-.4)])],
             ui=[tag("RAME 1 : PLEINE", t0=.3, y=230, size=72, tilt=-3)], sfx=[sfx("whoosh", 0, -20)]),
    ])
    # 21 Puis deux.
    S.append([
        dict(set=METRO,
             cam=push("full", 0, 60, 1.15, amt=1.04, zk=.72),
             items=[TRAIN(0, .55), A("toi", 0, 150, 1.15, z=200, track=[dict(t=0, expr="angry"), dict(t=0, sym="sweat")])],
             ui=[tag("RAME 2 : PLEINE", t0=.05, y=230, size=72, tilt=3)], sfx=[sfx("whoosh", 0, -20)]),
    ])

    # 22 À la troisième, tu rentres tellement serré que tu ne sais même plus où sont tes bras.
    PACK = [A("t1", -330, 60, 1.15, track=[dict(t=0, expr="annoyed")]), A("t4", 330, 60, 1.15, track=[dict(t=0, expr="annoyed")]),
            A("collegue", -170, 90, 1.15, z=-5, track=[dict(t=0, expr="sleepy")]), A("t5", 170, 90, 1.15, z=-5, track=[dict(t=0, expr="neutral")])]
    S.append([
        dict(set=WAGON,
             cam=push("full", 0, 60, 1.15, amt=1.06, zk=.9), shake=[dict(t="@troisième", amt=6, dur=.4)],
             items=PACK + [A("toi", 0, 70, 1.15, z=10, track=[dict(t=0, expr="pain"), dict(t=0, act="hands", rx=-30, ry=-330, lx=30, ly=-330), dict(t="@serré", squash=.85)])],
             ui=[tag("RAME 3", t0=.05, y=230, size=86, tilt=-3), tag("SERRÉ", t0="@serré", y=340, size=90, tilt=3)],
             sfx=[sfx("pop", .05), sfx("pop", "@serré")]),
        dict(cut="sais", set=WAGON, dof=6,
             cam=push("cu", 0, 70, 1.15, amt=1.1),
             items=PACK + [A("toi", 0, 70, 1.15, z=10, track=[dict(t=0, expr="confused"), dict(t=0, act="hide"), dict(t="@bras", sym="?")])],
             ui=[tag("MES BRAS ?!", t0="@bras", y=300, size=90, tilt=-4)], sfx=[sfx("pop", "@bras")]),
    ])

    # 23 Un inconnu respire dans ton cou.
    S.append([
        dict(set=WAGON, dof=5,
             cam=push("cu", 60, 60, 1.15, amt=1.1),
             items=[A("t4", 230, 40, 1.15, z=-5, track=[dict(t=0, expr="sleepy", look=-.8)]),
                    A("toi", 0, 60, 1.15, track=[dict(t=0, expr="disgust", look=.5), dict(t="@respire", shiver=1.0)])],
             fx=[dict(kind="lines", t0="@respire")],
             ui=[tag("BEURK", t0="@cou", y=300, size=100, tilt=-4)], sfx=[sfx("pop", "@cou")]),
    ])

    # 24 Tu arrives en cours avec 15 minutes de retard.
    S.append([
        dict(set=dict(name="classroom", board="AMPHI"),
             cam=[dict(t=0, x=0, y=-640, z=.8), dict(t="@end", x=0, y=-640, z=.86)],
             items=[A("prof", 520, 60, 1.15, track=[dict(t=0, expr="neutral", look=-.7), dict(t=0, act="explain")]),
                    A("toi", -900, 60, 1.15, track=[dict(t=0, expr="embarrassed"), dict(t=0, to=-150, dur=1.0, gait="run"), dict(t="@retard", sym="sweat")])],
             ui=[tag("+15 MIN", t0="@minutes", y=230, size=110, tilt=-4)], sfx=[sfx("steps", 0, -24), sfx("pop", "@minutes")]),
    ])

    # 25 Et personne ne trouve ça bizarre.
    S.append([
        dict(set=dict(name="classroom", board="AMPHI"),
             cam=[dict(t=0, x=0, y=-640, z=.8), dict(t="@end", x=0, y=-640, z=.84)],
             items=kids_row(["t1", "t2", "t3", "t4"], [-570, -190, 190, 570], y=90, s=1.15, extra={"t2": [dict(t=.2, act="eat")], "t3": [dict(t=0, expr="sleepy")]}),
             ui=[tag("TOUT EST NORMAL", t0="@personne", y=230, size=78, tilt=-3)], sfx=[sfx("pop", "@personne")]),
    ])

    # 26 Le midi, tu veux manger dehors.
    S.append([
        dict(set=PARIS,
             cam=push("full", 0, 60, 1.15, amt=1.05, zk=.85),
             items=[A("toi", -500, 60, 1.15, track=[dict(t=0, expr="love"), dict(t=0, to=0, dur=.8, gait="walk"), dict(t="@manger", act="rub", side="L")])],
             ui=[tag("LE MIDI", t0=.05, y=230, size=90, tilt=-3)], sfx=[sfx("pop", .05)]),
    ])

    # 27 Un sandwich, 9 euros.
    S.append([
        dict(set=PLAIN("#ffe9a8", "#ffdc85"), dof=0,
             cam=static(0, -560, 1.0, 1.06),
             items=[P("sandwich", 0, -620, 1.5, pop=0)],
             ui=[tag("9 €", t0="@euros", y=1400, size=150, tilt=-5)], sfx=[sfx("pop", 0), sfx("boom", "@euros")]),
    ])
    # 28 Un café, 4 euros.
    S.append([
        dict(set=PLAIN("#ffe0c7", "#ffcfa6"), dof=0,
             cam=static(0, -560, 1.0, 1.06),
             items=[P("coffee", 0, -420, 1.4, pop=0)],
             ui=[tag("4 €", t0="@euros", y=1400, size=150, tilt=5)], sfx=[sfx("pop", 0), sfx("boom", "@euros")]),
    ])

    # 29 Tu regardes ton compte bancaire.
    S.append([
        dict(set=PARIS, dof=6,
             cam=push("med", 0, 60, 1.15, amt=1.08),
             items=[A("toi", 0, 60, 1.15, holdR=PHONE, track=[dict(t=0, expr="worried"), dict(t=0, act="show", side="R"), dict(t="@bancaire", sym="sweat")])]),
    ])

    # 30 Même ton application bancaire commence à avoir pitié de toi.
    S.append([
        dict(set=PLAIN("#ffd6d0", "#ffc0b8"), dof=0,
             cam=static(0, -560, 1.0, 1.06),
             items=[phone_insert("SOLDE\n3,12 €\n\nCourage…", color="#fff0f0", tc="#e8433b", face=True, ts=70)],
             ui=[tag("ELLE A PITIÉ", t0="@pitié", y=1420, size=84, tilt=-3)], sfx=[sfx("pop", "@pitié")]),
    ])

    # 31 Le week-end, tu veux visiter Paris.
    S.append([
        dict(set=PARIS,
             cam=push("full", 0, 60, 1.15, amt=1.05, zk=.85),
             items=[A("toi", 0, 60, 1.15, track=[dict(t=0, expr="joy"), dict(t=0, act="armsUp"), dict(t="@visiter", hop=30)])],
             ui=[tag("WEEK-END", t0=.05, y=230, size=96, tilt=-3)], sfx=[sfx("pop", .05)]),
    ])

    # 32 Mais les monuments sont remplis de touristes.
    S.append([
        dict(set=PARIS,
             cam=[dict(t=0, x=0, y=-800, z=.62), dict(t="@end", x=0, y=-700, z=.68)],
             items=[P("crowd", 0, 160, 1.0, z=100, n=30, w=2600, rows=3, phones=True)],
             ui=[tag("TOURISTES", t0="@touristes", y=230, size=100, tilt=-3)], sfx=[sfx("pop", "@touristes")]),
    ])

    # 33 Tu prends une photo de la tour Eiffel.
    S.append([
        dict(set=PARIS, dof=3,
             cam=push("med", 0, 60, 1.15, amt=1.08),
             items=[A("toi", 0, 60, 1.15, holdR=PHONE, back=True, track=[dict(t=0, expr="happy"), dict(t=0, act="holdUp", side="R")])],
             sfx=[sfx("shutter", "@photo")]),
    ])

    # 34 Elle est magnifique.
    S.append([
        dict(set=dict(name="paris", towerK=1.2), dof=0,
             cam=static(0, -1050, .62, 1.06),
             fx=[dict(kind="stars", t0=0)],
             ui=[tag("MAGNIFIQUE", t0="@magnifique", y=1420, size=96, tilt=-3)], sfx=[sfx("sparkle", 0)]),
    ])

    # 35 Sauf qu'il y a 47 personnes devant ton objectif.
    S.append([
        dict(set=dict(name="paris", towerK=1.2), dof=0,
             cam=static(0, -1050, .62, 1.06),
             items=[P("crowd", 0, 100, 1.6, z=100, n=16, w=2400, rows=2, phones=True, pop="@personnes")],
             ui=[tag("47 PERSONNES", t0="@personnes", y=230, size=96, tilt=-4)], sfx=[sfx("boom", "@personnes")]),
    ])

    # 36 Et après six mois, tu réalises quelque chose.
    S.append([
        dict(set=STUDIO, dof=6,
             cam=push("med", 0, 60, 1.15, amt=1.08),
             items=[A("toi", 0, 60, 1.15, track=[dict(t=0, expr="focus"), dict(t="@réalises", act="think", side="R"), dict(t="@chose", sym="idea")])],
             ui=[tag("6 MOIS PLUS TARD", t0=.05, y=230, size=72, tilt=-3)], sfx=[sfx("pop", .05), sfx("sparkle", "@chose")]),
    ])

    # 37 Tu habites dans l'une des villes les plus visitées du monde.
    S.append([
        dict(set=dict(name="plain", color="#2a3a6e", rays="#ffffff"), dof=0,
             cam=static(0, -560, .9, 1.08),
             items=[P("eiffel", 0, 260, .9, bg="#2a3a6e", lights=True)],
             ui=[tag("UNE DES VILLES", t0="@villes", y=230, size=74, tilt=-3), tag("LES PLUS VISITÉES", t0="@visitées", y=340, size=70, tilt=3)],
             sfx=[sfx("pop", "@villes"), sfx("pop", "@visitées")]),
    ])

    # 38 Mais tu passes tes journées dans le métro, au travail et dans ton minuscule appartement.
    S.append([
        dict(set=WAGON, dof=6,
             cam=push("med", 0, 60, 1.15, amt=1.08),
             items=[A("toi", 0, 60, 1.15, track=[dict(t=0, expr="sleepy"), dict(t=0, act="hand", side="R", x=60, y=-700)])],
             ui=[tag("MÉTRO", t0="@métro", y=250, size=96, tilt=-3)], sfx=[sfx("pop", "@métro")]),
        dict(cut="travail", set=dict(name="office"), dof=6,
             cam=push("med", 0, 60, 1.15, amt=1.08),
             items=[A("toi", 0, 60, 1.15, track=[dict(t=0, expr="sleepy"), dict(t=0, act="typing")]), P("officeDesk", 0, 120, 1.0, z=300)],
             ui=[tag("TRAVAIL", t0=0, y=250, size=96, tilt=3)], sfx=[sfx("pop", 0)]),
        dict(cut="minuscule", set=STUDIO, dof=0,
             cam=push("full", 0, 60, 1.15, amt=1.06, zk=.9),
             items=[A("toi", 0, 60, 1.15, track=[dict(t=0, expr="sad"), dict(t=0, act="hands", rx=-160, ry=-420, lx=160, ly=-420), dict(t=0, squash=.9)])],
             ui=[tag("MINUSCULE", t0="@minuscule", y=250, size=96, tilt=-3)], sfx=[sfx("pop", "@minuscule")]),
    ])

    # 39 Ta famille te demande si tu aimes Paris.
    S.append([
        dict(set=dict(name="kitchen"), dof=6,
             cam=push("med", 0, 60, 1.15, amt=1.08),
             items=[A("maman", 0, 60, 1.15, holdR=PHONE, track=[dict(t=0, expr="joy"), dict(t=0, act="hand", side="R", x=-200, y=-500), dict(t="@demande", talk=1.2)])],
             ui=[bubble("Tu aimes\nParis ?", "@demande", 560, 470, 60)]),
    ])

    # 40 Tu réponds que c'est incroyable.
    S.append([
        dict(set=STUDIO, dof=6,
             cam=push("med", 0, 60, 1.15, amt=1.08),
             items=[A("toi", 0, 60, 1.15, holdR=PHONE, track=[dict(t=0, expr="joy"), dict(t=0, act="hand", side="R", x=-200, y=-500), dict(t=0, talk=1.0), dict(t="@incroyable", sym="sweat")])],
             ui=[bubble("C'est\nincroyable !", "@réponds", 560, 470, 60)]),
    ])

    # 41 Puis tu regardes ton loyer qui vient de tomber.
    S.append([
        dict(set=PLAIN("#ffd6d0", "#ffc0b8"), dof=0,
             cam=static(0, -560, 1.0, 1.06), shake=[dict(t="@tomber", amt=12, dur=.35)],
             items=[phone_insert("LOYER\nPRÉLEVÉ\n\n- 750 €", color="#fff0f0", tc="#e8433b", ts=90)],
             ui=[tag("LE LOYER", t0="@loyer", y=1420, size=100, tilt=-4)], sfx=[sfx("boom", "@tomber")]),
    ])

    # 42 Et toi, tu pourrais vivre à Paris ?
    S.append([
        dict(set=dict(name="plain", color=TEAL, dots="#46c4aa"), dof=0,
             cam=push("med", 0, 60, 1.15, amt=1.06),
             items=[A("toi", 0, 60, 1.15, track=[dict(t=0, expr="happy"), dict(t=0, talk=.6), dict(t="@vivre", act="point", side="L", look=.3)])],
             ui=[tag("ET TOI ?", t0=.05, y=230, size=96, tilt=-3), tag("VIVRE À PARIS ?", t0="@vivre", y=340, size=70, tilt=3)],
             sfx=[sfx("pop", .05), sfx("pop", "@vivre")]),
    ])
    return S
