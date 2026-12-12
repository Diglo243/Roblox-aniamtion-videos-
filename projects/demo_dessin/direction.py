"""« Demo dessin » — the channel's demo story (Léo) re-directed in the illustrated 2D explainer style
of the reference videos: flat vector sets, sticker labels popping on the words, slow push-ins,
karaoke captions.   python3 projects/demo_dessin/direction.py -> direction.json"""
import json
import os

F = 1452  # feet line


def A(id, x, **k):
    return dict(id=id, x=x, **k)


def T(text, on, x=540, y=430, color="yellow", **k):
    return dict(text=text, on=on, x=x, y=y, color=color, **k)


def CAM(on=None, z=1.0, x=540, y=960, **k):
    d = dict(z=z, x=x, y=y, **k)
    if on:
        d["on"] = on
    return d


cast = {
    "leo_kid": {"name": "Léo", "look": {"age": "kid", "hair": "short", "hairColor": "#5a3a22", "top": "#4a7fd6", "outfit": "hoodie"}},
    "kevin_kid": {"name": "Kevin", "look": {"age": "kid", "hair": "spiky", "hairColor": "#f2c94c", "top": "#222428", "outfit": "jacket", "inner": "#e03131", "shoes": "#222428"}},
    "kid_a": {"name": "Inès", "look": {"age": "kid", "hair": "ponytail", "hairColor": "#2b2b2b", "top": "#f2a93b", "outfit": "tshirt", "sleeves": "short", "skin": "tan"}},
    "kid_b": {"name": "Tom", "look": {"age": "kid", "hair": "afro", "hairColor": "#2b1d14", "top": "#51a86a", "outfit": "hoodie", "skin": "brown"}},
    "mere": {"name": "Maman", "look": {"hair": "bun", "hairColor": "#7a4a2f", "top": "#d6457f", "outfit": "cardigan"}},
    "leo": {"name": "Léo", "look": {"hair": "short", "hairColor": "#5a3a22", "top": "#2f3e66", "outfit": "suit", "tieColor": "#ffd43b", "shoes": "#2b2b2b"}},
    "kevin": {"name": "Kevin", "look": {"hair": "spiky", "hairColor": "#f2c94c", "top": "#8a8f98", "outfit": "hoodie", "pants": "#4a4f5a", "shoes": "#6b6f78"}},
}

