"""Character casting: a stable, role-appropriate look for every character of the story.

The look is derived deterministically from the character's name + role (same name => same look in
every scene and every re-render). Anything can be overridden in projects/<p>/cast.json:
    {"maxime": {"name": "Maxime", "female": false, "look": {"top": "hoodie", "top_color": "#d0302b"}}}
"""
import hashlib

from .engine.character import SKIN_TONES, default_look

HAIR_COLORS = ["#4a2c1a", "#2a1d16", "#7a4a26", "#c89a5a", "#e9c46a", "#1d1b22", "#a0522d"]
TOP_COLORS = ["#d0302b", "#2851b8", "#2f8a4e", "#f28a2e", "#7b3fe4", "#e05a8a", "#2fa7b8", "#f2c12e", "#8a5a33"]
PANTS = ["#26375e", "#2c2f38", "#4a4a5a", "#3d4f7a", "#5a4632"]

ROLE_LOOKS = {
    "doctor": dict(top="labcoat", top_color="#ffffff", top2="#8fc1e8", pants="#2c3e66"),
    "police": dict(top="police", top_color="#1f3a7a", pants="#1f2a4a", hat="police", hat_color="#1f2a4a"),
    "waiter": dict(top="waiter", top_color="#ffffff", pants="#1d1b22", mustache=True),
    "boss": dict(top="suit", top_color="#2e3a5f", pants="#262b38", tie="#c22f2f", build="large"),
    "journalist": dict(top="coat", top_color="#e0a43a", top2="#ffffff", pants="#2c2f38", glasses=True),
    "teacher": dict(top="cardigan", top_color="#6b8e4e", top2="#ffffff", glasses=True),
    "grandma": dict(top="cardigan", top_color="#8a63c9", hair="bun", hair_color="#d9d9d9", glasses=True,
                    age="old", female=True),
    "grandpa": dict(top="cardigan", top_color="#8a5a33", hair="bald", hair_color="#bdbdbd", mustache=True,
                    glasses=True, age="old"),
    "kid": dict(age="kid", top="tshirt"),
    "chef": dict(top="labcoat", top_color="#ffffff", hat="chef"),
    "politician": dict(top="suit", top_color="#24305e", pants="#1f2433", tie="#2f62c9"),
    "worker": dict(top="shirt", top_color="#2f6fdc", top2="#9cc3ff", pants="#3d4f7a"),
    "cashier": dict(top="polo", top_color="#d0302b", top2="#ffffff"),
}

FEMALE_HAIR = ["long", "bob", "ponytail", "bun", "long"]
MALE_HAIR = ["short", "side", "short", "spiky", "curly", "buzz"]


def _h(s, k):
    return int(hashlib.md5(f"{s}:{k}".encode()).hexdigest(), 16)


def make_look(key, female=False, role=None, index=0):
    look = default_look()
    pick = lambda arr, k: arr[_h(key, k) % len(arr)]
    look["female"] = female
    look["skin"] = pick(SKIN_TONES[:4], "skin") if _h(key, "sk2") % 5 else pick(SKIN_TONES[3:], "skin2")
    look["hair"] = pick(FEMALE_HAIR if female else MALE_HAIR, "hair")
    look["hair_color"] = pick(HAIR_COLORS, "hc")
    # the protagonist (index 0) gets the strongest signature colour, others are spread on the wheel
    look["top"] = pick(["hoodie", "tshirt", "hoodie", "shirt", "suit"] if not female else
                       ["hoodie", "tshirt", "dress", "shirt", "cardigan"], "top")
    look["top_color"] = TOP_COLORS[(index * 4 + _h(key, "tc")) % len(TOP_COLORS)] if index else pick(TOP_COLORS[:3], "tc")
    look["pants"] = pick(PANTS, "pants")
    if look["top"] == "dress":
        look["top2"] = look["top_color"]
    if not female and _h(key, "beard") % 3 == 0:
        look["beard"] = "full" if _h(key, "b2") % 2 else "stubble"
    if _h(key, "glasses") % 6 == 0:
        look["glasses"] = True
    if not female and _h(key, "hat") % 7 == 0:
        look["hat"] = "beanie"
        look["hat_color"] = pick(["#d03a3a", "#2f6fdc", "#2f8a4e"], "hatc")
    if role in ROLE_LOOKS:
        look.update(ROLE_LOOKS[role])
        if role in ("grandma",):
            look["female"] = True
    if look.get("age") == "old" and look["hair"] not in ("bald", "bun"):
        look["hair_color"] = "#cfcfcf"
    return look


def build_cast(characters, overrides=None):
    """characters: list of {id, name, female, role}. Returns {id: {name, look, seed, ...}}."""
    overrides = overrides or {}
    cast = {}
    ids = {c["id"] for c in characters}
    # colours imposed by the project's cast.json are reserved before anyone else is dressed
    forced = [o["look"]["top_color"] for k, o in overrides.items() if k in ids and o.get("look", {}).get("top_color")]
    used = list(forced)
    for i, c in enumerate(characters):
        o = overrides.get(c["id"], {})
        female = o.get("female", c.get("female", False))
        look = make_look(c["id"], female, o.get("role", c.get("role")), i)
        # every character must be recognisable: no two main garments of the same colour
        if look["top_color"] in used and not o.get("look", {}).get("top_color"):
            free = [col for col in TOP_COLORS if col not in used]
            if free:
                look["top_color"] = free[_h(c["id"], "free") % len(free)]
                if look.get("top") == "dress":
                    look["top2"] = look["top_color"]
        look.update(o.get("look", {}))
        used.append(look["top_color"])
        cast[c["id"]] = {"name": o.get("name", c.get("name", c["id"])), "female": female,
                         "role": o.get("role", c.get("role")), "look": look, "seed": _h(c["id"], "seed") % 1000 / 100,
                         "label": o.get("label", c.get("label"))}
    return cast
