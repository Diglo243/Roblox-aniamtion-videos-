"""« Mélenchon 2027 : le programme LFI » — shot list, cued on the spoken words.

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
    "medecin": dict(gender="f", skin="light", hair=dict(style="bob", color="#3b2a20"), glasses="#2b2b30", top=dict(style="coat", color="#f3f6fa", inner="#4fa3e0"), bottom=dict(color="#3d4a73")),
    "psy": dict(gender="m", skin="medium", hair=dict(style="short", color="#5a3825"), beard="stubble", glasses="#7a4a2a", top=dict(style="sweater", color="#8b5a2b"), bottom=dict(color="#4a4f5c")),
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


IMG = lambda n: "/projects2d/melenchon/input/img/img%d.png" % n
AI = "Image générée par IA"


def PHOTO(n, fx, fy, z0=1.0, z1=1.12, fx1=None, fy1=None, t1="@end", **kw):
    """full-screen photo with a slow Ken Burns push (zoom z0->z1, focus moving to fx1/fy1)"""
    pk = dict(zoom=[[0, z0], [t1, z1]])
    if fx1 is not None: pk["fx"] = [[0, fx], [t1, fx1]]
    if fy1 is not None: pk["fy"] = [[0, fy], [t1, fy1]]
    return P("photo", 0, -600, 1.0, z=1, src=IMG(n), fx=fx, fy=fy, zoom=z0, shade=True, label=AI, pk=pk, **kw)


PCAM = [dict(t=0, x=0, y=-600, z=1.0), dict(t="@end", x=0, y=-600, z=1.0)]
RED = dict(name="plain", color="#e8433b", rays="#ffffff")


def ph(n, fx, fy, z0=1.0, z1=1.12, fx1=None, fy1=None, ui=(), sfx_=(), cut=None, punch=None):
    d = dict(set=PLAIN("#111111", "#111111"), dof=0, cam=PCAM, items=[PHOTO(n, fx, fy, z0, z1, fx1, fy1)], ui=list(ui), sfx=list(sfx_))
    if cut: d["cut"] = cut
    if punch: d["punch"] = punch
    return d


def direction():
    S = []
    OFFICE = dict(name="office")

    # 0 Jean-Luc Mélenchon président en 2027 ?
    S.append([ph(2, .42, .35, 1.05, 1.2, ui=[tag("PRÉSIDENT EN 2027 ?", t0="@président", y=260, size=90, tilt=-3)],
                 sfx_=[sfx("whoosh", 0, -22), sfx("boom", "@2027")], punch=[dict(t="@2027", amt=.08)])])
    # 1 Voici le programme dévoilé par LFI.
    S.append([ph(6, .5, .3, 1.0, 1.1, fx1=.78, fy1=.2, ui=[tag("LE PROGRAMME LFI", t0="@programme", y=1460, size=86, tilt=-3)],
                 sfx_=[sfx("pop", "@programme")])])
    # 2 La France insoumise a publié une nouvelle version de son programme présidentiel, avec plus de mille propositions.
    S.append([
        ph(5, .15, .45, 1.0, 1.08, fx1=.45, ui=[tag("NOUVELLE VERSION", t0="@nouvelle", y=260, size=86, tilt=-3)], sfx_=[sfx("pop", "@nouvelle")]),
        dict(cut="plus", set=RED, dof=0, cam=static(0, -600, 1.0, 1.06), shake=[dict(t="@mille", amt=8, dur=.3)],
             items=[P("dossier", -200, -560, 1.3, pop=0, rot=-8), P("dossier", 180, -620, 1.3, pop=.15, rot=6), P("dossier", 0, -420, 1.4, pop=.3)],
             ui=[tag("+ DE 1 000", t0="@mille", y=300, size=150, tilt=-4), tag("PROPOSITIONS", t0="@propositions", y=1440, size=100, tilt=3)],
             sfx=[sfx("pop", 0), sfx("boom", "@mille"), sfx("pop", "@propositions")]),
    ])
    # 3 Et certaines pourraient changer beaucoup de choses dans le quotidien des Français.
    S.append([
        dict(set=dict(name="banlieue"), cam=push("full", 0, 60, 1.15, amt=1.05, zk=.68),
             items=[A(n, x, 60, 1.15, z=i, track=[dict(t=0, expr="neutral"), dict(t="@changer", expr=e, act=a)]) for i, (n, x, e, a) in enumerate(
                 [("t1", -560, "surprise", "shock"), ("papa", -190, "joy", "armsUp"), ("toi", 190, "shock", "shock"), ("mamie", 560, "confused", "think")])],
             ui=[tag("TON QUOTIDIEN", t0="@quotidien", y=230, size=96, tilt=-3)], sfx=[sfx("pop", "@changer"), sfx("pop", "@quotidien")]),
    ])
    # 4 Première mesure : le SMIC passerait à 1 700 euros net par mois.
    S.append([
        ph(6, .68, .36, 1.6, 2.0, ui=[tag("MESURE N°1", t0="@Première", y=260, size=100, tilt=-3)], sfx_=[sfx("pop", "@Première")]),
        dict(cut="passerait", set=PLAIN("#dff5e3", "#c8ecd0"), dof=0, cam=static(0, -600, 1.0, 1.06),
             items=[P("bill", 0, -760, 1.35, pop=0, title="FICHE DE PAIE", items=[["SALAIRE", "SMIC"]], total="1 700 €", totalLabel="NET", pk=dict(showTotal=[[0, 0], ["@euros", 0], ["@euros+0.05", 1]]))],
             ui=[tag("NET PAR MOIS", t0="@mois", y=1460, size=96, tilt=-3)], sfx=[sfx("pop", 0), sfx("cash", "@euros"), sfx("pop", "@mois")]),
    ])
    # 5 Les APL augmenteraient de 10 %, les prix de certains produits essentiels seraient bloqués et les étudiants pourraient bénéficier de repas à un euro.
    S.append([
        dict(set=PLAIN("#d7ecfb", "#c3e2f8"), dof=0, cam=static(0, -560, 1.0, 1.06),
             items=[phone_insert("APL\n\n+ 10 %", color="#e8f4ff", tc="#2a4fa8", ts=110)],
             ui=[tag("LES APL", t0=0, y=1420, size=100, tilt=-3)], sfx=[sfx("pop", 0), sfx("ding", "@10")]),
        dict(cut="prix", set=dict(name="market"), dof=5, cam=push("med", 0, 60, 1.15, amt=1.1),
             items=[A("toi", 0, 60, 1.15, holdR=dict(name="shopBag", s=.55), track=[dict(t=0, expr="neutral"), dict(t="@bloqués", expr="joy", sym="stars")])],
             ui=[tag("PRIX BLOQUÉS", t0="@bloqués", y=250, size=100, tilt=-3), tag("PRODUITS ESSENTIELS", t0="@essentiels", y=1460, size=70, tilt=3)],
             sfx=[sfx("pop", "@essentiels"), sfx("boom", "@bloqués")]),
        dict(cut="étudiants", set=dict(name="cantine"), dof=5, cam=push("med", 0, 60, 1.15, amt=1.1),
             items=[A("toi_teen", 0, 60, 1.15, holdR=dict(name="tray", s=.7, dx=-50, dy=-30), track=[dict(t=0, expr="happy"), dict(t="@repas", expr="joy", hop=18)])],
             ui=[tag("ÉTUDIANTS", t0=0, y=250, size=96, tilt=3), tag("REPAS À 1 €", t0="@repas", y=360, size=100, tilt=-3)],
             sfx=[sfx("pop", 0), sfx("cash", "@repas")]),
    ])
    # 6 Côté travail, LFI veut revenir progressivement à la retraite à 60 ans, avec 40 années de cotisation pour une retraite à taux plein.
    S.append([
        ph(1, .45, .3, 1.05, 1.18, ui=[tag("CÔTÉ TRAVAIL", t0="@travail", y=260, size=96, tilt=-3)], sfx_=[sfx("whoosh", 0, -22), sfx("pop", "@travail")]),
        dict(cut="retraite", set=dict(name="living"), dof=4, cam=push("full", 0, 60, 1.15, amt=1.06, zk=.9),
             items=[A("papa", -230, 60, 1.15, track=[dict(t=0, expr="joy"), dict(t="@60", act="armsUp")]), A("mamie", 230, 60, 1.15, track=[dict(t=0, expr="happy"), dict(t="@60", act="clap")]),
                    P("table", 0, 150, 1.0, w=900, h=240, cloth="#ffb3c1", z=300), P("cake", 0, -90, .8, z=310, text="60 ANS")],
             ui=[tag("RETRAITE À 60 ANS", t0="@60", y=230, size=84, tilt=-3)], sfx=[sfx("pop", 0), sfx("cheer", "@60", -24)]),
        dict(cut="avec", set=PLAIN("#fff3c4", "#ffe9a0"), dof=0, cam=static(0, -600, 1.0, 1.06),
             items=[P("calendar", 0, -700, 1.8, pop=0, top="COTISATION", day="40", color="#2a4fa8")],
             ui=[tag("40 ANNÉES", t0="@40", y=300, size=110, tilt=-3), tag("TAUX PLEIN", t0="@taux", y=1440, size=100, tilt=3)],
             sfx=[sfx("pop", "@40"), sfx("ding", "@taux")]),
    ])
    # 7 Le mouvement propose aussi de rétablir les 35 heures effectives et de passer à 32 heures dans les métiers pénibles ou de nuit.
    S.append([
        dict(set=OFFICE, dof=5, cam=push("med", 0, 60, 1.15, amt=1.1),
             items=[A("toi", 0, 60, 1.15, track=[dict(t=0, expr="focus"), dict(t=0, act="typing"), dict(t="@effectives", expr="happy")])],
             ui=[tag("35 HEURES", t0="@35", y=250, size=110, tilt=-3), tag("EFFECTIVES", t0="@effectives", y=360, size=86, tilt=3)],
             sfx=[sfx("pop", "@35"), sfx("pop", "@effectives")]),
        ph(6, .78, .6, 1.8, 2.1, ui=[tag("32 HEURES", t0="@32", y=260, size=110, tilt=-3), tag("MÉTIERS PÉNIBLES OU DE NUIT", t0="@pénibles", y=1460, size=60, tilt=3)],
           sfx_=[sfx("boom", "@32"), sfx("pop", "@pénibles")], cut="passer"),
    ])
    # 8 Autre proposition : permettre de déclarer soi-même certains arrêts maladie de courte durée, sans passer systématiquement par un médecin.
    S.append([
        dict(set=dict(name="studio"), dof=5, cam=push("med", 0, 60, 1.15, amt=1.1),
             items=[A("toi", 0, 60, 1.15, ap=dict(redNose=True), holdL=PHONE, track=[dict(t=0, expr="sleepy"), dict(t=0, act="show", side="L"), dict(t="@arrêts", sym="sweat")])],
             ui=[tag("ARRÊT MALADIE", t0="@arrêts", y=250, size=96, tilt=-3), tag("DÉCLARÉ SOI-MÊME", t0="@courte", y=360, size=80, tilt=3)],
             sfx=[sfx("pop", "@arrêts"), sfx("pop", "@courte")]),
        dict(cut="sans", set=dict(name="hospital"), dof=5, cam=push("med", 0, 60, 1.15, amt=1.1),
             items=[A("medecin", 0, 60, 1.15, track=[dict(t=0, expr="surprise"), dict(t=0, act="shrug")])],
             ui=[tag("SANS MÉDECIN", t0="@médecin", y=250, size=100, tilt=-3), tag("(PAS SYSTÉMATIQUEMENT)", t0="@systématiquement", y=1460, size=60, tilt=0)],
             sfx=[sfx("pop", "@systématiquement"), sfx("boom", "@médecin")]),
    ])
    # 9 Le programme prévoit également sept jours de congé après le décès d'un ami.
    S.append([
        dict(set=PLAIN("#dfe6ee", "#d0d9e4"), dof=0, cam=static(0, -600, 1.0, 1.06),
             items=[P("calendar", 0, -700, 1.8, pop=0, top="CONGÉ", day="7", color="#5a6b8a")],
             ui=[tag("7 JOURS DE CONGÉ", t0="@jours", y=300, size=96, tilt=-3), tag("DÉCÈS D'UN AMI", t0="@décès", y=1440, size=90, tilt=0)],
             sfx=[sfx("pop", "@jours"), sfx("pop", "@décès")]),
    ])
    # 10 Côté santé, LFI défend le remboursement des soins à 100 % par la Sécurité sociale et une meilleure prise en charge de la psychothérapie pour les jeunes.
    S.append([
        ph(6, .63, .52, 1.8, 2.1, ui=[tag("CÔTÉ SANTÉ", t0="@santé", y=260, size=96, tilt=-3), tag("REMBOURSÉ À 100 %", t0="@remboursement", y=1460, size=80, tilt=3)],
           sfx_=[sfx("pop", "@santé"), sfx("ding", "@remboursement")]),
        dict(cut="meilleure", set=dict(name="office"), dof=4, cam=push("full", 0, 60, 1.15, amt=1.05, zk=.95),
             items=[A("toi_teen", -230, 60, 1.15, z=5, track=[dict(t=0, expr="sad"), dict(t="@jeunes", expr="happy", act="explain")]),
                    A("psy", 230, 60, 1.15, z=5, track=[dict(t=0, expr="happy"), dict(t=0, act="nod")])],
             ui=[tag("PSYCHOTHÉRAPIE", t0="@psychothérapie", y=230, size=90, tilt=-3), tag("POUR LES JEUNES", t0="@jeunes", y=340, size=84, tilt=3)],
             sfx=[sfx("pop", "@psychothérapie"), sfx("pop", "@jeunes")]),
    ])
    # 11 Pour l'écologie, le programme prévoit un service écologique de neuf mois rémunéré au SMIC, une sortie progressive du nucléaire et le développement des énergies renouvelables.
    GREEN = dict(name="plain", color="#bfe6a8", dots="#aedc94")
    S.append([
        ph(6, .92, .62, 2.6, 2.8, ui=[tag("ÉCOLOGIE", t0=.1, y=260, size=110, tilt=-3)], sfx_=[sfx("pop", .1)]),
        dict(cut="service", set=GREEN, cam=push("full", 0, 60, 1.15, amt=1.05, zk=.85),
             items=[P("tree", 330, 60, .9, z=1, pop="@neuf"), A("toi_ete", -150, 60, 1.15, z=5, track=[dict(t=0, expr="determined"), dict(t="@neuf", act="present", side="R", expr="joy")])],
             ui=[tag("SERVICE ÉCOLOGIQUE", t0=0, y=230, size=80, tilt=-3), tag("9 MOIS AU SMIC", t0="@neuf", y=340, size=90, tilt=3)],
             sfx=[sfx("pop", 0), sfx("cash", "@SMIC")]),
        ph(6, .72, .9, 2.8, 3.0, ui=[tag("SORTIE DU NUCLÉAIRE", t0="@nucléaire", y=260, size=80, tilt=-3), tag("+ RENOUVELABLES", t0="@renouvelables", y=1460, size=90, tilt=3)],
           sfx_=[sfx("pop", "@nucléaire"), sfx("pop", "@renouvelables")], cut="sortie"),
    ])
    # 12 Enfin, sur les institutions, Mélenchon veut passer à une Sixième République, supprimer le 49.3 et donner davantage de pouvoir aux citoyens.
    S.append([
        ph(4, .45, .35, 1.05, 1.2, ui=[tag("LES INSTITUTIONS", t0="@institutions", y=260, size=90, tilt=-3), tag("6ᵉ RÉPUBLIQUE", t0="@Sixième", y=1460, size=100, tilt=3)],
           sfx_=[sfx("pop", "@institutions"), sfx("boom", "@Sixième")]),
        ph(6, .34, .85, 1.9, 2.2, ui=[tag("FIN DU 49.3", t0="@supprimer+0.4", y=260, size=110, tilt=-3)], sfx_=[sfx("boom", "@supprimer+0.4")], cut="supprimer"),
        dict(cut="donner", set=dict(name="paris", towerX=290, towerK=.42), cam=push("full", 0, 60, 1.15, amt=1.05, zk=.68),
             items=[A(n, x, 60, 1.15, z=i, track=[dict(t=0, expr="joy"), dict(t="@pouvoir", act="armsUp")]) for i, (n, x) in enumerate([("t1", -500), ("toi", -170), ("t4", 170), ("collegue2", 500)])],
             ui=[tag("POUVOIR AUX CITOYENS", t0="@pouvoir", y=230, size=76, tilt=-3)], sfx=[sfx("cheer", "@pouvoir", -24)]),
    ])
    # 13 Attention toutefois : ce sont des propositions de campagne, pas des mesures déjà appliquées.
    S.append([
        dict(set=dict(name="plain", color="#ffd23f", rays="#fff3b0"), dof=0, cam=push("med", 0, 60, 1.15, amt=1.1), shake=[dict(t=0, amt=6, dur=.2)],
             items=[A("toi", 0, 60, 1.15, track=[dict(t=0, expr="worried"), dict(t=0, act="raiseHand", side="R"), dict(t="@appliquées", act="shakeHead")])],
             ui=[tag("⚠️ ATTENTION", t0=0, y=250, size=110, tilt=-3), tag("PROPOSITIONS ≠ MESURES", t0="@mesures", y=1460, size=72, tilt=3)],
             sfx=[sfx("boom", 0), sfx("pop", "@mesures")]),
    ])
    # 14 Et leur financement comme leurs modalités concrètes restent des sujets de débat.
    S.append([
        dict(set=OFFICE, dof=4, cam=push("full", 0, 60, 1.15, amt=1.05, zk=.95),
             items=[A("collegue", -230, 60, 1.15, track=[dict(t=0, expr="confused"), dict(t="@financement", act="explain"), dict(t="@financement", talk=1.2)]),
                    A("collegue2", 230, 60, 1.15, track=[dict(t=0, expr="determined"), dict(t="@modalités", act="point", side="L"), dict(t="@modalités", talk=1.2)])],
             ui=[bubble("Ça coûte\ncombien ?", "@financement", 300, 520, 54), bubble("C'est\nfinançable !", "@modalités", 780, 520, 54),
                 tag("EN DÉBAT", t0="@débat", y=1460, size=110, tilt=-3)],
             sfx=[sfx("pop", "@financement"), sfx("pop", "@modalités"), sfx("boom", "@débat")]),
    ])
    # 15 Alors, ce programme peut-il convaincre les Français en 2027 ?
    S.append([ph(3, .62, .4, 1.0, 1.15, ui=[tag("CONVAINCANT ?", t0="@convaincre", y=260, size=110, tilt=-3), tag("ET TOI, T'EN PENSES QUOI ?", t0="@2027", y=1460, size=64, tilt=3)],
                 sfx_=[sfx("pop", "@convaincre"), sfx("pop", "@2027")])])
    return S
