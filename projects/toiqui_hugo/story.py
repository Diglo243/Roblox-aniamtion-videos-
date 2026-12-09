"""« Pourquoi c'est horrible de naître le 29 février » : storyboard 2D, shot by shot, synced on the voice-over.
Run: python3 projects/toiqui/story.py  -> projects/toiqui/work/timeline.json"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "director2d"))
from kit import Words, view, frame, frame2, actor as A, captions  # noqa: E402

V = Words(os.path.join(HERE, "work", "align.json"))
s, e = V.s, V.e
DUR = round(V.duration, 3)
cast = json.load(open(os.path.join(HERE, "cast2d.json")))
SHOTS = []
T0 = 0.0


def rt(T):
    return round(T - T0, 3)


def talk(i0, i1):
    return [[rt(s(i0) - 0.03), rt(e(i1))]]


def shot(t0, t1, set_, cam, actors=(), props=(), fx=(), **kw):
    d = {"t0": round(t0, 3), "t1": round(t1, 3), "set": set_, "cam": cam, "actors": list(actors), "props": list(props), "fx": list(fx)}
    d.update(kw)
    SHOTS.append(d)


def begin(t):
    global T0
    T0 = t
    return t


# common pieces -------------------------------------------------------------------
HOSP = {"night": True}
PARTY = {"party": True, "cal": 28, "calX": -80}


def table(y=430, w=760):
    return {"type": "table", "x": 0, "y": y, "w": w, "h": 200, "cloth": "#ff9ec4"}


def hosp_family(baby_expr="sweet", mom_expr="happy", dad=None):
    acts = [A("maman", 60, 262, pose="hold", expr=mom_expr, look=0.3),
            A("nino", 30, 168, age="baby", s=0.9, expr=baby_expr, app={"age": "baby", "hair": {"style": "babytuft", "color": "#ff7a1a"}, "shirt": "#ffe9a8"}, z=305)]
    acts.append(dad or A("papa", -300, 330, expr="happy"))
    props = [{"type": "hospitalBed", "x": 150, "y": 300, "z": 200}, {"type": "bedBlanket", "x": 150, "y": 300, "z": 320, "color": "#9fd3f5"}]
    return acts, props


# ---------------------------------------------------------------------------------
# 1. Tu nais le 29 février.
t = begin(0.0); t1 = s(3) - 0.05
acts, props = hosp_family()
shot(t, t1, "hospital", [[0, view(-20, -200, 1500)], [t1 - t, view(-20, -150, 1360)]], acts, props, setOpts=HOSP)

t = begin(t1); t1 = s(5) - 0.12
shot(t, t1, "calendarInsert", [[0, view(0, -190, 1640)], [t1 - t, view(0, -190, 1500)]],
     props=[{"type": "sym", "kind": "sparkle", "x": -300, "y": -760, "in": 0.35, "size": 80},
            {"type": "sym", "kind": "sparkle", "x": 320, "y": -40, "in": 0.5, "size": 64}],
     fx=[{"type": "punch", "at": 0.05, "amt": 0.08}],
     setOpts={"days": 29, "highlight": 29, "mark": "circle", "markAt": 0.15, "color": "#c7b3ff"})

# 2. À la maternité, ton père regarde le calendrier, puis il regarde ta mère.
t = begin(t1); t1 = s(8) - 0.1
acts, props = hosp_family()
shot(t, t1, "hospital", [[0, view(-330, -900, 520)], [0.9, view(-330, -880, 600)], [t1 - t, view(-20, -180, 1480)]], acts, props, setOpts=HOSP, trans="whip")

t = begin(t1); t1 = s(13) - 0.08
dad = A("papa", -230, 330, expr=[[0, "happy"], [rt(s(12)), "confused"]], look=[[0, 0.4], [0.45, -0.9]], tilt=[[0, 0], [0.5, -0.12]], pose="idle")
acts, props = hosp_family(dad=dad)
shot(t, t1, "hospital", [[0, view(-250, -170, 1340)], [t1 - t, view(-245, -170, 1260)]], acts, props + [
    {"type": "sym", "kind": "?", "attach": "papa", "dx": 120, "dy": -60, "in": rt(s(12)) + 0.1, "size": 110}], setOpts=HOSP)

t = begin(t1); t1 = s(18) - 0.1
dad = A("papa", -230, 330, expr="awkward", look=[[0, -0.8], [0.45, 0.9]], tilt=[[0, -0.1], [0.5, 0.06]])
acts, props = hosp_family(dad=dad, mom_expr=[[0, "happy"], [rt(s(16)), "deadpan"]])
acts[0]["look"] = [[0, 0.3], [rt(s(16)), -0.8]]
shot(t, t1, "hospital", [[0, view(-90, -150, 1250)], [t1 - t, view(-80, -150, 1150)]], acts, props, setOpts=HOSP, blur=3)

# 3. Il est sérieux ? On va devoir fêter son anniversaire quand maintenant ?
t = begin(t1); t1 = s(21) - 0.08
dad = A("papa", -230, 330, pose=[[0, "idle"], [0.12, "face"]], expr=[[0, "surprised"], [0.12, "shock"]], talk=talk(18, 20), look=0.1)
acts, props = hosp_family(dad=dad)
shot(t, t1, "hospital", frame(-230, 330, "adult", "close"), acts, [
    {"type": "rays", "attach": "papa", "dy": 0, "in": 0.1, "z": 100, "s": 1.25}] + props,
     fx=[{"type": "punch", "at": 0.1, "amt": 0.1}], setOpts=HOSP, blur=6)

t = begin(t1); t1 = s(27) - 0.05
dad = A("papa", -230, 330, pose=[[0, "shrug"], [1.0, "explain"]], expr="desperate", talk=talk(21, 26), look=0.5)
acts, props = hosp_family(dad=dad, mom_expr="deadpan")
shot(t, t1, "hospital", [[0, view(-210, -10, 1000)], [t1 - t, view(-200, -30, 900)]], acts, props, setOpts=HOSP, blur=3)

t = begin(t1); t1 = s(29) - 0.12
acts, props = hosp_family(baby_expr="joy")
acts[2]["talk"] = talk(27, 28)
shot(t, t1, "hospital", [[0, view(40, 50, 820)], [t1 - t, view(40, 50, 740)]], acts, props + [
    {"type": "sym", "kind": "heart", "x": 190, "y": -60, "in": 0.25, "size": 70},
    {"type": "sym", "kind": "note", "x": -110, "y": -90, "in": 0.45, "size": 70}], setOpts=HOSP, blur=5)

# 4. À 4 ans, tu souffles tes bougies le 28 février.
def party4(nino_kw=None, mamie_kw=None, cake_kw=None):
    nino = A("nino", 0, 220, age="small", app={"age": "small", "hat": "party"}, **(nino_kw or {"pose": "cheer", "expr": "joy"}))
    acts = [A("papa", -360, 250, pose="clap", expr="joy", app={"hat": "party", "hatColor": "#5ec8ff"}),
            A("maman", 380, 250, pose="clap", expr="happy"),
            A("mamie", 190, 215, s=0.95, **(mamie_kw or {"pose": "idle", "expr": "sweet"})), nino]
    cake = {"type": "cake", "x": 0, "y": 222, "z": 440, "w": 210, "candles": 4, "text": "4 ans"}
    cake.update(cake_kw or {})
    return acts, [table(), cake]


t = begin(t1); t1 = s(32) - 0.06
acts, props = party4()
shot(t, t1, "living", [[0, view(0, -260, 1720)], [t1 - t, view(0, -240, 1600)]], acts, props, setOpts=PARTY, trans="whip")

t = begin(t1); t1 = s(36) - 0.05
acts, props = party4({"pose": "blow", "expr": [[0, "joy"], [0.18, "blow"]]}, cake_kw={"out_candles": rt(s(35)) + 0.15})
shot(t, t1, "living", [[0, view(0, 80, 760)], [t1 - t, view(0, 90, 680)]], acts, props, setOpts=PARTY, blur=6)

t = begin(t1); t1 = s(39) - 0.1
shot(t, t1, "calendarInsert", [[0, view(0, -190, 1600)], [t1 - t, view(0, -190, 1480)]],
     props=[{"type": "sym", "kind": "?", "x": 330, "y": 120, "in": 0.55, "size": 120}],
     setOpts={"days": 28, "ghost": True, "highlight": 28, "mark": "circle", "markAt": 0.1, "color": "#ffcf8a"})

# 5. Ta grand-mère te dit que tu as déjà 1 an de plus que l'année dernière.
t = begin(t1); t1 = s(47) - 0.1
acts = [A("mamie", -150, 330, pose=[[0, "idle"], [0.3, "pointUp"]], expr="sweet", talk=talk(41, 46), look=0.6, tilt=0.08),
        A("nino", 210, 360, age="small", app={"age": "small", "hat": "party"}, expr="happy", look=-0.6)]
shot(t, t1, "living", [[0, frame2(-150, 210, 330, "adult", "two", 0.95, 0.28)], [t1 - t, frame2(-150, 210, 330, "adult", "medium", 0.95, 0.28)]], acts, setOpts=PARTY, blur=4)

t = begin(t1); t1 = s(54) - 0.1
acts = [A("mamie", -150, 330, pose="pointUp", expr="joy", talk=talk(47, 53), look=0.6, tilt=0.08),
        A("nino", 210, 360, age="small", app={"age": "small", "hat": "party"}, expr=[[0, "happy"], [0.7, "confused"]], look=-0.6)]
shot(t, t1, "living", [[0, frame2(-150, 210, 330, "adult", "two", 0.95, 0.3)], [t1 - t, frame2(-150, 210, 330, "adult", "two", 0.9, 0.3)]], acts, [
    {"type": "bubble", "text": "+1 an !", "attach": "mamie", "dx": 170, "dy": -120, "in": 0.12, "size": 70, "tail": "down", "z": 9e5},
    {"type": "sym", "kind": "?", "attach": "nino", "dx": 60, "dy": -40, "in": 0.85, "size": 110}], setOpts=PARTY, blur=4)

# 6. Tu comprends rien, mais tu prends quand même deux parts de gâteau.
t = begin(t1); t1 = s(57) - 0.03
acts = [A("nino", 0, 360, age="small", app={"age": "small", "hat": "party"}, expr="confused", tilt=[[0, 0], [0.3, 0.14]], pose="think")]
shot(t, t1, "living", frame(0, 360, "small", "close", 1.0, 0.27), acts, [
    {"type": "sym", "kind": "?", "attach": "nino", "dx": -150, "dy": -10, "in": 0.08, "size": 100},
    {"type": "sym", "kind": "?", "attach": "nino", "dx": 160, "dy": -60, "in": 0.25, "size": 80}], setOpts=PARTY, blur=6)

t = begin(t1); t1 = s(66) - 0.1
acts = [A("nino", 0, 360, age="small", app={"age": "small", "hat": "party"}, pose=[[0, "idle"], [0.25, "holdOut"]], expr=[[0, "happy"], [0.25, "joy"]],
          holdItems=[[0, {}], [0.25, {"L": "plate", "R": "plate"}]], hop=[[rt(s(62)), rt(s(62)) + 0.45]])]
shot(t, t1, "living", [[0, frame(0, 360, "small", "full")], [t1 - t, frame(0, 360, "small", "medium")]], acts, [
    {"type": "sym", "kind": "sparkle", "x": -250, "y": 40, "in": 0.3, "size": 70},
    {"type": "sym", "kind": "sparkle", "x": 250, "y": 20, "in": 0.45, "size": 70},
    {"type": "text", "text": "x2", "x": 210, "y": -40, "in": rt(s(62)), "size": 110, "color": "#ffd23f", "trot": 0.15, "z": 9e5}], setOpts=PARTY, blur=3)

# 7. À 8 ans, tes copains organisent leurs anniversaires.
t = begin(t1); t1 = s(69) - 0.08
acts = [A("nino", 0, 330, age="kid", path=[[0, [-520, 330]], [t1 - t + 0.4, [-120, 330]]], pathEase="linear", expr="happy"),
        A("lila", 170, 290, age="kid", expr="happy"), A("kid1", 360, 300, age="kid", expr="joy", pose="wave")]
shot(t, t1, "playground", [[0, view(-150, -250, 1400)], [t1 - t, view(-100, -250, 1300)]], acts, setOpts={"autumn": True}, trans="whip")

t = begin(t1); t1 = s(74) - 0.1
acts = [A("lila", -270, 330, age="kid", pose="hold", expr="joy", holdItems={"both": "card"}, talk=talk(70, 73)),
        A("kid1", -90, 290, age="kid", pose="waveBoth", expr="joy"),
        A("kid3", 90, 330, age="kid", pose="hold", expr="excited", holdItems={"both": "card"}),
        A("kid2", 270, 290, age="kid", pose="cheer", expr="joy")]
shot(t, t1, "playground", [[0, frame2(-270, 270, 330, "kid", "two", 1.0, 0.33)], [t1 - t, frame2(-270, 270, 330, "kid", "two", 0.94, 0.33)]], acts, [
    {"type": "card", "text": "Mon anniv !", "x": -150, "y": -150, "in": 0.25, "rot": -0.15, "z": 9e5, "s": 1.3},
    {"type": "card", "text": "Fête !", "x": 190, "y": -170, "in": 0.5, "rot": 0.12, "color": "#a8e6ff", "z": 9e5, "s": 1.2},
    {"type": "balloon", "x": -400, "y": -330, "color": "#ff5d8f", "seed": 1, "z": 100}, {"type": "balloon", "x": 420, "y": -360, "color": "#ffd23f", "seed": 2, "z": 100}],
     setOpts={"autumn": True}, blur=3)

# 8. Toi, tu leur expliques que le tien n'existe pas cette année.
t = begin(t1); t1 = s(78) - 0.05
acts = [A("nino", 0, 340, age="kid", pose="explain", expr="awkward", talk=talk(75, 77))]
shot(t, t1, "playground", frame(0, 340, "kid", "medium"), acts, setOpts={"autumn": True}, blur=5)

t = begin(t1); t1 = s(85) - 0.08
acts = [A("nino", -40, 340, age="kid", pose="shrug", expr="awkward", talk=talk(78, 84)),
        A("lila", -330, 300, age="kid", expr="confused", look=0.6), A("kid2", 280, 300, age="kid", expr="confused", look=-0.6)]
shot(t, t1, "playground", [[0, frame2(-330, 280, 340, "kid", "two", 1.0, 0.36)], [t1 - t, frame2(-330, 280, 340, "kid", "two", 0.95, 0.36)]], acts, [
    {"type": "calendar", "w": 230, "day": 29, "mark": "x", "markAt": rt(s(81)), "attach": "nino", "dx": 170, "dy": -40, "in": 0.1, "s": 0.8}],
     setOpts={"autumn": True}, blur=4)

# 9. Un garçon te répond : donc t'as 2 ans ?
t = begin(t1); t1 = s(89) - 0.08
acts = [A("max", 0, 330, age="kid", path=[[0, [520, 330]], [t1 - t, [170, 330]]], expr="smug"),
        A("nino", -230, 340, age="kid", expr="neutral", look=[[0, 0], [0.4, 0.8]])]
shot(t, t1, "playground", [[0, frame2(-230, 300, 330, "kid", "two")], [t1 - t, frame2(-230, 170, 330, "kid", "two")]], acts, setOpts={"autumn": True}, blur=3)

t = begin(t1); t1 = s(93) - 0.08
acts = [A("max", 0, 340, age="kid", pose=[[0, "idle"], [0.15, "pointL"]], expr=[[0, "smug"], [rt(s(91)), "joy"]], talk=talk(89, 92), look=-0.4)]
shot(t, t1, "playground", frame(0, 340, "kid", "close", 1.0, 0.33), acts, [
    {"type": "bubble", "text": "T'as 2 ans ?", "attach": "max", "dx": 0, "dy": -150, "in": rt(s(90)), "size": 66, "z": 9e5}],
     setOpts={"autumn": True}, blur=6, fx=[{"type": "punch", "at": rt(s(91)), "amt": 0.07}])

# 10. Tu lui dis non, mais il commence déjà à t'appeler bébé.
t = begin(t1); t1 = s(97) - 0.05
acts = [A("nino", 0, 340, age="kid", pose=[[0, "idle"], [0.2, "cross"]], expr="annoyed", talk=talk(96, 96))]
shot(t, t1, "playground", frame(0, 340, "kid", "close", 1.0, 0.33), acts, [
    {"type": "bubble", "text": "Non.", "attach": "nino", "dx": 0, "dy": -150, "in": rt(s(96)), "size": 70, "z": 9e5},
    {"type": "sym", "kind": "anger", "attach": "nino", "dx": 120, "dy": -70, "in": 0.2, "size": 80}], setOpts={"autumn": True}, blur=6)

t = begin(t1); t1 = s(104) - 0.08
acts = [A("max", 170, 330, age="kid", pose="point" if False else "pointL", expr=[[0, "smug"], [rt(s(103)), "laugh"]], talk=talk(103, 103)),
        A("nino", -200, 340, age="kid", pose="cross", expr="annoyed", look=0.5),
        A("kid2", 360, 290, age="kid", expr=[[0, "neutral"], [rt(s(103)) + 0.15, "laugh"]], pose="laugh"),
        A("kid1", -380, 290, age="kid", expr=[[0, "neutral"], [rt(s(103)) + 0.25, "laugh"]], pose="laugh")]
shot(t, t1, "playground", [[0, frame2(-380, 360, 330, "kid", "two", 1.0, 0.33)], [t1 - t, frame2(-380, 360, 330, "kid", "two", 0.94, 0.33)]], acts, [
    {"type": "bubble", "text": "BÉBÉ !", "attach": "max", "dx": 40, "dy": -150, "in": rt(s(103)), "size": 76, "z": 9e5},
    {"type": "bottle", "attach": "nino", "dx": -150, "dy": 0, "in": rt(s(103)) + 0.1, "s": 0.9},
    {"type": "pacifier", "attach": "nino", "dx": 150, "dy": -40, "in": rt(s(103)) + 0.2}], setOpts={"autumn": True}, blur=3,
     fx=[{"type": "punch", "at": rt(s(103)), "amt": 0.08}])

# 11. À 12 ans, ton père décide de fêter ça le 28 février.
LIV12 = {"party": True, "cal": 28, "calX": -80}
t = begin(t1); t1 = s(107) - 0.06
acts = [A("nino", 0, 340, age="preteen", path=[[0, [-560, 340]], [t1 - t + 0.3, [-200, 340]]], pathEase="linear", expr="happy"),
        A("papa", 260, 300, expr="proud", pose="hips", app={"hat": "party", "hatColor": "#5ec8ff"})]
shot(t, t1, "living", [[0, view(-80, -330, 1700)], [t1 - t, view(-60, -330, 1600)]], acts, setOpts=LIV12, trans="whip")

t = begin(t1); t1 = s(113) - 0.06
acts = [A("papa", 0, 330, pose=[[0, "hips"], [0.4, "pointUp"]], expr=[[0, "happy"], [0.4, "proud"]], app={"hat": "party", "hatColor": "#5ec8ff"})]
shot(t, t1, "living", frame(0, 330, "adult", "medium"), acts, [
    {"type": "rays", "attach": "papa", "dy": 0, "in": 0.4, "z": 100, "s": 1.15, "color": "#ffd23f"}], setOpts=LIV12, blur=5)

t = begin(t1); t1 = s(116) - 0.1
acts = [A("papa", 120, 330, pose="pointL", expr="proud", look=-0.8, app={"hat": "party", "hatColor": "#5ec8ff"})]
shot(t, t1, "living", [[0, view(10, -250, 1300)], [t1 - t, view(-10, -260, 1200)]], acts, setOpts=dict(LIV12, calMark="circle", calMarkAt=rt(s(114))), blur=0)

# 12. Sur le gâteau, il écrit joyeux anniversaire pour tes 3 ans.
t = begin(t1); t1 = s(121) - 0.08
acts = [A("papa", 0, 320, pose="writeIcing", expr="proud", holdItems={"R": "icing"}, look=0.2, app={"hat": "party", "hatColor": "#5ec8ff"})]
shot(t, t1, "living", [[0, view(0, -40, 1000)], [t1 - t, view(0, -20, 900)]], acts, [table(), {"type": "cake", "x": 0, "y": 222, "z": 440, "w": 300, "candles": 0}], setOpts=LIV12, blur=4)

t = begin(t1); t1 = s(127) - 0.08
shot(t, t1, "plain", [[0, view(0, -20, 1250)], [t1 - t, view(0, -20, 1150)]], props=[
    {"type": "cake", "x": 0, "y": 160, "w": 620, "tiers": 1, "tierH": 330, "candles": 3, "text": ["Joyeux", "anniversaire"], "textSize": 66, "writeAt": 0.0, "writeDur": rt(s(123)) - 0.1},
    {"type": "text", "text": "3 ANS", "x": 0, "y": -500, "in": rt(s(125)), "size": 170, "color": "#ff5d8f", "outline": 16, "z": 9e5},
    {"type": "sym", "kind": "sparkle", "x": -330, "y": -620, "in": rt(s(125)) + 0.1, "size": 70},
    {"type": "sym", "kind": "sparkle", "x": 340, "y": -480, "in": rt(s(125)) + 0.2, "size": 60}],
     fx=[{"type": "punch", "at": rt(s(125)), "amt": 0.1}], setOpts={"color": "#ffd6e7", "pattern": "dots", "floor": True})

# 13. Papa, j'en ai 12 !
t = begin(t1); t1 = s(131) - 0.08
acts = [A("nino", 0, 340, age="preteen", pose=[[0, "idle"], [0.15, "fist"]], expr="angry", talk=talk(127, 130), app={"hat": "party"})]
shot(t, t1, "living", frame(0, 340, "preteen", "close"), acts, [
    {"type": "sym", "kind": "anger", "attach": "nino", "dx": 130, "dy": -60, "in": 0.2, "size": 90},
    {"type": "text", "text": "12 !", "x": -110, "y": 30, "in": rt(s(130)), "size": 150, "color": "#ff4d4d", "outline": 14, "trot": -0.15, "z": 9e5}],
     fx=[{"type": "punch", "at": rt(s(130)), "amt": 0.12}, {"type": "shake", "from": rt(s(130)), "to": rt(s(130)) + 0.3, "amt": 10},
         {"type": "vignette", "color": "rgba(200,30,30,0.28)"}], setOpts=LIV12, blur=6)

# 14. Il te répond : techniquement, t'en as que 3.
t = begin(t1); t1 = s(134) - 0.06
acts = [A("papa", 0, 330, pose="hips", expr="smug", look=-0.3, app={"hat": "party", "hatColor": "#5ec8ff"})]
shot(t, t1, "living", frame(0, 330, "adult", "close"), acts, setOpts=LIV12, blur=6)

t = begin(t1); t1 = s(139) - 0.1
acts = [A("papa", 0, 330, pose=[[0, "idle"], [0.1, "pointUp"]], expr="proud", talk=talk(134, 138), app={"hat": "party", "hatColor": "#5ec8ff"})]
shot(t, t1, "living", [[0, frame(0, 330, "adult", "medium", 1.0, 0.32)], [t1 - t, frame(0, 330, "adult", "close", 1.0, 0.33)]], acts, [
    {"type": "bubble", "text": "12 ÷ 4 = 3", "attach": "papa", "dx": 0, "dy": -150, "in": rt(s(136)), "size": 70, "z": 9e5},
    {"type": "sym", "kind": "sparkle", "x": 230, "y": -260, "in": rt(s(138)), "size": 60}], setOpts=LIV12, blur=5)

# 15. À 16 ans, tu veux organiser une vraie fête le 29 février.
BED = {"night": True}
t = begin(t1); t1 = s(142) - 0.05
acts = [A("nino", -60, 330, age="teen", pose="phoneLook", expr="happy", holdItems={"R": "phone"}, look=0)]
shot(t, t1, "bedroom", [[0, view(-60, -230, 1400)], [t1 - t, view(-60, -230, 1300)]], acts, setOpts=BED, trans="whip")

t = begin(t1); t1 = s(148) - 0.06
acts = [A("nino", 0, 330, age="teen", pose="phoneLook", expr=[[0, "happy"], [rt(s(146)), "excited"]], holdItems={"R": "phone"}, hop=[[rt(s(147)), rt(s(147)) + 0.4]])]
shot(t, t1, "bedroom", frame(0, 330, "teen", "medium"), acts, [
    {"type": "sym", "kind": "sparkle", "x": -230, "y": -230, "in": rt(s(146)), "size": 70},
    {"type": "sym", "kind": "note", "x": 230, "y": -300, "in": rt(s(147)), "size": 70}], setOpts=BED, blur=5)

MSG1 = {"text": "Grosse fête le\n29 février !!", "me": True}
t = begin(t1); t1 = s(151) - 0.08
shot(t, t1, "phoneInsert", [[0, view(0, -150, 1640)], [t1 - t, view(0, -150, 1560)]],
     setOpts={"title": "Les potes", "messages": [dict(MSG1, at=0.15, hl="29 février")]})

t = begin(t1); t1 = s(161) - 0.08
shot(t, t1, "phoneInsert", [[0, view(0, -150, 1560)], [t1 - t, view(0, -150, 1500)]],
     setOpts={"title": "Les potes", "typing": [0.0, rt(s(157))], "messages": [dict(MSG1, at=-5),
              {"text": "C'est une blague ?", "from": "Lila", "at": rt(s(157))},
              {"text": "Y a pas de 29\ncette année mdr", "from": "Max", "at": rt(s(160)) + 0.05}]})

# 16. Même ton meilleur ami te dit qu'il a déjà quelque chose de prévu en 2028.
FRIEND = {"night": True, "wall": "#cfe3f5", "duvet": "#3e7fd6", "curtain": "#7ee06a", "poster1": "#7b3fe4", "poster2": "#ffd23f"}
t = begin(t1); t1 = s(167) - 0.08
acts = [A("sami", 0, 330, age="teen", pose="phone", expr="smug", holdItems={"R": "phone"}, talk=talk(165, 166))]
shot(t, t1, "bedroom", [[0, frame(0, 330, "teen", "full")], [t1 - t, frame(0, 330, "teen", "medium")]], acts, setOpts=FRIEND, trans="whip")

t = begin(t1); t1 = s(174) - 0.06
acts = [A("sami", 0, 330, age="teen", pose="phone", expr="proud", holdItems={"R": "phone"}, talk=talk(167, 173))]
shot(t, t1, "bedroom", frame(0, 330, "teen", "close", 1.0, 0.36), acts, [
    {"type": "bubble", "text": "Déso, j'ai déjà\nun truc de prévu", "attach": "sami", "dx": 0, "dy": -150, "in": rt(s(169)), "size": 54, "z": 9e5}], setOpts=FRIEND, blur=6)

t = begin(t1); t1 = s(176) - 0.08
acts = [A("nino", 0, 330, age="teen", pose="phone", expr="deadpan", holdItems={"R": "phone"})]
shot(t, t1, "bedroom", frame(0, 330, "teen", "close"), acts, [
    {"type": "text", "text": "2028", "x": 0, "y": 40, "in": rt(s(175)), "size": 190, "color": "#ffd23f", "outline": 16, "z": 9e5}],
     fx=[{"type": "punch", "at": rt(s(175)), "amt": 0.1}], setOpts=BED, blur=6)

# 17. À 20 ans, tu fêtes enfin ton anniversaire le bon jour.
P20 = {"party": True, "night": True, "banner": "JOYEUX ANNIV !", "cal": 29, "calX": -80, "calMark": "check", "calMarkAt": 0.0}
GUESTS = [("lila", -420, 260), ("max", 430, 250), ("sami", -230, 220), ("mamie", 250, 215), ("maman", 80, 205)]


def guests(expr="joy", pose="waveBoth"):
    out = []
    for i, (gid, gx, gy) in enumerate(GUESTS):
        out.append(A(gid, gx, gy, s=0.95 if gid == "mamie" else 1.0, pose=pose if i % 2 == 0 else "clap", expr=expr))
    return out


t = begin(t1); t1 = s(179) - 0.06
acts = guests() + [A("nino", 0, 340, pose="cheer", expr="joy", app={"hat": "party"})]
shot(t, t1, "living", [[0, view(0, -330, 1760)], [t1 - t, view(0, -320, 1650)]], acts, setOpts=P20, trans="whip")

t = begin(t1); t1 = s(184) - 0.08
shot(t, t1, "calendarInsert", [[0, view(0, -190, 1640)], [t1 - t, view(0, -190, 1500)]],
     fx=[{"type": "confetti", "from": 0.3}, {"type": "punch", "at": 0.3, "amt": 0.08}],
     setOpts={"days": 29, "highlight": 29, "mark": "check", "markAt": 0.25, "color": "#b8f0d8", "head": "#2eb872"})

t = begin(t1); t1 = s(187) - 0.08
acts = [A("nino", 0, 340, pose="cheer", expr="joy", app={"hat": "party"}, hop=[[0.1, 0.5]])]
shot(t, t1, "living", frame(0, 340, "adult", "medium"), acts, fx=[{"type": "confetti", "from": 0}], setOpts=P20, blur=5)

# 18. Tu invites tout le monde et ton père arrive avec un gâteau énorme.
t = begin(t1); t1 = s(192) - 0.05
acts = guests() + [A("nino", 0, 340, pose="waveBoth", expr="joy", app={"hat": "party"})]
shot(t, t1, "living", [[0, view(-150, -250, 1500)], [t1 - t, view(150, -250, 1500)]], acts, setOpts=P20)

t = begin(t1); t1 = s(200) - 0.1
acts = [A(g[0], g[1], g[2], s=0.95 if g[0] == "mamie" else 1.0, expr=[[0, "happy"], [rt(s(199)), "shock"]], look=0.6) for g in GUESTS] + [
    A("nino", -120, 340, expr=[[0, "happy"], [rt(s(199)), "shock"]], pose=[[0, "idle"], [rt(s(199)), "face"]], look=0.7, app={"hat": "party"}),
    A("papa", 0, 380, path=[[0, [900, 380]], [rt(s(198)) + 0.2, [380, 380]]], pose="hold", expr="proud", app={"hat": "party", "hatColor": "#5ec8ff"})]
shot(t, t1, "living", [[0, view(160, -300, 1600)], [t1 - t, view(120, -330, 1500)]], acts, [
    {"type": "table", "w": 300, "h": 140, "top": "#c9d6e6", "path": [[0, [700, 400]], [rt(s(198)) + 0.2, [180, 400]]], "y": 400, "z": 400},
    {"type": "cake", "w": 250, "tiers": 5, "tierH": 95, "candles": 5, "path": [[0, [700, 255]], [rt(s(198)) + 0.2, [180, 255]]], "y": 255, "z": 401},
    {"type": "text", "text": "!!", "x": -120, "y": -560, "in": rt(s(199)), "size": 150, "color": "#ff5252", "outline": 14, "z": 9e5}],
     fx=[{"type": "punch", "at": rt(s(199)), "amt": 0.08}], setOpts=P20)

# 19. Cette fois, personne ne te dit que ton anniversaire n'existe pas.
t = begin(t1); t1 = s(206) - 0.08
acts = [A("nino", 0, 340, expr="teary", pose="face", app={"hat": "party"})]
shot(t, t1, "living", [[0, frame(0, 340, "adult", "medium")], [t1 - t, frame(0, 340, "adult", "close")]], acts, [
    {"type": "sym", "kind": "heart", "x": -240, "y": -300, "in": 0.3, "size": 80},
    {"type": "sym", "kind": "heart", "x": 230, "y": -380, "in": 0.6, "size": 64}], setOpts=P20, blur=6)

t = begin(t1); t1 = s(211) - 0.08
acts = [A(g[0], g[1], g[2], s=0.95 if g[0] == "mamie" else 1.0, expr="sweet", pose="clap") for g in GUESTS] + [
    A("nino", 0, 340, expr="joy", pose="idle", app={"hat": "party"}), A("papa", -60, 230, expr="happy", pose="hips", app={"hat": "party", "hatColor": "#5ec8ff"})]
shot(t, t1, "living", [[0, view(0, -280, 1450)], [t1 - t, view(0, -280, 1350)]], acts, [
    {"type": "sym", "kind": "heart", "x": -100, "y": -560, "in": 0.4, "size": 90}], setOpts=P20)

# 20. Mais au moment de souffler les bougies, ta grand-mère demande : alors, on fête tes 5 ans ou tes 20 ans ?
BIG = {"type": "cake", "x": 0, "y": 222, "z": 440, "w": 330, "tiers": 3, "tierH": 120, "candles": 5, "text": ""}
t = begin(t1); t1 = s(218) - 0.08
acts = [A("nino", 0, 360, expr=[[0, "happy"], [rt(s(215)), "blow"]], pose="blow", app={"hat": "party"})]
shot(t, t1, "living", [[0, view(0, -120, 1050)], [t1 - t, view(0, -130, 950)]], acts, [table(), BIG], setOpts=P20, blur=5)

t = begin(t1); t1 = s(221) - 0.08
acts = [A("mamie", 0, 330, s=0.95, pose=[[0, "idle"], [0.2, "raise"]], expr="sweet", look=0.3)]
shot(t, t1, "living", frame(0, 330, "adult", "medium", 0.95), acts, setOpts=P20, blur=5)

t = begin(t1); t1 = s(229) - 0.08
acts = [A("mamie", 0, 330, s=0.95, pose="pointUp", expr="sweet", talk=talk(221, 230), tilt=0.08)]
shot(t, t1, "living", frame(0, 330, "adult", "close", 0.95, 0.33), acts, [
    {"type": "bubble", "text": "5 ans... ou 20 ans ?", "attach": "mamie", "dx": 0, "dy": -150, "in": rt(s(225)), "size": 58, "z": 9e5}], setOpts=P20, blur=6)

t = begin(t1); t1 = s(231) - 0.08
acts = [A("nino", 0, 340, expr="deadpan", pose="idle", app={"hat": "party"})]
shot(t, t1, "living", frame(0, 340, "adult", "close"), acts, [
    {"type": "sym", "kind": "!?", "attach": "nino", "dx": 150, "dy": -80, "in": 0.15, "size": 100}], setOpts=P20, blur=6)

# 21. Toute la famille éclate de rire.
t = begin(t1); t1 = s(237) - 0.1
acts = [A("papa", -300, 300, pose="laugh", expr="laugh", app={"hat": "party", "hatColor": "#5ec8ff"}),
        A("mamie", 300, 290, s=0.95, pose="laugh", expr="laugh"), A("maman", 120, 250, pose="clap", expr="laugh"),
        A("nino", -60, 360, pose=[[0, "cross"], [rt(s(236)), "laugh"]], expr=[[0, "annoyed"], [rt(s(236)), "laugh"]], app={"hat": "party"})]
shot(t, t1, "living", [[0, view(0, -250, 1450)], [t1 - t, view(0, -250, 1330)]], acts, [
    {"type": "haha", "text": "HA HA !", "x": -260, "y": -640, "in": rt(s(234)), "size": 110, "z": 9e5},
    {"type": "haha", "text": "HA HA !", "x": 260, "y": -760, "in": rt(s(234)) + 0.2, "size": 90, "color": "#ff8fb8", "z": 9e5}], setOpts=P20)

# 22. Et toi, t'es né le 29 février ou tu connais quelqu'un qui l'est ?
t = begin(t1); t1 = DUR
acts = [A("nino", 0, 340, pose=[[0, "idle"], [0.2, "point"], [rt(s(244)), "shrug"]], expr=[[0, "happy"], [rt(s(244)), "joy"]], look=0, app={"hat": "party"})]
shot(t, t1, "living", [[0, frame(0, 340, "adult", "medium")], [t1 - t, frame(0, 340, "adult", "close")]], acts, [
    {"type": "calendar", "w": 200, "day": 29, "x": -230, "y": -200, "in": rt(s(242)), "z": 9e5},
    {"type": "sym", "kind": "?", "x": 220, "y": -330, "in": rt(s(249)), "size": 130}], setOpts=P20, blur=6)

for i in range(1, len(SHOTS)):
    SHOTS[i - 1]["t1"] = SHOTS[i]["t0"]
SHOTS[-1]["t1"] = DUR
tl = {"duration": DUR, "cast": cast, "shots": SHOTS, "captions": captions(V.w, DUR), "captionStyle": {"y": 0.635, "size": 68, "outline": 9}}
os.makedirs(os.path.join(HERE, "work"), exist_ok=True)
json.dump(tl, open(os.path.join(HERE, "work", "timeline.json"), "w"), ensure_ascii=False, indent=0)
print(f"{len(SHOTS)} shots, {len(tl['captions'])} captions, {DUR}s; avg shot {DUR / len(SHOTS):.2f}s")
