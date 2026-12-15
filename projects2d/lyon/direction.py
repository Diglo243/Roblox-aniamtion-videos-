"""« Pourquoi c'est horrible de vivre à Lyon ? » — shot list, cued on the spoken words.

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
LYON = dict(name="lyon")
WINTER = dict(name="lyon", winter=True)
STUDIO = dict(name="studio")
METRO = dict(name="metro", sign="MÉTRO A")
WAGON = dict(name="wagon")
PHONE = dict(name="phone", s=.4, dy=-10)
COLD = dict(kind="tint", color="rgba(90,120,170,.14)", t0=0)


def phone_insert(text, color="#e8f4ff", tc="#2a4fa8", ts=84):
    return P("phone", 0, -640, 1.0, pop=0, screen=color, text=text, tc=tc, ts=ts, w=620, h=1100, ty=-120)


def ride(x=0, ground=60, track=(), color="#e8433b", who="toi"):
    """hero riding a bike (bike behind the rider so the legs reach the pedals)"""
    return [P("bike", x, ground, 1.0, z=29, color=color), A(who, x - 50, ground - 250, 1.15, sit=1, z=30, track=list(track))]


def direction():
    S = []

    # 0 Pourquoi c'est horrible de vivre à Lyon ?
    S.append([
        dict(set=LYON, dof=4,
             cam=push("med", 0, 60, 1.15, amt=1.1),
             punch=[dict(t="@Lyon", amt=.1)],
             items=[A("toi", 0, 60, 1.15, track=[dict(t=0, expr="annoyed"), dict(t="@horrible", act="facepalm", side="R"), dict(t="@Lyon", sym="sweat")])],
             ui=[tag("LYON", t0="@Lyon", y=250, size=130, tilt=-4)], sfx=[sfx("pop", "@Lyon")]),
    ])

    # 1 T'as 22 ans et tu viens de débarquer à Lyon pour commencer ta nouvelle vie.
    S.append([
        dict(set=LYON,
             cam=push("full", 0, 60, 1.15, amt=1.06, zk=1.0),
             items=[A("toi", -800, 60, 1.15, holdR=dict(name="suitcase", s=.6), track=[dict(t=0, expr="joy"), dict(t=0, to=0, dur=1.6, gait="walk"), dict(t="@nouvelle", act="wave", side="L")])],
             ui=[tag("22 ANS", t0="@ans", y=230, size=100, tilt=-3), tag("NOUVELLE VIE", t0="@nouvelle", y=340, size=74, tilt=3)],
             sfx=[sfx("steps", 0, -26), sfx("pop", "@ans"), sfx("pop", "@nouvelle")]),
    ])

    # 2 Tu découvres les belles rues, les bâtiments anciens, les restaurants et les quais du Rhône.
    S.append([
        dict(set=dict(name="lyon", bridge=False), dof=0,
             cam=[dict(t=0, x=-900, y=-1000, z=.75), dict(t="@end", x=-300, y=-1000, z=.78)],
             ui=[tag("LES BELLES RUES", t0="@rues", y=230, size=80, tilt=-3)], sfx=[sfx("pop", "@rues")]),
        dict(cut="bâtiments", set=LYON, dof=0,
             cam=static(400, -1050, 1.0, 1.06),
             ui=[tag("BÂTIMENTS ANCIENS", t0=0, y=230, size=72, tilt=3)], sfx=[sfx("pop", 0)]),
        dict(cut="restaurants", set=dict(name="cafe", sign="BOUCHON"), dof=0,
             cam=static(0, -640, .82, 1.06),
             items=[A("t1", -620, 120, 1.15, sit=1, track=[dict(t=0, expr="joy"), dict(t=0, act="eat", side="R")]), A("t3", -380, 120, 1.15, sit=1, track=[dict(t=0, expr="laugh"), dict(t=0, act="talk")]), A("collegue2", 380, 120, 1.15, sit=1, track=[dict(t=0, expr="happy"), dict(t=0, act="eat", side="L")]), A("papa", 620, 120, 1.15, sit=1, track=[dict(t=0, expr="laugh"), dict(t=0, act="laugh")]), P("table", -500, 230, 1.0, w=600, h=240, cloth="#e8433b", z=300), P("table", 500, 230, 1.0, w=600, h=240, cloth="#e8433b", z=300)],
             ui=[tag("LES RESTAURANTS", t0=0, y=230, size=76, tilt=-3)], sfx=[sfx("pop", 0)]),
        dict(cut="quais", set=LYON, dof=0,
             cam=[dict(t=0, x=0, y=-700, z=.62), dict(t="@end", x=0, y=-700, z=.66)],
             ui=[tag("LES QUAIS DU RHÔNE", t0="@quais", y=230, size=70, tilt=3)], sfx=[sfx("sparkle", "@Rhône")]),
    ])

    # 3 Tu regardes les photos sur Internet.
    S.append([
        dict(set=PLAIN("#d7ecfb", "#c3e2f8"), dof=0,
             cam=static(0, -560, 1.0, 1.06),
             items=[phone_insert("LYON\n\n5 ÉTOILES\n★★★★★", ts=76)],
             ui=[tag("SUR INTERNET", t0="@Internet", y=1420, size=80, tilt=-3)], sfx=[sfx("pop", 0), sfx("pop", "@Internet")]),
    ])

    # 4 Tu te dis que cette ville a tout pour plaire.
    S.append([
        dict(set=LYON, dof=6,
             cam=push("cu", 0, 60, 1.15, amt=1.1),
             items=[A("toi", 0, 60, 1.15, track=[dict(t=0, expr="love"), dict(t="@plaire", sym="stars")])],
             fx=[dict(kind="hearts", t0="@plaire")],
             ui=[tag("TOUT POUR PLAIRE", t0="@tout", y=300, size=80, tilt=-4)], sfx=[sfx("sparkle", "@plaire")]),
    ])

    # 5 Premier problème, le logement.
    S.append([
        dict(set=dict(name="plain", color="#e8433b", rays="#ffffff"), dof=0,
             cam=push("med", 0, 60, 1.15, amt=1.1),
             items=[A("toi", 0, 60, 1.15, track=[dict(t=0, expr="worried"), dict(t="@logement", act="scared", sym="sweat")])],
             ui=[tag("PROBLÈME N°1", t0="@Premier", y=230, size=90, tilt=-3), tag("LE LOGEMENT", t0="@logement", y=350, size=80, tilt=3)],
             sfx=[sfx("pop", "@Premier"), sfx("boom", "@logement")]),
    ])

    # 6 Tu trouves un appartement à 900 euros par mois.
    S.append([
        dict(set=PLAIN("#d7ecfb", "#c3e2f8"), dof=0,
             cam=static(0, -560, 1.0, 1.06),
             items=[phone_insert("APPART\nLYON\n\n900 € / MOIS")],
             ui=[tag("900 € !", t0="@euros", y=1420, size=110, tilt=-4)], sfx=[sfx("pop", 0), sfx("boom", "@euros")]),
    ])

    # 7 Tu visites. 35 mètres carrés, une cuisine minuscule et une chambre tellement petite que ton lit touche presque les deux murs.
    S.append([
        dict(set=STUDIO,
             cam=push("full", 0, 60, 1.15, amt=1.05, zk=1.0),
             items=[A("toi", -600, 60, 1.15, track=[dict(t=0, expr="happy"), dict(t=0, to=0, dur=.8, gait="walk"), dict(t="@mètres", expr="shock", act="lookAround")])],
             ui=[tag("LA VISITE", t0=.05, y=230, size=86, tilt=-3), tag("35 m²", t0="@mètres", y=360, size=110, tilt=3)], sfx=[sfx("pop", .05), sfx("boom", "@mètres")]),
        dict(cut="cuisine", set=STUDIO, dof=0,
             cam=static(850, -560, 1.0, 1.06),
             items=[A("toi", 1100, 60, 1.15, track=[dict(t=0, expr="shock"), dict(t=0, act="point", side="R", look=-.4), dict(t=.2, sym="sweat")])],
             ui=[tag("CUISINE MINUSCULE", t0=0, y=230, size=72, tilt=-3)], sfx=[sfx("pop", 0)]),
        dict(cut="chambre", set=PLAIN("#f2e6d8", "#ead9c4"), dof=0,
             cam=static(0, -600, 1.0, 1.05),
             items=[P("tinyRoom", 0, -420, 1.0, pk=dict(w=[[0, 780], ["@touche", 780], ["@murs", 600, "in"]]))],
             ui=[tag("UNE CHAMBRE MINI", t0=0, y=230, size=76, tilt=3), tag("LE LIT TOUCHE LES MURS", t0="@murs", y=1420, size=62, tilt=-3)],
             sfx=[sfx("pop", 0), sfx("boom", "@murs")]),
    ])

    # 8 Mais l'agent immobilier te dit que c'est une opportunité rare.
    S.append([
        dict(set=STUDIO, dof=6,
             cam=push("med", 0, 60, 1.15, amt=1.08),
             items=[A("collegue", 0, 60, 1.15, track=[dict(t=0, expr="smug"), dict(t="@dit", act="present", side="L"), dict(t="@dit", talk=1.8), dict(t="@rare", sym="stars")])],
             ui=[tag("L'AGENT IMMOBILIER", t0=.05, y=1460, size=66, tilt=-3), bubble("C'est une\nopportunité rare !", "@dit", 560, 470, 56)],
             sfx=[sfx("pop", .05), sfx("sparkle", "@rare")]),
    ])

    # 9 Tu signes.
    S.append([
        dict(set=PLAIN("#fff3c4", "#ffe58a"), dof=0,
             cam=static(0, -560, 1.0, 1.05), shake=[dict(t=.25, amt=8, dur=.25)],
             items=[P("dossier", 0, -480, 2.0, labels=["BAIL", "BAIL", "BAIL", "BAIL", "CONTRAT"])],
             ui=[tag("SIGNÉ !", t0=.2, y=1420, size=110, tilt=-5)], sfx=[sfx("boom", .2)]),
    ])

    # 10 Le lendemain, tu dois traverser la ville pour aller travailler.
    S.append([
        dict(set=LYON,
             cam=push("full", 0, 60, 1.15, amt=1.05, zk=1.0),
             items=[A("toi", -700, 60, 1.15, track=[dict(t=0, expr="sleepy"), dict(t=0, to=200, dur=1.8, gait="walk")])],
             ui=[tag("LE LENDEMAIN", t0=.05, y=230, size=86, tilt=-3), tag("TRAVERSER LA VILLE", t0="@traverser", y=340, size=66, tilt=3)],
             sfx=[sfx("pop", .05), sfx("pop", "@traverser")]),
    ])

    # 11 Tu prends le métro.
    S.append([
        dict(set=METRO,
             cam=push("full", 0, 60, 1.15, amt=1.05, zk=1.0),
             items=[A("toi", -330, 60, 1.15, track=[dict(t=0, expr="neutral"), dict(t=0, to=0, dur=.6, gait="walk")])],
             ui=[tag("LE MÉTRO", t0="@métro", y=230, size=90, tilt=-3)], sfx=[sfx("pop", "@métro")]),
    ])

    CROWD = lambda: [A(n, x, 60, 1.15, z=5 + i, track=[dict(t=0, expr=e, look=.3)]) for i, (n, x, e) in enumerate(
        [("t1", -560, "sleepy"), ("t4", -280, "annoyed"), ("collegue2", 280, "sleepy"), ("t5", 560, "neutral")])]
    # 12 Il est 8 heures.
    S.append([
        dict(set=dict(name="metro", sign="MÉTRO A", clock="08:00"),
             cam=push("full", 0, 60, 1.15, amt=1.05, zk=.8),
             items=CROWD() + [A("toi", 0, 120, 1.15, z=20, track=[dict(t=0, expr="sleepy")])],
             ui=[tag("8 HEURES", t0="@heures", y=230, size=96, tilt=-3)], sfx=[sfx("pop", "@heures")]),
    ])

    # 13 Tout le monde semble avoir décidé de prendre exactement la même rame que toi.
    PACK = [A("t1", -330, 60, 1.15, track=[dict(t=0, expr="annoyed")]), A("t4", 330, 60, 1.15, track=[dict(t=0, expr="pain")]),
            A("collegue", -170, 90, 1.15, z=-5, track=[dict(t=0, expr="sleepy")]), A("t5", 170, 90, 1.15, z=-5, track=[dict(t=0, expr="pain")])]
    S.append([
        dict(set=WAGON,
             cam=push("full", 0, 60, 1.15, amt=1.06, zk=.95), shake=[dict(t="@même", amt=6, dur=.4)],
             items=PACK + [A("toi", 0, 70, 1.15, z=10, track=[dict(t=0, expr="pain"), dict(t=0, act="hands", rx=-30, ry=-330, lx=30, ly=-330), dict(t="@rame", sym="sweat")])],
             ui=[tag("TOUT LE MONDE", t0="@Tout", y=230, size=86, tilt=-3), tag("LA MÊME RAME", t0="@même", y=340, size=78, tilt=3)],
             sfx=[sfx("pop", "@Tout"), sfx("pop", "@même")]),
    ])

    # 14 Tu arrives à Bellecour complètement écrasé.
    S.append([
        dict(set=dict(name="metro", sign="BELLECOUR"),
             cam=push("full", 0, 60, 1.15, amt=1.06, zk=1.0),
             items=[A("toi", 0, 60, 1.15, track=[dict(t=0, expr="pain"), dict(t="@écrasé", squash=.82), dict(t="@écrasé", sym="sweat"), dict(t="@écrasé", shiver=.8)])],
             ui=[tag("BELLECOUR", t0=0, y=230, size=100, tilt=-3), tag("ÉCRASÉ", t0="@écrasé", y=380, size=110, tilt=-4)], sfx=[sfx("boom", "@écrasé")]),
    ])

    # 15 Tu décides de prendre ton vélo pour éviter les transports.
    S.append([
        dict(set=LYON,
             cam=[dict(t=0, x=-200, y=-430, z=1.0), dict(t="@end", x=200, y=-430, z=1.05)],
             items=[P("bike", 0, 60, 1.0, z=29, keys=[dict(t=0, x=-200), dict(t=2.3, x=200)]),
                    A("toi", -250, -190, 1.15, sit=1, z=30, track=[dict(t=0, expr="joy"), dict(t=0, act="hands", rx=160, ry=-330, lx=220, ly=-330), dict(t=0, to=150, dur=2.3, gait="slide")])],
             ui=[tag("LE VÉLO", t0="@vélo", y=230, size=100, tilt=-3)], sfx=[sfx("pop", "@vélo")]),
    ])

    # 16 Sauf que Lyon possède des montées partout.
    S.append([
        dict(set=dict(name="road"),
             cam=[dict(t=0, x=0, y=-430, z=1.0, roll=0), dict(t="@montées", x=0, y=-430, z=1.0, roll=-14, ease="out"), dict(t="@end", x=0, y=-430, z=1.05, roll=-16)],
             items=ride(0, 60, [dict(t=0, expr="determined"), dict(t=0, act="hands", rx=160, ry=-330, lx=220, ly=-330), dict(t="@montées", expr="pain", sym="sweat")]),
             ui=[tag("DES MONTÉES", t0="@montées", y=230, size=96, tilt=-3), tag("PARTOUT", t0="@partout", y=350, size=86, tilt=3)],
             sfx=[sfx("pop", "@montées"), sfx("pop", "@partout")]),
    ])

    # 17 Au bout de dix minutes, tu transpires comme si tu venais de terminer un marathon.
    S.append([
        dict(set=dict(name="road"), dof=6, fx=[dict(kind="tint", color="rgba(255,150,40,.12)", t0=0)],
             cam=[dict(t=0, x=-50, y=-760, z=1.8, roll=-14), dict(t="@end", x=-50, y=-760, z=1.95, roll=-14)],
             items=ride(0, 60, [dict(t=0, expr="pain"), dict(t=0, act="hands", rx=160, ry=-330, lx=220, ly=-330), dict(t=0, sym="sweat"), dict(t="@transpires", shiver=1.0)]),
             ui=[tag("10 MINUTES", t0="@minutes", y=230, size=90, tilt=-3), tag("MARATHON", t0="@marathon", y=350, size=96, tilt=3)],
             sfx=[sfx("pop", "@minutes"), sfx("boom", "@marathon")]),
    ])

    # 18 Et tu n'as même pas encore commencé ta journée.
    S.append([
        dict(set=dict(name="office"), dof=6,
             cam=push("med", 0, 60, 1.15, amt=1.08),
             items=[A("toi", 0, 60, 1.15, track=[dict(t=0, expr="pain"), dict(t=0, act="facepalm", side="R"), dict(t=0, sym="sweat")])],
             ui=[tag("JOURNÉE PAS COMMENCÉE", t0="@commencé", y=250, size=60, tilt=-3)], sfx=[sfx("pop", "@commencé")]),
    ])

    BOUCH = dict(name="cafe", sign="BOUCHON LYONNAIS")
    TBL = [P("table", 0, 230, 1.0, w=1100, h=240, cloth="#e8433b", z=300)]
    # 19 À midi, tu veux manger dans un bouchon lyonnais.
    S.append([
        dict(set=BOUCH,
             cam=push("full", 0, 60, 1.15, amt=1.05, zk=.95),
             items=[A("toi", -600, 60, 1.15, track=[dict(t=0, expr="love"), dict(t=0, to=0, dur=.9, gait="walk"), dict(t="@bouchon", act="rub", side="L")])],
             ui=[tag("MIDI", t0=.05, y=230, size=100, tilt=-3), tag("BOUCHON LYONNAIS", t0="@bouchon", y=340, size=70, tilt=3)], sfx=[sfx("pop", .05), sfx("pop", "@bouchon")]),
    ])

    # 20 Tu regardes les prix.
    S.append([
        dict(set=BOUCH, dof=6,
             cam=push("med", 0, 90, 1.15, amt=1.1, sit=True),
             items=TBL + [A("toi", 0, 90, 1.15, sit=1, holdR=dict(name="book", s=1.1, color="#7a3b2e"), track=[dict(t=0, expr="neutral"), dict(t=0, act="show", side="R"), dict(t="@prix", expr="shock", sym="!")])],
             ui=[tag("LES PRIX…", t0="@prix", y=250, size=96, tilt=-3)], sfx=[sfx("boom", "@prix")]),
    ])

    BILL_ITEMS = [["PLAT", "24 €"], ["DESSERT", "11 €"], ["BOISSON", "7 €"]]
    # 21 Tu commandes un plat, un dessert et une boisson.
    S.append([
        dict(set=PLAIN("#ffe9a8", "#ffdc85"), dof=0,
             cam=static(0, -560, 1.0, 1.04),
             items=[P("bill", 0, -700, 1.4, title="COMMANDE", items=BILL_ITEMS, pk=dict(n=[[0, 0], ["@plat", 0], ["@plat+.01", 1], ["@dessert", 1], ["@dessert+.01", 2], ["@boisson", 2], ["@boisson+.01", 3]]))],
             sfx=[sfx("pop", "@plat"), sfx("pop", "@dessert"), sfx("pop", "@boisson")]),
    ])

    # 22 L'addition arrive.
    S.append([
        dict(set=dict(name="plain", color="#e8433b", rays="#ffffff"), dof=0,
             cam=static(0, -560, 1.0, 1.06), shake=[dict(t="@arrive", amt=10, dur=.3)],
             items=[P("bill", 0, -720, 1.4, items=BILL_ITEMS, total="42 €", pop=0)],
             ui=[tag("L'ADDITION", t0="@addition", y=1470, size=96, tilt=-4)], sfx=[sfx("boom", "@arrive")]),
    ])

    # 23 Tu comprends pourquoi les Lyonnais aiment autant les quenelles : au moins, ça tient au ventre.
    S.append([
        dict(set=BOUCH, dof=6,
             cam=push("med", 0, 90, 1.15, amt=1.1, sit=True),
             items=TBL + [A("toi", 0, 90, 1.15, sit=1, track=[dict(t=0, expr="confused"), dict(t=0, act="think", side="R"), dict(t="@Lyonnais", sym="?")])]),
        dict(cut="quenelles", set=PLAIN("#ffe0c7", "#ffcfa6"), dof=0,
             cam=static(0, -560, 1.0, 1.06),
             items=[P("quenelle", 0, -560, 1.5, pop=0)],
             ui=[tag("LES QUENELLES", t0="@quenelles", y=330, size=90, tilt=-3)], sfx=[sfx("pop", "@quenelles")]),
        dict(cut="tient", set=BOUCH, dof=6,
             cam=push("med", 0, 90, 1.15, amt=1.1, sit=True),
             items=TBL + [A("toi", 0, 90, 1.15, sit=1, track=[dict(t=0, expr="happy"), dict(t=0, act="rub", side="L"), dict(t="@ventre", squash=1.0)])],
             ui=[tag("ÇA TIENT AU VENTRE", t0="@ventre", y=250, size=70, tilt=3)], sfx=[sfx("pop", "@ventre")]),
    ])

    # 24 L'hiver arrive.
    S.append([
        dict(set=WINTER, fx=[COLD, dict(kind="snow", t0=0, n=40, alpha=.7)],
             cam=[dict(t=0, x=0, y=-1100, z=.62), dict(t="@end", x=0, y=-900, z=.66)],
             ui=[tag("L'HIVER", t0="@hiver", y=230, size=110, tilt=-3)], sfx=[sfx("wind", 0, -24)]),
    ])

    # 25 Il fait froid, le ciel est gris et tu découvres le vent dans les rues.
    S.append([
        dict(set=WINTER, fx=[COLD, dict(kind="snow", t0=0, n=40, alpha=.7)],
             cam=push("full", 0, 60, 1.15, amt=1.05, zk=1.0),
             items=[A("toi_hiver", 0, 60, 1.15, track=[dict(t=0, expr="pain"), dict(t="@froid", shiver=1.2), dict(t="@vent", act="hug"), dict(t="@vent", expr="shock")])],
             ui=[tag("FROID", t0="@froid", y=230, size=90, tilt=-3), tag("GRIS", t0="@gris", y=340, size=80, tilt=3), tag("LE VENT", t0="@vent", y=450, size=86, tilt=-3)],
             sfx=[sfx("pop", "@froid"), sfx("pop", "@gris"), sfx("wind", "@vent", -20)]),
    ])

    # 26 Tu pensais que Lyon serait toujours agréable.
    S.append([
        dict(set=WINTER, dof=6, fx=[COLD],
             cam=push("med", 0, 60, 1.15, amt=1.08),
             items=[A("toi_hiver", 0, 60, 1.15, track=[dict(t=0, expr="sad"), dict(t=0, act="think", side="R"), dict(t=0, shiver=.6)])],
             ui=[tag("TOUJOURS AGRÉABLE ?", t0="@agréable", y=250, size=70, tilt=-3)], sfx=[sfx("pop", "@agréable")]),
    ])

    # 27 Mais ton nez vient de comprendre la réalité.
    S.append([
        dict(set=WINTER, dof=7, fx=[COLD, dict(kind="snow", t0=0, n=30, alpha=.6)],
             cam=push("cu", 0, 60, 1.15, amt=1.15),
             items=[A("toi_hiver", 0, 60, 1.15, ap=dict(redNose=True), track=[dict(t=0, expr="cry"), dict(t=0, shiver=1.0)])],
             ui=[tag("MON NEZ…", t0="@nez", y=300, size=100, tilt=-4), UI("arrow", t0="@nez+.2", x=610, y=940, dir=135, len=170)],
             sfx=[sfx("pop", "@nez")]),
    ])

    # 28 Ton ami de Marseille t'envoie une photo de la plage.
    S.append([
        dict(set=PLAIN("#d7ecfb", "#c3e2f8"), dof=0,
             cam=static(0, -560, 1.0, 1.06),
             items=[P("beachPhone", 0, -640, 1.0, pop=0, caption="Coucou de Marseille !")],
             ui=[tag("TON AMI DE MARSEILLE", t0="@ami", y=230, size=64, tilt=-3)], sfx=[sfx("pop", "@ami"), sfx("pop", "@photo")]),
    ])

    # 29 Il te demande si tu profites du soleil.
    S.append([
        dict(set=dict(name="port"), dof=5,
             cam=push("med", 0, 60, 1.15, amt=1.08),
             items=[A("ami", 0, 60, 1.15, holdL=PHONE, track=[dict(t=0, expr="smug"), dict(t=0, act="show", side="L"), dict(t="@demande", talk=1.4)])],
             ui=[bubble("Tu profites\ndu soleil ?", "@demande", 560, 470, 60)]),
    ])

    # 30 Tu regardes par la fenêtre.
    S.append([
        dict(set=STUDIO, fx=[COLD],
             cam=[dict(t=0, x=0, y=-640, z=1.4), dict(t="@end", x=0, y=-660, z=1.5)],
             items=[A("toi_hiver", 0, 60, 1.15, back=True, track=[dict(t=0, expr="neutral")])]),
    ])

    # 31 Il pleut.  32 Encore.
    S.append([
        dict(set=PLAIN("#c9d1dc", "#b8c1ce"), dof=0,
             cam=static(0, -600, 1.0, 1.06),
             items=[P("rainWindow", 0, -620, 1.5)],
             ui=[tag("IL PLEUT", t0="@pleut", y=1430, size=100, tilt=-3)], sfx=[sfx("pop", "@pleut")]),
    ])
    S.append([
        dict(set=PLAIN("#c9d1dc", "#b8c1ce"), dof=0,
             cam=static(0, -600, 1.06, 1.04),
             items=[P("rainWindow", 0, -620, 1.5)],
             ui=[tag("ENCORE.", t0=0, y=230, size=110, tilt=4)], sfx=[sfx("boom", 0, -24)]),
    ])

    # 33 Et pourtant, quand quelqu'un te demande si Lyon est une belle ville, tu réponds immédiatement oui.
    S.append([
        dict(set=LYON, dof=5,
             cam=push("med", 0, 60, 1.15, amt=1.08),
             items=[A("t2", 0, 60, 1.15, track=[dict(t=0, expr="confused"), dict(t="@demande", act="explain"), dict(t="@demande", talk=1.8)])],
             ui=[bubble("Lyon, c'est une\nbelle ville ?", "@demande", 560, 470, 56)]),
        dict(cut="réponds", set=LYON, dof=5,
             cam=push("med", 0, 60, 1.15, amt=1.1), punch=[dict(t="@oui", amt=.1)],
             items=[A("toi", 0, 60, 1.15, track=[dict(t=0, expr="joy"), dict(t="@oui", act="cheer")])],
             ui=[bubble("OUI !", "@oui", 560, 480, 90)], sfx=[sfx("pop", "@oui")]),
    ])

    # 34 Parce que malgré tout, tu commences à t'y sentir chez toi.
    S.append([
        dict(set=LYON, dof=3,
             cam=push("full", 0, 60, 1.15, amt=1.06, zk=1.0),
             items=[A("toi", 0, 60, 1.15, track=[dict(t=0, expr="love"), dict(t="@sentir", act="hug")])],
             fx=[dict(kind="hearts", t0="@chez")],
             ui=[tag("CHEZ TOI", t0="@chez", y=230, size=110, tilt=-3)], sfx=[sfx("sparkle", "@chez")]),
    ])

    # 35 Et toi, tu pourrais vivre à Lyon ?
    S.append([
        dict(set=dict(name="plain", color=TEAL, dots="#46c4aa"), dof=0,
             cam=push("med", 0, 60, 1.15, amt=1.06),
             items=[A("toi", 0, 60, 1.15, track=[dict(t=0, expr="happy"), dict(t=0, talk=.6), dict(t="@vivre", act="point", side="L", look=.3)])],
             ui=[tag("ET TOI ?", t0=.05, y=230, size=96, tilt=-3), tag("VIVRE À LYON ?", t0="@vivre", y=340, size=76, tilt=3)],
             sfx=[sfx("pop", .05), sfx("pop", "@vivre")]),
    ])
    return S
