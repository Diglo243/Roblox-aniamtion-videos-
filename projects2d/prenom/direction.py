"""« Pourquoi c'est horrible d'avoir un prénom que personne ne sait écrire ? » — shot list, cued on the spoken words.

Same conventions as projects2d/gaucher/direction.py. The hero's name is KYLLYANN.
"""

TEAL = "#2fb59a"
HAIR = dict(style="swept", color="#6b3e26")
NAME = "KYLLYANN"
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
LIST = ["Léa", "Tom", "Inès", "Kyllyann", "Noah", "Jade"]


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


# ------------------------------------------------------------------ shots
def direction():
    S = []
    MAT = dict(name="kinder", board="Appel")

    # 0 Pourquoi c'est horrible d'avoir un prénom que personne ne sait écrire ?
    S.append([
        dict(set=dict(name="cafe"), dof=7,
             cam=push("med", 0, 60, 1.15, amt=1.12),
             punch=[dict(t="@horrible", amt=.1)],
             items=[A("toi", 0, 60, 1.15, holdL=dict(name="cup", s=.7, dy=90, text="JULIEN"),
                      track=[dict(t=0, expr="annoyed"), dict(t=0, act="show", side="L"), dict(t="@horrible", expr="sad", sym="sweat")])],
             ui=[tag("JULIEN ?!", t0="@horrible", y=300, size=80, tilt=-5)], sfx=[sfx("pop", "@horrible", -18)]),
        dict(cut="personne", set=insert(), dof=0,
             cam=static(0, -560, 1.0),
             items=[P("writeLine", 0, -640, 1.0, w=900, text=NAME, ts=120, tc="#2b2b30")],
             ui=[tag("KILIAN ?", t0="@personne", x=300, y=520, size=60, tilt=-8),
                 tag("KYLIANE ?", t0="@sait", x=780, y=700, size=60, tilt=6),
                 tag("QUILLIANE ?", t0="@écrire", x=420, y=1380, size=60, tilt=-4)],
             sfx=[sfx("pop", "@personne", -20), sfx("pop", "@sait", -20), sfx("pop", "@écrire", -20)]),
    ])

    # 1 À la maternelle, la maîtresse fait l'appel.
    S.append([
        dict(set=MAT,
             cam=[dict(t=0, x=0, y=-640, z=.8), dict(t="@end", x=60, y=-640, z=.86)],
             items=[A("maitresse", 330, 60, 1.25, holdR=dict(name="namelist", s=.42, names=LIST, dy=-60),
                      track=[dict(t=0, expr="happy"), dict(t=0, act="show", side="R"), dict(t="@appel", talk=1.0)])] +
                   kids_row(["k1", "toi_kid", "k2"], [-620, -260, 100], look=.6),
             ui=[tag("MATERNELLE", t0=.05, y=230, size=80)], sfx=[sfx("pop", .05, -20)]),
    ])

    # 2 Elle arrive sur ton prénom, s'arrête, le regarde pendant dix secondes et tente une prononciation complètement inventée.
    S.append([
        dict(set=insert("#cfe8ff", "#b5dbff"), dof=0,
             cam=static(0, -560, 1.0),
             items=[P("namelist", 0, -560, 2.0, names=LIST, hl=3, pk=dict(hlK=[[0, 0], ["@prénom", 0], ["@prénom+.3", 1]]))],
             sfx=[sfx("pop", "@prénom", -22)]),
        dict(cut="s'arrête", set=MAT, dof=8,
             cam=push("cu", 330, 60, 1.25, amt=1.18),
             items=[A("maitresse", 330, 60, 1.25, track=[dict(t=0, expr="confused"), dict(t=0, lookY=.5), dict(t="@regarde", expr="worried", sym="sweat")])],
             ui=[tag("10 SECONDES…", t0="@dix", y=300, size=66, tilt=-4)], sfx=[sfx("pop", "@dix", -22)]),
        dict(cut="tente", set=MAT, dof=5,
             cam=push("med", 330, 60, 1.25, amt=1.08),
             items=[A("maitresse", 330, 60, 1.25, holdR=dict(name="namelist", s=.36, names=LIST, dy=70),
                      track=[dict(t=0, expr="determined"), dict(t=0, act="hand", side="R", x=-200, y=-300), dict(t="@prononciation", talk=1.4), dict(t="@inventée", expr="smug")])],
             ui=[bubble("Ki… Kiyou…\nKouillane ?", "@prononciation", 560, 460, 56)]),
    ])

    # 3 Toute la classe se retourne.
    S.append([
        dict(set=MAT,
             cam=[dict(t=0, x=-100, y=-620, z=.85), dict(t="@end", x=-100, y=-620, z=.9)],
             items=kids_row(["k3", "k1", "toi_kid", "k2", "k4"], [-900, -560, -100, 360, 760], look=.6,
                            extra={"k1": [dict(t="@retourne", look=.8, sym="!")], "k2": [dict(t="@retourne", look=-.9, sym="!")],
                                   "k3": [dict(t="@retourne", look=.9)], "k4": [dict(t="@retourne", look=-.9, sym="!")],
                                   "toi_kid": [dict(t="@retourne", expr="embarrassed")]}),
             sfx=[sfx("whoosh", "@retourne", -24)]),
    ])

    # 4 Tu lèves timidement la main.
    S.append([
        dict(set=MAT, dof=6,
             cam=push("med", 0, 90, 1.25, amt=1.1, sit=True, **KID),
             items=[A("toi_kid", 0, 90, 1.25, sit=1, track=[dict(t=0, expr="embarrassed"), dict(t="@lèves", act="hand", side="L", x=200, y=-540, hand="open")]), P("desk", 0, 150, 1.05, z=300)]),
    ])

    # 5 Elle te demande de répéter.
    S.append([
        dict(set=MAT, dof=6,
             cam=push("med", 330, 60, 1.25, amt=1.08),
             items=[A("maitresse", 330, 60, 1.25, track=[dict(t=0, expr="confused", look=-.5), dict(t=0, act="hand", side="L", x=240, y=-450, hand="open"), dict(t="@demande", talk=1.0)])],
             ui=[bubble("Tu peux\nrépéter ?", "@demande", 360, 470, 56)]),
    ])

    # 6 Félicitations, tu viens de donner ton premier cours de français.
    S.append([
        dict(set=dict(name="kinder", board="KY-LLY-ANN"),
             cam=[dict(t=0, x=-260, y=-700, z=.9), dict(t="@end", x=-260, y=-700, z=.96)],
             items=[A("toi_kid", -250, 60, 1.25, track=[dict(t=0, expr="proud"), dict(t=0, act="point", side="L", up=True), dict(t="@cours", act="explain")]),
                    A("maitresse", -800, 100, 1.1, sit=1, track=[dict(t=0, expr="focus", look=.7), dict(t="@français", act="clap")])],
             ui=[tag("1ER COURS DE FRANÇAIS", t0="@Félicitations+.1", y=230, size=56)],
             fx=[dict(kind="confetti", t0="@Félicitations", n=50)], sfx=[sfx("sparkle", "@Félicitations", -20)]),
    ])

    # 7 Au CP, tu apprends à écrire ton prénom.
    S.append([
        dict(set=dict(name="classroom", board="CP"),
             cam=[dict(t=0, x=0, y=-640, z=.82), dict(t="@end", x=0, y=-600, z=.95)],
             items=kids_row(["k1", "toi_kid", "k2"], [-520, 0, 520],
                            extra={"toi_kid": [dict(t=0, expr="focus"), dict(t=0, act="write", side="R")],
                                   "k1": [dict(t=0, act="write", side="R")], "k2": [dict(t=0, act="write", side="R")]}),
             ui=[tag("CP", t0=.05, y=230, size=96)], sfx=[sfx("pop", .05, -20)]),
    ])

    # 8 Les autres ont terminé en trois secondes.
    S.append([
        dict(set=insert(), dof=0,
             cam=static(0, -560, 1.0),
             items=[P("writeLine", 0, -600, 1.15, w=860, text="LÉO", ts=110, pk=dict(textN=[[0, 0], [.4, 1, "linear"]]))],
             ui=[tag("3 SECONDES", t0="@trois", y=1300, size=72)], sfx=[sfx("pop", .4, -20)]),
        dict(cut="trois", set=dict(name="classroom", board="CP"),
             cam=push("full", -260, 90, 1.25, amt=1.05, kid=True, sit=True, zk=.9),
             items=kids_row(["k1", "k2"], [-520, 0], extra={"k1": [dict(t=0, expr="joy"), dict(t=0, act="armsUp")], "k2": [dict(t=0, expr="joy"), dict(t=0, act="cheer")]})),
    ])

    # 9 Toi, tu remplis toute la ligne.
    S.append([
        dict(set=insert("#ffd6c9", "#ffc1ae"), dof=0,
             cam=static(0, -560, 1.0),
             items=[P("writeLine", 0, -600, 1.0, w=960, text=NAME, ts=110, spacing=6, pk=dict(textN=[[0, 0], ["@ligne.end", 1, "linear"]]))],
             ui=[UI("arrow", t0="@ligne", x=900, y=760, dir=180, len=120)]),
    ])

    # 10 La maîtresse te demande pourquoi tu as ajouté une lettre.
    S.append([
        dict(set=dict(name="classroom", board="CP"),
             cam=push("full", 200, 60, 1.25, amt=1.06, zk=.8),
             items=[A("toi_kid", 0, 90, 1.25, sit=1, track=[dict(t=0, expr="neutral", look=.7)]), P("desk", 0, 150, 1.05, z=300),
                    A("maitresse", 400, 60, 1.25, track=[dict(t=0, expr="confused", look=-.6), dict(t=0, act="point", side="R"), dict(t="@demande", talk=1.6)])],
             ui=[bubble("Pourquoi tu as mis\nune lettre en plus ?", "@demande", 560, 420, 48)]),
    ])

    # 11 Tu lui réponds que c'est ton vrai prénom.
    S.append([
        dict(set=dict(name="classroom", board="CP"), dof=7,
             cam=push("med", 0, 90, 1.25, amt=1.1, sit=True, **KID),
             items=[A("toi_kid", 0, 90, 1.25, sit=1, track=[dict(t=0, expr="proud"), dict(t=0, act="hand", side="L", x=30, y=-320, hand="point"), dict(t="@réponds", talk=1.2)]),
                    P("desk", 0, 150, 1.05, z=300)],
             ui=[bubble("C'est mon\nvrai prénom !", "@réponds", 560, 450, 56)]),
    ])

    # 12 Elle vérifie sur la liste.
    S.append([
        dict(set=dict(name="classroom", board="CP"), dof=6,
             cam=push("med", 0, 60, 1.25, amt=1.08),
             items=[A("maitresse", 0, 60, 1.25, holdR=dict(name="namelist", s=.42, names=LIST, hl=3, dy=80),
                      track=[dict(t=0, expr="focus"), dict(t=0, act="hand", side="R", x=-190, y=-300), dict(t=0, lookY=.4, look=-.5)])]),
    ])

    # 13 Même elle n'en est pas certaine.
    S.append([
        dict(set=dict(name="classroom", board="CP"), dof=8,
             cam=push("cu", 0, 60, 1.25, amt=1.12),
             items=[A("maitresse", 0, 60, 1.25, track=[dict(t=0, expr="confused"), dict(t=0, act="shrug"), dict(t="@certaine", sym="?")])],
             ui=[tag("PAS CERTAINE…", t0="@certaine", y=300, size=66, tilt=-4)]),
    ])

    # 14 Au collège, tu commandes un gobelet dans un café.
    S.append([
        dict(set=dict(name="cafe"),
             cam=[dict(t=0, x=-100, y=-640, z=.8), dict(t="@end", x=0, y=-640, z=.86)],
             items=[A("serveur", 300, 60, 1.15, z=50, track=[dict(t=0, expr="happy")]), P("officeDesk", 300, 150, 1.3, z=400, top="#5a3825", color="#c68b59"),
                    A("toi", -900, 60, 1.15, track=[dict(t=0, expr="happy"), dict(t=0, to=-220, dur=1.2, gait="walk"), dict(t="@gobelet", act="talk", side="L")])],
             ui=[tag("COLLÈGE", t0=.05, y=230, size=86)], sfx=[sfx("pop", .05, -20), sfx("steps", 0, -28)]),
    ])

    # 15 Le serveur te demande ton prénom.
    S.append([
        dict(set=dict(name="cafe"), dof=6,
             cam=push("med", 300, 60, 1.15, amt=1.08),
             items=[A("serveur", 300, 60, 1.15, z=50, holdL=dict(name="cup", s=.6, dy=80), track=[dict(t=0, expr="happy", look=-.5), dict(t=0, act="show", side="L"), dict(t="@demande", talk=1.0)]),
                    P("officeDesk", 300, 150, 1.3, z=400, top="#5a3825", color="#c68b59")],
             ui=[bubble("Ton prénom ?", "@demande", 380, 480, 60)]),
    ])

    # 16 Tu l'épelles lentement, lettre par lettre.
    S.append([
        dict(set=dict(name="cafe"), dof=7,
             cam=push("med", 0, 60, 1.15, amt=1.08),
             items=[A("toi", 0, 60, 1.15, track=[dict(t=0, expr="focus"), dict(t=0, act="explain"), dict(t=0, talk=2.0)])],
             ui=[tag("K", t0="@épelles", x=200, y=380, size=90, tilt=-6), tag("Y", t0="@épelles+.35", x=380, y=330, size=90, tilt=4),
                 tag("L", t0="@lentement", x=560, y=380, size=90, tilt=-3), tag("L", t0="@lentement+.35", x=740, y=330, size=90, tilt=5),
                 tag("Y…", t0="@lentement+.7", x=900, y=380, size=90, tilt=-4)],
             sfx=[sfx("pop", "@épelles", -24), sfx("pop", "@lentement", -24)]),
        dict(cut="lettre", set=dict(name="cafe"), dof=5,
             cam=push("med", 300, 60, 1.15, amt=1.08),
             items=[A("serveur", 300, 60, 1.15, z=50, holdR="pencil", track=[dict(t=0, expr="focus"), dict(t=0, act="write", side="R", y=-300), dict(t=.3, sym="sweat")]),
                    P("officeDesk", 300, 150, 1.3, z=400, top="#5a3825", color="#c68b59"), P("cup", 300, -40, .7, z=410)]),
    ])

    # 17 Cinq minutes plus tard, ton gobelet arrive avec un prénom totalement différent.
    S.append([
        dict(set=dict(name="cafe"),
             cam=push("full", -100, 60, 1.15, amt=1.06, zk=.9),
             items=[A("toi", -100, 60, 1.15, track=[dict(t=0, expr="sleepy"), dict(t=0, act="crossArms"), dict(t=.3, sym="zzz")])],
             ui=[tag("5 MINUTES PLUS TARD", t0=.05, y=230, size=54)], sfx=[sfx("pop", .05, -20)]),
        dict(cut="arrive", set=dict(name="cafe"),
             cam=push("full", 60, 60, 1.15, amt=1.05, zk=.78),
             items=[A("serveur", 330, 60, 1.15, z=50, holdL=dict(name="cup", s=.6, dy=80, text="JULIEN", ts=30),
                      track=[dict(t=0, expr="joy", look=-.6), dict(t=0, act="give", side="L"), dict(t=0, talk=.8)]),
                    P("officeDesk", 330, 150, 1.3, z=400, top="#5a3825", color="#c68b59"),
                    A("toi", -260, 60, 1.15, track=[dict(t=0, expr="happy", look=.6)])],
             ui=[bubble("Julien !", 0, 760, 440, 60)]),
        dict(cut="totalement", set=insert("#ffe0e8", "#ffc9d6"), dof=0,
             cam=static(0, -560, 1.0),
             punch=[dict(t="@différent", amt=.12)],
             items=[P("cup", 0, -260, 2.2, text="JULIEN", ts=36)],
             ui=[tag("≠ " + NAME, t0="@différent", y=1380, size=70)], sfx=[sfx("boom", "@différent", -24)]),
    ])

    # 18 Tu regardes le résultat.
    S.append([
        dict(set=dict(name="cafe"), dof=7,
             cam=push("med", 0, 60, 1.15, amt=1.1),
             items=[A("toi", 0, 60, 1.15, holdL=dict(name="cup", s=.6, dy=80, text="JULIEN", ts=30),
                      track=[dict(t=0, expr="annoyed", look=.4, lookY=.3), dict(t=0, act="show", side="L")])]),
    ])

    # 19 Même ton téléphone ne t'aurait pas reconnu.
    S.append([
        dict(set=insert("#d9f2e6", "#c2e9d5"), dof=0,
             cam=static(0, -560, 1.0),
             items=[P("phone", 0, -760, 1.6, face=True, text="Visage\nnon reconnu", ts=28,
                      pk=dict(rot=[[0, 0], ["@reconnu", 0], ["@reconnu+.1", -6], ["@reconnu+.2", 6], ["@reconnu+.3", 0]]))],
             sfx=[sfx("pop", "@reconnu", -20)]),
    ])

    # 20 Au lycée, tu passes un examen.
    EX = dict(name="classroom", board="EXAMEN", wall="#efe6f7", wainscot="#c9b8e6")
    S.append([
        dict(set=EX,
             cam=[dict(t=0, x=0, y=-640, z=.8), dict(t="@end", x=0, y=-640, z=.86)],
             items=kids_row(["t1", "toi", "t2"], [-560, 0, 560], s=1.0, y=90,
                            extra={"toi": [dict(t=0, expr="worried")], "t1": [dict(t=0, expr="focus")], "t2": [dict(t=0, expr="sleepy")]}),
             ui=[tag("LYCÉE", t0=.05, y=230, size=90)], sfx=[sfx("pop", .05, -20)]),
    ])

    # 21 Le surveillant distribue les copies et te demande d'écrire ton identité.
    S.append([
        dict(set=EX,
             cam=[dict(t=0, x=0, y=-620, z=.86), dict(t="@end", x=200, y=-620, z=.9)],
             items=kids_row(["t1", "toi"], [-560, 0], s=1.0, y=90) +
                   [A("surveillant", -900, 60, 1.1, holdR=dict(name="paper", s=.5, dy=-30),
                      track=[dict(t=0, expr="neutral"), dict(t=0, act="holdFront", y=-280, w=40), dict(t=0, to=320, dur=1.4, gait="walk")])]),
        dict(cut="demande", set=EX, dof=5,
             cam=push("full", 160, 60, 1.1, amt=1.05, zk=.85),
             items=kids_row(["toi"], [0], s=1.0, y=90, extra={"toi": [dict(t=0, look=.7)]}) + [P("paper", 0, -20, .6, z=310, content="blank", title="IDENTITÉ")] +
                   [A("surveillant", 360, 60, 1.1, track=[dict(t=0, expr="neutral", look=-.6), dict(t=0, act="point", side="R"), dict(t=0, talk=1.2)])],
             ui=[bubble("Nom, prénom.", 0, 700, 450, 56)]),
    ])

    # 22 Tu écris ton prénom, puis ton nom.
    S.append([
        dict(set=insert("#e6ecf7", "#d3ddf0"), dof=0,
             cam=static(0, -560, 1.0),
             items=[P("writeLine", 0, -640, 1.0, w=960, text=NAME, ts=100, pk=dict(textN=[[0, 0], ["@prénom.end", 1, "linear"]])),
                    P("writeLine", 0, -440, 1.0, w=960, text="MARTIN", ts=100, pk=dict(textN=[[0, 0], ["@nom", 0], ["@nom.end+.2", 1, "linear"]]))]),
    ])

    # 23 Il revient quelques secondes plus tard et te demande si tu as fait une faute.
    S.append([
        dict(set=EX,
             cam=push("full", 160, 60, 1.1, amt=1.05, zk=.85),
             items=kids_row(["toi"], [0], s=1.0, y=90, extra={"toi": [dict(t=0, act="write", side="R"), dict(t=0, expr="focus")]}) +
                   [A("surveillant", 900, 60, 1.1, track=[dict(t=0, expr="confused"), dict(t=0, to=360, dur=1.0, gait="walk"), dict(t=1.0, look=-.6)])],
             ui=[tag("QUELQUES SECONDES PLUS TARD", t0="@quelques", y=230, size=46)]),
        dict(cut="demande", set=EX, dof=6,
             cam=push("med", 360, 60, 1.1, amt=1.08),
             items=[A("surveillant", 360, 60, 1.1, track=[dict(t=0, expr="confused", look=-.6), dict(t=0, act="point", side="R"), dict(t=0, talk=1.6), dict(t="@faute", sym="?")])],
             ui=[bubble("Tu as fait\nune faute ?", "@faute-.4", 380, 460, 58)]),
    ])

    # 24 Non, monsieur.
    S.append([
        dict(set=EX, dof=8,
             cam=push("cu", 0, 90, 1.0, amt=1.1, sit=True),
             items=[A("toi", 0, 90, 1.0, sit=1, track=[dict(t=0, expr="annoyed"), dict(t=0, act="shakeHead"), dict(t=0, talk=.5)])],
             ui=[bubble("Non, monsieur.", 0, 560, 500, 60)]),
    ])

    # 25 C'est juste mon prénom.
    S.append([
        dict(set=EX, dof=8,
             cam=push("cu", 0, 90, 1.0, amt=1.1, sit=True),
             items=[A("toi", 0, 90, 1.0, sit=1, track=[dict(t=0, expr="annoyed", look=.2), dict(t=0, talk=.8), dict(t=.2, sym="sweat")])],
             ui=[bubble("C'est juste\nmon prénom.", 0, 560, 480, 60)]),
    ])

    # 26 Et le pire, c'est que certains prénoms ont réellement été refusés par des officiers d'état civil,
    #    notamment lorsqu'ils risquaient de nuire à l'intérêt de l'enfant.
    S.append([
        dict(set=dict(name="plain", color="#e8433b", rays="#ffffff"), dof=0,
             cam=push("med", 0, 60, 1.15, amt=1.1),
             items=[A("toi", 0, 60, 1.15, track=[dict(t=0, expr="shock"), dict(t=0, act="shock")])],
             ui=[tag("LE PIRE", t0=.05, y=260, size=100)], sfx=[sfx("boom", .05, -24)]),
        dict(cut="certains", set=dict(name="office"),
             cam=push("full", 0, 60, 1.15, amt=1.06, zk=.85),
             items=[A("officier", 0, 60, 1.15, z=50, holdR=dict(name="stamp", s=.8, dy=60),
                      track=[dict(t=0, expr="determined", lookY=.4), dict(t="@refusés-.3", act="slam", f=1.6, dur=.62, then="idle")]),
                    P("officeDesk", 0, 150, 1.15, z=400),
                    P("paper", 120, -175, .55, z=410, content="lines", title="ACTE DE NAISSANCE", stamp="REFUSÉ", pk=dict(stampK=[[0, 0], ["@refusés", 0], ["@refusés+.15", 1, "out"]]))],
             ui=[tag("RÉELLEMENT", t0="@réellement", y=230, size=66), tag("OFFICIER D'ÉTAT CIVIL", t0="@officiers", y=330, size=50, tilt=-3)],
             shake=[dict(t="@refusés", dur=.25, amp=16)], sfx=[sfx("boom", "@refusés", -22)]),
        dict(cut="notamment", set=insert("#fff3c4", "#ffe58f"), dof=0,
             cam=static(0, -560, 1.0),
             items=[P("paper", 0, -640, 2.2, content="lines", title="ACTE DE NAISSANCE", stamp="REFUSÉ", stampSize=40),
                    A("toi_kid", 280, 60, .9, z=500, track=[dict(t=0, expr="worried"), dict(t="@nuire", expr="sad", sym="sweat")])],
             ui=[tag("L'INTÉRÊT DE L'ENFANT", t0="@intérêt", y=1380, size=56)]),
    ])

    # 27 En France, les parents peuvent choisir librement un prénom, mais celui-ci peut être signalé au procureur.
    S.append([
        dict(set=dict(name="plain", flag=True, flagW=420), dof=0,
             cam=push("full", 0, 60, 1.1, amt=1.05, zk=.74),
             items=[A("papa", -260, 60, 1.1, track=[dict(t=0, expr="joy"), dict(t="@librement", act="armsUp")]),
                    A("maman", 260, 60, 1.1, holdL=dict(name="sign", s=.8, text=NAME, ts=46),
                      track=[dict(t=0, expr="joy"), dict(t="@choisir", act="hand", side="L", x=170, y=-470)])],
             ui=[tag("EN FRANCE", t0=.05, y=230, size=80), tag("LIBREMENT", t0="@librement", y=340, size=60, tilt=-4)],
             fx=[dict(kind="confetti", t0="@librement", n=30)], sfx=[sfx("pop", .05, -20)]),
        dict(cut="mais", set=dict(name="office"), dof=5,
             cam=push("full", 0, 60, 1.15, amt=1.06, zk=.85),
             items=[A("procureur", 0, 60, 1.15, holdR=dict(name="paper", s=.7, dy=90, content="lines", title=NAME, stamp="SIGNALÉ", stampK=1),
                      track=[dict(t=0, expr="determined"), dict(t=0, act="hand", side="R", x=-230, y=-280), dict(t="@signalé", sym="!")])],
             ui=[tag("PROCUREUR", t0="@procureur", y=230, size=80)], sfx=[sfx("boom", "@signalé", -24)]),
    ])

    # 28 À l'âge adulte, tu réserves un billet d'avion.
    HOME = dict(name="office", wall="#fbe7b5")
    S.append([
        dict(set=HOME,
             cam=push("full", 0, 60, 1.15, amt=1.06, zk=.88),
             items=[A("toi_adult", 0, 60, 1.15, sit=1, track=[dict(t=0, expr="happy"), dict(t=0, act="typing")]),
                    P("officeDesk", 0, 150, 1.15, z=400), P("laptop", 0, -20, .7, z=405, title="VOLS", text="PARIS ✈ MONTRÉAL")],
             ui=[tag("ADULTE", t0=.05, y=230, size=90)], sfx=[sfx("pop", .05, -20)]),
    ])

    # 29 Tu vérifies ton prénom dix fois avant de payer.
    S.append([
        dict(set=insert("#e6ecf7", "#d3ddf0"), dof=0,
             cam=static(0, -560, 1.0),
             items=[P("laptop", 0, -360, 2.0, title="PASSAGER", text="Prénom :\n" + NAME, ts=36)],
             ui=[tag("x1", t0="@vérifies", x=200, y=1300, size=60), tag("x4", t0="@prénom", x=420, y=1320, size=64),
                 tag("x7", t0="@dix", x=640, y=1300, size=68), tag("x10", t0="@fois", x=860, y=1320, size=76)],
             sfx=[sfx("pop", "@vérifies", -24), sfx("pop", "@prénom", -24), sfx("pop", "@dix", -24), sfx("pop", "@fois", -22)]),
        dict(cut="avant", set=HOME, dof=8,
             cam=push("cu", 0, 60, 1.15, amt=1.1, sit=True),
             items=[A("toi_adult", 0, 60, 1.15, sit=1, track=[dict(t=0, expr="focus"), dict(t=0, act="mouse", side="R"), dict(t="@payer", act="press", side="R", x=60, y=-280), dict(t="@payer", sym="sweat")])]),
    ])

    # 30 À l'aéroport, l'agent regarde ton passeport, puis ton billet.
    S.append([
        dict(set=dict(name="airport"),
             cam=[dict(t=0, x=0, y=-640, z=.8), dict(t="@end", x=60, y=-640, z=.86)],
             items=[A("agent", 300, 60, 1.15, z=50, track=[dict(t=0, expr="neutral", look=-.5)]), P("officeDesk", 300, 150, 1.3, z=400, color="#dfe5ec", top="#9aa6c4"),
                    A("toi_adult", -300, 60, 1.15, holdL=dict(name="passport", s=.5), track=[dict(t=0, expr="happy", look=.6), dict(t=0, act="give", side="L")])],
             ui=[tag("AÉROPORT", t0=.05, y=230, size=84)], sfx=[sfx("pop", .05, -20)]),
        dict(cut="passeport", set=insert("#f3e9d6", "#e8dbc2"), dof=0,
             cam=static(0, -560, 1.0),
             items=[P("passport", 0, -560, 1.9, open=True, text=NAME, ts=38)]),
        dict(cut="billet", set=insert("#d6ecff", "#c0e1ff"), dof=0,
             cam=static(0, -560, 1.0),
             items=[P("ticket", 0, -560, 1.9, text="KILLIAN", ts=40)],
             ui=[UI("circle", t0=.15, x=380, y=940, rx=230, ry=70)]),
    ])

    # 31 Il fronce les sourcils.
    S.append([
        dict(set=dict(name="airport"), dof=8,
             cam=push("cu", 300, 60, 1.15, amt=1.15),
             punch=[dict(t="@fronce", amt=.1)],
             items=[A("agent", 300, 60, 1.15, track=[dict(t=0, expr="neutral"), dict(t="@fronce", expr="angry", sym="?")])],
             sfx=[sfx("pop", "@fronce", -20)]),
    ])

    # 32 Tu sens déjà venir la catastrophe.
    S.append([
        dict(set=dict(name="airport"), dof=8,
             cam=push("cu", -300, 60, 1.15, amt=1.2),
             items=[A("toi_adult", -300, 60, 1.15, track=[dict(t=0, expr="scared"), dict(t=0, shiver=2.0), dict(t=.2, sym="sweat")])],
             fx=[dict(kind="vignette", t0=0, amt=.6), dict(kind="tint", color="rgba(232,67,59,.18)", t0="@catastrophe")],
             shake=[dict(t="@catastrophe", dur=.5, amp=22)], sfx=[sfx("boom", "@catastrophe", -20)]),
    ])

    # 33 Finalement, il te demande simplement de confirmer l'orthographe.
    S.append([
        dict(set=dict(name="airport"),
             cam=push("full", 0, 60, 1.15, amt=1.05, zk=.8),
             items=[A("agent", 300, 60, 1.15, z=50, track=[dict(t=0, expr="happy", look=-.6), dict(t="@demande", talk=1.6)]),
                    P("officeDesk", 300, 150, 1.3, z=400, color="#dfe5ec", top="#9aa6c4"),
                    A("toi_adult", -300, 60, 1.15, track=[dict(t=0, expr="scared", look=.6), dict(t="@simplement", expr="happy"), dict(t="@simplement", sym="sweat")])],
             ui=[bubble("Vous confirmez\nl'orthographe ?", "@demande", 760, 420, 50)]),
    ])

    # 34 Tu récites ton prénom comme une poésie apprise depuis vingt ans.
    S.append([
        dict(set=dict(name="plain", color="#7b5fd6", dots="#8f75e0"), dof=0,
             cam=push("med", 0, 60, 1.15, amt=1.1),
             items=[A("toi_adult", 0, 60, 1.15, track=[dict(t=0, expr="proud"), dict(t=0, act="hand", side="R", x=-40, y=-330, hand="open"),
                                                         dict(t=0, act="present", side="L"), dict(t=0, talk=3.0)])],
             ui=[bubble("K, Y, deux L,\nY, A, deux N…", "@récites", 560, 440, 54), tag("20 ANS D'ENTRAÎNEMENT", t0="@vingt", y=230, size=52)],
             fx=[dict(kind="notes", t0="@poésie")], sfx=[sfx("sparkle", "@poésie", -24)]),
    ])

    # 35 Et toi, combien de fois doit-on te demander comment écrire ton prénom ?
    S.append([
        dict(set=dict(name="plain", color=TEAL, dots="#46c4aa"), dof=0,
             cam=push("med", 0, 60, 1.15, amt=1.06),
             items=[A("toi_adult", 0, 60, 1.15, track=[dict(t=0, expr="happy"), dict(t=0, talk=.6), dict(t="@combien", act="raiseHand", side="L", expr="joy")])],
             ui=[tag("ET TOI ?", t0=.05, y=230, size=90), tag("COMBIEN DE FOIS ?", t0="@combien", y=340, size=60, tilt=-4)],
             sfx=[sfx("pop", .05, -18), sfx("pop", "@combien", -18)]),
    ])
    return S
