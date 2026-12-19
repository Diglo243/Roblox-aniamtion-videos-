"""« Pourquoi c'est horrible de vivre dans le Val-d.Oise ? » — shot list, cued on the spoken words.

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


def direction():
    S = []
    BAG = dict(name="shopBag", s=.55)
    ROWS = lambda st, st2="À L'HEURE": [["07:42", "PARIS NORD", st], ["07:57", "PARIS NORD", st2], ["08:12", "PARIS NORD", st2]]
    TRAIN = lambda t0, t1, x0=-2800, x1=2800, ease="linear": P("metroTrain", 0, -60, 1.0, z=20, full=True, keys=[dict(t=t0, x=x0), dict(t=t1, x=x1, ease=ease)])
    GARE = dict(name="metro", sign="LIGNE H")
    B95 = dict(name="banlieue", sign="95", signSize=150)
    BANM = dict(name="banlieue", sign="95", signX=-4000)
    NIGHT = dict(name="banlieue", night=True)
    GREEN = dict(name="plain", color="#bfe6a8", dots="#aedc94")
    TREES = [P("tree", x, 60, k, z=z) for x, k, z in [(-620, 1.1, 2), (600, 1.2, 2), (-260, .8, 1), (300, .85, 1)]]
    BOARD = lambda rows, pop=0, z=None, **kw: P("trainBoard", 0, -720, 1.0, rows=rows, blink=True, pop=pop, **(dict(z=z) if z else {}), **kw)
    GREY = PLAIN("#c9d1dc", "#b8c1ce")
    PARIS = dict(name="paris", towerX=290, towerK=.42)
    FRIENDS = lambda tr1, tr2, **kw: [A("t2", -230, 60, 1.15, track=tr1, **kw), A("collegue2", 230, 60, 1.15, track=tr2, **kw)]

    # 0 Pourquoi c'est horrible de vivre dans le Val-d'Oise ?
    S.append([
        dict(set=B95, dof=4, cam=push("med", 0, 60, 1.15, amt=1.1), punch=[dict(t="@dans", amt=.1)],
             items=[A("toi", 0, 60, 1.15, track=[dict(t=0, expr="annoyed"), dict(t="@horrible", act="facepalm", side="R"), dict(t="@dans", sym="sweat")])],
             ui=[tag("LE VAL-D'OISE", t0="@dans", y=250, size=110, tilt=-4)], sfx=[sfx("pop", "@dans")]),
    ])
    # 1 Au début, tu te dis que le 95, c'est le compromis parfait.
    S.append([
        dict(set=dict(name="banlieue", sign="95", signSize=150, signX=-300), cam=[dict(t=0, x=0, y=-800, z=.78), dict(t="@end", x=0, y=-700, z=.86)],
             items=[A("toi", 100, 60, 1.15, track=[dict(t=0, expr="smug"), dict(t="@95", act="pointUp", side="R"), dict(t="@compromis", act="proud", expr="proud", sym="stars")])],
             ui=[tag("LE 95", t0="@95", y=230, size=120, tilt=-3), tag("COMPROMIS PARFAIT", t0="@compromis", y=350, size=84, tilt=3)],
             sfx=[sfx("pop", "@95"), sfx("sparkle", "@compromis")]),
    ])
    # 2 Tu veux rester proche de Paris, mais sans payer le prix d'un appartement parisien.
    S.append([
        dict(set=PARIS, cam=[dict(t=0, x=0, y=-560, z=.95), dict(t="@end", x=0, y=-560, z=1.0)],
             items=[A("toi", -230, 60, 1.15, track=[dict(t=0, expr="joy"), dict(t="@Paris", act="present", side="R")])],
             ui=[tag("PROCHE DE PARIS", t0="@proche", y=230, size=86, tilt=-3)], sfx=[sfx("pop", "@proche")]),
        dict(cut="sans", set=PLAIN("#fdeaea", "#f8d6d6"), dof=0, cam=static(0, -560, 1.0, 1.06),
             items=[phone_insert("APPART\nPARISIEN\n\n€€€€€", color="#fff0f0", tc="#e8433b")],
             ui=[tag("❌", t0="@prix", y=330, size=170, tilt=0), tag("SANS LE PRIX PARISIEN", t0="@prix", y=1430, size=72, tilt=-3)],
             sfx=[sfx("pop", 0), sfx("boom", "@prix")]),
    ])
    # 3 Tu trouves un logement, tu t'installes et tu te dis que tu as enfin trouvé ton équilibre.
    S.append([
        dict(set=dict(name="living"), dof=4, cam=push("full", 0, 60, 1.15, amt=1.05, zk=1.0),
             items=[A("toi", -500, 60, 1.15, holdR=dict(name="box", s=.5, text="CARTONS"), track=[dict(t=0, expr="joy"), dict(t=0, to=0, dur=.9, gait="walk")])],
             ui=[tag("TON LOGEMENT", t0="@logement", y=230, size=96, tilt=-3)], sfx=[sfx("steps", 0, -26), sfx("pop", "@logement")]),
        dict(cut="dis", set=dict(name="living"), dof=5, cam=push("med", 0, 60, 1.15, amt=1.1),
             items=[A("toi", 0, 60, 1.15, track=[dict(t=0, expr="love"), dict(t=0, act="stretch"), dict(t="@équilibre", sym="stars")])],
             ui=[tag("L'ÉQUILIBRE", t0="@équilibre", y=250, size=110, tilt=-3)], sfx=[sfx("sparkle", "@équilibre")]),
    ])
    # 4 Le matin, tu prends ton café tranquillement.
    S.append([
        dict(set=dict(name="kitchen"), dof=5, cam=push("med", 0, 60, 1.15, amt=1.08),
             items=[A("toi", 0, 60, 1.15, holdR=dict(name="coffee", s=.5), track=[dict(t=0, expr="happy"), dict(t="@tranquillement", sym="notes")])],
             ui=[tag("LE MATIN", t0="@matin", y=250, size=100, tilt=-3), tag("TRANQUILLE", t0="@tranquillement", y=360, size=90, tilt=3)],
             sfx=[sfx("pop", "@matin"), sfx("pop", "@tranquillement")]),
    ])
    # 5 Tu regardes ton téléphone : ton train arrive bientôt.
    S.append([
        dict(set=dict(name="kitchen"), dof=5, cam=push("med", 0, 60, 1.15, amt=1.1),
             items=[A("toi", 0, 60, 1.15, holdL=PHONE, track=[dict(t=0, expr="neutral"), dict(t=0, act="show", side="L")])], sfx=[sfx("pop", .1)]),
        dict(cut="train", set=PLAIN("#dff5e3", "#c8ecd0"), dof=0, cam=static(0, -560, 1.0, 1.06),
             items=[phone_insert("TRAIN\n07:42\n\nÀ L'HEURE", color="#effbf1", tc="#2f8f4a")],
             ui=[tag("BIENTÔT", t0="@bientôt", y=1420, size=100, tilt=-3)], sfx=[sfx("pop", 0), sfx("ding", "@bientôt")]),
    ])
    # 6 Tout semble sous contrôle.
    S.append([
        dict(set=dict(name="kitchen"), dof=5, cam=push("med", 0, 60, 1.15, amt=1.1),
             items=[A("toi", 0, 60, 1.15, track=[dict(t=0, expr="smug"), dict(t=0, act="crossArms"), dict(t="@contrôle", sym="stars")])],
             ui=[tag("SOUS CONTRÔLE", t0="@contrôle", y=250, size=100, tilt=-3)], sfx=[sfx("sparkle", "@contrôle")]),
    ])
    # 7 Puis tu arrives à la gare et tu découvres que ton trajet vient de prendre une autre direction.
    S.append([
        dict(set=GARE, cam=push("full", 0, 60, 1.15, amt=1.05, zk=1.0),
             items=[A("toi", -500, 60, 1.15, track=[dict(t=0, expr="happy"), dict(t=0, to=0, dur=.8, gait="walk"), dict(t="@découvres", expr="shock", sym="!")])],
             ui=[tag("LA GARE", t0="@gare", y=230, size=100, tilt=-3)], sfx=[sfx("pop", "@gare"), sfx("boom", "@découvres")]),
        dict(cut="trajet", set=GREY, dof=0, cam=static(0, -600, 1.0, 1.05),
             items=[BOARD(ROWS("PERTURBÉ", "PERTURBÉ"))],
             ui=[tag("UNE AUTRE DIRECTION", t0="@direction", y=1430, size=80, tilt=-3)], sfx=[sfx("ding", 0), sfx("pop", "@direction")]),
    ])
    # 8 Retard, incident, changement de quai…
    S.append([
        dict(set=GREY, dof=0, cam=static(0, -600, 1.0, 1.05), shake=[dict(t=0, amt=6, dur=.2)],
             items=[BOARD(ROWS("RETARD"))], ui=[tag("RETARD", t0=0, y=1430, size=120, tilt=-4)], sfx=[sfx("boom", 0)]),
        dict(cut="incident", set=dict(name="plain", color="#e8433b", rays="#ffffff"), dof=0, cam=static(0, -600, 1.06, 1.05), shake=[dict(t=0, amt=8, dur=.25)],
             items=[BOARD(ROWS("INCIDENT"))], ui=[tag("INCIDENT", t0=0, y=1430, size=120, tilt=3)], sfx=[sfx("boom", 0)]),
        dict(cut="changement", set=GREY, dof=0, cam=static(0, -600, 1.0, 1.05), shake=[dict(t=0, amt=6, dur=.2)],
             items=[BOARD(ROWS("VOIE 7"))], ui=[tag("CHANGEMENT DE QUAI", t0=0, y=1430, size=80, tilt=-3)], sfx=[sfx("boom", 0)]),
    ])
    # 9 Tu voulais simplement aller travailler, pas participer à un jeu de piste.
    S.append([
        dict(set=GARE, dof=5, cam=push("med", 0, 60, 1.15, amt=1.1),
             items=[A("toi", 0, 60, 1.15, track=[dict(t=0, expr="annoyed"), dict(t=0, act="explain"), dict(t=0, talk=1.2)])],
             ui=[bubble("Je veux juste\naller travailler…", "@voulais", 560, 470, 56)], sfx=[sfx("pop", "@voulais")]),
        dict(cut="pas", set=PLAIN("#fff3c4", "#ffe9a0"), dof=0, cam=static(0, -600, 1.0, 1.06),
             items=[P("mapPins", 0, -640, 1.0, pop=0, pins=[[-250, 380, "TOI", "#2fb59a"], [220, 200, "QUAI 1", "#e8433b"], [-220, -60, "QUAI 4", "#4fa3e0"], [230, -330, "QUAI 7", "#a77bd8"]],
                      pk=dict(n=[[0, 1], ["@participer", 4]]))],
             ui=[tag("UN JEU DE PISTE", t0="@jeu", y=1440, size=96, tilt=-3)], sfx=[sfx("pop", "@participer"), sfx("boom", "@jeu")]),
    ])
    # 10 Tu finis par monter dans le train.
    S.append([
        dict(set=GARE, cam=push("full", 0, 60, 1.15, amt=1.04, zk=.85),
             items=[TRAIN(0, .9, -2800, 0, "out"), A("toi", 0, 150, 1.15, z=200, track=[dict(t=0, expr="sleepy"), dict(t="@monter", expr="determined", act="armsUp")])],
             ui=[tag("ENFIN LE TRAIN", t0="@monter", y=230, size=90, tilt=-3)], sfx=[sfx("whoosh", 0, -20), sfx("pop", "@monter")]),
    ])
    # 11 Il est rempli, tu restes debout, ton sac coincé contre quelqu'un que tu ne connais même pas.
    PACK = [A("t1", -330, 60, 1.15, track=[dict(t=0, expr="annoyed")]), A("t4", 330, 60, 1.15, track=[dict(t=0, expr="pain")]),
            A("collegue", -170, 90, 1.15, z=-5, track=[dict(t=0, expr="sleepy")]), A("t5", 170, 90, 1.15, z=-5, track=[dict(t=0, expr="pain")])]
    S.append([
        dict(set=dict(name="wagon"), cam=push("full", 0, 60, 1.15, amt=1.06, zk=.95), shake=[dict(t="@rempli", amt=6, dur=.4)],
             items=PACK + [A("toi", 0, 70, 1.15, z=10, track=[dict(t=0, expr="pain"), dict(t=0, act="hands", rx=-30, ry=-330, lx=30, ly=-330), dict(t="@debout", sym="sweat")])],
             ui=[tag("REMPLI", t0="@rempli", y=230, size=110, tilt=-3), tag("DEBOUT", t0="@debout", y=340, size=96, tilt=3)],
             sfx=[sfx("pop", "@rempli"), sfx("pop", "@debout")]),
        dict(cut="sac", set=dict(name="wagon"), dof=4, cam=push("full", 0, 60, 1.15, amt=1.06, zk=1.15),
             items=[A("toi", -190, 60, 1.15, z=5, track=[dict(t=0, expr="embarrassed"), dict(t=0, look=.5), dict(t="@coincé", sym="sweat")]),
                    A("t4", 190, 60, 1.15, z=5, track=[dict(t=0, expr="annoyed"), dict(t=0, look=-.5), dict(t="@connais", sym="?")]),
                    P("schoolbag", 0, -360, 1.0, z=10, pop=0)],
             ui=[tag("SAC COINCÉ", t0="@coincé", y=230, size=96, tilt=-3), tag("UN INCONNU", t0="@connais", y=340, size=90, tilt=3)],
             sfx=[sfx("pop", "@coincé"), sfx("pop", "@connais")]),
    ])
    # 12 Et tu n'as même pas encore commencé ta journée.
    S.append([
        dict(set=dict(name="wagon"), dof=6, cam=push("cu", 0, 60, 1.15, amt=1.15),
             items=[A("toi", 0, 60, 1.15, track=[dict(t=0, expr="sad"), dict(t="@journée", expr="cry")])],
             ui=[tag("LA JOURNÉE…", t0="@commencé", y=250, size=100, tilt=-3), tag("N'A PAS COMMENCÉ", t0="@journée", y=360, size=84, tilt=3)],
             sfx=[sfx("pop", "@commencé"), sfx("boom", "@journée")]),
    ])
    # 13 Le soir, tu rentres enfin.
    S.append([
        dict(set=NIGHT, cam=push("full", 0, 60, 1.15, amt=1.05, zk=1.0),
             items=[A("toi", -700, 60, 1.15, track=[dict(t=0, expr="sleepy"), dict(t=0, to=100, dur=1.2, gait="walk")])],
             ui=[tag("LE SOIR", t0="@soir", y=230, size=110, tilt=-3)], sfx=[sfx("pop", "@soir")]),
    ])
    # 14 Tu rêves de te poser, mais il faut encore faire les courses, passer à la pharmacie ou récupérer un colis.
    S.append([
        dict(set=dict(name="living"), dof=5, cam=push("full", 0, 90, 1.15, amt=1.06, zk=1.0, sit=True),
             items=[A("toi", 0, 90, 1.15, sit=1, track=[dict(t=0, expr="love"), dict(t=0, act="crossArms"), dict(t="@poser", sym="zzz")])],
             ui=[tag("TE POSER…", t0="@poser", y=230, size=100, tilt=-3)], sfx=[sfx("sparkle", "@poser")]),
        dict(cut="courses", set=dict(name="market"), dof=5, cam=push("med", 0, 60, 1.15, amt=1.1),
             items=[A("toi", 0, 60, 1.15, holdR=BAG, track=[dict(t=0, expr="annoyed")])],
             ui=[tag("LES COURSES", t0=0, y=250, size=100, tilt=3)], sfx=[sfx("pop", 0)]),
        dict(cut="pharmacie", set=dict(name="cafe", sign="PHARMACIE"), dof=5, cam=push("med", 0, 60, 1.15, amt=1.1),
             items=[A("toi", 0, 60, 1.15, track=[dict(t=0, expr="sleepy"), dict(t=0, act="crossArms")])],
             ui=[tag("LA PHARMACIE", t0=0, y=250, size=100, tilt=-3)], sfx=[sfx("pop", 0)]),
        dict(cut="récupérer", set=NIGHT, dof=5, cam=push("med", 0, 60, 1.15, amt=1.1),
             items=[A("toi", 0, 60, 1.15, holdR=dict(name="box", s=.6, text="COLIS"), track=[dict(t=0, expr="pain"), dict(t=0, sym="sweat")])],
             ui=[tag("UN COLIS", t0="@colis", y=250, size=110, tilt=3)], sfx=[sfx("pop", "@colis")]),
    ])
    # 15 Et selon l'endroit où tu habites, chaque petit déplacement peut devenir une expédition.
    S.append([
        dict(set=PLAIN("#d7ecfb", "#c3e2f8"), dof=0, cam=static(0, -600, 1.0, 1.06),
             items=[P("mapPins", 0, -640, 1.0, pop=0, pins=[[-250, 380, "TOI", "#2fb59a"], [250, -380, "COURSES", "#e8433b"], [-250, -300, "PHARMACIE", "#4fa3e0"], [260, 120, "COLIS", "#a77bd8"]],
                      pk=dict(n=[[0, 1], ["@déplacement", 1], ["@expédition", 4]]))],
             ui=[tag("CHAQUE DÉPLACEMENT", t0="@déplacement", y=300, size=80, tilt=-3), tag("UNE EXPÉDITION", t0="@expédition", y=1440, size=96, tilt=3)],
             sfx=[sfx("pop", "@déplacement"), sfx("boom", "@expédition")]),
    ])
    # 16 Tu proposes à tes amis parisiens de venir chez toi.
    S.append([
        dict(set=BANM, dof=5, cam=push("med", 0, 60, 1.15, amt=1.1),
             items=[A("toi", 0, 60, 1.15, holdL=PHONE, track=[dict(t=0, expr="joy"), dict(t=0, act="show", side="L")])],
             ui=[bubble("Venez chez moi\nce week-end !", "@proposes", 560, 470, 56), tag("TES AMIS PARISIENS", t0="@parisiens", y=1460, size=76, tilt=-3)],
             sfx=[sfx("pop", "@proposes"), sfx("ding", "@parisiens")]),
    ])
    # 17 Ils te demandent : « Mais c'est loin, non ? »
    S.append([
        dict(set=PARIS, dof=4, cam=push("full", 0, 60, 1.15, amt=1.06, zk=.95),
             items=FRIENDS([dict(t=0, expr="confused"), dict(t="@Mais", act="shrug"), dict(t="@Mais", talk=1.0)], [dict(t=0, expr="worried"), dict(t="@Mais", act="crossArms")]),
             ui=[bubble("Mais c'est loin,\nnon ?", "@Mais", 540, 470, 62)], sfx=[sfx("pop", "@Mais")]),
    ])
    # 18 Pourtant, ils mettent parfois plus de temps à traverser Paris qu'à venir te voir.
    S.append([
        dict(set=dict(name="wagon"), dof=4, cam=push("full", 0, 60, 1.15, amt=1.06, zk=.95),
             items=FRIENDS([dict(t=0, expr="sleepy")], [dict(t=0, expr="pain"), dict(t=0, sym="sweat")]) + [P("stopwatch", 0, -1050, 1.3, z=20, pop="@temps", pk=dict(a=[[0, 0], ["@end", 1.6]]))],
             ui=[tag("TRAVERSER PARIS", t0="@traverser", y=1460, size=86, tilt=-3)], sfx=[sfx("pop", "@temps"), sfx("pop", "@traverser")]),
        dict(cut="venir", set=BANM, dof=4, cam=push("full", 0, 60, 1.15, amt=1.06, zk=.95),
             items=[A("toi", 0, 60, 1.15, track=[dict(t=0, expr="smug"), dict(t=0, act="crossArms"), dict(t="@voir", sym="stars")])],
             ui=[tag("PLUS RAPIDE !", t0="@voir", y=230, size=100, tilt=3)], sfx=[sfx("ding", "@voir")]),
    ])
    # 19 Heureusement, tu as des coins agréables pour te promener, des espaces verts et des villes avec leur propre ambiance.
    S.append([
        dict(set=GREEN, cam=[dict(t=0, x=-200, y=-560, z=.9), dict(t="@end", x=200, y=-560, z=.95)],
             items=TREES + [A("toi_ete", -400, 90, 1.15, z=10, track=[dict(t=0, expr="joy"), dict(t=0, to=250, dur=2.0, gait="walk")])],
             ui=[tag("HEUREUSEMENT…", t0=.05, y=230, size=90, tilt=-3), tag("DES BALADES", t0="@promener", y=340, size=90, tilt=3)],
             sfx=[sfx("birds", 0, -22), sfx("pop", .05), sfx("pop", "@promener")]),
        dict(cut="espaces", set=GREEN, cam=push("full", 0, 60, 1.15, amt=1.05, zk=.8),
             items=TREES + [A("toi_ete", 0, 90, 1.15, z=10, track=[dict(t=0, expr="love"), dict(t=0, act="armsUp")])],
             ui=[tag("ESPACES VERTS", t0=0, y=230, size=96, tilt=-3)], sfx=[sfx("pop", 0)]),
        dict(cut="villes", set=dict(name="jardin"), dof=5, cam=push("med", 0, 60, 1.15, amt=1.1),
             items=[A("toi_ete", 0, 60, 1.15, track=[dict(t=0, expr="joy"), dict(t="@ambiance", act="present", side="R", sym="notes")])],
             ui=[tag("DES VILLES", t0=0, y=250, size=100, tilt=3), tag("AVEC DU CHARME", t0="@ambiance", y=360, size=86, tilt=-3)], sfx=[sfx("pop", 0), sfx("sparkle", "@ambiance")]),
    ])
    # 20 Mais au bout d'un moment, tu comprends que dans le 95, le vrai luxe, ce n'est pas d'avoir un grand appartement… c'est d'avoir un trajet sans problème.
    S.append([
        dict(set=BANM, dof=5, cam=push("med", 0, 60, 1.15, amt=1.1),
             items=[A("toi", 0, 60, 1.15, track=[dict(t=0, expr="neutral"), dict(t="@comprends", act="think", sym="idea")])],
             ui=[tag("LE VRAI LUXE", t0="@luxe", y=250, size=110, tilt=-3)], sfx=[sfx("pop", "@luxe")]),
        dict(cut="grand", set=dict(name="living"), dof=0, cam=static(0, -700, .8, 1.06),
             ui=[tag("UN GRAND APPART ?", t0=0, y=230, size=90, tilt=3), tag("❌", t0="@appartement", y=620, size=180, tilt=0)], sfx=[sfx("pop", 0), sfx("boom", "@appartement")]),
        dict(cut="trajet", set=dict(name="plain", color="#ffd23f", rays="#fff3b0"), dof=0, cam=static(0, -600, 1.0, 1.06),
             items=[BOARD([["07:42", "PARIS NORD", "À L'HEURE"], ["07:57", "PARIS NORD", "À L'HEURE"], ["08:12", "PARIS NORD", "À L'HEURE"]])],
             ui=[tag("UN TRAJET SANS PROBLÈME", t0="@problème", y=1430, size=70, tilt=-3)], sfx=[sfx("sparkle", 0), sfx("ding", "@problème")]),
    ])
    # 21 Et toi, tu pourrais vivre dans le Val-d'Oise ou les transports te feraient déjà changer d'avis ?
    S.append([
        dict(set=dict(name="plain", color="#2a4fa8", dots="#3a62c2"), dof=0, cam=push("med", 0, 60, 1.15, amt=1.06),
             items=[A("toi", 0, 60, 1.15, track=[dict(t=0, expr="happy"), dict(t=0, talk=.6), dict(t="@vivre", act="point", side="L", look=.3), dict(t="@transports", act="shrug")])],
             ui=[tag("ET TOI ?", t0=.05, y=230, size=96, tilt=-3), tag("VIVRE DANS LE 95 ?", t0="@vivre", y=340, size=80, tilt=3), tag("OU LES TRANSPORTS… ?", t0="@transports", y=450, size=70, tilt=-3)],
             sfx=[sfx("pop", .05), sfx("pop", "@vivre"), sfx("pop", "@transports")]),
    ])
    return S
