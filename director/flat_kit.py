"""Helpers for writing direction.py files for the flat 2D cartoon engine (director/flat/).

Style copied from the « Pourquoi c'est en … ? » series: flat vector characters with thick brown
outlines, still camera with a slow push-in, cuts every ~2 s, small white captions 1-2 words.

World = the 1080x1920 frame at zoom 1. Floor line y=1420. Characters are placed by their feet.
    S(env, actors, props, cam, **k)     -> one shot
    A(id, x, pose=..., emotion=..., ...)-> actor (pose: down, wave, point, hips, hold, cheer, phone, think, shrug, mic, ...)
    P(kind, x, y, **k)                  -> prop (datecard, crib, crib_front, cake, table, desk, phone, hand_phone, sign, poster, ...)
    WIDE / MED(x) / CU(x, y) / XCU(...) -> cameras (zoom + centre), all with a gentle push-in
"""
import json

FLOOR = 1420
STYLE = {
    "_info": "Style « Pourquoi c'est en … ? » : sous-titres blancs Poppins, 1-2 mots, casse et ponctuation d'origine.",
    "brand": False,
    "max_shot_cut": 0,
    "caption": {"font": "Poppins", "mode": "group", "words": 2, "uppercase": False, "lowercase": False, "strip_punct": False,
                "color": "#FFFFFF", "y": 0.633, "x": 0.5, "size": 92, "outline": 6, "shadow": 3, "pop": False,
                "char_w": 0.56, "max_width": 0.8, "spacing": 0, "upper_words": []},
    "grade": {"saturation": 1.0, "contrast": 1.0, "brightness": 0.0},
    "sfx_gain_db": -28,
}

# reusable looks (cast "appearance")
LOOKS = {
    "papa": {"skin": "#e9b183", "shirt": "#3cb54a", "print": "palm", "sleeves": "short", "pants": "#d8c49a", "shoes": "#3a6fb0",
             "hair": {"style": "short", "color": "#6b4226"}, "beard": True, "watch": True, "collarColor": "#5fd06b"},
    "maman": {"skin": "#f3c9a0", "shirt": "#2f8f5b", "pants": "#2f4a6e", "shoes": "#fff", "hair": {"style": "braid", "color": "#6b4226"}, "lashes": True},
    "fille": {"age": "kid", "skin": "#f3c9a0", "shirt": "#ff7a1a", "pants": "#2f4a6e", "shoes": "#fff", "hair": {"style": "buns", "color": "#6b4226"}, "lashes": True, "pocket": True},
    "garcon": {"age": "kid", "skin": "#f0c29a", "shirt": "#4f86c6", "pants": "#3a3f55", "shoes": "#fff", "hair": {"style": "side", "color": "#4a2e1a"}},
    "ado_f": {"skin": "#f3c9a0", "shirt": "#ff6a2a", "pocket": True, "zip": True, "pants": "#2f4a6e", "shoes": "#fff", "hair": {"style": "bob", "color": "#6b4226"}, "lashes": True, "height": 0.92},
    "ado_g": {"skin": "#f0c29a", "shirt": "#3a6fb0", "pants": "#2f3445", "shoes": "#fff", "hair": {"style": "side", "color": "#3a2a1a"}, "height": 0.92},
    "mamie": {"skin": "#f3d2b4", "shirt": "#e9a3b8", "buttons": True, "pants": "#7a6a8a", "shoes": "#7a5a3a", "hair": {"style": "bun_top", "color": "#e8e4e0"}, "glasses": True},
    "papy": {"skin": "#f3c9a0", "shirt": "#a9c6e2", "pants": "#d8d0bd", "shoes": "#7a5a3a", "hair": {"style": "bald", "color": "#dddddd"}, "hat": "panama", "hatColor": "#efe4c8", "glasses": True},
    "prof": {"skin": "#8a5a3a", "shirt": "#8b5a2b", "buttons": True, "pants": "#2f2f3a", "shoes": "#3a2a22", "hair": {"style": "curly", "color": "#2a1a10"}},
    "pote1": {"age": "kid", "skin": "#7a4a2c", "shirt": "#ffd23f", "pants": "#2f4a6e", "shoes": "#fff", "hair": {"style": "afro", "color": "#1f140c"}},
    "pote2": {"age": "kid", "skin": "#f3c9a0", "shirt": "#e9e9e9", "pants": "#2f4a6e", "shoes": "#fff", "hair": {"style": "short", "color": "#e0b35a"}},
    "pote3": {"age": "kid", "skin": "#b9794a", "shirt": "#ff8fb1", "pants": "#3a3f55", "shoes": "#fff", "hair": {"style": "ponytail", "color": "#2a1a10"}, "lashes": True},
}


