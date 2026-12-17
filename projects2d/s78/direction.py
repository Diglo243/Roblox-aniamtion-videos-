"""« Pourquoi c'est horrible de vivre dans les Yvelines ? » — shot list, cued on the spoken words.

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
    BAG = dict(name="shopBag", s=.55)
    ROWS = lambda st: [["07:41", "PARIS ST-LAZARE", st], ["07:56", "LA DÉFENSE", "À L'HEURE"], ["08:11", "PARIS ST-LAZARE", "À L'HEURE"]]
    TRAIN = lambda t0, t1, x0=-2800, x1=2800, ease="linear": P("metroTrain", 0, -60, 1.0, z=20, full=True, keys=[dict(t=t0, x=x0), dict(t=t1, x=x1, ease=ease)])
    J = dict(name="jardin")
    RER = dict(name="metro", sign="RER A")
    ROAD = dict(name="road", sun=True)
    TREES = [P("tree", x, 60, k, z=z) for x, k, z in [(-620, 1.1, 2), (600, 1.2, 2), (-260, .8, 1), (300, .85, 1)]]
    MOVE = lambda a, b, t0, t1: [dict(t=t0, x=a), dict(t=t1, x=b, ease="inout")]
    PINS = [[-200, -300, "VERSAILLES", "#e8433b"], [220, -130, "POISSY", "#4fa3e0"], [-170, 170, "RAMBOUILLET", "#58b368"], [200, 380, "MANTES", "#a77bd8"]]

    # 0 Pourquoi c'est horrible de vivre dans les Yvelines ?
    S.append([
        dict(set=J, dof=4, cam=push("med", 0, 60, 1.15, amt=1.1), punch=[dict(t="@Yvelines", amt=.1)],
             items=[A("toi", 0, 60, 1.15, track=[dict(t=0, expr="annoyed"), dict(t="@horrible", act="facepalm", side="R"), dict(t="@Yvelines", sym="sweat")])],
             ui=[tag("LES YVELINES", t0="@Yvelines", y=250, size=110, tilt=-4)], sfx=[sfx("pop", "@Yvelines")]),
    ])
    # 1 Au début, tu te dis que t'as trouvé le bon plan.
    S.append([
        dict(set=J, dof=5, cam=push("med", 0, 60, 1.15, amt=1.1),
             items=[A("toi", 0, 60, 1.15, track=[dict(t=0, expr="smug"), dict(t="@bon", act="proud", expr="proud"), dict(t="@plan", sym="stars")])],
             ui=[tag("LE BON PLAN", t0="@bon", y=250, size=100, tilt=-3)], sfx=[sfx("sparkle", "@plan")]),
    ])
    # 2 Des maisons, des jardins, des arbres partout…
    S.append([
        dict(set=J, dof=0, cam=static(0, -900, .7, 1.06),
             ui=[tag("DES MAISONS", t0=0, y=230, size=100, tilt=-3)], sfx=[sfx("pop", 0)]),
        dict(cut="jardins", set=J, cam=push("full", 0, 60, 1.15, amt=1.05, zk=1.0),
             items=[A("toi", 0, 60, 1.15, track=[dict(t=0, expr="joy"), dict(t=0, act="present", side="R")])],
             ui=[tag("DES JARDINS", t0=0, y=230, size=100, tilt=3)], sfx=[sfx("pop", 0), sfx("birds", 0, -24)]),
        dict(cut="arbres", set=dict(name="plain", color="#bfe6a8", dots="#aedc94"), cam=push("full", 0, 60, 1.15, amt=1.05, zk=.8),
             items=TREES + [A("toi", 0, 90, 1.15, z=10, track=[dict(t=0, expr="joy"), dict(t=0, act="armsUp")])],
             ui=[tag("DES ARBRES PARTOUT", t0=0, y=230, size=84, tilt=-3)], sfx=[sfx("pop", 0)]),
    ])
    # 3 Tu te sens presque à la campagne, sauf que t'es toujours en région parisienne.
    S.append([
        dict(set=dict(name="plain", color="#bfe6a8", dots="#aedc94"), dof=4, cam=push("med", 0, 60, 1.15, amt=1.1),
             items=TREES + [A("toi", 0, 60, 1.15, z=10, track=[dict(t=0, expr="love"), dict(t=0, act="stretch"), dict(t="@campagne", sym="notes")])],
             ui=[tag("PRESQUE LA CAMPAGNE", t0="@campagne", y=250, size=78, tilt=-3)], sfx=[sfx("birds", 0, -22), sfx("pop", "@campagne")]),
        dict(cut="sauf", set=dict(name="paris", towerX=290, towerK=.42),
             cam=[dict(t=0, x=0, y=-560, z=.95), dict(t="@end", x=0, y=-560, z=1.0)],
             items=[A("toi", -230, 60, 1.15, track=[dict(t=0, expr="confused"), dict(t="@région", act="shrug")])],
             ui=[tag("RÉGION PARISIENNE", t0="@région", y=230, size=80, tilt=3)], sfx=[sfx("pop", "@région")]),
    ])
    # 4 Le matin, tu te réveilles tranquillement.
    S.append([
        dict(set=dict(name="studio"), dof=5, cam=push("med", 0, 60, 1.15, amt=1.1),
             items=[A("toi", 0, 60, 1.15, track=[dict(t=0, expr="sleepy"), dict(t="@réveilles", act="stretch"), dict(t="@tranquillement", expr="happy", sym="notes")])],
             ui=[tag("LE MATIN", t0="@matin", y=250, size=100, tilt=-3), tag("TRANQUILLE", t0="@tranquillement", y=360, size=86, tilt=3)],
             sfx=[sfx("birds", 0, -24), sfx("pop", "@matin"), sfx("pop", "@tranquillement")]),
    ])
    # 5 Tu prends ton petit-déjeuner, tu regardes l'heure… et là, tu réalises que ton train ne va pas t'attendre.
    S.append([
        dict(set=dict(name="kitchen"), dof=5, cam=push("med", 0, 60, 1.15, amt=1.08),
             items=[A("toi", 0, 60, 1.15, holdR=dict(name="coffee", s=.5), track=[dict(t=0, expr="happy"), dict(t=.2, act="nod")])],
             ui=[tag("PETIT-DÉJ", t0=.1, y=250, size=100, tilt=-3)], sfx=[sfx("pop", .1)]),
        dict(cut="regardes", set=dict(name="plain", color="#fff3c4", dots="#ffe9a0"), dof=0, cam=static(0, -600, 1.0, 1.08),
             items=[P("alarmClock", 0, -700, 1.4, pop=0, ring=False, time="07:52")],
             ui=[tag("07:52 ?!", t0=.2, y=1440, size=110, tilt=-3)], sfx=[sfx("pop", 0), sfx("ding", .2)]),
        dict(cut="réalises", set=dict(name="kitchen"), dof=6, cam=push("cu", 0, 60, 1.15, amt=1.15), punch=[dict(t=0, amt=.08)],
             items=[A("toi", 0, 60, 1.15, track=[dict(t=0, expr="shock"), dict(t=0, act="shock"), dict(t=0, sym="!")])],
             ui=[tag("TON TRAIN !", t0="@train", y=250, size=110, tilt=-3)], sfx=[sfx("boom", 0)]),
    ])
    # 6 Tu arrives à la gare, tu vois ton RER annoncé avec du retard.
    S.append([
        dict(set=RER, cam=push("full", 0, 60, 1.15, amt=1.05, zk=1.0),
             items=[A("toi", -900, 60, 1.15, track=[dict(t=0, expr="determined"), dict(t=0, to=0, dur=.8, gait="run"), dict(t=.8, sym="sweat")])],
             ui=[tag("LA GARE", t0="@gare", y=230, size=100, tilt=-3)], sfx=[sfx("whoosh", 0, -22), sfx("pop", "@gare")]),
        dict(cut="vois", set=dict(name="plain", color="#c9d1dc", dots="#b8c1ce"), dof=0, cam=static(0, -600, 1.0, 1.05),
             items=[P("trainBoard", 0, -720, 1.0, rows=ROWS("À L'HEURE"), pop=0), P("trainBoard", 0, -720, 1.0, rows=ROWS("+5 MIN"), blink=True, pop="@retard", z=5)],
             ui=[tag("DU RETARD", t0="@retard", y=1430, size=110, tilt=-3)], sfx=[sfx("ding", 0), sfx("pop", "@retard")]),
    ])
    # 7 Puis encore du retard.
    S.append([
        dict(set=dict(name="plain", color="#e8433b", rays="#ffffff"), dof=0, cam=static(0, -600, 1.08, 1.05), shake=[dict(t="@retard", amt=10, dur=.3)],
             items=[P("trainBoard", 0, -720, 1.0, rows=ROWS("+20 MIN"), blink=True, pop=0)],
             ui=[tag("ENCORE !", t0="@encore", y=1430, size=120, tilt=3)], sfx=[sfx("boom", "@retard")]),
    ])
    # 8 Et quand il arrive enfin, il est déjà rempli.
    S.append([
        dict(set=RER, cam=push("full", 0, 60, 1.15, amt=1.04, zk=.85),
             items=[TRAIN(0, 1.0, -2800, 0, "out"), A("toi", 0, 150, 1.15, z=200, track=[dict(t=0, expr="sleepy"), dict(t="@enfin", expr="joy", act="armsUp"), dict(t="@rempli", expr="shock", act="shock")])],
             ui=[tag("ENFIN…", t0="@enfin", y=230, size=100, tilt=-3), tag("DÉJÀ REMPLI", t0="@rempli", y=340, size=90, tilt=3)],
             sfx=[sfx("whoosh", 0, -20), sfx("pop", "@enfin"), sfx("boom", "@rempli")]),
    ])
    # 9 Tu montes, coincé entre un sac à dos et quelqu'un qui écoute ses vidéos sans écouteurs.
    S.append([
        dict(set=dict(name="wagon"), cam=push("full", 0, 60, 1.15, amt=1.06, zk=.95), shake=[dict(t="@coincé", amt=6, dur=.4)],
             items=[A("collegue", -170, 90, 1.15, z=-5, track=[dict(t=0, expr="sleepy")]), A("t5", 170, 90, 1.15, z=-5, track=[dict(t=0, expr="pain")]),
                    A("t2", -330, 60, 1.15, holdR=dict(name="schoolbag", s=1.1), track=[dict(t=0, expr="neutral"), dict(t=0, act="hand", side="R", x=-60, y=-420)]),
                    A("t4", 330, 60, 1.15, holdL=PHONE, track=[dict(t=0, expr="joy"), dict(t=0, act="show", side="L")]),
                    P("schoolbag", -250, -560, 1.3, z=12, pop="@sac"),
                    A("toi", 0, 70, 1.15, z=10, track=[dict(t=0, expr="pain"), dict(t=0, act="hands", rx=-30, ry=-330, lx=30, ly=-330), dict(t="@coincé", shiver=.8, sym="sweat")])],
             ui=[tag("COINCÉ", t0="@coincé", y=230, size=110, tilt=-3), tag("UN SAC À DOS", t0="@sac", y=340, size=84, tilt=3)],
             sfx=[sfx("pop", "@coincé"), sfx("pop", "@sac")]),
        dict(cut="écoute", set=dict(name="wagon"), dof=5, cam=push("med", 0, 60, 1.15, amt=1.1),
             items=[A("t4", 0, 60, 1.15, holdL=PHONE, track=[dict(t=0, expr="joy"), dict(t=0, act="show", side="L"), dict(t=0, sym="notes")]),
                    P("speaker", 330, -760, .6, z=20, pop=0)],
             ui=[tag("SANS ÉCOUTEURS", t0="@sans", y=250, size=90, tilt=-3)], sfx=[sfx("pop", "@sans")]),
    ])
    # 10 Tu pensais habiter au calme ?
    S.append([
        dict(set=J, dof=5, cam=push("med", 0, 60, 1.15, amt=1.1),
             items=[A("toi", 0, 60, 1.15, track=[dict(t=0, expr="happy"), dict(t=0, act="crossArms"), dict(t="@calme", sym="?")])],
             ui=[tag("AU CALME ?", t0="@calme", y=250, size=110, tilt=-3)], sfx=[sfx("pop", "@calme")]),
    ])
    # 11 Oui, mais ton travail est à Paris et ton trajet ressemble à une expédition.
    S.append([
        dict(set=dict(name="office"), dof=5, cam=push("med", 0, 60, 1.15, amt=1.08),
             items=[A("toi", 0, 60, 1.15, track=[dict(t=0, expr="annoyed"), dict(t="@travail", act="typing")])],
             ui=[tag("TRAVAIL À PARIS", t0="@Paris", y=250, size=90, tilt=-3)], sfx=[sfx("pop", "@Paris")]),
        dict(cut="trajet", set=dict(name="plain", color="#d7ecfb", dots="#c3e2f8"), dof=0, cam=static(0, -600, 1.0, 1.06),
             items=[P("mapPins", 0, -640, 1.0, pop=0, pins=[[-250, 360, "TOI", "#2fb59a"], [250, -340, "TRAVAIL", "#e8433b"]])],
             ui=[tag("UNE EXPÉDITION", t0="@expédition", y=1440, size=96, tilt=-3)], sfx=[sfx("pop", 0), sfx("boom", "@expédition")]),
    ])
    # 12 Le week-end, tu veux sortir.
    S.append([
        dict(set=J, dof=5, cam=push("full", 0, 60, 1.15, amt=1.06, zk=1.0),
             items=[A("toi_ete", 0, 60, 1.15, track=[dict(t=0, expr="joy"), dict(t="@sortir", act="armsUp", hop=20)])],
             ui=[tag("LE WEEK-END", t0=.05, y=230, size=100, tilt=-3), tag("SORTIR !", t0="@sortir", y=340, size=96, tilt=3)],
             sfx=[sfx("pop", .05), sfx("pop", "@sortir")]),
    ])
    # 13 Tu proposes une activité à tes amis.
    S.append([
        dict(set=J, dof=5, cam=push("med", 0, 60, 1.15, amt=1.1),
             items=[A("toi_ete", 0, 60, 1.15, holdL=PHONE, track=[dict(t=0, expr="happy"), dict(t=0, act="show", side="L")])],
             ui=[bubble("On fait un truc\nce week-end ?", "@proposes", 560, 470, 56), tag("TES AMIS", t0="@amis", y=1460, size=90, tilt=-3)],
             sfx=[sfx("pop", "@proposes"), sfx("ding", "@amis")]),
    ])
    # 14 Mais chacun habite dans une commune différente.
    S.append([
        dict(set=dict(name="plain", color="#d7ecfb", dots="#c3e2f8"), dof=0, cam=static(0, -600, 1.0, 1.06),
             items=[P("mapPins", 0, -640, 1.0, pop=0, pins=PINS, pk=dict(n=[[0, 0], ["@commune", 4]]))],
             ui=[tag("CHACUN SA COMMUNE", t0="@commune", y=1440, size=84, tilt=-3)], sfx=[sfx("pop", "@chacun"), sfx("pop", "@commune")]),
    ])
    # 15 Résultat : organiser un simple rendez-vous devient une réunion diplomatique.
    ROW = [("t2", -420), ("t5", -140), ("collegue2", 140), ("toi_ete", 420)]
    S.append([
        dict(set=dict(name="office"), dof=0, cam=push("full", 0, 60, 1.15, amt=1.06, zk=.75),
             items=[A(n, x, 90, 1.15, sit=1, z=5, track=[dict(t=0, expr="determined"), dict(t="@diplomatique", act="crossArms" if i % 2 else "explain")]) for i, (n, x) in enumerate(ROW)] +
                   [P("table", 0, 150, 1.0, w=1100, h=240, cloth="#2a3a6e", z=300)] +
                   [P("deskFlag", x, -95, 1.0, z=310, pop="@réunion", colors=c) for x, c in [(-420, ["#e8433b", "#fff", "#e8433b"]), (-140, ["#58b368", "#fff", "#ff9a3c"]), (140, ["#ffd23f", "#2a4fa8", "#ffd23f"]), (420, ["#2a4fa8", "#fff", "#e8433b"])]],
             ui=[tag("RÉSULTAT :", t0=.05, y=230, size=100, tilt=-3), tag("RÉUNION DIPLOMATIQUE", t0="@réunion", y=340, size=70, tilt=3)],
             sfx=[sfx("pop", .05), sfx("boom", "@réunion")]),
    ])
    # 16 Tu veux aller faire les magasins ?
    S.append([
        dict(set=dict(name="market", sign="MAGASINS"), dof=5, cam=push("med", 0, 60, 1.15, amt=1.1),
             items=[A("toi_ete", 0, 60, 1.15, holdR=BAG, track=[dict(t=0, expr="happy"), dict(t="@magasins", hop=18)])],
             ui=[tag("LES MAGASINS ?", t0="@magasins", y=250, size=96, tilt=-3)], sfx=[sfx("pop", "@magasins")]),
    ])
    CAR = lambda x0, x1, dur, tr: [dict(set=ROAD, cam=[dict(t=0, x=x0, y=-520, z=1.0), dict(t="@end", x=x1, y=-520, z=1.0)],
                                    items=drive("toi_ete", x0, 300, "#ffd23f", tr + [dict(t=0, to=x1, dur=dur, gait="slide")], keys=MOVE(x0, x1, 0, dur)))]
    # 17 Tu prends la voiture.
    c = CAR(-300, 300, .9, [dict(t=0, expr="determined")])
    c[0].update(ui=[tag("LA VOITURE", t0="@voiture", y=230, size=110, tilt=-3)], sfx=[sfx("engine", 0, -24), sfx("pop", "@voiture")])
    S.append(c)
    # 18 Tu veux aller au cinéma ?
    S.append([
        dict(set=dict(name="plain", color="#2b2f5c", dots="#3a3f72"), dof=0, cam=push("full", 0, 60, 1.15, amt=1.05, zk=.85),
             items=[P("cinemaFront", 0, 60, .9, z=1), A("toi_ete", 0, 120, 1.15, z=10, track=[dict(t=0, expr="joy"), dict(t="@cinéma", act="pointUp", side="R")])],
             ui=[tag("LE CINÉMA ?", t0="@cinéma", y=1440, size=100, tilt=-3)], sfx=[sfx("pop", "@cinéma")]),
    ])
    # 19 Tu reprends la voiture.
    c = CAR(300, -300, .9, [dict(t=0, expr="annoyed")])
    c[0].update(ui=[tag("ENCORE LA VOITURE", t0="@reprends", y=230, size=84, tilt=3)], sfx=[sfx("engine", 0, -24), sfx("pop", "@reprends")])
    S.append(c)
    # 20 Tu veux voir un ami à vingt minutes ?
    S.append([
        dict(set=dict(name="plain", color="#dff5e3", dots="#c8ecd0"), dof=0, cam=static(0, -560, 1.0, 1.06),
             items=[phone_insert("GPS\nCHEZ TON AMI\n\n20 MIN", color="#effbf1", tc="#2f8f4a", ts=80)],
             ui=[tag("20 MINUTES", t0="@minutes", y=1420, size=96, tilt=-3)], sfx=[sfx("pop", 0), sfx("ding", "@minutes")]),
    ])
    # 21 En réalité, avec la circulation, tu peux facilement y passer beaucoup plus longtemps.
    TRAFFIC = drive("t4", -1350, color="#4fa3e0", track=[dict(t=0, expr="annoyed")]) + drive("collegue2", 1350, color="#58b368", track=[dict(t=0, expr="sleepy")])
    S.append([
        dict(set=ROAD, cam=[dict(t=0, x=0, y=-520, z=.8), dict(t="@end", x=0, y=-520, z=.72)],
             items=TRAFFIC + drive("t1", -2700, color="#a77bd8") + drive("t5", 2700, color="#ff7a6b") +
                   drive("toi_ete", 0, 300, "#ffd23f", [dict(t=0, expr="annoyed"), dict(t="@circulation", act="facepalm", side="R")]),
             ui=[tag("LA CIRCULATION", t0="@circulation", y=230, size=90, tilt=-3)], sfx=[sfx("engine", 0, -26), sfx("pop", "@circulation")]),
        dict(cut="passer", set=dict(name="plain", color="#e8433b", rays="#ffffff"), dof=0, cam=static(0, -560, 1.0, 1.06), shake=[dict(t="@longtemps", amt=10, dur=.3)],
             items=[phone_insert("GPS\nCHEZ TON AMI\n\n1 H 10", color="#fff0f0", tc="#e8433b", ts=80)],
             ui=[tag("BEAUCOUP PLUS LONGTEMPS", t0="@longtemps", y=1430, size=64, tilt=-3)], sfx=[sfx("pop", 0), sfx("boom", "@longtemps")]),
    ])
    # 22 Et quand tu rentres enfin chez toi, tu profites du calme… jusqu'à ce que quelqu'un te demande de l'accompagner quelque part.
    S.append([
        dict(set=dict(name="living"), dof=5, cam=push("full", 0, 90, 1.15, amt=1.06, zk=1.0, sit=True),
             items=[A("toi_ete", 0, 90, 1.15, sit=1, track=[dict(t=0, expr="sleepy"), dict(t=0, act="crossArms"), dict(t="@calme", expr="love", sym="zzz")])],
             ui=[tag("ENFIN CHEZ TOI", t0="@rentres", y=230, size=90, tilt=-3), tag("LE CALME", t0="@calme", y=340, size=96, tilt=3)],
             sfx=[sfx("pop", "@rentres"), sfx("sparkle", "@calme")]),
        dict(cut="demande", set=dict(name="living"), dof=5, cam=push("med", 0, 60, 1.15, amt=1.08),
             items=[A("maman", 0, 60, 1.15, track=[dict(t=0, expr="happy"), dict(t=0, act="explain"), dict(t=0, talk=1.6)])],
             ui=[bubble("Tu peux m'emmener\nquelque part ?", 0, 560, 470, 56)], sfx=[sfx("pop", 0)]),
        dict(cut="quelque", set=dict(name="living"), dof=6, cam=push("cu", 0, 90, 1.15, amt=1.12, sit=True), punch=[dict(t=0, amt=.08)],
             items=[A("toi_ete", 0, 90, 1.15, sit=1, track=[dict(t=0, expr="shock"), dict(t=0, sym="!")])],
             sfx=[sfx("boom", 0)]),
    ])
    # 23 Parce que dans les Yvelines, avoir une voiture, c'est parfois presque une deuxième carte d'identité.
    S.append([
        dict(set=ROAD, cam=CARCAM(0, 1.05),
             items=drive("toi_ete", 0, 300, "#ffd23f", [dict(t=0, expr="proud"), dict(t="@voiture", act="wave", side="L")]),
             ui=[tag("DANS LES YVELINES", t0="@Yvelines", y=230, size=80, tilt=-3), tag("UNE VOITURE", t0="@voiture", y=340, size=90, tilt=3)],
             sfx=[sfx("pop", "@Yvelines"), sfx("engine", "@voiture", -26)]),
        dict(cut="deuxième", set=dict(name="plain", color="#d7ecfb", dots="#c3e2f8"), dof=0, cam=static(0, -600, 1.0, 1.06),
             items=[P("idCard", 0, -640, 1.1, pop=0, rot=-4)],
             ui=[tag("DEUXIÈME CARTE D'IDENTITÉ", t0="@carte", y=1440, size=60, tilt=-3)], sfx=[sfx("pop", 0), sfx("stamp" if False else "boom", "@carte")]),
    ])
    # 24 Alors, entre le calme, les trajets interminables et les rendez-vous impossibles à organiser… est-ce que toi, tu pourrais vivre dans le 78 ?
    S.append([
        dict(set=J, dof=5, cam=push("med", 0, 60, 1.15, amt=1.08),
             items=[A("toi", 0, 60, 1.15, track=[dict(t=0, expr="love"), dict(t=0, act="stretch")])],
             ui=[tag("LE CALME", t0="@calme", y=250, size=100, tilt=-3)], sfx=[sfx("birds", 0, -24), sfx("pop", "@calme")]),
        dict(cut="trajets", set=dict(name="wagon"), dof=5, cam=push("med", 0, 60, 1.15, amt=1.08),
             items=[A("toi", 0, 60, 1.15, track=[dict(t=0, expr="sleepy"), dict(t=0, sym="zzz")])],
             ui=[tag("LES TRAJETS", t0=0, y=250, size=100, tilt=3), tag("INTERMINABLES", t0="@interminables", y=360, size=90, tilt=-3)], sfx=[sfx("pop", 0), sfx("pop", "@interminables")]),
        dict(cut="impossibles", set=dict(name="plain", color="#d7ecfb", dots="#c3e2f8"), dof=0, cam=static(0, -600, 1.0, 1.06),
             items=[P("mapPins", 0, -640, 1.0, pins=PINS)],
             ui=[tag("RDV IMPOSSIBLES", t0=0, y=1440, size=90, tilt=-3)], sfx=[sfx("pop", 0)]),
        dict(cut="toi", set=dict(name="plain", color="#2a4fa8", dots="#3a62c2"), dof=0, cam=push("med", 0, 60, 1.15, amt=1.06),
             items=[A("toi", 0, 60, 1.15, track=[dict(t=0, expr="happy"), dict(t=0, talk=.6), dict(t="@vivre", act="point", side="L", look=.3)])],
             ui=[tag("ET TOI ?", t0=0, y=230, size=96, tilt=-3), tag("VIVRE DANS LE 78 ?", t0="@vivre", y=340, size=72, tilt=3)],
             sfx=[sfx("pop", 0), sfx("pop", "@vivre")]),
    ])
    return S