scenes = [
    # 0  Je m'appelle Léo, et tout le monde à l'école se moquait de moi parce que j'étais pauvre.
    dict(set="void", fadeIn=0.25,
         actors=[A("leo_kid", 540, emo="neutral", changes=[dict(on="moquait", emo="sad"), dict(on="pauvre", emo="cry")]),
                 A("kevin_kid", 250, on="moquait", pose="point", emo="happy", talk=True),
                 A("kid_a", 830, on="moquait", pose="point_l", emo="happy", talk=True),
                 A("kid_b", 130, on="moi", pose="point", emo="smirk")],
         tags=[T("LÉO", "léo", y=860, size=80), T("PAUVRE", "pauvre", y=700, color="red", size=76)],
         cam=[CAM(z=1.6, y=1180), CAM("tout", z=1.2, y=1100, dur=0.7)]),
    # 1  Chaque matin, je marchais seul dans la rue avec mon vieux sac troué.
    dict(set="street", setOpts={"lampsX": [980]},
         actors=[A("leo_kid", 120, emo="sad", held="bag", changes=[dict(on="marchais", x=540, dur=2.2)])],
         tags=[T("CHAQUE MATIN", "chaque", y=520, color="white"), T("SAC TROUÉ", "sac", x=700, y=900, color="orange", rot=3)],
         cam=[CAM(z=1.15, x=420, y=1100), CAM("seul", z=1.25, x=540, y=1120, dur=1.4)]),
    # 2  En classe, Kevin, le garçon le plus riche de l'école, riait de mes vêtements.
    dict(set="classroom", setOpts={"board": ["DICTÉE", "lundi"], "clock": [8, 35]},
         actors=[A("leo_kid", 330, y=F - 70, sit=True, emo="neutral", changes=[dict(on="riait", emo="sad", sweat=True)]),
                 A("kevin_kid", 800, on="kevin", emo="smirk", pose="hips", changes=[dict(on="riait", pose="point_l", emo="happy", talk=True)])],
         props=[dict(type="desk_front", x=330, y=F - 120, w=300, layer="front"),
                dict(type="money", x=820, y=640, s=0.7, on="riche", label="RICHE")],
         tags=[T("KEVIN", "kevin", x=800, y=900, color="black"), T("« T'AS VU TES HABITS ? »", "vêtements", y=430, color="white", size=48)],
         cam=[CAM(z=1.1, x=540, y=1040), CAM("kevin", z=1.25, x=640, y=1080), CAM("riait", z=1.15, x=560, y=1060, dur=0.8)]),
    # 3  Un jour, il a jeté mon sac par terre devant tout le monde.
    dict(set="classroom", setOpts={"board": ["DICTÉE", "lundi"], "clock": [10, 5]},
         actors=[A("kid_a", 120, emo="shock", changes=[dict(on="devant", pose="shock")]),
                 A("kid_b", 960, emo="shock", changes=[dict(on="devant", pose="shock")]),
                 A("leo_kid", 380, emo="worried", changes=[dict(on="terre", emo="shock", pose="shock")]),
                 A("kevin_kid", 700, emo="angry", pose="hold", held="bag", changes=[dict(on="jeté", pose="arms_up", held=None, emo="happy")])],
         props=[dict(type="box", x=540, y=F + 30, s=0.5, on="terre", label="SAC")],
         tags=[T("UN JOUR...", "un", y=470, color="white"), T("DEVANT TOUT LE MONDE", "devant", y=560, color="red", size=50)],
         fx=[dict(type="shake", on="terre", dur=0.45)],
         cam=[CAM(z=1.35, x=560, y=1120), CAM("terre", z=1.15, y=1080, dur=0.3)]),
    # 4  J'étais tellement triste que j'ai pleuré dans le couloir.
    dict(set="void", setOpts={"top": "#1a2540", "bottom": "#24304f"},
         actors=[A("leo_kid", 540, emo="sad", changes=[dict(on="pleuré", emo="cry")])],
         tags=[T("TRISTE", "triste", y=860, color="blue", size=76), T("DANS LE COULOIR", "couloir", y=960, color="white", rot=2)],
         cam=[CAM(z=1.5, y=1150), CAM("pleuré", z=1.7, y=1110, dur=1.2)]),
    # 5  Le soir, à la maison, ma mère m'a serré dans ses bras.
    dict(set="living", night=True, setOpts={"tv": False},
         actors=[A("leo_kid", 460, emo="cry", changes=[dict(on="serré", emo="blissful", pose="hug")]),
                 A("mere", 660, emo="sad", changes=[dict(on="serré", x=600, pose="hug", emo="happy")])],
         props=[dict(type="heart", x=530, y=720, s=1.1, on="bras", bob=8)],
         tags=[T("LE SOIR", "soir", y=760, color="navy")],
         cam=[CAM(z=1.1, y=1050), CAM("serré", z=1.45, x=540, y=1050, dur=1.2)]),
    # 6  Elle m'a dit : « Ne laisse jamais personne décider de ta valeur. »
    dict(set="living", night=True, setOpts={"tv": False},
         actors=[A("leo_kid", 340, emo="sad", look=1, changes=[dict(on="valeur", emo="happy")]),
                 A("mere", 700, emo="smirk", talk=True, pose="point_l")],
         props=[dict(type="bubble", text="Écoute-moi.", x=760, y=720, on="dit", off="jamais", tail=-1)],
         tags=[T("PERSONNE", "personne", y=760, color="white"), T("TA VALEUR", "valeur", y=870, color="yellow", size=80)],
         cam=[CAM(z=1.5, x=680, y=1060), CAM("personne", z=1.2, x=560, y=1040, dur=0.6)]),
    # 7  Alors j'ai commencé à travailler dur, jour et nuit, dans ma chambre.
    dict(set="bedroom", night=True, setOpts={"calendar": "2012", "computer": "</>"},
         actors=[A("leo_kid", 790, y=F - 30, sit=True, emo="angry", pose="type", s=1.05, changes=[dict(on="nuit", emo="sick", sweat=True)])],
         tags=[T("TRAVAILLER DUR", "travailler", x=640, y=600, color="orange"), T("JOUR", "jour", x=470, y=760, color="yellow", rot=-4),
               T("ET NUIT", "nuit", x=470, y=870, color="navy", rot=3)],
         fx=[dict(type="flash", on="nuit", dur=0.25)],
         cam=[CAM(z=1.05, x=620, y=1000), CAM("dur", z=1.35, x=720, y=1060, dur=1.6)]),
    # 8  Des années plus tard, j'ai ouvert mon propre magasin en ville.
    dict(set="shops", setOpts={"shops": [{"name": "CHEZ LÉO", "color": "#2b4c9a", "sign": "#ffd43b", "signText": "#1f1d24"},
                                         {"name": "BOULANGERIE", "color": "#c2702b", "sign": "#e8590c", "signText": "#fff"}]},
         actors=[A("leo", 300, emo="happy", pose="hips", on="ouvert")],
         fx=[dict(type="flash", at=0.0, dur=0.3)],
         tags=[T("DES ANNÉES PLUS TARD", "des", y=520, color="black", size=52), T("MON MAGASIN", "magasin", x=320, y=700, color="green")],
         cam=[CAM(z=1.1, y=1000), CAM("magasin", z=1.3, x=400, y=1060, dur=1.0)]),
    # 9  Et un matin, devinez qui est entré pour demander un travail...
    dict(set="shops", setOpts={"shops": [{"name": "CHEZ LÉO", "color": "#2b4c9a", "sign": "#ffd43b", "signText": "#1f1d24"},
                                         {"name": "BOULANGERIE", "color": "#c2702b", "sign": "#e8590c", "signText": "#fff"}]},
         actors=[A("leo", 300, emo="neutral", look=1),
                 A("kevin", 1350, emo="sad", changes=[dict(on="entré", x=760, dur=1.4)])],
         props=[dict(type="mark", char="?", x=760, y=760, on="qui", off="entré", size=170, color="#ffd43b")],
         tags=[T("DEVINEZ QUI...", "devinez", y=480, color="white"), T("« UN TRAVAIL ? »", "travail", x=760, y=640, color="white", size=48)],
         cam=[CAM(z=1.15, x=540, y=1060), CAM("entré", z=1.2, x=600, y=1060, dur=1.5)]),
    # 10 C'était Kevin !
    dict(set="shops", setOpts={"shops": [{"name": "CHEZ LÉO", "color": "#2b4c9a", "sign": "#ffd43b", "signText": "#1f1d24"},
                                         {"name": "BOULANGERIE", "color": "#c2702b", "sign": "#e8590c", "signText": "#fff"}]},
         actors=[A("kevin", 760, emo="worried", sweat=True)],
         fx=[dict(type="flash", at=0.0, dur=0.25), dict(type="red", on="kevin", dur=0.8)],
         tags=[T("KEVIN", "kevin", x=760, y=720, color="red", size=90)],
         cam=[CAM(z=1.9, x=760, y=1080), CAM(at=0.15, z=1.75, x=760, y=1080, dur=1.0)]),
    # 11 Il était choqué de me voir.
    dict(set="shops", setOpts={"shops": [{"name": "CHEZ LÉO", "color": "#2b4c9a", "sign": "#ffd43b", "signText": "#1f1d24"},
                                         {"name": "BOULANGERIE", "color": "#c2702b", "sign": "#e8590c", "signText": "#fff"}]},
         actors=[A("leo", 330, emo="neutral", pose="hips", look=1), A("kevin", 720, emo="shock", pose="shock", sweat=True, look=-1)],
         tags=[T("CHOQUÉ", "choqué", x=720, y=760, color="yellow", size=72)],
         fx=[dict(type="shake", on="choqué", dur=0.35)],
         cam=[CAM(z=1.25, x=540, y=1060)]),
    # 12 Je lui ai souri, et je lui ai donné sa chance.
    dict(set="shops", setOpts={"shops": [{"name": "CHEZ LÉO", "color": "#2b4c9a", "sign": "#ffd43b", "signText": "#1f1d24"},
                                         {"name": "BOULANGERIE", "color": "#c2702b", "sign": "#e8590c", "signText": "#fff"}]},
         actors=[A("leo", 380, emo="happy", look=1, changes=[dict(on="donné", pose="offer")]),
                 A("kevin", 700, emo="worried", look=-1, changes=[dict(on="chance", emo="happy", sweat=False, pose="offer", flip=True)])],
         tags=[T("SOURIRE", "souri", x=380, y=760, color="white", rot=-3), T("SA CHANCE", "chance", y=520, color="green", size=72)],
         cam=[CAM(z=1.4, x=420, y=1060), CAM("donné", z=1.2, x=540, y=1060, dur=0.8)]),
    # 13 Parce que la vraie richesse, c'est le cœur.
    dict(set="void", fadeOut=0.5,
         actors=[A("leo", 540, emo="happy")],
         props=[dict(type="heart", x=540, y=740, s=2.0, on="coeur", bob=10)],
         tags=[T("LA VRAIE RICHESSE", "vraie", y=480, color="white"), T("C'EST LE CŒUR", "coeur", y=1000, color="red", size=72)],
         cam=[CAM(z=1.3, y=1100), CAM("coeur", z=1.05, y=1000, dur=1.0)]),
]
# scene starts (cue = first words of the sentence)
starts = [None, "chaque matin", "en classe", "un jour", "j'étais tellement", "le soir", "elle m'a", "alors j'ai", "des années",
          "et un matin", "c'était kevin", "il était choqué", "je lui ai souri", "parce que"]
for sc, st in zip(scenes, starts):
    if st:
        sc["start"] = st

direction = {
    "engine": "flat",
    "cast": cast,
    "red_words": ["pauvre", "jeté", "pleuré", "kevin", "choqué", "cœur"],
    "scenes": scenes,
}
json.dump(direction, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "direction.json"), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
print(f"direction.json: {len(scenes)} scenes")