def baby(swaddle="#f08a2c", skin="#eba66e", bow=True):
    return {"age": "baby", "skin": skin, "swaddle": swaddle, "bow": bow}


def cast(**ids):
    """cast(papa='papa', bebe=baby()) -> {'papa': {'appearance': LOOKS['papa']}, ...}"""
    out = {}
    for k, v in ids.items():
        out[k] = {"appearance": json.loads(json.dumps(LOOKS[v] if isinstance(v, str) else v))}
    return out


def cam(zoom=(1.0, 1.05), at=(540, 960), to=None, **k):
    c = {"zoom": list(zoom), "at": list(at)}
    if to:
        c["to"] = list(to)
    c.update(k)
    return c


WIDE = cam((1.0, 1.04))


def MED(x=540, y=1000, z=1.3):
    return cam((z, z * 1.04), (x, y))


def CU(x=540, y=760, z=1.9):          # head and shoulders of a standing adult at x
    return cam((z, z * 1.04), (x, y))


def XCU(x=540, y=700, z=2.6):
    return cam((z, z * 1.03), (x, y))


def A(id, x=540, y=FLOOR, **k):
    d = {"id": id, "x": x, "y": y}
    d.update(k)
    return d


def P(kind, x=540, y=FLOOR, **k):
    d = {"kind": kind, "x": x, "y": y}
    d.update(k)
    return d


def ARM(frm, to, sleeve="#7b3fe4", item=None, **k):
    """An arm entering the frame from an edge (world coordinates), optionally holding a prop."""
    d = {"kind": "arm", "x": 0, "y": 0, "from": list(frm), "to": list(to), "sleeve": sleeve, "z": k.pop("z", 18)}
    if item:
        d["item"] = item
    d.update(k)
    return d


def PHONE(**k):
    d = {"kind": "phone", "scale": 0.32}
    d.update(k)
    return d


def KID_CU(x=540, z=2.3):           # head and shoulders of a kid standing on the floor
    return cam((z, z * 1.04), (x, 1000))


def S(env, actors=(), props=(), camera=None, **k):
    d = {"env": env, "actors": list(actors), "props": list(props), "camera": camera or WIDE}
    d.update(k)
    return d


def baby_hook(day, month, baby_id="bebe", emotion="calm", icon=None, env="maternity", **k):
    """Opening shot of the series: big close-up of the baby in the hospital bassinet holding the date card."""
    card = {"day": str(day), "month": month}
    if icon:
        card["icon"] = icon
    return S(env, [A(baby_id, 540, 1180, emotion=emotion)],
             [P("crib", 540, 1830, z=2), P("bar", 540, 935, w=1400, z=12), P("crib_front", 540, 1830, z=15, card=card)],
             cam((1.7, 1.78), (540, 800)), envOpts={"window": False, "door": False}, **k)


def baby_room(day, month, baby_id="bebe", others=(), extra_props=(), emotion="unimpressed", **k):
    """Wide shot of the maternity room: bassinet on the left, other characters standing on the right."""
    card = {"day": str(day), "month": month}
    return S("maternity", [A(baby_id, 330, 1060, scale=0.45, emotion=emotion, z=3)] + list(others),
             [P("crib", 330, 1440, scale=0.45, z=2), P("crib_front", 330, 1440, scale=0.45, z=4, card=card)] + list(extra_props), **k)


def write(path_dir, direction, style=None):
    import os
    json.dump(direction, open(os.path.join(path_dir, "direction.json"), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    st = dict(STYLE)
    if style:
        st.update(style)
    sp = os.path.join(path_dir, "style.json")
    json.dump(st, open(sp, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    print("wrote", os.path.join(path_dir, "direction.json"), len(direction["sentences"]), "sentences")
