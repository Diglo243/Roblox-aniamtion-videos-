"""Style test of the flat 2D engine on the demo voice-over (Léo / Kevin story).
python3 projects/test_2d/direction.py -> direction.json + style.json"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "director"))
from flat_kit import *  # noqa

C = cast(leo="garcon", kevin=dict(LOOKS["pote2"], shirt="#222831", collarColor="#e0533b"), maman="maman",
         leo_adulte=dict(LOOKS["garcon"], age="adult", shirt="#7b3fe4", zip=True),
         kevin_adulte=dict(LOOKS["pote2"], age="adult", shirt="#6b6f80"), p1="pote1", p3="pote3")
crowd = [A("p1", 150, emotion="laugh", z=4), A("p3", 930, emotion="laugh", z=4)]
D = {"engine": "flat", "max_shot": 0, "cast": C, "sentences": [
    # 1 Je m'appelle Léo, et tout le monde à l'école se moquait de moi parce que j'étais pauvre.
    [S("school_gate", [A("leo", 540, emotion="neutral", pose="wave")], camera=MED(540, 1100, 1.25)),
     S("school_gate", [A("leo", 540, emotion="sad")] + crowd, cut="tout"),
     S("school_gate", [A("leo", 540, emotion="tearful")], camera=CU(540, 1060, 2.2), cut="parce")],
    # 2 Chaque matin, je marchais seul dans la rue avec mon vieux sac troué.
    [S("street", [A("leo", 540, action="walk", emotion="sad", z=8)], camera=cam((1.05, 1.1))),
     S("street", [A("leo", 540, action="walk", emotion="sad", hold="bag", pose="holdlow")], camera=MED(540, 1150, 1.6), cut="avec")],
    # 3 En classe, Kevin, le garçon le plus riche de l'école, riait de mes vêtements.
    [S("classroom", [A("leo", 300, emotion="neutral", z=4), A("kevin", 760, emotion="smirk", pose="hips", z=4)], [P("desk", 300, 1560, z=12), P("desk", 760, 1560, z=12)], envOpts={"board": "Lundi"}),
     S("classroom", [A("kevin", 540, emotion="smirk", pose="hips")], [P("money", 780, 900, z=12, scale=1.2)], camera=CU(540, 1070, 2.0), fx=["sparkle"], cut="le"),
     S("classroom", [A("kevin", 540, emotion="laugh", action="shake", pose="point")], camera=CU(540, 1070, 1.9), cut="riait")],
    # 4 Un jour, il a jeté mon sac par terre devant tout le monde.
    [S("school_gate", [A("kevin", 640, emotion="angry", pose="point"), A("leo", 330, emotion="shock")], [P("bag", 470, 1450, rot=80, z=12)], flash=True),
     S("school_gate", [A("leo", 540, emotion="shock")] + crowd, cut="devant")],
    # 5 J'étais tellement triste que j'ai pleuré dans le couloir.
    [S("plain", [A("leo", 540, emotion="cry", pose="wipe")], camera=CU(540, 1060, 2.1), envOpts={"color": "#cfd8e6"}, fx=["rain"])],
    # 6 Le soir, à la maison, ma mère m'a serré dans ses bras.
    [S("livingroom", [A("maman", 640, emotion="sad"), A("leo", 360, emotion="sad")], time="night"),
     S("livingroom", [A("maman", 600, emotion="calm", pose="hug"), A("leo", 470, emotion="cry", z=11)], camera=MED(540, 1050, 1.35), time="night", fx=["hearts"], cut="ma")],
    # 7 Elle m'a dit : « Ne laisse jamais personne décider de ta valeur. »
    [S("livingroom", [A("maman", 540, emotion="happy", talk=True, action="gesture")], camera=CU(540, 760, 1.9), time="night"),
     S("livingroom", [A("leo", 540, emotion="tearful")], camera=CU(540, 1060, 2.2), time="night", cut="décider")],
    # 8 Alors j'ai commencé à travailler dur, jour et nuit, dans ma chambre.
    [S("bedroom", [A("leo", 540, emotion="determined", pose="hold", hold="book")], camera=MED(540, 1100, 1.4)),
     S("bedroom", [A("leo", 540, emotion="sleep", pose="hold", hold="book")], camera=MED(540, 1100, 1.4), time="night", fx=["zzz"], cut="nuit")],
    # 9 Des années plus tard, j'ai ouvert mon propre magasin en ville.
    [S("bokeh", [], [P("sign", 540, 900, text="10 ans plus tard", w=760, size=86)]),
     S("shop", [A("leo_adulte", 540, emotion="joy", pose="cheer")], fx=["confetti"], cut="j'ai")],
    # 10 Et un matin, devinez qui est entré pour demander un travail...
    [S("shop", [A("leo_adulte", 300, emotion="neutral"), A("kevin_adulte", 780, action="walk", emotion="worried")]),
     S("shop", [A("kevin_adulte", 540, emotion="worried", pose="hold", hold={"kind": "poster", "title": "CV", "text": "Kevin", "w": 300, "h": 380})], camera=MED(540, 1000, 1.35), cut="pour")],
    # 11 C'était Kevin !
    [S("shop", [A("kevin_adulte", 540, emotion="shock")], camera=XCU(540, 760, 2.5), flash=True)],
    # 12 Il était choqué de me voir.
    [S("shop", [A("kevin_adulte", 540, emotion="shock", action="shake")], [P("symbol", 760, 420, text="!", z=12)], camera=CU(540, 760, 1.9))],
    # 13 Je lui ai souri, et je lui ai donné sa chance.
    [S("shop", [A("leo_adulte", 540, emotion="happy")], camera=CU(540, 760, 1.9)),
     S("shop", [A("leo_adulte", 330, emotion="joy", pose="reach"), A("kevin_adulte", 760, emotion="happy", pose="reach")], cut="et")],
    # 14 Parce que la vraie richesse, c'est le cœur.
    [S("night_sky", [], [P("heart", 540, 900, scale=3)], fx=["sparkle"])],
]}
write(os.path.dirname(os.path.abspath(__file__)), D)
