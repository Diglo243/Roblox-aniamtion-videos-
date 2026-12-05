"""Shared cast of the « Pourquoi c'est horrible de naître en … » series (brand look applied to every age)."""
LILA = {"gender": "f", "skin": "#c98a5a", "shirt": "#ffd23f", "shirtDesign": "heart", "sleeves": "short", "pants": "#7b3fe4", "dress": True,
        "shoes": "#ffffff", "hair": {"style": "ponytail", "color": "#1b1b1b"}, "accessory": "glasses", "scale": 1}


def lila(scale, **k):
    a = dict(LILA, scale=scale, hair=dict(LILA["hair"]))
    a.update(k)
    return a


def person(gender, skin, shirt, pants, hair, hc, scale=1.0, design="none", sleeves="short", shoes="#ffffff", acc="none", **k):
    a = {"gender": gender, "skin": skin, "shirt": shirt, "shirtDesign": design, "sleeves": sleeves, "pants": pants, "shoes": shoes,
         "hair": {"style": hair, "color": hc}, "accessory": acc, "scale": scale}
    a.update(k)
    return a


CAST = {
    "bebe": {"name": "Toi (bébé)", "gender": "f", "appearance": lila(0.5, shirt="#ffd23f", shirtDesign="star", sleeves="long", pants="#ffd23f", dress=False,
                                                                     hair={"style": "bald", "color": "#1b1b1b"}, accessory="none", bow="#7b3fe4", pacifier=True)},
    "enfant": {"name": "Toi (enfant)", "gender": "f", "appearance": lila(0.72)},
    "ado": {"name": "Toi (ado)", "gender": "f", "appearance": lila(0.88, shirt="#7b3fe4", shirtDesign="hoodie", sleeves="long", pants="#2b3a68", dress=False)},
    "lila": {"name": "Toi", "gender": "f", "appearance": lila(1.0)},
    "soeur": {"name": "Grande sœur", "gender": "f", "appearance": person("f", "#c98a5a", "#ff7a1a", "#2b3a68", "bob", "#3b2314", 0.8, design="hoodie", sleeves="long")},
    "soeur_ado": {"name": "Grande sœur", "gender": "f", "appearance": person("f", "#c98a5a", "#ff7a1a", "#2b3a68", "bob", "#3b2314", 1.0, design="hoodie", sleeves="long")},
    "maitresse": {"name": "Maîtresse", "gender": "f", "appearance": person("f", "#eab98f", "#8d6e63", "#4e4e4e", "bun", "#d9d9d9", 1.0, sleeves="long", acc="glasses")},
    "prof": {"name": "Prof", "gender": "f", "appearance": person("f", "#7a4a2a", "#2e7d32", "#2b2b2b", "bun", "#111111", 1.0, sleeves="long")},
    "amie": {"name": "Meilleure amie", "gender": "f", "appearance": person("f", "#f5cfa9", "#f48fb1", "#3949ab", "buns", "#b33a1a", 0.88, sleeves="long")},
    "crush": {"name": "Le garçon", "gender": "m", "appearance": person("m", "#eab98f", "#1e88e5", "#2b2b2b", "cap", "#4a2c17", 0.92, design="stripe")},
    "chanteur": {"name": "Chanteur", "gender": "m", "appearance": person("m", "#eab98f", "#212121", "#1f3a68", "side", "#2b1b10", 1.0, design="leather", sleeves="long", trim="#ffffff", acc="sunglasses")},
    "trombone": {"name": "Monsieur au trombone", "gender": "m", "appearance": person("m", "#f5cfa9", "#5d7b9a", "#2b2b2b", "bald", "#d9d9d9", 1.0, sleeves="long", mustache=True)},
    "bourre": {"name": "Mec bourré", "gender": "m", "appearance": person("m", "#d6995f", "#fdd835", "#3f51b5", "cap", "#2b1b10", 1.0)},
    "patron": {"name": "Patron", "gender": "m", "appearance": person("m", "#f5cfa9", "#4e5e70", "#2b2b2b", "bald", "#3e2723", 1.0, sleeves="long", mustache=True)},
    "client": {"name": "Client", "gender": "m", "appearance": person("m", "#eab98f", "#e8eef4", "#3a4a6a", "short", "#8a8a8a", 1.0, design="stripe", acc="glasses")},
    "dame": {"name": "Dame de la mairie", "gender": "f", "appearance": person("f", "#f5cfa9", "#5e6d7f", "#2b2b2b", "bob", "#b33a1a", 1.0, sleeves="long", acc="glasses")},
    "cousin": {"name": "Cousin", "gender": "m", "appearance": person("m", "#a86b3f", "#ffd23f", "#1f3a68", "short", "#111111", 0.85)},
    "cousine": {"name": "Cousine", "gender": "f", "appearance": person("f", "#a86b3f", "#7bd389", "#3949ab", "long", "#2b1b10", 0.85)},
    "papi": {"name": "Papi", "gender": "m", "appearance": person("m", "#c98a5a", "#ffffff", "#4e4e4e", "bald", "#d9d9d9", 1.0, acc="glasses")},
    "pote1": {"name": "Pote", "gender": "m", "appearance": person("m", "#7a4a2a", "#3d7bd9", "#2b2b2b", "short", "#111111", 0.88)},
    "pote2": {"name": "Pote", "gender": "f", "appearance": person("f", "#f5cfa9", "#7bd389", "#2b3a68", "long", "#d8a54a", 0.88)},
    "pote3": {"name": "Pote", "gender": "m", "appearance": person("m", "#eab98f", "#ff9f5a", "#4e4e4e", "spiky", "#7a4a20", 0.88)},
    "enfant1": {"name": "Copain", "gender": "m", "appearance": person("m", "#7a4a2a", "#3d7bd9", "#2b2b2b", "short", "#111111", 0.72)},
    "enfant2": {"name": "Copine", "gender": "f", "appearance": person("f", "#f5cfa9", "#f48fb1", "#3949ab", "buns", "#d8a54a", 0.72)},
    "enfant3": {"name": "Copain", "gender": "m", "appearance": person("m", "#eab98f", "#7bd389", "#4e4e4e", "spiky", "#7a4a20", 0.72)},
}
